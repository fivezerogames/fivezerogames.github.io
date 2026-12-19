#!/bin/bash
# Renders the website's share/header images (1200x630) from brand/headers/*.html
# into assets/og/. Needs Node with Playwright, and Inter installed or at the Linux path in _style.css.
set -euo pipefail
cd "$(dirname "$0")"
for f in headers/*.html; do
  name=$(basename "$f" .html)
  node render.js "$f" "../assets/og/$name.png" 1200 630
  echo "assets/og/$name.png"
done
