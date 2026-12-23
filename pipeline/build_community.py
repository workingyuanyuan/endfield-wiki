"""Write the community section (社群攻略, /community/) from records/community/: one guide page per
operator a guide is about, one per topic of TOPIC_PAGES (beginner, aic, bosses), and the index, in
en, zh-tw, ja and ko.

  python3 -I pipeline/build_community.py
  python3 -I pipeline/build_community.py --check <claims.json>   # validate one claims file, write nothing

Run it before scripts/to-zh-cn.py, which writes the zh-cn pages from the zh-tw ones as for every
other page (names through names-voc.json and VOC). The claims carry no zh-cn text.

A page with a rotation opens with the game's default keys (KEYS, the facts of systems/controls.md), and
each rotation is a table with a row per step: the creator's action and the default PC key for it.

records/community/sources.json holds one record per guide (a Bilibili video, or one operator's card
of an NGA post): creator, platform, title, address (`mirror` is the creator's own upload of the same
video elsewhere, the copy that was read), publication and reading dates, the game version and server
the creator played, the operator it is about. records/community/claims.json holds one record per
piece of advice, with the second of the video it rests on (`at`), the floor of the forum post
(`floor`, 0 for the opening post) or the id of the creator's comment or reply (`reply`); a page links
each source once per section, the anchors stay in the records. Kinds and fields: `_about` of
claims.json.

Every name inside a claim is the creator's Simplified Chinese name of a thing the site's records
hold and resolves here, or the build stops: operators against records/operators/ (titles of the
operator pages in each language), weapons against records/weapons.json, gear sets against
records/gear-sets.json (a trailing 套 is dropped), single gear pieces against
records/gear-pieces.json, skills, talents and potentials against the operator's record, enemies
and Umbral Monument stages against records/monument.json; Japanese and Korean names come from
records/names-jako.json and the pieces' and stages' own records. In Korean, a particle
right after a placeholder (은/는, 이/가, 을/를, 과/와, 으로/로) is set to fit the name it becomes.

The site never merges or ranks: every claim is shown under its creator's name, and pages and rows
follow the order of the operator list (operators/index.md). Each operator shows only the guides of
the newest game version that covers it; older claims stay in the records (../COMMUNITY.md).
"""

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_pages as bp  # noqa: E402

ROOT = bp.ROOT
DOCS = bp.DOCS
REC = os.path.join(ROOT, 'records', 'community')
LANGS = ('en', 'zh-tw', 'ja', 'ko')
TEXT_LANGS = set(LANGS)
REC_LANG = {'en': bp.EN, 'zh-tw': bp.ZH, 'ja': bp.JA, 'ko': bp.KO}  # language keys of the records
PREFIX = {'en': '', 'zh-tw': 'zh-tw/', 'ja': 'ja/', 'ko': 'ko/'}
CJK = ('zh-tw', 'ja')  # written without spaces around joiners and brackets
GUIDE_KINDS = ('pull', 'gain', 'rotation', 'reason', 'tip')
KINDS = GUIDE_KINDS + ('team', 'build')
TOPICS = ('build', 'gear', 'teams', 'play', 'aic', 'routes')  # and 'team:<key>', 'stage:<id>'; pull claims have none; aic: the AIC's production, power and trade; routes: ziplines and mining routes
# 'stage:<id>': one Umbral Monument stage (records/monument.json, e.g. indie_hard034): its part (h2) is
# named after the stage, and holds its tips and the teams whose `stage` is that id.
VIDEO = ('Bilibili',)  # platforms whose claims carry `at`; the others (NGA) carry `floor`

# ---------------------------------------------------------------- vocabulary

# The four skill slots, as the operator pages label them (build_pages.SLOT).
SLOT = {k: {lang: v[REC_LANG[lang]] for lang in LANGS} for k, v in bp.SLOT.items()}
# The creators' words for one action of a rotation -> (slot, move). A move is one of the forms of a
# battle skill that changes when cast (Mi Fu's Qingbo Triplex); the game's text numbers them MOVE 1-3.
ACT_WORDS = {
    '普攻': ('basic', None), '战技': ('battle', None), '连携技': ('combo', None), '连携': ('combo', None),
    '终结技': ('ultimate', None), '大招': ('ultimate', None),
    '一段战技': ('battle', 1), '二段战技': ('battle', 2), '三段战技': ('battle', 3),
    '重击': ('final', None),
}
FINAL = {'en': 'Final Strike', 'zh-tw': '重擊', 'ja': '重攻撃', 'ko': '강력한 일격'}  # game term (I18nTextTable)
MOVE = {'en': '{slot} move {n}', 'zh-tw': '{slot}第 {n} 段', 'ja': '{slot}{n}段目', 'ko': '{slot} {n}단'}

T = {
    'en': dict(
        section='Community guides', operators='Operators', sources='Sources',
        creator='Creator', video='Guide', published='Published', server='Server', version='Version', subject='Operator',
        cn='CN server', sep=', ', or_=' or ', paren='{a} ({b})',
        idx_desc='Arknights: Endfield player guides: advice on {n} operator{s} from {v} guide{vs} on {platforms}.',
        idx_desc_t='Arknights: Endfield player guides: advice on {n} operator{s} and {m} topic{ms} from {v} guide{vs} on {platforms}.',
        topics='Topics', tdesc='{platforms} creators\' advice {about}: {topics}.',
        idx_caveat='Every recommendation is a named creator\'s, for the game version and server the creator played, not game data.',
        applies='{versions}, {server}; {n} guide{s} by {creators} ({platforms}, published {dates}; read {read})',
        src_title='{title} ({platform}, {creator}, {date})',
        title='{name} guide', desc='{platforms} guide creators\' advice on {name}: {topics}.',
        caveat='Every figure is the creator\'s own estimate under the conditions in its row, for the game version and server the creator played.',
        pull='Pulls and potentials', build='Level and skills', gear='Weapons and gear', teams='Teams and rotations', play='Playing tips', aic='Production, power and trade', routes='Ziplines and mining routes', subject_t='Subject',
        advice='Advice ({who})', item='Item', gain='Gain ({who})', cond='Conditions', potential='Potential {n}',
        members='Members', rotation='Rotation', reason='Reason', tip='Tip', operator='Operator', weapon='Weapon ({who})', gearset='Gear set', note='Note',
        then=' → '),
    'zh-tw': dict(
        section='社群攻略', operators='幹員', sources='來源',
        creator='創作者', video='攻略', published='發布日期', server='伺服器', version='遊戲版本', subject='幹員',
        cn='國服', sep='、', or_='或', paren='{a}（{b}）',
        idx_desc='《明日方舟：終末地》玩家攻略：{platforms} 上 {v} 份攻略對 {n} 名幹員的建議。',
        idx_desc_t='《明日方舟：終末地》玩家攻略：{platforms} 上 {v} 份攻略對 {n} 名幹員與 {m} 個主題的建議。',
        topics='主題', tdesc='{platforms} 攻略創作者{about}的建議：{topics}。',
        idx_caveat='每項建議都是具名創作者對其所玩版本與伺服器的推薦，不是遊戲資料。',
        applies='{versions}，{server}；{creators}的 {n} 份攻略（{platforms}，{dates} 發布，{read} 讀取）',
        src_title='{title}（{platform}，{creator}，{date}）',
        title='{name}攻略', desc='{platforms} 攻略創作者對{name}的建議：{topics}。',
        caveat='每項數字都是創作者在該列條件下、於其所玩版本與伺服器的估算。',
        pull='抽取與潛能', build='等級與技能', gear='武器與裝備', teams='配隊與出招順序', play='操作技巧', aic='生產、電力與交易', routes='滑索與拉礦路線', subject_t='對象',
        advice='建議（{who}）', item='項目', gain='收益（{who}）', cond='條件', potential='潛能 {n}',
        members='成員', rotation='出招順序', reason='理由', tip='技巧', operator='幹員', weapon='武器（{who}）', gearset='裝備套裝', note='備註',
        then=' → '),
    'ja': dict(
        section='コミュニティ攻略', operators='オペレーター', sources='出典',
        creator='投稿者', video='攻略（中国語）', published='投稿日', server='サーバー', version='ゲームバージョン', subject='オペレーター',
        cn='中国サーバー', sep='、', or_='または', paren='{a}（{b}）',
        idx_desc='『アークナイツ：エンドフィールド』のプレイヤー攻略：{platforms}の攻略 {v} 件による {n} 人のオペレーターへの助言。',
        idx_desc_t='『アークナイツ：エンドフィールド』の攻略：{platforms}の攻略 {v} 件の、オペレーター {n} 人とトピック {m} 件への助言。',
        topics='トピック', tdesc='{platforms}の攻略投稿者による{about}への助言：{topics}。',
        idx_caveat='どの推奨も、名前のある投稿者がプレイしたバージョンとサーバーでの推奨であり、ゲームデータではない。',
        applies='{versions}、{server}；{creators}の攻略 {n} 件（{platforms}、{dates} 投稿、{read} 確認）',
        src_title='{title}（{platform}、{creator}、{date}）',
        title='{name}攻略', desc='{platforms}の攻略投稿者による{name}への助言：{topics}。',
        caveat='どの数値も、投稿者がその行の条件で、プレイしたバージョンとサーバーについて見積もった値である。',
        pull='入手と潜在', build='レベルとスキル', gear='武器と装備', teams='編成とスキル回し', play='操作のコツ', aic='生産・電力・取引', routes='ジップラインと採掘ルート', subject_t='対象',
        advice='推奨（{who}）', item='項目', gain='効果（{who}）', cond='条件', potential='潜在{n}',
        members='メンバー', rotation='スキル回し', reason='理由', tip='コツ', operator='オペレーター', weapon='武器（{who}）', gearset='装備セット', note='注記',
        then=' → '),
    'ko': dict(
        section='커뮤니티 공략', operators='오퍼레이터', sources='출처',
        creator='제작자', video='공략(중국어)', published='게시일', server='서버', version='게임 버전', subject='오퍼레이터',
        cn='중국 서버', sep=', ', or_=' 또는 ', paren='{a}({b})',
        idx_desc='명일방주: 엔드필드 플레이어 공략: {platforms} 공략 {v}건이 오퍼레이터 {n}명에게 준 조언.',
        idx_desc_t='명일방주: 엔드필드 플레이어 공략: {platforms} 공략 {v}건이 오퍼레이터 {n}명과 주제 {m}개에 준 조언.',
        topics='주제', tdesc='{platforms} 공략 제작자의 {about} 조언: {topics}.',
        idx_caveat='모든 추천은 이름이 밝혀진 제작자가 자신이 플레이한 버전과 서버에서 한 추천이며 게임 데이터가 아니다.',
        applies='{versions}, {server}; {creators}의 공략 {n}건({platforms}, {dates} 게시, {read} 확인)',
        src_title='{title} ({platform}, {creator}, {date})',
        title='{name} 공략', desc='{platforms} 공략 제작자의 {name} 조언: {topics}.',
        caveat='모든 수치는 제작자가 해당 행의 조건에서, 자신이 플레이한 버전과 서버를 기준으로 추정한 값이다.',
        pull='획득과 잠재 능력', build='레벨과 스킬', gear='무기와 장비', teams='파티와 스킬 순서', play='조작 팁', aic='생산, 전력, 거래', routes='집라인과 채굴 경로', subject_t='대상',
        advice='추천({who})', item='항목', gain='효과({who})', cond='조건', potential='잠재 능력 {n}',
        members='멤버', rotation='스킬 순서', reason='이유', tip='팁', operator='오퍼레이터', weapon='무기({who})', gearset='장비 세트', note='비고',
        then=' → '),
}
# Words of a guide page's description, for the sections the page has.
DESC_TOPIC = {
    'potentials': {'en': 'potentials', 'zh-tw': '潛能', 'ja': '潜在', 'ko': '잠재 능력'},
    'gear': {'en': 'weapons and gear', 'zh-tw': '武器與裝備', 'ja': '武器と装備', 'ko': '무기와 장비'},
    'teams': {'en': 'teams and rotations', 'zh-tw': '配隊與出招順序', 'ja': '編成とスキル回し', 'ko': '파티와 스킬 순서'},
}
# Guide pages on a topic other than one operator (a source's `subject`), after the operators' pages:
# the name that the page title and the index use, the words of its description, its other names.
TOPIC_PAGES = {
    'beginner': dict(name={'en': 'Beginner', 'zh-tw': '新手', 'ja': '初心者', 'ko': '초보자', 'zh-cn': '新手'},
                     about={'en': 'for new players', 'zh-tw': '對新手', 'ja': '初心者', 'ko': '초보자'},
                     aliases=['新手攻略', '入坑攻略', 'Endfield beginner guide']),
    'aic': dict(name={'en': 'AIC', 'zh-tw': '集成工業', 'ja': '集成工業', 'ko': '통합 공업', 'zh-cn': '集成工业'},
                about={'en': 'on the AIC', 'zh-tw': '對集成工業', 'ja': '集成工業', 'ko': '통합 공업'},
                aliases=['基建攻略', '基建']),
    'bosses': dict(name={'en': 'Boss fight', 'zh-tw': 'Boss 戰', 'ja': 'ボス戦', 'ko': '보스전', 'zh-cn': 'Boss 战'},
                   about={'en': 'on boss fights', 'zh-tw': '對 Boss 戰', 'ja': 'ボス戦', 'ko': '보스전'},
                   aliases=['Boss 打法', 'Boss 攻略', '影拓丰碑攻略', '影拓豐碑攻略', 'Umbral Monument guide']),
}
# Words of a topic page's description, for the parts (h2) the page has.
PART_WORD = {
    'pull': {'en': 'pulls', 'zh-tw': '抽取', 'ja': '入手', 'ko': '획득'},
    'build': {'en': 'progression', 'zh-tw': '養成', 'ja': '育成', 'ko': '육성'},
    'gear': DESC_TOPIC['gear'], 'teams': DESC_TOPIC['teams'],
    'play': {'en': 'play', 'zh-tw': '操作', 'ja': '操作', 'ko': '조작'},
    'aic': {'en': 'production, power and trade', 'zh-tw': '生產、電力與交易', 'ja': '生産・電力・取引', 'ko': '생산, 전력, 거래'},
    'routes': {'en': 'ziplines and mining routes', 'zh-tw': '滑索與拉礦路線', 'ja': 'ジップラインと採掘ルート', 'ko': '집라인과 채굴 경로'},
}
VERSION_WORD = {'en': 'Version {v}', 'zh-tw': '{v} 版', 'ja': 'バージョン {v}', 'ko': '{v} 버전'}
DATES = {'en': ('{a}', '{a} to {b}'), 'zh-tw': ('{a}', '{a} 至 {b}'), 'ja': ('{a}', '{a}〜{b}'), 'ko': ('{a}', '{a}~{b}')}
# Title and aliases name the same set of strings in every language: every language's title plus these.
INDEX_ALIASES = ['社群攻略', 'Endfield guides', '終末地攻略', '终末地攻略']
CREATORS = {  # creators' names as their channels write them; zh-tw converts the characters only
    '让你爱上学习': {'zh-tw': '讓你愛上學習'},
    '帝江攻略组': {'zh-tw': '帝江攻略組'},
    '终末协约攻略组': {'zh-tw': '終末協約攻略組'},
    '春风满马': {'zh-tw': '春風滿馬'},
    '爱画画的暮雨': {'zh-tw': '愛畫畫的暮雨'},
}


# The default keys that open a guide page with a rotation, so that one page is enough to go from the
# order of skills to the keys. The facts are those of systems/controls.md, where every key and its
# sources are; a change there is made here too.
KEY_SOURCES = [  # how their addresses begin; address and title are read from the controls page's source list
    'https://github.com/rmxlinux/EndfieldData/',
    'https://game8.co/games/Arknights-Endfield/archives/538343',
    'https://volx.jp/arknights-endfield-keyboard-controller-setting/']
KEYS = {
    'en': dict(title='Default keys', device='Device', dodge='Dodge', switch='Switch to operator 1–4', click='left click', held='hold left click', tap='number key',
               long='hold number key', hold='hold {b}', evade='right click or Left Shift', dpad='{b} + D-pad left, up, right, down', action='Action', keys='Keys (PC)', how='When and how ({who})',
               notes=['The number is the operator\'s position in your own team, whatever order a guide names the members in. All four operators\' skills are cast without switching; before a basic attack or Final Strike by an operator who is not under control, switch with F1 to F4.',
                      'A battle skill needs enough SP. E works while an operator\'s portrait is lit in the middle of the screen. An ultimate needs full Ultimate Energy.',
                      'The Final Strike is the last hit of the basic attack sequence and has no key of its own.',
                      'A red circle around an enemy calls for any skill that deals damage, which interrupts it; dodge at the moment an attack lands ([Controls](/systems/controls/)).']),
    'zh-tw': dict(title='預設按鍵', device='裝置', dodge='閃避', switch='切換到 1 至 4 號幹員', click='滑鼠左鍵', held='按住滑鼠左鍵', tap='數字鍵',
                  long='長按數字鍵', hold='長按 {b}', evade='滑鼠右鍵或左 Shift', dpad='{b} + 方向鍵左、上、右、下', action='動作', keys='按鍵（PC）', how='時機與做法（{who}）',
                  notes=['數字是該幹員在你自己編隊中的位置，與攻略列出成員的先後無關。四名幹員的技能都不必切換就能施放；要用非主控幹員的普攻或重擊時，先用 F1 至 F4 切換。',
                         '戰技需要足夠的技力。畫面中央有幹員頭像亮起時才能按 E。終結技需要終結技能量已滿。',
                         '重擊是普通攻擊連段的最後一段，沒有專屬按鍵。',
                         '敵人身邊出現紅圈時，用任何會造成傷害的技能打斷；攻擊即將命中的瞬間閃避（[操作方法](/zh-tw/systems/controls/)）。']),
    'ja': dict(title='初期設定のキー', device='機器', dodge='回避', switch='オペレーター1〜4へ切り替え', click='左クリック', held='左クリック長押し', tap='数字キー',
               long='数字キー長押し', hold='{b}長押し', evade='右クリックまたは左Shift', dpad='{b} + 方向キー左、上、右、下', action='操作', keys='キー（PC）', how='タイミングとやり方（{who}）',
               notes=['数字は自分の編成内でのオペレーターの位置で、攻略がメンバーを挙げる順番とは関係がない。4人のスキルはどれも切り替えずに発動できる。操作していないオペレーターの通常攻撃や重攻撃を使うときは、先にF1〜F4で切り替える。',
                      '戦技には足りるだけのSPが必要。Eは画面中央でオペレーターの顔アイコンが光っている間に使える。必殺技には満タンの必殺チャージが必要。',
                      '重攻撃は通常攻撃の最終段で、専用のキーはない。',
                      '敵の周りに赤い円が出たら、ダメージを与えるスキルならどれでも中断できる。攻撃が当たる瞬間に回避する（[操作方法](/ja/systems/controls/)）。']),
    'ko': dict(title='기본 조작키', device='기기', dodge='회피', switch='1~4번 오퍼레이터로 전환', click='마우스 왼쪽 버튼', held='마우스 왼쪽 버튼 길게', tap='숫자 키',
               long='숫자 키 길게', hold='{b} 길게', evade='마우스 오른쪽 버튼 또는 왼쪽 Shift', dpad='{b} + 방향키 왼쪽, 위, 오른쪽, 아래', action='동작', keys='키(PC)', how='시점과 방법({who})',
               notes=['숫자는 자신의 팀 편성에서 오퍼레이터의 자리이며, 공략이 멤버를 적은 순서와는 관계없다. 네 명의 스킬은 모두 전환하지 않고 쓸 수 있다. 조작하지 않는 오퍼레이터의 일반 공격이나 강력한 일격이 필요하면 먼저 F1~F4로 전환한다.',
                      '배틀 스킬에는 충분한 스킬 게이지가 필요하다. E는 화면 가운데에 오퍼레이터의 초상화가 켜진 동안 쓸 수 있다. 궁극기에는 가득 찬 궁극기 에너지가 필요하다.',
                      '강력한 일격은 일반 공격 연속기의 마지막 타격이며 전용 키가 없다.',
                      '적 주위에 빨간 원이 나타나면 피해를 주는 어떤 스킬로든 끊을 수 있다. 공격이 맞는 순간에 회피한다([조작법](/ko/systems/controls/)).']),
}
HEAD_MAX = {'en': 62, 'zh-tw': 30, 'ja': 36, 'ko': 44}  # a longer variant goes into the table's first row
# So does one that praises the rotation (最簡單的循環): under the creator's name it is the creator's word, as a heading the site's.
PRAISE = re.compile('簡單|穩定|不背軸')


def key_section(lang):
    """The default keys of the actions a rotation names: one row per device."""
    k, join = KEYS[lang], '、' if lang in CJK else ', '
    up = lambda x: x[0].upper() + x[1:]
    rows = [['PC', up(k['held']), join.join('1234'), 'E', up(k['hold'].format(b=join.join('1234'))), up(k['evade']), join.join(['F1', 'F2', 'F3', 'F4'])]]
    for name, b, fire, combo, mod, evade in (('PlayStation', '□', '□△○✕', 'R1', 'L1', '○'), ('Xbox', 'X', 'XYBA', 'RB', 'LB', 'B')):
        rows.append([name, up(k['hold'].format(b=b)), f'{mod} + {join.join(fire)}', combo, f"{mod} + {k['hold'].format(b=join.join(fire))}", evade, k['dpad'].format(b=mod)])
    head = [k['device'], f"{SLOT['basic'][lang]}{'、' if lang in CJK else ', '}{FINAL[lang]}", SLOT['battle'][lang], SLOT['combo'][lang], SLOT['ultimate'][lang], k['dodge'], k['switch']]
    return [f"## {k['title']}", '', table(head, rows), *[f'- {x}' for x in k['notes']], '']


def key_sources(lang):
    """[(title, url)] of KEY_SOURCES as the controls page of that language lists them."""
    text = open(os.path.join(DOCS, PREFIX[lang] + 'systems', 'controls.md'), encoding='utf-8').read()
    found = [(json.loads(t), u) for t, u in re.findall(r'^  - title: (".+")\n    url: (\S+)$', text, re.M)]
    return [next(x for x in found if x[1].startswith(start)) for start in KEY_SOURCES]


def press(do, lang):
    """'一段战技>连携技' -> the default PC keys in order ('number key → E')."""
    k, out = KEYS[lang], []
    keys = {'basic': k['click'], 'final': k['held'], 'battle': k['tap'], 'combo': 'E', 'ultimate': k['long']}
    for w in do.split('>'):
        w, _, n = w.strip().partition('*')
        out.append(keys[ACT_WORDS[w][0]] + (f' ×{n}' if n else ''))
    text = T[lang]['then'].join(out)
    return text[0].upper() + text[1:]


# Korean particles that depend on whether the word before ends in a consonant: (after one, after a vowel).
KO_JOSA = {p: pair for pair in (('은', '는'), ('이', '가'), ('을', '를'), ('과', '와')) for p in pair}


def creator(name, lang):
    return CREATORS.get(name, {}).get(lang, name)


def die(msg):
    raise SystemExit(f'records/community: {msg}')


# ---------------------------------------------------------------- names

def norm(s):
    return re.sub(r'[\s·・.「」『』]', '', s)


def operator_order():
    order = []
    for line in open(os.path.join(DOCS, 'operators', 'index.md'), encoding='utf-8'):
        m = re.match(r'\| \[[^\]]+\]\(/operators/([a-z0-9-]+)/\)', line)
        if m and m.group(1) not in order:
            order.append(m.group(1))
    return order


def page_title(path):
    for line in open(path, encoding='utf-8'):
        if line.startswith('title: '):
            return line[7:].strip().strip('\'"')
    raise SystemExit(f'no title in {path}')


class Names:
    """The site's names of operators, weapons, gear sets, skills, talents and potentials."""

    def __init__(self):
        self.ops = {}
        for slug, op in bp.OPS.items():
            names = {lang: page_title(os.path.join(DOCS, PREFIX[lang] + 'operators', slug + '.md')) for lang in LANGS}
            names['zh-cn'] = op['name']['zh-CN']
            self.ops[slug] = names
        self.op_by = {}
        for slug, op in bp.OPS.items():
            for key in (slug, op['name']['en'], op['name']['zh-TW'], op['name']['zh-CN']):
                self.op_by[norm(key)] = slug
        alias = json.load(open(os.path.join(REC, 'names.json'), encoding='utf-8')) if os.path.exists(os.path.join(REC, 'names.json')) else {}
        for k, v in alias.get('operators', {}).items():
            self.op_by[norm(k)] = v
        self.weapons = self._table(bp.load('weapons.json'))
        self.gear = self._table(bp.load('gear-sets.json'))
        self.pieces = self._table(bp.load('gear-pieces.json')['pieces'])
        # Umbral Monument: each stage by id, named as its first mode without the difficulty numeral;
        # each enemy by its full name, and by the name without its epithet where every form shares it.
        mon = bp.load('monument.json')
        self.stages, self.stage_order = {}, []
        for series in mon['series']:
            for st in series['stages']:
                self.stages[st['id']] = {lang: re.sub(r'\s*[ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅩIVX]+$', '', st['modes'][0]['name'][REC_LANG[lang]]) for lang in LANGS}
                self.stage_order.append(st['id'])
        self.enemies, base = {}, {}
        for r in mon['names'].values():
            full = {lang: r[REC_LANG[lang]] for lang in LANGS}
            for key in (r['en'], r['zh-TW'], r['zh-CN']):
                self.enemies[norm(key)] = full
            short = {lang: re.sub(r'^[「\'][^」\']*[」\']\s*|[，,]\s*["“「][^"”」]*["”」]$', '', v).strip() for lang, v in full.items()}
            if short != full:
                base.setdefault(norm(re.sub(r'[，,].*$', '', r['zh-CN'])), []).append(short)
        for key, forms in base.items():
            if all(f == forms[0] for f in forms) and key not in self.enemies:
                self.enemies[key] = forms[0]

    @staticmethod
    def _table(rows):
        by = {}
        for r in rows:
            names = {lang: r['name'][REC_LANG[lang]] for lang in LANGS}
            for key in (r['name']['en'], r['name']['zh-TW'], r['name']['zh-CN']):
                by[norm(key)] = names
        return by

    def op(self, name):
        slug = self.op_by.get(norm(name))
        if not slug:
            die(f'unknown operator {name!r}')
        return slug

    def weapon(self, name):
        n = self.weapons.get(norm(name))
        if not n:
            die(f'unknown weapon {name!r}')
        return n

    def gearset(self, name):
        n = self.gear.get(norm(re.sub(r'套$', '', name)))
        if not n:
            die(f'unknown gear set {name!r}')
        return n

    def piece(self, name):
        n = self.pieces.get(norm(name))
        if not n:
            die(f'unknown gear piece {name!r}')
        return n

    def enemy(self, name):
        n = self.enemies.get(norm(name))
        if not n:
            die(f'unknown enemy {name!r}')
        return n

    def stage(self, sid):
        if sid not in self.stages:
            die(f'unknown Umbral Monument stage {sid!r} (an id of records/monument.json)')
        return self.stages[sid]

    def part(self, slug, kind, key):
        """A skill (kind 'skill', key basic|battle|combo|ultimate), talent (1, 2) or potential (1-5) of an operator."""
        op = bp.OPS[slug]
        if kind == 'skill':
            hit = [s for s in op['skills'] if s['kind'] == key]
        elif kind == 'talent':
            hit = op['talents'][int(key) - 1:int(key)] if str(key).isdigit() else []
        else:
            hit = [p for p in op['potentials'] if str(p['level']) == str(key)]
        if not hit:
            die(f'{slug} has no {kind} {key!r}')
        return {lang: hit[0]['name'][REC_LANG[lang]] for lang in LANGS}


# ---------------------------------------------------------------- claims

def check_langs(c, key):
    if key in c and set(c[key]) != TEXT_LANGS:
        die(f"{key} needs exactly {sorted(TEXT_LANGS)} (zh-cn comes from scripts/to-zh-cn.py): {json.dumps(c, ensure_ascii=False)[:120]}")


def validate(claims, sources, names, fill, acts):
    for c in claims:
        if c.get('source') not in sources:
            die(f"unknown source {c.get('source')!r}")
        if sum(k in c for k in ('at', 'floor', 'reply')) != 1:
            die(f'a claim needs one of at, floor, reply: {json.dumps(c, ensure_ascii=False)[:120]}')
        if 'at' in c and not isinstance(c['at'], int):
            die(f"at is a whole number of seconds: {c['at']!r}")
        if 'floor' in c and not (isinstance(c['floor'], int) and c['floor'] >= 0):
            die(f"floor is the number of the forum post's floor (0 for the opening post): {c['floor']!r}")
        if ('at' in c and sources[c['source']]['platform'] not in VIDEO) or ('floor' in c and sources[c['source']]['platform'] in VIDEO):
            die(f"at is for a video source, floor for a forum post: {json.dumps(c, ensure_ascii=False)[:120]}")
        if 'part' in c and not (isinstance(c['part'], int) and c['part'] >= 2 and 'at' in c):
            die(f"part is the number (2 or more) of the video part that `at` counts in: {c['part']!r}")
        kind = c.get('kind')
        if kind not in KINDS:
            die(f'unknown kind {kind!r}')
        for key in ('text', 'value', 'cond', 'note', 'variant', 'label'):
            if c.get(key) is not None:
                check_langs(c, key)
        keys = {t['key'] for t in claims if t['kind'] == 'team' and t['source'] == c['source']}
        if kind == 'team':
            if not c.get('key'):
                die('a team needs a key (the creator\'s name for it, or "@<its at>")')
            c['slugs'] = [[names.op(n) for n in slot] for slot in c['members']]
            if 'stage' in c:
                names.stage(c['stage'])
        elif kind == 'build':
            c['slug'] = names.op(c['operator'])
            for w in c.get('weapons', []):
                names.weapon(w)
            for g in c.get('gear', []):
                names.gearset(g)
            if c.get('team') not in keys:
                die(f"build of {c['operator']}: {c.get('team')!r} names no team of {c['source']}")
        elif kind == 'gain':
            item = c.get('item', {})
            if 'potential' in item:
                names.part(sources[c['source']]['subject'], 'potential', item['potential'])
            elif 'weapon' in item:
                names.weapon(item['weapon'])
            elif 'gear' in item:
                names.gearset(item['gear'])
            else:
                die(f'a gain needs an item (potential, weapon or gear): {c}')
        elif kind == 'rotation':
            if c.get('team') not in keys:
                die(f"rotation: {c.get('team')!r} names no team of {c['source']}")
            for st in c['steps']:
                if st.get('who') is not None:
                    names.op(st['who'])
                if not st.get('do') and 'note' not in st:
                    die(f'a step needs do or note: {st}')
                if any(w.strip().partition('*')[0] not in ACT_WORDS for w in st.get('press', '战技').split('>')):
                    die(f'unknown action in press: {st}')
                if 'note' in st and set(st['note']) != TEXT_LANGS:
                    die(f'a step note needs {sorted(TEXT_LANGS)}: {st}')
        if kind in ('reason', 'tip'):
            topic = c.get('topic', '')
            if topic.startswith('stage:'):
                names.stage(topic[6:])
            elif topic not in TOPICS and not (topic.startswith('team:') and topic[5:] in keys):
                die(f'unknown topic {topic!r} (one of {TOPICS}, team:<key of a team of the source> or stage:<id>)')
        if kind in ('pull', 'reason', 'tip') and 'text' not in c:
            die(f'{kind} needs text')
        for lang in LANGS:  # every placeholder and every action resolves in every language
            for key in ('text', 'value', 'cond', 'note', 'variant', 'label'):
                if c.get(key):
                    fill(c[key][lang], lang)
            for st in c.get('steps', []):
                if st.get('do'):
                    acts(st['do'], lang)
                if 'note' in st:
                    fill(st['note'][lang], lang)


# ---------------------------------------------------------------- pages

def yaml_str(s):
    return json.dumps(s, ensure_ascii=False)


def table(head, rows):
    out = ['| ' + ' | '.join(head) + ' |', '| ' + ' | '.join('---' for _ in head) + ' |']
    out += ['| ' + ' | '.join(str(x).replace('|', '／').replace('\n', ' ') for x in r) + ' |' for r in rows]
    return '\n'.join(out) + '\n'


def main():
    sources = {s['id']: s for s in json.load(open(os.path.join(REC, 'sources.json'), encoding='utf-8'))['sources']}
    path = os.path.join(REC, 'claims.json')
    claims = json.load(open(path, encoding='utf-8'))['claims'] if os.path.exists(path) else []
    check = sys.argv[1:2] == ['--check']
    if check:
        if len(sys.argv) != 3:
            raise SystemExit('usage: build_community.py --check <claims.json>')
        data = json.load(open(sys.argv[2], encoding='utf-8'))
        claims = data['claims'] if isinstance(data, dict) else data
    names = Names()
    order = operator_order()

    def fill(text, lang):
        """{op:X}, {weapon:X}, {gear:X}, {skill:<operator>:<slot>}, {talent:<operator>:<n>},
        {potential:<operator>:<n>}, {piece:X} (a single gear piece), {enemy:X} and {stage:<id>} in a
        claim's sentence -> that name in the page's language."""
        def one(m):
            kind, arg = m.group(1), m.group(2)
            if kind == 'op':
                return names.ops[names.op(arg)][lang]
            if kind == 'weapon':
                return names.weapon(arg)[lang]
            if kind == 'gear':
                return names.gearset(arg)[lang]
            if kind == 'piece':
                return names.piece(arg)[lang]
            if kind == 'enemy':
                return names.enemy(arg)[lang]
            if kind == 'stage':
                return names.stage(arg)[lang]
            who, _, key = arg.rpartition(':')
            if not who:
                die(f'{{{kind}:…}} needs <operator>:<key>: {arg!r}')
            return names.part(names.op(who), kind, key)[lang]
        if lang == 'ko':  # a particle right after a name follows the Korean name's last syllable
            def josa(m):
                name = one(m)
                p = m.group(3)
                last = name.rstrip(')）]」』\'" ')[-1:]
                if not ('가' <= last <= '힣'):
                    return name + p
                jong = (ord(last) - 0xAC00) % 28
                if p in ('로', '으로'):
                    return name + ('로' if jong in (0, 8) else '으로')  # 8: ㄹ
                pair = KO_JOSA[p]
                return name + (pair[0] if jong else pair[1])
            text = re.sub(r'\{(op|weapon|gear|piece|enemy|stage|skill|talent|potential):([^}]+)\}(은|는|이|가|을|를|과|와|으로|로)(?![가-힣])', josa, text)
        out = re.sub(r'\{(op|weapon|gear|piece|enemy|stage|skill|talent|potential):([^}]+)\}', one, text)
        if re.search(r'[{}]', out):
            die(f'a brace left in {text!r}')
        return out

    def acts(do, lang):
        """'一段战技>二段战技>连携技' -> the actions in order, in the page's language."""
        out = []
        for w in do.split('>'):
            w = w.strip()
            m = re.fullmatch(r'(.+?)\*(\d+)', w)
            w, n = (m.group(1), m.group(2)) if m else (w, '')
            if w not in ACT_WORDS:
                die(f'unknown action {w!r} (one of {sorted(ACT_WORDS)})')
            slot, move = ACT_WORDS[w]
            label = FINAL[lang] if slot == 'final' else SLOT[slot][lang]
            if move:
                label = MOVE[lang].format(slot=label, n=move)
            out.append(label + (f' ×{n}' if n else ''))
        return T[lang]['then'].join(out)

    validate(claims, sources, names, fill, acts)
    if check:
        print(f'claims valid: {len(claims)} in {sys.argv[2]}')
        return

    def vkey(c):
        return tuple(int(x) for x in sources[c['source']]['version'].split('.'))

    def newest(cs):
        top = max(map(vkey, cs), default=None)
        return [c for c in cs if vkey(c) == top]

    for x in sources.values():
        if x['subject'] not in order and x['subject'] not in TOPIC_PAGES:
            die(f"{x['id']}: subject {x['subject']!r} is neither an operator nor one of {sorted(TOPIC_PAGES)}")
    rank = order + list(TOPIC_PAGES)
    subjects = [s for s in rank if any(sources[c['source']]['subject'] == s for c in claims)]

    def subj_names(subj):
        return TOPIC_PAGES[subj]['name'] if subj in TOPIC_PAGES else names.ops[subj]
    guide_pages = []
    shown_srcs = {}
    for lang in LANGS:
        t, p = T[lang], PREFIX[lang]

        def who(s):
            return t['sep'].join([creator(s['creator'], lang)] + [creator(x, lang) for x in s.get('with', [])])

        def link_op(slug):
            return f'[{names.ops[slug][lang]}](/{p}operators/{slug}/)'

        def link_subj(slug):
            if slug in TOPIC_PAGES:
                return f"[{t['title'].format(name=TOPIC_PAGES[slug]['name'][lang])}](/{p}community/{slug}/)"
            return link_op(slug)

        def paren(a, b):
            return t['paren'].format(a=a, b=b)

        def platforms(srcs):
            ps = sorted({x['platform'] for x in srcs}, key=lambda x: (x not in VIDEO, x))
            return ' and '.join(ps) if lang == 'en' and len(ps) == 2 else t['sep'].join(ps)

        def applies(srcs):
            vs = sorted({s['version'] for s in srcs}, key=lambda v: tuple(map(int, v.split('.'))))
            dates = sorted(s['published'] for s in srcs)
            one, two = DATES[lang]
            return t['applies'].format(
                versions=t['sep'].join(VERSION_WORD[lang].format(v=v) for v in vs),
                server=t['sep'].join(t[x] for x in sorted({s['server'] for s in srcs})),
                n=len(srcs), s='' if len(srcs) == 1 else 's', platforms=platforms(srcs),
                creators=t['sep'].join(dict.fromkeys(creator(x, lang) for s in srcs for x in [s['creator']] + s.get('with', []))),
                dates=(one.format(a=dates[0]) if dates[0] == dates[-1] else two.format(a=dates[0], b=dates[-1])),
                read=t['sep'].join(sorted({s['read'] for s in srcs})))

        def front(title, desc, appl, caveat, srcs, aliases, facts=()):
            fm = ['---', f'title: {yaml_str(title)}', f'description: {yaml_str(desc)}', 'aliases:']
            fm += [f'  - {yaml_str(a)}' for a in aliases if a != title]
            fm += [f'appliesTo: {yaml_str(appl)}', f"lastVerified: {max(s['read'] for s in srcs)}", f'caveat: {yaml_str(caveat)}', 'sources:']
            for s in srcs:
                fm += [f"  - title: {yaml_str(t['src_title'].format(title=s['title'], platform=s['platform'], creator=who(s), date=s['published']))}", f"    url: {s['url']}"]
                if s.get('mirror'):
                    mi = s['mirror']
                    fm += [f"  - title: {yaml_str(t['src_title'].format(title=mi['title'], platform=mi['platform'], creator=who(s), date=mi['published']))}", f"    url: {mi['url']}"]
            for name_, url in facts:
                fm += [f'  - title: {yaml_str(name_)}', f'    url: {url}']
            return fm + ['---', '']

        def write(rel, fm, body):
            out = os.path.join(DOCS, p + 'community', rel)
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, 'w', encoding='utf-8').write('\n'.join(fm + [body.rstrip('\n'), '']))

        for subj in subjects:
            cs = newest([c for c in claims if sources[c['source']]['subject'] == subj])
            srcs = sorted({c['source']: sources[c['source']] for c in cs}.values(), key=lambda s: s['published'], reverse=True)

            def rotation(c, src):
                """One rotation: its heading and a table with a row per step: the operator, the action, the default PC keys, when and how."""
                k = KEYS[lang]
                name = fill(c['variant'][lang], lang) if c.get('variant') else t['rotation']
                lead, name = (name, t['rotation']) if len(name) > HEAD_MAX[lang] or (c.get('variant') and PRAISE.search(c['variant']['zh-tw'])) else ('', name)
                rows = [[t['note'], '', '', '', lead]] if lead else []
                rows += [[i, names.ops[names.op(st['who'])][lang] if st.get('who') else '', acts(st['do'], lang) if st.get('do') else '',
                          press(st.get('press') or st['do'], lang) if st.get('press') or st.get('do') else '', fill(st['note'][lang], lang) if 'note' in st else '']
                         for i, st in enumerate(c['steps'], 1)]
                if c.get('note'):
                    rows.append([t['note'], '', '', '', fill(c['note'][lang], lang)])
                return [f'#### {name[0].upper() + name[1:]}', '', table(['', t['operator'], k['action'], k['keys'], k['how'].format(who=src)], rows)]

            def text(c):
                return fill(c['text'][lang], lang)

            def label(c):
                return {'reason': t['reason'], 'tip': t['tip'], 'pull': t['tip']}[c['kind']]

            def item_label(item):
                if 'potential' in item:
                    n = item['potential']
                    return paren(t['potential'].format(n=n), names.part(subj, 'potential', n)[lang])
                if 'weapon' in item:
                    return names.weapon(item['weapon'])[lang]
                return names.gearset(item['gear'])[lang]

            def at(c):
                # `part`: the claim rests on that part of a multi-part video (second `at` within it),
                # so it sorts after the first part.
                # A claim from a comment (`reply`) comes after those from the video.
                # A claim from a forum post sorts by its floor.
                return (1 if 'reply' in c else 0, c.get('part', 1), c.get('at', c.get('floor', 0)))

            # Each part of a page (h2) holds every guide's advice on it, newest guide first; a guide's
            # first table in a part links it (../COMMUNITY.md: each section links each source once).
            def part_pull(s, mine, head):
                out = []
                pulls = sorted([c for c in mine if c['kind'] == 'pull'], key=at)
                pgains = sorted([c for c in mine if c['kind'] == 'gain' and 'potential' in c['item']], key=lambda c: c['item']['potential'])
                if pulls:
                    out += [table([t['advice'].format(who=head())], [[text(c)] for c in pulls])]
                if pgains:
                    out += [table([t['item'], t['gain'].format(who=head()), t['cond']],
                                  [[item_label(c['item']), fill(c['value'][lang], lang), fill(c['cond'][lang], lang) if c.get('cond') else '—'] for c in pgains])]
                return out

            def part_tips(topic):
                def part(s, mine, head):
                    rows = sorted([c for c in mine if c.get('topic') == topic], key=at)
                    return [table(['', head()], [[label(c), text(c)] for c in rows])] if rows else []
                return part

            def part_gear(s, mine, head):
                out = []
                ggains = sorted([c for c in mine if c['kind'] == 'gain' and 'potential' not in c['item']], key=at)
                gtips = sorted([c for c in mine if c.get('topic') == 'gear'], key=at)
                if ggains:
                    out += [table([t['item'], t['gain'].format(who=head()), t['cond']],
                                  [[item_label(c['item']), fill(c['value'][lang], lang), fill(c['cond'][lang], lang) if c.get('cond') else '—'] for c in ggains])]
                if gtips:
                    out += [table(['', head()], [[label(c), text(c)] for c in gtips])]
                return out

            def part_teams(s, mine, head, stage=None):
                # Teams and rotations, in the order of the guide's own team list; a stage's part holds
                # the teams for that stage, and this part the rest. The advice that names no team
                # (topic `teams` or the stage) is a phase of its own, before every guide's teams: after a
                # team's heading (h3) it would read as advice on that team.
                out = []
                for tm in sorted([c for c in mine if c['kind'] == 'team' and c.get('stage') == stage], key=at):
                    key = tm['key']
                    rows = [[t['members'], ' + '.join(t['or_'].join(link_op(x) for x in slot) for slot in tm['slugs'])]]
                    if tm.get('note'):
                        rows.append([t['note'], fill(tm['note'][lang], lang)])
                    turns = sorted([c for c in mine if c.get('team') == key and c['kind'] == 'rotation'], key=at)
                    rest = [[label(c), text(c)] for c in sorted([c for c in mine if c.get('topic') == 'team:' + key], key=at)]
                    heading = fill(tm['label'][lang], lang) if tm.get('label') else t['sep'].join(names.ops[x[0]][lang] for x in tm['slugs'])
                    out += [f'### {heading}', '', table(['', head()], rows if turns else rows + rest)]
                    for c in turns:
                        out += rotation(c, head())
                    if turns and rest:
                        out += [table(['', head()], rest)]
                    builds = sorted([c for c in mine if c['kind'] == 'build' and c['team'] == key], key=lambda c: (tm['slugs'].index(next(sl for sl in tm['slugs'] if c['slug'] in sl)) if any(c['slug'] in sl for sl in tm['slugs']) else 99, at(c)))
                    if builds:
                        note = any(c.get('note') for c in builds)
                        brows = [[names.ops[c['slug']][lang], t['or_'].join(names.weapon(w)[lang] for w in c.get('weapons', [])) or '—',
                                  t['or_'].join(names.gearset(g)[lang] for g in c.get('gear', [])) or '—']
                                 + ([fill(c['note'][lang], lang) if c.get('note') else ''] if note else []) for c in builds]
                        out += [table([t['operator'], t['weapon'].format(who=head()), t['gearset']] + ([t['note']] if note else []), brows)]
                return out

            stages = {c['topic'][6:] for c in cs if c.get('topic', '').startswith('stage:')} | {c['stage'] for c in cs if c['kind'] == 'team' and 'stage' in c}
            parts = [('pull', part_pull), ('build', part_tips('build')), ('gear', part_gear)]
            parts += [('stage:' + x, part_tips('stage:' + x), lambda s, mine, head, x=x: part_teams(s, mine, head, x)) for x in names.stage_order if x in stages]
            parts += [('teams', part_tips('teams'), part_teams)] + [(k, part_tips(k)) for k in TOPICS if k not in ('build', 'gear', 'teams')]

            def heading(k):
                return names.stage(k[6:])[lang] if k.startswith('stage:') else t[k]
            body = []
            for key, *phases in parts:
                got, linked = [], set()
                for phase in phases:
                    for s in srcs:
                        def head(s=s, linked=linked):
                            """The source's name for a table header: a link the first time in a part (h2)."""
                            if s['id'] in linked:
                                return who(s)
                            linked.add(s['id'])
                            return f"[{who(s)}]({s['url']})"
                        got += phase(s, [c for c in cs if c['source'] == s['id']], head)
                if got:
                    body += [f"## {heading(key)}", ''] + got
            name = subj_names(subj)[lang]
            titles = [T[x]['title'].format(name=subj_names(subj)[x]) for x in LANGS] + [T['zh-tw']['title'].format(name=subj_names(subj)['zh-cn'])]
            if subj in TOPIC_PAGES:
                titles += TOPIC_PAGES[subj]['aliases']
                shown = [k for k, *_ in parts if any(ln == f"## {heading(k)}" for ln in body)]
                desc = t['tdesc'].format(about=TOPIC_PAGES[subj]['about'][lang], platforms=platforms(srcs),
                                         topics=t['sep'].join(heading(k) if k.startswith('stage:') else PART_WORD[k][lang] for k in shown))
            topics = [k for k, hit in (
                ('potentials', any(c['kind'] == 'gain' and 'potential' in c['item'] for c in cs)),
                ('gear', any((c['kind'] == 'gain' and 'potential' not in c['item']) or c.get('topic') == 'gear' or c['kind'] == 'build' for c in cs)),
                ('teams', any(c['kind'] in ('team', 'rotation') or c.get('topic') == 'teams' for c in cs))) if hit]
            if subj not in TOPIC_PAGES:
                desc = t['desc'].format(name=name, platforms=platforms(srcs), topics=t['sep'].join(DESC_TOPIC[k][lang] for k in topics))
            facts = ()
            if any(c['kind'] == 'rotation' for c in cs):
                body, facts = key_section(lang) + body, key_sources(lang)
            fm = front(t['title'].format(name=name), desc, applies(srcs), t['caveat'], srcs, list(dict.fromkeys(titles)), facts)
            write(f'{subj}.md', fm, '\n'.join(body))
            for s in srcs:
                shown_srcs[s['id']] = s
            if subj not in guide_pages:
                guide_pages.append(subj)

        # ---- index: the guide pages in the operator list's order, then the sources shown
        srcs = sorted(shown_srcs.values(), key=lambda s: (rank.index(s['subject']), s['published']))
        rows = []
        for s in srcs:
            video = f"[{s['title']}]({s['url']})"
            if s.get('mirror'):
                video = paren(video, f"[{s['mirror']['platform']}]({s['mirror']['url']})")
            rows.append([who(s), video, s['published'], t[s['server']], VERSION_WORD[lang].format(v=s['version']), link_subj(s['subject'])])
        ops = [x for x in subjects if x not in TOPIC_PAGES]
        tops = [x for x in subjects if x in TOPIC_PAGES]
        body = [f"## {t['operators']}", '', *[f"- [{t['title'].format(name=names.ops[x][lang])}](/{p}community/{x}/)" for x in ops], '']
        if tops:
            body += [f"## {t['topics']}", '', *[f"- [{t['title'].format(name=TOPIC_PAGES[x]['name'][lang])}](/{p}community/{x}/)" for x in tops], '']
        body += [f"## {t['sources']}", '', table([t['creator'], t['video'], t['published'], t['server'], t['version'], t['subject_t' if tops else 'subject']], rows)]
        n, m = len(ops), len(tops)
        desc = t['idx_desc_t' if m else 'idx_desc'].format(n=n, s='' if n == 1 else 's', m=m, ms='' if m == 1 else 's',
                                                         v=len(srcs), vs='' if len(srcs) == 1 else 's', platforms=platforms(srcs))
        titles = [T[x]['section'] for x in LANGS] + INDEX_ALIASES
        fm = front(t['section'], desc, applies(srcs), t['idx_caveat'], srcs, list(dict.fromkeys(titles)))
        write('index.md', fm, '\n'.join(body))
    # The sidebar lists the guide pages after the index (astro.config.mjs reads this file).
    open(os.path.join(ROOT, 'src', 'community-guides.json'), 'w', encoding='utf-8').write(json.dumps(guide_pages) + '\n')
    print('community pages written:', len(LANGS), 'languages,', len(guide_pages), 'guide pages,', len(claims), 'claims')


if __name__ == '__main__':
    main()
