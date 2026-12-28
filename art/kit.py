"""Small modelling kit for the game's 3D cartoon art (Blender's Python module, bpy).
Units: a head is about 2 units tall. +X is screen right, +Z is up, the camera looks along +Y."""
import bpy, math, random
from mathutils import Vector, Matrix, Euler
from mathutils.bvhtree import BVHTree

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    MATS.clear()

MATS = {}
def rgb(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in c) + (1,)

def mat(color, rough=.45, sss=0, coat=0, emit=0, metal=0, alpha=1):
    k = (color, rough, sss, coat, emit, metal, alpha)
    if k in MATS: return MATS[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; c = rgb(color)
    b.inputs['Base Color'].default_value = c
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    b.inputs['Alpha'].default_value = alpha
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss
        b.inputs['Subsurface Radius'].default_value = (.35, .14, .07)
        b.inputs['Subsurface Scale'].default_value = .25
    if coat: b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .05
    if emit: b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = emit
    MATS[k] = m; return m

def add(me, m, smooth=True):
    o = bpy.data.objects.new('o', me); bpy.context.collection.objects.link(o)
    if m: me.materials.append(m)
    if smooth:
        for p in me.polygons: p.use_smooth = True
    return o

def mesh(v, f, m, smooth=True):
    me = bpy.data.meshes.new('m'); me.from_pydata(v, [], f); me.update(); return add(me, m, smooth)

def ball(loc, r, m, rot=(0, 0, 0), fn=None, seg=48, keep=None):
    """Sphere or ellipsoid. fn reshapes each unit-sphere point, keep drops faces (for eyelids and hair caps)."""
    r = (r, r, r) if isinstance(r, (int, float)) else r
    n, k = seg, seg // 2; v = []; f = []
    for i in range(k + 1):
        t = math.pi * i / k
        for j in range(n):
            a = 2 * math.pi * j / n
            v.append(Vector((math.sin(t) * math.cos(a), math.sin(t) * math.sin(a), math.cos(t))))
    for i in range(k):
        for j in range(n):
            q = [i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n]
            if keep is None or all(keep(v[x]) for x in q): f.append(q)
    pts = [(fn(p) if fn else p) for p in v]
    o = mesh([(p[0] * r[0], p[1] * r[1], p[2] * r[2]) for p in pts], f, m)
    w = o.modifiers.new('w', 'WELD'); w.merge_threshold = 1e-4
    o.location = loc; o.rotation_euler = rot; return o

def tube(pts, rad, m, closed=False, res=10):
    """Smooth round tube through points. rad is one number or one per point, 0 makes a pointed end."""
    c = bpy.data.curves.new('c', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = 1; c.bevel_resolution = 6
    c.resolution_u = res; c.use_fill_caps = True
    s = c.splines.new('BEZIER'); s.bezier_points.add(len(pts) - 1); s.use_cyclic_u = closed
    for i, (b, p) in enumerate(zip(s.bezier_points, pts)):
        b.co = p; b.handle_left_type = b.handle_right_type = 'AUTO'
        b.radius = rad if isinstance(rad, (int, float)) else rad[i]
    o = bpy.data.objects.new('t', c); bpy.context.collection.objects.link(o); c.materials.append(m); return o

def limb(pts, rad, m):
    """A tube with rounded ends."""
    r = rad if isinstance(rad, (list, tuple)) else [rad] * len(pts)
    return fuse([tube(pts, list(r), m), ball(pts[0], r[0], m), ball(pts[-1], r[-1], m)], m, .035, 4)

def loft(rings, m, n=48, cap=True):
    """Body shape from ellipses: (z, rx, ry, cx, cy)."""
    v = []; f = []
    for z, rx, ry, cx, cy in rings:
        for j in range(n):
            a = 2 * math.pi * j / n; v.append((cx + rx * math.cos(a), cy + ry * math.sin(a), z))
    for i in range(len(rings) - 1):
        for j in range(n): f.append([i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j])
    o = mesh(v, f, m); s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 1; return o

def box(loc, size, m, bevel=.04, rot=(0, 0, 0)):
    x, y, z = (s / 2 for s in size)
    v = [(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]
    o = mesh(v, [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], m, False)
    if bevel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 3; b.harden_normals = False
        for p in o.data.polygons: p.use_smooth = True
        o.modifiers.new('n', 'WEIGHTED_NORMAL')
    o.location = loc; o.rotation_euler = rot; return o

def bake(o):
    """World-space mesh data of an object with its modifiers applied."""
    dg = bpy.context.evaluated_depsgraph_get(); dg.update(); e = o.evaluated_get(dg)
    me = bpy.data.meshes.new_from_object(e, depsgraph=dg); me.transform(o.matrix_world); return me

def fuse(objs, m, voxel=.03, smooth=8):
    """Melt several shapes into one, like clay."""
    bpy.context.view_layer.update(); v = []; f = []
    for o in objs:
        me = bake(o); k = len(v); v += [tuple(p.co) for p in me.vertices]; f += [[i + k for i in p.vertices] for p in me.polygons]
        bpy.data.objects.remove(o)
    o = mesh(v, f, m); r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = voxel; r.use_smooth_shade = True
    s = o.modifiers.new('s', 'SMOOTH'); s.factor = .5; s.iterations = smooth
    me = bake(o); bpy.data.objects.remove(o); return add(me, None)

class Face:
    """Puts flat drawings (mouths, brows) onto the front of a head."""
    def __init__(self, head):
        bpy.context.view_layer.update(); me = bake(head)
        self.b = BVHTree.FromPolygons([p.co for p in me.vertices], [list(p.vertices) for p in me.polygons])
    def at(self, x, z, out=0):
        h, n, _, _ = self.b.ray_cast(Vector((x, -5, z)), Vector((0, 1, 0)))
        if h is None: h, n, _, _ = self.b.find_nearest(Vector((x, -.6, z)))
        return h + n * out
    def line(self, pts, rad, m, out=0):
        return tube([self.at(x, z, out) for x, z in pts], rad, m)
    def patch(self, top, bottom, m, out=.01, n=24, k=10, thick=.02):
        """Fills the area between two curves, each a function of t from 0 to 1 giving (x, z)."""
        v = []; f = []
        for i in range(n + 1):
            a, b = Vector(top(i / n)), Vector(bottom(i / n))
            for j in range(k + 1): p = a.lerp(b, j / k); v.append(self.at(p[0], p[1], out))
        for i in range(n):
            for j in range(k): q = i * (k + 1) + j; f.append([q, q + 1, q + k + 2, q + k + 1])
        return mesh(v, f, m)

def group(objs, loc=(0, 0, 0), rot=(0, 0, 0), s=1):
    e = bpy.data.objects.new('g', None); bpy.context.collection.objects.link(e)
    for o in objs:
        if o.parent is None: o.parent = e
    e.location = loc; e.rotation_euler = rot; e.scale = (s, s, s); return e

def lantern(loc, s, square, tri, tail, stick='#fff3c4', glow=.25, rot=(0, 0, 0), string=0, tails=True):
    """Vesak lantern: six squares and eight triangles, 24 sticks, paper tails."""
    P = [Vector(p) for p in [(x, y, 0) for x in (1, -1) for y in (1, -1)] + [(x, 0, z) for x in (1, -1) for z in (1, -1)] + [(0, y, z) for y in (1, -1) for z in (1, -1)]]
    out = []; tilt = Euler((math.radians(0), 0, math.radians(18))).to_matrix(); Q = [tilt @ p for p in P]
    ms, mt, mk = mat(square, .5, emit=glow), mat(tri, .5, emit=glow), mat(stick, .4)
    def face(ids, m):
        c = sum((Q[i] for i in ids), Vector()) / len(ids); n = c.normalized()
        u = (Q[ids[0]] - c).normalized(); w = n.cross(u); ids = sorted(ids, key=lambda i: math.atan2((Q[i] - c).dot(w), (Q[i] - c).dot(u)))
        out.append(mesh([Q[i] * .985 for i in ids], [list(range(len(ids)))], m, False))
        if len(ids) == 4:  # small paper star in the middle of each square
            st = [c * 1.01 + (u * math.cos(a) + w * math.sin(a)) * (.42 if k % 2 == 0 else .2) for k, a in enumerate(math.pi * k / 4 for k in range(8))]
            out.append(mesh(st, [list(range(8))], mt, False))
    for ax in range(3):
        for sg in (1, -1): face([i for i, p in enumerate(P) if p[ax] == sg], ms)
    for a in (1, -1):
        for b in (1, -1):
            for c in (1, -1): face([i for i, p in enumerate(P) if p[0] * a >= 0 and p[1] * b >= 0 and p[2] * c >= 0], mt)
    for i in range(12):
        for j in range(i):
            if abs((P[i] - P[j]).length - math.sqrt(2)) < .01: out.append(tube([Q[i], Q[j]], .045, mk))
    if tails:
        for k in range(7):
            x = -.72 + k * .24; L = 1.5 + (k % 2) * .35; wv = .12 * (1 if k % 2 else -1); y = -.25 + (k % 3) * .2
            v = []; 
            for i in range(9): t = i / 8; xx = x + wv * math.sin(t * 5) * t; yy = y + .12 * math.sin(t * 4 + k); z = -.95 - L * t; v += [(xx - .085, yy, z), (xx + .085, yy, z)]
            out.append(mesh(v, [[2*i, 2*i+1, 2*i+3, 2*i+2] for i in range(8)], mat(tail if k % 2 else square, .6)))
    if string: out.append(tube([(0, 0, 1), (0, 0, 1 + string / s)], .02, mat('#6b4a2f')))
    return group(out, loc, rot, s)

# name: (sky colour and strength, [(from, to, size, power, colour)])
LIGHTS = {
 'day': (('#ffffff', .85), [((-5, -8, 7), (0, 0, 0), 3.5, 1090, '#fff0d8'), ((6, -7, 2), (0, 0, 0), 5, 385, '#e6efff'), ((2.5, 3.5, 6), (0, 0, .5), 2, 240, '#ffd9a0')]),
 'night': (('#8a80d8', .62), [((.2, -4.2, -2.6), (0, 0, .4), 1.6, 190, '#d6ecff'), ((5, -3, 6), (0, 1, 0), 3, 420, '#b9a8ff'), ((-3.5, 2.5, 4.5), (0, 0, .5), 2, 260, '#ffd9b5')]),
 'kitchen': (('#7a68a8', .6), [((0, -.6, 4.6), (0, .4, -1), 1.0, 520, '#ffc06a'), ((-5, -7, 3), (0, 0, 0), 4, 260, '#ffb27a'), ((5, -6, 2), (0, 0, 0), 4, 170, '#8f9bff')]),
}
def render(path, w, h, spp=48, transparent=False, width=5.2, light='day', crop=None, trim=False):
    sky = LIGHTS[light][0]; sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = spp; sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 5; sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False
    sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .03
    sc.render.resolution_x, sc.render.resolution_y = w, h; sc.render.film_transparent = transparent
    sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.view_settings.exposure = .0
    wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes['Background']
    bg.inputs[0].default_value = rgb(sky[0]); bg.inputs[1].default_value = sky[1]
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); bpy.context.collection.objects.link(cam); sc.camera = cam
    cam.data.sensor_fit = 'HORIZONTAL'; cam.data.lens = 85; d = 85 / 36 * width
    cam.location = (0, -d, .5); cam.rotation_euler = (math.radians(90) - math.atan2(.5, d), 0, 0)
    def area(loc, to, size, power, color):
        l = bpy.data.lights.new('l', 'AREA'); l.size = size; l.energy = power; l.color = rgb(color)[:3]
        o = bpy.data.objects.new('l', l); bpy.context.collection.objects.link(o); o.location = loc
        o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    for l in LIGHTS[light][1]: area(*l)
    if crop: sc.render.use_border = True; sc.render.use_crop_to_border = trim; sc.render.border_min_x, sc.render.border_min_y, sc.render.border_max_x, sc.render.border_max_y = crop
    sc.render.filepath = path; bpy.ops.render.render(write_still=True)
