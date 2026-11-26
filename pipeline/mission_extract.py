"""Read the main missions from the game data and write records/missions/<mission>.json.

Usage: python3 -I pipeline/mission_extract.py [mission ...]
Without arguments it reads the missions of PROCESSES below. It also writes
records/missions-order.json: the chapters, processes and missions in the game's order.

Reads (none of it is committed):
- cache/third/ed/<ED>/: the text tables and mission/<mission>.json (Json/MissionRuntimeAsset) of
  github.com/rmxlinux/EndfieldData at ED;
- cache/third/ed-lsd/Json/: LevelScriptData and the mission parts of LevelData
  (<map>_lv_data_sub_e*) of the same commit (a sparse checkout);
- cache/third/bgd/<BGD>/json/mission/: the dialogue trees (Beyond.Gameplay.DialogTree) of
  github.com/555me/beyondGameData at BGD, a build of the same day as ED.

What the record holds, and what it rests on:
- steps: the mission's steps in the order of their predecessors (prevQuestIdList; ties by step
  number), each with the game's objective text. A mission that a step waits for (its completion
  condition names the mission) and that has the same name is part of the same mission for the
  player; its steps follow that step. Steps without objective text are left out, and
  a step whose text repeats the step before it is merged into it.
- where a dialogue goes: under a step only when the game data names that step for it: the
  step's completion condition names the dialogue, or the mission's action map plays it when the
  step changes state. A level script that plays several dialogues one after another keeps them
  together in that order, so a chain with one placed dialogue is placed whole. Every other
  dialogue a level script or an object of the level data plays goes to `other`, by the number
  of its first dialogue (owner decision, 2026-11-26). A tree that nothing in the data plays is
  left out and listed in `notPlayed`. No
  distance, position or numbering heuristic places a dialogue under a step.
- the lines of a dialogue: in the order of its dialogue tree. A choice keeps every option with
  the lines that follow it until the branches meet; a condition or a hand-in screen keeps both
  branches, unlabelled, because the tree does not say which branch is which. Cutscene nodes
  (timelines) are skipped: the public data has no order for the lines inside them (owner
  decision, 2026-11-26: cutscene text is left out). A dialogue made only of a cutscene is left out.
- the game's text, in each language's edition, with only the game's markup removed. A line with
  two forms for the two player characters ({F}…{M}…) keeps both where they differ.
"""
import glob
import json
import os
import re
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ED = 'd847759f71d4549aba4727b3b0ac1a1ad0e37742'
BGD = 'b25bfb5978b401ef002624d1d1188894e0fd7586'
TABLES = os.path.join(ROOT, 'cache', 'third', 'ed', ED)
JSON = os.path.join(ROOT, 'cache', 'third', 'ed-lsd', 'Json')
TREES = os.path.join(ROOT, 'cache', 'third', 'bgd', BGD, 'json', 'mission')
OUT = os.path.join(ROOT, 'records', 'missions')
LANGS = {'en': 'EN', 'zh-TW': 'TC', 'zh-CN': 'CN', 'ja': 'JP', 'ko': 'KR'}

# Chapters and processes of the main story, in the game's order. The names are the game's
# (TextTable chapter<n>_num / _name, ep_num<n>, ep<n>_name). Which missions a process holds is in
# the client's ChapterInfo assets, which neither repository carries; the lists below follow the
# mission list of BWIKI (wiki.biligame.com/zmd/主线任务, read 2026-11-25), matched to the ids by
# the game's mission names. The game data agrees where it shows the process panels
# (ShowChapterCompletedPanel main_e<ep>: effect 0 where a process starts, 1 where it ends): for
# example the script that plays dlg_e1m9_1 shows main_e2 with effect 0, and step e1m10_q#13
# shows it with effect 1. The prologue's process has no number in the game's text (no ep_num0).
# The numbers restart in each chapter (ep_num1 to ep_num8; there is no ep_num9).
PROCESSES = [
    {'chapter': 0, 'ep': 0, 'num': None, 'missions': ['e0m0', 'e0m2']},
    {'chapter': 1, 'ep': 1, 'num': 1, 'missions': [f'e1m{n}' for n in range(1, 9)]},
    {'chapter': 1, 'ep': 2, 'num': 2, 'missions': ['e1m9', 'e1m10']},
    {'chapter': 1, 'ep': 3, 'num': 3, 'missions': ['e2m1', 'e2m2', 'e2m3', 'e2m4', 'e2m5', 'e2m5d5', 'e2m6', 'e2m7', 'e2m8', 'e2m8d5']},
    {'chapter': 1, 'ep': 4, 'num': 4, 'missions': [f'e3m{n}' for n in range(1, 7)] + ['e4m1', 'e4m1d5']},
    {'chapter': 2, 'ep': 5, 'num': 1, 'missions': ['e5m1', 'e5m2', 'e5m3']},
    {'chapter': 2, 'ep': 6, 'num': 2, 'missions': [f'e6m{n}' for n in range(1, 6)]},
    {'chapter': 2, 'ep': 7, 'num': 3, 'missions': [f'e7m{n}' for n in range(1, 5)] + [f'c27m{n}' for n in range(1, 6)]},
    {'chapter': 2, 'ep': 8, 'num': 4, 'missions': [f'e8m{n}' for n in range(1, 6)]},
    {'chapter': 2, 'ep': 9, 'num': 5, 'missions': ['e9m1', 'e9m2', 'e9m4']},
    {'chapter': 2, 'ep': 10, 'num': 6, 'missions': [f'e10m{n}' for n in range(1, 5)]},
    {'chapter': 2, 'ep': 11, 'num': 7, 'missions': [f'e11m{n}' for n in range(1, 9)]},
    {'chapter': 2, 'ep': 12, 'num': 8, 'missions': [f'e12m{n}' for n in range(1, 6)]},
]

RUBY = re.compile(r'<p="[^"]*" padding=0>(.*?)</p>')
TAG = re.compile(r'</?(?:color|size|b|i|u)(?:=[^>]*)?>|<@[\w.]+>|</>|<entry=[^>]*>')
IMAGE = re.compile(r'<image="[^"]*">')


def load(path):
    return json.load(open(path, encoding='utf8'))


def table(name):
    return load(os.path.join(TABLES, name + '.json'))


TEXT = {lang: table('I18nTextTable_' + code) for lang, code in LANGS.items()}
TT = table('TextTable')
DIALOG = table('DialogTextTable')
OPTION = table('DialogOptionTable')
RADIO = table('RadioTable')
TEXT2D = table('Dialog2DTextTable')


def clean(s):
    s = RUBY.sub(r'\1', s)
    s = TAG.sub('', s)
    s = IMAGE.sub('', s)
    return s.replace('\r\n', '\n').strip()


def by_id(tid):
    out = {lang: clean(TEXT[lang].get(str(tid), '')) for lang in LANGS}
    missing = [lang for lang, v in out.items() if not v]
    assert not missing, (tid, missing)
    return out


def by_key(key):
    return by_id(TT[key]['id'])


def gendered(texts):
    """{'text': common or female form, 'male': {lang: male form} where it differs}."""
    text, male = {}, {}
    for lang, s in texts.items():
        assert '{player}' not in s, s
        if s.startswith('{F}') and '{M}' in s:
            f, m = s[3:].split('{M}', 1)
            f, m = f.strip(), m.strip()
            text[lang] = f
            if m != f:
                male[lang] = m
        else:
            assert '{F}' not in s and '{M}' not in s, s
            text[lang] = s
    return {'text': text, **({'male': male} if male else {})}


def kind(node):
    return node['$type'].split('.')[-1].replace('DialogTree', '').replace('Node', '')


# Node kinds that carry staging only (actors, camera, light, the summary for the log); the
# walk does not follow them.
EX = {'ExActor', 'ExCamera', 'ExLight', 'ExSummary'}
KNOWN = EX | {'Trunk', 'Option', 'If', 'Branch', 'OpenUI', 'Cinematic', 'DialogTransition', 'Finish', 'Dialog', '2DContent'}
# Dialogues that another dialogue plays inside itself (a Dialog node); they are shown there.
NESTED = set()
# Lines of a tree that its entry does not reach, by dialogue: they are left out.
DETACHED = {}


def tree_lines(dialog_id):
    """The lines of one dialogue in the order of its tree, or None when it has no tree."""
    path = os.path.join(TREES, dialog_id.split('_')[1], dialog_id + '.json')
    if not os.path.exists(path):
        return None, 0
    tree = load(path)
    nodes = {n['$id']: n for n in tree['nodes'] if '$id' in n}
    unknown = {kind(n) for n in nodes.values()} - KNOWN
    assert not unknown, (dialog_id, unknown)
    outs = defaultdict(list)
    ins = defaultdict(int)
    for c in tree['connections']:
        s, t = c['_sourceNode']['$ref'], c['_targetNode']['$ref']
        if s not in nodes or t not in nodes or kind(nodes[s]) in EX or kind(nodes[t]) in EX:
            continue
        outs[s].append(t)
        ins[t] += 1
    starts = [i for i, n in nodes.items() if kind(n) not in EX and not ins[i] and (outs[i] or kind(n) == 'Trunk')]
    cinematic = [0]

    def reach(start):
        seen, order, queue = set(), [], [start]
        while queue:
            cur = queue.pop(0)
            if cur in seen:
                continue
            seen.add(cur)
            order.append(cur)
            queue += outs[cur]
        return order

    def through(t, x, seen=frozenset()):
        """Every path from t to the end of the dialogue passes through x."""
        if t == x:
            return True
        if not outs[t] or t in seen:
            return False
        return all(through(c, x, seen | {t}) for c in outs[t])

    def meet(targets):
        """Where the branches meet again: the first node, in the order of the first branch,
        that every path of every branch passes through. None when they meet only at the end;
        each branch is then shown to its end, and a line two branches share is shown in both."""
        return next((x for x in reach(targets[0]) if all(through(t, x) for t in targets)), None)

    def option(o, lines):
        return {'key': o, **gendered(by_id(OPTION[o]['optionText']['id'])), 'lines': lines}

    def trunk(key):
        # A line without a speaker (actor name 0) is narration.
        row = DIALOG[key]
        who = {'speaker': by_id(row['actorName']['id'])} if row['actorName']['id'] else {}
        return {'key': key, **who, **gendered(by_id(row['dialogText']['id']))}

    def walk(cur, stop, seen):
        items = []
        while cur is not None and cur != stop and cur not in seen:
            seen = seen | {cur}
            n = nodes[cur]
            k = kind(n)
            targets = outs[cur]
            if k == 'Trunk':
                items.append(trunk(n['_actorNodeData']['mfTrunkActionData']['_trunkId']))
            elif k == '2DContent':
                # A line, then a text the game shows on screen (a note, a book, a picture),
                # with its title where it has one.
                data = n['_contentNodeData']
                if data['dialogTrunkActionData']['_trunkId']:
                    items.append(trunk(data['dialogTrunkActionData']['_trunkId']))
                key = data['contentActionData']['contentTrunkId']
                row = TEXT2D[key]
                items.append({'key': key, **({'title': by_id(row['dialog2dTitle']['id'])} if row['dialog2dTitle']['id'] else {}),
                              **gendered(by_id(row['dialog2dText']['id']))})
            elif k == 'Dialog':
                NESTED.add(n['_dialogId'])
                inner, cine = tree_lines(n['_dialogId'])
                assert inner is not None, (dialog_id, n['_dialogId'])
                cinematic[0] += cine
                items += inner
            elif k == 'Cinematic':
                cinematic[0] += 1
            if k == 'Option':
                opts = [o['_optionId'] for o in n['_normalOptions']]
                assert len(targets) == len(opts), (dialog_id, cur)
                if len(opts) == 1:
                    items.append({'option': [option(opts[0], [])]})
                    cur = targets[0]
                    continue
                merge = meet(targets)
                items.append({'option': [option(o, walk(t, merge, seen)) for o, t in zip(opts, targets)]})
                cur = merge
            elif len(set(targets)) > 1:
                # A condition, a hand-in screen, or a cutscene that ends in one of several ways.
                assert k in ('If', 'Branch', 'OpenUI', 'Cinematic'), (dialog_id, cur, k)
                merge = meet(targets)
                branches = [walk(t, merge, seen) for t in targets]
                if any(branches):
                    items.append({'branch': branches})
                cur = merge
            else:
                cur = targets[0] if targets else None
        return items

    # The entry: the start from which the tree's first node is reached. A tree can hold parts
    # that no edge joins to it; in the trees of this build the first node is the start, or is
    # reached from it, in every tree with one start but one (611 trees), and the first node is
    # one of the starts in every tree with several (132). Lines the entry does not reach are
    # left out and counted.
    first = next(n['$id'] for n in tree['nodes'] if '$id' in n)
    entry = [x for x in starts if first in reach(x)]
    assert len(entry) == 1, (dialog_id, starts)
    reached = set(reach(entry[0]))
    lost = sum(1 for i, n in nodes.items() if i not in reached and kind(n) in ('Trunk', '2DContent'))
    if lost:
        DETACHED[dialog_id] = lost
    return walk(entry[0], None, frozenset()), cinematic[0]


def radio_lines(radio_id):
    return [{'key': r['id'], **({'speaker': by_id(r['actorName']['id'])} if r['actorName']['id'] else {}), **gendered(by_id(r['radioText']['id']))}
            for r in RADIO[radio_id]['radioSingleDataList']]


PLAY = ('StartDialogAction', 'StartDialogAndTeleportAction', 'PlayDialogAndHideSceneObjectAction', 'OverrideNPCDialog',
        'PlayRadio', 'PlayRadioAndWait', 'Play3DRadio', 'Play3DRadioAndWait')
# Fields that lead from one action of a chain to the next.
LINKS = ('_idList', '_caseIDList', 'm_extraThreadIDList')


def chain_ids(actions, start, pattern):
    """Dialogue and radio ids a chain plays, in the order of the chain from start."""
    out, seen, stack = [], set(), [start]
    while stack:
        i = stack.pop(0)
        if i in seen or i not in actions:
            continue
        seen.add(i)
        a = actions[i]
        t = a['$type'].split(',')[0].split('.')[-1]
        for field in ('_dialogId', 'dialogId', '_radioId'):
            v = a.get(field)
            if t in PLAY and isinstance(v, dict) and pattern.fullmatch(str(v.get('constValue', ''))):
                out.append(v['constValue'])
        nxt = []
        for k, v in a.items():
            if k != '_ID' and k.endswith('ID') and isinstance(v, int):
                nxt.append(v)
            elif k in LINKS and isinstance(v, list):
                nxt += [x for x in v if isinstance(x, int)]
        stack = nxt + stack
    return out


OBJECTS = None


def level_objects(pattern):
    """Dialogues that an object of the level data plays when the player uses it."""
    global OBJECTS
    if OBJECTS is None:
        OBJECTS = set()
        for path in glob.glob(os.path.join(JSON, 'LevelData', '*', '*.json')):
            OBJECTS.update(re.findall(r'"valueString": "(dlg_\w+)"', open(path, encoding='utf8').read()))
    return {d for d in OBJECTS if pattern.fullmatch(d)}


def scripts_playing(pattern):
    """Chains of the level scripts that play the mission's dialogues: lists of ids in order."""
    chains = []
    for path in sorted(glob.glob(os.path.join(JSON, 'LevelScriptData', '*', '*.json'))):
        raw = open(path, encoding='utf8').read()
        if not pattern.search(raw):
            continue
        dm = json.loads(raw)['actionMap']['dataMap']
        actions = {a['_ID']: a for a in dm.get('actionList', []) + dm.get('headerList', [])}
        for h in dm.get('headerList', []):
            ids = chain_ids(actions, h['_ID'], pattern)
            # A chain that starts when a dialogue ends follows that dialogue.
            after = (h.get('_filteredDialogId') or {}).get('constValue', '') if h['$type'].split(',')[0].endswith('.OnDialogExit') else ''
            if pattern.fullmatch(after):
                ids = [after] + ids
            if ids:
                chains.append({'script': os.path.relpath(path, JSON), 'ids': ids})
    return chains


def step_number(qid):
    tail = qid.split('#', 1)[1]
    return (0, int(tail)) if tail.isdigit() else (1, tail)


def step_order(mission):
    q = mission['questDic']
    done, order = set(), []
    while len(order) < len(q):
        ready = sorted((x for x in q if x not in done and all(p in done or p not in q for p in q[x]['prevQuestIdList'])), key=step_number)
        assert ready, mission['missionId']
        order.append(ready[0])
        done.add(ready[0])
    return order


def mission_file(mid):
    return load(os.path.join(TABLES, 'mission', mid + '.json'))


def parts(mid, seen=()):
    """The mission and the missions of the same name that its steps wait for, with every step in
    order: [(mission, quest id)], and the mission files in the order they first appear."""
    m = mission_file(mid)
    out, files = [], [m]
    for qid in step_order(m):
        out.append((m, qid))
        for o in m['questDic'][qid]['objectiveList']:
            for sub in re.findall(r'"_missionId": \{"constValue": "(\w+)"', json.dumps(o['condition'])):
                if sub in seen or sub == mid or not os.path.exists(os.path.join(TABLES, 'mission', sub + '.json')):
                    continue
                if mission_file(sub)['missionName']['key'] == m['missionName']['key']:
                    steps, more = parts(sub, seen + (mid,))
                    out += steps
                    files += [f for f in more if f['missionId'] not in {x['missionId'] for x in files}]
    return out, files


def number(did):
    return [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', did)]


def name_of(mid):
    return by_key(mission_file(mid)['missionName']['key'])


def mission_record(mid, process, prev_id, next_id):
    m = mission_file(mid)
    steps_in, files = parts(mid)
    part_ids = [f['missionId'] for f in files]
    pattern = re.compile(rf"(?:dlg|radio)_(?:{'|'.join(part_ids)})_[0-9A-Za-z]+")
    # Evidence that names a step: completion conditions and the mission's action map.
    placed = {}
    for f, qid in steps_in:
        for o in f['questDic'][qid]['objectiveList']:
            for d in re.findall(r'"_dialogId": (?:\{"constValue": )?"(\w+)"', json.dumps(o['condition'])):
                if pattern.fullmatch(d):
                    placed.setdefault(d, (qid, 'condition'))
    for f in files:
        actions = {a['_ID']: a for a in f['actionMapRaw']['dataMap']['actionList']}
        for key, value in zip(f['clientActionMapKey'], f['clientActionMapValue']):
            for d in chain_ids(actions, value, pattern):
                if key['questId'] in f['questDic']:
                    placed.setdefault(d, (key['questId'], 'action map'))
    # A script chain with a placed member is placed whole, in its own order.
    groups, grouped = [], set()
    for c in scripts_playing(pattern):
        ids = [x for x in dict.fromkeys(c['ids']) if x not in grouped]
        if ids:
            groups.append({'ids': ids, 'script': c['script']})
            grouped.update(ids)
    for d in placed:
        if d not in grouped:
            groups.append({'ids': [d], 'script': None})
            grouped.add(d)
    for d in sorted(level_objects(pattern) - grouped, key=number):
        groups.append({'ids': [d], 'script': None, 'object': True})
        grouped.add(d)
    for g in groups:
        steps = {placed[x][0] for x in g['ids'] if x in placed}
        assert len(steps) <= 1, (mid, g, steps)
        g['step'] = steps.pop() if steps else None
        g['evidence'] = (sorted({placed[x][1] for x in g['ids'] if x in placed}) + (['script chain'] if g['script'] and len(g['ids']) > 1 else [])
                         + (['level object'] if g.get('object') else []))

    left_out = []

    def dialogue(did):
        if did.startswith('radio_'):
            return {'id': did, 'kind': 'radio', 'lines': radio_lines(did)}
        lines, cine = tree_lines(did)
        if not lines:
            left_out.append(did)
            return None
        return {'id': did, 'kind': 'dialog', 'cutscenes': cine, **({'detached': DETACHED[did]} if did in DETACHED else {}), 'lines': lines}

    # Steps with objective text, in order; a step without text, or with the text of the step
    # before it, lends its dialogues to the step before it.
    steps, owner = [], {}
    for f, qid in steps_in:
        # An objective whose text key is not in the text table has no text in this build.
        keys = [o['description']['key'] for o in f['questDic'][qid]['objectiveList'] if o['description'].get('key') in TT]
        texts = [by_key(k) for k in keys]
        if texts and (not steps or steps[-1]['objectives'] != texts):
            steps.append({'quests': [qid], 'objectives': texts, 'dialogues': []})
        elif steps:
            steps[-1]['quests'].append(qid)
        owner[qid] = max(len(steps) - 1, 0)
    other = []
    for g in sorted(groups, key=lambda g: number(g['ids'][0])):
        items = [d for d in map(dialogue, g['ids']) if d]
        if not items:
            continue
        entry = {'evidence': g['evidence'], 'items': items}
        (steps[owner[g['step']]]['dialogues'] if g['step'] is not None else other).append(entry)
    trees = sorted((os.path.basename(p)[:-5] for i in part_ids for p in glob.glob(os.path.join(TREES, i, '*.json'))), key=number)
    return {
        'id': mid,
        'name': by_key(m['missionName']['key']),
        'description': by_key(m['missionDescription']['key']) if m['missionDescription'].get('key') in TT else None,
        'parts': part_ids,
        'chapter': chapter_of(process),
        'process': process_of(process),
        'prev': {'id': prev_id, 'name': name_of(prev_id)} if prev_id else None,
        'next': {'id': next_id, 'name': name_of(next_id)} if next_id else None,
        'steps': steps,
        'other': other,
        'leftOut': sorted(left_out, key=number),
        'notPlayed': [t for t in trees if t not in grouped and t not in NESTED],
        'sources': {'tables': f'https://github.com/rmxlinux/EndfieldData/tree/{ED}/TableCfg',
                    'missions': [f'https://github.com/rmxlinux/EndfieldData/blob/{ED}/Json/MissionRuntimeAsset/{i}.json' for i in part_ids],
                    'scripts': f'https://github.com/rmxlinux/EndfieldData/tree/{ED}/Json/LevelScriptData',
                    'trees': [f'https://github.com/555me/beyondGameData/tree/{BGD}/dialog/json/mission/{i}'
                              for i in part_ids if os.path.isdir(os.path.join(TREES, i))],
                    'processes': 'https://wiki.biligame.com/zmd/主线任务'},
    }


def chapter_of(p):
    return {'n': p['chapter'], 'num': by_key(f"chapter{p['chapter']}_num"), 'name': by_key(f"chapter{p['chapter']}_name")}


def process_of(p):
    return {'ep': p['ep'], 'num': by_key(f"ep_num{p['num']}") if p['num'] else None, 'name': by_key(f"ep{p['ep']}_name")}


def main():
    flat = [(mid, p) for p in PROCESSES for mid in p['missions']]
    wanted = sys.argv[1:] or [mid for mid, _ in flat]
    # Neighbours across the main story: the missions in the order of PROCESSES.
    mains = [mid for mid, _ in flat]
    os.makedirs(OUT, exist_ok=True)
    order = [{'chapter': chapter_of(p), 'process': process_of(p), 'missions': [{'id': mid, 'name': name_of(mid)} for mid in p['missions']]}
             for p in PROCESSES]
    json.dump(order, open(os.path.join(ROOT, 'records', 'missions-order.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    for mid, process in flat:
        if mid not in wanted:
            continue
        k = mains.index(mid)
        if os.environ.get('KEEP_GOING'):
            try:
                mission_record(mid, process, None, None)
            except Exception as e:  # noqa: BLE001
                print('FAIL', mid, type(e).__name__, str(e)[:300])
                continue
        rec = mission_record(mid, process, mains[k - 1] if k else None, mains[k + 1] if k + 1 < len(mains) else None)
        json.dump(rec, open(os.path.join(OUT, mid + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        placed = sum(len(g['items']) for s in rec['steps'] for g in s['dialogues'])
        other = sum(len(g['items']) for g in rec['other'])
        print(f"{mid} {rec['name']['zh-TW']}: {len(rec['steps'])} steps, {placed} dialogues under a step, {other} other; "
              f"left out (cutscene only or no tree): {rec['leftOut']}; trees no script plays: {rec['notPlayed']}")


if __name__ == '__main__':
    main()
