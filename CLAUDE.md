# SENORA master plan — notes for Claude

This repository holds Roei's business plan for **SENORA** ("Handmade Soap & Bath"): a Lush/Laline-style soap and bath brand selling from a forest-themed mall kiosk (about 20–30 m², with cold mist) in **Chongqing first, then Chengdu**, China. The plan was built in a claude.ai chat and moved here so work can continue in Claude Code.

- Live page (GitHub Pages, `main` branch, root): https://roeiglamdev.github.io/SENORA/
- PDF: `SENORA_Master_Plan.pdf` (A4 landscape, 24 pages)
- The root (`index.html`, `img/`, PDF) is the **published output**. Edit the source in `source/`, then rebuild.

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

- Chapter 9 dates (Guangdong trip 11–15 Jan 2027) and the Chongqing mall shortlist (MixC, Times Paradise Walk, The Ring, Raffles City, IFS) are suggestions; Roei hasn't confirmed them.

- Chinese brand name: 森诺拉 or keep 森泡泡? Trademark search still needed (SENORA conflicts exist in class 3 in India and for US wine).
- "Wholesale" price is assumed to mean the factory price, not a B2B resale price.
- The CNY board shows rabbit/snake; 2028 is the Year of the Monkey (already swapped in the model).
- Kids' products must not look like food or say "edible / food grade" on labels (China kids' cosmetics rules).

## Publishing note

GitHub Pages on a free account needs the repo to be **public**, which makes the whole plan (costs, margins, supplier contacts) visible to anyone. Settings → Pages: deploy from branch `main`, folder `/ (root)`.
