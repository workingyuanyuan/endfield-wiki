"""Read Trial of Swordmancy and Typhoeus's Archery Range, the two Wuling facilities that are played as
modes, from the client tables and write records/trials.json.

Trial of Swordmancy: the Trial Arena's levels (cost, Regional Development Metric, Wuling Stock Bills for
each Battle Point total, Rewards Doubling per day), the rules of a trial and the Dataplates of its 7
decks. Typhoeus's Archery Range: its levels and how each is reached, the arrow chips, the Simulation
stages with their targets and first-clear rewards, and the Daily Exercise stages.

Usage: python3 -I pipeline/ed_trials.py
Reads cache/third/ed/<commit>/ (the commit of ed_extract.py) and records/enemies.json (ed_extract.py).
Tables: SimulationTrainingConst, SimulationTrainingLevelTable, SimulationTrainingCardTable,
SimulationTrainingCardPoolTable, TyphoeaArcheryLevelTable, TyphoeaArcheryChipTable,
TyphoeaArcherySimulateTrainTable, TyphoeaArcherySimulateTrainGroupTable, TyphoeaArcheryDailyTrainTable,
DungeonTable, EnemyTemplateDisplayInfoTable, RewardTable, ItemTable, WikiTutorialPageTable,
InstructionBook and the text tables.
Left out: the time-limited missions of both modes (Trial Algorithmics, the limited Trial of the Bow),
the Arena of Games event (GambleBattle tables), and the stage mechanics of the Daily Exercises, which
no table read here ties to a day.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ed_extract import ROOT, SOURCE, TEXT, table  # noqa: E402
from gametext import clean  # noqa: E402

# Words of the pages, each the game's own text (text id).
TERMS = {
    'Trial of Swordmancy': '-9051882637460648128',
    'Trial Arena': '-7022674940420870290',
    'Rewards Doubling': '3713125650695456378',
    'Abandon': '8024999591402268196',
    'Free Trial Mode': '-8332688375679251153',
    'Data Overflow': '-5900674886527257271',
    'Trial Rewards': '1274308437781100067',
    'Wuling Stock Bill': '6604187044062776214',
    'Regional Development Metric': '4655715809647990083',
    'Deep Vaulted Steel': '-3833532378882861746',
    'Activate Trial Arena': '-3627064626062931606',
    "Typhoeus's Archery Range": '-8917989581885830981',
    'Arrow Chip': '617788889603045153',
    'Simulation': '4175787633578293187',
    'Daily Exercise': '3034094432901396682',
    'Set Chip': '3430357502545837303',
    '1st Clear Rewards': '-4485718388605894587',
    'A Winter Dream Fogged Deep in the Woods': '-6754815498652994815',
}
# The rules as the game states them (text id or tutorial page: parts of its English text).
RULES = {
    'wiki_tut_sys_simulation_training_1': ['drawing <@gd.key>Dataplates</>', 'sum of the Battle Points'],
    'wiki_tut_sys_simulation_training_2': ['Spend <@gd.key>stock bills</> to activate the Trial Arena',
                                           'Using up daily rewarded trials activates Free Trial Mode'],
    '-5431914193002255787': ['Completing 3 rewarded trials in the same day', 'gives no trial rewards',
                             'enemy drops in the Trial of Swordmancy will be greatly reduced', 'reset on the following day'],
    '4259131301062188532': ['before making the third draw', 'double the Trial rewards',
                            '<@gd.key>3</> Abandon attempts per day', '<@gd.key>deduct a Rewarded Trial attempt instead</>'],
    '-1948899192342343356': ['after drawing at least 1 Dataplate'],
    '3610613382854042316': ['operations level 2 adds the <@gd.key>Rewards Doubling</>'],
    '-4905245075050480791': ['Dataplates with 1 to 5 Battle Points'],
    '-5796481421802601547': ['resets once every 3 days', 'changes the size of the Dataplate deck and the enemy types'],
    '-1425999172583082116': ['total Battle Points go over 10'],
    '-7390513984418424207': ['Total Battle Points reset to ZERO; no trial rewards'],
    '-8508735607291607377': ['increases the levels of enemies on the Dataplates drawn'],
    '-8691529010349462889': ['Progress in [Trial of Swordmancy] to level up Arena'],
    '6104625986890994461': ['In the side mission [Trial of Swordmancy], complete the objective [Activate Trial Arena]',
                            'Complete the side mission [Deep Vaulted Steel] to unlock the mission [Trial of Swordmancy]'],
    'wiki_tut_sys_archery_training_1': ['complete Basic Training stages to unlock various <@gd.key>arrow chips</>',
                                        '<@gd.key>Advanced Training</> and <@gd.key>Daily Exercise</>'],
    'wiki_tut_sys_archery_training_2': ['Spend <@gd.key>stock bills</> to unlock and <@gd.key>level up</>'],
    '3244245102491326850': ['Complete side mission [A Winter Dream Fogged Deep in the Woods]',
                            '"Daily Exercise" goal statuses refresh every day'],
    '-8163439648795607173': ['first-time rewards for completing various training and exercise stages can still be earned'],
    '-6308464781317627606': ['Only up to 2 chips can be set'],
}
DECKS = 7
# The terms each page's body shows (the titles come from the terms too but are not in the body).
PAGE_TERMS = {
    'trial-of-swordmancy': ['Trial of Swordmancy', 'Trial Arena', 'Rewards Doubling', 'Abandon', 'Free Trial Mode',
                            'Trial Rewards', 'Wuling Stock Bill', 'Regional Development Metric', 'Deep Vaulted Steel', 'Activate Trial Arena'],
    'archery-range': ['Arrow Chip', 'Simulation', 'Daily Exercise', 'Set Chip', '1st Clear Rewards', 'Wuling Stock Bill',
                      'Regional Development Metric'],
}


def text(ref):
    key = str(ref['id']) if isinstance(ref, dict) else str(ref)
    out = {lang: re.sub(r'\s*\n\s*', ' ' if lang in ('en', 'ko') else '', clean(TEXT[lang].get(key, ''))) for lang in TEXT}
    assert all(out.values()), ref
    return out


def main():
    tut = table('WikiTutorialPageTable')
    book = json.dumps(table('InstructionBook'))
    for key, parts in RULES.items():
        if key.startswith('wiki_tut'):
            t = TEXT['en'][str(tut[key]['content']['id'])]
        else:
            assert f'"id": {key}' in book or key in TEXT['en'], key
            t = TEXT['en'][key]
        for p in parts:
            assert p in t, (key, p, t)
    items = table('ItemTable')
    rewards = table('RewardTable')
    names = {}

    def item(i):
        names[i] = text(items[i]['name'])
        return i

    def reward(rid):
        return [{'id': item(b['id']), 'count': b['count']} for b in rewards[rid]['itemBundles']]

    # Trial of Swordmancy
    const = table('SimulationTrainingConst')
    assert (const['drawLimit'], const['playTimesLimit'], const['foldLimit'], const['rotationInterval']) == (5, 3, 3, 3), const
    assert len(const['cardPoolOrder']) == DECKS, const
    levels = []
    for k, v in sorted(table('SimulationTrainingLevelTable').items(), key=lambda kv: int(kv[0])):
        assert len(v['pointAward']) == 11 and v['pointAward'][0] == 0, k
        levels.append({'level': int(k), 'cost': v['costDomainMoney'], 'metric': v['domainDevExp'],
                       'doubling': v['doubleLimit'], 'awards': v['pointAward']})
    assert [lv['doubling'] for lv in levels][:2] == [0, 1]  # Rewards Doubling opens at level 2 (3610613382854042316)
    enemies = {e['id']: e['name'] for e in json.load(open(os.path.join(ROOT, 'records', 'enemies.json'), encoding='utf8'))['enemies']}
    cards = table('SimulationTrainingCardTable')
    pools = table('SimulationTrainingCardPoolTable')
    plates = []
    for g, c in cards.items():
        assert len(set(c['enemyLevel'])) == 1, g
        decks = []
        for p in const['cardPoolOrder']:
            rows = [x for x in pools[p]['list'] if x['enemyGroupId'] == g]
            assert len(rows) <= 1 and all(x['cardWeight'] == 1 for x in rows), (p, g)
            decks.append(rows[0]['cardNum'] if rows else 0)
        for e in c['enemyIdList']:
            names[e] = enemies[e]
        plates.append({'id': g, 'bp': c['cardPoint'], 'level': c['enemyLevel'][0], 'decks': decks,
                       'enemies': [{'id': e, 'count': n} for e, n in zip(c['enemyIdList'], c['enemyCountList'])]})
    assert all(p in cards for pool in pools.values() for p in (x['enemyGroupId'] for x in pool['list'])
               if pool in [pools[q] for q in const['cardPoolOrder']])
    plates.sort(key=lambda p: (p['bp'], int(p['id'].rsplit('_', 1)[1])))
    sword = {'levels': levels, 'draws': const['drawLimit'], 'rewarded': const['playTimesLimit'],
             'abandons': const['foldLimit'], 'rotation': const['rotationInterval'],
             'overflow_levels': const['firstDebuffMonsterLv'], 'plates': plates,
             'deck_sizes': [sum(p['decks'][i] for p in plates) for i in range(DECKS)]}

    # Typhoeus's Archery Range
    chips_t = table('TyphoeaArcheryChipTable')
    sims = table('TyphoeaArcherySimulateTrainTable')
    groups = table('TyphoeaArcherySimulateTrainGroupTable')
    dungeons = table('DungeonTable')
    display = table('EnemyTemplateDisplayInfoTable')
    alevels = []
    for k, v in sorted(table('TyphoeaArcheryLevelTable').items(), key=lambda kv: int(kv[0])):
        how = v['upgradeQuestDesc'] if v['upgradeQuestDesc']['id'] else v['upgradeLevelDesc']
        alevels.append({'level': v['level'], 'cost': v['costItemCount'], 'metric': v['domainDevExp'], 'how': text(how)})
    unlocked_by = {}
    stages = []
    for k, v in sorted(sims.items(), key=lambda kv: (kv[1]['simLevelGroupId'] != 'sim_level_basic', kv[1]['sortId'])):
        d = dungeons[k]
        targets = []
        for e in d['enemyIds']:
            names[e] = text(display[e]['name'])
            targets.append(e)
        got = reward(v['levelReward'])
        chip = [b['id'] for b in got if b['id'].startswith('item_formula_arrow_chip_')]
        for b in chip:
            unlocked_by[b.replace('item_formula_', 'item_')] = k
        stages.append({'id': k, 'group': v['simLevelGroupId'], 'name': text(v['levelName']), 'desc': text(v['levelDesc']),
                       'level': v['unlockLevel'], 'after': v['preLevel'], 'chips': [chips_t[c]['portableDeviceId'] for c in v['Lockedchips']],
                       'targets': targets, 'reward': got})
    chips = []
    for k, v in sorted(chips_t.items(), key=lambda kv: kv[1]['sortId']):
        dev = v['portableDeviceId']
        item(dev)
        assert dev in unlocked_by, dev
        chips.append({'id': dev, 'name': text(v['chipName']), 'effect': text(v['chipDesc']), 'stage': unlocked_by[dev]})
    daily = [{'id': k, 'name': text(v['levelName']), 'level': v['unlockLevel'], 'ranked': bool(v['rankListId'])}
             for k, v in sorted(table('TyphoeaArcheryDailyTrainTable').items(), key=lambda kv: kv[1]['unlockLevel'])]
    archery = {'levels': alevels, 'chips': chips, 'stages': stages, 'daily': daily,
               'groups': {k: text(v['simLevelGroupName']) for k, v in groups.items()}}

    sword_names = sorted({e['id'] for p in plates for e in p['enemies']})
    assert set(PAGE_TERMS['trial-of-swordmancy'] + PAGE_TERMS['archery-range']) <= set(TERMS)
    out = {'source': SOURCE, 'terms': {en: text(key) for en, key in TERMS.items()}, 'page_terms': PAGE_TERMS,
           'page_names': {'trial-of-swordmancy': sword_names, 'archery-range': sorted(set(names) - set(sword_names))},
           'swordmancy': sword, 'archery': archery, 'names': dict(sorted(names.items()))}
    json.dump(out, open(os.path.join(ROOT, 'records', 'trials.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(f"Trial of Swordmancy: {len(levels)} levels, {len(plates)} Dataplates in {DECKS} decks of {sword['deck_sizes']}; "
          f"Archery Range: {len(alevels)} levels, {len(chips)} chips, {len(stages)} Simulation stages, {len(daily)} Daily Exercises")


if __name__ == '__main__':
    main()
