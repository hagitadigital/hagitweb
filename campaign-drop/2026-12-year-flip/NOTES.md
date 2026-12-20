# Year Flip 3D: render notes

- `src/reel.html` draws one frame at time t on a canvas (`render(t)`); `src/render.js` scrubs it with Playwright and pipes JPEGs to ffmpeg.
- Render: `cd src && node render.js year-flip-3d-draft1.mp4 30` → `out/`. Stills: `node render.js --stills 0,4,20`.
- Media inside the digits comes from the live worlds: CHASEN `chasen/film/01-poudre.mp4` + `02-chasen.mp4` (draft 2; draft 1 opened with the pour, `03-verre.mp4`) (frames in `src/assets/chasen/`), ELVÉA `elvea/assets/seq`, VELUNE `velune/assets/porte`, MIEL `miel/assets/b`.
- Hagit cutouts (`src/assets/hagit/balance|sit|jump.png`) are made from her own studio photos and are not committed (see .gitignore). Rebuild them locally with rembg (birefnet-portrait); the wooden block under the balance pose is removed by colour.
- 22 s, 1080x1920, 30 fps, no audio.
- Float version (products floating inside the digits): `MODE=float node render.js year-flip-3d-float-draft1.mp4 30`. Cut-outs: CHASEN glasses in `src/assets/chasen-glass/` (rembg from `chasen/img/glass_*.webp`), ELVÉA products in `src/assets/elvea/` (rembg from `elvea/assets/img/collection-lineup.webp`); VELUNE bottles and MIEL cakes are read from the site as they are.
