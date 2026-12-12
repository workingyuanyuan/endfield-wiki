"""Read operator trust, the trust levels, the gift rules, the operator gifts and every operator's
hobbies and gift preference from the client tables and write records/trust.json.

Usage: python3 -I pipeline/ed_trust.py
Reads cache/third/ed/<commit>/ (the commit of ed_extract.py). Tables: SpaceshipCharRelationLevelTable,
SpaceshipConst, SpaceshipCharGiftGainRatio, GiftItemTable, TagDataTable, TagGroupDataTable,
CharacterTagTable, CharGrowthTable, InnManagementConst, ItemTable and the text tables.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ed_extract import OPS, ROOT, SOURCE, TEXT, names, table  # noqa: E402

# Terms by their English and Traditional Chinese text, where one English word has several texts.
TERMS = {'Trust': '信賴值', 'Attribute Increase': '能力值提升', 'Ability Matrix': '天賦陣列', 'Stock Redistribution': '物資調度',
         'Gift': '禮物', 'Operator Gifts': '幹員禮物', 'Control Nexus': '總控中樞', 'Innkeeping': '客棧經營', 'Popular': '流行品',
         'Dijiang': '帝江號'}
# The rules as the game's own text gives them; checked here so that a change of the rule stops the build.
RULES = {
    '-582437460639264301': ['Operators will only accept gifts that match their hobbies',
                            'Gifts that match the operator\'s preferences or are currently popular also let you earn more trust',
                            'Gifts will only remain popular for a while',
                            'Every operator has a daily limit on the amount of trust that can be earned through gifting',
                            'subsequent gifts will give less trust'],
    '-4043956488238604866': ['Raise your operators\' trust to unlock more skills and profile data',
                             'by assigning them to the Dijiang Control Nexus'],
    '-6203934063887078539': ['Even when the Endministrator is not aboard Dijian'],
}


def pick(en, zh):
    ids = sorted(k for k, v in TEXT['en'].items() if v == en and TEXT['zh-TW'].get(k) == zh)
    assert ids, (en, zh)
    return {lang: TEXT[lang][ids[0]].strip() for lang in TEXT}


def main():
    const = table('SpaceshipConst')
    items = table('ItemTable')
    tags = table('TagDataTable')
    groups = table('TagGroupDataTable')

    for key, parts in RULES.items():
        t = TEXT['en'][key].replace('\n', ' ')
        for p in parts:
            assert p.lower() in t.lower(), (key, p, t)

    levels = [{'level': v['relationLevel'], 'trust': v['favorability'], 'name': names(v['favorDesc'])}
              for v in sorted(table('SpaceshipCharRelationLevelTable').values(), key=lambda v: v['relationLevel'])]
    assert levels[-1]['trust'] == const['maxFavorability'], levels

    # Gifting: a gift gives favorablePoint; one whose preference tag the operator does not have gives
    # notMatchDomainGiftRatio of it. The daily tiers: up to maxLimit trust in a day, gifts count at gainRatio.
    gifts = table('GiftItemTable')
    points = {g['favorablePoint'] for g in gifts.values()}
    assert len(points) == 1, points
    point = points.pop()
    assert const['favoriteGiftRatio'] == 1.0
    other = round(point * const['notMatchDomainGiftRatio'], 6)
    tiers = [{'upTo': v['maxLimit'], 'ratio': v['gainRatio']} for v in sorted(table('SpaceshipCharGiftGainRatio').values(), key=lambda v: v['id'])]
    assert [t['upTo'] for t in tiers] == sorted(t['upTo'] for t in tiers)

    # Attribute Increase nodes of the Ability Matrix: one per Elite stage, each needing trust.
    nodes = set()
    for cid, g in table('CharGrowthTable').items():
        if cid not in OPS or OPS[cid]['slug'] == 'endministrator':
            continue
        seq = tuple(sorted((n['attributeNodeInfo']['breakStage'], n['attributeNodeInfo']['favorability'])
                           for n in g['talentNodeMap'].values() if n['nodeType'] == 3))
        nodes.add(seq)
    assert len(nodes) == 1, nodes
    attribute = [{'elite': e, 'trust': f} for e, f in nodes.pop()]

    # Si gains trust from each Innkeeping round by its stars (0 to 5).
    inn = table('InnManagementConst')
    assert OPS[inn['jsspsiCharId']]['slug'] == 'si'
    innkeeping = inn['jsspsiFavorabilityReward']

    group = {g: names(groups[g]['tagGroupName']) for g in ('tag_group_hobby', 'tag_group_giftperfer')}
    tag = lambda t: names(tags[t]['tagName'])  # noqa: E731
    used = set()
    gift_rows = []
    for gid, g in gifts.items():
        assert len(g['tagList']) == 2 and all(tags[t]['tagGroupId'] == 'tag_group_hobby' for t in g['tagList']), gid
        used.update(g['tagList'] + [g['giftPreferTag']])
        gift_rows.append({'id': gid, 'name': names(items[gid]['name']), 'rarity': items[gid]['rarity'],
                          'hobbies': g['tagList'], 'preference': g['giftPreferTag']})
    gift_rows.sort(key=lambda g: (g['preference'], g['id']))

    ops = []
    for cid, t in table('CharacterTagTable').items():
        if cid not in OPS or OPS[cid]['slug'] == 'endministrator':
            continue
        assert len(t['hobbyTagIds']) == 2 and len(t['giftPreferTagId']) == 1, cid
        used.update(t['hobbyTagIds'] + t['giftPreferTagId'])
        ops.append({'slug': OPS[cid]['slug'], 'hobbies': t['hobbyTagIds'], 'preference': t['giftPreferTagId'][0]})
    assert len(ops) == len(OPS) - 1, (len(ops), len(OPS))
    ops.sort(key=lambda o: o['slug'])

    out = {'source': SOURCE, 'levels': levels, 'maxTrust': const['maxFavorability'], 'attribute': attribute,
           'gift': {'point': point, 'other': other, 'tiers': tiers}, 'innkeeping': innkeeping,
           'gifts': gift_rows, 'operators': ops, 'groups': group,
           'tags': {t: tag(t) for t in sorted(used)},
           'terms': {en: pick(en, zh) for en, zh in TERMS.items()}}
    json.dump(out, open(os.path.join(ROOT, 'records', 'trust.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(f"{len(levels)} trust levels to {out['maxTrust']}, {len(gift_rows)} gifts, {len(ops)} operators, "
          f"gift {point} / {other} trust, daily tiers {[t['upTo'] for t in tiers]}")


if __name__ == '__main__':
    main()
