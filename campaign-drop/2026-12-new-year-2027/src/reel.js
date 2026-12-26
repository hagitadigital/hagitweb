const W=1080,H=1920,DUR=46.2,cv=document.getElementById('c'),X=cv.getContext('2d');
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),P=(t,a,b)=>cl((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eo=p=>1-Math.pow(1-p,3),eio=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2,back=p=>{const c=1.6;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)};
const off=()=>{const c=document.createElement('canvas');c.width=W;c.height=H;return c.getContext('2d')},O1=off(),O2=off();
const svgp=document.createElementNS('http://www.w3.org/2000/svg','path');
const mk=d=>{svgp.setAttribute('d',d);return{d,p:new Path2D(d),L:svgp.getTotalLength(),at:s=>{svgp.setAttribute('d',d);return svgp.getPointAtLength(s)}}};
const COL={velune:{ink:'#fff',ac:'#A81E4B'},oreva:{ink:'#4A2E22',ac:'#B4683F'},rosee:{ink:'#3B2E33',ac:'#C9878E'},unerased:{ink:'#3A2C30',ac:'#E08FA1',slv:'#FBF3E9'}};
const LOGO={},CLIP={},MISS=new Set(),SM=(()=>{const c=document.createElement('canvas');c.width=135;c.height=240;return c.getContext('2d')})();
/* fr(clip, seconds) -> frame image (24fps source); missing frames are collected and awaited by frame() */
function fr(n,s){const k=Math.max(1,Math.min(121,1+Math.round(s*24))),u=`clips/${n}/${String(k).padStart(3,'0')}.jpg`;if(CLIP[u]&&CLIP[u].ok)return CLIP[u];MISS.add(u);return null}
function vid(c,n,s,{z=1,fx=.5,fy=.5,blur=0,a=1}={}){const i=fr(n,s);if(!i||a<=0)return;c.save();c.globalAlpha*=a;c.drawImage(i,-(z-1)*W*fx,-(z-1)*H*fy,W*z,H*z);
  if(blur>0){SM.filter='blur(4px)';SM.drawImage(i,-5,-9,145,258);c.globalAlpha*=blur;c.imageSmoothingQuality='high';c.drawImage(SM.canvas,0,0,W,H)}c.restore()}
/* copper ring iris: the next world opens inside the studio ring */
function iris(cx,cy,r,draw,{w=16,b=46,ang=-.8}={}){if(r<=1)return;X.save();X.beginPath();X.arc(cx,cy,r,0,7);X.clip();draw();X.restore();copper(X,()=>{X.beginPath();X.arc(cx,cy,r,0,7);X.stroke()},w,0);if(b>0)ball(X,cx+Math.cos(ang)*r,cy+Math.sin(ang)*r,b)}
let studio,mono;
async function load(){
  for(const n of ['velune','oreva','unerased','rosee']){
    const h=document.createElement('div');h.style.cssText='position:absolute;visibility:hidden;width:900px';h.innerHTML=await(await fetch(n+'.svg')).text();document.body.append(h);
    const s=h.querySelector('svg'),vb=s.viewBox.baseVal,root=s.querySelector('g'),L=[];
    for(const g of root.children){
      if(g.tagName==='circle'){L.push({deg:1,x:+g.getAttribute('cx'),y:+g.getAttribute('cy'),r:50,w:20});continue}
      const bb=g.getBBox();const x=+(g.getAttribute('transform').match(/[-\d.]+/)[0]);
      L.push({x,bb,ps:[...g.querySelectorAll('path')].map(p=>({p:new Path2D(p.getAttribute('d')),L:p.getTotalLength(),f:p.getAttribute('fill'),s:p.getAttribute('stroke'),w:+p.getAttribute('stroke-width'),o:+(p.getAttribute('opacity')||1),cap:p.getAttribute('stroke-linecap')}))})}
    LOGO[n]={L,vb:{x:vb.x,w:vb.width},cap:n==='velune'?1434:630};h.remove()}
  const st=(await(await fetch('logo-hagit.svg')).text()).replace(/currentColor/g,'#4A2E22').replace('<svg ','<svg width="700" height="700" ');
  studio=new Image();studio.src='data:image/svg+xml,'+encodeURIComponent(st);await studio.decode();mono=new Image();mono.src='data:image/svg+xml,'+encodeURIComponent(st.replace(/#4A2E22/g,'#FBF1E4'));await mono.decode();
  await Promise.all(['300 80px Frank','500 80px Frank','500 80px Corm','40px Heebo'].map(f=>document.fonts.load(f,'אב27a')));
}
const col=(f,c)=>!f?c.ink:f.includes('--ac')?c.ac:f.includes('--slv')?c.slv:f.includes('--ln')?c.ink:f==='none'?null:f;
/* placement of letter i: line lockup, or row grid */
function linePos(n,i,y,w){const g=LOGO[n],s=w/g.vb.w,l=g.L[i];return{x:(W-w)/2+(l.x-g.vb.x)*s,y,s}}
function gridPos(n,i,rows,y0,dy,cap,colW){let k=0;for(let r=0;r<rows.length;r++)for(let c=0;c<rows[r];c++){if(k++===i){const g=LOGO[n],s=cap/g.cap,b=g.L[i].bb,cx=W/2+(c-(rows[r]-1)/2)*colW;return{x:cx-(b.x+b.width/2)*s,y:y0+r*dy,s}}}return null}
const lerp=(a,b,p)=>({x:mix(a.x,b.x,p),y:mix(a.y,b.y,p),s:mix(a.s,b.s,p)});
function letter(c,n,i,q,o={}){const l=LOGO[n].L[i],k=COL[n];c.save();c.globalAlpha*=o.a??1;c.translate(q.x,q.y);c.scale(q.s,-q.s);
  const ink=o.ink||k.ink;
  if(l.deg){c.restore();return}
  l.ps.forEach((p,j)=>{c.save();c.globalAlpha*=p.o;
    if(n==='velune'&&i===3){if(j===3){if((o.cap??0)>=1){c.restore();return}c.globalAlpha*=1-cl(o.cap??0);c.translate(0,(o.cap??0)*700)}
      if(j===4){const lv=o.fill??1;c.clip(p.p);c.beginPath();const top=mix(-40,690,lv);c.moveTo(300,-60);c.lineTo(300,top);for(let x=300;x<=1220;x+=40)c.lineTo(x,top+Math.sin(x/110+(o.t||0)*7)*34*(1-lv*.75));c.lineTo(1220,-60);c.fillStyle=k.ac;c.fill();c.restore();return}}
    if(o.draw!=null){c.lineWidth=(o.lw||3)/q.s;c.strokeStyle=ink;c.lineJoin='round';c.setLineDash([p.L*o.draw,p.L]);c.stroke(p.p);c.setLineDash([]);
      if(o.fillA){c.globalAlpha*=o.fillA;c.fillStyle=col(p.f,{...k,ink})||'#0000';if(p.f!=='none')c.fill(p.p)}}
    else{const f=col(p.f,{...k,ink});if(f){c.fillStyle=f;c.fill(p.p)}if(p.s){c.strokeStyle=col(p.s,k);c.lineWidth=p.w;c.lineCap='round';c.lineJoin='round';c.stroke(p.p)}}
    c.restore()});c.restore()}
function degree(c,n,y,w,a,ink){const g=LOGO[n],l=g.L[g.L.length-1],s=w/g.vb.w;if(a<=0)return;c.save();c.globalAlpha*=a;
  if(!l.deg){const q=linePos(n,g.L.length-1,y,w);letter(c,n,g.L.length-1,q,{ink})}
  else{c.strokeStyle=ink;c.lineWidth=l.w*s;c.beginPath();c.arc((W-w)/2+(l.x-g.vb.x)*s,y-l.y*s,l.r*s,0,7);c.stroke()}c.restore()}
function veil(c,a,f='#1b1410'){if(a<=0)return;c.save();c.globalAlpha*=a;c.fillStyle=f;c.fillRect(0,0,W,H);c.restore()}
/* the studio line: copper thread with the ball (carousel spec: halo + sphere) carrying the H emblem */
function ball(c,x,y,r=40,a=1){if(r<=0||a<=0)return;c.save();c.globalAlpha*=a;c.translate(x,y);c.shadowColor='rgba(62,40,24,.38)';c.shadowBlur=22;c.shadowOffsetY=8;c.fillStyle='rgba(246,239,229,.8)';c.beginPath();c.arc(0,0,r*1.35,0,7);c.fill();c.shadowColor='transparent';c.strokeStyle='#D8CCBD';c.lineWidth=1.5;c.stroke();
  const g=c.createRadialGradient(-r*.24,-r*.4,r*.05,0,0,r*1.05);g.addColorStop(0,'#F2C9A0');g.addColorStop(.32,'#C98552');g.addColorStop(.68,'#8A4F28');g.addColorStop(1,'#4E2A14');c.fillStyle=g;c.beginPath();c.arc(0,0,r,0,7);c.fill();
  c.imageSmoothingQuality='high';c.drawImage(mono,-r*.76,-r*.76,r*1.52,r*1.52);c.restore()}
function copper(c,go,w=8,lift=1){c.save();c.lineCap='round';c.lineJoin='round';if(lift){c.save();c.shadowColor='rgba(255,240,222,.85)';c.shadowBlur=14;c.strokeStyle='#C4765A';c.lineWidth=w;go();c.restore()}
  c.strokeStyle='#A85F40';c.lineWidth=w;go();c.strokeStyle='#C4765A';c.lineWidth=w*.74;go();c.translate(-w*.1,-w*.16);c.strokeStyle='#EDB794';c.lineWidth=w*.24;go();c.restore()}
function line(c,m,p,{w=9,from=0,tip=true,plain=null,r=46,lift=1}={}){if(p<=from)return;c.save();c.setLineDash([m.L*(p-from),m.L*2]);c.lineDashOffset=-m.L*from;
  if(plain){c.lineCap='round';c.strokeStyle=plain;c.lineWidth=w;c.stroke(m.p)}else copper(c,()=>c.stroke(m.p),w,lift);c.restore();
  if(tip&&!plain){const q=m.at(m.L*cl(p));ball(c,q.x,q.y,r)}}
function txt(c,s,x,y,size,{f='Frank',w=500,color='#fff',a=1,sh=0,dir='rtl'}={}){if(a<=0)return;c.save();c.globalAlpha*=a;c.direction=dir;c.textAlign='center';c.font=`${w} ${size}px ${f}`;if(sh){c.shadowColor='rgba(40,20,10,.55)';c.shadowBlur=sh}c.fillStyle=color;c.fillText(s,x,y);c.restore()}
/* word by word rise */
function words(c,s,x,y,size,t,t0,o={}){c.save();c.font=`${o.w||500} ${size}px Frank`;c.direction='rtl';const ws=s.split(' '),sp=size*.24,L=ws.map(w=>c.measureText(w).width);let cx=x+(L.reduce((a,b)=>a+b)+sp*(ws.length-1))/2;c.restore();
  ws.forEach((w,i)=>{const p=o.now?1:eo(P(t,t0+i*(o.st||.12),t0+i*(o.st||.12)+.5));txt(c,w,cx-L[i]/2,y+(1-p)*size*.5,size,{...o,a:p*(o.a??1)});cx-=L[i]+sp})}
const M={
 l1:mk('M1010 1660 C780 1690 420 1685 170 1660 C50 1645 60 1500 180 1300 C300 1120 640 1180 800 920 C880 790 860 600 905 505'),
 l2:mk('M-20 1180 C200 1080 380 1000 540 880 C600 830 610 812 640 806 C760 800 800 740 860 690 C930 640 990 640 985 690 C980 750 890 740 900 680 C910 610 1000 600 1020 670'),
 wave:mk('M-40 1010 C120 960 220 1060 380 1010 S640 960 780 1010 S1000 1060 1140 1000'),
 thru:mk('M-40 1500 C260 1300 180 900 520 960 C860 1020 700 1420 500 1300 C300 1170 620 640 860 620 C1010 610 1060 480 1140 380'),
 two:mk('M205 1085 C215 945 440 915 455 1075 C465 1200 260 1310 195 1420 C260 1385 340 1445 420 1430 C455 1424 475 1400 480 1380'),
 sev:mk('M875 1012 C830 1130 745 1260 720 1430'),
 tail:mk('M720 1430 C712 1490 800 1500 900 1490 C1055 1480 1055 1690 900 1690 C640 1700 420 1680 230 1690'),
 zig:mk('M-80 420 C300 330 800 330 1160 430 C1190 640 700 620 -60 700 C-120 900 600 860 1140 960 C1180 1180 500 1140 -60 1230 C-100 1430 600 1400 1140 1490 C1180 1700 500 1690 -80 1740')
};
const SUB=[[2.15,3.85,'הקו הפך לרעיון'],[4.15,6.7,'והרעיון גדל לעולם מותג שלם'],[7.1,10.6,'עם לוגו, סיפור, שפה וצבעים משלו'],[11.65,12.9,'ואז נפתח עוד עולם'],[15.6,16.8,'מתוך טיפה אחת'],[18.5,19.35,'ועוד אחד'],[20.25,21.45,'מתוך מחק קטן'],[24.2,26.2,'לכל עולם נכנסתי פנימה'],[26.75,28.4,'עד שמצאתי את הקול שלו'],[28.85,31.35,'ואת הקול הזה נתתי לסוכן חכם'],[31.5,33.1,'שמדבר בשם המותג'],[34.75,36.1,'עכשיו 2027 בפתח'],[36.45,37.15,'עכשיו 2027 בפתח'],[37.8,40.05,'ועל השולחן שלי מחכה קו חדש']];
const F45=location.search.includes('45'),F=(a,b)=>F45?b:a,HO=F45?1350:1920;
/* 4:5 camera: top edge of the 1350 window, [time, y] */
const CAM=[[0,350],[2,350],[4.3,290],[5.4,240],[6.3,70],[6.9,70],[7.3,215],[8.9,215],[9.7,70],[11.2,70],[12,100],[14.2,100],[15.1,230],[15.7,200],[19.6,190],[20,330],[21.6,330],[23,250],[24.6,250],[25.1,110],[25.4,110],[26,200],[33.4,200],[34,300],[36.2,300],[37,367],[42.6,367],[43.6,245],[99,245]];
const camY=T=>{let i=0;while(T>=CAM[i+1][0])i++;return mix(CAM[i][1],CAM[i+1][1],eio(P(T,CAM[i][0],CAM[i+1][0])))};
function sub(t){const yc=F45?(t>36.6?1590:camY(t)+1285):1630;for(const[a,b,s]of SUB)if(s&&t>=a-.05&&t<b+.15){const al=Math.min(P(t,a-.05,a+.15),1-P(t,b,b+.15));X.save();X.globalAlpha=al;X.font='500 50px Frank';X.direction='rtl';const w=X.measureText(s.replace('2027','0000')).width+64,onPaper=t>27.3&&!(t>33.75&&t<36.35);
  if(!onPaper){X.fillStyle='rgba(30,18,14,.42)';X.beginPath();X.roundRect(W/2-w/2,yc-42,w,84,42);X.fill()}
  X.restore();X.save();X.globalAlpha=al;X.direction='rtl';X.textAlign='center';X.font='500 50px Frank, Heebo';X.fillStyle=onPaper?'#4A2E22':'#fff';X.fillText(s,W/2,onPaper&&!F45?1800:yc+17);X.restore()}}

function S1(t){ // the line
  if(t<2.4)vid(X,'01-desk',t*1.9,{z:1+.02*t,fx:.9,fy:.3});if(t>1.95)vid(X,'02-sucked',Math.max(0,t-2.2)*.95,{z:1.045+.02*P(t,2,4.3),fx:.9,fy:.35,a:P(t,1.95,2.35)});
  X.save();const g=X.createLinearGradient(0,1200,0,1920);g.addColorStop(0,'rgba(30,16,10,0)');g.addColorStop(1,'rgba(30,16,10,.62)');X.fillStyle=g;X.fillRect(0,1200,W,720);X.restore();
  if(t<2.1){const a=1-P(t,1.85,2.1);X.save();X.globalAlpha=a;txt(X,'הכול התחיל',W/2,1400,170,{sh:24});txt(X,'מקו אחד.',W/2,1555,170,{sh:24});X.restore();line(X,M.l1,.26+.74*eio(P(t,0,1.7)))}
  else{X.save();X.globalAlpha=1-P(t,4.05,4.3);line(X,M.l2,eio(P(t,2.15,3.6)),{tip:t<=3.6});X.restore();if(t>3.6){const q=M.l2.at(M.l2.L),k=eio(P(t,3.8,4.3));ball(X,mix(q.x,960,k),mix(q.y,677,k),44)}}}
const KF=(k,s)=>{let i=0;while(i<k.length-2&&s>k[i+1][0])i++;const a=k[i],b=k[i+1],u=cl((s-a[0])/(b[0]-a[0]));return a.map((v,j)=>mix(v,b[j],u))};
const POOL=[[.29,918,675,135,190],[.79,907,662,150,205],[1.125,829,648,170,230],[1.375,818,675,205,270],[1.625,753,688,257,340],[1.79,715,770,330,437],[1.96,635,742,405,513],[2.125,594,880,620,790],[2.4,554,918,1350,1650]];
function Dive(T){
  const s=.05+4.65*Math.pow(P(T,5,6.45),1.05);
  if(T<5.2)vid(X,'02-sucked',2+(T-4.3)*3.6,{z:mix(1.065,1,eio(P(T,4.3,5))),fx:.9,fy:.35});if(T>5)vid(X,'03-legs',s,{a:P(T,5,5.13)});
  const k=KF(POOL,s),a0=-2.2,sw=eio(P(T,4.75,5.75))*6.283,at=a=>[k[1]+Math.cos(a)*k[3],k[2]+Math.sin(a)*k[4]],b=at(a0+sw+T*1.5-7);
  if(k[3]<1300){if(sw>0)copper(X,()=>{X.beginPath();X.ellipse(k[1],k[2],k[3],k[4],0,a0+T*1.5-7,a0+T*1.5-7+sw);X.stroke()},mix(8,20,P(s,1,2.2)),0);const j=eio(P(T,4.3,4.8));ball(X,mix(960,b[0],j),mix(677,b[1],j),mix(44,64,P(s,1.2,2.2)))}
}
function S2(t){ // VELUNE
  const T=t+.45,s6=.1+(T-10.75)*2.8;
  const big=eo(P(t,6.5,6.9))*(1-eio(P(t,8.6,9.3)));if(t<9)vid(X,'04-land',(t-5.95)*1.1,{blur:big});if(t>8.6&&T<10.9)vid(X,'05-seated',1.3+(t-8.6)*2.1,{a:P(t,8.6,9),blur:big});if(T>10.75)vid(X,'06-track',s6,{a:P(T,10.75,10.9)});veil(X,big*.28,'#123a66');if(T>10.75&&s6>2.6)return;X.save();if(T>10.75)X.translate(-1100*Math.pow(P(s6,1.7,2.55),1.5),0);
  const col=eio(P(t,8.6,9.35)),wL=F(900,740),yL=F(1500,1305);
  const rows=[2,2,2];
  if(t>6.3&&t<9)line(X,M.wave,eio(P(t,6.3,7.2)),{w:8,from:eio(P(t,7.3,8.3))});
  for(let i=0;i<6;i++){const a=gridPos('velune',i,rows,F(620,600),F(470,410),350,440),b=linePos('velune',i,yL,wL),q=lerp(a,b,eio(P(t,8.55+i*.04,9.25+i*.04)));
    const p=eo(P(t,6.75+[0,.1,.2,0,.3,.4][i],7.45+[0,.1,.2,0,.3,.4][i]));if(p<=0)continue;
    X.save();X.shadowColor='rgba(10,40,80,.4)';X.shadowBlur=20;
    if(i===3){letter(X,'velune',i,q,{t,draw:t<7.6?p:null,lw:6,fillA:P(t,7.2,7.6),fill:eio(P(t,7.4,8.35)),cap:1-(t<7.9?0:back(P(t,7.9,8.3)))})}
    else if(p<1){X.beginPath();X.rect(0,a.y-430,W,432);X.clip();letter(X,'velune',i,{...q,y:q.y+(1-p)*400})}else letter(X,'velune',i,q);
    X.restore();
    if(col<.05&&p>0){O1.clearRect(0,0,W,H);O1.save();O1.translate(0,a.y+8);O1.scale(1,-.3);O1.translate(0,-a.y);letter(O1,'velune',i,a,{t,fill:eio(P(t,7.4,8.35)),cap:1-(t<7.9?0:back(P(t,7.9,8.3)))});O1.restore();
      X.save();X.globalAlpha=.24*p;for(let y=0;y<120;y+=6){const yy=a.y+8+y;X.globalAlpha=.26*p*(1-y/120);X.drawImage(O1.canvas,0,yy,W,6,Math.sin(y*.12+t*5)*(3+y*.09),yy,W,6)}X.restore()}}
  degree(X,'velune',yL,wL,P(t,9.4,9.7),'#fff');X.restore()}
const RIM=[[2.3,1500,930,563],[2.46,1342,915,563],[2.96,890,909,563],[3.3,690,920,540],[3.7,569,925,517],[3.85,540,922,516]];
function SR(t){ // ROSEE: her flight lands on the clock, the line runs its rim, five letters on five hours, then the ring becomes the O
  const T=t+.5,g=LOGO.rosee,s6=.1+(T-10.75)*2.8,s9=.3+(T-14.2)*2.6;
  if(T<12.2)S2(T-.45);if(T>12.05&&t<12.3)vid(X,'07-clock',(T-12.05)*.9,{a:P(T,12.05,12.2)});if(t>12.05)vid(X,'08-notice',.9+(t-12.05)*2.25,{a:P(t,12.05,12.3)});if(T>14.15)vid(X,'09-follow3879',s9,{a:P(T,14.15,14.35)});
  if(s6<2.35)return;const kk=KF(RIM,s6),K={x:kk[1],y:kk[2],r:kk[3]},sw=eio(P(T,11.5,12.35))*6.283;
  // clock ring -> O
  const m=eio(P(t,12.75,13.3)),lb=g.L[1].bb,oq=linePos('rosee',1,F(1600,1415),900),oc={x:oq.x+(lb.x+lb.width/2)*oq.s,y:oq.y-(lb.y+lb.height/2)*oq.s,r:lb.width/2*oq.s*.92};
  const x=mix(K.x,oc.x,m),y=mix(K.y,oc.y,m),r=mix(K.r,oc.r,m),a=1-P(t,13.3,13.6),off=1-P(t,13.95,14.4);
  if(a>0){X.save();X.globalAlpha=a;copper(X,()=>{X.beginPath();X.arc(x,y,r,Math.PI,Math.PI+sw+.001);X.stroke()},mix(12,9,m),0);const an=Math.PI+sw+eio(P(t,11.85,13))*6.283;ball(X,x+Math.cos(an)*r,y+Math.sin(an)*r,mix(46,8,m));X.restore()}
  // the ring fills up into the dew drop: horizon first, light last
  if(t>13.15){const up=eio(P(t,13.15,13.6)),R1=oc.r*1.25;X.save();X.globalAlpha=off;X.beginPath();X.rect(oc.x-R1,oc.y+R1-2*R1*up,2*R1,2*R1*up);X.clip();X.shadowColor='rgba(255,240,240,.9)';X.shadowBlur=18;letter(X,'rosee',1,oq);X.restore()}
  // letters tick in on the five products
  const HR=[[540,455],null,[925,745],[762,F(1262,1210)],[318,F(1262,1210)]],hh=[0,0,1,2,3];
  for(let i=0;i<5;i++){if(i===1)continue;const l=g.L[i],s=250/g.cap,t0=11.5+hh[i]*.16,q0={x:HR[i][0]-(l.bb.x+l.bb.width/2)*s,y:HR[i][1]+125,s},f=eio(P(t,12.65+hh[i]*.06,13.25+hh[i]*.06)),p2=back(P(t,t0,t0+.28));if(t<t0)continue;
    const q=lerp(q0,linePos('rosee',i,F(1600,1415),900),f);X.save();X.globalAlpha=P(t,t0,t0+.1)*off;X.translate(HR[i][0],HR[i][1]);const k=mix(p2,1,f);X.scale(k,k);X.translate(-HR[i][0],-HR[i][1]);X.shadowColor='rgba(255,235,235,.9)';X.shadowBlur=22;letter(X,'rosee',i,q);X.restore()}
  degree(X,'rosee',F(1600,1415),900,P(t,13.45,13.65)*off,COL.rosee.ac)}
const s13=T=>T<20.4?Math.max(0,.2+(T-19.1)*2.6):Math.min(5,3.58+(T-20.4)*.35);
function S3(t){ // OREVA, the O is a portal
  const pt=eo(P(t,12.1,12.4))*(1-eio(P(t,13.75,14.4)));
  const T=t+3.5,ore=()=>{if(t<14.8)vid(X,'11-cleardrop',(t-11.75)*1.72);if(t>14.5&&t<15.8)vid(X,'12-serum',.4+(t-14.5)*3.3,{a:P(t,14.5,14.8)});if(t>15.6)vid(X,'13-follow3950',s13(T),{a:P(t,15.6,15.75)})};
  if(t<12.3)vid(X,'09-follow3879',.3+(T-14.2)*2.6);if(t>12){X.save();X.globalAlpha=P(t,12,12.3);ore();X.restore()}
  const c={x:540,y:830},g=LOGO.oreva,b=g.L[0].bb,sB=880/b.width,big={x:c.x-(b.x+b.width/2)*sB,y:c.y+(b.y+b.height/2)*sB,s:sB},wL=900,yL=F(1500,1370);
  const mv=eio(P(t,13.75,14.45)),q=lerp(big,linePos('oreva',0,yL,wL),mv),R=b.width/2*q.s*.86,cx=q.x+(b.x+b.width/2)*q.s,cy=q.y-(b.y+b.height/2)*q.s;
  if(pt>0){O1.clearRect(0,0,W,H);O1.fillStyle='#F6E6DA';O1.fillRect(0,0,W,H);vid(O1,'11-cleardrop',(t-11.75)*1.72,{blur:1});veil(O1,.55,'#F6E6DA');O1.save();O1.globalCompositeOperation='destination-out';O1.beginPath();const k=eo(P(t,12.9,13.5));O1.globalAlpha=1;O1.arc(cx,cy+30*q.s,R*k,0,7);O1.fill();O1.restore();X.save();X.globalAlpha=pt;X.drawImage(O1.canvas,0,0);X.restore()}
  X.save();X.globalAlpha=1-P(t,15.7,16.05);const s=eio(P(t,12.2,13.4));if(s>0){const a0=-.95,ang=a0-s*6.4;X.save();if(s<1){X.beginPath();X.moveTo(cx,cy);X.arc(cx,cy,1400,a0+.02,ang,true);X.closePath();X.clip()}
    letter(X,'oreva',0,q);X.restore();
    // liquid highlight on the brush ring
    X.save();X.globalAlpha=.55*(1-mv);X.strokeStyle='#FFE3CC';X.lineWidth=5;X.lineCap='round';X.shadowColor='#fff';X.shadowBlur=14;X.beginPath();X.arc(cx-6,cy+34*q.s,R*1.09,ang+.15,Math.min(ang+1.2,a0),false);if(s>.1)X.stroke();X.restore();
    if(s<1){const r=R*1.08,dx=cx+Math.cos(ang)*r,dy=cy+Math.sin(ang)*r+25*q.s;ball(X,dx,dy,44*eo(P(t,12.2,12.4)))}}
  for(let i=1;i<5;i++){const p=eo(P(t,14.2+i*.11,14.75+i*.11));if(p<=0)continue;const l=linePos('oreva',i,yL,wL);X.save();X.filter=p<1?`blur(${(1-p)*14}px)`:'none';letter(X,'oreva',i,{...l,x:l.x-(1-p)*130},{a:p});X.restore()}
  degree(X,'oreva',yL,wL,P(t,15,15.25),COL.oreva.ink);X.restore();
}
function erAt(q){const l=M.zig.L*cl(q,.0001,.999),a=M.zig.at(l),b=M.zig.at(Math.min(M.zig.L,l+14));return{x:a.x,y:a.y,r:Math.atan2(b.y-a.y,b.x-a.x)}}
function S4(t){ // UNERASED, rub the paper away, world appears
  if(t<19.1)vid(X,'13-follow3950',s13(t+3.85));if(t>18.8)vid(X,'14-shadow',(t-18.8)*.8,{z:1+.02*P(t,18.8,20.35),a:P(t,18.8,19.1)});
  const n='unerased',rows=[3,3,2],e=eio(P(t,17.35,18.95)),g8=i=>gridPos(n,i,rows,690,430,300,330),paper=P(t,16.05,16.3);
  if(paper>0&&e<1){O1.clearRect(0,0,W,H);O1.fillStyle='#F3E9DB';O1.fillRect(0,0,W,H);O1.strokeStyle='rgba(120,90,70,.05)';O1.lineWidth=2;for(let i=0;i<90;i++){O1.beginPath();O1.moveTo((i*197)%W,(i*331)%H);O1.lineTo((i*197)%W+60,(i*331)%H+((i%5)-2)*4);O1.stroke()}
    O1.strokeStyle='rgba(90,60,60,.18)';for(let r=0;r<3;r++){O1.beginPath();O1.moveTo(60,690+430*r+4);O1.lineTo(60+960*eo(P(t,16.1+r*.1,16.7+r*.1)),690+430*r+4);O1.stroke()}
    for(let i=0;i<7;i++){const p=P(t,16.15+i*.09,16.85+i*.09);for(let k=0;k<3;k++){const q=g8(i);letter(O1,n,i,{...q,x:q.x+[0,3,-2][k],y:q.y+[0,-2,3][k]},{draw:eo(p),lw:[3.4,1.7,1.2][k],ink:['#5a4a4c','#8d7b7a','#a99795'][k]})}
      // hatch fill
      const h=P(t,16.6+i*.06,17.15+i*.06);if(h>0){const q=g8(i),l=LOGO[n].L[i];O1.save();O1.translate(q.x,q.y);O1.scale(q.s,-q.s);O1.clip(l.ps[0].p);O1.strokeStyle='rgba(90,74,76,.6)';O1.lineWidth=2.2/q.s;O1.beginPath();for(let y=-100;y<900*h;y+=17){O1.moveTo(l.bb.x-50,y-60);O1.lineTo(l.bb.x+l.bb.width+50,y+90)}O1.stroke();O1.restore()}}
    if(e>0){O1.save();O1.globalCompositeOperation='destination-out';O1.strokeStyle='#000';O1.lineCap='round';O1.lineJoin='round';O1.lineWidth=330;O1.filter='blur(9px)';O1.setLineDash([M.zig.L*e,M.zig.L*2]);O1.stroke(M.zig.p);O1.restore()}
    X.save();X.globalAlpha=paper*(1-P(t,18.55,18.93));X.drawImage(O1.canvas,0,0);X.restore()}
  // crumbs
  if(e>0)for(let i=0;i<70;i++){const k=i/70;if(e<k)continue;const a=erAt(k),tk=17.35+1.6*(k<.5?Math.cbrt(k/4):1-Math.cbrt((1-k)*2)/2),dt=t-tk;if(dt<0||dt>1.4)continue;X.save();X.globalAlpha=1-dt/1.4;X.translate(a.x+((i*73)%160-80)*(1+dt),a.y+((i*37)%100-50)+500*dt*dt+30*dt);X.rotate(i+dt*4);X.fillStyle=i%3?'#E08FA1':'#c9737f';X.beginPath();X.roundRect(-9,-3.5,18+(i%4)*3,7,4);X.fill();X.restore()}
  // the D: draws itself, erases, then takes its place
  const yL=F(1590,1480),wL=930,home=g8(7),b=LOGO[n].L[7].bb,cen=q=>({x:q.x+(b.x+b.width/2)*q.s,y:q.y-(b.y+b.height/2)*q.s}),fin=linePos(n,7,yL,wL),hc=cen(home),fc=cen(fin);
  const ap=back(P(t,16.85,17.15));if(t>16.85){let x,y,r=0,s;
    const go=eio(P(t,17.12,17.4));if(t<19){const k=erAt(e);x=mix(hc.x,k.x,go);y=mix(hc.y,k.y,go);r=go*(Math.sin(t*26)*.1-.3);s=home.s*(1-.1*go)}
    const f=eio(P(t,18.9,19.45));if(f>0||t>=19){const k=erAt(1);x=mix(k.x,fc.x,f);y=mix(k.y,fc.y,f);r=mix(-.3,0,f)-Math.sin(f*Math.PI)*1.2;s=mix(home.s*.9,fin.s,f)}
    X.save();X.translate(x,y);X.rotate(r);X.scale(ap,ap);X.shadowColor='rgba(80,30,30,.35)';X.shadowBlur=t<19.4?26:0;letter(X,n,7,{x:-(b.x+b.width/2)*s,y:(b.y+b.height/2)*s,s});X.restore()}
  // un-erased: the name comes back, from the D outward
  for(let i=0;i<7;i++){const d=19.4+(6-i)*.07,p=P(t,d,d+.45);if(p<=0)continue;const q=linePos(n,i,yL,wL);letter(X,n,i,q,{draw:eo(p),lw:2.2,fillA:eo(P(t,d+.15,d+.55))})}
  degree(X,n,yL,wL,P(t,20.1,20.3),COL.unerased.ink);
}
function S5(t){ // ring inside ring: through every world, no hard cuts
  const C=[['14-shadow',1.24,.35,.62],['05-seated',2.5,.55,.2],['08-notice',2.5,.75,.2],['11-cleardrop',1.7,.6,.35],['14-shadow',3.3,.66,.52]],st=.46,t0=20.35;
  const at=k=>{const l=t-(t0+k*st),[n,s,fx,fy]=C[k],z=1.02+Math.pow(cl(l/.95),2)*.9;vid(X,n,s+Math.max(0,l)*(k===0?.8:1.5),{z,fx,fy})};
  let k=Math.max(0,Math.min(4,Math.floor((t-t0)/st)));at(Math.max(0,k-1));
  if(k>0){const pr=C[k-1],r=Math.pow(eio(P(t,t0+k*st,t0+k*st+.44)),1.1)*1750;iris(W*pr[2],H*pr[3],r,()=>at(k),{w:20,b:54,ang:t*4})}
}
function S6(t){ // 2027
  X.fillStyle='#F5EBDF';X.fillRect(0,0,W,H);const g=X.createRadialGradient(540,800,80,540,900,1200);g.addColorStop(0,'rgba(255,252,246,.95)');g.addColorStop(1,'rgba(236,214,196,.75)');X.fillStyle=g;X.fillRect(0,0,W,H);if(F45&&t>=24.08){const z=mix(1,.92,eio(P(t,24.1,24.9)))/1;X.translate(540,1042);X.scale(z,z);X.translate(-540,-1042)}
  const w=1;if(w<1){X.save();X.fillStyle='#DE93A4';X.beginPath();X.rect(0,0,W,H);X.moveTo(540+1200*w,900);X.arc(540,900,1200*w,0,Math.PI*2,true);X.fill('evenodd');X.restore()}
  const end=eio(P(t,30.35,31.1));X.save();X.translate(540,880);X.scale(mix(1,.42,end),mix(1,.42,end));X.translate(-540,-880-0);X.translate(0,mix(0,-900,end));
  // 2 = glass filled with VELUNE
  {const a=P(t,24.1,24.9);O1.clearRect(0,0,W,H);O1.font='500 1060px Corm';O1.textAlign='center';O1.fillStyle='#000';O1.fillText('2',325,830);O1.globalCompositeOperation='source-in';const lv=mix(850,500,eio(P(t,24.6,25.9)));O1.fillStyle='#D5E3EE';O1.fillRect(0,0,W,H);O1.globalCompositeOperation='source-atop';O1.fillStyle=COL.velune.ac;O1.beginPath();O1.moveTo(0,H);O1.lineTo(0,lv);for(let x=0;x<=600;x+=20)O1.lineTo(x,lv+Math.sin(x/38+t*5)*11);O1.lineTo(600,H);O1.fill();O1.globalCompositeOperation='source-over';
   X.save();X.globalAlpha=a;X.drawImage(O1.canvas,0,0);X.font='500 1060px Corm';X.textAlign='center';X.lineWidth=5;X.strokeStyle='#2C4A6E';X.setLineDash([2600*eo(a),2600]);X.strokeText('2',325,830);X.restore()}
  // 0 = the OREVA stroke
  {const s=eio(P(t,24.4,25.25)),b=LOGO.oreva.L[0].bb,sc=430/b.height,cx=755,cy=622;if(s>0){X.save();if(s<1){X.beginPath();X.moveTo(cx,cy);X.arc(cx,cy,600,-.93,-.95-s*6.3,true);X.closePath();X.clip()}letter(X,'oreva',0,{x:cx-(b.x+b.width/2)*sc,y:cy+(b.y+b.height/2)*sc,s:sc});X.restore()}}
  // 2 = the line itself
  if(t>25.65)line(X,M.two,eio(P(t,25.65,26.6)),{w:20,r:36*(1-P(t,26.6,26.9)),lift:0});
  // 7 = the eraser and a pencil stroke
  {const p=back(P(t,25.8,26.25));if(t>25.8){X.save();X.translate(770,1010);X.rotate(-.05);X.scale(p,p);X.shadowColor='rgba(90,40,40,.25)';X.shadowBlur=18;X.fillStyle='#E08FA1';X.beginPath();X.roundRect(-190,-50,240,100,[50,0,0,50]);X.fill();X.shadowBlur=0;X.fillStyle='#FBF3E9';X.strokeStyle='#3A2C30';X.lineWidth=5;X.beginPath();X.rect(-10,-52,150,104);X.fill();X.stroke();X.fillStyle='#3A2C30';X.font='500 25px Corm';X.textAlign='center';X.direction='ltr';X.fillText('UNERASED',65,8,128);X.restore()}
   const q=eio(P(t,26.2,26.8));for(let k=0;k<5;k++){X.save();X.translate((k-2)*5.5,0);line(X,M.sev,q,{plain:['#8d7b7a','#5a4a4c','#4a3c3e','#5a4a4c','#8d7b7a'][k],w:5.5});X.restore()}}
  X.restore();
  // the new line, still open
  if(t<30.9){X.save();X.globalAlpha=1-P(t,30.35,30.8);const p=eio(P(t,26.9,28.6))*.99;if(p>0){line(X,M.tail,p,{w:9,tip:false,lift:0});const q=M.tail.at(M.tail.L*p),k=(t*1.1)%1;X.save();X.globalAlpha*=(1-k)*.8;X.strokeStyle='#C4765A';X.lineWidth=3;X.beginPath();X.arc(q.x,q.y,54+k*46,0,7);X.stroke();X.restore();if(t<30.35)ball(X,q.x,q.y,40)}X.restore()}
  // question, then close
  if(t>28.75){const y=mix(1610,960,end);words(X,'מה יהיה העולם שלכם?',W/2,t<30.35?1610:y,104,t,28.85,{color:'#4A2E22',st:.2})}
  if(t>30.9){const a=eo(P(t,31.0,31.6));X.save();X.globalAlpha=a;copper(X,()=>{X.beginPath();X.moveTo(540-190*a,1020);X.lineTo(540+190*a,1020);X.stroke()},7,0);X.restore();words(X,'שנה חדשה. עולם חדש.',W/2,1135,66,t,31.1,{color:'#7a5a48',w:300,st:.1});
    txt(X,'hagitantebi.co.il',W/2,1530,42,{f:'Corm',color:'#4A2E22',a:eo(P(t,31.7,32.3)),dir:'ltr'})}}
let ENV=[];const env=t=>{const i=t*30,a=Math.floor(i),f=i-a;return mix(ENV[a]||0,ENV[a+1]||0,f)};
const BUB=(()=>{const m=mk('M190 1215 L225 1120 H180 Q100 1120 100 1040 V740 Q100 660 180 660 H900 Q980 660 980 740 V1040 Q980 1120 900 1120 H330 Z'),N=240,a=[];for(let i=0;i<=N;i++){const q=m.at(m.L*((i/N+.0)%1));a.push([q.x,q.y])}return a})();
function S7(t){ // the voice, then the agent that speaks it
  const w=eio(P(t,23.05,23.75));if(w<1)vid(X,'14-shadow',Math.min(5,3.3+(t-22.19)*1.5),{z:1.02+Math.pow(cl((t-22.19)/.95),2)*.9,fx:.66,fy:.52});
  const paper=()=>{X.fillStyle='#F5EBDF';X.fillRect(0,0,W,H);const g=X.createRadialGradient(540,850,80,540,900,1200);g.addColorStop(0,'rgba(255,252,246,.95)');g.addColorStop(1,'rgba(236,214,196,.75)');X.fillStyle=g;X.fillRect(0,0,W,H)};
  if(w<1){iris(720,980,w*1700,paper,{w:20,b:0});if(t<23.3)return}else paper();
  const m=eio(P(t,25.0,25.9)),out=eio(P(t,29.25,29.8)),dr=eo(P(t,23.3,23.8)),N=240,pts=[];
  for(let i=0;i<=N;i++){const u=i/N,x=mix(-30,960,u),d=Math.abs(u-.5)*2,e=env(t+3.85-d*.32)*(1-d*.72)*Math.min(1,(1-u)*9),y=890+Math.sin(u*46-t*9)*e*430*(1-P(t,24.75,25.2))*(.75+.25*Math.sin(u*17+t*3));
    let bx=mix(x,BUB[i][0],m),by=mix(y,BUB[i][1],m);const k=1-out;bx=mix(540,bx,k);by=mix(890,by,k);pts.push([bx,by])}
  const n=Math.max(1,Math.round(N*dr)),go=()=>{X.beginPath();for(let i=0;i<=n;i++)X.lineTo(...pts[i]);X.stroke()};
  if(m>0&&out<1){X.save();X.globalAlpha=m*(1-out);X.fillStyle='#FFFDF9';X.shadowColor='rgba(120,70,40,.18)';X.shadowBlur=40;X.beginPath();pts.forEach(p=>X.lineTo(...p));X.fill();X.restore()}
  if(out<1)copper(X,go,9,0);
  const u=eo(P(t,25.5,25.9))*(1-P(t,29.1,29.4));if(u>0){X.save();X.globalAlpha=u;X.fillStyle='#E9DCCB';X.beginPath();X.roundRect(600,470+(1-u)*40,380,110,[55,55,14,55]);X.fill();X.restore();txt(X,'היי, מי כאן?',790,540+(1-u)*40,50,{f:'Heebo',w:400,color:'#6B563F',a:u})}
  const ta=1-P(t,29.0,29.25);
  if(t>25.9&&t<26.45)for(let i=0;i<3;i++){X.fillStyle='#C4765A';X.globalAlpha=.35+.65*Math.max(0,Math.sin(t*11-i*.9));X.beginPath();X.arc(590-i*50,890,13,0,7);X.fill();X.globalAlpha=1}
  if(t>=26.45){const type=(s,t0,rate,x,y,size,o)=>{const k=Math.floor(cl((t-t0)*rate,0,s.length));if(k>0){X.save();X.font=`${o.w} ${size}px Frank`;X.direction='rtl';X.textAlign='right';X.fillStyle=o.color;X.globalAlpha=ta;X.fillText(s.slice(0,k),x,y);X.restore()}};
    type('הקול של',26.45,15,900,845,132,{w:500,color:'#4A2E22'});type('המותג שלכם.',26.95,15,900,985,132,{w:500,color:'#C4765A'});type('במה אפשר לעזור?',27.9,20,900,1070,52,{w:300,color:'#7a5a48'})}
  const q=pts[n];ball(X,q[0],q[1],mix(40,40,m)*(1-P(t,29.75,29.95)*0))}
/* the ball leaves the open line, rolls to the centre and opens into the studio logo */
function finale(t){if(t<30.35)return;const p=eio(P(t,30.35,31.25)),q=M.tail.at(M.tail.L*.99),x=mix(q.x,540,p),y=mix(q.y,1345,p)-Math.sin(p*Math.PI)*70,r=mix(40,116,p)*(1+.05*Math.sin(P(t,31.2,31.5)*Math.PI)),o=eio(P(t,31.5,32.0));
  if(o>0){X.save();X.globalAlpha=o;X.drawImage(studio,540-118,1345-118,236,236);X.restore()}
  X.save();X.translate(x,y);X.rotate((1-p)*-Math.PI*2);ball(X,0,0,r,1-o);X.restore()}
/* one ball all the way: out of the bubble, around the 0, down into the 2 */
function twoBall(t){if(t>=25.65)return;const r=228,cx=755,cy=622,a=-.94,sx=cx+Math.cos(a)*r,sy=cy+Math.sin(a)*r,e=M.two.at(0),p=eio(P(t,24.0,24.4)),s=eio(P(t,24.4,25.25)),q=eio(P(t,25.25,25.65));
  const T=t+12.5,z=ZP(T),dx=z.x+29*z.z,dy=z.y-33*z.z;let x,y;if(p<1){x=mix(dx,sx,p);y=mix(dy,sy,p)}else if(s<1){x=cx+Math.cos(a-s*6.283)*r;y=cy+Math.sin(a-s*6.283)*r}else{x=mix(sx,e.x,q);y=mix(sy,e.y,q)-Math.sin(q*Math.PI)*60}
  ball(X,x,y,(T<36.6?Math.min(40,11*z.z):mix(40,36,q))*back(P(T,35.4,35.7)))}
const ZP=T=>{const e=Math.pow(P(T,35.75,36.6),2.2);return{z:1+8*e,x:mix(950,540,Math.min(1,e*2.2)),y:mix(650,890,Math.min(1,e*2.2))}};
function S8(T){const o=eio(P(T,33.5,34.15)),d=()=>{const q=ZP(T);X.save();X.translate(q.x,q.y);X.scale(q.z,q.z);X.translate(-950,-650);vid(X,'15-push',Math.min(5,1.5+(T-33.5)*1.6));X.restore()};
  if(o<1){S7(T-3.85);iris(540,890,o*1750,d,{w:18,b:50,ang:T*4})}else d();
  if(T>36.2){X.save();X.globalAlpha=P(T,36.2,36.58);S6(T-12.5);X.restore()}}
let LASTT=0;function render(T){LASTT=camY(T);X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.filter='none';X.clearRect(0,0,W,H);const u=T-3.85;
  if(T<4.3)S1(T);else if(T<6.45)Dive(T);else if(T<11.4)S2(T-.45);else if(T<15.55)SR(T-.5);else if(T<19.9)S3(T-3.5);else if(u<20.35)S4(u);else if(u<23.05)S5(u);else if(T<33.5)S7(u);else if(T<36.58)S8(T);else{X.save();S6(T-12.5);finale(T-12.5)}
  if(T>35.4)twoBall(T-12.5);
  if(u>20.35&&u<20.9){const k=1-P(u,20.35,20.8);X.save();X.globalAlpha=k;for(let i=0;i<8;i++)letter(X,'unerased',i,linePos('unerased',i,F(1590,1480),930));X.restore()}
  if(T>=36.58)X.restore();sub(T)}
/* render, load whatever frames were missing, render again */
async function frame(t){for(let k=0;k<4;k++){MISS.clear();render(t);if(!MISS.size)return;await Promise.all([...MISS].map(async u=>{const i=new Image();i.src=u;await i.decode();i.ok=1;CLIP[u]=i}));const ks=Object.keys(CLIP);if(ks.length>90)for(const u of ks.slice(0,ks.length-60))if(!MISS.has(u))delete CLIP[u]}}
window.ready=load().then(async()=>{ENV=await(await fetch('env.json')).json();window.render=render;window.frame=frame;await frame(0)});
/* 4:5 export: the 1350 window at the camera height */
let C45=null;window.out45=()=>{if(!F45)return null;if(!C45){C45=document.createElement('canvas');C45.width=1080;C45.height=1350}C45.getContext('2d').drawImage(X.canvas,0,-Math.round(LASTT));return C45.toDataURL('image/jpeg',.94)};
