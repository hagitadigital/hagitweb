# STAND stories (Nov 2026)

Four 9:16 stories, 1080×1920, 30 fps, no audio. Code-made from the ONE OF ONE° assets (no AI generation).

- `stand-story-1.mp4` (8 s) — the moods swap: "מה מצב הרוח שלך היום?", then "כל חולצה היא 1 מתוך 1.", which leads into story 2.
- `stand-story-2.mp4` (10 s) — the orange STAND ribbon: "יש ימים שזה לא מצב רוח. זו עמדה.", the 16 days, the hashtag, and helplines 118 and 100.
- `stand-story-3.mp4` (10 s) — the invitation: send a photo by DM (the first 20, until 10.12), or design one on the site.
- `stand-story-4.mp4` (10 s) — the rail: the STAND shirt is picked, a tap on "להוסיף לסל", and the ribbon hangs on the bag. No price is shown.
- `.jpg` next to each one is frame 0.

Story 3 leaves room over the shirt for an Instagram DM or question sticker, added in the app.

To rebuild: serve the repo root on localhost:8765, then run `node src/render.js <work> [1,2,3,4]` and `bash src/build.sh <work> . ["1 2 3 4"]`.
