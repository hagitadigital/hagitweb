# Stories: one per world (Dec 2026)

6 MP4s, 1080×1920 (9:16), 30fps, H.264, no audio. Each is a frame-by-frame capture of the real mobile site
(360×640 @3x) with the hook card on top for the first ~3s and an end card for the last ~2.6s.
Top ~250px and bottom ~340px are kept clear for the Instagram UI.

Re-render (needs a local server on :8765 at the repo root, e.g. `python3 -m http.server 8765`):
`node src/engine.js src/<world>.js out.mp4` — or `node src/engine.js src/<world>.js prefix 0,2.5,5` for preview stills.
The engine fakes the page clock (Playwright clock) and drives CSS/WAAPI animations from it, so every frame is deterministic.
For legibility on stories, the MIEL dock/bar and the VELUNE sun arc are lifted a little above the bottom edge.
