# The fridge reel's 3D shots, timed to the voice's words (manifest.json from build.py). Run:
#   Blender --background --factory-startup --python shots.py -- <run dir> <draft|final>
# Writes <run dir>/bg/####.png (every frame) and <run dir>/anchors.json (labels follow parts).
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'blender')); sys.path.insert(0, HERE)
import bpy
from mathutils import Vector
import kit
a = sys.argv[sys.argv.index('--') + 1:]; RD = os.path.abspath(a[0]); Q = a[1] if len(a) > 1 else 'draft'
MAN = json.load(open(os.path.join(RD, 'manifest.json')))
def wf(word, n=1):
    """Frame a word is spoken (n-th time)."""
    hits = [w['sf'] for w in MAN['words'] if w['w'].strip('.,!?').lower() == word.lower()]
    return hits[n - 1]
END = MAN['frames'] - 1

kit.reset(samples=32 if Q == 'draft' else 64)
import fridge as F                      # the cutaway fridge (our illustration of the inside)
cond_pts = F.build()
M = F.M; Y1, T, FZ, ZB = F.Y1, F.T, F.FZ, F.ZB

# the real fridge (downloaded model) around it, dissolving into the cutaway like his reveal
glb = os.path.join(kit.ASSETS, 'objaverse', 'glb', '2071bda681b642218b6829b82e4fd93b.glb')
ext, _ = kit.append_glb(glb, 1.70, loc=(0, 0.005, 0))
REVEAL = wf('liquid'); BACK = wf('share')
ext_set = set([ext] + list(ext.children_recursive))
inner = [o for o in bpy.data.objects if o not in ext_set and o.type in ('MESH', 'CURVE') and o.name != 'Plane' and not o.hide_render]
kit.dissolve(ext, [(0, 1.0), (REVEAL, 1.0), (REVEAL + 14, 0.0), (BACK, 0.0), (BACK + 18, 1.0)])
for o in inner:
    o.hide_render = True; o.keyframe_insert('hide_render', frame=0)
    o.hide_render = False; o.keyframe_insert('hide_render', frame=REVEAL)
    o.hide_render = True; o.keyframe_insert('hide_render', frame=BACK + 18)

# refrigerant: cold liquid through the capillary into the evaporator (white), gas back to the compressor (grey),
# hot gas through the condenser (your accent colour, heat). Pipes come from the fridge model by name.
P = {o.name: o for o in bpy.data.objects}
cold = kit.mat('cold', '#ffffff', emit='#eaf2f6', estr=2.0)
gas = kit.mat('gasdash', '#cfd3d6', emit='#cfd3d6', estr=0.8)
hot = kit.mat('hot', kit.ACC, emit=kit.ACC, estr=8.0)
ON = wf('gas') - 4
streams = []
streams += kit.flow(P['capillary'], 14, cold, 0.0035, ON, END, laps=5)
streams += kit.flow(P['evap'], 40, cold, 0.006, ON, END, laps=2)
streams += kit.flow(P['suction'], 26, gas, 0.006, ON, END, laps=4)
streams += kit.flow(P['discharge'], 10, hot, 0.0045, ON, END, laps=6)
streams += kit.flow(P['cond'], 60, hot, 0.0045, ON, END, laps=1.5)
kit.show(streams, ON)

# heat leaving the food and flowing into the evaporator (orange wisps), on "heat"
H0 = wf('heat'); wisps = []
for i, (x, y, z) in enumerate([(-0.15, 0.08, 0.80), (0.05, 0.08, 0.72), (0.15, 0.10, 1.02), (-0.10, -0.06, 0.98), (-0.18, -0.05, 0.42), (0.12, -0.08, 0.42), (0.0, -0.15, 0.62), (0.1, 0.0, 0.85)]):
    pts = [(x, y, z), (0.16, y * 0.5 + 0.08, z + 0.12), (0.16, 0.22, 1.08), (0.12, Y1 - T - 0.06, 1.16), (0.1 * (i % 3 - 1), Y1 - T - 0.05, FZ[0] + 0.12)]
    path = kit.pipe(f'heatpath{i}', pts, 0.0005, cold); path.hide_render = True
    wisps += kit.flow(path, 4, hot, 0.016, H0 - 6, wf('the', 2) + 4, laps=2.0, phase=i * 0.11)
kit.show(wisps, H0 - 6, wf('the', 2) + 2)

# the condenser warms up and glows when the hot gas arrives: "which gives off heat"
cm = P['cond'].data.materials[0] = kit.mat('condglow', '#101112', metal=0.4, rough=0.45, emit=kit.ACC, estr=0.0)
nb = cm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
for f, v in ((0, 0.0), (wf('condenser') - 2, 0.0), (wf('heat', 2), 4.0), (BACK, 4.0), (BACK + 15, 0.0)):
    nb.default_value = v; nb.keyframe_insert('default_value', frame=f)

# light and camera: his product-shot light; the camera travels through one space and lands on words
kit.studio('brown_photostudio_02', 0.4)
kit.area('key', (1.8, -2.4, 2.8), (0, 0, 0.9), 200, '#ffe6cc', 2.5)
kit.area('rim', (-1.6, 2.0, 2.4), (0, 0, 0.9), 420, '#e6eef5', 1.6)
kit.area('kick', (2.6, 1.6, 0.6), (0, 0.4, 0.6), 120, '#ffd9b8', 1.5)
cam = kit.camera((2.0, -2.6, 1.35), (0, 0, 1.0), lens=50, fstop=4.0, shift_y=0.165)   # object stays under the caption band
FRZ = (0.05, 0.10, 1.38); FOOD = (0.0, 0.05, 1.12)
keys = [
    (0, (2.1, -2.7, 1.30), (0.0, 0.0, 0.95), 50),              # the real fridge
    (REVEAL - 2, (1.75, -2.25, 1.33), (0.0, 0.0, 1.00), 50),   # slow push in
    (REVEAL + 20, (1.30, -0.95, 1.45), FRZ, 50),               # through the side, into the freezer
    (wf('change') - 2, (1.24, -0.88, 1.46), FRZ, 50),
    (wf('change') + 16, (1.45, -1.10, 1.15), FOOD, 46),          # heat leaves the food
    (wf('fridge') + 4, (1.50, -1.15, 1.12), FOOD, 46),
    (wf('the', 2) + 2, (1.40, 1.30, 0.50), (-0.05, 0.26, 0.02), 46),   # down the back to the compressor
    (wf('goes') - 2, (1.36, 1.32, 0.52), (-0.05, 0.26, 0.03), 46),
    (wf('condenser'), (1.80, 2.30, 1.10), (0.0, 0.40, 1.20), 46),   # up to the condenser on the back
    (wf('a', 2) - 2, (1.85, 2.35, 1.08), (0.0, 0.40, 1.20), 46),
    (wf('a', 2) + 18, (1.25, -0.90, 1.50), FRZ, 50),           # back to the freezer
    (BACK - 2, (1.30, -0.95, 1.46), FRZ, 50),
    (BACK + 22, (2.2, -2.9, 1.30), (0.0, 0.0, 0.95), 50),      # pull back to the whole fridge
    (END, (2.3, -3.0, 1.28), (0.0, 0.0, 0.95), 50),
]
kit.camera_path(cam, keys)
kit.glow_post()

# label anchors (follow the parts as the camera moves)
anch = {'EVAPORATOR': (0.12, Y1 - T - 0.035, FZ[0] + 0.24), 'COMPRESSOR': (-0.05, Y1 - 0.11, ZB + 0.22),
        'CONDENSER': (0.27, Y1 + 0.045, 1.0), 'FREEZER': (-0.1, 0.0, FZ[0] + 0.1)}
kit.track(anch, 0, END, os.path.join(RD, 'anchors.json'))
os.makedirs(os.path.join(RD, 'bg'), exist_ok=True)
if Q == 'test':
    sc = bpy.context.scene; sc.render.resolution_x, sc.render.resolution_y = 540, 960; sc.eevee.taa_render_samples = 16
    for f in [int(x) for x in a[2].split(',')]:
        sc.frame_set(f); sc.render.filepath = os.path.join(RD, 'bg', f'test_{f:04d}.png'); bpy.ops.render.render(write_still=True)
    sys.exit(0)
w, h = (540, 960) if Q == 'draft' else (1080, 1920)
bpy.context.scene.render.use_overwrite = False   # keep frames already rendered
kit.animation(os.path.join(RD, 'bg'), 0, END, w, h, samples=32 if Q == 'draft' else 64)
