# FiveZero Games brand kit

The mark is a bold white **5** inside a green ring: five, zero. Colors match the website.

| Color | Hex | Use |
|---|---|---|
| Night | `#07090c` | Backgrounds, splash screens |
| Text | `#ecedee` | The 5, "FIVE" |
| Green | `#4ddb7a` | The ring, "ZERO" |
| Muted | `#9aa0a6` | "GAMES" |

| File | What it is |
|---|---|
| `fivezero-mark.svg`, `-1024.png` | Mark alone, transparent |
| `fivezero-avatar.svg`, `-1024.png` | Mark on Night, square: GitHub org, social profiles |
| `fivezero-mark-on-green.svg`, `-1024.png` | Night mark on Green |
| `fivezero-wordmark.svg` | FIVEZERO alone |
| `fivezero-lockup-horizontal.svg/.png` | Mark + FIVEZERO GAMES, side by side |
| `fivezero-lockup-stacked.svg/.png` | Mark over FIVEZERO GAMES |
| `fivezero-splash-2048.svg/.png` | Stacked lockup centered on a transparent square: app splash screens on Night |

The SVGs are outlined (no font needed). The type is Inter Display (SIL Open Font License).

Remake everything with `python3 brand/make_brand.py` (needs `pip install fonttools`, plus Node with Playwright for the PNGs).
`brand/make_headers.sh` renders the website's share images in `assets/og/` from `brand/headers/*.html`.
Gohan's (`assets/og/gohan.png`) comes from its own repo: `node design/store/make_store_art.js art`.

Where the splash is used:
- Dice Tray: `assets/branding/fivezero-splash.png` (Godot boot splash, also the iOS launch screen)
- REF: `RefPhone/Assets.xcassets/LaunchLogo.imageset` (iPhone launch screen)

`youtube/` holds the YouTube channel art; see its README.
