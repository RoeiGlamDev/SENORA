from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
AR=1.32; OW,OH=600,int(600/1.32)
def letterbox(c):
    cw,ch=c.size; sc=max(OW/cw,OH/ch); bg=c.resize((int(cw*sc)+2,int(ch*sc)+2),Image.LANCZOS)
    bx=(bg.width-OW)//2; by=(bg.height-OH)//2; bg=bg.crop((bx,by,bx+OW,by+OH)).filter(ImageFilter.GaussianBlur(22))
    bg=ImageEnhance.Brightness(bg).enhance(0.8)
    sf=min(OW/cw,OH/ch); fg=c.resize((int(cw*sf),int(ch*sf)),Image.LANCZOS); bg.paste(fg,((OW-fg.width)//2,(OH-fg.height)//2)); return bg
im=Image.open('up/board_addons.png').convert('RGB')
BOX=[('scrub',(22,170,322,405)),('lotion',(333,155,612,405)),('handcream',(623,175,905,405)),('loofah',(916,165,1206,405)),
     ('brush',(22,575,322,812)),('mitt',(333,580,613,812)),('puff',(625,575,906,812)),('soapdish',(917,585,1207,812)),
     ('sisal',(22,1000,380,1248)),('blindbox',(395,1002,835,1248))]
for n,b in BOX: letterbox(im.crop(b)).save(f'site3/img/p/{n}.jpg',quality=84,optimize=True,progressive=True)
# gift-box collages (2x2 of contents)
logo=Image.open('site3/img/logo.png').convert('RGBA')
def tile(name,w,h):
    t=Image.open(f'site3/img/p/{name}.jpg'); sc=max(w/t.width,h/t.height); t=t.resize((int(t.width*sc)+1,int(t.height*sc)+1),Image.LANCZOS)
    x=(t.width-w)//2; y=(t.height-h)//2; return t.crop((x,y,x+w,y+h))
def logotile(w,h):
    t=Image.new('RGB',(w,h),(15,61,46)); l=logo.copy(); l.thumbnail((int(w*0.8),int(h*0.8))); t.paste(l,((w-l.width)//2,(h-l.height)//2),l); return t
GIFTS={'gift1':['swirlball','mossstone','sisal','LOGO'],'gift2':['lulu','matcha','handcream','blindbox'],'gift3':['lotion','scrub','hotpot','acorn']}
for g,items in GIFTS.items():
    c=Image.new('RGB',(OW,OH),(250,247,239)); w=(OW-6)//2; h=(OH-6)//2
    for i,n in enumerate(items):
        t=logotile(w,h) if n=='LOGO' else tile(n,w,h)
        c.paste(t,((i%2)*(w+6),(i//2)*(h+6)))
    c.save(f'site3/img/p/{g}.jpg',quality=84,optimize=True,progressive=True)
names=[n for n,_ in BOX]+list(GIFTS)
ims=[Image.open(f'site3/img/p/{n}.jpg').resize((300,227)) for n in names]
s=Image.new('RGB',(5*300,3*227),'white')
for i,t in enumerate(ims): s.paste(t,((i%5)*300,(i//5)*227))
s.save('up/addons_sheet.jpg',quality=80); print('ok',len(names))
