"""Read the permanent shops from the client tables and write records/shops.json: the vendors in the
field, Stock Redistribution, the Credit Store, Talosite Exchange, the Innkeeping shop and the goods of
the Quota Exchange that are always on sale.

Usage: python3 -I pipeline/ed_shops.py
Reads cache/third/ed/<commit>/ (the commit of ed_extract.py). Tables: ShopGroupTable, ShopTable,
ShopGoodsTable, ShopGoodsTagTable, ShopGoodsTagCommonTable, ShopChannelDevelopmentTable,
ShopGroupDomainTable, ShopManualRefreshTable, MoneyConfigTable, RewardTable, ItemTable,
LevelDescTable, DomainDataTable and the text tables. ShopChannelDevelopmentTable, ShopGroupDomainTable,
ShopGoodsTagTable, ShopGoodsTagCommonTable, ShopManualRefreshTable and MoneyConfigTable are fetched
from raw.githubusercontent.com at that commit.

How the fields were read (each checked against Endfield Talos Wiki, pages Anton, Stock Redistribution,
Innkeeping, Acquisition Center and Credits):
- price × cnDiscount is what the player pays (a Basic HH Permit of Stock Redistribution: 50,000 × 0.02
  = 1,000; Bumper-Speed of the Innkeeping shop: 200 × 0.1 = 20, shown as -90%).
- limitCount is the stock; 0 means no limit. limitCountRefreshType 0: the stock never comes back;
  2: it comes back each week (the goods of Stock Redistribution marked as refreshing).
- The stock of a Stock Redistribution good is not in ShopGoodsTable but in newGoodsNum of the
  terminal level that adds it (ShopChannelDevelopmentTable); a good added at two levels gets both.
- In the Quota Exchange, goods with a limited stock are sold for one version only (their ids end in the
  version, payshop_green_item_gold_1_7); goods without a limit are always on sale. Only those are kept.
- The Credit Store offers each good at full price or at a discount (cnDiscount 1, 0.75, 0.5, 0.25,
  0.05, 0.01); which goods and discounts appear each day is decided by the server, not by these tables.
- Innkeeping shop goods whose id starts with shop_random_ are drawn at random each day; the meaning of
  their cnDiscount (0.05 to 0.3) is not known, so they are kept by name, count and stock only.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ed_extract import ROOT, SOURCE, names, table, term  # noqa: E402

# Shop groups and why each is in or out. A group not named here stops the script.
NPC = ['shop_common_map01_lv001_1', 'shop_common_map01_lv001_2', 'shop_common_map01_lv001_3', 'shop_common_map01_lv003_1',
       'shop_common_map01_lv005_1', 'shop_common_map01_lv006_1', 'shop_common_map02_lv001_1', 'shop_common_map02_lv002_1',
       'shop_common_map02_lv002_2', 'shop_common_map02_lv002_3']
OTHER = {'domainshop_map01', 'domainshop_map02', 'shop_spaceship_credit', 'shop_trstar', 'shop_inn_management', 'shop_pay_token'}
ELSEWHERE = {'shop_pay_weapon'}   # Arsenal Exchange: systems/arsenal
OUT = {'shop_activity_contingency_contract_0', 'shop_activity_contingency_contract_1',   # event shops
       'shop_activity_limited_formula_1', 'shop_activity_limited_formula_2', 'shop_activity_card_v1d7',
       'shop_pay_gift_pack', 'shop_pay_originium_recharge', 'shop_pay_recommend'}        # real money, no goods here
STOCK_TAGS = ['household', 'industry', 'crafts']
TERMS = ['Stock Redistribution', 'Staple Goods', 'Elastic Goods', 'Arsenal Exchange', 'Dijiang', 'Innkeeping']


def main():
    groups, shops, goods = table('ShopGroupTable'), table('ShopTable'), table('ShopGoodsTable')
    rewards, items = table('RewardTable'), table('ItemTable')
    levels, domains = table('LevelDescTable'), table('DomainDataTable')
    tags = table('ShopGoodsTagTable')
    tags_common = table('ShopGoodsTagCommonTable')
    assert set(groups) == set(NPC) | OTHER | ELSEWHERE | OUT, set(groups) ^ (set(NPC) | OTHER | ELSEWHERE | OUT)
    for g in OUT:
        assert all(not shops[s]['shopGoodsIds'] or s.startswith('shop_activity') for s in groups[g]['shopIds']), g

    used = set()

    def item(i):
        used.add(i)
        return i

    def bundle(gid):
        r = rewards[goods[gid]['rewardId']]
        assert not r['probItemBundles'], gid
        return [{'item': item(b['id']), 'count': b['count']} for b in r['itemBundles']]

    def paid(g):
        return round(g['price'] * g['cnDiscount'])

    def money_of(ids):
        m = {goods[g]['moneyId'] for g in ids}
        assert len(m) == 1, m
        return item(m.pop())

    def region(level_id):
        return 'domain_' + str(int(level_id[3:5]))

    # Vendors in the field: each group is one vendor at one place, with one or two tabs.
    npc = []
    for gid in NPC:
        grp = groups[gid]
        level = gid[len('shop_common_'):][:len('map01_lv001')]
        tabs = []
        for sid in grp['shopIds']:
            s = shops[sid]
            assert s['shopRefreshType'] == 0, sid
            rows = []
            for x in s['shopGoodsIds']:
                g = goods[x]
                assert g['limitCount'] > 0 and g['limitCountRefreshType'] == 0, x
                rows.append({'goods': bundle(x), 'price': paid(g), 'full': g['price'], 'stock': g['limitCount']})
            tabs.append({'goods': rows})
        npc.append({'id': gid, 'name': names(grp['shopGroupName']), 'area': names(levels[level]['showName']),
                    'region': region(level), 'money': money_of([x for s in grp['shopIds'] for x in shops[s]['shopGoodsIds']]),
                    'tabs': tabs})

    # Stock Redistribution: per region three terminals, each with four levels that add goods.
    stock = []
    for gid in ('domainshop_map01', 'domainshop_map02'):
        dom = table('ShopGroupDomainTable')[gid]
        money = money_of([x for s in groups[gid]['shopIds'] for x in shops[s]['shopGoodsIds']])
        terminals = []
        for cid in dom['channelPartnerList']:
            ch = table('ShopChannelDevelopmentTable')[cid]
            assert ch['shopGroupId'] == gid
            lv_rows = []
            for lv in sorted(ch['channelLevelMap'], key=int):
                x = ch['channelLevelMap'][lv]
                assert x['costItemIdList'] == [money] and len(x['costItemNumList']) == 1, (cid, lv)
                staple, elastic = [], []
                for gx, n in zip(x['newGoodsList'], x['newGoodsNum'], strict=True):
                    g = goods[gx]
                    if gx.startswith('domainshop_goods_rand_'):
                        assert g['shopId'].startswith('domainshop_page_rand_')
                        elastic.append({'goods': bundle(gx)})
                        continue
                    assert g['shopId'].startswith('domainshop_page_com_') and g['limitCount'] == 0, gx
                    assert g['limitCountRefreshType'] in (0, 2) and g['goodsTagId'] in STOCK_TAGS, gx
                    staple.append({'id': gx, 'goods': bundle(gx), 'price': paid(g), 'full': g['price'], 'stock': n,
                                   'weekly': g['limitCountRefreshType'] == 2, 'tag': g['goodsTagId']})
                lv_rows.append({'level': int(lv), 'cost': x['costItemNumList'][0], 'staple': staple, 'elastic': elastic,
                                'elasticLimit': x['randGoodsBaseLimitUp'], 'elasticDaily': x['randGoodsDailyAddLimitUp']})
            terminals.append({'id': cid, 'name': names(ch['channelName']), 'area': names(levels[ch['levelId']]['showName']),
                              'levels': lv_rows})
        stock.append({'region': dom['domainId'], 'name': names(groups[gid]['shopGroupName']), 'money': money,
                      'terminals': terminals})

    # Credit Store: one good can appear at several discounts.
    (sid,) = groups['shop_spaceship_credit']['shopIds']
    s = shops[sid]
    assert (s['shopRefreshType'], s['shopRefreshCycleType']) == (1, 1)
    credit_goods = {}
    for x in s['shopGoodsIds']:
        g = goods[x]
        assert g['limitCount'] == 1 and g['limitCountRefreshType'] == 0, x
        key = json.dumps(bundle(x))
        c = credit_goods.setdefault(key, {'goods': bundle(x), 'price': g['price'], 'discounts': set()})
        assert c['price'] == g['price'], x
        c['discounts'].add(round(g['cnDiscount'], 2))
    refresh = [r['costItemCount1'] for r in sorted(table('ShopManualRefreshTable')['shop_spaceship_credit']['list'], key=lambda r: r['countIdx'])]
    credit_money = money_of(s['shopGoodsIds'])
    keep = table('MoneyConfigTable')[credit_money]['MoneyClearLimit']
    credit = {'name': names(groups['shop_spaceship_credit']['shopGroupName']), 'money': credit_money, 'refresh': refresh, 'carry': keep,
              'goods': sorted(({**c, 'discounts': sorted(c['discounts'], reverse=True)} for c in credit_goods.values()),
                              key=lambda c: (-c['price'], c['goods'][0]['item']))}

    # Talosite Exchange (Wuling), by tag.
    (sid,) = groups['shop_trstar']['shopIds']
    s = shops[sid]
    tal_rows = []
    for x in s['shopGoodsIds']:
        g = goods[x]
        assert g['limitCount'] > 0 and g['limitCountRefreshType'] == 0 and g['cnDiscount'] == 1.0, x
        lock = names(g['lockDesc']) if g['lockDesc']['id'] else None
        assert bool(lock) == bool(g['unlockConditions']), x
        tal_rows.append({'goods': bundle(x), 'price': paid(g), 'stock': g['limitCount'], 'tag': g['goodsTagId'], 'lock': lock})
    talosite = {'name': names(groups['shop_trstar']['shopGroupName']), 'money': money_of(s['shopGoodsIds']), 'goods': tal_rows,
                'tags': {t: names(tags_common[t]['tagName']) for t in dict.fromkeys(r['tag'] for r in tal_rows)}}

    # Innkeeping shop: three tabs; the first is drawn again each day.
    inn_tabs = []
    for sid in groups['shop_inn_management']['shopIds']:
        s = shops[sid]
        fixed, drawn = [], []
        for x in s['shopGoodsIds']:
            g = goods[x]
            assert g['limitCountRefreshType'] == 0, x
            row = {'goods': bundle(x), 'stock': g['limitCount']}
            if x.startswith('shop_random_'):
                assert sid == 'shop_inn_management_1'
                drawn.append(row)
            else:
                fixed.append({**row, 'price': paid(g), 'full': g['price']})
        inn_tabs.append({'name': names(s['shopName']), 'daily': (s['shopRefreshType'], s['shopRefreshCycleType']) == (1, 1),
                         'fixed': fixed, 'drawn': drawn})
    assert [t['daily'] for t in inn_tabs] == [True, False, False]
    free = table('ShopManualRefreshTable')['shop_inn_management']['list']
    assert [r['costItemCount1'] for r in free] == [0]
    inn = {'name': names(groups['shop_inn_management']['shopGroupName']),
           'money': money_of([x for s in groups['shop_inn_management']['shopIds'] for x in shops[s]['shopGoodsIds']]),
           'freeRefresh': len(free), 'tabs': inn_tabs}

    # Quota Exchange: only goods without a stock limit, which are always on sale.
    quota = []
    for sid in groups['shop_pay_token']['shopIds']:
        s = shops[sid]
        rows = []
        for x in s['shopGoodsIds']:
            g = goods[x]
            if g['limitCount']:
                continue
            assert g['cnDiscount'] == 1.0 and g['limitCountRefreshType'] == 0, x
            rows.append({'goods': bundle(x), 'price': paid(g)})
        quota.append({'name': names(s['shopName']), 'money': money_of(s['shopGoodsIds']), 'goods': rows})

    out = {'source': SOURCE,
           'regions': {d: names(domains[d]['domainName']) for d in ('domain_1', 'domain_2')},
           'npc': npc, 'stock': stock, 'credit': credit, 'talosite': talosite, 'inn': inn, 'quota': quota,
           'quotaName': names(groups['shop_pay_token']['shopGroupName']),
           'terms': {t: term(t) for t in TERMS},
           'stockTags': {t: names(tags[t]['tagName']) for t in STOCK_TAGS},
           'items': {i: names(items[i]['name']) for i in sorted(used)}}
    json.dump(out, open(os.path.join(ROOT, 'records', 'shops.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    n_stock = sum(len(lv['staple']) for s in stock for t in s['terminals'] for lv in t['levels'])
    print(f"{len(npc)} vendors ({sum(len(r['goods']) for v in npc for r in v['tabs'])} goods), {sum(len(s['terminals']) for s in stock)} "
          f"terminals ({n_stock} staple goods), Credit Store {len(credit['goods'])} goods, Talosite Exchange {len(tal_rows)}, "
          f"Innkeeping {sum(len(t['fixed']) + len(t['drawn']) for t in inn_tabs)}, Quota Exchange {sum(len(q['goods']) for q in quota)} always on sale")


if __name__ == '__main__':
    main()
