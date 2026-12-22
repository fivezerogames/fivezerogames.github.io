#!/bin/bash
# Renders the YouTube channel art into out/. Needs Node with Playwright and the Inter fonts;
# the thumbnail also needs a collect-the-squares clone beside this repo for its pixel font.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p out
node ../render.js banner.html out/youtube-banner-2560x1440.png 2560 1440
node ../render.js avatar.html out/youtube-profile-1024.png 1024 1024
ALPHA=1 node ../render.js watermark.html out/youtube-watermark-600.png 600 600
node ../render.js end-screen.html out/youtube-end-screen-1920x1080.png 1920 1080
node ../render.js 'end-screen.html?solo' out/youtube-end-screen-subscribe-only-1920x1080.png 1920 1080
SCALE=3 node ../render.js thumb-collect-the-squares.html out/youtube-thumbnail-collect-the-squares-3840x2160.png 1280 720
