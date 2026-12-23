// node render.js stills <dir> 0,2.5,...   |   node render.js video <out.mp4> [workers]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const [,,mode,out,arg]=process.argv,FPS=30,DUR=15;
(async()=>{const px=process.env.HTTPS_PROXY;const br=await chromium.launch({proxy:px?{server:px}:undefined,args:['--allow-file-access-from-files']});
const open=async()=>{const p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.error('ERR',e.message));await p.goto('file://'+path.join(__dirname,'reel.html'));await p.evaluate(()=>window.ready);return p};
const snap=async(p,t,f)=>{await p.evaluate(t=>{seek(t);return new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))},t);await p.screenshot({path:f,type:'jpeg',quality:95})};
if(mode=='stills'){fs.mkdirSync(out,{recursive:true});const p=await open();console.log(await p.evaluate(()=>[...document.fonts].filter(f=>f.status=='loaded').map(f=>f.family).join()));for(const t of arg.split(','))await snap(p,+t,`${out}/t${(+t).toFixed(2).padStart(5,'0')}.jpg`)}
else{const d=fs.mkdtempSync(path.join(process.env.FRAMES||require('os').tmpdir(),'fr-')),N=FPS*DUR,W=+(arg||4);let n=0;
await Promise.all([...Array(W)].map(async()=>{const p=await open();while(n<N){const i=n++;await snap(p,i/FPS,`${d}/${String(i).padStart(4,'0')}.jpg`)}}));
execFileSync('ffmpeg',['-y','-v','error','-framerate',FPS,'-i',d+'/%04d.jpg','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',out],{stdio:'inherit'});fs.rmSync(d,{recursive:true})}
await br.close()})();
