"""Logo files for the shop site, made from Roei's logo (../up/logo.png, white on transparent).
Nothing is redrawn: the lockup and the SENORA lettering are cropped from his file."""
import os
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'shop', 'img'); os.makedirs(OUT, exist_ok=True)
im = Image.open(os.path.join(HERE, '..', 'up', 'logo.png')).convert('RGBA')
a = np.asarray(im).copy(); a[..., :3] = 255                       # pure white, keep the alpha
full = Image.fromarray(a, 'RGBA')

lock = full.crop((106, 46, 1423, 990))                            # the whole lockup with a little air
lock.resize((1100, round(lock.height * 1100 / lock.width)), Image.LANCZOS).save(os.path.join(OUT, 'logo.webp'), lossless=True, method=6)

w = a.copy(); w[500:531, 400:1080, 3] = 0                          # drop the ground line of the emblem above ENOR
word = Image.fromarray(w, 'RGBA').crop((112, 500, 1416, 792))
word.resize((900, round(word.height * 900 / word.width)), Image.LANCZOS).save(os.path.join(OUT, 'wordmark.webp'), lossless=True, method=6)

emb = full.crop((380, 50, 1130, 528))                              # fawn and mushrooms under the arch
for s in (180, 64):
    bg = Image.new('RGBA', (s, s), (15, 61, 46, 255)); e = emb.copy(); e.thumbnail((int(s * .8), int(s * .8)), Image.LANCZOS)
    bg.alpha_composite(e, ((s - e.width) // 2, (s - e.height) // 2)); bg.convert('RGB').save(os.path.join(OUT, f'icon-{s}.png'), optimize=True)
for f in ('logo.webp', 'wordmark.webp', 'icon-180.png', 'icon-64.png'):
    print(f, Image.open(os.path.join(OUT, f)).size, os.path.getsize(os.path.join(OUT, f)) // 1024, 'KB')
