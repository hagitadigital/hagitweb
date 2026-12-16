// node render.js out.mp4 | node render.js prefix 0,3,...
const {chromium}=require('playwright'); const F45=process.env.F45==='1'; const VH=F45?1350:1920; const {spawn}=require('child_process'); const path=require('path');
const R=__dirname, C='/tmp/claude-0/s/625403941794/scratchpad/story/caps/';
const [,,out,prev]=process.argv; const FPS=30, END=32, N=END*FPS;
const pad=n=>String(n).padStart(4,'0'), cl=(x,a,b)=>Math.max(a,Math.min(b,x));
const M=JSON.parse(require('fs').readFileSync(R+'/meta.json'));
const FLOOR=1800, Y0=820;
// [start,end,clip,firstFrame,centerX,height]
const HS=[[6,10,'956a',1,290,600],[10,14,'1648',25,170,660],[14,18,'3df1',1,200,560],[18,22,'07f5',30,200,560],[22,26,'41c1',1,0,430]];
function hag(t){
  const fr=(c,f)=>'file://'+R+'/cut/'+c+'/'+pad(cl(Math.round(f),1,151))+'.png';
  if(t<6.15){ const s=.575, k=cl((t-5.75)/.4,0,1);
    return {hag:fr('1d7f',1+t*30), hb:{x:460-283*s, y:Y0-563*s-k*50, w:960*s, h:960*s, op:1-k}}; }
  for(const [a,b,c,f0,cx,H] of HS){ if(t<a-.2||t>=b+.25) continue;
    const m=M[c], s=H/(m.bot-m.top), fin=cl((t-a-.1)/.35,0,1), fout=b>=26?cl((t-b+.05)/.3,0,1):cl((t-b+.05)/.25,0,1);
    const op=Math.min(fin,1-fout); if(op<=0) continue;
    const w=m.w*s, h=m.h*s, x=c==='41c1'?20:cx-m.cx*s, y=FLOOR-m.bot*s+(1-fin)*30;
    return {hag:fr(c,f0+(t-a)*30), hb:{x,y,w,h,op}}; }
  return {hb:{op:0}};
}
function src(i){
  const t=i/FPS, o={};
  Object.assign(o,hag(t));
  const ph=(d,a)=>'file://'+R+'/ph/'+d+'/'+pad(cl(Math.round((t-a)*FPS)+1,1,d==='oo'?180:120))+'.jpg';
  const cp=(d,a)=>'file://'+C+'r3-'+d+'/'+pad(cl(Math.round((t-a)*FPS)+15,0,149))+'.jpg';
  if(t<6.6) o.sP=ph('oo',0);
  if(t>=5.4&&t<10.6) o.sL=cp('rue',6);
  if(t>=9.4&&t<14.6) o.sT=cp('velune',10);
  if(t>=13.4&&t<18.6) o.sP=ph('bol',14);
  if(t>=17.4&&t<22.6) o.sL=cp('pm',18);
  if(t>=21.4) o.sP=ph('miel',22);
  const ci=cl(Math.round(30+(t-26.3)*FPS),0,150); o.stand='file://'+R+'/cut/07f5/'+pad(ci+1)+'.png';
  o.press=(ci>=62&&ci<=113)?Math.min(1,(ci-62)/4,(113-ci)/4):0;
  return o;
}
(async()=>{
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:VH},deviceScaleFactor:1});
  await p.goto('file://'+R+'/reel2.html',{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready);
  if(F45) await p.addStyleTag({content:'html,body{height:1350px!important;background:radial-gradient(120% 80% at 50% 58%,#F7F1E5 0%,#F2EBDC 55%,#E7DEC9 100%)!important}#stage{background:none!important;width:1080px;height:1920px;transform:translate(130px,-110px) scale(.76);transform-origin:0 0}'});
  const times=prev?prev.split(',').map(Number):null; let ff=null;
  if(!times){ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-i','-','-ss','0','-i',R+'/bouncy.mp3','-map','0:v','-map','1:a','-af',`afade=t=in:d=0.3,afade=t=out:st=${END-1.6}:d=1.6`,'-t',String(END),'-c:v','libx264','-preset','slow','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out]);ff.stderr.pipe(process.stderr);}
  const idx=times?times.map(s=>Math.round(s*FPS)):[...Array(N).keys()];
  for(const i of idx){ const s=src(i);
    await p.evaluate(async([t,s])=>{await window.render(t,s);},[i/FPS,s]);
    if(times){await p.screenshot({path:`${out}-${(i/FPS).toFixed(2)}.png`});continue;}
    const buf=await p.screenshot({type:'jpeg',quality:95}); if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r)); }
  if(ff){ff.stdin.end(); await new Promise(r=>ff.on('close',r));}
  await b.close(); console.log('done',out);
})();
