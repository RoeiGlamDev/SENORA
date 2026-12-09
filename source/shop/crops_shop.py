"""Product crops for the shop, cut from the CLEANED boards (make_clean.py removes the name plaques first).
Each box is (x0, y0, x1, y1) around the whole product with a little air: nothing is cut off."""
BOX = {
 'board_forest': [('lulu',(52,98,402,368)),('hotpot',(392,176,708,388)),('mushroom',(766,190,1128,372)),('pinecone',(1138,146,1502,368)),
                  ('forestcake',(12,412,428,608)),('mahjong',(398,428,798,628)),('mossstone',(782,416,1142,628)),('swirlball',(1128,422,1532,592)),
                  ('matcha',(22,672,388,928)),('acorn',(372,648,802,978)),('watermelon',(788,682,1168,908)),('swirlstick',(1136,642,1502,918))],
 'board_xmas': [('friends',(28,98,388,348)),('gingerbread',(382,136,738,342)),('tree',(792,114,1112,338)),('giftbox',(1112,132,1528,342)),
                ('snowglobe',(8,388,398,588)),('cocoa',(402,382,668,592)),('snowflake',(648,388,962,588)),('wreath',(952,386,1218,582)),('santa',(1228,382,1512,588)),
                ('candle',(0,632,352,848)),('xpinecone',(332,642,652,852)),('cabin',(638,632,922,862)),('ornament',(898,632,1248,852)),('stocking',(1222,626,1536,852))],
 'board_cny': [('lion',(32,176,408,388)),('fortune',(392,152,638,388)),('ingot',(622,212,912,378)),('mandarin',(892,216,1202,378)),('pouch',(1188,192,1508,388)),
               ('koi',(8,428,378,638)),('peony',(366,432,652,622)),('lantern',(642,422,972,628)),
               ('plum',(8,682,358,878)),('cake',(356,686,648,888)),('landscape',(642,666,948,882)),('peach',(928,676,1218,878)),('cmahjong',(1198,676,1512,872))],
 'board_addons': [('scrub',(24,140,322,410)),('lotion',(335,130,612,408)),('handcream',(625,150,905,408)),('loofah',(918,140,1206,408)),
                  ('brush',(24,545,322,818)),('mitt',(335,545,613,818)),('puff',(627,545,906,818)),('soapdish',(919,555,1207,818)),
                  ('sisal',(24,965,380,1252)),('blindbox',(397,960,835,1252))],
 'gifts': [('gift1',(52,128,488,614)),('gift2',(488,218,1008,620)),('gift3',(1008,58,1510,614))],
 'peace_apple': [('peaceapple',(18,338,502,840))],
}
# Which cut-out model reads each picture best (default u2net). 'rect' = keep the photo as it is.
CUT = {   # which cut-out model keeps the whole piece (default u2net); checked by eye on a contact sheet
    'lulu': 'isnet-general-use', 'friends': 'isnet-general-use', 'mossstone': 'isnet-general-use', 'matcha': 'isnet-general-use',
    'mandarin': 'isnet-general-use', 'mahjong': 'isnet-general-use', 'brush': 'isnet-general-use', 'giftbox': 'both',
}
# stray bits of background to wipe from a cut-out: (x0, y0, x1, y1) as fractions of the trimmed cut-out
TRIM = {
    'friends': [(0, 0, .125, .33)], 'lotion': [(.80, .88, 1, 1)], 'gingerbread': [(0, .84, .075, 1)],
}
