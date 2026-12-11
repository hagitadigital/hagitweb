const { chromium } = require('playwright');
const { spawn } = require('child_process');
(async () => {
  const [,, page_, secs, out] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await p.goto('file://' + page_, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(800);
  const ff = spawn('ffmpeg', ['-y','-loglevel','error','-f','image2pipe','-framerate','30','-i','-',
    '-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','-profile:v','high','-movflags','+faststart', out]);
  ff.stderr.pipe(process.stderr);
  const n = Math.round(+secs * 30);
  for (let i = 0; i < n; i++) {
    await p.evaluate(t => new Promise(r => { window.setT(t); requestAnimationFrame(() => requestAnimationFrame(r)); }), i * 1000 / 30);
    const buf = await p.screenshot({ type: 'png' });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await b.close();
  console.log('done', out, n);
})();
