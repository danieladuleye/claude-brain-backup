# Live bridge: Blender GUI polls inbox/*.py, runs each in __main__ globals, writes outbox/<name>.json (result / error).
import bpy, os, json, traceback, glob
D = os.path.dirname(os.path.abspath(__file__)); IN = os.path.join(D, 'inbox'); OUT = os.path.join(D, 'outbox')
G = {'bpy': bpy}
def tick():
    for p in sorted(glob.glob(os.path.join(IN, '*.py'))):
        name = os.path.splitext(os.path.basename(p))[0]
        try:
            src = open(p, encoding='utf8').read(); os.remove(p)
            G['result'] = None; exec(compile(src, p, 'exec'), G)
            res = {'ok': True, 'result': G.get('result')}
        except Exception:
            res = {'ok': False, 'error': traceback.format_exc()}
        try: json.dump(res, open(os.path.join(OUT, name + '.json'), 'w'), default=str)
        except Exception as e: json.dump({'ok': False, 'error': 'result not serialisable: ' + str(e)}, open(os.path.join(OUT, name + '.json'), 'w'))
    return 0.4
bpy.app.timers.register(tick, persistent=True)
print('LIVE BRIDGE ON', IN)
