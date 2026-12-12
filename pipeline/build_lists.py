"""Write the lookup pages that come from records: names, weapons, Dijiang, recipes, enemies, Sanity,
materials, Authority and Exploration Levels, trust and gifts, Etchspace Salvage, Innkeeping, Path of Glory, Crafting,
Trial of Swordmancy, Typhoeus's Archery Range, collectibles by area, Umbral Monument, shops.

Usage: python3 -I pipeline/build_lists.py
Reads records/ only and writes src/content/docs/systems/{names,weapons,dijiang,enemies,sanity,materials,authority-level,trust,
etchspace-salvage,innkeeping,path-of-glory,crafting,
trial-of-swordmancy,archery-range,collectibles,umbral-monument,shops}.md
and aic/recipes.md in English, Traditional Chinese, Japanese and Korean (zh-tw/, ja/, ko/).
Run scripts/to-zh-cn.py afterwards. Do not edit those pages by hand.
"""
import os
import re
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_pages as bp  # noqa: E402
from build_pages import EN, ZH, JA, KO, LANGS, FOLDER, MAX_DESC, OPS, TODAY, J, K, josa, link, load, quote  # noqa: E402
from build_pages import TOPIC, SUBJ, OBJ, AND, TO  # noqa: E402
from gametext import inline  # noqa: E402

CN = 'zh-CN'
COP = ('이다', '다')
WEAPONS = load('weapons.json')
WLV = load('weapon-levels.json')
# A record whose id is another weapon's id plus a suffix (wpn_sword_0021_ink) is a second
# model of that weapon: same name, rarity and stats in the game tables (checked 2026-11-22
# against WeaponBasicTable and ItemTable of rmxlinux/EndfieldData). It is one weapon.
_ids = {w['id'] for w in WEAPONS}
WEAPONS = [w for w in WEAPONS if not any(w['id'].startswith(i + '_') for i in _ids)]
GAME = {EN: 'Arknights: Endfield', ZH: '《明日方舟：終末地》', JA: '『アークナイツ：エンドフィールド』', KO: '《명일방주: 엔드필드》'}


def chooser(lang):
    return lambda en, zh, ja, ko: {EN: en, ZH: zh, JA: ja, KO: ko}[lang]


def front(lang, titles, desc, applies, caveat, effective, sources, verified=TODAY):
    """Frontmatter. titles maps en, zh-TW, zh-CN, ja and ko to the page's title in each."""
    title = titles[lang]
    assert len(desc) <= MAX_DESC[lang], (title, len(desc), desc)
    aliases = bp.aliases_of(titles, title)
    fm = ['---', f'title: {quote(title)}', f'description: {quote(desc)}', f'appliesTo: {quote(applies)}', f'caveat: {quote(caveat)}',
          f'lastVerified: {verified}', f'effectiveDate: {effective}', 'aliases:'] + [f'  - {quote(a)}' for a in aliases] + ['sources:']
    for t, u in sources:
        fm += [f'  - title: {quote(t)}', f'    url: {u}']
    return fm + ['---', '']


def write(section, slug, lang, lines):
    folder = os.path.join(bp.DOCS, FOLDER[lang], section)
    os.makedirs(folder, exist_ok=True)
    open(os.path.join(folder, slug + '.md'), 'w', encoding='utf8').write('\n'.join(lines) + '\n')


def op_link(slug, lang):
    return link(lang, OPS[slug]['name'][lang], f'operators/{slug}')


def distinct(rows):
    seen, out = set(), []
    for r in rows:
        if r[EN] not in seen:
            seen.add(r[EN])
            out.append(r)
    return out


def names(lang):
    L = chooser(lang)
    titles = {EN: 'Names in three scripts', ZH: '名稱對照', CN: '名称对照', JA: '名称対照', KO: '명칭 대조'}
    desc = L(f"Arknights: Endfield's {len(OPS)} operators and their classes, elements, weapons, factions and races in three scripts.",
             f'《明日方舟：終末地》{len(OPS)} 名幹員及其職業、屬性、武器類型、陣營與種族的三種文字名稱。',
             f"{GAME[JA]}のオペレーター{len(OPS)}人と職業、属性、武器の種類、能力値、陣営、種族の日本語・英語・中国語名。",
             f"{GAME[KO]} 오퍼레이터 {len(OPS)}명과 직업, 속성, 무기 유형, 능력치, 진영, 종족의 한국어·영어·중국어 이름.")
    caveat = L("Rossi is 洛西 in Traditional Chinese and 洛茜 in Simplified Chinese: a different character, not a conversion between scripts.",
               '洛西的簡體中文名是洛茜，用字不同，不只是繁簡轉換。',
               f"{OPS['rossi']['name'][JA]}の中国語名は繁体字で洛西、簡体字で洛茜と字が異なり、字体の変換ではない。",
               f"{OPS['rossi']['name'][KO]}의 중국어 이름(번체 洛西, 간체 洛茜)은 번체·간체 변환이 아니라 서로 다른 글자이다.")
    sources = [(L('Official operator list (Gryphline)', '官方幹員列表 (Gryphline)', '公式オペレーター一覧（Gryphline）', '공식 오퍼레이터 목록(Gryphline)'), 'https://endfield.gryphline.com/en-us/operator'),
               (L('Official operator list, Simplified Chinese (Hypergryph)', '官方幹員列表，簡體中文 (Hypergryph)', '公式オペレーター一覧、簡体字中国語（Hypergryph）', '공식 오퍼레이터 목록, 간체 중국어(Hypergryph)'), 'https://endfield.hypergryph.com/operator'),
               (L('warfarin.wiki, Operators (game data 1.7)', 'warfarin.wiki 幹員列表（遊戲資料 1.7）', 'warfarin.wiki、オペレーター一覧（ゲームデータ 1.7）', 'warfarin.wiki, 오퍼레이터 목록(게임 데이터 1.7)'), 'https://warfarin.wiki/en/operators')]
    out = front(lang, titles, desc, L('Arknights: Endfield, global service, Version 1.7; names from game data 1.7 in three languages', '《明日方舟：終末地》國際版，1.7 版；名稱出自三種語言的遊戲資料 1.7',
                                      f"{GAME[JA]}グローバル版、バージョン1.7。名称は各言語のゲームデータ 1.7 による", f"{GAME[KO]} 글로벌 서비스, 1.7 버전. 이름은 각 언어의 게임 데이터 1.7 기준"),
                caveat, TODAY, sources)
    head = L('| English | 繁體中文 | 簡體中文 |', '| English | 繁體中文 | 簡體中文 |', '| 日本語 | 英語 | 繁体字中国語 | 簡体字中国語 |', '| 한국어 | 영어 | 중국어 번체 | 중국어 간체 |')
    rule = '| --- | --- | --- |' if lang in (EN, ZH) else '| --- | --- | --- | --- |'

    def row(r, first=None):
        first = first or r[lang if lang in (JA, KO) else EN]
        return f"| {first} | {r[ZH]} | {r[CN]} |" if lang in (EN, ZH) else f"| {first} | {r[EN]} | {r[ZH]} | {r[CN]} |"
    out += ['',
            L('## Operators', '## 幹員', f"## {J('Operators')}", f"## {K('Operators')}"), '', head, rule]
    for slug in sorted(OPS):
        n = OPS[slug]['name']
        out.append(row(n, link(lang, n[EN if lang in (EN, ZH) else lang], f'operators/{slug}')))
    ops = list(OPS.values())
    for key, en_h, zh_h, term in (('class', 'Classes', '職業', 'Class'), ('element', 'Elements', '屬性', 'Element'), ('weapon', 'Weapon types', '武器類型', 'Weapon Type'),
                                  ('faction', 'Factions', '陣營', 'Faction'), ('race', 'Races', '種族', 'Race')):
        out += ['', L(f'## {en_h}', f'## {zh_h}', f'## {J(term)}', f'## {K(term)}'), '', head, rule]
        for r in sorted(distinct([o[key] for o in ops]), key=lambda r: r[EN]):
            out.append(row(r))
    attrs = distinct([o['mainAttr'] for o in ops] + [o['subAttr'] for o in ops])
    out += ['', L('## Attributes', '## 能力值', '## 能力値', '## 능력치'), '', head, rule] + [row(r) for r in sorted(attrs, key=lambda r: r[EN])]
    promo = distinct([p['name'] for o in ops for p in o['promotions']])
    out += ['', L('## Promotion stages', '## 精英化階段', '## 昇進段階', '## 정예화 단계'), '', head, rule] + [row(r) for r in promo]
    write('systems', 'names', lang, out)


def weapons(lang):
    L = chooser(lang)
    total = len(WEAPONS)
    titles = {EN: 'Weapons list', ZH: '武器列表', CN: '武器列表', JA: '武器一覧', KO: '무기 목록'}
    top = max(WLV['atk'][w['id']]['level90'] for w in WEAPONS)
    atk_d = WLV['terms']['Base ATK'][lang]
    desc = L(f'Arknights: Endfield has {total} weapons in Version 1.7; their base ATK at level 90 reaches {top}.',
             f'《明日方舟：終末地》1.7 版共有 {total} 把武器，90 級{atk_d}最高 {top}。',
             f"{GAME[JA]}のバージョン1.7の武器は{total}種。レベル90の{atk_d}は最高{top}。",
             f"{GAME[KO]} 1.7 버전의 무기는 {total}종이며, 90레벨 {atk_d}은 최고 {top}이다.")
    fans = {}
    for slug, rec in bp.RECOMMEND['operators'].items():
        for wid in rec['weapons']:
            fans.setdefault(wid, []).append(slug)
    sep = bp.sep_of(lang)
    caveat = L('Operator headhunting gives no weapons. Each pull gives Arsenal Tickets, which are spent on Arsenal Issues; 6-star weapons come from Arsenal Issues and the Arsenal Exchange.',
               '幹員尋訪不會出武器。每次尋訪會給武庫配額，用於武庫申領；6 星武器來自武庫申領與兌換。',
               f"オペレーターの{J('Headhunting')}では武器は出ない。1回引くごとに{J('Arsenal Ticket')}がもらえ、{J('Arsenal Issue')}に使う。星6武器は{J('Arsenal Issue')}と{J('Arsenal Exchange')}で手に入る。",
               f"오퍼레이터 {K('Headhunting')}에서는 무기가 나오지 않는다. 1회 뽑을 때마다 {josa(K('Arsenal Ticket'), OBJ)} 받으며, {K('Arsenal Issue')}에 사용한다. 6성 무기는 {josa(K('Arsenal Issue'), AND)} {K('Arsenal Exchange')}에서 얻는다.")
    b7012 = next(b for b in bp.ALL if b['notice'] == '7012')['name']
    sources = [(L('warfarin.wiki, Weapons (game data 1.7)', 'warfarin.wiki 武器列表（遊戲資料 1.7）', 'warfarin.wiki、武器一覧（ゲームデータ 1.7）', 'warfarin.wiki, 무기 목록(게임 데이터 1.7)'), 'https://warfarin.wiki/en/weapons'),
               (L('The Hearth Fire Beckons the Starry Flow Chartered Headhunting (Arsenal Tickets)', '「煙火邀星河」特許尋訪說明（武庫配額）',
                  f"「{b7012[JA]}」{J('Chartered Headhunting')}のお知らせ（{J('Arsenal Ticket')}）", f"「{b7012[KO]}」 {K('Chartered Headhunting')} 안내({K('Arsenal Ticket')})"), 'https://endfield.gryphline.com/en-us/news/7012'),
               (bp.GAME_TABLES[1][lang], bp.GAME_TABLES[0])]
    out = front(lang, titles, desc, L('Arknights: Endfield, global service, Version 1.7; list from game data 1.7', '《明日方舟：終末地》國際版，1.7 版；列表出自遊戲資料 1.7',
                                      f"{GAME[JA]}グローバル版、バージョン1.7。一覧はゲームデータ 1.7 による", f"{GAME[KO]} 글로벌 서비스, 1.7 버전. 목록은 게임 데이터 1.7 기준"),
                caveat, '2026-11-04', sources, verified='2026-12-12')
    types = []
    for w in WEAPONS:
        if w['type'][EN] not in [t[EN] for t in types]:
            types.append(w['type'])
    types.sort(key=lambda t: t[EN])
    count = Counter((w['type'][EN], w['rarity']) for w in WEAPONS)
    rar = sorted({w['rarity'] for w in WEAPONS}, reverse=True)
    es_j, es_k = J('Essence Stats'), K('Essence Stats')
    out += ['',
            L('## Counts by type and rarity', '## 各類型與稀有度的數量', f"## 種類と{J('Rarity')}ごとの数", f"## 유형과 {K('Rarity')}별 수"), '',
            '| ' + L('Type', '類型', '種類', '유형') + ' | ' + ' | '.join(L(f'{r}-star', f'{r} 星', f'星{r}', f'{r}성') for r in rar) + ' | ' + L('Total', '合計', '合計', '합계') + ' |',
            '| --- |' + ' --- |' * (len(rar) + 1)]
    for t in types:
        row = [count[(t[EN], r)] for r in rar]
        out.append(f"| {t[lang]} | " + ' | '.join(str(x) for x in row) + f' | {sum(row)} |')
    out += ['', L('## Essence stats', '## 基質詞條', f'## {es_j}', f'## {es_k}'), '',
            L('An operator uses one weapon type. Each 4- to 6-star weapon has three Essence stats, an attribute, a secondary stat and a skill stat, and an Essence raises the weapon skill of each stat it carries; 3-star weapons have none.',
              '每名幹員只使用一種武器類型。4 到 6 星武器各有三個基質詞條：能力值、副屬性與技能詞條，基質帶有哪個詞條，就提升對應的武器技能；3 星武器沒有基質詞條。',
              f"オペレーターが使う{J('Weapon Type')}は1つである。星4〜6の武器には{es_j}が3つ（能力値、サブ、スキルが1つずつ）あり、{J('Essence')}は持っている{es_j}ごとに対応する{J('Weapon Skill')}を強化する。星3の武器には{es_j}がない。",
              f"오퍼레이터가 사용하는 {K('Weapon Type')}은 하나이다. 4~6성 무기에는 {josa(es_k, SUBJ)} 3개(능력치, 보조, 스킬 각 1개) 있으며, {josa(K('Essence'), TOPIC)} 지닌 {es_k}마다 대응하는 {josa(K('Weapon Skill'), OBJ)} 강화한다. 3성 무기에는 {josa(es_k, SUBJ)} 없다.")]
    # Levels and base ATK (records/weapon-levels.json, ed_weapon_levels.py).
    atk_t, gold = WLV['terms']['Base ATK'][lang], WLV['terms']['T-Creds'][lang]
    wexp = L('Weapon EXP', '武器經驗', '武器EXP', '무기 경험치')
    tuning = L('Tuning', '突破', '突破', '돌파')
    ml = link(lang, L('Materials list', '材料列表', '素材一覧', '재료 목록'), 'systems/materials')
    at90 = {}
    for w in WEAPONS:
        at90.setdefault(w['rarity'], set()).add(WLV['atk'][w['id']]['level90'])
    assert all(len(at90[r]) == 1 for r in (3, 4, 5)), at90
    a3, a4, a5 = (next(iter(at90[r])) for r in (3, 4, 5))
    lo6, hi6 = min(at90[6]), max(at90[6])
    out += ['', L(f'## Weapon levels and {atk_t}', f'## 武器等級與{atk_t}', f'## 武器のレベルと{atk_t}', f'## 무기 레벨과 {atk_t}'), '',
            L(f'Every weapon reaches level 90 with the same weapon EXP and {gold}, whatever its rarity; {tuning} at levels 20, 40, 60 and 80 costs materials on top ({ml}).',
              f'每把武器升到 90 級所需的武器經驗與{gold}都相同，與稀有度無關；在 20、40、60、80 級{tuning}另需材料（{ml}）。',
              f"武器を90レベルまで上げるのに必要な武器EXPと{gold}は、{J('Rarity')}にかかわらずすべての武器で同じである。レベル20、40、60、80での{tuning}には別に素材が必要である（{ml}）。",
              f"무기를 90레벨까지 올리는 데 필요한 무기 경험치와 {josa(gold, SUBJ)} {K('Rarity')}와 관계없이 모든 무기에서 같다. 20, 40, 60, 80레벨의 {tuning}에는 따로 재료가 필요하다({ml})."), '',
            L(f'| Level | {wexp} from level 1 | {gold} from level 1 |', f'| 等級 | 從 1 級起的{wexp} | 從 1 級起的{gold} |',
              f'| レベル | レベル1からの{wexp} | レベル1からの{gold} |', f'| 레벨 | 1레벨부터의 {wexp} | 1레벨부터의 {gold} |'), '| --- | --- | --- |']
    for r in WLV['levels']:
        out.append(f"| {r['level']} | {r['exp']:,} | {r['gold']:,} |")
    out += ['', L(f'{atk_t} rises with the weapon\'s level. At level 90 it is {a3} for every 3-star weapon, {a4} for every 4-star weapon, {a5} for every 5-star weapon and {lo6} to {hi6} for 6-star weapons.',
                  f'{atk_t}隨武器等級提升。90 級時，3 星武器都是 {a3}，4 星武器都是 {a4}，5 星武器都是 {a5}，6 星武器為 {lo6} 至 {hi6}。',
                  f"{atk_t}は武器のレベルとともに上がる。レベル90では、星3の武器はすべて{a3}、星4はすべて{a4}、星5はすべて{a5}、星6は{lo6}～{hi6}である。",
                  f"{josa(atk_t, TOPIC)} 무기 레벨에 따라 오른다. 90레벨에서 3성 무기는 모두 {a3}, 4성은 모두 {a4}, 5성은 모두 {a5}이고, 6성 무기는 {lo6}~{hi6}이다.")]
    atk_h = L(f'{atk_t}, level 1 → 90', f'{atk_t}（1 → 90 級）', f'{atk_t}（Lv1 → 90）', f'{atk_t}(1 → 90레벨)')
    for t in types:
        out += ['', f"## {t[lang]}", '',
                L(f"{t[EN]} is {t[ZH]} in Traditional Chinese and {t[CN]} in Simplified Chinese.", f"{t[ZH]}的英文是 {t[EN]}。",
                  f"{t[JA]}の英語名は {t[EN]} である。", f"{t[KO]}의 영어 이름은 ‘{t[EN]}’이다."), '',
                L(f'| English | 繁體中文 | 簡體中文 | Rarity | {atk_h} | Essence stats | Recommended in game for |', f'| English | 繁體中文 | 簡體中文 | 稀有度 | {atk_h} | 基質詞條 | 遊戲推薦的幹員 |',
                  f"| 日本語 | 英語 | {J('Rarity')} | {atk_h} | {es_j} | ゲーム内{J('Recommended')}オペレーター |", f"| 한국어 | 영어 | {K('Rarity')} | {atk_h} | {es_k} | 게임 내 {K('Recommended')} 오퍼레이터 |"),
                '| --- | --- | --- | --- | --- | --- | --- |' if lang in (EN, ZH) else '| --- | --- | --- | --- | --- | --- |']
        for w in WEAPONS:
            if w['type'][EN] == t[EN]:
                tags = bp.ESSENCE['weapons'].get(w['id'])
                stats = sep.join(bp.ESSENCE['stats'][x]['name'][lang] for x in tags) if tags else L('None', '無', 'なし', '없음')
                assert tags or w['rarity'] == 3, w['id']
                who = sep.join(OPS[o]['name'][lang] for o in fans.get(w['id'], []))
                a = WLV['atk'][w['id']]
                atk = f"{a['level1']} → {a['level90']}"
                if lang in (EN, ZH):
                    out.append(f"| {w['name'][EN]} | {w['name'][ZH]} | {w['name'][CN]} | {w['rarity']} | {atk} | {stats} | {who} |")
                else:
                    out.append(f"| {w['name'][lang]} | {w['name'][EN]} | {w['rarity']} | {atk} | {stats} | {who} |")
    write('systems', 'weapons', lang, out)


def recipes(lang):
    L = chooser(lang)
    data = load('recipes.json')
    items = data['items']
    fac = {f['id']: f['name'] for f in load('facilities.json')}
    fac.update(data.get('machines', {}))  # facilities that are not in facilities.json (Forge of Equilibrium)
    fill = [k for k, v in fac.items() if v[EN] == 'Filling Unit']
    sep_unit = [k for k, v in fac.items() if v[EN] == 'Separating Unit']
    I = lambda i: items[i][lang]  # noqa: E731
    # Merge recipes that differ only in the facility (Reactor and Expanded Crucible).
    merged = {}
    n_fill = n_sep = 0
    bag = lambda xs: tuple(sorted((x['id'], x['count']) for x in xs))  # noqa: E731
    emptied = {(bag(r['inputs']), bag(r['outputs'])) for r in data['recipes'] if r['machine'] in sep_unit}
    for r in data['recipes']:
        if r['machine'] in sep_unit:
            n_sep += 1
            continue
        if r['machine'] in fill and (bag(r['outputs']), bag(r['inputs'])) in emptied:
            n_fill += 1  # a container filled with a fluid or gas, which the Separating Unit empties again
            continue
        key = (tuple((x['id'], x['count']) for x in r['inputs']), tuple((x['id'], x['count']) for x in r['outputs']), r['seconds'])
        merged.setdefault(key, [])
        if fac[r['machine']] not in merged[key]:
            merged[key].append(fac[r['machine']])
    rows = sorted(merged.items(), key=lambda kv: (items[kv[0][1][0][0]][EN].lower(), kv[0][2]))
    products = {k[1][0][0] for k, _ in rows}
    np_, nr = len(products), len(rows)
    titles = {EN: 'Recipes by product', ZH: '依產品查配方', CN: '依产品查配方', JA: '製品別レシピ', KO: '제품별 제작법'}
    desc = L(f"Arknights: Endfield's AIC makes {np_} products in its facilities, each from one or more recipes.",
             f'《明日方舟：終末地》的集成工業以設施依配方製造 {np_} 種產品。',
             f"{GAME[JA]}の{J('AIC')}は{J('Facility')}でレシピから製品{np_}種を作る。",
             f"{GAME[KO]} {K('AIC')}은 {K('Facility')}에서 제작법으로 제품 {np_}종을 만든다.")
    caveat = L('Times are per run of one facility; one product can have several recipes.',
               '時間是單一設施做一次的時間；同一產品可以有多個配方。',
               f"時間は{J('Facility')}1台が1回生産する時間である。1つの製品に複数のレシピがあることもある。",
               f"시간은 {K('Facility')} 1대가 한 번 생산하는 시간이다. 한 제품에 제작법이 여러 개 있을 수 있다.")
    sources = [(L('Recipe table FactoryMachineCraftTable (game data 1.7)', '配方表 FactoryMachineCraftTable（遊戲資料 1.7）',
                  'レシピ表 FactoryMachineCraftTable（ゲームデータ 1.7）', '제작법 표 FactoryMachineCraftTable(게임 데이터 1.7)'),
                bp.GAME_TABLES[0].replace('/tree/', '/blob/') + '/FactoryMachineCraftTable.json')]
    out = front(lang, titles, desc, L('Arknights: Endfield, global service, Version 1.7; recipes from game data 1.7', '《明日方舟：終末地》國際版，1.7 版；配方出自遊戲資料 1.7',
                                      f"{GAME[JA]}グローバル版、バージョン1.7。レシピはゲームデータ 1.7 による", f"{GAME[KO]} 글로벌 서비스, 1.7 버전. 제작법은 게임 데이터 1.7 기준"),
                caveat, TODAY, sources)
    sep = bp.sep_of(lang)
    either = L(' or ', '或', 'または', ' 또는 ')
    citrome = {lang2: items['item_bottled_food_1'][lang2].rstrip('Ⅰ') for lang2 in (JA, KO)}
    buck = {lang2: items['item_bottled_rec_hp_1'][lang2].rstrip('Ⅰ') for lang2 in (JA, KO)}
    fj, fk, sj, sk = J('Filling Unit'), K('Filling Unit'), J('Separating Unit'), K('Separating Unit')
    out += [L('## Recipes', '## 配方', '## レシピ', '## 제작법'), '',
            L(f"Not counting filling and emptying containers, the products have {nr} recipes. The Filling Unit puts a fluid or gas into an empty bottle or canister ({n_fill} recipes), and the Separating Unit empties it again ({n_sep} recipes); a filled container keeps the container's name. The Filling Unit also makes new things, such as drinks, Canned Citrome and Buck Capsules.",
              f"不含裝填與清空容器，這些產品共有 {nr} 個配方。灌裝機把液體或氣體裝進空瓶或空罐（{n_fill} 個配方），拆解機再把它們清空（{n_sep} 個配方）；裝滿的容器沿用容器本身的名稱。灌裝機也做出新東西，例如瓶裝飲料、柑實罐頭與蕎癒膠囊。",
              f"容器への充填と取り出しを除くと、これらの製品のレシピは{nr}件である。{fj}は液体や気体を空のボトルや缶に詰め（レシピ{n_fill}件）、{sj}はそれを再び空にする（レシピ{n_sep}件）。中身の入った容器は容器と同じ名前のままである。{fj}は{J('Drinks')}、{citrome[JA]}、{buck[JA]}など新しいものも作る。",
              f"용기 충전과 비우기를 제외하면 이 제품들의 제작법은 {nr}개이다. {josa(fk, TOPIC)} 액체나 기체를 빈 병이나 캔에 채우고(제작법 {n_fill}개), {josa(sk, TOPIC)} 이를 다시 비운다(제작법 {n_sep}개). 내용물이 든 용기는 용기와 같은 이름을 쓴다. {josa(fk, TOPIC)} {K('Drinks')}, {citrome[KO]}, {buck[KO]}처럼 새로운 것도 만든다."), '',
            L('| Product | Made in | Inputs | Output | Time |', '| 產品 | 英文 | 設施 | 原料 | 產出 | 時間 |', f"| 製品 | 英語 | {J('Facility')} | 原料 | 産出 | 時間 |", f"| 제품 | 영어 | {K('Facility')} | 재료 | 산출 | 시간 |"),
            '| --- | --- | --- | --- | --- |' if lang == EN else '| --- | --- | --- | --- | --- | --- |']
    unit = L(' s', ' 秒', '秒', '초')
    for (ins, outs, secs), machines in rows:
        made = either.join(m[lang] for m in machines)
        inp = sep.join(f'{I(i)} ×{c}' for i, c in ins)
        outp = sep.join(f'{I(i)} ×{c}' for i, c in outs)
        main = outs[0][0]
        if lang == EN:
            out.append(f'| {I(main)} | {made} | {inp} | {outp} | {secs}{unit} |')
        else:
            out.append(f'| {I(main)} | {items[main][EN]} | {made} | {inp} | {outp} | {secs}{unit} |')
    write('aic', 'recipes', lang, out)


DIJIANG = load('dijiang.json')
# Endfield Talos Wiki, OMV Dijiang (revision of 2026-10-23, read 2026-12-11): the costs, MFG Loads, slots,
# credits and times agree with the tables; its yields per seed differ for four materials.
DIJIANG_WIKI = 'https://endfield.wiki.gg/wiki/OMV_Dijiang'
WIKI_THREE = ['Pink Bolete', 'Red Bolete', 'Kalkonyx', 'Auronyx']


def hms(sec):
    return f'{sec // 3600}:{sec % 3600 // 60:02}:{sec % 60:02}'


def dijiang_numbers(lang):
    """The sections on levels, costs, MFG Plans and Growth Plans of the Dijiang page."""
    L = chooser(lang)
    D = DIJIANG
    sep = bp.sep_of(lang)
    I = lambda i: inline(D['items'][i][lang])  # noqa: E731
    T = lambda en: inline(D['terms'][en][lang])  # noqa: E731
    R = lambda k: inline(D['terms']['rooms'][k][lang])  # noqa: E731
    N = lambda d: inline(d[lang])  # noqa: E731
    nx, mfg, grow, rec = R('control'), R('manufacturing'), R('growth'), R('reception')
    load_, mplan, gplan, cx = T('MFG Load'), T('MFG Plan'), T('Growth Plan'), T('Clue Exchange')
    by_en = {v['en']: k for k, v in D['items'].items()}

    def cost(c):
        return sep.join(f"{I(x['item'])} ×{x['count']:,}" for x in c) or '—'

    def lv(n):
        return f'Lv.{n}'
    built = lambda room: L(f'{room} can be built', f'可建造{room}', f'{room}を建設可能', f'{room} 건설 가능')  # noqa: E731
    out = [L('## Levels and upgrade costs', '## 等級與升級費用', '## レベルと強化費用', '## 레벨과 업그레이드 비용'), '',
           L(f"Dijiang has room for {D['cabins']['manufacturing']} {mfg}s and {D['cabins']['growth']} {grow}. The {nx}'s level caps the other cabins' levels. Each row's cost is what building the cabin (Lv.1) or upgrading it to that level takes.",
             f"帝江號可建 {D['cabins']['manufacturing']} 座{mfg}與 {D['cabins']['growth']} 座{grow}。{nx}的等級決定其他艙室的等級上限。每列的費用是建造（Lv.1）或升到該等級所需。",
             f"{J('Dijiang')}には{mfg}を{D['cabins']['manufacturing']}つ、{grow}を{D['cabins']['growth']}つ建てられる。{nx}のレベルが他の{J('Cabin')}のレベル上限を決める。各行の費用は、建設（Lv.1）またはそのレベルへの強化に必要な量である。",
             f"{K('Dijiang')}에는 {josa(mfg, OBJ)} {D['cabins']['manufacturing']}개, {josa(grow, OBJ)} {D['cabins']['growth']}개 지을 수 있다. {nx}의 레벨이 다른 {K('Cabin')}의 레벨 상한을 정한다. 각 행의 비용은 건설(Lv.1) 또는 그 레벨로 업그레이드하는 데 필요한 양이다."), '',
           f'### {nx}', '',
           L('| Level | Operators | Cost | Opens |', '| 等級 | 進駐幹員 | 費用 | 開放 |', '| レベル | オペレーター | 費用 | 解放 |', '| 레벨 | 오퍼레이터 | 비용 | 개방 |'),
           '| --- | --- | --- | --- |']
    for n in D['nexus']:
        parts = []
        if n['area']:
            a = N(n['area'])
            parts.append(a if n['build'] or n['level'] == 1 else L(f'{a} (room for a second {mfg})', f'{a}（可再建一座{mfg}）', f'{a}（2つ目の{mfg}を建設可能）', f'{a}(두 번째 {mfg} 건설 가능)'))
        if n['build']:
            parts.append(built(R(n['build'])))
        if n['opens']:
            parts.append(N(n['opens']))
        out.append(f"| {lv(n['level'])} | {n['operators']} | {cost(n['cost'])} | {L('; ', '；', '；', '; ').join(parts)} |")
    head = L(f'| Level | {nx} | Operators |', f'| 等級 | {nx} | 進駐幹員 |', f'| レベル | {nx} | オペレーター |', f'| 레벨 | {nx} | 오퍼레이터 |')
    first = lambda r: f"| {lv(r['level'])} | {lv(r['nexus'])} | {r['operators']} |"  # noqa: E731
    mitem = {m['id']: m for m in D['mfg']}
    out += ['', f'### {mfg}', '', head + L(f' {load_} | New {mplan}s | Cost |', f' {load_} | 新增{mplan} | 費用 |', f' {load_} | 新しい{mplan} | 費用 |', f' {load_} | 새 {mplan} | 비용 |'),
            '| --- | --- | --- | --- | --- | --- |']
    for r in D['rooms']['manufacturing']:
        out.append(f"{first(r)} {r['load']} | {sep.join(I(mitem[p]['item']) for p in r['plans'])} | {cost(r['cost'])} |")
    out += ['', f'### {grow}', '', head + L(' Growth slots | Cost |', ' 培養位 | 費用 |', ' 培養枠 | 費用 |', ' 육성 칸 | 비용 |'), '| --- | --- | --- | --- | --- |']
    for r in D['rooms']['growth']:
        out.append(f"{first(r)} {r['slots']} | {cost(r['cost'])} |")
    r0 = D['rooms']['reception'][0]
    out += ['', f'### {rec}', '',
            L(f"The {rec}'s clue function opens through the main story once the {nx} is at {lv(r0['nexus'])}. A {cx} gives the base credits, plus credits for each friend who joins, counted up to the limit.",
              f"{rec}的線索功能在{nx}達到 {lv(r0['nexus'])} 後隨主線開放。每次{cx}給予基礎信用，另依加入的好友人數加給信用，人數計到上限為止。",
              f"{rec}の{J('Clues')}機能は、{nx}が{lv(r0['nexus'])}になった後、メインストーリーの進行で解放される。{cx}1回ごとに基本の{J('Credits')}と、参加したフレンドの人数に応じた{J('Credits')}が得られ、人数は上限まで数えられる。",
              f"{rec}의 {K('Clues')} 기능은 {josa(nx, SUBJ)} {lv(r0['nexus'])}에 도달한 뒤 메인 스토리 진행으로 열린다. {cx} 1회마다 기본 {josa(K('Credits'), AND)} 참가한 친구 수에 따른 {josa(K('Credits'), OBJ)} 받으며, 인원은 상한까지 센다."), '',
            head + L(' Base credits | Credits per friend | Friends counted | Cost |', ' 基礎信用 | 每名好友加給 | 計入好友上限 | 費用 |', f" 基本{J('Credits')} | フレンド1人あたり | 数えるフレンドの上限 | 費用 |", f" 기본 {K('Credits')} | 친구 1명당 | 세는 친구 상한 | 비용 |"),
            '| --- | --- | --- | --- | --- | --- | --- |']
    for r in D['rooms']['reception']:
        out.append(f"{first(r)} {r['base']} | {r['perFriend']} | {r['friends']} | {cost(r['cost'])} |")
    # Everything to the top level, both MFG Cabins counted.
    tot = Counter()
    for n in D['nexus']:
        for c in n['cost']:
            tot[c['item']] += c['count']
    for k, rows in D['rooms'].items():
        for r in rows:
            for c in r['cost']:
                tot[c['item']] += c['count'] * D['cabins'].get(k, 1)
    order = [c['item'] for c in D['nexus'][-1]['cost']]
    assert set(tot) == set(order), tot
    total = cost([{'item': i, 'count': tot[i]} for i in order])
    out += ['', L(f"Taking the {nx} to {lv(len(D['nexus']))} and every cabin to its top level, both {mfg}s included, takes {total}.",
                  f"把{nx}升到 {lv(len(D['nexus']))}、所有艙室升到最高等級（兩座{mfg}都算），共需{total}。",
                  f"{nx}を{lv(len(D['nexus']))}に、すべての{J('Cabin')}を最高レベルにするには（{mfg}2つ分を含む）、合計で{total}が必要である。",
                  f"{josa(nx, OBJ)} {lv(len(D['nexus']))}로, 모든 {josa(K('Cabin'), OBJ)} 최고 레벨로 올리는 데({mfg} 2개 포함) 필요한 양은 모두 {total}이다."), '']
    # MFG Plans.
    kind = {'operator': T('Operator EXP'), 'weapon': T('Weapon EXP')}
    time_h = L('Time at 100% efficiency (h:mm:ss)', '效能 100% 時所需時間（時:分:秒）', '効率100%での所要時間（時:分:秒）', '효율 100%일 때 소요 시간(시:분:초)')
    out += [L(f'## {mplan}s', f'## {mplan}', f'## {mplan}', f'## {mplan}'), '',
            L(f"Each item takes part of the cabin's {load_}, so a full queue holds {load_} ÷ the item's load. Base skills that raise efficiency shorten the times.",
              f"每個物品占用艙室的一部分{load_}，排滿時可排的數量是{load_}除以物品的載荷。提高效能的後勤技能會縮短時間。",
              f"各アイテムは{J('Cabin')}の{load_}の一部を使うため、満杯で予約できる数は{load_}÷アイテムの容量になる。効率を上げる{J('Base Skill')}で時間は短くなる。",
              f"각 아이템은 {K('Cabin')}의 {load_} 일부를 차지하므로, 가득 채울 때 예약할 수 있는 수는 {load_} ÷ 아이템의 용량이다. 효율을 올리는 {josa(K('Base Skill'), SUBJ)} 시간을 줄인다."), '',
            L(f'| Item | Kind | {load_} | {time_h} | {mfg} level |', f'| 物品 | 類別 | {load_} | {time_h} | {mfg}等級 |', f'| アイテム | 種類 | {load_} | {time_h} | {mfg}のレベル |', f'| 아이템 | 종류 | {load_} | {time_h} | {mfg} 레벨 |'),
            '| --- | --- | --- | --- | --- |']
    for m in sorted(D['mfg'], key=lambda m: (m['kind'] != 'operator', m['level'], m['seconds'])):
        out.append(f"| {I(m['item'])} | {kind[m['kind']]} | {m['load']} | {hms(m['seconds'])} | {lv(m['level'])} |")
    # Growth Plans.
    seeds = {g['seeds'] for g in D['grow']}
    assert seeds == {3}, seeds
    three = [by_en[n] for n in WIKI_THREE]
    assert all(next(g for g in D['grow'] if g['item'] == i)['count'] == 1 for i in three)
    n3 = [I(i) for i in three]
    names3 = ', '.join(n3[:-1]) + ' and ' + n3[-1] if lang == EN else sep.join(n3)
    out += ['', L(f'## {gplan}s', f'## {gplan}', f'## {gplan}', f'## {gplan}'), '',
            L(f"A {gplan} grows a material from its seed. Extracting 1 of a material gives 3 seeds and uses the material up.",
              f"{gplan}以基核培養出材料。從 1 個材料提取可得 3 個基核，提取會消耗該材料。",
              f"{gplan}は基核から素材を培養する。素材1個から基核を3個抽出でき、抽出した素材はなくなる。",
              f"{josa(gplan, TOPIC)} 재배 코어에서 재료를 육성한다. 재료 1개에서 재배 코어 3개를 추출하며, 추출한 재료는 소모된다."), '',
            L(f'| Material | Kind | Seed | Yield per seed | {time_h} | {grow} level |', f'| 材料 | 類別 | 基核 | 每個基核產出 | {time_h} | {grow}等級 |',
              f'| 素材 | 種類 | 基核 | 基核1個あたりの収穫 | {time_h} | {grow}のレベル |', f'| 재료 | 종류 | 재배 코어 | 재배 코어 1개당 수확 | {time_h} | {grow} 레벨 |'),
            '| --- | --- | --- | --- | --- | --- |']
    for g in D['grow']:
        out.append(f"| {I(g['item'])} | {N(D['terms']['kinds'][g['kind']])} | {I(g['seed'])} | {g['count']} | {hms(g['seconds'])} | {lv(g['level'])} |")
    out += ['', L(f'The English fan wiki gives a yield of 3 per seed for {names3}; the game tables give 1[^1].',
                  f'英文玩家維基寫{names3}每個基核產出 3 個；遊戲資料表是 1 個[^1]。',
                  f'英語のファンWikiは{names3}の収穫を基核1個あたり3個としているが、ゲームのデータテーブルでは1個である[^1]。',
                  f'영어 팬 위키는 {names3}의 수확을 재배 코어 1개당 3개로 적지만, 게임 데이터 테이블에서는 1개다[^1].'), '']
    return out


KIND_LABEL = {
    'mood-regen-all': {EN: 'Mood recovery of all operators', ZH: '所有幹員心情恢復', JA: f"全{J('Operators')}の{J('Mood')}回復", KO: f"모든 {K('Operators')}의 {K('Mood')} 회복"},
    'mood-drop-room': {EN: 'Slower mood drop in the room', ZH: '艙室內幹員心情消耗降低', JA: f"{J('Cabin')}内の{J('Mood')}消耗の軽減", KO: f"{K('Cabin')} 내 {K('Mood')} 소모 감소"},
    'make-operator-exp': {EN: 'Operator EXP materials, faster', ZH: '幹員經驗材料生產效率', JA: f"{J('Operators')}経験値素材の製造効率", KO: f"{K('Operators')} 경험치 재료 생산 효율"},
    'make-weapon-exp': {EN: 'Weapon EXP materials, faster', ZH: '武器經驗材料生產效率', JA: f"{J('Weapon')}経験値素材の製造効率", KO: f"{K('Weapon')} 경험치 재료 생산 효율"},
    'grow-plant': {EN: 'Vitrified plants, faster', ZH: '晶植材料培養速度', JA: '晶植素材の培養速度', KO: '결정화 식물 재료 육성 속도'},
    'grow-fungus': {EN: 'Fungal matter, faster', ZH: '菌類材料培養速度', JA: '菌類素材の培養速度', KO: '버섯 재료 육성 속도'},
    'grow-mineral': {EN: 'Rare minerals, faster', ZH: '礦物材料培養速度', JA: '鉱物素材の培養速度', KO: '광물 재료 육성 속도'},
    'clue-speed': {EN: 'Clue collection, faster', ZH: '線索收集效率', JA: f"{J('Clues')}の捜索速度", KO: f"{K('Clues')} 수집 효율"},
    'clue-chance': {EN: 'Chance of one clue', ZH: '特定線索的機率', JA: f"特定の{J('Clues')}の入手確率", KO: f"특정 {K('Clues')} 획득 확률"},
}
ROOM_ORDER = ['control', 'manufacturing', 'growth', 'reception']


def dijiang(lang):
    L = chooser(lang)
    rooms = bp.BASE['rooms']
    R = lambda k: rooms[k][lang]  # noqa: E731
    titles = {EN: 'Dijiang', ZH: '帝江號', CN: '帝江号', JA: J('Dijiang'), KO: K('Dijiang')}
    dj, dk = J('Dijiang'), K('Dijiang')
    cab_j, cab_k, mood_j, mood_k = J('Cabin'), K('Cabin'), J('Mood'), K('Mood')
    asg_j, asg_k, bs_j, bs_k = J('Assign'), K('Assign'), J('Base Skill'), K('Base Skill')
    clue_j, clue_k = J('Clues'), K('Clues')
    mp, gp = (DIJIANG['terms'][t] for t in ('MFG Plan', 'Growth Plan'))
    desc = L(f"Dijiang, the base ship of Arknights: Endfield: rooms, upgrade costs, {mp[EN]}s, {gp[EN]}s and base skills.",
             f'《明日方舟：終末地》的基地飛船帝江號：艙室、升級費用、{mp[ZH]}與{gp[ZH]}，以及後勤技能。',
             f"{GAME[JA]}の拠点となる船、{dj}の{cab_j}、強化費用、{mp[JA]}と{gp[JA]}、{bs_j}。",
             f"{GAME[KO]}의 기지 함선 {dk}: {cab_k}, 업그레이드 비용, {mp[KO]}과 {gp[KO]}, {bs_k}.")
    caveat = L("An assigned operator loses mood over time; at zero mood they leave to rest in the Central Ring and give no effect until their mood is full again. Base skills unlock at promotions, so an operator below Promotion I has none.",
               '進駐的幹員會隨時間消耗心情；心情耗盡時會前往中央環廳休息，在心情恢復滿之前不提供進駐效果。後勤技能隨精英化解鎖，未精英化的幹員沒有後勤技能。',
               f"{asg_j}されたオペレーターは時間とともに{mood_j}を消耗する。{mood_j}が0になると{J('Central Ring')}で休み、{mood_j}が満タンに戻るまで効果を出さない。{bs_j}は昇進で解放されるため、{J('Promotion I')}未満のオペレーターには{bs_j}がない。",
               f"{asg_k}된 오퍼레이터는 시간이 지나면 {josa(mood_k, OBJ)} 소모한다. {josa(mood_k, SUBJ)} 0이 되면 {K('Central Ring')}에서 쉬며, {josa(mood_k, SUBJ)} 가득 찰 때까지 효과를 주지 않는다. {josa(bs_k, TOPIC)} 정예화로 잠금 해제되므로, {K('Promotion I')} 미만인 오퍼레이터에게는 {josa(bs_k, SUBJ)} 없다.")
    sources = [(L('In-game tutorials on Dijiang, WikiTutorialPageTable (game data 1.7)', '遊戲內教學「帝江號」，WikiTutorialPageTable（遊戲資料 1.7）',
                  f"ゲーム内チュートリアル「{dj}」、WikiTutorialPageTable（ゲームデータ 1.7）", f"게임 내 튜토리얼 「{dk}」, WikiTutorialPageTable(게임 데이터 1.7)"),
                bp.GAME_TABLES[0].replace('/tree/', '/blob/') + '/WikiTutorialPageTable.json'),
               (bp.GAME_TABLES[1][lang], bp.GAME_TABLES[0]),
               (L('Endfield Talos Wiki, OMV Dijiang', 'Endfield Talos Wiki 的 OMV Dijiang 頁', 'Endfield Talos Wiki、OMV Dijiang', 'Endfield Talos Wiki, OMV Dijiang'), DIJIANG_WIKI)]
    out = front(lang, titles, desc, L('Arknights: Endfield, global service, Version 1.7; tutorials, cabin levels, plans and base skills from game data 1.7', '《明日方舟：終末地》國際版，1.7 版；教學、艙室等級、方案與後勤技能出自遊戲資料 1.7',
                                      f"{GAME[JA]}グローバル版、バージョン1.7。チュートリアル、{cab_j}のレベル、計画、{bs_j}はゲームデータ 1.7 による", f"{GAME[KO]} 글로벌 서비스, 1.7 버전. 튜토리얼, {cab_k} 레벨, 계획, {bs_k}은 게임 데이터 1.7 기준"),
                caveat, TODAY, sources)
    ops = bp.BASE['operators']
    n_ops = len(ops)
    em_j, em_k = J('Endministrator'), K('Endministrator')
    out += [L('## Rooms', '## 艙室', f'## {cab_j}', f'## {cab_k}'), '',
            L(f"Operators assigned to Dijiang's rooms make progression materials, grow plants, fungi and minerals, collect clues and build trust while the player is elsewhere. Each room needs at least one operator to work, and every operator assigned raises its output. {n_ops} of the {len(OPS)} operators have base skills that add to one room; the Endministrator has none.",
              f"進駐帝江號艙室的幹員會在玩家不在時製造培養材料、培養晶植、菌類與礦物、收集線索並累積信賴值。功能艙室至少要進駐 1 名幹員才能運轉，每多進駐一名幹員，艙室的生產效能就提升。{len(OPS)} 名幹員中有 {n_ops} 名擁有加成某個艙室的後勤技能；管理員沒有。",
              f"{dj}の{cab_j}に{asg_j}されたオペレーターは、プレイヤーが他の場所にいる間も育成素材を作り、植物・菌類・鉱物を培養し、{clue_j}を集め、{J('Trust')}を積み上げる。各{cab_j}が稼働するには1人以上の{asg_j}が必要で、{asg_j}する人数が増えるほど生産量が上がる。{len(OPS)}人のオペレーターのうち{n_ops}人は、いずれかの{cab_j}を強化する{bs_j}を持つ。{em_j}は持たない。",
              f"{dk}의 {cab_k}에 {asg_k}된 오퍼레이터는 플레이어가 다른 곳에 있는 동안에도 육성 재료를 만들고, 식물·버섯·광물을 육성하며, {josa(clue_k, OBJ)} 모으고 {josa(K('Trust'), OBJ)} 쌓는다. 각 {josa(cab_k, TOPIC)} 1명 이상 {asg_k}되어야 가동되며, {asg_k}된 인원이 늘수록 생산량이 오른다. 오퍼레이터 {len(OPS)}명 중 {n_ops}명은 특정 {josa(cab_k, OBJ)} 강화하는 {josa(bs_k, OBJ)} 가지고 있다. {josa(em_k, TOPIC)} 없다."), '',
            L('| Room | What it does | Base skills that work there |', '| 艙室 | 用途 | 在此生效的後勤技能 |', f"| {cab_j} | 役割 | ここで効果を発揮する{bs_j} |", f"| {cab_k} | 역할 | 여기서 효과가 있는 {bs_k} |"), '| --- | --- | --- |']
    kinds_in = {}
    for o in ops.values():
        for sk in o:
            kinds_in.setdefault(sk['room'], [])
            if sk['kind'] not in kinds_in[sk['room']]:
                kinds_in[sk['room']].append(sk['kind'])
    trust_j, trust_k = J('Trust'), K('Trust')
    tl = link(lang, L('trust', '信賴值', trust_j, trust_k), 'systems/trust')
    what = {
        'control': L(f"Manages the whole ship and every room's assignments. Its level decides how many rooms can be built and how far they can be upgraded. Operators assigned here gain {tl} over time, also while the player is away.",
                     f'管理整艘飛船與所有艙室的進駐。它的等級決定能建造多少艙室、艙室能升到幾級。進駐這裡的幹員會隨時間累積{tl}，玩家不在帝江號時也會累積。',
                     f"船全体とすべての{cab_j}の{asg_j}を管理する。そのレベルで、建てられる{cab_j}の数と、{cab_j}を上げられるレベルが決まる。ここに{asg_j}されたオペレーターは、プレイヤーがいない間も時間とともに{tl}が上がる。",
                     f"함선 전체와 모든 {cab_k}의 {josa(asg_k, OBJ)} 관리한다. 레벨에 따라 지을 수 있는 {cab_k} 수와 {cab_k}의 최대 레벨이 정해진다. 여기에 {asg_k}된 오퍼레이터는 플레이어가 없는 동안에도 시간이 지나면 {tl}{josa(trust_k, SUBJ)[len(trust_k):]} 오른다."),
        'manufacturing': L('Makes operator and weapon progression materials over time from a chosen MFG Plan. Each item takes part of the room\'s MFG Load, which caps how many can be queued.',
                           '依選定的製造方案，隨時間製造幹員與武器的培養材料。每個物品占用艙室的一部分製造載荷，載荷決定一次能排多少。',
                           f"選んだ{J('MFG Plan')}に従い、オペレーターと武器の育成素材を時間とともに製造する。各アイテムは{cab_j}の{J('MFG Load')}の一部を使い、{J('MFG Load')}が予約できる数の上限になる。",
                           f"선택한 {K('MFG Plan')}에 따라 오퍼레이터와 무기의 육성 재료를 시간에 걸쳐 제작한다. 각 아이템은 {cab_k}의 {K('MFG Load')} 일부를 차지하며, {josa(K('MFG Load'), SUBJ)} 한 번에 예약할 수 있는 수의 상한이다."),
        'growth': L('Grows materials for promotions, skill upgrades and weapon tuning. Growing needs seed materials, extracted from existing materials, which uses those up.',
                    '培養幹員突破、技能提升與武器進階用的材料。培養需要基核，基核從原有材料中提取，提取會消耗原有材料。',
                    f"昇進、スキル強化、{J('Weapon Tuning')}に使う素材を培養する。培養には元の素材から抽出する基核が必要で、抽出すると元の素材は消費される。",
                    f"정예화, 스킬 강화, {K('Weapon Tuning')}에 쓰는 재료를 육성한다. 육성에는 기존 재료에서 추출하는 재배 코어가 필요하며, 추출하면 기존 재료가 소모된다."),
        'reception': L('Operators here collect clues and earn credits over time. A full set of clue types starts a Clue Exchange; clues can be given to and received from friends.',
                       '進駐的幹員隨時間收集線索並獲得信用。集齊所有類型的線索可開展情報交流；線索可以贈予好友，也可以接收。',
                       f"ここのオペレーターは時間とともに{clue_j}を集め、{J('Credits')}を得る。{clue_j}の種類がすべてそろうと{J('Clue Exchange')}を始められる。{clue_j}はフレンドに贈ることも、受け取ることもできる。",
                       f"이곳의 오퍼레이터는 시간이 지나면 {josa(clue_k, OBJ)} 모으고 {josa(K('Credits'), OBJ)} 얻는다. {clue_k} 종류를 모두 모으면 {josa(K('Clue Exchange'), OBJ)} 시작할 수 있다. {josa(clue_k, TOPIC)} 친구에게 줄 수도, 받을 수도 있다."),
    }
    sep = L('; ', '；', '、', ', ')
    for k in ROOM_ORDER:
        out.append(f"| {R(k)} | {what[k]} | {sep.join(KIND_LABEL[x][lang] for x in kinds_in.get(k, []))} |")
    sa_j, sb_j, sa_k, sb_k = J('Shift A'), J('Shift B'), K('Shift A'), K('Shift B')
    out += ['', L('## Mood, shifts and upgrades', '## 心情、輪班與升級', f'## {mood_j}、シフト、アップグレード', f'## {mood_k}, 근무조, 업그레이드'), '',
            L("- Operators assigned to a working room lose mood over time. At zero mood an operator goes to the Central Ring to rest and gives no assignment effect; at full mood they return to the room by themselves.",
              '- 進駐功能艙室的幹員會隨時間消耗心情。心情耗盡時幹員前往中央環廳休息，期間不提供進駐效果；心情恢復滿後會自動回到艙室。',
              f"- 稼働中の{cab_j}に{asg_j}されたオペレーターは、時間とともに{mood_j}を消耗する。{mood_j}が0になると{J('Central Ring')}へ休みに行き、その間は{asg_j}の効果がない。{mood_j}が満タンになると自分で{cab_j}に戻る。",
              f"- 가동 중인 {cab_k}에 {asg_k}된 오퍼레이터는 시간이 지나면 {josa(mood_k, OBJ)} 소모한다. {josa(mood_k, SUBJ)} 0이 되면 {josa(K('Central Ring'), TO)} 쉬러 가며, 그동안은 {asg_k} 효과가 없다. {josa(mood_k, SUBJ)} 가득 차면 스스로 {josa(cab_k, TO)} 돌아온다."),
            L('- Each room can hold two shifts of operators, A and B. Shifts can be switched by hand or rotated on a schedule.',
              '- 每個艙室可以設定 A、B 兩個小組，可手動換班，也可依設定的時段自動輪換。',
              f"- 各{cab_j}には{sa_j}と{sb_j}の2組を設定できる。シフトは手動で切り替えるか、設定した時間帯で自動的に交代させられる。",
              f"- 각 {cab_k}에는 {josa(sa_k, AND)} {sb_k} 두 조를 설정할 수 있다. 근무조는 직접 바꾸거나, 정한 시간대에 따라 자동으로 교대할 수 있다."),
            L('- Leveling up the Control Nexus opens more space for new rooms and raises the level cap of some rooms. An upgraded room holds more operators and unlocks more production. Building and upgrading take Aerospace Materials, gathered regularly from Recycling Stations across Talos-II.',
              '- 提升總控中樞等級會開放更多空間建造艙室，並提高部分艙室的等級上限。升級後的艙室可進駐更多幹員，並解鎖更多生產內容。建造與升級需要航太建材，可定期從各地的資源回收站收取。',
              f"- {J('Control Nexus')}のレベルを上げると、新しい{cab_j}を建てる場所が増え、一部の{cab_j}のレベル上限が上がる。強化した{cab_j}にはより多くのオペレーターを{asg_j}でき、生産できるものも増える。建設と強化には{J('Aerospace Material')}が必要で、{J('Talos-II')}各地の{J('Recycling Station')}から定期的に受け取れる。",
              f"- {K('Control Nexus')}의 레벨을 올리면 새 {josa(cab_k, OBJ)} 지을 공간이 늘고, 일부 {cab_k}의 레벨 상한이 오른다. 강화한 {cab_k}에는 더 많은 오퍼레이터를 {asg_k}할 수 있고, 생산할 수 있는 것도 늘어난다. 건설과 강화에는 {josa(K('Aerospace Material'), SUBJ)} 필요하며, {K('Talos-II')} 각지의 {K('Recycling Station')}에서 정기적으로 받을 수 있다."),
            L("- Credits come from clue collection, Clue Exchange, Production Assists in friends' rooms and delivery jobs for friends.",
              '- 信用來自線索收集、情報交流、對好友艙室的生產助力，以及幫好友完成運送委託。',
              f"- {J('Credits')}は、{clue_j}の収集、{J('Clue Exchange')}、フレンドの{cab_j}での{J('Production Assist')}、フレンドのための配送依頼で得られる。",
              f"- {josa(K('Credits'), TOPIC)} {clue_k} 수집, {K('Clue Exchange')}, 친구 {cab_k}에서의 {K('Production Assist')}, 친구를 위한 운송 의뢰로 얻는다."), '',
            ] + dijiang_numbers(lang) + [
            L('## Base skills by room', '## 各艙室的後勤技能', f'## {cab_j}ごとの{bs_j}', f'## {cab_k}별 {bs_k}'), '',
            L("Each base skill has two levels, unlocked at promotions; the second replaces the first. A clue skill does not stack with another of the same kind.",
              "每個後勤技能有兩級，隨精英化解鎖；第二級取代第一級。提升線索機率的技能，同類不疊加。",
              f"{bs_j}にはそれぞれ2段階あり、昇進で解放され、2段階目が1段階目に置き換わる。{clue_j}のスキルは同じ種類のものとは重複しない。",
              f"{josa(bs_k, TOPIC)} 각각 2단계이고 정예화로 잠금 해제되며, 2단계가 1단계를 대체한다. {clue_k} 스킬은 같은 종류끼리 중첩되지 않는다.")]

    def cell(sk, lv):
        stage = bp.stage_name(lv['promotion'], lang)
        if sk['kind'] == 'clue-chance':
            v = L('small rise' if lv['small'] else 'rise', '小幅提升' if lv['small'] else '提升', 'わずかに上昇' if lv['small'] else '上昇', '약간 증가' if lv['small'] else '증가')
        else:
            v = '+' + bp.percent(lv['value']) if sk['kind'] != 'mood-drop-room' else '−' + bp.percent(lv['value'])
        return L(f"{v}, {stage}", f"{v}，{stage}", f"{v}、{stage}", f"{v}, {stage}")
    for k in ROOM_ORDER:
        rows = []
        for slug, o in ops.items():
            for sk in o:
                if sk['room'] != k:
                    continue
                label = KIND_LABEL[sk['kind']][lang]
                if sk['kind'] == 'clue-chance':
                    c = sk['levels'][0]['clue']
                    label = L(f"Clue {c['number']}, {c['en']}", f"線索{c['number']}，{c['zh-TW']}", f"{clue_j}{c['number']}、{c[JA]}", f"{clue_k} {c['number']}, {c[KO]}")
                    order = (sk['kind'], c['number'], 0, slug)
                else:
                    order = (sk['kind'], '', -sk['levels'][-1]['value'], slug)
                rows.append((order, f"| {label} | {op_link(slug, lang)} | {sk['name'][lang]} | {cell(sk, sk['levels'][0])} | {cell(sk, sk['levels'][1])} |"))
        out += ['', f"### {R(k)}", '',
                L('| Effect | Operator | Skill | First level | Second level |', '| 效果 | 幹員 | 技能 | 第一級 | 第二級 |', '| 効果 | オペレーター | スキル | 1段階目 | 2段階目 |', '| 효과 | 오퍼레이터 | 스킬 | 1단계 | 2단계 |'),
                '| --- | --- | --- | --- | --- |']
        out += [r for _, r in sorted(rows)]
    out += ['', L('[^1]: [Endfield Talos Wiki, OMV Dijiang](', '[^1]: [Endfield Talos Wiki 的 OMV Dijiang 頁](', '[^1]: [Endfield Talos Wiki、OMV Dijiang](', '[^1]: [Endfield Talos Wiki, OMV Dijiang](') + DIJIANG_WIKI + ')']
    write('systems', 'dijiang', lang, out)


ELEMENTS = ('physical', 'heat', 'electric', 'cryo', 'nature')


def enemies(lang):
    L = chooser(lang)
    rec = load('enemies.json')
    terms, areas, classes = rec['terms'], rec['areas'], rec['classes']
    # One row per name: the two forms of Marble Aggelomoirai share name and values.
    rows = {}
    for e in rec['enemies']:
        key = e['name'][EN]
        if key in rows:
            assert (rows[key]['resist'], rows[key]['class']) == (e['resist'], e['class']), key
            rows[key]['areas'] += [a for a in e['areas'] if a not in rows[key]['areas']]
        else:
            rows[key] = dict(e, areas=list(e['areas']))
    ens = sorted(rows.values(), key=lambda e: e['name'][EN].lower())
    D = lambda i: inline(rec['drops'][i]['name'][lang])  # noqa: E731
    n = len(ens)
    none = [e for e in ens if not any(e['resist'].values())]
    high = sorted([(v, k, e) for e in ens for k, v in e['resist'].items() if v >= 30], key=lambda x: (-x[0], ELEMENTS.index(x[1]), x[2]['name'][EN]))
    grades = rec['grades']

    def grade(v):
        return min((g for g in grades if g['taken'] >= 1 - v / 100 - 1e-9), key=lambda g: g['taken'])['grade']
    seen = {}
    for e in ens:
        for v in e['resist'].values():
            seen.setdefault(grade(v), set()).add(v)
    span = lambda g: L(' to ', ' 至 ', '〜', '~').join(map(str, (min(seen[g]), max(seen[g])))) if len(seen[g]) > 1 else str(min(seen[g]))  # noqa: E731
    used = [g['grade'] for g in reversed(grades) if g['grade'] in seen]
    unused = [g['grade'] for g in grades if g['grade'] not in seen]
    strip = {EN: ' Resistance', ZH: '抗性', JA: '耐性', KO: ' 저항'}[lang]
    elem = {k: terms[k][lang].replace(strip, '') for k in ELEMENTS}
    # The region of an area: Valley IV (map01) or Wuling (map02); an Energy Alluvium point by the
    # area it is named after; the Special Protocol Spaces are neither.
    by_name = {v[EN]: k for k, v in areas.items() if 'energy_point' not in k}

    def region(aid):
        if 'energy_point' in aid:
            aid = by_name[areas[aid][EN].split(': ', 1)[1].replace(' EZ', ' Exclusion Zone')]
        return next((m for m in ('map01', 'map02') if m in aid), None)

    def where(e):
        plain = [areas[a][lang] for a in e['areas'] if 'energy_point' not in a]
        alluvium = [re.split(r'\s*[·・]\s*', areas[a][lang].split(': ', 1)[-1], maxsplit=1)[-1] for a in e['areas'] if 'energy_point' in a]
        sep = bp.sep_of(lang)
        parts = [sep.join(plain)] if plain else []
        if alluvium:
            parts.append(L('Energy Alluvium: ', '能量淤積點：', f"{J('Energy Alluvium')}：", f"{K('Energy Alluvium')}: ") + sep.join(alluvium))
        return L('; ', '；', '／', '; ').join(parts) or '—'

    def regions(e):
        rs = sorted({r for r in map(region, e['areas']) if r})
        return L(' and ', '、', '、', ', ').join(terms[r][lang] for r in rs) or '—'
    titles = {EN: 'Enemies', ZH: '敵人', CN: '敌人', JA: '敵', KO: '적'}
    desc = L(f'Resistances, drops and regions of all {n} enemies in Arknights: Endfield.',
             f'《明日方舟：終末地》{n} 種敵人的抗性、掉落物與分布地區。',
             f"{GAME[JA]}の敵{n}種の耐性・ドロップ・分布地域。",
             f"{GAME[KO]} 적 {n}종의 저항·드롭·분포 지역.")
    caveat = L("Resistances are those of each enemy's base form, met in the open world. Some stage versions of an enemy have other resistances, for example 15 in every element.",
               '抗性是各敵人基本型態（在野外遇到的型態）的數值。部分關卡中的同名敵人抗性不同，例如五種屬性皆為 15。',
               '耐性は各敵の基本形態（フィールドで出会う形態）のものである。ステージに出る同名の敵には、全属性15など別の耐性を持つものがある。',
               '저항은 각 적의 기본 형태(필드에서 만나는 형태) 기준이다. 스테이지에 나오는 같은 이름의 적 중에는 모든 속성 15처럼 저항이 다른 경우가 있다.')
    seed_page = (L('Endfield Talos Wiki, Powdered Grass Seed', 'Endfield Talos Wiki 的 Powdered Grass Seed 頁', 'Endfield Talos Wiki、Powdered Grass Seed', 'Endfield Talos Wiki, Powdered Grass Seed'),
                 'https://endfield.wiki.gg/wiki/Powdered_Grass_Seed')
    sources = [(bp.GAME_TABLES[1][lang], bp.GAME_TABLES[0]), seed_page]
    out = front(lang, titles, desc, L('Arknights: Endfield, global service, game data 1.7', '《明日方舟：終末地》國際版，遊戲資料 1.7',
                                      f"{GAME[JA]}グローバル版、ゲームデータ 1.7", f"{GAME[KO]} 글로벌 서비스, 게임 데이터 1.7"),
                caveat, TODAY, sources)
    top = high[0]
    combat = L(link(EN, 'Combat', 'systems/combat'), link(ZH, '戰鬥', 'systems/combat'), link(JA, J('Combat'), 'systems/combat'), link(KO, K('Combat'), 'systems/combat'))
    out += [L('## Resistance grades', '## 抗性等級', '## 耐性の等級', '## 저항 등급'), '',
            L(f"Each point of resistance cuts damage of that element by 1% (see {combat}). The game shows each resistance as a grade; among enemies {', '.join(f'{g} is {span(g)}' for g in used)}, and no enemy has {' or '.join(unused)}. Of the {n} enemies in the in-game encyclopedia, {len(none)} have no resistance; most of the others have 20 in two to five elements. The highest is {top[2]['name'][EN]}'s Physical Resistance of {top[0]}. No enemy resists Æther damage.",
              f"每 1 點抗性使該屬性的傷害降低 1%（見{combat}）。遊戲內以等級顯示抗性；敵人的抗性中，{'，'.join(f'{g} 為 {span(g)}' for g in used)}，沒有敵人達到 {' 或 '.join(unused)}。遊戲內圖鑑的 {n} 種敵人中，{len(none)} 種沒有任何抗性；其餘大多在二到五種屬性上各有 20 點。最高的是{top[2]['name'][ZH]}的物理抗性 {top[0]}。沒有敵人具有超域抗性。",
              f"耐性1ポイントごとに、その属性のダメージが1%減る（{combat}を参照）。ゲーム内では耐性を等級で表示する。敵の耐性では{'、'.join(f'{g}が{span(g)}' for g in used)}で、{'と'.join(unused)}の敵はいない。ゲーム内図鑑の敵{n}種のうち{len(none)}種は耐性を持たず、残りの多くは2〜5属性に20ずつ持つ。最も高いのは{top[2]['name'][JA]}の{terms[top[1]][JA]}{top[0]}である。{J('Æther Resistance')}を持つ敵はいない。",
              f"저항 1포인트마다 해당 속성 피해가 1% 줄어든다({combat} 참조). 게임에서는 저항을 등급으로 표시한다. 적의 저항 중 {', '.join(f'{josa(g, TOPIC)} {span(g)}' for g in used)}이며, {' 또는 '.join(unused)} 등급인 적은 없다. 게임 내 도감의 적 {n}종 중 {len(none)}종은 저항이 없고, 나머지는 대부분 2~5개 속성에 20씩 있다. 가장 높은 것은 {top[2]['name'][KO]}의 {terms[top[1]][KO]} {josa(str(top[0]), COP)}. {josa(K('Æther Resistance'), SUBJ)} 있는 적은 없다."), '',
            L('## Enemies with a resistance of 30 or more', '## 抗性達 30 以上的敵人', '## 耐性が30以上の敵', '## 저항이 30 이상인 적'), '',
            '| ' + ' | '.join([L('Enemy', '敵人', J('Enemies'), K('Enemies'))] + [elem[k] for k in ELEMENTS]) + ' |', '| ' + ' | '.join(['---'] * 6) + ' |']
    seen_hi = []
    for v, k, e in high:
        if e['name'][EN] not in seen_hi:
            seen_hi.append(e['name'][EN])
            out.append('| ' + ' | '.join([e['name'][lang]] + [f"{grade(e['resist'][x])} ({e['resist'][x]})" for x in ELEMENTS]) + ' |')
    out += [''] + enemy_drops(lang, ens)
    order = [classes[c][lang] for c in ('0', '3', '1', '4', '2')]
    out += ['', L('## All enemies', '## 所有敵人', f"## すべての{J('Enemies')}", f"## 모든 {K('Enemies')}"), '',
            L("Classes are the game's own: Common, Advanced, Elite, Alpha, Boss.",
              f"敵人類型是遊戲內的分類：{'、'.join(order)}。",
              f"クラスはゲーム内の分類で、{'、'.join(order)}がある。",
              f"분류는 게임 내 분류로, {', '.join(order[:-1] + [josa(order[-1], SUBJ)])} 있다."), '',
            ]
    # One table per region (Valley IV, Wuling, both, neither), so that no single block outweighs
    # the answer for a readability-style extractor, and a reader finds a region at once.
    def rkey(e):
        rs = sorted({r for r in map(region, e['areas']) if r})
        return (len(rs) == 0, len(rs), rs)
    groups = {}
    for e in ens:
        groups.setdefault(tuple(map(str, rkey(e))), []).append(e)
    for key in sorted(groups, key=lambda k: (k[0] == 'True', int(k[1]), k[2])):
        rows = groups[key]
        label = regions(rows[0]) if key[0] == 'False' else L('Other areas', '其他地點', 'その他の場所', '기타 장소')
        out += [f"### {label}", '',
                '| ' + ' | '.join([L('Enemy', '敵人', J('Enemies'), K('Enemies')), L('Class', '類型', 'クラス', '분류')] + [elem[k] for k in ELEMENTS] + [L('Drop', '掉落物', 'ドロップ', '드롭'), L('Where found', '分布', '分布', '분포')]) + ' |',
                '| ' + ' | '.join(['---'] * 9) + ' |']
        for e in rows:
            nm = L(e['name'][EN], f"{e['name'][ZH]}（{e['name'][EN]}）", f"{e['name'][JA]}（{e['name'][EN]}）", f"{e['name'][KO]}({e['name'][EN]})")
            out.append('| ' + ' | '.join([nm, classes[e['class']][lang]] + [f"{grade(e['resist'][k])} ({e['resist'][k]})" for k in ELEMENTS] + [D(e['drop']) if e['drop'] else '—', where(e)]) + ' |')
        out.append('')
    out.append(f'[^1]: [{seed_page[0]}]({seed_page[1]})')
    write('systems', 'enemies', lang, out)


def enemy_drops(lang, ens):
    """The Drops section of the enemies page: each drop, the enemies that drop it and what it is
    for, Fine F&M crafting (with the recipes that use it) or Pack and Deliver."""
    L = chooser(lang)
    rec = load('enemies.json')
    sep = bp.sep_of(lang)
    sep_names = L('; ', '、', '、', '; ')  # some names hold a comma: Nefarith, "Bonekrusher"
    D = lambda i: inline(rec['drops'][i]['name'][lang])  # noqa: E731
    fine = next(t for t in CRAFT['tabs'] if t['id'] == 19)['name']
    uses = {}
    for r in CRAFT['recipes']:
        for g in r['ingredients']:
            if g['item'] in rec['drops']:
                assert r['tab'] == 19, r['id']
                uses.setdefault(g['item'], []).append(r['item'])
    by = {}
    for e in sorted([e for e in ens if e['drop']] + rec['others'], key=lambda e: e['name'][EN].lower()):
        by.setdefault(e['drop'], []).append(e['name'][lang])
    assert set(by) == set(rec['drops'])
    for i, d in rec['drops'].items():
        assert d['deliver'] == (i not in uses), i
    none = [e['name'][lang] for e in ens if not e['drop']]
    n_fine = len(uses)
    n_del = len(rec['drops']) - n_fine
    cr = link(lang, CRAFT['terms']['Crafting'][lang], 'systems/crafting')
    rd = link(lang, L('Regional Development', '地區建設', '地域建設', '지역 건설'), 'aic/regional-development')
    ff, pd = inline(fine[lang]), inline(rec['terms']['deliver'][lang])
    out = [L('## Drops', '## 掉落物', '## ドロップ', '## 드롭'), '',
           L(f'Each enemy drops one kind of item when defeated, or none. {n_fine} drops are ingredients for {ff} in {cr}; the other {n_del} are goods for {pd} at a Depot Node ({rd}). '
             f'These enemies drop nothing: {sep_names.join(none)}.',
             f'每種敵人被擊倒時掉落一種物品，或不掉落。其中 {n_fine} 種掉落物是{cr}中{ff}的材料，另外 {n_del} 種是倉儲節點{pd}的貨物（{rd}）。'
             f'以下敵人不掉落物品：{sep_names.join(none)}。',
             f'敵は倒すと1種類のアイテムを落とすか、何も落とさない。{n_fine}種は{cr}の{ff}の素材、残り{n_del}種は保管ボックスの{pd}の品物である（{rd}）。'
             f'次の敵は何も落とさない：{sep_names.join(none)}。',
             f'적은 처치하면 아이템 1종을 떨어뜨리거나 아무것도 떨어뜨리지 않는다. {n_fine}종은 {cr}의 {ff} 재료이고, 나머지 {n_del}종은 저장고 노드의 {pd} 물품이다({rd}). '
             f'다음 적은 아무것도 떨어뜨리지 않는다: {sep_names.join(none)}.'), '',
           '| ' + ' | '.join([L('Drop', '掉落物', 'ドロップ', '드롭'), L('Dropped by', '掉落的敵人', '落とす敵', '떨어뜨리는 적'), L('Used for', '用途', '用途', '용도')]) + ' |',
           '| --- | --- | --- |']
    for i in sorted(rec['drops'], key=lambda i: (rec['drops'][i]['deliver'], rec['drops'][i]['name'][EN].lower())):
        use = pd if i not in uses else f"{ff}: {sep.join(inline(CRAFT['names'][x][lang]) for x in uses[i])}" if lang in (EN, KO) else f"{ff}：{sep.join(inline(CRAFT['names'][x][lang]) for x in uses[i])}"
        out.append(f"| {D(i)} | {sep_names.join(by[i])} | {use} |")
    # The English fan wiki's Powdered Grass Seed page also lists Bonekrusher Ballista, whose
    # entries in WikiEnemyDropTable and RewardTable (reward_mon_hvybow_*) give Haze-Soaked Ballista only.
    item = {d['name'][EN]: d['name'][lang] for d in rec['drops'].values()}
    bal = next(e for e in ens if e['name'][EN] == 'Bonekrusher Ballista')
    assert rec['drops'][bal['drop']]['name'][EN] == 'Haze-Soaked Ballista'
    b, seed, hb = bal['name'][lang], inline(item['Powdered Grass Seed']), inline(item['Haze-Soaked Ballista'])
    out += ['', L(f'The English fan wiki also lists {b} as dropping {seed}; in the game tables it drops {hb} only[^1].',
                  f'英文玩家維基也把{b}列為{seed}的掉落來源；遊戲資料表中它只掉落{hb}[^1]。',
                  f'英語のファンWikiは{b}も{seed}を落とすとしているが、ゲームのデータテーブルでは{hb}しか落とさない[^1]。',
                  f'영어 팬 위키는 {josa(b, OBJ)} {seed}의 드롭 출처로도 적지만, 게임 데이터 테이블에서는 {hb}만 떨어뜨린다[^1].')]
    return out


SANITY = load('sanity.json')
SITE_NAME = re.compile(r'^.*?(?:: |\s*[·・]\s*)')


def sanity_unlocks():
    """Exploration Level at which Protocol Space Levels 3 to 5 open, Severe Energy Alluvium appears
    and Deep Dive Mode opens."""
    unlock = {}
    for s in SANITY['series']:
        for st in s['stages']:
            if st['unlockEL']:
                assert unlock.setdefault(st['difficulty'], st['unlockEL']) == st['unlockEL'], st['id']
    first_severe = min(x['level'] for x in SANITY['explorationLevels'] if x['alluvium'][0])
    return unlock, first_severe, SANITY['sanity']['deepDiveLevel']


def el_table(lang):
    """The Exploration Level table of the Sanity and Authority Level pages, and the disagreement
    with the English fan wiki under it."""
    L = chooser(lang)
    T = lambda en: SANITY['terms'][en][lang]  # noqa: E731
    sep = bp.sep_of(lang)
    ps, el, al, sea = T('Protocol Space'), T('Exploration Level'), T('Authority Level'), T('Severe Energy Alluvium')
    dd, rc, cd = T('Deep Dive Mode'), T('RE-Crisis'), T('Crisis Drills')
    unlock, first_severe, dl = sanity_unlocks()
    opens = {}
    for d in sorted(unlock):
        opens.setdefault(unlock[d], []).append(L(f'Protocol Space Level {d}', f'協議空間等級 {d}', f'{ps}レベル{d}', f'{ps} 레벨 {d}'))
    opens.setdefault(first_severe, []).append(sea)
    opens.setdefault(dl, []).append(L(f'{dd} of Crisis Drills and RE-Crisis', f'{cd}與{rc}的{dd}', f'{cd}と{rc}の{dd}', f'{josa(cd, AND)} {rc}의 {dd}'))
    out = [L(f'| {el} | Operator level cap | Lowest enemy level | {al} needed | Opens |', f'| {el} | 幹員等級上限 | 敵人最低等級 | 需要的{al} | 開放 |',
             f'| {el} | オペレーターのレベル上限 | 敵の最低レベル | 必要な{al} | 開放 |', f'| {el} | 오퍼레이터 레벨 상한 | 적 최저 레벨 | 필요한 {al} | 개방 |'),
           '| --- | --- | --- | --- | --- |']
    for x in SANITY['explorationLevels']:
        out.append(f"| {x['level']} | {x['operatorCap']} | {x['enemyLevel']} | {x['authority'] or '–'} | {sep.join(opens.get(x['level'], []))} |")
    out += ['', L('The English fan wiki ties Authority Level 25 to Exploration Level 3 instead of 4.', f'英文玩家維基把{al} 25 列為{el} 3 的條件，而不是 4。',
                  f'英語のファンWikiは、{al}25を{el}4ではなく3の条件としている。', f'영어 팬 위키는 {al} 25를 {el} 4가 아닌 3의 조건으로 적는다.')]
    return out


def sanity(lang):
    L = chooser(lang)
    S = SANITY['sanity']
    T = lambda en: SANITY['terms'][en][lang]  # noqa: E731
    I = lambda i: SANITY['items'][i][lang]  # noqa: E731
    sep = bp.sep_of(lang)
    san, ps, el, al = T('Sanity'), T('Protocol Space'), T('Exploration Level'), T('Authority Level')
    sea, dd, rc, cd = T('Severe Energy Alluvium'), T('Deep Dive Mode'), T('RE-Crisis'), T('Crisis Drills')
    fe, ogm, opx = T('Flawless Essence'), T('Origeometry'), T('Operational EXP')
    titles = {EN: 'Sanity and Protocol Spaces', ZH: '理智與協議空間', CN: '理智与协议空间',
              JA: f"{SANITY['terms']['Sanity'][JA]}と{SANITY['terms']['Protocol Space'][JA]}",
              KO: f"{josa(SANITY['terms']['Sanity'][KO], AND)} {SANITY['terms']['Protocol Space'][KO]}"}
    caps = dict((lv, c) for lv, c in S['capByAuthority'])
    assert max(caps) == 60
    max_cap, start_cap = caps[60], caps[1]
    per_day = 86400 // S['regenSeconds'] * S['regenValue']
    mins, secs = divmod(S['regenSeconds'], 60)
    unlock, first_severe, dl = sanity_unlocks()
    u3, u4, u5 = unlock[3], unlock[4], unlock[5]
    desc = L(f'Sanity is the stamina spent on Protocol Spaces and Severe Energy Alluvium: {per_day} a day, a cap of {start_cap} to {max_cap}.',
             f'理智是用於協議空間與重度能量淤積點的體力：每天恢復 {per_day}，上限 {start_cap} 到 {max_cap}。',
             f'{san}は{ps}と{sea}で使うスタミナで、1日{per_day}回復し、上限は{start_cap}〜{max_cap}。',
             f'{josa(san, TOPIC)} {josa(ps, AND)} {sea}에 쓰는 스태미나로, 하루 {per_day} 회복되며 상한은 {start_cap}~{max_cap}이다.')
    caveat = L(f'Protocol Space Levels 3, 4 and 5 open only at Exploration Level {u3}, {u4} and {u5}. Severe Energy Alluvium needs Exploration Level {first_severe}; Deep Dive Mode, the only way to spend Sanity on Crisis Drills and RE-Crisis, needs Exploration Level {dl}.',
               f'協議空間的等級 3、4、5 要到探索等級 {u3}、{u4}、{u5} 才開放。重度能量淤積點需要探索等級 {first_severe}；深潛模式是危境預演與危境再現唯一消耗理智的方式，需要探索等級 {dl}。',
               f'{ps}のレベル3・4・5は{el}{u3}・{u4}・{u5}で開放される。{sea}には{el}{first_severe}が必要で、{cd}と{rc}で{san}を使う唯一の方法である{dd}には{el}{dl}が必要である。',
               f'{ps}의 레벨 3·4·5는 {el} {u3}·{u4}·{u5}에서 열린다. {sea}에는 {josa(f"{el} {first_severe}", SUBJ)} 필요하고, {josa(cd, AND)} {rc}에서 {josa(san, OBJ)} 쓰는 유일한 방법인 {dd}에는 {josa(f"{el} {dl}", SUBJ)} 필요하다.')
    tut = bp.GAME_TABLES[0].replace('/tree/', '/blob/') + '/WikiTutorialPageTable.json'
    sources = [(L('In-game tutorials Sanity, Protocol Space and Energy Alluvium, WikiTutorialPageTable (game data 1.7)',
                  '遊戲內教學「理智」「協議空間」「能量淤積點」，WikiTutorialPageTable（遊戲資料 1.7）',
                  f'ゲーム内チュートリアル「{san}」「{ps}」「{sea}」、WikiTutorialPageTable（ゲームデータ 1.7）',
                  f'게임 내 튜토리얼 「{san}」 「{ps}」 「{sea}」, WikiTutorialPageTable(게임 데이터 1.7)'), tut),
               (bp.GAME_TABLES[1][lang], bp.GAME_TABLES[0]),
               (L('[Homecoming] Version Update Notes', '「向淵行」版本更新說明', '「向淵行」バージョンアップデートの説明', '「심연으로」 버전 업데이트 설명'),
                'https://endfield.gryphline.com/en-us/news/5200'),
               (L('[Sanctuary of Ink] Version Update Notes', '「丹青渡」版本更新說明', '「丹青渡」 バージョンアップデートについて', '「단청도」 버전 업데이트 설명'),
                'https://endfield.gryphline.com/en-us/news/9560'),
               (L('Arknights: Endfield Zeroth Directive: DEV Comm', '《明日方舟：終末地》「零號委託」開發組通訊', '『アークナイツ：エンドフィールド』「初号指令」開発通信', '「명일방주: 엔드필드」 [미션 제로] 개발자 통신'),
                'https://endfield.gryphline.com/en-us/news/3846'),
               (L('Endfield Talos Wiki, Exploration Level', 'Endfield Talos Wiki 的 Exploration Level 頁', 'Endfield Talos Wiki、Exploration Level', 'Endfield Talos Wiki, Exploration Level'),
                'https://endfield.wiki.gg/wiki/Exploration_Level'),
               (L('Endfield Talos Wiki, Protocol Space', 'Endfield Talos Wiki 的 Protocol Space 頁', 'Endfield Talos Wiki、Protocol Space', 'Endfield Talos Wiki, Protocol Space'),
                'https://endfield.wiki.gg/wiki/Protocol_Space'),
               (L('GameWith, Arknights: Endfield Sanity guide', 'GameWith 的 Arknights: Endfield 理智攻略（英文）', 'GameWith、Arknights: Endfield の理性攻略（英語）', 'GameWith, Arknights: Endfield 이성 공략(영어)'),
                'https://gamewith.net/akendfield/72705')]
    out = front(lang, titles, desc, L('Arknights: Endfield, global service, Version 1.7; numbers from game data 1.7', '《明日方舟：終末地》國際版，1.7 版；數值出自遊戲資料 1.7',
                                      f'{GAME[JA]}グローバル版、バージョン1.7。数値はゲームデータ 1.7 による', f'{GAME[KO]} 글로벌 서비스, 1.7 버전. 수치는 게임 데이터 1.7 기준'),
                caveat, '2026-11-25', sources, verified='2026-12-09')

    def bundle(b, counts=True):
        return sep.join(f'{I(i)} ×{n:,}' if counts and n else I(i) for i, n in b['fixed'] if i != 'item_adventureexp')

    def ladder(first, last):
        step = caps[first] - caps[first - 1]
        assert all(caps[x] - caps[x - 1] == step for x in range(first, last + 1)), (first, last)
        return step, caps[last]
    s1, c35 = ladder(2, 35)
    s2, c50 = ladder(36, 50)
    s3, c60 = ladder(51, 60)
    ex = S['restoreByOrigeometry']
    n_o = len(S['origeometryCosts'])
    ladder_o = sep.join(str(c) for c in S['origeometryCosts'])
    meds = sep.join(str(m) for m in S['meds'])
    se, sx, sm, sp, tm = T('Sanity Essence'), T('Sanity Extractor'), T('Sanity Meds'), T('Sanity Usage Permit'), T('Transmute')
    ess, ep, pm = S['essenceRestores'], S['essenceMax'], S['permitPerSanity']
    out += ['', f'## {san}', '',
            L(f'Sanity recovers by {S["regenValue"]} every {mins} minutes {secs} seconds, {per_day} a day, until it reaches the cap. The cap is {start_cap} at Authority Level 1 and rises with each Authority Level: by {s1} up to level 35 ({c35}), by {s2} up to level 50 ({c50}) and by {s3} up to level 60 ({c60}).',
              f'理智每 {mins} 分 {secs} 秒恢復 {S["regenValue"]} 點，每天 {per_day} 點，恢復到上限為止。上限在權限等階 1 時為 {start_cap}，之後每升一級提高：到 35 級每級 +{s1}（{c35}），到 50 級每級 +{s2}（{c50}），到 60 級每級 +{s3}（{c60}）。',
              f'{san}は{mins}分{secs}秒ごとに{S["regenValue"]}、1日{per_day}回復し、上限に達すると止まる。上限は{al}1で{start_cap}、{al}が1上がるごとに、35までは{s1}（{c35}）、50までは{s2}（{c50}）、60までは{s3}（{c60}）増える。',
              f'{josa(san, TOPIC)} {mins}분 {secs}초마다 {S["regenValue"]}, 하루 {per_day}씩 회복되며 상한에 이르면 멈춘다. 상한은 {al} 1에서 {start_cap}이고, {josa(al, SUBJ)} 1 오를 때마다 35까지는 {s1}({c35}), 50까지는 {s2}({c50}), 60까지는 {s3}({c60})씩 늘어난다.'), '',
            L(f'Sanity pays for the rewards of Protocol Spaces, Crisis Drills, RE-Crisis in Deep Dive Mode and Severe Energy Alluvium, and for a larger yield from Transmute, which turns high-tier materials into lower-tier ones in the Crafting screen. Each Sanity spent on those rewards also gives 6 Operational EXP, which raises the Authority Level.',
              f'理智用於領取協議空間、危境預演、深潛模式的危境再現與重度能量淤積點的獎勵，也可在製作畫面的{tm}（把高階材料轉為低階材料）中提高產量。領取上述獎勵時，每消耗 1 點理智另得 6 點{opx}，用於提升權限等階。',
              f'{san}は{ps}、{cd}、{dd}の{rc}、{sea}の報酬を受け取るときに使い、クラフト画面の{tm}（上位素材を下位素材に変える）で産出を増やすときにも使う。これらの報酬で{san}を1使うごとに、{al}を上げる{opx}が6手に入る。',
              f'{josa(san, TOPIC)} {ps}, {cd}, {dd}의 {rc}, {sea}의 보상을 받을 때 쓰며, 제작 화면의 {tm}(상위 재료를 하위 재료로 바꾸기)에서 산출량을 늘릴 때도 쓴다. 이 보상에 {josa(san, OBJ)} 1 쓸 때마다 {josa(al, OBJ)} 올리는 {josa(opx, SUBJ)} 6 들어온다.'), '',
            L('## Restoring Sanity', '## 恢復理智', f'## {san}の回復', f'## {san} 회복'), '',
            L('| Item | Sanity | How it works |', '| 道具 | 理智 | 說明 |', f'| アイテム | {san} | 説明 |', f'| 아이템 | {san} | 설명 |'), '| --- | --- | --- |',
            L(f'| {ogm} | {ex} per use | The uses of one day cost {ladder_o} Origeometry; at most {n_o} a day[^1] |',
              f'| {ogm} | 每次 {ex} | 同一天內各次依序消耗 {ladder_o} 個{ogm}，每天最多 {n_o} 次[^1] |',
              f'| {ogm} | 1回{ex} | 同じ日の各回に{ogm}を順に{ladder_o}個使う。1日最大{n_o}回[^1] |',
              f'| {ogm} | 1회 {ex} | 같은 날 각 회차에 {josa(ogm, OBJ)} 차례로 {ladder_o}개 쓴다. 하루 최대 {n_o}회[^1] |'),
            L(f'| {se} | {ess} | Made by filling a {sx} with {ess} Sanity; at most {ep} held |',
              f'| {se} | {ess} | 在{sx}中注入 {ess} 點理智製成，最多持有 {ep} 個 |',
              f'| {se} | {ess} | {sx}に{san}を{ess}注いで作る。最大{ep}個まで持てる |',
              f'| {se} | {ess} | {sx}에 {josa(san, OBJ)} {ess} 넣어 만든다. 최대 {ep}개까지 보유 |'),
            L(f'| {sm} | {meds} | Since Version 1.6, meds with an end date are used by themselves on that date; Sanity beyond the cap then fills {sx}s |',
              f'| {sm} | {meds} | 自 1.6 版起，有使用期限的{sm}在期限當天自動使用；超出上限的理智注入{sx} |',
              f'| {sm} | {meds} | バージョン1.6から、使用期限のある{sm}はその日に自動で使われ、上限を超えた{san}は{sx}に注がれる |',
              f'| {sm} | {meds} | 1.6 버전부터 사용 기한이 있는 {josa(sm, TOPIC)} 그날 자동으로 사용되며, 상한을 넘는 {josa(san, TOPIC)} {sx}에 채워진다 |'), '',
            L(f'A {sp} doubles both the Sanity spent and the rewards of a claim; it takes 1 permit for every {pm} Sanity consumed.',
              f'{sp}可讓一次領取消耗雙倍理智並獲得雙倍獎勵；每消耗 {pm} 點理智需要 1 張。',
              f'{sp}を使うと、1回の受け取りで消費する{san}と報酬がどちらも2倍になる。消費{san}{pm}ごとに1枚必要である。',
              f'{josa(sp, OBJ)} 쓰면 한 번 받을 때 소모하는 {josa(san, AND)} 보상이 모두 2배가 된다. 소모 {san} {pm}마다 1장이 필요하다.')]

    # Exploration Level
    al_link = link(lang, al, 'systems/authority-level')
    out += ['', f'## {el}', '',
            L(f'The Exploration Level sets the operator level cap and the lowest enemy level in the world, and opens higher Protocol Space levels, Severe Energy Alluvium and Deep Dive Mode. Levels 4 to 7 each need an {al_link} and a mission.',
              f'{el}決定幹員等級上限與野外敵人的最低等級，並開放更高的協議空間等級、{sea}與{dd}。等級 4 到 7 各需要一定的{al_link}並完成一項任務。',
              f'{el}はオペレーターのレベル上限とフィールドの敵の最低レベルを決め、より高い{ps}レベル、{sea}、{dd}を開放する。レベル4〜7には、それぞれ{al_link}と任務1つが必要である。',
              f'{josa(el, TOPIC)} 오퍼레이터 레벨 상한과 필드 적의 최저 레벨을 정하고, 더 높은 {ps} 레벨, {sea}, {josa(dd, OBJ)} 연다. 레벨 4~7에는 각각 {josa(al, AND).replace(al, al_link)} 임무 1개가 필요하다.'), '']
    out += el_table(lang)

    # Protocol Spaces
    two_sets = [s for s in SANITY['series'] if any('otherSet' in st for st in s['stages'])]
    n_two = len(two_sets)
    lo = min(st['difficulty'] for s in two_sets for st in s['stages'] if 'otherSet' in st)
    assert all(st['difficulty'] >= lo for s in two_sets for st in s['stages'] if 'otherSet' in st)
    out += ['', L('## Protocol Spaces for progression materials', f'## 培養材料的{ps}', f'## 育成素材の{ps}', f'## 육성 재료 {ps}'), '',
            L(f'Each Protocol Space below has five levels. Each level opens once the level below it is cleared; Levels 3, 4 and 5 also need Exploration Level {u3}, {u4} and {u5}. The rewards of a claim are fixed. In {n_two} of them, Levels {lo} to 5 offer two reward sets, and the player chooses one before entering.',
              f'以下每個{ps}有五個等級，通關前一級後開放下一級；等級 3、4、5 另需{el} {u3}、{u4}、{u5}。每次領取的獎勵固定。其中 {n_two} 個的等級 {lo} 到 5 有兩組獎勵，進入前選擇其一。',
              f'以下の{ps}にはそれぞれ5つのレベルがあり、1つ下のレベルをクリアすると次が開く。レベル3・4・5には{el}{u3}・{u4}・{u5}も必要である。1回の受け取りの報酬は固定である。そのうち{n_two}つではレベル{lo}〜5に報酬セットが2つあり、入る前にどちらか1つを選ぶ。',
              f'아래 {ps}에는 각각 5개의 레벨이 있으며, 아래 레벨을 클리어하면 다음 레벨이 열린다. 레벨 3·4·5에는 {el} {u3}·{u4}·{u5}도 필요하다. 한 번 받는 보상은 고정이다. 그중 {n_two}개는 레벨 {lo}~5에 보상 세트가 2개 있어, 입장 전에 하나를 고른다.')]
    for s in SANITY['series']:
        two = any('otherSet' in st for st in s['stages'])
        head = L('| Level | Stage | Sanity | Recommended level | Rewards |', '| 等級 | 關卡 | 理智 | 推薦等級 | 獎勵 |', f'| レベル | ステージ | {san} | 推奨レベル | 報酬 |', f'| 레벨 | 스테이지 | {san} | 권장 레벨 | 보상 |')
        if two:
            head += L(' Other set |', ' 另一組獎勵 |', ' もう1つの報酬セット |', ' 다른 보상 세트 |')
        out += ['', f"### {s['name'][lang]}", '', head, '|' + ' --- |' * (6 if two else 5)]
        for st in s['stages']:
            row = f"| {st['difficulty']} | {st['name'][lang]} | {st['sanity']} | {st['level']} | {bundle(st['rewards'])} |"
            if two:
                row += f" {bundle(st['otherSet']) if 'otherSet' in st else ''} |"
            out.append(row)

    def deep_table(group, label):
        rows = ['', L(f'| {label} | Deep Dive stage | Sanity | Drops | Chance drops | First clear |', f'| {label} | 深潛關卡 | 理智 | 掉落 | 機率掉落 | 首次通關 |',
                      f'| {label} | {dd}のステージ | {san} | ドロップ | 確率ドロップ | 初回クリア |', f'| {label} | {dd} 스테이지 | {san} | 드롭 | 확률 드롭 | 최초 클리어 |'),
                '| --- | --- | --- | --- | --- | --- |']
        for s in group:
            st = next(x for x in s['stages'] if x['deepDive'])
            r = st['deepDiveRewards']
            rows.append(f"| {s['name'][lang]} | {st['name'][lang]} | {st['deepDive']} | {bundle(r, counts=False)} | {sep.join(I(i) for i in r['chance'])} | {bundle(st['firstClear'])} |")
        return rows
    cd_cost = {st['deepDive'] for s in SANITY['advanced'] for st in s['stages']}
    rc_cost = {st['deepDive'] for s in SANITY['recrisis'] for st in s['stages'] if st['deepDive']}
    assert len(cd_cost) == 1 and len(rc_cost) == 1
    cd_cost, rc_cost = cd_cost.pop(), rc_cost.pop()
    a0, a5 = SANITY['advanced'][0]['name'][lang], SANITY['advanced'][-1]['name'][lang]
    pro = link(lang, L('Operator progression', '幹員養成', 'オペレーター育成', '오퍼레이터 육성'), 'systems/operator-progression')
    out += ['', f'## {cd}', '',
            L(f'Crisis Drills ({a0} to {a5}) give the rare materials of Promotion IV ({pro}). Sanity is spent on them only in Deep Dive Mode, from Exploration Level {dl}, at {cd_cost} a claim; the first clear gives a fixed reward.',
              f'{cd}（{a0}到{a5}）產出精英化 IV 的稀有材料（{pro}）。只有{dd}會消耗理智，{el} {dl} 起開放，每次領取 {cd_cost} 點；首次通關有固定獎勵。',
              f'{cd}（{a0}〜{a5}）では、{J("Promotion IV")}のレア素材が手に入る（{pro}）。{san}を使うのは{dd}のみで、{el}{dl}から1回{cd_cost}。初回クリアには固定報酬がある。',
              f'{cd}({a0}~{a5})에서는 {K("Promotion IV")}의 희귀 재료를 얻는다({pro}). {josa(san, OBJ)} 쓰는 것은 {dd}뿐이며, {el} {dl}부터 1회 {cd_cost}이다. 최초 클리어에는 고정 보상이 있다.')]
    out += deep_table(SANITY['advanced'], L('Crisis Drill', cd, cd, cd))
    out += ['', f'## {rc}', '',
            L(f'Each RE-Crisis is a boss fight in three or four stages, which cost no Sanity and give a first-clear reward. The last stage also has Deep Dive Mode from Exploration Level {dl}, at {rc_cost} Sanity a claim.',
              f'每個{rc}是分成三或四個關卡的首領戰，關卡不消耗理智，首次通關有獎勵。最後一關在{el} {dl} 起另有{dd}，每次領取 {rc_cost} 點理智。',
              f'{rc}はそれぞれ3〜4ステージのボス戦で、ステージ自体は{san}を使わず、初回クリア報酬がある。最後のステージには{el}{dl}から{dd}があり、1回{rc_cost}{san}を使う。',
              f'{josa(rc, TOPIC)} 각각 3~4개 스테이지로 된 보스전으로, 스테이지 자체는 {josa(san, OBJ)} 쓰지 않으며 최초 클리어 보상이 있다. 마지막 스테이지에는 {el} {dl}부터 {josa(dd, SUBJ)} 있고, 1회 {josa(f"{san} {rc_cost}", OBJ)} 쓴다.')]
    out += deep_table(SANITY['recrisis'], rc)

    # Severe Energy Alluvium
    stats = bp.ESSENCE['stats']
    st_name = lambda t: stats[t]['name'][lang]  # noqa: E731
    attrs = sep.join(st_name(t) for t in ('attr_str', 'attr_agi', 'attr_wisd', 'attr_will', 'attr_main'))
    region = {'valley': T('Valley IV'), 'wuling': T('Wuling')}
    vp, wp = T('Valley Engraving Permit'), T('Wuling Engraving Permit')
    out += ['', f'## {sea}', '',
            L(f'From Exploration Level {first_severe} every Energy Alluvium is a Severe Energy Alluvium: once its enemies are defeated, Sanity claims {fe}s. Each site gives Essences from its own range of stats: any of the five attribute stats ({attrs}) and the secondary and skill stats below. An engraving permit of the region ({vp} in Valley IV, {wp} in Wuling) pre-engraves stats to narrow that range.',
              f'{el} {first_severe} 起，所有能量淤積點都變為{sea}：擊敗敵人後，以理智領取{fe}。每個地點的基質詞條有各自的範圍：五種能力值詞條（{attrs}）都可能出現，副屬性與技能詞條見下表。該區域的刻寫券（四號谷地用{vp}，武陵用{wp}）可預先刻寫詞條，縮小範圍。',
              f'{el}{first_severe}から、すべてのエネルギー体は{sea}になり、敵を倒したあと{san}で{fe}を受け取る。地点ごとに基質のステータスの範囲が決まっており、能力値は5種（{attrs}）すべて、サブとスキルは下の表のとおりである。地域の刻印券（{region["valley"]}は{vp}、{region["wuling"]}は{wp}）でステータスを事前刻印し、範囲を絞れる。',
              f'{el} {first_severe}부터 모든 에너지체는 {josa(sea, SUBJ)} 되며, 적을 쓰러뜨린 뒤 {josa(san, TO)} {josa(fe, OBJ)} 받는다. 지점마다 기질 능력치의 범위가 정해져 있으며, 능력치는 5종({attrs}) 모두, 보조와 스킬은 아래 표와 같다. 지역 각인권({josa(region["valley"], TOPIC)} {vp}, {josa(region["wuling"], TOPIC)} {wp})으로 능력치를 미리 각인해 범위를 좁힐 수 있다.'), '',
            L(f'| {el} | Sanity a claim |', f'| {el} | 每次領取的理智 |', f'| {el} | 1回の{san} |', f'| {el} | 1회 {san} |'), '| --- | --- |']
    for x in SANITY['explorationLevels']:
        if x['alluvium'][0]:
            out.append(f"| {x['level']} | {x['alluvium'][0]} |")
    out += ['', L('| Site | Region | Secondary stats | Skill stats |', '| 地點 | 區域 | 副屬性詞條 | 技能詞條 |', '| 地点 | 地域 | サブステータス | スキルステータス |', '| 지점 | 지역 | 보조 능력치 | 스킬 능력치 |'),
            '| --- | --- | --- | --- |']
    for s in SANITY['alluvium']:
        out.append(f"| {SITE_NAME.sub('', s['name'][lang])} | {region[s['region']]} | {sep.join(st_name(t) for t in s['secondary'])} | {sep.join(st_name(t) for t in s['skill'])} |")

    # Weapons
    wl = link(lang, L('Weapons list', '武器列表', '武器一覧', '무기 목록'), 'systems/weapons')
    out += ['', L(f'## Where each weapon\'s {fe} drops', f'## 各武器的{fe}在哪裡掉落', f'## 武器ごとの{fe}の入手地点', f'## 무기별 {fe} 획득 지점'), '',
            L(f'An Essence fits a weapon fully when it carries all three of the weapon\'s Essence stats ({wl}). Every site gives every attribute stat, so the secondary and skill stats decide which sites can give a weapon\'s full Essence.',
              f'基質帶有武器全部三個基質詞條時，才完全對應該武器（{wl}）。每個地點都會出所有能力值詞條，因此由副屬性與技能詞條決定哪些地點能出該武器的完整基質。',
              f'基質が武器の3つの基質ステータスをすべて持つとき、その武器に完全に合う（{wl}）。能力値はどの地点でも出るため、サブとスキルのステータスで、その武器に完全に合う基質が出る地点が決まる。',
              f'기질이 무기의 기질 능력치 3개를 모두 가질 때 그 무기에 완전히 맞는다({wl}). 능력치는 모든 지점에서 나오므로, 보조와 스킬 능력치가 그 무기에 완전히 맞는 기질이 나오는 지점을 정한다.'), '',
            ]
    for rarity in sorted({w['rarity'] for w in WEAPONS if bp.ESSENCE['weapons'].get(w['id'])}, reverse=True):
        out += [L(f'### {rarity}-star weapons', f'### {rarity} 星武器', f'### 星{rarity}の武器', f'### {rarity}성 무기'), '',
                L('| Weapon | Essence stats | Sites |', '| 武器 | 基質詞條 | 地點 |', f"| 武器 | {J('Essence Stats')} | 地点 |", f"| 무기 | {K('Essence Stats')} | 지점 |"),
                '| --- | --- | --- |']
        for w in sorted((w for w in WEAPONS if w['rarity'] == rarity), key=lambda w: w['name'][EN]):
            tags = bp.ESSENCE['weapons'].get(w['id'])
            if not tags:
                continue
            _, sec, skill = tags
            where = [SITE_NAME.sub('', s['name'][lang]) for s in SANITY['alluvium'] if sec in s['secondary'] and skill in s['skill']]
            assert where, w['id']
            out.append(f"| {w['name'][lang]} | {sep.join(st_name(t) for t in tags)} | {sep.join(where)} |")
        out.append('')
    out.pop()
    out += ['', L('[^1]: [GameWith, Arknights: Endfield Sanity guide, in English](https://gamewith.net/akendfield/72705)',
                  '[^1]: [GameWith 的 Arknights: Endfield 理智攻略（英文）](https://gamewith.net/akendfield/72705)',
                  '[^1]: [GameWith、Arknights: Endfield の理性攻略（英語）](https://gamewith.net/akendfield/72705)',
                  '[^1]: [GameWith, Arknights: Endfield 이성 공략(영어)](https://gamewith.net/akendfield/72705)')]
    write('systems', 'sanity', lang, out)

MATERIALS = load('materials.json')
ROMAN = {1: 'I', 2: 'II', 3: 'III', 4: 'IV'}


def span(nums, dash):
    """1, 2, 3 -> '1–3'; one number alone."""
    nums = sorted(nums)
    assert nums == list(range(nums[0], nums[-1] + 1)), nums
    return str(nums[0]) if len(nums) == 1 else f'{nums[0]}{dash}{nums[-1]}'


def materials(lang):
    L = chooser(lang)
    M = MATERIALS['materials']
    T = lambda en: MATERIALS['terms'][en][lang]  # noqa: E731
    I = lambda i: M[i]['name'][lang] if i in M else MATERIALS['gold'][lang]  # noqa: E731
    sep = bp.sep_of(lang)
    dash = L('–', '–', '～', '~')
    n_ops, n_wpn = len(MATERIALS['operators']), MATERIALS['weaponCount']
    seeds = [i for i in M if '_seed_' in i]
    items = [i for i in M if i not in seeds]
    prog = [i for i in items if M[i]['group'] == 'progression']
    plants = [i for i in items if M[i]['group'] == 'rare']
    assert all(M[i].get('seed') for i in plants) and len(plants) == len(seeds)
    mastery = T('Mastery')
    seed = L('seed', MATERIALS['seedType'][ZH], '基核', '재배 코어')   # ja, ko: the word of the game's extraction text
    titles = {EN: 'Materials list', ZH: '材料列表', CN: '材料列表', JA: '素材一覧', KO: '재료 목록'}
    desc = L(f'The {len(items)} progression and rare materials spent on operators, weapons and Essences, and {len(seeds)} seeds that grow plants.',
             f'{T("Progression Materials")}與{T("Rare Materials")}：用於幹員、武器與基質的 {len(items)} 種道具，以及 {len(seeds)} 種{seed}。',
             f'オペレーター・武器・基質に使う素材{len(items)}種と、植物を育てる{seed}{len(seeds)}種。',
             f'{T("Progression Materials")}와 {T("Rare Materials")}: 오퍼레이터·무기·기질에 쓰는 아이템 {len(items)}종과 식물을 키우는 {seed} {len(seeds)}종.')
    other = sum(1 for o in MATERIALS['operators'] if o['promotion4'][0][0] not in [x[0] for x in o['mastery']])
    caveat = L(f'Each operator takes two rare materials for {mastery} and one for {T("Promotion IV")}, and for {other} of the {n_ops} operators the Promotion IV material is neither of the two.',
               f'每名幹員的{mastery}用兩種珍貴培養材料，{T("Promotion IV")}用一種；{n_ops} 名幹員中有 {other} 名的{T("Promotion IV")}材料不在{mastery}的兩種之內。',
               f'各オペレーターの{mastery}には2種、{T("Promotion IV")}には1種の貴重素材が必要で、{n_ops}人中{other}人は{T("Promotion IV")}の素材が{mastery}の2種のどちらでもない。',
               f'오퍼레이터마다 {josa(mastery, SUBJ)} 희귀 재료 2종, {josa(T("Promotion IV"), SUBJ)} 1종을 쓰며, {n_ops}명 중 {other}명은 {T("Promotion IV")} 재료가 {mastery} 재료 2종 중 어느 것도 아니다.')
    sources = [(bp.GAME_TABLES[1][lang], bp.GAME_TABLES[0]),
               (L('Endfield Talos Wiki, Weapon (Tuning costs)', 'Endfield Talos Wiki 的 Weapon 頁（突破花費）', 'Endfield Talos Wiki、Weapon（突破費用）', 'Endfield Talos Wiki, Weapon(돌파 비용)'),
                'https://endfield.wiki.gg/wiki/Weapon'),
               (L('Endfield Talos Wiki, Operator (skill upgrade costs)', 'Endfield Talos Wiki 的 Operator 頁（技能升級花費）', 'Endfield Talos Wiki、Operator（スキル強化費用）', 'Endfield Talos Wiki, Operator(스킬 강화 비용)'),
                'https://endfield.wiki.gg/wiki/Operator')]
    out = front(lang, titles, desc, L('Arknights: Endfield, global service, Version 1.7; numbers from game data 1.7', '《明日方舟：終末地》國際版，1.7 版；數值出自遊戲資料 1.7',
                                      f'{GAME[JA]}グローバル版、バージョン1.7。数値はゲームデータ 1.7 による', f'{GAME[KO]} 글로벌 서비스, 1.7 버전. 수치는 게임 데이터 1.7 기준'),
                caveat, '2026-11-25', sources, verified='2026-12-09')

    def ops_n(n):
        return L(f'{n} operator' + ('s' if n > 1 else ''), f'{n} 名幹員', f'{n}人', f'{n}명')

    def uses(i):
        m, parts = M[i], []
        u = m.get('uses', {})
        pro = u.get('promotion', {})
        if pro:
            names_ = sep.join(T(f'Promotion {ROMAN[int(st)]}') for st in sorted(pro, key=int))
            counts = set(pro.values())
            assert len(counts) == 1, i
            n = counts.pop()
            parts.append(names_ if n == n_ops else L(f'{names_} ({ops_n(n)})', f'{names_}（{ops_n(n)}）', f'{names_}（{ops_n(n)}）', f'{names_}({ops_n(n)})'))
        sk = {int(k): v for k, v in u.get('skill', {}).items()}
        low = [k for k in sk if k <= 9]
        if low:
            assert {sk[k] for k in low} == {n_ops}, i
            r = span(low, dash)
            parts.append(L(f'skill levels {r}', f'技能 {r} 級', f'スキルレベル{r}', f'스킬 레벨 {r}'))
        high = [k - 9 for k in sk if k >= 10]
        if high:
            counts = {sk[k + 9] for k in high}
            assert len(counts) == 1, i
            n = counts.pop()
            r = span(high, dash)
            base = L(f'{mastery} {r}', f'{mastery} {r}', f'{mastery}{r}', f'{mastery} {r}')
            parts.append(base if n == n_ops else L(f'{base} ({ops_n(n)})', f'{base}（{ops_n(n)}）', f'{base}（{ops_n(n)}）', f'{base}({ops_n(n)})'))
        if u.get('node'):
            parts.append(L('Ability Matrix nodes', '天賦陣列的節點', '素質・配属スキルのノード', '재능 배열 노드'))
        tun = u.get('tuning', {})
        if tun:
            counts = set(tun.values())
            assert len(counts) == 1, i
            n = counts.pop()
            r = span([int(k) for k in tun], dash)
            base = L(f'Tuning {r}', f'{T("Tune")} {r}', f'{T("Tune")}{r}', f'{T("Tune")} {r}')
            parts.append(base if n == n_wpn else L(f'{base} ({n} weapons)', f'{base}（{n} 把武器）', f'{base}（武器{n}種）', f'{base}(무기 {n}종)'))
        e = m.get('exp')
        if e:
            v = f"{e['value']:,}"
            parts.append({'operator': L(f'{T("Operator EXP")} {v}, up to level 60', f'幹員經驗 {v}，用於 60 級以前', f'オペレーターEXP {v}、レベル60まで', f'오퍼레이터 경험치 {v}, 60레벨까지'),
                          'operator-61': L(f'{T("Operator EXP")} {v}, levels 61 to 90', f'幹員經驗 {v}，用於 61 至 90 級', f'オペレーターEXP {v}、レベル61～90', f'오퍼레이터 경험치 {v}, 61~90레벨'),
                          'weapon': L(f'Weapon EXP {v}', f'武器經驗 {v}', f'武器EXP {v}', f'무기 경험치 {v}')}[e['kind']])
        if m.get('etching'):
            parts.append(T('Essence Etching'))
        if i.startswith('item_gem_stable_energy_point_'):
            region = T('Valley IV') if i.endswith('_tundra') else T('Wuling')
            sl = link(lang, T('Severe Energy Alluvium'), 'systems/sanity')
            parts.append(L(f'choosing an Essence stat in advance at {sl} in {region}', f'在{region}的{sl}預先刻寫基質詞條',
                           f'{region}の{sl}で基質ステータスを事前に刻印', f'{region}의 {sl}에서 기질 능력치를 미리 각인'))
        assert parts, i
        return sep.join(parts)

    def obtained(i):
        seen, out_ = set(), []
        for w in M[i]['obtain']:
            n = w['name'][lang]
            if lang == EN and w['way'].startswith('item_obtain_gather_map'):
                n = 'Gathering: ' + n
            if n not in seen:
                seen.add(n)
                out_.append(n)
        return sep.join(out_)

    out += [f'## {T("Progression Materials")}', '',
            L('| Material | Rarity | Use | Obtained from |', '| 材料 | 稀有度 | 用途 | 取得方式 |', '| 素材 | レア度 | 用途 | 入手方法 |', '| 재료 | 희귀도 | 용도 | 획득 방법 |'),
            '| --- | --- | --- | --- |']
    out += [f"| {I(i)} | {M[i]['rarity']} | {uses(i)} | {obtained(i)} |" for i in prog]

    extraction = {w['name'][lang] for s in seeds for w in M[s]['obtain']}
    assert len(extraction) == 1, extraction
    ext = extraction.pop()
    gc = T('Growth Chamber')
    st = seed
    out += ['', f'## {T("Rare Materials")}', '',
            L(f'Every plant also grows in the {gc} of the Dijiang from its {st}; a {st} comes only from extraction in the {gc} ({ext}).',
              f'每種植物都能在帝江號的{gc}由對應的{st}種出；{st}只能在{gc}提取（{ext}）。',
              f'どの植物も帝江号の{gc}で対応する{st}から育てられ、{st}は{gc}での抽出でのみ手に入る（{ext}）。',
              f'모든 식물은 제강호 {gc}에서 해당 {st}로 키울 수 있으며, {josa(st, TOPIC)} {gc} 추출로만 얻는다({ext}).'), '',
            L('| Plant | Rarity | Seed | Use | Obtained from |', f'| 植物 | 稀有度 | {st} | 用途 | 取得方式 |', f'| 植物 | レア度 | {st} | 用途 | 入手方法 |', f'| 식물 | 희귀도 | {st} | 용도 | 획득 방법 |'),
            '| --- | --- | --- | --- | --- |']
    out += [f"| {I(i)} | {M[i]['rarity']} | {I(M[i]['seed'])} | {uses(i)} | {obtained(i)} |" for i in plants]

    # Mastery and Promotion IV of every operator
    each = {c for o in MATERIALS['operators'] for x in o['mastery'] for c in [x[1] // len(x[2])]}
    plant_each = {o['masteryPlant'][1] // 4 for o in MATERIALS['operators']}
    assert len(each) == 1 and len(plant_each) == 1
    each, plant_each = each.pop(), plant_each.pop()
    slots = {'basic': T('Basic Attack'), 'battle': T('Battle Skill'), 'combo': T('Combo Skill'), 'ultimate': T('Ultimate')}
    pairs = {tuple(x[2]) for o in MATERIALS['operators'] for x in o['mastery']}
    assert pairs == {('basic', 'combo'), ('battle', 'ultimate')}, pairs
    bc, bu = (L(f'{slots[a]} and {slots[b]}', f'{slots[a]}與{slots[b]}', f'{slots[a]}と{slots[b]}', f'{josa(slots[a], AND)} {slots[b]}') for a, b in sorted(pairs))
    out += ['', L(f'## {mastery} and {T("Promotion IV")} materials of every operator', f'## 各幹員的{mastery}與{T("Promotion IV")}材料',
                  f'## オペレーターごとの{mastery}と{T("Promotion IV")}の素材', f'## 오퍼레이터별 {josa(mastery, AND)} {T("Promotion IV")} 재료'), '',
            L(f'For every operator the {bc} share one rare material at {mastery} 1 to 3, and the {bu} share the other: {each} for each skill. All four skills also take {plant_each} of one plant each.',
              f'每名幹員的{bc}在{mastery} 1 至 3 共用一種珍貴培養材料，{bu}共用另一種，每個技能各需 {each} 個。四個技能另各需同一種植物 {plant_each} 個。',
              f'どのオペレーターも、{mastery}1～3で{bc}が1種、{bu}がもう1種の貴重素材を共有し、スキルごとに{each}個ずつ必要である。4つのスキルはさらに同じ植物を{plant_each}個ずつ使う。',
              f'모든 오퍼레이터는 {mastery} 1~3에서 {josa(bc, SUBJ)} 희귀 재료 1종을, {josa(bu, SUBJ)} 다른 1종을 함께 쓰며, 스킬마다 {each}개씩 필요하다. 스킬 4개는 같은 식물도 {plant_each}개씩 쓴다.'), '',
            L(f'| Operator | {T("Promotion IV")} | {mastery}: {bc} | {mastery}: {bu} | {mastery}: plant |',
              f'| 幹員 | {T("Promotion IV")} | {mastery}：{bc} | {mastery}：{bu} | {mastery}：植物 |',
              f'| オペレーター | {T("Promotion IV")} | {mastery}：{bc} | {mastery}：{bu} | {mastery}：植物 |',
              f'| 오퍼레이터 | {T("Promotion IV")} | {mastery}: {bc} | {mastery}: {bu} | {mastery}: 식물 |'),
            '| --- | --- | --- | --- | --- |']
    order = sorted(MATERIALS['operators'], key=lambda o: (-o['rarity'], OPS[o['slug']]['name'][EN]))
    for o in order:
        mm = {tuple(x[2]): x for x in o['mastery']}
        cell = lambda x: f'{I(x[0])} ×{x[1]}'  # noqa: E731
        out.append(f"| {op_link(o['slug'], lang)} | {sep.join(cell(x) for x in o['promotion4'])} | {cell(mm[('basic', 'combo')])} | {cell(mm[('battle', 'ultimate')])} | {cell(o['masteryPlant'])} |")

    # What one operator takes in all
    tot = {o['slug']: dict(map(tuple, o['total'])) for o in MATERIALS['operators']}
    keys = set.union(*(set(t) for t in tot.values()))
    specific = {x[0] for o in MATERIALS['operators'] for x in o['promotion4'] + o['mastery'] + [o['masteryPlant']]}
    same = sorted((k for k in keys - specific if len({t.get(k) for t in tot.values()}) == 1), key=lambda k: list(M).index(k) if k in M else -1)
    vary = [k for k in ('item_char_skill_level_1_6', 'item_char_skill_level_7_12', 'item_gold') if k in keys]
    assert keys - specific == set(same) | set(vary), keys - specific - set(same) - set(vary)
    same_txt = sep.join(f'{I(k)} ×{next(iter(tot.values()))[k]:,}' for k in same if k != 'item_gold')
    out += ['', L('## Everything one operator takes', '## 一名幹員的全部花費', '## オペレーター1人に必要な素材の合計', '## 오퍼레이터 1명에게 필요한 재료 합계'), '',
            L(f'All four promotions with their Outfitting nodes, all four skills to {mastery} 3 and every Ability Matrix node take, for every operator, {same_txt}, the materials of the table above, and the following. Operator EXP for levels and its T-Creds are not counted.',
              f'四次精英化與各自的配裝節點、四個技能升到{mastery} 3、天賦陣列的所有節點，每名幹員都需要{same_txt}、上表的材料，以及下表的數量。升級所需的幹員經驗與其{MATERIALS["gold"][lang]}不計在內。',
              f'4回の昇進とその装備適正ノード、4つのスキルの{mastery}3まで、素質・配属スキルの全ノードには、どのオペレーターも{same_txt}、上の表の素材、そして下の表の数が必要である。レベルアップのオペレーターEXPとその{MATERIALS["gold"][lang]}は含まない。',
              f'정예화 4회와 각 장비 노드, 스킬 4개의 {mastery} 3까지, 재능 배열의 모든 노드에는 오퍼레이터마다 {same_txt}, 위 표의 재료, 그리고 아래 표의 수량이 필요하다. 레벨업에 드는 오퍼레이터 경험치와 그 {MATERIALS["gold"][lang]}는 포함하지 않는다.'), '',
            f"| {L('Operator', '幹員', 'オペレーター', '오퍼레이터')} | " + ' | '.join(I(k) for k in vary) + ' |',
            '| --- |' + ' --- |' * len(vary)]
    for o in order:
        out.append(f"| {op_link(o['slug'], lang)} | " + ' | '.join(f"{tot[o['slug']][k]:,}" for k in vary) + ' |')

    # Weapon Tuning
    tune = T('Tune')
    tl = lambda n: L(f'Tuning {n}', f'{tune} {n}', f'{tune}{n}', f'{tune} {n}')  # noqa: E731
    wnames = {w['id']: w['name'][lang] for w in WEAPONS}
    fourth = MATERIALS['tuning']['fourth']
    golds = {b['gold'] for b in fourth}
    die = {tuple(x) for b in fourth for x in b['items'] if x[0] == 'item_weapon_break_high'}
    assert len(golds) == 1 and len(die) == 1
    die = die.pop()
    rare = lambda b: next(x for x in b['items'] if x[0].startswith('item_char_skill_specialize_'))  # noqa: E731
    plant = lambda b: next(x for x in b['items'] if x[0].startswith('item_plant_'))  # noqa: E731
    out += ['', L('## Weapon Tuning', f'## 武器{tune}', f'## 武器の{tune}', f'## 무기 {tune}'), '',
            L(f'Tuning 1 to 3 cost the same for all {n_wpn} weapons; Tuning 4 takes a rare material and a plant that depend on the weapon, not on its rarity.',
              f'{n_wpn} 把武器的{tune} 1 至 3 花費相同；{tune} 4 另需的珍貴培養材料與植物依武器而定，與稀有度無關。',
              f'{n_wpn}種の武器の{tune}1～3は費用が同じで、{tune}4で必要な貴重素材と植物は武器ごとに決まり、レア度とは関係がない。',
              f'무기 {n_wpn}종의 {tune} 1~3은 비용이 같고, {tune} 4에 필요한 희귀 재료와 식물은 레어도가 아니라 무기마다 정해진다.'), '',
            L('| Stage | From level | Materials |', '| 階段 | 等級 | 材料 |', '| 段階 | レベル | 素材 |', '| 단계 | 레벨 | 재료 |'), '| --- | --- | --- |']
    for st in MATERIALS['tuning']['shared']:
        out.append(f"| {tl(st['stage'])} | {st['fromLevel']} | {sep.join(f'{I(i)} ×{n:,}' for i, n in st['items'] + [['item_gold', st['gold']]])} |")
    out.append(f"| {tl(4)} | 80 | {I(die[0])} ×{die[1]}{sep}{L('a rare material', '珍貴培養材料', '貴重素材', '희귀 재료')} ×{rare(fourth[0])[1]}{sep}{L('a plant', '植物', '植物', '식물')} ×{plant(fourth[0])[1]}{sep}{I('item_gold')} ×{golds.pop():,} |")
    out += ['', L(f'### {tl(4)} materials of every weapon', f'### 各武器的{tune} 4 材料', f'### 武器ごとの{tune}4の素材', f'### 무기별 {tune} 4 재료'), '',
            L('| Rare material | Plant | Weapons |', '| 珍貴培養材料 | 植物 | 武器 |', '| 貴重素材 | 植物 | 武器 |', '| 희귀 재료 | 식물 | 무기 |'), '| --- | --- | --- |']
    for b in sorted(fourth, key=lambda b: (list(M).index(rare(b)[0]), list(M).index(plant(b)[0]))):
        ws = sorted((wnames[w] for w in b['weapons']), key=lambda n: n)
        out.append(f"| {I(rare(b)[0])} | {I(plant(b)[0])} | {sep.join(ws)} |")
    write('systems', 'materials', lang, out)


AUTHORITY = load('authority.json')


def authority(lang):
    L = chooser(lang)
    A = AUTHORITY
    T = lambda en: A['terms'][en][lang]  # noqa: E731
    I = lambda i: A['items'][i][lang]  # noqa: E731
    sep = bp.sep_of(lang)
    al, el, opx, om, oro = T('Authority Level'), T('Exploration Level'), T('Operational EXP'), T('Operational Manual'), T('Oroberyl')
    san, ps, sea = T('Sanity'), T('Protocol Space'), T('Severe Energy Alluvium')
    titles = {EN: 'Authority and Exploration Levels', ZH: '權限等階與探索等級', CN: '权限等阶与探索等级',
              JA: f"{A['terms']['Authority Level'][JA]}と{A['terms']['Exploration Level'][JA]}",
              KO: f"{josa(A['terms']['Authority Level'][KO], AND)} {A['terms']['Exploration Level'][KO]}"}
    lv = A['levels']
    top, n_el = lv[-1]['level'], len(SANITY['explorationLevels'])
    total = lv[-1]['total']
    at50 = next(x['total'] for x in lv if x['level'] == 50)
    late = total - at50
    pct = round(late * 100 / total)
    gates = [x['authority'] for x in SANITY['explorationLevels'] if x['authority']]
    g_from = min(x['level'] for x in SANITY['explorationLevels'] if x['authority'])
    g_to = max(x['level'] for x in SANITY['explorationLevels'])
    gl = sep.join(str(g) for g in gates)
    X = A['exploration']
    assert g_from == X['trialFrom'] + 1
    desc = L(f'Authority Level: {top} levels, raised by Operational EXP. The {n_el} Exploration Levels set the operator level cap.',
             f'{al}共 {top} 級，靠{opx}提升；{el}共 {n_el} 級，決定幹員等級上限與野外敵人等級。',
             f'{al}は全{top}段階で{opx}で上がり、{el}は全{n_el}段階でオペレーターのレベル上限と敵のレベルを決める。',
             f'{josa(al, TOPIC)} 총 {top}단계로 {josa(opx, TO)} 오르고, {josa(el, TOPIC)} 총 {n_el}단계로 오퍼레이터 레벨 상한과 적 레벨을 정한다.')
    caveat = L(f'The Exploration Level does not rise with the main missions alone: Levels {g_from} to {g_to} each need Authority Level {gl} first, then a trial mission.',
               f'{el}不會只隨主線任務提升：{g_from} 到 {g_to} 級要先分別達到{al} {gl}，再完成一項試煉任務。',
               f'{el}はメイン任務だけでは上がらない。レベル{g_from}〜{g_to}には、それぞれ先に{al}{gl}が必要で、そのうえで試練の任務を1つクリアする。',
               f'{josa(el, TOPIC)} 메인 임무만으로는 오르지 않는다. 레벨 {g_from}~{g_to}에는 각각 먼저 {al} {josa(gl, SUBJ)} 필요하고, 그다음 시련 임무 1개를 완료해야 한다.')
    ui_src = bp.GAME_TABLES[0].replace('/tree/', '/blob/') + '/TextTable.json'
    sources = [(L('In-game text of the Authority Level, Operational Manual and Exploration Level screens, TextTable (game data 1.7)',
                  f'遊戲內{al}、{om}與{el}畫面的文字，TextTable（遊戲資料 1.7）',
                  f'ゲーム内の{al}・{om}・{el}画面のテキスト、TextTable（ゲームデータ 1.7）',
                  f'게임 내 {al}·{om}·{el} 화면 텍스트, TextTable(게임 데이터 1.7)'), ui_src),
               (bp.GAME_TABLES[1][lang], bp.GAME_TABLES[0]),
               (L('Endfield Talos Wiki, Authority Level', 'Endfield Talos Wiki 的 Authority Level 頁', 'Endfield Talos Wiki、Authority Level', 'Endfield Talos Wiki, Authority Level'),
                'https://endfield.wiki.gg/wiki/Authority_Level'),
               (L('Endfield Talos Wiki, Operational Manual', 'Endfield Talos Wiki 的 Operational Manual 頁', 'Endfield Talos Wiki、Operational Manual', 'Endfield Talos Wiki, Operational Manual'),
                'https://endfield.wiki.gg/wiki/Operational_Manual'),
               (L('Endfield Talos Wiki, Exploration Level', 'Endfield Talos Wiki 的 Exploration Level 頁', 'Endfield Talos Wiki、Exploration Level', 'Endfield Talos Wiki, Exploration Level'),
                'https://endfield.wiki.gg/wiki/Exploration_Level')]
    out = front(lang, titles, desc, L('Arknights: Endfield, global service, Version 1.7; numbers from game data 1.7', '《明日方舟：終末地》國際版，1.7 版；數值出自遊戲資料 1.7',
                                      f'{GAME[JA]}グローバル版、バージョン1.7。数値はゲームデータ 1.7 による', f'{GAME[KO]} 글로벌 서비스, 1.7 버전. 수치는 게임 데이터 1.7 기준'),
                caveat, '2026-11-25', sources, verified='2026-12-09')

    # Authority Level
    oro_total = sum(n for x in lv for i, n in x['rewards'] if i == 'item_diamond')
    tpl = lambda x: [i for i, _ in x['rewards'] if i.startswith('item_formu_')]  # noqa: E731
    other = lambda x: [(i, n) for i, n in x['rewards'] if i != 'item_diamond' and not i.startswith('item_formu_')]  # noqa: E731
    with_tpl = [x['level'] for x in lv if tpl(x)]
    gear_type = {A['itemType'][i][lang] for x in lv for i in tpl(x)}
    assert len(gear_type) == 1
    gear_type = gear_type.pop()
    assert A['templates'] == sum(len(tpl(x)) for x in lv)
    gear = link(lang, L('Gear sets', '裝備套裝', '装備セット', '장비 세트'), 'systems/gear')
    sl = link(lang, san, 'systems/sanity')
    out += [f'## {al}', '',
            L(f'Raising the Authority Level from 1 to {top} takes {total:,} {opx} in all; Level 50 is reached at {at50:,}, and the last ten levels take the other {late:,} ({pct}%). Each level up gives {oro}, {oro_total:,} in all, and raises the {sl} cap. Of the levels from {with_tpl[0]} to {with_tpl[-1]}, {len(with_tpl)} also give {gear_type}s, which unlock crafting a piece of gear ({gear}), {A["templates"]} in all. Some main missions go on only from a given {al}.',
              f'{al}從 1 級升到 {top} 級共需 {total:,} 點{opx}；到 50 級需 {at50:,} 點，最後十級另需 {late:,} 點（{pct}%）。每升一級得到{oro}，共 {oro_total:,} 個，並提高{sl}上限。{with_tpl[0]} 到 {with_tpl[-1]} 級之中有 {len(with_tpl)} 級另給{gear_type}，用來解鎖對應裝備的製造（{gear}），共 {A["templates"]} 個。部分主線任務要達到一定的{al}才能繼續。',
              f'{al}を1から{top}まで上げるには{opx}が合計{total:,}必要で、50までに{at50:,}、最後の10段階に残りの{late:,}（{pct}%）がかかる。1段階上がるごとに{oro}が手に入り（合計{oro_total:,}）、{sl}の上限が上がる。{with_tpl[0]}〜{with_tpl[-1]}のうち{len(with_tpl)}段階では、装備の製造を解放する{gear_type}も手に入る（{gear}、合計{A["templates"]}個）。メイン任務の一部は、一定の{al}に達するまで先に進めない。',
              f'{josa(al, OBJ)} 1에서 {top}까지 올리려면 {josa(opx, SUBJ)} 총 {total:,} 필요하며, 50까지 {at50:,}, 마지막 10단계에 나머지 {late:,}({pct}%)가 든다. 1단계 오를 때마다 {josa(oro, OBJ)} 받으며(총 {oro_total:,}), {sl} 상한이 오른다. {with_tpl[0]}~{with_tpl[-1]} 중 {len(with_tpl)}단계에서는 장비 제작을 여는 {gear_type}도 받는다({gear}, 총 {A["templates"]}개). 일부 메인 임무는 일정 {al}에 이르러야 계속할 수 있다.'), '',
            L(f'| {al} | {opx} to reach it | {opx} in all | {san} cap | {oro} | {gear_type} | Other rewards |',
              f'| {al} | 升到此級的{opx} | 累計{opx} | {san}上限 | {oro} | {gear_type} | 其他獎勵 |',
              f'| {al} | この段階までの{opx} | 累計{opx} | {san}上限 | {oro} | {gear_type} | その他の報酬 |',
              f'| {al} | 이 단계까지의 {opx} | 누적 {opx} | {san} 상한 | {oro} | {gear_type} | 기타 보상 |'),
            '| --- | --- | --- | --- | --- | --- | --- |']
    for x in lv:
        o = dict(x['rewards']).get('item_diamond', 0)
        out.append(f"| {x['level']} | {x['exp'] and f'{x["exp"]:,}' or '–'} | {x['total']:,} | {x['sanityCap']} | {o or '–'} | {sep.join(I(i) for i in tpl(x))} | "
                   f"{sep.join(f'{I(i)} ×{n:,}' if n > 1 else I(i) for i, n in other(x))} |")
    fc = [x['level'] for x in lv if any(i == 'item_equip_script_2' for i, _ in x['rewards'])]
    t28 = [x for x in with_tpl if x >= 28]
    fcn = I('item_equip_script_2')
    out += ['', L(f'The English fan wiki gives the {gear_type}s of Levels {t28[0]} to {t28[-1]} each one level later, and {fcn} at Levels {fc[0] + 2} to {fc[-1] + 2} instead of {fc[0]} to {fc[-1]}.',
                  f'英文玩家維基把 {t28[0]} 到 {t28[-1]} 級的{gear_type}各列在下一級，把{fcn}列在 {fc[0] + 2} 到 {fc[-1] + 2} 級，而不是 {fc[0]} 到 {fc[-1]} 級。',
                  f'英語のファンWikiは、{t28[0]}〜{t28[-1]}の{gear_type}をそれぞれ1つ上の段階に、{fcn}を{fc[0]}〜{fc[-1]}ではなく{fc[0] + 2}〜{fc[-1] + 2}に載せている。',
                  f'영어 팬 위키는 {t28[0]}~{t28[-1]}의 {josa(gear_type, OBJ)} 각각 한 단계 위에, {josa(fcn, OBJ)} {fc[0]}~{fc[-1]}이 아닌 {fc[0] + 2}~{fc[-1] + 2}에 적는다.')]

    # Operational EXP and the Operational Manual
    per_sanity = {x['alluvium'][1] // x['alluvium'][0] for x in SANITY['explorationLevels'] if x['alluvium'][0]}
    assert per_sanity == {6}, per_sanity
    per_sanity = per_sanity.pop()
    sev = [x['alluvium'][1] for x in SANITY['explorationLevels'] if x['alluvium'][0]]
    sev_s = [x['alluvium'][0] for x in SANITY['explorationLevels'] if x['alluvium'][0]]
    stages = A['manual']
    exps = sorted({t['exp'] for s in stages for t in s['tasks']})
    region = {'valley': T('Valley IV'), 'wuling': T('Wuling')}
    out += ['', f'## {opx}', '',
            L(f'{opx} comes from missions, exploring the world, {ps}s, placing mining rigs and the {om}. Each {san} spent on rewards gives {per_sanity} {opx}: a claim at a {sea} costs {sev_s[0]} to {sev_s[-1]} {san} and gives {sev[0]} to {sev[-1]}.',
              f'{opx}來自任務、野外探索、{ps}、擺放礦機與{om}。領取獎勵時每消耗 1 點{san}得到 {per_sanity} 點{opx}：{sea}每次領取消耗 {sev_s[0]} 到 {sev_s[-1]} 點{san}，得到 {sev[0]} 到 {sev[-1]} 點。',
              f'{opx}は任務、フィールド探索、{ps}、採掘機の設置、{om}で手に入る。報酬の受け取りで{san}を1使うごとに{opx}が{per_sanity}手に入る。{sea}では1回に{san}を{sev_s[0]}〜{sev_s[-1]}使い、{sev[0]}〜{sev[-1]}手に入る。',
              f'{josa(opx, TOPIC)} 임무, 필드 탐색, {ps}, 채굴기 설치, {om}에서 얻는다. 보상을 받을 때 {josa(san, OBJ)} 1 쓸 때마다 {josa(opx, SUBJ)} {per_sanity} 들어온다. {sea}에서는 1회에 {josa(san, OBJ)} {sev_s[0]}~{sev_s[-1]} 쓰고 {sev[0]}~{sev[-1]}을 얻는다.'), '',
            f'### {om}', '',
            L(f'The {om} has {len(stages)} stages of missions; a stage opens once every mission of the one before it is done. Each mission gives {exps[0]} to {exps[-1]} {opx}, and each finished stage gives the stage reward below.',
              f'{om}的任務分 {len(stages)} 個階段，完成一個階段的所有任務後開放下一階段。每項任務給 {exps[0]} 到 {exps[-1]} 點{opx}，完成一個階段另得下表的階段獎勵。',
              f'{om}の任務は{len(stages)}段階に分かれ、ひとつの段階の任務をすべて終えると次の段階が開く。任務1つで{opx}が{exps[0]}〜{exps[-1]}手に入り、段階を終えるとさらに下の表の段階報酬が手に入る。',
              f'{om}의 임무는 {len(stages)}단계로 나뉘며, 한 단계의 임무를 모두 마치면 다음 단계가 열린다. 임무 1개마다 {josa(opx, SUBJ)} {exps[0]}~{exps[-1]} 들어오고, 단계를 마치면 아래 표의 단계 보상을 받는다.'), '',
            L(f'| Stage | Missions | {opx} per mission | Stage reward |', f'| 階段 | 任務 | 每項任務的{opx} | 階段獎勵 |',
              f'| 段階 | 任務 | 任務1つの{opx} | 段階報酬 |', f'| 단계 | 임무 | 임무당 {opx} | 단계 보상 |'),
            '| --- | --- | --- | --- |']
    for s in stages:
        slots = [t for t in s['tasks'] if t['region'] != 'wuling']
        pairs = sum(1 for t in s['tasks'] if t['region'] == 'wuling')
        n = str(len(slots))
        if pairs:
            n += L(f' ({pairs} with a {region["valley"]} form and a {region["wuling"]} form)', f'（其中 {pairs} 項分{region["valley"]}版與{region["wuling"]}版）',
                   f'（うち{pairs}つは{region["valley"]}版と{region["wuling"]}版がある）', f'(그중 {pairs}개는 {region["valley"]}판과 {region["wuling"]}판이 있음)')
        e = {t['exp'] for t in s['tasks']}
        assert len(e) == 1, s['stage']
        out.append(f"| {s['stage']} | {n} | {e.pop()} | {sep.join(f'{I(i)} ×{c:,}' if c > 1 else I(i) for i, c in s['reward'])} |")
    crate = next(i for i, _ in stages[-1]['reward'] if i.startswith('item_case_'))
    ecc = MATERIALS['materials']['item_expcard_stage2_low']['name'][lang]   # Elementary Cognitive Carrier
    out += ['', L(f'The English fan wiki gives {ecc} ×8 for stage {len(stages)} instead of {I(crate)} ×8.',
                  f'英文玩家維基把第 {len(stages)} 階段的{I(crate)} ×8 列為{ecc} ×8。',
                  f'英語のファンWikiは、第{len(stages)}段階の{I(crate)}×8を{ecc}×8としている。',
                  f'영어 팬 위키는 {len(stages)}단계의 {I(crate)} ×8을 {ecc} ×8로 적는다.')]

    # Exploration Level
    eff = {int(k): v for k, v in X['levelUpEffects'].items()}
    assert all(X['gatherablesUp'] in eff[k] and X['enemiesUp'] in eff[k] for k in eff if k > 1), eff
    lf, wh = X['lowerFrom'], X['lowerWaitHours']
    out += ['', f'## {el}', '',
            L(f'The Exploration Level rises with the main missions; from Level {g_from} each level also needs a trial mission and an {al}. Each level up raises the enemy level in every area, and the number of some rare gatherables and rare minerals in the world and how many grow back each day.',
              f'{el}隨主線任務提升；{g_from} 級起每級還要完成一項試煉任務並達到一定的{al}。每升一級，各地區的敵人等級提高，部分稀有採集物與稀有礦物的存在數量上限和每日更新數量也提高。',
              f'{el}はメイン任務の進行とともに上がり、レベル{g_from}からは各レベルに試練の任務と{al}も必要である。レベルが上がるごとに各地域の敵のレベルが上がり、一部のレアな採集物とレア鉱物の存在数の上限と毎日の再生数も増える。',
              f'{josa(el, TOPIC)} 메인 임무 진행에 따라 오르며, 레벨 {g_from}부터는 레벨마다 시련 임무와 {al}도 필요하다. 레벨이 오를 때마다 각 지역의 적 레벨이 오르고, 일부 희귀 채집물과 희귀 광물의 존재 수 상한과 매일 재생 수도 늘어난다.'), '',
            L(f'From Level {lf} the {el} can be lowered by hand, and raised back to the reached level at any time; after lowering it, it cannot be lowered again for {wh} hours. A lower level also lowers the operator level cap, but operators already above it keep their level.',
              f'{lf} 級起可以手動降低{el}，並隨時恢復到已達到的等級；降低後 {wh} 小時內不能再降低。降低後幹員等級上限也跟著降低，但已超過上限的幹員等級不變。',
              f'レベル{lf}から{el}を手動で下げられ、到達したレベルへはいつでも戻せる。下げたあと{wh}時間は再び下げられない。下げるとオペレーターのレベル上限も下がるが、すでに上限を超えているオペレーターのレベルは変わらない。',
              f'레벨 {lf}부터 {josa(el, OBJ)} 직접 낮출 수 있고, 도달한 레벨로 언제든 되돌릴 수 있다. 낮춘 뒤 {wh}시간 동안은 다시 낮출 수 없다. 낮추면 오퍼레이터 레벨 상한도 내려가지만, 이미 상한을 넘은 오퍼레이터의 레벨은 그대로다.'), '']
    out += el_table(lang)
    write('systems', 'authority-level', lang, out)


TRUST = load('trust.json')


def trust(lang):
    L = chooser(lang)
    R = TRUST
    T = lambda en: R['terms'][en][lang]  # noqa: E731
    G = lambda t: R['tags'][t][lang]  # noqa: E731
    sep = bp.sep_of(lang)
    tv, gift, cn, sr, pop = T('Trust'), T('Gift'), T('Control Nexus'), T('Stock Redistribution'), T('Popular')
    am, ai, inn, dj = T('Ability Matrix'), T('Attribute Increase'), link(lang, T('Innkeeping'), 'systems/innkeeping'), T('Dijiang')
    if lang == EN:
        tv = 'trust'   # the game capitalizes Trust only as a label
    hob, pref = R['groups']['tag_group_hobby'][lang], R['groups']['tag_group_giftperfer'][lang]
    lv, top = R['levels'], R['maxTrust']
    p, o = R['gift']['point'], R['gift']['other']
    o = int(o) if o == int(o) else o
    tiers = R['gift']['tiers']
    day = tiers[-1]['upTo']
    full = lv[1]['trust']          # shown in the game as 100%
    assert [x['trust'] for x in lv] == [0, full, top] and full == 300 and top == 1500
    shown = {0: '0%', full: '100%', top: '200%'}
    n_gift, n_op = len(R['gifts']), len(R['operators'])
    titles = {EN: 'Trust and Gifts', ZH: '信賴值與禮物', CN: '信赖度与礼物',
              JA: f"{R['terms']['Trust'][JA]}と{R['terms']['Gift'][JA]}",
              KO: f"{josa(R['terms']['Trust'][KO], AND)} {R['terms']['Gift'][KO]}"}
    desc = L(f'Operator trust: {len(lv)} levels up to {top:,}, raised by gifts and the {cn}. Each of {n_gift} gifts suits 2 hobbies.',
             f'幹員{tv}共 {len(lv)} 個等級、最高 {top}，靠送禮與進駐{cn}提升；{n_gift} 種{gift}各對應兩種{hob}。',
             f'オペレーターの{tv}は{len(lv)}段階・最大{top}で、{gift}と{cn}への配属で上がる。{gift}{n_gift}種はそれぞれ{hob}2つに対応する。',
             f'오퍼레이터 {josa(tv, TOPIC)} {len(lv)}단계, 최대 {top}이며 {josa(gift, AND)} {cn} 배치로 오른다. {gift} {n_gift}종은 각각 {hob} 2개에 대응한다.')
    caveat = L(f'An operator accepts only gifts that match at least one of their two hobbies; such a gift gives {p} trust when its preference type is also theirs, and only {o} otherwise.',
               f'幹員只接受至少符合其一項{hob}的{gift}；{pref}類型也相同時給 {p} 點{tv}，否則只給 {o} 點。',
               f'オペレーターは{hob}の少なくとも1つに合う{gift}しか受け取らない。{pref}の種類も同じなら{tv}が{p}、そうでなければ{o}しか上がらない。',
               f'오퍼레이터는 {hob} 중 하나 이상에 맞는 {josa(gift, OBJ)} 받는다. {pref} 유형도 같으면 {josa(tv, SUBJ)} {p}, 아니면 {o}만 오른다.')
    tut_src = bp.GAME_TABLES[0].replace('/tree/', '/blob/') + '/WikiTutorialPageTable.json'
    ui_src = bp.GAME_TABLES[0].replace('/tree/', '/blob/') + '/TextTable.json'
    sources = [(L('In-game tutorial on operator trust and gifts, WikiTutorialPageTable (game data 1.7)', '遊戲內幹員信賴值與送禮的教學，WikiTutorialPageTable（遊戲資料 1.7）',
                  f'ゲーム内の{tv}と{gift}のチュートリアル、WikiTutorialPageTable（ゲームデータ 1.7）', f'게임 내 {tv}·{gift} 튜토리얼, WikiTutorialPageTable(게임 데이터 1.7)'), tut_src),
               (L('In-game text of the trust and gift screens, TextTable (game data 1.7)', f'遊戲內{tv}與送禮畫面的文字，TextTable（遊戲資料 1.7）',
                  f'ゲーム内の{tv}・{gift}画面のテキスト、TextTable（ゲームデータ 1.7）', f'게임 내 {tv}·{gift} 화면 텍스트, TextTable(게임 데이터 1.7)'), ui_src),
               (bp.GAME_TABLES[1][lang], bp.GAME_TABLES[0]),
               (L('Endfield Talos Wiki, Trust', 'Endfield Talos Wiki 的 Trust 頁', 'Endfield Talos Wiki、Trust', 'Endfield Talos Wiki, Trust'), 'https://endfield.wiki.gg/wiki/Trust'),
               (L('Endfield Talos Wiki, Operator Gifts', 'Endfield Talos Wiki 的 Operator Gifts 頁', 'Endfield Talos Wiki、Operator Gifts', 'Endfield Talos Wiki, Operator Gifts'),
                'https://endfield.wiki.gg/wiki/Item/Operator_Gifts')]
    out = front(lang, titles, desc, L('Arknights: Endfield, global service, Version 1.7; numbers from game data 1.7', '《明日方舟：終末地》國際版，1.7 版；數值出自遊戲資料 1.7',
                                      f'{GAME[JA]}グローバル版、バージョン1.7。数値はゲームデータ 1.7 による', f'{GAME[KO]} 글로벌 서비스, 1.7 버전. 수치는 게임 데이터 1.7 기준'),
                caveat, '2026-11-25', sources, verified='2026-12-09')

    # Trust levels and what trust unlocks
    prog = link(lang, L('Operator progression', '幹員養成', 'オペレーター育成', '오퍼레이터 육성'), 'systems/operator-progression')
    story = link(lang, L('Operator files', '幹員檔案', 'プロファイル', '오퍼레이터 파일'), 'story')
    out += [L('## Trust levels', f'## {tv}等級', f'## {tv}の段階', f'## {tv} 단계'), '',
            L(f'| Level | Trust | Shown in the game |', f'| 等級 | {tv} | 遊戲顯示 |', f'| 段階 | {tv} | ゲーム内の表示 |', f'| 단계 | {tv} | 게임 내 표시 |'), '| --- | --- | --- |']
    for x in lv:
        out.append(f"| {x['name'][lang]} | {x['trust']:,} | {shown[x['trust']]} |")
    att = R['attribute']
    out += ['', L(f'Besides the {ai} nodes below, some profile entries, voice lines and trust dialogs need {full} or {top:,} {tv} ({story}), and operators with more trust interact differently with the Endministrator aboard {dj}.',
                  f'除了下表的{ai}節點，部分檔案、語音與信賴對話要{tv}達到 {full} 或 {top} 才解鎖（{story}），{tv}較高的幹員在{dj}上與管理員的互動也不同。',
                  f'下の表の{ai}のほか、一部の記録・ボイス・信頼会話は{tv}{full}または{top}で解放され（{story}）、{tv}が高いオペレーターは{dj}で管理人との交流が変わる。',
                  f'아래 표의 {ai} 외에도 일부 기록·음성·신뢰 대화는 {josa(tv, SUBJ)} {full} 또는 {top}에 이르러야 열리며({story}), {josa(tv, SUBJ)} 높은 오퍼레이터는 {dj}에서 관리자와의 교류가 달라진다.'), '',
            f'### {ai}', '',
            L(f'The {am} of every operator but the Endministrator has {len(att)} {ai} nodes, one opening at each Elite stage from 1 to {att[-1]["elite"]}; each also needs the {tv} below ({prog}).',
              f'除管理員外，每名幹員的{am}有 {len(att)} 個{ai}節點，各在精英化 1 到 {att[-1]["elite"]} 開放，啟用時另需下表的{tv}（{prog}）。',
              f'管理人以外の各オペレーターの{am}には{ai}のノードが{len(att)}つあり、昇進1〜{att[-1]["elite"]}でひとつずつ開く。有効化には下の表の{tv}も必要である（{prog}）。',
              f'관리자를 제외한 모든 오퍼레이터의 {am}에는 {ai} 노드가 {len(att)}개 있으며, 정예화 1~{att[-1]["elite"]}에서 하나씩 열린다. 활성화하려면 아래 표의 {tv}도 필요하다({prog}).'), '',
            L(f'| Elite stage | Trust | Shown in the game |', f'| 精英化 | {tv} | 遊戲顯示 |', f'| 昇進 | {tv} | ゲーム内の表示 |', f'| 정예화 | {tv} | 게임 내 표시 |'), '| --- | --- | --- |']
    for a in att:
        assert a['trust'] <= full
        out.append(f"| {a['elite']} | {a['trust']} | {round(a['trust'] * 100 / full)}% |")

    # Raising trust
    dij = link(lang, dj, 'systems/dijiang')
    si = op_link('si', lang)
    stars = R['innkeeping']
    out += ['', L('## Raising trust', f'## 提升{tv}', f'## {tv}の上げ方', f'## {tv} 올리기'), '',
            L(f'Trust rises with gifts, given to operators aboard {dij}, and over time for operators assigned to the {cn}; that trust builds up while the Endministrator is away from {dj} too, and is added on the next return. {si} also gains trust from each round of {inn}, by the stars of the round:',
              f'{tv}靠在{dij}上送{gift}給幹員，以及進駐{cn}的幹員隨時間累積；管理員不在{dj}時也會累積，在下次返回時取得。{si}另外每局{inn}依得到的星數增加{tv}：',
              f'{tv}は{dij}でオペレーターに{gift}を贈るか、{cn}に配属して時間とともに上がる。管理人が{dj}にいない間も蓄積され、次に戻ったときに加算される。{si}は{inn}の1回ごとに、獲得した星の数に応じて{tv}も上がる。',
              f'{josa(tv, TOPIC)} {dij}에서 오퍼레이터에게 {josa(gift, OBJ)} 주거나 {cn}에 배치해 시간이 지나면 오른다. 관리자가 {dj}에 없을 때도 쌓이며 다음에 돌아오면 더해진다. {josa(si, TOPIC)} {inn} 1회마다 얻은 별 수에 따라 {josa(tv, SUBJ)} 더 오른다.'), '',
            L(f'| Stars | Trust |', f'| 星數 | {tv} |', f'| 星の数 | {tv} |', f'| 별 수 | {tv} |'), '| --- | --- |']
    for s, n in enumerate(stars):
        out.append(f'| {s} | {n} |')

    # Gift rules
    import math
    out += ['', L('## Gift rules', '## 送禮規則', f'## {gift}のルール', f'## {gift} 규칙'), '',
            L(f'Gifts are bought from each region\'s {sr}. An operator accepts only gifts that match at least one of their {len(R["operators"][0]["hobbies"])} hobbies. Such a gift gives {o} trust, or {p} when the gift\'s preference type is the operator\'s too. A gift in {pop} status also gives more trust; that status lasts for a limited time, shown by a countdown. {pop} gives {p} like a preferred gift, and a gift that is both gives no more[^1].',
              f'{gift}在各地區的{sr}購買。幹員只接受至少符合其一項{hob}的{gift}，每份給 {o} 點{tv}；{gift}的{pref}類型也與幹員相同時給 {p} 點。處於{pop}狀態的{gift}也給較多{tv}，{pop}狀態有時限，結束前會顯示倒數。{pop}與符合{pref}一樣給 {p} 點，兩者都符合也不會更多[^1]。',
              f'{gift}は各地域の{sr}で買う。オペレーターは{hob}の少なくとも1つに合う{gift}しか受け取らず、1つで{tv}が{o}上がる。{gift}の{pref}の種類もオペレーターと同じなら{p}上がる。{pop}状態の{gift}も{tv}が多く上がり、{pop}の状態には期限があって終了前にカウントダウンが表示される。{pop}は{pref}に合う{gift}と同じく{p}で、両方に当てはまっても増えない[^1]。',
              f'{josa(gift, TOPIC)} 각 지역의 {sr}에서 산다. 오퍼레이터는 {hob} 중 하나 이상에 맞는 {gift}만 받으며, 1개에 {josa(tv, SUBJ)} {o} 오른다. {gift}의 {pref} 유형도 오퍼레이터와 같으면 {p} 오른다. {pop} 상태인 {gift}도 {josa(tv, OBJ)} 더 많이 올리며, {pop} 상태는 기한이 있어 끝나기 전에 카운트다운이 표시된다. {josa(pop, TOPIC)} {pref}에 맞는 {gift}처럼 {p}이고, 둘 다 해당해도 더 늘지 않는다[^1].'), '',
            L(f'The trust an operator can gain from gifts in one day is capped at {day}, and once the trust gained from gifts that day reaches a tier, later gifts give less:',
              f'每名幹員每天靠送禮最多提升 {day} 點{tv}；當天送禮已提升的{tv}每達到一檔，之後的{gift}收益就降低：',
              f'1人のオペレーターが1日に{gift}で上げられる{tv}は{day}までで、その日に{gift}で上がった{tv}が段階に達するたびに、その後の{gift}の効果が下がる。',
              f'오퍼레이터 1명이 하루에 {gift}로 올릴 수 있는 {josa(tv, TOPIC)} 최대 {day}이며, 그날 {gift}로 오른 {josa(tv, SUBJ)} 단계에 이를 때마다 이후 {gift}의 효과가 줄어든다.'), '',
            L(f'| Trust gained from gifts that day | Each later gift gives | A preferred gift gives |',
              f'| 當天送禮已提升的{tv} | 之後每份{gift}的收益 | 符合{pref}的{gift} |',
              f'| その日に{gift}で上がった{tv} | その後の{gift}の効果 | {pref}に合う{gift} |',
              f'| 그날 {gift}로 오른 {tv} | 이후 {gift} 효과 | {pref}에 맞는 {gift} |'), '| --- | --- | --- |']
    start = 0
    for t in tiers:
        r = t['ratio']
        out.append(f"| {L(f'{start} to {t["upTo"] - 1}', f'{start} 到 {t["upTo"] - 1}', f'{start}〜{t["upTo"] - 1}', f'{start}~{t["upTo"] - 1}')} | {round(r * 100)}% | {p * r:g} |")
        start = t['upTo']
    out.append(f"| {day} | {L('none', '不再提升', '上がらない', '오르지 않음')} | – |")
    d1, d2 = math.ceil(full / day), math.ceil(top / day)
    out += ['', L(f'With gifts alone, trust takes at least {d1} days to reach {full} and {d2} days to reach {top:,}.',
                  f'只靠送禮，{tv}升到 {full} 至少要 {d1} 天，升到 {top} 至少要 {d2} 天。',
                  f'{gift}だけで上げると、{tv}{full}まで最低{d1}日、{top}まで最低{d2}日かかる。',
                  f'{gift}만으로는 {tv} {full}까지 최소 {d1}일, {top}까지 최소 {d2}일이 걸린다.')]

    # Gifts, and who gets the most from each
    rank = {s: (-OPS[s]['rarity'], OPS[s]['name'][EN]) for s in OPS}
    prefers = lambda g, op: op['preference'] == g['preference'] and set(op['hobbies']) & set(g['hobbies'])  # noqa: E731
    out += ['', L('## Gifts', f'## {gift}列表', f'## {gift}一覧', f'## {gift} 목록'), '',
            L(f'Each gift suits two hobbies and has one preference type.',
              f'每種{gift}對應兩種{hob}和一種{pref}類型。',
              f'{gift}はそれぞれ{hob}2つと{pref}1種類に対応する。',
              f'{gift}은 각각 {hob} 2개와 {pref} 유형 1개에 대응한다.'), '',
            L(f'| Gift | {hob} | {pref} | {p} trust for |', f'| {gift} | {hob} | {pref} | 得到 {p} 點的幹員 |',
              f'| {gift} | {hob} | {pref} | {p}上がるオペレーター |', f'| {gift} | {hob} | {pref} | {p} 오르는 오퍼레이터 |'), '| --- | --- | --- | --- |']
    for g in R['gifts']:
        who = sorted((op['slug'] for op in R['operators'] if prefers(g, op)), key=lambda s: rank[s])
        out.append(f"| {g['name'][lang]} | {sep.join(G(t) for t in g['hobbies'])} | {G(g['preference'])} | {sep.join(op_link(s, lang) for s in who) or '–'} |")

    out += ['', L('## Hobbies and preference of each operator', f'## 各幹員的{hob}與{pref}', f'## オペレーターごとの{hob}と{pref}', f'## 오퍼레이터별 {josa(hob, AND)} {pref}'), '',
            L(f'| Operator | {hob} | {pref} | Gifts that give {p} |', f'| 幹員 | {hob} | {pref} | 給 {p} 點的{gift} |',
              f'| オペレーター | {hob} | {pref} | {p}上がる{gift} |', f'| 오퍼레이터 | {hob} | {pref} | {p} 오르는 {gift} |'), '| --- | --- | --- | --- |']
    for op in sorted(R['operators'], key=lambda op: rank[op['slug']]):
        gs = [g['name'][lang] for g in R['gifts'] if prefers(g, op)]
        out.append(f"| {op_link(op['slug'], lang)} | {sep.join(G(t) for t in op['hobbies'])} | {G(op['preference'])} | {sep.join(gs) or '–'} |")
    out += ['', L('[^1]: [Endfield Talos Wiki, Trust](https://endfield.wiki.gg/wiki/Trust)', '[^1]: [Endfield Talos Wiki 的 Trust 頁](https://endfield.wiki.gg/wiki/Trust)',
                  '[^1]: [Endfield Talos Wiki、Trust](https://endfield.wiki.gg/wiki/Trust)', '[^1]: [Endfield Talos Wiki, Trust](https://endfield.wiki.gg/wiki/Trust)')]
    write('systems', 'trust', lang, out)


ETCH = load('etchspace.json')


def etchspace(lang):
    L = chooser(lang)
    R = ETCH
    T = lambda en: R['terms'][en][lang]  # noqa: E731
    I = lambda i: R['items'][i][lang]  # noqa: E731
    sep = bp.sep_of(lang)
    es, va, dr, dl, om = T('Etchspace Salvage'), T("Valley's Aberrants"), T('Derangement'), T('Derangement Limit'), T('Operation Metrics')
    fc, rc, kc, ic, ac = T('Focus Commission'), T('Research Commission'), T('Key Commission'), T('Isolation Container'), T('Aurylene Crystal')
    vs, pn, pm, pc, est = T('Valuables Stash'), T('Precipitation Nodule'), T('Precipitation Manifest'), T('Precipitation Crystal'), T('Exploration Support Tech')
    al = T('Authority Level')
    ae = [x[lang] for x in R['terms']['Aberrant Exploration']]
    oro = I('item_diamond')
    n = lambda x: f'{x:,}'  # noqa: E731
    bundle = lambda rows: sep.join(f"{I(r['id'])} {n(r['count'])}" for r in rows)  # noqa: E731
    raid = R['raid']
    dtech = next(t for t in R['techs'] if t['type'] == 2)
    btech = next(t for t in R['techs'] if t['type'] == 1)
    assert raid['sanity'] == 0
    titles = {EN: 'Etchspace Salvage', ZH: R['terms']['Etchspace Salvage'][ZH], CN: R['terms']['Etchspace Salvage'][CN],
              JA: R['terms']['Etchspace Salvage'][JA], KO: R['terms']['Etchspace Salvage'][KO]}
    desc = L(f"Etchspace Salvage is a {T('Sanity')}-free mode: loot the {va} and get out before {dr} maxes out.",
             f'{es}是在{va}收集物品、趕在{dr}到達上限前撤離的玩法，不消耗{T("Sanity")}。',
             f'{es}は{va}で物資を集め、{dr}が上限に達する前に撤退するモードで、{T("Sanity")}を消費しない。',
             f'{josa(es, TOPIC)} {va}에서 물자를 모아 {josa(dr, SUBJ)} 최대치에 이르기 전에 철수하는 모드로, {josa(T("Sanity"), OBJ)} 소모하지 않는다.')
    caveat = L(f'Each {om} milestone reward can be claimed once; what renews every week is the {fc}s.',
               f'{om}每階獎勵只能領一次；每週更新的是{fc}。',
               f'{om}の各段階の報酬は1回だけ受け取れる。毎週更新されるのは{fc}である。',
               f'{om} 단계별 보상은 한 번만 받을 수 있다. 매주 갱신되는 것은 {fc}이다.')
    blob = bp.GAME_TABLES[0].replace('/tree/', '/blob/')
    wgg = 'https://endfield.wiki.gg/wiki/Etchspace_Salvage'
    wggc = 'https://endfield.wiki.gg/wiki/Etchspace_Salvage/Commissions'
    sources = [(L(f'In-game tutorials on {es}, WikiTutorialPageTable (game data 1.7)', f'遊戲內{es}的教學，WikiTutorialPageTable（遊戲資料 1.7）',
                  f'ゲーム内の{es}のチュートリアル、WikiTutorialPageTable（ゲームデータ 1.7）', f'게임 내 {es} 튜토리얼, WikiTutorialPageTable(게임 데이터 1.7)'), blob + '/WikiTutorialPageTable.json'),
               (L(f'In-game rule notes of {es}, InstructionBook (game data 1.7)', f'遊戲內{es}的規則說明，InstructionBook（遊戲資料 1.7）',
                  f'ゲーム内の{es}のルール説明、InstructionBook（ゲームデータ 1.7）', f'게임 내 {es} 규칙 설명, InstructionBook(게임 데이터 1.7)'), blob + '/InstructionBook.json'),
               (L(f'In-game text of the {es} screens, TextTable (game data 1.7)', f'遊戲內{es}畫面的文字，TextTable（遊戲資料 1.7）',
                  f'ゲーム内の{es}画面のテキスト、TextTable（ゲームデータ 1.7）', f'게임 내 {es} 화면 텍스트, TextTable(게임 데이터 1.7)'), blob + '/TextTable.json'),
               (bp.GAME_TABLES[1][lang], bp.GAME_TABLES[0]),
               (L('Endfield Talos Wiki, Etchspace Salvage', 'Endfield Talos Wiki 的 Etchspace Salvage 頁', 'Endfield Talos Wiki、Etchspace Salvage', 'Endfield Talos Wiki, Etchspace Salvage'), wgg),
               (L('Endfield Talos Wiki, Etchspace Salvage/Commissions', 'Endfield Talos Wiki 的 Etchspace Salvage/Commissions 頁', 'Endfield Talos Wiki、Etchspace Salvage/Commissions',
                  'Endfield Talos Wiki, Etchspace Salvage/Commissions'), wggc)]
    out = front(lang, titles, desc, L('Arknights: Endfield, global service, Version 1.7; numbers from game data 1.7', '《明日方舟：終末地》國際版，1.7 版；數值出自遊戲資料 1.7',
                                      f'{GAME[JA]}グローバル版、バージョン1.7。数値はゲームデータ 1.7 による', f'{GAME[KO]} 글로벌 서비스, 1.7 버전. 수치는 게임 데이터 1.7 기준'),
                caveat, '2026-11-25', sources, verified='2026-12-10')

    W = R['wikigg']
    all_ = link(lang, al, 'systems/authority-level')
    d0, dmax, sec = dtech['base'], dtech['max'], raid['exitSeconds']
    out += [L('## Rules', '## 規則', '## ルール', '## 규칙'), '',
            L(f'- {es} opens at {all_} {W['unlockLevel']}, once the mission "{T("The Mission Continues")}" is done[^1].',
              f'- {all_}達到 {W['unlockLevel']} 並完成任務「{T("The Mission Continues")}」後開放[^1]。',
              f'- {all_}{W['unlockLevel']}に達し、任務「{T("The Mission Continues")}」をクリアすると開放される[^1]。',
              f'- {all_} {W['unlockLevel']}를 달성하고 임무 「{T("The Mission Continues")}」{josa(T("The Mission Continues"), OBJ)[len(T("The Mission Continues")):]} 완료하면 개방된다[^1].'),
            L(f'- {dr} rises over time, and also when you open the core of a {pc}, open a storage point or enter combat. It stops rising in a safe zone, and rises faster in later zones.',
              f'- {dr}隨時間上升，打開{pc}的核心、打開儲物點與進入戰鬥時也會增加；待在安全區時停止上升，越後面的區域上升越快。',
              f'- {dr}は時間とともに上がり、{pc}のコアを開く・保管ポイントを開く・戦闘に入るときにも増える。安全区域では上がらず、奥の区域ほど速く上がる。',
              f'- {josa(dr, TOPIC)} 시간이 지나면 오르고, {pc} 코어를 열거나 보관 지점을 열거나 전투에 들어갈 때도 오른다. 안전 구역에서는 오르지 않으며, 뒤쪽 구역일수록 빨리 오른다.'),
            L(f'- When {dr} reaches its limit ({d0} at first, up to {n(dmax)} through {rc}s), the team is forced out after {sec} seconds and the run is tallied at once.',
              f'- {dr}到達上限（起初 {d0}，靠{rc}最高提升到 {n(dmax)}）時，隊伍在 {sec} 秒後被強制撤離並立即結算。',
              f'- {dr}が上限（初期{d0}、{rc}で最大{n(dmax)}）に達すると、{sec}秒後にチームは強制撤退し、すぐに精算される。',
              f'- {josa(dr, SUBJ)} 최대치(처음 {d0}, {rc}로 최대 {n(dmax)})에 이르면 팀은 {sec}초 후 강제 철수하고 즉시 정산된다.'),
            L(f'- {pn}s and {pm}s go into the {ic}, which holds {btech["base"]} at first and up to {btech["max"]}. On extraction, nodules turn into {ac}s and manifests go to the {vs}.',
              f'- {pn}與{pm}放進{ic}，容量起初 {btech["base"]}、最多 {btech["max"]}。撤離結算時，結核轉化為{ac}，具象物存入{vs}。',
              f'- {pn}と{pm}は{ic}に入り、容量は初期{btech["base"]}、最大{btech["max"]}。撤退の精算で晶核は{ac}に変わり、物品は{vs}に入る。',
              f'- {josa(pn, AND)} {josa(pm, TOPIC)} {ic}에 들어가며, 용량은 처음 {btech["base"]}, 최대 {btech["max"]}이다. 철수 정산 때 결핵은 {josa(ac, TO)} 바뀌고 구상물은 {vs}에 들어간다.'),
            L(f'- Each {ac} converted gives 1 {om}; {fc}s give {om} too. {ac}s are spent on commissions and on refreshing {fc}s.',
              f'- 每轉化 1 個{ac}得 1 點{om}，{fc}也給{om}。{ac}用來提交委託與更新{fc}。',
              f'- {ac}が1つ変換されるごとに{om}が1増え、{fc}でも{om}が得られる。{ac}は依頼の提出と{fc}の更新に使う。',
              f'- {ac} 1개가 변환될 때마다 {om} 1을 얻으며, {fc}로도 {josa(om, OBJ)} 얻는다. {josa(ac, TOPIC)} 의뢰 제출과 {fc} 갱신에 쓴다.')]

    # Zones
    out += ['', L('## Zones', '## 區域', '## 区域', '## 구역'), '',
            L(f'The {va} has {len(R["zones"])} zones. Each {pn} turns into the {ac}s shown, at 100% conversion efficiency.',
              f'{va}共 {len(R["zones"])} 個區域。下表的{ac}數是轉化效率 100% 時每個{pn}轉化的數量。',
              f'{va}は{len(R["zones"])}区域ある。下の表の{ac}の数は、変換効率100%のときに{pn}1つから得られる量である。',
              f'{josa(va, TOPIC)} {len(R["zones"])}개 구역이다. 아래 표의 {ac} 수는 변환 효율 100%일 때 {pn} 1개에서 얻는 양이다.'), '',
            L(f'| Zone | {dr} rate[^2] | {pn}s ({ac}s) | {pm}s | Enemy drops | Boss drops |',
              f'| 區域 | {dr}增速[^2] | {pn}（{ac}） | {pm} | 敵人掉落 | 首領掉落 |',
              f'| 区域 | {dr}の上昇倍率[^2] | {pn}（{ac}） | {pm} | 敵のドロップ | ボスのドロップ |',
              f'| 구역 | {dr} 상승 배율[^2] | {pn}({ac}) | {pm} | 적 드롭 | 보스 드롭 |'), '| --- | --- | --- | --- | --- | --- |']
    rate = {int(k): v for k, v in W['rate'].items()}
    for z in R['zones']:
        nod = sep.join(f"{I(x['id'])} {x['crystals']}" for x in z['nodules'])
        out.append(f"| {z['name'][lang]} | ×{rate[z['zone']]} | {nod} | {sep.join(I(i) for i in z['manifests'])} | "
                   f"{sep.join(I(i) for i in z['enemy'])} | {sep.join(I(i) for i in z['boss'])} |")

    # Key Commissions
    opens = [z['name'][lang] for z in R['zones'][1:]] + ['–']
    opens[2] += L(f', {fc}s', f'、{fc}', f'、{fc}', f', {fc}')
    need = {int(k) - 1: v for k, v in W['keyLevel'].items()}
    out += ['', L(f'## {kc}s', f'## {kc}', f'## {kc}', f'## {kc}'), '',
            L(f'The {kc}s are done in order[^1].', f'{kc}依序進行[^1]。', f'{kc}は順に進める[^1]。', f'{josa(kc, TOPIC)} 순서대로 진행한다[^1].'), '',
            L(f'| Commission | {al} needed[^1] | Opens[^1] | Rewards |', f'| 委託 | 需要{al}[^1] | 開放[^1] | 獎勵 |',
              f'| 依頼 | 必要な{al}[^1] | 開放[^1] | 報酬 |', f'| 의뢰 | 필요 {al}[^1] | 개방[^1] | 보상 |'), '| --- | --- | --- | --- |']
    for k, c in enumerate(R['key']):
        out.append(f"| {ae[k]} | {need.get(k, '–')} | {opens[k]} | {bundle(c['rewards'])} |")
    wk = [(ae[int(k) - 1], i, v) for k, d in W['differ']['key'].items() for i, v in d.items()]
    assert len({i for _, i, _ in wk}) == 1
    item_ = I(wk[0][1])
    out += ['', L(f"The English fan wiki gives {item_} {' and '.join(f'{n(v)} for {c}' for c, _, v in wk)}[^1].",
                  f"英文玩家維基把{'、'.join(c for c, _, _ in wk)}的{item_}列為 {' 與 '.join(n(v) for _, _, v in wk)}[^1]。",
                  f"英語のファンWikiは、{'・'.join(c for c, _, _ in wk)}の{item_}を{'・'.join(n(v) for _, _, v in wk)}としている[^1]。",
                  f"영어 팬 위키는 {', '.join(c for c, _, _ in wk)}의 {item_} 수를 각각 {', '.join(n(v) for _, _, v in wk)}개로 적는다[^1].")]

    # Research Commissions and Exploration Support Tech
    pct = {3, 4}
    total_ac = sum(s['count'] for t in R['techs'] for r in t['levels'] for s in r['submit'] if s['id'] == raid['currency']) + \
        sum(s['count'] for r in R['combat'] for s in r['submit'] if s['id'] == raid['currency'])
    total_oro = sum(r['oroberyl'] for t in R['techs'] for r in t['levels']) + sum(r['oroberyl'] for r in R['combat'])
    n_rc = sum(len(t['levels']) for t in R['techs']) + len(R['combat'])
    out += ['', L(f'## {rc}s and {est}', f'## {rc}與{est}', f'## {rc}と{est}', f'## {josa(rc, AND)} {est}'), '',
            L(f'Each of the {n_rc} {rc}s grants one level of {est}, for items brought out of the {va}. All of them together take {n(total_ac)} {ac}s and give {n(total_oro)} {oro}.',
              f'{n_rc} 個{rc}各提升一級{est}，需提交從{va}帶出的物品。全部合計需要 {n(total_ac)} 個{ac}，給 {n(total_oro)} {oro}。',
              f'{n_rc}件の{rc}はそれぞれ{est}を1段階上げ、{va}から持ち帰った物を提出する。すべて合わせて{ac}{n(total_ac)}個が必要で、{oro}{n(total_oro)}が得られる。',
              f'{n_rc}개의 {josa(rc, TOPIC)} 각각 {josa(est, OBJ)} 1단계 올리며, {va}에서 가져온 물품을 제출한다. 모두 합쳐 {ac} {n(total_ac)}개가 필요하고 {oro} {n(total_oro)}를 준다.')]
    for t in R['techs']:
        u = '%' if t['type'] in pct else ''
        out += ['', f"### {t['name'][lang]}", '',
                L(f"| Commission | {t['stat'][lang]} | Submit | {oro} |", f"| 委託 | {t['stat'][lang]} | 提交 | {oro} |",
                  f"| 依頼 | {t['stat'][lang]} | 提出物 | {oro} |", f"| 의뢰 | {t['stat'][lang]} | 제출 | {oro} |"), '| --- | --- | --- | --- |']
        v = t['base']
        for r in t['levels']:
            nv = v + r['value']
            out.append(f"| {r['name'][lang]} | {n(v)}{u} → {n(nv)}{u} | {bundle(r['submit']) or '–'} | {r['oroberyl'] or '–'} |")
            v = nv
    eff = {
        'buff_dung_healhp_weekly': lambda p: L(f"Defeating a common / elite enemy heals the operator with the lowest HP by {p['heal_mob']:.0%} / {p['heal_elite']:.0%} of Max HP",
                                               f"擊敗普通／精英敵人時，生命值最低的幹員回復最大生命值的 {p['heal_mob']:.0%}／{p['heal_elite']:.0%}",
                                               f"通常／精鋭クラスの敵を倒すと、HPが最も低いオペレーターが最大HPの{p['heal_mob']:.0%}／{p['heal_elite']:.0%}回復",
                                               f"일반/정예를 처치하면 생명력이 가장 낮은 오퍼레이터가 최대 생명력의 {p['heal_mob']:.0%}/{p['heal_elite']:.0%} 회복"),
        'buff_dung_atb_add_kill': lambda p: L(f"Each enemy defeated restores {p['atb']:.0f} SP", f"每擊敗一個敵人回復 {p['atb']:.0f} 技力",
                                              f"敵を倒すたびにSPを{p['atb']:.0f}回復", f"적을 처치할 때마다 스킬 게이지 {p['atb']:.0f} 회복"),
        'buff_dung_maxhp_01': lambda p: L(f"Operators' Max HP +{p['ratio']:.0%}", f"幹員最大生命值 +{p['ratio']:.0%}", f"オペレーターの最大HP +{p['ratio']:.0%}", f"오퍼레이터 최대 생명력 +{p['ratio']:.0%}"),
        'buff_dung_normalskill_damage_weekly': lambda p: L(f"The first battle skill cast after entering each battle deals +{p['ratio']:.0%} DMG",
                                                           f"每次進入戰鬥後施放的第一個戰技傷害 +{p['ratio']:.0%}",
                                                           f"戦闘に入るたび、最初に発動する戦技のダメージ +{p['ratio']:.0%}",
                                                           f"전투에 들어갈 때마다 처음 사용하는 배틀 스킬 피해 +{p['ratio']:.0%}"),
        'buff_dung_ultsp_add_weekly': lambda p: L(f"Each enemy defeated gives every operator {p['sp']:.0%} Ultimate Energy", f"每擊敗一個敵人，全隊幹員獲得 {p['sp']:.0%} 終結技能量",
                                                  f"敵を倒すたびにチーム全員の必殺チャージを{p['sp']:.0%}回復", f"적을 처치할 때마다 전체 오퍼레이터가 궁극기 에너지 {p['sp']:.0%} 획득"),
        'buff_dung_atb_recoverspeed_weekly': lambda p: L(f"SP Recovery Rate +{p['ratio']:.0%}", f"技力回復速度 +{p['ratio']:.0%}", f"戦技ポイントの回復速度 +{p['ratio']:.0%}", f"스킬 게이지 회복 속도 +{p['ratio']:.0%}"),
    }
    out += ['', L('### Combat techs', '### 戰鬥技術', '### 戦闘技術', '### 전투 기술'), '',
            L(f'These apply only in the {va}.', f'以下效果只在{va}中生效。', f'以下の効果は{va}の中でのみ有効である。', f'아래 효과는 {va} 안에서만 적용된다.'), '',
            L(f'| Tech | Effect | Submit | {oro} |', f'| 技術 | 效果 | 提交 | {oro} |', f'| 技術 | 効果 | 提出物 | {oro} |', f'| 기술 | 효과 | 제출 | {oro} |'),
            '| --- | --- | --- | --- |']
    for r in R['combat']:
        out.append(f"| {r['tech'][lang]} | {eff[r['buff']](r['params'])} | {bundle(r['submit'])} | {r['oroberyl']} |")
    named = {r['id']: r for t in R['techs'] for r in t['levels']} | {r['id']: r for r in R['combat']}
    for mid, d in W['differ']['research'].items():
        r = named[mid]
        nm = r['tech'][lang] if 'tech' in r else r['name'][lang]
        for i, v in d.items():
            out += ['', L(f"The English fan wiki gives {I(i)} {v} for {nm}[^1].", f"英文玩家維基把{nm}要提交的{I(i)}列為 {v} 個[^1]。",
                          f"英語のファンWikiは、{nm}の提出物の{I(i)}を{v}個としている[^1]。", f"영어 팬 위키는 {nm}에 제출할 {I(i)} 수를 {v}개로 적는다[^1].")]

    # Focus Commissions
    metrics = {r['metrics'] for r in R['focus']}
    assert len(metrics) == 1
    fm = metrics.pop()
    cost = R['refresh']
    assert cost[0] == 0 and cost[-3:] == [cost[-1]] * 3
    out += ['', L(f'## {fc}s', f'## {fc}', f'## {fc}', f'## {fc}'), '',
            L(f'{fc}s are handed out at random and renew every week; each gives {n(fm)} {om}. Up to {raid["hold"]} can be held at once[^2]. Refreshing them costs {ac}s, the first time each week free[^2]:',
              f'{fc}隨機派發、每週更新，每個給 {n(fm)} {om}，同時最多持有 {raid["hold"]} 個[^2]。更新{fc}要付{ac}，每週第 1 次免費[^2]：',
              f'{fc}はランダムに配られて毎週更新され、1件で{om}が{n(fm)}得られる。同時に持てるのは{raid["hold"]}件まで[^2]。{fc}の更新には{ac}が要り、毎週1回目は無料[^2]：',
              f'{josa(fc, TOPIC)} 무작위로 주어지고 매주 갱신되며, 1건에 {om} {n(fm)}을 준다. 동시에 {raid["hold"]}건까지 가질 수 있다[^2]. {fc} 갱신에는 {ac}이 들며, 매주 첫 번째는 무료다[^2].'), '',
            L(f'| Refresh | {ac}s |', f'| 第幾次更新 | {ac} |', f'| 更新回数 | {ac} |', f'| 갱신 횟수 | {ac} |'), '| --- | --- |']
    k = 0
    while k < len(cost):
        j = k
        while j + 1 < len(cost) and cost[j + 1] == cost[k]:
            j += 1
        span = str(k + 1) if j == k else L(f'{k + 1} to {j + 1}', f'{k + 1} 到 {j + 1}', f'{k + 1}〜{j + 1}', f'{k + 1}~{j + 1}')
        out.append(f"| {span} | {n(cost[k]) if cost[k] else L('free', '免費', '無料', '무료')} |")
        k = j + 1
    out += ['', L(f'| {fc} | Submit |', f'| {fc} | 提交 |', f'| {fc} | 提出物 |', f'| {fc} | 제출 |'), '| --- | --- |']
    for r in R['focus']:
        out.append(f"| {r['name'][lang]} | {bundle(r['submit'])} |")

    # Operation Metrics milestones
    tot = {}
    for m in R['milestones']:
        for r in m['rewards']:
            tot[r['id']] = tot.get(r['id'], 0) + r['count']
    big = [i for i in ('item_diamond', 'item_ticketgacha_standard_single') if i in tot]
    out += ['', L(f'## {om} milestones', f'## {om}獎勵', f'## {om}報酬', f'## {om} 보상'), '',
            L(f'The {len(R["milestones"])} milestones run up to {n(raid["maxMetrics"])} {om}. Together they give {sep.join(f"{I(i)} {n(tot[i])}" for i in big)}.',
              f'{len(R["milestones"])} 階獎勵直到 {n(raid["maxMetrics"])} {om}，合計{sep.join(f"{I(i)} {n(tot[i])}" for i in big)}。',
              f'{len(R["milestones"])}段階の報酬は{om}{n(raid["maxMetrics"])}まであり、合計で{sep.join(f"{I(i)} {n(tot[i])}" for i in big)}。',
              f'{len(R["milestones"])}단계 보상은 {om} {n(raid["maxMetrics"])}까지이며, 합계 {sep.join(f"{I(i)} {n(tot[i])}" for i in big)}이다.'), '',
            L(f'| {om} | Rewards |', f'| {om} | 獎勵 |', f'| {om} | 報酬 |', f'| {om} | 보상 |'), '| --- | --- |']
    for m in R['milestones']:
        out.append(f"| {n(m['metrics'])} | {bundle(m['rewards'])} |")
    out += ['', L(f'[^1]: [Endfield Talos Wiki, Etchspace Salvage/Commissions]({wggc})', f'[^1]: [Endfield Talos Wiki 的 Etchspace Salvage/Commissions 頁]({wggc})',
                  f'[^1]: [Endfield Talos Wiki、Etchspace Salvage/Commissions]({wggc})', f'[^1]: [Endfield Talos Wiki, Etchspace Salvage/Commissions]({wggc})'),
            L(f'[^2]: [Endfield Talos Wiki, Etchspace Salvage]({wgg})', f'[^2]: [Endfield Talos Wiki 的 Etchspace Salvage 頁]({wgg})',
              f'[^2]: [Endfield Talos Wiki、Etchspace Salvage]({wgg})', f'[^2]: [Endfield Talos Wiki, Etchspace Salvage]({wgg})')]
    write('systems', 'etchspace-salvage', lang, out)


INN = load('inn.json')
NGA_FARMER = 'https://bbs.nga.cn/read.php?tid=47734242'


def innkeeping(lang):
    L = chooser(lang)
    R = INN
    T = lambda en: R['terms'][en][lang]  # noqa: E731
    I = lambda i: R['items'][i][lang]  # noqa: E731
    C = lambda c: R['categories'][c]['name'][lang]  # noqa: E731
    G = lambda t: R['tags'][t]['name'][lang]  # noqa: E731
    sep = bp.sep_of(lang)
    n = lambda x: f'{x:,}'  # noqa: E731
    bundle = lambda rows: sep.join(f"{I(r['id'])} {n(r['count'])}" for r in rows)  # noqa: E731
    ik, inn_, sp, wl, ir = T('Innkeeping'), T('Yuanyuan Manor Inn'), T("Si's Painting"), T('Wuling'), T('Inn Rating')
    sm, gm, ra, af, ts = I(R['inn']['currency']), T('Gourmand'), T('Ranch'), T('Auto-Farmer'), T('Agricultural Test Site')
    rf, gt, th, exp = T('Refine Crop'), T('Green Touch'), T('Theme'), T('Innkeeping EXP')
    stars, pat, fb, jr, ch = T('Inn Stars'), T('Patrons'), T('Full Blaze'), T('Job Rusher'), T('Choice')
    sat, hap, plot, kit = T('Satiety'), T('Happiness'), T('Plot'), T('Kitchen')
    si = op_link('si', lang)
    lv = R['levels']
    W = R['wikigg']
    inn = R['inn']
    titles = {EN: 'Innkeeping', ZH: T('Innkeeping') if lang == ZH else R['terms']['Innkeeping'][ZH],
              CN: R['terms']['Innkeeping'][CN], JA: R['terms']['Innkeeping'][JA], KO: R['terms']['Innkeeping'][KO]}
    desc = L(f"Innkeeping is a restaurant mode at {inn_} in {sp}, Wuling, stocked by a Ranch and farms.",
             f'{ik}是武陵{sp}中{inn_}的餐館經營玩法，食材來自{ra}與農田。',
             f'{ik}は武陵の{sp}にある{inn_}で店を切り盛りするモードで、食材は{ra}と畑で育てる。',
             f'{josa(ik, TOPIC)} 무릉 {sp}의 {inn_}에서 식당을 운영하는 모드이며, 식재료는 {josa(ra, AND)} 밭에서 얻는다.')
    s3, s4 = lv[2]['stars'], lv[3]['stars']
    caveat = L(f'{ir} 3 and 4 need, besides {exp}, a total of {s3} and {s4} {stars}, which come from the stars of {th}s.',
               f'{ir} 3 與 4 除了{exp}，還分別要{stars}累計 {s3} 與 {s4}；評星來自{th}。',
               f'{ir}3と4には{exp}のほか、{stars}がそれぞれ{s3}と{s4}必要で、★は{th}で得る。',
               f'{ir} 3과 4에는 {exp} 외에 {josa(stars, SUBJ)} 각각 {s3}, {s4} 필요하며, 성급은 {th}에서 얻는다.')
    blob = bp.GAME_TABLES[0].replace('/tree/', '/blob/')
    wg = {k: f'https://endfield.wiki.gg/wiki/{k}' for k in ('Innkeeping/Theme', 'Innkeeping/Recipe', 'Ranching', 'Innkeeping')}
    wl_ = lambda k: L(f'Endfield Talos Wiki, {k}', f'Endfield Talos Wiki 的 {k} 頁', f'Endfield Talos Wiki、{k}', f'Endfield Talos Wiki, {k}')  # noqa: E731
    nga_t = L(f'NGA forum thread on what the {af} loses at harvest (2026-10-17)', f'NGA 論壇討論串：{af}收穫時的損耗（2026-10-17）',
              f'NGA掲示板のスレッド：{af}の収穫時の損失（2026-10-17）', f'NGA 포럼 스레드: {af} 수확 시 손실(2026-10-17)')
    sources = [(L(f'In-game tutorials on {ik}, the Ranch and planting, WikiTutorialPageTable (game data 1.7)', f'遊戲內{ik}、{ra}與種植的教學，WikiTutorialPageTable（遊戲資料 1.7）',
                  f'ゲーム内の{ik}・{ra}・栽培のチュートリアル、WikiTutorialPageTable（ゲームデータ 1.7）', f'게임 내 {ik}·{ra}·재배 튜토리얼, WikiTutorialPageTable(게임 데이터 1.7)'), blob + '/WikiTutorialPageTable.json'),
               (L(f'In-game rule notes of {ik} and the Ranch, InstructionBook (game data 1.7)', f'遊戲內{ik}與{ra}的規則說明，InstructionBook（遊戲資料 1.7）',
                  f'ゲーム内の{ik}・{ra}のルール説明、InstructionBook（ゲームデータ 1.7）', f'게임 내 {ik}·{ra} 규칙 설명, InstructionBook(게임 데이터 1.7)'), blob + '/InstructionBook.json'),
               (L(f'{af} storage per slot, FactorySoilConst (game data 1.7)', f'{af}每格的存放上限，FactorySoilConst（遊戲資料 1.7）',
                  f'{af}の1枠あたりの保管上限、FactorySoilConst（ゲームデータ 1.7）', f'{af} 칸당 보관 상한, FactorySoilConst(게임 데이터 1.7)'), blob + '/FactorySoilConst.json'),
               (L(f'{af} features, SoilMgrFeatureTable (game data 1.7)', f'{af}的功能說明，SoilMgrFeatureTable（遊戲資料 1.7）',
                  f'{af}の機能説明、SoilMgrFeatureTable（ゲームデータ 1.7）', f'{af} 기능 설명, SoilMgrFeatureTable(게임 데이터 1.7)'), blob + '/SoilMgrFeatureTable.json'),
               (bp.GAME_TABLES[1][lang], bp.GAME_TABLES[0])] + [(wl_(k), wg[k]) for k in ('Innkeeping', 'Innkeeping/Theme', 'Innkeeping/Recipe', 'Ranching')] + [(nga_t, NGA_FARMER)]
    out = front(lang, titles, desc, L('Arknights: Endfield, global service, Version 1.7; numbers from game data 1.7', '《明日方舟：終末地》國際版，1.7 版；數值出自遊戲資料 1.7',
                                      f'{GAME[JA]}グローバル版、バージョン1.7。数値はゲームデータ 1.7 による', f'{GAME[KO]} 글로벌 서비스, 1.7 버전. 수치는 게임 데이터 1.7 기준'),
                caveat, '2026-11-25', sources, verified='2026-12-10')

    # Rules
    m1, m2 = T('A Painting Open for Business'), T('Paint with Fresh Ink')
    regen_h = 3600 // inn['regenSeconds'] * inn['regenAmount']
    out += [L('## Rules', '## 規則', '## ルール', '## 규칙'), '',
            L(f'- {ik} opens with the side mission "{m1}", which follows the main mission Chapter II Process VIII "{m2}". Serving patrons earns {sm}, spent on renovations, the {ra}, the {af} of {sp} and the shop of {jr}.',
              f'- 完成主線任務第二章進度 VIII「{m2}」後可接支線任務「{m1}」，完成後開放{ik}。接待客人賺取{sm}，用於客棧擴建、{ra}、{sp}的{af}與{jr}的商店。',
              f'- メイン任務第二章進行度Ⅷ「{m2}」の後に受けられるサブ任務「{m1}」で{ik}が開放される。客をもてなすと{sm}が得られ、宿屋拡張・{ra}・{sp}の{af}・{jr}の店で使う。',
              f'- 메인 임무 제2장 진행도 VIII 「{m2}」 이후 받을 수 있는 서브 임무 「{m1}」{josa(m1, OBJ)[len(m1):]} 완료하면 {josa(ik, SUBJ)} 열린다. 손님을 응대하면 {josa(sm, OBJ)} 얻으며, 객잔 확장·{ra}·{sp}의 {af}·{jr} 상점에 쓴다.'),
            L(f'- A session lasts {inn["playSeconds"] // 60} minutes and uses {inn["session"]} {pat}; {pat} come back at {regen_h} an hour up to the limit, and each new {ir} refills some at once, past the limit.',
              f'- 正式經營一局 {inn["playSeconds"] // 60} 分鐘，消耗 {inn["session"]} {pat}；{pat}每小時恢復 {regen_h}，直到上限，每次提升{ir}會一次補充一批（可超出上限）。',
              f'- 1回の営業は{inn["playSeconds"] // 60}分で、{pat}を{inn["session"]}消費する。{pat}は1時間に{regen_h}ずつ上限まで回復し、{ir}が上がるたびに一度に補充される（上限を超えられる）。',
              f'- 정식 운영 1회는 {inn["playSeconds"] // 60}분이며 {josa(pat, OBJ)} {inn["session"]} 소모한다. {josa(pat, TOPIC)} 1시간에 {regen_h}씩 최대치까지 회복되고, {josa(ir, SUBJ)} 오를 때마다 한 번에 보충된다(최대치 초과 가능).'),
            L(f'- Each dish cooked may come out {ch}, which earns a larger tip; dishes and drinks of a {th}\'s hot types and tags earn {inn["hotTip"]}% more tips.',
              f'- 每道菜品有機率做成{ch}，賞錢較多；符合{th}流行類型或特性的菜品與飲品，賞錢加成 {inn["hotTip"]}%。',
              f'- 料理は一定の確率で{ch}になり、チップが多くなる。{th}の流行の種類・特性に合う料理と飲み物はチップが{inn["hotTip"]}%増える。',
              f'- 요리는 일정 확률로 {josa(ch, SUBJ)} 되어 팁이 늘어난다. {th}의 유행 유형·특성에 맞는 요리와 음료는 팁이 {inn["hotTip"]}% 늘어난다.'),
            L(f'- From {ir} 2, {gm}s come: they describe what they want instead of ordering from the menu. From {ir} {inn["blazeLevel"]}, serving orders in full fills the stove; a full stove starts {fb}, which lasts 1 minute and doubles tips. A streak of 5, 10 and 20 adds 3, 5 and 10 points per serve.',
              f'- {ir} 2 起會出現{gm}，他們不直接點菜，而是描述想吃什麼。{ir} {inn["blazeLevel"]} 起，完整上齊客人點的餐品會累積灶中火，灶火滿後可開啟{fb}，持續 1 分鐘，賞錢翻倍；連續上餐數達到 5、10、20 時，每次上餐另加 3、5、10 點。',
              f'- {ir}2から{gm}が来店する。{gm}はメニューから直接注文せず、食べたいものを説明する。{ir}{inn["blazeLevel"]}からは、注文をすべて提供すると「賑わい」がたまり、最大になると{fb}を開始でき、1分間チップが2倍になる。連続配膳数が5・10・20に達すると、配膳ごとに3・5・10が追加される。',
              f'- {ir} 2부터 {josa(gm, SUBJ)} 온다. {josa(gm, TOPIC)} 메뉴에서 바로 주문하지 않고 먹고 싶은 것을 설명한다. {ir} {inn["blazeLevel"]}부터는 주문을 모두 제공하면 화력이 쌓이고, 최대가 되면 {josa(fb, OBJ)} 발동할 수 있으며 1분간 팁이 두 배가 된다. 연속 서빙이 5, 10, 20회에 이르면 서빙마다 3, 5, 10이 추가된다.'),
            L(f'- {ir} rises with the game\'s "Rate Now" once {exp} (from milestones) and, from {ir} 3, {stars} (from {th}s) reach the table below.',
              f'- {exp}（來自里程碑）達到下表，{ir} 3 起另需{stars}（來自{th}）也達到時，即可「開始評級」提升{ir}。',
              f'- {exp}（マイルストーンで得る）と、{ir}3からは{stars}（{th}で得る）が下の表に達すると、「評価開始」で{ir}が上がる。',
              f'- {exp}(마일스톤에서 얻음)와 {ir} 3부터는 {stars}({th}에서 얻음){josa(stars, SUBJ)[len(stars):]} 아래 표에 이르면 「등급 평가 시작」으로 {josa(ir, SUBJ)} 오른다.')]

    # Inn Rating
    role = lambda x: x['role'][lang] if x['role'] else '–'  # noqa: E731
    out += ['', f'## {ir}', '',
            L(f'| {ir} | {exp} | {stars} | Tables | Patron limit | Dishes on the menu | Drinks on the menu | Tip bonus | {ch} chance | {si}\'s assist role |',
              f'| {ir} | {exp} | {stars} | 餐桌 | {pat}上限 | 菜單菜品 | 菜單飲品 | 客棧賞錢加成 | {ch}機率 | {si}的協助職責 |',
              f'| {ir} | {exp} | {stars} | 卓数 | {pat}上限 | メニューの料理 | メニューの飲み物 | チップボーナス・宿屋 | {ch}の確率 | {si}の業務支援 |',
              f'| {ir} | {exp} | {stars} | 식탁 | {pat} 최대치 | 메뉴 요리 | 메뉴 음료 | 객잔 팁 보너스 | {ch} 확률 | {si}의 지원 역할 |'),
            '| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |']
    rng = lambda r: str(r[0]) if r[0] == r[1] else f'{r[0]}–{r[1]}'  # noqa: E731
    for x in lv:
        refill = L(f' (+{x["refill"]} at once)', f'（立即補充 {x["refill"]}）', f'（即時に{x["refill"]}補充）', f'(즉시 {x["refill"]} 보충)') if x['refill'] else ''
        out.append(f"| {x['level']} | {n(x['exp'])} | {x['stars']} | {x['tables']} | {n(x['patrons'])}{refill} | {rng(x['dishes'])} | {rng(x['drinks'])} | {x['tip']}% | {x['choice']}% | {role(x)} |")
    out += ['', L(f'| {ir} | Opens |', f'| {ir} | 開放 |', f'| {ir} | 開放 |', f'| {ir} | 개방 |'), '| --- | --- |']
    seen = set()
    for x in lv:
        new = [c for c in x['categories'] if c not in seen]
        seen.update(x['categories'])
        cells = [L(f'Dish types: {sep.join(C(c) for c in new)}', f'菜品類型：{sep.join(C(c) for c in new)}', f'料理の種類：{sep.join(C(c) for c in new)}', f'요리 유형: {sep.join(C(c) for c in new)}')] if new else []
        if x['opens']:
            cells.append(inline(x['opens'][lang]))
        cells += [inline(u[lang]) for u in x['unlocks']]
        out.append(f"| {x['level']} | {L('; ', '；', '；', '; ').join(cells)} |")

    # Renovations
    eff = R['effects']
    out += ['', L('## Inn renovations', '## 客棧擴建', '## 宿屋拡張', '## 객잔 확장'), '',
            L(f'Renovations are bought with {sm} once the {ir} is reached; a second step needs the first.',
              f'{ir}達到下表等級後，可用{sm}購買擴建；第二階需先完成第一階。',
              f'拡張は{ir}に達したあと{sm}で購入する。2段階目には1段階目が必要である。',
              f'확장은 {ir}에 이른 뒤 {josa(sm, TO)} 구입한다. 2단계는 1단계가 먼저 필요하다.'), '',
            L(f'| Renovation | {ir} | {sm} | Change |', f'| 擴建 | {ir} | {sm} | 變化 |', f'| 拡張 | {ir} | {sm} | 変化 |', f'| 확장 | {ir} | {sm} | 변화 |'), '| --- | --- | --- | --- |']
    for r in sorted(R['renovations'], key=lambda r: (r['level'], r['cost'])):
        ch_ = sep.join(f"{eff[f][lang]} {a} → {b}" for f, (a, b) in r['change'].items())
        out.append(f"| {r['name'][lang]} | {r['level']} | {n(r['cost'])} | {ch_} |")

    # Themes
    themes = [t for t in R['themes'] if t['type'] == 1]
    other = [t for t in R['themes'] if t['type'] != 1]
    assert len(themes) == W['themes'] and len(themes) * 5 == W['stars']
    hot = lambda t: sep.join(C(h) if h in R['categories'] else G(h) for h in t['hot']) or '–'  # noqa: E731
    out += ['', f'## {th}', '',
            L(f'Each {th} has menu rules, hot types and tags, and an effect. Its score earns up to 5 stars; the {len(themes)} {th}s below give at most {W["stars"]} {stars}[^1]. {other[0]["name"][lang]} has no star rewards.',
              f'每個{th}有菜單條件、流行類型與特性，以及特殊效果。依得分最多得 5 顆評星，下表 {len(themes)} 個{th}合計最多 {W["stars"]} 顆[^1]。{other[0]["name"][lang]}沒有評星獎勵。',
              f'{th}ごとにメニューの条件、流行の種類・特性、効果がある。スコアで最大★5を得て、下の{len(themes)}の{th}で{stars}は最大{W["stars"]}[^1]。{other[0]["name"][lang]}には★の報酬がない。',
              f'{th}마다 메뉴 조건, 유행 유형·특성, 효과가 있다. 점수로 최대 5성을 얻으며, 아래 {len(themes)}개 {th}에서 {josa(stars, TOPIC)} 최대 {W["stars"]}이다[^1]. {other[0]["name"][lang]}에는 성급 보상이 없다.'), '',
            L(f'| {th} | {ir} | Menu needs | Hot | Effect |', f'| {th} | {ir} | 菜單條件 | 流行 | 效果 |', f'| {th} | {ir} | メニューの条件 | 流行 | 効果 |', f'| {th} | {ir} | 메뉴 조건 | 유행 | 효과 |'),
            '| --- | --- | --- | --- | --- |']
    for t in sorted(R['themes'], key=lambda t: (t['type'], t['level'])):
        out.append(f"| {t['name'][lang]} | {t['level']} | {inline(t['menu'][lang])} | {hot(t)} | {inline(t['effect'][lang]) if t['effect'] else '–'} |")
    recipe_name = {d['id']: I(d['id']) for d in R['dishes']}
    out += ['', L(f'Each star of a {th} needs the score shown. A {th} gives a recipe at 2 stars and another at 4, and other rewards that add up over the five stars:',
                  f'每顆評星需要達到表中分數。{th}在 2 星與 4 星各給一份食譜，其他獎勵為五顆星合計：',
                  f'★ごとに表のスコアが必要。{th}は★2と★4でレシピを1つずつ与え、その他の報酬は★5つ分の合計である。',
                  f'성급마다 표의 점수가 필요하다. {josa(th, TOPIC)} 2성과 4성에서 요리법을 하나씩 주며, 기타 보상은 5성까지의 합계다.'), '',
            L(f'| {th} | Scores | Recipes | Other rewards | Bonus goal |', f'| {th} | 分數 | 食譜 | 其他獎勵 | 主題目標 |', f'| {th} | スコア | レシピ | その他の報酬 | テーマ目標 |', f'| {th} | 점수 | 요리법 | 기타 보상 | 테마 목표 |'),
            '| --- | --- | --- | --- | --- |']
    dish_of = {d.get('theme'): [] for d in R['dishes']}
    for d in R['dishes']:
        if 'theme' in d:
            dish_of[d['theme']].append(d)
    for t in sorted(themes, key=lambda t: t['level']):
        tot = {}
        for s in t['stars']:
            for r in s:
                if not r['id'].startswith('item_inn_recipe_'):
                    tot[r['id']] = tot.get(r['id'], 0) + r['count']
        rec = sep.join(f"{recipe_name[d['id']]} ★{d['star']}" for d in sorted(dish_of.get(t['id'], []), key=lambda d: d['star']))
        oth = sep.join(f'{I(i)} {n(c)}' for i, c in sorted(tot.items(), key=lambda kv: (kv[0] != R['inn']['currency'], kv[0])))
        out.append(f"| {t['name'][lang]} | {' / '.join(n(s) for s in t['scores'])} | {rec} | {oth} | {inline(t['bonus'][lang]) if t['bonus'] else '–'} |")

    # Recipes
    out += ['', L('## Recipes', '## 食譜', '## レシピ', '## 요리법'), '',
            L(f'{len(R["dishes"])} dishes are cooked in the {kit}s; the price is what a patron pays, the time is the cooking time.',
              f'{len(R["dishes"])} 道菜品在{kit}製作；售價是客人支付的金額，時間是製作時間。',
              f'{len(R["dishes"])}品の料理を{kit}で作る。価格は客が払う額、時間は調理時間である。',
              f'{len(R["dishes"])}가지 요리를 {kit}에서 만든다. 가격은 손님이 내는 금액, 시간은 조리 시간이다.'), '',
            L('| Dish | Type | Tags | Ingredients | Price | Seconds | Unlock |', '| 菜品 | 類型 | 特性 | 食材 | 售價 | 秒 | 取得 |',
              '| 料理 | 種類 | 特性 | 食材 | 価格 | 秒 | 入手 |', '| 요리 | 유형 | 특성 | 식재료 | 가격 | 초 | 획득 |'), '| --- | --- | --- | --- | --- | --- | --- |']
    theme_name = {t['id']: t['name'][lang] for t in R['themes']}
    mission = T('A Day to Remember')
    for d in sorted(R['dishes'], key=lambda d: (R['categories'][d['category']]['sort'], d['price'], d['id'])):
        if 'level' in d:
            how = f'{ir} {d["level"]}'
        elif 'theme' in d:
            how = f"{theme_name[d['theme']]} ★{d['star']}"
        else:
            how = L(f'Mission "{mission}"[^2]', f'任務「{mission}」[^2]', f'任務「{mission}」[^2]', f'임무 「{mission}」[^2]')
        out.append(f"| {I(d['id'])} | {C(d['category'])} | {sep.join(G(t) for t in d['tags']) or '–'} | {bundle(d['ingredients'])} | {d['price']} | {d['seconds']} | {how} |")
    dp = W['differ']['price']
    di = W['differ']['ingredient']
    (pk, pv), = dp.items()
    (ik_, (ours, theirs)), = di.items()
    out += ['', L(f'The English fan wiki gives a price of {pv} for {I(pk)}, and lists {I(theirs)} in place of {I(ours)} for {I(ik_)}[^2].',
                  f'英文玩家維基把{I(pk)}的售價列為 {pv}，並把{I(ik_)}食材中的{I(ours)}寫成{I(theirs)}[^2]。',
                  f'英語のファンWikiは、{I(pk)}の価格を{pv}とし、{I(ik_)}の食材の{I(ours)}を{I(theirs)}としている[^2]。',
                  f'영어 팬 위키는 {I(pk)}의 가격을 {josa(str(pv), TO)} 적고, {I(ik_)} 식재료의 {josa(I(ours), OBJ)} {I(theirs)}{josa(I(theirs), TO)[len(I(theirs)):]} 적는다[^2].')]
    out += ['', L(f'Drinks are bought, not cooked. {I(next(d["id"] for d in R["drinks"] if d["free"]))} never runs out.',
                  f'飲品不需製作，直接購買。{I(next(d["id"] for d in R["drinks"] if d["free"]))}不會用完。',
                  f'飲み物は調理せず購入する。{I(next(d["id"] for d in R["drinks"] if d["free"]))}はなくならない。',
                  f'음료는 조리하지 않고 구입한다. {josa(I(next(d["id"] for d in R["drinks"] if d["free"])), TOPIC)} 떨어지지 않는다.'), '',
            L(f'| Drink | Tags | Price | {ir} |', f'| 飲品 | 特性 | 售價 | {ir} |', f'| 飲み物 | 特性 | 価格 | {ir} |', f'| 음료 | 특성 | 가격 | {ir} |'), '| --- | --- | --- | --- |']
    for d in R['drinks']:
        out.append(f"| {I(d['id'])} | {sep.join(G(t) for t in d['tags']) or '–'} | {d['price']} | {d['level']} |")

    # Kitchen bonuses
    B = R['bonuses']
    def effect(b):
        if b['kind'] == 'speed':
            return L(f"{C(b['target'])} cooking speed +{b['value']}%", f"{C(b['target'])}製作速度 +{b['value']}%", f"{C(b['target'])}の調理速度 +{b['value']}%", f"{C(b['target'])} 조리 속도 +{b['value']}%")
        if b['kind'] == 'choice':
            return L(f"{ch} chance +{b['value']}%", f"{ch}機率 +{b['value']}%", f"{ch}の確率 +{b['value']}%", f"{ch} 확률 +{b['value']}%")
        return L(f"{G(b['tag'])} dishes: cooking speed and {ch} chance +{b['value']}%", f"「{G(b['tag'])}」特性菜品的製作速度與{ch}機率 +{b['value']}%",
                 f"「{G(b['tag'])}」の料理の調理速度と{ch}の確率 +{b['value']}%", f"[{G(b['tag'])}] 요리의 조리 속도와 {ch} 확률 +{b['value']}%")
    el_level = {b['level'] for b in B.values() if b['kind'] == 'element'}
    assert len(el_level) == 1
    el_level = el_level.pop()
    trust = link(lang, L('hobbies', '愛好', '趣味', '취미'), 'systems/trust')
    out += ['', L(f'## Kitchen bonuses of operators', f'## 幹員的{kit}加成', f'## オペレーターの{kit}ボーナス', f'## 오퍼레이터 {kit} 보너스'), '',
            L(f'An operator assigned to a {kit} speeds it up by their two {trust} and, from {ir} {el_level}, by their element. Bonuses of the same kind add up. {si} assists in the hall and does not cook; the Endministrator has the element bonus only.',
              f'派進{kit}的幹員依兩項{trust}與屬性加成該{kit}，屬性加成自{ir} {el_level} 起生效；同類加成可疊加。{si}在店內協助，不進{kit}；管理員只有屬性加成。',
              f'{kit}に配置したオペレーターは、2つの{trust}と属性によってその{kit}を強化する。属性のボーナスは{ir}{el_level}から有効で、同じ種類のボーナスは重なる。{si}は店内で支援し、{kit}には入らない。管理人は属性のボーナスのみ持つ。',
              f'{kit}에 배치한 오퍼레이터는 {trust} 2개와 속성으로 그 {josa(kit, OBJ)} 강화한다. 속성 보너스는 {ir} {el_level}부터 적용되며, 같은 종류의 보너스는 중첩된다. {josa(si, TOPIC)} 홀에서 지원하며 {kit}에 들어가지 않는다. 관리자는 속성 보너스만 있다.'), '',
            L('| From | Name | Bonus |', '| 來源 | 名稱 | 加成 |', '| 由来 | 名前 | ボーナス |', '| 출처 | 이름 | 보너스 |'), '| --- | --- | --- |']
    kind = lambda b: L('element', '屬性', '属性', '속성') if b['kind'] == 'element' else L('hobby', '愛好', '趣味', '취미')  # noqa: E731
    for b in B.values():
        out.append(f"| {kind(b)} | {b['source'][lang]} | {effect(b)} |")
    rank = {s: (-OPS[s]['rarity'], OPS[s]['name'][EN]) for s in OPS}
    out += ['', L('| Operator | Bonuses |', '| 幹員 | 加成 |', '| オペレーター | ボーナス |', '| 오퍼레이터 | 보너스 |'), '| --- | --- |']
    for o in sorted(R['operators'], key=lambda o: rank[o['slug']]):
        bs = sorted((B[k] for k in o['bonuses']), key=lambda b: b['kind'] == 'element')
        out.append(f"| {op_link(o['slug'], lang)} | {sep.join(f'{b['source'][lang]}: {effect(b)}' for b in bs)} |")

    # Milestones
    total = sum(t['exp'] for t in R['tasks'])
    each = {t['exp'] for t in R['tasks']}
    assert len(each) == 1
    out += ['', L('## Milestones', '## 里程碑', '## マイルストーン', '## 마일스톤'), '',
            L(f'Each of the {len(R["tasks"])} milestone tasks gives {R["tasks"][0]["exp"]} {exp}, {n(total)} in all. {exp} raises the {ir} and fills the milestone phases:',
              f'{len(R["tasks"])} 個里程碑任務各給 {R["tasks"][0]["exp"]} {exp}，共 {n(total)}。{exp}用來提升{ir}，也推進里程碑階段：',
              f'{len(R["tasks"])}件のマイルストーン任務はそれぞれ{exp}を{R["tasks"][0]["exp"]}与え、合計{n(total)}。{exp}は{ir}を上げ、マイルストーンの段階も進める。',
              f'마일스톤 과제 {len(R["tasks"])}개는 각각 {exp} {R["tasks"][0]["exp"]}을 주며, 합계 {n(total)}이다. {josa(exp, TOPIC)} {josa(ir, OBJ)} 올리고 마일스톤 단계도 진행시킨다.'), '',
            L(f'| Phase | {exp} | Rewards |', f'| 階段 | {exp} | 獎勵 |', f'| 段階 | {exp} | 報酬 |', f'| 단계 | {exp} | 보상 |'), '| --- | --- | --- |']
    for k, p in enumerate(R['phases'], 1):
        out.append(f"| {k} | {n(p['exp'])} | {bundle(p['rewards'])} |")
    out += ['', L('| Milestone task |', '| 里程碑任務 |', '| マイルストーン任務 |', '| 마일스톤 과제 |'), '| --- |']
    for t in R['tasks']:
        out.append(f"| {inline(t['text'][lang])} |")

    # Ranch
    pn = R['penNames']
    out += ['', f'## {ra}', '',
            L(f'Beasts in the {ra} yield ingredients while fed. {sat} gives normal products and {hap} quality products, from {ir} 3. Products wait in the {ra} up to a cap. Auto-Feed costs {n(inn["autoFeed"])} {sm} once.',
              f'{ra}的牲畜在餵食後持續產出食材：{sat}期間產出普通產物，{hap}期間產出優質產物（{ir} 3 起）。產物存在{ra}，有上限。自動餵食一次付 {n(inn["autoFeed"])} {sm}永久開啟。',
              f'{ra}の家畜は餌を与えると食材を生み出し続ける。{sat}がある間は通常の産物、{hap}がある間は高品質の産物（{ir}3から）。産物は{ra}に上限までたまる。自動給餌は{sm}{n(inn["autoFeed"])}で永続的に開放する。',
              f'{ra}의 가축은 먹이를 주면 식재료를 계속 생산한다. {sat} 동안 일반 산물, {hap} 동안 고급 산물({ir} 3부터)을 낸다. 산물은 {ra}에 최대치까지 쌓인다. 자동 급여는 {sm} {n(inn["autoFeed"])}로 영구 개방한다.'), '',
            L(f'| Pen | {ir} | {sm} |', f'| 欄位 | {ir} | {sm} |', f'| 畜舎 | {ir} | {sm} |', f'| 우리 | {ir} | {sm} |'), '| --- | --- | --- |']
    count = {}
    for p in R['pens']:
        count[p['group']] = count.get(p['group'], 0) + 1
        out.append(f"| {pn[str(p['group'])][lang]} {count[p['group']]} | {p['level']} | {n(p['cost'])} |")
    rate = lambda k, r, m: L(f'{k}: {r} an hour[^3], cap {m}', f'{k}：每小時 {r}[^3]，上限 {m}', f'{k}：1時間に{r}[^3]、上限{m}', f'{k}: 시간당 {r}[^3], 최대 {m}')  # noqa: E731
    out += ['', L(f'| Beast | Pen | Normal product | Quality product |', f'| 牲畜 | 欄位 | 普通產物 | 優質產物 |', f'| 家畜 | 畜舎 | 通常の産物 | 高品質の産物 |', f'| 가축 | 우리 | 일반 산물 | 고급 산물 |'),
            '| --- | --- | --- | --- |']
    for b in R['beasts']:
        out.append(f"| {b['name'][lang]} | {pn[str(b['group'])][lang]} | {rate(I(b['normal']), b['normalRate'], b['normalMax'])} | {rate(I(b['quality']), b['qualityRate'], b['qualityMax'])} |")
    out += ['', L(f'| Feed | {sat} | {hap} |', f'| 飼料 | {sat} | {hap} |', f'| 飼料 | {sat} | {hap} |', f'| 사료 | {sat} | {hap} |'), '| --- | --- | --- |']
    hr = lambda h: L(f'{h} hours', f'{h} 小時', f'{h}時間', f'{h}시간') if h else '–'  # noqa: E731
    for f in R['feeds']:
        out.append(f"| {I(f['id'])} | {hr(f['satiety'])} | {hr(f['happiness'])} |")

    # Farming
    farms = R['farms']
    out += ['', L('## Farming', '## 種植', '## 栽培', '## 재배'), '',
            L(f'A {plot} goes through germination, watering, growth and harvest; some need several rounds of watering and growth, and each growth phase takes one fertilizer. The {af} germinates and harvests the plots of its farm by itself and stores the crops; it stands at the {ts} of Wuling City and in {sp}.',
              f'{plot}依序經過育苗、澆水、生長、收穫；部分{plot}要澆水與生長數輪，每個生長階段可施肥一次。{af}自動為所在農田育苗與收穫並存放作物，設在武陵城的{ts}與{sp}。',
              f'{plot}は栽培・水やり・成長・収穫の順に進み、水やりと成長を何度か繰り返すものもある。成長段階ごとに1回施肥できる。{af}は農地の栽培と収穫を自動で行って作物を保管し、武陵城の{ts}と{sp}にある。',
              f'{josa(plot, TOPIC)} 육묘, 물 주기, 성장, 수확 순으로 진행되며, 물 주기와 성장을 여러 번 반복하는 것도 있다. 성장 단계마다 비료를 한 번 줄 수 있다. {josa(af, TOPIC)} 농지의 육묘와 수확을 자동으로 하고 작물을 보관하며, 무릉성의 {josa(ts, AND)} {sp}에 있다.')]
    feat = {'autoReclaim': L('auto-germinate', '自動育苗', '自動栽培', '자동 육묘'), 'autoHarvest': L('auto-harvest', '自動收穫', '自動収穫', '자동 수확'),
            'enableMutation': rf, 'enableNeighborIncrease': gt}
    for f in farms:
        place = ts if f['place'] == 'Agricultural Test Site' else sp
        out += ['', f'### {af}: {place}' if lang == EN else f'### {place}的{af}' if lang in (ZH, JA) else f'### {place} {af}', '',
                L(f'| Level | {I(f["currency"])} | {ir} | Storage | Features |', f'| 等級 | {I(f["currency"])} | {ir} | 容量 | 功能 |',
                  f'| レベル | {I(f["currency"])} | {ir} | 容量 | 機能 |', f'| 레벨 | {I(f["currency"])} | {ir} | 용량 | 기능 |'), '| --- | --- | --- | --- | --- |']
        prev = set()
        for x in f['levels']:
            on = [k for k in feat if x[k]]
            new = [feat[k] for k in on if k not in prev]
            prev.update(on)
            out.append(f"| {x['level']} | {n(x['levelUpCost'])} | {x['unlockInnLevel'] or '–'} | {x['depotCapacity']} | {sep.join(new) or '–'} |")
    two = [p for p in R['plots'] if len(p['yield']) > 1]
    assert [p['id'] for p in two] == ['soil_corp_bean_1', 'soil_corp_potato_1'], [p['id'] for p in two]
    b1, b2 = (p['name'][lang] for p in two)
    cap = R['slotLimit']
    out += ['', L(f'Each storage slot of an {af} holds up to {cap} of one crop, and with the storage full it does not auto-harvest. A {plot} is harvested as long as part of its crop fits, and what does not fit is lost[^4]:',
                  f'{af}的倉儲每格最多放同一種作物 {cap} 個，倉儲已滿時不會自動收穫。作物只要放得下一部分就會收穫，放不下的部分直接消失[^4]：',
                  f'{af}の保管庫は1枠に同じ作物を{cap}個まで入れられ、保管庫が満杯のときは自動収穫しない。作物が一部でも入るなら収穫し、入りきらない分は消える[^4]：',
                  f'{af}의 저장고는 한 칸에 같은 작물을 {cap}개까지 넣을 수 있고, 저장고가 가득 차면 자동 수확하지 않는다. 작물이 일부라도 들어가면 수확하며, 들어가지 못한 만큼은 사라진다[^4]:'), '',
            L(f'- A crop with one product: once its slots hold {cap} each and no slot is empty, the excess is lost.',
              f'- 只有一種產物的作物：該作物的格子都滿 {cap} 個、又沒有空格時，多出的部分消失。',
              f'- 産物が1種類の作物：その作物の枠がすべて{cap}個になり、空き枠もないとき、超えた分が消える。',
              f'- 산물이 한 종류인 작물: 그 작물의 칸이 모두 {cap}개가 되고 빈칸도 없으면 넘친 만큼 사라진다.'),
            L(f'- {b1} and {b2} also yield a byproduct: they are harvested if either product fits. With one empty slot left, the main product is stored and the byproduct lost; when the main product no longer fits but the byproduct does, all of the main product is lost.',
              f'- {b1}與{b2}另有副產物：主產物或副產物任一放得下就會收穫。只剩一個空格時存主產物，副產物消失；主產物放不下而副產物放得下時，整批主產物消失。',
              f'- {b1}と{b2}は副産物も出す：主産物か副産物のどちらかが入るなら収穫する。空き枠が1つだけのときは主産物を保管し、副産物は消える。主産物が入らず副産物が入るときは、主産物がすべて消える。',
              f'- {josa(b1, AND)} {josa(b2, TOPIC)} 부산물도 낸다: 주산물이나 부산물 중 하나라도 들어가면 수확한다. 빈칸이 하나뿐이면 주산물을 보관하고 부산물은 사라진다. 주산물은 들어가지 않고 부산물만 들어가면 주산물이 모두 사라진다.'),
            L(f'- Refined {plot}s: the normal crop is stored first, and quality crops that do not fit are lost.',
              f'- 優質化的{plot}：先存普通作物，放不下的優質作物消失。',
              f'- 高品質化した{plot}：通常の作物を先に保管し、入りきらない高品質の作物は消える。',
              f'- 고급화된 {plot}: 일반 작물을 먼저 보관하며, 들어가지 못한 고급 작물은 사라진다.')]
    out += ['', L(f'{rf} and {gt} work in {sp} from {af} level 3. A {plot} of Cabbage, Relishroom or Sourberry kept wholly in a Xiranite environment, made with a Gas Dispersing Unit, becomes refined and yields quality crops as well. Refined {plot}s connected to {plot}s of the same crop build up {gt} and yield extra crops when it is full.',
                  f'{sp}的{af}升到 3 級後可用{rf}與{gt}。青菜、多味菇、青葉莓的{plot}整塊處於散氣機造成的息壤環境中，會逐漸優質化，收穫時另得優質作物；優質化的{plot}與同種作物的{plot}相接時累積{gt}，累積滿後收穫額外作物。',
                  f'{sp}の{af}がレベル3になると{rf}と{gt}が使える。青野菜・多味キノコ・青葉ベリーの{plot}を散気装置が作る息壌環境にまるごと置くと高品質化し、収穫時に高品質の作物も得られる。高品質化した{plot}が同じ作物の{plot}と接していると{gt}がたまり、満タンで収穫が増える。',
                  f'{sp}의 {josa(af, SUBJ)} 레벨 3이 되면 {josa(rf, AND)} {josa(gt, OBJ)} 쓸 수 있다. 청경채·다미버섯·청엽베리 {josa(plot, OBJ)} 산기기가 만든 식양 환경에 통째로 두면 고급화되어 수확 때 고급 작물도 얻는다. 고급화된 {josa(plot, SUBJ)} 같은 작물의 {plot}와 맞닿아 있으면 {josa(gt, SUBJ)} 쌓이고, 가득 차면 수확이 늘어난다.'), '',
            L(f'| {plot} | Growth | Waterings | Harvest | Refined harvest |', f'| {plot} | 生長時間 | 澆水次數 | 收穫 | 優質化後收穫 |',
              f'| {plot} | 成長時間 | 水やり回数 | 収穫 | 高品質化後の収穫 |', f'| {plot} | 성장 시간 | 물 주기 횟수 | 수확 | 고급화 후 수확 |'), '| --- | --- | --- | --- | --- |']
    def dur(s):
        h, m = divmod(s // 60, 60)
        if h and not m:
            return L(f'{h} h', f'{h} 小時', f'{h}時間', f'{h}시간')
        if not h:
            return L(f'{m} min', f'{m} 分鐘', f'{m}分', f'{m}분')
        return L(f'{h} h {m} min', f'{h} 小時 {m} 分鐘', f'{h}時間{m}分', f'{h}시간 {m}분')
    for p in R['plots']:
        out.append(f"| {p['name'][lang]} | {dur(p['growSeconds'])} | {p['waterings']} | {bundle(p['yield'])} | {bundle(p['refined']) if 'refined' in p else '–'} |")
    out += ['', L('| Fertilizer | Growth shortened by | Raises the harvest |', '| 肥料 | 縮短生長 | 增加收穫 |', '| 肥料 | 成長の短縮 | 収穫の増加 |', '| 비료 | 성장 단축 | 수확 증가 |'),
            '| --- | --- | --- |']
    yes = L('yes', '是', 'あり', '있음')
    for f in R['fertilizers']:
        out.append(f"| {I(f['id'])} | {hr(f['faster']) if f.get('faster') else '–'} | {yes if f.get('more') else '–'} |")
    out += ['', L(f"[^1]: [{wl_('Innkeeping/Theme')}]({wg['Innkeeping/Theme']})", f"[^1]: [{wl_('Innkeeping/Theme')}]({wg['Innkeeping/Theme']})",
                  f"[^1]: [{wl_('Innkeeping/Theme')}]({wg['Innkeeping/Theme']})", f"[^1]: [{wl_('Innkeeping/Theme')}]({wg['Innkeeping/Theme']})"),
            f"[^2]: [{wl_('Innkeeping/Recipe')}]({wg['Innkeeping/Recipe']})",
            f"[^3]: [{wl_('Ranching')}]({wg['Ranching']})", f"[^4]: [{nga_t}]({NGA_FARMER})"]
    write('systems', 'innkeeping', lang, out)


GLORY = load('glory.json')
MEDAL_LEVEL = {1: 'Ⅰ', 2: 'Ⅱ', 3: 'Ⅲ'}


def glory(lang):
    L = chooser(lang)
    R = GLORY
    T = lambda en: R['terms'][en][lang]  # noqa: E731
    N = lambda x: x[lang]  # noqa: E731
    sep = bp.sep_of(lang)
    pg, em, rf, tr, vf, pf = T('Path of Glory'), T('Engraved Medal'), T('Reforge'), T('Trim'), T('Verification of Finality'), T('Profile')
    cats = R['categories']
    total = sum(c['count'] for c in cats)
    medals = R['medals']
    event = next(c for c in cats if c['id'] == 'achv_type_event')
    hidden = [c for c in cats if c['hidden']]
    assert len(hidden) == 1
    hid = hidden[0]
    n_rf = sum(len(m['levels']) > 1 for m in medals)
    n_tr = sum('trim' in m for m in medals)
    fin = [m for m in medals if m.get('finality')]
    titles = {EN: 'Path of Glory', ZH: R['terms']['Path of Glory'][ZH], 'zh-CN': R['terms']['Path of Glory']['zh-CN'],
              JA: R['terms']['Path of Glory'][JA], KO: R['terms']['Path of Glory'][KO]}
    desc = L(f'Path of Glory is the achievement system: {total} engraved medals in {len(cats)} categories, each earned by a condition.',
             f'{pg}是成就系統，共 {len(cats)} 類 {total} 枚{em}，各自達成條件後獲得。',
             f'{pg}は実績システムで、{len(cats)}種類・計{total}個の{em}があり、条件を達成すると入手できる。',
             f'{josa(pg, TOPIC)} 업적 시스템으로, {len(cats)}종류 총 {total}개의 {josa(em, SUBJ)} 있으며 조건을 달성하면 얻는다.')
    caveat = L(f'If {em}s of a higher rarity are added later, a medal loses its {vf} for good and the new medal takes it over.',
               f'若日後加入更高稀有度的{em}，原本獎章的{vf}會永久移除，轉移到新獎章上。',
               f'今後より高いレアリティの{em}が追加されると、元の勲章の{vf}は永久に取り消され、新しい勲章に移る。',
               f'이후 더 높은 희귀도의 {josa(em, SUBJ)} 추가되면 기존 훈장의 {josa(vf, TOPIC)} 영구히 사라지고 새 훈장으로 옮겨진다.')
    blob = bp.GAME_TABLES[0].replace('/tree/', '/blob/')
    sources = [(L(f'In-game tutorials on {pg} and the {pf}, WikiTutorialPageTable (game data 1.7)', f'遊戲內{pg}與{pf}的教學，WikiTutorialPageTable（遊戲資料 1.7）',
                  f'ゲーム内の{pg}・{pf}のチュートリアル、WikiTutorialPageTable（ゲームデータ 1.7）', f'게임 내 {pg}·{pf} 튜토리얼, WikiTutorialPageTable(게임 데이터 1.7)'), blob + '/WikiTutorialPageTable.json'),
               (L('Medals and their conditions, AchievementTable (game data 1.7)', '獎章與條件，AchievementTable（遊戲資料 1.7）',
                  '勲章と条件、AchievementTable（ゲームデータ 1.7）', '훈장과 조건, AchievementTable(게임 데이터 1.7)'), blob + '/AchievementTable.json'),
               (bp.GAME_TABLES[1][lang], bp.GAME_TABLES[0])]
    out = front(lang, titles, desc, L('Arknights: Endfield, global service, Version 1.7; medals from game data 1.7', '《明日方舟：終末地》國際版，1.7 版；獎章出自遊戲資料 1.7',
                                      f'{GAME[JA]}グローバル版、バージョン1.7。勲章はゲームデータ 1.7 による', f'{GAME[KO]} 글로벌 서비스, 1.7 버전. 훈장은 게임 데이터 1.7 기준'),
                caveat, '2026-11-25', sources, verified='2026-12-10')
    fin_names = sep.join(N(m['name']) for m in fin)
    out += [L('## Rules', '## 規則', '## ルール', '## 규칙'), '',
            L(f'- The {pf} shows the medals chosen for display to other players.',
              f'- {pf}會向其他玩家展示選定的獎章。',
              f'- {pf}では、選んだ勲章をほかのプレイヤーに見せられる。',
              f'- {josa(pf, TOPIC)} 고른 훈장을 다른 플레이어에게 보여 준다.'),
            L(f'- A medal has a level from Ⅰ to Ⅲ. {n_rf} medals can be {rf}d: meeting the condition of the next level raises the level and changes the look.',
              f'- 獎章有 Ⅰ 到 Ⅲ 級。{n_rf} 枚獎章可以{rf}：達成下一級的條件後，等級提升，外觀也會改變。',
              f'- 勲章のレベルはⅠ〜Ⅲ。{n_rf}個の勲章は{rf}でき、次のレベルの条件を達成するとレベルが上がり、外見も変わる。',
              f'- 훈장 레벨은 Ⅰ~Ⅲ이다. {n_rf}개 훈장은 {josa(rf, OBJ)} 할 수 있으며, 다음 레벨 조건을 달성하면 레벨이 오르고 외형도 바뀐다.'),
            L(f'- {n_tr} medals can be given a {tr} by meeting one more condition.',
              f'- {n_tr} 枚獎章再達成一項條件即可{tr}。',
              f'- {n_tr}個の勲章は、もう1つの条件を達成すると{tr}できる。',
              f'- {n_tr}개 훈장은 조건을 하나 더 달성하면 {josa(tr, OBJ)} 할 수 있다.'),
            L(f'- {len(fin)} rare medals ({fin_names}) can undergo {vf} once {rf}d to Ⅲ.',
              f'- {len(fin)} 枚稀有獎章（{fin_names}）{rf}到 Ⅲ 級後可進行{vf}。',
              f'- レアな勲章{len(fin)}個（{fin_names}）は、Ⅲまで{rf}すると{vf}を受けられる。',
              f'- 희귀 훈장 {len(fin)}개({fin_names})는 Ⅲ까지 {rf}하면 {josa(vf, OBJ)} 받을 수 있다.'),
            L(f'- {N(hid["name"])} medals stay out of view in {pg} until earned.',
              f'- {N(hid["name"])}在獲得前不會顯示在{pg}中。',
              f'- {N(hid["name"])}は入手するまで{pg}に表示されない。',
              f'- {josa(N(hid["name"]), TOPIC)} 얻기 전에는 {pg}에 표시되지 않는다.'),
            L(f'- The {event["count"]} {N(event["name"])} medals come from events.',
              f'- {N(event["name"])}共 {event["count"]} 枚，來自活動。',
              f'- {N(event["name"])}{event["count"]}個はイベントで入手する。',
              f'- {N(event["name"])} {event["count"]}개는 이벤트에서 얻는다.'), '',
            L('## Categories', '## 分類', '## 分類', '## 분류'), '',
            L('| Category | Groups | Medals |', '| 分類 | 子分類 | 獎章數 |', '| 分類 | 小分類 | 勲章数 |', '| 분류 | 하위 분류 | 훈장 수 |'), '| --- | --- | --- |']
    for c in cats:
        groups = sep.join(N(g['name']) for g in c['groups'] if g['name']) or '–'
        out.append(f"| {N(c['name'])} | {groups} | {c['count']} |")
    head = L('| Medal | Level | Condition |', '| 獎章 | 等級 | 條件 |', '| 勲章 | レベル | 条件 |', '| 훈장 | 레벨 | 조건 |')
    trim_head = L(f' {tr} |', f' {tr} |', f' {tr} |', f' {tr} |')

    def table(rows):
        with_trim = any('trim' in m for m in rows)
        lines = [head + (trim_head if with_trim else ''), '| --- | --- | --- |' + (' --- |' if with_trim else '')]
        for m in rows:
            lv = m['levels']
            rng = MEDAL_LEVEL[lv[0]['level']] + (f"–{MEDAL_LEVEL[lv[-1]['level']]}" if len(lv) > 1 else '')
            if len(lv) > 1:
                cond = L('; ', '；', '；', '; ').join(f"{MEDAL_LEVEL[x['level']]}{L(': ', '：', '：', ': ')}{sep.join(inline(c[lang]) for c in x['conditions'])}" for x in lv)
            else:
                cond = sep.join(inline(c[lang]) for c in lv[0]['conditions'])
            row = f"| {N(m['name'])} | {rng} | {cond} |"
            if with_trim:
                row += f" {sep.join(inline(c[lang]) for c in m['trim']) if 'trim' in m else '–'} |"
            lines.append(row)
        return lines

    for c in cats:
        if c['id'] == event['id']:
            continue
        out += ['', f"## {N(c['name'])}"]
        named = [g for g in c['groups'] if g['name']]
        if not named:
            out += [''] + table([m for m in medals if m['category'] == c['id']])
            continue
        for g in c['groups']:
            out += ['', f"### {N(g['name'])}", ''] + table([m for m in medals if m['group'] == g['id']])
    write('systems', 'path-of-glory', lang, out)


CRAFT = load('crafting.json')


def crafting(lang):
    L = chooser(lang)
    R = CRAFT
    T = lambda en: R['terms'][en][lang]  # noqa: E731
    N = lambda x: inline(x[lang])  # noqa: E731  game text: names, effects, labels
    I = lambda k: inline(R['names'][k][lang])  # noqa: E731
    sep = bp.sep_of(lang)
    cr, cm, ue, te = T('Crafting'), T('Crafting Manual'), T('Usage Effect'), T('Tactical Effect')
    tac, con, dev = T('Tacticals'), T('type52'), T('type101')
    tabs = R['tabs']
    tab_names = sep.join(N(t['name']) for t in tabs)
    recipes, usables, devices = R['recipes'], R['usables'], R['devices']
    tacs = [u for u in usables if u['type'] == 'tactical']
    cons = [u for u in usables if u['type'] == 'consumable']
    ups = [u for u in tacs if 'upgrade' in u]
    oro = I('item_diamond')
    titles = {EN: 'Crafting', ZH: R['terms']['Crafting'][ZH], 'zh-CN': R['terms']['Crafting']['zh-CN'],
              JA: R['terms']['Crafting'][JA], KO: R['terms']['Crafting'][KO]}
    desc = L(f'Crafting makes items from the backpack: {len(recipes)} recipes for tacticals, consumables, plots and personal devices.',
             f'{cr}在背包中製作物品，共 {len(recipes)} 個配方，可做{tac}、{con}、田塊與{dev}。',
             f'{cr}はバックパックでアイテムを作る機能で、{len(recipes)}個のレシピがある。',
             f'{josa(cr, TOPIC)} 가방에서 아이템을 만드는 기능으로, 레시피가 {len(recipes)}개 있다.')
    caveat = L(f'Once a tactical\'s uses in a battle run out, only those marked "Uses are restored after depletion" get one use back, after 60 seconds.',
               f'戰術物品在一場戰鬥中的次數用盡後，只有標明「用盡後恢復次數」的會在 60 秒後恢復 1 次。',
               f'戦闘補助アイテムは1回の戦闘で使用回数を使い切ると、「すべて使い切ると回数が回復」と書かれたものだけが60秒後に1回分回復する。',
               f'전술 아이템은 한 전투에서 사용 횟수를 모두 쓰면, "소진 시 횟수 회복"이 표시된 것만 60초 후 1회 회복된다.')
    blob = bp.GAME_TABLES[0].replace('/tree/', '/blob/')
    wiki_title = L('Endfield Talos Wiki, Crafting/Crafting Manual', 'Endfield Talos Wiki 的 Crafting/Crafting Manual 頁',
                   'Endfield Talos Wiki、Crafting/Crafting Manual', 'Endfield Talos Wiki, Crafting/Crafting Manual')
    sources = [(L(f'In-game tutorials on {cr}, the {cm}, tacticals and personal devices, WikiTutorialPageTable (game data 1.7)',
                  f'遊戲內{cr}、{cm}、{tac}與{dev}的教學，WikiTutorialPageTable（遊戲資料 1.7）',
                  f'ゲーム内の{cr}・{cm}・{tac}・{dev}のチュートリアル、WikiTutorialPageTable（ゲームデータ 1.7）',
                  f'게임 내 {cr}·{cm}·{tac}·{dev} 튜토리얼, WikiTutorialPageTable(게임 데이터 1.7)'), blob + '/WikiTutorialPageTable.json'),
               (L('Recipes, FactoryManualCraftTable (game data 1.7)', '配方，FactoryManualCraftTable（遊戲資料 1.7）',
                  'レシピ、FactoryManualCraftTable（ゲームデータ 1.7）', '레시피, FactoryManualCraftTable(게임 데이터 1.7)'), blob + '/FactoryManualCraftTable.json'),
               (L(f'{cm} rewards, FactoryManualCraftFormulaUnlockTable (game data 1.7)', f'{cm}獎勵，FactoryManualCraftFormulaUnlockTable（遊戲資料 1.7）',
                  f'{cm}の報酬、FactoryManualCraftFormulaUnlockTable（ゲームデータ 1.7）', f'{cm} 보상, FactoryManualCraftFormulaUnlockTable(게임 데이터 1.7)'),
                blob + '/FactoryManualCraftFormulaUnlockTable.json'),
               (L('Effects of usable items, UseItemTable (game data 1.7)', '道具的使用效果，UseItemTable（遊戲資料 1.7）',
                  'アイテムの使用効果、UseItemTable（ゲームデータ 1.7）', '아이템 사용 효과, UseItemTable(게임 데이터 1.7)'), blob + '/UseItemTable.json'),
               (L('Tactical triggers and uses per battle, EquipItemTable (game data 1.7)', '戰術物品的觸發條件與次數，EquipItemTable（遊戲資料 1.7）',
                  '戦闘補助アイテムの発動条件と回数、EquipItemTable（ゲームデータ 1.7）', '전술 아이템 발동 조건과 횟수, EquipItemTable(게임 데이터 1.7)'), blob + '/EquipItemTable.json'),
               (L('Personal devices, ItemPortableDeviceTable (game data 1.7)', '隨身裝置，ItemPortableDeviceTable（遊戲資料 1.7）',
                  '携帯アイテム、ItemPortableDeviceTable（ゲームデータ 1.7）', '휴대 장치, ItemPortableDeviceTable(게임 데이터 1.7)'), blob + '/ItemPortableDeviceTable.json'),
               (bp.GAME_TABLES[1][lang], bp.GAME_TABLES[0]),
               (wiki_title, R['wikigg']['page'])]
    out = front(lang, titles, desc, L('Arknights: Endfield, global service, Version 1.7; recipes and effects from game data 1.7',
                                      '《明日方舟：終末地》國際版，1.7 版；配方與效果出自遊戲資料 1.7',
                                      f'{GAME[JA]}グローバル版、バージョン1.7。レシピと効果はゲームデータ 1.7 による',
                                      f'{GAME[KO]} 글로벌 서비스, 1.7 버전. 레시피와 효과는 게임 데이터 1.7 기준'),
                caveat, '2026-11-25', sources, verified='2026-12-10')
    n_items = len(R['manual'])
    out += [L('## Rules', '## 規則', '## ルール', '## 규칙'), '',
            L(f'- {cr} has {len(tabs)} sections: {tab_names}.',
              f'- {cr}分為 {len(tabs)} 類：{tab_names}。',
              f'- {cr}は{len(tabs)}つの区分に分かれる：{tab_names}。',
              f'- {josa(cr, TOPIC)} {len(tabs)}개 구분으로 나뉜다: {tab_names}.'),
            L(f'- The {cm} counts how many of each item have been gathered in total. Reaching a count gives a crafting formula, a product upgrade or {oro}: {R["oroberyl"]:,} {oro} over {n_items} items.',
              f'- {cm}記錄每種物品的累計採集數量，累計到指定數量可領取簡製配方、產物升級或{oro}；{n_items} 種物品共可領 {R["oroberyl"]:,} {oro}。',
              f'- {cm}は各アイテムの累計採集数を記録し、決まった数に達すると製作レシピ、製作物の強化、{oro}を受け取れる。{n_items}種類で{oro}は計{R["oroberyl"]:,}個。',
              f'- {josa(cm, TOPIC)} 아이템별 누적 채집 수를 기록하며, 정해진 수에 이르면 제작 레시피, 제작물 업그레이드, {josa(oro, OBJ)} 받는다. {n_items}종에서 {oro} 총 {R["oroberyl"]:,}개.'),
            L(f'- Acquiring a plant unlocks the recipe for its plot.',
              f'- 獲得植物即解鎖其田塊的配方。',
              f'- 植物を入手すると、その植物の畑のレシピが解放される。',
              f'- 식물을 얻으면 그 식물의 논배미 레시피가 해금된다.'),
            L(f'- Each operator can be equipped with 1 tactical on the Gear screen. In battle it is used automatically when its {te} is met, up to its uses per battle.',
              f'- 每名幹員可在裝備介面裝備 1 種{tac}；戰鬥中符合{te}的條件時自動使用，次數以單場上限為限。',
              f'- オペレーターは装備画面で{tac}を1種類装備できる。戦闘中、{te}の条件を満たすと自動で使われ、1回の戦闘の上限回数まで使える。',
              f'- 오퍼레이터는 장비 화면에서 {josa(tac, OBJ)} 1종 장착할 수 있다. 전투 중 {te} 조건을 충족하면 자동으로 사용되며, 전투당 상한 횟수까지 쓸 수 있다.'),
            L(f'- A product upgrade gives +1 use per battle to every copy of that tactical, made before or after. {len(ups)} tacticals have one.',
              f'- 產物升級讓該{tac}現有與日後製作的每一個都多 1 次單場使用次數；{len(ups)} 種{tac}有產物升級。',
              f'- 製作物の強化を受けると、その{tac}は既存のものも今後作るものも1回の戦闘で使える回数が1回増える。強化がある{tac}は{len(ups)}種類。',
              f'- 제작물 업그레이드를 받으면 그 {tac}의 기존 및 이후 제작분 모두 전투당 사용 횟수가 1회 늘어난다. 업그레이드가 있는 {josa(tac, SUBJ)} {len(ups)}종이다.'),
            L(f'- A {dev} works only in a {dev} slot of the backpack.',
              f'- {dev}放在背包的{dev}格才會生效。',
              f'- {dev}はバックパックの{dev}枠に置いたときだけ効果がある。',
              f'- {josa(dev, TOPIC)} 가방의 {dev} 칸에 넣어야만 효과가 있다.'), '']

    def gather(item, count):
        x = I(item)
        return L(f'Gather {count} {x} in total', f'累計採集{x} {count} 個', f'{x}を累計{count}個採集', f'{x} 누적 {count}개 채집')

    def source(s):
        if s['kind'] == 'crafting':
            return cr
        if s['kind'] == 'aic':
            return L('AIC: ', '集成工業：', '集成工業：', '통합 공업: ') + N(s['name'])
        return N(s['name'])

    colon = L(': ', '：', '：', ': ')
    up_label = L('Product upgrade', '產物升級', '製作物の強化', '제작물 업그레이드')
    from_label = L('Obtained from', '取得', '入手', '획득')
    # Lists, not tables: a table of long Chinese and Japanese cells makes a readability-style
    # extractor keep the table alone and drop the answer (as on the gear page).
    out += [f'## {tac}', '']
    for u in tacs:
        out += [f"- **{N(u['name'])}**",
                f"  - {ue}{colon}{N(u['effect'])}",
                f"  - {te}{colon}{N(u['equip'])}"]
        if 'upgrade' in u:
            out.append(f"  - {up_label}{colon}{gather(u['upgrade']['item'], u['upgrade']['count'])}")
        out.append(f"  - {from_label}{colon}{sep.join(source(s) for s in u['sources'])}")
    out += ['', f'## {con}', '']
    for u in cons:
        out += [f"- **{N(u['name'])}**",
                f"  - {ue}{colon}{N(u['effect'])}",
                f"  - {from_label}{colon}{sep.join(source(s) for s in u['sources'])}"]
    out += ['', f'## {dev}', '',
            L(f'| {dev} | Type | Effect |', f'| {dev} | 類型 | 效果 |', f'| {dev} | 種類 | 効果 |', f'| {dev} | 종류 | 효과 |'),
            '| --- | --- | --- |']
    for d in devices:
        out.append(f"| {N(d['name'])} | {N(d['type'])} | {N(d['effect'])} |")
    out += ['', L(f'## {cr} recipes', f'## {cr}配方', f'## {cr}のレシピ', f'## {cr} 레시피')]

    def unlock(u):
        if u['kind'] == 'manual':
            return gather(u['item'], u['count'])
        if u['kind'] == 'item':
            x = I(u['item'])
            return L(f'Obtain {x}', f'獲得{x}', f'{x}を入手', f'{josa(x, OBJ)} 얻기')
        if u['hint']:
            return N(u['hint'])
        return I(u['formula'])

    def made(r):
        x = I(r['item'])
        return x + (f" ×{r['count']}" if r['count'] > 1 else '')

    for t in tabs:
        rows = [r for r in recipes if r['tab'] == t['id']]
        plots = t['id'] == 20
        out += ['', f"### {N(t['name'])}", '',
                L('| Product | Materials |' + ('' if plots else ' Unlocked by |'), '| 產物 | 材料 |' + ('' if plots else ' 解鎖 |'),
                  '| 製作物 | 素材 |' + ('' if plots else ' 解放条件 |'), '| 제작물 | 재료 |' + ('' if plots else ' 해금 조건 |')),
                '| --- | --- |' + ('' if plots else ' --- |')]
        for r in rows:
            mats = sep.join(f"{I(i['item'])} ×{i['count']}" for i in r['ingredients'])
            out.append(f"| {made(r)} | {mats} |" + ('' if plots else f" {unlock(r['unlock'])} |"))
        if t['id'] == 19:
            # Every disagreement is about a reward of this section or the upgrade of one of its products.
            dif = R['wikigg']['differ']
            parts = sep.join(L(f"{I(d['reward'])} at {d['wiki']} {I(d['item'])}", f"{I(d['reward'])}為{I(d['item'])} {d['wiki']} 個",
                               f"{I(d['reward'])}を{I(d['item'])}{d['wiki']}個", f"{josa(I(d['reward']), OBJ)} {I(d['item'])} {d['wiki']}개") for d in dif)
            out += ['', L(f'The English fan wiki gives other gathered counts for {len(dif)} rewards: {parts}[^1].',
                          f'英文玩家維基列出的累計採集數量有 {len(dif)} 項不同：{parts}[^1]。',
                          f'英語のファンWikiでは、{len(dif)}つの報酬の累計採集数が異なり、{parts}としている[^1]。',
                          f'영어 팬 위키는 보상 {len(dif)}개의 누적 채집 수를 다르게 적어, {parts}로 둔다[^1].')]
    out += ['', f'[^1]: [{wiki_title}]({R["wikigg"]["page"]})']
    write('systems', 'crafting', lang, out)


TRIALS = load('trials.json')
WULING = {EN: 'Wuling', ZH: '武陵', JA: '武陵', KO: '무릉'}
WIKIGG_FACILITY = 'https://endfield.wiki.gg/wiki/Facility_%28Regional_Development%29'
# Its costs for Trial Arena levels 1 and 2 (read 2026-12-10); its Trial of Swordmancy page and the tables give 10,000 and 150,000.
WIKIGG_FACILITY_COSTS = (30000, 60000)
WIKIGG_ARCHERY = "https://endfield.wiki.gg/wiki/Typhoeus%27s_Archery_Range"


def trial_terms(lang):
    R = TRIALS
    return (lambda en: R['terms'][en][lang]), (lambda x: inline(x[lang])), (lambda k: inline(R['names'][k][lang]))


def table_source(lang, what, name):
    L = chooser(lang)
    blob = bp.GAME_TABLES[0].replace('/tree/', '/blob/')
    return (L(f'{what[0]}, {name} (game data 1.7)', f'{what[1]}，{name}（遊戲資料 1.7）',
              f'{what[2]}、{name}（ゲームデータ 1.7）', f'{what[3]}, {name}(게임 데이터 1.7)'), f'{blob}/{name}.json')


def swordmancy(lang):
    L = chooser(lang)
    T, N, I = trial_terms(lang)
    S = TRIALS['swordmancy']
    sep = bp.sep_of(lang)
    ts, arena, dbl, ab = T('Trial of Swordmancy'), T('Trial Arena'), T('Rewards Doubling'), T('Abandon')
    free, ovf, bill, rdm = T('Free Trial Mode'), T('Data Overflow'), T('Wuling Stock Bill'), T('Regional Development Metric')
    plate = L('Dataplate', '資料銘牌', 'データカード', '데이터 플레이트')
    bpt = L('Battle Points', '戰力點', '戦力ポイント', '전투력 포인트')
    rew = L('rewarded trial', '獎勵演算', '報酬演算', '보상 연산')
    levels, plates = S['levels'], S['plates']
    lv_all = {p['level'] for p in plates}
    assert len(lv_all) == 1
    elv = lv_all.pop()
    titles = {x: TRIALS['terms']['Trial of Swordmancy'][x] for x in (EN, ZH, CN, JA, KO)}
    desc = L(f'{ts} is a {WULING[EN]} combat mode that pays {bill}s by the {bpt} drawn.',
             f'{ts}是武陵的戰鬥玩法：抽取{plate}、擊敗其上敵人，依{bpt}之和獲得{bill}。',
             f'{ts}は武陵の戦闘モードで、{plate}を引いて敵を倒し、{bpt}の合計に応じて{bill}を得る。',
             f'{josa(ts, TOPIC)} 무릉의 전투 모드로, {josa(plate, OBJ)} 뽑아 적을 쓰러뜨리고 {bpt} 합계에 따라 {josa(bill, OBJ)} 얻는다.')
    caveat = L(f'Over 10 {bpt} triggers {ovf}: the {bpt} total resets to 0 and the enemies drawn gain {S["overflow_levels"]} levels.',
               f'{bpt}之和超過 10 點會觸發{ovf}：{bpt}之和歸 0，抽出的敵人等級提高 {S["overflow_levels"]} 級。',
               f'{bpt}の合計が10を超えると{ovf}が起き、{bpt}の合計は0に戻り、引いた敵のレベルが{S["overflow_levels"]}上がる。',
               f'{bpt} 합계가 10을 넘으면 {josa(ovf, SUBJ)} 발생해 {bpt} 합계가 0으로 돌아가고, 뽑은 적의 레벨이 {S["overflow_levels"]} 오른다.')
    facility = L('Endfield Talos Wiki, Facility (Regional Development)', 'Endfield Talos Wiki 的 Facility (Regional Development) 頁',
                 'Endfield Talos Wiki、Facility (Regional Development)', 'Endfield Talos Wiki, Facility (Regional Development)')
    sources = [(L(f'In-game tutorials and rule texts of {ts}, WikiTutorialPageTable (game data 1.7)',
                  f'遊戲內{ts}的教學與規則文字，WikiTutorialPageTable（遊戲資料 1.7）',
                  f'ゲーム内の{ts}のチュートリアルとルール文、WikiTutorialPageTable（ゲームデータ 1.7）',
                  f'게임 내 {ts} 튜토리얼과 규칙 텍스트, WikiTutorialPageTable(게임 데이터 1.7)'),
                bp.GAME_TABLES[0].replace('/tree/', '/blob/') + '/WikiTutorialPageTable.json'),
               table_source(lang, ('Draws, trials per day, decks', '抽取張數、每日次數與牌庫', '引ける枚数・1日の回数・山札', '뽑기 수, 일일 횟수, 덱'),
                            'SimulationTrainingConst'),
               table_source(lang, (f'{arena} levels', f'{arena}等級', f'{arena}のレベル', f'{arena} 레벨'), 'SimulationTrainingLevelTable'),
               table_source(lang, (f'{plate}s', plate, plate, plate), 'SimulationTrainingCardTable'),
               table_source(lang, ('Decks', '牌庫', '山札', '덱'), 'SimulationTrainingCardPoolTable'),
               (bp.GAME_TABLES[1][lang], bp.GAME_TABLES[0]),
               (facility, WIKIGG_FACILITY)]
    out = front(lang, titles, desc, L('Arknights: Endfield, global service, Version 1.7; game data 1.7',
                                      '《明日方舟：終末地》國際版，1.7 版；遊戲資料 1.7',
                                      f'{GAME[JA]}グローバル版、バージョン1.7。ゲームデータ 1.7 による',
                                      f'{GAME[KO]} 글로벌 서비스, 1.7 버전. 게임 데이터 1.7 기준'),
                caveat, '2026-11-25', sources, verified='2026-12-10')
    mission, vault, act = T('Trial of Swordmancy'), T('Deep Vaulted Steel'), T('Activate Trial Arena')
    out += [L('## Rules', '## 規則', '## ルール', '## 규칙'), '',
            L(f'- {ts} opens when the side mission [{mission}] reaches [{act}]. Complete the side mission [{vault}] to unlock [{mission}].',
              f'- 在支線任務「{mission}」中完成「{act}」後開放；完成支線任務「{vault}」後才會出現「{mission}」。',
              f'- サブ任務「{mission}」で「{act}」を完了すると開放される。「{mission}」はサブ任務「{vault}」の完了で解放される。',
              f'- 서브 임무 [{mission}]에서 [{act}]를 완료하면 열린다. [{mission}]는 서브 임무 [{vault}]를 완료하면 해금된다.'),
            L(f'- A trial draws up to {S["draws"]} {plate}s, then all their enemies attack at once. A {plate} carries 1 to 5 {bpt}; defeating every enemy pays {bill}s by the {bpt} total.',
              f'- 每局最多抽 {S["draws"]} 張{plate}，再與所有銘牌上的敵人同時作戰；每張{plate}有 1 至 5 {bpt}，擊敗全部敵人後依{bpt}之和獲得{bill}。',
              f'- 1回の演算で{plate}を最大{S["draws"]}枚引き、その敵すべてと同時に戦う。{plate}の{bpt}は1～5で、敵をすべて倒すと{bpt}の合計に応じて{bill}を得る。',
              f'- 한 번의 연산에서 {josa(plate, OBJ)} 최대 {S["draws"]}장 뽑고, 그 적 전부와 동시에 싸운다. {plate}의 {josa(bpt, TOPIC)} 1~5이며, 적을 모두 쓰러뜨리면 {bpt} 합계에 따라 {josa(bill, OBJ)} 얻는다.'),
            L(f'- Every enemy on a {plate} is level {elv}.',
              f'- {plate}上的敵人都是 {elv} 級。',
              f'- {plate}の敵はすべてレベル{elv}。',
              f'- {plate}의 적은 모두 {elv}레벨이다.'),
            L(f'- {S["rewarded"]} {rew}s a day. After them, {free} has no limit and no trial rewards; after a number of free trials in a day, enemy drops fall sharply until the next day.',
              f'- 每日 {S["rewarded"]} 次{rew}；用完後進入{free}，次數不限、沒有演算獎勵。當日在{free}演算超過一定次數後，敵人掉落大幅減少，次日重置。',
              f'- {rew}は1日{S["rewarded"]}回。使い切ると{free}になり、回数制限はなく演算報酬もない。1日に一定回数を超えると敵のドロップが大幅に減り、翌日にリセットされる。',
              f'- {josa(rew, TOPIC)} 하루 {S["rewarded"]}회. 다 쓰면 {josa(free, SUBJ)} 되어 횟수 제한이 없고 연산 보상도 없다. 하루에 일정 횟수를 넘으면 적 드롭이 크게 줄고, 다음 날 초기화된다.'),
            L(f'- {dbl} opens at {arena} level 2. It is set after the first draw and before the third; a won trial then pays double.',
              f'- {dbl}在{arena}等級 2 起可用，於抽出第 1 張後、抽第 3 張前開啟；挑戰成功即獲得雙倍獎勵。',
              f'- {dbl}は{arena}のレベル2から使え、1枚目を引いた後から3枚目を引く前まで有効にできる。挑戦に成功すると報酬が2倍になる。',
              f'- {josa(dbl, TOPIC)} {arena} 2레벨부터 쓸 수 있으며, 첫 장을 뽑은 뒤부터 세 번째를 뽑기 전까지 켤 수 있다. 도전에 성공하면 보상이 2배가 된다.'),
            L(f'- {ab}: {S["abandons"]} times a day; each {ab} after that costs one {rew}.',
              f'- {ab}抽取結果每日 {S["abandons"]} 次；之後再{ab}會扣除 1 次{rew}。',
              f'- {ab}は1日{S["abandons"]}回まで。それ以降の{ab}は{rew}の回数を1回減らす。',
              f'- {josa(ab, TOPIC)} 하루 {S["abandons"]}회. 그 뒤의 {josa(ab, TOPIC)} {rew} 횟수를 1회 차감한다.'),
            L(f'- The deck changes every {S["rotation"]} days among {len(S["deck_sizes"])} decks, which differ in size and enemies.',
              f'- 銘牌庫每 {S["rotation"]} 天輪換一次，共 {len(S["deck_sizes"])} 副，銘牌數量與敵人種類各不相同。',
              f'- 山札は{S["rotation"]}日ごとに{len(S["deck_sizes"])}種類の中で入れ替わり、枚数と敵の種類が変わる。',
              f'- 플레이트 덱은 {S["rotation"]}일마다 {len(S["deck_sizes"])}종 중에서 바뀌며, 장수와 적 종류가 다르다.'),
            L(f'- Raising the {arena} level takes progress in the mission [{mission}] and {bill}s.',
              f'- 提升{arena}等級需要推進任務「{mission}」並花費{bill}。',
              f'- {arena}のレベルを上げるには任務「{mission}」の進行と{bill}が必要。',
              f'- {arena} 레벨을 올리려면 임무 [{mission}] 진행과 {josa(bill, SUBJ)} 필요하다.'), '']
    out += [L(f'## {arena} levels', f'## {arena}等級', f'## {arena}のレベル', f'## {arena} 레벨'), '',
            L(f'| Level | Cost ({bill}) | {rdm} | {dbl} per day | Most per trial |',
              f'| 等級 | 費用（{bill}） | {rdm} | 每日{dbl}次數 | 單局最高獎勵 |',
              f'| レベル | 費用（{bill}） | {rdm} | 1日の{dbl}回数 | 1回の最大報酬 |',
              f'| 레벨 | 비용({bill}) | {rdm} | 일일 {dbl} 횟수 | 1회 최대 보상 |'),
            '| --- | --- | --- | --- | --- |']
    for lv in levels:
        out.append(f"| {lv['level']} | {lv['cost']:,} | {lv['metric']:,} | {lv['doubling']} | {lv['awards'][-1]:,} |")
    a, b = (f'{c:,}' for c in WIKIGG_FACILITY_COSTS)
    out += ['', L(f"The English fan wiki's facility list gives the level 1 and 2 costs as {a} and {b} {bill}s[^1].",
                  f'英文玩家維基的設施列表把 1 級與 2 級的費用寫成 {a} 與 {b} {bill}[^1]。',
                  f'英語のファンWikiの施設一覧は、レベル1と2の費用を{a}と{b}{bill}としている[^1]。',
                  f'영어 팬 위키의 시설 목록은 1레벨과 2레벨 비용을 {josa(a, AND)} {b} {josa(bill, TO)} 적는다[^1].'), '']
    out += [L(f'## {T("Trial Rewards")}', f'## {T("Trial Rewards")}', f'## {T("Trial Rewards")}', f'## {T("Trial Rewards")}'), '',
            L(f'{bill}s for a won {rew}, by {bpt} total and {arena} level, before {dbl}.',
              f'獎勵演算成功時的{bill}，依{bpt}之和與{arena}等級，未計{dbl}。',
              f'{rew}に勝ったときの{bill}。{bpt}の合計と{arena}のレベル別、{dbl}前。',
              f'{rew} 성공 시 {bill}. {bpt} 합계와 {arena} 레벨별, {dbl} 전.'), '',
            '| ' + L(f'{bpt} total', f'{bpt}之和', f'{bpt}合計', f'{bpt} 합계') + ' | '
            + ' | '.join(L(f'Level {lv["level"]}', f'{lv["level"]} 級', f'Lv.{lv["level"]}', f'{lv["level"]}레벨') for lv in levels) + ' |',
            '| --- |' + ' --- |' * len(levels)]
    for pts in range(1, 11):
        out.append(f'| {pts} | ' + ' | '.join(f"{lv['awards'][pts]:,}" for lv in levels) + ' |')
    deck = L('Deck', '牌庫', '山札', '덱')
    out += ['', L(f'## {plate}s', f'## {plate}', f'## {plate}', f'## {plate}'), '',
            L('| Enemy |', '| 敵人 |', '| 敵 |', '| 적 |') + f' {bpt} |' + ''.join(f' {deck} {i + 1} |' for i in range(len(S['deck_sizes']))),
            '| --- | --- |' + ' --- |' * len(S['deck_sizes'])]
    for p in plates:
        who = sep.join(f"{I(e['id'])} ×{e['count']}" for e in p['enemies'])
        out.append(f"| {who} | {p['bp']} | " + ' | '.join(str(n) if n else '–' for n in p['decks']) + ' |')
    out.append(L('| **Total** | |', '| **合計** | |', '| **合計** | |', '| **합계** | |') + ''.join(f' {n} |' for n in S['deck_sizes']))
    out += ['', f'[^1]: [{facility}]({WIKIGG_FACILITY})']
    write('systems', 'trial-of-swordmancy', lang, out)


def archery(lang):
    L = chooser(lang)
    T, N, I = trial_terms(lang)
    A = TRIALS['archery']
    sep = bp.sep_of(lang)
    colon = L(': ', '：', '：', ': ')
    rng, chip, sim, daily = T("Typhoeus's Archery Range"), T('Arrow Chip'), T('Simulation'), T('Daily Exercise')
    bill, rdm, setc, first = T('Wuling Stock Bill'), T('Regional Development Metric'), T('Set Chip'), T('1st Clear Rewards')
    basic, adv = N(A['groups']['sim_level_basic']), N(A['groups']['sim_level_challenge'])
    stages = {s['id']: s for s in A['stages']}
    titles = {x: TRIALS['terms']["Typhoeus's Archery Range"][x] for x in (EN, ZH, CN, JA, KO)}
    desc = L(f"{rng} is a {WULING[EN]} archery mode with {sim} and {daily} stages.",
             f'{rng}是武陵的射箭玩法，以{chip}擊破標靶，有{sim}與{daily}兩類關卡。',
             f'{rng}は武陵の弓術モードで、{chip}で的を壊す{sim}と{daily}のステージがある。',
             f'{josa(rng, TOPIC)} 무릉의 활쏘기 모드로, {chip}으로 표적을 부수는 {josa(sim, AND)} {daily} 스테이지가 있다.')
    gates = sep.join(f"{lv['level']}" for lv in A['levels'][1:])
    caveat = L(f'Each {rng} level above 1 needs the previous {daily} stage cleared as well as {bill}s.',
               f'{rng}升到 2 級以上，除了{bill}，還要先通關前一個{daily}關卡。',
               f'{rng}をレベル2以上に上げるには、{bill}のほかに前の{daily}のクリアが必要。',
               f'{josa(rng, OBJ)} 2레벨 이상으로 올리려면 {bill} 외에 이전 {daily} 클리어가 필요하다.')
    assert gates
    wiki = L("Endfield Talos Wiki, Typhoeus's Archery Range", "Endfield Talos Wiki 的 Typhoeus's Archery Range 頁",
             "Endfield Talos Wiki、Typhoeus's Archery Range", "Endfield Talos Wiki, Typhoeus's Archery Range")
    sources = [(L(f'In-game tutorials of {rng}, WikiTutorialPageTable (game data 1.7)', f'遊戲內{rng}的教學，WikiTutorialPageTable（遊戲資料 1.7）',
                  f'ゲーム内の{rng}のチュートリアル、WikiTutorialPageTable（ゲームデータ 1.7）', f'게임 내 {rng} 튜토리얼, WikiTutorialPageTable(게임 데이터 1.7)'),
                bp.GAME_TABLES[0].replace('/tree/', '/blob/') + '/WikiTutorialPageTable.json'),
               table_source(lang, ('Levels', '等級', 'レベル', '레벨'), 'TyphoeaArcheryLevelTable'),
               table_source(lang, (f'{chip}s', chip, chip, chip), 'TyphoeaArcheryChipTable'),
               table_source(lang, (f'{sim} stages', f'{sim}關卡', f'{sim}のステージ', f'{sim} 스테이지'), 'TyphoeaArcherySimulateTrainTable'),
               table_source(lang, (f'{daily} stages', f'{daily}關卡', f'{daily}のステージ', f'{daily} 스테이지'), 'TyphoeaArcheryDailyTrainTable'),
               table_source(lang, ('Targets of each stage', '各關卡的標靶', '各ステージの的', '스테이지별 표적'), 'DungeonTable'),
               table_source(lang, (first, first, first, first), 'RewardTable'),
               (bp.GAME_TABLES[1][lang], bp.GAME_TABLES[0]),
               (wiki, WIKIGG_ARCHERY)]
    out = front(lang, titles, desc, L('Arknights: Endfield, global service, Version 1.7; game data 1.7',
                                      '《明日方舟：終末地》國際版，1.7 版；遊戲資料 1.7',
                                      f'{GAME[JA]}グローバル版、バージョン1.7。ゲームデータ 1.7 による',
                                      f'{GAME[KO]} 글로벌 서비스, 1.7 버전. 게임 데이터 1.7 기준'),
                caveat, '2026-11-25', sources, verified='2026-12-10')
    cr = link(lang, CRAFT['terms']['Crafting'][lang], 'systems/crafting')
    out += [L('## Rules', '## 規則', '## ルール', '## 규칙'), '',
            L(f'- {bill}s raise the level of {rng}; each level opens more stages.',
              f'- 花費{bill}提升靶場等級，等級越高開放的關卡越多。',
              f'- {bill}で射場のレベルを上げ、レベルが上がるほどステージが増える。',
              f'- {josa(bill, OBJ)} 써서 활터 레벨을 올리며, 레벨이 오를수록 스테이지가 늘어난다.'),
            L(f'- Each {basic} stage gives the formula of an {chip} on its first clear; the chip is made in {cr} and works as a personal device.',
              f'- 每個{basic}關卡首次通關時給予一種{chip}的配方，晶片在{cr}中製作，作為隨身裝置使用。',
              f'- {basic}の各ステージは初回クリアで{chip}のレシピを1つ与える。チップは{cr}で作り、携帯アイテムとして使う。',
              f'- {basic} 스테이지마다 최초 클리어 시 {chip} 레시피를 하나 준다. 칩은 {cr}에서 만들며 휴대 장치로 쓴다.'),
            L(f'- {basic} stages fix their chips; in {adv} and {daily} stages, {setc} picks up to 2 chips.',
              f'- {basic}關卡的晶片固定；{adv}與{daily}關卡以{setc}自選，最多同時配備 2 種。',
              f'- {basic}はチップが固定。{adv}と{daily}では{setc}で最大2種類を選ぶ。',
              f'- {josa(basic, TOPIC)} 칩이 고정이다. {josa(adv, AND)} {daily}에서는 {josa(setc, TO)} 최대 2종을 고른다.'),
            L(f'- {daily} goals reset every day. {N(A["daily"][-1]["name"])} has a leaderboard.',
              f'- {daily}的目標每日重置；{N(A["daily"][-1]["name"])}有排行榜。',
              f'- {daily}の目標は毎日リセットされる。{N(A["daily"][-1]["name"])}にはランキングがある。',
              f'- {daily} 목표는 매일 초기화된다. {N(A["daily"][-1]["name"])}에는 랭킹이 있다.'), '']
    assert [d['ranked'] for d in A['daily']] == [False] * (len(A['daily']) - 1) + [True]
    out += [L('## Levels', '## 靶場等級', '## 射場のレベル', '## 활터 레벨'), '',
            L(f'| Level | Cost ({bill}) | {rdm} | Condition |', f'| 等級 | 費用（{bill}） | {rdm} | 條件 |',
              f'| レベル | 費用（{bill}） | {rdm} | 条件 |', f'| 레벨 | 비용({bill}) | {rdm} | 조건 |'),
            '| --- | --- | --- | --- |']
    for lv in A['levels']:
        out.append(f"| {lv['level']} | {lv['cost']:,} | {lv['metric']:,} | {N(lv['how'])} |")
    out += ['', f'## {chip}', '',
            L(f'| {chip} | Effect | Unlocked by |', f'| {chip} | 效果 | 解鎖關卡 |', f'| {chip} | 効果 | 解放ステージ |', f'| {chip} | 효과 | 해금 스테이지 |'),
            '| --- | --- | --- |']
    for c in A['chips']:
        out.append(f"| {N(c['name'])} | {N(c['effect'])} | {basic}{L(': ', '·', '・', ': ')}{N(stages[c['stage']]['name'])} |")
    lvl = L('Range level', '靶場等級', '射場レベル', '활터 레벨')
    after = L('After', '前置關卡', '前提ステージ', '선행 스테이지')
    tg = L('Targets', '標靶', '的', '표적')
    chips_l = L('Chips', '晶片', 'チップ', '칩')
    out += ['', f'## {sim}']
    for g, gname in (('sim_level_basic', basic), ('sim_level_challenge', adv)):
        out += ['', f'### {gname}', '']
        for s in A['stages']:
            if s['group'] != g:
                continue
            out += [f"- **{N(s['name'])}**", f"  - {N(s['desc'])}", f"  - {lvl}{colon}{s['level']}"]
            if s['after']:
                out.append(f"  - {after}{colon}{N(stages[s['after']]['name'])}")
            if s['chips']:
                out.append(f"  - {chips_l}{colon}{sep.join(I(c) for c in s['chips'])}")
            out += [f"  - {tg}{colon}{sep.join(I(t) for t in s['targets'])}",
                    f"  - {first}{colon}{sep.join(f'{I(b['id'])} ×{b['count']:,}' for b in s['reward'])}"]
    out += ['', L(f'The English fan wiki\'s stage list opens {N(stages["dung02_archery03"]["name"])} at level 2 and {N(stages["dung02_archery04"]["name"])} at level 3, and adds {I("tatget_005_shield")} to {N(stages["dung02_archery09"]["name"])}[^1].',
                  f'英文玩家維基的關卡列表把{N(stages["dung02_archery03"]["name"])}寫成 2 級、{N(stages["dung02_archery04"]["name"])}寫成 3 級開放，並在{N(stages["dung02_archery09"]["name"])}多列{I("tatget_005_shield")}[^1]。',
                  f'英語のファンWikiのステージ一覧は、{N(stages["dung02_archery03"]["name"])}をレベル2、{N(stages["dung02_archery04"]["name"])}をレベル3で開放とし、{N(stages["dung02_archery09"]["name"])}に{I("tatget_005_shield")}を加えている[^1]。',
                  f'영어 팬 위키의 스테이지 목록은 {josa(N(stages["dung02_archery03"]["name"]), OBJ)} 2레벨, {josa(N(stages["dung02_archery04"]["name"]), OBJ)} 3레벨에 여는 것으로 적고, {N(stages["dung02_archery09"]["name"])}에 {josa(I("tatget_005_shield"), OBJ)} 더한다[^1].')]
    out += ['', f'## {daily}', '',
            L(f'| Stage | {lvl} |', f'| 關卡 | {lvl} |', f'| ステージ | {lvl} |', f'| 스테이지 | {lvl} |'), '| --- | --- |']
    for d in A['daily']:
        out.append(f"| {N(d['name'])} | {d['level']} |")
    out += ['', f'[^1]: [{wiki}]({WIKIGG_ARCHERY})']
    write('systems', 'archery-range', lang, out)


COLLECT = load('collectibles.json')
WIKIGG_QINGBO = 'https://endfield.wiki.gg/wiki/Qingbo_Stockade_(location)'
# Its Gear Template Crates in Qingbo Stockade (revision 82544, read 2026-12-10); the level data places 3.
WIKIGG_QINGBO_GEAR = 5


def collectibles(lang):
    L = chooser(lang)
    R = COLLECT
    N = lambda x: x[lang]  # noqa: E731
    sep = bp.sep_of(lang)
    kinds = R['kinds']
    kind = {k['id']: N(k['name']) for k in kinds}
    areas = [a for r in R['regions'] for a in r['areas']]
    area = {a['id']: N(a['name']) for a in areas}
    tot = {k['id']: sum(a['counts'][k['id']] for a in areas) for k in kinds}
    vi, wl = (N(r['name']) for r in R['regions'])
    crate, coin, star = kind['TrchestCommon'], kind['CoinCommon'], kind['StarCommon']
    gear = kind['TrchestEquip']
    supply = N(R['supply']['name'])
    n_areas = len(areas)
    c_all, a_all, s_all = f"{tot['TrchestCommon']:,}", tot['CoinCommon'], tot['StarCommon']
    titles = {EN: 'Collectibles by area', ZH: '各區收集物', CN: '各区收集物', JA: 'エリア別収集物', KO: '지역별 수집품'}
    desc = L(f'{vi} and {wl} hold {c_all} {crate}s, {a_all} {coin} and {s_all} {star} across {n_areas} areas.',
             f'{vi}與{wl}的 {n_areas} 個地區共有 {c_all} 個{crate}、{a_all} 個{coin}與 {s_all} 個{star}。',
             f'{vi}と{wl}の{n_areas}エリアに{crate}{c_all}個、{coin}{a_all}個、{star}{s_all}個がある。',
             f'{josa(vi, AND)} {wl}의 {n_areas}개 지역에 {crate} {c_all}개, {coin} {a_all}개, {star} {s_all}개가 있다.')
    pg = link(lang, L('Path of Glory', GLORY['terms']['Path of Glory'][ZH], GLORY['terms']['Path of Glory'][JA], GLORY['terms']['Path of Glory'][KO]),
              'systems/path-of-glory')
    pg_plain = L('Path of Glory', GLORY['terms']['Path of Glory'][ZH], GLORY['terms']['Path of Glory'][JA], GLORY['terms']['Path of Glory'][KO])
    caveat = L(f'The map shows {supply}s with the {crate} icon, but the {crate} counts and the crate medals of the {pg_plain} leave them out.',
               f'地圖用{crate}的圖示標出{supply}，但{crate}的數量和{pg_plain}的儲藏箱獎章都不計入。',
               f'マップは{supply}を{crate}のアイコンで示すが、{crate}の数にも、{crate}を集める勲章の条件にも含まれない。',
               f'지도는 {josa(supply, OBJ)} {crate} 아이콘으로 표시하지만, {crate} 수와 {pg_plain}의 보물 상자 훈장에는 들어가지 않는다.')
    blob = f"https://github.com/rmxlinux/EndfieldData/blob/{R['commit']}"
    qingbo_src = L('Endfield Talos Wiki, Qingbo Stockade (location)', 'Endfield Talos Wiki 的 Qingbo Stockade (location) 頁',
                   'Endfield Talos Wiki、Qingbo Stockade (location)', 'Endfield Talos Wiki, Qingbo Stockade (location)')
    sources = [(L('Map marks, LevelMapMark (game data 1.7)', '地圖標記，LevelMapMark（遊戲資料 1.7）',
                  'マップのマーカー、LevelMapMark（ゲームデータ 1.7）', '지도 마커, LevelMapMark(게임 데이터 1.7)'), f'{blob}/Json/GameplayConfig/LevelMapMark.json'),
               (L('Objects placed in each area, LevelData (game data 1.7)', '各地區配置的物件，LevelData（遊戲資料 1.7）',
                  '各エリアに置かれたオブジェクト、LevelData（ゲームデータ 1.7）', '지역별 배치 오브젝트, LevelData(게임 데이터 1.7)'),
                f"https://github.com/rmxlinux/EndfieldData/tree/{R['commit']}/Json/LevelData"),
               (L('Collection groups, CollectionLabelTable (game data 1.7)', '收集物分類，CollectionLabelTable（遊戲資料 1.7）',
                  '収集物の分類、CollectionLabelTable（ゲームデータ 1.7）', '수집품 분류, CollectionLabelTable(게임 데이터 1.7)'), f'{blob}/TableCfg/CollectionLabelTable.json'),
               (L('Medals and their conditions, AchievementTable (game data 1.7)', '獎章與條件，AchievementTable（遊戲資料 1.7）',
                  '勲章と条件、AchievementTable（ゲームデータ 1.7）', '훈장과 조건, AchievementTable(게임 데이터 1.7)'), f'{blob}/TableCfg/AchievementTable.json'),
               (bp.GAME_TABLES[1][lang], bp.GAME_TABLES[0]),
               (qingbo_src, WIKIGG_QINGBO)]
    out = front(lang, titles, desc, L('Arknights: Endfield, global service, Version 1.7; game data 1.7',
                                      '《明日方舟：終末地》國際版，1.7 版；遊戲資料 1.7',
                                      f'{GAME[JA]}グローバル版、バージョン1.7。ゲームデータ 1.7 による',
                                      f'{GAME[KO]} 글로벌 서비스, 1.7 버전. 게임 데이터 1.7 기준'),
                caveat, '2026-11-25', sources, verified='2026-12-10')
    head_area = L('Area', '地區', 'エリア', '지역')
    total_cell = L('**Total**', '**合計**', '**合計**', '**합계**')
    for r in R['regions']:
        cols = [k for k in kinds if any(a['counts'][k['id']] for a in r['areas'])]
        out += [f"## {N(r['name'])}", '', f'| {head_area} | ' + ' | '.join(N(k['name']) for k in cols) + ' |', '| --- |' + ' ---: |' * len(cols)]
        for a in r['areas']:
            out.append(f"| {N(a['name'])} | " + ' | '.join(str(a['counts'][k['id']] or '–') for k in cols) + ' |')
        out.append(f'| {total_cell} | ' + ' | '.join(f"**{sum(a['counts'][k['id']] for a in r['areas']):,}**" for k in cols) + ' |')
        out.append('')
        if r['id'] == 'map02':
            where = sep.join(f"{area[s]} {n}" for s, n in R['supply']['areas'].items())
            n_sup = sum(R['supply']['areas'].values())
            qb = area['map02_lv003']
            qb_n = next(a for a in r['areas'] if a['id'] == 'map02_lv003')['counts']['TrchestEquip']
            out += [L(f'- Besides the {crate}s, the map marks {n_sup} {supply}s: {where}.',
                      f'- 除了{crate}，地圖另標出 {n_sup} 個{supply}：{where}。',
                      f'- {crate}のほかに、マップには{supply}が{n_sup}個ある：{where}。',
                      f'- {crate} 외에 지도에는 {supply} {n_sup}개가 표시된다: {where}.'),
                    L(f'- {qb} has {qb_n} {gear}s in the level data; the English fan wiki gives {WIKIGG_QINGBO_GEAR}[^1].',
                      f'- {qb}的{gear}在關卡資料中有 {qb_n} 個；英文玩家維基寫 {WIKIGG_QINGBO_GEAR} 個[^1]。',
                      f'- {qb}の{gear}はレベルデータでは{qb_n}個、英語のファンWikiでは{WIKIGG_QINGBO_GEAR}個[^1]。',
                      f'- {qb}의 {josa(gear, TOPIC)} 레벨 데이터에서 {qb_n}개이고, 영어 팬 위키는 {WIKIGG_QINGBO_GEAR}개로 적는다[^1].'), '']
    out += [L('## Collecting medals', '## 收集獎章', '## 収集の勲章', '## 수집 훈장'), '',
            L(f'At its highest level, each collecting medal of the {pg} asks for every one in its areas.',
              f'{pg}的收集獎章在最高等級要求的數量，正是所列地區的全部數量。',
              f'{pg}のうち収集に関するものは、最高レベルで対象エリアのすべてを求める。',
              f'{pg}의 수집 훈장은 최고 레벨에서 해당 지역의 전부를 요구한다.'), '',
            L('| Medal | Areas | Kind | Count |', '| 獎章 | 地區 | 種類 | 數量 |', '| 勲章 | エリア | 種類 | 数 |', '| 훈장 | 지역 | 종류 | 수 |'),
            '| --- | --- | --- | ---: |']
    vi_all = [a['id'] for a in R['regions'][0]['areas']]
    for m in R['medals']:
        where = vi if m['areas'] == vi_all else sep.join(area[s] for s in m['areas'])
        out.append(f"| {N(m['name'])} | {where} | {kind[m['group']]} | {m['count']} |")
    out += ['', f'[^1]: [{qingbo_src}]({WIKIGG_QINGBO})']
    write('systems', 'collectibles', lang, out)



MONUMENT = load('monument.json')
VERSIONS = {v['number']: v for v in load('versions.json')}
WIKIGG_MONUMENT = 'https://endfield.wiki.gg/wiki/Umbral_Monument'
NOTICE = 'https://endfield.gryphline.com/en-us/news/'


def monument(lang):
    L = chooser(lang)
    R = MONUMENT
    N = lambda x: inline(x[lang])  # noqa: E731
    T = lambda en: R['terms'][en][lang]  # noqa: E731
    I = lambda k: inline(R['names'][k][lang])  # noqa: E731
    sep = bp.sep_of(lang)
    colon = L(': ', '：', '：', ': ')
    um, normal, agony, diff = T('Umbral Monument'), T('Normal'), T('Agony Mode'), T('Difficulty')
    first, foes = T('1st Clear Rewards'), T('Enemies')
    sanity = AUTHORITY['terms']['Sanity'][lang]
    al = link(lang, AUTHORITY['terms']['Authority Level'][lang], 'systems/authority-level')
    series = R['series']
    pairs = [s for s in series if s['stages'][0]['modes'][0]['kind'] == 'normal']
    special = [s for s in series if s['stages'][0]['modes'][0]['kind'] != 'normal']
    assert len(special) == 1
    sp = special[0]
    n_stages = sum(len(s['stages']) for s in series)
    titles = {x: R['terms']['Umbral Monument'][x] for x in (EN, ZH, CN, JA, KO)}
    desc = L(f'{um} is a challenge combat mode of {n_stages} stages in {len(series)} series, each with a first-clear reward.',
             f'{um}是挑戰戰鬥玩法，共 {len(series)} 個系列 {n_stages} 個關卡，每關有首通獎勵。',
             f'{um}は挑戦型の戦闘モードで、{len(series)}シリーズ{n_stages}ステージがあり、各ステージに初回報酬がある。',
             f'{josa(um, TOPIC)} {len(series)}개 시리즈 {n_stages}개 스테이지로 된 도전 전투 모드로, 스테이지마다 최초 보상이 있다.')
    caveat = L(f'Stages cost no {sanity}, and each mode or difficulty gives its reward on the first clear only.',
               f'關卡不消耗{sanity}，每個模式或難度只在首次通關時給予獎勵。',
               f'ステージは{sanity}を消費せず、報酬は各モード・難易度の初回クリア時のみ。',
               f'스테이지는 {josa(sanity, OBJ)} 소모하지 않으며, 보상은 모드나 난이도마다 첫 클리어 때만 준다.')
    blob = bp.GAME_TABLES[0].replace('/tree/', '/blob/')
    notes = []
    for v in sorted({s['version'] for s in series} - {'1.0'}):
        vv = VERSIONS[v]
        t = vv['title'][ZH] if lang in (ZH,) else vv['title'][EN]
        notes.append((L(f'{t} Version Update Notes', f'「{t}」版本更新說明', f'{t} Version Update Notes', f'{t} Version Update Notes'), NOTICE + vv['notes']))
    wiki = L('Endfield Talos Wiki, Umbral Monument', 'Endfield Talos Wiki 的 Umbral Monument 頁', 'Endfield Talos Wiki、Umbral Monument', 'Endfield Talos Wiki, Umbral Monument')
    sources = [table_source(lang, ('Series', '系列', 'シリーズ', '시리즈'), 'DungeonSeriesTable'),
               table_source(lang, ('Stages, enemies and mechanics', '關卡、敵人與機制', 'ステージ、敵、ギミック', '스테이지, 적, 메커니즘'), 'DungeonTable'),
               table_source(lang, ('What opens each stage', '各關卡的解鎖條件', '各ステージの解放条件', '스테이지 해금 조건'), 'GameMechanicConditionTable'),
               table_source(lang, ('Unlock of the mode', '玩法的解鎖條件', 'モードの解放条件', '모드 해금 조건'), 'ActivityTable'),
               table_source(lang, (first, first, first, first), 'RewardTable'),
               table_source(lang, ('Enemy names', '敵人名稱', '敵の名前', '적 이름'), 'EnemyTemplateDisplayInfoTable'),
               (bp.GAME_TABLES[1][lang], bp.GAME_TABLES[0])] + notes + [(wiki, WIKIGG_MONUMENT)]
    numbered = [st for s in series for st in s['stages'] if st.get('numbers')]
    for st in numbered:
        for key, what in (('stagger', ('ATK gained at each Stagger', '每次失衡的攻擊力提升', 'ブレイクごとの攻撃力アップ', '불균형마다 공격력 증가')),
                          ('reform', ('Max HP and Max Stagger gained at each reconstitution', '每次重組的最大生命值與失衡值上限提升',
                                      '再構成ごとの最大HPとブレイク値上限アップ', '재구성마다 최대 생명력과 불균형치 최대치 증가')),
                          ('sapling', ('Easy Tools cooldown', '便捷工具冷卻時間', '探索ツールのクールタイム', '간편 도구 쿨타임'))):
            url = st['numbers'][key]['url']
            sources.append((L(f'{what[0]}, {url.rsplit("/", 1)[1][:-5]} (game data 1.7)', f'{what[1]}，{url.rsplit("/", 1)[1][:-5]}（遊戲資料 1.7）',
                              f'{what[2]}、{url.rsplit("/", 1)[1][:-5]}（ゲームデータ 1.7）', f'{what[3]}, {url.rsplit("/", 1)[1][:-5]}(게임 데이터 1.7)'), url))
    out = front(lang, titles, desc, L('Arknights: Endfield, global service, Version 1.7; game data 1.7',
                                      '《明日方舟：終末地》國際版，1.7 版；遊戲資料 1.7',
                                      f'{GAME[JA]}グローバル版、バージョン1.7。ゲームデータ 1.7 による',
                                      f'{GAME[KO]} 글로벌 서비스, 1.7 버전. 게임 데이터 1.7 기준'),
                caveat, '2026-11-25', sources, verified='2026-12-11')
    # Every Normal and Agony stage gives the same first-clear reward, and its Agony mode opens the same way.
    regular = [m for s in pairs for st in s['stages'] for m in st['modes']]
    (bundle,) = {tuple((b['id'], b['count']) for b in m['reward']) for m in regular}
    (agony_lock,) = {m['unlock']['text'][lang] for m in regular if m['kind'] == 'agony'}
    levels = {k: {m['level'] for m in regular if m['kind'] == k} for k in ('normal', 'agony')}
    assert levels == {'normal': {60}, 'agony': {90}}, levels
    reward_text = lambda b: sep.join(f'{I(i)} ×{n:,}' for i, n in b)  # noqa: E731
    pg = link(lang, GLORY['terms']['Path of Glory'][lang], 'systems/path-of-glory')
    out += [L('## Rules', '## 規則', '## ルール', '## 규칙'), '',
            f"- {L('Unlock', '解鎖', '解放', '해금')}{colon}{N(R['unlock'])}",
            L(f'- A stage has a {normal} mode, enemies at level 60, and an {agony}, enemies at level 90. {agony}{colon}{inline(agony_lock)}.',
              f'- 關卡分為{normal}（敵人 60 級）與{agony}（敵人 90 級）。{agony}{colon}{inline(agony_lock)}。',
              f'- ステージには{normal}（敵レベル60）と{agony}（敵レベル90）がある。{agony}{colon}{inline(agony_lock)}。',
              f'- 스테이지에는 {normal}(적 레벨 60)과 {agony}(적 레벨 90)가 있다. {agony}{colon}{inline(agony_lock)}.'),
            L(f'- {N(sp["name"])} has no {agony}: each of its stages has {diff} Ⅰ to Ⅷ.',
              f'- {N(sp["name"])}沒有{agony}，每個關卡分為{diff} Ⅰ 至 Ⅷ。',
              f'- {N(sp["name"])}には{agony}がなく、代わりに各ステージに{diff}Ⅰ〜Ⅷがある。',
              f'- {N(sp["name"])}에는 {agony}가 없고, 스테이지마다 {diff} Ⅰ~Ⅷ이 있다.'),
            L(f'- {first} of every {normal} and {agony} stage{colon}{reward_text(bundle)}.',
              f'- 每個{normal}與{agony}關卡的{first}{colon}{reward_text(bundle)}。',
              f'- {normal}と{agony}の各ステージの{first}{colon}{reward_text(bundle)}。',
              f'- 모든 {normal}·{agony} 스테이지의 {first}{colon}{reward_text(bundle)}.'), '']
    medals = {}
    for s in series:
        (m,) = [m for m in GLORY['medals'] if any(f'"{s["name"][EN]}"' in c[EN] for lv in m['levels'] for c in lv['conditions'])]
        medals[s['ids'][0]] = m
    out += [L('## Series', '## 系列', '## シリーズ', '## 시리즈'), '',
            L(f'| Series | Version | Stages | Medal ({pg}) |', f'| 系列 | 版本 | 關卡數 | 獎章（{pg}） |', f'| シリーズ | バージョン | ステージ数 | {pg} |', f'| 시리즈 | 버전 | 스테이지 수 | 훈장({pg}) |'),
            '| --- | --- | ---: | --- |']
    for s in series:
        ver = link(lang, s['version'], 'versions/' + s['version'].replace('.', '-'))
        out.append(f"| {N(s['name'])} | {ver} | {len(s['stages'])} | {inline(medals[s['ids'][0]]['name'][lang])} |")
    out.append('')

    def mode_lines(m, label):
        head = f"  - {label}{colon}{L('enemies at level', '敵人', '敵レベル', '적 레벨')} {m['level']}{L('', ' 級', '', '')}"
        rows = [head, f"    - {foes}{colon}{sep.join(I(e) for e in m['enemies'])}"]
        rows += [f'    - {N(x)}' for x in m['mechanics']]
        return rows

    for s in pairs:
        out += [f"## {N(s['name'])}", '']
        for st in s['stages']:
            nm, ag = st['modes']
            out.append(f"- **{N(nm['name'])}**")
            out += mode_lines(nm, normal) + mode_lines(ag, agony)
        out.append('')
    out += [f"## {N(sp['name'])}", '',
            L(f'| Stage | {diff} | Enemy level | Unlock | {first} |', f'| 關卡 | {diff} | 敵人等級 | 解鎖 | {first} |',
              f'| ステージ | {diff} | 敵レベル | 解放 | {first} |', f'| 스테이지 | {diff} | 적 레벨 | 해금 | {first} |'),
            '| --- | ---: | ---: | --- | --- |']
    roman = ['Ⅰ', 'Ⅱ', 'Ⅲ', 'Ⅳ', 'Ⅴ', 'Ⅵ', 'Ⅶ', 'Ⅷ']
    for st in sp['stages']:
        for m in st['modes']:
            lock = N(m['unlock']['text']) if m['unlock'] else al + ' 30'
            out.append(f"| {N(m['name'])} | {roman[m['kind'] - 1]} | {m['level']} | {lock} | {reward_text((b['id'], b['count']) for b in m['reward'])} |")
    out.append('')
    for st in sp['stages']:
        for m in st['modes']:
            out.append(f"- **{N(m['name'])}**")
            out.append(f"  - {foes}{colon}{sep.join(I(e) for e in m['enemies'])}")
            out += [f'  - {N(x)}' for x in m['mechanics']]
    for st in numbered:
        num = st['numbers']
        (boss,) = {e for m in st['modes'] for e in m['enemies']}
        b = I(boss)
        pct = lambda x: f'+{round(x * 100)}%'  # noqa: E731
        st_name = re.sub(r'\s*[ⅠⅡⅢⅣⅤⅥⅦⅧIVX]+$', '', N(st['modes'][0]['name']))
        r = num['reform']
        both = pct(r['hp']) if r['hp'] == r['stagger'] else None
        assert both
        out += ['', L(f'### {b}: stage effect values', f'### {b}：關卡效果數值', f'### {b}：ステージ効果の数値', f'### {b}: 스테이지 효과 수치'), '',
                L(f'| Stage effect in {st_name} | From {diff} | Value |', f'| {st_name}的關卡效果 | 起始{diff} | 數值 |',
                  f'| {st_name}のステージ効果 | 開始{diff} | 数値 |', f'| {st_name}의 스테이지 효과 | 시작 {diff} | 수치 |'),
                '| --- | ---: | --- |',
                L(f"| {b}'s ATK at each Stagger | {roman[num['stagger']['from'] - 1]} | {pct(num['stagger']['atk'])}, permanent |",
                  f"| {b}每次進入失衡狀態時的攻擊力 | {roman[num['stagger']['from'] - 1]} | {pct(num['stagger']['atk'])}，永久 |",
                  f"| {b}がブレイク状態になるたびの攻撃力 | {roman[num['stagger']['from'] - 1]} | {pct(num['stagger']['atk'])}、永続 |",
                  f"| {b}의 불균형 상태 진입마다 공격력 | {roman[num['stagger']['from'] - 1]} | {pct(num['stagger']['atk'])}, 영구 |"),
                L(f"| {b}'s Max HP and Max Stagger at each reconstitution | {roman[r['from'] - 1]} | {both} each, at most {r['max']} times |",
                  f"| {b}每次重組時的最大生命值與失衡值上限 | {roman[r['from'] - 1]} | 各 {both}，最多 {r['max']} 次 |",
                  f"| {b}が再構成するたびの最大HPとブレイク値上限 | {roman[r['from'] - 1]} | それぞれ{both}、最大{r['max']}回 |",
                  f"| {b}의 재구성마다 최대 생명력과 불균형치 최대치 | {roman[r['from'] - 1]} | 각각 {both}, 최대 {r['max']}회 |"),
                L(f"| Easy Tools cooldown after creating an Originium Sapling | {roman[num['sapling']['from'] - 1]} | {num['sapling']['cooldown']:g} s |",
                  f"| 便捷工具創造源石樹苗後的冷卻時間 | {roman[num['sapling']['from'] - 1]} | {num['sapling']['cooldown']:g} 秒 |",
                  f"| 源石樹の苗木を生成した後の探索ツールのクールタイム | {roman[num['sapling']['from'] - 1]} | {num['sapling']['cooldown']:g}秒 |",
                  f"| 작은 오리지늄 나무 생성 후 간편 도구 쿨타임 | {roman[num['sapling']['from'] - 1]} | {num['sapling']['cooldown']:g}초 |"),
                '']
    write('systems', 'umbral-monument', lang, out)


SHOPS = load('shops.json')


def shops(lang):
    L = chooser(lang)
    R = SHOPS
    sep = bp.sep_of(lang)
    I = lambda i: inline(R['items'][i][lang])  # noqa: E731
    N = lambda d: inline(d[lang])  # noqa: E731
    T = lambda en: inline(R['terms'][en][lang])  # noqa: E731
    reg = lambda d: inline(R['regions'][d][lang])  # noqa: E731
    find = lambda en: next(i for i, v in R['items'].items() if v['en'] == en)  # noqa: E731
    v4, wl = reg('domain_1'), reg('domain_2')
    bill1, bill2 = (I(s['money']) for s in R['stock'])
    ticket = I(find('Arsenal Ticket'))

    def goods(g):
        return sep.join(I(b['item']) if b['count'] == 1 else f"{I(b['item'])} ×{b['count']:,}" for b in g['goods'])

    def price(g):
        if g.get('full') and g['full'] != g['price']:
            return L(f"{g['price']:,} (full price {g['full']:,})", f"{g['price']:,}（原價 {g['full']:,}）",
                     f"{g['price']:,}（定価{g['full']:,}）", f"{g['price']:,}(정가 {g['full']:,})")
        return f"{g['price']:,}"

    def stock(n):
        return f'{n:,}' if n else L('no limit', '不限', '制限なし', '제한 없음')

    sr, staple, elastic = T('Stock Redistribution'), T('Staple Goods'), T('Elastic Goods')
    credit, tal, pantry, quota = N(R['credit']['name']), N(R['talosite']['name']), N(R['inn']['name']), N(R['quotaName'])
    cr, tsite, spirit = I(R['credit']['money']), I(R['talosite']['money']), I(R['inn']['money'])
    inn = link(lang, T('Innkeeping'), 'systems/innkeeping')
    arsenal = link(lang, L('Arsenal and Essences', '武庫申領與基質', '武庫申請と基質', '무기고 신청과 기질'), 'systems/arsenal')
    regional = link(lang, L('Regional Development', '地區建設', '地域建設', '지역 건설'), 'aic/regional-development')
    n_v = len(R['npc'])
    titles = {EN: 'Shops', ZH: '商店', CN: '商店', JA: 'ショップ', KO: '상점'}
    desc = L(f'Shops: {n_v} vendors, {sr}, {credit}, {tal}, {pantry}, {quota}.',
             f'常駐商店與商品：野外 {n_v} 家商店、{sr}、{credit}、{tal}、{pantry}與{quota}。',
             f'常設ショップと商品：フィールドの店{n_v}軒、{sr}、{credit}、{tal}、{pantry}、{quota}。',
             f'상설 상점과 상품: 필드 상점 {n_v}곳, {sr}, {credit}, {tal}, {pantry}, {quota}.')
    caveat = L(f'Prices are what is paid after the discount the game shows. The {credit} and the drawn goods of the {pantry} change every day, so those tables list what can appear, not one day\'s shelf.',
               f'價格是扣除遊戲顯示的折扣後實際支付的數額。{credit}與{pantry}的抽選商品每天更換，表中列的是可能出現的商品，不是某一天的貨架。',
               f'価格はゲームに表示される割引を引いた支払額である。{credit}と{pantry}の抽選商品は毎日入れ替わるため、表は出現しうる商品であって、ある日の品揃えではない。',
               f'가격은 게임에 표시되는 할인을 뺀 실제 지불액이다. {josa(credit, AND)} {pantry}의 추첨 상품은 매일 바뀌므로, 표는 나올 수 있는 상품이지 어느 날의 진열이 아니다.')
    wg = lambda en, zh, ja, ko, page: (L(f'Endfield Talos Wiki, {en}', f'Endfield Talos Wiki 的 {zh} 頁', f'Endfield Talos Wiki、{ja}', f'Endfield Talos Wiki, {ko}'), f'https://endfield.wiki.gg/wiki/{page}')  # noqa: E731
    sources = [(bp.GAME_TABLES[1][lang], bp.GAME_TABLES[0]),
               wg('Stock Redistribution', 'Stock Redistribution', 'Stock Redistribution', 'Stock Redistribution', 'Stock_Redistribution'),
               wg('Acquisition Center', 'Acquisition Center', 'Acquisition Center', 'Acquisition Center', 'Acquisition_Center'),
               wg('Credits', 'Credits', 'Credits', 'Credits', 'Credits'),
               wg('Innkeeping', 'Innkeeping', 'Innkeeping', 'Innkeeping', 'Innkeeping')]
    out = front(lang, titles, desc, L('Arknights: Endfield, global service, Version 1.7; numbers from game data 1.7', '《明日方舟：終末地》國際版，1.7 版；數值出自遊戲資料 1.7',
                                      f'{GAME[JA]}グローバル版、バージョン1.7。数値はゲームデータ 1.7 による', f'{GAME[KO]} 글로벌 서비스, 1.7 버전. 수치는 게임 데이터 1.7 기준'),
                caveat, '2026-11-25', sources, verified='2026-12-11')
    wiki = L('The English fan wiki', '英文玩家維基', '英語のファンWiki', '영어 팬 위키')

    # Overview
    never = L('never', '不補貨', '補充なし', '보충 없음')
    out += [L('## Shops at a glance', '## 常駐商店一覽', '## 常設ショップ一覧', '## 상설 상점 한눈에 보기'), '',
            L('| Shop | Currency | Stock comes back |', '| 商店 | 貨幣 | 補貨 |', '| ショップ | 通貨 | 在庫の補充 |', '| 상점 | 화폐 | 재고 보충 |'), '| --- | --- | --- |']
    for v in R['npc']:
        out.append(f"| {N(v['name'])}{L(', ', '，', '、', ', ')}{N(v['area'])} | {I(v['money'])} | {never} |")
    for s in R['stock']:
        out.append(f"| {N(s['name'])} | {I(s['money'])} | {L('some goods every week', '部分商品每週', '一部の商品は毎週', '일부 상품은 매주')} |")
    out.append(f"| {credit} | {cr} | {L('new goods every day', '每天換新商品', '毎日新しい商品', '매일 새 상품')} |")
    out.append(f"| {tal} | {tsite} | {never} |")
    out.append(f"| {pantry} | {spirit} | {L('one tab every day', '一個分頁每天更換', '1つのタブが毎日入れ替わる', '탭 하나가 매일 바뀜')} |")
    for q in R['quota']:
        out.append(f"| {quota}{L(': ', '：', '：', ': ')}{N(q['name'])} | {I(q['money'])} | {L('no stock limit on the goods always on sale', '常駐商品不限數量', '常設商品は数量制限なし', '상설 상품은 수량 제한 없음')} |")
    ae = T('Arsenal Exchange')
    out += ['', L(f'The {ae} sells for {ticket} ({arsenal}).', f'{ae}收取{ticket}（{arsenal}）。',
                  f'{ae}は{ticket}で売る（{arsenal}）。', f'{josa(ae, TOPIC)} {josa(ticket, TO)} 판다({arsenal}).')]

    # Vendors
    out += ['', L('## Vendors', '## 野外商店', '## フィールドの店', '## 필드 상점'), '',
            L(f'Vendors stand in the towns and outposts of {v4} and {wl} and sell for {bill1} in {v4} and {bill2} in {wl}. Each good can be bought up to its stock, and the stock never comes back.',
              f'野外商店位於{v4}與{wl}的城鎮和據點，{v4}收取{bill1}，{wl}收取{bill2}。每種商品最多買到庫存數，庫存不會補回。',
              f'フィールドの店は{v4}と{wl}の町や拠点にあり、{v4}では{bill1}、{wl}では{bill2}で売る。商品は在庫数まで買え、在庫は補充されない。',
              f'필드 상점은 {josa(v4, AND)} {wl}의 마을과 거점에 있으며, {v4}에서는 {josa(bill1, TO)}, {wl}에서는 {josa(bill2, TO)} 판다. 상품은 재고 수까지 살 수 있고 재고는 보충되지 않는다.')]
    for d in R['regions']:
        out += ['', f'### {reg(d)}', '',
                L('| Vendor | Goods | Price | Stock |', '| 商店 | 商品 | 價格 | 庫存 |', '| 店 | 商品 | 価格 | 在庫 |', '| 상점 | 상품 | 가격 | 재고 |'), '| --- | --- | ---: | ---: |']
        for v in R['npc']:
            if v['region'] != d:
                continue
            who = f"{N(v['name'])}{L(' (', '（', '（', '(')}{N(v['area'])}{L(')', '）', '）', ')')}"
            for t in v['tabs']:
                for g in t['goods']:
                    out.append(f"| {who} | {goods(g)} | {price(g)} | {g['stock']:,} |")

    # Stock Redistribution
    out += ['', f'## {sr}', '',
            L(f'{sr} sells for {bill1} in {v4} and {bill2} in {wl} ({regional}). Each region has three terminals with four levels; a level costs the same Stock Bill and adds goods. A good that several terminals or levels add has the sum of their stock, and goods marked weekly get their stock back every week. {elastic} are bought and sold at prices that change every day; a level raises how many can be bought (limit) and how many come back each day.',
              f'{sr}在{v4}收取{bill1}，在{wl}收取{bill2}（{regional}）。每個地區有三個調度員，各有四個等級；升級花費同一種貨幣，並增加商品。多個調度員或等級都加入的商品，庫存是各處相加，標示每週的商品每週補回庫存。{elastic}的買賣價格每天變動；升級會提高可購買的上限與每天恢復的數量。',
              f'{sr}は{v4}では{bill1}、{wl}では{bill2}で売る（{regional}）。各地域に担当者が3人おり、それぞれ4段階のレベルがある。レベルを上げるには同じ通貨が要り、商品が増える。複数の担当者やレベルが加える商品の在庫はそれらの合計で、毎週と記した商品は毎週在庫が戻る。{elastic}は売値と買値が毎日変わり、レベルが上がると購入上限と1日の回復量が増える。',
              f'{josa(sr, TOPIC)} {v4}에서는 {josa(bill1, TO)}, {wl}에서는 {josa(bill2, TO)} 판다({regional}). 지역마다 담당자가 3명 있고 각각 4단계 레벨이 있다. 레벨을 올리려면 같은 화폐가 들고 상품이 늘어난다. 여러 담당자나 레벨이 추가하는 상품의 재고는 그 합계이며, 매주로 표시한 상품은 매주 재고가 돌아온다. {josa(elastic, TOPIC)} 매일 사고파는 가격이 바뀌며, 레벨이 오르면 구매 상한과 하루 회복량이 늘어난다.')]
    lvl = lambda n: L(f'Lv{n}', f'{n} 級', f'Lv{n}', f'Lv{n}')  # noqa: E731
    for s in R['stock']:
        d = s['region']
        out += ['', f"### {N(s['name'])}", '',
                L(f'| Terminal | Level | Cost | {elastic} added | {elastic} limit, per day |', f'| 調度員 | 等級 | 升級費用 | 新增{elastic} | {elastic}上限、每天恢復 |',
                  f'| 担当者 | レベル | 費用 | 追加される{elastic} | {elastic}の上限・1日の回復 |', f'| 담당자 | 레벨 | 비용 | 추가되는 {elastic} | {elastic} 상한, 하루 회복 |'),
                '| --- | ---: | ---: | --- | --- |']
        for t in s['terminals']:
            for lv in t['levels']:
                lim = f"+{lv['elasticLimit']}{L(', +', '、+', '、+', ', +')}{lv['elasticDaily']}" if lv['elasticLimit'] else '–'
                out.append(f"| {N(t['name'])} | {lv['level']} | {lv['cost']:,} | {sep.join(goods(e) for e in lv['elastic']) or '–'} | {lim} |")
        added = {}
        for t in s['terminals']:
            for lv in t['levels']:
                for g in lv['staple']:
                    a = added.setdefault(g['id'], {**g, 'stock': 0, 'by': []})
                    a['stock'] += g['stock']
                    a['by'].append((t, lv['level'], g['stock']))
        out += ['', L(f'{staple} of {N(s["name"])}:', f'{N(s["name"])}的{staple}：', f'{N(s["name"])}の{staple}：', f'{N(s["name"])}의 {staple}:'), '',
                L('| Goods | Type | Price | Stock | Weekly | Added by |', '| 商品 | 類別 | 價格 | 庫存 | 每週補貨 | 加入的調度員與等級 |',
                  '| 商品 | 種類 | 価格 | 在庫 | 毎週補充 | 追加する担当者とレベル |', '| 상품 | 종류 | 가격 | 재고 | 매주 보충 | 추가하는 담당자와 레벨 |'),
                '| --- | --- | ---: | ---: | --- | --- |']
        for g in added.values():
            per = {}
            for t, n, k in g['by']:
                per.setdefault(N(t['name']), []).append(f"{lvl(n)} ({k})" if lang in (EN, KO) else f"{lvl(n)}（{k}）")
            by = sep.join(f"{t} {sep.join(x)}" for t, x in per.items())
            weekly = L('yes', '是', '○', '예') if g['weekly'] else '–'
            out.append(f"| {goods(g)} | {N(R['stockTags'][g['tag']])} | {g['price']:,} | {g['stock']:,} | {weekly} | {by} |")
    # Where Endfield Talos Wiki differs; the values are asserted so that a change of the tables stops here.
    hub = R['stock'][0]['terminals'][0]
    valley = {(g['goods'][0]['item'], g['price']): g['goods'][0]['count'] for t in R['stock'][0]['terminals'] for lv in t['levels'] for g in lv['staple']}
    kit, disk = find('Arms INSP Kit'), find('Protodisk')
    assert hub['levels'][3]['cost'] == 380000 and valley[(kit, 400)] == 10 and valley[(disk, 1000)] == 5
    hn = N(hub['name'])
    out += ['', L(f'{wiki} gives level 4 of the {hn} as 38,000 {bill1}, where the game tables give 380,000, and sells {I(kit)} ×1 and {I(disk)} ×4 for 400 and 1,000, where the tables give ×10 and ×5[^1].',
                  f'{wiki}記{hn} 4 級需 38,000 {bill1}，遊戲資料表為 380,000；400 與 1,000 的{I(kit)}與{I(disk)}，該維基記為 ×1 與 ×4，資料表為 ×10 與 ×5[^1]。',
                  f'{wiki}は{hn}のレベル4を{bill1}38,000とするが、ゲームのデータテーブルでは380,000である。400と1,000の{I(kit)}と{I(disk)}も、同Wikiは×1と×4、データテーブルは×10と×5である[^1]。',
                  f'{wiki}는 {hn} 4레벨을 {bill1} 38,000으로 적지만 게임 데이터 테이블은 380,000이다. 400과 1,000의 {josa(I(kit), AND)} {I(disk)}도 이 위키는 ×1과 ×4, 데이터 테이블은 ×10과 ×5이다[^1].')]

    # Credit Store
    c = R['credit']
    ref = c['refresh']
    offs = sorted({round((1 - x) * 100) for g in c['goods'] for x in g['discounts'] if x < 1})
    pct = sep.join(f'{o}%' for o in offs)
    both = lambda xs: ', '.join(xs[:-1]) + ' and ' + xs[-1]  # noqa: E731
    either = lambda xs: ', '.join(xs[:-1]) + ' or ' + xs[-1]  # noqa: E731
    out += ['', f'## {credit}', '',
            L(f'The {credit} sells for {cr}. Its goods are drawn again every day and can be redrawn by hand {len(ref)} times a day, for {both([str(x) for x in ref])} {cr}. Each good can appear at full price or at {either([f"{o}%" for o in offs])} off. At most {c["carry"]} {cr} carry over to the next day[^2]. {cr} come from {link(lang, T("Dijiang"), "systems/dijiang")}.',
              f'{credit}收取{cr}。商品每天重新抽選，每天可手動重抽 {len(ref)} 次，依序花費 {sep.join(map(str, ref))} {cr}。每種商品可能以原價或 {pct} 的折扣出現。{cr}最多 {c["carry"]} 點可留到隔天[^2]。{cr}來自{link(lang, T("Dijiang"), "systems/dijiang")}。',
              f'{credit}は{cr}で売る。商品は毎日抽選し直され、1日に{len(ref)}回、{sep.join(map(str, ref))} {cr}で手動で引き直せる。各商品は定価か{pct}引きで出る。翌日に持ち越せる{cr}は最大{c["carry"]}である[^2]。{cr}は{link(lang, T("Dijiang"), "systems/dijiang")}で得る。',
              f'{josa(credit, TOPIC)} {josa(cr, TO)} 판다. 상품은 매일 다시 추첨되며 하루 {len(ref)}번, {sep.join(map(str, ref))} {josa(cr, TO)} 직접 다시 뽑을 수 있다. 각 상품은 정가나 {pct} 할인으로 나온다. 다음 날로 넘어가는 {josa(cr, TOPIC)} 최대 {c["carry"]}이다[^2]. {josa(cr, TOPIC)} {link(lang, T("Dijiang"), "systems/dijiang")}에서 얻는다.'), '',
            L('| Goods | Full price |', '| 商品 | 原價 |', '| 商品 | 定価 |', '| 상품 | 정가 |'), '| --- | ---: |']
    for g in c['goods']:
        out.append(f"| {goods(g)} | {g['price']:,} |")
    cdisk = next(g for g in c['goods'] if g['goods'] == [{'item': disk, 'count': 2}])
    cticket = next(g for g in c['goods'] if g['goods'][0]['item'] == find('Arsenal Ticket'))
    assert cdisk['price'] == 140 and {1.0, 0.75} <= set(cticket['discounts'])
    out += ['', L(f'{wiki} gives {I(disk)} ×2 at 70, where the tables give 140, and says offers of {ticket} always come at least 50% off; the tables also hold them at full price and 25% off[^3].',
                  f'{wiki}記{I(disk)} ×2 為 70，資料表為 140；該維基也說{ticket}至少打五折出現，資料表另有原價與 75 折的版本[^3]。',
                  f'{wiki}は{I(disk)}×2を70とするが、データテーブルでは140である。同Wikiは{ticket}が必ず50%以上引きで出るとするが、データテーブルには定価と25%引きのものもある[^3]。',
                  f'{wiki}는 {I(disk)} ×2를 70으로 적지만 데이터 테이블은 140이다. 이 위키는 {josa(ticket, SUBJ)} 항상 50% 이상 할인으로 나온다고 하지만, 데이터 테이블에는 정가와 25% 할인 항목도 있다[^3].')]

    # Talosite Exchange
    ta = R['talosite']
    dev = N(ta['tags']['portable'])
    out += ['', f'## {tal}', '',
            L(f'{tal} in {wl} sells for {tsite}. Its stock never comes back; a larger {dev} can be bought once the smaller one has been.',
              f'{wl}的{tal}收取{tsite}。庫存不會補回；較大的{dev}要先買下較小的才能購買。',
              f'{wl}の{tal}は{tsite}で売る。在庫は補充されない。大きい{dev}は、小さいものを買った後に買える。',
              f'{wl}의 {josa(tal, TOPIC)} {josa(tsite, TO)} 판다. 재고는 보충되지 않으며, 큰 {josa(dev, TOPIC)} 작은 것을 산 뒤에 살 수 있다.'), '',
            L('| Goods | Type | Price | Stock | Unlock |', '| 商品 | 類別 | 價格 | 庫存 | 解鎖 |', '| 商品 | 種類 | 価格 | 在庫 | 解放 |', '| 상품 | 종류 | 가격 | 재고 | 해제 |'),
            '| --- | --- | ---: | ---: | --- |']
    for g in ta['goods']:
        out.append(f"| {goods(g)} | {N(ta['tags'][g['tag']])} | {g['price']:,} | {g['stock']:,} | {N(g['lock']) if g['lock'] else '–'} |")

    # Pantry Shop
    it = R['inn']
    daily, *rest = it['tabs']
    out += ['', f'## {pantry}', '',
            L(f'The {pantry} of {inn} sells for {spirit} in three tabs. {N(daily["name"])} is drawn again every day and can be redrawn once a day for free; its goods below are always on it, and further goods are drawn from those listed after the table. The other two tabs keep their goods, and their stock never comes back.',
              f'{inn}的{pantry}收取{spirit}，分三個分頁。{N(daily["name"])}每天重新抽選，每天可免費重抽一次；下表的商品一定在其中，另外的商品從表後所列的商品中抽出。另外兩個分頁的商品固定，庫存不會補回。',
              f'{inn}の{pantry}は{spirit}で売り、タブが3つある。{N(daily["name"])}は毎日抽選し直され、1日1回無料で引き直せる。下の表の商品は常に並び、ほかの商品は表の後に挙げた中から選ばれる。残り2つのタブは商品が固定で、在庫は補充されない。',
              f'{inn}의 {josa(pantry, TOPIC)} {josa(spirit, TO)} 팔며 탭이 3개 있다. {josa(N(daily["name"]), TOPIC)} 매일 다시 추첨되며 하루 한 번 무료로 다시 뽑을 수 있다. 아래 표의 상품은 항상 있고, 나머지 상품은 표 뒤에 적은 것 중에서 뽑힌다. 나머지 두 탭은 상품이 고정이며 재고는 보충되지 않는다.'), '',
            f"### {N(daily['name'])}", '',
            L('| Goods | Price | Stock |', '| 商品 | 價格 | 庫存 |', '| 商品 | 価格 | 在庫 |', '| 상품 | 가격 | 재고 |'), '| --- | ---: | ---: |']
    for g in daily['fixed']:
        out.append(f"| {goods(g)} | {price(g)} | {stock(g['stock'])} |")
    (n_drawn,) = {g['stock'] for g in daily['drawn']}
    out += ['', L(f'Goods that can be drawn, {n_drawn} each: ', f'可能抽到的商品，各 {n_drawn} 份：', f'抽選されうる商品（各{n_drawn}個）：', f'뽑힐 수 있는 상품(각 {n_drawn}개): ')
            + sep.join(dict.fromkeys(goods(g) for g in daily['drawn'])) + L('.', '。', '。', '.')]
    for t in rest:
        out += ['', f"### {N(t['name'])}", '',
                L('| Goods | Price | Stock |', '| 商品 | 價格 | 庫存 |', '| 商品 | 価格 | 在庫 |', '| 상품 | 가격 | 재고 |'), '| --- | ---: | ---: |']
        for g in t['fixed']:
            out.append(f"| {goods(g)} | {price(g)} | {stock(g['stock'])} |")
    fixed = {g['goods'][0]['item']: g for t in it['tabs'] for g in t['fixed']}
    oil, cab, milk = find('Seed Oil'), find('Cabbage [A]'), find('Bottled Milk [A]')
    assert fixed[oil]['goods'][0]['count'] == 15 and fixed[cab]['price'] == 200 and fixed[milk]['price'] == 150
    out += ['', L(f'{wiki} gives {I(oil)} as ×10, where the tables give ×15, and the prices of {I(cab)} and {I(milk)} as 150 and 300, where the tables give 200 and 150[^4].',
                  f'{wiki}記{I(oil)}為 ×10，資料表為 ×15；{I(cab)}與{I(milk)}的價格該維基記為 150 與 300，資料表為 200 與 150[^4]。',
                  f'{wiki}は{I(oil)}を×10とするが、データテーブルでは×15である。{I(cab)}と{I(milk)}の価格も、同Wikiは150と300、データテーブルは200と150である[^4]。',
                  f'{wiki}는 {josa(I(oil), OBJ)} ×10으로 적지만 데이터 테이블은 ×15이다. {josa(I(cab), AND)} {I(milk)}의 가격도 이 위키는 150과 300, 데이터 테이블은 200과 150이다[^4].')]

    # Quota Exchange
    out += ['', f'## {quota}', '',
            L(f'The {quota} has three tabs, each with its own quota. The goods below are always on sale, with no stock limit; goods with a stock limit are sold for one version only.',
              f'{quota}有三個分頁，各用一種配額。下列商品常駐販售、不限數量；有庫存上限的商品只在一個版本內販售。',
              f'{quota}にはタブが3つあり、それぞれ別の配給を使う。下の商品は常に販売され、数量制限がない。在庫上限のある商品は1つのバージョンの間だけ売られる。',
              f'{quota}에는 탭이 3개 있고 각각 다른 징표를 쓴다. 아래 상품은 항상 판매되며 수량 제한이 없다. 재고 상한이 있는 상품은 한 버전 동안만 판매된다.')]
    for q in R['quota']:
        out += ['', f"### {N(q['name'])}", '',
                L(f'| Goods | Price ({I(q["money"])}) |', f'| 商品 | 價格（{I(q["money"])}） |', f'| 商品 | 価格（{I(q["money"])}） |', f'| 상품 | 가격({I(q["money"])}) |'), '| --- | ---: |']
        for g in q['goods']:
            out.append(f"| {goods(g)} | {g['price']:,} |")
    notes = [('Stock Redistribution', 'Stock_Redistribution'), ('Credits', 'Credits'), ('Acquisition Center', 'Acquisition_Center'), ('Innkeeping', 'Innkeeping')]
    out += ['']
    for k, (name, page) in enumerate(notes, 1):
        out.append(f"[^{k}]: [{L(f'Endfield Talos Wiki, {name}', f'Endfield Talos Wiki 的 {name} 頁', f'Endfield Talos Wiki、{name}', f'Endfield Talos Wiki, {name}')}](https://endfield.wiki.gg/wiki/{page})")
    write('systems', 'shops', lang, out)


if __name__ == '__main__':
    for lang in LANGS:
        names(lang)
        weapons(lang)
        dijiang(lang)
        recipes(lang)
        enemies(lang)
        sanity(lang)
        materials(lang)
        authority(lang)
        trust(lang)
        etchspace(lang)
        innkeeping(lang)
        glory(lang)
        crafting(lang)
        swordmancy(lang)
        archery(lang)
        collectibles(lang)
        monument(lang)
        shops(lang)
    print('names, weapons, dijiang, recipes, enemies, sanity, materials, authority-level, trust, etchspace-salvage, innkeeping, path-of-glory, crafting, trial-of-swordmancy, archery-range, collectibles, umbral-monument, shops written in', ', '.join(LANGS))
