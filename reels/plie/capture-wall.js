const {chromium,devices}=require('playwright');const OUT=__dirname+'/s/';
(async()=>{const b=await chromium.launch();const p=await b.newPage({...devices['iPhone 13']});
await p.route(/^(?!http:\/\/localhost|https:\/\/aehkiowvovwbdnoheugs\.supabase\.co|https:\/\/fonts\.)/,r=>r.abort());
await p.goto('http://localhost:8731/plie/',{waitUntil:'load'});await p.waitForTimeout(800);
await p.evaluate(()=>document.getElementById('livre').scrollIntoView());await p.waitForTimeout(3500);
await p.evaluate(()=>scrollBy(0,-40));await p.waitForTimeout(500);
await p.screenshot({path:OUT+'wall.jpg',quality:88,type:'jpeg'});await b.close();})();
