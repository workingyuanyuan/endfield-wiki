"""Read Innkeeping at Yuanyuan Manor Inn in Si's Painting, with its Ranch and the Auto-Farmers, from
the client tables and write records/inn.json: the Inn Rating levels and what each opens, renovations,
themes with their star scores and rewards, recipes and drinks, the kitchen bonuses of each operator,
milestones, the pens and beasts of the Ranch, feed, the Auto-Farmer levels, planting plots and fertilizers.

Usage: python3 -I pipeline/ed_inn.py
Reads cache/third/ed/<commit>/ (the commit of ed_extract.py). Tables: InnManagementConst, InnLevelTable,
InnExpansionTable, InnTopicTable, InnRequirementTable, InnDishTable, InnDrinkTable, InnDishCategoryTable,
InnAffixTable, InnSkillTable, InnCharSkillTable, InnMilestoneTable, InnMilestoneLevelTable,
InnRanchAnimalTable, InnRanchFeedTable, InnRanchStableGroupTable, RanchConst, SoilMgrTable,
FactorySoilConst, SoilMgrFeatureTable,
PlantingDataTable, FertilizeDataTable, FertilizeIncreaseTable, CropObtainWayTable, CharacterTable,
CharacterTagTable, TagDataTable, RewardTable, ItemTable, WikiTutorialPageTable, InstructionBook and the
text tables.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ed_extract import OPS, ROOT, SOURCE, TEXT, table  # noqa: E402
from gametext import clean  # noqa: E402

TERMS = ['A Day to Remember', 'Innkeeping EXP', 'Choice', 'Plot', 'Kitchen', 'Innkeeping', 'Yuanyuan Manor Inn', "Si's Painting", 'Wuling', 'Inn Rating', 'Spirit Money', 'Gourmand',
         'Ranch', 'Auto-Farmer', 'Agricultural Test Site', 'Trial Run', 'Refine Crop', 'Green Touch',
         'A Painting Open for Business', 'Paint with Fresh Ink', 'Wuling Stock Bill', 'Theme', 'Satiety', 'Happiness']
# Si's assist roles, by the duty number of InnLevelTable (newJsspsiDuty): the text id of each name.
ROLES = {3: '-8633673729431441471', 2: '6404178717897195092', 1: '7835391057706687078'}
# The two Auto-Farmers: the Agricultural Test Site of Wuling City and the farm of Si's Painting.
FARMS = {'soil_mgr_map02_lv002_1': 'Agricultural Test Site', 'soil_mgr_map02_lv010_1': "Si's Painting"}
# Facts that the client tables do not hold, from endfield.wiki.gg (Ranching and Innkeeping/Theme, read
# 2026-12-10); the page marks each with a footnote. The unit of the beasts' yield rates; that the
# 14 themes give at most 70 Inn Stars. Where its Innkeeping/Recipe page gives another value than the tables:
# the price of a dish, and an ingredient it lists in place of the tables' one (dish: [table's item, its item]).
WIKIGG = {'yieldPer': 'hour', 'themes': 14, 'stars': 70,
          'differ': {'price': {'item_inn_dish_36': 90},
                     'ingredient': {'item_inn_dish_25': ['item_corp_tomato_1', 'item_Ingredient_flour_1']}}}
# The rules as the game's own text gives them; checked here so that a change of the rule stops the build.
RULES = {
    '-7062452514133738748': ['use the Rate Now feature to increase the Inn Rating', 'You can earn up to 5★ for each theme',
                             'Inn Stars are required for increasing Inn Rating', 'Patrons slowly regenerate over time',
                             'one-time replenishment of numerous patrons'],
    '9106189844707592398': ['Full Blaze lasts 1 minute', 'Income from Tips is doubled',
                            'Reaching a streak of 5/10/20 gives an additional 3/5/10 Stove Fire points'],
    '1690220892254513721': ['Spend Spirit Money to unlock Pens', "restore the beast's [Satiety] to 24 hours",
                            'At Inn Rating Level 3', 'permanently unlock the [Auto-Feed] feature'],
    '-9023466020330295385': ['refreshed daily at a fixed time', '1 free manual refresh attempt per day'],
    '-5946094610677780809': ['Paint with Fresh Ink', 'A Painting Open for Business'],
}
TUTORIAL = {'wiki_tut_sys_inn_1': ['Innkeeping</> is a feature of Yuanyuan Manor', 'Spirit Money'],
            'wiki_tut_sys_inn_4': ['Farm</> and <@gd.key>Ranch</>'],
            'wiki_tut_sys_plant_2': ['Planting has 4 stages'],
            'wiki_tut_sys_crop_machine_level_3_1': ['Cabbage</>, <@gd.key>Relishrooms</>, and <@gd.key>Sourberries</> are crops that can be refined'],
            'wiki_tut_sys_crop_machine_level_3_2': ['connected to</> plots of the same crop']}
# Items that no reward, AIC recipe, shop good or crop source of the tables gives: two fertilizers and the
# plots of a refined crop (a refined plot comes from Refine Crop). The page leaves them out.
NO_SOURCE = ['item_muck_inn_2', 'item_muck_inn_3', 'item_port_soil_corp_cabbage_2', 'item_port_soil_corp_mushroom_2',
             'item_port_soil_corp_strawberry_2']
# Words of the rule texts that no text id carries alone; each must stand in the rule text of its language.
RULE_TERMS = {
    'Inn Stars': ('-7062452514133738748', {'en': 'Inn Stars', 'zh-TW': '客棧總評星數', 'zh-CN': '客栈总评星数', 'ja': '総格付け★数', 'ko': '객잔 총성급 수'}),
    'Patrons': ('-7062452514133738748', {'en': 'patrons', 'zh-TW': '客源', 'zh-CN': '客源', 'ja': '見込み客', 'ko': '손님 유입'}),
    'Full Blaze': ('9106189844707592398', {'en': 'Full Blaze', 'zh-TW': '滿堂彩', 'zh-CN': '满堂彩', 'ja': '大繁盛', 'ko': '피크타임'}),
    'Job Rusher': ('-9023466020330295385', {'en': 'Job Rusher', 'zh-TW': '手不停', 'zh-CN': '手不停', 'ja': 'コマメ', 'ko': '열일이'}),
}
# Renovation effects by the function number of InnExpansionFuncTable and the field of InnExpansionTable.
FUNCS = {1: ('Tray Size', 'addFoodTraySize'), 2: ('Kitchens', 'addKitchenNum'), 3: ('Queue per Kitchen', 'addKitchenQueueSize'),
         4: ('Max Chefs per Kitchen', 'addKitchenCharNum'), 5: ('Counter Slots', 'addServingCounterSize')}
BRACKET = re.compile(r'[\[［【「]([^\]］】」]+)[\]］】」]')
IMAGE = re.compile(r'<image="[^"]*"(?: scale=[\d.]+)?>\s*')
ITEM = re.compile(r'<itemId=([\w#]+)>')


def term(en, zh=None):
    """Of the text ids that carry an English term, the one whose texts carry no markup (and, where given,
    whose Traditional Chinese is zh)."""
    ids = sorted(k for k, v in TEXT['en'].items() if v.strip() == en and (zh is None or TEXT['zh-TW'].get(k) == zh))
    assert ids, en
    plain = [k for k in ids if all('<' not in TEXT[lang].get(k, '<') for lang in TEXT)]
    k = (plain or ids)[0]
    return {lang: clean(TEXT[lang][k]) for lang in TEXT}


def main():
    for key, parts in RULES.items():
        t = TEXT['en'][key].replace('\n', ' ')
        for p in parts:
            assert p.lower() in t.lower(), (key, p, t)
    tut = table('WikiTutorialPageTable')
    for key, parts in TUTORIAL.items():
        t = TEXT['en'][str(tut[key]['content']['id'])]
        for p in parts:
            assert p.lower() in t.lower(), (key, p, t)

    items = table('ItemTable')
    rewards = table('RewardTable')
    given = json.dumps([rewards, table('FactoryMachineCraftTable'), table('ShopGoodsTable'), table('CropObtainWayTable')])
    for i in NO_SOURCE:
        assert i in items and f'"{i}"' not in given, i
    const = table('InnManagementConst')
    used = set()

    def item(i):
        assert i in items, i
        used.add(i)
        return i

    def names(ref):
        out = {lang: clean(TEXT[lang].get(str(ref['id']), '')) for lang in TEXT}
        assert all(out.values()), ref
        return out

    def game(ref):
        """Game text of a rule or a request, its icons dropped and its item links named."""
        out = {}
        for lang in TEXT:
            s = IMAGE.sub('', TEXT[lang].get(str(ref['id']), ''))
            s = ITEM.sub(lambda m: TEXT[lang][str(items[item(m.group(1))]['name']['id'])], s)
            out[lang] = re.sub(r'\s+', ' ', clean(s)).strip()
        assert all(out.values()), ref
        return out

    def reward(rid):
        return [{'id': item(b['id']), 'count': b['count']} for b in rewards[rid]['itemBundles']]

    cats = table('InnDishCategoryTable')
    affixes = table('InnAffixTable')
    categories = {k: {'name': names(v['name']), 'sort': v['sortId']} for k, v in cats.items()}
    tags = {k: {'name': names(v['name']), 'sort': v['sortId'], 'flavor': v['affixType'] == 0} for k, v in affixes.items()}

    # Inn Rating. Innkeeping EXP is the total needed for the level; Inn Stars the total of all themes.
    levels = []
    for _, v in sorted(table('InnLevelTable').items(), key=lambda kv: int(kv[0])):
        lv = v['innManagementLevel']
        unlocks = [game(u) for u in v['unlockText'] if u['id']]
        levels.append({
            'level': lv, 'exp': v['exp'], 'stars': v['unlockStar'], 'tables': v['deskNum'],
            'patrons': v['customerVolume'], 'refill': v['levelUpCustomerVolumeReward'],
            'dishes': v['menuDishNumRange'], 'drinks': v['menuDrinkNumRange'], 'dishTypes': v['menuDishTypeNumMin'],
            'categories': v['usableDishType'], 'tip': round(v['tipRate'] * 100), 'choice': round(v['rareRate'] * 100),
            'gourmands': v['specialGuestLimit'], 'role': ROLES.get(v['newJsspsiDuty']) and names({'id': ROLES[v['newJsspsiDuty']]}),
            'opens': game(v['unlockDesc']) if v['unlockDesc']['id'] else None, 'unlocks': unlocks})
    assert [lv['level'] for lv in levels] == [1, 2, 3, 4]
    assert all(lv['exp'] <= nx['exp'] for lv, nx in zip(levels, levels[1:]))
    session = {v['customerVolumeCost'] for v in table('InnLevelTable').values()}
    assert len(session) == 1, session

    funcs = table('InnExpansionFuncTable')
    effect = {}
    for n, (en, field) in FUNCS.items():
        assert TEXT['en'][str(funcs[str(n)]['name']['id'])] == en, n
        effect[field] = names(funcs[str(n)]['name'])
    renos = []
    for k, v in sorted(table('InnExpansionTable').items(), key=lambda kv: kv[1]['sortId']):
        add = {f: v[f] for f in ('addServingCounterSize', 'addFoodTraySize', 'addKitchenNum', 'addKitchenCharNum',
                                 'addKitchenQueueSize') if v[f]}
        renos.append({'id': k, 'name': names(v['name']), 'cost': v['cost'], 'level': v['unlockLevel'],
                      'after': v['prerequisiteId'] or None, 'add': add})
    start = {'addServingCounterSize': const['initServingCounterSize'], 'addFoodTraySize': const['initFoodTraySize'],
             'addKitchenNum': const['initKitchenNum'], 'addKitchenCharNum': 1, 'addKitchenQueueSize': const['initKitchenQueueSize']}
    # The value before and after each renovation, in the order the levels open them.
    have = dict(start)
    for r in sorted(renos, key=lambda r: (r['level'], r['after'] is not None)):
        r['change'] = {}
        for f, n in r['add'].items():
            r['change'][f] = [have[f], have[f] + n]
            have[f] += n
    assert have['addKitchenNum'] == len(const['kitchenKeys'])

    # Recipes: each dish opens at an Inn Rating, at a star of a theme, or by a mission reward.
    dish_rows = table('InnDishTable')
    recipe_of = {v['recipeId']: k for k, v in dish_rows.items()}
    topics = table('InnTopicTable')
    reqs = table('InnRequirementTable')
    themes = []
    star_recipe = {}
    for k, v in sorted(topics.items(), key=lambda kv: kv[1]['sortId']):
        stars = [reward(r) for r in v['starsRewardId']]
        for n, got in enumerate(stars, 1):
            for g in got:
                if g['id'] in recipe_of:
                    star_recipe[recipe_of[g['id']]] = (k, n)
        themes.append({'id': k, 'name': names(v['name']), 'level': v['unlockLevel'], 'type': v['topicType'],
                       'menu': game(v['requirementDesc']), 'effect': game(v['extraDesc']) if v['extraDesc']['id'] else None,
                       'bonus': game(v['objectiveDesc']) if v['objectiveDesc']['id'] else None,
                       'hot': v['hotCategory'] + v['hotAffix'], 'scores': v['starRequiredScore'], 'stars': stars})
    assert sum(t['type'] == 1 for t in themes) == WIKIGG['themes']
    assert all(len(t['stars']) == 5 for t in themes if t['type'] == 1) and all(not t['stars'] for t in themes if t['type'] != 1)
    mission_recipe = {}
    for rid, r in rewards.items():
        for b in r.get('itemBundles', []):
            if b['id'] in recipe_of and rid.startswith('reward_mission_'):
                mission_recipe[recipe_of[b['id']]] = rid
    dishes = []
    for k, v in sorted(dish_rows.items(), key=lambda kv: int(kv[0].rsplit('_', 1)[1])):
        row = {'id': item(k), 'category': v['category'], 'tags': v['affix'], 'price': v['price'], 'seconds': v['timeCost'],
               'ingredients': [{'id': item(i), 'count': n} for i, n in zip(v['ingredient'], v['ingredientNum'])]}
        if v['unlockLevel']:
            assert not v['unlockTopicId']
            row['level'] = v['unlockLevel']
        elif v['unlockTopicId']:
            assert star_recipe[k] == (v['unlockTopicId'], v['unlockTopicStarNum']), k
            row['theme'] = v['unlockTopicId']
            row['star'] = v['unlockTopicStarNum']
        else:
            assert k in mission_recipe, k
            row['mission'] = True
        dishes.append(row)
    for k, v in WIKIGG['differ']['price'].items():
        assert dish_rows[k]['price'] != v, k
    for k, (ours, theirs) in WIKIGG['differ']['ingredient'].items():
        assert ours in dish_rows[k]['ingredient'] and theirs in dish_rows[k]['ingredient'], k
        item(ours)
        item(theirs)
    drinks = []
    for k, v in sorted(table('InnDrinkTable').items(), key=lambda kv: (kv[1]['unlockLevel'], kv[1]['price'], kv[0])):
        drinks.append({'id': item(k), 'tags': v['affix'], 'price': v['price'], 'level': v['unlockLevel'],
                       'free': k == const['infiniteDrinkItemId']})
    for r in dishes + drinks:
        assert all(a in tags for a in r['tags']), r

    # Kitchen bonuses. Each operator's two hobby bonuses follow the hobbies of CharacterTagTable and the third
    # follows the operator's element; the check below stops the build where that no longer holds.
    skills = table('InnSkillTable')
    char = table('CharacterTable')
    ctag = table('CharacterTagTable')
    tagdata = table('TagDataTable')
    bonus = {}
    for k, v in sorted(skills.items(), key=lambda kv: kv[1]['sortId']):
        p = [x['valueStringList'][0] for x in v['parameters']]
        kind = {0: 'speed', 1: 'element', 2: 'choice'}[v['skillType']]
        b = {'kind': kind, 'level': v['unlockLevel'] or 1, 'value': round(float(p[2]) * 100)}
        if kind == 'element':
            b['element'] = p[0]
            b['tag'] = p[1]
            assert p[2] == p[3], k
        else:
            b['hobby'] = p[0]
            b['target'] = p[1]
        # The knowledge a bonus names, as the bonus's own name gives it: a hobby or an element.
        label = names(v['name'])
        b['source'] = {lang: BRACKET.search(t).group(1) for lang, t in label.items()}
        if kind != 'element':
            assert b['source'] == {lang: clean(x) for lang, x in names(tagdata[p[0]]['tagName']).items()}, k
        bonus[k] = b
    ops = []
    for cid, v in table('InnCharSkillTable').items():
        if cid not in OPS:
            assert cid in ('chr_0002_endminm', 'chr_9000_endmin'), cid
            continue
        slug = OPS[cid]['slug']
        got = [bonus[s] for s in v['list']]
        if slug == 'endministrator':
            assert [b['kind'] for b in got] == ['element'] and got[0]['element'] == 'Physical'
        else:
            assert sorted(b['hobby'] for b in got if b['kind'] != 'element') == sorted(ctag[cid]['hobbyTagIds']), slug
            assert [b['element'] for b in got if b['kind'] == 'element'] == [char[cid]['charTypeId']], slug
        ops.append({'slug': slug, 'bonuses': v['list']})
    assert len(ops) == len(OPS), (len(ops), len(OPS))
    assert set(const['notAllowedKitchenChar']) == {const['jsspsiCharId'], 'chr_9000_endmin'}
    ops = [o for o in ops if o['slug'] != 'si']

    phases = []
    for _, v in sorted(table('InnMilestoneLevelTable').items(), key=lambda kv: int(kv[0])):
        phases.append({'exp': v['progress'], 'rewards': reward(v['rewardId'])})
    tasks = [{'text': game(v['descText']), 'exp': v['progressReward'], 'group': v['level']}
             for _, v in sorted(table('InnMilestoneTable').items(), key=lambda kv: (kv[1]['level'], kv[0]))]

    # Ranch.
    groups = table('InnRanchStableGroupTable')
    pens = []
    for g in sorted(groups.values(), key=lambda g: g['sortId']):
        for s in sorted(g['stables'].values(), key=lambda s: s['sortId']):
            assert s['moneyId'] == const['gamePlayToken']
            pens.append({'group': g['stableGroupId'], 'cost': s['unlockCost'], 'level': s['unlockLevel']})
    pen_names = {g['stableGroupId']: names(g['name']) for g in groups.values()}
    beasts = []
    for k, v in sorted(table('InnRanchAnimalTable').items(), key=lambda kv: kv[1]['sortId']):
        assert len(v['stableGroupIds']) == 1
        beasts.append({'name': names(v['name']), 'group': v['stableGroupIds'][0],
                       'normal': item(v['lowLevelProd']), 'normalRate': v['lowYieldRate'], 'normalMax': v['lowLevelProdMaxCount'],
                       'quality': item(v['highLevelProd']), 'qualityRate': v['highYieldRate'], 'qualityMax': v['highLevelProdMaxCount']})
    feeds = [{'id': item(k), 'satiety': v['fullnessAddSeconds'] // 3600, 'happiness': v['happinessAddSeconds'] // 3600}
             for k, v in sorted(table('InnRanchFeedTable').items())]
    ranch = table('RanchConst')
    assert ranch['unlockAutoMoneyId'] == const['gamePlayToken']

    # Auto-Farmers and plots.
    farms = []
    for k, v in table('SoilMgrTable').items():
        farms.append({'place': FARMS[k], 'currency': item(v['levelUpMoney']),
                      'levels': [{f: L[f] for f in ('level', 'levelUpCost', 'unlockInnLevel', 'depotCapacity', 'autoReclaim',
                                                     'autoHarvest', 'enableMutation', 'enableNeighborIncrease')}
                                 for L in v['levelList']]})
    farms.sort(key=lambda f: list(FARMS.values()).index(f['place']))
    soil = table('FactorySoilConst')
    # Auto-Harvest is off once the storage is full (SoilMgrFeatureTable autoHarvest desc2); the page says so.
    assert table('SoilMgrFeatureTable')['autoHarvest']['desc2']['id'] == -6109690287441900509
    obtain = table('CropObtainWayTable')
    plots = []
    for k, v in table('PlantingDataTable').items():
        if '_fast_' in k or not v['name']['id'] or f'item_port_{k}' in NO_SOURCE:
            continue  # the quick plots of a tutorial, two plots with no name and the refined plots
        steps = [(s['plantingStepType'], s['plantingStepParameter']['valueIntList']) for s in v['plantingSteps']]
        grow = [p[0] for t, p in steps if t == 3]
        water = sum(1 for t, _ in steps if t == 2)
        got = [g for g in reward(v['newRewardId']) if g['count']]
        row = {'id': k, 'name': names(v['name']), 'growSeconds': sum(grow), 'waterings': water, 'yield': got}
        if v['enableMutation']:
            row['refined'] = [g for g in reward(v['mutationRewardId']) if g['count']]
        plots.append(row)
    plots.sort(key=lambda p: (-p['growSeconds'], p['id']))
    for k, v in obtain.items():
        assert any(g['id'] == k for p in plots for g in p['yield'] + p.get('refined', [])), k
    incr = {int(k): (v['param']['valueIntList'][0] if v['param'] else 0) for k, v in table('FertilizeIncreaseTable').items()}
    fertilizers = []
    for k, v in table('FertilizeDataTable').items():
        if k in NO_SOURCE:
            continue
        row = {'id': item(k)}
        for t, p in zip(v['fertilizeType'], v['fertilizeParam1']):
            s = p['valueStringList'][0]
            if t == 1:
                row['faster'] = int(s) // 3600
            else:
                level = {'E_FertilizeIncreaseType_Default': 1, 'E_FertilizeIncreaseType_Default2': 2,
                         'E_FertilizeIncreaseType_Default3': 3}[s]
                row['more'] = level
        fertilizers.append(row)
    fertilizers.sort(key=lambda f: (f.get('more', 0), f.get('faster', 0)))

    terms = {en: term(en) for en in TERMS}
    for en, (key, word) in RULE_TERMS.items():
        for lang, w in word.items():
            assert w in TEXT[lang][key], (en, lang, w)
        terms[en] = word
    terms['Theme'] = term('Theme', '主題經營')
    out = {'source': SOURCE,
           'inn': {'session': session.pop(), 'regenSeconds': const['customerVolumeRecoverInterval'],
                   'regenAmount': const['customerVolumeRecoverAmount'], 'playSeconds': const['playTime'],
                   'hotTip': round(const['topicHotCategoryTipRate'] * 100), 'tagLevel': const['affixUnlockLevel'],
                   'blazeLevel': const['rushUnlockLevel'], 'currency': item(const['gamePlayToken']),
                   'autoFeed': ranch['unlockAutoMoneyCost'], 'start': start},
           'categories': categories, 'tags': tags, 'levels': levels, 'renovations': renos, 'themes': themes,
           'effects': effect, 'dishes': dishes, 'drinks': drinks, 'bonuses': bonus, 'operators': ops, 'phases': phases, 'tasks': tasks,
           'pens': pens, 'penNames': pen_names, 'beasts': beasts, 'feeds': feeds, 'farms': farms, 'slotLimit': soil['SoilMgrDepotItemLimit'], 'plots': plots,
           'fertilizers': fertilizers, 'increase': incr, 'terms': terms, 'wikigg': WIKIGG,
           'items': {i: names(items[i]['name']) for i in sorted(used)}}
    json.dump(out, open(os.path.join(ROOT, 'records', 'inn.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(f"{len(levels)} Inn Rating levels, {len(renos)} renovations, {len(themes)} themes, {len(dishes)} dishes, "
          f"{len(drinks)} drinks, {len(ops)} operators with kitchen bonuses, {len(tasks)} milestone tasks, "
          f"{len(pens)} pens, {len(beasts)} beasts, {len(plots)} plots, {len(fertilizers)} fertilizers")


if __name__ == '__main__':
    main()
