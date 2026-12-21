# X-RAY · "אתם רואים אתר. אני רואה עשרות החלטות"

Reel, 22s, 9:16 + 4:5. Mini Hagit (Higgsfield clips from 2026-12-13, background removed locally with rembg/isnet, 0 credits)
walks through the ORÉVA° concept landing page (`/oreva/landing/`) and marks the decisions in it.

## Files
- `src/reel.html` — the reel (CSS keyframes, scrubbed by the reel skill's `render.js`).
- `src/raw/` — the source clips. `src/seq/<clip>/` — keyed frames, 15 fps, webp with alpha.
- `src/assets/screen1.png`, `full.png` — the landing page at 390px, DPR 3.
- `out/` — renders.

## The count
The number in the reel is the real count of decisions in the ORÉVA° landing page, listed below.

1. Wordmark only: ORÉVA° with SKIN STUDIO under it
2. A booking button that stays in the header
3. Button words: "לקבוע אבחון עור", not "צרי קשר"
4. The opening video shows her hands, not the bottle
5. The "40׳" badge on the video
6. The location (תל אביב) above the headline
7. A headline that opens with "לא": "העור שלך לא צריך עוד מוצר."
8. The second half of the headline in copper
9. Fourteen years of experience, in the first paragraph
10. "בלי מוצרים על השולחן": no sales pressure
11. A second, softer button: "איך זה עובד"
12. A moving strip of product facts (ללא בושם, עור רגיש…)
13. A bottom bar that never leaves: אבחון עור · 40 דק׳ · ₪180
14. The price is on the first screen
15. Four numbered steps
16. French eyebrows (Le parcours, Le soin…) as the tone of the studio
17. "אותן ידיים": one person from diagnosis to home care
18. "שלושה או ארבעה מוצרים, לא שבעה"
19. A check-in after three weeks
20. The formula story: every formula was born in a treatment
21. Before and after, at the skin's scale
22. An honest note under it: "הדמיה של עולם מותג קונספט"
23. A concrete number: 28 days
24. Only three serums
25. "אף פעם לא כל המדף"
26. One-word names: DEW · GLOW · CALM
27. Each serum is sold by its result, not by its ingredient
28. Her story in first person: "לא פתחתי מותג."
29. "חדר אחד עם חלון אחד"
30. The first meeting is a diagnosis, not a sale
31. A list of exactly what is included
32. "המחיר מתקזז מהטיפול הראשון"
33. A handwritten protocol sheet to take home
34. Only four questions in the FAQ, each one an objection
35. Feminine address all the way through
36. "Or Éva תחזור אלייך": a person, not a system
37. Pick-a-chip skin concerns instead of a free text field
38. "לא בטוחה, בשביל זה אני באה" as a chip
39. WhatsApp as a second way in
40. Address and hours on the page
41. Palette: skin pink, copper, espresso brown
42. Latin serif for the brand, Hebrew sans for the reading
43. The copper line and ball as the brand's sign

43 decisions. None of them by chance.

## Render
```
node .claude/skills/brandos-brand-world-reel/scripts/render.js campaign-drop/2026-12-xray/src/reel.html 22 silent.mp4
```
Sound: `src/audio.py` synthesizes ticks on every mark, pops on the tag cards, the sweep and a soft pad from `src/cues.json`
(exported from the page's `window.__cues`). Then:
```
src/mix.sh silent.mp4 src/sfx.wav src/audio/runway.mp3 4.5 out/xray-draft3.mp4   # music bed: Runway Ready (Suno)
.claude/skills/brandos-brand-world-reel/scripts/frame45.sh out/xray-draft3.mp4 out/xray-draft3-4x5.mp4
```

Outro: the studio closing card from Meet Hagit (waving cut-out from `campaign-drop/2026-12-meet-hagit/src/gif/cut/`), CTA "כתבו אתר או עולם בתגובות".
