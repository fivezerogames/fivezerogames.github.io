# YouTube channel art

`./make.sh` renders everything into `out/`. Sizes are from YouTube Help (checked Dec 2026).

| File in `out/` | Where it goes in YouTube Studio | Limit |
|---|---|---|
| `youtube-banner-2560x1440.png` | Customization > Profile > Banner image | 6 MB |
| `youtube-profile-1024.png` | Customization > Profile > Picture | 15 MB |
| `youtube-watermark-600.png` | Customization > Profile > Video watermark | 1 MB |
| `youtube-thumbnail-collect-the-squares-3840x2160.png` | The video's Details > Thumbnail (needs a verified account) | 50 MB |
| `youtube-end-screen-1920x1080.png` | Edit into the last 5 to 20 seconds of a video, then place the subscribe and video elements on it in Studio | |
| `youtube-end-screen-subscribe-only-1920x1080.png` | Same, while there is no second video to link to | |

The banner is cropped per device: TV shows all of it, desktop the middle 2560x423, phones about the
middle 1546x423. Keep words inside that last box (x 507 to 2053, y 509 to 931).

The banner's dice (`art/`) are renders of Dice Tray's real die model, made with `tools/app_store_creative` in the dice repo.
