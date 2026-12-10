"""Read Etchspace Salvage, the Valley's Aberrants mode, from the client tables and write
records/etchspace.json: Derangement and the Isolation Container, the zones and what each drops,
nodule conversion, Exploration Support Tech and its Research Commissions, Focus Commissions,
their refresh costs, the Key Commissions and the Operation Metrics milestones.

Usage: python3 -I pipeline/ed_etchspace.py
Reads cache/third/ed/<commit>/ (the commit of ed_extract.py). Tables: WeekRaidTable, WeekRaidConst,
WeekRaidTechTable, WeekRaidDelegateTable, WeekRaidRefreshTable, WeekRaidBattlePassTable,
WeekRaidItemTable, WeekraidItemDomainTable, SubmitItem, RewardTable, DungeonTable, ItemTable,
WikiTutorialPageTable, InstructionBook, TextTable and the text tables.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ed_extract import ROOT, SOURCE, TEXT, table  # noqa: E402
from gametext import clean  # noqa: E402

RAID = 'dung01_wrdg001'
TERMS = ['Etchspace Salvage', "Valley's Aberrants", 'Derangement', 'Derangement Limit', 'Operation Metrics',
         'Focus Commission', 'Research Commission', 'Key Commission', 'Isolation Container', 'Aurylene Crystal',
         'Valuables Stash', 'Precipitation Nodule', 'Precipitation Manifest', 'Precipitation Crystal',
         'Exploration Support Tech', 'Industrial Explosive', 'Sanity', 'Authority Level', 'The Mission Continues']
# Facts that the client tables do not hold, from endfield.wiki.gg (Etchspace Salvage and its
# Commissions subpage, read 2026-12-10); the page marks each with a footnote. Derangement rate of each
# zone, the Authority Level that opens the mode and that each Key Commission needs (by its number).
# Where its Commissions subpage gives another count than the tables (Key Commission by number, or
# Research Commission by id: item and its count there); the page says so.
WIKIGG = {'rate': {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 20}, 'unlockLevel': 22, 'keyLevel': {1: 22, 4: 40, 5: 45},
          'differ': {'key': {2: {'item_gold': 10400}, 3: {'item_gold': 11100}},
                     'research': {'db01m8d2': {'item_weekraid_enemy_drop_3_d': 10}}}}
# The rules as the game's own text gives them; checked here so that a change of the rule stops the build.
RULES = {
    '4573324076437859726': ['Derangement gradually increases with time', 'interacting with Precipitation Crystals cores or entering combat',
                            'the team will be forcibly extracted', 'immediately tallied'],
    '2331311478173614648': ['must be placed within the Isolation Container', 'Complete Research Commissions to upgrade them',
                            'precipitation nodules collected will be converted to Aurylene Crystals',
                            'precipitation manifests will be placed in the Valuables Stash'],
    '1305185968875681752': ['every Aurylene Crystal converted gives 1 operation metrics', 'one-time reward'],
    '-132439328987546418': ['Focus Commissions are <@gd.key>refreshed weekly'],
    '9150257426572822912': ['Can be submitted to complete or refresh commissions'],
}
TUTORIAL = {'wiki_tut_adv_weekly_raid_disorder_2': ['Derangement will stop increasing when staying in a safe zone'],
            'wiki_tut_adv_weekly_raid_disorder_3': ['Derangement increases at different rates in different areas']}


def names(ref):
    out = {lang: clean(TEXT[lang].get(str(ref['id']), '')) for lang in TEXT}
    assert all(out.values()), ref
    return out


def term(en):
    """Of the text ids that carry an English term, the one whose texts carry no markup."""
    ids = sorted(k for k, v in TEXT['en'].items() if v.strip() == en)
    assert ids, en
    plain = [k for k in ids if all('<' not in TEXT[lang].get(k, '<') for lang in TEXT)]
    k = (plain or ids)[0]
    return {lang: clean(TEXT[lang][k]) for lang in TEXT}


def num(s):
    return [int(x) for x in re.findall(r'\d+', s)]


def main():
    for key, parts in RULES.items():
        t =TEXT['en'][key].replace('\n', ' ')
        for p in parts:
            assert p.lower() in t.lower(), (key, p, t)
    tut = table('WikiTutorialPageTable')
    for key, parts in TUTORIAL.items():
        t = TEXT['en'][str(tut[key]['content']['id'])]
        for p in parts:
            assert p.lower() in t.lower(), (key, p, t)

    items = table('ItemTable')
    rewards = table('RewardTable')
    submits = table('SubmitItem')
    const = table('WeekRaidConst')
    raid = table('WeekRaidTable')[RAID]
    dungeon = table('DungeonTable')[RAID]
    used = set()

    def item(i):
        used.add(i)
        return i

    def reward(rid):
        return [{'id': item(b['id']), 'count': b['count']} for b in rewards[rid]['itemBundles']]

    def submit(sid):
        if not sid:
            return []
        out = []
        for p in submits[sid]['paramData']:
            assert p['type'] == 1, sid
            pl = p['paramList']
            out.append({'id': item(pl[0]['valueStringList'][0]), 'count': pl[1]['valueIntList'][0]})
        return out

    # Zones: nodules and manifests carry the zone in their id; enemy and boss fragments by the zone toast.
    domain = table('WeekraidItemDomainTable')
    zones = {z: {'zone': z, 'nodules': [], 'manifests': [], 'enemy': [], 'boss': []} for z in range(1, 7)}
    conv = table('WeekRaidItemTable')
    for iid, v in sorted(conv.items(), key=lambda kv: num(kv[0])):
        m = re.fullmatch(r'item_weekraid_(ore|collection|enemy_drop|key)_(\d+)(?:_(\d+))?', iid)
        assert m, iid
        kind = m.group(1)
        if kind == 'ore':
            assert v['convertGoldId'] == raid['moneyId'], iid
            zones[int(m.group(2))]['nodules'].append({'id': item(iid), 'crystals': v['convertGoldNum']})
            continue
        z = int(domain[iid].rsplit('_', 1)[1])
        if kind == 'collection':
            assert int(m.group(2)) == z, iid
            en = TEXT['en'][str(items[iid]['name']['id'])]
            sort = next(i for i, p in enumerate(('Classified:', 'Gold Statuette:', 'Specimen:')) if en.startswith(p))
            zones[z]['manifests'].append({'id': item(iid), 'sort': sort})
        else:
            zones[z]['enemy' if kind == 'enemy_drop' else 'boss'].append(item(iid))
    for z in zones.values():
        z['manifests'] = [m['id'] for m in sorted(z['manifests'], key=lambda m: (m['sort'], num(m['id'])))]
        z['name'] = term(f"Aberrant Zone {z['zone']}")
        assert z['nodules'] and z['manifests'] and z['enemy'] and z['boss'], z

    # Exploration Support Tech: each level is a chip, the reward of one Research Commission.
    tech = table('WeekRaidTechTable')
    chip = {v['itemId']: v for v in tech.values()}
    commissions = table('WeekRaidDelegateTable')
    by_type = {}
    combat = []
    focus = []
    key = []
    for mid in sorted(commissions, key=num):
        c = commissions[mid]
        assert c['gameId'] == RAID, mid
        kind = c['weekRaidMissionType']
        if kind == 0:
            key.append({'id': mid, 'rewards': reward(c['rewardId'])})
            continue
        row = {'id': mid, 'name': names(c['name']), 'difficulty': c['difficulty'], 'submit': submit(c['submitId'])}
        got = reward(c['rewardId'])
        if kind == 2:
            assert len(got) == 1 and items[got[0]['id']]['name'] and TEXT['en'][str(items[got[0]['id']]['name']['id'])] == 'Operation Metrics', mid
            row['metrics'] = got[0]['count']
            focus.append(row)
            continue
        assert kind == 3, (mid, kind)
        chips = [g for g in got if g['id'] in chip]
        assert len(chips) == 1, mid
        t = chip[chips[0]['id']]
        row['oroberyl'] = sum(g['count'] for g in got if g['id'] == 'item_diamond')
        assert all(g['id'] in chip or g['id'] == 'item_diamond' for g in got), mid
        if t['techType'] == 6:
            row['tech'] = names(t['techTypeData']['name'])
            row['params'] = {p['key']: round(p['value'], 4) for p in t['param']}
            row['buff'] = t['strValue']
            combat.append(row)
            continue
        row['value'] = t['numValue']
        tt = by_type.setdefault(t['techType'], {'type': t['techType'], 'name': names(t['techTypeData']['name']),
                                                  'stat': names(t['techTypeData']['normalDesc']), 'levels': []})
        tt['levels'].append(row)
    techs = sorted(by_type.values(), key=lambda t: table('WeekRaidTechTypeTable')[str(t['type'])]['sort'])
    for t in techs:
        t['levels'].sort(key=lambda r: num(r['id']))
    # Starting values: the Derangement limit and container size of the raid; nothing for the others but
    # conversion, whose base is the 100% that the nodule table gives.
    base = {2: raid['maxDangerMeter'], 1: raid['baseGridLimit'], 4: 0, 5: 0, 3: 100}
    for t in techs:
        t['base'] = base[t['type']]
        t['max'] = t['base'] + sum(r['value'] for r in t['levels'])
    bag = next(t for t in techs if t['type'] == 1)
    assert bag['max'] == const['weekRaidMaxBagSlotNum'], bag['max']
    assert len(key) == 6, len(key)

    refresh = [v['costNum'] for _, v in sorted(table('WeekRaidRefreshTable')[RAID]['levelMap'].items(), key=lambda kv: int(kv[0]))]
    assert table('WeekRaidRefreshTable')[RAID]['costGoldId'] == raid['moneyId']

    milestones = []
    for _, v in sorted(table('WeekRaidBattlePassTable').items(), key=lambda kv: int(kv[0])):
        assert v['gameId'] == RAID
        milestones.append({'metrics': v['score'], 'rewards': reward(v['rewardId'])})
    assert milestones[-1]['metrics'] == raid['maxScore']

    for k, d in WIKIGG['differ']['key'].items():
        for i, v in d.items():
            assert next(r['count'] for r in key[k - 1]['rewards'] if r['id'] == i) != v, (k, i)
    rows = {r['id']: r for t in techs for r in t['levels']} | {r['id']: r for r in combat}
    for mid, d in WIKIGG['differ']['research'].items():
        for i, v in d.items():
            assert next(s['count'] for s in rows[mid]['submit'] if s['id'] == i) != v, (mid, i)

    terms = {en: term(en) for en in TERMS}
    # The game writes some numerals as one character (Ⅳ) and some as letters (IV); the page writes letters.
    roman = str.maketrans({'Ⅰ': 'I', 'Ⅱ': 'II', 'Ⅲ': 'III', 'Ⅳ': 'IV', 'Ⅴ': 'V', 'Ⅵ': 'VI'})
    terms['Aberrant Exploration'] = []
    for r, u in zip(('I', 'II', 'III', 'IV', 'V', 'VI'), ('Ⅰ', 'Ⅱ', 'Ⅲ', 'Ⅳ', 'Ⅴ', 'Ⅵ')):
        has = any(v.strip() == f'Aberrant Exploration {r}' for v in TEXT['en'].values())
        t = term(f'Aberrant Exploration {r if has else u}')
        terms['Aberrant Exploration'].append({lang: v.translate(roman) for lang, v in t.items()})
    out = {'source': SOURCE,
           'raid': {'derangement': raid['maxDangerMeter'], 'exitSeconds': const['exitCountdownTime'],
                    'sanity': dungeon['costStamina'], 'maxMetrics': raid['maxScore'], 'hold': const['weekDelegateCount'],
                    'currency': item(raid['moneyId'])},
           'zones': list(zones.values()), 'techs': techs, 'combat': combat, 'focus': focus, 'refresh': refresh,
           'key': key, 'milestones': milestones, 'terms': terms, 'wikigg': WIKIGG,
           'items': {i: names(items[i]['name']) for i in sorted(used)}}
    json.dump(out, open(os.path.join(ROOT, 'records', 'etchspace.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(f"{len(zones)} zones, {len(techs)} tech lines + {len(combat)} combat techs, {len(focus)} Focus Commissions, "
          f"{len(key)} Key Commissions, {len(milestones)} milestones to {raid['maxScore']}, "
          f"Derangement {techs[0]['base']} to {techs[0]['max']}, container {bag['base']} to {bag['max']}")


if __name__ == '__main__':
    main()
