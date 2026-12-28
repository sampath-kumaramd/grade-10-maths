"""Head shape with real eyelids, shared by every character. Soft clay shapes, then drawn as 2D by toon.py."""
from film import *
import hashlib, os
EX, EZ, EY, ER, UP = .385, -.02, -.60, .345, .13
def almond(u, w, h): return h * np.clip(1 - np.abs(u / w) ** 2.3, 0, None) ** .8
def opening(a, low): return .285 * (1 - a), .215 * (1 - .85 * low)

def head_mesh(skin, lids, low=0, droop=0, jaw=1, cheek=1, nose=1, long=1, chin=1, ear=1):
    """lids: how far each upper lid closes, (screen left, screen right)."""
    key = '/tmp/head-' + hashlib.md5(repr((lids, low, droop, jaw, cheek, nose, long, chin, ear)).encode()).hexdigest() + '.npz'
    if not os.path.exists(key):
        c = Clay((-1.32, -1.34, -1.5), (1.32, 1.2, 1.3), .0165); X, Y, Z = c.X, c.Y, c.Z
        d = c.ell((0, .08, .2), (.98, .98, .95)); d = smin(d, c.ell((0, -.14, -.40 * long), (.60 * jaw, .66, .56)), .36)
        for s in (1, -1): d = smin(d, c.ell((s * .42 * jaw, -.48, -.40), (.33 * cheek, .33, .31 * cheek)), .24)
        d = smin(d, c.ell((0, -.62, -.82 * long), (.17 * chin, .17, .14)), .20)
        for s in (1, -1): d = smin(d, c.ell((s * EX, EY, EZ), (ER * 1.10,) * 3), .10)
        n = c.ell((0, -1.02, -.27), (.115 * nose, .11 * nose, .095 * nose)); n = smin(n, c.cap((0, -.88, -.02), (0, -.98, -.22), .04, .075 * nose), .10)
        for s in (1, -1): n = smin(n, c.ell((s * .105 * nose, -.94, -.295), (.066 * nose, .07, .055 * nose)), .045)
        d = smin(d, n, .06)
        for s in (1, -1):
            e = c.ell((s * 1.02, .14, -.10), (.11 * ear, .20, .26 * ear)); e = smax(e, -c.ell((s * 1.13, .05, -.08), (.10, .13, .16 * ear)), .04); d = smin(d, e, .05)
        for s, a in zip((-1, 1), lids):
            hu, hl = opening(a, low); u = X - s * EX; v = Z - EZ + droop * u * s; cut = np.maximum(np.maximum(v - almond(u, .315, hu), -v - almond(u, .315, hl)), Y - EY - .02) * .8; d = smax(d, -np.maximum(cut, np.abs(u) - .31), .015)
        d = smin(d, c.cap((0, .16, -.7), (0, .2, -1.5), .34, .37), .08)
        v, f, _, _ = marching_cubes(np.array(np.broadcast_to(d, (X.shape[0], Y.shape[1], Z.shape[2])), np.float32), 0); np.savez(key, v=v * c.step + c.lo + A((0, 0, UP)), f=f)
    q = np.load(key); me = bpy.data.meshes.new('head'); me.from_pydata(q['v'].tolist(), [], q['f'].tolist()); me.update(); o = add(me, mat(skin, .6)); s = o.modifiers.new('s', 'SMOOTH'); s.factor = .5; s.iterations = 3; return o

def eye_set(lids, low=0, droop=0, look=(0, 0), iris='#7a4420', shut=False, lashes=False):
    out = []; dark = mat('#1a0d0b', .7)
    for s, a in zip((-1, 1), lids):
        hu, hl = opening(a, low); c = Vector((s * EX, EY, EZ + UP)); g = Vector((look[0] - s * .03, -1, look[1])).normalized(); u = np.linspace(-.314, .314, 21); z = almond(u, .315, hu) - droop * u * s; y = -np.sqrt(np.clip((ER * 1.09) ** 2 - u ** 2 - z ** 2, .001, None))
        if not shut:
            out.append(ball(c, ER, mat('#ffffff', .6)))
            def disc(col, r, off, at=(0, 0), tall=1.08, m=None):
                q = g.to_track_quat('-Y', 'Z'); o = ball(c + g * (ER + off) + q @ Vector((at[0], 0, at[1])), (r, .004, r * tall), m or mat(col, .6), seg=40); o.rotation_euler = q.to_euler(); return o
            out += [disc('#2a120b', .218, .003), disc(iris, .188, .007), disc('#120809', .112, .013), disc('#fffffe', .058, .019, (-.075, .085)), disc('#fffffe', .026, .019, (.085, -.095))]
            k = ball(c + g * (ER + .009) + Vector((0, 0, -.095)), (.115, .004, .06), mat({'#7a4420': '#b9702f'}.get(iris, '#c27a35'), .6), seg=32); out.append(k)
        t = (u * s / .314 + 1) / 2; out.append(tube([(c.x + p, c.y + q, c.z + r + .004) for p, q, r in zip(u, y, z)], [.008 + .026 * float(np.sin(np.pi * min(1, .06 + k * .88)) ** .6) * (.55 + .6 * float(k)) for k in t], dark))
        if lashes:
            e = Vector((c.x + s * .30, c.y - .17, c.z - droop * .3)); out += [tube([e + Vector((0, 0, k * .05)), e + Vector((s * .10, -.02, .07 + k * .07))], [.028, .004], dark) for k in (0, 1)]
    return out
