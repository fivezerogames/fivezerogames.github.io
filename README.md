# fivezerogames.com

Source for the FiveZero Games website, built with GitHub Pages (Jekyll).

- `index.md`: studio home page
- `dice-tray/`: Dice Tray support page and privacy policy
- `collect-the-squares/`: Collect The Squares support page (with account deletion) and privacy policy
- `whats-the-score/`: What's the Score support page and privacy policy
- `do-this-next/`: Do This Next support page and privacy policy (the app's code is in the `chores` repo)
- `gohan/`: Gohan support page and privacy policy (the app's Help links to the policy, so keep the address)
- `jikan/`: Jikan support page and privacy policy. Keep the credits line
- `frogito/`: Frogito "coming soon" page and privacy policy
- `_layouts/default.html`: the one layout. App pages set `app_name`, `icon` and `app_home` in their front matter; `app_home` drives the Support and Privacy policy links under the app's name. The footer is the same on every page
- `_includes/social-links.html`: the footer's social icons. Their addresses are under `social` in `_config.yml`; a blank one is not shown
- `sitemap.xml` and `robots.txt`: made by the `jekyll-sitemap` plugin on every build, so new pages are added on their own. Put `sitemap: false` in a page's front matter to leave it out
- `CNAME`: custom domain
