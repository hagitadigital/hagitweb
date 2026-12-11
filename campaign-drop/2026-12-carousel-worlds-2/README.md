# Carousel 2 — "לחוות לפני שקונים" (Dec 2026)

Instagram carousel, 8 slides, each slide its own MP4 (1080×1350, 30fps, H.264).
01 cover (9s) · 02 SIGNÉ° · 03 ROSÉE° · 04 ENCORE° · 05 CHASEN° · 06 ÉTAGE° · 07 SOUFFLÉ° (11s each) · 08 CTA (9s).

`stories/` — 6 stories, 1080×1920, 16s each (hook card → live mobile moment → end card).

## Render notes
- Captures: `src/cap.js` with `stories/src/engine.js` (deterministic Playwright clock), `CAP=<world>:d|m`, written as JPEG frames to `caps/<world>-<d|m>/`.
  Desktop 1440×762, mobile 390×848, 11s. Site served from repo root on localhost:8765; GSAP 3.12.5 served locally.
- Slides: `python src/gen3.py` writes the slide HTML; `node src/compose.js <slide>.html <out>.mp4` composes the captures in.
- Stories: `WORLD=<world> node stories/src/engine.js stories/src/st2.js <out>.mp4` (360×640 @3x).
