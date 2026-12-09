"""Roei's scene pictures for the shop: shop/img/scene-<name>-1600.webp and -2800.webp.
Uses the 4x upscales in $SENORA_SR_CACHE when they exist (scene_<name>_4x.png), else the originals in ../up/."""
import os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.join(HERE, '..', 'up'); OUT = os.path.join(HERE, '..', '..', 'shop', 'img')
CACHE = os.environ.get('SENORA_SR_CACHE', os.path.join(HERE, '.cache'))
os.makedirs(OUT, exist_ok=True)
for name in (sys.argv[1:] or ['island', 'arch', 'lagoon', 'valley']):
    big = os.path.join(CACHE, f'scene_{name}_4x.png'); src = big if os.path.exists(big) else os.path.join(UP, f'scene_{name}.webp')
    im = Image.open(src).convert('RGB')
    for w, q in ((1600, 82), (2800, 78)):
        o = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS); p = os.path.join(OUT, f'scene-{name}-{w}.webp'); o.save(p, quality=q, method=6)
        print(name, o.size, os.path.getsize(p) // 1024, 'KB', '(4x source)' if src == big else '(original)')
