// node render.js out.mp4 [fps]      -> full render (9:16, 1080x1920)
// node render.js --stills 0,4,15,20 -> PNG stills into ../out/stills/
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path'), fs = require('fs');

(async () => {
  const args = process.argv.slice(2);
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('console', m => { if (m.type() === 'warning' || m.type() === 'error') console.log('page:', m.text()); });
  await p.goto('file://' + path.join(__dirname, 'reel.html') + (process.env.MODE ? '?mode=' + process.env.MODE : ''));
  await p.waitForFunction('window.ready === true', null, { timeout: 180000 });
  const outDir = path.join(__dirname, '..', 'out');
  fs.mkdirSync(outDir, { recursive: true });

  if (args[0] === '--stills') {
    fs.mkdirSync(path.join(outDir, 'stills'), { recursive: true });
    for (const t of args[1].split(',').map(Number)) {
      await p.evaluate(t => render(t), t);
      await p.screenshot({ path: path.join(outDir, 'stills', `t${String(t).replace('.', '_')}.png`) });
    }
  } else {
    const out = path.join(outDir, args[0] || 'year-flip.mp4'), fps = +(args[1] || 30);
    const D = await p.evaluate('window.D');
    const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-',
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    const N = Math.round(D * fps);
    for (let f = 0; f < N; f++) {
      await p.evaluate(t => render(t), f / fps);
      const buf = await p.screenshot({ type: 'jpeg', quality: 93 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (f % 60 === 0) console.log(`frame ${f}/${N}`);
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
    console.log('done', out);
  }
  await b.close();
})();
