# CHASEN° · "תקשיבו לשנייה הראשונה." — render notes

- `CHASEN-screens-9x16.mp4` (1080×1920, 22.5s) · `CHASEN-screens-4x5.mp4` (1080×1350, feed).
  The first cut (18.6s, powder + La Carte instead of the screens) is in git history as `CHASEN-listen-*.mp4`.
- 0–3.6 opener: Seedance 2.5 shot (Higgsfield job `2f3a7991-3974-4470-911f-d053be2c5d2a`), used from 1.5s so the whisk sound lands at 0.85s.
- 3.6–6.4 site film 02-chasen relit · 6.4–12.1 phone with a live recording of the site's Atelier (`a/scr`, recorded with Playwright at 390×844@2x, animations slowed ×4, resampled to 30fps) · 12.1–16.6 ring of six touchpoint screens (`chasen/assets/touchpoints`) with the site's code chips · 16.6–18.6 flavour pattern (glass cut-outs keyed from `chasen/img/glass_*.webp`) · 18.6–19.9 promise card · 19.9–22.5 studio outro (card shrinks into the window, crop marks, answer + "אבחון פער המותג").
- Rebuild: `cd src && python3 gen.py && node render.js reel.html 22.5 silent.mp4` (render.js = skill renderer + a 60ms settle per frame against half-rasterised image layers).
- Audio: opener audio 1.5–5.04s + two crossfaded loops of its whisking, +16dB, limiter, fade out 5.4–7.0s; silent after (room for an Instagram track).
- **Version B** (`CHASEN-screens-B-*.mp4`, 19.2s, `src/gen_b.py` → `reel_b.html`): opener used from 2.33s so the whisk sound is on frame 0, phone lands in 0.55s and the screen recording starts at its first click, scenes ~1.5s shorter. Audio from 2.33s, fade out 4.6–6.0s.
- Virality Predictor (first 15.9s, max 16s): A — overall 58 · hook 49 · sustain 87 · viral 58; engagement peaks at 0s and dips from 6s (phone entrance).
- Virality Predictor B: overall 59 · hook 49 · sustain 88 · viral 58; same 0s peak, dip from ~6s is flatter (0.51 vs 0.49) and rises to 0.54 on the colour pattern. No credits charged for either analysis.

## Version C — the little Hagit + copper line and ball + music (19.2s)
- `CHASEN-screens-C-9x16.mp4`, `CHASEN-screens-C-4x5.mp4` (frame45.sh). Source: `src/gen_c.py` → `src/reel_c.html` (B's timeline plus an overlay layer at absolute times).
- 2.85–5.25 the line draws under the whisk, the ball rolls to centre, she jumps in and balances on the ball; 5.05 the ball opens a copper portal into the phone. The S2 caption moved to the top.
- 5.85–9.7 she drops onto the phone and sits on its top edge. 13.6–15.4 a line along the ink band; she leaps across the flavours with the ball. Outro: the ball rolls along the window top and she sits on its corner, waving.
- Cut-outs: rembg `u2net_human_seg` (alpha matting) from her own studio photos, in `src/a/me/` — gitignored, never committed. Without them the overlay renders empty.
- Audio: whisk sound from the opener (audioB) full for 1.3s, then down to 30%; the SITES-HAGIT 120 BPM music (`campaign-drop/2026-11-hagit-worlds/src/music.mp3`, branch ccr-819d20a7-ck4c3h) enters at 1.0s, fade out 18.0–19.2.
- Labels "עולם קונספט · Brand Worlds Studio" on the opener and "CHASEN° · עולם קונספט 22" on the outro.
- Rebuild: `cd src && python3 gen_c.py && node render.js reel_c.html 19.2 silent.mp4`, then mux audio.

## Virality, version C (2026-12-12)
- Overall 47, hook 33, brain engagement 39 (B: 59 / 49 / 55). Same opening picture as B; the difference is the music under the opener, the overlays, or run-to-run variance.
