"""Build the SENORA shop site into ../../shop/ :

  index.html            the journey: hero, one scene per collection with a few key pieces, gift boxes, Lulu, the kiosk
  c-<collection>.html   every piece of one collection
  p-<piece>.html        one page per piece (52 pieces + 3 gift boxes): what it is, how to use it, add to cart
  data.js               names and prices for the cart
  shop.css, shop.js, clouds.js, fonts/

All pages sit in one folder on purpose: links and pictures then work the same from any page.
Prices come from ../model3.json (retail). Names and copy: catalog.py and content.py.
Pictures are made once by make_clean.py, make_images.py, make_scenes.py and make_brand.py.
"""
import json, os, re, shutil, html
from PIL import Image
from catalog import P, KINDS, COLLS, GIFTS, SPOTS, GLYPH, SCENES, SITE
import content

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'shop')
M = json.load(open(os.path.join(HERE, '..', 'model3.json'), encoding='utf-8'))
FX = M['fx']
IMG = json.load(open(os.path.join(HERE, 'images.json')))
E = lambda s: html.escape(str(s), quote=True)
BASE = (SITE.get('url') or '').rstrip('/') + '/' if SITE.get('url') else ''   # share pictures need a full address

def T(en, zh):
    """Both languages, side by side. CSS shows the chosen one."""
    return f'<span class="t" lang="en">{en}</span><span class="t" lang="zh-Hans">{zh}</span>'
def usd(cny): return f'${cny / FX:,.2f}'
def rmb(cny): return f'¥{cny:,.0f}' if abs(cny - round(cny)) < .005 else f'¥{cny:,.2f}'
def money(cny): return f'<span class="m" data-c="usd">{usd(cny)}</span><span class="m" data-c="cny">{rmb(cny)}</span>'
def money_other(cny): return f'<span class="m" data-c="usd">{rmb(cny)}</span><span class="m" data-c="cny">{usd(cny)}</span>'
def model(prefix): return next(p for p in M['products'] if p['en'].startswith(prefix))
def tx(s): return re.sub(r'\[\[(.*?)\|\|(.*?)\]\]', lambda m: T(m.group(1), m.group(2)), s, flags=re.S)

ICON = {
 'arrow': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'back': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>',
 'pin': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.4"/></svg>',
 'bag': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 8h14l-1 12H6z"/><path d="M9 8V6.5a3 3 0 0 1 6 0V8"/></svg>',
 'plus': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>',
 'minus': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/></svg>',
 'prev': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M14.5 5.5 8 12l6.5 6.5"/></svg>',
 'next': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M9.5 5.5 16 12l-6.5 6.5"/></svg>',
 'close': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>',
 'menu': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
 'wa': '<svg class="ic-b" viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>',
 'wx': '<svg class="ic-b" viewBox="0 0 24 24" aria-hidden="true"><path d="{WX}"/></svg>',
}
# WhatsApp and WeChat marks: Simple Icons (CC0). The WeChat path is long, so it lives in wechat.path.
ICON['wx'] = ICON['wx'].replace('{WX}', open(os.path.join(HERE, 'wechat.path')).read().strip())

# ------------------------------------------------------------------ everything that can be bought
COLL_OF = {c['key']: c for c in COLLS}; COLL_ID = {c['id']: c for c in COLLS}
GIFT_COLL = dict(id='gifts', name=('Gift boxes', '礼盒'), when=('All year', '全年在架'), title=('Three Gift Boxes', '三款礼盒'),
                 lead=('Packed at the kiosk. Each box costs less than its pieces bought one by one.', '店里现装。每一盒，都比一件件单买更划算。'),
                 scene='lagoon', flip=False, grade='', wx='spores', keys=['gift1', 'gift2', 'gift3'])
ALLC = COLLS + [GIFT_COLL]; COLL_ID['gifts'] = GIFT_COLL

def pic(key):
    i = IMG.get(key) or {}
    return dict(cut=i.get('cut'), photo=i.get('photo'))
ITEMS = []
for key, prefix, en, zh, kind, den, dzh, flags in P:
    m = model(prefix); c = COLL_OF[m['coll']]; fl = flags.split() if flags else []
    ITEMS.append(dict(k=key, c=c['id'], en=en, zh=zh or m['cn'], kind=kind, den=den, dzh=dzh, cny=m['retail'],
                      per=('per 100 g', '每100克') if m['unit'] == '100 g' else None, f=fl, glyph=GLYPH.get(key, ''),
                      **(pic(key) if 'nopic' not in fl else dict(cut=None, photo=None))))
assert len(ITEMS) == len(M['products']) == 52, (len(ITEMS), len(M['products']))
BYK = {i['k']: i for i in ITEMS}
for key, prefix, en, zh, contents, free in GIFTS:
    gm = next(x for x in M['gifts'] if x['en'].startswith(prefix))
    inside_en = ', '.join((f'{q} × ' if q > 1 else '') + BYK[k]['en'] for k, q in contents)
    inside_zh = '、'.join(BYK[k]['zh'] + (f' × {q}' if q > 1 else '') for k, q in contents)
    ITEMS.append(dict(k=key, c='gifts', en=en, zh=zh, kind='gift', cny=gm['retail'], per=None, f=[], glyph='',
                      den=f'Inside: {inside_en}.' + (' A blind-box Lulu comes with it, free.' if free else ''),
                      dzh=f'内含：{inside_zh}。' + ('另送一只鹿鹿盲盒。' if free else ''),
                      contents=contents, free=free, apart=sum(BYK[k]['cny'] * q for k, q in contents), **pic(key)))
BYK = {i['k']: i for i in ITEMS}
KIND_NAME = dict(KINDS, gift=('Gift box', '礼盒'))

def img_cut(it, cls='', sizes='40vw', lazy=True):
    """The product on a clear ground (or its photo, or a character plate when there is no picture yet)."""
    lz = ' loading="lazy" decoding="async"' if lazy else ' decoding="async"'
    if it.get('cut'):
        w, h = it['cut']
        return f'<img class="cut {cls}" src="img/cut/{it["k"]}-s.webp" srcset="img/cut/{it["k"]}-s.webp 560w, img/cut/{it["k"]}.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt=""{lz}>'
    if it.get('photo'):
        w, h = it['photo']
        return f'<img class="cut is-photo {cls}" src="img/p/{it["k"]}-s.webp" srcset="img/p/{it["k"]}-s.webp 640w, img/p/{it["k"]}.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt=""{lz}>'
    return f'<span class="cut is-glyph {cls}" aria-hidden="true"><b lang="zh-Hans">{E(it["glyph"])}</b></span>'
def price_html(it):
    return money(it['cny']) + (f' <span class="per">{T(*it["per"])}</span>' if it['per'] else '')
def scene_img(name, cls='s-img', eager=False):
    w, h = Image.open(os.path.join(OUT, 'img', f'scene-{name}-1600.webp')).size
    pr = ' fetchpriority="high"' if eager else ' loading="lazy"'
    return (f'<img class="{cls}" src="img/scene-{name}-1600.webp" srcset="img/scene-{name}-1600.webp 1600w, img/scene-{name}-2800.webp 2800w" '
            f'sizes="(max-aspect-ratio: 16/9) 178vh, 100vw" width="{w}" height="{h}" alt="" decoding="async"{pr}>')
def scene_vars(c):
    s = SCENES[c['scene']]; px = 1 - s['pod'][0] if c.get('flip') else s['pod'][0]
    return f'--px:{px:.3f};--py:{s["pod"][1]:.3f};--size:{s["size"]}'
def scene_cls(c): return (' is-flip' if c.get('flip') else '') + (f' grade-{c["grade"]}' if c.get('grade') else '')

# ------------------------------------------------------------------ shared shell
def card(it):
    return f'''<article class="card">
  <a class="card-pic" href="p-{it['k']}.html" tabindex="-1" aria-hidden="true">{img_cut(it, sizes='(max-width: 700px) 44vw, 22vw')}<span class="cushion"></span></a>
  <div class="card-meta"><h3><a href="p-{it['k']}.html">{T(E(it['en']), E(it['zh']))}</a></h3>
    <p class="card-alt">{T(E(it['zh']), E(it['en']))}</p></div>
  <div class="card-foot"><span class="card-price">{price_html(it)}</span>
    <button type="button" class="add" data-add="{it['k']}">{ICON['plus']}<span class="vh">{T('Add to cart', '加入购物车')}</span></button></div>
</article>'''

def shell(fname, title_en, title_zh, desc, main, home=False):
    nav_links = ''.join(f'<a href="{h}">{T(a, b)}</a>' for h, a, b in [
        ('index.html#forest', 'Collections', '系列'), ('index.html#gifts', 'Gift Boxes', '礼盒'), ('index.html#lulu', 'Lulu', '鹿鹿'), ('index.html#kiosk', 'The Kiosk', '森林小店')])
    foot_links = '\n        '.join(f'<a href="c-{c["id"]}.html">{T(*c["name"])}</a>' for c in ALLC)
    search = ('\n<meta name="claude:search" content="The SENORA shop: handmade soap and bath bombs shaped like fawns, mushrooms and pinecones. The home page is a journey through clouds: a forest kiosk on a floating island, then one scene per collection where a few pieces stand on a podium and change like a carousel. Every piece has its own page with what it is, how to use it and an add-to-cart button. English or Chinese, US dollars or RMB. Also called a storefront, product catalogue or online shop.">' if home else '')
    page = f'''<!DOCTYPE html>
<html lang="en" data-lang="en" data-cur="usd">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title_en)}</title>{search}
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#dff0f8">
<meta property="og:title" content="{E(title_en)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{BASE}img/og.jpg">{f'{chr(10)}<meta property="og:url" content="{BASE}{fname}">{chr(10)}<link rel="canonical" href="{BASE}{fname}">' if BASE else ''}
<link rel="icon" href="img/icon-64.png" sizes="64x64">
<link rel="apple-touch-icon" href="img/icon-180.png">
<link rel="preload" href="fonts/playfair-italic-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/hanken-grotesk-var.woff2" as="font" type="font/woff2" crossorigin>
<script>
/* Language and currency are set before the first paint, so the page never flashes the wrong one. */
(function(){{var d=document.documentElement,q=new URLSearchParams(location.search),s={{}};
try{{s=window.localStorage||{{}}}}catch(e){{}}
var l=q.get('lang')||s['senora-lang']||(/^zh/i.test(navigator.language||'')?'zh':'en');l=l==='zh'?'zh':'en';
var c=q.get('cur')||s['senora-cur']||(l==='zh'?'cny':'usd');c=c==='cny'?'cny':'usd';
d.setAttribute('data-lang',l);d.setAttribute('data-cur',c);d.lang=l==='zh'?'zh-Hans':'en';d.className+=' js';}})();
</script>
<link rel="stylesheet" href="shop.css">
</head>
<body>
<a class="skip" href="#main">{T('Skip to the page', '跳到正文')}</a>
<canvas id="mist" aria-hidden="true"></canvas>

<header class="nav" id="nav">
  <nav class="nav-links" id="menu" aria-label="Sections">{nav_links}</nav>
  <a class="nav-logo" href="index.html" aria-label="SENORA"><span class="wordmark" aria-hidden="true"></span></a>
  <div class="nav-tools">
    <div class="seg" role="group" aria-label="Language / 语言">
      <button type="button" data-set-lang="en" aria-pressed="true">EN</button>
      <button type="button" data-set-lang="zh" aria-pressed="false" lang="zh-Hans">中文</button>
    </div>
    <div class="seg" role="group" aria-label="Currency / 货币">
      <button type="button" data-set-cur="usd" aria-pressed="true">$</button>
      <button type="button" data-set-cur="cny" aria-pressed="false">¥</button>
    </div>
    <button type="button" class="bagbtn" data-open-cart aria-haspopup="dialog">{ICON['bag']}<span class="bag-n" id="bag-n" hidden>0</span><span class="vh">{T('Cart', '购物车')}</span></button>
    <button type="button" class="menu-btn" aria-expanded="false" aria-controls="menu">{ICON['menu']}<span class="vh">{T('Menu', '菜单')}</span></button>
  </div>
</header>

<main id="main" data-file="{fname}" data-title-en="{E(title_en)}" data-title-zh="{E(title_zh)}">
{main}
</main>

<footer class="foot">
  <div class="wrap foot-in">
    <span class="lockup foot-logo" role="img" aria-label="SENORA Handmade Soap &amp; Bath"></span>
    <div class="foot-cols">
      <nav aria-label="Collections">
        {foot_links}
        <a href="index.html#kiosk">{T('The kiosk', '森林小店')}</a>
      </nav>
      <div class="foot-notes">
        <p>{T(f'Prices in RMB are the kiosk prices and include tax. US dollar prices are converted at ¥{FX:g} to $1, for reference.', f'人民币价格为门店含税价。美元价格按 ¥{FX:g} 兑 $1 换算，仅供参考。')}</p>
        <p>{T('Soap and bath products are not food, even when they look like it. Keep them away from small children.', '香皂和沐浴产品不是食物，哪怕看起来很像。请放在幼儿拿不到的地方。')}</p>
        <p>{T('Pictures show our designs. Colours and details of the finished pieces can differ a little.', '图片为设计效果，成品的颜色和细节可能略有不同。')}</p>
      </div>
    </div>
    <p class="foot-end">© 2026 SENORA</p>
  </div>
</footer>

<aside class="bubbles" aria-label="Chat">
  <div class="bub-pop" id="pop-wa" hidden><p class="bub-t">WhatsApp</p><p class="bub-v" data-wa-text></p><a class="btn btn-solid btn-s" data-wa-link href="#" target="_blank" rel="noopener" hidden>{T('Open WhatsApp', '打开 WhatsApp')}</a></div>
  <div class="bub-pop" id="pop-wx" hidden><p class="bub-t">{T('WeChat', '微信')}</p><p class="bub-v" data-wx-text></p><img class="bub-qr" data-wx-qr alt="" hidden><button type="button" class="btn btn-solid btn-s" data-wx-copy hidden>{T('Copy WeChat ID', '复制微信号')}</button></div>
  <button type="button" class="bub bub-wa" data-pop="pop-wa" aria-expanded="false">{ICON['wa']}<span class="vh">WhatsApp</span></button>
  <button type="button" class="bub bub-wx" data-pop="pop-wx" aria-expanded="false">{ICON['wx']}<span class="vh">{T('WeChat', '微信')}</span></button>
</aside>

<div class="scrim" id="scrim" hidden></div>
<aside class="drawer" id="cart" role="dialog" aria-modal="true" aria-labelledby="cart-h" hidden>
  <header class="drawer-h"><h2 id="cart-h">{T('Your cart', '购物车')}</h2><button type="button" class="ibtn" data-close-cart>{ICON['close']}<span class="vh">{T('Close', '关闭')}</span></button></header>
  <div class="drawer-b" id="cart-items"></div>
  <footer class="drawer-f">
    <p class="cart-sum"><span>{T('Total', '合计')}</span><b id="cart-total"></b></p>
    <p class="cart-note">{T('To order, send us your cart by WhatsApp or WeChat. We confirm it and arrange payment and pick-up with you.', '下单方式：把购物车通过 WhatsApp 或微信发给我们。我们确认后，再和你约定付款与取货。')}</p>
    <div class="cart-act">
      <button type="button" class="btn btn-solid" data-order="wa">{ICON['wa']}{T('Order by WhatsApp', '用 WhatsApp 下单')}</button>
      <button type="button" class="btn btn-glass" data-order="wx">{ICON['wx']}{T('Order by WeChat', '用微信下单')}</button>
    </div>
    <p class="cart-msg" id="cart-msg" role="status" aria-live="polite"></p>
  </footer>
</aside>

<script src="data.js" defer></script>
<script src="clouds.js" defer></script>
<script src="shop.js" defer></script>
</body>
</html>
'''
    left = re.findall(r'\{\{[^}]+\}\}|\[\[|\]\]', page); assert not left, (fname, left[:5])
    open(os.path.join(OUT, fname), 'w', encoding='utf-8').write(page)
    return page

# ------------------------------------------------------------------ home: the journey
def slider_scene(c, n):
    items = [BYK[k] for k in c['keys']]; total = len([i for i in ITEMS if i['c'] == c['id']])
    pods = '\n'.join(
        f'''        <a class="pod" data-i="{i}" data-slot="{i}" href="p-{it['k']}.html"><span class="pod-bob">{img_cut(it, sizes='(max-width: 860px) 70vw, 34vw', lazy=n > 1)}</span><span class="cushion"></span><span class="vh">{T(E(it['en']), E(it['zh']))}</span></a>'''
        for i, it in enumerate(items))
    infos = '\n'.join(
        f'''        <div class="si{' is-on' if i == 0 else ''}" data-i="{i}">
          <h3>{T(E(it['en']), E(it['zh']))}</h3>
          <p class="si-alt">{T(E(it['zh']), E(it['en']))}</p>
          <p class="si-price">{price_html(it)}</p>
          <p class="si-act"><a class="btn btn-solid" href="p-{it['k']}.html">{T('View this piece', '查看详情')}{ICON['arrow']}</a><button type="button" class="btn btn-glass" data-add="{it['k']}">{ICON['bag']}{T('Add to cart', '加入购物车')}</button></p>
        </div>''' for i, it in enumerate(items))
    dots = ''.join(f'<button type="button" class="dot" data-go="{i}" aria-label="{i + 1}"{" aria-current=true" if i == 0 else ""}></button>' for i in range(len(items)))
    return f'''<section class="scene scene--coll{scene_cls(c)}" id="{c['id']}" data-wx="{c['wx']}" style="{scene_vars(c)}" aria-labelledby="{c['id']}-h">
  <div class="s-bg"><div class="sbox">{scene_img(c['scene'])}</div><div class="s-grade"></div></div>
  <div class="s-prod"><div class="sbox"><div class="pods">
{pods}
  </div></div></div>
  <div class="s-ui"><div class="panel">
      <p class="caps">{T(*c['when'])}</p>
      <h2 id="{c['id']}-h">{T(*c['title'])}</h2>
      <p class="lead">{T(*c['lead'])}</p>
      <div class="sis">
{infos}
      </div>
      <div class="ctrl">
        <button type="button" class="ibtn" data-step="-1">{ICON['prev']}<span class="vh">{T('Previous', '上一件')}</span></button>
        <span class="dots">{dots}</span>
        <button type="button" class="ibtn" data-step="1">{ICON['next']}<span class="vh">{T('Next', '下一件')}</span></button>
        <a class="more" href="c-{c['id']}.html">{T(f'See all {total}', f'查看全部{total}件')}{ICON['arrow']}</a>
      </div>
  </div></div>
</section>'''

def home():
    isl = Image.open(os.path.join(OUT, 'img', 'scene-island-1600.webp')).size
    W0, H0 = 1672, 941
    spots = '\n'.join(f'      <button type="button" class="spot" style="--x:{x / W0 * 100:.2f}%;--y:{y / H0 * 100:.2f}%" aria-pressed="false" aria-label="{n}. {E(en)}">{n}</button>' for n, (x, y, en, zh) in enumerate(SPOTS, 1))
    spot_txt = '\n'.join(f'        <li><span class="spot-text">{T(E(en), E(zh))}</span></li>' for x, y, en, zh in SPOTS)
    bb = BYK['blindbox']
    main = f'''<section class="scene scene--hero" id="top" aria-labelledby="hero-h">
  <div class="s-bg">
    <canvas class="sky" aria-hidden="true"></canvas>
    <div class="hero-img"><img src="img/scene-island-1600.webp" srcset="img/scene-island-1600.webp 1600w, img/scene-island-2800.webp 2800w" sizes="(max-width: 860px) 210vw, 100vw" width="{isl[0]}" height="{isl[1]}" alt="" fetchpriority="high" decoding="async"></div>
  </div>
  <div class="s-ui hero-ui">
    <span class="halo" aria-hidden="true"></span>
    <span class="lockup hero-logo" role="img" aria-label="SENORA Handmade Soap &amp; Bath"></span>
    <h1 id="hero-h">{T('A Forest You Can Bathe In', '一座可以泡澡的森林')}</h1>
    <p class="caps caps-rule"><span>{T('Handmade Soap &amp; Bath', '手工皂与沐浴')}</span></p>
    <p class="hero-sub">{T('Artisan soaps and bath bombs inspired by nature, with the charm of forests, mushrooms and gentle animals.', '来自自然的手工皂与泡澡球，带着森林、蘑菇和小动物的可爱。')}</p>
    <p class="hero-act">
      <a class="btn btn-solid" href="#forest">{T('Explore Collections', '逛逛全部系列')}{ICON['arrow']}</a>
      <a class="btn btn-glass" href="#kiosk">{ICON['pin']}{T('Visit the Kiosk', '到店看看')}</a>
    </p>
    <a class="chip" href="#kiosk">{ICON['pin']}<span>{T('Next stop: Chongqing', '下一站：重庆')}</span><i></i><span>{T('Opening 20 May 2027', '2027年5月20日开业')}</span>{ICON['arrow']}</a>
  </div>
</section>

{chr(10).join(slider_scene(c, n) for n, c in enumerate(COLLS, 1))}

{slider_scene(dict(GIFT_COLL, id='gifts'), 5)}

<section class="scene scene--lulu is-flip" id="lulu" data-wx="spores" style="--px:{1 - SCENES['valley']['pod'][0]:.3f};--py:{SCENES['valley']['pod'][1]};--size:.36" aria-labelledby="lulu-h">
  <div class="s-bg"><div class="sbox">{scene_img('valley')}</div></div>
  <div class="s-prod"><div class="sbox"><div class="pods">
        <a class="pod" data-slot="0" href="p-blindbox.html"><span class="pod-bob">{img_cut(bb, sizes='(max-width: 860px) 80vw, 40vw')}</span><span class="cushion"></span><span class="vh">{T(E(bb['en']), E(bb['zh']))}</span></a>
  </div></div></div>
  <div class="s-ui"><div class="panel">
      <p class="caps">{T('Our mascot', '我们的吉祥物')}</p>
      <h2 id="lulu-h">{T('Lulu, the Fawn with Mushroom Antlers', '鹿鹿，头顶蘑菇的小鹿')}</h2>
      <p class="lead">{T('鹿 (lù) is the word for deer, and it sounds like 禄, good fortune. Lulu turns up as a bath bomb, a bath puff and a small figure in a blind box.', '“鹿”与“禄”同音，是好福气的意思。你会在泡澡球、沐浴球和盲盒里遇见鹿鹿。')}</p>
      <p class="pun" lang="zh-Hans">一鹿有你</p>
      <p class="pun-note">{T('“One deer, with you”: a play on 一路有你, with you all the way.', '取“一路有你”的谐音。')}</p>
      <p class="offer">{T(f'Spend {money(299)} and a blind-box Lulu comes with it.', f'消费满{money(299)}，送一只鹿鹿盲盒。')}</p>
      <p class="si-act"><a class="btn btn-solid" href="p-blindbox.html">{T('Meet the four Lulus', '认识四只鹿鹿')}{ICON['arrow']}</a></p>
  </div></div>
</section>

<section class="scene scene--kiosk" id="kiosk" aria-labelledby="kiosk-h">
  <div class="s-bg"><div class="sbox">{scene_img('island')}</div></div>
  <div class="s-prod"><div class="sbox"><div class="spots">
{spots}
  </div></div></div>
  <div class="s-ui"><div class="panel panel-kiosk">
      <div class="k-head">
        <p class="caps">{T('The kiosk', '森林小店')}</p>
        <h2 id="kiosk-h">{T('A Small Forest in the Mall', '商场里的一片小森林')}</h2>
        <p class="lead">{T('Tap a number to see what is there.', '点一下数字，看看那里有什么。')}</p>
      </div>
      <div class="k-say">
        <p class="spot-say" id="spot-say" role="status" aria-live="polite"></p>
        <ol class="spot-list">
{spot_txt}
        </ol>
      </div>
      <dl class="visit">
        <div><dt>{T('City', '城市')}</dt><dd>{T('Chongqing', '重庆')}</dd></div>
        <div><dt>{T('Opens', '开业')}</dt><dd>{T('20 May 2027', '2027年5月20日')}</dd></div>
        <div><dt>{T('Mall', '商场')}</dt><dd>{T('To be announced', '即将公布')}</dd></div>
        <div><dt>{T('Next', '下一站')}</dt><dd>{T('Chengdu', '成都')}</dd></div>
      </dl>
  </div></div>
</section>'''
    return shell('index.html', 'SENORA, handmade soap and bath from a small forest', 'SENORA，来自一片小森林的手工皂与沐浴用品',
                 'SENORA makes handmade soap and bath bombs shaped like fawns, mushrooms and pinecones. See the collections, with prices in US dollars or RMB.', main, home=True)

# ------------------------------------------------------------------ collection pages
def coll_page(c):
    items = [i for i in ITEMS if i['c'] == c['id']]; lo = min(i['cny'] for i in items); hi = max(i['cny'] for i in items)
    others = ''.join(f'<a class="btn btn-glass" href="c-{o["id"]}.html">{T(*o["name"])}</a>' for o in ALLC if o['id'] != c['id'])
    main = f'''<header class="chead{scene_cls(c)}" style="{scene_vars(c)}">
  <div class="chead-bg"><div class="sbox">{scene_img(c['scene'], eager=True)}</div><div class="s-grade"></div></div>
  <div class="wrap chead-in">
    <a class="crumb" href="index.html#{c['id']}">{ICON['back']}{T('Back to the forest', '回到森林')}</a>
    <p class="caps">{T(*c['when'])}</p>
    <h1>{T(*c['title'])}</h1>
    <p class="lead">{T(*c['lead'])}</p>
    <p class="chead-facts"><span>{T(f'{len(items)} pieces', f'{len(items)}件作品')}</span><i></i><span>{money(lo)} {T('to', '至')} {money(hi)}</span></p>
  </div>
</header>
<section class="wrap cgrid" aria-label="Pieces">
{chr(10).join(card(i) for i in items)}
</section>
<nav class="wrap others" aria-label="Other collections"><p class="caps">{T('More to see', '继续逛逛')}</p><p class="others-row">{others}</p></nav>'''
    return shell(f'c-{c["id"]}.html', f'{c["title"][0]} · SENORA', f'{c["title"][1]} · SENORA', c['lead'][0], main)

# ------------------------------------------------------------------ product pages
def prod_page(it):
    c = COLL_ID[it['c']]; kind = it['kind']; ken, kzh = KIND_NAME[kind]
    if kind == 'gift':
        about = ('A gift box we pack at the kiosk from the pieces on the shelf, so it is ready to hand over.', '我们在店里用货架上的作品现装的礼盒，拿到就能送人。')
        steps = [('Choose the box.', '选好礼盒。'), ('We pack it and tie it at the kiosk.', '我们在店里现场装盒、系好。'), ('Hand it over. Each piece inside has its own page here.', '送出去。盒里的每一件，在这里都有自己的页面。')]
        knows = [('It costs less than the same pieces bought one by one.', '比同样的几件单买更划算。')]
        inside = ''.join(f'<li><a href="p-{k}.html">{T(E(BYK[k]["en"]), E(BYK[k]["zh"]))}</a><span class="q">× {q}</span></li>' for k, q in it['contents'])
        if it['free']: inside += f'<li><a href="p-blindbox.html">{T("Lulu blind-box figure, free", "鹿鹿盲盒，赠送")}</a><span class="q">× 1</span></li>'
        extra = f'<h2>{T("What is inside", "盒子里有什么")}</h2><ul class="inside">{inside}</ul><p class="apart">{T("Bought one by one", "单买合计")} {money(it["apart"])}</p>'
        rel = [BYK[k] for k, q in it['contents']][:4]
    else:
        about = content.ABOUT[kind]; steps = content.how(it['k'], kind); knows = content.know(kind, it['f']); extra = ''
        same = [x for x in ITEMS if x['c'] == it['c'] and x['k'] != it['k']]; i0 = [x['k'] for x in ITEMS if x['c'] == it['c']].index(it['k'])
        rel = [same[(i0 + d) % len(same)] for d in range(4)]
    if 'free299' in it['f']: knows = [(f'Free when you spend {money(299)}.', f'消费满{money(299)}即送。')] + knows
    low = it['en'].lower()
    sold = (T('Per 100 g, cut to order', '按100克计价，现切') if it['per'] else T('One box', '一盒') if kind == 'gift' or 'box of' in low or low.endswith('box')
            else T('One set', '一套') if ' set' in low else T('One piece', '单件'))
    photo = ''
    if it.get('photo'):
        w, h = it['photo']
        photo = f'''<section class="wrap pphoto"><figure><img src="img/p/{it['k']}-s.webp" srcset="img/p/{it['k']}-s.webp 640w, img/p/{it['k']}.webp {w}w" sizes="(max-width: 900px) 92vw, 60vw" width="{w}" height="{h}" alt="" loading="lazy" decoding="async"><figcaption>{T('As we designed it', '设计效果图')}</figcaption></figure></section>'''
    main = f'''<section class="phero{scene_cls(c)}" style="{scene_vars(c)}">
  <div class="phero-bg"><div class="sbox">{scene_img(c['scene'], eager=True)}</div><div class="s-grade"></div></div>
  <div class="phero-prod"><div class="sbox"><div class="pods"><div class="pod" data-slot="0"><span class="pod-bob">{img_cut(it, sizes='(max-width: 860px) 80vw, 40vw', lazy=False)}</span><span class="cushion"></span></div></div></div></div>
  <div class="wrap phero-in"><div class="panel buy">
    <a class="crumb" href="c-{c['id']}.html">{ICON['back']}{T(*c['name'])}</a>
    <h1>{T(E(it['en']), E(it['zh']))}</h1>
    <p class="alt">{T(E(it['zh']), E(it['en']))}</p>
    <p class="price"><span class="big">{money(it['cny'])}</span>{f' <span class="per">{T(*it["per"])}</span>' if it['per'] else ''}<span class="other">{money_other(it['cny'])}</span></p>
    <p class="lead">{T(E(it['den']), E(it['dzh']))}</p>
    <div class="buyrow">
      <div class="qty" data-qty><button type="button" class="ibtn" data-q="-1">{ICON['minus']}<span class="vh">{T('Fewer', '减少')}</span></button><output aria-live="polite">1</output><button type="button" class="ibtn" data-q="1">{ICON['plus']}<span class="vh">{T('More', '增加')}</span></button></div>
      <button type="button" class="btn btn-solid" data-add="{it['k']}" data-with-qty>{ICON['bag']}{T('Add to cart', '加入购物车')}</button>
      <button type="button" class="btn btn-sun" data-buy="{it['k']}">{T('Buy now', '立即购买')}</button>
    </div>
    <p class="buy-when">{T('On the shelf', '在架时间')}: {T(*c['when'])}</p>
  </div></div>
</section>
<section class="wrap pbody">
  <div class="pcol">
    <p class="caps">{T(ken, kzh)}</p>
    <h2>{T('About this piece', '关于这件作品')}</h2>
    <p class="big-line">{T(E(it['den']), E(it['dzh']))}</p>
    <p>{T(*about)}</p>
    {extra}
    <h2>{T('How to use it', '怎么用')}</h2>
    <ol class="steps">{''.join(f'<li><span>{T(a, b)}</span></li>' for a, b in steps)}</ol>
  </div>
  <aside class="pside">
    <h2>{T('Good to know', '买前须知')}</h2>
    <dl class="facts">
      <div><dt>{T('Kind', '品类')}</dt><dd>{T(ken, kzh)}</dd></div>
      <div><dt>{T('Collection', '系列')}</dt><dd><a href="c-{c['id']}.html">{T(*c['name'])}</a></dd></div>
      <div><dt>{T('On the shelf', '在架时间')}</dt><dd>{T(*c['when'])}</dd></div>
      <div><dt>{T('Sold as', '销售单位')}</dt><dd>{sold}</dd></div>
      <div><dt>{T('Price', '价格')}</dt><dd>{money(it['cny'])} <span class="other">{money_other(it['cny'])}</span></dd></div>
    </dl>
    <ul class="know">{''.join(f'<li>{T(a, b)}</li>' for a, b in knows)}</ul>
    <p class="howbuy">{T('To buy, add it to your cart and send the cart to us by WhatsApp or WeChat, or pick it up at the kiosk.', '购买方式：加入购物车后，通过 WhatsApp 或微信把购物车发给我们，或者直接到店选购。')}</p>
  </aside>
</section>
{photo}
<section class="wrap prel"><h2>{T('Goes well with', '搭配推荐')}</h2><div class="cgrid cgrid-4">
{chr(10).join(card(x) for x in rel)}
</div></section>'''
    return shell(f'p-{it["k"]}.html', f'{it["en"]} · SENORA', f'{it["zh"]} · SENORA', it['den'], main)

def build():
    os.makedirs(os.path.join(OUT, 'fonts'), exist_ok=True)
    for f in os.listdir(OUT):
        if re.match(r'(p|c)-[\w-]+\.html$', f): os.remove(os.path.join(OUT, f))
    out = [home()] + [coll_page(c) for c in ALLC] + [prod_page(it) for it in ITEMS]
    data = dict(fx=FX, site={k: v for k, v in SITE.items() if k != 'url'}, items={it['k']: dict(en=it['en'], zh=it['zh'], cny=it['cny'], per=list(it['per']) if it['per'] else None,
                img=(f'img/cut/{it["k"]}-s.webp' if it.get('cut') else f'img/p/{it["k"]}-s.webp' if it.get('photo') else ''), glyph=it['glyph']) for it in ITEMS})
    open(os.path.join(OUT, 'data.js'), 'w', encoding='utf-8').write('window.SENORA=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
    for f in ('shop.css', 'shop.js', 'clouds.js'): shutil.copy(os.path.join(HERE, f), os.path.join(OUT, f))
    for old in ('sky.js',):
        if os.path.exists(os.path.join(OUT, old)): os.remove(os.path.join(OUT, old))
    for f in os.listdir(os.path.join(HERE, 'fonts')):
        if f.endswith('.woff2'): shutil.copy(os.path.join(HERE, 'fonts', f), os.path.join(OUT, 'fonts', f))
    js = open(os.path.join(HERE, 'shop.js'), encoding='utf-8').read() if os.path.exists(os.path.join(HERE, 'shop.js')) else ''
    cp = os.path.join(HERE, 'fonts', 'noto-serif-sc-600.chars.txt')
    have = set(open(cp, encoding='utf-8').read()) if os.path.exists(cp) else set()
    text = ''.join(out) + js
    need = {ch for ch in text if '⺀' <= ch <= '鿿' or '＀' <= ch <= '￯' or ch in '“”‘’、。，：；！？《》·—…'}
    miss = ''.join(sorted(need - have))
    print(f'shop: {len(out)} pages ({len(ITEMS)} things to buy), home {len(out[0]) // 1024} KB')
    if miss: print(f'  note: {len(miss)} Chinese characters are not in the display font yet (run make_fonts.py): {miss[:50]}')
    return text

if __name__ == '__main__':
    build()
