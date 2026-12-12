"""Count the collectibles of each open-world area from the game data and write records/collectibles.json:
for every area of Valley IV and Wuling, how many Aurylene, Crates, Gear Template Crates, Talosite,
Protocol Dataloggers, Delta Bots and Repair Logic it holds, the supply boxes the map shows as crates,
and the collecting medals of the Path of Glory with the total each asks for.

Usage: python3 -I pipeline/ed_collectibles.py
Reads (none of it is committed):
- cache/third/ed/<commit>/ (the commit of ed_extract.py): CollectionLabelTable, MapMarkTempTable,
  LevelDescTable, MapIdTable, TextTable (the Supply Crate's name) and the text tables; records/glory.json (ed_glory.py) for the medals;
- cache/third/ed-lsd/Json/ at the same commit (a sparse checkout): GameplayConfig/LevelMapMark.json,
  GameplayConfig/LevelShortIdTable.json and LevelData/<scene>/ of every scene in AREAS. Add them with
  git -C cache/third/ed-lsd sparse-checkout add '/Json/LevelData/map0*/' '/Json/LevelData/indie_dg007/'
  '/Json/LevelData/indie_dg016/' '/Json/GameplayConfig/LevelMapMark.json' '/Json/GameplayConfig/LevelShortIdTable.json'

How an object is counted: it is an interactive of the level data whose prefab is in one of the game's
collection groups (CollectionLabelTable) and the map marks it (LevelMapMark). An object counts once
however many marks it has, in the scene whose data places it. Objects that only a mission's level data
places and the map does not mark (5 Delta Bots of the Valley IV main missions) are not counted.
The scene of a map mark is the number of its group key divided by 10^8, as GameplayConfig/LevelShortIdTable.json gives it.
Checked here, so that a change stops the script: every total of a collecting medal equals the sum of
its areas. Left out: Valley's Aberrants (dung01_wrdg001, the Etchspace Salvage zone), whose crates
come with each run, and the TP Points and salvageable balloons, which no medal counts.
pnpm upstream watches the TableCfg tables named here; it does not watch Json/ (the map marks, the level data).
"""
import glob
import json
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ed_extract import COMMIT, ROOT, SOURCE, TEXT, table  # noqa: E402

JSON = os.path.join(ROOT, 'cache', 'third', 'ed-lsd', 'Json')
# The collection groups counted, in the page's order, with the map mark that shows each.
KINDS = [('CoinCommon', 'mark_detector_coin'), ('TrchestCommon', 'mark_detector_treasur_chest'),
         ('TrchestEquip', 'mark_equip_formula_chest'), ('StarCommon', 'mark_detector_star'),
         ('BlackboxEntry', 'mark_dg_blackbox'), ('FixableRobot', 'mark_p_fixablerobot'), ('PuzzlePiece', 'mark_p_pazzle')]
# Crates of these prefabs carry the crate mark but are in no collection group, and no medal counts them.
SUPPLY = re.compile(r'^int_trchest_supplybox(_\d+)?$')
# The areas in order: region (MapIdTable) and scenes (LevelDescTable). Marker Stone Interiors and
# Suiming are scenes of their own inside Wuling; the Wuling medals name them among its areas.
AREAS = [('map01', ['map01_lv001', 'map01_lv002', 'map01_lv003', 'map01_lv005', 'map01_lv006', 'map01_lv007']),
         ('map02', ['map02_lv001', 'map02_lv002', 'map02_lv003', 'map02_lv004', 'indie_dg007', 'map02_lv005', 'map02_lv006',
                    'map02_lv007', 'map02_lv008', 'map02_lv009', 'map02_lv010', 'map02_lv011', 'indie_dg016'])]
LEFT_OUT = {'dung01_wrdg001', 'base01_lv001', 'indie_dg005'}
# The collecting medals (AchievementTable ids): the group they count and the areas, by the English
# condition of the medal's highest level or its Trim (records/glory.json).
MEDALS = {
    'achv_adv_tundra_box': 'TrchestCommon', 'achv_adv_wuling_box_1': 'TrchestCommon', 'achv_adv_wuling_box_2': 'TrchestCommon',
    'achv_adv_wuling_box_3': 'TrchestCommon', 'achv_adv_wuling_minimap_1': 'TrchestCommon', 'achv_adv_wuling_box_4': 'TrchestCommon',
    'achv_adv_wuling_box_5': 'TrchestCommon',
}
COIN_MEDAL = re.compile(r'gather (\d+) Aurylenes|Gather (\d+) Aurylenes')
ROBOT_MEDAL = re.compile(r'repair (\d+) Delta [Rr]obots')
CRATE_MEDAL = re.compile(r'open (\d+) (?:storage )?crates', re.I)


def text_of(ref):
    out = {lang: TEXT[lang].get(str(ref['id']), '') for lang in TEXT}
    assert all(out.values()), ref
    return out


def load(rel):
    path = os.path.join(JSON, rel)
    if not os.path.exists(path):
        sys.exit(f'missing {path}: add it to the sparse checkout (see this script\'s header)')
    return json.load(open(path, encoding='utf8'))


def main():
    labels = table('CollectionLabelTable')
    group_of = {p['prefabId']: g for g, v in labels.items() for p in v['list']}
    marks_t, levels, maps = table('MapMarkTempTable'), table('LevelDescTable'), table('MapIdTable')
    scene_of_num = {}
    for scene, v in load('GameplayConfig/LevelShortIdTable.json').items():
        for i in v['ids']:
            scene_of_num[int(i) // 10 ** 8] = scene
    marked = defaultdict(set)  # entity id -> scenes of its marks
    templates = {}
    for key, ms in load('GameplayConfig/LevelMapMark.json').items():
        scene = scene_of_num.get(int(key) // 10 ** 8)
        for m in ms:
            b = m['basicData']
            marked[b['markInstId']].add(scene)
            templates.setdefault(b['markInstId'], set()).add(b['templateId'])
    scenes = [s for _, ss in AREAS for s in ss]
    counts, supply = {s: Counter() for s in scenes}, Counter()
    seen = set()
    for scene in scenes:
        files = sorted(glob.glob(os.path.join(JSON, 'LevelData', scene, '*.json')))
        assert files, f'no level data for {scene}: add it to the sparse checkout (see this script\'s header)'
        for f in files:
            data = json.load(open(f, encoding='utf8'))
            for sec in ('interactives', 'autoSpawnedInteractives'):
                for e in data.get(sec) or []:
                    if not isinstance(e, dict) or 'levelLogicId' not in e:
                        continue
                    eid, prefab = str(e['levelLogicId']), e.get('entityDataIdKey', '')
                    if eid in seen or eid not in marked:
                        continue
                    group = group_of.get(prefab)
                    if group is None and not SUPPLY.match(prefab):
                        continue
                    seen.add(eid)
                    assert marked[eid] == {scene}, (eid, marked[eid], scene)
                    if group is None:
                        assert 'mark_detector_treasur_chest' in templates[eid], eid
                        supply[scene] += 1
                    else:
                        counts[scene][group] += 1
    # Every marked object of a counted group lies in a counted scene or in one left out on purpose.
    for eid, ss in marked.items():
        if eid not in seen and templates[eid] & {m for _, m in KINDS}:
            assert ss & LEFT_OUT or None in ss, (eid, ss, templates[eid])

    regions = []
    for map_id, ss in AREAS:
        areas = [{'id': s, 'name': text_of(levels[s]['showName']), 'counts': {g: counts[s][g] for g, _ in KINDS}} for s in ss]
        regions.append({'id': map_id, 'name': text_of(maps[map_id]['showName']), 'areas': areas})
    name_of = {a['name']['en']: a['id'] for r in regions for a in r['areas']}

    glory = json.load(open(os.path.join(ROOT, 'records', 'glory.json'), encoding='utf8'))
    medals = []
    for m in glory['medals']:
        conds = [c for lv in m['levels'] for c in lv['conditions']] + m.get('trim', [])
        for c in conds[-1:]:
            en = c['en']
            for rx, group in ((CRATE_MEDAL, 'TrchestCommon'), (COIN_MEDAL, 'CoinCommon'), (ROBOT_MEDAL, 'FixableRobot')):
                hit = rx.search(en)
                if not hit:
                    continue
                if group == 'TrchestCommon':
                    assert MEDALS.get(m['id']) == group, m['id']
                want = int(next(g for g in hit.groups() if g))
                if 'Valley IV' in en:
                    where = list(AREAS[0][1])
                else:
                    # Longest names first, each taken out once found ("Marker Stone Interiors" holds "Marker Stone").
                    rest, where = en, set()
                    for n in sorted(name_of, key=len, reverse=True):
                        if n in rest:
                            where.add(name_of[n])
                            rest = rest.replace(n, '')
                    where = [s for s in scenes if s in where]
                assert where, en
                got = sum(counts[s][group] for s in where)
                assert got == want, (m['id'], en, want, got, where)
                medals.append({'id': m['id'], 'name': m['name'], 'group': group, 'areas': where, 'count': want, 'condition': c})
    assert {k for k in MEDALS} <= {m['id'] for m in medals}

    kinds = []
    for g, mark in KINDS:
        kinds.append({'id': g, 'mark': mark, 'name': text_of(marks_t[mark]['name'])})
    supply_name = text_of(table('TextTable')['guide_text_trchest_supplybox_title'])
    out = {'source': SOURCE, 'commit': COMMIT, 'kinds': kinds, 'regions': regions,
           'supply': {'name': supply_name, 'areas': {s: n for s, n in supply.items() if n}}, 'medals': medals}
    json.dump(out, open(os.path.join(ROOT, 'records', 'collectibles.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    tot = Counter()
    for s in scenes:
        tot.update(counts[s])
    print(f"{len(scenes)} areas; " + ', '.join(f"{k['name']['en']} {tot[k['id']]}" for k in kinds)
          + f"; supply boxes {sum(supply.values())}; {len(medals)} medals agree")


if __name__ == '__main__':
    main()
