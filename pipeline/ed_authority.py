"""Read Authority Levels, their rewards, the Operational Manual and the rules of the Exploration
Level from the client tables and write records/authority.json.

Usage: python3 -I pipeline/ed_authority.py
Reads cache/third/ed/<commit>/ (the commit of ed_extract.py). Tables: AdventureLevelTable,
DungeonConst, RewardTable, EquipFormulaTable, AdventureTaskTable, AdventureBookStageRewardTable,
AdventureWorldLevelTable, ItemTable, ItemTypeTable and the text tables. The Exploration Level
rows themselves are in records/sanity.json (ed_sanity.py).
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ed_extract import ROOT, SOURCE, TEXT, names, table, term  # noqa: E402

EXP = 'item_adventureexp'
TERMS = ['Authority Level', 'Exploration Level', 'Operational EXP', 'Operational Manual', 'Oroberyl', 'Sanity',
         'Protocol Space', 'Severe Energy Alluvium', 'Valley IV', 'Wuling']
# Authority Level of a gear template (EquipFormulaTable unlockType 1: unlockValue is the level)
BY_AUTHORITY = 1


def ui(key, lang='en'):
    t = table('TextTable')[key]
    return TEXT[lang].get(str(t['id']), '')


def main():
    items = table('ItemTable')
    types = table('ItemTypeTable')
    rewards = table('RewardTable')
    used = set()

    def bundle(rid):
        out = [[b['id'], b['count']] for b in rewards[rid]['itemBundles']]
        assert not rewards[rid]['probItemBundles'], rid
        used.update(i for i, _ in out)
        return out

    # Authority Levels: levelUpExp is the Operational EXP in all at which the level is reached.
    const = table('DungeonConst')
    cap = const['initStaminaLimit']
    levels, prev = [], 0
    for v in sorted(table('AdventureLevelTable').values(), key=lambda v: v['level']):
        cap += v['raiseMaxStamina']
        assert v['levelUpExp'] >= prev, v
        row = {'level': v['level'], 'exp': v['levelUpExp'] - prev, 'total': v['levelUpExp'], 'sanityCap': cap,
               'rewards': bundle(v['rewardId']) if v['rewardId'] else []}
        prev = v['levelUpExp']
        levels.append(row)
    assert [x['level'] for x in levels] == list(range(1, len(levels) + 1))

    # Every gear template that a level gives is the one EquipFormulaTable unlocks at that level, and back.
    formulas = table('EquipFormulaTable')
    by_level = {}
    for fid, f in formulas.items():
        if f['unlockType'] == BY_AUTHORITY:
            by_level.setdefault(f['unlockValue'], set()).add(fid)
    given = {x['level']: {i for i, _ in x['rewards'] if i.startswith('item_formu_')} for x in levels}
    given = {k: v for k, v in given.items() if v}
    assert given == by_level, set(given) ^ set(by_level)
    templates = sum(map(len, by_level.values()))

    # Operational Manual: stages of tasks; tasks with belongingGroup 1 and 2 are the Valley IV
    # and Wuling forms of one slot (the same id, the second with _map_02).
    tasks = table('AdventureTaskTable')
    manual = []
    for s in sorted(table('AdventureBookStageRewardTable').values(), key=lambda s: s['adventureBookStage']):
        ts = []
        for tid in s['taskIds']:
            t = tasks[tid]
            assert t['adventureBookStage'] == s['adventureBookStage'] and t['taskType'] == 2, tid
            exp = sum(b['count'] for b in rewards[t['rewardId']]['itemBundles'] if b['id'] == EXP)   # the other items are not on the page
            if t['belongingGroup'] == 2:
                base = tid[:-len('_map_02')]
                assert tid.endswith('_map_02') and tasks[base]['belongingGroup'] == 1, tid
            ts.append({'id': tid, 'region': {0: None, 1: 'valley', 2: 'wuling'}[t['belongingGroup']], 'exp': exp})
        manual.append({'stage': s['adventureBookStage'], 'tasks': ts, 'reward': bundle(s['rewardId'])})
    in_stages = {t['id'] for s in manual for t in s['tasks']}
    rest = {k for k in tasks if k not in in_stages}
    assert all(tasks[k]['taskType'] == 1 for k in rest), rest   # the daily tasks, which give Activity Points

    # Exploration Level: what each level up changes, and the rules of lowering it, read from
    # the game's own text and checked here, so that a change of the rule stops the build.
    effects = {}
    for v in table('AdventureWorldLevelTable').values():
        effects[v['level']] = sorted(int(re.fullmatch(r'ui_worldlevel_effect_(\d+)', k).group(1)) for k in v['levelUpTipTextIds'])
    des1, des2 = ui('ui_worldlevel_des_1'), ui('ui_worldlevel_des_2')
    assert 'After reaching Exploration Level 3, the next level up will also require the completion of a trial.' in des1, des1
    assert 'After reaching Exploration Level 2, you can manually lower Exploration Level.' in des2, des2
    assert 'you must wait 24 hours to lower it again' in des2 and 'operators whose levels already exceed the level cap will not be affected' in des2, des2
    assert 'you can restore it at any time' in des2, des2
    assert ui('ui_worldlevel_effect_5') == 'Availability Limit and Daily Regrowth of Certain Rare Gatherables/Minerals: Increased'
    assert ui('ui_worldlevel_effect_3') == 'Enemy Level in Various Areas: Increased'
    exploration = {'trialFrom': 3, 'lowerFrom': 2, 'lowerWaitHours': 24, 'levelUpEffects': effects,
                   'gatherablesUp': 5, 'enemiesUp': 3}

    out = {'source': SOURCE, 'levels': levels, 'templates': templates, 'manual': manual, 'exploration': exploration,
           'items': {i: names(items[i]['name']) for i in sorted(used)},
           'itemType': {i: names(types[str(items[i]['type'])]['name']) for i in sorted(used)},
           'terms': {t: term(t) for t in TERMS}}
    json.dump(out, open(os.path.join(ROOT, 'records', 'authority.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(f"{len(levels)} Authority Levels to {levels[-1]['total']:,} Operational EXP, {templates} gear templates, "
          f"{len(manual)} Operational Manual stages")


if __name__ == '__main__':
    main()
