// Deterministic frame capture of a live world page at 360x640 @3x = 1080x1920.
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const BASE = 'http://localhost:8765';
const ease = { io: t => t<.5 ? 4*t*t*t : 1-Math.pow(-2*t+2,3)/2, o: t => 1-Math.pow(1-t,3), i: t=>t*t*t, lin: t=>t,
  sine: t => -(Math.cos(Math.PI*t)-1)/2 };
const clamp = (x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const seg = (t,a,b,f=ease.io)=>f(clamp((t-a)/(b-a)));
const lerp=(a,b,k)=>a+(b-a)*k;

const OVERLAY_CSS = `
#__ov{position:fixed;inset:0;z-index:2147483647;pointer-events:none;direction:rtl;font-family:Heebo,sans-serif}
#__ov .hook{position:absolute;top:90px;left:16px;right:16px;background:rgba(242,235,220,.97);border-radius:16px;padding:14px 18px 15px;
  box-shadow:0 10px 30px rgba(21,32,46,.22);color:#15202E}
#__ov .eb{font:500 9px/1.2 'Plus Jakarta Sans',Heebo,sans-serif;letter-spacing:.14em;color:#825630}
#__ov .eb b{font-weight:500;font-family:Heebo;letter-spacing:.02em}
#__ov h1{margin:7px 0 0;font:600 24px/1.18 Heebo,sans-serif;color:#15202E;text-wrap:balance}
#__ov .la{margin-top:3px;font:italic 400 18px/1.2 'Cormorant Garamond',serif;color:#C28A5A;direction:ltr;text-align:right}
#__ov .end{position:absolute;inset:0;background:#F2EBDC;color:#15202E;display:flex;flex-direction:column;justify-content:flex-start;padding:150px 28px 0}
#__ov .end .nm{font:500 13px/1 'Plus Jakarta Sans',sans-serif;letter-spacing:.2em;color:#825630}
#__ov .end h2{margin:16px 0 0;font:600 34px/1.12 Heebo,sans-serif;text-wrap:balance}
#__ov .end .la{font-size:22px;margin-top:8px}
#__ov .end .ln{position:relative;height:2px;background:#C28A5A;margin:34px -28px 0}
#__ov .end .ball{position:absolute;top:-10px;width:22px;height:22px;border-radius:50%;
  background:radial-gradient(circle at 35% 30%,#F3D2AE,#C28A5A 55%,#8E5C33);box-shadow:0 0 0 7px rgba(194,138,90,.16)}
#__ov .end .kc{margin-top:26px;font:400 15px/1.5 Heebo,sans-serif;color:#3D4A5C}
#__ov .end .url{margin-top:6px;font:500 13px/1 'Plus Jakarta Sans',sans-serif;letter-spacing:.12em;color:#15202E;direction:ltr;text-align:right}
#__ov .end .sig{position:absolute;bottom:150px;left:28px;font:italic 400 17px 'Cormorant Garamond',serif;color:#3D4A5C}
#__ov .fg{position:absolute;width:34px;height:34px;margin:-17px 0 0 -17px;border-radius:50%;background:rgba(255,255,255,.55);
  border:2px solid rgba(21,32,46,.55);box-shadow:0 4px 14px rgba(0,0,0,.25);opacity:0}
`;

async function record(W, out, opts={}) {
  const browser = await chromium.launch();
  const vp=W.vp||{w:360,h:640,dsf:3,mobile:true};
  const ctx = await browser.newContext({ viewport:{width:vp.w,height:vp.h}, deviceScaleFactor:vp.dsf, isMobile:vp.mobile, hasTouch:false, reducedMotion:'no-preference' });
  const VEND='/tmp/claude-0/s/625403941794/scratchpad/vendor/package/dist/';
  await ctx.route('**/*', r => { const u=r.request().url();
    const gm=u.match(/cdnjs\.cloudflare\.com\/ajax\/libs\/gsap\/3\.12\.5\/(gsap|ScrollTrigger)\.min\.js/);
    if (gm) return r.fulfill({path: VEND+gm[1]+'.min.js', contentType:'application/javascript'});
    if (u.startsWith(BASE) || /fonts\.(googleapis|gstatic)\.com/.test(u)) return r.continue(); return r.abort(); });
  const page = await ctx.newPage();
  await page.addInitScript(() => {
    const st=document.createElement('style'); st.textContent='#studioChip{display:none!important}html{scroll-behavior:auto!important}*{scrollbar-width:none!important}::-webkit-scrollbar{display:none}';
    document.addEventListener('DOMContentLoaded',()=>document.head.appendChild(st));
    // smooth scrolling done by the page is replaced by a tween on the (fake) clock
    const tween=(el,x0,y0,x1,y1)=>{const T=700,s=performance.now();const isW=el===window;
      (function f(){const k=Math.min(1,(performance.now()-s)/T),e=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;
        const x=x0+(x1-x0)*e,y=y0+(y1-y0)*e; if(isW) window.__scrollTo(x,y); else {el.scrollLeft=x;el.scrollTop=y;}
        if(k<1)requestAnimationFrame(f);})();};
    window.__scrollTo=window.scrollTo.bind(window);
    window.scrollTo=function(a,b){ if(a&&typeof a==='object'){ if(a.behavior==='smooth'){tween(window,scrollX,scrollY,a.left??scrollX,a.top??scrollY);return;} return __scrollTo(a);} return __scrollTo(a,b); };
    window.scrollBy=function(a,b){ if(a&&typeof a==='object') return window.scrollTo({...a,left:scrollX+(a.left||0),top:scrollY+(a.top||0)}); return __scrollTo(scrollX+a,scrollY+b); };
    const sIV=Element.prototype.scrollIntoView;
    Element.prototype.scrollIntoView=function(o){ if(o&&o.behavior==='smooth'){const r=this.getBoundingClientRect();
        tween(window,scrollX,scrollY,scrollX,scrollY+r.top-(o.block==='center'?(innerHeight-r.height)/2:0));return;} return sIV.call(this,o); };
    const eST=Element.prototype.scrollTo;
    Element.prototype.scrollTo=function(a,b){ if(a&&typeof a==='object'&&a.behavior==='smooth'){tween(this,this.scrollLeft,this.scrollTop,a.left??this.scrollLeft,a.top??this.scrollTop);return;} return eST.call(this,a,b); };
    Element.prototype.scrollBy=function(a,b){ if(a&&typeof a==='object') return this.scrollTo({...a,left:this.scrollLeft+(a.left||0),top:this.scrollTop+(a.top||0)}); this.scrollLeft+=a;this.scrollTop+=b; };
  });
  await page.clock.install({ time: new Date('2026-12-11T19:00:00') });
  await page.clock.pauseAt(new Date('2026-12-11T19:00:01'));
  await page.goto(BASE + W.url, { waitUntil:'load' });
  await page.evaluate(([css,m]) => {
    const l=document.createElement('link');l.rel='stylesheet';
    l.href='https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;600&family=Cormorant+Garamond:ital,wght@1,400&family=Plus+Jakarta+Sans:wght@500&display=block';
    document.head.appendChild(l);
    const s=document.createElement('style');s.textContent=css;document.head.appendChild(s);
    const ov=document.createElement('div');ov.id='__ov';
    ov.innerHTML=`<div class="hook"><div class="eb"><span dir="ltr">${m.no} · ${m.name}</span> · <b>עולם מותג קונספט</b></div><h1>${m.he}</h1><div class="la">${m.la}</div></div>
     <div class="end"><div class="nm"><span dir="ltr">${m.no} · ${m.name}</span></div><h2>${m.he}</h2><div class="la">${m.la}</div>
       <div class="ln"><div class="ball"></div></div><div class="kc">עולם מותג קונספט של Brand Worlds Studio</div>
       <div class="url">HAGITANTEBI.CO.IL/${m.slug.toUpperCase()}</div><div class="sig">Brand Worlds Studio</div></div>
     <div class="fg"></div><div class="veil" style="position:absolute;inset:0;opacity:0"></div>`;
    if(m.bare){ov.querySelector('.hook').style.display='none';ov.querySelector('.end').style.display='none';}
    document.body.appendChild(ov);
    document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager');
  }, [OVERLAY_CSS, {...W.meta,bare:!!W.bare}]);
  // let it settle on the fake clock while images load in real time
  for (let k=0;k<8;k++){ await page.clock.runFor(100); await page.waitForTimeout(150); }
  await page.evaluate(()=>document.fonts.ready);
  await page.waitForFunction(()=>[...document.images].every(i=>i.complete), null, {timeout:20000}).catch(()=>console.log('some images not complete'));
  const api = { page, ease, seg, clamp, lerp,
    scroll: y => page.evaluate(y=>window.__scrollTo(0,y), y),
    top: sel => page.evaluate(s=>{const e=document.querySelector(s);return e.getBoundingClientRect().top+scrollY;}, sel),
    box: sel => page.evaluate(s=>{const r=document.querySelector(s).getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height};}, sel),
    ev: (fn,arg) => page.evaluate(fn,arg),
    veil: (op,col='#000') => page.evaluate(([op,col])=>{const v=document.querySelector('#__ov .veil');v.style.opacity=op;v.style.background=col;},[op,col]),
    finger: (x,y,op,down) => page.evaluate(([x,y,op,down])=>{const f=document.querySelector('#__ov .fg');f.style.left=x+'px';f.style.top=y+'px';f.style.opacity=op;f.style.transform=`scale(${down?.82:1})`;},[x,y,op,down?1:0]),
  };
  if (W.setup) await W.setup(api);
  // the time the frame loop starts from: animations seen from here on are driven by vt
  await page.evaluate(()=>{window.__T0=performance.now();});
  const frames = Math.round(W.dur*30);
  const only = opts.at ? opts.at.map(s=>Math.round(s*30)) : null;
  let ff=null;
  const fs=require('fs'); if(opts.dir) fs.mkdirSync(opts.dir,{recursive:true});
  if(!only&&!opts.dir){ ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-preset','slow','-crf','17',
      '-pix_fmt','yuv420p','-profile:v','high','-movflags','+faststart',out]); ff.stderr.pipe(process.stderr); }
  let vt=0;
  const lastF = only ? Math.max(...only) : frames-1;
  for (let i=0;i<=lastF;i++){
    const t = i/30;               // seconds
    const target = Math.round(i*1000/30);
    if (target>vt){ await page.clock.runFor(target-vt); vt=target; }
    await W.frame(t, api);
    const hk = W.bare?0:1-seg(t, W.hookOut ?? 2.8, (W.hookOut ?? 2.8)+.45, ease.o), en = seg(t, W.dur-2.6, W.dur-2.1, ease.o);
    const ball = seg(t, W.dur-2.3, W.dur-.3, ease.sine);
    await page.evaluate(([hk,en,ball,hide])=>{
      const ov=document.getElementById('__ov');
      if(hide) document.querySelectorAll(hide).forEach(e=>e.style.opacity=1-hk);
      ov.querySelector('.hook').style.opacity=hk; ov.querySelector('.hook').style.transform=`translateY(${(1-hk)*-14}px)`;
      const e=ov.querySelector('.end'); e.style.opacity=en;
      ov.querySelector('.ball').style.right=`calc(${8+ball*78}% - 11px)`;
      const now=performance.now();
      document.getAnimations().forEach(a=>{ if(a.__t0===undefined){a.__t0=now-(a.currentTime>0&&now-window.__T0<1?a.currentTime:0);} try{const ct=now-a.__t0,end=a.effect&&a.effect.getComputedTiming().endTime; if(isFinite(end)&&ct>=end){ if(a.playState!=='finished') a.finish(); } else {a.pause();a.currentTime=ct;}}catch(e){} });
    },[hk,en,ball,W.hookHide||'']);
    if (only) { if (only.includes(i)) await page.screenshot({path:`${out}-${t.toFixed(2)}.png`}); continue; }
    if (opts.dir) { await page.screenshot({type:'jpeg',quality:92,path:`${opts.dir}/${String(i).padStart(4,'0')}.jpg`}); if(i%90===0) process.stdout.write(`${opts.dir} ${i}/${frames}\n`); continue; }
    const buf = await page.screenshot({type:'png'});
    if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
    if(i%90===0) process.stdout.write(`${path.basename(out)} ${i}/${frames}\n`);
  }
  if(ff){ ff.stdin.end(); await new Promise(r=>ff.on('close',r)); }
  await browser.close();
}
module.exports = { record, ease, seg, clamp, lerp };
if (require.main===module){
  const [,,wfile,out,...rest]=process.argv;
  const W=require(path.resolve(wfile));
  const at = rest.length&&rest[0]!=='dir'? rest[0].split(',').map(Number):null;
  record(W,out,{at,dir:rest[0]==='dir'?out:null}).then(()=>console.log('done',out)).catch(e=>{console.error(e);process.exit(1)});
}
