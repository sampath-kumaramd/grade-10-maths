"""Fits pictures from an artist or an image generator into the game.

    python art/fit.py folder-of-new-pictures

Name each picture after the one it replaces, such as shehan-grin.png or shop.png. Any size works. The script trims it,
puts it where the old one stood, and saves it in web/art. One picture with several things on it is named with a plus,
left to right and then the next row, such as lake+veranda+kadala.png, and is cut into separate pictures. It names any picture whose background isn't see-through."""
import sys, os, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
HERE = os.path.dirname(os.path.abspath(__file__)); ART = os.environ.get('ART_OUT', os.path.join(HERE, '..', 'web', 'art'))
BOX = json.load(open(os.path.join(HERE, 'boxes.json')))  # name: folder, canvas size, box on the canvas, how to fit

NEED = os.path.join(HERE, '..', 'web', 'chapters', 'pictures.json') # made by "npm run build" from the story
WANT = json.load(open(NEED)) if os.path.exists(NEED) else []
PLACES = {w.split('/')[1] for w in WANT if w.startswith('places/')}; THINGS = {w.split('/')[1] for w in WANT if w.startswith('things/')}
PEOPLE = {n.split('-')[0] for n, b in BOX.items() if b['folder'] == 'people'} | {w.split('/')[1].split('-')[0] for w in WANT if w.startswith('people/')}
def box_of(name):
    """Where a picture goes. The ones in boxes.json have their own place; a new one is placed by its kind."""
    if name in BOX: return BOX[name]
    if name.split('-')[0] in PEOPLE: # the same place as another picture of this person, or the middle of the stage
        same = [b for n, b in BOX.items() if b['folder'] == 'people' and n.startswith(name.rsplit('-', 1)[0] + '-')]
        return same[0] if same else {'folder': 'people', 'size': [780, 1520], 'box': [190, 440, 590, 1510], 'how': 'person'}
    if name.endswith('-front'): return {'folder': 'places', 'size': [780, 1520], 'box': [-60, 1040, 840, 1520], 'how': 'front'}
    if name in PLACES: return {'folder': 'places', 'size': [780, 1520], 'box': [0, 0, 780, 1520], 'how': 'scene'}
    return {'folder': 'things', 'size': [480, 480], 'box': [40, 40, 440, 440], 'how': 'thing'} if name in THINGS else None

def cut_out(im):
    """Makes a plain background see-through. Returns None when there is no plain background to remove."""
    a = np.asarray(im).astype(np.int16); alpha = a[..., 3]
    if (alpha < 20).mean() > .03: return im
    rim = np.concatenate([a[0, :, :3], a[-1, :, :3], a[:, 0, :3], a[:, -1, :3]]); c = np.median(rim, 0)
    if (np.abs(rim - c).max(1) < 16).mean() < .55: return None
    near = np.abs(a[..., :3] - c).max(2) < 26; lab, _ = nd.label(near); edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    back = np.isin(lab, edge[edge > 0]); soft = nd.gaussian_filter((~nd.binary_dilation(back, iterations=1)).astype(np.float32), .8)
    out = a.copy(); out[..., 3] = (soft * 255).astype(np.int16); return Image.fromarray(out.astype(np.uint8))

def cut_sheet(im, n):
    """Cuts a sheet of n separate things into n pictures: left to right, then the next row. Loose bits join the nearest thing."""
    a = np.asarray(im)[..., 3] > 40; small = a[::4, ::4]; lab, k = nd.label(small, np.ones((3, 3))); size = nd.sum(small, lab, range(1, k + 1))
    keep = [i + 1 for i in np.argsort(-size)[:n]]
    if len(keep) < n or size[keep[-1] - 1] < size[keep[0] - 1] * .02: return None
    near = np.argmin([nd.distance_transform_edt(lab != i) for i in keep], 0); near = np.asarray(Image.fromarray(near.astype(np.uint8)).resize(im.size, Image.NEAREST))
    parts = []
    for i in range(n):
        out = np.asarray(im).copy(); out[near != i, 3] = 0; ys, xs = np.nonzero(out[..., 3] > 40); parts.append((ys.min(), ys.max(), xs.min(), Image.fromarray(out)))
    parts.sort(key=lambda p: p[0]); rows = []
    for p in parts:
        if rows and p[0] < (rows[-1][0][0] + rows[-1][0][1]) / 2: rows[-1].append(p)
        else: rows.append([p])
    return [p[3] for r in rows for p in sorted(r, key=lambda p: p[2])]

def place(im, size, box, how):
    W, H = size; x0, y0, x1, y1 = box; bw, bh = x1 - x0, y1 - y0
    if how != 'scene': im = im.crop(im.getchannel('A').point(lambda v: 255 * (v > 20)).getbbox())
    rw, rh = bw / im.width, bh / im.height; s = {'scene': max(rw, rh), 'front': max(rw, rh), 'person': rh, 'thing': min(rw, rh), 'hang': rw}[how]
    im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    x = round((x0 + x1 - im.width) / 2); y = {'scene': round((y0 + y1 - im.height) / 2), 'front': y0, 'person': y0, 'thing': y1 - im.height, 'hang': y1 - im.height}[how]
    out = Image.new('RGBA', (W, H)); out.paste(im, (x, y))
    if how == 'hang' and y > 0: # make the string longer, up to the top of the picture
        solid = np.asarray(im)[2:12, :, 3].astype(float).sum(0); sx = x + float((solid * np.arange(im.width)).sum() / max(solid.sum(), 1))
        ImageDraw.Draw(out).line([(sx, 0), (sx, y + 4)], fill=(92, 62, 40, 255), width=2)
    return out

def fit(name, im):
    spec = box_of(name); names = [name] + spec.get('also', [])
    for n in names:
        b = spec if n == name else BOX[n]; out = place(im, b['size'], b['box'], b['how']); out = out.convert('RGB') if b['how'] == 'scene' else out
        out.save(os.path.join(ART, b['folder'], n + '.webp'), quality=86, method=6)
    if spec['folder'] == 'people': Image.new('RGBA', (78, 152)).save(os.path.join(ART, 'people', name + '-blink.webp')) # the old closed eyes would not match
    return names

def main(folder):
    bad = []; done = []
    for f in sorted(os.listdir(folder)):
        name, ext = os.path.splitext(f); names = [n.strip() for n in name.lower().split('+')]
        if ext.lower() not in ('.png', '.webp', '.jpg', '.jpeg'): continue
        unknown = [n for n in names if not box_of(n)]
        if unknown: bad.append(f'{f}: the story has no picture called {", ".join(unknown)} (npm run pictures lists the ones it needs)'); continue
        im = Image.open(os.path.join(folder, f)).convert('RGBA')
        if len(names) > 1 or box_of(names[0])['how'] != 'scene': im = cut_out(im)
        if im is None: bad.append(f'{f}: the background is not see-through and not one plain colour'); continue
        parts = cut_sheet(im, len(names)) if len(names) > 1 else [im]
        if not parts: bad.append(f'{f}: cannot find {len(names)} separate things, they may be touching'); continue
        for n, part in zip(names, parts): done += fit(n, part)
    print('fitted:', ', '.join(done) or 'nothing'); [print('PROBLEM', b) for b in bad]; return bool(bad)
if __name__ == '__main__': sys.exit(main(sys.argv[1]))
