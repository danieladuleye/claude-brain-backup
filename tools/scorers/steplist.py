"""JSON step list for following a tutorial or brief. A step's `passes` flips to true ONLY with a passing score file.
(Anthropic harness pattern: every feature starts passes:false; only evidence may flip it.)

  py -3.14 -I steplist.py new  STEPS.json "Block out body" "Add wheels" "Bevel panels" ...
  py -3.14 -I steplist.py pass STEPS.json 2 path/to/score.json     # refused unless score.json has "pass": true
  py -3.14 -I steplist.py fail STEPS.json 2 "wheel arches too shallow"
  py -3.14 -I steplist.py show STEPS.json
Each step: {id, title, check (what proves it: e.g. 'render_score IoU>=0.95 from tutor cam at 3:12'), passes, evidence, notes}
"""
import json, sys, os, time


def load(p):
    return json.load(open(p, encoding='utf-8'))


def save(p, d):
    json.dump(d, open(p, 'w', encoding='utf-8'), indent=1)


def main():
    cmd, p = sys.argv[1], sys.argv[2]
    if cmd == 'new':
        steps = [{'id': i + 1, 'title': t, 'check': '', 'passes': False, 'evidence': None, 'notes': []} for i, t in enumerate(sys.argv[3:])]
        save(p, {'created': time.strftime('%Y-%m-%d %H:%M'), 'steps': steps}); print(f'{len(steps)} steps, all passes=false')
        return
    d = load(p)
    if cmd == 'show':
        for s in d['steps']:
            print(f"{'PASS' if s['passes'] else '----'}  {s['id']:>3}. {s['title']}  [{s.get('check', '')}]  {s['notes'][-1] if s['notes'] else ''}")
        done = sum(s['passes'] for s in d['steps']); print(f'{done}/{len(d["steps"])} steps proven')
        return
    sid = int(sys.argv[3]); s = next(x for x in d['steps'] if x['id'] == sid)
    if cmd == 'check':
        s['check'] = sys.argv[4]
    elif cmd == 'pass':
        sp = sys.argv[4]
        if not os.path.exists(sp):
            sys.exit(f'refused: {sp} does not exist')
        sc = json.load(open(sp, encoding='utf-8'))
        if sc.get('pass') is not True:
            sys.exit(f"refused: {sp} says pass={sc.get('pass')} {sc.get('fail_reasons', '')}")
        if time.time() - os.path.getmtime(sp) > 3600:
            sys.exit('refused: score file is older than 1 hour; re-run the scorer')
        s['passes'] = True; s['evidence'] = os.path.abspath(sp)
    elif cmd == 'fail':
        s['passes'] = False; s['notes'].append(' '.join(sys.argv[4:]))
    save(p, d); print(f"step {sid}: passes={s['passes']}")


if __name__ == '__main__':
    main()
