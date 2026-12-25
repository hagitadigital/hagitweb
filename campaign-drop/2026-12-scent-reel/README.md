# Scent reel · render notes
Hook "איך מוכרים ריח דרך מסך?", 12.5s, 30fps, from the live section `/brand-worlds/beauty/#scent`.
1. `python -I src/build.py` builds `src/reel.html` from the site section.
2. `node src/render.js <frames-dir>` renders 375 seeded frames (add `0,90,374` for stills).
3. `python src/sound.py a.wav` makes the sound (original synthesis, no licence), then ffmpeg joins them.
4. 4:5 with the reel skill's `scripts/frame45.sh`.
