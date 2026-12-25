// node render.js <frames-dir> [frame,frame]  · every frame is a pure function of its number, so four browsers share the work
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
const out=process.argv[2],only=process.argv[3]&&process.argv[3].split(',').map(Number),N=900,W=4;fs.mkdirSync(out,{recursive:true});
const list=only||[...Array(N).keys()];
(async()=>{await Promise.all([...Array(W).keys()].map(async w=>{const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>/MISSING/.test(m.text())&&console.log(m.text()));
 await p.goto('file://'+path.join(__dirname,'film.html'));await p.waitForFunction(()=>window.ready,null,{timeout:60000});
 const mine=list.slice(Math.floor(list.length*w/W),Math.floor(list.length*(w+1)/W));for(const f of mine){const o=`${out}/${String(f).padStart(4,'0')}.jpg`;if(!only&&fs.existsSync(o))continue;await p.evaluate(f=>advance(f),f);await p.screenshot({path:o,type:'jpeg',quality:94})}
 await b.close()}))})()
