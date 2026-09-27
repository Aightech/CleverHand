#!/usr/bin/env bash
# Build the CleverHand decks with Marp.
#   ./build.sh            dark "Bench" decks  -> <deck>.html, dist/<deck>.pdf
#   ./build.sh --light    also light "Datasheet" PDFs -> dist/<deck>-light.pdf
#   ./build.sh --assets   first regenerate theme assets, KiCad renders and images
# Needs node (npx fetches @marp-team/marp-cli), a Chromium for PDF, and for --assets
# kicad-cli, python3 with Pillow + numpy, and the hardware/software submodules.
set -euo pipefail
cd "$(dirname "$0")"

LIGHT=0
for a in "$@"; do
  case "$a" in
    --assets)
      python3 scripts/make_assets.py
      scripts/render_boards.sh
      python3 scripts/prep_images.py ;;
    --light) LIGHT=1 ;;
    *) echo "unknown option $a" >&2; exit 1 ;;
  esac
done

MARP=(npx -y @marp-team/marp-cli@4 --no-stdin --config-file .marprc.yml)
mkdir -p dist
for deck in overview technical business; do
  "${MARP[@]}" "$deck.md" -o "$deck.html"
  "${MARP[@]}" "$deck.md" --pdf -o "dist/$deck.pdf"
  if (( LIGHT )); then
    # temp copy next to the original so relative image paths still resolve
    sed -e 's/^theme: cleverhand$/theme: cleverhand-light/' -e 's/_cu-dark\.svg/_cu-light.svg/g' \
      "$deck.md" > ".$deck-light.md"
    "${MARP[@]}" ".$deck-light.md" --pdf -o "dist/$deck-light.pdf"
    rm -f ".$deck-light.md"
  fi
done
