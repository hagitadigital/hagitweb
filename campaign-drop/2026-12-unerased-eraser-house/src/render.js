// node render.js stills|video <out> <framesdir> <916|45> [times|workers]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const [,,mode,out,W,fmt,arg]=process.argv,FPS=24,DUR=14;
(async()=>{const br=await chromium.launch({args:['--allow-file-access-from-files']});
const open=async()=>{const p=await br.newPage({viewport:{width:1080,height:fmt=='45'?1350:1920}});p.on('pageerror',e=>console.error('ERR',e.message));await p.goto('file://'+path.join(__dirname,'reel.html')+`?f=${fmt}&w=${W}`);await p.evaluate(()=>window.ready);return p};
const snap=async(p,t,f)=>{await p.evaluate(async t=>{await seek(t);return new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))},t);await p.screenshot({path:f,type:'jpeg',quality:96})};
if(mode=='stills'){fs.mkdirSync(out,{recursive:true});const p=await open();for(const t of arg.split(','))await snap(p,+t,`${out}/t${(+t).toFixed(2).padStart(5,'0')}.jpg`)}
else{const d=fs.mkdtempSync(path.join(W,'fr-')),N=FPS*DUR;let n=0;
await Promise.all([...Array(+(arg||3))].map(async()=>{const p=await open();while(n<N){const i=n++;await snap(p,i/FPS,`${d}/${String(i).padStart(4,'0')}.jpg`)}}));
execFileSync('ffmpeg',['-y','-v','error','-framerate',FPS,'-i',d+'/%04d.jpg','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','16','-preset','medium','-movflags','+faststart',out],{stdio:'inherit'});fs.rmSync(d,{recursive:true})}
await br.close()})();
