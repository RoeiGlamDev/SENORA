"""Chinese display font for the shop: a small subset of Noto Serif SC SemiBold (OFL) with only the characters the page uses.

Run after changing Chinese text:  SENORA_FONT_SRC=/path/to/NotoSerifSC_600SemiBold.ttf python3 make_fonts.py
(the full font is ~15 MB and is not kept in the repo; it is in the npm package @expo-google-fonts/noto-serif-sc).
The Latin fonts in fonts/ (Playfair Display and Hanken Grotesk, both OFL, variable 'latin' files from @fontsource) need no step.
"""
import os, sys
from fontTools import subset
from fontTools.ttLib import TTFont
import build_shop
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get('SENORA_FONT_SRC', os.path.join(os.path.dirname(os.path.abspath(__file__)), '.cache', 'NotoSerifSC_600SemiBold.ttf'))
# a few spare characters, so small copy edits do not need a new subset
SPARE = '的一是在不了有和人这中大为上个国我以要他时来用们生到作地于出就分对成会可主发年动同工也能下过子说产种面而方后多定行学法所民得经十三之进着等部度家电力里如水化高自二理起小物现实加量都两体制机当使点从业本去把性好应开它合还因由其些然前外天政四日那社义事平形相全表间样与关各重新线内数正心反你明看原又么利比或但质气第向道命此变条只没结解问意建月公无系军很情者最立代想已通并提直题党程展五果料象员革位入常文总次品式活设及管特件长求老头基资边流路级少图山统接知较将组见计别她手角期根论运农指几九区强放决西被干做必战先回则任取据处队南给色光门即保治北造百规热领七海口东导器压志世金增争济阶油思术极交受联什认六共权收证改清己美再采转更单风切打白教速花带安场身车例真务具万每目至达走积示议声报斗完类八离华名确才科张信马节话米整空元况今集温传土许步群广石记需段研界拉林律叫且究观越织装影算低持音众书布复容儿须际商非验连断深难近矿千周委素技备半办青省列习响约支般史感劳便团往酸历市克何除消构府称太准精值号率族维划选标写存候毛亲快效斯院查江型眼王按格养易置派层片始却专状育厂京识适属圆包火住调满县局照参红细引听该铁价严龙飞鹿森皂泡澡球礼盒系列福禄猴蘑菇松果苔藓瀑布柜台雾拨店'
def main():
    html_ = build_shop.build(); js = open(os.path.join(HERE, 'shop.js'), encoding='utf-8').read()
    need = {ch for ch in html_ + js + SPARE if '⺀' <= ch <= '鿿' or '＀' <= ch <= '￯' or ch in '“”‘’、。，：；！？《》·—…'}
    if not os.path.exists(SRC): sys.exit('font source not found: ' + SRC)
    opt = subset.Options(); opt.flavor = 'woff2'; opt.layout_features = ['*']; opt.hinting = False; opt.notdef_outline = True; opt.name_IDs = [1, 2, 4, 6]
    f = TTFont(SRC); sub = subset.Subsetter(opt); sub.populate(unicodes=[ord(c) for c in need]); sub.subset(f)
    out = os.path.join(HERE, 'fonts', 'noto-serif-sc-600.woff2'); f.flavor = 'woff2'; f.save(out)
    cmap = TTFont(out).getBestCmap(); have = ''.join(sorted(c for c in need if ord(c) in cmap))
    open(os.path.join(HERE, 'fonts', 'noto-serif-sc-600.chars.txt'), 'w', encoding='utf-8').write(have)
    print('noto-serif-sc-600.woff2', os.path.getsize(out) // 1024, 'KB,', len(have), 'characters;', 'missing in source:', ''.join(sorted(need - set(have))) or 'none')
if __name__ == '__main__':
    main()
