// node render.js <out-dir> [t1,t2,…]   (repo root served on localhost:8765). With times: stills only.
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const out=process.argv[2];fs.mkdirSync(out,{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto('http://localhost:8765/campaign-drop/2026-12-one-of-one-ad/src/ad.html',{waitUntil:'networkidle'});await p.evaluate(()=>pre());await p.waitForTimeout(400);
 const T=process.argv[3]?process.argv[3].split(',').map(Number):[...Array(900).keys()].map(f=>f/30);
 for(const [i,t] of T.entries()){await p.evaluate(t=>draw(t),t);await p.waitForTimeout(process.argv[3]?150:8);
  await p.screenshot({path:`${out}/${process.argv[3]?('t'+t):String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:process.argv[3]?80:93})}
 await b.close()})();
