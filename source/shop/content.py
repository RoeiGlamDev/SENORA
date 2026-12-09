"""What a visitor reads on a product page before buying: what the thing is, how to use it, what to know.
Nothing here is a measured fact about one product (no weights, scents or ingredient lists: Roei has not fixed those yet).
It is general, true-of-the-kind guidance, joined to each product's own line from catalog.py."""

# kind -> (what it is: English, Chinese)
ABOUT = {
 'bomb': ('A bath bomb is a pressed ball that fizzes when it meets warm water. It melts away in a few minutes and leaves the bath coloured and scented.',
          '泡澡球是压制成型的沐浴球，遇到温水就会嘶嘶起泡，几分钟后完全化开，让一缸水带上颜色和香气。'),
 'bar':  ('A bubble bar is solid bubble bath. You break off a piece, hold it under the running tap, and the water fills with foam.',
          '泡泡棒是固体的泡泡浴。掰下一块放在水龙头下冲，一缸水就会堆满泡沫。'),
 'soap': ('Every SENORA soap is shaped, poured or cut by hand, so no two look exactly the same. Small differences in colour and detail are part of it.',
          'SENORA的每一块皂都是手工塑形、浇注或切割的，所以没有两块完全一样。颜色和细节上的小差别，正是手工的痕迹。'),
 'care': ('Body care made to go with a bath: for after the water, when skin is warm and clean.',
          '为泡澡之后准备的身体护理：皮肤温热又干净的时候，正好用它。'),
 'tool': ('A simple bath tool in natural materials. It does one job and it lasts if you let it dry between uses.',
          '用天然材料做的简单沐浴用具。只做一件事，每次用完晾干，就能用很久。'),
 'toy':  ('A small collectible figure of Lulu, our fawn. It is not a bath product: keep it dry and give it a shelf.',
          '我们的小鹿鹿鹿的收藏公仔。它不是沐浴用品：请保持干燥，给它留一格架子。'),
}

# kind -> three steps (English, Chinese)
HOW = {
 'bomb': [('Fill the bath with warm water.', '放一缸温水。'),
          ('Drop the bath bomb in and watch it fizz.', '把泡澡球放进去，看它嘶嘶起泡。'),
          ('Step in once it has melted. Rinse the bath afterwards.', '等它化开再进去泡。泡完把浴缸冲一下。')],
 'bar':  [('Start the tap running.', '打开水龙头。'),
          ('Crumble a piece under the stream.', '掰下一块，放在水流下搓碎。'),
          ('Swirl the water to build the foam. Keep the rest dry for next time.', '搅一搅水，泡沫会更多。剩下的保持干燥，下次再用。')],
 'soap': [('Wet your hands or a cloth.', '打湿双手或毛巾。'),
          ('Rub the soap to work up a lather.', '搓出泡沫。'),
          ('Rinse, then stand the soap on a draining dish so it dries.', '冲洗干净，把皂放在沥水的皂托上晾干。')],
 'toy':  [('Open the blind box.', '打开盲盒。'),
          ('See which of the four seasons you got.', '看看是春夏秋冬哪一只。'),
          ('Keep it dry, away from the bath.', '放在远离浴缸的干燥处。')],
}
# single products with their own steps
HOW_ONE = {
 'scrub': [('Wet your skin in the bath or shower.', '在浴缸或淋浴中打湿皮肤。'),
           ('Massage a small amount in circles.', '取少量，打圈按摩。'),
           ('Rinse well. Close the lid tightly.', '冲洗干净，盖紧罐盖。')],
 'lotion': [('Dry off after your bath.', '泡完澡，擦干身体。'),
            ('Press out a little lotion.', '按出少量身体乳。'),
            ('Smooth it over your skin until it sinks in.', '在皮肤上抹开，直到吸收。')],
 'handcream': [('Squeeze out a pea-sized dot.', '挤出黄豆大小。'),
               ('Rub it into both hands, between the fingers too.', '搓满双手，连指缝也照顾到。'),
               ('Repeat whenever your hands feel dry.', '手干的时候，随时再来一次。')],
 'loofah': [('Wet the loofah until it softens.', '把丝瓜络打湿，等它变软。'),
            ('Add soap and pull it across your back by the handles.', '抹上香皂，握住两端手柄搓背。'),
            ('Rinse and hang it up to dry.', '冲洗干净，挂起来晾干。')],
 'brush': [('Wet the bristles and add soap.', '打湿鬃毛，抹上香皂。'),
           ('Brush your back with long, gentle strokes.', '用长而轻的动作刷背。'),
           ('Rinse and hang the brush to dry.', '冲洗干净，挂起来晾干。')],
 'mitt': [('Soak in warm water for a few minutes first.', '先在温水里泡几分钟。'),
          ('Slip on the mitt and rub in long strokes.', '戴上搓澡巾，顺着一个方向搓。'),
          ('Rinse the mitt and let it dry.', '把搓澡巾冲干净，晾干。')],
 'puff': [('Wet the puff.', '把沐浴球打湿。'),
          ('Add soap or shower gel and squeeze to make foam.', '加上香皂或沐浴露，捏一捏打出泡沫。'),
          ('Rinse and hang it up by its loop.', '冲洗干净，挂起来晾干。')],
 'soapdish': [('Stand the dish by the basin or bath.', '把皂托放在洗手台或浴缸边。'),
              ('Rest your soap on the slats after each use.', '每次用完，把皂放在木条上。'),
              ('Rinse the dish now and then and let it dry.', '时不时冲洗一下皂托，再晾干。')],
 'sisal': [('Drop your soap or leftover pieces into the bag.', '把香皂或用剩的小皂块放进袋子。'),
           ('Pull the string, wet the bag and rub.', '拉紧抽绳，打湿后直接搓。'),
           ('Hang it up so soap and bag both dry.', '挂起来，让皂和袋子一起晾干。')],
}

# things to know, by kind (English, Chinese)
KNOW = {
 'bomb': [('Keep it dry until bath time: moisture starts the fizz early.', '用之前请保持干燥，受潮会提前起泡。'),
          ('For the bath only. Keep away from eyes.', '仅供泡澡使用，避免接触眼睛。')],
 'bar':  [('One bar makes more than one bath. Store the rest dry.', '一块可以用不止一次。剩下的请干燥保存。'),
          ('For the bath only. Keep away from eyes.', '仅供泡澡使用，避免接触眼睛。')],
 'soap': [('A soap that dries between uses lasts much longer.', '每次用完晾干，皂会耐用得多。'),
          ('Keep away from eyes.', '避免接触眼睛。')],
 'care': [('For use on skin only. Stop using it if your skin reacts.', '仅限外用。如皮肤不适，请停止使用。')],
 'tool': [('Let it dry fully between uses.', '每次用完，请彻底晾干。')],
 'toy':  [('A collectible, not a toy for very young children.', '这是收藏品，不适合幼儿玩耍。')],
}
FLAG = {
 'food':   ('It looks good enough to eat. It is soap: please do not.', '看起来很好吃，但它是香皂，请不要吃。'),
 'figure': ('There is a small figure inside. Not for young children.', '里面有小摆件，请勿让幼儿使用。'),
 'candle': ('It only looks like a candle. There is no wick and nothing to light.', '只是长得像蜡烛，没有烛芯，不能点燃。'),
 'nopic':  ('The picture is still to come.', '图片稍后更新。'),
}

def how(key, kind):
    return HOW_ONE.get(key) or HOW.get(kind) or HOW['soap']
def know(kind, flags):
    return [FLAG[f] for f in flags if f in FLAG and f != 'nopic'] + KNOW.get(kind, [])
