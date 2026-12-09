# SENORA master plan — notes for Claude

This repository holds Roei's business plan for **SENORA** ("Handmade Soap & Bath"): a Lush/Laline-style soap and bath brand selling from a forest-themed mall kiosk (about 20–30 m², with cold mist) in **Chongqing first, then Chengdu**, China. The plan was built in a claude.ai chat and moved here so work can continue in Claude Code.

- Live page (GitHub Pages, `main` branch, root): https://roeiglamdev.github.io/SENORA/
- PDF: `SENORA_Master_Plan.pdf` (A4 landscape, 24 pages)
- The root (`index.html`, `img/`, PDF) is the **published output**. Edit the source in `source/`, then rebuild.
- Customer site: `shop/` (published at https://roeiglamdev.github.io/SENORA/shop/ once it is on `main`). Source in `source/shop/`. See "The shop site" below.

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

A customer-facing catalogue, separate from the plan: English and Chinese, US$ or RMB, all 52 pieces and 3 gift boxes with pictures and prices. It shows **sell prices only**, never costs. It is a catalogue, not a checkout: there is no cart.

```
cd source/shop && python3 build_shop.py     # or ../build.sh, which runs it too
```

| File | What it does |
|---|---|
| `build_shop.py` | Fills `template.html` and writes `shop/index.html`, `shop.css`, `shop.js`, `sky.js`, fonts. Prices come from `../model3.json` (retail). |
| `catalog.py` | Customer names and one-line descriptions in English and Chinese, collections, gift-box contents, kiosk hotspots. |
| `template.html`, `shop.css`, `shop.js` | Page, styles, behaviour. Text is written `[[English||中文]]`; prices `{{¥299}}`. Both languages are in the HTML and CSS shows one. |
| `sky.js` | The hero's cloud sea (WebGL, no libraries). Stills `shop/img/sky-*.{jpg,webp}` are the fallback. |
| `make_images.py`, `crops_shop.py` | Label-free product crops from the boards, 4× upscaled (Real-ESRGAN x4plus via `ncnn`; falls back to Lanczos). Rerun only if a board changes. |
| `make_kiosk.py` | Cuts the kiosk out of the mall render (also removes the Chanel / Dior / Loewe signs). |
| `make_brand.py`, `make_fonts.py`, `make_og.py` | Logo and wordmark files from Roei's logo; the Chinese display font subset (rerun after changing Chinese text); the share picture. |

Decisions made for the shop (keep unless Roei says otherwise):

- Language sets the currency (English → US$, 中文 → RMB) until the visitor picks a currency by hand.
- The logo is never redrawn: the footer uses the full lockup, the top bar uses the SENORA lettering cropped from it.
- No rounded cards, no zoom on hover, no uppercase tracked labels, no emoji. Corners are 2 px. One field colour per collection.
- Fonts are in `shop/fonts/` and nothing loads from another site, so the page works in China and sends visitors' data nowhere.
- Two pieces have no picture yet (Year of the Monkey Soap, Lucky Lulu Bath Bomb): they show a gold 猴 / 福 plate. Add `monkey` / `luckylulu` to `crops_shop.py` and drop the `nopic` flag in `catalog.py` when Roei has pictures.
- Design skills in `.claude/skills/` (Hallmark, Unslop, Hairline, Astryx) are pinned copies; see `.claude/skills/SOURCES.md`. The shop follows Hallmark and Unslop.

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

- The shop states "Opening in Chongqing on 20 May 2027", "Chengdu next" and "free blind-box Lulu at ¥299" from the plan. Roei should confirm these before the shop goes public. The mall is shown as "To be announced".

- Chapter 9 dates (Guangdong trip 11–15 Jan 2027) and the Chongqing mall shortlist (MixC, Times Paradise Walk, The Ring, Raffles City, IFS) are suggestions; Roei hasn't confirmed them.

- Chinese brand name: 森诺拉 or keep 森泡泡? Trademark search still needed (SENORA conflicts exist in class 3 in India and for US wine).
- "Wholesale" price is assumed to mean the factory price, not a B2B resale price.
- The CNY board shows rabbit/snake; 2028 is the Year of the Monkey (already swapped in the model).
- Kids' products must not look like food or say "edible / food grade" on labels (China kids' cosmetics rules).

## Publishing note

GitHub Pages on a free account needs the repo to be **public**, which makes the whole plan (costs, margins, supplier contacts) visible to anyone. Settings → Pages: deploy from branch `main`, folder `/ (root)`.
