#!/usr/bin/env bash
set -euo pipefail
[[ $# == 3 && -f "$1" && -f "$2" ]] || exit 2
cmd=convert
if command -v magick >/dev/null; then cmd=magick; fi
mkdir -- "$3"
for size in 16 32 48 180 192 512; do
  target="icon-$size.png"
  if [[ $size == 180 ]]; then target=apple-touch-icon.png; fi
  "$cmd" "$1" -resize "${size}x${size}" -background none -gravity center -extent "${size}x${size}" "$3/$target"
done
"$cmd" "$3"/icon-{16,32,48}.png "$3/favicon.ico"
"$cmd" "$2" -resize '1200x630^' -gravity center -extent 1200x630 "$3/og.png"
