# DjentForge — free djent amp sim plugin for Mac (VST3 / AU)

**DjentForge** is a guitar amp sim plugin built for djent and modern metal tones: a noise gate with key filter, boost and overdrive pedals, three amp engines with 2–5 preamp stages, a cab model fitted to a measured V30 4x12, a dual IR loader with automatic phase alignment, and FX. It runs as AU, VST3 and a standalone app on macOS 11+ (Apple Silicon and Intel). It is signed and notarized by Apple.

- **Website, sound demos and download:** https://brianshin2004-cpu.github.io/djentforge-site/
- **Korean page:** https://brianshin2004-cpu.github.io/djentforge-site/ko/
- **Beta:** free through December 27, 2026. Everyone who sends feedback during the beta gets a permanent full-version license.

This repository holds the static website only.

Site maintenance: the home page is written once, in both languages, in `home.src.html`. Do not edit `index.html` or `ko/index.html` by hand. After editing `home.src.html`, run `python3 scripts/build-home.py`: it writes `index.html` (English only) and `ko/index.html` (Korean only), so search engines see two different pages instead of two copies. Bump the `?v=` on the CSS/JS links when those files change.

`home.src.html` carries `<meta name="robots" content="noindex">` so the source itself never shows up in search; the build removes that line from the published pages.
