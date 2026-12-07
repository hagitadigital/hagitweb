# CHASEN° · "תקשיבו לשנייה הראשונה." — render notes

- `CHASEN-listen-9x16.mp4` (1080×1920, 18.6s) · `CHASEN-listen-4x5.mp4` (1080×1350, feed).
- Opener 0–3.6s: Seedance 2.5 shot (Higgsfield job `2f3a7991-3974-4470-911f-d053be2c5d2a`), used from 1.5s so the whisk sound lands at 0.85s; the sound bars under the hook start with it.
- Rest is built from `chasen/` assets: films 02-chasen / 01-poudre / 03-verre as sequences, glass cut-outs keyed from `chasen/img/glass_*.webp`.
- Rebuild: `cd src && python3 gen.py && node render.js reel.html 18.6 silent.mp4` (render.js = skill renderer + a 60ms settle per frame against half-rasterised image layers).
- Audio: opener audio 1.5–5.04s + two crossfaded loops of its whisking (2.4–5.04s), +16dB, limiter, fade out 5.6–7.4s; silent after (room for an Instagram track).
