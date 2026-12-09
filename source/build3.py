import json, html, re
M = json.load(open('model3.json', encoding='utf-8'))
FX = M['fx']
E = lambda s: html.escape(str(s), quote=True)

def yuan(v): return f"¥{v:,.0f}"
def usd(v): return f"${v/FX:,.0f}"
def usd2(v):
    x = v / FX; return f"${x:,.2f}" if abs(x) < 100 else f"${x:,.0f}"
def yu(v):
    return f"¥{v:,.0f}" if abs(v - round(v)) < 0.005 else f"¥{v:,.2f}"
def yd(v, dec=False):  # stacked ¥ / $
    return f"{yu(v) if dec else yuan(v)}<span class=us>{usd2(v) if dec else usd(v)}</span>"
def yi(v): return f"{yuan(v)} <span class=usi>({usd(v)})</span>"

import sup_rank, money_v4, start_now
P = M['products']; S = M['sum']; SS = M['sumstar']; sc = M['sc']

# ------------------------------------------------------------------ product tables
def ptable(coll):
    rows = []
    for p in [x for x in P if x['coll'] == coll]:
        per = ' / 100 g' if p['unit'] == '100 g' else (' / ' + p['unit'] if p['unit'] in ('box', 'set') else '')
        star = '<span class=star title="Recommended for one kiosk">★</span> ' if (coll in ('xmas', 'cny') and p['star']) else ''
        fl = ' <span class=fl>filing</span>' if p['filing'] else ''
        mcls = 'mg' if p['margin'] >= 70 else 'mg lo'
        q = f"{p['q']*100/1000:,.0f} kg" if p['unit'] == '100 g' else f"{p['q']:,}"
        rows.append(f"""<tr><td class=pn>{star}<b>{E(p['en'])}</b> <span class=cn2>{E(p['cn'])}</span>{fl}<div class=dsg>{E(p['note'])}</div></td>
<td class=mk>{E(p['make'])}<div class=dsg>{E(p['maker'])}</div></td>
<td class=n>{yd(p['fac'], True)}<span class=per>{per}</span></td>
<td class=n>{yd(p['landed'], True)}</td>
<td class=n><b>{yd(p['retail'], True)}</b></td>
<td class=n><b class=pf>{yd(p['profit'], True)}</b><span class="{mcls}"><i style="width:{p['margin']:.0f}%"></i></span><span class=mp>{p['margin']:.0f}%</span></td>
<td class=n><span class=moq>{E(p['moq'])}</span><b>{q}</b></td>
<td class=n>{yd(p['ocost'])}<span class=arrow>sells for</span>{yd(p['rval'])}</td></tr>""")
    return '\n'.join(rows)

IMG = {'Lulu Fawn':'lulu','Hotpot':'hotpot','Mushroom Heads':'mushroom','Pinecone Bubble':'pinecone','Forest Cake':'forestcake','Mahjong Soap Tiles':'mahjong',
 'Moss-Stone':'mossstone','Forest Swirl':'swirlball','Matcha':'matcha','Acorn':'acorn','Watermelon':'watermelon','Swirl Stick':'swirlstick',
 'Christmas Friends':'friends','Gingerbread':'gingerbread','Christmas Tree':'tree','Gift Box':'giftbox','Winter Forest Snow':'snowglobe','Hot Cocoa':'cocoa',
 'Snowflake':'snowflake','Christmas Wreath':'wreath','Santa':'santa','Aroma Candle':'candle','Winter Pinecone':'xpinecone','Snowy Cabin':'cabin',
 'Christmas Ornament':'ornament','Christmas Stocking':'stocking','Lion Dance':'lion','Fortune God':'fortune','Gold Ingot':'ingot','Mandarin':'mandarin',
 'Lucky Pouch':'pouch','Koi':'koi','Peony':'peony','Lantern':'lantern','Year of the Monkey':'rabbit','Lucky Lulu':'lulu','Plum Blossom':'plum',
 'Prosperity Cake':'cake','Chinese Landscape':'landscape','Longevity Peach':'peach','Mahjong Soap Set':'cmahjong',
 'Body Scrub':'scrub','Body Lotion':'lotion','Hand Cream':'handcream','Loofah':'loofah','Beech':'brush','Silk Scrub':'mitt','Lulu Bath Puff':'puff',
 'Oak Soap Dish':'soapdish','Sisal':'sisal','Lulu Blind':'blindbox','Peace Apple':'peaceapple'}
BADGE = {'Year of the Monkey':'Picture shows the old rabbit: redesign as a monkey','Lucky Lulu':'Lulu in red & gold, same mold','Christmas Friends':'Reindeer uses your Lulu mold'}
PH = {'forest':'#2f5a2e','addon':'#5b7a3c','xmas':'#8a1f1f','cny':'#a5161a'}
def img_for(en):
    for k,v in IMG.items():
        if en.startswith(k): return v
    return None
def badge_for(en):
    for k,v in BADGE.items():
        if en.startswith(k): return v
    return ''

def pimg(p, coll):
    f = img_for(p['en']); bd = badge_for(p['en'])
    star = '<span class=pstar title="Recommended for one kiosk">★ one-kiosk pick</span>' if (coll in ('xmas','cny') and p['star']) else ''
    bdg = f'<span class=pbadge>{E(bd)}</span>' if bd else ''
    if f:
        return f'<div class=pimg><img src="img/p/{f}.jpg" alt="{E(p["en"])}" loading="lazy">{star}{bdg}</div>'
    return f'<div class="pimg ph" style="background:{PH[coll]}"><span class=cnb>{E(p["cn"])}</span><small>{"Your addition — no picture yet" if coll=="xmas" else "Stock item"}</small>{star}{bdg}</div>'

UNITW = {'pc': ('piece', 'pcs'), 'box': ('box', 'boxes'), 'set': ('set', 'sets'), '100 g': ('100 g', '')}

def tiles(cost, retail, profit, margin, per):
    """Three per-piece tiles: cost -> sells for -> profit."""
    return (f'<div class=pp><span class=pph>Per {per}</span>'
            f'<div class=px>'
            f'<div class=pxc><span>Your cost</span><b>{yu(cost)}</b><i>{usd2(cost)}</i></div>'
            f'<div class=pxs><span>Sell price</span><b>{yu(retail)}</b><i>{usd2(retail)}</i></div>'
            f'<div class=pxp><span>Profit</span><b>{yu(profit)}</b><i>{usd2(profit)}</i></div>'
            f'</div></div>')

def mrow(margin):
    lo = '' if margin >= 70 else ' lo'
    return f'<div class=mrow><div class="mbar{lo}"><i style="width:{margin:.0f}%"></i></div><b>{margin:.0f}% margin, after VAT</b></div>'

def pcards(coll):
    out = []
    for p in [x for x in P if x['coll'] == coll]:
        one, many = UNITW[p['unit']]
        fl = ' <span class=fl>filing</span>' if p['filing'] else ''
        extra = p['landed'] - p['fac']
        if p['unit'] == '100 g':
            qty = f"{p['q']*100/1000:,.0f} kg"
        else:
            qty = f"{p['q']:,} {many}"
        out.append(f"""<article class=pc2>{pimg(p, coll)}<div class=pbody>
<h4>{E(p['en'])}{fl}<span class=cn2>{E(p['cn'])}</span></h4>
<p class=pdesc>{E(p['note'])}</p>
<p class=pmk><b>{E(p['make'])}</b> · {E(p['maker'])}</p>
{tiles(p['landed'], p['retail'], p['profit'], p['margin'], one)}
<p class=pxb><span class=pu>Per {one}: </span>Factory <b>{yu(p['fac'])}</b> + {yu(round(extra, 2))} delivery, packing, mold &amp; filing</p>
{mrow(p['margin'])}
<div class=ox><div class=oxh><span>First order</span><b>{qty}</b><small>(MOQ {E(p['moq'])})</small></div>
<div class=oxg>
 <div><span>Pay factory</span><b>{yuan(p['ocost'])}</b><i>{usd(p['ocost'])}</i></div>
 <div><span>Sells for</span><b>{yuan(p['rval'])}</b><i>{usd(p['rval'])}</i></div>
 <div class=pf><span>Profit</span><b>{yuan(p['fprofit'])}</b><i>{usd(p['fprofit'])}</i></div>
</div></div>
</div></article>""")
    return '<div class=pgrid2>' + '\n'.join(out) + '</div>'

def gift_cards():
    out = []
    for gi, g in enumerate(M['gifts'], 1):
        out.append(f"""<article class=pc2><div class=pimg><img src="img/p/gift{gi}.jpg" alt="{E(g['en'])}: the packed gift box" loading="lazy"></div><div class=pbody>
<h4>{E(g['en'])}<span class=cn2>{E(g['cn'])}</span></h4><p class=pdesc>{E(g['note'])}</p>
{tiles(g['landed'], g['retail'], g['profit'], g['margin'], 'box')}
<p class=pxb>Packed in the kiosk from your own stock, plus the box</p>
{mrow(g['margin'])}
</div></article>""")
    return '<div class=pgrid2>' + '\n'.join(out) + '</div>'

def csum(s, label='', extra=''):
    return (f'<div class=csum><div><span>Products</span><b>{s["n"]}</b></div>'
            f'<div><span>First order costs</span><b>{yi(s["cost"])}</b></div>'
            f'<div><span>It sells for</span><b>{yi(s["rval"])}</b></div>'
            f'<div><span>Gross profit if it all sells</span><b class=pf>{yi(s["profit"])}</b></div>'
            f'<div><span>One-time molds & filing</span><b>{yi(s["upfront"])}</b></div>{extra}</div>')

def gifts():
    r = ''
    for g in M['gifts']:
        r += (f"<tr><td class=pn><b>{E(g['en'])}</b> <span class=cn2>{E(g['cn'])}</span><div class=dsg>{E(g['note'])}</div></td>"
              f"<td class=n>{yd(g['landed'], True)}</td><td class=n><b>{yd(g['retail'], True)}</b></td>"
              f"<td class=n><b class=pf>{yd(g['profit'], True)}</b><span class=mp>{g['margin']:.0f}%</span></td></tr>")
    return r

# ------------------------------------------------------------------ suppliers
SUP = [
 # group, cn, en, city, verdict, proof, moq, contacts, web, send
 ("bomb", "惠州博美化妆品 · 广东普莱薇生物科技集团", "Boymay / Poleview Group", "Huizhou, Guangdong", "yes",
  "Builds custom 3D molds from your design files or sketches (animals, seasonal figures, logos). Subsidiary of Poleview Group, established 1995.",
  "1,000 sets per colour/style · 25–30 days; about 40 days with new molds", "+86 135 3167 6639 (phone & WhatsApp) · +86 158 1987 2310 · Minajiang@boymay.net · sales01@boymay.net",
  "wholesalebathbomb.com · poleviewgroup.com", "Lulu, Mushroom Heads, Christmas Friends, Santa, Lion Dance, Lantern, Lucky Lulu"),
 ("bomb", "Bubble Bliss（漳州）", "Bubble Bliss", "Jiaomei Town, Zhangzhou, Fujian", "yes",
  "Mold team makes fully custom shapes, including your own characters. First sample from a new mold in about a week. ISO 22716/GMPC, BSCI, SMETA.",
  "1,000 units per design", "info@bubblebliss-biotech.com · 4F, Bldg 2, No. 11 Jinhu Rd", "bubblebliss-biotech.com",
  "Pinecone bubble bars; second quote on Lulu, Hotpot and Lion Dance"),
 ("bomb", "恩平市安益日化 (Onix)", "Onix Bodycare", "Enping, Jiangmen, Guangdong", "yes",
  "Sells shaped bath bombs on 1688 (seal ¥2.85 and shark ¥3.00 at MOQ 200, castle ¥2.48) and an apple-shaped soap at ¥4.50. Names Walmart and Target as customers; GMPC, ISO 22716.",
  "Stock shapes from 200; custom trial runs from 3,000", "133 1670 8777 · +86 750 777 9966 · +86 750 778 5688 · office@onix.com.cn",
  "onix.com.cn", "Hotpot Fizz, Forest Swirl, Ornaments, Peace Apple, Gold Ingot, Plum Blossom, Peach"),
 ("bomb", "江西 Iris Chemical", "Jiangxi Iris Chemical", "Anyi County, Nanchang, Jiangxi", "yes",
  "Dessert-style bath bombs (soda cup with swirly straw) and lifelike sculpted soap (291 g starfish). 100,000 m² site. Accepts orders under US$5,000.",
  "Small orders accepted", "Ms. Freya via Made-in-China shop “iris0791” · No. 55 Qianjin East Rd, Industry Park", "made-in-china.com (iris0791)",
  "Hot Cocoa Fizz, Matcha Bowl Soap, Longevity Peach"),
 ("bomb", "惠州市雅嘉丽实业 (Cherry Industrial)", "Huizhou Yajiali", "Xiajiao, Huizhou, Guangdong", "part",
  "Christmas bath-bomb gift sets, unicorn-shaped bombs at ¥1.70 (MOQ 500). Good for seasonal sets, less for detailed figures.",
  "500–1,000 on many items", "Via Global Sources or Made-in-China profile", "globalsources.com (yajiali-industrial)", "Backup quote for Christmas sets and Santa"),
 ("soap", "广州思芮琦化妆品", "Guangzhou Siruiqi", "Taihe Town, Baiyun, Guangzhou", "yes",
  "The Lush-style soap counter maker: 1 kg loaves, rainbow swirl soaps, jelly soaps. 5,000 m² workshop, about 50,000 bars a day.",
  "Loaves sold by the kilo; ask per design", "185 0201 8785 (Mr. Li) · 139 4008 9195 (Mr. Zhou)", "srqsoap.com",
  "Forest Cake, Watermelon, Swirl Sticks, Mahjong, Acorn, Christmas stock-shape soaps"),
 ("soap", "Poleview 手工皂 (Poleview Biotechnology)", "Poleview handmade soap", "Huizhou, Guangdong", "yes",
  "30,000 m², 100,000 bars a day. Makes “scenic soap bars”, custom molds and seasonal shapes.",
  "From about 500", "Same group as Boymay (contacts above)", "poleviewgroup.com/handmade-soap",
  "Snowy Cabin and Chinese Landscape scenic soaps, Moss-Stone"),
 ("soap", "广东尼萨博尼克斯日化 (Saponix)", "Saponix Soap", "Shijiao Town, Qingyuan, Guangdong", "yes",
  "Custom soap shapes and mold development: sculpted surfaces, flower petals, rose heart, cherry blossom, embossed logos.",
  "Reference 200 units; custom molds quoted", "WhatsApp +86 157 6666 9666 · inquiry@saponixsoap.com", "saponixsoap.com",
  "Fortune God, Year of the Monkey, Lucky Pouch, second quote on Peony and Moss-Stone"),
 ("soap", "广州希然化妆品 (Xiran)", "Xiran Cosmetics", "No. 77-1 Fengxiang Middle Rd, Jianggao, Baiyun, Guangzhou", "yes",
  "Clear soap bars with a toy inside (your snow globe idea), plus scrubs, lotions and creams. OEM in 25–30 working days.",
  "1,000 on body care", "WhatsApp +86 181 2675 0810 (the site also shows 181 2765 0810) · +86 20 3667 0782", "xiranskincare.com",
  "Snow Globe Soap, body scrubs, lotions, hand creams"),
 ("soap", "宜兴 Allwin Products", "Yixing Allwin", "Yixing, Wuxi, Jiangsu", "yes",
  "Own soap, soap-flower and bath-bomb mills since 2005; fruit-shaped and glycerin soaps.",
  "Ask", "+86 510 8701 2859 · +86 510 8722 3167 · double@allwinpro.com", "allwinpro.com",
  "Mandarin, Peach, Plum Blossom, Peony"),
 ("other", "德蒙玩具 (Demeng Toys)", "Demeng Toys", "Longgang, Shenzhen", "yes",
  "Designer-toy factory: 3D modelling, molds, vinyl and PVC figures, blind boxes.", "Ask", "Contact form on website", "demengtoy.cn", "Lulu blind-box figures"),
 ("other", "东莞市海合电子科技 (Haihe)", "Haihe Toys", "Humen, Dongguan", "yes",
  "Says it supplies Bandai; 3D modelling, molds, injection and paint shops.", "Ask", "Via website", "haihedg.cn", "Second quote on blind boxes"),
 ("other", "江门市丰润日用制品", "Jiangmen Fengrun", "Pengjiang, Jiangmen", "yes",
  "Loofah, back straps, bath brushes, puffs. 21 puff extruders, 6 million+ puffs a month.", "Ask",
  "Li Yiyang · 138 5797 2098 (WeChat) · yuanqiang@yuan-qiang.com", "yuan-qiang.com", "All forest tools, Lulu bath puff"),
 ("other", "丹东老唐纺织厂", "Dandong Laotang", "Yuanbao, Dandong", "yes",
  "搓澡巾 specialist: silk exfoliating gloves, back scrubbers. BSCI, CE, REACH.", "Ask",
  "+86 180 0405 1015 · WhatsApp +86 132 8415 0810 · lao-tang@aliyun.com", "lao-tang.com", "Silk scrub mitts"),
 ("other", "广州必福包装 (Be Focus)", "Be Focus Packaging", "Tangxia, Dongguan", "yes",
  "Gift boxes, rigid boxes, paper bags.", "1,000–1,999 boxes", "+86 189 2886 5666 · samwongbefocus@outlook.com", "Global Sources profile", "Gift boxes, carrier bags"),
 ("kiosk", "Guangzhou DG Display (DG Furniture)", "DG Display", "Taiping, Conghua, Guangzhou", "yes",
  "Mall cosmetic kiosks and showcases, 18,000 m² workshop.", "1 set · 15–25 working days",
  "+86 136 1007 9233 · +86 138 2214 0043 · sales@degreefurniture.com", "degreefurniture.com", "Kiosk build quote from your renders"),
 ("kiosk", "成都盛世文博展览展示", "Chengdu Shengshi Wenbo", "Jinniu, Chengdu", "yes",
  "Local display fabrication and installation since 2010; on-site installs, approvals, repairs.", "Project quote", "133 8818 9079", "cdwbzs.com",
  "Second kiosk quote, local install & repairs"),
 ("kiosk", "Beijing Quanxin Ultrasonic", "Quanxin", "Beijing", "yes",
  "Industrial ultrasonic atomisers for cold mist without smoke.", "1 pc", "Via Alibaba store", "qxultrasonic.en.alibaba.com", "2 cold-mist units"),
]
VERD = {"yes": ("✓ Can make your designs", "vy"), "part": ("~ Seasonal sets, simple shapes", "vp")}
GROUPS = [("bomb", "Figurine & shaped bath bombs"), ("soap", "Sculpted, festival & layered soaps · body care"),
          ("other", "Collectibles, shower tools & packaging"), ("kiosk", "Kiosk build & mist")]

def sup_cards():
    out = []
    for g, title in GROUPS:
        out.append(f'<h3 class=sgh>{E(title)}</h3><div class=sgrid>')
        for s in SUP:
            if s[0] != g: continue
            _, cn, en, city, v, proof, moq, ct, web, send = s
            vt, vc = VERD[v]
            out.append(f'''<article class=sc><div class=sct><h4>{E(en)}</h4><span class="vb {vc}">{vt}</span></div><p class=cnn>{E(cn)} · {E(city)}</p>
<p>{E(proof)}</p><dl><dt>MOQ</dt><dd>{E(moq)}</dd><dt>Contact</dt><dd class=ct>{E(ct)}</dd><dt>Website</dt><dd>{E(web)}</dd><dt>Send them</dt><dd><b>{E(send)}</b></dd></dl></article>''')
        out.append('</div>')
    return '\n'.join(out)

SPEC = [
 ("济南市长清区鸥思家居用品厂", "Jinan", "Snow-globe soap ¥9.90; mushroom cold-process soap ¥12.50", "Snow Globe Soap, Acorn and mushroom soaps"),
 ("广州优然美化妆品有限公司", "Guangzhou · 9 years on 1688", "Christmas-tree soap ¥1.75; mooncake-style soap ¥13.90 with 17,000+ sold", "Christmas Tree, Prosperity Cake, Snowflake"),
 ("中山市都谷生物科技有限公司", "Zhongshan", "Chinese-style koi soaps ¥19.25; cake-shaped bath balls ¥3.20 (MOQ 500)", "Koi Fish Soap"),
 ("惠州市鑫呈生物科技发展有限公司", "Huizhou", "Peony-shaped soap ¥3.30 (MOQ 1,000); Christmas essential-oil soap ¥17.80 (MOQ 1,000)", "Peony Bloom, Christmas soaps"),
 ("浦江县水晶仙子日化制品厂", "Pujiang, Zhejiang", "Peony-shaped soap ¥4; Pujiang is also where many koi and flower silicone molds are made", "Peony, Koi"),
 ("今皂方(杭州)生物科技股份有限公司", "Hangzhou", "Mini Christmas soap gift box with gingerbread man and snowflakes", "Gingerbread Set"),
 ("金华市凯瑞工艺品有限公司", "Jinhua", "Craft soaps: avocado ¥10, duck kids' soap ¥10 (MOQ 100)", "Small trial runs"),
]
def spec_rows():
    return ''.join(f"<tr><td><b>{E(a)}</b><div class=dsg>{E(b)}</div></td><td>{E(c)}</td><td>{E(d)}</td></tr>" for a, b, c, d in SPEC)

WHO = [
 ("Figurine bath bombs (Lulu, Lion Dance, Santa, Lantern)", "Boymay / Poleview", "Bubble Bliss", "Custom 3D molds from your files; MOQ 1,000 per design"),
 ("Simple-shape bath bombs (swirl balls, ornaments, apple, ingot, peach)", "Onix", "Boymay", "Stock shapes listed from MOQ 200"),
 ("Dessert-look products (Hot Cocoa, Matcha Bowl)", "Jiangxi Iris", "Siruiqi", "Soda-cup dessert bath bomb already made"),
 ("Sculpted figure soaps (Fortune God, Monkey, Lucky Pouch)", "Saponix", "Siruiqi", "Custom soap molds; no factory sells these ready-made"),
 ("Festival shapes (tree, snowflake, koi, peony, mooncake)", "Siruiqi", "1688 specialists below", "Ready-made molds exist; listed from ¥1.75 to ¥19"),
 ("Loaf, layered & scenic soaps (Forest Cake, Watermelon, Cabin, Landscape)", "Siruiqi", "Poleview soap", "1 kg loaves; “scenic soap bars”"),
 ("Clear soap with a figure inside (Snow Globe)", "Xiran", "Jinan Ousi (1688)", "Toy-inside clear soap; snow-globe soap ¥9.90"),
 ("Fruit & flower soaps (Mandarin, Peony, Plum)", "Yixing Allwin", "Huizhou Xincheng", "Soap and soap-flower mills"),
 ("Body care (scrubs, lotions, hand creams)", "Xiran", "—", "Same scents as the soaps"),
]
def who_rows(): return ''.join(f"<tr><td><b>{E(a)}</b></td><td>{E(b)}</td><td>{E(c)}</td><td class=dsg2>{E(d)}</td></tr>" for a, b, c, d in WHO)

# ------------------------------------------------------------------ money
def cap_table():
    r = []
    for g, items in M['cap']:
        gt = sum(v for _, v in items)
        r.append(f"<tr class=grp><td>{E(g)}</td><td class=n>{yuan(gt)}</td><td class=n>{usd(gt)}</td></tr>")
        for name, v in items:
            r.append(f"<tr><td>{E(name)}</td><td class=n>{yuan(v)}</td><td class=n>{usd(v)}</td></tr>")
    r.append(f"<tr class=grp><td>Contingency (10% of money spent)</td><td class=n>{yuan(M['cont'])}</td><td class=n>{usd(M['cont'])}</td></tr>")
    r.append(f"<tr class=grp><td>Cost buffer: 2 months of fixed costs, kept in the bank</td><td class=n>{yuan(M['wc'])}</td><td class=n>{usd(M['wc'])}</td></tr>")
    r.append(f"<tr class=tot><td>Total cash to have ready</td><td class=n>{yuan(M['total'])}</td><td class=n>{usd(M['total'])}</td></tr>")
    return '\n'.join(r)

def pl_table():
    ks = list(sc)
    rows = [("Sales incl. VAT", "gross"), ("Net sales (after 13% VAT)", "net"), ("Product cost (24%)", "cogs"), ("Gross profit", "gp"),
            ("Commission, testers, card fees (5.6%)", "var"), ("Fixed costs", "fixed"), ("Profit before tax (EBITDA)", "ebitda")]
    h = '<tr><th></th>' + ''.join(f'<th class=n>{E(k)}</th>' for k in ks) + '</tr>'
    b = ''
    for lab, key in rows:
        cls = ' class=tot' if key in ('ebitda', 'gp') else ''
        neg = key in ('cogs', 'var', 'fixed'); m = '−' if neg else ''
        b += f'<tr{cls}><td>{E(lab)}</td>' + ''.join(f'<td class=n>{m}{yuan(sc[k][key])}<span class=us>{m}{usd(sc[k][key])}</span></td>' for k in ks) + '</tr>'
    return h + b

def fixed_rows():
    return ''.join(f'<tr><td>{E(k)}</td><td class=n>{yuan(v)}</td><td class=n>{usd(v)}</td></tr>' for k, v in M['fixed']) + \
        f'<tr class=tot><td>Total per month</td><td class=n>{yuan(M["fixedtot"])}</td><td class=n>{usd(M["fixedtot"])}</td></tr>'

def season_rows():
    out = ''
    for key, name, when in [("forest", "Forest collection (launch)", "Order Mar–Apr 2027"), ("addon", "Everyday add-ons (launch)", "Order Mar–Apr 2027"),
                            ("xmas", "Christmas 2027 — all 15", "Order by Sep 2027"), ("xmas*", "Christmas 2027 — 8 starred", "Order by Sep 2027"),
                            ("cny", "New Year 2028 — all 15", "Order by Oct 2027"), ("cny*", "New Year 2028 — 10 starred", "Order by Oct 2027")]:
        s = SS[key[:-1]] if key.endswith('*') else S[key]
        cls = ' class=sub' if key.endswith('*') else ''
        out += (f"<tr{cls}><td><b>{E(name)}</b><div class=dsg>{E(when)}</div></td><td class=n>{yd(s['upfront'])}</td><td class=n>{yd(s['cost'])}</td>"
                f"<td class=n><b>{yd(s['rval'])}</b></td><td class=n><b class=pf>{yd(s['profit'])}</b></td><td class=n>{s['rval']/s['cost']:.1f}×</td></tr>")
    return out

def stage2():
    r = ''.join(f'<tr><td>{E(k)}{" <span class=fl>comes back</span>" if ref else ""}</td><td class=n>{yuan(v)}</td><td class=n>{usd(v)}</td></tr>' for k, v, ref in M['stage2'])
    return r + f'<tr class=tot><td>Stage 2 total (actually spent {yuan(M["s2spend"])})</td><td class=n>{yuan(M["s2tot"])}</td><td class=n>{usd(M["s2tot"])}</td></tr>'

# ------------------------------------------------------------------ timeline (months from Jan 2027)
G = [("Company, trademarks, brand files", 0, 1.2, "a"), ("Samples & Guangdong factory trip", 0.2, 1.6, "b"),
     ("Chinese New Year 2027 — factories closed", 1.0, 1.7, "x"), ("Forest molds & formulas locked", 1.7, 2.6, "b"),
     ("Cosmetic filing, 20 launch SKUs", 2.4, 3.8, "c"), ("Mall deal, height limit, drawings", 1.2, 3.6, "d"),
     ("Kiosk fabrication", 3.4, 4.5, "d"), ("Launch production", 3.4, 4.5, "b"), ("Hire & train", 4.0, 4.6, "a"),
     ("Chongqing opens 20 May (520)", 4.62, 4.72, "o"), ("Christmas: samples → filing → production", 5.3, 9.8, "s"),
     ("Chengdu go / no-go, then build", 6.0, 8.8, "d"), ("Chengdu opens before National Day", 8.85, 8.95, "o"),
     ("New Year 2028: samples → filing → production", 7.0, 11.4, "s"), ("Christmas on shelf", 10.3, 12.0, "o2"),
     ("New Year 2028 on shelf (CNY 26 Jan)", 11.8, 13.4, "o2")]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb"]
def gantt():
    W = 14
    head = '<div class="gr gh"><span class=gl></span><span class=gt>' + ''.join(f'<b style="left:{i/W*100:.2f}%">{m}{" ’28" if i==12 else ""}</b>' for i, m in enumerate(MONTHS)) + '</span></div>'
    rows = [f'<div class=gr><span class=gl>{E(l)}</span><span class=gt><i class=g{c} style="left:{a/W*100:.2f}%;width:{max(b-a,0.12)/W*100:.2f}%"></i></span></div>' for l, a, b, c in G]
    return head + '\n'.join(rows)

PINS = [(1, 21, 45, "Fallen-log soap counter: loaves cut to weight, SENORA sign on the log end"), (2, 25, 24, "Moss-arch shelving: lotions, scrubs, gift boxes"),
        (3, 52, 43, "Stone bubble pond with waterfall: live fizz demos"), (4, 9, 30, "Glowing mushroom lamps (7 in total)"),
        (5, 66, 60, "Stone pedestals: hero soaps and Christmas/New Year drops"), (6, 87, 46, "Twig fence: loofahs, back brushes, puffs"),
        (7, 53, 73, "Lulu the fawn on a moss mound: photo spot"), (8, 72, 31, "Stump cashier with POS and gift wrap"),
        (9, 36, 79, "Stepping-stone entrance through the moss"), (10, 22, 82, "Warm LED rim around the platform"), (11, 90, 22, "Gift tower shelf")]
def pins(): return ''.join(f'<span class=pin style="left:{x}%;top:{y}%">{n}</span>' for n, x, y, _ in PINS)
def pinlist(): return ''.join(f'<li><b>{n}</b>{E(t)}</li>' for n, _, _, t in PINS)

SOURCES = [
 ("Boymay / Poleview: custom 3D bath-bomb molds, MOQ, lead time, contacts", "https://www.wholesalebathbomb.com/special-bath-bomb.html"),
 ("Poleview handmade soap factory (30,000 m², 100,000 bars a day)", "https://www.poleviewgroup.com/handmade-soap/"),
 ("Poleview scenic soap bars", "https://www.poleviewgroup.com/handmade-soap/natural-soap-manufacturer/private-label-handmade-scenic-soap-bar.html"),
 ("Poleview bath bombs: Boymay contact email", "https://www.poleviewgroup.com/bath-suppliers/bath-bomb/"),
 ("Bubble Bliss: custom character molds, MOQ 1,000, sample in about a week", "https://bubblebliss-biotech.com/"),
 ("Onix (安益日化) website and contacts", "https://www.onix.com.cn"),
 ("1688 listing: shaped bath bombs incl. Onix, Boymay, Yajiali prices and MOQs", "https://tw.1688.com/item/-D4ECD0CDC5DDD4E8C7F2.html"),
 ("1688 listing: shaped soaps (Onix apple soap, Jinan mushroom soap, Huizhou Christmas soap)", "https://tw.1688.com/item/-D4ECD0CDB7CAD4ED.html"),
 ("1688 listing: Christmas soaps (snow globe, tree, gingerbread)", "https://tw.1688.com/item/-CAA5B5AECFE3D4ED.html"),
 ("1688 listing: koi soaps (Zhongshan Dugu)", "https://tw.1688.com/item/-BDF5C0F0CFE3D4ED.html"),
 ("1688 listing: peony soaps (Huizhou Xincheng, Pujiang)", "https://tw.1688.com/item/-C4B5B5A4CFE3D4ED.html"),
 ("1688 listing incl. Guangzhou Youranmei mooncake soap", "https://tw.1688.com/item/-D4ECD0CDB7CAD4ED.html"),
 ("Saponix custom soap shapes & molds", "https://saponixsoap.com/custom-soap-shapes-molds/"),
 ("Xiran clear soap with toy inside; contacts", "https://xiranskincare.com/product/private-label-amino-acid-bath-soap/"),
 ("Jiangxi Iris soda-cup dessert bath bomb", "https://www.globalsources.com/knowledge/novelty-bath-bomb-set-in-a-soda-cup/"),
 ("Jiangxi Iris lifelike starfish soap", "https://www.globalsources.com/knowledge/starfish-premium-bath-soap-is-lifelike/"),
 ("Jiangxi Iris Made-in-China profile (Ms. Freya, address)", "https://fr.made-in-china.com/co_iris0791/"),
 ("Yixing Allwin: soap, soap-flower and bath-bomb mills", "https://www.made-in-china.com/factory/bath-gift-set.html"),
 ("Huizhou Yajiali: Christmas bath-bomb gift sets", "https://www.made-in-china.com/factory/christmas-gift-set.html"),
 ("Guangzhou Siruiqi soap factory", "http://www.srqsoap.com/"),
 ("Kids' cosmetics rules: must not look like food; no “food grade/edible” on labels", "https://www.beijing.gov.cn/zhengce/zhengcefagui/qtwj/202204/W020220412571694289391.docx"),
 ("NMPA on “food-grade” cosmetics being misleading", "https://www.cn-healthcare.com/articlewm/20211023/content-1276789.html"),
 ("Guangzhou regulator FAQ: soap vs cosmetics filing (via CIRS)", "https://www.cirs-group.com/cn/cosmetics/guang-zhou-shi-shi-chang-jian-du-guan-li-ju-guan-yu-pu-tong-hua-zhuang-pin-bei-an-wen-da-45"),
 ("NMPA 2026 No. 70: shared safety data for similar formulas (Xinhua)", "https://www.news.cn/health/20260729/a533bbbe720b4a219c52ccea2d1258a1/c.html"),
 ("Lunar calendar: 2028 New Year on 26 Jan, Year of the Monkey", "https://wannianli.tianqi.com/laohuangli/202802zuozao.html"),
 ("“SENORA PERFUMED FLUID” registered in class 3 (India)", "https://www.registerkaro.in/trademark-search/senora-perfumed-fluid-5156229"),
 ("Lush US: shaped bath bomb at $9.50", "https://www.lush.com/us/en_us/p/narcissus-bath-bomb"),
 ("Mall kiosk rents ¥28k–60k a month (Jiemian / CBNData)", "https://www.jiemian.com/article/7745081.html"),
 ("Lease sample: performance deposit = 3 months' rent", "https://lawinsider.com/zh/contracts/kuM9RZg2ABx"),
 ("Blind-box mold cost ≈ ¥4,000 per figure", "http://finance.sina.com.cn/tech/2021-03-16/doc-ikkntiam3017159.shtml"),
 ("USD/CNY ≈ 6.65 (Xe)", "https://www.xe.com/currencycharts/?from=USD&to=CNY"),
 ("Chongqing The Ring (光环购物公园): 7-floor, 42 m indoor forest garden", "https://www.ourchinastory.com/cn/9230"),
 ("Luxury brands in Chongqing malls: Paradise Walk, IFS, MixC (Jing Daily)", "https://jingdaily.com/chongqing-china-biggest-city-luxury-opportunity/"),
]

launch_rval = S['forest']['rval'] + S['addon']['rval']
launch_profit = S['forest']['profit'] + S['addon']['profit']
pb = M['spend'] / sc['Base case']['ebitda']
MV = money_v4.make(M, S, SS, yuan, usd)
S9 = start_now.make(M)
rep = {
 '{{KIOSKPINS}}': pins(), '{{PINLIST}}': pinlist(),
 '{{T_FOREST}}': pcards('forest'), '{{T_ADDON}}': pcards('addon'), '{{T_XMAS}}': pcards('xmas'), '{{T_CNY}}': pcards('cny'),
 '{{S_FOREST}}': csum(S['forest']), '{{S_ADDON}}': csum(S['addon']),
 '{{S_XMAS}}': csum(S['xmas'], extra=f'<div class=alt><span>Only the 8 ★ designs</span><b>{yi(SS["xmas"]["cost"])} → {yi(SS["xmas"]["rval"])}</b></div>'),
 '{{S_CNY}}': csum(S['cny'], extra=f'<div class=alt><span>Only the 10 ★ designs</span><b>{yi(SS["cny"]["cost"])} → {yi(SS["cny"]["rval"])}</b></div>'),
 '{{S9_WEEKS}}': S9['weeks'], '{{S9_RULES}}': S9['qrules'], '{{S9_ASKS}}': S9['asks'], '{{S9_TRIP}}': S9['trip'],
 '{{BEWALK}}': yuan(M['be_walk']), '{{BEWALKUSD}}': usd(M['be_walk']),
 '{{GIFTS}}': gift_cards(), '{{RANKED}}': sup_rank.ranked(), '{{SUPCARDS}}': sup_cards(), '{{SPEC}}': spec_rows(), '{{WHO}}': who_rows(),
 '{{M_WHERE}}': MV['where'], '{{M_FIXED}}': MV['fixed'], '{{M_SCEN}}': MV['scen'], '{{M_STOCK}}': MV['stock'], '{{M_STAGE2}}': MV['stage2'], '{{CAP}}': cap_table(), '{{PL}}': pl_table(), '{{FIXED}}': fixed_rows(), '{{SEASON}}': season_rows(), '{{STAGE2}}': stage2(), '{{GANTT}}': gantt(),
 '{{SOURCES}}': ''.join(f'<li><a href="{E(u)}">{E(t)}</a></li>' for t, u in SOURCES),
 '{{TOTAL}}': yuan(M['total']), '{{TOTALUSD}}': usd(M['total']), '{{SPEND}}': yuan(M['spend']), '{{SPENDUSD}}': usd(M['spend']),
 '{{REFUND}}': yi(M['refund']), '{{WC}}': yi(M['wc']), '{{BE}}': yuan(M['be']), '{{BEUSD}}': usd(M['be']), '{{BEDAY}}': yuan(M['be']/30),
 '{{BETIX}}': f"{M['be']/30/160:.0f}", '{{BASEEB}}': yi(sc['Base case']['ebitda']), '{{SLOWEB}}': yi(sc['Slow start']['ebitda']), '{{STRONGEB}}': yi(sc['Strong']['ebitda']),
 '{{PB}}': f"{pb:.0f}", '{{PBSLOW}}': f"{M['spend']/sc['Slow start']['ebitda']:.0f}", '{{PBSTRONG}}': f"{M['spend']/sc['Strong']['ebitda']:.0f}",
 '{{STOCK}}': yi(M['stock']), '{{STOCKY}}': yuan(M['stock']), '{{STOCKUSD}}': usd(M['stock']), '{{LRVAL}}': yi(launch_rval), '{{LRVALY}}': yuan(launch_rval), '{{LRVALUSD}}': usd(launch_rval),
 '{{LPROFIT}}': yi(launch_profit), '{{LMULT}}': f"{launch_rval/M['stock']:.1f}", '{{LMONTHS}}': f"{launch_rval/250000:.1f}",
 '{{FIXEDTOT}}': yi(M['fixedtot']), '{{BE45}}': yi(M['be45']), '{{LFILE}}': str(M['launch_filings']), '{{LANDPCT}}': f"{M['landed_pct']:.0f}",
 '{{PREV}}': yi(M['prev_total']), '{{OLD}}': yi(M['oldtotal']),
 '{{XCOST}}': yi(SS['xmas']['cost']), '{{XUP}}': yi(SS['xmas']['upfront']), '{{XRVAL}}': yi(SS['xmas']['rval']),
 '{{CCOST}}': yi(SS['cny']['cost']), '{{CUP}}': yi(SS['cny']['upfront']), '{{CRVAL}}': yi(SS['cny']['rval']),
 '{{NLAUNCH}}': str(S['forest']['n'] + S['addon']['n']), '{{S2TOT}}': yi(M['s2tot']), '{{S2SPEND}}': yi(M['s2spend']),
}
tpl = open('template3.html', encoding='utf-8').read()
out = tpl
for k, v in rep.items(): out = out.replace(k, v)
left = re.findall(r'\{\{[A-Z0-9_]+\}\}', out)
assert not left, left
open('site3/index.html', 'w', encoding='utf-8').write(out)
local = ('<link rel="stylesheet" href="../node_modules/@fontsource/fraunces/500.css"><link rel="stylesheet" href="../node_modules/@fontsource/fraunces/700.css">'
         '<link rel="stylesheet" href="../node_modules/@fontsource/inter/400.css"><link rel="stylesheet" href="../node_modules/@fontsource/inter/600.css">'
         '<link rel="stylesheet" href="../node_modules/@fontsource/inter/700.css"><link rel="stylesheet" href="../node_modules/@fontsource/zcool-kuaile/index.css">')
parts = out.split('<!--FONTS-->')
open('site3/print.html', 'w', encoding='utf-8').write((parts[0] + local + parts[2]).replace('<details>', '<details open>'))
print('ok', len(out), 'launch rval', launch_rval, 'profit', launch_profit, 'payback', round(pb, 1))
