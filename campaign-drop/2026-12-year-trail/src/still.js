// node still.js → ../out/still-N.jpg (1080x1920)
const {chromium}=require('playwright'),path=require('path');
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});
await Promise.all((process.argv[2]||'1,2,3').split(',').map(async n=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log(n,e.message));await p.goto('file://'+path.join(__dirname,'reel.html'));await p.evaluate(n=>go(+n),n);await p.waitForTimeout(700);await p.screenshot({path:path.join(__dirname,`../out/still-${n}.jpg`),type:'jpeg',quality:92})}));await b.close()})()
