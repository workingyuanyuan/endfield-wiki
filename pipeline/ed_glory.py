"""Read the Path of Glory, the game's achievement medals, from the client tables and write
records/glory.json: the categories and their groups, and for each medal its levels with their
conditions, whether it can be Reforged, its Trim condition and whether it can verify Finality.

Usage: python3 -I pipeline/ed_glory.py
Reads cache/third/ed/<commit>/ (the commit of ed_extract.py). Tables: AchievementTable,
AchievementTypeTable and the text tables.
Medals of the Event category come from events: the record counts them and holds nothing else of them.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ed_extract import ROOT, SOURCE, TEXT, table  # noqa: E402
from gametext import clean  # noqa: E402

EVENT = 'achv_type_event'
TERMS = ['Path of Glory', 'Verification of Finality']
PROFILE = '-6825923844933739060'  # Profile, the card other players see (another text 'Profile' is a file)
# The rules as the game's own text gives them (text id: parts); checked here so that a change stops the build.
RULES = {
    '-8333541652286286791': ['engraved medals that can be earned', 'engraved medal showcase'],
    '8365717256308407914': ['Reforging the engraved medal changes its level and appearance'],
    '310565168965894312': ['can undergo Verification of Finality', 'only available to a number of rare medals'],
    '4594981174771372348': ['Complete Reforging', 'to verify Finality'],
    '-2265737117708730359': ['engraved medals of higher rarities are added', 'permanently removed and transferred to the new medal'],
    '9081525192950302598': ['Profile', 'Path of Glory (achievement medals)', 'displayed to other players'],
}
# Words of the rules in each language, each checked against a text of the game that uses it (text id, words).
RULE_TERMS = {
    'Engraved Medal': ('8365717256308407914', {'en': 'engraved medal', 'zh-TW': '蝕刻章', 'zh-CN': '蚀刻章', 'ja': '勲章', 'ko': '식각 훈장'}),
    'Reforge': ('8365717256308407914', {'en': 'Reforg', 'zh-TW': '重鍛', 'zh-CN': '重锻', 'ja': '改鋳', 'ko': '재단련'}),
    'Trim': ('-704491279447290548', {'en': 'Trim', 'zh-TW': '鍍層', 'zh-CN': '镀层', 'ja': '加工', 'ko': '코팅'}),
}
IMAGE = re.compile(r'<image="[^"]*"[^>]*>\s*')


def term(en):
    """Of the text ids that carry an English term, the one whose texts carry no markup."""
    ids = sorted(k for k, v in TEXT['en'].items() if v.strip() == en)
    assert ids, en
    plain = [k for k in ids if all('<' not in TEXT[lang].get(k, '<') for lang in TEXT)]
    k = (plain or ids)[0]
    return {lang: clean(TEXT[lang][k]) for lang in TEXT}


def names(ref):
    out = {lang: clean(TEXT[lang].get(str(ref['id']), '')) for lang in TEXT}
    assert all(out.values()), ref
    return out


def game(ref):
    out = {lang: re.sub(r'\s+', ' ', clean(IMAGE.sub('', TEXT[lang].get(str(ref['id']), '')))).strip() for lang in TEXT}
    assert all(out.values()), ref
    return out


def conditions(conds):
    """The texts of a list of conditions, each once: a condition per stage often repeats one text."""
    out = []
    for c in conds:
        g = game(c['desc'])
        if g not in out:
            out.append(g)
    return out


def main():
    for key, parts in RULES.items():
        t = TEXT['en'][key].replace('\n', ' ')
        for p in parts:
            assert p.lower() in t.lower(), (key, p, t)
    types = table('AchievementTypeTable')
    medals = table('AchievementTable')
    group_of = {}
    categories = []
    for c in sorted(types.values(), key=lambda c: c['categoryPriority']):
        groups = []
        for g in c['achievementGroupData']:
            group_of[g['groupId']] = c['categoryId']
            groups.append({'id': g['groupId'], 'name': names(g['groupName']) if g['groupName']['id'] else None})
        categories.append({'id': c['categoryId'], 'name': names(c['categoryName']), 'groups': groups,
                           'hidden': not c['noObtainCanView'],
                           'count': sum(1 for m in medals.values() if group_of.get(m['groupId']) == c['categoryId'])})
    assert sum(c['count'] for c in categories) == len(medals)

    out_medals = []
    for m in medals.values():
        cat = group_of[m['groupId']]
        if cat == EVENT:
            continue
        levels = []
        for _, lv in sorted(m['levelInfos'].items(), key=lambda kv: int(kv[0])):
            levels.append({'level': lv['achieveLevel'], 'conditions': conditions(lv['conditions'])})
        assert levels[0]['level'] == m['initLevel'], m['achieveId']
        # A medal with more than one level is Reforged from one to the next.
        assert m['canBeUpgraded'] == (len(levels) > 1), m['achieveId']
        row = {'id': m['achieveId'], 'category': cat, 'group': m['groupId'], 'order': m['order'],
               'name': names(m['name']), 'levels': levels}
        if m['canBePlated']:
            row['trim'] = conditions(m['plateConditions'])
            assert row['trim'], m['achieveId']
        else:
            assert not m['plateConditions'], m['achieveId']
        if m['applyRareEffect']:
            assert levels[-1]['level'] == 3, m['achieveId']
            row['finality'] = True
        out_medals.append(row)
    cat_order = {c['id']: k for k, c in enumerate(categories)}
    grp_order = {g['id']: k for c in categories for k, g in enumerate(c['groups'])}
    out_medals.sort(key=lambda r: (cat_order[r['category']], grp_order[r['group']], r['order'], r['id']))

    terms = {en: term(en) for en in TERMS}
    terms['Profile'] = {lang: clean(TEXT[lang][PROFILE]) for lang in TEXT}
    for en, (key, word) in RULE_TERMS.items():
        for lang, w in word.items():
            assert w.lower() in TEXT[lang][key].lower(), (en, lang, w)
        terms[en] = dict(word, en=word['en'] if en == 'Engraved Medal' else en)
    out = {'source': SOURCE, 'categories': categories, 'medals': out_medals, 'terms': terms}
    json.dump(out, open(os.path.join(ROOT, 'records', 'glory.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(f"{len(categories)} categories, {len(medals)} medals, {len(out_medals)} written "
          f"({sum('trim' in r for r in out_medals)} can be Trimmed, {sum(len(r['levels']) > 1 for r in out_medals)} Reforged, "
          f"{sum('finality' in r for r in out_medals)} verify Finality)")


if __name__ == '__main__':
    main()
