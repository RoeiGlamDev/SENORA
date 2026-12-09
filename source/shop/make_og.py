"""Share picture (shop/img/og.jpg, 1200 x 630): the kiosk on the cloud sea. Needs the cloud stills and the kiosk cut-out."""
import os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); IMG = os.path.join(HERE, '..', '..', 'shop', 'img')
back = Image.open(os.path.join(IMG, 'sky-back.jpg')).convert('RGBA'); front = Image.open(os.path.join(IMG, 'sky-front.webp')).convert('RGBA')
isl = Image.open(os.path.join(IMG, 'island-kiosk3-1400.webp')).convert('RGBA')
W, H = 1200, 630
bg = back.resize((W, round(back.height * W / back.width)), Image.LANCZOS).crop((0, 120, W, 120 + H))
fr = front.resize((W, round(front.height * W / front.width)), Image.LANCZOS).crop((0, 120, W, 120 + H))
i = isl.resize((1040, round(isl.height * 1040 / isl.width)), Image.LANCZOS)
bg.alpha_composite(i, ((W - i.width) // 2, H - i.height - 44)); bg.alpha_composite(fr)
bg.convert('RGB').save(os.path.join(IMG, 'og.jpg'), quality=86, optimize=True, progressive=True)
print('og.jpg', os.path.getsize(os.path.join(IMG, 'og.jpg')) // 1024, 'KB')
