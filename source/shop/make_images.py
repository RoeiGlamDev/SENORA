"""Product pictures for the shop site.

1. Cut each product out of Roei's boards (crops_shop.py), painting out stray board lettering.
2. Upscale 4x with Real-ESRGAN x4plus (ncnn, CPU) when the model is available, else Lanczos.
3. Write shop/img/p/<name>.webp (large) and <name>-s.webp (small).

Only rerun when a board changes. The upscaler needs `pip install ncnn` and the model files
(upscayl-standard-4x.param/.bin = Real-ESRGAN x4plus, BSD-3) in $SENORA_SR_MODELS.
"""
import os, sys, json, time
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from crops_shop import BOX, INPAINT

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.join(HERE, '..', 'up')
OUT = os.path.join(HERE, '..', '..', 'shop', 'img', 'p')
CACHE = os.environ.get('SENORA_SR_CACHE', os.path.join(HERE, '.cache'))
MODELS = os.environ.get('SENORA_SR_MODELS', '')
MODEL = 'upscayl-standard-4x'

_net = None
def sr4(img):
    """4x super-resolution, tiled. Falls back to Lanczos without ncnn or the model."""
    global _net
    if _net is None:
        try:
            import ncnn
            n = ncnn.Net(); n.opt.use_vulkan_compute = False; n.opt.num_threads = os.cpu_count() or 4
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
    im = Image.open(os.path.join(UP, name + '.png')).convert('RGB')
    return im

def painted(im, rects):
    """Paint out small rectangles: inpaint, then soften the patch so it reads as background blur."""
    import cv2
    a = cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR); m = np.zeros(a.shape[:2], np.uint8)
    for x0, y0, x1, y1 in rects: m[max(y0, 0):y1, max(x0, 0):x1] = 255
    m = cv2.dilate(m, np.ones((5, 5), np.uint8))
    fill = cv2.inpaint(a, m, 9, cv2.INPAINT_TELEA)
    soft = cv2.GaussianBlur(fill, (0, 0), 14)
    w = cv2.GaussianBlur(m.astype(np.float32) / 255.0, (0, 0), 5)[..., None]
    out = fill * (1 - w) + soft * w
    return Image.fromarray(cv2.cvtColor(out.astype(np.uint8), cv2.COLOR_BGR2RGB))

def main(only=None):
    os.makedirs(OUT, exist_ok=True); os.makedirs(CACHE, exist_ok=True); meta = {}
    for b, items in BOX.items():
        im = board(b)
        for name, box in items:
            if only and name not in only: continue
            src = painted(im, INPAINT[name]) if name in INPAINT else im
            crop = src.crop(box); big_p = os.path.join(CACHE, name + '.png'); t = time.time()
            if os.path.exists(big_p) and Image.open(big_p).size == (crop.width * 4, crop.height * 4): big = Image.open(big_p)
            else: big = sr4(crop); big.save(big_p)
            L = big if big.width <= 1280 else big.resize((1280, round(big.height * 1280 / big.width)), Image.LANCZOS)
            S = big.resize((640, round(big.height * 640 / big.width)), Image.LANCZOS)
            L.save(os.path.join(OUT, name + '.webp'), quality=82, method=6); S.save(os.path.join(OUT, name + '-s.webp'), quality=80, method=6)
            meta[name] = [L.width, L.height]
            print(f'{name:12} {crop.size} -> {L.size}  {time.time() - t:5.1f}s', flush=True)
    mp = os.path.join(HERE, 'images.json'); old = json.load(open(mp)) if os.path.exists(mp) else {}
    old.update(meta); json.dump(old, open(mp, 'w'), indent=0, sort_keys=True)

if __name__ == '__main__':
    main(set(sys.argv[1:]) or None)
