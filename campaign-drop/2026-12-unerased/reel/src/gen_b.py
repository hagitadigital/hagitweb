# UNERASED° · version B: frame 0 half sketch / half colour · studio reel (9:16), hook "מה היה המחק שלא הסכמת להחליף?" · same engine as CHASEN° C (little Hagit + copper line and ball).
# Builds reel.html next to this file. Render: node <skill>/scripts/render.js reel.html 22.5 out.mp4
import os, glob
HERE = os.path.dirname(os.path.abspath(__file__))
D = 19.2
SND = 0.0
def P(t): return '%.3f%%' % (max(0, min(D, t)) / D * 100)

CREAM, COPPER, INK, PLUM, GOLD, MUTED = '#FAF5EE', '#C4765A', '#3A2A30', '#5C3F4A', '#A8844E', '#7A6670'
FR = "font-family:'Frank Ruhl Libre',serif"
HE = "font-family:'Heebo',sans-serif"
LA = "font-family:'Plus Jakarta Sans',sans-serif;letter-spacing:.32em;text-transform:uppercase"
CO = "font-family:'Cormorant Garamond',serif;font-style:italic"
css, html = [], []
n = [0]
def kf(body):
    n[0] += 1; k = 'k%d' % n[0]; css.append('@keyframes %s{%s}' % (k, body)); return k
def show(a, b, f=.3):
    s = '0%{opacity:1}' if a <= 0 else '0%%,%s{opacity:0}%s{opacity:1}' % (P(a - f), P(a))
    e = '100%{opacity:1}' if b >= D else '%s{opacity:1}%s,100%%{opacity:0}' % (P(b), P(b + f))
    return 'animation-name:%s' % kf(s + e)
def rise(t, dur=.6, dy=40):
    return 'animation-name:%s' % kf('0%%,%s{opacity:0;transform:translateY(%dpx)}%s,100%%{opacity:1;transform:none}' % (P(t), dy, P(t + dur)))
def seq(path, frm, to, by, start, step, extra=''):
    out = ['<div class="stack" style="%s">' % extra]
    pad = lambda i: path % i
    out.append('<img class="cover" src="%s" alt="">' % pad(frm))
    i, last = 0, frm
    for f in range(frm, to + 1, by):
        out.append('<img class="cover bf" src="%s" alt="" style="animation-delay:%.3fs">' % (pad(f), start + i * step)); i += 1; last = f
    th = start + i * step
    out.append('<img class="cover" src="%s" alt="" style="animation-name:%s;animation-timing-function:linear">' % (pad(last), kf('0%%,%s{opacity:0}%s,100%%{opacity:1}' % (P(th - .03), P(th)))))
    out.append('</div>'); return '\n'.join(out)

# ── S1 · HOOK 0–2.8: frame 0 is half sketch, half colour (the eraser brings it back) ──
T1 = 2.8
html.append('<section class="scene" style="%s;background:%s">' % (show(0, T1, .15), CREAM))
html.append('<div class="stack" style="transform-origin:50%% 20%%;animation-name:%s;animation-timing-function:linear">%s</div>' % (
    kf('0%%{transform:translateY(-40px) scale(1.04)}%s,100%%{transform:translateY(-40px) scale(1.12)}' % P(T1)), seq('a/hf/hf_%03d.jpg', 270, 300, 1, 0.0, 2.7 / 31)))
html.append('<div class="stack" style="background:linear-gradient(180deg,rgba(250,245,238,0) 0%,rgba(250,245,238,0) 62%,rgba(250,245,238,.94) 74%,rgba(250,245,238,.98) 100%)"></div>')
html.append('<div style="position:absolute;top:1782px;left:0;right:0;text-align:center;%s;font-size:22px;color:%s" dir="ltr">Unerased° · Maison de Parfum</div>' % (LA, GOLD))
html.append('<div style="position:absolute;top:1824px;left:0;right:0;text-align:center;%s;font-size:26px;letter-spacing:.06em;color:%s" dir="rtl">עולם קונספט · Brand Worlds Studio</div>' % (HE, MUTED))
html.append('''<div style="position:absolute;top:1430px;left:40px;right:40px;text-align:center;%s;color:%s;%s" dir="rtl">
  <div style="font-size:118px;font-weight:500;line-height:1.06">מה היה <span style="color:#B8506A">המחק</span></div>
  <div style="font-size:118px;font-weight:500;line-height:1.1">שלא הסכמת להחליף?</div>
</div>''' % (FR, '#2A1D22', show(0, 2.6, .2)))
ul = 'M 230 1738 C 400 1726, 620 1750, 850 1734'
draw = kf('0%%,%s{stroke-dashoffset:1}%s,%s{stroke-dashoffset:0}%s,100%%{stroke-dashoffset:-1}' % (P(.25), P(.85), P(1.6), P(2.3)))
html.append('<svg class="stack" viewBox="0 0 1080 1920" style="%s"><path d="%s" pathLength="1" style="fill:none;stroke:#B8506A;stroke-width:8;stroke-linecap:round;stroke-dasharray:1 1;opacity:.85;animation-name:%s;animation-timing-function:ease-in-out"/></svg>' % (show(0, 2.6, .2), ul, draw))
html.append('</section>')

# ── S2 · 2.8–5.4 back to the desk: the pink eraser moves and the satin ribbon sweeps the sketch ──
A2, B2 = 2.8, 5.4
html.append('<section class="scene" style="%s;background:%s">' % (show(A2, B2, .2), CREAM))
html.append(seq('a/hf/hf_%03d.jpg', 40, 156, 1, A2, (B2 - A2 - .1) / 117))
html.append('<div class="stack" style="background:linear-gradient(180deg,rgba(250,245,238,.92) 0%,rgba(250,245,238,.6) 20%,rgba(250,245,238,0) 34%)"></div>')
html.append('<div style="position:absolute;top:110px;left:0;right:0;text-align:center;%s;font-size:22px;color:%s" dir="ltr">Unerased° · Remember</div>' % (LA, GOLD))
html.append('''<div style="position:absolute;top:180px;left:60px;right:60px;text-align:center;%s;color:%s" dir="rtl">
  <div class="mask"><div style="font-size:110px;font-weight:400;line-height:1.1;%s">גדלנו.</div></div>
  <div class="mask"><div style="font-size:96px;font-weight:500;line-height:1.15;color:%s;%s">הזיכרונות שלנו לא.</div></div>
</div>''' % (FR, INK, rise(A2 + .25, .5, 120), PLUM, rise(A2 + .75, .5, 130)))
html.append('</section>')

# ── S3 · 5.4–9.9 the live site on a phone: the Duo, then the five scents tab by tab ──
A3, B3 = 5.4, 9.9
SCR0 = 5.45
html.append('<section class="scene" style="%s;background:radial-gradient(ellipse 75%% 58%% at 50%% 54%%,#FFFDF9 0%%,#F4E6E1 55%%,#E7DACB 100%%)">' % show(A3, B3, .2))
html.append('''<div style="position:absolute;top:150px;left:60px;right:60px;text-align:center;%s;color:%s" dir="rtl">
  <div style="font-size:78px;font-weight:400;line-height:1.15;%s">המחק נשאר מחק.</div>
  <div style="font-size:86px;font-weight:500;line-height:1.2;color:%s;%s">הבקבוק גדל.</div>
</div>''' % (FR, INK, rise(A3 + .2, .4), PLUM, rise(A3 + .6, .4)))
turn = kf('0%%,%s{transform:rotateY(-78deg) rotateX(14deg) translateZ(-500px) translateY(120px)}%s{transform:rotateY(-16deg) rotateX(5deg) translateZ(0) translateY(0)}%s{transform:rotateY(12deg) rotateX(3deg) translateZ(40px)}%s,100%%{transform:rotateY(84deg) rotateX(2deg) translateZ(-200px)}' % (P(A3), P(A3 + .55), P(B3 - .45), P(B3 + .1)))
sheen = kf('0%%,%s{transform:translateX(-120%%)}%s,%s{transform:translateX(120%%)}%s{transform:translateX(-120%%)}%s,100%%{transform:translateX(120%%)}' % (P(A3 + .5), P(A3 + 1.4), P(B3 - 1.4), P(B3 - 1.39), P(B3 - .5)))
html.append('''<div style="position:absolute;left:0;right:0;top:470px;height:1240px;perspective:2200px;perspective-origin:50%% 40%%">
 <div style="position:absolute;left:265px;top:20px;width:550px;height:1150px;transform-style:preserve-3d;animation-name:%s;animation-timing-function:cubic-bezier(.3,0,.2,1)">
  <div style="position:absolute;inset:0;border-radius:74px;background:linear-gradient(135deg,#5C3F4A,#2A1E23 40%%,#3A2A30);box-shadow:0 60px 120px rgba(58,42,48,.35),0 0 0 2px rgba(168,132,78,.55),inset 0 0 0 2px rgba(255,255,255,.1)"></div>
  <div style="position:absolute;left:18px;top:18px;right:18px;bottom:18px;border-radius:58px;overflow:hidden;background:%s">
   %s
   <div class="stack" style="background:linear-gradient(115deg,rgba(255,255,255,0) 38%%,rgba(255,240,235,.35) 50%%,rgba(255,255,255,0) 62%%);animation-name:%s;animation-timing-function:linear"></div>
   <div style="position:absolute;top:14px;left:50%%;width:150px;height:38px;margin-left:-75px;border-radius:20px;background:#0A0A0A"></div>
  </div>
 </div>
</div>''' % (turn, CREAM, seq('a/scr/scr_%03d.jpg', 1, 136, 1, SCR0, 1 / 30), sheen))
html.append('<div style="position:absolute;top:1760px;left:0;right:0;text-align:center;%s;font-size:22px;color:%s;%s" dir="ltr">The Collection · unerased° · live</div>' % (LA, GOLD, rise(A3 + 1.2, .5, 16)))
html.append('</section>')

# ── S3b · 9.9–13.6 six touchpoints on a turning ring ──
A4b, B4b = 9.9, 13.6
TP = [('erasers', 'Les Gommes', 'המחקים'), ('duo', 'Le Duo', 'הזוג'), ('collector', 'Le Coffret', 'קופסת האספנות'),
      ('card', 'La Carte', 'כרטיס האספנית'), ('archive', "L'Archive", 'ארכיון הזיכרונות'), ('bottle', 'Le Flacon', 'הבקבוק')]
STEPS4 = [A4b + .4 + k * .6 for k in range(5)]
TURN = .38
rk = '0%%,%s{transform:rotateY(0deg)}' % P(STEPS4[0])
for k, t in enumerate(STEPS4):
    rk += '%s,%s{transform:rotateY(%ddeg)}' % (P(t + TURN), P(STEPS4[k + 1]) if k < 4 else '100%', -60 * (k + 1))
ringk = kf(rk)
html.append('<section class="scene" style="%s;background:radial-gradient(ellipse 80%% 60%% at 50%% 46%%,#FFFDF9 0%%,#F4E6E1 60%%,#E2CFC6 100%%)">' % show(A4b, B4b, .2))
html.append('<div style="position:absolute;top:150px;left:0;right:0;text-align:center;%s;font-size:24px;color:%s;%s" dir="ltr">Unerased° · Les touchpoints</div>' % (LA, GOLD, rise(A4b + .1, .4, 16)))
slots = ''.join('''<div style="position:absolute;left:-200px;top:-300px;width:400px;height:600px;transform:rotateY(%ddeg) translateZ(430px);backface-visibility:hidden;-webkit-backface-visibility:hidden">
  <img src="a/tp/%s.jpg" alt="" style="width:400px;height:600px;border-radius:30px;display:block;box-shadow:0 30px 70px rgba(58,42,48,.28),0 0 0 2px rgba(168,132,78,.45)">
  <div style="position:absolute;inset:0;border-radius:30px;background:linear-gradient(115deg,rgba(255,255,255,0) 40%%,rgba(255,240,235,.22) 52%%,rgba(255,255,255,0) 64%%)"></div>
</div>''' % (i * 60, slug) for i, (slug, _, _) in enumerate(TP))
html.append('''<div style="position:absolute;left:540px;top:880px;width:0;height:0;perspective:1900px;perspective-origin:0 -120px">
 <div style="position:absolute;transform-style:preserve-3d;transform:rotateX(-6deg)">
  <div style="position:absolute;transform-style:preserve-3d;animation-name:%s;animation-timing-function:cubic-bezier(.55,0,.25,1)">%s</div>
 </div>
</div>''' % (ringk, slots))
def win(i):
    a = A4b + .1 if i == 0 else STEPS4[i - 1] + TURN - .1
    b = STEPS4[i] + .05 if i < 5 else B4b + 1
    return a, b
for i, (slug, fr, he) in enumerate(TP):
    a, b = win(i)
    html.append('<div style="position:absolute;top:1340px;left:0;right:0;display:flex;justify-content:center;align-items:baseline;gap:26px;%s" dir="rtl"><span style="%s;font-size:46px;font-weight:500;color:%s">%s</span><span style="%s;font-size:92px;color:%s" dir="ltr">%s</span></div>' % (
        show(a, b, .12), FR, GOLD, he, CO, PLUM, fr))
html.append('<div style="position:absolute;top:1520px;left:0;right:0;display:flex;justify-content:center;gap:16px">%s</div>' % ''.join(
    '<i style="display:block;width:12px;height:12px;border-radius:6px;background:rgba(92,63,74,.2);position:relative"><b style="position:absolute;inset:0;border-radius:6px;background:%s;%s"></b></i>' % (COPPER, show(*win(i), .1)) for i in range(6)))
CODES = {'erasers': ['מספר במקום לוגו', 'שרוול דו־צבעי', 'צבע הטעם'], 'duo': ['שני גילים', 'אותו צבע', 'אותו מספר'],
         'collector': ['מגירה עם סרט ורוד', 'חמש מיניאטורות', 'צבע הטעם'], 'card': ['ממוספר אישית', 'גומחה לכל ניחוח', 'הגומחה השישית'],
         'archive': ['סיפור ילדות על כרטיס', 'מגירה לכל זיכרון', 'הקהילה כקמפיין'], 'bottle': ['פקק בחיתוך אחד', 'שרוול דו־צבעי', 'זכוכית עבה']}
for i, (slug, fr, he) in enumerate(TP):
    a, b = win(i)
    chips = ''.join('<span style="padding:12px 30px;border:2px solid %s;border-radius:999px;background:rgba(255,253,249,.7);%s;font-size:34px;color:%s;white-space:nowrap">%s</span>' % ('#D9A9B3', HE, INK, c) for c in CODES[slug])
    html.append('<div style="position:absolute;top:1600px;left:40px;right:40px;display:flex;flex-wrap:wrap;justify-content:center;gap:16px;%s" dir="rtl">%s</div>' % (show(a, b, .12), chips))
html.append('</section>')

# ── S4 · 13.6–15.4 five scents: the colour steps, the bottle changes ──
A4, B4 = 13.6, 15.4
FL = [('01', 'Strawberry'), ('02', 'Peach'), ('03', 'Apple'), ('04', 'Grape'), ('05', 'Vanilla')]
BGS = ['#E2A9B5', '#F0BE9F', '#B6C6A2', '#C2AEDA', '#EEDDA8']
html.append('<section class="scene" style="%s">' % show(A4, B4, .15))
steps = [A4 + i * .36 for i in range(5)]
bgk = '0%%,%s{background-color:%s}' % (P(steps[0]), BGS[0]) + ''.join('%s,%s{background-color:%s}' % (P(steps[i]), P((steps[i + 1] - .01) if i < 4 else D), BGS[i]) for i in range(1, 5))
html.append('<div class="stack" style="animation-name:%s;animation-timing-function:steps(1,end)"></div>' % kf(bgk))
for i, (num, name) in enumerate(FL):
    a = steps[i]; b = steps[i + 1] if i < 4 else B4 + 1
    vis = kf('0%%,%s{opacity:0}%s,%s{opacity:1}%s,100%%{opacity:0}' % (P(a - .001), P(a), P(b - .001), P(b))) if i else kf('0%%,%s{opacity:1}%s,100%%{opacity:0}' % (P(b - .001), P(b)))
    html.append('<div class="stack" style="animation-name:%s;animation-timing-function:steps(1,end)"><img src="a/bt/%s.jpg" alt="" style="position:absolute;left:150px;top:300px;width:780px;height:780px;border-radius:36px;box-shadow:0 40px 90px rgba(58,42,48,.28)"></div>' % (vis, num))
html.append('''<div style="position:absolute;top:1190px;left:0;right:0;height:440px;background:%s;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px;%s">
  <div style="%s;font-size:100px;font-weight:400;line-height:1;color:%s" dir="rtl">חמישה מחקים.</div>
  <div style="%s;font-size:100px;font-weight:500;line-height:1;color:%s" dir="rtl">חמישה בשמים.</div>
  <div style="position:relative;height:60px;width:100%%">%s</div>
</div>''' % (INK, rise(A4 + .05, .4, 30), FR, CREAM, FR, CREAM,
             ''.join('<div style="position:absolute;inset:0;text-align:center;%s;font-size:54px;line-height:60px;color:%s;%s" dir="ltr">%s</div>' % (
                 CO, BGS[i], show(steps[i] + (.02 if i else .3), (steps[i + 1] if i < 4 else B4 + 1) - .02, .06), 'N° %s · %s' % FL[i]) for i in range(5))))
html.append('</section>')

# ── S6 · the promise, then the studio outro (the world shrinks into the window) ──
A6 = 15.4
SH = 16.6
S_BG, S_INK = '#FAF8F3', '#6B563F'
html.append('<section class="scene" style="%s;background:%s">' % (show(SH, D, .25), S_BG))
html.append('''<div style="position:absolute;top:96px;left:70px;right:70px;display:flex;flex-direction:column;align-items:center;gap:16px;text-align:center;%s">
  <div style="font-size:28px;font-weight:500;letter-spacing:.06em;color:%s" dir="rtl"><span dir="ltr">UNERASED°</span> · עולם קונספט 19</div>
  <div style="font-size:64px;font-weight:600;line-height:1.2;color:%s;%s" dir="rtl">נוסטלגיה לא מוכרת מראה.<br>היא מוכרת <span style="color:%s">תנועה</span>.</div>
</div>''' % (HE, COPPER, S_INK, rise(SH + .35, .5, 24), COPPER))
html.append('''<div style="position:absolute;top:1440px;left:70px;right:70px;display:flex;flex-direction:column;align-items:center;gap:24px;text-align:center;%s;%s">
  <div style="font-size:46px;font-weight:500;line-height:1.3;color:%s" dir="rtl">איזה זיכרון הלקוחות שלך<br>מחכות שתחזירי להן?</div>
  <div style="display:flex;flex-direction:column;align-items:center;gap:4px;padding:22px 56px;background:%s;color:%s;border-radius:12px" dir="rtl"><span style="font-size:36px;font-weight:500">אבחון פער המותג</span><span style="font-size:22px;opacity:.8">30 דק׳ · בלי עלות</span></div>
  <div style="font-family:'Plus Jakarta Sans',sans-serif;font-size:22px;letter-spacing:.3em;color:#8B7355" dir="ltr">HAGITANTEBI.CO.IL</div>
</div>''' % (HE, rise(SH + .8, .5, 30), COPPER, S_INK, S_BG))
for pos in ['top:412px;left:240px;border-top:2px solid;border-left:2px solid', 'top:412px;left:796px;border-top:2px solid;border-right:2px solid',
            'top:1387px;left:240px;border-bottom:2px solid;border-left:2px solid', 'top:1387px;left:796px;border-bottom:2px solid;border-right:2px solid']:
    html.append('<div style="position:absolute;%s;width:44px;height:44px;color:%s;border-color:%s;%s"></div>' % (pos, COPPER, COPPER, rise(SH + .6, .4, 0)))
html.append('</section>')
shrink = kf('0%%,%s{transform:scale(1)}%s,100%%{transform:scale(.5)}' % (P(SH), P(SH + .8)))
html.append('<section class="scene" style="%s;overflow:visible"><div class="stack" style="overflow:hidden;background:#3A2A30;transform-origin:50%% 46%%;box-shadow:0 50px 140px rgba(59,46,51,.3);animation-name:%s;animation-timing-function:cubic-bezier(.6,0,.2,1)">' % (show(A6, D, .2), shrink))
html.append('<div class="stack" style="background:radial-gradient(circle at 50%% 44%%,rgba(226,169,181,.42) 0%%,rgba(226,169,181,.1) 34%%,rgba(0,0,0,0) 62%%);transform-origin:50%% 44%%;%s"></div>' %
            ('animation-name:%s' % kf('0%%,%s{transform:scale(2.2);opacity:.4}%s,100%%{transform:scale(1);opacity:1}' % (P(A6), P(A6 + 1.2)))))
html.append('<div style="position:absolute;top:150px;left:0;right:0;text-align:center;%s;font-size:22px;color:rgba(250,245,238,.7)" dir="ltr">We grew up. Our memories didn\'t.</div>' % LA.replace('.32em', '.18em'))
html.append('''<div style="position:absolute;top:600px;left:60px;right:60px;text-align:center;%s;color:%s" dir="rtl">
  <div style="font-size:84px;font-weight:400;line-height:1.18;%s">לא עוד בושם בטעם תות.</div>
  <div class="sweep" style="font-size:96px;font-weight:500;line-height:1.2;%s">הזיכרון, בגרסה<br>שגדלה איתך.</div>
</div>''' % (FR, CREAM, rise(A6 + .2, .5), rise(A6 + .55, .5)))
html.append('<div style="position:absolute;top:1240px;left:0;right:0;text-align:center;%s;font-size:110px;letter-spacing:.12em;color:%s;%s" dir="ltr">Unerased°</div>' % (CO.replace('font-style:italic', 'font-style:normal'), CREAM, rise(A6 + .8, .5)))
html.append('<div style="position:absolute;top:1420px;left:0;right:0;text-align:center;font-family:\'Cormorant Garamond\',serif;font-size:26px;letter-spacing:.24em;color:rgba(250,245,238,.7);%s" dir="ltr">BRAND WORLDS STUDIO · WORLD N°19</div>' % rise(A6 + 1.0, .5, 16))
html.append('</div></section>')

# ── ME · the little Hagit + her copper line and ball, over the scenes (absolute times) ──
ME_DIR = 'a/me/'
BALL_IN = '<div class="halo"></div><div class="sph"><div class="rl" style="%s"><div style="position:absolute;left:13px;top:13px;width:52px;height:52px;border-radius:50%%;border:1px solid rgba(250,228,200,.65)"></div><div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:\'Cormorant Garamond\',serif;font-size:21px;color:#F5DEC4" dir="ltr">BW</div><div style="position:absolute;left:12px;top:46px;width:14px;height:14px;border-radius:50%%;background:#FFF7EC;box-shadow:0 0 12px 4px rgba(255,240,215,.8)"></div></div></div>'
def line(d, a, b, vis, w=5):
    k = kf('0%%,%s{stroke-dashoffset:1}%s,100%%{stroke-dashoffset:0}' % (P(a), P(b)))
    return '<svg class="stack" viewBox="0 0 1080 1920" style="%s;overflow:visible"><path d="%s" pathLength="1" style="fill:none;stroke:%s;stroke-width:%d;stroke-linecap:round;stroke-dasharray:1 1;animation-name:%s;animation-timing-function:cubic-bezier(.5,0,.3,1);filter:drop-shadow(0 0 10px rgba(224,154,110,.55))"/></svg>' % (vis, d, '#D08A5C', w, k)
def ball(d, a, b, frac, vis, spin=-400):
    mv = kf('0%%,%s{offset-distance:0%%}%s,100%%{offset-distance:%s%%}' % (P(a), P(b), frac))
    rl = 'animation-name:%s;animation-timing-function:cubic-bezier(.5,0,.3,1)' % kf('0%%,%s{transform:rotate(0)}%s,100%%{transform:rotate(%ddeg)}' % (P(a), P(b), spin))
    return '<div style="position:absolute;inset:0;%s"><div class="ball" style="offset-path:path(\'%s\');offset-anchor:50%% 96%%;animation-name:%s;animation-timing-function:cubic-bezier(.5,0,.3,1)">%s</div></div>' % (vis, d, mv, BALL_IN % rl)
def me(img, left, top, h, anim, origin='50% 100%', extra=''):
    return '<div style="position:absolute;left:%dpx;top:%dpx;height:%dpx;transform-origin:%s;%s;%s"><img src="%s%s.png" alt="" style="height:%dpx;display:block;filter:drop-shadow(0 18px 22px rgba(0,0,0,.45))"></div>' % (left, top, h, origin, anim, extra, ME_DIR, img, h)
def anim(frames):  # frames: [(t, css)]
    body = '0%%,%s{%s}' % (P(frames[0][0]), frames[0][1]) + ''.join('%s{%s}' % (P(t), c) for t, c in frames[1:-1]) + '%s,100%%{%s}' % (P(frames[-1][0]), frames[-1][1])
    return 'animation-name:%s' % kf(body)
BW = 745 / 1047.          # balance.png aspect; left sole at x .50, y .975
html.append('<section class="scene" style="z-index:5;pointer-events:none;overflow:visible">')
# S2 · the line draws under the whisk, the ball rolls to centre, she jumps in and balances on it
L2 = 'M1160 1650 C 940 1600, 760 1700, 540 1660 S 160 1630, -80 1690'
v2 = show(2.85, 5.25, .2)
html.append(line(L2, 2.85, 3.6, v2))
html.append(ball(L2, 2.9, 3.5, 47, show(2.85, 5.15, .15)))
J = 'opacity:0;transform:translate(%dpx,%dpx) rotate(%ddeg) scale(%s)'
html.append(me('jump', 400, 1190, 470, anim([(3.3, J % (520, 300, 18, '.7')), (3.31, 'opacity:1;transform:translate(520px,300px) rotate(18deg) scale(.7)'),
                                              (3.58, 'opacity:1;transform:translate(220px,-150px) rotate(6deg) scale(.95)'),
                                              (3.84, 'opacity:1;transform:translate(0,0) rotate(-2deg) scale(1)'), (3.85, J % (0, 0, 0, '1'))])))
hB = 440; xB = 540 - int(.50 * hB * BW); yB = 1618 - int(.975 * hB)
html.append(me('balance', xB, yB, hB, anim([(3.84, 'opacity:0;transform:rotate(0)'), (3.85, 'opacity:1;transform:translateY(10px) scaleY(.96) rotate(-3deg)'),
    (4.0, 'opacity:1;transform:translateY(0) rotate(2.5deg)'), (4.35, 'opacity:1;transform:rotate(-3deg)'), (4.7, 'opacity:1;transform:rotate(2.5deg)'),
    (5.0, 'opacity:1;transform:translateY(0) rotate(-1deg)'), (5.12, 'opacity:1;transform:translateY(-260px) rotate(4deg) scale(.8)'), (5.25, 'opacity:0;transform:translateY(-420px) rotate(6deg) scale(.6)')]),
    origin='50% 97.5%'))
# the ball opens a copper portal into the phone
html.append('<div style="position:absolute;left:540px;top:1610px;width:0;height:0"><div style="position:absolute;left:-60px;top:-60px;width:120px;height:120px;border-radius:50%%;border:6px solid #E09A6E;box-shadow:0 0 40px rgba(224,154,110,.8),inset 0 0 40px rgba(224,154,110,.6);%s"></div></div>' %
            anim([(5.05, 'opacity:0;transform:scale(.4)'), (5.1, 'opacity:1;transform:scale(.6)'), (5.6, 'opacity:0;transform:scale(22)')]))
html.append('<div class="stack" style="background:radial-gradient(circle at 50%% 84%%,rgba(255,214,170,.85) 0%%,rgba(224,154,110,.35) 30%%,rgba(0,0,0,0) 60%%);mix-blend-mode:screen;%s"></div>' %
            anim([(5.08, 'opacity:0'), (5.3, 'opacity:1'), (5.7, 'opacity:0')]))
# S3 · she drops onto the phone and sits on its top edge, legs over the screen
hS = 300; wS = int(hS * 679 / 1078.); seatS = int(.527 * hS)
xS, yS = 540 - wS // 2, 512 - seatS
html.append(me('sit', xS, yS, hS, anim([(5.85, 'opacity:0;transform:translateY(-700px) rotate(-8deg)'), (5.86, 'opacity:1;transform:translateY(-700px) rotate(-8deg)'),
    (6.25, 'opacity:1;transform:translateY(12px) scaleY(.95) rotate(0)'), (6.4, 'opacity:1;transform:translateY(0) rotate(0)'),
    (9.35, 'opacity:1;transform:translateY(0) rotate(0)'), (9.7, 'opacity:0;transform:translate(260px,-500px) rotate(14deg) scale(.8)')]), origin='50% 53%'))
# S4 · a line along the top of the ink band; she leaps across the flavours with the ball
L4 = 'M1160 1188 L -80 1188'
html.append(line(L4, 13.62, 14.05, show(13.6, 15.35, .15), 4))
html.append(ball(L4, 13.7, 15.2, 100, show(13.65, 15.35, .15), -900))
html.append(me('jump', 0, 720, 420, anim([(13.8, 'opacity:0;transform:translate(1100px,60px) rotate(16deg)'), (13.81, 'opacity:1;transform:translate(1100px,60px) rotate(16deg)'),
    (14.35, 'opacity:1;transform:translate(560px,-120px) rotate(2deg)'), (14.9, 'opacity:1;transform:translate(-500px,40px) rotate(-14deg)'), (14.91, 'opacity:0;transform:translate(-500px,40px)')])))
# outro · she sits on the corner of the studio window and waves; the ball rolls up beside her
WT = 442
L6 = 'M300 %d L 742 %d' % (WT, WT)
html.append(ball(L6, SH + .7, SH + 1.25, 100, show(SH + .65, D, .2), -500))
hW = 330; wW = int(hW * 698 / 982.); seatW = int(.648 * hW)
html.append(me('wave', 760, WT - seatW, hW, anim([(SH + 1.0, 'opacity:0;transform:translateY(-500px) rotate(6deg)'), (SH + 1.01, 'opacity:1;transform:translateY(-500px) rotate(6deg)'),
    (SH + 1.35, 'opacity:1;transform:translateY(8px) scaleY(.96)'), (SH + 1.5, 'opacity:1;transform:none'), (SH + 1.9, 'opacity:1;transform:rotate(-2deg)'), (SH + 2.3, 'opacity:1;transform:rotate(1.5deg)'), (D, 'opacity:1;transform:rotate(0)')]),
    origin='20% 65%'))
html.append('</section>')

page = '''<!doctype html>
<html lang="he"><head><meta charset="utf-8"><title>UNERASED reel</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&amp;family=Heebo:wght@300;400;500;600&amp;family=Frank+Ruhl+Libre:wght@400;500&amp;family=Plus+Jakarta+Sans:wght@400;500&amp;display=swap">
<style>
html,body{margin:0;background:#000}
#stage{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000}
.film *{animation-duration:%(D)ss;animation-iteration-count:infinite;animation-timing-function:cubic-bezier(.4,0,.2,1);animation-fill-mode:both}
.stack{position:absolute;inset:0}
.scene{position:absolute;inset:0;overflow:hidden}
.cover{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;display:block}
.mask{overflow:hidden;display:block}
.ball{position:absolute;left:0;top:0;width:104px;height:104px;offset-rotate:0deg}
.halo{position:absolute;inset:0;border-radius:50%%;background:rgba(246,239,229,.6);border:1.5px solid #D8CCBD;box-shadow:0 10px 28px rgba(62,40,24,.28)}
.sph{position:absolute;left:13px;top:13px;width:78px;height:78px;border-radius:50%%;overflow:hidden;background:radial-gradient(circle at 38%% 30%%,#F2C9A0 0%%,#C98552 32%%,#8A4F28 68%%,#4E2A14 100%%)}
.rl{position:absolute;inset:0}
.bf{animation-name:bf;animation-timing-function:linear}
@keyframes bf{0%%{opacity:0}.01%%{opacity:1}.5%%{opacity:1}.51%%,100%%{opacity:0}}
/* copper light running through the letters */
.sweep,.sweep2{color:transparent;background:linear-gradient(100deg,#FAF5EE 0%%,#FAF5EE 42%%,#FFD6DE 48%%,#E2A9B5 50%%,#FFD6DE 52%%,#FAF5EE 58%%,#FAF5EE 100%%);background-size:300%% 100%%;-webkit-background-clip:text;background-clip:text;animation-name:sweep;animation-timing-function:linear}
@keyframes sweep{0%%{background-position:100%% 0}%(sw1)s{background-position:0%% 0}%(sw1b)s,%(sw2)s{background-position:100%% 0}%(sw3)s,100%%{background-position:0%% 0}}
.sweep2{animation-name:sweep2}
@keyframes sweep2{0%%,%(s2a)s{background-position:100%% 0}%(s2b)s,100%%{background-position:0%% 0}}
/* sound bars under the hook */
.bar{display:block;width:8px;height:46px;border-radius:4px;background:%(COPPER)s;transform-origin:50%% 50%%;animation-timing-function:ease-in-out}
.b0{animation-name:b0}.b1{animation-name:b1}.b2{animation-name:b2}.b3{animation-name:b3}.b4{animation-name:b4}
%(bars)s
%(css)s
</style></head>
<body><div id="stage"><div class="film stack">
%(html)s
<div style="position:absolute;left:0;right:0;bottom:0;height:6px;background:rgba(196,118,90,.18)"><div style="height:6px;background:%(COPPER)s;transform-origin:right;animation-name:prog;animation-timing-function:linear"></div></div>
</div></div>
<style>@keyframes prog{0%%{transform:scaleX(0)}100%%{transform:scaleX(1)}}</style>
</body></html>'''
bars = []
for b in range(5):
    fr = []
    for s in range(0, 60):
        t = s * .05
        h = .18 if t < SND else .25 + .75 * abs(((s * (b + 2) * 7) % 11) / 10)
        fr.append('%s{transform:scaleY(%.2f)}' % (P(t), h))
    bars.append('@keyframes b%d{%s100%%{transform:scaleY(.25)}}' % (b, ''.join(fr)))
open(os.path.join(HERE, 'reel_b.html'), 'w').write(page % dict(sw1=P(1.5), sw1b=P(1.51), sw2=P(A6 + .8), sw3=P(A6 + 1.9), s2a=P(A2 + 1.2), s2b=P(A2 + 2.4), D=D, COPPER=COPPER, css='\n'.join(css), html='\n'.join(html), bars='\n'.join(bars)))
print('reel.html written')
