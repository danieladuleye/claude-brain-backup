"""L04 part 8b: the same scene in Cycles on the GPU (Preferences > System > OptiX, Device GPU), denoised. Loads p8_final.blend."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l04_lib import *
bpy.ops.wm.open_mainfile(filepath=os.path.join(OUT, 'p8_final.blend'))
sc = bpy.context.scene
prefs = bpy.context.preferences.addons['cycles'].preferences
dev = 'none'
for kind in ('OPTIX', 'CUDA'):
    try:
        prefs.compute_device_type = kind; prefs.get_devices()
        gpus = [d for d in prefs.devices if d.type == kind]
        if gpus:
            for d in prefs.devices: d.use = d.type == kind
            dev = f'{kind}: ' + ', '.join(d.name for d in gpus); break
    except TypeError:
        pass
sc.render.engine = 'CYCLES'; sc.cycles.device = 'GPU' if dev != 'none' else 'CPU'
sc.cycles.samples = 256; sc.cycles.use_denoising = True; sc.cycles.use_adaptive_sampling = True
check('P8b Cycles on the GPU (OptiX preferred)', dev != 'none', dev)
sc.render.resolution_x, sc.render.resolution_y = 1920, 1080; sc.render.resolution_percentage = 50
t = time.time(); sc.render.filepath = os.path.join(OUT, 'p8_final_cycles.png'); bpy.ops.render.render(write_still=True)
check('P8b Cycles final rendered', os.path.exists(sc.render.filepath), f'{time.time() - t:.1f}s')
save_results('p8b')
