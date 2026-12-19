"""FiveZero Games logo kit.

Writes outlined SVGs (no font needed to open them) and PNG renders into brand/.
The mark is a bold white "5" inside a green ring: five, zero.

    pip install fonttools
    python3 brand/make_brand.py          # SVGs + PNGs (PNGs need Node + Playwright)

Colors match the website: background #07090c, text #ecedee, green #4ddb7a.
"""
import os
import subprocess
import sys

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = "/usr/share/fonts/opentype/inter/"  # Inter (SIL Open Font License)
BLACK = FONTS + "InterDisplay-Black.otf"
SEMI = FONTS + "InterDisplay-SemiBold.otf"

BG = "#07090c"
TEXT = "#ecedee"
GREEN = "#4ddb7a"
MUTED = "#9aa0a6"

_fonts = {}


def font(path):
    if path not in _fonts:
        _fonts[path] = TTFont(path)
    return _fonts[path]


def text_path(text, path, size, x, baseline, tracking=0.0):
    """Outline `text` with its left edge at x. Returns (svg path data, advance width)."""
    f = font(path)
    gs = f.getGlyphSet()
    cmap = f.getBestCmap()
    upm = f["head"].unitsPerEm
    s = size / upm
    pen = SVGPathPen(gs)
    cx = x
    for i, ch in enumerate(text):
        name = cmap[ord(ch)]
        tp = TransformPen(pen, (s, 0, 0, -s, cx, baseline))
        gs[name].draw(tp)
        cx += gs[name].width * s + (tracking * size if i < len(text) - 1 else 0)
    return pen.getCommands(), cx - x


def cap_height(path, size):
    f = font(path)
    return f["OS/2"].sCapHeight / f["head"].unitsPerEm * size


def mark(cx, cy, r, ring=GREEN, five=TEXT):
    """The 5-in-a-ring mark centered at (cx, cy) with outer radius r."""
    stroke = r * 0.24
    size = r * 1.43
    _, w = text_path("5", BLACK, size, 0, 0)
    d, _ = text_path("5", BLACK, size, cx - w / 2, cy + cap_height(BLACK, size) / 2)
    return (f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r - stroke / 2:.2f}" fill="none" '
            f'stroke="{ring}" stroke-width="{stroke:.2f}"/>'
            f'<path d="{d}" fill="{five}"/>')


def wordmark(x, baseline, size, five=TEXT, zero=GREEN):
    d1, w1 = text_path("FIVE", BLACK, size, x, baseline, 0.01)
    d2, w2 = text_path("ZERO", BLACK, size, x + w1 + size * 0.01, baseline, 0.01)
    return f'<path d="{d1}" fill="{five}"/><path d="{d2}" fill="{zero}"/>', w1 + w2 + size * 0.01


def games(cx, baseline, size, color=MUTED):
    track = 0.55
    _, w = text_path("GAMES", SEMI, size, 0, 0, track)
    d, _ = text_path("GAMES", SEMI, size, cx - w / 2, baseline, track)
    return f'<path d="{d}" fill="{color}"/>'


def svg(w, h, body, bg=None):
    rect = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}">{rect}{body}</svg>\n')


def stacked_body(cx, top, width, five=TEXT, zero=GREEN, muted=MUTED, ring=GREEN):
    """Mark above FIVEZERO above GAMES, centered on cx, `width` wide. Returns (body, height)."""
    wm_size = width / 5.05
    _, wm_w = wordmark(0, 0, wm_size)
    r = width * 0.30
    body = mark(cx, top + r, r, ring, five)
    base = top + 2 * r + width * 0.10 + cap_height(BLACK, wm_size)
    wm, _ = wordmark(cx - wm_w / 2, base, wm_size, five, zero)
    g_size = wm_size * 0.33
    g_base = base + wm_size * 0.62
    body += wm + games(cx, g_base, g_size, muted)
    return body, g_base - top


def write(name, content):
    with open(os.path.join(HERE, name), "w") as fh:
        fh.write(content)
    return os.path.join(HERE, name)


def main():
    out = {}
    # Mark alone, transparent, and as a square avatar on the dark background.
    out["fivezero-mark.svg"] = svg(1024, 1024, mark(512, 512, 470))
    out["fivezero-avatar.svg"] = svg(1024, 1024, mark(512, 512, 330), bg=BG)
    out["fivezero-mark-on-green.svg"] = svg(1024, 1024, mark(512, 512, 330, ring=BG, five=BG), bg=GREEN)
    # Wordmark alone.
    size = 200
    wm, w = wordmark(20, 20 + cap_height(BLACK, size), size)
    out["fivezero-wordmark.svg"] = svg(int(w + 40), int(cap_height(BLACK, size) + 40), wm)
    # Stacked lockup (mark + FIVEZERO + GAMES), transparent.
    body, h = stacked_body(500, 40, 1000 - 2 * 180)
    out["fivezero-lockup-stacked.svg"] = svg(1000, int(h + 80), body)
    # Horizontal lockup: mark left, wordmark + GAMES right.
    r = 120
    wm_size = 150
    wm, w = wordmark(2 * r + 60 + 20, 0, wm_size)
    ch = cap_height(BLACK, wm_size)
    base = 20 + r + ch / 2 - 22
    wm, w = wordmark(20 + 2 * r + 60, base, wm_size)
    _, gw = text_path("GAMES", SEMI, wm_size * 0.33, 0, 0, 0.55)
    g = games(20 + 2 * r + 60 + gw / 2, base + wm_size * 0.55, wm_size * 0.33)
    out["fivezero-lockup-horizontal.svg"] = svg(int(20 + 2 * r + 60 + w + 30), 2 * r + 40, mark(20 + r, 20 + r, r) + wm + g)
    # Splash: square, transparent, lockup in the middle ~62% of the width.
    # Apps put it on BG (#07090c); Godot and iOS fit it to the screen width.
    body, h = stacked_body(1024, 0, 1270)
    out["fivezero-splash-2048.svg"] = svg(2048, 2048, f'<g transform="translate(0,{(2048 - h) / 2:.1f})">{body}</g>')
    for name, content in out.items():
        write(name, content)
    print("SVGs written:", ", ".join(out))

    pngs = [
        ("fivezero-mark.svg", "fivezero-mark-1024.png", 1024, 1024, True),
        ("fivezero-avatar.svg", "fivezero-avatar-1024.png", 1024, 1024, False),
        ("fivezero-mark-on-green.svg", "fivezero-mark-on-green-1024.png", 1024, 1024, False),
        ("fivezero-lockup-stacked.svg", "fivezero-lockup-stacked.png", None, None, True),
        ("fivezero-lockup-horizontal.svg", "fivezero-lockup-horizontal.png", None, None, True),
        ("fivezero-splash-2048.svg", "fivezero-splash-2048.png", 2048, 2048, True),
    ]
    render = os.path.join(HERE, "render.js")
    for src, dst, w, h, alpha in pngs:
        args = ["node", render, os.path.join(HERE, src), os.path.join(HERE, dst)]
        args += [str(w), str(h)] if w else []
        env = dict(os.environ, ALPHA="1" if alpha else "0")
        subprocess.run(args, check=True, env=env)
    print("PNGs written")


if __name__ == "__main__":
    sys.exit(main())
