import json, os, sys
sys.path.insert(0,'/tmp/claude-0/s/625403941794/scratchpad/gen')
from ids2 import IDS2
R='/tmp/claude-0/s/625403941794/scratchpad/root/project/'
B=lambda i:'/_blob/'+i
A1={'bol-foret':'4fba5eeb90be47dafde483accde7db04','bol-jardin':'bbc3bc128156ba26f78d7dc51395c698','bol-nu':'954da60268cc695f93541a5dae320db2','bol-soleil':'f35f13acd9622e371bee78dd7c53bc26','miel-cake':'04b6c1ce0ada05c7958e64d3c2424473','miel-slice':'c4bc3426f2428cb230f1ce1e052c8e3f','oo-top':'99ae4a8fada90c83d74d123f2006caf2','pm-print':'1378358d66db730579a4039857e54cfe','rue-new':'76eef9122956eb69cdd7df4037213646','vel-2':'802c79972d9b9b9448a224af1dc1eb8e'}
U={k:B(v) for k,v in {**A1,**IDS2}.items()}
FR=[U['fr%02d'%i] for i in range(30)]
INK='#15202E';SOFT='#3D4A5C';COP='#C28A5A';CT='#825630';CREAM='#F2EBDC';DEEP='#E7DEC9'
HEB="'Heebo', sans-serif";DISP="'Cormorant Garamond', 'Frank Ruhl Libre', serif";LAB="'Plus Jakarta Sans', 'Heebo', sans-serif"
DS=820/1440; PS=220/390

FONTS='family=Heebo:wght@200;300;400;500;600;700;900&amp;family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&amp;family=Plus+Jakarta+Sans:wght@500;600&amp;family=Frank+Ruhl+Libre:wght@400;500&amp;family=Archivo:wdth,wght@62..125,700&amp;family=JetBrains+Mono:wght@500&amp;family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,600;1,9..144,300&amp;family=Assistant:wght@200;300;400;600&amp;family=Marcellus&amp;family=David+Libre:wght@400&amp;family=Bodoni+Moda:ital,opsz,wght@0,6..96,400;1,6..96,400&amp;family=Archivo+Narrow:wght@700'
HELMET=f'''<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS}&amp;display=swap">
<style>
body{{margin:0}}
a{{color:#825630}}a:hover{{color:#15202E}}
.an{{animation-play-state:var(--ps,running)}}
@keyframes roll{{0%{{transform:translateX(0) rotate(0)}}100%{{transform:translateX(-1240px) rotate(-900deg)}}}}
@keyframes sway{{0%,100%{{transform:rotate(-.9deg)}}50%{{transform:rotate(.9deg)}}}}
@keyframes lamp{{0%{{opacity:0}}1.2%{{opacity:.7}}2%{{opacity:.3}}6.5%{{opacity:1}}70%{{opacity:1}}74%{{opacity:0}}100%{{opacity:0}}}}
@keyframes allon{{0%,53%{{opacity:0}}66%,80%{{opacity:1}}88%,100%{{opacity:0}}}}
@keyframes turn{{to{{transform:rotate(360deg)}}}}
@keyframes bowlc{{0%{{transform:translateX(-70%) rotate(-150deg) scale(.72);opacity:0}}6.8%{{transform:none;opacity:1}}25%{{transform:none;opacity:1}}31.8%{{transform:translateX(70%) rotate(150deg) scale(.72);opacity:0}}100%{{opacity:0;transform:translateX(70%) scale(.72)}}}}
@keyframes fichec{{0%,4%{{opacity:0;transform:translateY(10px)}}9%,24%{{opacity:1;transform:none}}27%,100%{{opacity:0}}}}
@keyframes dotc{{0%,24%{{opacity:.9;transform:scale(1.25)}}26%,100%{{opacity:.18;transform:none}}}}
@keyframes drift{{0%,100%{{transform:translate(-50%,-50%) rotate(calc(var(--r)*1deg))}}50%{{transform:translate(-50%,-50%) translate(calc(var(--k)*.5px),calc(var(--k)*-.3px)) rotate(calc(var(--r)*1deg + var(--sg)*2.5deg))}}}}
</style>
</helmet>'''
# per-scene keyframes are inline in a second <style> inside helmet? keep them in one block appended per file
EXTRA={}

def head(title,extra=''):
    h=HELMET.replace('</style>\n</helmet>',extra+'</style>\n</helmet>')
    return f'''<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
{h}
<div style="--ps: {{{{ps}}}}; width: 1080px; height: 1350px; box-sizing: border-box; position: relative; overflow: hidden; background: {CREAM}; color: {INK}; font-family: {HEB}; direction: rtl">
'''
SCRIPT='''class Component extends DCLogic {
componentDidMount() { this.t0 = Date.now(); this.iv = setInterval(() => { if (this.props.motion ?? true) this.setState({ t: Date.now() - this.t0 }); }, 100); }
componentWillUnmount() { clearInterval(this.iv); }
renderVals() {
const t = (this.state && this.state.t) || 0;
const rt = t % 12000; let n = 0;
for (let i = 0; i < 12; i++) { const s = 1500 + 400 * i; if (rt >= s && rt < s + 8400) n++; }
const vt = t % 7500; const f = Math.min(29, Math.floor(vt / 200));
return {
ps: (this.props.motion ?? true) ? 'running' : 'paused',
rueN: n, rueLbl: n === 0 ? 'שעת הדמדומים' : n === 1 ? 'משפחה אחת חזרה הביתה' : 'משפחות חזרו הביתה',
fr: FRAMES.map((src, i) => ({ src: src, op: i === f ? 1 : 0 })),
b0: f < 10 ? 1 : 0, b1: f >= 10 && f < 20 ? 1 : 0, b2: f >= 20 ? 1 : 0,
bar: Math.round(f / 29 * 100) + '%'
};
}
}
const FRAMES = __FR__;
'''.replace('__FR__', json.dumps(FR))
FOOT='''</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"motion":{"editor":"boolean","default":true},"$preview":{"width":1080,"height":1350}}'>
'''+SCRIPT+'''</script>
</body>
</html>
'''
BALL=f'''<div aria-hidden="true" style="position: absolute; left: 0; right: 0; top: 1250px; height: 4px; background: {COP}; border-radius: 2px"></div>
<div class="an" aria-hidden="true" style="position: absolute; top: 1237px; right: -40px; width: 30px; height: 30px; border-radius: 999px; background: radial-gradient(circle at 34% 30%, #F3D6B3, #C28A5A 55%, #87582F); box-shadow: 0 0 0 10px rgba(217,174,133,.38), 0 6px 14px rgba(20,30,45,.18); animation: roll 9s linear infinite"></div>
<div style="position: absolute; top: 1286px; left: 80px; right: 80px; display: flex; justify-content: space-between; font-family: {LAB}; font-size: 20px; letter-spacing: .22em; color: {SOFT}">
<span>HAGITANTEBI.CO.IL</span><span style="font-family: {DISP}; font-style: italic; letter-spacing: 0; font-size: 26px">Brand Worlds Studio</span>
</div>
'''
def A(name,dur,delay=0,ease='ease-in-out',extra=''):
    return f'animation: {name} {dur}s {ease} {delay}s infinite{extra}'

KF={}
# ================= ONE OF ONE =================
RAIL=[('loud','butter','white'),('soft','silver','ink'),('sharp','cobalt','white'),('sweet','tomato','white'),('free','pink','ink'),('still','silver','white'),('kiss','tomato','ink'),('bloom','pink','white')]
SIZE={'loud':[390,391],'soft':[376,323],'sharp':[290,389],'sweet':[362,367],'free':[418,258],'still':[353,361],'kiss':[418,298],'bloom':[389,374]}
KF['oo']='''@keyframes ooDragD{0%,10%{transform:translateX(calc(-50% + 0px))}38%{transform:translateX(calc(-50% - 190px))}60%{transform:translateX(calc(-50% + 130px))}70%,100%{transform:translateX(calc(-50% + 0px))}}
@keyframes ooCurD{0%{transform:translate(0,0);opacity:0}6%{opacity:1}10%{transform:translate(0,0)}38%{transform:translate(-190px,0)}60%{transform:translate(130px,0)}68%{transform:translate(0,0)}74%{transform:translate(-40px,-60px)}76%{transform:translate(-40px,-60px) scale(.8)}78%{transform:translate(-40px,-60px)}92%{opacity:1}96%,100%{opacity:0;transform:translate(-40px,-60px)}}
@keyframes ooDragM{0%,10%{transform:translateX(calc(-50% + 0px))}38%{transform:translateX(calc(-50% - 260px))}60%{transform:translateX(calc(-50% + 200px))}70%,100%{transform:translateX(calc(-50% + 0px))}}
@keyframes ooCurM{0%{transform:translate(0,0);opacity:0}6%{opacity:1}10%{transform:translate(0,0)}38%{transform:translate(-260px,0)}60%{transform:translate(200px,0)}68%{transform:translate(0,0)}74%{transform:translate(-10px,-30px)}76%{transform:translate(-10px,-30px) scale(.8)}78%{transform:translate(-10px,-30px)}92%{opacity:1}96%,100%{opacity:0;transform:translate(-10px,-30px)}}
@keyframes ooPick{0%,74%{transform:none}80%,92%{transform:translateY(7%) scale(1.12)}100%{transform:none}}
@keyframes ooNm{0%,75%{opacity:0}80%,92%{opacity:.8}96%,100%{opacity:0}}
'''
def oo_rack(w,sp,drag,pickName):
    items=''
    for i,(m,f,top) in enumerate(RAIL):
        sz=SIZE[m];k=sz[0]/max(sz)
        hanger='' if f=='silver' else f'<img alt="" src="{U["hg-"+f]}" style="position: absolute; left: 40.374%; top: 1.355%; width: 23.708%; height: 29.173%">'
        pick = f'animation: {pickName} 9s cubic-bezier(.2,.7,.2,1) infinite' if i==3 else ''
        items+=f'''<div style="flex: none; position: relative; width: {sp}px; height: {w*1.2496:.0f}px; z-index: {20-i if i!=3 else 30}">
<div class="an" style="position: absolute; left: 50%; top: 0; width: {w}px; margin-left: {-w/2:.0f}px; aspect-ratio: 1122 / 1402; transform-origin: 50% 4%; {pick}">
<div class="an" style="position: absolute; inset: 0; transform-origin: 50% 4%; filter: drop-shadow(-10px 18px 16px rgba(60,48,38,.20)); animation: sway 5.5s ease-in-out {-0.7*i:.1f}s infinite">
<img alt="" src="{U["side-"+top]}" style="position: absolute; inset: 0; width: 100%; height: 100%">{hanger}<img alt="" src="{U["el-"+m+"-"+f]}" style="position: absolute; left: 67.914%; top: 36.876%; width: {12*k:.2f}%; transform: translate(-50%,7%) scaleX(.86)">
</div></div>
{'<div class="an" style="position: absolute; left: 0; right: 0; bottom: -26px; text-align: center; font: 500 '+str(round(w/30))+'px/1 JetBrains Mono, monospace; letter-spacing: .14em; color: #14161C; opacity: 0; animation: ooNm 9s linear infinite">'+m.upper()+'</div>' if i==3 else ''}
</div>
'''
    pad=w*.42
    return f'''<div aria-hidden="true" style="position: absolute; left: -2%; right: -2%; top: {w*.082:.0f}px; height: 12px; border-radius: 6px; background: linear-gradient(#F6F7F8,#C9CCD1 45%,#8C9097); box-shadow: 0 8px 12px rgba(40,30,24,.14)"></div>
<div class="an" style="position: absolute; top: 0; left: 50%; display: flex; padding: 0 {pad:.0f}px 34px; direction: ltr; animation: {drag} 9s cubic-bezier(.45,0,.3,1) infinite">
{items}</div>'''
def cursor(name,x,y,size=44):
    return f'<div class="an" aria-hidden="true" style="position: absolute; left: {x}px; top: {y}px; width: {size}px; height: {size}px; margin: {-size/2:.0f}px 0 0 {-size/2:.0f}px; border-radius: 999px; background: rgba(255,255,255,.55); border: 2px solid rgba(20,22,28,.7); box-shadow: 0 6px 16px rgba(20,22,28,.25); z-index: 60; animation: {name} 9s cubic-bezier(.45,0,.3,1) infinite"></div>'
def oo_desktop():
    return f'''<div style="position: absolute; inset: 0; background: #F4F1EA; color: #14161C; overflow: hidden">
<div style="position: absolute; top: 74px; left: 196px; right: 196px; display: flex; justify-content: space-between; align-items: flex-end; direction: ltr">
<h1 style="margin: 0; font: 700 62px/.98 Archivo, Heebo, sans-serif; font-stretch: 122%; text-transform: uppercase; letter-spacing: -.01em; text-align: left">My mood.<br>My rules.<br>My shirt.</h1>
<p style="margin: 0 0 4px; direction: rtl; text-align: right; font: 300 20px/1.45 Heebo, sans-serif"><b style="font-weight: 500">חולצה אחת. שמונה מצבי רוח.</b><br>בחרי אחת מהמוט, ותעשי אותה שלך.</p>
</div>
<div style="position: absolute; top: 300px; left: 0; right: 0; height: 450px">{oo_rack(360,152,'ooDragD','ooPick')}</div>
<p style="position: absolute; top: 752px; left: 0; right: 0; margin: 0; text-align: center; font: 500 11px/1 JetBrains Mono, monospace; letter-spacing: .16em; direction: ltr; opacity: .5">← DRAG THE RAIL · PICK ONE →</p>
{cursor('ooCurD',684,560)}
</div>'''
def oo_phone():
    return f'''<div style="position: absolute; inset: 0; background: #F4F1EA; color: #14161C; overflow: hidden">
<div style="position: absolute; top: 96px; left: 20px; right: 20px; direction: ltr">
<h1 style="margin: 0; font: 700 34px/.98 Archivo, Heebo, sans-serif; font-stretch: 122%; text-transform: uppercase; text-align: left">My mood.<br>My rules.<br>My shirt.</h1>
<p style="margin: 14px 0 0; direction: rtl; text-align: right; font: 300 17px/1.45 Heebo, sans-serif"><b style="font-weight: 500">חולצה אחת. שמונה מצבי רוח.</b><br>בחרי אחת מהמוט, ותעשי אותה שלך.</p>
</div>
<div style="position: absolute; top: 330px; left: 0; right: 0; height: 300px">{oo_rack(230,104,'ooDragM','ooPick')}</div>
<p style="position: absolute; top: 660px; left: 0; right: 0; margin: 0; text-align: center; font: 500 11px/1 JetBrains Mono, monospace; letter-spacing: .16em; direction: ltr; opacity: .5">← DRAG THE RAIL · PICK ONE →</p>
<div style="position: absolute; left: 20px; right: 20px; bottom: 40px; height: 54px; border-radius: 999px; background: #14161C; color: #F4F1EA; display: flex; align-items: center; justify-content: center; font: 500 16px Heebo, sans-serif">לסטודיו ←</div>
{cursor('ooCurM',190,500,48)}
</div>'''

# ================= RUE =================
HOMES=[[16.5,57,5.5,6.5],[28.5,48.5,3.2,5.5],[32.5,39,3.2,5.5],[19.5,44.5,4.2,5],[28.5,62,3.2,5.5],[31.5,26.5,3.2,5],[19,29.5,3.6,4.6],[32.5,51,3.2,5.5],[19.5,15,3.6,5.5],[32.5,64,3.2,5.5],[28.5,36,3.2,5.5],[28,23.5,3.2,5]]
COMMON=[[27,80,10,14],[5,90,7,7],[42,91,6,6]]
def rue_stage(style):
    lit=''
    def g(h): return f'radial-gradient(ellipse {h[2]}% {h[3]}% at {h[0]}% {h[1]}%, #000 0%, #000 52%, transparent 100%)'
    for h in COMMON:
        lit+=f'<img class="an" alt="" src="{U["rue-hero"]}" style="position: absolute; inset: 0; width: 100%; height: 100%; opacity: 0; -webkit-mask-image: {g(h)}; mask-image: {g(h)}; animation: lamp 12s linear .5s infinite">\n'
    for i,h in enumerate(HOMES):
        lit+=f'<img class="an" alt="" src="{U["rue-hero"]}" style="position: absolute; inset: 0; width: 100%; height: 100%; opacity: 0; -webkit-mask-image: {g(h)}; mask-image: {g(h)}; animation: lamp 12s linear {1.5+.4*i:.1f}s infinite">\n'
    lit+=f'<img class="an" alt="" src="{U["rue-hero"]}" style="position: absolute; inset: 0; width: 100%; height: 100%; opacity: 0; animation: allon 12s linear infinite">\n'
    return f'''<div style="position: absolute; {style}">
<img alt="הדקל 14 ברמת גן בשעת דמדומים" src="{U["rue-hero"]}" style="position: absolute; inset: 0; width: 100%; height: 100%; filter: brightness(.46) saturate(.42) contrast(1.06) hue-rotate(-8deg)">
{lit}</div>'''
def plates(sz,fs):
    return ''.join(f'<span style="display: inline-flex; align-items: center; justify-content: center; width: {sz}px; height: {sz}px; border: 1.5px solid {"#F7C9A3" if i==0 else "rgba(239,230,216,.5)"}; border-radius: 8px; font: 500 {fs}px Frank Ruhl Libre, serif; color: {"#F7C9A3" if i==0 else "#EFE6D8"}">{n}</span>' for i,n in enumerate(['14','3','7','22','9']))
def rue_desktop():
    return f'''<div style="position: absolute; inset: 0; background: #14122A; color: #EFE6D8; overflow: hidden; font-family: Heebo, sans-serif; font-weight: 300">
{rue_stage('left: 0; top: 50%; height: 814px; width: 1440px; transform: translateY(-50%)')}
<div aria-hidden="true" style="position: absolute; inset: 0; background: linear-gradient(to top,rgba(20,18,42,1) 0%,rgba(20,18,42,.7) 20%,rgba(20,18,42,.08) 52%,rgba(20,18,42,0) 66%),linear-gradient(to bottom,rgba(20,18,42,.6) 0%,rgba(20,18,42,0) 22%)"></div>
<div style="position: absolute; top: 26px; left: 64px; right: 64px; display: flex; justify-content: space-between; align-items: center; font-size: 15px"><span style="font: 500 24px Bodoni Moda, serif; letter-spacing: .14em; direction: ltr">RUE°</span><span style="display: flex; gap: 34px; opacity: .8"><span>הכתובות</span><span>התחדשות</span><span>הדרך</span><span>השכונה</span><span>לדבר</span></span></div>
<div style="position: absolute; left: 80px; right: 80px; bottom: 64px; display: flex; justify-content: space-between; align-items: flex-end; gap: 48px">
<div>
<h1 style="margin: 0; font: 400 104px/1.02 Frank Ruhl Libre, serif; letter-spacing: -.015em">אותה כתובת.<span style="display: block; color: #F7C9A3">סטנדרט אחר.</span></h1>
<p style="margin: 22px 0 0; max-width: 46ch; font-size: 19px; line-height: 1.7">RUE° מחדשת בניינים ותיקים ומחזירה את הדיירים לאותו מספר ברחוב. אותם שכנים, אותו עץ בכניסה, ובית ברמה שהרחוב עוד לא הכיר.</p>
<p style="margin: 22px 0 0; font-size: 17px; font-weight: 400">ללכת לאורך הרחוב ←</p>
</div>
<div style="flex: none; width: 320px; text-align: center">
<div style="display: inline-flex; align-items: center; justify-content: center; min-width: 1.9em; padding: .16em .34em .08em; border: 2px solid #EFE6D8; border-radius: 16px; font: 500 104px/1 Frank Ruhl Libre, serif">{{{{rueN}}}}</div>
<p style="margin: 14px 0 0; font-size: 22px; font-weight: 400">{{{{rueLbl}}}}</p>
<p style="margin: 2px 0 14px; font-size: 14px; color: rgba(239,230,216,.74)">הדקל 14 · 12 משפחות</p>
<div style="display: flex; gap: 8px; justify-content: center; direction: ltr">{plates(40,18)}</div>
</div>
</div>
</div>'''
def rue_phone():
    return f'''<div style="position: absolute; inset: 0; background: #14122A; color: #EFE6D8; overflow: hidden; font-family: Heebo, sans-serif; font-weight: 300">
{rue_stage('left: -156px; top: 50%; height: 851px; width: 1505px; transform: translateY(-50%)')}
<div aria-hidden="true" style="position: absolute; inset: 0; background: linear-gradient(to top,rgba(20,18,42,1) 0%,rgba(20,18,42,.86) 40%,rgba(20,18,42,.15) 70%,rgba(20,18,42,0) 82%),linear-gradient(to bottom,rgba(20,18,42,.6) 0%,rgba(20,18,42,0) 22%)"></div>
<div style="position: absolute; top: 54px; left: 20px; right: 20px; display: flex; justify-content: space-between"><span style="font: 500 22px Bodoni Moda, serif; letter-spacing: .14em; direction: ltr">RUE°</span><span style="font-size: 22px">☰</span></div>
<div style="position: absolute; left: 20px; right: 20px; bottom: 40px">
<h1 style="margin: 0; font: 400 58px/1.02 Frank Ruhl Libre, serif">אותה כתובת.<span style="display: block; color: #F7C9A3">סטנדרט אחר.</span></h1>
<div style="display: flex; align-items: center; gap: 16px; margin-top: 26px">
<div style="flex: none; min-width: 92px; padding: 6px 14px 2px; box-sizing: border-box; text-align: center; border: 2px solid #EFE6D8; border-radius: 14px; font: 500 64px/1 Frank Ruhl Libre, serif">{{{{rueN}}}}</div>
<div><p style="margin: 0; font-size: 19px; font-weight: 400">{{{{rueLbl}}}}</p><p style="margin: 2px 0 0; font-size: 13px; color: rgba(239,230,216,.74)">הדקל 14 · 12 משפחות</p></div>
</div>
<div style="display: flex; gap: 8px; margin-top: 18px; direction: ltr; justify-content: flex-end">{plates(40,17)}</div>
</div>
</div>'''

# ================= BOL =================
BOWLS=[('soleil','Le Soleil','מנגו, פסיפלורה, קוקוס קלוי ודבש. הבוקר בצהוב.','38'),('foret','La Forêt','אוכמניות, פטל, אוכמניות שחורות וגרנולה. יער בקערה.','36'),('jardin','Le Jardin','קיווי, ענבים ירוקים, פיסטוק ודבש. ירוק ורענן.','37'),('miel','Le Miel','יוגורט, דבש ושקדים קלויים. הקערה הכי שקטה בבר.','29')]
def bol_stage(size):
    b=''.join(f'''<div class="an" style="position: absolute; inset: 0; opacity: 0; animation: bowlc 14s cubic-bezier(.22,.8,.2,1) {i*3.5-14}s infinite"><img class="an" alt="{fr}" src="{U["bol-"+k]}" style="width: 100%; height: 100%; filter: drop-shadow(0 26px 30px rgba(31,27,58,.16)); animation: turn 90s linear infinite"></div>''' for i,(k,fr,he,p) in enumerate(BOWLS))
    return f'''<div style="position: relative; width: {size}px; height: {size}px; flex: none">
<div aria-hidden="true" style="position: absolute; inset: -6%; border-radius: 50%; background: radial-gradient(closest-side,rgba(31,27,58,.07),rgba(31,27,58,0) 72%); transform: translateY(5%)"></div>
{b}</div>'''
def bol_fiche(center, namefs, show_he=True):
    al='center' if center else 'right'
    txt=''.join(f'''<div class="an" style="position: absolute; inset: 0; opacity: 0; animation: fichec 14s linear {i*3.5-14}s infinite">
<div style="font-size: 11px; letter-spacing: .32em; color: rgba(31,27,58,.42); font-family: Fraunces, serif; direction: ltr; text-align: {al}">N° 0{i+1} / 04</div>
<div style="font: italic 300 {namefs}px Fraunces, serif; margin: 8px 0 6px; direction: ltr; text-align: {al}">{fr}</div>
{f'<div style="font-size: 16px; line-height: 1.7; color: rgba(31,27,58,.66); max-width: 26ch">{he}</div>' if show_he else ''}
<div style="margin-top: 10px; font: 600 22px Fraunces, serif; color: #C8284F; text-align: {al}">₪{p}</div>
</div>''' for i,(k,fr,he,p) in enumerate(BOWLS))
    dots=''.join(f'<i class="an" style="display: block; width: 7px; height: 7px; border-radius: 50%; background: #1F1B3A; opacity: .18; animation: dotc 14s linear {i*3.5-14}s infinite"></i>' for i in range(4))
    btn='<span style="width: 46px; height: 46px; border-radius: 50%; border: 1px solid rgba(31,27,58,.12); background: #FFF; display: grid; place-items: center"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#1F1B3A" stroke-width="1.6" aria-hidden="true"><path d="%s"/></svg></span>'
    return f'''<div style="position: relative; height: {230 if show_he else 130}px">{txt}</div>
<div style="display: flex; gap: 10px; align-items: center; justify-content: {'center' if center else 'flex-start'}">{btn.replace('%s','M9 5l7 7-7 7')}{btn.replace('%s','M15 5l-7 7 7 7')}<span style="display: flex; gap: 7px; margin-inline-start: 10px">{dots}</span></div>'''
def bol_top(pad,fs,menu=True):
    m='<span style="display: flex; gap: 26px; font: 400 15px Fraunces, serif; direction: ltr"><span>La Carte</span><span>L&#39;Atelier</span><span>La Glacerie</span><span>Le Comptoir</span><span style="padding: 8px 18px; border-radius: 999px; background: #1F1B3A; color: #FFF; font-family: Assistant, sans-serif">להזמנה</span></span>' if menu else '<span style="font-size: 22px">☰</span>'
    return f'<div style="position: absolute; top: 0; left: 0; right: 0; height: 72px; padding: 0 {pad}px; display: flex; align-items: center; justify-content: space-between"><span style="font: 600 {fs}px Fraunces, serif; direction: ltr">BOL° <small style="font-size: 11px; letter-spacing: .3em; font-weight: 300">BAR À YAOURT</small></span>{m}</div>'
def bol_desktop():
    return f'''<div style="position: absolute; inset: 0; background: #F7F5F0; color: #1F1B3A; font-family: Assistant, sans-serif; font-weight: 300; overflow: hidden">
{bol_top(56,26)}
<div style="position: absolute; top: 72px; left: 0; right: 0; bottom: 0; display: grid; grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr); align-items: center; column-gap: 28px">
<div style="padding: 0 56px">
<p style="margin: 0 0 16px; font-size: 11px; letter-spacing: .34em; text-transform: uppercase; color: rgba(31,27,58,.42); direction: ltr; text-align: right">Bar à Yaourt · Tel Aviv</p>
<h1 style="margin: 0; font-weight: 200; font-size: 63px; line-height: 1.08">בול<br><b style="font-weight: 600">מה שבחרת.</b></h1>
<p style="margin: 18px 0 0; font-size: 17px; line-height: 1.8; color: rgba(31,27,58,.66); max-width: 30ch">יוגורט יווני סמיך, פרי שנחתך הבוקר, ואת מה שעל הקערה בוחרים לבד. ארבעה רבעים, תוספת בכל רבע.</p>
<span style="display: inline-flex; gap: 10px; margin-top: 28px; background: #C8284F; color: #FFF; font-weight: 600; font-size: 16px; padding: 14px 28px; border-radius: 999px">להרכיב קערה ↓</span>
</div>
{bol_stage(471)}
<div style="padding: 0 56px">{bol_fiche(False,48)}</div>
</div>
</div>'''
def bol_phone():
    return f'''<div style="position: absolute; inset: 0; background: #F7F5F0; color: #1F1B3A; font-family: Assistant, sans-serif; font-weight: 300; overflow: hidden; text-align: center">
<div style="position: absolute; top: 30px; left: 0; right: 0">{bol_top(16,20,False)}</div>
<div style="position: absolute; top: 120px; left: 20px; right: 20px; display: flex; flex-direction: column; align-items: center">
<p style="margin: 0 0 12px; font-size: 11px; letter-spacing: .34em; text-transform: uppercase; color: rgba(31,27,58,.42); direction: ltr">Bar à Yaourt · Tel Aviv</p>
<h1 style="margin: 0; font-weight: 200; font-size: 40px; line-height: 1.08">בול<br><b style="font-weight: 600">מה שבחרת.</b></h1>
<span style="display: inline-flex; gap: 10px; margin-top: 20px; background: #C8284F; color: #FFF; font-weight: 600; font-size: 16px; padding: 13px 26px; border-radius: 999px">להרכיב קערה ↓</span>
</div>
<div style="position: absolute; top: 360px; left: 37px">{bol_stage(316)}</div>
<div style="position: absolute; top: 700px; left: 20px; right: 20px">{bol_fiche(True,32,False)}</div>
</div>'''

# ================= VELUNE =================
def vel_frames():
    return '''<sc-for list="{{fr}}" as="f" hint-placeholder-count="30"><img alt="" src="{{f.src}}" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: {{f.op}}"></sc-for>'''
BEATS=[('Le Fruit','הפרי נפתח.','קליפה אדומה, בשר לבן. הכל מתחיל מאותו פרי אחד על העץ.'),('La Goutte','טיפה אחת.','לא יותר. היא יורדת אל השיש בקצב של גן, לא של מפעל.'),('Le Flacon','והיא כבר בקבוק.','מאותה נקודה שבה נגעה ברצפה, הבקבוק עולה. הגן נשאר בפנים.')]
def vel_beats(h3,p,w):
    return ''.join(f'''<div style="position: absolute; top: 0; right: 0; width: {w}px; box-sizing: border-box; padding: 22px 26px; background: rgba(255,255,255,.55); transition: opacity .9s; opacity: {{{{b{i}}}}}">
<span style="display: block; margin-bottom: 10px; font: 12px Marcellus, serif; letter-spacing: .42em; text-transform: uppercase; color: #6E8399; direction: ltr; text-align: right">{e}</span>
<h3 style="margin: 0; font: 400 {h3}px/1.15 David Libre, serif">{t}</h3>
<p style="margin: 8px 0 0; font-size: {p}px; line-height: 1.7">{d}</p></div>''' for i,(e,t,d) in enumerate(BEATS))
def vel_head(pad,fs,menu=True):
    m='<span style="display: flex; gap: 28px; font-size: 15px"><span>הגן</span><span>הפרי</span><span>השעות</span><span>הבוטיק</span></span>' if menu else '<span style="font-size: 22px">☰</span>'
    return f'<div style="position: absolute; top: 0; left: 0; right: 0; padding: 22px {pad}px; display: flex; justify-content: space-between; align-items: center; z-index: 3"><span style="font: {fs}px Marcellus, serif; letter-spacing: .42em; direction: ltr">VELUNE°</span>{m}</div>'
def vel_desktop():
    return f'''<div style="position: absolute; inset: 0; background: #C4D2E0; color: #1E2A38; font-family: Assistant, sans-serif; font-weight: 300; overflow: hidden">
{vel_frames()}
{vel_head(72,20)}
<div style="position: absolute; top: 230px; right: 72px; width: 400px; height: 260px">{vel_beats(46,16,400)}</div>
<div style="position: absolute; left: 72px; right: 72px; bottom: 26px; height: 1px; background: rgba(30,42,56,.18)"><i style="position: absolute; top: 0; bottom: 0; right: 0; width: {{{{bar}}}}; background: #8E1E44; display: block"></i></div>
</div>'''
def vel_phone():
    return f'''<div style="position: absolute; inset: 0; background: #C4D2E0; color: #1E2A38; font-family: Assistant, sans-serif; font-weight: 300; overflow: hidden">
{vel_frames()}
<div style="position: absolute; top: 30px; left: 0; right: 0">{vel_head(18,17,False)}</div>
<div style="position: absolute; bottom: 70px; right: 18px; width: 300px; height: 200px">{vel_beats(32,15,300)}</div>
<div style="position: absolute; left: 18px; right: 18px; bottom: 40px; height: 1px; background: rgba(30,42,56,.18)"><i style="position: absolute; top: 0; bottom: 0; right: 0; width: {{{{bar}}}}; background: #8E1E44; display: block"></i></div>
</div>'''

# ================= PARDON ME =================
KF['pm']='''@keyframes lensD{0%{width:0;height:0;left:30%;top:40%}8%{width:90px;height:126px;left:30%;top:40%}22%{left:68%;top:34%}36%{left:40%;top:62%}48%{left:62%;top:58%;width:90px;height:126px}58%,86%{width:760px;height:1060px;left:50%;top:50%}96%,100%{width:0;height:0;left:30%;top:40%}}
@keyframes curPm{0%{left:30%;top:40%;opacity:0}6%{opacity:1}8%{left:30%;top:40%}22%{left:68%;top:34%}36%{left:40%;top:62%}48%{left:62%;top:58%}56%{opacity:1}62%,100%{opacity:0;left:62%;top:58%}}
@keyframes truthT{0%,56%{opacity:0;transform:translateY(8px)}64%,86%{opacity:1;transform:none}94%,100%{opacity:0}}
@keyframes politeT{0%,50%{opacity:1}58%,88%{opacity:0}96%,100%{opacity:1}}
@keyframes tapM{0%,22%{opacity:0;transform:scale(1.4)}28%{opacity:1;transform:scale(1)}34%{transform:scale(.8)}40%{opacity:1;transform:scale(1)}46%,100%{opacity:0}}
@keyframes bareM{0%,32%{opacity:1}42%,86%{opacity:0}94%,100%{opacity:1}}
'''
def pm_polite(pl,ph,fs):
    return f'''<span style="position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; padding: 13% 8% 9%; gap: 12px; text-align: center; pointer-events: none">
<span style="font: 400 {fs*.42:.0f}px Bodoni Moda, serif; letter-spacing: .28em; color: #1E3A2B; direction: ltr">PARDON ME</span>
<span style="font: italic 400 {fs}px/1.2 Bodoni Moda, serif; color: #1E3A2B; direction: ltr">{pl}</span>
<span style="margin-top: auto; font-size: {fs*.45:.0f}px; color: #5A6359">{ph}</span></span>'''
def pm_card(x,y,w,r,sg,k,z,inner,ar='4/5'):
    return f'<div class="an" style="position: absolute; left: {x}%; top: {y}%; width: {w}%; z-index: {z}; --r: {r}; --sg: {sg}; --k: {k}; transform: translate(-50%,-50%) rotate({r}deg); filter: drop-shadow(0 18px 22px rgba(40,6,20,.35)); animation: drift {7+abs(k)%5}s ease-in-out {-(abs(k)%7)}s infinite"><div style="aspect-ratio: {ar}; overflow: hidden; position: relative">{inner}</div></div>'
def yell(t,bg,fg,fs,serif=False,small=''):
    font=f'italic 400 {fs}px/1.1 Bodoni Moda, serif' if serif else f'700 {fs}px/.88 Archivo Narrow, Heebo, sans-serif'
    sm=f'<small style="display: block; font: 500 11px Heebo, sans-serif; letter-spacing: .18em; margin-top: 12px; opacity: .75; text-transform: none">{small}</small>' if small else ''
    return f'<div style="position: absolute; inset: 0; background: {bg}; color: {fg}; display: grid; place-items: center; text-align: center; padding: 10%; font: {font}; text-transform: {"none" if serif else "uppercase"}; direction: ltr"><span>{t}{sm}</span></div>'
def pm_desktop():
    img=lambda k:f'<img alt="" src="{U[k]}" style="width: 100%; height: 100%; object-fit: cover; display: block">'
    lensAd=f'''<img alt="מודעת Touch yourself" src="{U['pm-touch']}" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover">
<div class="an" style="position: absolute; inset: 7% 0 auto 0; padding: 0 6%; direction: ltr; text-align: center; opacity: 0; animation: truthT 9s linear infinite"><b style="font: 700 30px/1.02 Archivo Narrow, sans-serif; text-transform: uppercase; color: #F3EDE2; background: #9B1B47; padding: 0 .12em">Touch yourself.</b><br><i style="display: inline-block; margin-top: 8px; font: 15px Bodoni Moda, serif; color: #1E3A2B; background: #CFE06A; padding: .04em .4em">It&#39;s skincare.</i></div>
<div class="an" style="position: absolute; left: 30%; top: 40%; width: 0; height: 0; transform: translate(-50%,-50%); border-radius: 50%; border: 1.5px solid #F3EDE2; box-shadow: 0 0 0 1000px #F3EDE2; animation: lensD 9s cubic-bezier(.45,0,.3,1) infinite"></div>
<div class="an" style="position: absolute; inset: 0; animation: politeT 9s linear infinite">{pm_polite('A nourishing<br>hand cream.','קרם ידיים מזין.',24)}</div>
<div class="an" aria-hidden="true" style="position: absolute; left: 30%; top: 40%; width: 14px; height: 14px; margin: -7px 0 0 -7px; border-radius: 50%; background: #F3EDE2; box-shadow: 0 0 0 2px #9B1B47; animation: curPm 9s cubic-bezier(.45,0,.3,1) infinite"></div>'''
    politeOnly=lambda pl,ph:f'<div style="position: absolute; inset: 0; background: #F3EDE2"></div>{pm_polite(pl,ph,24)}<span style="position: absolute; left: 50%; top: 52%; width: 44px; height: 62px; transform: translate(-50%,-50%); border-radius: 50%; border: 1.5px solid #F3EDE2; box-shadow: 0 0 0 1px rgba(30,58,43,.25); background: url({U["pm-kept"]}) center/cover"></span>'
    cards=[pm_card(90,10,14,-9,1,40,6,yell('Not<br>sorry.','#CFE06A','#1E3A2B',40),'1/1'),
      pm_card(86,36,15,8,-1,-30,2,img('mu-hello'),'1/1'),
      pm_card(71,36,21,-3,1,18,5,politeOnly('A lovely candle<br>for a calm evening.','נר נעים לערב רגוע.')),
      pm_card(52,15,13,10,-1,-44,6,yell('Bad<br>habits.','#F3EDE2','#9B1B47',38,small='since 2026'),'3/4'),
      pm_card(48,52,21,3,-1,-14,5,lensAd),
      pm_card(63,78,14,-10,1,36,2,img('mu-high'),'1/1'),
      pm_card(25,66,21,-4,1,22,5,f'{img("pm-kept")}<div style="position: absolute; inset: 0; background: #F3EDE2"></div>{pm_polite("A thoughtful gift<br>for someone special.","מתנה מתחשבת למישהי מיוחדת.",22)}'),
      pm_card(11,38,14,8,-1,-38,2,img('mu-bad'),'1/1'),
      pm_card(45,89,13,-7,1,30,6,yell('Kind of.','#F3EDE2','#1E3A2B',34,serif=True),'1/1')]
    return f'''<div style="position: absolute; inset: 0; background: #9B1B47; color: #F3EDE2; font-family: Heebo, sans-serif; overflow: hidden">
<div style="position: absolute; top: 20px; left: 100px; width: 1240px; height: 720px">{''.join(cards)}</div>
<p style="position: absolute; bottom: 14px; left: 100px; margin: 0; font-size: 14px; color: rgba(243,237,226,.75)">העבירי את העכבר על המודעות, והחלון יראה לך מה הן באמת אומרות.</p>
</div>'''
def pm_phone():
    return f'''<div style="position: absolute; inset: 0; background: #9B1B47; color: #F3EDE2; font-family: Heebo, sans-serif; overflow: hidden">
<div style="position: absolute; top: 64px; left: 22px; right: 22px">
<span style="font-size: 12px; letter-spacing: .26em; text-transform: uppercase; color: #CFE06A; direction: ltr; display: block; text-align: right">The Campaign</span>
<h2 style="margin: 10px 0 0; font: 700 56px/.86 Archivo Narrow, sans-serif; text-transform: uppercase; direction: ltr; text-align: right">Good manners.<br><span style="color: #CFE06A">Bad habits.</span></h2>
</div>
<div style="position: absolute; top: 236px; left: 270px; width: 96px; transform: rotate(-9deg); filter: drop-shadow(0 12px 16px rgba(40,6,20,.35))"><div style="aspect-ratio: 1; position: relative">{yell('Not<br>sorry.','#CFE06A','#1E3A2B',26)}</div></div>
<div style="position: absolute; top: 300px; left: 31px; width: 328px; transform: rotate(-3deg); filter: drop-shadow(0 18px 22px rgba(40,6,20,.35))">
<div style="aspect-ratio: 4 / 5; position: relative; overflow: hidden">
<img alt="מודעת Touch yourself" src="{U['pm-touch']}" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover">
<div style="position: absolute; inset: 7% 0 auto 0; padding: 0 6%; direction: ltr; text-align: center"><b style="font: 700 34px/1.02 Archivo Narrow, sans-serif; text-transform: uppercase; color: #F3EDE2; background: #9B1B47; padding: 0 .12em">Touch yourself.</b><br><i style="display: inline-block; margin-top: 8px; font: 16px Bodoni Moda, serif; color: #1E3A2B; background: #CFE06A; padding: .04em .4em">It&#39;s skincare.</i></div>
<div class="an" style="position: absolute; inset: 0; background: #F3EDE2; animation: bareM 7s linear infinite">{pm_polite('A nourishing<br>hand cream.','קרם ידיים מזין.',28)}</div>
<div class="an" aria-hidden="true" style="position: absolute; left: 50%; top: 56%; width: 64px; height: 64px; margin: -32px 0 0 -32px; border-radius: 50%; background: rgba(255,255,255,.45); border: 2px solid rgba(255,255,255,.9); opacity: 0; animation: tapM 7s linear infinite"></div>
</div></div>
<p style="position: absolute; top: 760px; left: 22px; right: 22px; margin: 0; text-align: center; font-size: 15px; color: rgba(243,237,226,.8)">בטלפון: הקשה על מודעה מורידה את הנימוס.</p>
</div>'''

# ================= MIEL =================
def bagsvg(w):
    c={'s':'#EBCB9C','h':'#F7EEDC','r':'#F2E7D8'};y=62;layers=''
    for l,hgt in [("s",20),("h",5),("s",20),("h",5),("s",20),("h",5),("s",20),("h",5),("s",20),("h",5),("s",30)]:
        layers+=f'<rect x="138" y="{y}" width="44" height="{hgt+.6}" fill="{c[l]}"></rect>';y+=hgt
    return f'''<svg viewBox="0 0 200 230" width="{w}" height="{w*1.15:.0f}" aria-hidden="true" style="direction: ltr; overflow: visible; display: block; margin: 0 auto"><defs><clipPath id="bagclip"><path d="M140 62 L178 50 L178 208 L140 222z"></path></clipPath></defs><path d="M50 64c0-36 12-52 26-52s26 16 26 52" fill="none" stroke="#C8344F" stroke-width="6" stroke-linecap="round"></path><path d="M88 64c0-36 12-52 26-52s26 16 26 52" fill="none" stroke="#B02A44" stroke-width="6" stroke-linecap="round"></path><path d="M20 62h120v160H20z" fill="#F4ECE0"></path><path d="M20 62h120v160H20z" fill="none" stroke="rgba(74,44,36,.10)"></path><g clip-path="url(#bagclip)"><rect x="138" y="46" width="44" height="180" fill="{c['r']}"></rect>{layers}</g><text x="80" y="148" text-anchor="middle" font-family="Cormorant Garamond,Georgia,serif" font-weight="600" font-size="19" letter-spacing="4" fill="#B8956A">MIEL°</text></svg>'''
# desktop geometry: photo 1100x410 at (170,190); fleurs spot centre ~ (538,386); dock bag centre ~ (720,650)
KF['miel']='''@keyframes mCurD{0%{transform:translate(160px,-120px);opacity:0}8%{opacity:1}14%{transform:translate(0,0)}18%{transform:translate(0,0) scale(.8)}22%{transform:translate(0,0) scale(.8)}46%{transform:translate(182px,262px) scale(.8)}52%{transform:translate(182px,262px)}60%{opacity:1}66%,100%{opacity:0;transform:translate(182px,262px)}}
@keyframes mGhostD{0%,18%{transform:translate(0,0) scale(.4);opacity:0}23%{transform:translate(0,0) scale(1);opacity:1}46%{transform:translate(182px,262px) scale(1);opacity:1}50%{transform:translate(182px,262px) scale(.75);opacity:1}55%,100%{transform:translate(182px,272px) scale(.25);opacity:0}}
@keyframes mDock{0%,20%{transform:translate(-50%,110%)}26%,62%{transform:translate(-50%,0)}70%,100%{transform:translate(-50%,110%)}}
@keyframes mHot{0%,42%{transform:none}46%,52%{transform:scale(1.12)}55%{transform:translateY(6px) scaleY(.96)}58%{transform:translateY(-4px)}61%,100%{transform:none}}
@keyframes mSpot{0%,16%{opacity:0}19%,60%{opacity:1}66%,100%{opacity:0}}
@keyframes mBar{0%,56%{opacity:0;transform:translateY(16px)}62%,92%{opacity:1;transform:none}98%,100%{opacity:0}}
@keyframes mCurM{0%{transform:translate(60px,-60px);opacity:0}8%{opacity:1}14%{transform:translate(0,0)}18%,24%{transform:translate(0,0) scale(.8)}46%{transform:translate(30px,300px) scale(.8)}52%{transform:translate(30px,300px)}60%{opacity:1}66%,100%{opacity:0;transform:translate(30px,300px)}}
@keyframes mGhostM{0%,20%{transform:translate(0,0) scale(.4);opacity:0}25%{transform:translate(0,0) scale(1);opacity:1}46%{transform:translate(30px,300px) scale(1);opacity:1}50%{transform:translate(30px,300px) scale(.75)}55%,100%{transform:translate(30px,310px) scale(.25);opacity:0}}
'''
def miel_vitrine(w):
    h=w*540/1448
    spots=[('rose','La Rose','הוורודה',6.6,17.6,15.5,65.7),('fleurs','Les Fleurs','הפרחונית',25.9,16.7,15.2,62),('cacao','Le Cacao','השוקולדית',46.6,14.8,13.8,59.3),('citron','Le Citron','הלימונית',62.5,13,14.8,56.5),('pistache','La Pistache','הפיסטוקית',80.1,13.9,13.5,50.9)]
    s=''
    for k,fr,he,l,t,ww,hh in spots:
        ring=f'<span class="an" style="position: absolute; inset: 0; border-radius: 16px; background: rgba(255,255,255,.18); box-shadow: 0 0 0 2px #B8956A inset; opacity: 0; animation: mSpot 9s linear infinite"></span>' if k=='fleurs' else ''
        s+=f'''<span style="position: absolute; left: {l}%; top: {t}%; width: {ww}%; height: {hh}%">{ring}<span style="position: absolute; top: 8%; left: 50%; width: 12px; height: 12px; margin-left: -6px; border-radius: 50%; background: #FFF"></span><span style="position: absolute; bottom: 3%; left: 50%; transform: translateX(-50%); white-space: nowrap; background: rgba(251,244,238,.94); border: 1px solid rgba(184,149,106,.45); border-radius: 8px; padding: 3px 10px 4px; font-size: 12px; line-height: 1.2; color: #4A2C24; text-align: center"><b style="display: block; font: 600 14px Cormorant Garamond, serif; direction: ltr">{fr}</b>{he}</span></span>'''
    return f'<div style="position: relative; width: {w}px; height: {h:.0f}px"><img alt="הוויטרינה של MIEL°: חמש פרוסות החתימה" src="{U["miel-vitrine"]}" style="position: absolute; inset: 0; width: 100%; height: 100%">{s}</div>'
def miel_dock(name,bag):
    return f'''<div class="an" style="position: absolute; left: 50%; bottom: 0; z-index: 40; transform: translate(-50%,110%); background: rgba(251,244,238,.96); border: 1px solid rgba(184,149,106,.45); border-bottom: 0; border-radius: 26px 26px 0 0; padding: 16px 34px 12px; text-align: center; box-shadow: 0 -20px 40px -24px rgba(74,44,36,.45); animation: mDock 9s cubic-bezier(.2,.7,.2,1) infinite">
<div class="an" style="animation: mHot 9s linear infinite">{bagsvg(bag)}</div><span style="display: block; font-size: 13px; font-weight: 600; color: #B8956A; margin-top: 4px">שחררי לתוך השקית</span></div>'''
def miel_ghost(x,y,anim,w,h):
    return f'<img class="an" alt="" src="{U["miel-slice"]}" style="position: absolute; left: {x-w/2:.0f}px; top: {y-h/2:.0f}px; width: {w}px; height: {h}px; object-fit: cover; border-radius: 18px; border: 3px solid #FFF; box-shadow: 0 0 0 1px rgba(184,149,106,.45), 0 18px 18px rgba(74,44,36,.35); z-index: 50; opacity: 0; animation: {anim} 9s cubic-bezier(.45,0,.3,1) infinite">'
def miel_bar(bottom):
    return f'<div class="an" style="position: absolute; left: 50%; bottom: {bottom}px; margin-left: -200px; width: 400px; box-sizing: border-box; display: flex; justify-content: space-between; align-items: center; background: #FFF; border: 1px solid rgba(74,44,36,.14); border-radius: 999px; padding: 6px 6px 6px 6px; padding-inline-start: 20px; font-size: 15px; box-shadow: 0 16px 30px -18px rgba(74,44,36,.45); opacity: 0; z-index: 45; animation: mBar 9s linear infinite"><span>עוגה אחת בשקית · <span style="font-family: Cormorant Garamond, serif; direction: ltr">₪ 290</span></span><span style="background: #4A2C24; color: #F6EADF; border-radius: 999px; padding: 9px 20px; font-weight: 600">לקופה</span></div>'
def miel_desktop():
    return f'''<div style="position: absolute; inset: 0; background: linear-gradient(180deg,#F6EADF,#F3E4DF); color: #4A2C24; font-family: Assistant, sans-serif; overflow: hidden">
<div style="position: absolute; top: 38px; left: 170px; right: 170px">
<p style="margin: 0 0 10px; font-size: 13px; letter-spacing: .2em; color: #B8956A; font-weight: 600">La Vitrine · הוויטרינה</p>
<h2 style="margin: 0; font: 500 44px/1.1 Frank Ruhl Libre, serif">בוחרים לפי הפרוסה. <b style="font-weight: 500; color: #C98989">לוקחים את השלמה.</b></h2>
</div>
<div style="position: absolute; top: 150px; left: 170px; border-radius: 22px; overflow: hidden; border: 2px solid rgba(184,149,106,.45); box-shadow: 0 30px 60px -34px rgba(74,44,36,.45)">{miel_vitrine(1100)}</div>
<p style="position: absolute; top: 580px; left: 0; right: 0; margin: 0; text-align: center; font-size: 13px; opacity: .72">גררי פרוסה אל השקית, והעוגה השלמה נכנסת · או לחצי עליה</p>
{miel_ghost(538,350,'mGhostD',140,160)}
<div class="an" aria-hidden="true" style="position: absolute; left: 516px; top: 328px; width: 44px; height: 44px; border-radius: 50%; background: rgba(255,255,255,.55); border: 2px solid rgba(74,44,36,.7); z-index: 60; animation: mCurD 9s cubic-bezier(.45,0,.3,1) infinite"></div>
{miel_dock('d',120)}
{miel_bar(26)}
</div>'''
def miel_phone():
    return f'''<div style="position: absolute; inset: 0; background: linear-gradient(180deg,#F6EADF,#F3E4DF); color: #4A2C24; font-family: Assistant, sans-serif; overflow: hidden">
<div style="position: absolute; top: 64px; left: 18px; right: 18px">
<p style="margin: 0 0 8px; font-size: 12px; letter-spacing: .2em; color: #B8956A; font-weight: 600">La Vitrine · הוויטרינה</p>
<h2 style="margin: 0; font: 500 34px/1.1 Frank Ruhl Libre, serif">בוחרים לפי הפרוסה.<br><b style="font-weight: 500; color: #C98989">לוקחים את השלמה.</b></h2>
<p style="margin: 12px 0 0; font-size: 15px; line-height: 1.6">בוויטרינה עומדות רק פרוסות, והחתך פונה החוצה.</p>
</div>
<div style="position: absolute; top: 300px; left: 0; width: 390px; height: 262px; overflow: hidden; border-top: 2px solid rgba(184,149,106,.45); border-bottom: 2px solid rgba(184,149,106,.45)"><div style="position: absolute; top: 0; left: -150px">{miel_vitrine(702)}</div></div>
<p style="position: absolute; top: 576px; left: 18px; right: 18px; margin: 0; text-align: center; font-size: 13px; opacity: .72">לחיצה ארוכה על פרוסה וגרירה אל השקית</p>
{miel_ghost(188,400,'mGhostM',110,126)}
<div class="an" aria-hidden="true" style="position: absolute; left: 164px; top: 376px; width: 48px; height: 48px; border-radius: 50%; background: rgba(255,255,255,.55); border: 2px solid rgba(74,44,36,.7); z-index: 60; animation: mCurM 9s cubic-bezier(.45,0,.3,1) infinite"></div>
{miel_dock('m',100)}
</div>'''

# ================= slide shell =================
WORLDS=[
 dict(f='World01-OneOfOne.dc.html',no='No. 08',name='ONE OF ONE°',slug='one-of-one',kf='oo',d=oo_desktop,p=oo_phone,
  he='חולצה אחת. שמונה מצבי רוח.',la='My mood. My rules. My shirt.',
  cap='גוררים את המוט, והחולצות מתנדנדות על הקולבים. בוחרים אחת, והיא יורדת אלייך.'),
 dict(f='World02-Rue.dc.html',no='No. 07',name='RUE°',slug='rue',kf='',d=rue_desktop,p=rue_phone,
  he='אותה כתובת. סטנדרט אחר.',la='Same address. Another standard.',
  cap='הבניין בדמדומים, ודירה אחרי דירה נדלק בה האור. המספר סופר את המשפחות שחזרו הביתה.'),
 dict(f='World03-Bol.dc.html',no='No. 09',name='BOL°',slug='bol',kf='',d=bol_desktop,p=bol_phone,
  he='בול מה שבחרת.',la='Le blanc d’abord. La couleur, c’est vous.',
  cap='קערות החתימה מסתובבות פנימה מהצד, אחת אחרי השנייה, והשם והמחיר מתחלפים איתן.'),
 dict(f='World04-Velune.dc.html',no='No. 25',name='VELUNE°',slug='velune',kf='',d=vel_desktop,p=vel_phone,
  he='בושם הוא לא ריח. הוא מקום.',la='Un parfum n’est pas une odeur. C’est un lieu.',
  cap='הפרי נפתח על הענף, טיפה אחת יורדת אל השיש, והבקבוק עולה מאותה נקודה.'),
 dict(f='World05-PardonMe.dc.html',no='No. 29',name='PARDON ME°',slug='pardon-me',kf='pm',d=pm_desktop,p=pm_phone,
  he='מנומס מבחוץ. לא מתנצל מבפנים.',la='I’m Not Sorry.',
  cap='כל מודעה מנומסת. החלון חושף מה היא באמת אומרת, ובטלפון הקשה מורידה את הנימוס.'),
 dict(f='World06-Miel.dc.html',no='No. 27',name='MIEL°',slug='miel',kf='miel',d=miel_desktop,p=miel_phone,
  he='רומנטיקה מתחילה מבפנים.',la='La romance commence à l’intérieur.',
  cap='גוררים פרוסה מהוויטרינה אל השקית, והעוגה השלמה נכנסת פנימה.'),
]
def scaled(inner,w,h,s):
    return f'<div style="position: absolute; top: 0; left: 0; width: {w}px; height: {h}px; transform: scale({s:.4f}); transform-origin: 0 0">{inner}</div>'
def world(i,w):
    n=i+2
    return head(f"{w['name']} · {w['he']}",KF.get(w['kf'],'')) + f'''<div style="position: absolute; top: 80px; left: 80px; right: 80px; display: flex; flex-direction: column; gap: 14px">
<div style="display: flex; justify-content: space-between; align-items: baseline; font-family: {LAB}; font-size: 22px; letter-spacing: .18em; color: {CT}">
<span><span style="direction: ltr; unicode-bidi: isolate">{w['no']} · {w['name']}</span> <span style="font-family: {HEB}; letter-spacing: .04em">· עולם מותג קונספט</span></span>
<span style="direction: ltr; unicode-bidi: isolate; color: {SOFT}">0{n} / 08</span>
</div>
<h1 style="margin: 18px 0 0; font-size: 68px; line-height: 1.12; font-weight: 600; color: {INK}">{w['he']}</h1>
<p style="margin: 0; font-family: {DISP}; font-style: italic; font-size: 50px; line-height: 1.1; color: {COP}; direction: ltr; text-align: right">{w['la']}</p>
</div>
<div style="position: absolute; top: 470px; left: 40px; width: 1000px; height: 560px">
<div style="position: absolute; top: 10px; right: 0; width: 760px; height: 438px; border-radius: 18px; background: #FFFFFF; overflow: hidden; box-shadow: 0 30px 60px rgba(20,30,45,.16), 0 0 0 1px rgba(20,30,45,.08)">
<div style="height: 36px; display: flex; align-items: center; gap: 8px; padding: 0 16px; background: {DEEP}; direction: ltr">
<span style="width: 11px; height: 11px; border-radius: 999px; background: #D9AE85"></span><span style="width: 11px; height: 11px; border-radius: 999px; background: #D9AE85"></span><span style="width: 11px; height: 11px; border-radius: 999px; background: #D9AE85"></span>
<span style="margin-left: 18px; padding: 3px 14px; border-radius: 999px; background: {CREAM}; font-family: {LAB}; font-size: 13px; color: {SOFT}">hagitantebi.co.il/{w['slug']}</span>
</div>
<div style="position: relative; height: 402px; overflow: hidden; direction: rtl">{scaled(w['d'](),1440,762,760/1440)}</div>
</div>
<div style="position: absolute; top: 466px; right: 0; font-size: 22px; letter-spacing: .12em; color: {CT}">דסקטופ</div>
<div style="position: absolute; left: 0; top: 0; width: 220px; height: 460px; box-sizing: border-box; border-radius: 40px; background: {INK}; padding: 8px; box-shadow: 0 30px 60px rgba(20,30,45,.28)">
<div style="position: relative; width: 204px; height: 444px; border-radius: 32px; overflow: hidden; direction: rtl">
{scaled(w['p'](),390,851,204/390)}
<div aria-hidden="true" style="position: absolute; top: 9px; left: 74px; width: 56px; height: 17px; border-radius: 999px; background: {INK}"></div>
</div>
</div>
<div style="position: absolute; top: 478px; left: 0; width: 220px; text-align: center; font-size: 22px; letter-spacing: .12em; color: {CT}">מובייל</div>
</div>
<p style="position: absolute; top: 1078px; left: 80px; right: 80px; margin: 0; font-size: 32px; line-height: 1.45; color: {SOFT}"><b style="color: {INK}; font-weight: 600">הרגע:</b> {w['cap']}</p>
''' + BALL + FOOT

files={}
for i,w in enumerate(WORLDS): files[w['f']]=world(i,w)

# CTA with six live mini phones
mini=''
for w in WORLDS:
    mini+=f'''<div style="display: flex; flex-direction: column; align-items: center; gap: 10px">
<div style="width: 132px; height: 280px; border-radius: 24px; background: {INK}; padding: 6px; box-sizing: border-box; box-shadow: 0 16px 30px rgba(20,30,45,.22)"><div style="width: 120px; height: 268px; border-radius: 19px; overflow: hidden; position: relative; direction: rtl">{scaled(w['p'](),390,851,120/390)}</div></div>
<span style="font-family: {LAB}; font-size: 13px; letter-spacing: .12em; color: {SOFT}; direction: ltr">{w['name']}</span></div>
'''
allkf=''.join(KF.values())
files['Slide08-CTA.dc.html']=head('סיום · אבחון פער המותג',allkf) + f'''<div style="position: absolute; top: 80px; left: 80px; right: 80px; display: flex; flex-direction: column; gap: 24px">
<div style="display: flex; justify-content: space-between; font-family: {LAB}; font-size: 22px; letter-spacing: .18em; color: {CT}"><span style="font-family: {HEB}; letter-spacing: .06em">ומה המותג שלך מבטיח?</span><span style="direction: ltr; unicode-bidi: isolate; color: {SOFT}">08 / 08</span></div>
<h1 style="margin: 10px 0 0; font-size: 96px; line-height: 1.08; font-weight: 600">הבטחה אחת. <span style="color: {COP}">בכל מסך.</span></h1>
<p style="margin: 0; font-size: 38px; line-height: 1.45; color: {SOFT}">עולם מותג מתחיל בהחלטה מה את מבטיחה. ממנה נגזרים כל מסך, כל תנועה וכל אריזה.</p>
</div>
<div style="position: absolute; top: 560px; left: 80px; right: 80px; display: flex; justify-content: space-between">
{mini}</div>
<div style="position: absolute; top: 930px; left: 80px; right: 80px; display: flex; flex-direction: column; align-items: center; gap: 14px">
<a href="https://hagitantebi.co.il" style="display: inline-flex; align-items: center; justify-content: center; min-width: 520px; height: 104px; padding: 0 48px; box-sizing: border-box; border-radius: 12px; background: {INK}; color: {CREAM}; font-size: 44px; font-weight: 600; text-decoration: none">אבחון פער המותג</a>
<span style="font-size: 30px; color: {SOFT}">30 דק׳ · בלי עלות</span>
</div>
''' + BALL + FOOT

# cover: tiles become live mini desktops? keep image tiles but use hero assets
tiles=[('el-sweet-tomato','ONE OF ONE°','contain','#F4F1EA'),('rue-hero','RUE°','cover','#14122A'),('bol-soleil','BOL°','contain','#F7F5F0'),('fr12','VELUNE°','cover','#C4D2E0'),('pm-touch','PARDON ME°','cover','#9B1B47'),('miel-slice','MIEL°','cover','#F6ECE6')]
T=''.join(f'''<div style="position: relative; height: 250px; border-radius: 20px; overflow: hidden; background: {bg}; box-shadow: 0 14px 30px rgba(20,30,45,.10)">
<img alt="{n}" src="{U[k]}" style="position: absolute; {'inset: 30px 30px 60px' if fit=='contain' else 'inset: 0'}; width: {'calc(100% - 60px)' if fit=='contain' else '100%'}; height: {'calc(100% - 90px)' if fit=='contain' else '100%'}; object-fit: {fit}; object-position: {'22% 50%' if k=='rue-hero' else '50% 50%'}">
<span style="position: absolute; bottom: 12px; right: 12px; padding: 5px 12px; border-radius: 999px; background: rgba(242,235,220,.92); font-family: {LAB}; font-size: 15px; letter-spacing: .14em; color: {INK}; direction: ltr">{n}</span>
</div>
''' for k,n,fit,bg in tiles)
files['Main.dc.html']=head('פתיחה · מה המותג שלך מבטיח') + f'''<div style="position: absolute; top: 80px; left: 80px; right: 80px; display: flex; flex-direction: column; gap: 24px">
<div style="display: flex; justify-content: space-between; font-family: {LAB}; font-size: 22px; letter-spacing: .18em; color: {CT}"><span style="font-family: {HEB}; letter-spacing: .06em">6 עולמות מותג קונספט</span><span style="direction: ltr; unicode-bidi: isolate; color: {SOFT}">01 / 08</span></div>
<h1 style="margin: 10px 0 0; font-size: 96px; line-height: 1.08; font-weight: 600">מה המותג שלך מבטיח, <span style="color: {COP}">בשנייה אחת?</span></h1>
<p style="margin: 0; font-size: 38px; line-height: 1.45; color: {SOFT}">שש הבטחות, כל אחת ברגע אחד שמבינים בלי מילים. בדסקטופ ובמובייל.</p>
</div>
<div style="position: absolute; top: 600px; left: 80px; right: 80px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px">
{T}</div>
<div style="position: absolute; top: 1150px; left: 80px; font-size: 28px; color: {INK}; font-weight: 500">החליקי ←</div>
''' + BALL + FOOT

for f,c in files.items(): open(R+f,'w').write(c); print(f,len(c))
