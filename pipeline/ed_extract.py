"""Read the game's recommended weapons and base skills from the client tables
and write records/recommend.json and records/base-skills.json (and weapon-essence, recipes,
enemies, gear-pieces).

Usage: python3 -I pipeline/ed_extract.py
Reads cache/third/ed/<commit>/ (tables of github.com/rmxlinux/EndfieldData at
that commit; the cache is not committed) and records/operators/, weapons.json.
Base-skill effects are stored as a kind and a number, for the Dijiang tables, and with
the game's own description of each level in every language, for the operator pages
(shown as the game gives it, markup removed; see pipeline/gametext.py).
"""
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gametext import clean  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMMIT = '54b0ea00fc2f4b005b2017b95047385deb9a9755'
ED = os.path.join(ROOT, 'cache', 'third', 'ed', COMMIT)
SOURCE = f'https://github.com/rmxlinux/EndfieldData/tree/{COMMIT}/TableCfg'


def table(name):
    return json.load(open(os.path.join(ED, name + '.json'), encoding='utf8'))


TEXT = {'en': table('I18nTextTable_EN'), 'zh-TW': table('I18nTextTable_TC'), 'zh-CN': table('I18nTextTable_CN'),
        'ja': table('I18nTextTable_JP'), 'ko': table('I18nTextTable_KR')}


def text(ref, lang):
    return TEXT[lang].get(str(ref['id']), '')


def names(ref):
    out = {lang: text(ref, lang) for lang in TEXT}
    assert all(out.values()), ref
    return out


def term(en):
    """A term by its English text: of the text ids that carry it, the one with the shortest
    Traditional Chinese text (Wuling is also the start of "Wuling Medal" and "Wuling region")."""
    ids = [k for k, v in TEXT['en'].items() if v == en]
    assert ids, en
    best = min(ids, key=lambda k: (len(TEXT['zh-TW'].get(k, '')), k))
    return {lang: TEXT[lang][best] for lang in TEXT}


def clean_names(ref):
    """The text of a reference in every language, without markup."""
    out = {lang: clean(TEXT[lang].get(str(ref['id']), '')) for lang in TEXT}
    assert all(out.values()), ref
    return out


def plain_term(en, zh=None):
    """Of the text ids that carry an English term, the one whose texts carry no markup (and, where given,
    whose Traditional Chinese is zh)."""
    ids = sorted(k for k, v in TEXT['en'].items() if v.strip() == en and (zh is None or TEXT['zh-TW'].get(k) == zh))
    assert ids, en
    plain = [k for k in ids if all('<' not in TEXT[lang].get(k, '<') for lang in TEXT)]
    k = (plain or ids)[0]
    return {lang: clean(TEXT[lang][k]) for lang in TEXT}


def check_rules(rules, tutorial={}):
    """Stops when an English text of the game (rules: by text id; tutorial: by tutorial page) lacks one of its parts."""
    texts = {key: TEXT['en'][key].replace('\n', ' ') for key in rules}
    if tutorial:
        tut = table('WikiTutorialPageTable')
        texts |= {key: TEXT['en'][str(tut[key]['content']['id'])] for key in tutorial}
    for key, parts in {**rules, **tutorial}.items():
        for p in parts:
            assert p.lower() in texts[key].lower(), (key, p, texts[key])


OPS = {}
for path in glob.glob(os.path.join(ROOT, 'records', 'operators', '*.json')):
    rec = json.load(open(path, encoding='utf8'))
    OPS[rec['gameId']] = rec
WEAPONS = {w['id'] for w in json.load(open(os.path.join(ROOT, 'records', 'weapons.json'), encoding='utf8'))}
ATTR = {'str': 'str', 'agi': 'agi', 'wisd': 'int', 'will': 'will'}

# Room types: 3 and 5 are both the Reception Room in the text table.
ROOMS = {0: 'control', 1: 'manufacturing', 2: 'growth', 3: 'reception', 5: 'reception'}
ICON_KIND = {
    'facskill_spaceship_physical_power': 'mood-regen-all',
    'facskill_spaceship_manufacture_power_consume': 'mood-drop-room',
    'facskill_spaceship_plant_power_consume': 'mood-drop-room',
    'facskill_spaceship_guestroom_power_consume': 'mood-drop-room',
    'facskill_spaceship_plant_flower': 'grow-plant',
    'facskill_spaceship_plant_fungus': 'grow-fungus',
    'facskill_spaceship_plant_mineral': 'grow-mineral',
    'facskill_spaceship_guestroom_efficiency': 'clue-speed',
}


def kind_of(skill):
    icon, en = skill['icon'], text(skill['desc'], 'en')
    if icon == 'facskill_spaceship_manufacture_efficiency':
        return 'make-operator-exp' if 'operator EXP' in en else 'make-weapon-exp'
    if icon == 'facskill_spaceship_guestroom_clue':
        return 'clue-chance'
    return ICON_KIND[icon]


def main():
    rec_w = table('CharWpnRecommendTable')
    rec_s = table('CharWpnSkillRecommendTable')
    recommend = {'source': SOURCE, 'operators': {}}
    for gid, op in sorted(OPS.items(), key=lambda kv: kv[1]['slug']):
        row = rec_w[gid]
        weapons = row['weaponIds1'] + row['weaponIds2'] + row['weaponIds3']
        missing = [w for w in weapons if w not in WEAPONS]
        assert not missing, (gid, missing)
        attrs = []
        for sid in rec_s[gid]['weaponSkillIds']:
            a = ATTR[re.match(r'wpn_attr_(\w+?)_(low|mid|high)$', sid).group(1)]
            if a not in attrs:
                attrs.append(a)
        recommend['operators'][op['slug']] = {'weapons': weapons, 'attributes': attrs}

    char_skills = table('SpaceshipCharSkillTable')
    skills = table('SpaceshipSkillTable')
    rooms = table('SpaceshipRoomTypeTable')
    base = {'source': SOURCE, 'rooms': {}, 'operators': {}}
    for rtype, room in rooms.items():
        key = ROOMS[int(rtype)]
        base['rooms'].setdefault(key, names(room['name']))
    for gid, op in sorted(OPS.items(), key=lambda kv: kv[1]['slug']):
        if gid not in char_skills:
            continue
        out = []
        for entry in char_skills[gid]['skillList']:
            sk = skills[entry['skillId']]
            hint = text(entry['unlockHint'], 'en')
            m = re.fullmatch(r'Reach E(\d) to (?:unlock|activate)', hint)
            assert m, (gid, hint)
            values = [float(p['valueStringList'][0]) for p in sk['parameters']]
            level = {'mark': sk['skillNamePostfix'], 'promotion': int(m.group(1)), 'value': round(values[0], 4)}
            level['text'] = {lang: clean(text(sk['desc'], lang)) for lang in TEXT}
            assert all(v and '{' not in v for v in level['text'].values()), (gid, sk['id'])
            kind = kind_of(sk)
            if kind == 'clue-chance':
                clue = re.search(r'Clue (\d) Rate-UP: ([^(]+?) \(', text(sk['desc'], 'en'))
                zh = re.search(r'線索\d——(.+?)的機率', text(sk['desc'], 'zh-TW'))
                cn = re.search(r'线索\d——(.+?)的(?:概率|几率|机率)', text(sk['desc'], 'zh-CN'))
                assert clue and zh and cn, (gid, sk['id'])
                level['clue'] = {'number': int(clue.group(1)), 'en': clue.group(2), 'zh-TW': zh.group(1), 'zh-CN': cn.group(1)}
                level['small'] = ' a small ' in text(sk['desc'], 'en')
                del level['value']
            idx = entry['skillIndex']
            if len(out) <= idx:
                out.append({'name': names(sk['talentName']), 'room': ROOMS[sk['roomType']], 'kind': kind, 'levels': []})
            assert out[idx]['kind'] == kind and out[idx]['room'] == ROOMS[sk['roomType']], (gid, sk['id'])
            out[idx]['levels'].append(level)
        base['operators'][op['slug']] = out

    # Essence stats per weapon: each 4- to 6-star weapon has one combination of an
    # attribute stat, a secondary stat and a skill stat (GemTagKeyToWeaponTable).
    gems = table('GemTable')
    kinds = {0: 'attribute', 1: 'secondary', 2: 'skill'}
    essence = {'source': SOURCE, 'stats': {}, 'weapons': {}}
    for g in sorted(gems.values(), key=lambda g: (g['termType'], g['sortOrder'])):
        essence['stats'][g['tagId']] = {'kind': kinds[g['termType']], 'name': names(g['tagName'])}
    for key, row in table('GemTagKeyToWeaponTable').items():
        tags = sorted(key.split('+'), key=lambda t: list(essence['stats']).index(t))
        assert [essence['stats'][t]['kind'] for t in tags] == ['attribute', 'secondary', 'skill'], key
        for wid in row['list']:
            assert wid not in essence['weapons'], wid
            essence['weapons'][wid] = tags

    # Recipes of the AIC production facilities. Recipes whose id or items hold "activity" use items
    # that the game describes as made "during a special period" (event items): left out.
    items_t = table('ItemTable')
    # The array-related AIC Mode of Version 1.7 is explained on the hand-written page aic/arrays.
    # The Forges of Luminance have no recipes of their own; 20 of the 23 entries of the Forge of
    # Equilibrium (ids formation_magic_*) are the infusions of the arrays, one per array tier, which
    # that page gives as chances, and are left out. Its other three are real recipes and stay. The
    # Forge of Equilibrium is not in records/facilities.json: its name comes from FactoryBuildingTable.
    # The page also rests on FactoryFormationTable, FactoryFormationLevelTable, FactoryFormationTransTable,
    # FactoryFormationStakeTable, FacSTTNodeTable and WonderStageTable; naming them here makes
    # scripts/upstream.mjs watch them.
    EXTRA_MACHINES = {'magic_balancer_1'}
    buildings = table('FactoryBuildingTable')
    facilities = {f['id'] for f in json.load(open(os.path.join(ROOT, 'records', 'facilities.json'), encoding='utf8'))}
    recipes = {'source': SOURCE, 'machines': {m: names(buildings[m]['name']) for m in sorted(EXTRA_MACHINES)}, 'items': {}, 'recipes': []}
    for rid, r in sorted(table('FactoryMachineCraftTable').items(), key=lambda kv: (kv[1]['machineId'], kv[1]['sortId'])):
        touched = [x['id'] for g in r['ingredients'] + r['outcomes'] for x in g['group']]
        if 'activity' in rid or any('activity' in i for i in touched):
            continue
        if rid.startswith('formation_magic_'):
            continue
        assert r['machineId'] in facilities | EXTRA_MACHINES, (rid, r['machineId'])
        # One ingredient group (all of it is used); one or two outcome groups (a second one is
        # a by-product such as Sewage, on eight recipes).
        assert len(r['ingredients']) == 1 and 1 <= len(r['outcomes']) <= 2, rid
        ins = [{'id': x['id'], 'count': x['count']} for x in r['ingredients'][0]['group']]
        outs = [{'id': x['id'], 'count': x['count']} for g in r['outcomes'] for x in g['group']]
        for x in ins + outs:
            recipes['items'].setdefault(x['id'], names(items_t[x['id']]['name']))
        recipes['recipes'].append({'id': rid, 'machine': r['machineId'], 'inputs': ins, 'outputs': outs, 'seconds': r['progressRound']})
    # A canister full of a gas has the empty canister's name in the game; the gas tells them apart,
    # as in ed_craft.py and Endfield Talos Wiki: "Cuprium Canister (Inergen)", "赤銅耐壓罐（惰氣）".
    for k, j in table('FullGasJarTable').items():
        if k not in recipes['items']:
            continue
        jar, gas = recipes['items'][k], names(items_t[j['gasId']]['name'])
        assert jar == names(items_t[j['emptyJarId']]['name']), k
        recipes['items'][k] = {lang: f'{jar[lang]} ({gas[lang]})' if lang in ('en', 'ko') else f'{jar[lang]}（{gas[lang]}）' for lang in TEXT}

    # Enemies of the in-game encyclopedia (WikiEntryTable entries wiki_<template id>): class,
    # where they are found, and the resistances of the base enemy (enemy id = template id).
    # Stage versions of an enemy (ids with a suffix, such as _hdg025) can have other values.
    wiki = {x[len('wiki_'):] for v in table('WikiEntryTable').values() for x in v['list'] if x.startswith('wiki_eny_')}
    enemy_t, attr_t, dist_t = table('EnemyTable'), table('EnemyAttributeTemplateTable'), table('DistributionInfoTable')
    resist_keys = {'physical': 'physicalResistance', 'heat': 'fireResistance', 'electric': 'pulseResistance',
                   'cryo': 'crystResistance', 'nature': 'naturalResistance'}
    enemies = {'source': SOURCE, 'classes': {k: names(v['name']) for k, v in table('DisplayEnemyTypeTable').items()},
               'areas': {}, 'enemies': [], 'drops': {}}
    # What the encyclopedia entry of an enemy says it drops (WikiEnemyDropTable): one item or none.
    # The item's own text names the same enemies, and says whether it is for Fine F&M crafting or
    # for Pack and Deliver. Its obtainWayIds are not used: they list fewer enemies, and for Tender
    # Moss and Slug Sprig point at the wrong one (Gloomwald's Rage, Woodcraft Wanderer).
    drop_t = table('WikiEnemyDropTable')
    deliver = term('Pack and Deliver')
    for tid, d in table('EnemyTemplateDisplayInfoTable').items():
        if tid not in wiki:
            continue
        a = attr_t[enemy_t[tid]['attrTemplateId']]
        # No enemy in the encyclopedia has an Aether resistance other than 0 (attribute 99).
        assert all(x['attrValue'] == 0 for x in a['levelIndependentAttributes']['attrs'] if x['attrType'] == 99), tid
        areas = [x for x in d['distributionIds'] if x in dist_t]
        for x in areas:
            enemies['areas'].setdefault(x, names(dist_t[x]['areaName']))
        drop = drop_t[tid]['dropItemIds']
        assert len(drop) <= 1, tid
        for i in drop:
            desc = text(items_t[i]['desc'], 'en')
            assert desc.startswith('Gatherable from ') and (deliver['en'] in desc) != ('Fine F&M' in desc), i
            enemies['drops'][i] = {'name': names(items_t[i]['name']), 'rarity': items_t[i]['rarity'], 'deliver': deliver['en'] in desc}
        enemies['enemies'].append({'id': tid, 'name': names(d['name']), 'class': str(d['displayType']),
                                   'resist': {k: int(a[f]) if a[f] == int(a[f]) else a[f] for k, f in resist_keys.items()},
                                   'areas': areas, 'drop': drop[0] if drop else None})
    assert len(enemies['enemies']) == len(wiki), (len(enemies['enemies']), len(wiki))
    # Named enemies outside the encyclopedia that drop an item: Wild Tuskbeast (Fillet, whose
    # text names it).
    disp = table('EnemyTemplateDisplayInfoTable')
    enemies['others'] = [{'id': tid, 'name': names(disp[tid]['name']), 'drop': v['dropItemIds'][0]} for tid, v in drop_t.items()
                         if tid not in wiki and v['dropItemIds'] and tid in disp and text(disp[tid]['name'], 'en')]
    assert all(o['drop'] in enemies['drops'] for o in enemies['others'])
    # The game shows a resistance as a grade: the grade with the smallest damage-taken scalar that
    # is not below 1 - resistance / 100 (checked on the official wiki, 2026-11-22: 0 is D,
    # 20, 30, 35 and 40 are C, 50 and 60 are B).
    enemies['grades'] = sorted(({'grade': v['name'] and names(v['name'])['en'], 'taken': v['damageTakenScalar']}
                                for v in table('EnemyDamageTakenLevelTable').values()), key=lambda g: g['taken'])
    enemies['terms'] = {k: term(en) for k, en in (('physical', 'Physical Resistance'), ('heat', 'Heat Resistance'), ('electric', 'Electric Resistance'),
                                                   ('cryo', 'Cryo Resistance'), ('nature', 'Nature Resistance'), ('map01', 'Valley IV'), ('map02', 'Wuling'),
                                                   ('deliver', 'Pack and Deliver'))}
    enemies['drops'] = dict(sorted(enemies['drops'].items()))

    # Gear pieces (ItemTable item_equip_*), with the set each belongs to (EquipSuitTable), for the
    # community claims that name single pieces; the gear page itself lists sets only.
    suit_of = {i: k for k, v in table('EquipSuitTable').items() for i in v['equipList']}
    pieces = {'source': SOURCE, 'pieces': sorted(({'id': k, 'set': suit_of.get(k), 'rarity': v['rarity'], 'name': names(v['name'])}
                                                  for k, v in items_t.items() if k.startswith('item_equip_') and text(v['name'], 'en')),
                                                 key=lambda r: r['id'])}

    for name, data in (('recommend.json', recommend), ('base-skills.json', base), ('weapon-essence.json', essence), ('recipes.json', recipes), ('enemies.json', enemies), ('gear-pieces.json', pieces)):
        with open(os.path.join(ROOT, 'records', name), 'w', encoding='utf8') as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
            f.write('\n')
    print(len(recommend['operators']), 'operators with recommendations;', len(base['operators']), 'with base skills')


if __name__ == '__main__':
    main()
