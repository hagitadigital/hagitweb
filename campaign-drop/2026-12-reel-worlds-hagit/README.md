# Reel: six worlds, one seat (Dec 2026)

`reel-worlds-hagit.mp4` 1080×1920, 32s, 30fps, music: bouncy.mp3 (from 2026-12-meet-hagit).
`reel-worlds-hagit-4x5.mp4` 1080×1350 feed version (`F45=1 node src/render.js out.mp4`: same page, stage scaled .76).
Hagit's miniature figure sits on the top edge of a device; world and device change every 4s:
ONE OF ONE (phone) · RUE (laptop) · VELUNE (tablet) · BOL (phone) · PARDON ME (laptop) · MIEL (phone), then CTA (she presses the comment-keyword pill).

## Render notes
- Phone screens: 4s windows cut from `../2026-12-carousel-worlds/stories/` (OO 4.0s, BOL 3.3s, MIEL 4.4s).
- Laptop/tablet screens: `src/cap3.js` with `../2026-12-carousel-worlds/stories/src/engine.js` (`CAP3=rue|velune|pm`, bare, 5s).
- Figure: Higgsfield Seedance clips (sitting/pointing ec2b6e83, button press eb9eebfe), background removed locally with rembg isnet-general-use (`src/key.py`). Cutout frames are not committed.
- Compose: `node src/render.js out.mp4` drives `src/reel.html` frame by frame and muxes the audio.

## v2 (`reel-worlds-hagit-v2.mp4`, `-v2-4x5.mp4`)
A different action per world instead of pointing throughout: sits on the phone (hook, ONE OF ONE) · rear view, arms open (RUE, clip 956aa44d) ·
opens an umbrella (VELUNE, 9f73ad43) · fans colour swatches (BOL, ea470b4b) · presses a button (PARDON ME, eb9eebfe) · pushes the copper ball (MIEL, 6efb3f91) · CTA press.
`node src/render2.js out.mp4` (`F45=1` for 4:5) with `src/reel2.html`; `src/meta.json` holds each clip's figure bounds.
