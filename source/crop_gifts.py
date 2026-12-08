"""Crop the three gift boxes from up/gifts.png into site3/img/p/gift1-3.jpg (run after crops_addons.py)."""
from PIL import Image, ImageFilter, ImageEnhance
OW, OH = 600, int(600 / 1.32)
def letterbox(c):
    cw, ch = c.size; sc = max(OW / cw, OH / ch)
    bg = c.resize((int(cw * sc) + 2, int(ch * sc) + 2), Image.LANCZOS)
    bx = (bg.width - OW) // 2; by = (bg.height - OH) // 2
    bg = ImageEnhance.Brightness(bg.crop((bx, by, bx + OW, by + OH)).filter(ImageFilter.GaussianBlur(22))).enhance(0.72)
    sf = min(OW / cw, OH / ch); fg = c.resize((int(cw * sf), int(ch * sf)), Image.LANCZOS)
    bg.paste(fg, ((OW - fg.width) // 2, (OH - fg.height) // 2)); return bg
im = Image.open('up/gifts.png').convert('RGB')
for n, b in [('gift1', (55, 135, 485, 605)), ('gift2', (490, 225, 1005, 615)), ('gift3', (1012, 65, 1505, 608))]:
    letterbox(im.crop(b)).save(f'site3/img/p/{n}.jpg', quality=84, optimize=True, progressive=True)
