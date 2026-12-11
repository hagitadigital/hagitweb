// node compose.js <page.html> <out.mp4|prefix> [preview times]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path=require('path'), fs=require('fs');
const CAPS='/tmp/claude-0/s/625403941794/scratchpad/story/caps/';
const order=JSON.parse(fs.readFileSync(__dirname+'/order.json'));
const [,,page_,out,prev]=process.argv;
const name=path.basename(page_,'.html');
const world=name.slice(3);
const isW=order.includes(world);
const secs=isW?11:9, N=Math.round(secs*30), CAPN=330;
const fr=(dir,i)=>'file://'+CAPS+dir+'/'+String(Math.min(CAPN-1,i)).padStart(4,'0')+'.jpg';
function map(i){
  if(isW) return {d:fr(world+'-d',i), m:fr(world+'-m',i)};
  const j=Math.round(i*(CAPN-1)/(N-1)), o={};
  order.forEach((k,n)=>{ if(name.includes('cover')) o['t'+n]=fr(k+'-d',j); else o['p'+n]=fr(k+'-m',j); });
  return o;
}
(async()=>{
  const b=await chromium.launch();
  const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
  await p.goto('file://'+path.resolve(page_),{waitUntil:'networkidle'});
  await p.evaluate(()=>document.fonts.ready);
  const times=prev?prev.split(',').map(Number):null;
  let ff=null;
  if(!times){ ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','-profile:v','high','-movflags','+faststart',out]); ff.stderr.pipe(process.stderr); }
  const idx=times?times.map(s=>Math.round(s*30)):[...Array(N).keys()];
  for(const i of idx){
    await p.evaluate(async([t,m])=>{window.setT(t);await window.setF(m);},[i*1000/30,map(i)]);
    if(times){ await p.screenshot({path:`${out}-${(i/30).toFixed(2)}.png`}); continue; }
    const buf=await p.screenshot({type:'png'});
    if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
  }
  if(ff){ff.stdin.end(); await new Promise(r=>ff.on('close',r));}
  await b.close(); console.log('done',out);
})();
