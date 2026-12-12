"""Read Crafting, the backpack's crafting screen, from the client tables and write
records/crafting.json: the recipes of its five sections with how each is unlocked, the
Crafting Manual's rewards, the tacticals and consumables with their effects, how many times
a tactical can be used in a battle and what upgrades it, and the personal devices.

Usage: python3 -I pipeline/ed_craft.py
Reads cache/third/ed/<commit>/ (the commit of ed_extract.py). Tables: FactoryManualCraftTable,
FactoryManualCraftFormulaUnlockTable, FactoryCraftShowingTypeTable, UseItemTable, EquipItemTable,
ItemPortableDeviceTable, ItemPortableDeviceTypeTable, ItemTable, ItemTypeTable, FullGasJarTable,
FactoryMachineCraftTable, FactoryBuildingTable, SystemJumpTable, WikiTutorialPageTable and the
text tables.
An effect is the game's own text with its placeholders filled from the item's own values
(UseItemTable, EquipItemTable), rounded as the placeholder's format says: warfarin.wiki
renders 288.98 HP of Hub Emergency Ration as 289.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ed_extract import ROOT, SOURCE, TEXT, table  # noqa: E402
from gametext import clean  # noqa: E402

TABS = [17, 19, 20, 25, 26]  # FactoryCraftShowingTypeTable: the sections of the crafting screen
TACTICAL, CONSUMABLE, DEVICE = 48, 52, 101  # ItemTypeTable
ORO = 'item_diamond'
RECOVER = 60.0  # seconds until one use comes back, in every EquipItemTable row
# Words of the rules, each checked against the text of the game that uses it (text id, words).
TERMS = {
    'Crafting': ('7367674283383897536', None),
    'Crafting Manual': ('7736321229569385578', None),
    'Usage Effect': ('1245512760564356445', None),
    'Tactical Effect': ('1505956134676606665', None),
    'Tacticals': ('2715032279530817359', None),
}
# The rules as the in-game tutorials give them (tutorial page: parts of its English text).
RULES = {
    'wiki_tut_sys_hdwork_1': ['Open the Backpack panel to access the Crafting screen'],
    'wiki_tut_sys_hdwork_book_1': ['keep track of the total amount gathered so far', 'crafting formulas', 'product upgrades'],
    'wiki_tut_sys_plant_1': ['Acquiring a <@gd.key>plant</> also unlocks the crafting formula for the <@gd.key>plot</>'],
    'wiki_tut_sys_tactical_item_1': ['Equip tacticals on the Gear screen', 'Each operator can be equipped with 1 tactical'],
    'wiki_tut_sys_tactical_item_2': ['automatically used', 'one more use will be restored</> after a while'],
    'wiki_tut_adv_equip_portable_1': ['must be placed in a personal device slot in order to work'],
}
# Endfield Talos Wiki, Crafting/Crafting Manual (read 2026-12-10): the gathered counts it gives where they
# differ from the tables for a formula or an upgrade (reward: its count). Its other differences are
# Oroberyl rewards and missing later rewards. The counts below are the same in the 1.6 tables (d847759).
WIKIGG = {'page': 'https://endfield.wiki.gg/wiki/Crafting/Crafting_Manual',
          'differ': {'item_formula_agrange_1_erhound_1_sp_1_1': 20, 'item_formula_bottled_insec1_2': 50,
                     'item_levelup_agfly_1_agmelee_1_moss_2_1': 20}}
HOLE = re.compile(r'\{([^{}:]+):([^{}]*)\}')


def text(ref):
    out = {lang: clean(TEXT[lang].get(str(ref['id']), '')) for lang in TEXT}
    assert all(out.values()), ref
    return out


def one_line(t):
    return {lang: re.sub(r'\s*\n\s*', ' ', v) for lang, v in t.items()}


def fmt(v, spec):
    if spec.endswith('%'):
        return f'{round(v * 100)}%'
    assert spec == '0', spec
    return str(round(v))


def filled(ref, boards, where):
    """A game text with its placeholders filled: {key:0%}, {buff\\key:0}, {1-key:0%}, {-buff\\key:0%}."""
    def one(m):
        expr, spec = m.group(1), m.group(2)
        e = re.fullmatch(r'(1-|-)?(?:(\w+)\\)?(\w+)', expr)
        assert e, (where, expr)
        sign, buff, key = e.groups()
        if buff:
            v = boards[buff][key]
        else:
            vals = {b[key] for b in boards.values() if key in b}
            assert len(vals) == 1, (where, expr, vals)
            v = vals.pop()
        v = 1 - v if sign == '1-' else -v if sign == '-' else v
        return fmt(v, spec)
    out = {}
    for lang in TEXT:
        raw = TEXT[lang].get(str(ref['id']), '')
        assert raw, (where, lang)
        out[lang] = clean(HOLE.sub(one, raw))
        assert '{' not in out[lang], (where, lang, out[lang])
    return out


def main():
    tut = table('WikiTutorialPageTable')
    for page, parts in RULES.items():
        t = TEXT['en'][str(tut[page]['content']['id'])]
        for p in parts:
            assert p in t, (page, p, t)
    items = table('ItemTable')
    types = table('ItemTypeTable')
    name = {k: text(v['name']) for k, v in items.items() if all(TEXT[lang].get(str(v['name']['id'])) for lang in TEXT)}
    # A canister full of a gas has the empty canister's name in the game; the gas tells them apart.
    for k, j in table('FullGasJarTable').items():
        jar, gas = name[k], name[j['gasId']]
        assert jar == name[j['emptyJarId']], k
        name[k] = {lang: f'{jar[lang]} ({gas[lang]})' if lang in ('en', 'ko') else f'{jar[lang]}（{gas[lang]}）' for lang in TEXT}
    crafts = table('FactoryManualCraftTable')
    unlocks = table('FactoryManualCraftFormulaUnlockTable')
    tabs_t = table('FactoryCraftShowingTypeTable')
    use = table('UseItemTable')
    equip = table('EquipItemTable')
    dev = table('ItemPortableDeviceTable')
    dev_t = table('ItemPortableDeviceTypeTable')
    machine = table('FactoryMachineCraftTable')
    building = table('FactoryBuildingTable')
    jump = table('SystemJumpTable')

    # Crafting Manual: gathering an item to a count gives a reward.
    manual = {}
    reward_of = {}
    for u in sorted(unlocks.values(), key=lambda u: (u['itemId'], u['gainItemNum'])):
        assert set(u) == {'id', 'itemId', 'gainItemNum', 'rewardItemId1', 'rewardItemCount1'}, u
        r = {'count': u['gainItemNum'], 'reward': u['rewardItemId1'], 'amount': u['rewardItemCount1']}
        manual.setdefault(u['itemId'], []).append(r)
        if u['rewardItemId1'] != ORO:
            assert u['rewardItemCount1'] == 1 and u['rewardItemId1'] not in reward_of, u
            reward_of[u['rewardItemId1']] = (u['itemId'], u['gainItemNum'])
    oro = sum(r['amount'] for rs in manual.values() for r in rs if r['reward'] == ORO)
    differ = []
    for reward, count in WIKIGG['differ'].items():
        gather, ours = reward_of[reward]
        assert ours != count, reward
        differ.append({'reward': reward, 'item': gather, 'count': ours, 'wiki': count})

    def hint(item):
        h = items[item]['noObtainWayHint']
        return one_line(text(h)) if h['id'] else None

    recipes = []
    for r in sorted(crafts.values(), key=lambda r: (TABS.index(r['showingType']), r['sortId'])):
        assert r['showingType'] in TABS and not r['defaultUnlock'] and len(r['outcomes']) == 1, r['id']
        out = r['outcomes'][0]
        formulas = [u for u in r['unlockItemIds'] if u.startswith('item_formula')]
        unlock = {}
        if r['showingType'] == 20:
            # A plot: the tutorial says acquiring the plant unlocks it.
            assert not formulas and any(u.startswith(('item_plant', 'item_corp')) for u in r['unlockItemIds']), r['id']
            unlock = {'kind': 'plant'}
        elif formulas:
            assert len(r['unlockItemIds']) == 1, r['id']
            f = formulas[0]
            if f in reward_of:
                unlock = {'kind': 'manual', 'item': reward_of[f][0], 'count': reward_of[f][1]}
            else:
                unlock = {'kind': 'formula', 'formula': f, 'hint': hint(f)}
        else:
            # Gathering the ingredient itself unlocks it (Buckflower Powder from Buckflower).
            assert len(r['unlockItemIds']) == 1, r['id']
            unlock = {'kind': 'item', 'item': r['unlockItemIds'][0]}
        recipes.append({'id': r['id'], 'tab': r['showingType'], 'item': out['id'], 'count': out['count'],
                        'ingredients': [{'item': i['id'], 'count': i['count']} for i in r['ingredients']], 'unlock': unlock})
    crafted = {r['item'] for r in recipes}

    made_by = {}
    for m in machine.values():
        for grp in m['outcomes']:
            for o in grp['group']:
                made_by.setdefault(o['id'], set()).add(m['machineId'])

    def sources(k):
        out = []
        if k in crafted:
            out.append({'kind': 'crafting'})
        for b in sorted(made_by.get(k, ())):
            out.append({'kind': 'aic', 'name': text(building[b]['name'])})
        for w in items[k]['obtainWayIds']:
            if w == 'item_obtain_activity':
                continue  # events: time-limited, left out
            out.append({'kind': 'way', 'name': text(jump[w]['desc'])})
        return out

    upgrade_of = {}
    for up, (gather, count) in ((k, v) for k, v in reward_of.items() if k.startswith('item_levelup')):
        target = table('FactoryManualCraftUpgradeTable')[up]['levelUpItemId']
        assert target in equip, up
        upgrade_of[target] = {'item': gather, 'count': count, 'name': name[up]}

    usables = []
    for k, u in use.items():
        it = items[k]
        if it['type'] not in (TACTICAL, CONSUMABLE):
            continue
        boards = {}
        for a in u['useActions']:
            b = a['buffBBData']
            boards.setdefault(b['buffId'], {}).update({x['key']: x['value'] for x in b['blackboard']})
        row = {'id': k, 'type': 'tactical' if it['type'] == TACTICAL else 'consumable', 'rarity': it['rarity'],
               'name': name[k], 'effect': one_line(filled(u['itemUseDesc'], boards, k)), 'sources': sources(k)}
        if it['type'] == TACTICAL:
            e = equip[k]
            assert e['recoverTime'] == RECOVER, k
            params = {f'param{i + 1}': float(p) for i, p in enumerate(e['condParams']) if re.fullmatch(r'[\d.]+', p)}
            params['count'] = e['chargeCount']
            row['equip'] = one_line(filled(e['equipDesc'], {'': params}, k))
            row['uses'] = e['chargeCount']
            if k in upgrade_of:
                assert e['levelUpChargeCount'] == e['chargeCount'] + 1, k
                row['upgrade'] = upgrade_of[k]
            for lang in TEXT:
                assert str(e['chargeCount']) in row['equip'][lang], (k, lang)
            # The game text names the restored use; the table holds how many come back.
            row['restores'] = 'Uses are restored after depletion' in row['equip']['en']
            assert row['restores'] == (e['recoverUpperCount'] == 1), k
            assert e['recoverUpperCount'] in (0, 1), k
        else:
            assert k not in equip, k
        assert row['sources'], k
        usables.append(row)
    assert set(equip) == {r['id'] for r in usables if r['type'] == 'tactical'}
    assert set(upgrade_of) <= set(equip)
    usables.sort(key=lambda r: (r['type'] != 'tactical', r['rarity'], items[r['id']]['sortId1'], items[r['id']]['sortId2'], r['id']))

    devices = []
    for k, d in dev.items():
        it = items[k]
        assert it['type'] == DEVICE, k
        devices.append({'id': k, 'group': dev_t[str(d['type'])]['group'], 'type': text(dev_t[str(d['type'])]['name']),
                        'level': d['lv'], 'name': name[k], 'effect': one_line(text(it['desc'])), 'crafted': k in crafted})
    devices.sort(key=lambda r: (r['group'], r['type']['en'], r['level']))

    used = {i['item'] for r in recipes for i in r['ingredients']} | {r['item'] for r in recipes}
    used |= {r['unlock']['item'] for r in recipes if 'item' in r['unlock']}
    used |= {u['item'] for u in upgrade_of.values()} | {ORO} | {d['reward'] for d in differ}
    used |= {r['unlock']['formula'] for r in recipes if r['unlock']['kind'] == 'formula' and not r['unlock']['hint']}
    terms = {en: one_line(text({'id': int(key)})) for en, (key, _) in TERMS.items()}
    for t in (TACTICAL, CONSUMABLE, DEVICE):
        terms[f'type{t}'] = text(types[str(t)]['name'])
    out = {'source': SOURCE, 'terms': terms,
           'tabs': [{'id': t, 'name': text(tabs_t[str(t)]['name'])} for t in TABS],
           'recipes': recipes, 'manual': {k: v for k, v in manual.items()}, 'oroberyl': oro,
           'usables': usables, 'devices': devices, 'wikigg': {'page': WIKIGG['page'], 'differ': differ},
           'names': {k: name[k] for k in sorted(used) if k in name}}
    missing = sorted(k for k in used if k not in name and not k.startswith('item_formula'))
    assert not missing, missing
    json.dump(out, open(os.path.join(ROOT, 'records', 'crafting.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    n = {t: sum(r['type'] == t for r in usables) for t in ('tactical', 'consumable')}
    print(f"{len(recipes)} recipes in {len(TABS)} sections, {len(manual)} items in the Crafting Manual ({oro} Oroberyl), "
          f"{n['tactical']} tacticals ({len(upgrade_of)} upgradable), {n['consumable']} consumables, {len(devices)} personal devices")


if __name__ == '__main__':
    main()
