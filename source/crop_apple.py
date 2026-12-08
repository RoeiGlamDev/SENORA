import cv2, numpy as np
from PIL import Image, ImageFilter, ImageEnhance
src = cv2.imread('up/peace_apple.png')
x0,y0,x1,y1 = 20,350,490,836
c = src[y0:y1, x0:x1].copy()
# mask the banner strip that pokes into the top-right of the crop
m = np.zeros(c.shape[:2], np.uint8)
m[0:46, 292:] = 255; m[0:53, 330:] = 255
c = cv2.inpaint(c, m, 9, cv2.INPAINT_TELEA)
c = Image.fromarray(cv2.cvtColor(c, cv2.COLOR_BGR2RGB))
c.save('tmpc/apple_raw.jpg', quality=90)
OW, OH = 600, int(600/1.32)
cw, ch = c.size
sc = max(OW/cw, OH/ch); bg = c.resize((int(cw*sc)+2, int(ch*sc)+2), Image.LANCZOS)
bx=(bg.width-OW)//2; by=(bg.height-OH)//2
bg = bg.crop((bx,by,bx+OW,by+OH)).filter(ImageFilter.GaussianBlur(22))
bg = ImageEnhance.Brightness(bg).enhance(0.72)
sf = min(OW/cw, OH/ch); fg = c.resize((int(cw*sf), int(ch*sf)), Image.LANCZOS)
bg.paste(fg, ((OW-fg.width)//2, (OH-fg.height)//2))
bg.save('site3/img/p/peaceapple.jpg', quality=84, optimize=True, progressive=True)
