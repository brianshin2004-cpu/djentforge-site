# DjentForge — free djent amp sim plugin for Mac (VST3 / AU)

**DjentForge** is a guitar amp sim plugin built for djent and modern metal tones: a noise gate with key filter, boost and overdrive pedals, three amp engines with 2–5 preamp stages, a cab model fitted to a measured V30 4x12, a dual IR loader with automatic phase alignment, and FX. It runs as AU, VST3 and a standalone app on macOS 11+ (Apple Silicon and Intel). It is signed and notarized by Apple.

- **Website, sound demos and download:** https://brianshin2004-cpu.github.io/djentforge-site/
- **Korean page:** https://brianshin2004-cpu.github.io/djentforge-site/ko/
- **Beta:** free through December 27, 2026. Everyone who sends feedback during the beta gets a permanent full-version license.

This repository holds the static website only. The plugin itself is written from scratch (DSP to UI, no third-party libraries) by a solo developer.

Site maintenance: after editing `index.html`, run `python3 scripts/build-ko.py` to regenerate `ko/index.html`, and bump the `?v=` on the CSS/JS links.
