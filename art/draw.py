"""python draw.py [name ...]   draws the game's pictures into web/art. No name draws all of them.
A new pose, face or place is one more line in JOBS."""
import sys, os, subprocess
from places import *
from toon import toon
OUT = os.environ.get('ART_OUT', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'web', 'art'))
FULL = dict(w=780, h=1520)
def put(p, x, y, z, s, r=(0, 0, 0)): return lambda *a: group(p(*a), (x, y, z), r, s)
SPOT = {  # who stands where, and in which light
 'boy-bed': (lambda m, b=False: you('boy', m, b), (0, -.3, .3), .92, (0, 0, 0), 'night'), 'girl-bed': (lambda m, b=False: you('girl', m, b), (0, -.3, .3), .92, (0, 0, 0), 'night'),
 'boy': (lambda m, b=False: you('boy', m, b, bed=False), (-1.2, 0, -.55), .76, (0, 0, .12), 'day'), 'girl': (lambda m, b=False: you('girl', m, b, bed=False), (1.22, 0, -.65), .76, (0, 0, -.12), 'day'),
 'amma': (amma, (-1.2, .5, .1), .84, (0, 0, .16), 'kitchen'), 'thaththa': (thaththa, (1.24, .7, .2), .86, (0, 0, -.16), 'kitchen'),
 'siripala': (siripala, (1.42, 1.95, .42), .86, (0, 0, -.06), 'day'), 'shehan': (shehan, (-1.2, -.75, .3), .86, (0, .05, .14), 'day')}
FACES = {'boy-bed': ('neutral', 'surprised', 'grin'), 'girl-bed': ('neutral', 'surprised', 'grin'), 'boy': ('happy',), 'girl': ('happy',), 'amma': ('worried',), 'thaththa': ('worried', 'happy'), 'siripala': ('neutral', 'happy'), 'shehan': ('grin', 'neutral', 'sad')}
def person(who, mood, blink=False):
    f, loc, s, rot, light = SPOT[who]; group(f(mood, blink), loc, rot, s)
    if who == 'shehan': plastic((-2.1, -1.5, -3.6))
    return light
JOBS = {}
for who, moods in FACES.items():
    for mood in moods:
        JOBS[f'people/{who}-{mood}'] = (lambda who=who, mood=mood: person(who, mood), dict(FULL, transparent=True, light=SPOT[who][4]))
        x, y, z = SPOT[who][1]; s = SPOT[who][2]; X = .5 + x / 5.2; Z = .5 + (z + .31 * s) / 10.13; e = .175 * s; v = .05 * s  # only the eyes
        JOBS[f'people/{who}-{mood}-blink'] = (lambda who=who, mood=mood: person(who, mood, True), dict(FULL, transparent=True, light=SPOT[who][4], crop=(max(0, X - e), Z - v, min(1, X + e), Z + v)))
T = dict(FULL, transparent=True); S = dict(w=480, h=480, transparent=True)
JOBS.update({
 'places/title': (title_back, dict(FULL, glow=((.72, .95, .8, '#ffd27a', .55),))), 'places/bedroom': (bedroom_back, dict(FULL, light='night', glow=((.85, .36, .75, '#8f9cff', .55),))), 'places/bedroom-front': (bedroom_front, dict(T, light='night')),
 'places/kitchen': (kitchen_back, dict(FULL, light='kitchen', glow=((.5, .24, .9, '#ffc56a', .42), (.5, .25, .16, '#fff3c0', .75)))), 'places/kitchen-front': (kitchen_front, dict(T, light='kitchen')),
 'places/shop': (shop_back, FULL), 'places/shop-front': (shop_front, T), 'places/drawer-closed': (lambda: drawer(False), dict(FULL, light='night')), 'places/drawer-open': (lambda: drawer(True), dict(FULL, light='night')),
 'things/shop-packs': (packs, T), 'things/shop-bigpack': (bigpack, T), **{f'things/lantern-{k}': (lambda k=k: hang(k), T) for k in 'abc'},
 'things/envelope': (lambda: group(envelope_shape(), (0, 0, 0), (0, .1, 0), 2.2), S), 'things/note': (lambda: group(note_shape(), (0, 0, 0), (0, -.08, 0), 2.0), S),
 'things/pack': (lambda: group_at(packs, (-.835, 0, 1.82), 2.9), S), 'things/bigpack': (lambda: group_at(bigpack, (-2.0, 0, 1.62), 3.1), S), 'things/plastic': (lambda: plastic((-.35, 0, -.5), 2.3), S),
 'things/photo': (photo, dict(w=360, h=420)),
})
def group_at(f, off, s):
    old = set(bpy.data.objects); f(); new = [o for o in bpy.data.objects if o not in old and o.parent is None]
    g = group(new, tuple(c * s for c in off), (0, 0, 0), s); return g
if __name__ == '__main__':
    from PIL import Image, ImageFilter
    names = sys.argv[1:] or list(JOBS); q = float(os.environ.get('ART_SIZE', 1))
    for n in names:
        f, kw = JOBS[n]; kw = dict(kw); w, h = int(kw.pop('w') * q), int(kw.pop('h') * q); reset(); r = f(); tmp = f'/tmp/art-{n.replace("/", "-")}.png'
        toon(tmp, w, h, **kw); im = Image.open(tmp)
        if n == 'things/photo': im = im.convert('RGB').filter(ImageFilter.GaussianBlur(15 * q))
        p = os.path.join(OUT, n + '.webp'); os.makedirs(os.path.dirname(p), exist_ok=True); im.save(p, quality=84, method=6); print('drew', n, os.path.getsize(p) // 1024, 'KB', flush=True)
