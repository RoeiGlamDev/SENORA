"""Paint the wooden name plaques out of Roei's boards, so every product can be shown whole.

Uses LaMa (big-lama.pt, Apache-2.0) through PyTorch. Writes <board>_clean.png into $SENORA_SR_CACHE.
The model file is not in the repo: set $SENORA_LAMA to its path.
"""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from labels import ROWS, EXTRA
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.join(HERE, '..', 'up')
CACHE = os.environ.get('SENORA_SR_CACHE', os.path.join(HERE, '.cache'))
LAMA = os.environ.get('SENORA_LAMA', os.path.join(os.path.dirname(os.path.abspath(__file__)), '.cache', 'big-lama.pt'))

def clean(board, extra=()):
    import torch
    im = np.asarray(Image.open(os.path.join(UP, board + '.png')).convert('RGB')); H, W, _ = im.shape
    m = np.zeros((H, W), np.uint8)
    for (y0, y1), xs in ROWS.get(board, []):
        for x0, x1 in xs: m[y0:y1, x0:x1] = 1
    for x0, y0, x1, y1 in list(extra) + EXTRA.get(board, []): m[y0:y1, x0:x1] = 1
    ph, pw = (8 - H % 8) % 8, (8 - W % 8) % 8
    ip = np.pad(im, ((0, ph), (0, pw), (0, 0)), mode='reflect'); mp = np.pad(m, ((0, ph), (0, pw)), mode='reflect')
    model = torch.jit.load(LAMA, map_location='cpu').eval()
    with torch.inference_mode():
        out = model(torch.from_numpy(ip).permute(2, 0, 1)[None].float() / 255., torch.from_numpy(mp)[None, None].float())
    res = (out[0].permute(1, 2, 0).numpy().clip(0, 1) * 255 + .5).astype(np.uint8)[:H, :W]
    os.makedirs(CACHE, exist_ok=True); p = os.path.join(CACHE, board + '_clean.png'); Image.fromarray(res).save(p); print('cleaned', board, '->', p)
    return p

if __name__ == '__main__':
    for b in (sys.argv[1:] or list(ROWS) + list(EXTRA)): clean(b)
