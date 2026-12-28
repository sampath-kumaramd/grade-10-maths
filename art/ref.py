"""Reference pictures for an artist or an image generator, and boxes.json: where each picture sits on the 780 x 1520 stage."""
import sys, os, json; from draw import *; from PIL import Image
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
for n in sys.argv[2:]:
    f, kw = JOBS[n]; kw = dict(kw); kw.pop('w'); kw.pop('h'); kw.pop('crop', 0); reset(); f(); t = f'/tmp/ref-{os.path.basename(n)}.png'; toon(t, 780, 1520, over=1.5, **kw)
    im = Image.open(t); b = im.getchannel('A').point(lambda a: 255 * (a > 20)).getbbox(); json.dump([b[0] - 195, b[1] - 380, b[2] - 195, b[3] - 380], open(f'/tmp/ref-{os.path.basename(n)}.json', 'w'))
    c = im.crop(b); s = 1400 / max(c.size); c = c.resize((round(c.width * s), round(c.height * s)), Image.LANCZOS); p = Image.new('RGBA', (c.width + 120, c.height + 120)); p.paste(c, (60, 60)); p.save(f'{out}/{os.path.basename(n)}.png'); print(n, b, flush=True)
