# SENORA master plan — notes for Claude

This repository holds Roei's business plan for **SENORA** ("Handmade Soap & Bath"): a Lush/Laline-style soap and bath brand selling from a forest-themed mall kiosk (about 20–30 m², with cold mist) in **Chongqing first, then Chengdu**, China. The plan was built in a claude.ai chat and moved here so work can continue in Claude Code.

- Live page (GitHub Pages, `main` branch, root): https://roeiglamdev.github.io/SENORA/
- PDF: `SENORA_Master_Plan.pdf` (A4 landscape, 24 pages)
- The root (`index.html`, `img/`, PDF) is the **published output**. Edit the source in `source/`, then rebuild.
- Customer site: live at https://roeiglamdev.github.io/SENORA-WEB/ (its own repository, `RoeiGlamDev/SENORA-WEB`). Source in `source/shop/`, built copy in `shop/`. See "The shop site" below.

## How to rebuild and publish

```
cd source
./build.sh            # model -> HTML -> PDF, then copies the results to the repo root
git add -A && git commit -m "..." && git push
```

`build.sh` needs Python 3 with `pillow`, `pypdf`, `playwright`, plus Node/npm (installs the local fonts in `package.json`) and Chrome (`CHROME_PATH` env var, default `/usr/bin/google-chrome`).
In a Claude Code cloud session: `pip install --break-system-packages playwright==1.63.0` (same version as the preinstalled Node Playwright; don't run `playwright install`). `/usr/bin/google-chrome` already points at the preinstalled Chromium.

| File | What it does |
|---|---|
| `source/senora_model.py` | All numbers: every product (factory price, retail, MOQ, first order, filing, mold), gift boxes, launch budget, fixed costs, 3 sales scenarios, stage 2. Writes `model3.json`. |
| `source/build3.py` | Fills `template3.html` → `site3/index.html` (screen) and `site3/print.html` (PDF, local fonts, `<details>` opened). Product cards, suppliers, money, timeline, sources. |
| `source/sup_rank.py` | Chapter 5: the ranked supplier list (data + contact buttons + filter). |
| `source/money_v4.py` | Chapter 6: visual money section (KPI tiles, where-the-money-goes bar, 3 scenarios, running costs, stage 2, stock cards). |
| `source/start_now.py` | Chapter 9 "Start now": week-by-week list to Chinese New Year 2027, quote rules, one card per contact (products to quote, plan price vs walk-away price, Chinese + English message with copy buttons), Guangdong trip route. Product lists come from the model's `maker` field; contacts come from `sup_rank.py`. |
| `source/template3.html` | Page layout and all CSS (screen + `@media print`). |
| `source/pdf3.py` | Prints `print.html` with Playwright at `scale=0.87` (A4 landscape) and checks mobile width = 390 px. |
| `source/crops*.py`, `crop_gifts.py`, `crop_apple.py` | Cut product pictures out of Roei's design boards in `source/up/` into `img/p/*.jpg` (600×455, blurred letterbox). Only rerun if a board changes. |
| `source/up/` | Roei's original images: logo, 3 kiosk renders, 4 product boards (Forest, Christmas, CNY, add-ons), gift boxes, Peace Apple. |

## The shop site (`shop/`, source in `source/shop/`)

The customer site, separate from the plan: English and Chinese, US$ or RMB. It shows **sell prices only**, never costs.

- `index.html`: a journey of full-screen scenes. Hero (Roei's island picture), then one scene per collection where a few key pieces take turns on a podium, then gift boxes, Lulu, the kiosk. Clouds drift over every scene and roll in between scenes as you scroll.
- `c-<collection>.html`: every piece of one collection.
- `p-<piece>.html`: one page per piece (52 pieces + 3 gift boxes): what it is, how to use it, good to know, Add to cart, Buy now.
- Cart: kept in the visitor's browser. **There is no payment.** The order is sent by WhatsApp or WeChat. Put the numbers in `SITE` in `catalog.py` (empty now, so the site says "coming soon").

```
cd source/shop && python3 build_shop.py     # or ../build.sh, which runs it too
```

| File | What it does |
|---|---|
| `build_shop.py` | Writes every page, `data.js` (names and prices for the cart), and copies `shop.css`, `shop.js`, `clouds.js`, fonts. Prices come from `../model3.json` (retail). |
| `catalog.py` | Customer names and one-line descriptions (English + Chinese), collections (`COLLS`: scene, key pieces for the home page), podium position per scene (`SCENES`), gift-box contents, kiosk hotspots, `SITE` (WhatsApp / WeChat). |
| `content.py` | Product-page text by kind of product: about, how to use, good to know. |
| `shop.css`, `shop.js` | Styles and behaviour (scenes on scroll, cloud carousel, cart, chat bubbles, page changes behind a cloud veil). |
| `clouds.js` | The clouds (WebGL, no libraries): mist over every page, the hero sky, puffs, white-out between scenes. |
| `make_clean.py`, `labels.py` | Paint the wooden name plaques out of the boards (LaMa), so every product is whole. |
| `make_images.py`, `crops_shop.py` | Crop each product, upscale 4× (Real-ESRGAN via `ncnn`), cut it out of its background (`rembg`; `CUT` picks the model per piece, `TRIM` wipes stray bits). Writes `shop/img/p/` (photos) and `shop/img/cut/` (cut-outs). |
| `make_scenes.py` | Exports Roei's scene pictures (`source/up/scene_*.webp`) to `shop/img/scene-*.webp`. |
| `make_brand.py`, `make_fonts.py`, `make_og.py` | Logo and wordmark files from Roei's logo; the Chinese display font subset (rerun after changing Chinese text); the share picture. |

**Its own address.** The shop is live at **https://roeiglamdev.github.io/SENORA-WEB/**, from its own repository `RoeiGlamDev/SENORA-WEB`, so it never replaces the plan. That repository holds only the finished site (sell prices, no costs or suppliers). To update it: build, then `source/shop/publish_site.sh /path/to/senora-web` (pushes `main` and `gh-pages`; GitHub Pages serves `gh-pages`). The address is also set as `SITE['url']` in `catalog.py` for share pictures. In a cloud session attach the repository first (`add_repo`, push access); the Pages settings API is not reachable there, and a cloud session cannot create repositories.

The picture scripts only need rerunning when a board or scene changes. They need tools that are not in the repo: `torch` + `big-lama.pt` (`$SENORA_LAMA`), `ncnn` + the Real-ESRGAN x4plus model (`$SENORA_SR_MODELS`), `rembg`, and the full Noto Serif SC font (`$SENORA_FONT_SRC`).

Decisions made for the shop (keep unless Roei says otherwise):

- The look is **light: sky, clouds and nature**, after Roei's own hero mock-up (`source/up/scene_hero_mockup.webp`): white glass panels, pill buttons, Playfair Display italic headlines, leaf green text. He rejected the first dark-green flat version as "cheap".
- The home page shows only a few key pieces per collection (`keys` in `COLLS`). Every piece opens as a **full page**, never a popup.
- Scenes are Roei's pictures. Christmas reuses the valley with a winter tint, New Year reuses the arch mirrored with a warm tint, gift boxes reuse the lagoon, until he makes pictures for them.
- Language sets the currency (English → US$, 中文 → RMB) until the visitor picks a currency by hand.
- The logo is never redrawn: the hero and footer use the full lockup, the top bar the SENORA lettering cropped from it (both from his logo file, coloured green with a CSS mask).
- Fonts are in `shop/fonts/` and nothing loads from another site, so the page works in China and sends visitors' data nowhere.
- Product pages say only what we know. No weights, scents or ingredient lists yet: add them in `content.py` / `catalog.py` when the factories confirm.
- Two pieces have no picture yet (Year of the Monkey Soap, Lucky Lulu Bath Bomb): they show a gold 猴 / 福 plate. Add `monkey` / `luckylulu` to `crops_shop.py` and drop the `nopic` flag in `catalog.py` when Roei has pictures.
- Design skills in `.claude/skills/` (Hallmark, Unslop, Hairline, Astryx) are pinned copies; see `.claude/skills/SOURCES.md`. Where their rules (no rounded cards, no uppercase labels) clash with Roei's mock-up, his mock-up wins.

## Model assumptions (in `senora_model.py`)

USD/CNY 6.65 · VAT 13% (profit is after VAT) · delivery 5% of factory price · cosmetic filing ¥3,000 per SKU (bath bombs, bubble bars, scrubs, lotions, creams; plain soap needs none) · mold + filing spread over 2.5× the first order (year-round) or 2× (seasonal) · product cost 24% of net sales · fees 5.6% · fixed costs ¥70,800/month · base case ¥250k sales/month. Launch cash ≈ ¥1.04M ($157k), actually spent ≈ ¥783k, break-even ≈ ¥114k/month, payback ≈ 9 months. Trademarks: 4 marks × classes 3/21/28/35 = ¥12,000 (class 28 added for the Lulu figures). Walk-away factory price = the price at which a product's margin falls to 65% (`WALK_MARGIN`); if every product came in at it, break-even would be ≈ ¥135k.

## How Roei wants things (keep these)

- Plain, simple English; short text, no walls of text. He reads on screen and on his phone.
- **US$ next to every ¥ price**, everywhere.
- Say **"Your cost"** (factory price + delivery + packing + mold/filing share), never "landed cost". He sells in China from Chinese factories.
- Product cards: picture from his board, then 3 tiles **Your cost → Sell price → Profit**, a margin bar, and a first-order panel (Pay factory / Sells for / Profit).
- Suppliers: one list **ranked best match first**, with Website / WhatsApp / Call / Email buttons. Only real 3D/figurine-capable makers, no basic soap factories.
- Money: visual (tiles, bars, cards), not dense tables. Always show cost vs potential.
- Use his own images (logo, kiosk renders, boards). He makes new images himself in GPT/Gemini.
- Kiosk is his low design (versions 1 or 3 preferred). Mascot is **Lulu** the fawn (not "Popo").

## Open questions

- Shop: Roei will send the **WhatsApp and WeChat numbers** (then fill `SITE` in `catalog.py` and rebuild). No online payment yet: decide if orders stay on WhatsApp / WeChat or move to a WeChat mini-program or shop.
- The shop states "Opening in Chongqing on 20 May 2027", "Chengdu next" and "free blind-box Lulu at ¥299" from the plan. Roei should confirm these before the shop goes public. The mall is shown as "To be announced".
- Chapter 9 dates (Guangdong trip 11–15 Jan 2027) and the Chongqing mall shortlist (MixC, Times Paradise Walk, The Ring, Raffles City, IFS) are suggestions; Roei hasn't confirmed them.
- Chinese brand name: 森诺拉 or keep 森泡泡? Trademark search still needed (SENORA conflicts exist in class 3 in India and for US wine).
- "Wholesale" price is assumed to mean the factory price, not a B2B resale price.
- The CNY board shows rabbit/snake; 2028 is the Year of the Monkey (already swapped in the model).
- Kids' products must not look like food or say "edible / food grade" on labels (China kids' cosmetics rules).

## Publishing note

GitHub Pages on a free account needs the repo to be **public**, which makes the whole plan (costs, margins, supplier contacts) visible to anyone. Settings → Pages: deploy from branch `main`, folder `/ (root)`.
