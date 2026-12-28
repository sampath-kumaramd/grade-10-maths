"""Turns a scene into flat 2D cartoon art: plain colours, one hard shadow, drawn outlines."""
import bpy, numpy as np, math, os, OpenEXR
from mathutils import Vector
from scipy import ndimage as nd
from PIL import Image
import kit

SOFT = set()      # material names that never get an outline (highlights, blush)
TONES = {         # shadow tint, light tint, gradient at the bottom
 'day': ((.74, .58, .78), (1.03, 1.01, .97), None), 'night': ((.44, .40, .74), (.80, .80, 1.0), None), 'kitchen': ((.56, .38, .52), (1.02, .90, .74), None), 'studio': ((.76, .60, .76), (1.02, 1.0, .97), None)}
SUN = {'day': (-.55, -.62, .62), 'night': (.35, -.75, .45), 'kitchen': (-.15, -.55, .85), 'studio': (-.55, -.62, .62)}

def toon(path, w, h, transparent=False, width=5.2, light='day', crop=None, line=1.0, ss=2, spp=3, glow=(), over=1, **_):
    # over: 1.5 shows half as much again around the stage, for people who stand partly off screen
    ow = w; w, h = int(w * over), int(h * over)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = spp; sc.cycles.use_denoising = False; sc.cycles.use_adaptive_sampling = False; sc.cycles.max_bounces = 0; sc.cycles.pixel_filter_type = 'BOX'; sc.cycles.filter_width = .5
    W, H = w * ss, h * ss; sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.film_transparent = True
    wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True; wd.node_tree.nodes['Background'].inputs[1].default_value = 0
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); bpy.context.collection.objects.link(cam); sc.camera = cam
    cam.data.sensor_fit = 'HORIZONTAL'; cam.data.lens = 85 / over; d = 85 / 36 * width; cam.location = (0, -d, .5); cam.rotation_euler = (math.radians(90) - math.atan2(.5, d), 0, 0)
    l = bpy.data.lights.new('s', 'SUN'); l.energy = math.pi; l.angle = 0; o = bpy.data.objects.new('s', l); bpy.context.collection.objects.link(o); L = Vector(SUN[light]).normalized(); o.rotation_euler = L.to_track_quat('Z', 'Y').to_euler()
    vl = sc.view_layers[0]; vl.use_pass_diffuse_color = vl.use_pass_diffuse_direct = vl.use_pass_normal = vl.use_pass_z = vl.use_pass_object_index = vl.use_pass_material_index = True
    for i, m in enumerate(bpy.data.materials):
        if not m.use_nodes: continue
        b = m.node_tree.nodes.get('Principled BSDF'); gloss = 0
        if b:
            gloss = 1 if b.inputs['Roughness'].default_value < .36 or b.inputs['Coat Weight'].default_value > .3 else 0
            for k, q in (('Subsurface Weight', 0), ('Coat Weight', 0), ('Metallic', 0), ('Sheen Weight', 0), ('Specular IOR Level', 0), ('Emission Strength', 0), ('Roughness', 1)): b.inputs[k].default_value = q
        m.pass_index = i * 4 + gloss + (2 if any(q in m.name for q in ('#e8825f', '#c27a35', '#b9702f', '#fffffe', '#120809', '#2a120b', '#7a4420', '#8a4a1e')) else 0)
    k = 1
    for q in bpy.data.objects:
        if q.type in ('MESH', 'CURVE', 'CURVES'): q.pass_index = q.get('ink', k); k += 1
    im = sc.render.image_settings; im.file_format = 'OPEN_EXR_MULTILAYER'; im.color_depth = '32'; tmp = path + '.exr'; sc.render.filepath = tmp; bpy.ops.render.render(write_still=True)
    with OpenEXR.File(tmp, separate_channels=True) as f:
        C = f.channels(); g = lambda n: next(v.pixels for k2, v in C.items() if k2.endswith(n)).astype(np.float32)
        rgb = np.dstack([g('DiffCol.' + c) for c in 'RGB']); dirl = g('DiffDir.R'); N = np.dstack([g('Normal.' + c) for c in 'XYZ']); Z = g('Depth.Z') if any(k2.endswith('Depth.Z') for k2 in C) else g('Depth.V')
        ob = np.rint(g('IndexOB.X') if any(k2.endswith('IndexOB.X') for k2 in C) else g('Object Index.X')); ma = np.rint(g('IndexMA.X') if any(k2.endswith('IndexMA.X') for k2 in C) else g('Material Index.X')); al = next(v.pixels for k2, v in C.items() if k2.endswith('Combined.A')).astype(np.float32)
    os.remove(tmp)
    # small paint patches keep colour but take no line of their own
    soft = (ma % 4) >= 2; gloss = (ma % 2) == 1; mt = ma // 4; Z = np.minimum(Z, 60)
    sh, li, _ = TONES[light]; srgb = np.clip(np.where(rgb <= .0031308, rgb * 12.92, 1.055 * np.maximum(rgb, 1e-6) ** (1 / 2.4) - .055), 0, 1)
    lit = nd.gaussian_filter(np.clip((dirl - .20) / .05, 0, 1), .8 * ss)[..., None]; col = srgb * (A(sh) * (1 - lit) + A(li) * lit)
    # a second, softer step near the light, and a hard shine on glossy things
    n2 = N @ np.array(L); hot = nd.gaussian_filter(((n2 > .93) & (dirl > .3) & ~soft).astype(np.float32), 1.2 * ss)[..., None]; col = col + (1 - col) * hot * .10
    V = np.array(cam.location) / np.linalg.norm(cam.location) * 1.0; Hf = np.array(L) + np.array((0, -1, .05)); Hf /= np.linalg.norm(Hf)
    sp = nd.gaussian_filter(((N @ Hf > .985) & gloss & ~soft).astype(np.float32), .8 * ss)[..., None]; col = col + (1 - col) * sp * .62
    rim = nd.gaussian_filter((((N @ np.array((.86, .1, .5))) > .80) & (al > .5) & ~soft).astype(np.float32), 1 * ss)[..., None]; col = col + (1 - col) * rim * .16
    # outlines
    def edge(a, b): return nd.maximum_filter(a, 3) != nd.minimum_filter(b, 3)
    obh = np.where(soft, -1, ob); big = nd.maximum_filter(obh, 3); m_ = np.where(soft, 1e9, ob); small = nd.minimum_filter(m_, 3); mm = np.where(soft, -1, mt); e1 = (nd.maximum_filter(mm, 3) != nd.minimum_filter(np.where(soft, 1e9, mt), 3)) & (big >= 0) & (small < 1e9) & ~soft
    dz = nd.maximum_filter(Z, 3) - nd.minimum_filter(Z, 3); e2 = (dz > .10 + .012 * Z) & ~nd.binary_dilation(soft, iterations=2)
    gn = sum((nd.maximum_filter(N[..., i], 3) - nd.minimum_filter(N[..., i], 3)) for i in range(3)); e3 = (gn > .85) & ~nd.binary_dilation(soft, iterations=2)
    out = nd.binary_dilation(al > .5, iterations=1) ^ nd.binary_erosion(al > .5, iterations=1); near = nd.minimum_filter(Z, 5)
    def ink(e, r): r = max(1, r * ss * line * ow / 780); q = int(math.ceil(r)); y, x = np.ogrid[-q:q + 1, -q:q + 1]; return nd.binary_dilation(e, (x * x + y * y) <= r * r)
    far = near > d + 1.6
    I = ink((e1 | e2 | out) & ~far, 1.55) | ink((e1 | e2) & far, .8) | ink(e3 & ~e1, .75)
    I = nd.gaussian_filter(I.astype(np.float32), .55 * ss)[..., None]
    base = nd.minimum_filter(col, (5, 5, 1)); inkc = base * .22 + A((.10, .03, .10)) * .62; col = col * (1 - I) + inkc * I; al = np.maximum(al, I[..., 0])
    out4 = np.dstack([np.clip(col, 0, 1), np.clip(al, 0, 1) if transparent else np.ones_like(al)]); 
    P = out4.copy(); P[..., :3] *= P[..., 3:]; P = P.reshape(h, ss, w, ss, 4).mean((1, 3)); P[..., :3] /= np.maximum(P[..., 3:], 1e-4)
    if crop:
        m2 = np.zeros((h, w), bool); x0, z0, x1, z1 = crop; m2[int((1 - z1) * h):int((1 - z0) * h), int(x0 * w):int(x1 * w)] = 1; P[~m2] = 0
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); x /= w; y /= w
    for gx, gy, gr, gc, ga in glow:  # place and size as a share of the width
        k = np.clip(1 - np.hypot(x - gx, y - gy) / gr, 0, 1)[..., None] ** 1.7 * ga; P[..., :3] = 1 - (1 - P[..., :3]) * (1 - k * A([int(gc[i:i + 2], 16) / 255 for i in (1, 3, 5)]))
    Image.fromarray((np.clip(P, 0, 1) * 255 + .5).astype(np.uint8)).save(path)
def A(x): return np.array(x, np.float32)
