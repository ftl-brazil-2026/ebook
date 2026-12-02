#!/usr/bin/env bash
# Full bilingual build: Portuguese site into _site/, English site into _site/en/.
# Order matters: a full render of the root project cleans _site/ (including _site/en/).
set -euo pipefail
cd "$(dirname "$0")/../.."
quarto render "$@"          # PT (root project; en/ is excluded in _quarto.yml)
quarto render en "$@"       # EN into en/_site (pre-render runs scripts/i18n/build_en.py sync)
rm -rf _site/en
cp -R en/_site _site/en
echo "Done: _site/ (PT) and _site/en/ (EN)"
