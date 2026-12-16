"""Stop hook: Claude may not claim a visual match ("1:1", "matches the reference", "identical to the tutorial"...)
unless a scorer logged a PASS in ~/.claude/score_log.jsonl within the last WINDOW minutes.
Research basis: self-graders skew positive; AI judges agree with humans 0.66 vs 0.79 human-human in 3D (BlenderGym).
Install: settings.json Stop hook -> py -3.14 -I <this file>. Safe: reads the transcript and the log, writes nothing.
"""
import json, os, re, sys, time

WINDOW = 45 * 60
CLAIM = re.compile(r"(\b1\s*:\s*1\b|\bone[- ]to[- ]one\b|pixel[- ]perfect|\bidentical to\b|\bexact(ly)? (match|copy|replica)\b|"
                   r"\bmatch(es|ing|ed)? (the |his |your |their )?(reference|tutorial|original|target|concept|frame|video)\b|"
                   r"\blooks? (just|exactly) like (the |his |your )?(reference|tutorial|original|target))", re.I)
NEG = re.compile(r"(\bnot\b|n't\b|\bno longer\b|\bfail|\bisn.t|\bnever\b|\bwithout\b|\bbelow\b|\bshort of\b|\buntil\b|\bonly if\b|\bunless\b|\?)", re.I)


def last_turn_text(path):
    lines = open(path, encoding='utf-8', errors='replace').read().splitlines()
    out = []
    for ln in reversed(lines):
        try:
            e = json.loads(ln)
        except Exception:
            continue
        msg = e.get('message') or {}
        role = msg.get('role') or e.get('type')
        content = msg.get('content')
        if role == 'user':
            if isinstance(content, str) or (isinstance(content, list) and any(c.get('type') == 'text' for c in content if isinstance(c, dict))):
                break  # a real user message: the turn starts after it
            continue
        if role == 'assistant' and isinstance(content, list):
            out += [c.get('text', '') for c in content if isinstance(c, dict) and c.get('type') == 'text']
    return '\n'.join(reversed(out))


def claims(text):
    hits = []
    for sent in re.split(r'(?<=[.!\n])\s+', text):
        if CLAIM.search(sent) and not NEG.search(sent) and '`' not in sent:
            hits.append(sent.strip()[:160])
    return hits


def recent_scores():
    p = os.path.join(os.path.expanduser('~'), '.claude', 'score_log.jsonl')
    if not os.path.exists(p):
        return []
    now = time.time(); rows = []
    for ln in open(p, encoding='utf-8', errors='replace'):
        try:
            r = json.loads(ln)
            if now - r.get('t', 0) <= WINDOW:
                rows.append(r)
        except Exception:
            pass
    return rows


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return
    if data.get('stop_hook_active'):
        return
    tp = data.get('transcript_path')
    if not tp or not os.path.exists(tp):
        return
    hits = claims(last_turn_text(tp))
    if not hits:
        return
    rows = recent_scores()
    latest = rows[-1] if rows else None
    if latest and latest.get('pass'):
        return
    if latest:
        why = f"the latest score (logged {int((time.time() - latest['t']) / 60)} min ago, {latest.get('kind')}) FAILED: {json.dumps(latest.get('summary'))[:300]}"
    else:
        why = 'no scorer has logged a result in the last 45 minutes'
    print(json.dumps({'decision': 'block', 'reason':
        f"Visual-match claim without a passing score: {hits[:2]}. {why}. Run the scorer (tools/scorers/render_score.py "
        f"or the craft's scorer) and report its numbers, or restate the claim honestly (e.g. 'IoU 0.86, not 1:1 yet')."}))


if __name__ == '__main__':
    main()
