// Records the live ONE OF ONE° page at phone size, without a device, keyboard or share sheet.
// node record-site.js <out-dir>   (repo root served on localhost:8765)
// Writes <out-dir>/f/NNNNN.jpg plus <out-dir>/frames.txt (ffmpeg concat list with durations).
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{
 const out=process.argv[2];fs.mkdirSync(out+'/f',{recursive:true});
 const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:405,height:720},deviceScaleFactor:8/3,isMobile:true,hasTouch:true});
 const p=await ctx.newPage();
 await p.route(/connect\.facebook|googletagmanager|hagit-agent-widget/,r=>r.abort());
 await p.goto('http://localhost:8765/one-of-one/',{waitUntil:'networkidle'});
 await p.evaluate(()=>document.fonts.ready);
 /* a finger dot that shows each tap */
 await p.addStyleTag({content:'#fx{position:fixed;z-index:9999;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:rgba(20,22,28,.28);border:2px solid rgba(255,255,255,.9);box-shadow:0 2px 10px rgba(0,0,0,.2);pointer-events:none;opacity:0;transition:opacity .15s,transform .25s}#fx.on{opacity:1;transform:scale(.8)}'});
 await p.evaluate(()=>{const d=document.createElement('div');d.id='fx';document.body.appendChild(d)});
 await p.waitForTimeout(800);

 const cdp=await ctx.newCDPSession(p);const frames=[];let n=0;
 cdp.on('Page.screencastFrame',async e=>{const f=`${out}/f/${String(n++).padStart(5,'0')}.jpg`;fs.writeFileSync(f,Buffer.from(e.data,'base64'));frames.push([f,e.metadata.timestamp]);cdp.send('Page.screencastFrameAck',{sessionId:e.sessionId}).catch(()=>{})});
 await cdp.send('Page.startScreencast',{format:'jpeg',quality:92,maxWidth:1080,maxHeight:1920,everyNthFrame:1});
 /* keep the page repainting so the screencast never stalls on a still screen */
 await p.evaluate(()=>{const k=document.createElement('div');k.style.cssText='position:fixed;left:0;top:0;width:1px;height:1px;opacity:.01;z-index:9998';document.body.appendChild(k);let i=0;(function t(){k.style.background=i++%2?'#000':'#fff';requestAnimationFrame(t)})()});

 const W=ms=>p.waitForTimeout(ms);
 async function tap(sel,hold=260){
  const r=await p.evaluate(s=>{const e=document.querySelector(s);const b=e.getBoundingClientRect();return {x:b.left+b.width/2,y:b.top+b.height/2}},sel);
  await p.evaluate(r=>{const d=document.getElementById('fx');d.style.left=r.x+'px';d.style.top=r.y+'px';d.classList.add('on')},r);
  await W(hold);await p.evaluate(s=>document.querySelector(s).click(),sel);
  await W(120);await p.evaluate(()=>document.getElementById('fx').classList.remove('on'));
 }
 async function glide(js,ms){await p.evaluate(([js,ms])=>new Promise(ok=>{const f=new Function('k',js);const t0=performance.now();(function s(){const k=Math.min(1,(performance.now()-t0)/ms);f(k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2);k<1?requestAnimationFrame(s):ok()})()}),[js,ms])}
 async function scrollTo(sel,ms,off=0){const y=await p.evaluate(([s,o])=>document.querySelector(s).getBoundingClientRect().top+scrollY+o,[sel,off]);
  const y0=await p.evaluate(()=>scrollY);await glide(`scrollTo(0,${y0}+(${y}-${y0})*k)`,ms)}

 /* 1 · the rail */
 await W(1200);
 const max=await p.evaluate(()=>{const s=document.getElementById('rackScroll');return s.scrollWidth-s.clientWidth});
 await glide(`document.getElementById('rackScroll').scrollLeft=${max}*.75*k`,2600);
 await W(300);
 await glide(`document.getElementById('rackScroll').scrollLeft=${max}*(.75-.35*k)`,1400);
 await W(400);
 const pick=await p.evaluate(()=>{const s=document.getElementById('rackScroll').getBoundingClientRect();let best=0,d=1e9;[...document.querySelectorAll('.rk')].forEach((b,i)=>{if(b.dataset.top!=='white')return;const r=b.getBoundingClientRect(),c=Math.abs(r.left+r.width/2-(s.left+s.width/2));if(c<d){d=c;best=i}});return best});
 await tap(`.rk:nth-child(${pick+1})`,320);
 await W(1700);                                   /* the page glides to the studio by itself */
 /* 2 · the studio: colours, then STAND */
 await scrollTo('#studio',700,-10);await W(400);
 await scrollTo('#stage',900,107);await W(300);
 for(const f of ['pink','cobalt','butter']){await tap(`#fins [data-v="${f}"]`);await W(650)}
 await tap('#moods [data-v="stand"]',320);await W(1300);
 await tap('#tops [data-v="ink"]');await W(800);
 await tap('#tops [data-v="white"]');await W(900);
 /* 3 · the bag */
 await scrollTo('#add',1100,-520);await W(300);
 await tap('#add',320);await W(2600);
 await tap('#bagGo',320);await W(1400);
 /* 4 · the certificate, signed "by you" */
 await scrollTo('#sign',900,-6);await W(1200);
 await scrollTo('#cert',1300,-40);await W(1800);

 await cdp.send('Page.stopScreencast');await b.close();
 let list='';for(let i=0;i<frames.length;i++){const d=i<frames.length-1?frames[i+1][1]-frames[i][1]:.5;list+=`file '${frames[i][0]}'\nduration ${d.toFixed(4)}\n`}
 list+=`file '${frames[frames.length-1][0]}'\n`;fs.writeFileSync(out+'/frames.txt',list);
 console.log(frames.length,'frames',(frames[frames.length-1][1]-frames[0][1]).toFixed(1)+'s');
})();
