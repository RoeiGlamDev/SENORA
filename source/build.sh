#!/usr/bin/env bash
# Rebuild the SENORA site and PDF, then copy them to the repo root (served by GitHub Pages).
set -e
cd "$(dirname "$0")"
mkdir -p site3/img
cp -rn ../img/. site3/img/            # start from the published images (re-crop only if boards change)
[ -d node_modules ] || npm install --silent
python3 senora_model.py               # -> model3.json (all numbers)
python3 build3.py                     # -> site3/index.html (screen) + site3/print.html (PDF)
python3 pdf3.py                       # -> SENORA_Master_Plan_v3.pdf (needs Playwright + Chrome)
python3 shop/build_shop.py            # -> ../shop/ (the customer site; prices from model3.json)
cp site3/index.html ../index.html
cp -r site3/img/. ../img/
cp SENORA_Master_Plan_v3.pdf ../SENORA_Master_Plan.pdf
echo "Built. Commit and push the repo root to update https://roeiglamdev.github.io/SENORA/"
