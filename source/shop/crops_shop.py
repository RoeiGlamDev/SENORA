"""Label-free product crops for the shop site, cut from Roei's boards in ../up/.
Each box is (x0, y0, x1, y1) around the product only: no wooden name plaque, no pill label."""
BOX = {
 'board_forest': [('lulu',(48,104,398,350)),('hotpot',(398,205,694,352)),('mushroom',(776,207,1122,352)),('pinecone',(1140,150,1500,352)),
                  ('forestcake',(22,418,420,590)),('mahjong',(404,436,790,590)),('mossstone',(792,425,1136,590)),('swirlball',(1134,425,1526,590)),
                  ('matcha',(30,680,385,888)),('acorn',(378,655,800,888)),('watermelon',(795,690,1160,888)),('swirlstick',(1140,650,1500,888))],
 'board_xmas': [('friends',(30,105,385,326)),('gingerbread',(385,140,735,326)),('tree',(800,120,1110,326)),('giftbox',(1118,135,1520,326)),
                ('snowglobe',(10,395,395,573)),('cocoa',(405,388,665,573)),('snowflake',(655,395,960,573)),('wreath',(955,392,1215,573)),('santa',(1235,390,1510,573)),
                ('candle',(0,640,345,836)),('xpinecone',(340,650,650,836)),('cabin',(645,640,915,836)),('ornament',(905,640,1240,836)),('stocking',(1232,635,1536,836))],
 'board_cny': [('lion',(40,185,400,356)),('fortune',(400,160,630,356)),('ingot',(628,222,905,356)),('mandarin',(900,225,1195,356)),('pouch',(1195,200,1500,356)),
               ('koi',(15,435,372,608)),('peony',(372,440,645,608)),('lantern',(650,428,965,608)),
               ('plum',(15,690,350,858)),('cake',(362,695,640,858)),('landscape',(648,675,940,858)),('peach',(935,685,1210,858)),('cmahjong',(1205,685,1505,858))],
 'board_addons': [('scrub',(24,170,320,374)),('lotion',(335,161,610,374)),('handcream',(625,176,903,374)),('loofah',(918,165,1204,374)),
                  ('brush',(24,575,320,782)),('mitt',(335,580,611,782)),('puff',(627,575,904,782)),('soapdish',(919,585,1205,782)),
                  ('sisal',(24,1000,378,1216)),('blindbox',(397,998,833,1214))],
 'gifts': [('gift1',(60,140,480,605)),('gift2',(495,225,1000,612)),('gift3',(1016,66,1502,606))],
 'peace_apple': [('peaceapple',(20,350,490,836))],
}

# Small areas to paint out before cropping (board lettering that pokes into a crop). Board coordinates.
INPAINT = {
 'mushroom': [(772,203,866,236)],
 'gingerbread': [(632,134,742,164),(671,164,742,196),(702,212,742,242)],
 'tree': [(794,114,904,204)],
 'gift3': [(1010,158,1052,232)],
 'peaceapple': [(298,346,496,402),(338,402,496,416)],
}
