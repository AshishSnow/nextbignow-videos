"""Cel-shaded low-poly 3D style test (OopsMyBusiness): Ferrari scarcity, full 33 s.
Toon = EEVEE Shader-to-RGB -> constant ColorRamp (2 tones) + inverted-hull ink outlines.
Usage: python3 heinz_cel.py <out_dir> [res_scale] [frame_start frame_end]"""
import bpy, math, sys, os
from mathutils import Vector
OUT = sys.argv[1]; SC = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
F0, F1 = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1, 1003)
FONT = '/home/claude/studio/fonts/doc/ArchivoCond-Black.ttf'
SERIF = '/home/claude/studio/fonts/doc/InstrumentSerif-Italic.ttf'
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; S.render.engine = 'BLENDER_EEVEE'
S.render.resolution_x, S.render.resolution_y = int(1080 * SC), int(1920 * SC); S.render.fps = 30
S.frame_start, S.frame_end = F0, F1; S.frame_step = 2
S.render.image_settings.file_format = 'PNG'; S.render.filepath = os.path.join(OUT, 'f_')
S.view_settings.view_transform = 'Standard'; S.view_settings.look = 'None'
try: S.eevee.taa_render_samples = 16
except Exception: pass
W = bpy.data.worlds.new('w'); S.world = W; W.use_nodes = True
W.node_tree.nodes['Background'].inputs[0].default_value = (0.03, 0.08, 0.25, 1); W.node_tree.nodes['Background'].inputs[1].default_value = 0.6

def hexc(h, a=1): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)
def srgb(c): return tuple((x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c[:3]) + (1,)

_mats = {}
def toon(lit, shade=None, name=None):
    key = (lit, shade)
    if key in _mats: return _mats[key]
    m = bpy.data.materials.new(name or f'toon_{len(_mats)}'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    d = nt.nodes.new('ShaderNodeBsdfDiffuse'); s2r = nt.nodes.new('ShaderNodeShaderToRGB'); cr = nt.nodes.new('ShaderNodeValToRGB')
    em = nt.nodes.new('ShaderNodeEmission'); out = nt.nodes.new('ShaderNodeOutputMaterial')
    d.inputs[0].default_value = (1, 1, 1, 1)
    L = srgb(hexc(lit)); Sh = srgb(hexc(shade)) if shade else tuple(x * 0.55 for x in L[:3]) + (1,)
    cr.color_ramp.interpolation = 'CONSTANT'; cr.color_ramp.elements[0].color = Sh; cr.color_ramp.elements[1].position = 0.42; cr.color_ramp.elements[1].color = L
    nt.links.new(d.outputs[0], s2r.inputs[0]); nt.links.new(s2r.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], em.inputs[0]); nt.links.new(em.outputs[0], out.inputs[0])
    _mats[key] = m; return m

INK = bpy.data.materials.new('ink'); INK.use_nodes = True; nt = INK.node_tree; nt.nodes.clear()
e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = srgb(hexc('#1a1022')); o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0], o.inputs[0])
INK.use_backface_culling = True

def finish(ob, lit, shade=None, ink=0.035):
    ob.data.materials.clear(); ob.data.materials.append(toon(lit, shade))
    if ink:
        ob.data.materials.append(INK)
        m = ob.modifiers.new('ink', 'SOLIDIFY'); m.thickness = ink; m.offset = 1; m.use_flip_normals = True; m.material_offset = 1
    return ob

def box(loc, size, lit, shade=None, bevel=0.0, rot=(0, 0, 0), ink=0.035):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); ob = bpy.context.object; ob.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    bpy.ops.object.transform_apply(scale=True)
    if bevel: b = ob.modifiers.new('bv', 'BEVEL'); b.width = bevel; b.segments = 2
    return finish(ob, lit, shade, ink)

def ball(loc, r, lit, shade=None, sub=2, ink=0.03):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc); ob = bpy.context.object
    return finish(ob, lit, shade, ink)

def cyl(loc, r, d, lit, shade=None, verts=16, rot=(0, 0, 0), ink=0.03):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=d, location=loc, rotation=rot); ob = bpy.context.object
    bpy.ops.object.shade_flat(); return finish(ob, lit, shade, ink)

def text(s, loc, size, lit, shade=None, extrude=0.08, rot=(math.radians(90), 0, 0), ink=0.012, align='CENTER', font=None):
    bpy.ops.object.text_add(location=loc, rotation=rot); ob = bpy.context.object
    ob.data.body = s; ob.data.size = size; ob.data.extrude = extrude; ob.data.align_x = align; ob.data.align_y = 'CENTER'
    try: ob.data.font = bpy.data.fonts.load(font or FONT, check_existing=True)
    except Exception: pass
    bpy.ops.object.convert(target='MESH'); ob = bpy.context.object
    return finish(ob, lit, shade, ink)

def bottle(loc, label='57', body='#d6302a', scale=1.0):
    """lathe a sauce bottle profile"""
    prof = [(0, 0), (0.42, 0), (0.46, 0.05), (0.46, 1.25), (0.40, 1.55), (0.20, 1.85), (0.16, 2.15), (0.18, 2.17), (0.18, 2.4), (0, 2.4)]
    me = bpy.data.meshes.new('bt'); verts = []; faces = []; N = 20
    for i in range(N):
        a = 2 * math.pi * i / N
        for (r, z) in prof: verts.append((r * math.cos(a), r * math.sin(a), z))
    P = len(prof)
    for i in range(N):
        for j in range(P - 1):
            a0 = i * P + j; b0 = ((i + 1) % N) * P + j; faces.append((a0, b0, b0 + 1, a0 + 1))
    me.from_pydata(verts, [], faces); me.update(); ob = bpy.data.objects.new('bottle', me); bpy.context.collection.objects.link(ob)
    ob.location = loc; ob.scale = (scale,) * 3
    finish(ob, body, '#8e1b1f', 0.025)
    cap = cyl((loc[0], loc[1], loc[2] + 2.42 * scale), 0.22 * scale, 0.26 * scale, '#f2efe6', '#b9b1a0', verts=14)
    lab = cyl((loc[0], loc[1] - 0.47 * scale, loc[2] + 0.75 * scale), 0.36 * scale, 0.04, '#f6f1e3', '#cfc4ab', verts=24, rot=(math.radians(90), 0, 0), ink=0.02)
    t = text(label, (loc[0], loc[1] - 0.52 * scale, loc[2] + 0.75 * scale), 0.5 * scale, '#241433', None, 0.02, ink=0)
    return [ob, cap, lab, t]

def tile(word, loc, w, col='#f2c14e', shade='#b5862a', size=0.62):
    b = box(loc, (w, 0.3, 0.9), col, shade, bevel=0.06, ink=0.04)
    t = text(word, (loc[0], loc[1] - 0.17, loc[2] - 0.02), size, '#2a1530', None, 0.04, ink=0)
    return [b, t]

def key(obs, attr, frames_vals, interp='BEZIER'):
    for ob in obs:
        base = getattr(ob, attr).copy()
        for f, v in frames_vals:
            setattr(ob, attr, base + Vector(v)); ob.keyframe_insert(attr, frame=f)
        setattr(ob, attr, base)
        if ob.animation_data:
            for fc in ob.animation_data.action.fcurves if hasattr(ob.animation_data.action, 'fcurves') else []:
                for kp in fc.keyframe_points: kp.interpolation = interp

def drop_in(obs, f, height=16, dur=8):
    for ob in obs:
        z = ob.location.z; ob.location.z = z + height; ob.keyframe_insert('location', frame=f)
        ob.location.z = z - 0.15; ob.keyframe_insert('location', frame=f + dur)
        ob.location.z = z; ob.keyframe_insert('location', frame=f + dur + 4)

def sun(rot, energy=3.0):
    bpy.ops.object.light_add(type='SUN', rotation=rot); l = bpy.context.object; l.data.energy = energy; l.data.angle = 0.05; return l

T = lambda s: int(round(s * 30)) + 1   # seconds -> frame

# =====================================================================================  Ferrari: fewer cars, on purpose
BLUE, BLUE_S = '#2457c5', '#173a8a'; FLOOR, FLOOR_S = '#e9e3f2', '#b7aecb'
RED, RED_S = '#e0261f', '#951414'; GOLD, GOLD_S = '#f2c14e', '#b5862a'; CRM = '#fff4e2'

def empty(loc):
    bpy.ops.object.empty_add(location=(0, 0, 0)); e = bpy.context.object; return e

def prism(name, prof, w, lit, shade=None, ink=0.03, y0=0.0):
    """extrude an (x,z) side profile across y (width w)"""
    me = bpy.data.meshes.new(name); n = len(prof); v = [(x, y0 - w / 2, z) for x, z in prof] + [(x, y0 + w / 2, z) for x, z in prof]
    f = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    me.from_pydata(v, [], f); me.update(); me.validate(); ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob)
    bpy.context.view_layer.objects.active = ob
    # make normals point outward
    import bmesh
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    return finish(ob, lit, shade, ink)

def car(loc, col=RED, shade=RED_S, scale=1.0, rz=0.0):
    """generic low-poly sports car, length along x, no badges"""
    root = empty(loc); parts = []
    body = [(-2.3, 0.28), (2.35, 0.28), (2.45, 0.55), (2.2, 0.78), (0.9, 0.92), (-1.6, 1.0), (-2.35, 0.95), (-2.45, 0.6)]
    parts.append(prism('body', body, 2.0, col, shade, 0.035))
    cab = [(-1.35, 0.95), (0.75, 0.92), (0.05, 1.42), (-0.95, 1.45), (-1.55, 1.05)]
    parts.append(prism('cab', cab, 1.6, '#1d2a4a', '#0e1528', 0.03))
    parts.append(box((-2.2, 0, 1.12), (0.5, 1.9, 0.08), col, shade, ink=0.025))                 # spoiler
    parts += [box((-2.2, s, 1.04), (0.12, 0.08, 0.16), '#222222', None, ink=0) for s in (-0.6, 0.6)]
    for x in (-1.45, 1.45):
        for y in (-1.0, 1.0):
            parts.append(cyl((x, y, 0.42), 0.42, 0.34, '#1b1b22', '#0b0b10', verts=14, rot=(math.radians(90), 0, 0), ink=0.025))
            parts.append(cyl((x, y * 1.06, 0.42), 0.22, 0.3, '#c9c9d6', '#8d8da0', verts=10, rot=(math.radians(90), 0, 0), ink=0))
    parts += [box((2.36, s, 0.62), (0.12, 0.42, 0.12), '#fff3b0', None, ink=0.015) for s in (-0.62, 0.62)]
    parts += [box((-2.42, s, 0.7), (0.1, 0.4, 0.1), '#ff5040', None, ink=0.015) for s in (-0.62, 0.62)]
    for p in parts: p.parent = root
    root.location = loc; root.scale = (scale,) * 3; root.rotation_euler.z = rz
    return root

def person(loc, shirt, skin='#f1c7a0', hair='#2a1a14', rz=0.0, s=1.0):
    root = empty(loc); ps = []
    ps.append(cyl((0, 0, 0.45), 0.22, 0.9, '#2b2f45', '#191b2a', verts=10))      # legs
    ps.append(cyl((0, 0, 1.25), 0.34, 0.8, shirt, None, verts=12))               # torso
    ps.append(ball((0, 0, 1.95), 0.3, skin, None, sub=2, ink=0.02))
    ps.append(ball((0, 0.04, 2.05), 0.29, hair, None, sub=2, ink=0))
    for p in ps: p.parent = root
    root.location = loc; root.rotation_euler.z = rz; root.scale = (s,) * 3; return root

def tile(word, loc, w, col=GOLD, shade=GOLD_S, size=0.62, font=None, tcol='#2a1530', h=0.9):
    b = box(loc, (w, 0.3, h), col, shade, bevel=0.06, ink=0.04)
    t = text(word, (loc[0], loc[1] - 0.17, loc[2] - 0.02), size, tcol, None, 0.04, ink=0, font=font)
    return [b, t]

SER = []
def word3d(s, loc, size, col=CRM, font=None, ext=0.12):
    o = text(s, loc, size, col, None, ext, ink=0.025, font=font)
    if font == SERIF: SER.append((s, col, o))
    return [o]

def fly_out(obs, f, up=7, dur=6):
    for ob in obs:
        ob.keyframe_insert('location', frame=f); z = ob.location.z; ob.location.z = z + up; ob.keyframe_insert('location', frame=f + dur); ob.location.z = z

def spin(ob, f0, f1, turns=1.0, a0=0.0):
    ob.rotation_euler.z = a0; ob.keyframe_insert('rotation_euler', frame=f0)
    ob.rotation_euler.z = a0 + 2 * math.pi * turns; ob.keyframe_insert('rotation_euler', frame=f1)

def room(V, wall=BLUE, wall_s=BLUE_S, floor=FLOOR, floor_s=FLOOR_S, w=22):
    box(V + Vector((0, 5, 9)), (w, 0.4, 22), wall, wall_s, ink=0)
    box(V + Vector((0, -8, -0.25)), (w + 20, 29, 0.5), floor, floor_s, ink=0.03)
    for x in (-7.5, -2.5, 2.5, 7.5):   # tall wall panels
        box(V + Vector((x, 4.75, 4.0)), (3.6, 0.1, 6.0), wall_s, wall_s, ink=0.02)

# ---------- SET A (0 - 4.4 s): showroom, hero car on turntable, title in frame 1 ----------
A = Vector((0, 0, 0)); room(A)
cyl(A + Vector((0, 0.4, 0.06)), 3.6, 0.12, '#cfc6e0', '#9d93b6', verts=40, ink=0.03)
hero = car(A + Vector((0, 0.4, 0.12)), scale=1.0, rz=math.radians(-25)); spin(hero, T(0), T(4.4), 0.35, math.radians(-25))
word3d('Why Ferrari makes', A + Vector((0, -0.5, 7.05)), 0.62, CRM, SERIF, 0.06)
ta = tile('FEWER CARS', A + Vector((0, -0.5, 6.05)), 5.4, size=0.95, h=1.15)
word3d('on purpose.', A + Vector((0, -0.5, 4.95)), 0.8, '#ffd166', SERIF, 0.08)
for i, (x, z) in enumerate(((-4.6, 2.2), (4.6, 2.6), (-3.8, 5.2), (4.0, 5.6))):   # sparkle diamonds
    d = ball(A + Vector((x, 1.5, z)), 0.16, '#ffffff', None, sub=1, ink=0)

# ---------- SET B (4.4 - 14.1 s): 2012 record, then the cut ----------
B = Vector((40, 0, 0)); room(B, '#1f8a7a', '#145c51')
row = []
for i in range(7):
    c = car(B + Vector((-6.6 + i * 2.2, 1.0, 0.0)), scale=0.6, rz=math.radians(90)); row.append(c)
    drop_in([c], T(6.6) + i * 2, height=30, dur=6)
box(B + Vector((0, 1.0, 0.02)), (16.5, 2.4, 0.04), '#f7f3ff', None, ink=0.02)
hole = box(B + Vector((6.6, 1.0, 0.03)), (1.6, 2.0, 0.05), '#140d22', None, ink=0)
hole.scale = (0.01, 0.01, 1); hole.keyframe_insert('scale', frame=T(10.9)); hole.scale = (1, 1, 1); hole.keyframe_insert('scale', frame=T(11.2))
last = row[-1]; last.keyframe_insert('location', frame=T(11.25)); last.location.z -= 4; last.keyframe_insert('location', frame=T(11.6)); last.location.z += 4
y12 = tile('2012', B + Vector((-2.2, -0.2, 6.6)), 2.8, size=0.85); drop_in(y12, T(4.5))
rec = tile('7,318', B + Vector((1.8, -0.2, 6.6)), 3.2, '#ffffff', '#c9c1b5', size=0.85); drop_in(rec, T(6.9))
rtag = word3d('a record', B + Vector((1.8, -0.2, 5.55)), 0.62, CRM, SERIF, 0.06); drop_in(rtag, T(7.0))
fly_out(rec + rtag, T(11.9))
cut = tile('BELOW 7,000', B + Vector((1.8, -0.2, 6.6)), 4.6, RED, RED_S, size=0.8, tcol=CRM); drop_in(cut, T(12.0))
# ---------- SET C (14.1 - 18.6 s): exclusivity: pedestal, rope, spotlight ----------
C = Vector((80, 0, 0)); room(C, '#5a2bb0', '#3c1b7c', '#2a1f45', '#191230')
cyl(C + Vector((0, 0.8, 0.02)), 3.4, 0.04, '#fff1c4', None, verts=40, ink=0)          # spotlight pool
cyl(C + Vector((0, 0.8, 0.35)), 2.8, 0.7, '#f4efe6', '#bcb3a3', verts=32, ink=0.03)   # pedestal
c3 = car(C + Vector((0, 0.8, 0.7)), scale=0.9, rz=math.radians(-30)); spin(c3, T(14.1), T(18.6), 0.25, math.radians(-30))
for x in (-3.6, 3.6):
    cyl(C + Vector((x, -2.2, 0.8)), 0.12, 1.6, GOLD, GOLD_S, verts=10); ball(C + Vector((x, -2.2, 1.65)), 0.2, GOLD, GOLD_S, sub=2)
rope = cyl(C + Vector((0, -2.2, 1.3)), 0.09, 7.2, '#c41f3a', '#801225', verts=10, rot=(0, math.radians(90), 0))
ex = word3d('exclusivity', C + Vector((0, -0.6, 5.9)), 1.35, '#ffd166', SERIF, 0.14); drop_in(ex, T(16.2))
# ---------- SET D (18.6 - 27.0 s): the founder's rule: 5 buyers, 4 cars ----------
D = Vector((120, 0, 0)); room(D, '#e0752a', '#a44d14')
shirts = ['#3aa860', '#f2c14e', '#4f8fe0', '#e8402f', '#b06ad9']
for i in range(5):
    person(D + Vector((-5.8 + i * 2.2, -1.6, 0.0)), shirts[i], rz=math.radians(0), s=0.75)
for i in range(4):
    car(D + Vector((-5.8 + i * 2.2, 1.6, 0.0)), scale=0.5, rz=math.radians(90))
gap = box(D + Vector((-5.8 + 4 * 2.2, 1.6, 0.04)), (1.3, 2.6, 0.04), '#ffffff', None, ink=0)
gap.scale = (0.01, 0.01, 1); gap.keyframe_insert('scale', frame=T(24.7)); gap.scale = (1, 1, 1); gap.keyframe_insert('scale', frame=T(25.0))
q = word3d('?', D + Vector((-5.8 + 4 * 2.2, 1.6, 1.4)), 1.4, '#ffffff', FONT, 0.2); drop_in(q, T(25.0), height=30)
f1 = word3d('the founder\'s rule', D + Vector((0, -0.4, 6.9)), 0.8, CRM, SERIF, 0.08); drop_in(f1, T(19.6))
oc = tile('ONE CAR LESS', D + Vector((0, -0.4, 5.85)), 5.8, size=0.9, h=1.1); drop_in(oc, T(24.8))
f2 = word3d('than demand.', D + Vector((0, -0.4, 4.85)), 0.75, CRM, SERIF, 0.08); drop_in(f2, T(26.2))
# ---------- SET E (27.0 - 31.3 s): the wait: hourglass + queue ----------
E = Vector((160, 0, 0)); room(E, '#1f8a7a', '#145c51')
for z in (0.15, 4.85):
    cyl(E + Vector((0, 0.5, z)), 1.7, 0.3, '#8f5a2c', '#5e3a1b', verts=16)
for a in (0, 2.1, 4.2):
    cyl(E + Vector((1.45 * math.cos(a), 0.5 + 1.45 * math.sin(a), 2.5)), 0.08, 4.5, '#8f5a2c', '#5e3a1b', verts=8)
bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=0.05, radius2=1.2, depth=2.1, location=E + Vector((0, 0.5, 3.6))); g1 = finish(bpy.context.object, '#bfe6ff', '#86c2ea', 0.02)
bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=1.2, radius2=0.05, depth=2.1, location=E + Vector((0, 0.5, 1.35))); g2 = finish(bpy.context.object, '#bfe6ff', '#86c2ea', 0.02)
bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=1.12, radius2=0.05, depth=1.0, location=E + Vector((0, 0.2, 0.85))); sand = finish(bpy.context.object, GOLD, GOLD_S, 0.02)
sand.scale = (0.3, 0.3, 0.3); sand.keyframe_insert('scale', frame=T(27.0)); sand.scale = (1, 1, 1); sand.keyframe_insert('scale', frame=T(31.3))
for i in range(4):
    person(E + Vector((-5.8 + i * 1.3, -1.5, 0.0)), shirts[i], rz=math.radians(-20), s=0.85)
    person(E + Vector((2.4 + i * 1.3, -1.5, 0.0)), shirts[(i + 2) % 5], rz=math.radians(20), s=0.85)
w1 = tile('THEY WAIT', E + Vector((0, -0.4, 7.0)), 4.6, '#ffffff', '#c9c1b5', size=0.9); drop_in(w1, T(27.6))
w2 = word3d('and want it more.', E + Vector((0, -0.4, 5.95)), 0.75, '#ffd166', SERIF, 0.08); drop_in(w2, T(29.9))
# ---------- SET F (31.3 - 33.4 s): payoff ----------
F = Vector((200, 0, 0)); room(F)
cyl(F + Vector((0, 0.4, 0.06)), 3.6, 0.12, '#cfc6e0', '#9d93b6', verts=40, ink=0.03)
cf = car(F + Vector((0, 0.4, 0.12)), rz=math.radians(-150)); spin(cf, T(31.3), T(33.5), 0.15, math.radians(-150))
p1 = tile('FEWER CARS.', F + Vector((0, -0.5, 6.2)), 5.6, size=0.95, h=1.15); drop_in(p1, T(31.4))
p2 = word3d('more desire.', F + Vector((0, -0.5, 5.0)), 0.95, '#ffd166', SERIF, 0.1); drop_in(p2, T(32.5))

# ---------------- lights + camera ----------------
sun((math.radians(55), math.radians(0), math.radians(-60)), 3.4)
bpy.ops.object.camera_add(); cam = bpy.context.object; S.camera = cam; cam.data.lens = 30
def shot(f, loc, look):
    cam.location = loc; d = Vector(look) - Vector(loc); cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
CUTS = []
def seq(t0, t1, V, p0, l0, p1, l1):
    shot(T(t0), V + Vector(p0), V + Vector(l0)); shot(T(t1) - 1, V + Vector(p1), V + Vector(l1)); CUTS.append(T(t1) - 1)
seq(0.0, 4.4, A, (0, -12.5, 3.6), (0, 0, 4.2), (0.8, -10.8, 3.3), (0, 0, 4.1))
seq(4.4, 10.9, B, (-3.0, -12, 4.6), (-1.0, 1, 3.4), (1.2, -11.5, 4.4), (1.0, 1, 3.4))
seq(10.9, 14.1, B, (4.5, -9.5, 3.0), (3.0, 1, 3.6), (3.6, -10.5, 3.4), (2.2, 1, 3.9))
seq(14.1, 18.6, C, (0, -12.5, 3.2), (0, 0.5, 3.6), (0, -10.5, 2.8), (0, 0.5, 3.4))
seq(18.6, 24.6, D, (-3.5, -13, 6.0), (-1.5, 0.5, 3.2), (-0.5, -13.5, 6.2), (-0.5, 0.5, 3.3))
seq(24.6, 27.0, D, (1.5, -12.5, 6.0), (0.5, 0.5, 3.4), (0.8, -13.5, 6.2), (0.0, 0.5, 3.5))
seq(27.0, 31.3, E, (0, -13.5, 3.8), (0, 0.5, 4.2), (0, -12.0, 3.6), (0, 0.5, 4.1))
seq(31.3, 33.5, F, (0, -12.5, 3.6), (0, 0, 4.2), (0, -11.0, 3.4), (0, 0, 4.1))
act = cam.animation_data.action
fcs = act.fcurves if hasattr(act, 'fcurves') else [fc for l in act.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]
for fc in fcs:
    for kp in fc.keyframe_points:
        if int(kp.co.x) in CUTS: kp.interpolation = 'CONSTANT'
        else: kp.interpolation = 'LINEAR'
if os.environ.get('PROJ'):
    import json
    from bpy_extras.object_utils import world_to_camera_view
    out = {}
    for fr in range(1, 1004, 2):
        S.frame_set(fr); dg = bpy.context.evaluated_depsgraph_get(); row = []
        for (w, col, o) in SER:
            oe = o.evaluated_get(dg)
            pts = [world_to_camera_view(S, cam, oe.matrix_world @ Vector(c)) for c in oe.bound_box]
            if min(p.z for p in pts) <= 0: continue
            xs = [p.x * 1080 for p in pts]; ys = [(1 - p.y) * 1920 for p in pts]
            x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
            if x1 < 0 or x0 > 1080 or y1 < 0 or y0 > 1920: continue
            row.append([w, col, round(x0,1), round(y0,1), round(x1,1), round(y1,1)])
        out[fr] = row
    json.dump(out, open(os.environ['PROJ'], 'w')); print('PROJ OK'); sys.exit(0)
if os.environ.get('FRAMES'):
    for fr in map(int, os.environ['FRAMES'].split(',')):
        S.frame_set(fr); S.render.filepath = os.path.join(OUT, f't_{fr:04d}.png'); bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
print('DONE')
