"""Build the SENORA shop site: ../../shop/index.html (+ shop.css, shop.js, sky.js, fonts).

Prices come from ../model3.json (retail price per product), so run ../senora_model.py first when a price changes.
Names and copy come from catalog.py. Pictures are made once by make_images.py, make_kiosk.py and make_brand.py.
"""
import json, os, re, shutil, hashlib, html
from PIL import Image
from catalog import P, KINDS, COLLS, GIFTS, SPOTS, GLYPH

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'shop')
M = json.load(open(os.path.join(HERE, '..', 'model3.json'), encoding='utf-8'))
FX = M['fx']
IMG = json.load(open(os.path.join(HERE, 'images.json')))
KIOSK = json.load(open(os.path.join(HERE, 'kiosk.json')))
E = lambda s: html.escape(str(s), quote=True)

def T(en, zh):
    """Both languages, side by side. CSS shows the chosen one."""
    return f'<span class="t" lang="en">{en}</span><span class="t" lang="zh-Hans">{zh}</span>'
def usd(cny): return f'${cny / FX:,.2f}'
def rmb(cny): return f'¥{cny:,.0f}' if abs(cny - round(cny)) < .005 else f'¥{cny:,.2f}'
def money(cny): return f'<span class="m" data-c="usd">{usd(cny)}</span><span class="m" data-c="cny">{rmb(cny)}</span>'
def model(prefix): return next(p for p in M['products'] if p['en'].startswith(prefix))
NUM = {10: ('Ten', '十'), 12: ('Twelve', '十二'), 15: ('Fifteen', '十五'), 52: ('Fifty-two', '五十二')}

# ------------------------------------------------------------------ the catalogue: copy joined to the model's prices
COLL_OF = {c['key']: c for c in COLLS}
ITEMS = []
for key, prefix, en, zh, kind, den, dzh, flags in P:
    m = model(prefix); c = COLL_OF[m['coll']]
    w, h = IMG.get(key, (0, 0)) if 'nopic' not in flags else (0, 0)
    ITEMS.append(dict(k=key, c=c['id'], tone=c['tone'], en=en, zh=zh or m['cn'], kind=kind, ken=KINDS[kind][0], kzh=KINDS[kind][1],
                      den=den, dzh=dzh, cny=m['retail'], per=['per 100 g', '每100克'] if m['unit'] == '100 g' else None,
                      w=w, h=h, src=f'img/p/{key}.webp' if w else '', glyph=GLYPH.get(key, ''), f=flags.split() if flags else [],
                      cen=c['name'][0], czh=c['name'][1], wen=c['when'][0], wzh=c['when'][1]))
assert len(ITEMS) == len(M['products']) == 52, (len(ITEMS), len(M['products']))
BYK = {i['k']: i for i in ITEMS}

def price_html(it):
    per = f' <span class="per">{T(*it["per"])}</span>' if it['per'] else ''
    return money(it['cny']) + per

def plate(it, n):
    ar = round(it['w'] / it['h'], 3) if it['w'] else 1.2
    if it['w']:
        small = f'img/p/{it["k"]}-s.webp'
        pic = (f'<span class="plate-img"><img src="{small}" srcset="{small} 640w, {it["src"]} {it["w"]}w" '
               f'sizes="(max-width: 860px) 92vw, 46vw" width="{it["w"]}" height="{it["h"]}" alt="" loading="lazy" decoding="async"></span>')
    else:
        pic = f'<span class="plate-img plate-glyph" aria-hidden="true"><b lang="zh-Hans">{E(it["glyph"])}</b></span>'
    return (f'<li class="plate rv" style="--ar:{ar};--i:{n % 5}"><button type="button" class="plate-btn" data-p="{it["k"]}" aria-haspopup="dialog">{pic}'
            f'<span class="plate-meta"><span class="plate-name">{T(E(it["en"]), E(it["zh"]))}</span>'
            f'<span class="plate-price">{price_html(it)}</span>'
            f'<span class="plate-alt">{T(E(it["zh"]), E(it["en"]))}</span>'
            f'<span class="plate-kind">{T(it["ken"], it["kzh"])}</span></span></button></li>')

def collection(c):
    items = [i for i in ITEMS if i['c'] == c['id']]; lo = min(i['cny'] for i in items); hi = max(i['cny'] for i in items)
    plates = '\n'.join(plate(it, n) for n, it in enumerate(items))
    return f'''<section class="coll tone-{c['tone']}" id="{c['id']}" aria-labelledby="{c['id']}-h">
  <div class="wrap">
    <header class="coll-head rv">
      <h2 id="{c['id']}-h">{T(*c['title'])}</h2>
      <div class="coll-lead"><p>{T(*c['lead'])}</p>
        <dl class="facts">
          <div><dt>{T('Pieces', '件数')}</dt><dd>{len(items)}</dd></div>
          <div><dt>{T('On shelf', '在架时间')}</dt><dd>{T(*c['when'])}</dd></div>
          <div><dt>{T('Prices', '价格')}</dt><dd>{money(lo)} {T('to', '至')} {money(hi)}</dd></div>
        </dl>
      </div>
    </header>
    <ul class="plates">
{plates}
    </ul>
  </div>
</section>'''

def door(c, n):
    items = [i for i in ITEMS if i['c'] == c['id']]; it = BYK[c['door']]; cnt = len(items)
    return f'''    <a class="door tone-{c['tone']} rv" href="#{c['id']}" style="--pos:{c['door_pos']};--i:{n}">
      <span class="door-img"><img src="{it['src']}" width="{it['w']}" height="{it['h']}" alt="" loading="lazy" decoding="async"></span>
      <span class="door-veil"></span>
      <canvas class="door-wx" data-wx="{c['wx']}" aria-hidden="true"></canvas>
      <span class="door-text">
        <span class="door-name">{T(*c['name'])}</span>
        <span class="door-sub">{T(*c['when'])}</span>
        <span class="door-go">{T(f'See the {cnt} pieces', f'看这{cnt}件作品')}</span>
      </span>
    </a>'''

def gift(g):
    key, prefix, en, zh, contents, free = g
    gm = next(x for x in M['gifts'] if x['en'].startswith(prefix)); w, h = IMG[key]
    apart = sum(BYK[k]['cny'] * q for k, q in contents)
    rows = ''.join(f'<li><span>{T(E(BYK[k]["en"]), E(BYK[k]["zh"]))}</span><span class="q">× {q}</span></li>' for k, q in contents)
    if free: rows += f'<li class="free"><span>{T("Lulu blind-box figure, free", "鹿鹿盲盒，赠送")}</span><span class="q">× 1</span></li>'
    small = f'img/p/{key}-s.webp'
    return f'''      <li class="gift rv" style="--ar:{round(w / h, 3)}">
        <div class="gift-pic"><img src="{small}" srcset="{small} 640w, img/p/{key}.webp {w}w" sizes="(max-width: 860px) 92vw, 34vw" width="{w}" height="{h}" alt="" loading="lazy" decoding="async"></div>
        <div class="gift-top">
          <h3 class="gift-name">{T(E(en), E(zh))}</h3>
          <span class="gift-price">{money(gm['retail'])}</span>
          <span class="gift-alt">{T(E(zh), E(en))}</span>
          <span class="gift-apart">{T('One by one', '单买合计')} {money(apart)}</span>
        </div>
        <ul class="gift-in">{rows}</ul>
      </li>'''

def spots():
    x0, y0, x1, y1 = KIOSK['kiosk1']['box']; b = []; l = []
    for n, (x, y, en, zh) in enumerate(SPOTS, 1):
        b.append(f'      <button type="button" class="spot" style="--x:{(x - x0) / (x1 - x0) * 100:.2f}%;--y:{(y - y0) / (y1 - y0) * 100:.2f}%" aria-pressed="false" aria-label="{n}. {E(en)}">{n}</button>')
        l.append(f'      <li><span class="spot-text">{T(E(en), E(zh))}</span></li>')
    return '\n'.join(b), '\n'.join(l)

def size(name):
    return Image.open(os.path.join(OUT, 'img', name)).size

def build():
    tpl = open(os.path.join(HERE, 'template.html'), encoding='utf-8').read()
    css = open(os.path.join(HERE, 'shop.css'), encoding='utf-8').read()
    js = open(os.path.join(HERE, 'shop.js'), encoding='utf-8').read(); sky = open(os.path.join(HERE, 'sky.js'), encoding='utf-8').read()
    v = hashlib.sha1((css + js + sky).encode()).hexdigest()[:8]
    sb, sl = spots(); i3 = size('island-kiosk3-1400.webp'); i1 = size('island-kiosk1-1400.webp'); bb = IMG['blindbox']
    data = dict(fx=FX, items=[{k: v2 for k, v2 in it.items() if k not in ('kind',)} for it in ITEMS])
    rep = {
        '{{V}}': v, '{{FX}}': f'{FX:g}',
        '{{DOORS}}': '\n'.join(door(c, n) for n, c in enumerate(COLLS)),
        '{{JUMP}}': ''.join(f'<a href="#{c["id"]}">{T(*c["name"])}</a>' for c in COLLS),
        '{{COLLECTIONS}}': '\n'.join(collection(c) for c in COLLS),
        '{{GIFTS}}': '\n'.join(gift(g) for g in GIFTS),
        '{{SPOTS}}': sb, '{{SPOTLIST}}': sl,
        '{{FOOTLINKS}}': '\n        '.join(f'<a href="#{c["id"]}">{T(*c["name"])}</a>' for c in COLLS),
        '{{ISL3_W}}': str(i3[0]), '{{ISL3_H}}': str(i3[1]), '{{ISL1_W}}': str(i1[0]), '{{ISL1_H}}': str(i1[1]),
        '{{BB_W}}': str(bb[0]), '{{BB_H}}': str(bb[1]),
        '{{CATALOG_JSON}}': json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'),
    }
    out = tpl
    out = re.sub(r'\{\{¥(\d+)\}\}', lambda m: money(int(m.group(1))), out)
    out = re.sub(r'\[\[(.*?)\|\|(.*?)\]\]', lambda m: T(m.group(1), m.group(2)), out, flags=re.S)
    for k, val in rep.items(): out = out.replace(k, val)
    left = re.findall(r'\{\{[^}]+\}\}|\[\[|\]\]', out); assert not left, left[:5]
    os.makedirs(os.path.join(OUT, 'fonts'), exist_ok=True)
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(out)
    for f in ('shop.css', 'shop.js', 'sky.js'): shutil.copy(os.path.join(HERE, f), os.path.join(OUT, f))
    for f in os.listdir(os.path.join(HERE, 'fonts')):
        if f.endswith('.woff2'): shutil.copy(os.path.join(HERE, 'fonts', f), os.path.join(OUT, 'fonts', f))
    # every Chinese character in a display role must be in the subset font
    cp = os.path.join(HERE, 'fonts', 'noto-serif-sc-600.chars.txt')
    have = set(open(cp, encoding='utf-8').read()) if os.path.exists(cp) else set()
    need = {ch for ch in out + js if '⺀' <= ch <= '鿿' or '＀' <= ch <= '￯' or ch in '“”‘’、。，：；！？《》·—…'}
    miss = ''.join(sorted(need - have))
    print(f'shop: {len(ITEMS)} pieces, {len(GIFTS)} gift boxes, {len(out) // 1024} KB html, v{v}')
    if miss: print(f'  note: {len(miss)} Chinese characters are not in the display font yet (run make_fonts.py): {miss[:60]}')
    return out

if __name__ == '__main__':
    build()
