"""Read Sanity, the Protocol Spaces that cost it, Exploration Levels and the Severe Energy
Alluvium sites from the client tables and write records/sanity.json.

Usage: python3 -I pipeline/ed_sanity.py
Reads cache/third/ed/<commit>/ (the commit of ed_extract.py; the tables used here are byte for
byte the same at 3ac2c39, 2026-12-03) and records/weapon-essence.json. Tables: DungeonConst,
OriginiumStaminaCost, AdventureLevelTable, AdventureWorldLevelTable, DungeonTable,
DungeonSeriesTable, GameMechanicTable, GameMechanicConditionTable, RewardTable,
WorldEnergyPointGroupTable, WorldEnergyPointTable, GemTable, ItemTable and the text tables.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ed_extract import ROOT, SOURCE, names, table, term, text  # noqa: E402

# Stage series in the order the page lists them (DungeonSeriesTable ids).
SERIES = ['dung01_group_charbreak01', 'dung01_group_skill01', 'dung01_group_exp01', 'dung01_group_gold01',
          'dung01_group_wpexp01', 'dung01_group_wpbreak01']
ADVANCED = ['dung_group_ss02', 'dung_group_ss01', 'dung_group_ss03', 'dung_group_ss04', 'dung_group_ss05', 'dung_group_ss06']  # by the numeral in their names
RECRISIS = ['dung01_group_bossrush01', 'dung01_group_bossrush02', 'dung01_group_bossrush03',
            'dung02_group_bossrush01', 'dung02_group_bossrush02', 'dung02_group_bossrush03', 'dung02_group_bossrush04']
REGION = {'map01': 'valley', 'map02': 'wuling'}
TERMS = ['Sanity', 'Protocol Space', 'Exploration Level', 'Authority Level', 'Severe Energy Alluvium', 'Origeometry',
         'Sanity Usage Permit', 'Sanity Essence', 'Sanity Extractor', 'Operational EXP', 'RE-Crisis', 'Deep Dive Mode',
         'Valley Engraving Permit', 'Wuling Engraving Permit', 'Flawless Essence', 'Valley IV', 'Wuling', 'Transmute',
         'Crisis Drills', 'Essence Wishlist', 'Sanity Meds']


def main():
    items = table('ItemTable')
    used = set()

    def item(i):
        used.add(i)
        return i

    def bundle(rid):
        r = table_reward.get(rid)
        if not r:
            return None
        return {'fixed': [[item(b['id']), b['count']] for b in r['itemBundles']],
                'chance': [item(b['id']) for b in r['probItemBundles']]}

    table_reward = table('RewardTable')
    const = table('DungeonConst')
    caps, cap = [], const['initStaminaLimit']
    for v in sorted(table('AdventureLevelTable').values(), key=lambda v: v['level']):
        cap += v['raiseMaxStamina']
        caps.append([v['level'], cap])
    costs = table('OriginiumStaminaCost')
    sanity = {'regenSeconds': const['staminaRecoverDuration'], 'regenValue': const['staminaRecoverValue'], 'capByAuthority': caps,
              'restoreByOrigeometry': const['apRecoverValueByMoney'], 'origeometryCosts': [costs[k] for k in sorted(costs, key=int)],
              'permitPerSanity': const['staminaPerDoubleStaminaTicket'], 'essenceRestores': const['restoreStaminaInAnEmptyLunchBox'],
              'essenceMax': const['maxFullLunchBoxCount'], 'deepDiveLevel': const['hunterModeRequiredWorldLevel'],
              # Sanity a single Sanity Med restores (RecoverApItemTable, the Sanity Essence left out)
              'meds': sorted({v['apRecoverValue'] for k, v in table('RecoverApItemTable').items() if k != const['fullLunchBoxItemId']})}

    mech = table('GameMechanicTable')
    cond = table('GameMechanicConditionTable')
    dungeons = table('DungeonTable')
    series_t = table('DungeonSeriesTable')

    def unlock(did):
        el = None
        for cid in mech[did]['conditionIds']:
            c = cond[cid]
            if c['conditionType'] == 5270:     # Reach Exploration Level n to unlock
                assert text(c['desc'], 'en') == f"Reach Exploration Level {c['progressToCompare']} to unlock", cid
                el = c['progressToCompare']
            else:
                assert text(c['desc'], 'en') in ('Complete previous stage to unlock', ''), (cid, text(c['desc'], 'en'))
        return el

    def stage(did):
        d = dungeons[did]
        m = mech[did]
        out = {'id': did, 'name': names(d['dungeonName']), 'difficulty': m['difficulty'], 'sanity': d['costStamina'],
               'deepDive': d['hunterModeCostStamina'], 'level': d['recommendLv'], 'unlockEL': unlock(did)}
        if d['rewardId']:
            out['rewards'] = bundle(d['rewardId'])
            base, _, suffix = d['rewardId'].rpartition('_')
            if suffix in ('A', 'B'):
                other = base + '_' + ('B' if suffix == 'A' else 'A')
                out['otherSet'] = bundle(other)
                assert out['otherSet'], other
        if d['hunterModeRewardId']:
            out['deepDiveRewards'] = bundle(d['hunterModeRewardId'])
        if d['firstPassRewardId']:
            out['firstClear'] = bundle(d['firstPassRewardId'])
        return out

    def series(sid):
        s = series_t[sid]
        st = sorted((stage(did) for did in s['includeDungeonIds']), key=lambda x: x['difficulty'])
        return {'id': sid, 'name': names(s['name']), 'stages': st}

    groups = table('WorldEnergyPointGroupTable')
    points = table('WorldEnergyPointTable')
    gem = table('GemTable')
    sites, costs_by_el = [], {}
    for gid in sorted(groups, key=lambda g: int(g.rsplit('group', 1)[1])):
        g = groups[gid]
        pts = [points[m] for m in g['worldLevel2GameMechanicsIdMap'].values()]
        for p in pts:
            # Sanity and Operational EXP per claim; the recommended level differs by site below
            # Exploration Level 5 and is not kept.
            row = [p['costStamina'], p['regularItemCount'][0] if p['regularItemIds'] == ['item_adventureexp'] else 0]
            assert costs_by_el.setdefault(p['worldLevel'], row) == row, (gid, p['worldLevel'])
        severe = next(p for p in pts if p['costStamina'])
        assert {g2 for g2 in g['primAttrTermIds']} == {'gat_passive_attr_agi', 'gat_passive_attr_str', 'gat_passive_attr_will',
                                                       'gat_passive_attr_wisd', 'gat_passive_attr_main'}, gid
        sites.append({'id': gid, 'name': names(severe['gameName']), 'region': REGION[severe['levelId'][:5]],
                      'permit': item(g['gemCustomItemId']),
                      'secondary': [gem[t]['tagId'] for t in g['secAttrTermIds']],
                      'skill': [gem[t]['tagId'] for t in g['skillTermIds']]})
    severe_terms = names(next(p for p in points.values() if p['costStamina'])['gameName'])

    levels = []
    for v in sorted(table('AdventureWorldLevelTable').values(), key=lambda v: v['level']):
        levels.append({'level': v['level'], 'operatorCap': v['charMaxLv'], 'enemyLevel': v['monsterBaseLv'],
                       'authority': v['needAdventureLv'], 'alluvium': costs_by_el[v['level']]})

    essence = json.load(open(os.path.join(ROOT, 'records', 'weapon-essence.json'), encoding='utf8'))
    for s in sites:
        for t in s['secondary'] + s['skill']:
            assert t in essence['stats'], t

    out = {'source': SOURCE, 'sanity': sanity, 'terms': {t: term(t) for t in TERMS},
           'series': [series(s) for s in SERIES], 'advanced': [series(s) for s in ADVANCED], 'recrisis': [series(s) for s in RECRISIS],
           'explorationLevels': levels, 'alluvium': sites, 'severeExample': severe_terms}
    out['items'] = {i: names(items[i]['name']) for i in sorted(used)}
    with open(os.path.join(ROOT, 'records', 'sanity.json'), 'w', encoding='utf8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print(len(out['series']), 'Protocol Space series,', len(out['advanced']), 'Crisis Drills,', len(out['recrisis']), 'RE-Crisis,',
          len(sites), 'Severe Energy Alluvium sites,', len(out['items']), 'items')


if __name__ == '__main__':
    main()
