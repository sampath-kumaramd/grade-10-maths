from kit import *
import kit, faces
DARK = '#2a1512'

def cap_shape(p):
    x, y, z = p; d = max(0, -z); x *= 1 - .2 * d ** 1.7; y *= 1 - .12 * d; return Vector((x, y * .97 + .03, z * 1.02))
def head(skin, mood, blink=False, **shape):
    a, b, low = MOODS[mood][:3]; k = shape.pop('eyes', (0, 0)); droop = .22 if mood in ('worried', 'sad') else 0
    lids = (.985, .985) if blink else (a + k[0], b + k[1]); low = .75 if blink else low
    o = faces.head_mesh(skin, lids, low, droop, **shape); o['eyes'] = [lids[0], lids[1], low, droop]; return o, cap_shape
def eyes(o, look, iris, blink, lashes=False): a, b, low, droop = o['eyes']; return faces.eye_set((a, b), low, droop, look, iris, blink, lashes)
def lift(o, z=.14): o.location.z += z; return o

def ears(skin): return []

def grin(face, x=0, z=-.52, w=.46, h=.3, tilt=.1, bend=.13):
    top = lambda t: (x + (t * 2 - 1) * w, z + tilt * (t * 2 - 1) - bend * (1 - (t * 2 - 1) ** 2) + .1)
    bot = lambda t: (top(t)[0] * .97 + x * .03, top(t)[1] - h * (1 - abs(t * 2 - 1) ** 2.4))
    mid = lambda t: (top(t)[0], top(t)[1] - h * .56 * (1 - abs(t * 2 - 1) ** 2.4))
    out = [face.patch(top, bot, mat('#5a1218', .5), .012), face.patch(lambda t: top(.03 + t * .94), lambda t: mid(.03 + t * .94), mat('#ffffff', .15, coat=1), .035)]
    out.append(face.patch(lambda t: (bot(.25 + t * .5)[0], bot(.25 + t * .5)[1] + .09), lambda t: bot(.25 + t * .5), mat('#e2606a', .4), .025))
    k = [i / 10 for i in range(11)]; lip = mat('#8e4a35', .4, sss=.2)
    out += [face.line([top(t) for t in k], [.012] + [.028] * 9 + [.012], lip, .015), face.line([bot(t) for t in k], [.012] + [.036] * 9 + [.012], lip, .012)]
    for s in (-1, 1): e = top(0 if s < 0 else 1); out.append(face.line([(e[0] + s * .02, e[1] + .07), (e[0] + s * .05, e[1]), (e[0] + s * .01, e[1] - .06)], [.004, .02, .004], lip, .004))
    return out

def brow(face, pts, rad, color): return face.line(pts, rad, mat(color, .7), .045)

def haircap(fn, color, line, grow=1.07):
    return ball((0, .02, .02), grow, mat(color, .35), fn=fn, seg=64, keep=line)

def bigger_head(k=1.18, z=-.98):
    """Everything made before the body is the head: make it larger, which reads better on a small phone."""
    for o in bpy.data.objects:
        if o.parent is None and o.type in ('MESH', 'CURVE'): o.location = Vector((o.location.x * k, o.location.y * k, z + (o.location.z - z) * k)); o.scale = [q * k for q in o.scale]
def torso(color, w=1.25, h=4.2, belly=0, top=-1.12):
    bigger_head()
    m = mat(color, .7); r = [(top + .03, .40, .36, 0, .14), (top - .06, .56, .42, 0, .14), (top - .22, w * .78, .5, 0, .12), (top - .45, w * .97, .58, 0, .1), (top - .85, w, .64 + belly * .4, 0, .06), (top - 1.6, w * .97 + belly * .3, .66 + belly, 0, 0), (top - 2.5, w * .96 + belly * .3, .66 + belly, 0, 0), (top - h, w, .66 + belly * .8, 0, 0)]
    return loft(r, m)

def collar(color, z=-1.13, y=0):
    m = mat(color, .7); out = [tube([(math.cos(a) * .43, .14 + math.sin(a) * .40, z + .03 + .07 * math.sin(a)) for a in [2 * math.pi * k / 12 for k in range(12)]], .085, m, True)]
    for s in (1, -1):
        v = [(s * .02, -.36, z - .02), (s * .46, -.12, z + .12), (s * .62, -.40, z - .22), (s * .36, -.60, z - .46)]
        o = mesh(v, [[0, 1, 2, 3]], m); a = o.modifiers.new('s', 'SOLIDIFY'); a.thickness = .06; b = o.modifiers.new('b', 'BEVEL'); b.width = .03; b.segments = 3; out.append(o)
    return out

def sleeve(pts, rad, color):
    m = mat(color, .7); o = tube(pts, rad, m); e = Vector(pts[-1]); d = (e - Vector(pts[-2])).normalized()
    R = rad[-1]; q = d.to_track_quat('Z', 'Y')
    cuff = tube([e + q @ Vector((math.cos(a) * R, math.sin(a) * R, 0)) for a in [2 * math.pi * k / 12 for k in range(12)]], .05, m, True)
    return [o, ball(pts[0], rad[0], m), cuff]


# mood: (left lid, right lid, lower lid, brow inner / middle / outer lift, mouth)
MOODS = {
 'neutral':   (.14, .14, .10, .07, .03, 0, 'smile'),
 'happy':     (.06, .06, .30, .13, .10, .04, 'open'),
 'grin':      (.34, .16, .12, -.05, .03, 0, 'grin'),
 'worried':   (.20, .20, .12, .14, .06, -.08, 'frown'),
 'surprised': (0, 0, 0, .10, .14, .08, 'oh'),
 'sad':       (.42, .42, .05, .13, .02, -.10, 'frown'),
}
def expression(o, f, mood, browc, browr=.07, look=(0, 0), blink=False, dy=0, iris='#7a4420', lashes=False):
    _, _, _, bi, bm, bo, mouth = MOODS[mood]; P = eyes(o, look, iris, blink, lashes)
    for s in (-1, 1): P.append(brow(f, [(s * .70, .50 + bo), (s * .46, .60 + bm), (s * .17, .51 + bi)], [browr * .35, browr, browr * .8], browc))
    lip = mat('#8e4a35', .4, sss=.2); z = -.48 + dy
    if mouth == 'grin': P += grin(f, x=.05, z=z - .02, w=.50, h=.36)
    if mouth == 'open': P += grin(f, z=z, w=.42, h=.36, tilt=0, bend=.12)
    if mouth == 'smile': P.append(f.line([(-.26, z + .03), (-.13, z - .035), (0, z - .055), (.13, z - .035), (.26, z + .03)], [.01, .032, .038, .032, .01], lip, .008))
    if mouth == 'frown': P.append(f.line([(-.24, z - .10), (-.12, z - .03), (0, z - .015), (.12, z - .03), (.24, z - .10)], [.01, .034, .04, .034, .01], lip, .008))
    if mouth == 'oh':
        o = lambda r: (lambda t: (r * -math.cos(math.pi * t), z - .06 + r * 1.2 * math.sin(math.pi * t)), lambda t: (r * -math.cos(math.pi * t), z - .06 - r * 1.2 * math.sin(math.pi * t)))
        P.append(f.patch(*o(.15), mat('#5a1218', .5), .012)); P.append(tube([f.at(math.cos(t) * .16, z - .06 + math.sin(t) * .19, .012) for t in [2 * math.pi * k / 14 for k in range(14)]], .032, lip, True))
    P += [ball(f.at(s * .57, -.27, -.035), (.15, .05, .10), mat('#e8825f', .55), rot=(0, 0, s * .6)) for s in (1, -1)]
    return P

def arm(shoulder, elbow, hand, sleeve_to, color, skin, r=.23):
    """Short sleeve and bare forearm. sleeve_to says how far down the upper arm the sleeve goes."""
    a, b, c = map(Vector, (shoulder, elbow, hand)); m = a.lerp(b, sleeve_to); ms = mat(skin, .42, sss=.25)
    return sleeve([a, a.lerp(m, .5) + Vector((0, 0, .05)), m], [.34, .36, .35], color) + [limb([m - (b - a).normalized() * .1, b, b.lerp(c, .5), c], [r, r * .98, r * .85, r * .72], ms)]

def grip(c, s, skin, up=1):
    """A hand holding a flat thing (a phone or a letter) whose edge is at c. s is the side, 1 or -1."""
    ms = mat(skin, .42, sss=.25); c = Vector(c); h = [ball(c + Vector((s * .06, .12, 0)), (.22, .15, .27), ms)]
    for i in range(4): z = .19 - i * .125; h.append(tube([c + Vector((s * .18, .1, z)), c + Vector((s * .22, -.06, z)), c + Vector((s * .04, -.2, z + .01))], [.075, .078, .062], ms))
    h.append(tube([c + Vector((s * .02, .02, .22)), c + Vector((-s * .06, -.16, .34)), c + Vector((-s * .16, -.2, .36))], [.085, .08, .062], ms)); return fuse(h, ms, .022, 4)

def phone(c, w=.6, h=1.05, rx=0, glow='#49d3ff'):
    x, y, z = c; return [box(c, (w, .07, h), mat('#1a1f3a', .25, coat=1), .05, rot=(rx, 0, 0)), box((x, y - .046, z), (w - .07, .02, h - .1), mat(glow, .2, emit=.55), .01, rot=(rx, 0, 0))]

SKIN = '#d18b50'
def boy_hair(fn):
    c = '#241512'; m = mat(c, .4); bits = [haircap(fn, c, lambda p: p.z > (.62 if p.y < -.4 else .62 - (p.y + .4) * 1.4) and p.z > -.5)]
    bits[0].modifiers.new('s', 'SOLIDIFY').thickness = .12
    for i in range(7): x = -.66 + i * .22; bits.append(tube([(x * .8, -.1, 1.12), (x, -.72 + abs(x) * .35, .92), (x + (.1 if i % 2 else -.06), -.98 + abs(x) * .42, .56 + .07 * (i % 3))], [.22, .2, .012], m))
    for i in range(6): a = i * 1.05; bits.append(tube([(math.cos(a) * .3, .1 + math.sin(a) * .3, 1.05), (math.cos(a) * .6, .1 + math.sin(a) * .5, 1.24), (math.cos(a + .4) * .86, .1 + math.sin(a + .4) * .7, 1.22)], [.2, .15, .01], m))
    return [fuse(bits, m, .026, 3)]
def girl_hair(fn, plaits=True):
    c = '#1d100f'; m = mat(c, .32); cap = haircap(fn, c, lambda p: p.z > (.74 - abs(p.x) * .75 if p.y < -.3 else -.1 - (p.y + .3) * .8) and p.z > -.75, 1.08); cap.modifiers.new('s', 'SOLIDIFY').thickness = .13
    bits = [cap]
    for s in (1, -1):
        for k in range(3): bits.append(tube([(s * .03, -.72 + k * .16, 1.0 + k * .03), (s * .50, -.86 + k * .13, .93 + k * .09), (s * .98, -.44 + k * .16, .40 + k * .14), (s * 1.05, -.05 + k * .1, -.1)], [.06, .14, .14, .05], m))
    P = [fuse(bits, m, .028, 4)]
    if plaits:
        for s in (1, -1):
            b = [ball((s * (1.14 + .05 * math.sin(i * .5)), -.12 - .05 * i, -.32 - i * .235), (.2 - .008 * i, .19 - .008 * i, .17), m, rot=(0, s * (.5 if i % 2 else -.5), 0)) for i in range(7)]
            P += [fuse(b, m, .024, 2)]
            r = mat('#ff3d7f', .5)
            for q in (1, -1): P.append(ball((s * 1.16 + q * .17, -.52, -1.92), (.19, .08, .13), r, rot=(0, q * .5, 0)))
            P += [ball((s * 1.16, -.56, -1.92), .085, r), tube([(s * 1.16, -.42, -1.9), (s * 1.18, -.44, -2.25)], [.13, .02], m)]
    return P

def you(kind, mood, blink=False, bed=True):
    o, fn = head(SKIN, mood, blink, jaw=.95, nose=.85); f = Face(o); P = [o] + ears('#b8733f')
    P += expression(o, f, mood, '#241512', .06 if kind == 'boy' else .042, look=(0, -.28) if bed and mood != 'surprised' else (0, 0), blink=blink, iris='#8a4a1e', lashes=kind == 'girl')
    P += [lift(h) for h in (boy_hair(fn) if kind == 'boy' else girl_hair(fn, not bed))]
    shirt = '#25b7f0' if kind == 'boy' else '#ffc420'
    P += [torso(shirt, .92), tube([(math.cos(a) * .45, .12 + math.sin(a) * .42, -1.12 + .06 * math.sin(a)) for a in [2 * math.pi * k / 12 for k in range(12)]], .07, mat('#ffffff' , .7), True)]
    if bed:
        P += arm((-.8, .05, -1.62), (-1.15, -.45, -2.5), (-.42, -1.15, -2.32), .5, shirt, SKIN) + arm((.8, .05, -1.62), (1.15, -.45, -2.5), (.42, -1.15, -2.32), .5, shirt, SKIN)
        P += [box((0, -1.32, -2.12), (.66, .08, 1.1), mat('#1a1f3a', .25, coat=1), .06, rot=(-.35, 0, 0)), grip((-.36, -1.28, -2.2), -1, SKIN), grip((.36, -1.28, -2.2), 1, SKIN)]
        P.append(ball((0, -1.38, -2.05), (.09, .02, .09), mat('#8fe6ff', .3, emit=1)))
        # the bedsheet over the head like a tent, open at the front
        m = mat('#7c6cf2' if kind == 'boy' else '#ff6fa8', .85); n = 40; rows = 16; v = []; q = []
        for i in range(rows + 1):
            t = i / rows; r = 1.80 * math.sin(min(1, t * 1.75) * math.pi / 2) + max(0, t - .5) * 1.5; z = 2.22 - 5.6 * t ** 1.55; op = .66 + .16 * (1 - t)
            for j in range(n + 1):
                a = math.pi * 1.5 + (op if t > .12 else .0) + (2 * math.pi - 2 * (op if t > .12 else 0)) * j / n
                fold = 1 + .035 * math.sin(a * 7 + t * 3) * t; v.append((math.cos(a) * r * fold, -.16 + math.sin(a) * r * .92 * fold, z))
        for i in range(rows):
            for j in range(n): q.append([i * (n + 1) + j, i * (n + 1) + j + 1, (i + 1) * (n + 1) + j + 1, (i + 1) * (n + 1) + j])
        c = mesh(v, q, m); s = c.modifiers.new('s', 'SOLIDIFY'); s.thickness = .1; s.offset = 1; w = c.modifiers.new('m', 'SMOOTH'); w.factor = .5; w.iterations = 6; u = c.modifiers.new('u', 'SUBSURF'); u.levels = u.render_levels = 1; P.append(c)
    else:
        for s in (1, -1):
            up = s == (1 if kind == 'boy' else -1)
            P += arm((s * .8, .05, -1.6), (s * 1.3, -.1, -2.3) if up else (s * 1.12, 0, -2.6), (s * 1.28, -.6, -1.55) if up else (s * .95, -.4, -3.3), .55, shirt, SKIN)
            if up:
                ms = mat(SKIN, .42, sss=.25); h = [ball((s * 1.28, -.66, -1.32), (.2, .12, .22), ms)]
                for i in range(4): x = s * 1.28 + (i - 1.5) * .115; h.append(tube([(x, -.66, -1.2), (x + (i - 1.5) * .04, -.7, -.88 - .05 * abs(i - 1.5))], [.066, .056], ms)); h.append(ball((x + (i - 1.5) * .04, -.7, -.88 - .05 * abs(i - 1.5)), .056, ms))
                h.append(tube([(s * 1.12, -.68, -1.4), (s * .95, -.74, -1.2)], [.08, .055], ms)); P.append(fuse(h, ms, .022, 4))
    return P

def amma(mood, blink=False):
    sk = '#c98349'; o, fn = head(sk, mood, blink, jaw=.98, nose=.85); f = Face(o); P = [o] + ears('#ad6c39')
    P += expression(o, f, mood, '#1d100f', .042, look=(-.1, -.35) if mood == 'worried' else (0, 0), blink=blink, lashes=True)
    P += [lift(h) for h in girl_hair(fn, False)]; P.append(fuse([ball((.0, .75, .95), (.52, .45, .48), mat('#1d100f', .32)), ball((.12, .6, 1.2), (.3, .3, .25), mat('#1d100f', .32))], mat('#1d100f', .32), .03, 4))
    P += [ball((s * 1.13, -.1, -.36), .075, mat('#ffc21a', .2, metal=.7)) for s in (1, -1)]
    c = '#12a884'; body = torso(c, 1.05, belly=.1); B = Face(body); P += [body, tube([(math.cos(a) * .47, .10 + math.sin(a) * .45, -1.15 + .12 * math.sin(a)) for a in [2 * math.pi * k / 12 for k in range(12)]], .07, mat('#ffe08a', .7), True)]
    random.seed(3); b = []
    for i in range(16):  # flowers on the dress
        x = random.uniform(-.8, .8); z = random.uniform(-2.9, -1.55); P.append(ball(B.at(x, z), (.085, .03, .085), mat('#ffe08a' if i % 2 else '#ff8fb5', .7)))
    ms = mat(sk, .42, sss=.25)
    P += arm((-.88, .05, -1.62), (-1.2, -.35, -2.55), (-.42, -1.2, -2.5), .5, c, sk, .21) + arm((.88, .05, -1.62), (1.2, -.35, -2.55), (.42, -1.2, -2.5), .5, c, sk, .21)
    for i in range(5): P.append(box((.0 + i * .035, -1.42 - i * .012, -2.22 + i * .02), (.36, .02, .72), mat('#7fd3a0' if i % 2 else '#5cc48a', .6), .005, rot=(-.25, 0, -.25 + i * .12)))
    P += [grip((-.22, -1.38, -2.42), -1, sk), grip((.3, -1.38, -2.42), 1, sk)]
    return P

def thaththa(mood, blink=False):
    sk = '#a9653a'; o, fn = head(sk, mood, blink, jaw=1.12, long=1.06, nose=1.2, chin=1.4); f = Face(o); P = [o] + ears('#8c4f2b')
    P += expression(o, f, mood, '#1d1113', .08, look=(.1, -.3) if mood == 'worried' else (.1, 0), blink=blink, dy=-.12)
    m = mat('#1d1113', .4); mo = []
    for s in (1, -1): mo.append(tube([f.at(0, -.38, .06), f.at(s * .2, -.39, .08), f.at(s * .42, -.50, .05)], [.09, .11, .02], m))
    P.append(fuse(mo, m, .02, 3))
    cap = haircap(fn, '#1d1113', lambda p: p.z > (.72 if p.y < -.4 else .72 - (p.y + .4) * 1.5) and p.z > -.4); cap.modifiers.new('s', 'SOLIDIFY').thickness = .1; bits = [cap]
    for i in range(5): x = -.55 + i * .26; bits.append(tube([(x, -.6, .86), (x + .1, -.45, 1.12), (x + .32, .1, 1.18)], [.14, .17, .02], m))
    P.append(lift(fuse(bits, m, .028, 4)))
    P += [ball((s * 1.0, .02, .18), (.05, .15, .14), mat('#a39c98', .6)) for s in (1, -1)]
    c = '#ff8a2a'; body = torso(c, 1.2, belly=.12); B = Face(body); P += [body, *collar('#ffa04d')]
    P += arm((-1.0, .05, -1.62), (-1.32, -.35, -2.6), (-.55, -1.2, -2.3), .5, c, sk) + arm((1.0, .05, -1.62), (1.32, -.35, -2.6), (.55, -1.2, -2.3), .5, c, sk)
    P.append(box((0, -1.40, -1.98), (.98, .03, 1.2), mat('#fffdf2', .7), .01, rot=(-.22, 0, .04)))
    for i in range(6): P.append(box((0 if i % 3 != 2 else -.12, -1.425 - (.41 - i * .13) * -.0 - .09 + i * .029, -1.62 - i * .13), (.72 if i % 3 != 2 else .48, .012, .035), mat('#9aa3b5', .7), 0, rot=(-.22, 0, .04)))
    P += [grip((-.5, -1.38, -2.12), -1, sk), grip((.5, -1.38, -2.12), 1, sk)]
    return P

def shehan(mood='grin', blink=False):
    sk = '#dc9558'; o, fn = head(sk, mood, blink, jaw=.92, long=1.05, nose=1.0, chin=1.1); f = Face(o); P = [o] + ears('#c47a45')
    P += expression(o, f, mood, '#1d1113', .075, look=(.30, -.04), blink=blink, iris='#8a4a1e')
    hc = '#22161c'; hm = mat(hc, .3)
    line = lambda p: p.z > (.70 if p.y < -.45 else .70 - (p.y + .45) * 1.5) and p.z > -.45
    bits = []
    cap = haircap(fn, hc, line); s = cap.modifiers.new('s', 'SOLIDIFY'); s.thickness = .12; bits.append(cap)
    for i in range(6):  # swept-up quiff, thick pointed locks
        x = -.62 + i * .23; k = 1 - abs(i - 2.5) / 6; bits.append(tube([(x, -.66 + abs(x) * .2, .80), (x - .02, -.95 + abs(x) * .3, 1.02 + .1 * k), (x + .22, -.74, 1.36 + .22 * k), (x + .55, -.30, 1.30 + .30 * k)], [.13, .2, .17, .012], hm))
    for i in range(5):
        x = -.6 + i * .3; bits.append(tube([(x, -.2, .85), (x + .1, .0, 1.28), (x + .42, .25, 1.36 - .05 * i)], [.2, .24, .012], hm))
    P.append(lift(fuse(bits, hm, .024, 2)))
    P.append(tube([(-.40, -.80, .80), (-.42, -1.10, 1.06), (-.18, -.90, 1.44), (.14, -.48, 1.58)], [.03, .13, .11, .01], mat('#ff9d2e', .35))); lift(P[-1])
    P += [torso('#ff2f7e', 1.02), *collar('#ffd23a')]
    P.append(tube([(math.cos(a) * .47, .02 + math.sin(a) * .62 , -1.25 + .33 * math.sin(a)) for a in [math.pi + math.pi * k / 10 for k in range(11)]], .045, mat('#ffc21a', .2, metal=.8)))
    P.append(ball((0, -.66, -1.62), (.12, .04, .12), mat('#ffc21a', .2, metal=.8)))
    ms = mat(sk, .42, sss=.25)
    # right side of the screen: arm bent up with the phone
    P += sleeve([(.86, .05, -1.58), (1.22, -.05, -2.0), (1.42, -.2, -2.45)], [.36, .38, .37], '#ff2f7e')
    P.append(limb([(1.42, -.2, -2.4), (1.5, -.55, -2.62), (1.5, -.95, -2.1), (1.44, -1.05, -1.62)], [.25, .24, .2, .17], ms))
    h = [ball((1.44, -1.06, -1.33), (.25, .15, .28), ms)]
    for i in range(4): z = -1.12 - i * .125; h.append(tube([(1.62, -1.0, z), (1.74, -1.16, z), (1.62, -1.32, z + .01)], [.075, .078, .062], ms))
    h.append(tube([(1.24, -1.05, -1.42), (1.10, -1.16, -1.2), (1.14, -1.30, -1.02)], [.09, .085, .065], ms))
    P.append(fuse(h, ms, .022, 4))
    P += [box((1.42, -1.27, -1.05), (.5, .07, .92), mat('#1a1f3a', .25, coat=1), .05, rot=(-.08, 0, 0)), box((1.42, -1.315, -1.05), (.43, .02, .82), mat('#49d3ff', .2, emit=.55), .01, rot=(-.08, 0, 0))]
    # left side: arm down, holding plastic lanterns
    P += sleeve([(-.86, .05, -1.58), (-1.28, -.05, -2.05), (-1.5, -.15, -2.55)], [.36, .38, .37], '#ff2f7e')
    P.append(limb([(-1.5, -.15, -2.5), (-1.5, -.35, -3.0), (-1.3, -.7, -3.35)], [.25, .23, .18], ms))
    return P

def siripala(mood='neutral', blink=False, look=(-.45, -.05)):
    sk = '#b9743f'; o, fn = head(sk, mood, blink, jaw=1.02, long=1.08, nose=1.35, chin=1.3); f = Face(o); P = [o] + ears('#99582c')
    lift = {'neutral': 0, 'happy': .08}[mood]
    P += eyes(o, look, '#7a4420', blink)
    gm = mat('#2b2f45', .25, coat=1)
    for s in (1, -1):
        c = f.at(s * .37, .08) + Vector((0, -.34, .02)); P.append(tube([c + Vector((math.cos(a) * .42, abs(math.cos(a)) * .05 * 1 if s * math.cos(a) > 0 else 0, math.sin(a) * .42)) for a in [2 * math.pi * k / 16 for k in range(16)]], .04, gm, True))
        P.append(tube([c + Vector((s * .42, .05, .05)), (s * .98, -.45, .08), (s * 1.08, .05, .06)], .032, gm))
    P.append(tube([f.at(-.05, .1, .12), f.at(0, .13, .15), f.at(.05, .1, .12)], .035, gm))
    w = '#f3f0ea'; wm = mat(w, .6)
    P += [brow(f, [(-.68, .60 + lift), (-.44, .68 + lift), (-.16, .57 + lift)], [.05, .1, .07], w), brow(f, [(.16, .60 + lift), (.44, .78 + lift * .5), (.70, .68 + lift)], [.07, .1, .05], w)]
    mo = []
    for s in (1, -1): mo.append(tube([f.at(0, -.40, .1), f.at(s * .22, -.42, .1), f.at(s * .45, -.52, .06), f.at(s * .6, -.50, .05)], [.12, .155, .1, .015], wm))
    P.append(fuse(mo, wm, .022, 3))
    P += [f.line([(-.17, -.67), (0, -.69), (.2, -.65)], [.01, .03, .01], mat('#5a2a1e', .5), .005)] if mood == 'neutral' else grin(f, z=-.66, w=.32, h=.24, tilt=0, bend=.08)
    for s in (1, -1):
        hs = [ball((s * (.99 + .03 * (i % 2)), .18 + .16 * (i // 2), .38 - .2 * (i % 3)), (.13, .2, .19), wm) for i in range(6)]; P.append(fuse(hs, wm, .03, 3))
    P += [torso('#fdfbf4', 1.2, belly=.16), *collar('#ffffff')]
    P += [box((-.52, -.60, -2.05), (.44, .05, .44), mat('#efece2', .7), .02, rot=(.08, 0, -.1))]
    P += [tube([(-.62 + i * .13, -.66, -1.68 - .02), (-.62 + i * .13, -.66, -2.0)], .035, mat(c, .3)) for i, c in enumerate(('#e0302b', '#2455d6'))]
    for z in (-1.75, -2.2, -2.65): P.append(ball((0, -.62 - (.09 if z < -2 else 0), z), (.055, .03, .055), mat('#c9b48f', .4)))
    ms = mat(sk, .42, sss=.25)
    for s in (1, -1):
        P += sleeve([(s * 1.02, .05, -1.62), (s * 1.34, -.1, -2.0), (s * 1.42, -.35, -2.42)], [.34, .36, .35], '#fdfbf4')
        P.append(limb([(s * 1.42, -.3, -2.35), (s * 1.38, -.75, -2.78), (s * 1.02, -1.35, -2.86)], [.24, .22, .17], ms))
        h = [ball((s * .9, -1.52, -2.88), (.24, .26, .13), ms)]
        for i in range(4): x = s * (.9 + .19 - i * .125); h.append(tube([(x, -1.62, -2.86), (x - s * .02, -1.86, -2.86), (x - s * .03, -1.98 - .04 * (i in (1, 2)), -2.95)], [.075, .072, .06], ms))
        h.append(tube([(s * .72, -1.45, -2.88), (s * .58, -1.68, -2.93)], [.085, .06], ms)); P.append(fuse(h, ms, .022, 4))
    return P
