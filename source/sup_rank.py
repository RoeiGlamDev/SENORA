# Ranked supplier list + contact buttons for SENORA plan (imported by build3.py)
from html import escape as E
import re

ICON = {
 'web':  '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/></svg>',
 'wa':   '<svg viewBox="0 0 24 24"><path d="M4 20l1.3-4A8 8 0 1 1 8 18.7z"/><path d="M9 9.5c.3 2 2.2 4 4.5 4.6l1.2-1.1 1.8.8-.4 1.6c-3.6.4-7.6-3.4-7.3-7.2l1.6-.4.8 1.8z"/></svg>',
 'tel':  '<svg viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
 'mail': '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
 'wx':   '<svg viewBox="0 0 24 24"><path d="M9.5 4C5.4 4 2 6.7 2 10c0 1.9 1.1 3.6 2.8 4.7L4 17l2.8-1.4c.9.3 1.8.4 2.7.4"/><path d="M15.5 9c3.6 0 6.5 2.4 6.5 5.3 0 1.6-.9 3-2.3 4l.6 1.9-2.3-1.1c-.8.3-1.6.4-2.5.4-3.6 0-6.5-2.4-6.5-5.2S11.9 9 15.5 9z"/></svg>',
 'shop': '<svg viewBox="0 0 24 24"><path d="M5 8h14l-1 12H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>',
 'copy': '<svg viewBox="0 0 24 24"><rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/></svg>',
}
CAT = {'bomb': 'Bath bombs', 'soap': 'Soaps', 'care': 'Body care', 'fig': 'Figures', 'tool': 'Shower tools',
       'pack': 'Packaging', 'k1688': '1688 shop', 'kiosk': 'Kiosk'}
FIT = {5: 'Best match', 4: 'Strong match', 3: 'Good match', 2: 'Backup'}
L1688 = {'shaped': 'https://tw.1688.com/item/-D4ECD0CDB7CAD4ED.html', 'xmas': 'https://tw.1688.com/item/-CAA5B5AECFE3D4ED.html',
         'koi': 'https://tw.1688.com/item/-BDF5C0F0CFE3D4ED.html', 'peony': 'https://tw.1688.com/item/-C4B5B5A4CFE3D4ED.html'}

def D(**k): return k
MAKERS = [
 D(cat='bomb', s=5, en='Boymay / Poleview Group', cn='惠州博美化妆品', city='Huizhou, Guangdong', why='Builds custom 3D bath-bomb molds from your sketches',
   makes=['Lulu', 'Mushroom Heads', 'Christmas Friends', 'Santa', 'Lion Dance', 'Lantern', 'Lucky Lulu'], moq='1,000 per design · 25–40 days',
   web='https://www.wholesalebathbomb.com/', webt='wholesalebathbomb.com', wa='+86 135 3167 6639', tel=['+86 158 1987 2310'], mail='Minajiang@boymay.net'),
 D(cat='bomb', s=5, en='Bubble Bliss', cn='Bubble Bliss（漳州）', city='Zhangzhou, Fujian', why='Makes molds of your own characters; first sample in about a week',
   makes=['Pinecone Bubble Bar', 'Lulu', 'Hotpot Fizz', 'Lion Dance'], moq='1,000 per design',
   web='https://bubblebliss-biotech.com/', webt='bubblebliss-biotech.com', mail='info@bubblebliss-biotech.com'),
 D(cat='soap', s=5, en='Guangzhou Siruiqi', cn='广州思芮琦化妆品', city='Guangzhou', why='Lush-style soap loaves, rainbow swirls and jelly soaps',
   makes=['Forest Cake', 'Watermelon', 'Swirl Sticks', 'Mahjong', 'Acorn', 'Christmas soaps'], moq='Sold by the kilo',
   web='http://www.srqsoap.com/', webt='srqsoap.com', tel=['+86 185 0201 8785', '+86 139 4008 9195'], who='Mr Li · Mr Zhou'),
 D(cat='soap', s=5, en='Saponix Soap', cn='广东尼萨博尼克斯日化', city='Qingyuan, Guangdong', why='Sculpted soaps; develops new soap molds',
   makes=['Fortune God', 'Year of the Monkey', 'Lucky Pouch', 'Peony'], moq='From ~200; molds quoted',
   web='https://saponixsoap.com/custom-soap-shapes-molds/', webt='saponixsoap.com', wa='+86 157 6666 9666', mail='inquiry@saponixsoap.com'),
 D(cat='soap', s=4, en='Poleview handmade soap', cn='Poleview 手工皂', city='Huizhou, Guangdong', why='Layered “scenic” soap bars; same group as #1',
   makes=['Snowy Cabin', 'Chinese Landscape', 'Moss-Stone'], moq='From ~500',
   web='https://www.poleviewgroup.com/handmade-soap/', webt='poleviewgroup.com', wa='+86 135 3167 6639', mail='sales01@boymay.net'),
 D(cat='bomb', s=4, en='Onix Bodycare', cn='恩平市安益日化', city='Enping, Guangdong', why='Ready-made shapes from 200 pcs; custom runs from 3,000',
   makes=['Hotpot Fizz', 'Forest Swirl', 'Ornaments', 'Peace Apple', 'Gold Ingot', 'Plum Blossom', 'Peach'], moq='200 stock · 3,000 custom',
   web='https://www.onix.com.cn', webt='onix.com.cn', tel=['+86 133 1670 8777', '+86 750 777 9966'], mail='office@onix.com.cn'),
 D(cat='care', s=4, en='Xiran Cosmetics', cn='广州希然化妆品', city='Guangzhou', why='Clear soap with a toy inside, plus scrubs, lotions and creams',
   makes=['Snow Globe Soap', 'Body Scrub', 'Body Lotion', 'Hand Cream'], moq='1,000 on body care',
   web='https://xiranskincare.com/', webt='xiranskincare.com', wa='+86 181 2675 0810', tel=['+86 20 3667 0782']),
 D(cat='bomb', s=4, en='Jiangxi Iris Chemical', cn='江西 Iris Chemical', city='Nanchang, Jiangxi', why='Dessert-look bath bombs and lifelike soaps; small orders OK',
   makes=['Hot Cocoa Fizz', 'Matcha Bowl', 'Longevity Peach'], moq='Small orders OK',
   web='https://fr.made-in-china.com/co_iris0791/', webt='Made-in-China shop', who='Ask for Ms. Freya'),
 D(cat='fig', s=4, en='Demeng Toys', cn='德蒙玩具', city='Shenzhen', why='Designer-toy factory: vinyl figures and blind boxes',
   makes=['Lulu blind-box figures'], moq='Ask', web='http://www.demengtoy.cn/', webt='demengtoy.cn', who='Contact form on their site'),
 D(cat='soap', s=3, en='Yixing Allwin', cn='宜兴 Allwin Products', city='Wuxi, Jiangsu', why='Fruit, flower and glycerin soaps since 2005',
   makes=['Mandarin', 'Peach', 'Plum Blossom', 'Peony'], moq='Ask',
   web='http://www.allwinpro.com/', webt='allwinpro.com', tel=['+86 510 8701 2859'], mail='double@allwinpro.com'),
 D(cat='tool', s=3, en='Jiangmen Fengrun', cn='江门市丰润日用制品', city='Jiangmen, Guangdong', why='Loofahs, brushes and bath puffs; 6M+ puffs a month',
   makes=['All shower tools', 'Lulu Bath Puff'], moq='Ask',
   web='https://yuan-qiang.en.alibaba.com/', webt='Alibaba shop', wx='138 5797 2098', tel=['+86 138 5797 2098'], mail='yuanqiang@yuan-qiang.com', who='Li Yiyang'),
 D(cat='tool', s=3, en='Dandong Laotang', cn='丹东老唐纺织厂', city='Dandong, Liaoning', why='Silk scrub-mitt (搓澡巾) specialist since 1991',
   makes=['Silk Scrub Mitt'], moq='Ask',
   web='http://www.lao-tang.com/', webt='lao-tang.com', wa='+86 132 8415 0810', tel=['+86 180 0405 1015'], mail='lao-tang@aliyun.com'),
 D(cat='pack', s=3, en='Be Focus Packaging', cn='广州必福包装', city='Dongguan', why='Rigid gift boxes and paper carrier bags',
   makes=['Gift boxes', 'Carrier bags'], moq='1,000 boxes',
   web='https://befocus.manufacturer.globalsources.com/company-profile_6003002327032.htm', webt='Global Sources', tel=['+86 189 2886 5666'], mail='samwongbefocus@outlook.com'),
 D(cat='fig', s=3, en='Haihe Toys', cn='东莞市海合电子科技', city='Dongguan', why='Toy factory with its own molds and paint shop',
   makes=['Blind boxes (2nd quote)'], moq='Ask', web='http://www.haihedg.cn/', webt='haihedg.cn'),
 D(cat='bomb', s=2, en='Huizhou Yajiali', cn='惠州市雅嘉丽实业', city='Huizhou, Guangdong', why='Simple seasonal bath-bomb sets, not detailed figures',
   makes=['Christmas sets (backup)'], moq='500–1,000',
   web='https://yajiali-industrial.manufacturer.globalsources.com/company-profile_6008855931609.htm', webt='Global Sources'),
]
SHOPS = [
 D(cat='k1688', s=3, en='Youranmei', cn='广州优然美化妆品有限公司', city='Guangzhou · 9 years on 1688', why='Tree soap ¥1.75; mooncake soap ¥13.90 (17,000+ sold)',
   makes=['Christmas Tree', 'Prosperity Cake', 'Snowflake'], moq='Ask in shop', l1688='shaped'),
 D(cat='k1688', s=3, en='Dugu Biotech', cn='中山市都谷生物科技有限公司', city='Zhongshan', why='Chinese-style koi soaps ¥19.25',
   makes=['Koi Fish Soap'], moq='500 (bath balls)', l1688='koi'),
 D(cat='k1688', s=3, en='Ousi Home', cn='济南市长清区鸥思家居用品厂', city='Jinan', why='Snow-globe soap ¥9.90; mushroom soap ¥12.50',
   makes=['Snow Globe Soap', 'Acorn', 'Mushroom soaps'], moq='Ask in shop', l1688='xmas'),
 D(cat='k1688', s=3, en='Xincheng Biotech', cn='惠州市鑫呈生物科技发展有限公司', city='Huizhou', why='Peony soap ¥3.30; Christmas soap ¥17.80',
   makes=['Peony Bloom', 'Christmas soaps'], moq='1,000', l1688='peony'),
 D(cat='k1688', s=2, en='Crystal Fairy', cn='浦江县水晶仙子日化制品厂', city='Pujiang, Zhejiang', why='Peony soap ¥4; Pujiang is the flower-mold town',
   makes=['Peony', 'Koi'], moq='Ask in shop', l1688='peony'),
 D(cat='k1688', s=2, en='Jinzaofang', cn='今皂方(杭州)生物科技股份有限公司', city='Hangzhou', why='Mini Christmas soap gift box',
   makes=['Gingerbread Set'], moq='Ask in shop', l1688='xmas'),
 D(cat='k1688', s=2, en='Kairui Crafts', cn='金华市凯瑞工艺品有限公司', city='Jinhua', why='Craft soaps ¥10 from 100 pcs',
   makes=['Small trial runs'], moq='100', l1688='shaped'),
]
KIOSK = [
 D(cat='kiosk', s=5, en='DG Display', cn='Guangzhou DG Furniture', city='Guangzhou', why='Mall kiosks and showcases; 18,000 m² workshop',
   makes=['Kiosk build from your renders'], moq='1 set · 15–25 days',
   web='https://www.degreefurniture.com/', webt='degreefurniture.com', wa='+86 136 1007 9233', tel=['+86 138 2214 0043'], mail='sales@degreefurniture.com'),
 D(cat='kiosk', s=4, en='Chengdu Shengshi Wenbo', cn='成都盛世文博展览展示', city='Chengdu', why='Local build, install, mall approvals and repairs',
   makes=['2nd kiosk quote', 'Install & repairs'], moq='Project quote', web='http://www.cdwbzs.com/', webt='cdwbzs.com', tel=['+86 133 8818 9079']),
 D(cat='kiosk', s=4, en='Beijing Quanxin Ultrasonic', cn='Alibaba store', city='Beijing', why='Ultrasonic cold-mist units, no smoke',
   makes=['2 cold-mist units'], moq='1 pc', web='https://qxultrasonic.en.alibaba.com/', webt='Alibaba shop'),
]

def digits(p): return re.sub(r'\D', '', p)
def btn(kind, href, label, val, cls=''):
    tgt = ' target="_blank" rel="noopener"' if href.startswith('http') else ''
    return (f'<a class="cb {kind}{cls}" href="{E(href)}"{tgt} title="{E(val)}">{ICON[kind]}'
            f'<span class=cl>{E(label)}</span><span class=cv>{E(val)}</span></a>')

def buttons(d):
    b = []
    if d.get('web'): b.append(btn('web', d['web'], 'Website', d.get('webt', d['web'])))
    if d.get('l1688'): b.append(btn('shop', L1688[d['l1688']], 'See on 1688', '1688 listing'))
    if d.get('wa'): b.append(btn('wa', 'https://wa.me/' + digits(d['wa']), 'WhatsApp', d['wa']))
    for t in d.get('tel', []): b.append(btn('tel', 'tel:+' + digits(t), 'Call ' + t.replace('+86 ', ''), t))
    if d.get('wx'): b.append(f'<span class="cb wx" title="WeChat ID">{ICON["wx"]}<span class=cl>WeChat {E(d["wx"])}</span><span class=cv>WeChat {E(d["wx"])}</span></span>')
    if d.get('mail'): b.append(btn('mail', 'mailto:' + d['mail'], 'Email', d['mail']))
    if d['cat'] == 'k1688':
        b.append(f'<button class="cb cp" type=button data-copy="{E(d["cn"])}">{ICON["copy"]}<span class=cl>Copy name</span></button>')
    return ''.join(b)

def row(n, d):
    dots = '<i class=on></i>' * d['s'] + '<i></i>' * (5 - d['s'])
    title = (f'<h4>{E(d["cn"])}</h4><p class=rsub>{E(d["en"])} · {E(d["city"])}</p>' if d['cat'] == 'k1688'
             else f'<h4>{E(d["en"])}</h4><p class=rsub>{E(d["cn"])} · {E(d["city"])}</p>')
    who = f'<p class=rwho>{E(d["who"])}</p>' if d.get('who') else ''
    chips = ''.join(f'<i>{E(m)}</i>' for m in d['makes'])
    dc = 'k1688 soap' if d['cat'] == 'k1688' else d['cat']
    return f'''<li class="rr s{d['s']}" data-cat="{dc}">
<div class=rn>{n}</div>
<div class=rname><span class=rtag>{CAT[d['cat']]}</span>{title}</div>
<div class=rwhy><p>{E(d['why'])}</p><div class=chips>{chips}</div></div>
<div class=rfit><span class=dots title="{FIT[d['s']]}">{dots}</span><b>{FIT[d['s']]}</b><span class=rmoq><em>MOQ</em> {E(d['moq'])}</span></div>
<div class=rct>{buttons(d)}{who}</div>
</li>'''

def ranked():
    out = ['<div class=rkf role=group aria-label="Filter suppliers">']
    for k, lab in [('all', 'All'), ('bomb', 'Bath bombs'), ('soap', 'Soaps'), ('care', 'Body care'), ('fig', 'Figures'),
                   ('tool', 'Shower tools'), ('pack', 'Packaging'), ('k1688', '1688 shops'), ('kiosk', 'Kiosk')]:
        out.append(f'<button type=button data-f="{k}"{" class=on" if k == "all" else ""}>{lab}</button>')
    out.append('</div>')
    out.append('<div class=rkhead><span>#</span><span>Factory</span><span>What they make for you</span><span>Match · MOQ</span><span>Contact</span></div>')
    out.append('<ol class=rk>')
    n = 0
    for d in MAKERS:
        n += 1; out.append(row(n, d))
    out.append('<li class=rh data-cat="k1688 soap"><b>Also good: shops on 1688</b><span>No phone numbers on 1688. Open the listing or copy the name, then message the shop in the 1688 app.</span></li>')
    for d in SHOPS:
        n += 1; out.append(row(n, d))
    out.append('<li class=rh data-cat="kiosk"><b>For the kiosk, not the products</b></li>')
    for i, d in enumerate(KIOSK, 1):
        out.append(row('K' + str(i), d))
    out.append('</ol>')
    return '\n'.join(out)
