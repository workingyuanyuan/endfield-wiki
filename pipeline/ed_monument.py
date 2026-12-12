"""Read Umbral Monument, the high-difficulty combat mode, from the client tables and write records/monument.json.

Each series and its stages: the enemies of each stage and their level, the mechanics the game states for
each mode or difficulty, what opens each, and the first-clear rewards.

Usage: python3 -I pipeline/ed_monument.py
Reads cache/third/ed/<commit>/ (the commit of ed_extract.py).
Tables: DungeonSeriesTable (gameCategory dungeon_highdifficulty), DungeonTable, GameMechanicTable,
GameMechanicConditionTable, DungeonRaidTable, RewardTable, ItemTable, EnemyTable,
EnemyTemplateDisplayInfoTable, ActivityTable, DungeonTypeTable and the text tables.
Left out: the event that each version wraps round its new series (the ActivityTable entries
activity_high_difficulty_*, their missions and rewards), which is time-limited; the stages stay.
The version of each series is the one the version pages give from the update notes (VERSIONS).

Numbers behind three Triaggelos mechanics that the game's text leaves without one (BOSS_BUFFS), read from
the buff files of the same commit in cache/third/ed-boss/<commit>/Json/BuffData/ (a bounded list of named
files, fetched from raw.githubusercontent.com). How their codes were read: attributeType 1 and 2 are
Max HP and ATK (AttributeMetaTable icons icon_attribute_maxHp and icon_attribute_atk); attributeType 20
is Max Stagger (eny_0045_agtrinit has 280, the SHP that endfield.wiki.gg gives Triaggelos; common
enemies have 60); formulaItem 6 is a percentage of the base value (modifierType 6 of
chr_0023_antal_potential_4 is the "Max HP +10%" of Antal's fourth potential).
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ed_extract import COMMIT, ROOT, SOURCE, TEXT, table  # noqa: E402
from gametext import clean  # noqa: E402

# Words of the page, each the game's own text (text id).
TERMS = {
    'Umbral Monument': '-5555626586828048833',
    'Normal': '6420321892846646741',
    'Agony Mode': '5756547642367074054',
    'Difficulty': '7689240804724000042',
    '1st Clear Rewards': '-4485718388605894587',
    'Enemies': '-4416891272511267657',
}
# The version that added each series, and its number of stages, as the version pages give them
# (src/content/docs/versions/1-*.md, "Mode updates"; 1.0: in the game before 1.1).
VERSIONS = {
    'indie_group_h02': ('1.0', 3), 'indie_group_h01': ('1.0', 3), 'indie_group_h03': ('1.1', 3),
    'indie_group_h04': ('1.2', 6), 'indie_group_h05': ('1.3', 6), 'indie_group_h06': ('1.4', 4),
    'indie_group_h07': ('1.5', 4), 'indie_group_h08': ('1.6', 4), 'indie_group_h09': ('1.7', 1),
    'indie_group_h10': ('1.7', 1),
}
BUFFS = os.path.join(ROOT, 'cache', 'third', 'ed-boss', COMMIT, 'Json', 'BuffData')
BUFF_URL = f'https://github.com/rmxlinux/EndfieldData/blob/{COMMIT}/Json/BuffData/'
BOSS_BUFFS = {'indie_hard034': {'stagger': 'buff_eny_0045_agtrinit_poisebreak_hdg034',
                                'reform': 'buff_eny_0045_agtrinit_hdg034_changebuff',
                                'sapling': 'buff_eny_0045_agtrinit_hdg034_createtree'}}
# The line of the game's mechanics (English) that each number belongs to.
BOSS_LINES = {'stagger': 'Whenever Triaggelos is Staggered', 'reform': 'Whenever Triaggelos reconstitutes itself',
              'sapling': 'creates an Originium Sapling'}
UNLOCK_ACTIVITY = 'activity_high_difficulty_v1d7'  # its conditions: Authority Level 30 and the key mission
AUTHORITY_TYPE, CLEARED_TYPE = 5023, 5031  # GameMechanicConditionTable conditionType: Authority Level ≥, stage cleared


def text(ref, strip=True):
    key = str(ref['id']) if isinstance(ref, dict) else str(ref)
    out = {lang: clean(TEXT[lang].get(key, '')) for lang in TEXT}
    if strip:
        out = {lang: re.sub(r'\s*\n\s*', ' ' if lang in ('en', 'ko') else '', s) for lang, s in out.items()}
    assert all(out.values()), ref
    return out


def mechanics(ref):
    """The mechanics of a stage, one entry per line, its leading dash dropped."""
    full = text(ref, strip=False)
    lines = {lang: [re.sub(r'^-\s*', '', x.strip()) for x in s.split('\n') if x.strip()] for lang, s in full.items()}
    n = {len(v) for v in lines.values()}
    assert len(n) == 1, (ref, {k: len(v) for k, v in lines.items()})
    return [{lang: lines[lang][i] for lang in lines} for i in range(n.pop())]


def buff(name):
    with open(os.path.join(BUFFS, name + '.json'), encoding='utf8') as f:
        b = json.load(f)
    assert b['id'] == name, name
    mods = {}
    for m in b['attributeModifier']['attributeModifiers']:
        assert m['formulaItem'] == 6 and m['modifyAttributeType'] == 0 and not m['param']['useBlackboardKey'], (name, m)
        mods[m['attributeType']] = round(m['param']['value'], 4)
    return b, mods


def boss_numbers(stage_id, modes):
    """The numbers of BOSS_BUFFS for one stage, each with the first difficulty whose mechanics state it."""
    ids = BOSS_BUFFS[stage_id]
    out = {}
    for key, line in BOSS_LINES.items():
        has = [any(line in x['en'] for x in m['mechanics']) for m in modes]
        first = has.index(True)
        assert all(has[first:]), (key, has)
        out[key] = {'from': modes[first]['kind'], 'url': BUFF_URL + ids[key] + '.json'}
    b, mods = buff(ids['stagger'])  # ATK +10% at each Stagger, permanent (lifeType 1), stacking
    assert mods == {2: 0.1} and b['lifeType'] == 1 and b['stackingSettings']['maxStackCnt'] == 99, mods
    out['stagger']['atk'] = mods[2]
    b, mods = buff(ids['reform'])  # Max HP and Max Stagger +30% at each reconstitution, at most 2 stacks
    assert mods == {1: 0.3, 20: 0.3} and b['lifeType'] == 1, mods
    out['reform'].update(hp=mods[1], stagger=mods[20], max=b['stackingSettings']['maxStackCnt'])
    assert out['reform']['max'] == 2
    b, _ = buff(ids['sapling'])  # creating the Originium Sapling sets the Easy Tools cooldown (SetGeneralAbilityCd)
    (cd,) = [a['cdTime'] for e in b['buffEventAction'] for x in e['actions'] for a in x['actionData'] if 'cdTime' in a]
    assert not cd['useBlackboardKey'], cd
    cd = cd['value']
    out['sapling']['cooldown'] = cd
    assert cd == 18.0, cd
    return out


def main():
    series_t = table('DungeonSeriesTable')
    dungeons = table('DungeonTable')
    mech = table('GameMechanicTable')
    conds = table('GameMechanicConditionTable')
    raid = table('DungeonRaidTable')
    rewards = table('RewardTable')
    items = table('ItemTable')
    enemy_t = table('EnemyTable')
    display = table('EnemyTemplateDisplayInfoTable')
    assert text(table('DungeonTypeTable')['dungeon_highdifficulty']['enemyInfoTitle'])['en'] == 'Umbral Monument'
    names = {}

    def item(i):
        names[i] = text(items[i]['name'])
        return i

    def enemy(e):
        tpl = enemy_t[e]['templateId']
        names[tpl] = text(display[tpl]['name'])
        return tpl

    def reward(rid):
        return [{'id': item(b['id']), 'count': b['count']} for b in rewards[rid]['itemBundles']]

    def unlock(d):
        (c,) = mech[d]['conditionIds']
        c = conds[c]
        if c['conditionType'] == AUTHORITY_TYPE:
            assert c['progressToCompare'] == 30 and not c['parameter'], c
            return None
        assert c['conditionType'] == CLEARED_TYPE and c['progressToCompare'] == 1, c
        return {'after': c['parameter'][0]['valueStringList'][0], 'text': text(c['desc'])}

    def stage(d, kind):
        x = dungeons[d]
        assert x['costStamina'] == 0 and not x['rewardId'] and not x['extraRewardId'] and not mech[d]['rewardId'], d
        assert len(set(x['enemyLevels'])) == 1, d
        enemies = []
        for e in x['enemyIds']:
            tpl = enemy(e)
            if tpl not in enemies:
                enemies.append(tpl)
        return {'id': d, 'kind': kind, 'name': text(x['dungeonName']), 'level': x['enemyLevels'][0], 'recommend': x['recommendLv'],
                'enemies': enemies, 'mechanics': mechanics(x['featureDesc']), 'unlock': unlock(d),
                'reward': reward(x['firstPassRewardId'])}

    ours = {k: v for k, v in series_t.items() if v['gameCategory'] == 'dungeon_highdifficulty'}
    assert set(ours) == set(VERSIONS), sorted(set(ours) ^ set(VERSIONS))
    series = []
    for k, v in sorted(ours.items(), key=lambda kv: kv[1]['sortId']):
        ids = v['includeDungeonIds']
        version, n = VERSIONS[k]
        if all('_n' in d for d in ids):  # a special series: one stage in eight difficulties
            assert [d.rsplit('_n', 1)[1] for d in ids] == [str(i) for i in range(1, 9)], ids
            stages = [{'id': ids[0].rsplit('_n', 1)[0], 'modes': [stage(d, int(d.rsplit('_n', 1)[1])) for d in ids]}]
            if stages[0]['id'] in BOSS_BUFFS:
                stages[0]['numbers'] = boss_numbers(stages[0]['id'], stages[0]['modes'])
        else:  # Normal and Agony of each stage
            assert len(ids) % 2 == 0 and all(b == a + '_s' and raid[a]['RelatedLevel'] == b for a, b in zip(ids[::2], ids[1::2])), ids
            stages = [{'id': a, 'modes': [stage(a, 'normal'), stage(b, 'agony')]} for a, b in zip(ids[::2], ids[1::2])]
            for s in stages:
                assert s['modes'][0]['unlock'] is None and s['modes'][1]['unlock']['after'] == s['id'], s['id']
        assert len(stages) == n, (k, len(stages), n)
        series.append({'id': k, 'name': text(v['name']), 'version': version, 'stages': stages})
    # The two series of Despot Weaponized share their name: one series of the page.
    merged = []
    for s in series:
        if merged and merged[-1]['name'] == s['name']:
            assert merged[-1]['version'] == s['version']
            merged[-1]['stages'] += s['stages']
            merged[-1]['ids'].append(s['id'])
        else:
            merged.append({**s, 'ids': [s['id']]})
            del merged[-1]['id']
    activity = table('ActivityTable')[UNLOCK_ACTIVITY]
    (cond,) = [c for c in activity['conditions'] if c['conditionType'] == 18]
    assert cond['parameters'][0]['valueStringList'] == ['a1m4_q#UnlockDungeon'], cond
    out = {'source': SOURCE, 'commit': COMMIT, 'terms': {en: text(key) for en, key in TERMS.items()},
           'unlock': text(cond['desc']), 'series': merged, 'names': dict(sorted(names.items()))}
    json.dump(out, open(os.path.join(ROOT, 'records', 'monument.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    n_stages = sum(len(s['stages']) for s in merged)
    print(f"Umbral Monument: {len(merged)} series, {n_stages} stages, "
          f"{sum(len(st['modes']) for s in merged for st in s['stages'])} stage entries, {len(names)} names")


if __name__ == '__main__':
    main()
