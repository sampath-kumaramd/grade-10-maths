"""Film-style characters: soft shapes from distance fields, painted skin, real hair strands, woven cloth."""
import numpy as np
from skimage.measure import marching_cubes
from kit import *
A = np.array

# ---- distance-field clay -------------------------------------------------
class Clay:
    def __init__(self, lo, hi, step):
        self.lo, self.step = A(lo, np.float32), step
        ax = [np.arange(l, h, step, np.float32) for l, h in zip(lo, hi)]
        self.X, self.Y, self.Z = np.meshgrid(*ax, indexing='ij', sparse=True)
    def ell(self, c, r):
        x, y, z = self.X - c[0], self.Y - c[1], self.Z - c[2]; r = A(r, np.float32)
        k0 = np.sqrt((x / r[0]) ** 2 + (y / r[1]) ** 2 + (z / r[2]) ** 2); k1 = np.sqrt((x / r[0] ** 2) ** 2 + (y / r[1] ** 2) ** 2 + (z / r[2] ** 2) ** 2)
        return k0 * (k0 - 1) / np.maximum(k1, 1e-5)
    def cap(self, a, b, ra, rb=None, sx=(1, 1, 1)):
        """Rounded limb from a to b."""
        rb = ra if rb is None else rb; a, b = A(a, np.float32), A(b, np.float32); d = b - a
        x, y, z = self.X - a[0], self.Y - a[1], self.Z - a[2]; t = np.clip((x * d[0] + y * d[1] + z * d[2]) / (d @ d), 0, 1)
        return np.sqrt(((x - d[0] * t) / sx[0]) ** 2 + ((y - d[1] * t) / sx[1]) ** 2 + ((z - d[2] * t) / sx[2]) ** 2) - (ra + (rb - ra) * t)
    def path(self, pts, rad, k=.03):
        d = None
        for i in range(len(pts) - 1): e = self.cap(pts[i], pts[i + 1], rad[i], rad[i + 1]); d = e if d is None else smin(d, e, k)
        return d
    def mesh(self, d, m, paint=None, smooth=2):
        d = np.array(np.broadcast_to(d, (self.X.shape[0], self.Y.shape[1], self.Z.shape[2])), np.float32)
        v, f, _, _ = marching_cubes(d, 0); v = v * self.step + self.lo
        me = bpy.data.meshes.new('clay'); me.from_pydata(v.tolist(), [], f.tolist()); me.update()
        if paint is not None: colour(me, paint(v))
        o = add(me, m); s = o.modifiers.new('s', 'SMOOTH'); s.factor = .5; s.iterations = smooth; o['v'] = 0; o_v[o.name] = v; return o
o_v = {}
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h)
def smax(a, b, k): return -smin(-a, -b, k)
def lin(h): return A(rgb(h)[:3])
def mix(c, h, w): w = np.clip(w, 0, 1)[:, None]; return c * (1 - w) + lin(h) * w
def colour(me, c):
    a = me.color_attributes.new('paint', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[c, np.ones(len(c))].astype(np.float32).ravel())
def g3(v, c, s): return np.exp(-(((v - A(c)) / A(s)) ** 2).sum(1))

def painted(name, rough=.45, sss=0, coat=0, bump=0, scale=40, weave=False, sheen=0, base=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links; b = N['Principled BSDF']
    if base: b.inputs['Base Color'].default_value = rgb(base)
    else: a = N.new('ShaderNodeVertexColor'); a.layer_name = 'paint'; L.new(a.outputs[0], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .03
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.5, .16, .08); b.inputs['Subsurface Scale'].default_value = .16
    if sheen: b.inputs['Sheen Weight'].default_value = sheen; b.inputs['Sheen Roughness'].default_value = .4
    if bump:
        tc = N.new('ShaderNodeTexCoord'); bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .02
        if weave:
            w = [N.new('ShaderNodeTexWave') for _ in range(2)]; ad = N.new('ShaderNodeMath'); ad.operation = 'ADD'
            for i, q in enumerate(w): q.bands_direction = ('X', 'Z')[i]; q.inputs['Scale'].default_value = scale; q.inputs['Distortion'].default_value = .6; L.new(tc.outputs['Object'], q.inputs['Vector']); L.new(q.outputs['Fac'], ad.inputs[i])
            L.new(ad.outputs[0], bp.inputs['Height'])
        else: t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = scale; t.inputs['Detail'].default_value = 3; L.new(tc.outputs['Object'], t.inputs['Vector']); L.new(t.outputs['Fac'], bp.inputs['Height'])
        L.new(bp.outputs[0], b.inputs['Normal'])
    return m

# ---- hair ----------------------------------------------------------------
def hair_mat(h, rough=.32):
    m = bpy.data.materials.new('hair'); m.use_nodes = True; nt = m.node_tree; o = nt.nodes['Material Output']; p = nt.nodes.new('ShaderNodeBsdfHairPrincipled')
    p.parametrization = 'COLOR'; p.inputs['Color'].default_value = rgb(h); p.inputs['Roughness'].default_value = rough; p.inputs['Radial Roughness'].default_value = .45
    for n, q in (('Random Roughness', .25),): p.inputs[n].default_value = q
    nt.links.new(p.outputs[0], o.inputs[0]); return m
def strands(P, m, r=.0075, tip=.12):
    """P: strands x points x 3"""
    n, k, _ = P.shape; h = bpy.data.hair_curves.new('h'); h.add_curves([k] * n); h.points.foreach_set('position', P.astype(np.float32).ravel())
    R = np.tile(r * np.linspace(1, 0, k) ** .6 * (1 - tip) + r * tip, n).astype(np.float32); h.points.foreach_set('radius', R)
    o = bpy.data.objects.new('hair', h); h.materials.append(m); bpy.context.collection.objects.link(o); return o
def clump(P, rng, count, tight=.8, power=1.3):
    """Pulls strands together towards their tips so they read as locks."""
    from scipy.spatial import cKDTree
    n, k, _ = P.shape; g = rng.choice(n, count, replace=False); _, i = cKDTree(P[g, 0]).query(P[:, 0]); t = (np.linspace(0, 1, k) ** power * tight)[None, :, None]
    G = P[g][i]; return P * (1 - t) + G * t, i
