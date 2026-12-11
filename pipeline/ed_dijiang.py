"""Read Dijiang's cabin levels, upgrade costs, MFG Plans and Growth Plans from the client tables
and write records/dijiang.json.

Usage: python3 -I pipeline/ed_dijiang.py
Reads cache/third/ed/<commit>/ (the commit of ed_extract.py). Tables: SpaceshipControlCenterLvTable,
SpaceshipRoomLvTable, SpaceshipRoomTypeTable, SpaceshipEmptyRoomTable, SpaceshipBuildTypeTable,
SpaceshipManufacturingStationLvTable, SpaceshipManufactureFormulaTable, SpaceshipGrowCabinLvTable,
SpaceshipGrowCabinFormulaTable, SpaceshipGrowCabinSeedFormulaTable, SpaceshipGrowCabinFormulaShowingTypeTable,
SpaceshipGuestRoomClueLvTable,
SpaceshipConst, ItemTable and the text tables. All but SpaceshipControlCenterLvTable,
SpaceshipManufactureFormulaTable, SpaceshipRoomTypeTable, SpaceshipGuestRoomClueLvTable and
SpaceshipConst are fetched from raw.githubusercontent.com at that commit.

How the fields were read (each checked against Endfield Talos Wiki, page OMV Dijiang):
- A row of SpaceshipRoomLvTable is the cabin at that level: costItems is what building it (level 1)
  or upgrading to it costs; progressToCompare is the Control Nexus level it needs, and its
  conditionDesc says so in the game's words. The Control Nexus at level 1 costs nothing.
- stationMaxCount is how many operators the cabin holds at that level.
- totalProgress of a formula divided by the default produce rate of the room (100, SpaceshipConst)
  is the time in seconds at 100% efficiency (Elementary Combat Record: 92,000 / 100 = 920 s).
- machineCapacity is the MFG Load of the cabin; perCapacity the load one item takes.
- unlockPlantingField lists the growth slots a Growth Chamber level adds (1-3, 4-6, 7-9); the highest is the
  number of slots at that level.
- Clue Exchange: baseCreditReward credits, and extraCreditPerRole more for each friend who joins, up
  to maxCalcRoleCount friends (maxExtraCredit = their product).
- Empty cabins: room_a_* take type 999998 (MFG Cabin), room_b_* type 999997 (Growth Chamber);
  room_a_2 stands in construction_area_2, which the Control Nexus opens at level 3.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ed_extract import ROOT, names, table, term  # noqa: E402

ROOM = {0: 'control', 1: 'manufacturing', 2: 'growth', 5: 'reception'}
PREFIX = {'control': 'control_center', 'manufacturing': 'manufacturing_station', 'growth': 'grow_cabin',
          'reception': 'guest_room_clue_extension'}
KIND = {1: 'fungus', 2: 'plant', 3: 'mineral'}


def main():
    items = table('ItemTable')
    rtype, rlv = table('SpaceshipRoomTypeTable'), table('SpaceshipRoomLvTable')
    cc, mlv, glv = table('SpaceshipControlCenterLvTable'), table('SpaceshipManufacturingStationLvTable'), table('SpaceshipGrowCabinLvTable')
    clv = table('SpaceshipGuestRoomClueLvTable')
    mf, gf, sf = table('SpaceshipManufactureFormulaTable'), table('SpaceshipGrowCabinFormulaTable'), table('SpaceshipGrowCabinSeedFormulaTable')
    const, empty, build = table('SpaceshipConst'), table('SpaceshipEmptyRoomTable'), table('SpaceshipBuildTypeTable')
    assert const['defaultManufacturingStationProduceRate'] == const['defaultGrowCabinProduceRate'] == 100
    used = {}

    def item(i):
        used[i] = names(items[i]['name'])
        return i

    def cost(row):
        return [{'item': item(c['id']), 'count': c['count']} for c in rlv[row]['costItems']]

    def nexus_needed(row):
        r = rlv[row]
        if r['conditionType'] == 2147483647:
            return None
        assert r['conditionType'] == 5022 and r['parameter1']['valueStringList'] == ['E_SpaceshipRoomType_ControlCenter'], row
        return r['progressToCompare']

    def condition(row):
        return names(rlv[row]['conditionDesc'])

    # Which empty cabin takes which room, and in which section.
    built = {k: [t['type'] for t in v['typeList']] for k, v in build.items()}
    cabins = {}
    for e in empty.values():
        if e['areaType']:
            kind = ROOM[built[str(e['roomType'])][0]]
            cabins.setdefault(kind, []).append(e['areaType'])
    assert {k: sorted(v) for k, v in cabins.items()} == {'manufacturing': ['construction_area_1', 'construction_area_2'],
                                                        'growth': ['construction_area_1']}, cabins

    # The Control Nexus: what each level costs and opens.
    nexus = []
    for k in sorted(cc, key=int):
        c = cc[k]
        lv = c['level']
        row = f'control_center_level_{lv}'
        assert lv == 1 or nexus_needed(row) == lv - 1, row
        nexus.append({'level': lv, 'operators': c['stationMaxCount'], 'cost': cost(row),
                      'build': ROOM.get(c['unlockRoomType']),
                      'area': names(c['unlockAreaText']) if c['unlockArea'] else None,
                      'areaId': c['unlockArea'] or None,
                      'opens': names(c['roomDisplayLevel']) if c['roomDisplayLevel']['id'] else None})
    assert [n['level'] for n in nexus] == [1, 2, 3, 4, 5]
    assert {n['build'] for n in nexus} >= {'manufacturing', 'growth'}

    # Cabin levels.
    rooms = {}
    for kind, lvs in (('manufacturing', mlv), ('growth', glv), ('reception', clv)):
        rows = []
        for k in sorted(lvs, key=int):
            v = lvs[k]
            row = f"{PREFIX[kind]}_level_{v['level']}"
            need = nexus_needed(row)
            if need is None:
                # Level 1: the Nexus level that lets the cabin be built, from the Nexus table or the condition text.
                need = next((n['level'] for n in nexus if n['build'] == kind), None)
                if need is None:
                    need = 3
                    assert 'Lv.3' in condition(row)['en'] and 'main story' in condition(row)['en'], row
            else:
                assert f'Lv.{need}' in condition(row)['en'], row
            r = {'level': v['level'], 'nexus': need, 'operators': v['stationMaxCount'], 'cost': cost(row)}
            if kind == 'manufacturing':
                r.update(load=v['machineCapacity'], plans=v['unlockRecipe'])
            elif kind == 'growth':
                r.update(slots=max(v['unlockPlantingField']), plans=v['unlockRecipe'])
            else:
                assert v['maxExtraCredit'] == v['extraCreditPerRole'] * v['maxCalcRoleCount'], v
                r.update(base=v['baseCreditReward'], perFriend=v['extraCreditPerRole'], friends=v['maxCalcRoleCount'])
            rows.append(r)
        rooms[kind] = rows
    rooms['reception'][0]['story'] = True
    assert len(rooms['growth'][-1]['plans']) + sum(len(r['plans']) for r in rooms['growth'][:-1]) == len(gf)
    assert sum(len(r['plans']) for r in rooms['manufacturing']) == len(mf)

    # MFG Plans and Growth Plans.
    level_of = {p: r['level'] for kind in ('manufacturing', 'growth') for r in rooms[kind] for p in r['plans']}
    mfg = []
    for f in sorted(mf.values(), key=lambda f: f['sortId']):
        assert f['totalProgress'] % 100 == 0
        mfg.append({'id': f['id'], 'item': item(f['outcomeItemId']), 'load': f['perCapacity'],
                    'seconds': f['totalProgress'] // 100, 'level': level_of[f['id']],
                    'kind': {16: 'operator', 17: 'weapon'}[f['roomAttrType']]})
    grow = []
    for f in sorted(gf.values(), key=lambda f: (f['type'], f['level'], f['sortId'])):
        s = sf[f['seedFormulaId']]
        assert s['materialItemId'] == f['outcomeItemId'] and s['outcomeseedItemId'] == f['seedItemId'], f['id']
        assert f['seedItemCount'] == 1 and s['materialItemCount'] == 1 and f['totalProgress'] % 100 == 0, f['id']
        grow.append({'id': f['id'], 'item': item(f['outcomeItemId']), 'seed': item(f['seedItemId']),
                     'count': f['outcomeItemCount'], 'seeds': s['outcomeseedItemCount'],
                     'seconds': f['totalProgress'] // 100, 'level': level_of[f['id']], 'kind': KIND[f['type']]})

    terms = {t: term(t) for t in ('MFG Load', 'MFG Plan', 'Growth Plan', 'Clue Exchange', 'Operator EXP', 'Weapon EXP')}
    terms['kinds'] = {KIND[int(k)]: names(v['name']) for k, v in table('SpaceshipGrowCabinFormulaShowingTypeTable').items() if int(k) in KIND}
    terms['rooms'] = {ROOM[int(k)]: names(v['name']) for k, v in rtype.items() if int(k) in ROOM}
    rec = {'cabins': {k: len(v) for k, v in cabins.items()}, 'nexus': nexus, 'rooms': rooms,
           'mfg': mfg, 'grow': grow, 'items': dict(sorted(used.items())), 'terms': terms}
    with open(os.path.join(ROOT, 'records', 'dijiang.json'), 'w', encoding='utf8') as f:
        json.dump(rec, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('dijiang:', len(nexus), 'nexus levels,', len(mfg), 'MFG Plans,', len(grow), 'Growth Plans,', len(used), 'items')


if __name__ == '__main__':
    main()
