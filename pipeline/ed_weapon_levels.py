"""Read what levelling a weapon costs and each weapon's base ATK from the client tables
and write records/weapon-levels.json.

Usage: python3 -I pipeline/ed_weapon_levels.py
Reads cache/third/ed/<commit>/ (the commit of ed_extract.py; fetched from raw.githubusercontent.com
at that commit). Tables: WeaponBasicTable, WeaponUpgradeTemplateTable, WeaponUpgradeTemplateSumTable,
WeaponBreakThroughTemplateTable, ItemTable and the text tables.

How the fields were read:
- levelTemplateId of a weapon in WeaponBasicTable names its curve in WeaponUpgradeTemplateTable:
  one row per level from 1 to maxLv (90 for every weapon), with baseAtk at that level and
  lvUpExp and lvUpGold, the weapon EXP and T-Creds (item_gold) from that level to the next.
- WeaponUpgradeTemplateSumTable gives the same costs summed from level 1; the script asserts that
  both tables agree at every level, and that every curve costs the same, whatever its rarity.
- The curve's name carries the weapon's rarity and a factor (weapon_upgrade_curve_6star_1.03);
  the script asserts the rarity. Tuning (WeaponBreakThroughTemplateTable) has no ATK field: its
  breakthroughLv rows (20, 40, 60, 80) are the levels the page counts the costs to.
- wpn_sword_0021_ink, a second model of Grand Vision, has the same curve as wpn_sword_0021.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ed_extract import ROOT, names, table, term  # noqa: E402


def main():
    basic, curves, sums = table('WeaponBasicTable'), table('WeaponUpgradeTemplateTable'), table('WeaponUpgradeTemplateSumTable')
    breaks = table('WeaponBreakThroughTemplateTable')
    items = table('ItemTable')
    weapons = {w['id'] for w in json.load(open(os.path.join(ROOT, 'records', 'weapons.json'), encoding='utf8'))}
    assert set(basic) == weapons, set(basic) ^ weapons

    # Every curve: levels 1 to 90, costs equal to the summed table, and one cost for all curves.
    costs = None
    for cid, c in curves.items():
        rows, summed = c['list'], sums[cid]['list']
        assert [r['weaponLv'] for r in rows] == list(range(1, 91)) == [r['weaponLv'] for r in summed], cid
        exp = gold = 0
        for r, s in zip(rows, summed):
            assert (s['lvUpExpSum'], s['lvUpGoldSum']) == (exp, gold), (cid, r['weaponLv'])
            exp, gold = exp + r['lvUpExp'], gold + r['lvUpGold']
        assert rows[-1]['lvUpExp'] == rows[-1]['lvUpGold'] == 0, cid
        sig = [(r['lvUpExp'], r['lvUpGold']) for r in rows]
        assert costs is None or sig == costs, cid
        costs = sig

    # The levels at which a weapon is tuned, the same in every Tuning template.
    tune = {tuple(r['breakthroughLv'] for r in b['list'] if r['breakthroughShowLv']) for b in breaks.values()}
    assert tune == {(20, 40, 60, 80)}, tune
    stops = [20, 40, 60, 80, 90]
    rows = curves[next(iter(curves))]['list']
    levels = [{'level': n, 'exp': sum(r['lvUpExp'] for r in rows[:n - 1]), 'gold': sum(r['lvUpGold'] for r in rows[:n - 1])}
              for n in stops]

    atk = {}
    for wid, w in sorted(basic.items()):
        assert w['maxLv'] == 90, wid
        cid = w['levelTemplateId']
        assert cid.startswith(f"weapon_upgrade_curve_{w['rarity']}star_"), wid
        c = curves[cid]['list']
        atk[wid] = {'curve': cid, 'level1': c[0]['baseAtk'], 'level90': c[-1]['baseAtk']}
    assert atk['wpn_sword_0021_ink'] == atk['wpn_sword_0021']

    terms = {'Base ATK': term('Base ATK'), 'T-Creds': names(items['item_gold']['name'])}
    rec = {'levels': levels, 'atk': atk, 'terms': terms}
    with open(os.path.join(ROOT, 'records', 'weapon-levels.json'), 'w', encoding='utf8') as f:
        json.dump(rec, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('weapon-levels:', len(atk), 'weapons,', len(curves), 'curves; level 90 takes', levels[-1]['exp'], 'EXP and', levels[-1]['gold'], 'T-Creds')


if __name__ == '__main__':
    main()
