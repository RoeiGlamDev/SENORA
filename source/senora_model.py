"""SENORA model v3: products from the three design boards + everyday add-ons, launch budget, P&L, seasonal buys."""
import json
FX = 6.65
VAT = 1.13
FREIGHT = 0.05
FILING = 3000
WALK_MARGIN = 0.65   # lowest margin you accept on a factory quote (chapter 9 'walk away above')

P = []
def add(coll, en, cn, note, make, maker, fac, retail, moq, q, unit='pc', filing=0, mold=0, pack=0.6, star=True, nq=None):
    P.append(dict(coll=coll, en=en, cn=cn, note=note, make=make, maker=maker, fac=fac, retail=retail, moq=moq, q=q,
                  unit=unit, filing=filing, mold=mold, pack=pack, star=star))

F = 'forest'; X = 'xmas'; C = 'cny'; A = 'addon'
# ---------------- Forest collection (year-round, launch May 2027) ----------------
add(F, 'Lulu Fawn Bath Bomb', '鹿鹿泡澡球', 'Mascot head with mushroom antlers, 2 coats (caramel, cream). Antlers fizz first.', 'Own press mold', 'Boymay · Bubble Bliss', 9.5, 59, '1,000 per design', 1000, filing=2, mold=3000)
add(F, 'Hotpot Fizz Bath Bomb', '火锅泡泡', 'Yuanyang red-and-white bowl; soap "tofu" floats up. Chongqing exclusive.', 'Own press mold', 'Onix · Bubble Bliss', 12, 79, '1,000 per design', 1000, filing=1, mold=3000, pack=2.0)
add(F, 'Mushroom Heads', '蘑菇头泡澡球', 'Lilac, pink and yellow dotted caps on a soap stem.', 'Own press mold', 'Boymay · Onix', 7.5, 49, '1,000 per design', 1200, filing=3, mold=3000)
add(F, 'Pinecone Bubble Bar', '松果泡泡棒', 'Purple, pink and cream; crumble scales under the tap, 2–3 baths each.', 'Own press mold', 'Bubble Bliss · Boymay', 6.5, 49, '1,000 per design', 900, filing=3, mold=3000)
add(F, 'Forest Cake Loaf Soap', '森林蛋糕皂', 'Cocoa, moss-green and cream layers with mini pinecones; cut to weight at the log counter.', 'Loaf (no mold fee)', 'Siruiqi · Poleview soap', 6.0, 35, '≈50–100 kg per recipe', 600, unit='100 g', pack=0.4)
add(F, 'Mahjong Soap Tiles, box of 4', '麻将皂', '发 中 白 竹 tiles in a kraft slide box.', 'Own silicone mold', 'Siruiqi · Saponix', 14, 89, '≈500–1,000 boxes', 600, unit='box', mold=1500, pack=0)
add(F, 'Moss-Stone Soap', '苔藓石皂', 'Grey pebble soap with a hand-pressed moss top and tiny mushroom.', 'Stock pebble mold', 'Saponix · Siruiqi', 6.5, 45, '200–500', 500, pack=0.8)
add(F, 'Forest Swirl Bath Bombs', '森林泡泡球', 'Blue, pink and lilac swirl spheres with sugar-star toppings.', 'Stock sphere mold', 'Onix · Boymay', 5.5, 39, '200–500 per colour', 1200, filing=3)
add(F, 'Matcha Bowl Soap', '抹茶碗皂', 'Green soap set in a glazed-look bowl on a saucer, flower on top.', 'Stock bowl packaging', 'Jiangxi Iris · Siruiqi', 9, 59, '≈1,000', 500, pack=0)
add(F, 'Acorn Forest Soap, box of 6', '橡果森林皂', 'Six acorn soaps with brown caps in a moss-lined wooden tray.', 'Own silicone mold', 'Siruiqi · Jinan Ousi', 11, 59, '≈500–1,000', 600, unit='box', mold=1500, pack=0)
add(F, 'Watermelon Soap', '西瓜皂', 'Pink-and-green layered round soap in a wooden box with the SENORA logo.', 'Stock round mold + wood box', 'Siruiqi + box maker', 10, 69, '≈500 (box MOQ)', 500, pack=0)
add(F, 'Swirl Stick Soap', '旋彩棒皂', 'Twisted soap sticks in 4 colours with leaf print.', 'Stock tube mold', 'Siruiqi', 3.5, 29, '500 per colour', 1200, pack=0.5)
# ---------------- Everyday add-ons (launch) ----------------
add(A, 'Body Scrub (2 scents)', '身体磨砂膏', 'Sugar or coffee scrub, white jar with oak-look lid.', 'Stock jar + your label', 'Xiran', 14, 99, '1,000–3,000 per formula', 1000, filing=2, pack=0.5)
add(A, 'Body Lotion (2 scents)', '身体乳', 'Pump bottle, moss-green band.', 'Stock bottle + label', 'Xiran', 16, 119, '1,000–3,000 per formula', 1000, filing=2, pack=0.5)
add(A, 'Hand Cream (4 scents)', '护手霜', 'Colour-coded tubes; the add-on at the till.', 'Stock tube, printed', 'Xiran', 5.5, 45, '≈3,000 per scent', 2400, filing=4, pack=0.3)
add(A, 'Loofah Back Strap', '丝瓜络搓背带', 'Natural loofah, cotton straps, beech handles.', 'Stock item + tag', 'Fengrun', 9, 59, '500–1,000', 300, pack=0.5)
add(A, 'Beech Back Brush', '榉木长柄背刷', 'Oiled beech, natural bristles, Lulu stamp.', 'Stock item + stamp', 'Fengrun', 14, 79, '500–1,000', 300, pack=0.5)
add(A, 'Silk Scrub Mitt 搓澡巾', '丝滑搓澡巾', 'The local 搓澡 habit, made gentle.', 'Stock item + tag', 'Laotang', 3, 29, '500–1,000', 500, pack=0.3)
add(A, 'Lulu Bath Puff', '鹿鹿沐浴球', 'Caramel puff with fawn ears.', 'Stock item + ears', 'Fengrun', 4.5, 35, '500–1,000', 500, pack=0.3)
add(A, 'Oak Soap Dish', '橡木皂托', 'Slatted, so soap dries and lasts.', 'Stock item', 'Fengrun', 6, 39, '500', 400, pack=0.3)
add(A, 'Sisal Soap Bag', '剑麻皂袋', 'For leftover soap pieces.', 'Stock item', 'Fengrun', 2, 19, '500–1,000', 600, pack=0.2)
add(A, 'Lulu Blind-Box Figure (4 designs)', '鹿鹿盲盒', 'Vinyl fawn in 4 seasons; free with ¥299+.', 'Own figure molds', 'Demeng · Haihe', 8, 39, '≈1,000 per design', 2000, mold=16000, pack=0)
# ---------------- Christmas collection (Nov–Dec 2027) ----------------
add(X, 'Christmas Friends Bath Bombs', '圣诞好朋友泡澡球', 'Reindeer = your Lulu mold with a red nose (no new mold) + snowman.', 'Lulu mold + stock snowman', 'Boymay', 9.5, 59, '500–1,000 per design', 800, filing=2)
add(X, 'Gingerbread Soap Set', '姜饼屋皂组', 'Gingerbread man + house, iced details.', 'Stock molds', 'Jinzaofang · Siruiqi', 8, 59, '≈500', 400, unit='set', pack=0.8, star=False)
add(X, 'Christmas Tree Soap', '圣诞树皂', 'Green and cream trees with gold star.', 'Stock mold', 'Youranmei · Siruiqi', 3, 35, '500–1,000', 500, star=False)
add(X, 'Gift Box Soap', '礼物盒皂', 'Red, gold and cream present shapes with snowflakes.', 'Stock cube + hand bow', 'Siruiqi', 4, 39, '≈500', 400, star=False)
add(X, 'Winter Forest Snow Globe Soap', '雪景水晶球皂', 'Clear soap dome with a tiny deer and trees inside.', 'Clear soap + figure', 'Xiran · Jinan Ousi', 11, 69, '500–1,000', 400, pack=1.0)
add(X, 'Hot Cocoa Fizz Bath Bomb', '热可可泡澡球', 'Red mug with whipped-cream topping and cinnamon stick.', 'Dessert-cup mold', 'Jiangxi Iris', 12, 69, '≈1,000', 500, filing=1, pack=1.0)
add(X, 'Snowflake Soap', '雪花皂', 'White and ice-blue snowflakes.', 'Stock mold', 'Siruiqi · Youranmei', 2.5, 29, '≈500', 600)
add(X, 'Christmas Wreath Soap', '圣诞花环皂', 'Green wreath, red berries and bow.', 'Stock mold', 'Siruiqi', 5, 45, '≈500', 400, star=False)
add(X, 'Santa Bath Bomb', '圣诞老人泡澡球', 'Santa face with fluffy beard.', 'Own press mold', 'Boymay · Yajiali', 9, 59, '1,000 per design', 500, filing=1, mold=3000, star=False)
add(X, 'Aroma Candle Soap (no wick)', '香氛蜡烛造型皂', 'Pillar soaps with dried orange and berries. Shape only, nothing to light.', 'Stock pillar mold', 'Siruiqi', 7, 59, '≈500', 400, star=False)
add(X, 'Winter Pinecone Soap', '冬日松果皂', 'Brown, snow-white and red pinecones.', 'Silicone copy of your pinecone', 'Siruiqi', 4.5, 39, '≈500', 500, mold=1000)
add(X, 'Snowy Cabin Landscape Soap', '雪屋风景皂', 'Layered scenic soap with mountains and a glowing cabin.', 'Scenic soap bar', 'Poleview soap', 10, 69, '≈500', 300, pack=0.8)
add(X, 'Christmas Ornament Bath Bombs', '圣诞彩球泡澡球', 'Red, green and pink baubles with gold snowflakes and cap.', 'Stock sphere + gold cap', 'Onix', 6, 45, '200–500 per colour', 900, filing=3, pack=1.0)
add(X, 'Christmas Stocking Soap', '圣诞袜皂', 'Red, green and white knit stockings.', 'Stock mold', 'Siruiqi', 4.5, 39, '≈500', 400, star=False)
add(X, 'Peace Apple Bath Bomb (my addition)', '平安果泡澡球', 'For Christmas Eve, when people in China give apples. Red apple with a gold 平安 stamp.', 'Stock apple shape', 'Onix', 5, 39, '200–500', 600, filing=1)
# ---------------- Chinese New Year collection (Jan 2028, Year of the Monkey) ----------------
add(C, 'Lion Dance Bath Bomb', '醒狮泡澡球', 'Red-and-gold lion head with big eyes.', 'Own press mold', 'Boymay · Bubble Bliss', 11, 69, '1,000 per design', 600, filing=1, mold=3500)
add(C, 'Fortune God Soap', '财神皂', 'Smiling 财神 holding a gold ingot, hand-painted.', 'Own silicone mold', 'Saponix · Siruiqi', 12, 69, '≈500', 400, mold=2000, pack=0.8)
add(C, 'Gold Ingot Fizz Bath Bombs', '元宝泡澡球', 'Gold 元宝 with 福 stamp.', 'Stock ingot shape', 'Onix', 5, 39, '≈500', 600, filing=1)
add(C, 'Mandarin Bliss Soap', '大吉橘子皂', 'Lifelike mandarins with leaves (大吉 = good luck).', 'Stock lifelike mold', 'Allwin · Henan fruit-soap makers', 5, 35, '≈500', 600)
add(C, 'Lucky Pouch Soap', '福袋皂', 'Red 福 pouch with gold tie.', 'Own silicone mold', 'Saponix', 6, 45, '≈500', 400, mold=1500, star=False)
add(C, 'Koi Fish Soap', '锦鲤皂', 'White-and-orange koi on cloud waves.', 'Stock koi mold', 'Zhongshan Dugu · Siruiqi', 6, 45, '≈500', 500)
add(C, 'Peony Bloom Soap', '牡丹皂', 'Full red peony flower.', 'Stock peony mold', 'Huizhou Xincheng · Pujiang Crystal Fairy', 5, 49, '≈1,000', 500)
add(C, 'Lantern Bath Bombs', '灯笼泡澡球', 'Red and cream lanterns with gold trim and tassel.', 'Own press mold', 'Boymay', 7, 49, '1,000 per design', 500, filing=1, mold=3000, star=False)
add(C, 'Year of the Monkey Soap (replaces Rabbit)', '猴年生肖皂', '2028 is the Year of the Monkey; rabbit (2023) and snake (2025) are out of date.', 'Own silicone mold', 'Saponix · Siruiqi', 8, 59, '≈500', 500, mold=2000)
add(C, 'Lucky Lulu Bath Bomb (replaces Snake)', '福鹿泡澡球', 'Your Lulu in red and gold with a 福 stamp; reuses the Lulu mold.', 'Lulu mold, new colour', 'Boymay', 9.5, 59, '500–1,000 colour run', 500, filing=1)
add(C, 'Plum Blossom Fizz Bombs', '梅花泡澡球', 'Red plum flowers with gold centres.', 'Stock flower mold', 'Onix · Allwin', 5, 39, '≈500', 500, filing=1, star=False)
add(C, 'Prosperity Cake Soap', '吉祥糕点皂', 'Mooncake-style pressed soaps, red and cream.', 'Stock mooncake mold', 'Youranmei', 5, 39, '≈500', 500, star=False)
add(C, 'Chinese Landscape Soap', '山水风景皂', 'Layered red mountains, clouds and a golden pagoda.', 'Scenic soap bar', 'Poleview soap', 12, 79, '≈500', 300, pack=0.8)
add(C, 'Longevity Peach Bath Bombs', '寿桃泡澡球', 'Soft pink peaches with green leaves.', 'Stock peach shape', 'Onix · Jiangxi Iris', 6, 45, '≈500', 500, filing=1, star=False)
add(C, 'Mahjong Soap Set, New Year box', '麻将皂新年礼盒', '发 中 tiles in a red-and-gold box; reuses your mahjong mold.', 'Your mahjong mold', 'Siruiqi', 14, 89, '≈500 boxes', 400, unit='box', pack=0)

# ---------------- landed cost & profit ----------------
for p in P:
    seasonal = p['coll'] in (X, C)
    life_units = (2 * p['q']) if seasonal else (2.5 * p['q'])      # seasonal: 2 seasons; year-round: ~1 year
    if p['unit'] == '100 g':
        life_units = 2.5 * p['q']
    share = (p['filing'] * FILING + p['mold']) / life_units if life_units else 0
    landed = p['fac'] * (1 + FREIGHT) + p['pack'] + share
    p['landed'] = round(landed, 2)
    p['net'] = round(p['retail'] / VAT, 2)
    p['profit'] = round(p['net'] - p['landed'], 2)
    p['margin'] = round(p['profit'] / p['net'] * 100, 1)
    p['ocost'] = round(p['fac'] * p['q'])
    p['rval'] = round(p['retail'] * p['q'])
    p['fprofit'] = round(p['profit'] * p['q'])
    p['upfront'] = p['filing'] * FILING + p['mold']
    # walk-away factory price: the price at which your cost reaches 35% of the net price (margin falls to 65%)
    p['walk'] = round((p['net'] * (1 - WALK_MARGIN) - p['pack'] - share) / (1 + FREIGHT), 2)

def coll_sum(c, star_only=False):
    rows = [p for p in P if p['coll'] == c and (p['star'] or not star_only)]
    return dict(n=len(rows), units=sum(p['q'] for p in rows), cost=sum(p['ocost'] for p in rows),
                upfront=sum(p['upfront'] for p in rows), rval=sum(p['rval'] for p in rows),
                profit=sum(p['fprofit'] for p in rows),
                filings=sum(p['filing'] for p in rows))
SUM = {c: coll_sum(c) for c in (F, A, X, C)}
SUMSTAR = {c: coll_sum(c, True) for c in (X, C)}

# gift boxes (built in store from stock)
def L(prefix): return next(p['landed'] for p in P if p['en'].startswith(prefix))
GIFTS = [
 ("Little Forest box", "小森林礼盒", "2 forest swirl balls, moss-stone soap, sisal soap bag (¥142 separately)", 129, 2*L('Forest Swirl') + L('Moss-Stone') + L('Sisal') + 6),
 ("'One Lulu for you' 520 box", "一鹿有你礼盒", "2 Lulu bombs, matcha bowl soap, 2 hand creams + free blind box (¥267 separately)", 239, 2*L('Lulu Fawn') + L('Matcha') + 2*L('Hand Cream') + 12 + L('Lulu Blind')),
 ("Big Forest gift chest", "森林大礼", "Lotion, scrub, Hotpot Fizz, acorn box, back brush (¥435 separately) + free blind box", 389, L('Body Lotion') + L('Body Scrub') + L('Hotpot') + L('Acorn') + L('Beech') + 18 + L('Lulu Blind')),
]
GIFTS = [dict(en=a, cn=b, note=c, retail=d, landed=round(e, 2), net=round(d/VAT, 2), profit=round(d/VAT - e, 2), margin=round((d/VAT - e)/(d/VAT)*100, 1)) for a, b, c, d, e in GIFTS]

# ---------------- launch budget (kiosk #1, Chongqing) ----------------
launch_filings = SUM[F]['filings'] + SUM[A]['filings']
molds_forest = sum(p['mold'] for p in P if p['coll'] == F)
molds_addon = sum(p['mold'] for p in P if p['coll'] == A)
stock = SUM[F]['cost'] + SUM[A]['cost']
CAP = [
 ("Company, brand & content", [
   ("Company set-up (WFOE via agency; ¥0 if your partner's company signs)", 15000),
   ("Trademarks: SENORA, Chinese name, logo, Lulu — classes 3/21/28/35 (28 = Lulu figures)", 12000),
   ("Packaging & label design (freelance; logo already done)", 20000),
   ("Product photos & short videos", 12000)]),
 ("Product development & filing", [
   (f"Cosmetic filing, {launch_filings} launch SKUs (~¥3,000 each)", launch_filings*FILING),
   ("Quality & safety officer, part-time (5 months × ¥4,000)", 20000),
   (f"Your own molds: 4 bath-bomb molds + 2 soap molds", molds_forest),
   ("4 Lulu blind-box figure molds", molds_addon),
   ("Samples, lab rounds, one Guangdong factory trip", 20000)]),
 ("Opening stock & packaging", [
   ("Forest collection + add-ons, first orders (see Products)", stock),
   ("Gift boxes, carrier bags, wrap and labels", 28000),
   ("Freight to Chongqing", 6000)]),
 ("Kiosk build (your design, ~20–25 m²)", [
   ("Stamped construction & fire-safety drawings", 15000),
   ("Fabrication: platform with LED rim, log counter & sign, 2-bay arch shelving, stone pedestals, stump cashier, twig fence", 165000),
   ("Props: stone waterfall basin (sealed tanks & pump), fawn figure, 7 mushroom lamps, flame-retardant moss, ferns & flowers, 2 cold-mist units", 55000),
   ("Lighting & electrics, POS, scale, label printer, CCTV", 22000),
   ("Freight Guangzhou → Chongqing & night installation", 18000)]),
 ("Mall deposits (come back)", [
   ("Performance deposit = 3 months' rent", 108000),
   ("Fit-out deposit", 10000)]),
 ("Pre-opening", [
   ("Recruitment & 2-week training", 12000),
   ("Testers, demo stock & uniforms", 8000),
   ("Launch: Xiaohongshu / Douyin creators + opening weekend", 35000),
   ("Storeroom & shelving (3 months)", 6000)]),
]
refund = 118000
sub = sum(v for _, it in CAP for _, v in it)
cont = round((sub - refund) * 0.10, -3)
FIXED = [("Rent, 20 m² kiosk (guaranteed minimum)", 36000), ("Property & mall fees", 1800),
         ("Staff: 3 full-time + weekend part-timer, incl. insurance", 22000), ("Utilities", 1500),
         ("Marketing (creators, ads)", 6000), ("Storage, accounting, quality officer", 3500)]
fixedtot = sum(v for _, v in FIXED)
wc = 2 * fixedtot
total = sub + cont + wc
spend = sub - refund + cont

COGS = 0.24
def pl(gross):
    net = gross / VAT; cogs = net * COGS; var = net * 0.056; e = net - cogs - var - fixedtot
    return dict(gross=gross, net=round(net), cogs=round(cogs), gp=round(net - cogs), var=round(var), fixed=fixedtot,
                ebitda=round(e), dep=round(275000/36), op=round(e - 275000/36))
SC = {"Slow start": pl(150000), "Base case": pl(250000), "Strong": pl(380000)}
cm = (1 - COGS - 0.056) / VAT
be = fixedtot / cm

# weighted landed % of net for launch stock (sanity check vs 24%)
ln = sum(p['landed']*p['q'] for p in P if p['coll'] in (F, A)); nn = sum(p['net']*p['q'] for p in P if p['coll'] in (F, A))

STAGE2 = [("Second kiosk build (repeat drawings)", 240000, False), ("Mall deposits, Chengdu (come back)", 118000, True),
          ("Stock top-up for the second kiosk", 120000, False), ("Hiring, training & launch", 45000, False), ("2-month cost buffer", wc, True)]

M = dict(fx=FX, products=P, sum=SUM, sumstar=SUMSTAR, gifts=GIFTS, cap=[[g, [list(x) for x in it]] for g, it in CAP], sub=sub,
         refund=refund, cont=cont, fixed=FIXED, fixedtot=fixedtot, wc=wc, total=total, spend=spend, sc=SC, be=round(be),
         be45=round((fixedtot + 9000)/cm), be_walk=round(fixedtot / ((1 - (1 - WALK_MARGIN) - 0.056) / VAT)), walk_margin=WALK_MARGIN,
         molds_forest=molds_forest, molds_addon=molds_addon, stage2=STAGE2, s2tot=sum(v for _, v, _ in STAGE2), s2spend=sum(v for _, v, r in STAGE2 if not r),
         launch_filings=launch_filings, stock=stock, landed_pct=round(ln/nn*100, 1), oldtotal=3299180, prev_total=1039200)
json.dump(M, open('model3.json', 'w'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    for c in (F, A, X, C):
        s = SUM[c]; print(c, s, 'retail/cost %.1fx' % (s['rval']/s['cost']))
    for c in (X, C): print('star', c, SUMSTAR[c])
    print('stock', stock, 'filings', launch_filings, 'sub', sub, 'cont', cont, 'wc', wc, 'TOTAL', total, round(total/FX), 'spend', spend, round(spend/FX))
    print('BE', round(be), 'landed% of net', M['landed_pct'])
    for k, v in SC.items(): print(k, v['ebitda'])
    print('payback base', spend/SC['Base case']['ebitda'])
    print('months of stock (retail)', (SUM[F]['rval']+SUM[A]['rval'])/250000)
    for p in P: print(f"{p['coll']:6} {p['en'][:30]:30} fac {p['fac']:>5} landed {p['landed']:>6} retail {p['retail']:>4} profit {p['profit']:>6} {p['margin']:>5}%  q {p['q']:>5} cost {p['ocost']:>7}")
    for g in GIFTS: print(g)
