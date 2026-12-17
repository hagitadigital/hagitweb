
/* reel.js — turns data-* timing into keyframes, so scene timing is written in seconds, never in percentages.
   data-show="a,b"  visible from a to b seconds (fade length data-fade, default .35s)
   data-in="t"      enters at t (slides up 30px + fades), stays
   data-seq="path/f_%03d.webp" data-from data-to data-by data-start data-step [data-fit data-pos]
                    an image sequence: frame k is visible ~0.1s at start + k*step; the last frame holds */
(function(){
  const D = +document.body.dataset.duration || 30, css = [];
  const P = t => (Math.max(0, Math.min(D, t)) / D * 100).toFixed(3) + '%';
  let n = 0;
  document.querySelectorAll('[data-show]').forEach(el => {
    const [a, b] = el.dataset.show.split(',').map(Number), f = +(el.dataset.fade || .35), k = 'show' + (n++);
    const start = a <= 0 ? '0%{opacity:1}' : `0%,${P(a - f)}{opacity:0}${P(a)}{opacity:1}`;
    const end = b >= D ? '100%{opacity:1}' : `${P(b)}{opacity:1}${P(b + f)},100%{opacity:0}`;
    css.push(`@keyframes ${k}{${start}${end}}`); el.style.animationName = k;
  });
  document.querySelectorAll('[data-in]').forEach(el => {
    const t = +el.dataset.in, k = 'in' + (n++);
    css.push(`@keyframes ${k}{0%,${P(t)}{opacity:0;transform:translateY(30px)}${P(t + .6)},100%{opacity:1;transform:none}}`); el.style.animationName = k;
  });
  document.querySelectorAll('[data-seq]').forEach(el => {
    const d = el.dataset, from = +d.from, to = +d.to, by = +(d.by || 1), start = +d.start, step = +d.step;
    const pad = (s, i) => s.replace(/%0(\d)d/, (_, w) => String(i).padStart(+w, '0'));
    const style = `position:absolute;inset:0;width:100%;height:100%;object-fit:${d.fit || 'cover'};object-position:${d.pos || '50% 50%'};display:block`;
    const base = document.createElement('img'); base.src = pad(d.seq, from); base.alt = ''; base.decoding = 'sync'; base.style.cssText = style; el.appendChild(base);
    let i = 0, last = from;
    for (let f = from; f <= to; f += by, i++) {
      const im = document.createElement('img'); im.src = pad(d.seq, f); im.alt = ''; im.decoding = 'sync'; im.className = 'bf';
      im.style.cssText = style + `;animation-delay:${(start + i * step).toFixed(3)}s`; el.appendChild(im); last = f;
    }
    const hold = document.createElement('img'), k = 'hold' + (n++), th = start + i * step;
    hold.src = pad(d.seq, last); hold.alt = ''; hold.decoding = 'sync'; hold.style.cssText = style + `;animation-name:${k};animation-timing-function:linear`;
    css.push(`@keyframes ${k}{0%,${P(th - .05)}{opacity:0}${P(th)},100%{opacity:1}}`); el.appendChild(hold);
  });
  const s = document.createElement('style'); s.textContent = css.join('\n'); document.head.appendChild(s);
})();
