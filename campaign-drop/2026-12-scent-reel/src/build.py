"""Builds reel.html from the live section in brand-worlds/beauty/index.html, so the reel always matches the site.
Run from the repo root: python -I campaign-drop/2026-12-scent-reel/src/build.py"""
import re, os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(H+'/../../..')
s=open(R+'/brand-worlds/beauty/index.html',encoding='utf8').read()
css=re.search(r'/\* scent:css:start[\s\S]*?scent:css:end \*/',s)[0]
stage=re.search(r'<!-- scent:start[\s\S]*?(?=  <div class="scent-below">)',s)[0]+'</section>'
js=re.search(r'<script>\n/\* scent:js:start[\s\S]*?</script>',s)[0]
stage=stage.replace('<canvas','<i class="line" id="line"></i><i class="ball" id="ball"></i><canvas').replace('src="/velune/','src="../../../velune/').replace(' loading="lazy"','')
a='root.scent={step:step,draw:draw};'; assert a in js
js=js.replace(a,"root.scent={step:step,draw:draw,measure:measure,letters:function(){return L},ptr:ptr,spray:spray,clear:function(){L.forEach(function(p){if(!p.gone){p.gone=.001;p.vx-=rnd(20,160);p.vy-=rnd(20,160);}});}};")
b=re.search(r"    lw=innerWidth; measure\(\);\n[\s\S]*?once\.observe\(scene\);\n",js); assert b
js=js.replace(b[0],"    measure(); root.classList.add('open'); window.ready=true;\n")
assert 'R=small?80:125' in js; js=js.replace('R=small?80:125','R=135').replace('f*=p.big?.45:1;','f*=p.big?.8:1;').replace('dx/d*1500','dx/d*7000').replace('dy/d*1500','dy/d*7000') # stronger wind than on the site, so it reads on a phone
open(H+'/reel.html','w',encoding='utf8').write('''<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=540">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Frank+Ruhl+Libre:wght@400;500;600&family=Heebo:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{--cream:#FAF8F3;--deep:#4F372C;--choc-text:#7A6349;--gutter:20px;--font-display:'Cormorant Garamond',serif;--font-he-display:'Frank Ruhl Libre',serif;--font-body:'Heebo',sans-serif}
*,*::before,*::after{box-sizing:border-box;transition:none!important}
body{margin:0;width:540px;height:960px;overflow:hidden;position:relative}p{margin:0}
'''+css+'''
.scent,.scent-stage{width:540px;height:960px;min-height:0;padding:0}
.scent-col{display:none}
.scent-scene{position:absolute;inset:0;height:960px}
.scent-bottle{--bh:345px;left:calc(50% - var(--bw)/2 - 14px);right:auto;bottom:204px}
.scent-wall::after{inset:78% 0 0}
.scent .cap{animation:none!important;transform:translate(76%,79%) rotate(76deg);z-index:0!important}
.over{position:absolute;inset-inline:0;z-index:9;text-align:center;font-family:var(--font-he-display);opacity:0}
.hook{top:128px;font-size:73px;line-height:1.03;font-weight:500;color:#22303A}
.end{top:112px;color:#F7F2F7}
.end .q{font-size:49px;line-height:1.12;font-weight:500}
.end .cta{font:500 23px/1.4 var(--font-body);margin-top:20px}
.end .url{font:600 25px/1.3 var(--font-display);letter-spacing:.05em;margin-top:3px}
.sig{position:absolute;z-index:9;inset-inline:0;top:776px;text-align:center;color:#F7F2F7;opacity:0;font:500 17px/1.5 var(--font-body)}
.sig b{display:block;font:600 23px/1.2 var(--font-display);letter-spacing:.05em}
.line{position:absolute;z-index:0;left:0;right:0;top:757px;height:1.5px;background:#C4765A;transform-origin:0 50%;transform:scaleX(0)}
.ball{position:absolute;z-index:1;top:735px;left:0;width:22px;height:22px;border-radius:50%;background:radial-gradient(circle at 34% 28%,#FBE3D6,#D98C6C 30%,#B5603F 66%,#7A3A22);opacity:0}
#win{position:absolute;inset:0;width:540px;height:960px;transform-origin:0 0;overflow:hidden}
body{background:var(--cream)}
.st{position:absolute;color:var(--deep);text-align:center;inset-inline:0}
.st1{top:120px;font:600 33px/1 var(--font-display);letter-spacing:.03em}
.st2{top:155px;font:500 17px/1 var(--font-body);color:#A45839}
.stl{position:absolute;left:0;right:0;top:823px;height:1.5px;background:#C4765A}
.stb{position:absolute;left:78px;top:801px;width:22px;height:22px;border-radius:50%;background:radial-gradient(circle at 34% 28%,#FBE3D6,#D98C6C 30%,#B5603F 66%,#7A3A22)}
.cm{position:absolute;width:17px;height:17px;border:0 solid #C4765A}
.over.touch{top:778px;font:500 25px/1.3 var(--font-body);color:#22303A}
#cur{position:absolute;left:0;top:0;width:44px;z-index:12;opacity:0;filter:drop-shadow(0 4px 5px rgba(20,14,30,.35))}
</style></head><body>
<p class="st st1" dir="ltr">Brand Worlds Studio</p><p class="st st2">רעיון קריאטיבי · בושם</p>
<i class="cm" style="left:42px;top:182px;border-width:1.5px 0 0 1.5px"></i><i class="cm" style="right:42px;top:182px;border-width:1.5px 1.5px 0 0"></i><i class="cm" style="left:42px;top:791px;border-width:0 0 1.5px 1.5px"></i><i class="cm" style="right:42px;top:791px;border-width:0 1.5px 1.5px 0"></i>
<i class="stl"></i><i class="stb"></i>
<div id="win">
'''+stage+'''
<p class="over hook" id="hook">איך מוכרים<br>ריח דרך מסך?</p>
<div class="over end" id="end"><p class="q">מה הלקוחה שלך<br>צריכה להרגיש<br>דרך המסך?</p><p class="cta">אבחון פער המותג · 30 דק׳ · בלי עלות</p><p class="url" dir="ltr">hagitantebi.co.il</p></div>
<p class="sig" id="sig"><b dir="ltr">Brand Worlds Studio</b>רעיון קונספט של הסטודיו</p>
<p class="over touch" id="touch">זה אתר. אפשר לגעת.</p>
<svg id="cur" viewBox="0 0 24 30"><path d="M2 2v21l5.4-5 3.5 8.2 4-1.7-3.5-8H19z" fill="#17131C" stroke="#fff" stroke-width="1.7" stroke-linejoin="round"/></svg>
</div>
<script>/* seeded, so every render is identical */(function(){var a=20261225;Math.random=function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}})();</script>
'''+js+'''
<script>
/* the timeline, in seconds */
var DUR=15, CUTS=[[0,'dawn'],[6.6,'garden'],[9.8,'night']], END=12.4, PRE=.42, HOLD=1.6, SPEED=1.32, frame=-1;
var S=function(){return document.getElementById('scent').scent}, $=function(i){return document.getElementById(i)};
function e(t,a,b){t=(t-a)/(b-a);t=t<0?0:t>1?1:t;return t*t*(3-2*t)}
/* while the question is up, the letters gather under it like mist under glass, then rise into its place */
function under(){S().letters().forEach(function(p,i){if(p.wait>0)return;p.age=Math.min(p.age,p.hold*.99);var h=(i*.61803)%1,k=(i*.75488)%1,r=e(p.age,.22,.55),cx=250+(h-.5)*(400-k*150),cy=302+k*k*150;p.vx+=(cx-p.x)*.13*r;p.vy+=(cy-p.y)*.17*r;if(p.y<290)p.vy+=(290-p.y)*.5;if(p.y<276)p.y=276})}
function tick(d,t){S().step(d);if(t<HOLD)under()}
function sim(sec){for(var n=Math.round(sec*120);n--;)tick(1/120,0)}
/* the cursor: sweeps through the letters, then goes down and presses the bottle itself */
var PATH=[[3.05,600,620],[3.55,455,215],[4.15,70,150],[4.7,90,255],[5.3,430,235],[5.75,330,400],[6.4,258,458],[6.8,258,458],[7.5,430,520],[9.1,430,520],[9.65,258,458],[10,258,458],[10.8,600,640]];
function curAt(t){var i=0;while(i<PATH.length-2&&t>PATH[i+1][0])i++;var g=function(k){return PATH[Math.max(0,Math.min(PATH.length-1,k))]},a=g(i),b=g(i+1),p=g(i-1),n=g(i+2),d=b[0]-a[0],u=Math.max(0,Math.min(1,(t-a[0])/d)),r=[];
  for(var c=1;c<3;c++){var m0=(b[c]-p[c])/((b[0]-p[0])||1)*d,m1=(n[c]-a[c])/((n[0]-a[0])||1)*d;if(a[1]===b[1]&&a[2]===b[2])m0=m1=0;if(p[1]===a[1]&&p[2]===a[2])m0=0;if(n[1]===b[1]&&n[2]===b[2])m1=0;var u2=u*u,u3=u2*u;r.push((2*u3-3*u2+1)*a[c]+(u3-2*u2+u)*m0+(3*u2-2*u3)*b[c]+(u3-u2)*m1)}return r}
function wind(t){var q=S().ptr,c=curAt(t),v=curAt(t-1/60);q.on=t>3.1&&t<5.85?1:0;q.x=c[0];q.y=c[1];q.vx=(c[0]-v[0])*22;q.vy=(c[1]-v[1])*22}
function advance(to,render){
  while(frame<to){ frame++; var t=frame/30;
    CUTS.forEach(function(c){ if(frame===Math.round(c[0]*30)) S().spray(c[1]); });
    if(frame===0) sim(PRE);
    if(frame===Math.round(END*30)) S().clear();
    if(frame) for(var i=0;i<4;i++) wind(t-(3-i)/120), tick((t>6.5?1.55:SPEED)/120,t);
  }
  var t=frame/30, g=e(t,6.5,7.05), n=e(t,9.7,10.25), o={dawn:1,garden:g,night:n};
  document.querySelectorAll('.scent-wall').forEach(function(w){w.style.opacity=o[w.dataset.k]});
  document.querySelectorAll('.scent-bottle img').forEach(function(w){w.style.opacity=w.dataset.k==='night'?n:w.dataset.k==='garden'?g*(1-e(n,.6,1)):1-e(g,.6,1)});
  var pr=0; CUTS.forEach(function(c){pr=Math.max(pr,e(t,c[0]-.12,c[0]-.02)*(1-e(t,c[0]+.3,c[0]+.55)))});
  document.querySelector('.pump').style.transform='translateY('+pr*30+'%)';
  $('hook').style.opacity=1-e(t,1.65,1.95);
  var q=e(t,END+.5,END+.95); $('end').style.opacity=q; $('end').style.transform='translateY('+(1-q)*14+'px)'; $('sig').style.opacity=q;
  var b=e(t,END+.05,END+1.1); $('line').style.transform='scaleX('+b+')'; $('ball').style.opacity=b>0?1:0; $('ball').style.transform='translateX('+(-40+b*124)+'px)';
  var w=1-e(t,.6,1.45), sc=1-.2*w, W=$('win');
  W.style.transform=w>0?'translate('+54*w+'px,'+118*w+'px) scale('+sc+')':'none'; W.style.clipPath='inset('+90*w+'px 0 '+130*w+'px 0)';
  var c=curAt(t), K=$('cur'), k=1-.16*pr*(t>5?1:0); K.style.opacity=e(t,3.05,3.2)*(1-e(t,10.5,10.8)); K.style.transform='translate('+(c[0]-4)+'px,'+(c[1]-4)+'px) scale('+k+')';
  $('touch').style.opacity=e(t,3.5,3.9)*(1-e(t,6.2,6.5));
  if(render) S().draw();
}
</script></body></html>''')
