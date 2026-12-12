# UNERASED° · "מה היה המחק שלא הסכמת להחליף?" · render notes

- `UNERASED-screens-9x16.mp4` (1080×1920, 30fps, 19.2s) and `UNERASED-screens-4x5.mp4` (frame45.sh).
- Same engine as CHASEN° version C (`campaign-drop/2026-12-chasen/reel/src/gen_c.py`): `src/gen.py` → `src/reel.html`.
  Rebuild: `cd src && python3 gen.py && node render.js reel.html 19.2 silent.mp4`, then mux the audio.
- Scenes: 0–2.8 hook over the sketched desk (hero film frames 0–67), a pencil underline draws and is rubbed out ·
  2.8–5.4 the sketch gets its colour back (film frames 204–348) + "גדלנו. / הזיכרונות שלנו לא." · 5.4–9.9 the live site
  on a phone (Duo, then the Collection tabs 01→05; frame-by-frame Playwright capture at 390×844, DPR 540/390) ·
  9.9–13.6 ring of six touchpoints · 13.6–15.4 five scents (bottle + colour steps) · 15.4 promise card · 16.6 studio outro.
- Little Hagit + copper line and ball: S2 balance on the ball and portal into the phone, S3 sitting on the phone,
  S4 leap along the band line, outro on the window corner. Cut-outs in `src/a/me/` are gitignored (her own photos).
- Labels: "עולם קונספט · Brand Worlds Studio" on frame 0, "UNERASED° · עולם קונספט 19" on the outro (gallery No. 19).
- Audio: a synthesized eraser-on-paper sound for the first second (the Epidemic Sound file could not be downloaded:
  pdn.epidemicsound.com is not allowed in this environment), then the SITES-HAGIT 120 BPM music from 1.0s
  (`campaign-drop/2026-11-hagit-worlds/src/music.mp3`, branch ccr-819d20a7-ck4c3h), fade out 18.0–19.2.

## Virality Predictor (Higgsfield, 2026-12-12, first 15.9s, no credits charged)
- UNERASED: overall 43, hook 26, brain engagement 33. Curve starts low (0.27 at 0s: pale sketch on cream) and climbs with colour, peak at 12–14s (the colour steps).
- Same run, CHASEN° C: overall 47, hook 33 (B scored 59 / hook 49 on 2026-12-07 with the same first 2.75s of picture).

## Version B · new opening (2026-12-12)
- `UNERASED-screens-B-9x16.mp4`, `UNERASED-screens-B-4x5.mp4`. Source `src/gen_b.py` → `src/reel_b.html`.
- Frame 0 is the film's half-sketch / half-colour moment (frames 270–300, slow push-in): her face and the pink eraser on top,
  the hook on a cream band at the bottom in dark ink with "המחק" in rose, labels under it.
- S2 now goes back to the desk: the eraser moves and the satin ribbon sweeps the sketch (film frames 40–156). The rest is as in A.
- Virality, B: overall 44, hook 27 (A: 43 / 26). Test copy of B with the eraser sound only (no music): 43, hook 22. So the music is not what holds the score down; the model rates this soft, pale, low-contrast palette lower than CHASEN°'s dark, copper-lit picture.
