"""Builds reel.html from the live section in brand-worlds/home/index.html, so the reel always matches the site.
Run from the repo root: python -I campaign-drop/2026-12-light-reel/src/build.py"""
import re, os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(H+'/../../..')
s=open(R+'/brand-worlds/home/index.html',encoding='utf8').read()
css=re.search(r'/\* light:css:start[\s\S]*?light:css:end \*/',s)[0].replace('url(/images/','url(../../../images/')
stage=re.search(r'<!-- light:start[\s\S]*?(?=  <div class="light-below">)',s)[0]+'</section>'
js=re.search(r'<script>\n/\* light:js:start[\s\S]*?</script>',s)[0]
def sub(a,b):
    global js
    assert js.count(a)==1,a; js=js.replace(a,b)
sub("BASE='/images/","BASE='../../../images/")
sub("devicePixelRatio||1,1.6)","devicePixelRatio||1,2)")
sub("    gl.viewport(0,0,cv","    s=.6; ws=.965; cx=1000; ox=550; oy=-380;\n    gl.viewport(0,0,cv")       # tall frame: the wall goes on above the photo
sub("texture2D(tRoom,p/vec2(2000.,1125.))","texture2D(tRoom,vec2(p.x/2000.,(1125.-abs(1125.-abs(p.y)))/1125.))")
sub("vec2(cx+uAx,-20.),cap));","vec2(cx+uAx*.8+uL.x*.2,-700.),cap)); cord*=1.-uGap.y*smoothstep(-222.,-200.,p.y)*smoothstep(62.,40.,p.y)*smoothstep(uGap.x+300.,uGap.x+275.,p.x)*smoothstep(uGap.x-300.,uGap.x-275.,p.x);")   # the cord passes behind the words
sub("uniform float uAx;","uniform float uAx; uniform vec2 uGap;")
sub("gl.uniform1f(u('uRot'),rot);","gl.uniform2f(u('uGap'),window.GAP[0],window.GAP[1]); gl.uniform1f(u('uRot'),rot);")
sub("((off?1:0)-moon)","((off&&T>window.NIGHT?1:0)-moon)")
sub("    draw(); addEventListener('resize',function(){ layout(); draw(); });\n","    window.ready=true; return;\n")
open(H+'/reel.html','w',encoding='utf8').write('''<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=540">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Frank+Ruhl+Libre:wght@400;500;600&family=Heebo:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{--cream:#FAF8F3;--deep:#4F372C;--choc-text:#7A6349;--gutter:20px;--font-display:'Cormorant Garamond',serif;--font-he-display:'Frank Ruhl Libre',serif;--font-body:'Heebo',sans-serif}
*,*::before,*::after{box-sizing:border-box;transition:none!important}
body{margin:0;width:540px;height:960px;overflow:hidden;position:relative;background:var(--cream);font-family:var(--font-body)}p,h2{margin:0}
'''+css+'''
.light,.light-stage{width:540px;height:960px;min-height:0;padding:0}
.light-col{display:none}.light-scene{position:absolute;inset:0;height:960px}
.over{position:absolute;inset-inline:0;z-index:9;text-align:center;font-family:var(--font-he-display);font-weight:500;color:#F8EBDD;opacity:0}
.hook{top:112px;font-size:70px;line-height:1.02}.over b{font-weight:500;color:#FFB877}
.head{top:112px;font-size:58px;line-height:1.08}
.end{top:96px;font-size:53px;line-height:1.1;padding-right:104px;color:#E6EDFB}.end b{color:#A9C2F5}
.sig{position:absolute;z-index:9;inset-inline:0;top:778px;text-align:center;color:#E6EDFB;opacity:0;font:500 17px/1.5 var(--font-body)}
.sig .cta{display:inline-block;background:#E6EDFB;color:#131B31;border-radius:99px;font:600 23px/1 var(--font-body);padding:17px 28px;margin-bottom:8px}
.sig b{display:block;font:600 24px/1.2 var(--font-display);letter-spacing:.05em}
.line{position:absolute;z-index:8;left:0;right:0;top:767px;height:1.5px;background:#C4765A;transform:scaleX(0);transform-origin:0 50%}
.bw,.stb{position:absolute;width:22px;height:22px;border-radius:50%;background:radial-gradient(circle at 34% 28%,#FBE3D6,#D98C6C 30%,#B5603F 66%,#7A3A22)}
.bw{z-index:8;top:745px;left:0;opacity:0}
#win{position:absolute;inset:0;width:540px;height:960px;transform-origin:0 0;overflow:hidden}
.st{position:absolute;color:var(--deep);text-align:center;inset-inline:0}
.st1{top:120px;font:600 33px/1 var(--font-display);letter-spacing:.03em}
.st2{top:155px;font:500 17px/1 var(--font-body);color:#A45839}
.stl{position:absolute;left:0;right:0;top:823px;height:1.5px;background:#C4765A}
.stb{left:78px;top:801px}
.cm{position:absolute;width:17px;height:17px;border:0 solid #C4765A}
#cur{position:absolute;left:0;top:0;width:46px;z-index:12;opacity:0;filter:drop-shadow(0 4px 5px rgba(20,10,5,.45))}
</style></head><body>
<p class="st st1" dir="ltr">Brand Worlds Studio</p><p class="st st2">רעיון קריאטיבי · תאורה</p>
<i class="cm" style="left:42px;top:182px;border-width:1.5px 0 0 1.5px"></i><i class="cm" style="right:42px;top:182px;border-width:1.5px 1.5px 0 0"></i><i class="cm" style="left:42px;top:791px;border-width:0 0 1.5px 1.5px"></i><i class="cm" style="right:42px;top:791px;border-width:0 1.5px 1.5px 0"></i>
<i class="stl"></i><i class="stb"></i>
<div id="win">
'''+stage+'''
<p class="over hook" id="hook">אותו חדר.<br><b>מה השתנה?</b></p>
<p class="over head" id="head">הרהיטים לא זזו.<br><b id="em">האור כן.</b></p>
<p class="over end" id="end">מה הלקוחה שלך<br><b>מרגישה<br>כשהיא נכנסת?</b></p>
<i class="line" id="line"></i><i class="bw" id="bw"></i>
<div class="sig" id="sig"><span class="cta">אבחון פער המותג · 30 דק׳ · בלי עלות</span><b dir="ltr">Brand Worlds Studio</b><span dir="ltr">hagitantebi.co.il</span></div>
<svg id="cur" viewBox="0 0 24 30"><path d="M2 2v21l5.4-5 3.5 8.2 4-1.7-3.5-8H19z" fill="#17131C" stroke="#fff" stroke-width="1.7" stroke-linejoin="round"/></svg>
</div>
<script>window.LIGHT_KEEP=1; window.NIGHT=1e9; window.GAP=[1000,1];</script>
'''+js+'''
<script>
/* the timeline, in seconds; lamp places in room pixels, as on the site */
var frame=-1, END=12.35, TAP=9.7, started=false, A=function(){return document.getElementById('light').light}, $=function(i){return document.getElementById(i)};
function e(t,a,b){t=(t-a)/(b-a);t=t<0?0:t>1?1:t;return t*t*(3-2*t)}
function mix(a,b,k){return 'rgb('+a.map(function(v,i){return Math.round(v+(b[i]-v)*k)}).join(',')+')'}
var DRAG=[[2.25,4.25,[0,232],[60,150],[-285,322],'close'],[6.85,8.3,[-285,322],[-60,120],[285,178],'breathe']];
function along(d,t){var u=e(t,d[0],d[1]),v=1-u;return [0,1].map(function(i){return v*v*d[2][i]+2*u*v*d[3][i]+u*u*d[4][i]})}
function px(p){return [270+p[0]*.6,(p[1]+380-62)*.6]}
function cursor(t){ // follows the shade while it is held, waits beside it in between
  var a=px([0,232]),b=px([-285,322]),c=px([285,178]),off=[620,700],mid=[250,640],m=function(p,q,k){return [p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k]};
  if(t<2.25) return m(off,a,e(t,1.5,2.15)); if(t<4.25) return px(along(DRAG[0],t)); if(t<6.85) return m(b,[b[0]+70,b[1]+250],e(t,4.45,5)*(1-e(t,6.1,6.75)));
  if(t<8.3) return px(along(DRAG[1],t)); if(t<TAP+.15) return m(c,[c[0]+20,c[1]+190],e(t,8.45,8.85)*(1-e(t,9.2,TAP-.1))); return m(c,[640,700],e(t,TAP+.15,TAP+.75)); }
function advance(to,render){ var L=A();
  if(!started){ started=true; L.manual=true; L.choose('host'); for(var i=0;i<900;i++) L.step(1/90); }
  while(frame<to){ frame++; var t=frame/30;
    DRAG.forEach(function(d){ var a=Math.round(d[0]*30), b=Math.round(d[1]*30); if(frame===a) L.hold(true); if(frame>=a&&frame<b){ var p=along(d,t); L.set(p[0],p[1]); } if(frame===b){ L.hold(false); L.choose(d[5]); } });
    if(frame===Math.round(TAP*30)){ L.choose('night'); }
    if(frame===Math.round((TAP+.6)*30)) window.NIGHT=-1;
    if(frame) for(i=0;i<4;i++) L.step(1/120);
  }
  t=frame/30; var br=e(t,7.5,8.1), bc=e(t,7.68,7.9), sh=-44*br; window.GAP=[1000+sh/.6,1-e(t,TAP,TAP+.4)]; if(render) L.draw();
  $('hook').style.opacity=1-e(t,1.95,2.25);
  $('head').style.transform='translateX('+sh+'px)'; $('head').style.opacity=e(t,2.2,2.5)*(1-e(t,TAP-.02,TAP+.08)); $('head').style.color=mix([248,235,221],[51,41,31],bc); $('em').style.color=mix([255,178,110],[154,79,48],bc);
  var q=e(t,END+.1,END+.55); $('end').style.opacity=q; $('sig').style.opacity=q; $('end').style.transform=$('sig').style.transform='translateY('+(1-q)*14+'px)';
  var b=e(t,END,END+1); $('line').style.transform='scaleX('+b+')'; $('bw').style.opacity=b>0?1:0; $('bw').style.transform='translateX('+(-40+b*110)+'px)';
  var w=1-e(t,1,1.85), W=$('win');
  W.style.transform=w>0?'translate('+54*w+'px,'+118*w+'px) scale('+(1-.2*w)+')':'none'; W.style.clipPath='inset('+90*w+'px 0 '+130*w+'px 0)';
  var h=cursor(t), dn=DRAG.some(function(d){return t>=d[0]-.05&&t<d[1]})||Math.abs(t-TAP)<.09; $('cur').style.opacity=e(t,1.5,1.65)*(1-e(t,TAP+.45,TAP+.7)); $('cur').style.transform='translate('+(h[0]-4)+'px,'+(h[1]-4)+'px) scale('+(dn?.86:1)+')';
}
</script></body></html>''')
