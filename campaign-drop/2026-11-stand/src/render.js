// node render.js <out-dir>  (repo root served on localhost:8765)
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const out=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('http://localhost:8765/campaign-drop/2026-11-stand/src/stories.html'+(process.env.ME?'?me='+encodeURIComponent(process.env.ME):''),{waitUntil:'networkidle'});await p.evaluate(()=>pre());await p.waitForTimeout(500);
for(const n of (process.argv[3]||"1,2,3,4").split(",").map(Number)){const d=await p.evaluate(n=>{setup(n);return DUR[n]},n);fs.mkdirSync(`${out}/s${n}`,{recursive:true});
 for(let f=0;f<d*30;f++){await p.evaluate(([n,t])=>draw(n,t),[n,f/30]);await p.waitForTimeout(12);await p.screenshot({path:`${out}/s${n}/${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:93})}}
await b.close()})();
