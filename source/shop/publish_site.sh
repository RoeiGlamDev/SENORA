#!/usr/bin/env bash
# Put the finished shop (../../shop) into a checkout of the separate shop repository and push it.
#   ./publish_site.sh /path/to/senora-web
# The shop repository is RoeiGlamDev/SENORA-WEB, shown at https://roeiglamdev.github.io/SENORA-WEB/
# It holds only the finished site (sell prices, never costs or suppliers), so it can be public.
# GitHub Pages serves its gh-pages branch; main is kept the same.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"; src="$here/../../shop"; dst="${1:?give the folder of the shop repository checkout}"
[ -d "$dst/.git" ] || { echo "not a git checkout: $dst"; exit 1; }
[ -f "$src/index.html" ] || { echo "build the shop first: python3 build_shop.py"; exit 1; }
find "$dst" -mindepth 1 -maxdepth 1 ! -name .git ! -name README.md ! -name CNAME -exec rm -rf {} +
cp -R "$src"/. "$dst"/
touch "$dst/.nojekyll"          # GitHub Pages then serves the files as they are
cd "$dst"; git add -A
if git diff --cached --quiet; then echo "nothing new to publish"; exit 0; fi
git commit -q -m "${2:-Update the shop site}"
git push origin HEAD:refs/heads/main HEAD:refs/heads/gh-pages
