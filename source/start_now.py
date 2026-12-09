# Chapter 9 "Start now": the first 8 weeks, quote rules, ready-to-send messages (Chinese + English)
# with a price to beat per product, and the Guangdong factory trip. Imported by build3.py.
from html import escape as E
import re
import sup_rank

FX = 6.65
def yuan(v): return f"¥{v:,.0f}"
def yu(v): return f"¥{v:,.0f}" if abs(v - round(v)) < 0.005 else f"¥{v:,.2f}"
def usd(v): return f"${v/FX:,.0f}"
def usd2(v):
    x = v / FX; return f"${x:,.2f}" if abs(x) < 100 else f"${x:,.0f}"
def yd(v, dec=False): return f"{yu(v) if dec else yuan(v)}<span class=us>{usd2(v) if dec else usd(v)}</span>"
def yi(v): return f"{yuan(v)} <span class=usi>({usd(v)})</span>"

# ------------------------------------------------------------------ launch products in Chinese / English, for the messages
# key = start of the English product name: (Chinese description, Chinese unit, English description)
TXT = {
 'Lulu Fawn': ('小鹿头造型，蘑菇鹿角，焦糖色和奶油色两款（定制模具）', '个', 'fawn head with mushroom antlers, caramel and cream (custom mold)'),
 'Hotpot': ('鸳鸯火锅造型，红白两色，泡开后“豆腐”小皂块浮上来（定制模具）', '个', 'red-and-white yuanyang hotpot bowl; a small soap “tofu” floats up (custom mold)'),
 'Mushroom Heads': ('蘑菇头，紫、粉、黄三色圆点菌盖，皂做的菌柄（定制模具）', '个', 'mushroom caps in lilac, pink and yellow with dots, soap stem (custom mold)'),
 'Pinecone Bubble': ('松果造型泡泡棒，紫、粉、奶白三色，每个可用2–3次（定制模具）', '个', 'pinecone bubble bar in purple, pink and cream, 2–3 baths each (custom mold)'),
 'Forest Cake': ('可可、苔绿、奶白分层长条皂，顶部放小松果，我们在店里按重量切', '公斤', 'layered loaf soap (cocoa, moss green, cream) with mini pinecones on top; we cut it by weight'),
 'Mahjong Soap Tiles': ('麻将牌造型皂（发、中、白、竹），4块一盒，牛皮纸抽屉盒（定制硅胶模）', '盒', 'mahjong tile soaps (发 中 白 竹), 4 in a kraft slide box (custom silicone mold)'),
 'Moss-Stone': ('灰色鹅卵石造型皂，顶部手工压苔藓和一个小蘑菇', '个', 'grey pebble soap with a hand-pressed moss top and a tiny mushroom'),
 'Forest Swirl': ('蓝、粉、紫渐变圆球泡澡球，顶部星星装饰（现有球模）', '个', 'blue, pink and lilac swirl spheres with star toppings (stock sphere mold)'),
 'Matcha': ('抹茶绿色皂，装在仿釉面小碗和碟子里，顶部一朵小花', '个', 'green soap set in a glazed-look bowl and saucer, flower on top'),
 'Acorn': ('橡果造型皂6个，棕色果帽，装在铺苔藓的木托盘里（定制硅胶模）', '盒', 'six acorn soaps with brown caps in a moss-lined wooden tray (custom silicone mold)'),
 'Watermelon': ('粉绿分层的圆形西瓜皂，装木盒，盒上印SENORA标志', '个', 'round pink-and-green watermelon soap in a wooden box with the SENORA logo'),
 'Swirl Stick': ('4色扭纹棒状皂，表面印叶子图案', '个', 'twisted soap sticks in 4 colours with a leaf print'),
 'Body Scrub': ('2款（砂糖、咖啡），白色罐配仿橡木盖，贴我们的标签', '罐', '2 kinds (sugar, coffee), white jar with oak-look lid, our label'),
 'Body Lotion': ('2种香味，按压瓶，苔绿色标签', '瓶', '2 scents, pump bottle, moss-green label'),
 'Hand Cream': ('4种香味，彩色软管，印我们的设计', '支', '4 scents, colour-coded printed tubes'),
 'Loofah': ('天然丝瓜络，棉绳，榉木手柄，加我们的吊牌', '条', 'natural loofah, cotton straps, beech handles, our tag'),
 'Beech': ('天然鬃毛，木柄上印小鹿标志', '把', 'natural bristles, fawn logo stamped on the handle'),
 'Silk Scrub': ('丝滑柔软，加我们的吊牌', '条', 'soft silk, with our tag'),
 'Lulu Bath Puff': ('焦糖色，加一对小鹿耳朵', '个', 'caramel, with a pair of fawn ears'),
 'Oak Soap Dish': ('条状沥水，让皂干得快', '个', 'slatted, so the soap dries'),
 'Sisal': ('用来装剩下的小皂块', '个', 'for leftover soap pieces'),
 'Lulu Blind': ('鹿鹿搪胶公仔，4款（春夏秋冬），盲盒包装', '个', 'Lulu vinyl figure, 4 designs (the four seasons), blind-box packing'),
}
def txt(p): return next(v for k, v in TXT.items() if p['en'].startswith(k))
EN_UNIT = {'pc': 'pcs', 'box': 'boxes', 'set': 'sets', '100 g': 'kg'}
def qty(p):  # (number, English unit)
    return (p['q'] / 10, 'kg') if p['unit'] == '100 g' else (p['q'], EN_UNIT[p['unit']])
def short(en): return re.sub(r'\s*\(.*?\)', '', en).replace(' 搓澡巾', '')

# ------------------------------------------------------------------ who to send what
# name used in the model's maker field -> card. One card per contact.
ASK = [
 dict(id='boymay', keys=['Boymay', 'Poleview soap'], sup='Boymay / Poleview Group', tag='Bath bombs · scenic soap', board='Forest board',
      lic=True, visit=True, note='Your main maker for the figure bath bombs. Also ask their soap side (same group) for the Forest Cake.'),
 dict(id='bubble', keys=['Bubble Bliss'], sup='Bubble Bliss', tag='Bath bombs', board='Forest board', lic=True, visit=False,
      note='In Fujian, not on the trip route: ask for a video call and samples by courier.'),
 dict(id='onix', keys=['Onix'], sup='Onix Bodycare', tag='Bath bombs', board='Forest board', lic=True, visit=True,
      note='Ready-made shapes from 200 pcs. Custom (Hotpot) runs start at 3,000, so ask for a trial price.'),
 dict(id='siruiqi', keys=['Siruiqi'], sup='Guangzhou Siruiqi', tag='Soap', board='Forest board', lic=False, visit=True,
      note='Your main soap maker. Plain soap needs no cosmetic filing, so no licence question.'),
 dict(id='saponix', keys=['Saponix'], sup='Saponix Soap', tag='Soap', board='Forest board', lic=False, visit=True,
      note='Sculpted soaps. Later they are also your maker for Fortune God and the Monkey soap.'),
 dict(id='iris', keys=['Jiangxi Iris'], sup='Jiangxi Iris Chemical', tag='Soap', board='Forest board', lic=False, visit=False,
      note='In Jiangxi, not on the trip route. Message the Made-in-China shop and ask for Ms. Freya.'),
 dict(id='xiran', keys=['Xiran'], sup='Xiran Cosmetics', tag='Body care', board='Add-ons board', lic=True, visit=True, care=True,
      note='Ask for the same scents as your soaps, so the kiosk smells like one brand.'),
 dict(id='fengrun', keys=['Fengrun'], sup='Jiangmen Fengrun', tag='Shower tools', board='Add-ons board', lic=False, visit=True, tools=True,
      note='Stock items with your tag or stamp. No mold, no filing.'),
 dict(id='laotang', keys=['Laotang'], sup='Dandong Laotang', tag='Shower tools', board='Add-ons board', lic=False, visit=False, tools=True,
      note='In Liaoning, far away: samples by courier are enough.'),
 dict(id='demeng', keys=['Demeng', 'Haihe'], sup='Demeng Toys', also='Haihe Toys', tag='Figures', board='Lulu drawings', toy=True, visit=True,
      note='Send the same message to Haihe Toys for a second quote.'),
]

MSG_HEAD_CN = '您好！我们是 SENORA，一个新的手工皂和沐浴品牌。2027年5月我们会在重庆的商场开第一家森林主题岛柜，之后开成都。'
MSG_HEAD_EN = 'Hello! We are SENORA, a new handmade soap and bath brand. In May 2027 we open our first forest-themed kiosk in a Chongqing mall, then Chengdu.'

def factory_msg(a, rows):
    cn = [MSG_HEAD_CN, '', '想请您报价以下产品（设计图见附件）：']
    en = [MSG_HEAD_EN, '', 'Please quote these products (pictures attached):']
    for i, (p, _) in enumerate(rows, 1):
        dcn, ucn, den = txt(p); n, ue = qty(p)
        cn.append(f'{i}. {p["cn"]}：{dcn}。首单约{n:,.0f}{ucn}')
        en.append(f'{i}. {short(p["en"])}: {den}. First order about {n:,.0f} {ue}')
    cn += ['', '请告诉我们：', '· 500 / 1,000 / 3,000 的单价（请注明是否含13%增值税专票）']
    en += ['', 'Please tell us:', '· unit price at 500 / 1,000 / 3,000 (with or without a 13% VAT invoice?)']
    if any(p['unit'] == '100 g' for p, _ in rows):
        cn += ['· 长条皂请按公斤报价']; en += ['· for the loaf soap, the price per kg']
    if a.get('care'):
        cn += ['· 配方开发费；配方专门为我们做，不卖给别人', '· 打样费和打样时间']
        en += ['· formula development fee; the formula is made for us and not sold to others', '· sample cost and sample time']
    elif a.get('tools'):
        cn += ['· 能否加我们的吊牌或印标志，费用多少']
        en += ['· can you add our tag or stamp our logo, and the cost']
    else:
        cn += ['· 开模费；模具归我们所有，我们的设计不卖给别人', '· 打样费和打样时间']
        en += ['· the mold fee; the mold belongs to us, and our designs are not sold to others', '· sample cost and sample time']
    cn += ['· 大货生产周期']; en += ['· lead time for production']
    if a.get('lic'):
        cn += ['· 化妆品生产许可证（我们要做普通化妆品备案），能否协助备案']
        en += ['· your cosmetics production licence (we will file these products), and can you help with the filing']
    cn += ['· 包装方式和价格', '· 付款方式，发货到重庆的运费', '']
    en += ['· packing options and cost', '· payment terms and freight to Chongqing', '']
    if a.get('visit'):
        cn.append('我们1月中旬会去广东，方便的话想来工厂拜访。谢谢！')
        en.append('We will be in Guangdong in mid-January and would like to visit your factory. Thank you!')
    else:
        cn.append('可以先视频通话，并寄样品到重庆吗？谢谢！')
        en.append('Could we start with a video call, and could you send samples to Chongqing? Thank you!')
    return '\n'.join(cn), '\n'.join(en)

TOY_CN = MSG_HEAD_CN + '''

我们的吉祥物是小鹿“鹿鹿”，想做一套盲盒公仔：4款（春夏秋冬），搪胶或PVC，大约6–8厘米，可以商量。设计图见附件。首单4款共约2,000个。

请报价：
· 3D建模和开模费（每款）
· 每款500 / 1,000 / 2,000个的单价（含上色和盲盒包装，请注明是否含税）
· 打样时间和大货周期
· 是否符合GB 6675玩具安全标准，能否提供检测报告
· 付款方式，发货到重庆的运费

我们1月中旬会去广东，方便的话想来工厂拜访。谢谢！'''
TOY_EN = MSG_HEAD_EN + '''

Our mascot is Lulu the fawn. We'd like a blind-box figure set: 4 designs (the four seasons), vinyl or PVC, about 6–8 cm (open to suggestions). Drawings attached. First order about 2,000 pieces across the 4 designs.

Please quote:
· 3D modelling and mold fee (per design)
· unit price at 500 / 1,000 / 2,000 per design, painted and in blind-box packing (with or without VAT?)
· sample time and production lead time
· do the figures meet the GB 6675 toy safety standard, and can you provide a test report
· payment terms and freight to Chongqing

We will be in Guangdong in mid-January and would like to visit your factory. Thank you!'''

KIOSK_CN = MSG_HEAD_CN + '''

附件是我们的岛柜效果图（版本1和3），面积约20–25平方米。

请帮忙报价：
· 平台（带LED灯带）、原木造型柜台和招牌、拱形展架、石头展台、树桩收银台、树枝围栏
· 道具：石头水景（密封水箱和水泵，不接上下水）、小鹿雕塑、7个蘑菇灯、阻燃仿真苔藓和蕨类、2台超声波冷雾机
· 施工图和消防图（需要盖章）
· 生产周期，运到重庆和夜间安装
· 材料防火等级（需要B1级阻燃）和保修
商场可能限高1.2–1.5米，请同时给一个降低拱形展架的方案和差价。谢谢！'''
KIOSK_EN = MSG_HEAD_EN + '''

Attached are our kiosk renders (versions 1 and 3), about 20–25 m².

Please quote:
· platform with LED rim, log counter with sign, arch shelving, stone pedestals, stump cashier, twig fence
· props: stone waterfall (sealed tanks and pump, no water connection), fawn figure, 7 mushroom lamps, flame-retardant moss and ferns, 2 ultrasonic cold-mist units
· stamped construction and fire-safety drawings
· production time, freight to Chongqing and night installation
· fire rating of the materials (we need B1 flame-retardant) and warranty
The mall may limit height to 1.2–1.5 m, so please also quote a lower version of the arch shelving. Thank you!'''

MALL_CN = '''您好！我们是 SENORA，一个新的手工皂和沐浴品牌，森林主题，吉祥物是小鹿“鹿鹿”。我们计划2027年5月在重庆开第一家店，想在贵商场租一个中岛位置，大约20–30平方米。效果图见附件。

想了解：
· 现在有哪些中岛位置可以租，大概的客流
· 租金方式（固定租金，或保底加扣点）和物业管理费
· 保证金、租期、免租装修期
· 限高多少，能否发一份装修手册
· 用电容量；我们有一个小型循环水景（密封水箱，不接上下水），是否允许
· 消防要求
谢谢！希望能约时间见面。'''
MALL_EN = '''Hello! We are SENORA, a new handmade soap and bath brand with a forest theme and a fawn mascot, Lulu. We plan to open our first store in Chongqing in May 2027 and would like to rent a kiosk spot in your mall, about 20–30 m². Renders attached.

We'd like to know:
· which kiosk spots are free, and roughly how many shoppers pass
· how rent works (fixed, or a minimum plus a % of sales) and the management fee
· deposit, lease term, and rent-free fit-out period
· the height limit, and could you send the fit-out manual
· power capacity; our design has a small recirculating waterfall (sealed tanks, no water connection): is that allowed
· fire-safety rules
Thank you! We'd like to set up a meeting.'''

TM_CN = '''您好！我们想在中国注册商标，请先帮忙查询并报价：
· 商标：SENORA（英文）、森诺拉（或：森泡泡）、小鹿图形标志、鹿鹿
· 类别：第3类（香皂、泡澡球、身体乳）、第21类（沐浴刷、沐浴球、皂托）、第28类（公仔、盲盒玩具）、第35类（零售、门店）
请告诉我们：查询结果和风险、每类的官费和代理费、用公司还是个人申请、大概多久下证。谢谢！'''
TM_EN = '''Hello! We want to register trademarks in China. Please search first, then quote:
· marks: SENORA (English), 森诺拉 (or 森泡泡), the fawn logo, 鹿鹿 (Lulu)
· classes: 3 (soap, bath bombs, lotion), 21 (bath brushes, puffs, soap dishes), 28 (figures, blind-box toys), 35 (retail, shop)
Please tell us: the search results and risks, the official and agency fee per class, whether to file as a company or a person, and roughly how long registration takes. Thank you!'''

def find_sup(en):
    for d in sup_rank.MAKERS + sup_rank.KIOSK:
        if d['en'] == en: return d
    raise KeyError(en)

def msgbox(mid, cn, en):
    return (f'<details class=msg><summary>Message to send · 中文 + English</summary>'
            f'<div class=mtx><div class=mlb><b>中文</b><button type=button class="cb cp" data-copyfrom="{mid}-cn">{sup_rank.ICON["copy"]}<span class=cl>Copy Chinese</span></button></div>'
            f'<pre class=mcn id="{mid}-cn">{E(cn)}</pre>'
            f'<div class=mlb><b>English</b><button type=button class="cb cp" data-copyfrom="{mid}-en">{sup_rank.ICON["copy"]}<span class=cl>Copy English</span></button></div>'
            f'<pre class=men id="{mid}-en">{E(en)}</pre></div></details>')

def card(tag, title, sub, buttons, body, note, mid, cn, en, attach):
    return (f'<article class=ask><div class=ash><span class=rtag>{E(tag)}</span><h4>{title}</h4><p class=rsub>{sub}</p>'
            f'<div class=rct>{buttons}</div></div>{body}<p class=asn>{note}</p>'
            f'<p class=asa>Attach: <b>{E(attach)}</b></p>{msgbox(mid, cn, en)}</article>')

def ptable(rows):
    out = ['<table class=apt><tr><th>Ask a price for</th><th class=n>First order</th><th class=n>Plan price</th><th class=n>Walk away above</th></tr>']
    for p, main in rows:
        n, ue = qty(p)
        role = '' if main else ' <em>2nd quote</em>'
        out.append(f'<tr><td><b>{E(short(p["en"]))}</b>{role}<span class=cn3>{E(p["cn"])}</span></td><td class=n>{n:,.0f}<span class=us>{ue}</span></td>'
                   f'<td class=n>{yd(p["fac"], True)}</td><td class="n wk">{yd(p["walk"], True)}</td></tr>')
    out.append('</table>')
    return ''.join(out)

def kvtable(rows):
    return '<table class=apt>' + ''.join(f'<tr><td>{k}</td><td class=n>{v}</td></tr>' for k, v in rows) + '</table>'

def asks(M):
    P = [p for p in M['products'] if p['coll'] in ('forest', 'addon')]
    out = []
    for a in ASK:
        rows = []
        for p in P:
            names = [x.strip() for x in re.split(r'·|\+', p['maker'])]
            for i, nm in enumerate(names):
                if nm in a['keys']:
                    rows.append((p, i == 0)); break
        d = find_sup(a['sup'])
        title = E(d['en']) + (f' <small>+ {E(a["also"])}</small>' if a.get('also') else '')
        btns = sup_rank.buttons(d)
        if a.get('toy'):
            cn, en = TOY_CN, TOY_EN
        else:
            cn, en = factory_msg(a, rows)
        out.append(card(a['tag'], title, f'{E(d["cn"])} · {E(d["city"])}', btns, ptable(rows), E(a['note']), 'm-' + a['id'], cn, en, a['board']))
    # kiosk builders
    kg = next(it for g, it in M['cap'] if g.startswith('Kiosk build'))
    dg, cd = find_sup('DG Display'), find_sup('Chengdu Shengshi Wenbo')
    krows = [(E(re.sub(r':.*', '', k)), yd(v)) for k, v in kg] + [('<b>Your budget for the build</b>', f'<b>{yd(sum(v for _, v in kg))}</b>')]
    out.append(card('Kiosk', 'DG Display <small>+ Chengdu Shengshi Wenbo</small>', f'{E(dg["city"])} · {E(cd["city"])}',
                    sup_rank.buttons(dg) + sup_rank.buttons(cd), kvtable(krows),
                    'Send to both. Ask each for a lower version too, in case the mall limits height.', 'm-kiosk', KIOSK_CN, KIOSK_EN, 'Kiosk renders, versions 1 and 3'))
    # malls
    rent = M['fixed'][0][1]; dep = next(it for g, it in M['cap'] if g.startswith('Mall deposits'))
    mrows = [('Rent the plan assumes, 20 m²', yd(rent) + '<span class=us>a month</span>'),
             ('Highest rent that still works', yd(45000) + f'<span class=us>break-even rises to {yuan(M["be45"])} ({usd(M["be45"])})</span>'),
             ('Deposit: 3 months of rent (comes back)', yd(dep[0][1])), ('Fit-out deposit (comes back)', yd(dep[1][1]))]
    malls = ('<div class=mlist><b>Ask these first</b>'
             '<span>万象城 MixC <i>Jiulongpo</i></span><span>时代天街 Times Paradise Walk <i>Yuzhong</i></span>'
             '<span>光环购物公园 The Ring <i>Liangjiang · 42 m indoor forest garden</i></span><span>来福士 Raffles City <i>Chaotianmen</i></span>'
             '<span>国金中心 IFS <i>Jiangbei</i></span></div>')
    out.append(card('Malls', 'Mall leasing offices <small>招商部</small>', 'Chongqing first; Chengdu after the go / no-go', '', kvtable(mrows) + malls,
                    'Find the leasing (招商) contact on each mall’s WeChat account, or ask at the service desk. Get the height limit in writing.',
                    'm-mall', MALL_CN, MALL_EN, 'Kiosk render version 1 or 3, and the logo'))
    # trademark agent
    tm = next(v for g, it in M['cap'] for k, v in it if k.startswith('Trademarks'))
    trows = [('SENORA · Chinese name · fawn logo · 鹿鹿', '4 marks'), ('Classes 3, 21, 28, 35', '16 filings'),
             ('<b>Plan budget</b>', f'<b>{yd(tm)}</b>')]
    out.append(card('Trademark', 'A trademark agent <small>商标代理</small>', 'Any CNIPA-registered agency; ask two for quotes', '', kvtable(trows),
                    'Class 28 is new in this version: it protects the Lulu blind-box figures (toys). File in the name of the company that will own the brand.',
                    'm-tm', TM_CN, TM_EN, 'The logo, and the Chinese name you chose'))
    return '<div class=asg>' + '\n'.join(out) + '</div>'

# ------------------------------------------------------------------ the 8 weeks
def weeks(M):
    mdep = M['molds_forest'] / 2
    tm = next(v for g, it in M['cap'] for k, v in it if k.startswith('Trademarks'))
    W = [
     ('Now – 20 Dec', 'Decide and send', ['Pick kiosk version 1 or 3, and the Chinese name to search (森诺拉 or 森泡泡).',
        'Send the product messages below, with your board pictures.', 'Send the kiosk renders to DG Display and Chengdu Shengshi Wenbo.'], 0, ''),
     ('21 – 27 Dec', 'Trademark and malls', ['Ask a trademark agent for a search: SENORA, Chinese name, logo, Lulu.',
        'Message 5 Chongqing malls about kiosk spots, rent and height limits.', 'Christmas weekend: count shoppers passing kiosk spots in your top 2 malls at 3 pm and 8 pm.'], 0, ''),
     ('28 Dec – 3 Jan', 'Compare and sample', ['Put each reply next to its price to beat (below).',
        'Order paid samples of the ready-made items: swirl balls, loaf soap, scrub, lotion, tools.', 'Decide who signs the lease: a new WFOE or your partner’s company. A WFOE takes weeks, so start now.'], 3000, 'samples'),
     ('4 – 10 Jan', 'Molds and trademarks', ['Send the Lulu, Mushroom, Hotpot and Pinecone drawings to Boymay and Bubble Bliss. Ask for a 3D render and a mold quote.',
        'File the trademarks if the search is clear.', 'Book the Guangdong trip and confirm each factory visit.'], tm, 'trademarks'),
     ('11 – 15 Jan', 'Guangdong trip', ['5 days, 9 factories (route below).', 'Touch, smell and fizz-test every sample; take photos.',
        'Agree sample dates before the holiday.'], 8000, 'flights, hotels, car'),
     ('18 – 24 Jan', 'Choose', ['Pick a main factory and a backup for every launch product.', 'Approve the 3D renders and pay mold deposits, so samples come right after the holiday.',
        'Visit your 2 best malls and ask for written offers.'], mdep, 'half the Forest molds'),
     ('25 Jan – 7 Feb', 'Before the holiday', ['Factories close from about the end of January to about 20 February (New Year is 6 Feb).',
        'Brief a packaging and label designer. Food-look items need “不可食用 · not edible”.', 'Find the part-time quality & safety officer you need for filing in March.'], 0, 'the designer is paid from the brand budget'),
    ]
    out = []
    for i, (when, title, items, cost, what) in enumerate(W, 1):
        c = (f'<p class=wkc><b>{yuan(cost)}</b> {usd(cost)} · {E(what)}</p>' if cost else
             f'<p class=wkc><b>¥0</b> · {E(what) if what else "time only"}</p>')
        lis = ''.join(f'<li>{E(t)}</li>' for t in items)
        out.append(f'<div class="wkk{" wkt" if i == 5 else ""}"><span class=wkn>Week {i}{"–8" if i == 7 else ""}</span><span class=wkd>{E(when)}</span><h4>{E(title)}</h4><ul>{lis}</ul>{c}</div>')
    nxt = [('Feb–Mar', 'molds and formulas locked'), ('Mar–Apr', f'cosmetic filing, {M["launch_filings"]} launch products'),
           ('Apr–May', 'kiosk build and launch production'), ('20 May', 'Chongqing opens (520)')]
    lis = ''.join(f'<li><b>{E(w)}</b> {E(t)}</li>' for w, t in nxt)
    out.append(f'<div class="wkk wkx"><span class=wkn>After that</span><span class=wkd>Feb – May 2027</span><h4>On to opening day</h4><ul>{lis}</ul>'
               f'<p class=wkc>Full timeline in section 7</p></div>')
    return '<div class=wkg>' + ''.join(out) + '</div>'

QR = [
 ('Send pictures, not prices', 'Send the board pictures and quantities. Never send this plan or your sell prices: the quote goes up.'),
 ('Ask at 3 quantities', '500, 1,000 and 3,000. You see what a small first run really costs.'),
 ('Your mold, in writing', 'The mold fee, that the mold is yours, and that they won’t sell your design to anyone else.'),
 ('A licence for filing', 'For bath bombs, bubble bars, scrubs, lotions and creams, ask for their 化妆品生产许可证. Without it you can’t file.'),
 ('Two quotes for each', 'Every product below has a main factory and a 2nd quote. Pay for samples, and ask for the fee back on the first order.'),
]
def qrules(): return '<div class=qrg>' + ''.join(f'<div><b>{E(t)}</b>{E(x)}</div>' for t, x in QR) + '</div>'

TRIP = [
 ('Mon 11 Jan', 'Guangzhou, Baiyun', 'Fly in from Chongqing.', [('Xiran', 'body care, snow-globe soap'), ('Siruiqi', 'loaf, swirl and mahjong soaps')]),
 ('Tue 12 Jan', 'Qingyuan → Conghua', '', [('Saponix', 'sculpted soaps'), ('DG Display', 'kiosk materials, moss, lamps')]),
 ('Wed 13 Jan', 'Jiangmen', '', [('Fengrun', 'loofahs, brushes, puffs'), ('Onix', 'ready-made bombs, Hotpot')]),
 ('Thu 14 Jan', 'Huizhou', 'The key day: your custom molds.', [('Boymay / Poleview', 'Lulu, Mushroom, scenic soaps')]),
 ('Fri 15 Jan', 'Dongguan → Shenzhen', 'Fly home from Shenzhen.', [('Be Focus', 'gift boxes, bags'), ('Demeng', 'Lulu blind box')]),
]
def trip():
    out = []
    for when, where, extra, stops in TRIP:
        st = ''.join(f'<li><b>{E(n)}</b>{E(w)}</li>' for n, w in stops)
        ex = f'<p class=tpx>{E(extra)}</p>' if extra else ''
        out.append(f'<div class=tpd><span class=wkd>{E(when)}</span><h4>{E(where)}</h4><ul>{st}</ul>{ex}</div>')
    return '<div class=tpg>' + ''.join(out) + '</div>'

def make(M):
    return dict(weeks=weeks(M), qrules=qrules(), asks=asks(M), trip=trip())
