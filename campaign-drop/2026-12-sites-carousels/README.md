# 2026-12 · Sites carousels (feed, 1080×1350)

Two organic carousels for websites and landing pages. Captions live in brandos, not here.

- `a-hero-lab/` · 8 slides. Hook: "אתם רואים אתר. אני רואה עשרות החלטות". Phone heroes from `/websites/hero-lab/`
  (No.02 מאזן, No.03 תור., No.01 סנפיר, No.05 ירוק בבית, No.06 טרי.), CTA to the Hero Lab page.
- `b-sites/` · 7 slides. Hook: "אתם משקיעים בלמשוך אנשים לאתר. מה קורה כשהם כבר מגיעים אליו?".
  Mirrors `/sites/`: 5 seconds, the patisserie before/after, three decisions, three tracks (no prices), CTA with Hagit.
  The 12.12 offer is left out on purpose.

Render: serve the repo root (`python3 -m http.server 8765`), then for each `src/*.html` screenshot every `.slide`
at 1080×1350, deviceScaleFactor 1, after `document.fonts.ready`.
Phone shots in `src/assets/h0*-ph.png` are `figure.ph` from the Hero Lab page at 3×, after the third color lands,
with the square corners made transparent.
