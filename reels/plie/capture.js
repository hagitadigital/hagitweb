// Real phone screens of plie/ for the reel (iPhone 13, served locally, live guestbook).
const {chromium,devices}=require('playwright');const OUT=__dirname+'/s/';
(async()=>{const b=await chromium.launch();const p=await b.newPage({...devices['iPhone 13']});
await p.route(/^(?!http:\/\/localhost|https:\/\/aehkiowvovwbdnoheugs\.supabase\.co|https:\/\/fonts\.)/,r=>r.abort());
await p.goto('http://localhost:8731/plie/',{waitUntil:'load'});await p.waitForTimeout(1500);
const run=await p.evaluate(()=>{const r=document.getElementById('run');return {top:r.offsetTop,h:r.offsetHeight-innerHeight}});
await p.evaluate(y=>scrollTo(0,y),run.top+5);await p.waitForTimeout(9000);
const N=+process.argv[2]||40;
for(let i=0;i<N;i++){const pr=.02+i*(.80/(N-1));await p.evaluate(y=>scrollTo(0,y),Math.round(run.top+pr*run.h));await p.waitForTimeout(650);
 await p.screenshot({path:OUT+'run_'+String(i+1).padStart(3,'0')+'.jpg',quality:88,type:'jpeg'});}
await p.evaluate(()=>document.getElementById('livre').scrollIntoView());await p.waitForTimeout(3500);
await p.evaluate(()=>scrollBy(0,-40));await p.waitForTimeout(400);
await p.screenshot({path:OUT+'wall.jpg',quality:88,type:'jpeg'});
await p.evaluate(()=>{const w=document.getElementById('wall');scrollTo(0,w.getBoundingClientRect().top+scrollY-120)});await p.waitForTimeout(600);
await p.screenshot({path:OUT+'wall2.jpg',quality:88,type:'jpeg'});
await p.evaluate(()=>document.getElementById('reserver').scrollIntoView());await p.waitForTimeout(1200);
await p.screenshot({path:OUT+'card0.jpg',quality:88,type:'jpeg'});
await p.evaluate(()=>{const c=document.querySelector('#reserver .card');c&&c.click()});await p.waitForTimeout(1600);
await p.screenshot({path:OUT+'card1.jpg',quality:88,type:'jpeg'});
await b.close();})();
