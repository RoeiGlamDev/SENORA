from PIL import Image
AR = 1.32
BOX = {
 'board_forest': [('lulu',(5,100,400,405)),('hotpot',(390,215,700,402)),('mushroom',(770,208,1125,405)),('pinecone',(1130,150,1505,405)),
                  ('forestcake',(20,415,420,655)),('mahjong',(400,432,790,655)),('mossstone',(790,415,1140,655)),('swirlball',(1130,418,1530,655)),
                  ('matcha',(25,680,385,942)),('acorn',(375,655,800,945)),('watermelon',(790,690,1160,945)),('swirlstick',(1130,655,1500,945))],
 'board_xmas': [('friends',(20,100,380,385)),('gingerbread',(380,150,702,385)),('tree',(800,120,1110,385)),('giftbox',(1110,130,1520,385)),
                ('snowglobe',(5,395,390,630)),('cocoa',(400,385,680,630)),('snowflake',(650,395,960,630)),('wreath',(950,390,1215,630)),('santa',(1210,385,1520,630)),
                ('candle',(0,640,350,895)),('xpinecone',(335,650,650,895)),('cabin',(640,640,920,895)),('ornament',(905,635,1240,895)),('stocking',(1225,630,1536,895))],
 'board_cny': [('lion',(35,180,400,425)),('fortune',(390,160,635,425)),('ingot',(625,220,905,425)),('mandarin',(895,220,1195,425)),('pouch',(1185,180,1500,425)),
               ('koi',(15,430,375,680)),('peony',(370,430,650,680)),('lantern',(645,425,980,680)),('rabbit',(985,420,1225,680)),('snake',(1225,420,1520,680)),
               ('plum',(10,690,350,925)),('cake',(360,690,645,925)),('landscape',(645,670,940,925)),('peach',(930,680,1215,925)),('cmahjong',(1200,680,1510,925))],
}
def fit(b, W, H):
    x0,y0,x1,y1 = b; w=x1-x0; h=y1-y0; cx=(x0+x1)/2; cy=(y0+y1)/2
    if w/h > AR: h = w/AR
    else: w = h*AR
    x0=cx-w/2; x1=cx+w/2; y0=cy-h/2; y1=cy+h/2
    if x0<0: x1-=x0; x0=0
    if x1>W: x0-=x1-W; x1=W
    if y0<0: y1-=y0; y0=0
    if y1>H: y0-=y1-H; y1=H
    return tuple(int(round(v)) for v in (x0,y0,x1,y1))
from PIL import ImageFilter, ImageEnhance
names=[]
OW, OH = 600, int(600/AR)
for board, items in BOX.items():
    im = Image.open(f'up/{board}.png').convert('RGB'); W,H = im.size
    for n, b in items:
        c = im.crop(b); cw, ch = c.size
        sc = max(OW/cw, OH/ch); bg = c.resize((int(cw*sc)+2, int(ch*sc)+2), Image.LANCZOS)
        bx = (bg.width-OW)//2; by = (bg.height-OH)//2; bg = bg.crop((bx,by,bx+OW,by+OH)).filter(ImageFilter.GaussianBlur(22))
        bg = ImageEnhance.Brightness(bg).enhance(0.72)
        sf = min(OW/cw, OH/ch); fg = c.resize((int(cw*sf), int(ch*sf)), Image.LANCZOS)
        bg.paste(fg, ((OW-fg.width)//2, (OH-fg.height)//2))
        bg.save(f'site3/img/p/{n}.jpg', quality=84, optimize=True, progressive=True); names.append(n)
# contact sheet
ims=[Image.open(f'site3/img/p/{n}.jpg').resize((300,227)) for n in names]
cols=8; rows=(len(ims)+cols-1)//cols
s=Image.new('RGB',(cols*300,rows*227),'white')
for i,t in enumerate(ims): s.paste(t,((i%cols)*300,(i//cols)*227))
s.save('up/crops_sheet.jpg',quality=80); print(len(names))
