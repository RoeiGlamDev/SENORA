"""Product pictures for the shop site.

1. make_clean.py first paints the name plaques out of Roei's boards.
2. Here: crop each product whole (crops_shop.py), upscale 4x (Real-ESRGAN x4plus via ncnn; Lanczos without it),
   write the photo shop/img/p/<name>.webp (+ -s), then cut the product out of its background (rembg, u2net)
   and write shop/img/cut/<name>.webp (+ -s) with transparency.

Only rerun when a board changes. Models are not in the repo:
  $SENORA_SR_MODELS  folder with upscayl-standard-4x.param/.bin (Real-ESRGAN x4plus, BSD-3)
  rembg downloads u2net and isnet-general-use (Apache-2.0) by itself on first use. crops_shop.CUT picks the model per piece.
"""
import os, sys, json, time
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from crops_shop import BOX, CUT, TRIM

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.join(HERE, '..', 'up')
OUT = os.path.join(HERE, '..', '..', 'shop', 'img')
CACHE = os.environ.get('SENORA_SR_CACHE', os.path.join(HERE, '.cache'))
MODELS = os.environ.get('SENORA_SR_MODELS', '')
MODEL = 'upscayl-standard-4x'
THREADS = int(os.environ.get('SENORA_THREADS', os.cpu_count() or 4))

_net = None
def sr4(img):
    """4x super-resolution, tiled. Falls back to Lanczos without ncnn or the model."""
    global _net
    if _net is None:
        try:
            import ncnn
            n = ncnn.Net(); n.opt.use_vulkan_compute = False; n.opt.num_threads = THREADS
            assert n.load_param(os.path.join(MODELS, MODEL + '.param')) == 0
            assert n.load_model(os.path.join(MODELS, MODEL + '.bin')) == 0
            _net = (ncnn, n)
        except Exception as e:
            print('  no upscaler model (%s): using Lanczos' % e); _net = False
    if not _net:
        return img.resize((img.width * 4, img.height * 4), Image.LANCZOS)
    ncnn, n = _net
    a = np.asarray(img.convert('RGB'), np.float32) / 255.0; H, W, _ = a.shape
    out = np.zeros((H * 4, W * 4, 3), np.float32); tile, pad = 160, 12
    for y in range(0, H, tile):
        for x in range(0, W, tile):
            y0, y1, x0, x1 = max(y - pad, 0), min(y + tile + pad, H), max(x - pad, 0), min(x + tile + pad, W)
            src = np.ascontiguousarray(a[y0:y1, x0:x1].transpose(2, 0, 1))   # keep alive: ncnn.Mat does not own it
            m = ncnn.Mat(src).clone(); ex = n.create_extractor(); ex.input('data', m); _, o = ex.extract('output')
            o = np.array(o, dtype=np.float32, copy=True).transpose(1, 2, 0)
            ty, tx = (y - y0) * 4, (x - x0) * 4; th, tw = (min(y + tile, H) - y) * 4, (min(x + tile, W) - x) * 4
            out[y * 4:y * 4 + th, x * 4:x * 4 + tw] = o[ty:ty + th, tx:tx + tw]
            del ex, m, src
    return Image.fromarray((np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8))

def board(name):
    clean = os.path.join(CACHE, name + '_clean.png')
    if not os.path.exists(clean): print('  (no cleaned board for %s: run make_clean.py; using the original)' % name)
    return Image.open(clean if os.path.exists(clean) else os.path.join(UP, name + '.png')).convert('RGB')

_ses = {}
def _mask(small, model):
    from rembg import remove, new_session
    if model not in _ses: _ses[model] = new_session(model)
    return np.asarray(remove(small, session=_ses[model], only_mask=True, post_process_mask=True), np.float32) / 255.0

def cutout(big, model):
    """The product on a transparent ground, trimmed, or None when the model finds nothing.
    model: 'u2net', 'isnet-general-use', or 'both' (what either of the two finds)."""
    s = 1400 / max(big.size); small = big.resize((round(big.width * s), round(big.height * s)), Image.LANCZOS) if s < 1 else big
    a = np.maximum(_mask(small, 'u2net'), _mask(small, 'isnet-general-use')) if model == 'both' else _mask(small, model)
    a = np.clip((a - .35) / .5, 0, 1)                                         # firm edge, no grey halo
    try:                                                                      # drop stray specks (a petal, a bubble)
        from scipy import ndimage
        lab, n = ndimage.label(a > .3)
        if n > 1:
            area = ndimage.sum(np.ones_like(a), lab, range(1, n + 1)); keep = np.concatenate([[False], area >= .03 * area.max()])
            a = a * keep[lab]
    except ImportError: pass
    al = Image.fromarray((a * 255).astype(np.uint8)).resize(big.size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2))
    bb = al.point(lambda v: 255 if v > 24 else 0).getbbox()
    if not bb or (bb[2] - bb[0]) * (bb[3] - bb[1]) < .08 * big.width * big.height: return None
    out = big.convert('RGBA'); out.putalpha(al)
    pad = round(.03 * max(bb[2] - bb[0], bb[3] - bb[1]))
    return out.crop((max(bb[0] - pad, 0), max(bb[1] - pad, 0), min(bb[2] + pad, big.width), min(bb[3] + pad, big.height)))

def fit(im, side):
    s = side / max(im.size)
    return im if s >= 1 else im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)

def main(only=None, cut_only=False):
    for d in ('p', 'cut'): os.makedirs(os.path.join(OUT, d), exist_ok=True)
    os.makedirs(CACHE, exist_ok=True); meta = {}
    for b, items in BOX.items():
        im = None
        for name, box in items:
            if only and name not in only: continue
            if im is None: im = board(b)
            crop = im.crop(box); big_p = os.path.join(CACHE, name + '_v2.png'); t = time.time()
            if os.path.exists(big_p) and Image.open(big_p).size == (crop.width * 4, crop.height * 4): big = Image.open(big_p).convert('RGB')
            else: big = sr4(crop); big.save(big_p)
            L = fit(big, 1280); S = fit(big, 640)
            L.save(os.path.join(OUT, 'p', name + '.webp'), quality=82, method=6); S.save(os.path.join(OUT, 'p', name + '-s.webp'), quality=80, method=6)
            entry = {'photo': [L.width, L.height]}
            model = CUT.get(name, 'u2net')
            c = cutout(big, model) if model != 'rect' else None
            if c is not None and name in TRIM:
                al = np.asarray(c.getchannel('A')).copy()
                for x0, y0, x1, y1 in TRIM[name]: al[round(y0 * c.height):round(y1 * c.height), round(x0 * c.width):round(x1 * c.width)] = 0
                c.putalpha(Image.fromarray(al)); c = c.crop(c.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox())
            if c is not None:
                CL = fit(c, 1100); CS = fit(c, 560)
                CL.save(os.path.join(OUT, 'cut', name + '.webp'), quality=88, method=6); CS.save(os.path.join(OUT, 'cut', name + '-s.webp'), quality=84, method=6)
                entry['cut'] = [CL.width, CL.height]
            else:
                for sfx in ('', '-s'):
                    p = os.path.join(OUT, 'cut', name + sfx + '.webp')
                    if os.path.exists(p): os.remove(p)
            meta[name] = entry
            print(f'{name:12} {crop.size} photo {L.size} cut {entry.get("cut")} [{model}] {time.time() - t:5.1f}s', flush=True)
    mp = os.path.join(HERE, 'images.json'); old = json.load(open(mp)) if os.path.exists(mp) else {}
    old = {k: v for k, v in old.items() if isinstance(v, dict)}; old.update(meta); json.dump(old, open(mp, 'w'), indent=0, sort_keys=True)

if __name__ == '__main__':
    main(set(sys.argv[1:]) or None)
