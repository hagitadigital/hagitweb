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
js=js.replace(a,"root.scent={step:step,draw:draw,measure:measure,letters:function(){return L},spray:spray,clear:function(){L.forEach(function(p){if(!p.gone){p.gone=.001;p.vx-=rnd(20,160);p.vy-=rnd(20,160);}});}};")
b=re.search(r"    lw=innerWidth; measure\(\);\n[\s\S]*?once\.observe\(scene\);\n",js); assert b
js=js.replace(b[0],"    measure(); root.classList.add('open'); window.ready=true;\n")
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
.scent-bottle{--bh:345px;left:calc(50% - var(--bw)/2 - 14px);right:auto;bottom:178px}
.scent-wall::after{inset:78% 0 0}
.scent .cap{animation:none!important;transform:translate(76%,79%) rotate(76deg);z-index:0!important}
.over{position:absolute;inset-inline:0;z-index:9;text-align:center;font-family:var(--font-he-display);opacity:0}
.hook{top:128px;font-size:73px;line-height:1.03;font-weight:500;color:#22303A}
.end{top:112px;color:#F7F2F7}
.end .q{font-size:49px;line-height:1.12;font-weight:500}
.end .cta{font:500 23px/1.4 var(--font-body);margin-top:20px}
.end .url{font:600 25px/1.3 var(--font-display);letter-spacing:.05em;margin-top:3px}
.sig{position:absolute;z-index:9;inset-inline:0;top:806px;text-align:center;color:#F7F2F7;opacity:0;font:500 17px/1.5 var(--font-body)}
.sig b{display:block;font:600 23px/1.2 var(--font-display);letter-spacing:.05em}
.line{position:absolute;z-index:0;left:0;right:0;top:783px;height:1.5px;background:#C4765A;transform-origin:0 50%;transform:scaleX(0)}
.ball{position:absolute;z-index:1;top:761px;left:0;width:22px;height:22px;border-radius:50%;background:radial-gradient(circle at 34% 28%,#FBE3D6,#D98C6C 30%,#B5603F 66%,#7A3A22);opacity:0}
</style></head><body>
'''+stage+'''
<p class="over hook" id="hook">איך מוכרים<br>ריח דרך מסך?</p>
<div class="over end" id="end"><p class="q">מה הלקוחה שלך<br>צריכה להרגיש<br>דרך המסך?</p><p class="cta">אבחון פער המותג · 30 דק׳ · בלי עלות</p><p class="url" dir="ltr">hagitantebi.co.il</p></div>
<p class="sig" id="sig"><b dir="ltr">Brand Worlds Studio</b>רעיון קונספט של הסטודיו</p>
<script>/* seeded, so every render is identical */(function(){var a=20261225;Math.random=function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}})();</script>
'''+js+'''
<script>
/* the timeline, in seconds */
var DUR=12.5, CUTS=[[0,'dawn'],[4.4,'garden'],[7.4,'night']], END=10, PRE=.42, HOLD=1.6, SPEED=1.32, frame=-1;
var S=function(){return document.getElementById('scent').scent}, $=function(i){return document.getElementById(i)};
function e(t,a,b){t=(t-a)/(b-a);t=t<0?0:t>1?1:t;return t*t*(3-2*t)}
/* while the question is up, the letters gather under it like mist under glass, then rise into its place */
function under(){S().letters().forEach(function(p,i){if(p.wait>0)return;p.age=Math.min(p.age,p.hold*.99);var h=(i*.61803)%1,k=(i*.75488)%1,r=e(p.age,.22,.55),cx=250+(h-.5)*(400-k*150),cy=302+k*k*150;p.vx+=(cx-p.x)*.13*r;p.vy+=(cy-p.y)*.17*r;if(p.y<290)p.vy+=(290-p.y)*.5;if(p.y<276)p.y=276})}
function tick(d,t){S().step(d);if(t<HOLD)under()}
function sim(sec){for(var n=Math.round(sec*120);n--;)tick(1/120,0)}
function advance(to,render){
  while(frame<to){ frame++; var t=frame/30;
    CUTS.forEach(function(c){ if(frame===Math.round(c[0]*30)) S().spray(c[1]); });
    if(frame===0) sim(PRE);
    if(frame===Math.round(END*30)) S().clear();
    if(frame) for(var i=0;i<4;i++) tick((t>4.4?1.55:SPEED)/120,t);
  }
  var t=frame/30, g=e(t,4.3,4.85), n=e(t,7.3,7.85), o={dawn:1,garden:g,night:n};
  document.querySelectorAll('.scent-wall').forEach(function(w){w.style.opacity=o[w.dataset.k]});
  document.querySelectorAll('.scent-bottle img').forEach(function(w){w.style.opacity=w.dataset.k==='night'?n:w.dataset.k==='garden'?g*(1-e(n,.6,1)):1-e(g,.6,1)});
  var pr=0; CUTS.forEach(function(c){pr=Math.max(pr,e(t,c[0]-.12,c[0]-.02)*(1-e(t,c[0]+.3,c[0]+.55)))});
  document.querySelector('.pump').style.transform='translateY('+pr*30+'%)';
  $('hook').style.opacity=1-e(t,1.65,1.95);
  var q=e(t,END+.5,END+.95); $('end').style.opacity=q; $('end').style.transform='translateY('+(1-q)*14+'px)'; $('sig').style.opacity=q;
  var b=e(t,END+.05,END+1.1); $('line').style.transform='scaleX('+b+')'; $('ball').style.opacity=b>0?1:0; $('ball').style.transform='translateX('+(-40+b*124)+'px)';
  if(render) S().draw();
}
</script></body></html>''')
