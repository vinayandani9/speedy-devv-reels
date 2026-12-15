# A real top-freezer fridge (70 x 66 x 170 cm), built to its real anatomy. Run:
#   Blender --background --factory-startup --python fridge.py -- <closed|cutaway> <out.png>
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'blender'))
import bpy
from mathutils import Vector
import kit

MAIN = __name__ == '__main__'
if MAIN:
    ARGS = sys.argv[sys.argv.index('--') + 1:]
    MODE, OUT = ARGS[0], os.path.abspath(ARGS[1])
    CUT = MODE == 'cutaway'
    sc = kit.reset(samples=96)
else:
    CUT = True
M = kit.materials()
CLEAR = kit.mat('clearbin', '#e8f1f2', rough=0.08, alpha=0.18)
side = kit.mat('sidepaint', '#3b3d40', metal=0.7, rough=0.32, coat=0.3, bump=0.03)

W, D = 0.84, 0.73            # width (x), depth (y), matching the real model; front faces -y
Y0, Y1 = -0.36, 0.37         # cabinet front / back
ZB, ZT = 0.035, 1.70         # cabinet bottom (on its feet) / top
T = 0.055                    # wall: 0.6 mm steel skin, foam, 3 mm liner
FR = (0.30, 1.12)            # fridge cavity z
FZ = (1.20, 1.64)            # freezer cavity z
CX = 0.20 if CUT else 9.0    # cutaway plane: everything at x > CX is removed

def cabinet():
    cz = (ZB + ZT) / 2; ch = ZT - ZB; cy = (Y0 + Y1) / 2
    skin = kit.rbox('skin', (0, cy, cz), (W, D, ch), side, r=0.012)
    foam = kit.rbox('foam', (0, cy, cz), (W - 0.002, D - 0.002, ch - 0.002), M['foam'], r=0.011)
    kit.cut(skin, (0, cy, cz), (W - 0.0016, D - 0.0016, ch - 0.0016))   # the skin is a 0.8 mm steel shell; foam fills it
    holes = []
    for (z0, z1) in (FR, FZ):   # the two compartments, open at the front
        c = ((z0 + z1) / 2); h = z1 - z0
        for o, ins in ((skin, -0.001), (foam, 0.0)):
            k = kit.cut(o, (0, Y0 - 0.05 + (Y1 - T - Y0 + 0.05) / 2, c), (W - 2 * T, (Y1 - T) - Y0 + 0.1, h))   # the skin wraps the front face up to the liner, like a real cabinet
            holes.append(k)
        # white liner, 3 mm, with rounded inner corners
        ln = kit.rbox('liner', (0, (Y0 + Y1 - T) / 2 - 0.0, c), (W - 2 * T, (Y1 - T) - Y0, h), M['liner'], r=0.02)
        kit.cut(ln, (0, (Y0 + Y1 - T) / 2 - 0.02, c), (W - 2 * T - 0.006, (Y1 - T) - Y0 + 0.02, h - 0.006))
        if CUT: kit.cut(ln, (CX + 1, 0, 1), (2, 2, 3))
    # recess at the bottom back for the compressor (open at the back)
    for o in (skin, foam): kit.cut(o, (0, Y1 - 0.11, ZB + 0.12), (W - 0.04, 0.24, 0.26))
    # a real machine compartment is lined with galvanised steel, never bare foam: ceiling, front wall, side walls, floor tray
    galv = kit.mat('galv', '#5f6366', metal=0.85, rough=0.45, bump=0.05)
    MC = [kit.rbox('mc_ceiling', (0, Y1 - 0.11, ZB + 0.247), (W - 0.04, 0.24, 0.006), galv),
          kit.rbox('mc_front', (0, Y1 - 0.227, ZB + 0.12), (W - 0.04, 0.006, 0.26), galv),
          kit.rbox('mc_tray', (0, Y1 - 0.11, ZB + 0.003), (W - 0.04, 0.24, 0.006), galv)]
    for sx in (-1, 1): MC.append(kit.rbox('mc_side', (sx * (W / 2 - 0.023), Y1 - 0.11, ZB + 0.12), (0.006, 0.24, 0.26), galv))
    if CUT:
        for o in MC: kit.cut(o, (CX + 1, 0, 1), (2, 2, 3))
    if CUT:
        for o in (skin, foam): kit.cut(o, (CX + 1, 0, 1), (2, 2, 3))
    # front kick grille and feet
    kit.rbox('grille', (0, Y0 - 0.004, ZB + 0.12), (W - 0.06, 0.01, 0.16), M['blackpaint'], r=0.003)
    for i in range(14):
        kit.rbox('slot', (0, Y0 - 0.01, ZB + 0.06 + i * 0.008), (W - 0.1, 0.004, 0.003), M['rubber'])
    for x in (-0.3, 0.3): kit.cyl('foot', (x, Y0 + 0.05, ZB / 2), 0.02, ZB, M['rubber'])           # front levelling feet
    for x in (-(W / 2 - 0.012), W / 2 - 0.012): kit.cyl('roller', (x, Y1 - 0.04, ZB / 2), 0.01, ZB, M['rubber'])   # back rollers under the side walls

def door(name, z0, z1, handle_up):
    th = 0.065; y = Y0 - th / 2 - 0.004; zc = (z0 + z1) / 2; h = z1 - z0
    d = kit.rbox(name, (0, y, zc), (W, th, h), kit.mat('darksteel', '#55585c', metal=1.0, rough=0.3, aniso=0.6, stretch=(1.0, 900.0, 1.0), bump=0.05), r=0.014)
    kit.cut(d, (0, y, zc), (W - 0.0016, th - 0.0016, h - 0.0016))
    df = kit.rbox(name + '_foam', (0, y, zc), (W - 0.002, th - 0.002, h - 0.002), M['foam'], r=0.013)
    inner = kit.rbox(name + '_liner', (0, Y0 - 0.006, zc), (W - 0.09, 0.012, h - 0.09), M['liner'], r=0.015)
    gasket = kit.rbox(name + '_gasket', (0, Y0 - 0.002, zc), (W - 0.03, 0.02, h - 0.03), M['rubber'], r=0.008)
    kit.cut(gasket, (0, Y0, zc), (W - 0.07, 0.1, h - 0.07))
    # aluminium bar handle on stand-offs, on the left edge (hinges right)
    hz = (z0 + 0.06, z0 + 0.36) if handle_up else (z1 - 0.46, z1 - 0.06)
    hx = -W / 2 + 0.06
    kit.rbox(name + '_handle', (hx, Y0 - th - 0.05, sum(hz) / 2), (0.022, 0.028, hz[1] - hz[0]), M['alu'], r=0.008)
    for z in hz: kit.cyl(name + '_post', (hx, Y0 - th - 0.025, z + (0.03 if z == hz[0] else -0.03)), 0.009, 0.05, M['alu'], axis='Y')
    if CUT:
        for o in (d, df, inner, gasket): kit.cut(o, (CX + 1, 0, 1), (2, 2, 3))
    return d

def bins_and_food():
    # glass shelves with grey front trim
    for z in (0.62, 0.86):
        kit.rbox('shelf', (0, -0.02, z), (W - 2 * T - 0.01, 0.50, 0.006), M['glass'], r=0.002)
        kit.rbox('trim', (0, -0.275, z), (W - 2 * T - 0.01, 0.018, 0.022), M['greyplastic'], r=0.004)
    # crisper drawers: clear plastic tubs under a glass cover
    for x in (-0.15, 0.15):
        tub = kit.rbox('crisper', (x, -0.03, 0.40), (0.28, 0.50, 0.18), CLEAR, r=0.012)
        kit.cut(tub, (x, -0.03, 0.42), (0.27, 0.49, 0.2))
        kit.rbox('crisper_front', (x, -0.282, 0.40), (0.28, 0.006, 0.18), CLEAR, r=0.004)
        kit.rbox('crisper_lip', (x, -0.285, 0.48), (0.2, 0.012, 0.02), M['greyplastic'], r=0.004)
    kit.rbox('cover', (0, -0.02, 0.50), (W - 2 * T - 0.01, 0.52, 0.006), M['glass'])
    # food from Poly Haven (real scans), at real size
    kit.append_asset('food_apple_01', (-0.18, -0.05, 0.33), 1.0, 0.4)
    kit.append_asset('food_apple_01', (-0.10, 0.05, 0.33), 1.0, 1.9)
    kit.append_asset('lemon', (0.12, -0.08, 0.33), 1.0, 0.2)
    kit.append_asset('food_lime_01', (0.18, 0.02, 0.33), 1.0, 0.8)
    kit.append_asset('food_avocado_01', (0.05, 0.08, 0.626), 1.0, 0.3)
    # a milk bottle and a juice bottle (turned shapes), a covered dish
    milk = kit.mat('milk', '#f7f6f1', rough=0.3, sss=0.4)
    kit.lathe('milk', [(0, 0), (0.045, 0), (0.048, 0.01), (0.048, 0.17), (0.03, 0.21), (0.02, 0.23), (0.02, 0.245), (0, 0.245)], (-0.15, 0.08, 0.626), milk)
    juice = kit.mat('juice', '#ff8a2a', rough=0.1, trans=0.6, ior=1.35)
    kit.lathe('juice', [(0, 0), (0.038, 0), (0.04, 0.01), (0.04, 0.19), (0.016, 0.23), (0.016, 0.25), (0, 0.25)], (0.15, 0.10, 0.866), juice)
    kit.rbox('dish', (-0.10, -0.06, 0.906), (0.2, 0.14, 0.08), M['clearplastic'], r=0.015)
    # LED strip at the top of the fridge compartment
    kit.rbox('led', (0, -0.18, FR[1] - 0.008), (0.3, 0.02, 0.004), M['led'])
    # freezer: ice tray and a frozen box
    kit.rbox('icetray', (-0.12, -0.08, FZ[0] + 0.03), (0.24, 0.11, 0.04), M['clearplastic'], r=0.006)
    kit.rbox('frozen', (0.12, -0.05, FZ[0] + 0.06), (0.2, 0.16, 0.1), M['enamel'], r=0.004)

def evaporator():
    # finned coil at the back of the freezer, frosted: aluminium fins on copper tubing
    y = Y1 - T - 0.035; zs = [FZ[0] + 0.07 + i * 0.045 for i in range(7)]
    frosty = kit.mat('frostyalu', '#8f969c', metal=0.9, rough=0.4, bump=0.2, scale=400.0)
    for i in range(14):
        x = -0.26 + i * 0.04
        kit.rbox('fin', (x, y, (zs[0] + zs[-1]) / 2), (0.0012, 0.04, zs[-1] - zs[0] + 0.04), frosty)
    pts = []
    for j, z in enumerate(zs):
        a, b = (-0.28, 0.28) if j % 2 == 0 else (0.28, -0.28)
        pts += [(a, y, z), (b, y, z)]
    kit.pipe('evap', pts, 0.0048, M['copper'], smooth=False)
    # in a real top-freezer the coil sits behind the freezer's back panel: the panel is drawn cut open on the right half
    pan = kit.rbox('evap_cover', (0, y - 0.04, (FZ[0] + FZ[1]) / 2), (W - 2 * T - 0.01, 0.006, FZ[1] - FZ[0] - 0.01), M['liner'], r=0.004)
    kit.cut(pan, (1.0 - 0.02, y - 0.04, 1.0), (2.0, 0.1, 3.0))
    for i in range(5):   # air vents along the top of the panel
        kit.rbox('vent', (-0.2 + i * 0.04, y - 0.044, FZ[1] - 0.06), (0.025, 0.004, 0.006), M['rubber'])
    

def condenser():
    # wire-on-tube condenser on the back: black steel tube serpentine, thin wires welded both sides
    y = Y1 + 0.045; rows = 22; z0, z1 = 0.36, 1.58
    pts = []
    for i in range(rows):
        z = z0 + (z1 - z0) * i / (rows - 1); a, b = (-0.27, 0.27) if i % 2 == 0 else (0.27, -0.27)
        pts += [(a, y, z), (b, y, z)]
    kit.pipe('cond', pts, 0.0024, M['blackpaint'], smooth=False)
    for i in range(36):
        x = -0.26 + i * 0.0149
        for dy in (-0.004, 0.004):
            kit.cyl('wire', (x, y + dy, (z0 + z1) / 2), 0.0008, z1 - z0 + 0.02, M['blackpaint'], seg=8)
    for x in (-0.29, 0.29):   # brackets to the cabinet
        for z in (0.4, 1.5): kit.rbox('bracket', (x, Y1 + 0.022, z), (0.012, 0.045, 0.02), M['blackpaint'])
    return pts

def compressor(cond_pts):
    x0, y0, z0 = -0.05, Y1 - 0.11, ZB + 0.01
    kit.rbox('base', (x0, y0, z0 + 0.004), (0.26, 0.2, 0.006), M['blackpaint'], r=0.002)
    for dx in (-0.1, 0.1):
        for dy in (-0.07, 0.07): kit.cyl('grommet', (x0 + dx, y0 + dy, z0 + 0.018), 0.014, 0.02, M['rubber'], bevel=0.003)
    # hermetic shell: two pressed halves welded at a seam, black
    prof = [(0, 0), (0.07, 0), (0.095, 0.012), (0.105, 0.04), (0.108, 0.085), (0.112, 0.088), (0.112, 0.094), (0.108, 0.097),
            (0.104, 0.13), (0.092, 0.165), (0.07, 0.19), (0.035, 0.203), (0, 0.206)]
    kit.lathe('compressor', prof, (x0, y0, z0 + 0.028), M['castiron'])
    kit.rbox('relay', (x0 + 0.12, y0 - 0.02, z0 + 0.10), (0.03, 0.06, 0.05), M['rubber'], r=0.005)
    kit.rbox('label', (x0, y0 - 0.104, z0 + 0.13), (0.06, 0.002, 0.035), kit.mat('labelplate', '#d8d6cf', rough=0.5))
    top = (x0 + 0.03, y0 + 0.02, z0 + 0.22)
    # discharge line (hot gas) to the bottom of the condenser, suction line from the evaporator
    c0 = cond_pts[0]
    kit.pipe('discharge', [top, (top[0] + 0.05, top[1] + 0.05, top[2] + 0.04), (c0[0] + 0.02, Y1 + 0.03, c0[2] - 0.02), c0], 0.0032, M['copper'])
    e = (0.28, Y1 - T - 0.035, FZ[0] + 0.07)
    kit.pipe('suction', [(x0 - 0.03, y0 + 0.03, z0 + 0.22), (x0 - 0.08, Y1 + 0.02, 0.4), (0.31, Y1 + 0.02, 1.0), (0.31, Y1 - 0.02, FZ[0] + 0.05), e], 0.0045, M['copper'])
    # filter drier at the condenser outlet, then the hair-thin capillary tube up to the freezer
    cend = cond_pts[-1]
    kit.cyl('drier', (cend[0] - 0.02, Y1 + 0.03, cend[2] + 0.06), 0.009, 0.11, M['copper'], bevel=0.003)
    kit.pipe('capillary', [(cend[0] - 0.02, Y1 + 0.03, cend[2] + 0.12), (cend[0], Y1 + 0.01, FZ[0] + 0.3), (-0.28, Y1 - T - 0.035, FZ[1] - 0.06)], 0.0012, M['copper'])

def build():
    kit.floor(M['floor'])
    cabinet(); door('fridge_door', ZB + 0.02, 1.16, True); door('freezer_door', 1.168, ZT, False)
    bins_and_food(); evaporator(); cp = condenser(); compressor(cp)
    if CUT: slice_all()
    return cp

SYSTEM = ('cond', 'wire', 'bracket', 'compressor', 'base', 'grommet', 'relay', 'label', 'discharge', 'suction', 'drier', 'capillary', 'evap', 'fin', 'skin', 'foam', 'liner', 'mc_', 'Plane', 'floor')
def slice_all():
    # his cutaways slice the whole object on one plane; the working parts (the refrigerant loop) stay whole
    import bpy
    from mathutils import Vector
    bpy.context.view_layer.update()
    for o in list(bpy.data.objects):
        if o.type != 'MESH' or o.hide_render or o.name.startswith(SYSTEM) or o.parent is not None and o.parent.type == 'EMPTY' and 'glb' in o.parent.name: continue
        xs = [(o.matrix_world @ Vector(c)).x for c in o.bound_box]
        if max(xs) <= CX: continue
        if min(xs) > CX: bpy.data.objects.remove(o); continue
        kit.cut(o, (CX + 1, 0, 1), (2, 2, 3))

if MAIN:
    cp = build()

    kit.studio('brown_photostudio_02', 0.5)
    if CUT:
        cam = kit.camera((3.5, -0.95, 1.05), (0.0, 0.08, 0.86), lens=52, fstop=5.6, shift_y=0.115)
    else:
        cam = kit.camera((2.4, -3.4, 1.3), (0.0, 0.0, 0.9), lens=55, fstop=5.6, shift_y=0.125)
    kit.area('key', (1.8, -2.4, 2.8), (0, 0, 0.9), 220, '#ffe6cc', 2.5)
    kit.area('rim', (-1.6, 2.0, 2.4), (0, 0, 0.9), 260, '#e6eef5', 1.6)
    kit.area('kick', (2.6, 1.2, 0.5), (0, 0, 0.9), 60, '#ffd9b8', 1.5)
    kit.glow_post()
    kit.anchors({'evaporator': (0.15, Y1 - T - 0.035, FZ[0] + 0.2), 'condenser': (0.27, Y1 + 0.045, 0.9),
                 'compressor': (-0.05, Y1 - 0.11, ZB + 0.2), 'capillary': (0.25, Y1 + 0.03, 1.4)}, OUT + '.anchors.json')
    kit.still(OUT)
