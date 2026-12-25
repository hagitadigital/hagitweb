"""Builds reel.html from the live section in brand-worlds/desserts/index.html, so the reel always matches the site.
Run from the repo root: python -I campaign-drop/2026-12-cherry-reel/src/build.py"""
import re, os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(H+'/../../..')
s=open(R+'/brand-worlds/desserts/index.html',encoding='utf8').read()
css=re.search(r'/\* cherry:css:start[\s\S]*?cherry:css:end \*/',s)[0]
stage=re.search(r'<!-- cherry:start[\s\S]*?(?=  <div class="cherry-below">)',s)[0]+'</section>'
js=re.search(r'<script>\n/\* cherry:js:start[\s\S]*?</script>',s)[0]
stage=stage.replace('src="/images/','src="../../../images/').replace(' loading="lazy"','').replace('<span class="cherry-floor"','<i class="line" id="line"></i><i class="bw" id="bw"></i><span class="cherry-floor"',1)
def sub(a,b):
    global js
    assert js.count(a)==1,a; js=js.replace(a,b)
sub('root.cherry={','root.cherry={L:L,c:c,layout:layout,peek:function(){at="peek";seg=null;q=[];c.x=A.peek.x;c.y=A.peek.y;c.px=c.x;st=3;for(var n in FROM){L[n].k=1;L[n].show=1;}},hopAt:function(h,d){play([hop(at,h,d,0)]);},grab:function(x,y){held=true;q=[];seg=null;c.r=0;c.x=x;c.y=y;},')
sub("peek:{x:phone?W*.02:-D*.02,y:y0-C*.05}","peek:{x:W*.115,y:L.stand.y+L.stand.h+C*.03}")
i=js.index("  layout();\n  if(still)"); js=js[:i]+"})();\n</script>"
open(H+'/reel.html','w',encoding='utf8').write('''<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=540">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Frank+Ruhl+Libre:wght@400;500;600&family=Heebo:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{--cream:#FAF8F3;--deep:#4F372C;--choc-text:#7A6349;--gutter:28px;--font-display:'Cormorant Garamond',serif;--font-he-display:'Frank Ruhl Libre',serif;--font-body:'Heebo',sans-serif}
*,*::before,*::after{box-sizing:border-box;transition:none!important}
body{margin:0;width:540px;height:960px;overflow:hidden;position:relative;background:var(--cream);font-family:var(--font-body)}p,h2{margin:0}
'''+css+'''
.cherry-run,.cherry-stage{height:960px;position:relative}
.cherry-stage::before{height:27%}
.cherry-col{top:138px;bottom:148px}.cherry-col .eyebrow{display:none}
.cherry-col h2{font:500 65px/1.08 var(--font-he-display);margin-bottom:10px}
.cherry-say{font-size:33px;font-weight:600;min-height:1.5em;line-height:1.5}
.cherry-go>*{font-size:22px;min-height:62px;padding:0 34px}
.over{position:absolute;inset-inline:0;z-index:9;text-align:center;font-family:var(--font-he-display);font-weight:500;color:#4A0D1D;opacity:0}
.hook{top:128px;font-size:65px;line-height:1.05}.hook b,.end b{font-weight:500;color:#A3122F}
.end{top:112px;font-size:60px;line-height:1.06}
.sig{position:absolute;z-index:9;inset-inline:0;top:762px;text-align:center;color:#4A0D1D;opacity:0;font:500 17px/1.5 var(--font-body)}
.sig .cta{display:inline-block;background:#A3122F;color:#fff;border-radius:99px;font:600 23px/1 var(--font-body);padding:18px 28px;margin-bottom:9px}
.sig b{display:block;font:600 24px/1.2 var(--font-display);letter-spacing:.05em}
.line{position:absolute;left:0;right:0;top:744px;height:1.5px;background:#B5603F;transform:scaleX(0);transform-origin:0 50%}
.bw,.stb{position:absolute;width:22px;height:22px;border-radius:50%;background:radial-gradient(circle at 34% 28%,#FBE3D6,#D98C6C 30%,#B5603F 66%,#7A3A22)}
.bw{top:722px;left:0;opacity:0}
#win{position:absolute;inset:0;width:540px;height:960px;transform-origin:0 0;overflow:hidden}
.st{position:absolute;color:var(--deep);text-align:center;inset-inline:0}
.st1{top:120px;font:600 33px/1 var(--font-display);letter-spacing:.03em}
.st2{top:155px;font:500 17px/1 var(--font-body);color:#A45839}
.stl{position:absolute;left:0;right:0;top:823px;height:1.5px;background:#C4765A}
.stb{left:78px;top:801px}
.cm{position:absolute;width:17px;height:17px;border:0 solid #C4765A}
#cur{position:absolute;left:0;top:0;width:46px;z-index:12;opacity:0;filter:drop-shadow(0 4px 5px rgba(60,20,10,.35))}
</style></head><body>
<p class="st st1" dir="ltr">Brand Worlds Studio</p><p class="st st2">רעיון קריאטיבי · קינוחים</p>
<i class="cm" style="left:42px;top:182px;border-width:1.5px 0 0 1.5px"></i><i class="cm" style="right:42px;top:182px;border-width:1.5px 1.5px 0 0"></i><i class="cm" style="left:42px;top:791px;border-width:0 0 1.5px 1.5px"></i><i class="cm" style="right:42px;top:791px;border-width:0 1.5px 1.5px 0"></i>
<i class="stl"></i><i class="stb"></i>
<div id="win">
'''+stage+'''
<p class="over hook" id="hook">הכול מוכן.<br><b>רק הדובדבן מאחר.</b></p>
<p class="over end" id="end">מה <b>הדובדבן</b><br>של המותג שלך?</p>
<div class="sig" id="sig"><span class="cta">אבחון פער המותג · 30 דק׳ · בלי עלות</span><b dir="ltr">Brand Worlds Studio</b><span dir="ltr">hagitantebi.co.il</span></div>
<svg id="cur" viewBox="0 0 24 30"><path d="M2 2v21l5.4-5 3.5 8.2 4-1.7-3.5-8H19z" fill="#17131C" stroke="#fff" stroke-width="1.7" stroke-linejoin="round"/></svg>
</div>
'''+js+'''
<script>
/* the timeline, in seconds */
var CUTS=[[1.95,0],[2.5,1],[5,2],[7.9,3],[9.9,4]], GRAB=10.45, THROW=11.0, END=12.75, frame=-1;
var C=document.getElementById('cherry').cherry, $=function(i){return document.getElementById(i)}, col=document.querySelector('.cherry-col'), go=$('cherryGo');
function e(t,a,b){t=(t-a)/(b-a);t=t<0?0:t>1?1:t;return t*t*(3-2*t)}
document.fonts.ready.then(function(){ C.layout(); C.peek(); for(var i=0;i<60;i++) C.step(1/120); window.ready=true; });
var from=null, last=[0,0];
function hand(t){ // the cursor comes in, takes the cherry off the button and throws it
  var s=C.state(), b=s.A.btn, y=b.y-s.D*.45, u=e(t,9.6,GRAB-.1);
  if(t<GRAB) return last=[640+(b.x-640)*u,900+(y-900)*u];
  if(t<THROW+.001){ var k=(t-GRAB)/(THROW-GRAB), p=k<.5?-.22*e(k,0,.5):-.22+1.22*Math.pow((k-.5)/.5,1.6); return last=[b.x+p*70-(k<.5?14*e(k,0,.5):14*(1-(k-.5)*2)),y+(k<.5?10*e(k,0,.5):10-150*Math.pow((k-.5)/.5,1.6))]; }
  var o=e(t,THROW,THROW+.7); return [last[0]+o*150,last[1]+o*70];
}
function advance(to,render){
  while(frame<to){ frame++; var t=frame/30;
    CUTS.forEach(function(c){ if(frame===Math.round(c[0]*30)) C.setStage(c[1]); });
    if(frame===24) C.hopAt(34,.4);
    var h=hand(t), D=C.state().D;
    if(t>=GRAB&&frame<Math.round(THROW*30)) C.grab(h[0],h[1]+D*.45);
    if(frame===Math.round(THROW*30)) C.land('throw');
    if(frame) for(var i=0;i<4;i++) C.step(1/120);
  }
  var t=frame/30, h=hand(t); if(render) C.draw();
  $('hook').style.opacity=1-e(t,1.8,2.02);
  col.style.opacity=e(t,2.05,2.35)*(1-e(t,END-.1,END+.2));
  var q=e(t,END+.2,END+.6); $('end').style.opacity=q; $('end').style.transform='translateY('+(1-q)*14+'px)'; $('sig').style.opacity=q; $('sig').style.transform='translateY('+(1-q)*14+'px)';
  var b=e(t,END,END+1); $('line').style.transform='scaleX('+b+')'; $('bw').style.opacity=b>0?1:0; $('bw').style.transform='translateX('+(-40+b*110)+'px)';
  var w=1-e(t,1,1.85), W=$('win');
  W.style.transform=w>0?'translate('+54*w+'px,'+118*w+'px) scale('+(1-.2*w)+')':'none'; W.style.clipPath='inset('+90*w+'px 0 '+130*w+'px 0)';
  var K=$('cur'), dn=t>=GRAB-.05&&t<THROW; K.style.opacity=e(t,9.6,9.75)*(1-e(t,THROW+.4,THROW+.7)); K.style.transform='translate('+(h[0]-4)+'px,'+(h[1]-4)+'px) scale('+(dn?.86:1)+')';
}
</script></body></html>''')
