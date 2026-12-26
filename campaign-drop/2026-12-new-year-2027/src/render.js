// node render.js stills t1,t2..  |  node render.js video   (serves this folder, renders canvas frames, muxes the voice)  |  add 45 as a 5th argument for 1080x1350
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),{spawn,execSync}=require('child_process');
const FPS=30,DUR=46.2,mode=process.argv[2],out=process.argv[4]||'/tmp/ny';
const srv=http.createServer((q,r)=>{const f=path.join(__dirname,path.normalize(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('.html')?'text/html':f.endsWith('.js')?'text/javascript':f.endsWith('.svg')?'image/svg+xml':'application/octet-stream'});r.end(d)})}).listen(0,async()=>{
 const b=await chromium.launch(),mkp=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto(`http://localhost:${srv.address().port}/reel.html${process.argv[5]==='45'?'?45':''}`);await p.evaluate(()=>window.ready);return p};
 const shot=(p,t)=>p.evaluate(async t=>{await frame(t);return out45()||document.getElementById('c').toDataURL('image/jpeg',.94)},t).then(s=>Buffer.from(s.split(',')[1],'base64'));
 fs.mkdirSync(out,{recursive:true});
 if(mode==='stills'){const p=await mkp();for(const t of process.argv[3].split(','))fs.writeFileSync(`${out}/s_${(+t).toFixed(2).padStart(5,'0')}.jpg`,await shot(p,+t))}
 else if(mode==='range'){const[a,z]=process.argv[3].split('-').map(Number),ps=await Promise.all([1,2].map(mkp));await Promise.all(ps.map(async(p,q)=>{for(let i=a+q;i<=z;i+=2)fs.writeFileSync(`${out}/f_${String(i).padStart(5,'0')}.jpg`,await shot(p,i/FPS))}))}
 else{const N=Math.round(DUR*FPS),ps=await Promise.all([1,2,3,4].map(mkp));const per=Math.ceil(N/4);await Promise.all(ps.map(async(p,q)=>{for(let i=q*per;i<Math.min(N,(q+1)*per);i++){fs.writeFileSync(`${out}/f_${String(i).padStart(5,'0')}.jpg`,await shot(p,i/FPS))}}))}
 await b.close();srv.close()});
