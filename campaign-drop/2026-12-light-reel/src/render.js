// node render.js <workdir> [frames,comma]   · seeded simulation, so three browsers can each render a third
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
const out=process.argv[2],only=process.argv[3]&&process.argv[3].split(',').map(Number),N=450,W=only?1:3;
fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
await Promise.all([...Array(W).keys()].map(async w=>{
  const c=await b.newContext({viewport:{width:540,height:960},deviceScaleFactor:2,ignoreHTTPSErrors:true}),p=await c.newPage();
  p.on('pageerror',e=>console.log('ERR',e.message));
  await p.goto('file://'+path.join(__dirname,'reel.html'));await p.waitForFunction(()=>window.ready);await p.evaluate(()=>Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode())]));
  for(const f of only||[...Array(N).keys()].filter(f=>f>=N*w/W&&f<N*(w+1)/W)){await p.evaluate(f=>advance(f,true),f);
    await p.screenshot({path:`${out}/${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:94});}
}));await b.close()})()
