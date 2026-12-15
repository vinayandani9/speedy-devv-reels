# kit.py : shared Blender helpers for one-line-reel 3D shots (his look: product-shot light, real materials,
# shallow focus, object under the caption band). Import from a model script run with:
#   Blender --background --factory-startup --python <model.py> -- <args>
import bpy, bmesh, math, os, json
from mathutils import Vector

PROJ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *(['..'] * 8)))
ASSETS = os.path.join(PROJ, 'tools', '3d-assets')
ACC = '#e8a06a'

def lin(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def hexc(h): h = h.lstrip('#'); return tuple(lin(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)) + (1,)

def reset(w=1080, h=1920, samples=96):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_EEVEE'; sc.render.resolution_x, sc.render.resolution_y = w, h
    e = sc.eevee
    for k, v in (('use_raytracing', True), ('taa_render_samples', samples), ('use_shadows', True),
                 ('ray_tracing_method', 'SCREEN'), ('use_fast_gi', True)):
        try: setattr(e, k, v)
        except Exception: pass
    try: e.ray_tracing_options.use_denoise = True; e.ray_tracing_options.resolution_scale = '1'
    except Exception: pass
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
    sc.render.fps = 30; sc.view_settings.exposure = -0.6
    return sc

# ---------- materials (real-world values) ----------
_M = {}
def _p(m): return m.node_tree.nodes['Principled BSDF']
CLEAN = True   # his renders: no grain, no texture (De1g look.md). Surface bump noise read as noise on the fridge test, so it is off unless a shot sets kit.CLEAN = False
def mat(name, col, metal=0.0, rough=0.5, aniso=0.0, trans=0.0, ior=1.45, alpha=1.0, emit=None, estr=0.0,
        coat=0.0, sss=0.0, bump=0.0, scale=60.0, stretch=None):
    if name in _M: return _M[name]
    if CLEAN: bump = 0.0
    m = bpy.data.materials.new(name); m.use_nodes = True; b = _p(m); nt = m.node_tree
    b.inputs['Base Color'].default_value = hexc(col); b.inputs['Metallic'].default_value = metal
    b.inputs['Roughness'].default_value = rough; b.inputs['IOR'].default_value = ior
    if aniso: b.inputs['Anisotropic'].default_value = aniso
    if trans: b.inputs['Transmission Weight'].default_value = trans
    if coat: b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = 0.08
    if sss: b.inputs['Subsurface Weight'].default_value = sss
    if emit: b.inputs['Emission Color'].default_value = hexc(emit); b.inputs['Emission Strength'].default_value = estr
    if alpha < 1:
        b.inputs['Alpha'].default_value = alpha
        try: m.surface_render_method = 'BLENDED'
        except Exception: pass
    if bump or stretch:   # fine surface grain: brushed lines (stretched noise) or a soft orange-peel bump
        tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
        mp.inputs['Scale'].default_value = stretch or (scale, scale, scale)
        nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.0; nz.inputs['Detail'].default_value = 8
        nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], nz.inputs['Vector'])
        bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump or 0.15; bp.inputs['Distance'].default_value = 0.0005
        nt.links.new(nz.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
        if stretch:
            mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = rough * 0.8; mr.inputs['To Max'].default_value = rough * 1.25
            nt.links.new(nz.outputs['Fac'], mr.inputs['Value']); nt.links.new(mr.outputs['Result'], b.inputs['Roughness'])
    _M[name] = m; return m

def materials():
    return dict(
        steel=mat('steel', '#c8cbcf', metal=1.0, rough=0.28, aniso=0.6, stretch=(1.0, 900.0, 1.0), bump=0.05),
        enamel=mat('enamel', '#f2f2ef', rough=0.25, coat=0.4, bump=0.02),            # painted white steel
        liner=mat('liner', '#d6d5cf', rough=0.4, bump=0.03),                         # white ABS liner
        foam=mat('foam', '#cdbf96', rough=0.95, bump=0.6, scale=900.0),               # polyurethane insulation foam
        glass=mat('glass', '#ffffff', rough=0.02, trans=1.0, ior=1.5),
        clearplastic=mat('clearplastic', '#f4f8f8', rough=0.12, trans=0.92, ior=1.49),
        greyplastic=mat('greyplastic', '#8d9093', rough=0.45),
        rubber=mat('rubber', '#141414', rough=0.75),
        blackpaint=mat('blackpaint', '#101112', metal=0.4, rough=0.45),
        castiron=mat('castiron', '#16181a', metal=0.7, rough=0.5, bump=0.25, scale=300.0),
        copper=mat('copper', '#c46a3b', metal=1.0, rough=0.25),
        alu=mat('alu', '#b9bdc1', metal=1.0, rough=0.35),
        frost=mat('frost', '#f6f8fa', rough=0.85, sss=0.3, bump=0.8, scale=500.0),
        floor=mat('floor', '#1c130d', rough=0.45, bump=0.05),
        led=mat('led', '#ffffff', emit='#fff4e6', estr=8.0),
        glow=mat('glow', ACC, metal=0.6, rough=0.3, emit=ACC, estr=6.0),          # our accent: things that carry heat
        slate=mat('slate', '#181e20', metal=0.6, rough=0.55),                        # his cutaway body tone (sampled from De1g)
        darkalu=mat('darkalu', '#2a2d30', metal=1.0, rough=0.4),                    # matte dark aluminium
    )

# ---------- shapes ----------
def link(o): bpy.context.collection.objects.link(o); return o
def rbox(name, center, size, m, r=0.0, seg=5, parent=None):
    bpy.ops.mesh.primitive_cube_add(location=center); o = bpy.context.object; o.name = name
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2); bpy.ops.object.transform_apply(scale=True)
    if r:
        bv = o.modifiers.new('bv', 'BEVEL'); bv.width = r; bv.segments = seg; bv.limit_method = 'ANGLE'
        o.modifiers.new('wn', 'WEIGHTED_NORMAL'); bpy.ops.object.shade_smooth()
    o.data.materials.append(m)
    if parent: o.parent = parent
    return o
def cyl(name, center, r, depth, m, axis='Z', seg=48, bevel=0.0, parent=None):
    rot = {'Z': (0, 0, 0), 'X': (0, math.pi / 2, 0), 'Y': (math.pi / 2, 0, 0)}[axis]
    bpy.ops.mesh.primitive_cylinder_add(vertices=seg, radius=r, depth=depth, location=center, rotation=rot)
    o = bpy.context.object; o.name = name; bpy.ops.object.shade_smooth()
    if bevel:
        bv = o.modifiers.new('bv', 'BEVEL'); bv.width = bevel; bv.segments = 4; bv.limit_method = 'ANGLE'
        o.modifiers.new('wn', 'WEIGHTED_NORMAL')
    o.data.materials.append(m)
    if parent: o.parent = parent
    return o
def lathe(name, prof, center, m, seg=64, parent=None):
    """Turned shape from a (radius, z) profile, like a bottle or a compressor shell."""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    vs = [bm.verts.new((r, 0, z)) for r, z in prof]
    for a, b in zip(vs, vs[1:]): bm.edges.new((a, b))
    bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me)); o.location = center
    sc = o.modifiers.new('sc', 'SCREW'); sc.steps = seg; sc.render_steps = seg; sc.use_merge_vertices = True; sc.use_smooth_shade = True
    o.modifiers.new('wn', 'WEIGHTED_NORMAL'); me.materials.append(m)
    if parent: o.parent = parent
    return o
def pipe(name, pts, r, m, smooth=True, parent=None):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 8
    cu.use_fill_caps = True
    if smooth:
        sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts) - 1)
        for p, q in zip(sp.bezier_points, pts): p.co = q; p.handle_left_type = p.handle_right_type = 'AUTO'
    else:
        sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
        for p, q in zip(sp.points, pts): p.co = (q[0], q[1], q[2], 1)
    o = link(bpy.data.objects.new(name, cu)); cu.materials.append(m)
    if parent: o.parent = parent
    return o
def cut(target, center, size):
    """Boolean cut (the cutaway): removes a box region from target."""
    bpy.ops.mesh.primitive_cube_add(location=center); c = bpy.context.object; c.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    c.display_type = 'WIRE'; c.hide_render = True
    b = target.modifiers.new('cut', 'BOOLEAN'); b.operation = 'DIFFERENCE'; b.object = c; b.solver = 'EXACT'
    return c

def append_asset(asset_id, loc, scale=1.0, rot_z=0.0):
    """Bring a Poly Haven CC0 model in at real size."""
    d = os.path.join(ASSETS, 'polyhaven', asset_id)
    blend = [f for f in os.listdir(d) if f.endswith('.blend')][0]
    with bpy.data.libraries.load(os.path.join(d, blend), link=False) as (src, dst): dst.objects = src.objects
    objs = [o for o in dst.objects if o is not None]
    root = bpy.data.objects.new(asset_id, None); link(root)
    for o in objs:
        link(o)
        if o.parent is None: o.parent = root
    tex = os.path.join(d, 'textures')   # relink textures the .blend points at with its maker's old paths
    if os.path.isdir(tex):
        files = os.listdir(tex)
        for im in bpy.data.images:
            if im.filepath and not os.path.exists(bpy.path.abspath(im.filepath)):
                stem = os.path.splitext(os.path.basename(im.filepath))[0]
                hit = [f for f in files if os.path.splitext(f)[0].startswith(stem) or stem.startswith(os.path.splitext(f)[0].rsplit('_1k', 1)[0])]
                if not hit:   # same map kind (diff, rough, nor_gl, ao) under this asset's name
                    kind = stem.split(asset_id + '_')[-1]
                    hit = [f for f in files if kind in f]
                if hit: im.filepath = os.path.join(tex, hit[0]); im.reload()
    root.location = loc; root.scale = (scale, scale, scale); root.rotation_euler = (0, 0, rot_z)
    return root

# ---------- light, camera, look ----------
def studio(hdri='brown_photostudio_02', strength=0.6, bg='#0a0807'):
    """Real studio light from an HDRI, but a dark background like his frames."""
    sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; nt = w.node_tree
    p = os.path.join(ASSETS, 'polyhaven', hdri); f = [x for x in os.listdir(p) if x.endswith('.hdr')][0]
    env = nt.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(os.path.join(p, f))
    bgl = nt.nodes['Background']; bgl.inputs['Strength'].default_value = strength
    nt.links.new(env.outputs['Color'], bgl.inputs['Color'])
    dark = nt.nodes.new('ShaderNodeBackground'); dark.inputs['Color'].default_value = hexc(bg)
    lp = nt.nodes.new('ShaderNodeLightPath'); mix = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(lp.outputs['Is Camera Ray'], mix.inputs['Fac']); nt.links.new(bgl.outputs['Background'], mix.inputs[1])
    nt.links.new(dark.outputs['Background'], mix.inputs[2]); nt.links.new(mix.outputs['Shader'], nt.nodes['World Output'].inputs['Surface'])
def area(name, loc, target, energy, col='#ffffff', size=1.0):
    l = bpy.data.lights.new(name, 'AREA'); l.energy = energy; l.color = hexc(col)[:3]; l.size = size
    o = link(bpy.data.objects.new(name, l)); o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def camera(loc, target, lens=50, fstop=4.0, shift_y=0.125):
    sc = bpy.context.scene; cam = link(bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))); sc.camera = cam
    cam.data.lens = lens; cam.location = loc; cam.data.shift_y = shift_y
    d = Vector(target) - Vector(loc); cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    cam.data.dof.use_dof = True; cam.data.dof.focus_distance = d.length; cam.data.dof.aperture_fstop = fstop
    cam.data.sensor_width = 36
    return cam
def floor(m, size=30):
    bpy.ops.mesh.primitive_plane_add(size=size); o = bpy.context.object; o.data.materials.append(m); return o
def glow_post(threshold=10.0, size=5):
    sc = bpy.context.scene
    try:
        nt = bpy.data.node_groups.new('comp', 'CompositorNodeTree'); sc.compositing_node_group = nt
        rl = nt.nodes.new('CompositorNodeRLayers'); out = nt.nodes.new('NodeGroupOutput')
        nt.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor')
        g = nt.nodes.new('CompositorNodeGlare')
        for k, v in (('glare_type', 'FOG_GLOW'), ('quality', 'HIGH'), ('threshold', threshold), ('size', size)):
            try: setattr(g, k, v)
            except Exception: pass
        for k, v in (('Type', 'Fog Glow'), ('Quality', 'High'), ('Threshold', float(threshold)), ('Size', size / 9.0)):   # Blender 5: settings are node inputs
            if k in g.inputs:
                try: g.inputs[k].default_value = v
                except Exception as e: print('glare input', k, e)
        print('GLARE', [(i.name, getattr(i, 'default_value', None)) for i in g.inputs if i.name != 'Image'])
        nt.links.new(rl.outputs['Image'], g.inputs['Image']); nt.links.new(g.outputs['Image'], out.inputs[0])
    except Exception as e: print('glow off:', e)

def anchors(points, path):
    """Screen positions (1080x1920 px) of named 3D points, for the HTML labels."""
    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene; bpy.context.view_layer.update(); P = {}
    for k, v in points.items():
        c = world_to_camera_view(sc, sc.camera, Vector(v)); P[k] = [round(c.x * 1080), round((1 - c.y) * 1920)]
    json.dump(P, open(path, 'w')); return P
def still(path):
    bpy.context.scene.render.filepath = path; bpy.ops.render.render(write_still=True)

def append_glb(path, height, loc=(0, 0, 0), rot_z=0.0):
    """Bring a downloaded model (glTF/GLB) in, scaled to its real height in metres, standing on the floor at loc."""
    before = set(bpy.context.scene.objects); bpy.ops.import_scene.gltf(filepath=path)
    new = [o for o in bpy.context.scene.objects if o not in before]
    root = bpy.data.objects.new(os.path.basename(path), None); link(root)
    for o in new:
        if o.parent is None: o.parent = root
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in new if o.type == 'MESH' for c in o.bound_box]
    mn = Vector([min(p[i] for p in pts) for i in range(3)]); mx = Vector([max(p[i] for p in pts) for i in range(3)])
    s = height / (mx.z - mn.z); c = (mn + mx) / 2
    root.scale = (s, s, s); root.rotation_euler = (0, 0, rot_z)
    root.location = (loc[0] - c.x * s, loc[1] - c.y * s, loc[2] - mn.z * s)
    for o in new:   # downloaded files often mark solid parts as see-through; real appliances are opaque
        if o.type == 'MESH':
            for m in o.data.materials:
                if m and hasattr(m, 'surface_render_method') and m.blend_method != 'OPAQUE' and 'glass' not in m.name.lower():
                    try: m.surface_render_method = 'DITHERED'
                    except Exception: pass
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in new if o.type == 'MESH' for c in o.bound_box]
    size = [round(max(p[i] for p in pts) - min(p[i] for p in pts), 3) for i in range(3)]
    print('MODEL SIZE (m)', size); return root, size

# ---------- animation ----------
def ease_keys(obj, path, frames_vals):
    """Keyframe a property with his ease: power ease in and out on moves, flat on holds."""
    for f, v in frames_vals:
        setattr(obj, path, v); obj.keyframe_insert(path, frame=f)
    ad = obj.animation_data
    if ad and ad.action:
        for fc in getattr(ad.action, 'fcurves', []) or []:
            for k in fc.keyframe_points: k.interpolation = 'BEZIER'; k.easing = 'AUTO'; k.handle_left_type = k.handle_right_type = 'AUTO_CLAMPED'
def camera_path(cam, keys):
    """keys: [(frame, location, target, lens[, 'cut'])]; the camera aims at a moving target empty, like a real dolly.
    A key marked 'cut' is a hard cut (his cuts between cutaway scenes): the camera holds the previous key until that frame, then jumps."""
    tgt = link(bpy.data.objects.new('cam_target', None))
    c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
    cuts = set()
    prev = None
    for key in keys:
        f, loc, at, lens = key[:4]
        if len(key) > 4 and key[4] == 'cut' and prev is not None:
            for o, path, v in ((cam, 'location', prev[1]), (tgt, 'location', prev[2])):
                o.location = v; o.keyframe_insert(path, frame=f - 1)
            cam.data.lens = prev[3]; cam.data.keyframe_insert('lens', frame=f - 1); cuts.add(f - 1)
        prev = key
        cam.location = loc; cam.keyframe_insert('location', frame=f)
        tgt.location = at; tgt.keyframe_insert('location', frame=f)
        cam.data.lens = lens; cam.data.keyframe_insert('lens', frame=f)
        cam.data.dof.focus_object = tgt
    for o in (cam, tgt, cam.data):
        ad = o.animation_data
        if ad and ad.action:
            for fc in _fcurves(ad.action):
                for k in fc.keyframe_points:
                    k.interpolation = 'CONSTANT' if round(k.co.x) in cuts else 'BEZIER'; k.handle_left_type = k.handle_right_type = 'AUTO_CLAMPED'
    return tgt
def _fcurves(action):
    fc = getattr(action, 'fcurves', None)
    if fc is not None: return list(fc)
    out = []   # Blender 5 layered actions
    for layer in action.layers:
        for strip in layer.strips:
            for cb in strip.channelbags: out += list(cb.fcurves)
    return out
def dissolve(root, keys):
    """Fade every material under root through transparent: keys [(frame, opacity)]."""
    mats = set()
    for o in [root] + list(root.children_recursive):
        if o.type == 'MESH':
            for m in o.data.materials:
                if m: mats.add(m)
    for m in mats:
        m.use_nodes = True; nt = m.node_tree; out = [n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'][0]
        src = out.inputs['Surface'].links[0].from_socket if out.inputs['Surface'].links else None
        if src is None: continue
        tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(src, mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs['Surface'])
        try: m.surface_render_method = 'DITHERED'
        except Exception: pass
        for f, v in keys:
            mx.inputs['Fac'].default_value = v; mx.inputs['Fac'].keyframe_insert('default_value', frame=f)
def flow(path_obj, n, m, size=0.006, f0=0, f1=400, laps=3.0, phase=0.0):
    """Dashes travelling along a pipe (refrigerant moving): n small capsules following the curve, wrapping each lap."""
    objs = []; T = (f1 - f0) / laps
    for i in range(n):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=size); d = bpy.context.object
        d.scale = (1, 1, 2.2); d.data.materials.append(m); bpy.ops.object.shade_smooth()
        c = d.constraints.new('FOLLOW_PATH'); c.target = path_obj; c.use_fixed_location = True; c.use_curve_follow = True; c.forward_axis = 'FORWARD_Z'
        o0 = (i / n + phase) % 1.0
        c.offset_factor = o0; c.keyframe_insert('offset_factor', frame=f0)
        t = f0 + (1.0 - o0) * T          # first wrap
        while t < f1:
            c.offset_factor = 1.0; c.keyframe_insert('offset_factor', frame=t - 0.01)
            c.offset_factor = 0.0; c.keyframe_insert('offset_factor', frame=t)
            t += T
        c.offset_factor = ((f1 - f0) / T + o0) % 1.0; c.keyframe_insert('offset_factor', frame=f1)
        for fc in _fcurves(d.animation_data.action):
            for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
        objs.append(d)
    return objs
def show(objs, f_on, f_off=None):
    for o in objs:
        o.hide_render = True; o.keyframe_insert('hide_render', frame=0)
        o.hide_render = False; o.keyframe_insert('hide_render', frame=f_on)
        if f_off is not None: o.hide_render = True; o.keyframe_insert('hide_render', frame=f_off)
def track(points, f0, f1, path):
    """Per-frame screen positions (1080x1920 px) of named points or objects, for labels that follow parts."""
    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene; P = {k: [] for k in points}
    for f in range(f0, f1 + 1):
        sc.frame_set(f)
        for k, v in points.items():
            p = v.matrix_world.translation if hasattr(v, 'matrix_world') else Vector(v)
            c = world_to_camera_view(sc, sc.camera, p); P[k].append([round(c.x * 1080, 1), round((1 - c.y) * 1920, 1)])
    json.dump(P, open(path, 'w'))
def animation(path_dir, f0, f1, w=1080, h=1920, samples=64):
    sc = bpy.context.scene; sc.frame_start, sc.frame_end = f0, f1
    sc.render.resolution_x, sc.render.resolution_y = w, h
    try: sc.eevee.taa_render_samples = samples
    except Exception: pass
    sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = os.path.join(path_dir, '')
    bpy.ops.render.render(animation=True)
