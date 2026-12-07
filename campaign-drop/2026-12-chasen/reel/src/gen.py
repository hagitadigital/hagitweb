# CHASEN° · "תקשיבו לשנייה הראשונה." — 18.6s studio reel (9:16).
# Builds reel.html next to this file. Render: node <skill>/scripts/render.js reel.html 18.6 out.mp4
import os, glob
HERE = os.path.dirname(os.path.abspath(__file__))
D = 18.6
OP_FROM = 37   # opener starts at 1.5s: 0.85s of stillness, then the whisk hits the bowl (sound)
SND = 0.85
def P(t): return '%.3f%%' % (max(0, min(D, t)) / D * 100)
N_OP = len(glob.glob(os.path.join(HERE, 'a/op/op_*.jpg')))
OP_FPS = float(open(os.path.join(HERE, 'a/op/fps.txt')).read()) if os.path.exists(os.path.join(HERE, 'a/op/fps.txt')) else 24

CREAM, COPPER, MATCHA, DEEP, INK = '#F4E7D5', '#C4765A', '#4C6B33', '#22301F', '#15140F'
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

# ── S1 · HOOK 0–5.0: the AI opener (whisk under a copper side light) ─────────────────
T1 = 3.6
html.append('<section class="scene" style="%s;background:#000">' % show(0, T1, .15))
if N_OP:
    html.append(seq('a/op/op_%03d.jpg', OP_FROM, N_OP, 1, 0.0, 1 / OP_FPS))
html.append('<div class="stack" style="background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,0) 22%,rgba(0,0,0,0) 58%,rgba(0,0,0,.72) 100%)"></div>')
# top labels
html.append('<div style="position:absolute;top:96px;left:0;right:0;text-align:center;%s;font-size:22px;color:rgba(244,231,213,.78)" dir="ltr">Chasen° · Bar à Matcha</div>' % LA)
# the hook — on screen from frame 0, copper light runs through the letters
html.append('''<div style="position:absolute;top:1290px;left:70px;right:70px;text-align:center;%s;%s" dir="rtl">
  <div class="sweep" style="font-size:112px;font-weight:300;line-height:1.08">תקשיבו</div>
  <div class="sweep" style="font-size:112px;font-weight:600;line-height:1.08">לשנייה הראשונה.</div>
  <div style="margin-top:34px;display:flex;justify-content:center;gap:9px;height:46px;align-items:center">%s</div>
</div>''' % (HE, show(0, 2.1, .25), ''.join('<i class="bar b%d"></i>' % (i % 5) for i in range(9))))
# CHASEN° letters swirl in once the whisk starts (3.0–5.0)
word = 'CHASEN°'
letters = ''.join('<span class="lt" style="display:inline-block;%s">%s</span>' % (
    'animation-name:%s' % kf('0%%,%s{opacity:0;transform:rotate(-%ddeg) translateY(60px) scale(.6);filter:blur(10px)}%s,100%%{opacity:1;transform:none;filter:blur(0)}' % (P(2.15 + i * .08), 70 + i * 12, P(2.75 + i * .08))), c) for i, c in enumerate(word))
html.append('<div style="position:absolute;top:1330px;left:0;right:0;text-align:center;%s;font-size:210px;line-height:1;color:%s;text-shadow:0 0 40px rgba(196,118,90,.45)" dir="ltr">%s</div>' % (CO, CREAM, letters))
html.append('<div style="position:absolute;top:1590px;left:0;right:0;text-align:center;%s;font-size:24px;color:rgba(244,231,213,.8);%s" dir="ltr">Le geste · 01</div>' % (LA, rise(2.8)))
html.append('</section>')

# ── S2 · 5.0–8.2 the site's whisking film, relit: dark grade + a raking copper light ──
A2, B2 = 3.6, 6.8
html.append('<section class="scene" style="%s;background:#0B0D09">' % show(A2, B2, .2))
html.append('<div class="stack" style="filter:brightness(.62) contrast(1.28) saturate(1.15)">%s</div>' % seq('a/ch/ch_%03d.jpg', 31, 96, 1, A2, (B2 - A2) / 66))
html.append('<div class="stack" style="mix-blend-mode:soft-light;background:linear-gradient(120deg,rgba(196,118,90,.9),rgba(196,118,90,0) 60%)"></div>')
html.append('<div class="stack rake" style="width:300%%;left:-100%%;background:radial-gradient(ellipse 22%% 38%% at 50%% 46%%,rgba(0,0,0,0) 0%%,rgba(0,0,0,.35) 55%%,rgba(4,5,3,.86) 100%%);%s"></div>' %
            ('animation-name:%s;animation-timing-function:linear' % kf('0%%,%s{transform:translateX(9%%)}%s,100%%{transform:translateX(-7%%)}' % (P(A2), P(B2)))))
html.append('<div style="position:absolute;top:110px;left:0;right:0;text-align:center;%s;font-size:22px;color:rgba(244,231,213,.75)" dir="ltr">Chasen° · Le geste</div>' % LA)
html.append('''<div style="position:absolute;top:1360px;left:60px;right:60px;text-align:center;%s;color:%s" dir="rtl">
  <div class="mask"><div style="font-size:104px;font-weight:300;line-height:1.1;%s">את המטרפה</div></div>
  <div class="mask"><div class="sweep2" style="font-size:118px;font-weight:600;line-height:1.12;%s">לא קונים.</div></div>
</div>''' % (HE, CREAM, rise(A2 + .3, .5, 120), rise(A2 + .8, .5, 130)))
html.append('</section>')

# ── S3 · 8.2–11.2 powder: three labels, three words ──────────────────────────────
A3, B3 = 6.8, 9.8
html.append('<section class="scene" style="%s;background:%s">' % (show(A3, B3, .2), CREAM))
html.append('<div class="stack" style="filter:contrast(1.08) saturate(1.1)">%s</div>' % seq('a/po/po_%03d.jpg', 1, 96, 1, A3, (B3 - A3) / 96))
html.append('<div class="stack" style="background:linear-gradient(180deg,rgba(244,231,213,.85) 0%,rgba(244,231,213,0) 30%)"></div>')
W3 = [('Poudre.', '01', A3 + .15), ('Eau.', '02', A3 + 1.15), ('Geste.', '03', A3 + 2.1)]
for i, (w, num, t) in enumerate(W3):
    end = W3[i + 1][2] if i < 2 else B3 + 1
    html.append('<div style="position:absolute;top:190px;left:0;right:0;text-align:center;%s;font-size:190px;line-height:1;color:%s;%s" dir="ltr">%s</div>' % (CO, DEEP, show(t, end - .2, .1), w))
labels = [('01 · Poudre', 'top:1690px;left:70px', A3 + .15), ('02 · Eau', 'top:1690px;left:0;right:0;text-align:center', A3 + 1.15), ('03 · Geste', 'top:1690px;right:70px', A3 + 2.1)]
for txt, pos, t in labels:
    html.append('<div style="position:absolute;%s;%s;font-size:22px;color:%s;%s" dir="ltr">%s</div>' % (pos, LA, DEEP, rise(t, .4, 16), txt))
html.append('<div style="position:absolute;top:1660px;left:70px;right:70px;height:2px;background:%s;transform-origin:left;%s"></div>' % (COPPER, 'animation-name:%s' % kf('0%%,%s{transform:scaleX(0)}%s,100%%{transform:scaleX(1)}' % (P(A3 + .1), P(B3 - .3)))))
html.append('</section>')

# ── S4 · 11.2–14.8 the pattern: the same glass, five flavours ─────────────────────
A4, B4 = 9.8, 13.4
FL = [('classic', 'Classique', '#4C6B33'), ('fraise', 'Fraise', '#C9878E'), ('hojicha', 'Hōjicha', '#9A6A43'), ('yuzu', 'Yuzu', '#C9A13B'), ('bleu', 'Bleu', '#5B78B0')]
BGS = ['#4C6B33', '#B46F78', '#7E5634', '#B48F2E', '#4F6A9E']
html.append('<section class="scene" style="%s">' % show(A4, B4, .15))
steps = [A4 + i * .55 for i in range(5)]
bgk = '0%%,%s{background-color:%s}' % (P(steps[0]), BGS[0]) + ''.join('%s,%s{background-color:%s}' % (P(steps[i]), P((steps[i + 1] - .01) if i < 4 else D), BGS[i]) for i in range(1, 5))
html.append('<div class="stack" style="animation-name:%s;animation-timing-function:steps(1,end)"></div>' % kf(bgk))
drift = 'animation-name:%s;animation-timing-function:linear' % kf('0%%,%s{transform:translateY(0) rotate(-8deg)}%s,100%%{transform:translateY(-260px) rotate(-8deg)}' % (P(A4), P(B4)))
for i, (slug, name, col) in enumerate(FL):
    a = steps[i]; b = steps[i + 1] if i < 4 else B4 + 1
    cells = []
    for r in range(8):
        for c in range(5):
            x = c * 250 + (125 if r % 2 else 0) - 120; y = r * 330 - 60
            cells.append('<img src="a/glass_%s.png" alt="" style="position:absolute;left:%dpx;top:%dpx;width:118px;filter:drop-shadow(0 14px 18px rgba(0,0,0,.25))">' % (slug, x, y))
    html.append('<div class="stack" style="animation-name:%s;animation-timing-function:steps(1,end)"><div class="stack" style="%s;top:-80px;left:-40px;right:-40px;bottom:-200px">%s</div></div>' % (
        kf('0%%,%s{opacity:0}%s,%s{opacity:1}%s,100%%{opacity:0}' % (P(a - .001), P(a), P(b - .001), P(b))) if i else kf('0%%,%s{opacity:1}%s,100%%{opacity:0}' % (P(b - .001), P(b))), drift, ''.join(cells)))
# centre band with the line from the site
html.append('''<div style="position:absolute;top:720px;left:0;right:0;height:480px;background:%s;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;%s">
  <div style="%s;font-size:110px;font-weight:300;line-height:1;color:%s" dir="rtl">אותה כוס.</div>
  <div style="%s;font-size:110px;font-weight:600;line-height:1;color:%s" dir="rtl">חמישה טעמים.</div>
  <div style="position:relative;height:60px;width:100%%">%s</div>
</div>''' % (INK, rise(A4 + .05, .4, 30), HE, CREAM, HE, CREAM,
             ''.join('<div style="position:absolute;inset:0;text-align:center;%s;font-size:56px;line-height:60px;color:%s;%s" dir="ltr">%s</div>' % (
                 CO, FL[i][2] if i else '#A9C47F', show(steps[i] + (.02 if i else .3), (steps[i + 1] if i < 4 else B4 + 1) - .02, .06), 'N° 0%d · %s' % (i + 1, FL[i][1])) for i in range(5))))
html.append('</section>')

# ── S5 · 14.8–17.6 the glass fills; "La Carte." fills with it ──────────────────────
A5, B5 = 13.4, 16.2
html.append('<section class="scene" style="%s;background:%s">' % (show(A5, B5, .2), CREAM))
html.append('<div class="stack" style="top:260px">%s</div>' % seq('a/ve/ve_%03d.jpg', 1, 72, 1, A5, (B5 - A5) / 72))
html.append('<div class="stack" style="height:330px;background:%s"></div>' % CREAM)
html.append('<div class="stack" style="top:250px;height:120px;background:linear-gradient(180deg,%s,rgba(244,231,213,0))"></div>' % CREAM)
fill = 'animation-name:%s;animation-timing-function:cubic-bezier(.45,0,.3,1)' % kf('0%%,%s{background-position:0 0%%}%s,100%%{background-position:0 100%%}' % (P(A5 + .2), P(B5 - .4)))
html.append('<div style="position:absolute;top:70px;left:0;right:0;text-align:center;%s;font-size:200px;line-height:1.05;-webkit-text-stroke:2px %s;color:transparent;background:linear-gradient(0deg,%s 0%%,%s 50%%,rgba(0,0,0,0) 50%%,rgba(0,0,0,0) 100%%);background-size:100%% 200%%;-webkit-background-clip:text;background-clip:text;%s" dir="ltr">La Carte.</div>' % (CO, MATCHA, MATCHA, MATCHA, fill))
html.append('<div style="position:absolute;top:1700px;left:0;right:0;text-align:center;%s;font-size:58px;font-weight:500;color:%s;%s" dir="rtl">הכוס הזאת עוד לא קיימת.</div>' % (HE, DEEP, rise(A5 + 1.0, .5, 24)))
html.append('</section>')

# ── S6 · 17.6–20 end card in a closing spotlight (holds to the last frame) ────────
A6 = 16.2
html.append('<section class="scene" style="%s;background:#0A0B08">' % show(A6, D, .2))
html.append('<div class="stack" style="background:radial-gradient(circle at 50%% 44%%,rgba(196,118,90,.38) 0%%,rgba(196,118,90,.08) 34%%,rgba(0,0,0,0) 60%%);transform-origin:50%% 44%%;%s"></div>' %
            ('animation-name:%s' % kf('0%%,%s{transform:scale(2.2);opacity:.4}%s,100%%{transform:scale(1);opacity:1}' % (P(A6), P(A6 + 1.6)))))
html.append('<div style="position:absolute;top:150px;left:0;right:0;text-align:center;%s;font-size:22px;color:rgba(244,231,213,.7)" dir="ltr">Le matcha ne se commande pas. Il se compose.</div>' % LA.replace('.32em', '.18em'))
html.append('''<div style="position:absolute;top:640px;left:60px;right:60px;text-align:center;%s;color:%s" dir="rtl">
  <div style="font-size:92px;font-weight:300;line-height:1.15;%s">מאצ'ה לא מזמינים.</div>
  <div class="sweep" style="font-size:150px;font-weight:600;line-height:1.15;%s">מרכיבים.</div>
</div>''' % (HE, CREAM, rise(A6 + .25, .5), rise(A6 + .7, .5)))
html.append('''<div style="position:absolute;top:1330px;left:70px;right:70px;display:flex;flex-direction:column;align-items:center;gap:26px;%s">
  <div style="%s;font-size:64px;color:%s" dir="ltr">Chasen° <span style="%s;font-style:normal;font-size:30px;color:rgba(244,231,213,.8)">· עולם מותג 19</span></div>
  <div style="display:flex;flex-direction:column;align-items:center;gap:4px;padding:22px 56px;border:1.5px solid %s;border-radius:12px;color:%s" dir="rtl"><span style="%s;font-size:36px;font-weight:500">אבחון פער המותג</span><span style="%s;font-size:22px;opacity:.8">30 דק׳ · בלי עלות</span></div>
  <div style="%s;font-size:20px;color:rgba(244,231,213,.6)" dir="ltr">Brand Worlds Studio · hagitantebi.co.il</div>
</div>''' % (rise(A6 + 1.1, .5), CO, CREAM, HE, COPPER, CREAM, HE, HE, LA))
html.append('</section>')

page = '''<!doctype html>
<html lang="he"><head><meta charset="utf-8"><title>CHASEN reel · listen</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&amp;family=Heebo:wght@300;400;500;600&amp;family=Plus+Jakarta+Sans:wght@400;500&amp;display=swap">
<style>
html,body{margin:0;background:#000}
#stage{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000}
.film *{animation-duration:%(D)ss;animation-iteration-count:infinite;animation-timing-function:cubic-bezier(.4,0,.2,1);animation-fill-mode:both}
.stack{position:absolute;inset:0}
.scene{position:absolute;inset:0;overflow:hidden}
.cover{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;display:block}
.mask{overflow:hidden;display:block}
.bf{animation-name:bf;animation-timing-function:linear}
@keyframes bf{0%%{opacity:0}.01%%{opacity:1}.5%%{opacity:1}.51%%,100%%{opacity:0}}
/* copper light running through the letters */
.sweep,.sweep2{color:transparent;background:linear-gradient(100deg,#F4E7D5 0%%,#F4E7D5 42%%,#FFD3A6 48%%,#E09A6E 50%%,#FFD3A6 52%%,#F4E7D5 58%%,#F4E7D5 100%%);background-size:300%% 100%%;-webkit-background-clip:text;background-clip:text;animation-name:sweep;animation-timing-function:linear}
@keyframes sweep{0%%{background-position:100%% 0}%(sw1)s{background-position:0%% 0}%(sw1b)s,%(sw2)s{background-position:100%% 0}100%%{background-position:0%% 0}}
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
open(os.path.join(HERE, 'reel.html'), 'w').write(page % dict(sw1=P(1.9), sw1b=P(1.91), sw2=P(A6 + .9), s2a=P(A2 + 1.2), s2b=P(A2 + 2.4), D=D, COPPER=COPPER, css='\n'.join(css), html='\n'.join(html), bars='\n'.join(bars)))
print('reel.html written · opener frames:', N_OP, '@', OP_FPS)
