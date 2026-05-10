#!/usr/bin/env bash
set -e
D2="${D2:-/tmp/d2-install/bin/d2}"
cd "$(dirname "$0")"
for src in *.d2; do
  out="${src%.d2}.svg"
  "$D2" --theme=0 --layout=dagre --pad=24 "$src" "$out"
  echo "✓ $src → $out"
done
echo "Re-paste SVG content into index.html if sources changed."
