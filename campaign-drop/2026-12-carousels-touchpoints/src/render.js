// Renders every .slide in an HTML file to PNG 1080x1350.
// usage: node src/render.js src/unerased.html out/unerased
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const [, , file, outDir] = process.argv;
  fs.mkdirSync(outDir, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 1400 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.resolve(file), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const slides = await p.$$('.slide');
  for (const s of slides) {
    const n = await s.getAttribute('data-n');
    await s.screenshot({ path: path.join(outDir, `${path.basename(outDir)}-${n}.png`) });
  }
  await b.close();
  console.log(slides.length, 'slides ->', outDir);
})();
