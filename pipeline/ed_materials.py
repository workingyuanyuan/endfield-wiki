"""Read the progression and rare materials, where the game says each comes from, and what
operators and weapons spend them on, from the client tables; write records/materials.json.

Usage: python3 -I pipeline/ed_materials.py
Reads cache/third/ed/<commit>/ (the commit of ed_extract.py) and records/operators/,
records/weapons.json. Tables: WikiEntryTable, ItemTable, SystemJumpTable, CharGrowthTable,
WeaponBasicTable, WeaponBreakThroughTemplateTable, ExpItemDataMap, WeaponExpItemTable, GemConst,
ItemTypeTable and the text tables.
"""
import glob
import json
import os
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ed_extract import ROOT, SOURCE, names, table, term  # noqa: E402

GROUPS = {'progression': 'wiki_group_item_special', 'rare': 'wiki_group_item_nurturance'}
# Obtain ways left out: the Protocol Pass, events and the pass's selection crates are
# time-limited (AGENTS.md); an item whose only ways are these is left out.
TIMED = ('item_obtain_bp', 'item_obtain_bp_pay', 'item_obtain_activity', 'item_obtain_case_bp_selfselect_')
SKILL_SLOT = {0: 'basic', 1: 'battle', 2: 'ultimate', 3: 'combo'}   # skillGroupType
GOLD = 'item_gold'
TERMS = ['Progression Materials', 'Rare Materials', 'Basic Attack', 'Battle Skill', 'Combo Skill', 'Ultimate', 'Essence Etching',
         'Growth Chamber', 'Mastery', 'Promotion I', 'Promotion II', 'Promotion III', 'Promotion IV', 'Tune', 'Transmute',
         'Severe Energy Alluvium', 'Operator EXP', 'Weapon EXP', 'Seed', 'Valley IV', 'Wuling']


def main():
    items = table('ItemTable')
    jump = table('SystemJumpTable')
    entries = table('WikiEntryTable')

    def obtain(iid):
        out, seen = [], set()
        for w in items[iid]['obtainWayIds']:
            if w.startswith(TIMED) or w == 'item_obtain_bp':
                continue
            n = names(jump[w]['desc'])
            if n['en'] not in seen:
                seen.add(n['en'])
                out.append({'way': w, 'name': n})
        return out

    mats = {}
    for group, gid in GROUPS.items():
        for e in entries[gid]['list']:
            iid = e[len('wiki_'):]
            it = items[iid]
            ways = obtain(iid)
            if not ways:
                continue
            mats[iid] = {'group': group, 'name': names(it['name']), 'rarity': it['rarity'], 'obtain': ways}
    # A seed (mycelia, tuber, seed cluster) belongs to its plant: plant_<kind>_<a>_<b> and plant_<kind>_seed_<a>_<b>.
    for iid in list(mats):
        if '_seed_' in iid:
            plant = iid.replace('_seed_', '_')
            assert plant in mats, iid
            mats[plant]['seed'] = iid
    exp = table('ExpItemDataMap')
    for iid, v in exp.items():
        mats[iid]['exp'] = {'kind': 'operator' if v['expType'] == 0 else 'operator-61', 'value': v['expGain']}
    for v in table('WeaponExpItemTable').values():
        if v['expItemId']:
            mats[v['expItemId']]['exp'] = {'kind': 'weapon', 'value': v['itemExp']}
    gem = table('GemConst')['gemEnhancementItemId']

    growth = table('CharGrowthTable')
    # uses[item][kind][stage] = set of operators or weapons; kind: promotion, skill (level), node, tuning
    uses = defaultdict(lambda: defaultdict(lambda: defaultdict(set)))
    ops = []
    for path in sorted(glob.glob(os.path.join(ROOT, 'records', 'operators', '*.json'))):
        rec = json.load(open(path, encoding='utf8'))
        g = growth[rec['gameId']]
        slot = {k: SKILL_SLOT[v['skillGroupType']] for k, v in g['skillGroupMap'].items()}
        total = Counter()
        breaks = sorted((n for n in g['charBreakCostMap'].values() if n['nodeType'] == 1), key=lambda n: n['breakStage'])
        for n in g['charBreakCostMap'].values():
            for b in n['requiredItem']:
                total[b['id']] += b['count']
                if n['nodeType'] == 1:
                    uses[b['id']]['promotion'][n['breakStage']].add(rec['slug'])
        mastery = defaultdict(list)     # rare material -> skill slots
        plants = set()
        for s in g['skillLevelUp']:
            total[GOLD] += s['goldCost']
            for b in s['itemBundle']:
                total[b['id']] += b['count']
                uses[b['id']]['skill'][s['level']].add(rec['slug'])
            if s['level'] == 12:
                rare = [b['id'] for b in s['itemBundle'] if b['id'].startswith('item_char_skill_specialize_')]
                assert len(rare) == 1, (rec['slug'], s)
                mastery[rare[0]].append(slot[s['skillGroupId']])
                plants |= {b['id'] for b in s['itemBundle'] if b['id'].startswith('item_plant_')}
        for k, n in g['talentNodeMap'].items():
            if k not in g['charBreakCostMap']:
                for b in n['requiredItem']:
                    total[b['id']] += b['count']
                    uses[b['id']]['node'][0].add(rec['slug'])
        assert len(plants) == 1 and len(mastery) == 2, rec['slug']
        p4 = [[b['id'], b['count']] for b in breaks[3]['requiredItem'] if b['id'].startswith(('item_char_skill_specialize_', 'item_plant_'))]
        assert len(p4) == 2, rec['slug']
        ops.append({'slug': rec['slug'], 'rarity': rec['rarity'], 'promotion4': p4,
                    'mastery': [[i, total_of_mastery(g, i), sorted(v, key=list(SKILL_SLOT.values()).index)] for i, v in mastery.items()],
                    'masteryPlant': [next(iter(plants)), sum(b['count'] for s in g['skillLevelUp'] for b in s['itemBundle'] if b['id'] in plants and s['level'] >= 10)],
                    'total': sorted(([i, n] for i, n in total.items()), key=lambda x: x[0])})

    basic = table('WeaponBasicTable')
    tpl = table('WeaponBreakThroughTemplateTable')
    weapons = json.load(open(os.path.join(ROOT, 'records', 'weapons.json'), encoding='utf8'))
    shared, fourth = {}, defaultdict(list)
    ids = {w['id'] for w in weapons}
    # wpn_sword_0021_ink is a second model of wpn_sword_0021: one weapon (build_lists.py)
    weapons = [w for w in weapons if not any(w['id'].startswith(i + '_') for i in ids)]
    for w in weapons:
        b = basic[w['id']]
        for st in tpl[b['breakthroughTemplateId']]['list']:
            lv = st['breakthroughShowLv']
            if not lv:
                continue
            bundle = [[x['id'], x['count']] for x in st['breakItemList'] if x['count']]
            for i, _ in bundle:
                uses[i]['tuning'][lv].add(w['id'])
            if lv < 4:
                key = json.dumps([bundle, st['breakthroughGold'], st['breakthroughLv']])
                assert shared.setdefault(lv, key) == key, (w['id'], lv)
            else:
                fourth[json.dumps([sorted(bundle), st['breakthroughGold']])].append(w['id'])
    tuning = {'shared': [dict(zip(('items', 'gold', 'fromLevel'), json.loads(shared[lv])), stage=lv) for lv in sorted(shared)],
              'fourth': [{'items': json.loads(k)[0], 'gold': json.loads(k)[1], 'weapons': v} for k, v in fourth.items()]}
    for iid, u in uses.items():
        if iid in mats:
            mats[iid]['uses'] = {k: {str(st): len(who) for st, who in sorted(v.items())} for k, v in u.items()}
    mats[gem]['etching'] = True
    out = {'source': SOURCE, 'materials': mats, 'operators': ops, 'tuning': tuning, 'weaponCount': len(weapons),
           'gold': names(items[GOLD]['name']), 'terms': {t: term(t) for t in TERMS},
           'seedType': names(table('ItemTypeTable')[str(items[next(i for i in mats if '_seed_' in i)]['type'])]['name'])}
    json.dump(out, open(os.path.join(ROOT, 'records', 'materials.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(f"{len(mats)} materials, {len(ops)} operators, {len(fourth)} Tuning IV bundles over {sum(map(len, fourth.values()))} weapons")


def total_of_mastery(g, rare):
    return sum(b['count'] for s in g['skillLevelUp'] for b in s['itemBundle'] if b['id'] == rare and s['level'] >= 10)


if __name__ == '__main__':
    main()
