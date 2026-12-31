#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p out
SCALE=2 node ../render.js cover.html out/linkedin-cover-4200x700.png 2100 350
