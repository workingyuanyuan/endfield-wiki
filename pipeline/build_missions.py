"""Write the main mission pages: one page per mission with its steps and the game's own text of
its dialogues and radio, and the index of the main missions, in all five languages.

Usage: python3 -I pipeline/build_missions.py
Reads records/missions/<mission>.json (pipeline/mission_extract.py) and writes
src/content/docs/<lang>/missions/. Simplified Chinese is written here from the game's
Simplified Chinese text: scripts/to-zh-cn.py leaves missions/ alone. Do not edit the pages
it writes.

The game's text is shown as the game gives it (owner decision, 2026-11-23); the only change is
Markdown escaping. The labels and sentences around it are ours.
"""
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_pages as bp  # noqa: E402
from build_story import EN, ZH, CN, JA, KO, LANGS, FOLDER, PRE, MAX_DESC, L, esc, quoted, inline  # noqa: E402

ROOT = bp.ROOT
DOCS = bp.DOCS
TODAY = '2026-12-10'
TERMS = json.load(open(os.path.join(ROOT, 'records', 'story', 'terms.json'), encoding='utf8'))
# The game's words for the index title (Main Mission, 主線任務) and the option label
# (I18nTextTable, the same id in every language); the English title is plural, as a list.
MAIN = {EN: 'Main missions', ZH: '主線任務', CN: '主线任务', JA: 'メイン任務', KO: '메인 임무'}
OPTION = {EN: 'Option', ZH: '選項', CN: '选项', JA: '選択肢', KO: '선택지'}
COLON = {EN: ': ', ZH: '：', CN: '：', JA: '：', KO: ': '}
# One index page per chapter: the list of every mission does not fit in the first 5,000
# characters of one page.
CHAPTER_SLUG = {0: 'prologue', 1: 'chapter-1', 2: 'chapter-2'}


def chapter_link(c, lang):
    return f"[{c['num'][lang]} {esc(c['name'][lang])}]({PRE[lang]}/missions/{CHAPTER_SLUG[c['n']]}/)"


def source_titles(lang, mid='', parts=()):
    return [
        L(lang, 'rmxlinux/EndfieldData, game tables (1.7, 2026-11-25)', 'rmxlinux/EndfieldData 遊戲資料表（1.7，2026-11-25）',
          'rmxlinux/EndfieldData 游戏资料表（1.7，2026-11-25）', 'rmxlinux/EndfieldData、ゲームデータテーブル（1.7、2026-11-25）',
          'rmxlinux/EndfieldData 게임 데이터 테이블(1.7, 2026-11-25)'),
        [L(lang, f'rmxlinux/EndfieldData, mission {i} (1.7)', f'rmxlinux/EndfieldData 任務 {i}（1.7）', f'rmxlinux/EndfieldData 任务 {i}（1.7）',
           f'rmxlinux/EndfieldData、任務 {i}（1.7）', f'rmxlinux/EndfieldData 임무 {i}(1.7)') for i in parts],
        L(lang, 'rmxlinux/EndfieldData, level scripts (1.7)', 'rmxlinux/EndfieldData 關卡腳本（1.7）', 'rmxlinux/EndfieldData 关卡脚本（1.7）',
          'rmxlinux/EndfieldData、レベルスクリプト（1.7）', 'rmxlinux/EndfieldData 레벨 스크립트(1.7)'),
        [L(lang, f'555me/beyondGameData, dialogue trees of {i} (build of 2026-11-25)', f'555me/beyondGameData {i} 對話樹（2026-11-25 版本）',
           f'555me/beyondGameData {i} 对话树（2026-11-25 版本）', f'555me/beyondGameData、{i} の会話ツリー（2026-11-25 ビルド）',
           f'555me/beyondGameData {i} 대화 트리(2026-11-25 빌드)') for i in parts],
        L(lang, 'BWIKI Endfield wiki, main missions (read 2026-11-25)', '終末地 BWIKI 主線任務（2026-11-25 讀取）', '终末地 BWIKI 主线任务（2026-11-25 读取）',
          'BWIKI エンドフィールド wiki、メイン任務（2026-11-25 閲覧）', 'BWIKI 엔드필드 위키, 메인 임무(2026-11-25 열람)'),
    ]


def caveat(lang):
    return L(lang, "Each language has the game's own text in that language; the editions do not always match line for line.",
             '各語言是遊戲各自的版本，句子不一定逐句對應。', '各语言是游戏各自的版本，句子不一定逐句对应。',
             '各言語のテキストはゲームのその言語版であり、文ごとに一致するとは限らない。',
             '각 언어의 텍스트는 게임의 해당 언어판이며, 문장 단위로 일치하지 않을 수 있다.')


def applies(lang):
    return L(lang, 'Arknights: Endfield, global service; text of game data 1.7 in English',
             '《明日方舟：終末地》國際版；遊戲資料 1.7 的繁體中文文字', '《明日方舟：终末地》；游戏资料 1.7 的简体中文文字',
             '『アークナイツ：エンドフィールド』グローバル版。ゲームデータ1.7の日本語テキスト',
             '《명일방주: 엔드필드》 글로벌 서비스. 게임 데이터 1.7의 한국어 텍스트')


def process_num(p, lang):
    """The game's number of a process; the prologue's process has none."""
    return f"{p['num'][lang]} " if p['num'] else ''


def process_label(rec, lang):
    return f"{rec['chapter']['num'][lang]} {process_num(rec['process'], lang)}".strip()


def endmin_form(lang, male):
    e = TERMS['endmin'][lang]
    if male:
        return L(lang, f'Male {e}', f'男性{e}', f'男性{e}', f'男性の{e}', f'남성 {e}')
    return L(lang, f'Female {e}', f'女性{e}', f'女性{e}', f'女性の{e}', f'여성 {e}')


def text_lines(it, lang, pad):
    """One line, or its two forms when the player characters' forms differ in this language. A
    text the game shows on screen (a note, a book) has its title where the speaker would be."""
    who = it.get('speaker') or it.get('title')
    who = f"**{inline(who[lang])}**" if who else ''
    male = it.get('male', {}).get(lang)
    if not male:
        return [f"{pad}- {who}{COLON[lang] if who else ''}{inline(it['text'][lang])}"]
    return [f'{pad}- {who}',
            f"{pad}  - *{endmin_form(lang, False)}*{COLON[lang]}{inline(it['text'][lang])}",
            f"{pad}  - *{endmin_form(lang, True)}*{COLON[lang]}{inline(male)}"]


def lines(items, lang, depth=0):
    pad = '  ' * depth
    out = []
    for it in items:
        if 'option' in it:
            many = len(it['option']) > 1
            for k, o in enumerate(it['option'], 1):
                label = f'{OPTION[lang]} {k}' if many else OPTION[lang]
                head = text_lines({'text': o['text'], **({'male': o['male']} if 'male' in o else {})}, lang, pad)
                head[0] = head[0].replace(f'{pad}- ', f'{pad}- *{label}*{COLON[lang]}', 1) if len(head) == 1 else f'{pad}- *{label}*'
                out += head
                out += lines(o['lines'], lang, depth + 1)
        elif 'branch' in it:
            for k, b in enumerate(it['branch'], 1):
                label = f"{pad}- *{L(lang, f'Branch {k}', f'分支 {k}', f'分支 {k}', f'分岐 {k}', f'분기 {k}')}*"
                # A branch without lines (it ends the dialogue) is shown as a dash.
                out.append(label if b else f'{label}{COLON[lang]}—')
                out += lines(b, lang, depth + 1)
        else:
            out += text_lines(it, lang, pad)
    return out


def dialogue_block(d, lang):
    head = L(lang, 'Radio', '通訊', '通讯', '通信', '통신') if d['kind'] == 'radio' else L(lang, 'Dialogue', '對話', '对话', '会話', '대화')
    # A label line, not a heading: it keeps two dialogues in a row apart without a heading level.
    return [f'*{head}*', ''] + lines(d['lines'], lang) + ['']


def mission_link(m, lang, have):
    name = esc(m['name'][lang])
    return f"[{name}]({PRE[lang]}/missions/{m['id']}/)" if m['id'] in have else name


def page(rec, lang, have):
    title = rec['name'][lang]
    pn = rec['process']['name'][lang]
    where = process_label(rec, lang)
    # The mission before it tells two missions of one process apart.
    before = rec['prev']['name'][lang] if rec['prev'] else ''
    # The answer line names the mission as its subject; the mission before it tells two missions
    # of one process apart. Too long with the process name: the number of the process says where.
    def describe(pn, after):
        pn_en, pn_cjk, pn_ko = (f' “{pn}”', f'「{pn}」', f' 「{pn}」') if pn else ('', '', '')
        t_en, t, t_ko = f'“{title}”', f'「{title}」', f'「{title}」' + bp.josa(title, bp.TOPIC)[len(title):]
        if not before:
            return L(lang, f'{t_en} is the first main mission of {where}{pn_en}.',
                     f'{t}是{where}{pn_cjk}的第一個主線任務。', f'{t}是{where}{pn_cjk}的第一个主线任务。',
                     f'{t}は{where}{pn_cjk}の最初のメイン任務だ。', f'{t_ko} {where}{pn_ko}의 첫 메인 임무다.')
        if not after:
            return L(lang, f'{t_en} is a main mission of {where}{pn_en}.', f'{t}是{where}{pn_cjk}的主線任務。',
                     f'{t}是{where}{pn_cjk}的主线任务。', f'{t}は{where}{pn_cjk}のメイン任務だ。',
                     f'{t_ko} {where}{pn_ko}의 메인 임무다.')
        return L(lang, f'{t_en} is a main mission of {where}{pn_en}, after “{before}”.',
                 f'{t}是{where}{pn_cjk}的主線任務，接在「{before}」之後。', f'{t}是{where}{pn_cjk}的主线任务，接在「{before}」之后。',
                 f'{t}は{where}{pn_cjk}のメイン任務で、「{before}」の次に当たる。',
                 f'{t_ko} {where}{pn_ko}의 메인 임무로, 「{before}」 다음이다.')
    # The longest that fits: with the process name and the mission before it, then without one.
    desc = next(d for d in (describe(pn, True), describe('', True), describe(pn, False), describe('', False))
                if len(d) <= MAX_DESC[lang])
    assert len(desc) <= MAX_DESC[lang], (rec['id'], lang, len(desc), desc)
    titles = {x: rec['name'][x] for x in LANGS}
    fm = ['---', f'title: {bp.quote(title)}', f'description: {bp.quote(desc)}', f'appliesTo: {bp.quote(applies(lang))}',
          f'caveat: {bp.quote(caveat(lang))}', f'lastVerified: {TODAY}', 'aliases:']
    fm += [f'  - {bp.quote(a)}' for a in bp.aliases_of(titles, title)]
    fm.append('sources:')
    src = rec['sources']
    tree_ids = [u.rsplit('/', 1)[1] for u in src['trees']]
    titles = source_titles(lang, parts=rec['parts'])
    trees = source_titles(lang, parts=tree_ids)[3]
    pairs = [(titles[0], src['tables']), *zip(titles[1], src['missions']), (titles[2], src['scripts']), *zip(trees, src['trees']),
             (titles[4], src['processes'])]
    for t, u in pairs:
        fm += [f'  - title: {bp.quote(t)}', f'    url: {u}']
    fm.append('---')

    k = lambda en, zh, cn, ja, ko: L(lang, en, zh, cn, ja, ko)  # noqa: E731
    none = '—'
    body = ['', k('| Chapter | Process | Previous mission | Next mission |', '| 章節 | 進度 | 上一個任務 | 下一個任務 |',
                  '| 章节 | 进程 | 上一个任务 | 下一个任务 |', '| 章 | プロセス | 前の任務 | 次の任務 |', '| 장 | 프로세스 | 이전 임무 | 다음 임무 |'),
            '| --- | --- | --- | --- |',
            f"| {chapter_link(rec['chapter'], lang)} | {process_num(rec['process'], lang)}{esc(pn)} | "
            f"{mission_link(rec['prev'], lang, have) if rec['prev'] else none} | {mission_link(rec['next'], lang, have) if rec['next'] else none} |"]
    if rec['description']:
        body += ['', '## ' + k('Description', '任務說明', '任务说明', '任務説明', '임무 설명'), '', quoted(rec['description'][lang])]
    body += ['', '## ' + k('Steps', '任務步驟', '任务步骤', '任務の手順', '임무 단계'), '']
    for n, s in enumerate(rec['steps'], 1):
        body.append(f"{n}. " + k(' / ', '／', '／', '／', ' / ').join(inline(o[lang]) for o in s['objectives']))
    body += ['', '## ' + k('Story', '劇情', '剧情', 'ストーリー', '스토리'), '']
    for s in rec['steps']:
        if not s['dialogues']:
            continue
        body += ['### ' + k(' / ', '／', '／', '／', ' / ').join(inline(o[lang]) for o in s['objectives']), '']
        for g in s['dialogues']:
            for d in g['items']:
                body += dialogue_block(d, lang)
    if rec['other']:
        body += ['### ' + k('Other dialogue and radio', '其他對話與通訊', '其他对话与通讯', 'その他の会話と通信', '기타 대화와 통신'), '']
        for g in rec['other']:
            for d in g['items']:
                body += dialogue_block(d, lang)
    return '\n'.join(fm + body).rstrip('\n') + '\n'


def front(title, desc, lang, recs, names):
    fm = ['---', f'title: {bp.quote(title)}', f'description: {bp.quote(desc)}', f'appliesTo: {bp.quote(applies(lang))}',
          f'caveat: {bp.quote(caveat(lang))}', f'lastVerified: {TODAY}', 'aliases:']
    fm += [f'  - {bp.quote(a)}' for a in bp.aliases_of(names, title)]
    titles = source_titles(lang)
    fm += ['sources:', f'  - title: {bp.quote(titles[0])}', f"    url: {recs[0]['sources']['tables']}",
           f'  - title: {bp.quote(titles[4])}', f"    url: {recs[0]['sources']['processes']}", '---']
    return fm


def index_page(order, recs, lang):
    """The chapters and processes of the main story, with the number of missions in each."""
    k = lambda en, zh, cn, ja, ko: L(lang, en, zh, cn, ja, ko)  # noqa: E731
    n = sum(len(p['missions']) for p in order)
    first, last = order[0]['chapter']['num'][lang], order[-1]['chapter']['num'][lang]
    desc = k(f'The {n} main missions of Arknights: Endfield, {first} to {last}.', f'《明日方舟：終末地》{first}至{last}的 {n} 個主線任務。',
             f'《明日方舟：终末地》{first}至{last}的 {n} 个主线任务。', f'『アークナイツ：エンドフィールド』{first}から{last}までのメイン任務{n}件。',
             f'《명일방주: 엔드필드》 {first}부터 {last}까지의 메인 임무 {n}개.')
    assert len(desc) <= MAX_DESC[lang], (lang, len(desc), desc)
    body = ['', k('| Chapter | Process | Missions |', '| 章節 | 進度 | 任務數 |', '| 章节 | 进程 | 任务数 |', '| 章 | プロセス | 任務数 |', '| 장 | 프로세스 | 임무 수 |'),
            '| --- | --- | --- |']
    for p in order:
        body.append(f"| {chapter_link(p['chapter'], lang)} | {process_num(p['process'], lang)}{esc(p['process']['name'][lang])} | {len(p['missions'])} |")
    return '\n'.join(front(MAIN[lang], desc, lang, recs, MAIN) + body) + '\n'


def chapter_page(order, recs, lang, chap):
    """The missions of one chapter: one row per process, with its missions in order."""
    k = lambda en, zh, cn, ja, ko: L(lang, en, zh, cn, ja, ko)  # noqa: E731
    procs = [p for p in order if p['chapter']['n'] == chap]
    c = procs[0]['chapter']
    names = {x: f"{c['num'][x]} {c['name'][x]}" for x in LANGS}
    n, np = sum(len(p['missions']) for p in procs), len(procs)
    cn_, name = c['num'][lang], c['name'][lang]
    desc = k(f'The {n} main missions of Arknights: Endfield in {cn_} “{name}”, in {np} process{"es" if np > 1 else ""}.',
             f'《明日方舟：終末地》{cn_}「{name}」的 {n} 個主線任務，分為 {np} 個進度。',
             f'《明日方舟：终末地》{cn_}「{name}」的 {n} 个主线任务，分为 {np} 个进程。',
             f'『アークナイツ：エンドフィールド』{cn_}「{name}」のメイン任務{n}件、{np}プロセス。',
             f'《명일방주: 엔드필드》 {cn_} 「{name}」의 메인 임무 {n}개, 프로세스 {np}개.')
    assert len(desc) <= MAX_DESC[lang], (lang, len(desc), desc)
    have = {r['id'] for r in recs}
    sep = k(', ', '、', '、', '、', ', ')
    body = ['', k('| Process | Missions |', '| 進度 | 任務 |', '| 进程 | 任务 |', '| プロセス | 任務 |', '| 프로세스 | 임무 |'), '| --- | --- |']
    for p in procs:
        body.append(f"| {process_num(p['process'], lang)}{esc(p['process']['name'][lang])} | {sep.join(mission_link(m, lang, have) for m in p['missions'])} |")
    return '\n'.join(front(names[lang], desc, lang, recs, names) + body) + '\n'


def records():
    """The processes in the game's order (records/missions-order.json) and the mission records."""
    order = json.load(open(os.path.join(ROOT, 'records', 'missions-order.json'), encoding='utf8'))
    ids = [m['id'] for p in order for m in p['missions']]
    recs = {os.path.basename(p)[:-5]: json.load(open(p, encoding='utf8')) for p in glob.glob(os.path.join(ROOT, 'records', 'missions', '*.json'))}
    return order, [recs[i] for i in ids if i in recs]


def main():
    order, recs = records()
    have = {r['id'] for r in recs}
    for lang in LANGS:
        folder = os.path.join(DOCS, FOLDER[lang], 'missions')
        os.makedirs(folder, exist_ok=True)
        for old in glob.glob(os.path.join(folder, '*.md')):
            os.remove(old)
        for r in recs:
            open(os.path.join(folder, f"{r['id']}.md"), 'w', encoding='utf8').write(page(r, lang, have))
        open(os.path.join(folder, 'index.md'), 'w', encoding='utf8').write(index_page(order, recs, lang))
        for chap, slug in CHAPTER_SLUG.items():
            open(os.path.join(folder, f'{slug}.md'), 'w', encoding='utf8').write(chapter_page(order, recs, lang, chap))
    print(len(recs), 'mission pages, the index and', len(CHAPTER_SLUG), 'chapter pages, per language, in', ', '.join(LANGS))


if __name__ == '__main__':
    main()
