"""Fits pictures from an artist or an image generator into the game.

    python art/fit.py folder-of-new-pictures

Name each picture after the one it replaces, such as shehan-grin.png or shop.png. Any size works. The script trims it,
puts it where the old one stood, and saves it in web/art. It names any picture whose background isn't see-through."""
import sys, os, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
HERE = os.path.dirname(os.path.abspath(__file__)); ART = os.environ.get('ART_OUT', os.path.join(HERE, '..', 'web', 'art'))
BOX = json.load(open(os.path.join(HERE, 'boxes.json')))  # name: folder, canvas size, box on the canvas, how to fit

def cut_out(im):
    """Makes a plain background see-through. Returns None when there is no plain background to remove."""
    a = np.asarray(im).astype(np.int16); alpha = a[..., 3]
    if (alpha < 20).mean() > .03: return im
    rim = np.concatenate([a[0, :, :3], a[-1, :, :3], a[:, 0, :3], a[:, -1, :3]]); c = np.median(rim, 0)
    if (np.abs(rim - c).max(1) < 16).mean() < .55: return None
    near = np.abs(a[..., :3] - c).max(2) < 26; lab, _ = nd.label(near); edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    back = np.isin(lab, edge[edge > 0]); soft = nd.gaussian_filter((~nd.binary_dilation(back, iterations=1)).astype(np.float32), .8)
    out = a.copy(); out[..., 3] = (soft * 255).astype(np.int16); return Image.fromarray(out.astype(np.uint8))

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

def main(folder):
    bad = []; done = []
    for f in sorted(os.listdir(folder)):
        name, ext = os.path.splitext(f); name = name.lower().strip()
        if ext.lower() not in ('.png', '.webp', '.jpg', '.jpeg'): continue
        if name not in BOX: bad.append(f'{f}: no picture has this name'); continue
        im = Image.open(os.path.join(folder, f)).convert('RGBA')
        if BOX[name]['how'] != 'scene': im = cut_out(im)
        if im is None: bad.append(f'{f}: the background is not see-through and not one plain colour'); continue
        for n in [name] + BOX[name].get('also', []):
            b = BOX[n]; out = place(im, b['size'], b['box'], b['how']); out = out.convert('RGB') if b['how'] == 'scene' else out
            out.save(os.path.join(ART, b['folder'], n + '.webp'), quality=86, method=6); done.append(n)
        if BOX[name]['folder'] == 'people': Image.new('RGBA', (78, 152)).save(os.path.join(ART, 'people', name + '-blink.webp')); # the old closed eyes would not match
    print('fitted:', ', '.join(done) or 'nothing'); [print('PROBLEM', b) for b in bad]; return bool(bad)
if __name__ == '__main__': sys.exit(main(sys.argv[1]))
