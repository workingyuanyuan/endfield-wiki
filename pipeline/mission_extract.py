"""Read the main missions from the game data and write records/missions/<mission>.json.

Usage: python3 -I pipeline/mission_extract.py [mission ...]
Without arguments it reads the missions of PROCESSES below.

Reads (none of it is committed):
- cache/third/ed/<ED>/: the text tables and mission/<mission>.json (Json/MissionRuntimeAsset) of
  github.com/rmxlinux/EndfieldData at ED;
- cache/third/ed-lsd/Json/: LevelScriptData of the same commit (a sparse checkout);
- cache/third/bgd/<BGD>/json/mission/: the dialogue trees (Beyond.Gameplay.DialogTree) of
  github.com/555me/beyondGameData at BGD, a build of the same day as ED.

What the record holds, and what it rests on:
- steps: the mission's steps in the order of their predecessors (prevQuestIdList; ties by step
  number), each with the game's objective text. Steps without objective text are left out, and
  a step whose text repeats the step before it is merged into it.
- where a dialogue goes: under a step only when the game data names that step for it: the
  step's completion condition names the dialogue, or the mission's action map plays it when the
  step changes state. A level script that plays several dialogues one after another keeps them
  together in that order, so a chain with one placed dialogue is placed whole. Every other
  dialogue a level script plays goes to `other`, by the number of its first dialogue. No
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
# mission list of BWIKI (wiki.biligame.com/zmd/主线任务, read 2026-11-25), and the game data agrees
# where it shows the process panels: the script that plays dlg_e1m9_1 shows main_e2 with effect
# 0, and step e1m10_q#13 shows main_e2 with effect 1.
PROCESSES = [
    {'chapter': 1, 'ep': 2, 'num': 2, 'missions': ['e1m9', 'e1m10']},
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
KNOWN = EX | {'Trunk', 'Option', 'If', 'OpenUI', 'Cinematic', 'DialogTransition', 'Finish'}


def tree_lines(dialog_id, mission):
    """The lines of one dialogue in the order of its tree, or None when it has no tree."""
    path = os.path.join(TREES, mission, dialog_id + '.json')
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
    assert len(starts) == 1, (dialog_id, starts)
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

    def walk(cur, stop, seen):
        items = []
        while cur is not None and cur != stop and cur not in seen:
            seen = seen | {cur}
            n = nodes[cur]
            k = kind(n)
            targets = outs[cur]
            if k == 'Trunk':
                key = n['_actorNodeData']['mfTrunkActionData']['_trunkId']
                row = DIALOG[key]
                items.append({'key': key, 'speaker': by_id(row['actorName']['id']), **gendered(by_id(row['dialogText']['id']))})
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
                assert k in ('If', 'OpenUI'), (dialog_id, cur, k)
                merge = meet(targets)
                items.append({'branch': [walk(t, merge, seen) for t in targets]})
                cur = merge
            else:
                cur = targets[0] if targets else None
        return items

    return walk(starts[0], None, frozenset()), cinematic[0]


def radio_lines(radio_id):
    return [{'key': r['id'], 'speaker': by_id(r['actorName']['id']), **gendered(by_id(r['radioText']['id']))}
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
            after = h.get('_filteredDialogId', {}).get('constValue', '') if h['$type'].split(',')[0].endswith('.OnDialogExit') else ''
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


def number(did):
    return [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', did)]


def mission_record(mid, process, prev_id, next_id):
    m = load(os.path.join(TABLES, 'mission', mid + '.json'))
    pattern = re.compile(rf'(?:dlg|radio)_{mid}_[0-9A-Za-z]+')
    order = step_order(m)
    # Evidence that names a step: completion conditions and the mission's action map.
    placed = {}
    for qid in order:
        for o in m['questDic'][qid]['objectiveList']:
            for d in re.findall(r'"_dialogId": (?:\{"constValue": )?"(\w+)"', json.dumps(o['condition'])):
                if pattern.fullmatch(d):
                    placed.setdefault(d, (qid, 'condition'))
    actions = {a['_ID']: a for a in m['actionMapRaw']['dataMap']['actionList']}
    for key, value in zip(m['clientActionMapKey'], m['clientActionMapValue']):
        for d in chain_ids(actions, value, pattern):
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
    for g in groups:
        steps = {placed[x][0] for x in g['ids'] if x in placed}
        assert len(steps) <= 1, (mid, g, steps)
        g['step'] = steps.pop() if steps else None
        g['evidence'] = sorted({placed[x][1] for x in g['ids'] if x in placed}) + (['script chain'] if g['script'] and len(g['ids']) > 1 else [])

    left_out = []

    def dialogue(did):
        if did.startswith('radio_'):
            return {'id': did, 'kind': 'radio', 'lines': radio_lines(did)}
        lines, cine = tree_lines(did, mid)
        if not lines:
            left_out.append(did)
            return None
        return {'id': did, 'kind': 'dialog', 'cutscenes': cine, 'lines': lines}

    # Steps with objective text, in order; a step without text, or with the text of the step
    # before it, lends its dialogues to the step before it.
    steps, owner = [], {}
    for qid in order:
        keys = [o['description']['key'] for o in m['questDic'][qid]['objectiveList'] if o['description'].get('key')]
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
    trees = sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(TREES, mid, '*.json')))
    return {
        'id': mid,
        'name': by_key(m['missionName']['key']),
        'description': by_key(m['missionDescription']['key']),
        'chapter': {'n': process['chapter'], 'num': by_key(f"chapter{process['chapter']}_num"), 'name': by_key(f"chapter{process['chapter']}_name")},
        'process': {'ep': process['ep'], 'num': by_key(f"ep_num{process['num']}"), 'name': by_key(f"ep{process['ep']}_name")},
        'prev': {'id': prev_id, 'name': by_key(f'{prev_id}_name')} if prev_id else None,
        'next': {'id': next_id, 'name': by_key(f'{next_id}_name')} if next_id else None,
        'steps': steps,
        'other': other,
        'leftOut': sorted(left_out, key=number),
        'notPlayed': [t for t in trees if t not in grouped],
        'sources': {'tables': f'https://github.com/rmxlinux/EndfieldData/tree/{ED}/TableCfg',
                    'mission': f'https://github.com/rmxlinux/EndfieldData/blob/{ED}/Json/MissionRuntimeAsset/{mid}.json',
                    'scripts': f'https://github.com/rmxlinux/EndfieldData/tree/{ED}/Json/LevelScriptData',
                    'trees': f'https://github.com/555me/beyondGameData/tree/{BGD}/dialog/json/mission/{mid}',
                    'processes': 'https://wiki.biligame.com/zmd/主线任务'},
    }


def main():
    flat = [(mid, p) for p in PROCESSES for mid in p['missions']]
    wanted = sys.argv[1:] or [mid for mid, _ in flat]
    # Neighbours across the main story: the main missions eNmM in the order of their ids.
    mains = sorted((os.path.basename(p)[:-5] for p in glob.glob(os.path.join(TABLES, 'mission', 'e*m*.json'))
                    if re.fullmatch(r'e\d+m\d+', os.path.basename(p)[:-5])), key=number)
    os.makedirs(OUT, exist_ok=True)
    for mid, process in flat:
        if mid not in wanted:
            continue
        k = mains.index(mid)
        rec = mission_record(mid, process, mains[k - 1] if k else None, mains[k + 1] if k + 1 < len(mains) else None)
        json.dump(rec, open(os.path.join(OUT, mid + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        placed = sum(len(g['items']) for s in rec['steps'] for g in s['dialogues'])
        other = sum(len(g['items']) for g in rec['other'])
        print(f"{mid} {rec['name']['zh-TW']}: {len(rec['steps'])} steps, {placed} dialogues under a step, {other} other; "
              f"left out (cutscene only or no tree): {rec['leftOut']}; trees no script plays: {rec['notPlayed']}")


if __name__ == '__main__':
    main()
