const {chromium}=require('playwright'),p=require('path');
(async()=>{const b=await chromium.launch(),g=await b.newPage({viewport:{width:1080,height:1920}});
await g.goto('file://'+p.join(__dirname,'cover.html'),{waitUntil:'networkidle'});await g.evaluate(()=>document.fonts.ready);
console.log(await g.evaluate(()=>document.fonts.check("700 128px 'Frank Ruhl Libre'",'כ')));
await g.screenshot({path:p.join(__dirname,'../oreva-24-cover.png')});await b.close()})();
