const {chromium,devices}=require('playwright');const OUT=__dirname+'/s/';
(async()=>{const b=await chromium.launch();const p=await b.newPage({...devices['iPhone 13']});
await p.route(/^(?!http:\/\/localhost|https:\/\/fonts\.)/,r=>r.abort());
await p.goto('http://localhost:8731/plie/',{waitUntil:'load'});await p.waitForTimeout(800);
await p.evaluate(()=>{const c=document.getElementById('card');scrollTo(0,c.getBoundingClientRect().top+scrollY-140)});await p.waitForTimeout(1500);
await p.screenshot({path:OUT+'card_01.jpg',quality:88,type:'jpeg'});
await p.click('#card .flap');
for(let i=2;i<=12;i++){await p.waitForTimeout(110);await p.screenshot({path:OUT+'card_'+String(i).padStart(2,'0')+'.jpg',quality:88,type:'jpeg'});}
await p.waitForTimeout(900);await p.screenshot({path:OUT+'card_13.jpg',quality:88,type:'jpeg'});
await b.close();})();
