"""Cut the kiosk out of the mall render so it can stand in the clouds (also removes the other brands' shop signs).

Writes shop/img/island-<name>.webp (alpha) in two sizes. Source: ../up/kiosk1.png, kiosk3.png, or their 4x upscales
in $SENORA_SR_CACHE (kiosk1_4x.png ...) when present.
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.join(HERE, '..', 'up'); OUT = os.path.join(HERE, '..', '..', 'shop', 'img')
CACHE = os.environ.get('SENORA_SR_CACHE', os.path.join(HERE, '.cache'))
# Outline of the kiosk in source pixels (1672 x 941), clockwise from the left tip of the platform.
POLY = {
 'kiosk3': [(4,585),(55,655),(200,715),(400,775),(560,825),(590,835),(1060,865),(1075,862),(1305,805),(1505,705),(1648,612),(1670,545),
            (1664,420),(1642,330),(1604,200),(1562,128),(1410,122),(1384,186),(1340,230),(1250,212),(1165,205),(1060,220),(1030,262),(950,222),
            (885,205),(832,202),(795,160),(742,176),(725,112),(560,110),(520,100),(360,78),(300,88),(240,118),(190,188),(150,232),(85,268),
            (58,340),(38,430),(12,500)],
 'kiosk1': [(14,578),(22,612),(150,705),(338,818),(352,822),(735,892),(745,896),(1005,876),(1305,756),(1565,636),(1648,590),(1656,520),
            (1644,420),(1624,330),(1612,250),(1592,200),(1562,150),(1500,128),(1410,132),(1384,186),(1368,232),(1342,278),(1276,212),(1196,208),
            (1096,220),(1070,266),(990,232),(926,206),(880,202),(846,162),(790,172),(872,132),(800,108),(700,112),(570,112),(480,110),(420,96),
            (340,86),(280,118),(225,170),(190,228),(155,238),(85,268),(68,330),(40,430),(24,500)],
}
def cut(name, width_out=(2800, 1400)):
    big = os.path.join(CACHE, name + '_4x.png')
    im = Image.open(big if os.path.exists(big) else os.path.join(UP, name + '.png')).convert('RGB')
    W0, H0 = Image.open(os.path.join(UP, name + '.png')).size; s = im.width / W0
    m = Image.new('L', (W0 * 2, H0 * 2), 0)
    ImageDraw.Draw(m).polygon([(x * 2, y * 2) for x, y in POLY[name]], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(26)).resize(im.size, Image.LANCZOS)
    a = np.asarray(m, np.float32) / 255.0
    a = np.clip((a - 0.30) / 0.55, 0, 1); a = a * a * (3 - 2 * a)          # solid inside, soft 10-15 px edge
    yy = np.linspace(0, 1, im.height, dtype=np.float32)[:, None]
    a *= np.clip((yy - 0.085) / 0.05, 0, 1)                                  # nothing above the shop-sign line
    rgba = np.dstack([np.asarray(im), (a * 255 + 0.5).astype(np.uint8)])
    out = Image.fromarray(rgba, 'RGBA')
    box = out.getbbox(); out = out.crop(box)
    for w in width_out:
        o = out if out.width <= w else out.resize((w, round(out.height * w / out.width)), Image.LANCZOS)
        p = os.path.join(OUT, f'island-{name}-{w}.webp'); o.save(p, quality=84, method=6, alpha_quality=90)
        print(name, o.size, os.path.getsize(p) // 1024, 'KB', 'source', 'x%.0f' % s)
    return box, out.size
if __name__ == '__main__':
    import json
    os.makedirs(OUT, exist_ok=True); jp = os.path.join(HERE, 'kiosk.json')
    meta = json.load(open(jp)) if os.path.exists(jp) else {}
    for n in (sys.argv[1:] or ['kiosk3', 'kiosk1']):
        box, size = cut(n); s = size[0] / (box[2] - box[0])
        meta[n] = {'box': [round(v / s) for v in box], 'ratio': round(size[0] / size[1], 4)}   # box in source pixels
    json.dump(meta, open(jp, 'w'), indent=0, sort_keys=True)
