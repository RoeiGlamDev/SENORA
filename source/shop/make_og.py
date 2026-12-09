"""Share picture (shop/img/og.jpg, 1200 x 630): Roei's island picture, cropped. Run after make_scenes.py."""
import os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); IMG = os.path.join(HERE, '..', '..', 'shop', 'img')
im = Image.open(os.path.join(IMG, 'scene-island-2800.webp')).convert('RGB')
W, H = 1200, 630
im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
top = round((im.height - H) * .62)
im.crop((0, top, W, top + H)).save(os.path.join(IMG, 'og.jpg'), quality=86, optimize=True, progressive=True)
print('og.jpg', os.path.getsize(os.path.join(IMG, 'og.jpg')) // 1024, 'KB')
