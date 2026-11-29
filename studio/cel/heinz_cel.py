"""Cel-shaded low-poly 3D style test (OopsMyBusiness): Heinz 57, first 11 s.
Toon = EEVEE Shader-to-RGB -> constant ColorRamp (2 tones) + inverted-hull ink outlines.
Usage: python3 heinz_cel.py <out_dir> [res_scale] [frame_start frame_end]"""
import bpy, math, sys, os
from mathutils import Vector
OUT = sys.argv[1]; SC = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
F0, F1 = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1, 330)
FONT = '/home/claude/studio/fonts/doc/ArchivoCond-Black.ttf'
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; S.render.engine = 'BLENDER_EEVEE'
S.render.resolution_x, S.render.resolution_y = int(1080 * SC), int(1920 * SC); S.render.fps = 30
S.frame_start, S.frame_end = F0, F1; S.frame_step = 2
S.render.image_settings.file_format = 'PNG'; S.render.filepath = os.path.join(OUT, 'f_')
S.view_settings.view_transform = 'Standard'; S.view_settings.look = 'None'
try: S.eevee.taa_render_samples = 16
except Exception: pass
W = bpy.data.worlds.new('w'); S.world = W; W.use_nodes = True
W.node_tree.nodes['Background'].inputs[0].default_value = (0.09, 0.04, 0.2, 1); W.node_tree.nodes['Background'].inputs[1].default_value = 0.6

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

def text(s, loc, size, lit, shade=None, extrude=0.08, rot=(math.radians(90), 0, 0), ink=0.012, align='CENTER'):
    bpy.ops.object.text_add(location=loc, rotation=rot); ob = bpy.context.object
    ob.data.body = s; ob.data.size = size; ob.data.extrude = extrude; ob.data.align_x = align; ob.data.align_y = 'CENTER'
    try: ob.data.font = bpy.data.fonts.load(FONT)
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

def drop_in(obs, f, height=6, dur=8):
    for ob in obs:
        z = ob.location.z; ob.location.z = z + height; ob.keyframe_insert('location', frame=f)
        ob.location.z = z - 0.15; ob.keyframe_insert('location', frame=f + dur)
        ob.location.z = z; ob.keyframe_insert('location', frame=f + dur + 4)

def sun(rot, energy=3.0):
    bpy.ops.object.light_add(type='SUN', rotation=rot); l = bpy.context.object; l.data.energy = energy; l.data.angle = 0.05; return l

T = lambda s: int(round(s * 30)) + 1   # seconds -> frame

# ---------------- SET A: purple kitchen, bottle hero (0 - 4.3 s) ----------------
A = Vector((0, 0, 0))
box(A + Vector((0, 4, 4)), (16, 0.4, 12), '#6d33b5', '#4b2187', ink=0)            # back wall
box(A + Vector((0, 0.5, -0.25)), (16, 9, 0.5), '#c98a4b', '#8f5a2c', ink=0.03)      # counter
for i, x in enumerate((-5.5, -3.2, 3.2, 5.5)):                                      # wall tiles
    box(A + Vector((x, 3.75, 2.2)), (1.8, 0.1, 1.8), '#7e45c9', '#5a2a9c', ink=0.02)
for (x, y, r) in ((-1.9, -0.6, 0.34), (-1.4, 0.4, 0.3), (1.8, -0.4, 0.36), (2.3, 0.6, 0.28)):
    tm = ball(A + Vector((x, y, r)), r, '#e8402f', '#a0221c', sub=2); cyl(A + Vector((x, y, 2 * r)), 0.06, 0.06, '#3c9a4a', '#246b31', verts=6)
box(A + Vector((-6.2, 2.4, 3.2)), (2.6, 2.4, 6.4), '#e9e4f4', '#b3a9cc', bevel=0.12)      # fridge
box(A + Vector((-5.2, 1.15, 3.6)), (0.15, 0.2, 1.4), '#9c93b5', None, ink=0.02)                 # handle
box(A + Vector((4.6, 3.5, 3.4)), (4.0, 0.6, 0.2), '#8f5a2c', '#5e3a1b', ink=0.03)              # shelf
for i, (x, c) in enumerate(((3.2, '#f2c14e'), (3.9, '#3aa860'), (4.6, '#e8402f'), (5.3, '#f28c28'), (6.0, '#4f8fe0'))):
    cyl(A + Vector((x, 3.4, 3.85)), 0.26, 0.7, c, None, verts=10)
box(A + Vector((1.5, 3.75, 6.4)), (3.2, 0.2, 2.0), '#9fd8ff', '#6fb4e8', bevel=0.05, ink=0.05)  # window
hero = bottle(A + Vector((0, 0, 0)), '57', scale=1.35)
ttl = tile('57', A + Vector((-1.25, -0.6, 5.2)), 1.5, size=0.8) + tile('MEANS', A + Vector((1.0, -0.6, 5.2)), 2.7, size=0.8) + tile('NOTHING.', A + Vector((0, -0.6, 4.1)), 3.9, '#ffffff', '#c9c1b5', size=0.85)
drop_in(ttl[0:2], T(0.3)); drop_in(ttl[2:4], T(0.55)); drop_in(ttl[4:6], T(3.3))
for ob in hero:   # little hop + spin on "fifty seven"
    ob.rotation_euler.z = 0; ob.keyframe_insert('rotation_euler', frame=T(0.0)); ob.rotation_euler.z = math.radians(360); ob.keyframe_insert('rotation_euler', frame=T(1.0))

# ---------------- SET B: 1892 shoe shop poster (4.3 - 9.4 s) ----------------
B = Vector((40, 0, 0))
box(B + Vector((0, 4, 4)), (18, 0.4, 12), '#e7c27a', '#b38e4c', ink=0)
box(B + Vector((0, 0.5, -0.25)), (18, 9, 0.5), '#7b4a2a', '#4e2c17', ink=0.03)
box(B + Vector((0, 3.7, 3.3)), (6.4, 0.2, 3.6), '#f7efdc', '#cdbf9f', bevel=0.04, ink=0.05)   # poster
text('21 STYLES', B + Vector((0, 3.55, 3.9)), 1.25, '#b3242a', None, 0.03, ink=0)
text('OF SHOES', B + Vector((0, 3.55, 2.75)), 0.8, '#2a1530', None, 0.03, ink=0)
shoes = []
for i in range(7):
    x = -4.5 + i * 1.5; c = ('#6b3a1e', '#2e2a33', '#8b5a2b', '#5a2f1b', '#3b3340', '#7a4425', '#2f2630')[i]
    s1 = box(B + Vector((x, 3.2, 1.42)), (0.9, 0.42, 0.34), c, None, bevel=0.08, ink=0.03)
    s2 = box(B + Vector((x - 0.25, 3.2, 1.72)), (0.4, 0.4, 0.5), c, None, bevel=0.08, ink=0.03)
    shoes += [s1, s2]
box(B + Vector((0, 3.25, 1.05)), (11.5, 1.1, 0.25), '#5a341c', '#3a2010', ink=0.03)
yr = tile('1892', B + Vector((0, 1.5, 6.0)), 2.6, size=0.85)
drop_in(yr, T(4.45))
for i in range(0, len(shoes), 2): drop_in(shoes[i:i + 2], T(7.2) + i, height=3, dur=6)

# ---------------- SET C: "his own number" (9.4 - 11 s) ----------------
C = Vector((80, 0, 0))
box(C + Vector((0, 4, 4)), (16, 0.4, 12), '#6d33b5', '#4b2187', ink=0)
box(C + Vector((0, 0.5, -0.25)), (16, 9, 0.5), '#c98a4b', '#8f5a2c', ink=0.03)
bq = bottle(C + Vector((0, 0, 0)), '?', scale=1.35)
n5 = text('5', C + Vector((-1.6, -0.2, 2.2)), 1.6, '#f2c14e', '#b5862a', 0.25, ink=0.03)
n7 = text('7', C + Vector((1.6, -0.2, 2.2)), 1.6, '#f2c14e', '#b5862a', 0.25, ink=0.03)
drop_in([n5], T(9.6), height=5); drop_in([n7], T(9.9), height=5)

# ---------------- lights + camera ----------------
sun((math.radians(55), math.radians(0), math.radians(-60)), 3.4)
bpy.ops.object.camera_add(); cam = bpy.context.object; S.camera = cam; cam.data.lens = 32
def shot(f, loc, look):
    cam.location = loc; d = Vector(look) - Vector(loc); cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
# A: low push-in
shot(T(0), A + Vector((0, -9.0, 1.4)), A + Vector((0, 0, 2.9))); shot(T(4.25), A + Vector((0.5, -6.8, 1.2)), A + Vector((0, 0, 2.9)))
# B: slow truck right across the shop
shot(T(4.3), B + Vector((-2.5, -10, 2.6)), B + Vector((-1.5, 2, 2.8))); shot(T(9.35), B + Vector((2.0, -9.2, 2.2)), B + Vector((1.0, 2, 2.4)))
# C: fast push to the "?"
shot(T(9.4), C + Vector((0, -9.5, 2.4)), C + Vector((0, 0, 1.9))); shot(T(11.0), C + Vector((0, -6.4, 1.6)), C + Vector((0, 0, 1.6)))
# hard cuts between sets: constant interpolation on the frame right before each cut
if cam.animation_data and cam.animation_data.action:
    act = cam.animation_data.action
    fcs = act.fcurves if hasattr(act, 'fcurves') else [fc for l in act.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]
    for fc in fcs:
        for kp in fc.keyframe_points:
            if int(kp.co.x) in (T(4.25), T(9.35)): kp.interpolation = 'CONSTANT'
bpy.ops.render.render(animation=True)
print('DONE')
