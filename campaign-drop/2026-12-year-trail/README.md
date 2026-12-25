# Year trail · render notes
30s, 30fps, 1080x1920. Every frame is a pure function of its number; all timing is in beats (0.53435s, 56 beats) in `T` at the top of the script in `src/film.html`.
1. `node src/render.js <frames-dir>` renders 900 frames (add `0,350,895` for stills). It skips frames that already exist.
2. `python3 src/sound.py <runway.mp3> a.wav` lays the music (Runway Ready, Suno; the file is in `2026-12-xray/src/audio/` on its own branch) from 60.85s and synthesises the effects. Silence before the cherry lands, beat 48 to 49.
3. ffmpeg joins them; 4:5 with the reel skill's `scripts/frame45.sh`.
- `src/assets/hagit/10.png` (ski cut-out) is not committed. Copy it from `2026-12-meet-hagit/src/cut/`.
- `src/prep/` holds the cut-out scripts (isnet-general-use) and the script that empties the first MIEL plate.
- `src/assets/cards/` are frames from the world films and reels, or built from site images.

## carousel/
`python3 carousel/src/prep.py <repo root>` enlarges the world photos, `node carousel/src/render.js` writes the slides (needs network for the fonts). Slides 04 and 05 are one photo split in two. Type: Heebo, times and world names in Cormorant Garamond. `carousel/src/hagit/point.png` is not committed: copy it from `2026-12-everyone-sees/oreva-24-cover/src/a/hagit-point.png`.
