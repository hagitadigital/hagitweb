
const D = +document.body.dataset.d, css = [];
let n = 0;
const P = t => (Math.max(0, Math.min(D, t)) / D * 100).toFixed(3) + '%';
function track(sel, keys){
  const el = typeof sel === 'string' ? document.querySelector(sel) : sel, k = 'k' + (n++);
  let body = `0%{${keys[0][1]}}`;
  keys.forEach(([t, d]) => body += `${P(t)}{${d}}`);
  body += `100%{${keys[keys.length - 1][1]}}`;
  css.push(`@keyframes ${k}{${body}}`); el.style.animationName = k;
}
function show(sel, a, b, f = .3){
  const k = [];
  if (a > 0) k.push([a - f, 'opacity:0'], [a, 'opacity:1']); else k.push([0, 'opacity:1']);
  if (b < D) k.push([b, 'opacity:1'], [b + f, 'opacity:0']);
  track(sel, k);
}
function pop(sel, a, b){
  track(sel, [
    [Math.max(0, a - .01), a <= 0 ? 'opacity:1;transform:scale(1)' : 'opacity:0;transform:scale(.55) rotate(-8deg)'],
    [a + .18, 'opacity:1;transform:scale(1.06) rotate(2deg)'], [a + .32, 'opacity:1;transform:scale(1) rotate(0deg)'],
    [b - .2, 'opacity:1;transform:scale(1) rotate(0deg)'], [b, 'opacity:0;transform:scale(.9) rotate(4deg)']]);
}
function card(sel, a, b){         // a paper card drops in from above with a small tilt, leaves downward
  track(sel, [[Math.max(0, a - .01), a <= 0 ? 'opacity:1;transform:none' : 'opacity:0;transform:translateY(-120px) rotate(-5deg)'],
    [a + .4, 'opacity:1;transform:translateY(0) rotate(-1.5deg)']].concat(b >= D ? [] : [[b - .25, 'opacity:1;transform:rotate(-1.5deg)'], [b, 'opacity:0;transform:translateY(80px) rotate(2deg)']]));
}
function tape(sel, a, b, gap = .35){
  [...document.querySelector(sel).children].forEach((s, i) => {
    const t = a + i * gap;
    track(s, [[Math.max(0, t - .01), t <= 0 ? 'opacity:1;transform:rotate(-1.2deg)' : 'opacity:0;transform:translateX(-40px) rotate(-3deg)'], [t + .25, 'opacity:1;transform:translateX(0) rotate(-1.2deg)']]
              .concat(b >= D ? [] : [[b - .15, 'opacity:1;transform:rotate(-1.2deg)'], [b, 'opacity:0;transform:rotate(-1.2deg)']]));
  });
}


function stopMotion(){
/* stop-motion: cut-outs jitter like paper puppets, two takes swap where they exist */
const JIT = [['-0.6deg','0px 0px'], ['0.5deg','2px -1px'], ['-0.2deg','-1px 1px'], ['0.6deg','1px -2px'], ['-0.4deg','-2px 0px'], ['0.3deg','1px 1px']];
document.querySelectorAll('.cut').forEach((c, ci) => {
  const imgs = c.querySelectorAll('img');
  imgs.forEach((im, ii) => {
    const k = [];
    for (let t = 0, j = ci; t <= D; t += .5, j++) {
      const [r, tr] = JIT[j % JIT.length], op = imgs.length > 1 ? ((j % 2) === ii ? 1 : 0) : 1;
      k.push([t, `rotate:${r};translate:${tr};opacity:${op}`], [t + .499, `rotate:${r};translate:${tr};opacity:${op}`]);
    }
    track(im, k);
  });
});
}
function finish(){ const s = document.createElement('style'); s.textContent = css.join('\n'); document.head.appendChild(s); }
