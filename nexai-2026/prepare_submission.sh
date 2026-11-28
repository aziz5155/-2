#!/usr/bin/env bash
# Prepare the final NEXAI 2026 entry: crop to 5:7 portrait, size for 50x70 cm at 300 dpi,
# convert to sRGB JPG, and confirm the file is at least 5 MB.
# Usage: ./prepare_submission.sh <input image> [output.jpg] [crop gravity: center|north|south|east|west]
# Upscale with the generator's own AI upscaler first; this script only does a final Lanczos resize.
set -euo pipefail
in="${1:?input image required}"; out="${2:-submission.jpg}"; grav="${3:-center}"
W=5906; H=8268; MIN=$((5*1024*1024))
read -r w h < <(identify -format "%w %h\n" "${in}[0]")
if (( w * 7 > h * 5 )); then cw=$(( h * 5 / 7 )); ch=$h; else cw=$w; ch=$(( w * 7 / 5 )); fi
scale=$(awk -v a="$W" -v b="$cw" 'BEGIN{printf "%.2f", a/b}')
echo "Input ${w}x${h} -> crop ${cw}x${ch} (${grav}) -> ${W}x${H}, resize factor x${scale}"
awk -v s="$scale" 'BEGIN{exit !(s>1.6)}' && echo "WARNING: resize factor above 1.6. Upscale with an AI upscaler before this step for better detail."
for q in 95 97 100; do
  convert "${in}[0]" -auto-orient -gravity "$grav" -crop "${cw}x${ch}+0+0" +repage \
    -colorspace sRGB -filter Lanczos -resize "${W}x${H}!" \
    -units PixelsPerInch -density 300 -sampling-factor 4:4:4 -quality "$q" "$out"
  size=$(stat -c%s "$out")
  (( size >= MIN )) && break
done
echo "Output: $out  $(identify -format '%wx%h px, %[colorspace], %x x %y dpi' "$out")  $(awk -v s="$size" 'BEGIN{printf "%.1f MB", s/1048576}')"
(( size >= MIN )) && echo "OK: at least 5 MB" || { echo "FAIL: under 5 MB"; exit 1; }
