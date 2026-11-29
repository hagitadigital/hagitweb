# STAND stories (Nov 2026)

Five 9:16 stories, 1080×1920, 30 fps, no audio. Code-made from the ONE OF ONE° assets (no AI generation).

- `stand-story-1.mp4` (8 s) — the moods swap: "מה מצב הרוח שלך היום?", then "כל חולצה היא 1 מתוך 1.", which leads into story 2.
- `stand-story-2.mp4` (10 s) — the orange STAND ribbon: "יש ימים שזה לא מצב רוח. זו עמדה.", the 16 days, the hashtag, and helplines 118 and 100.
- `stand-story-3.mp4` (10 s) — the invitation: send a photo by DM (the first 20, until 10.12), or design one on the site.
- `stand-story-4.mp4` (10 s) — the rail: the STAND shirt is picked, a tap on "להוסיף לסל", and the ribbon hangs on the bag. No price is shown.
- `stand-story-5.mp4` (30 s) — a screen walk-through of the real ONE OF ONE° page, recorded at phone size by `src/record-site.js` (no device frame, keyboard, share sheet or personal name): the rail, a pick, colours, STAND, the bag, and the certificate "by you". The link and hashtag band from story 4 sits on the last 4.5 s.
- `.jpg` next to each one is frame 0.

Story 3 leaves room over the shirt for an Instagram DM or question sticker, added in the app.

To rebuild: serve the repo root on localhost:8765, then run `node src/render.js <work> [1,2,3,4]` and `bash src/build.sh <work> . ["1 2 3 4"]`.

Story 3 with Hagit (`setup(6)` in `src/stories.html`): her photo is passed as `?me=<url>` (render with `ME=<url> node src/render.js <work> 6`). Neither the photo nor that render is committed here.
