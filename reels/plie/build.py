# PLIÉ° (World 20) — studio reel. Hook A "ואם האתר שלך היה מקום שנכנסים אליו?" · signature scene Le Pli.
# Run: python3 reels/plie/build.py  → reels/plie/reel.html (assets: f/ intro frames, s/ phone screens, ../../plie/run/ run frames)
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
T = open(os.path.join(HERE, '../../.claude/skills/brandos-brand-world-reel/assets/reel-template.html'), encoding='utf-8').read()
HAGIT = json.load(open(os.path.join(HERE, 'hagit-flake.json'), encoding='utf-8'))[0]['pattern']
D = 30.0
def P(t): return '%.3f%%' % (max(0, min(D, t)) / D * 100)
css = []; uid = [0]
def kf(body):
    uid[0] += 1; n = 'k%d' % uid[0]; css.append('@keyframes %s{%s}' % (n, body)); return n
def anim(name, timing='cubic-bezier(.4,0,.2,1)'): return 'animation-name:%s;animation-timing-function:%s' % (name, timing)

PAPER, INK, WINE, NIGHT, AMBER, CREAM, ICE = '#F6F3EC', '#1D2535', '#6E1F2E', '#18233A', '#D9A35B', '#F3EEE3', '#D3DCE7'
GOLD = '#D9A866'
SERIF = "'Frank Ruhl Libre',serif"; LAT = "'Cormorant Garamond',serif"

# ---------- palette + fonts ----------
T = T.replace('--w-bg:#F7F0E6;', '--w-bg:%s;' % PAPER).replace('--w-ink:#3B2E33;', '--w-ink:%s;' % INK).replace('--w-accent:#C9878E;', '--w-accent:%s;' % WINE)
T = T.replace('family=Heebo:wght@300;400;500;600', 'family=Heebo:wght@300;400;500;600&amp;family=Frank+Ruhl+Libre:wght@300;400;500')

# ---------- the run, panned to keep the skier centred (the site's FOCUS path, seconds of the 12fps run) ----------
FOCUS = [[0,.45],[2,.45],[4,.40],[6,.39],[8,.35],[10,.41],[12,.51],[14,.51],[16,.49],[20,.49]]
def focus(s):
    for (a, x), (b, y) in zip(FOCUS, FOCUS[1:]):
        if a <= s <= b: return x + (y - x) * (s - a) / (b - a)
    return FOCUS[-1][1]
RW = round(1920 * 1280 / 722)
def run_pan(f0, f1, start, step, frame_pos=None):
    """frames f0..f1 of plie/run as a sequence on a wide strip that slides to follow the skier"""
    n = f1 - f0 + 1; stops = []
    for i in range(0, n, 3):
        c = focus((f0 + i - 1) / 12) if frame_pos is None else frame_pos
        x = max(-(RW - 1080), min(0, -(c * RW - 540)))
        stops.append('%s{transform:translateX(%dpx)}' % (P(start + i * step), x))
    first = stops[0].split('{', 1)[1]
    pan = kf('0%%{%s%s,100%%{%s' % (first, ''.join(stops), stops[-1].split('{', 1)[1]))
    return ('<div style="position:absolute;top:0;left:0;width:%dpx;height:1920px;%s">' % (RW, anim(pan, 'linear')) +
            '<div class="stack" data-seq="../../plie/run/f%%03d.webp" data-from="%d" data-to="%d" data-start="%.3f" data-step="%.4f"></div></div>' % (f0, f1, start, step))

# ---------- HOOK (0–2.8): the skier carving toward camera, the question over the sky ----------
hook = f'''<div class="hook stack" style="background:{PAPER}">
  {run_pan(104, 142, 0.0, 0.074)}
  <div style="position:absolute;left:0;right:0;top:0;height:900px;background:linear-gradient(to bottom,rgba(250,248,243,.94) 0,rgba(250,248,243,.78) 50%,rgba(250,248,243,0) 100%)"></div>
  <div style="position:absolute;top:84px;right:80px;display:flex;flex-direction:column;align-items:flex-end;gap:4px">
    <div style="font-family:{LAT};font-style:italic;font-size:36px;color:var(--s-dark)" dir="ltr">Brand Worlds Studio</div>
    <div style="font-size:17px;letter-spacing:.3em;color:#8B7B6E">חגית אנטבי</div>
  </div>
  <div style="position:absolute;top:220px;left:70px;right:70px;text-align:right;font-size:86px;font-weight:600;line-height:1.16;color:{INK}" dir="rtl">ואם האתר שלך היה<br><span style="color:var(--s-copper)">מקום שנכנסים אליו</span>?</div>
'''
a, b = T.index('<div class="hook stack"'), T.index('  <svg class="stack" width="1080"')
T = T[:a] + hook + T[b:]
BALL = 'M1140 560 C 960 590 820 620 560 650'
T = T.replace('d="M1140 1690 H540"', 'd="%s"' % BALL).replace("offset-path: path('M1140 1690 H540')", "offset-path: path('%s')" % BALL)

# ---------- studio intro / outro / HUD ----------
T = T.replace('color: var(--s-gold)">NN</em>', 'color: var(--s-gold)">20</em>')
T = T.replace('EDIT: משפט אחד על העולם, מתוך האתר.', 'שאלֶה של שנים־עשר חדרים, בגובה 2,300 מטר.<br>אין שני אורחים זהים.')
T = T.replace('BRAND° · עולם מותג NN', 'PLIÉ° · עולם מותג 20')
T = T.replace('EDIT: התשובה להוק.<br>שורה שנייה.', 'ב־PLIÉ° הגלילה<br>היא המסלול.')
T = T.replace('EDIT: שאלה חוזרת ללקוחה<br>על העסק שלה.', 'ואם העסק שלך היה<br>מקום שנכנסים אליו?')
T = T.replace('Brand Worlds Studio · עולם מותג NN', 'Brand Worlds Studio · עולם מותג 20')
hud = [('5.6,9.9', 'דף לבן שמתקפל להר'), ('9.9,16.4', 'Le Pli · כל אורחת גוזרת פתית'), ('16.4,19.4', 'La Piste · הגלילה היא המסלול'),
       ('19.4,23.0', 'ספר אורחים חי · כרטיס הזמנה'), ('23.0,30', 'אין שני אורחים זהים.')]
old = re.findall(r'<div class="stack" data-show="[^"]+" data-fade="0.2" style="display: flex; flex-direction: column; gap: 2px">.*?</div>', T)
assert len(old) == 5
names = ['01 · The Core', '02 · The Visual World', '03 · The Narrative', '04 · Live Site', '05 · The Promise']
for o, (w, txt), nm in zip(old, hud, names):
    T = T.replace(o, '<div class="stack" data-show="%s" data-fade="0.2" style="display: flex; flex-direction: column; gap: 2px"><span style="font-family: \'Cormorant Garamond\', serif; font-size: 34px; line-height: 1; color: var(--s-ink)" dir="ltr">%s</span><span style="font-size: 22px; color: var(--s-ink)">%s</span></div>' % (w, nm, txt), 1)

# ---------- A · The Core: the sheet folds itself into the mountain ----------
sA = f'''<section class="scene" data-show="0,10">
  <div class="stack" style="background:{PAPER}"></div>
  <div class="stack" data-seq="f/intro_%03d.jpg" data-from="1" data-to="121" data-start="2.70" data-step="0.057" data-pos="62% 50%"></div>
  <div style="position:absolute;left:0;right:0;top:0;height:760px;background:linear-gradient(to bottom,rgba(246,243,236,.9),rgba(246,243,236,0));{anim(kf('0%%,%s{opacity:0}%s,100%%{opacity:1}' % (P(7.3), P(7.9))))}"></div>
  <div data-in="7.5" style="position:absolute;top:250px;left:0;right:0;text-align:center;font-family:{LAT};font-weight:300;font-size:150px;letter-spacing:.14em;color:{INK}" dir="ltr">PLIÉ°</div>
  <div data-in="8.0" style="position:absolute;top:450px;left:0;right:0;text-align:center;font-family:{LAT};font-style:italic;font-size:62px;color:{WINE}" dir="ltr">No two alike.</div>
</section>'''

# ---------- B · Le Pli: fold ×3, a copper cut, unfold, then one flake becomes the next ----------
SX, SY, SS = 220, 560, 640          # the sheet: 640px square, centre (540, 880)
APX, APY = SX + SS / 2, SY + SS     # apex of the folded wedge = centre of the open flake
FC, FR = (540, 900), 820            # the open flake on screen
clips = ['0% 0%,100% 0%,100% 100%,0% 100%', '0% 0%,100% 0%,50% 100%,50% 100%', '14% 0%,86% 0%,50% 100%,50% 100%', '23.2% 0%,76.8% 0%,50% 100%,50% 100%']
cp = lambda i: '{clip-path:polygon(%s)}' % clips[i]
clipk = kf('0%%,%s%s%s,%s%s%s,%s%s%s,100%%%s' % (P(10.2), cp(0), P(10.75), P(10.9), cp(1), P(11.4), P(11.5), cp(2), P(12.0), cp(3)))
flipk = kf('0%%,%s{transform:rotateY(0)}%s,%s{transform:rotateY(180deg)}%s,%s{transform:rotateY(0)}%s,100%%{transform:rotateY(180deg)}' % (P(10.2), P(10.75), P(10.9), P(11.4), P(11.5), P(12.0)))
sheetvis = kf('0%%,%s{opacity:0;transform:translateY(40px)}%s,%s{opacity:1;transform:none}%s,100%%{opacity:0}' % (P(9.75), P(10.1), P(12.85), P(12.95)))
cutvis = kf('0%%,%s{opacity:0}%s,%s{opacity:1}%s,100%%{opacity:0}' % (P(12.8), P(12.9), P(13.05), P(13.1)))
def path_d(st): return 'M' + ' L'.join('%.1f %.1f' % (SX + x * SS, SY + y * SS) for x, y in st)
cuts = ''
for i, st in enumerate(HAGIT):
    t0 = 12.1 + i * .38
    dk = kf('0%%,%s{stroke-dashoffset:1}%s,100%%{stroke-dashoffset:0}' % (P(t0), P(t0 + .36)))
    cuts += '<path d="%s" pathLength="1" style="fill:none;stroke:#C4765A;stroke-width:7;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1 1;%s"/>' % (path_d(st), anim(dk, 'linear'))
cutsvis = kf('0%%,%s{opacity:0}%s,%s{opacity:1}%s,100%%{opacity:0}' % (P(12.05), P(12.1), P(12.9), P(13.0)))
labels = ''
for txt, a, b in [('מקפלים.', 10.0, 12.05), ('גוזרים.', 12.05, 12.95), ('פותחים.', 12.95, 14.55)]:
    labels += '<span class="stack" data-show="%.2f,%.2f" data-fade="0.15">%s</span>' % (a, b, txt)
U0, US, UN = 13.0, 0.09, 10
UNF = round(SS / .48)                # canvas size so the unfolding wedge matches the folded one (R = 640)
moveK = kf('0%%,%s{transform:translate(0,0) scale(1)}%s,100%%{transform:translate(%dpx,%dpx) scale(%.4f)}' % (P(U0), P(U0 + UN * US), FC[0] - APX, FC[1] - APY, FR / UNF))
unf_vis = kf('0%%,%s{opacity:0}%s,%s{opacity:1}%s,100%%{opacity:0}' % (P(U0 - .02), P(U0), P(U0 + UN * US + .02), P(U0 + UN * US + .08)))
bgk = kf('0%%,%s{background-color:%s}%s,%s{background-color:%s}%s,%s{background-color:%s}%s,100%%{background-color:%s}' % (P(14.55), ICE, P(14.8), P(15.15), GOLD, P(15.4), P(15.75), WINE, P(16.0), NIGHT))
headk = kf('0%%,%s{color:%s}%s,100%%{color:%s}' % (P(15.2), INK, P(15.4), CREAM))
flakes = [('hagit', 'חגית', 'הפתית הראשון בספר האורחים', INK, 13.9, 14.6), ('seed:%d' % (1013 + 2 * 7919), 'נועה', 'אורחת, חדר 4', INK, 14.6, 15.2),
          ('seed:%d' % (1013 + 5 * 7919), 'מאיה', 'אורחת, חדר 9', CREAM, 15.2, 15.8), ('seed:%d' % (1013 + 9 * 7919), 'ליה', 'אורחת, חדר 12', CREAM, 15.8, 16.5)]
fl = ''
for i, (src, nm, sub, col, a, b) in enumerate(flakes):
    if i == 0: k = kf('0%%,%s{opacity:0}%s,%s{opacity:1;transform:rotate(0)}%s,100%%{opacity:0;transform:rotate(40deg) scale(.9)}' % (P(a - .02), P(a), P(b), P(b + .25)))
    elif i < 3: k = kf('0%%,%s{opacity:0;transform:rotate(-50deg) scale(.86)}%s,%s{opacity:1;transform:rotate(0) scale(1)}%s,100%%{opacity:0;transform:rotate(40deg) scale(.9)}' % (P(a), P(a + .3), P(b), P(b + .25)))
    else: k = kf('0%%,%s{opacity:0;transform:rotate(-50deg) scale(.86)}%s,%s{opacity:1;transform:none}%s,100%%{opacity:1;transform:translateY(1300px) rotate(140deg) scale(.7)}' % (P(a), P(a + .3), P(16.05), P(16.55)))
    fl += '<img data-flake="%s" data-size="%d" alt="" style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;filter:drop-shadow(0 22px 34px rgba(10,16,30,.32));%s">' % (src, FR, FC[0] - FR // 2, FC[1] - FR // 2, FR, FR, anim(k))
    nk = kf('0%%,%s{opacity:0;transform:translateY(18px)}%s,%s{opacity:1;transform:none}%s,100%%{opacity:0}' % (P(a + .1), P(a + .35), P(b - .05), P(b + .1)))
    fl += '<div style="position:absolute;left:0;right:0;top:1350px;text-align:center;color:%s;%s" dir="rtl"><div style="font-family:%s;font-size:66px;line-height:1.1">%s</div><div style="font-size:28px;letter-spacing:.04em;opacity:.75;margin-top:10px">%s</div></div>' % (col, anim(nk), SERIF, nm, sub)
sB = f'''<section class="scene" data-show="9.7,16.6">
  <div class="stack" style="{anim(bgk, 'linear')}"></div>
  <div style="position:absolute;top:226px;left:70px;right:70px;text-align:center;{anim(headk, 'linear')}">
    <div style="font-family:{LAT};font-size:34px;letter-spacing:.34em;color:var(--s-copper)" dir="ltr">LE PLI</div>
    <div style="position:relative;height:96px;margin-top:8px;font-family:{SERIF};font-size:80px;line-height:96px" dir="rtl">{labels}</div>
  </div>
  <div style="position:absolute;left:{SX}px;top:{SY}px;width:{SS}px;height:{SS}px;perspective:2200px;filter:drop-shadow(0 26px 40px rgba(24,35,58,.22));{anim(sheetvis)}">
    <div class="stack" style="{anim(flipk, 'cubic-bezier(.6,.05,.25,1)')}"><div class="stack" style="background:#FFFDF8;{anim(clipk, 'cubic-bezier(.6,.05,.25,1)')}"></div></div>
  </div>
  <svg class="stack" width="1080" height="1920" viewBox="0 0 1080 1920" style="{anim(cutsvis, 'linear')}">{cuts}</svg>
  <img data-wedge="hagit" data-size="{SS}" alt="" style="position:absolute;left:{SX}px;top:{SY}px;width:{SS}px;height:{SS}px;filter:drop-shadow(0 26px 40px rgba(24,35,58,.22));{anim(cutvis, 'linear')}">
  <div style="position:absolute;left:{APX - UNF / 2:.0f}px;top:{APY - UNF / 2:.0f}px;width:{UNF}px;height:{UNF}px;{anim(moveK, 'cubic-bezier(.33,0,.2,1)')}">
    <div class="stack" data-unfold="hagit" data-size="{UNF}" data-start="{U0}" data-step="{US}" data-n="{UN}" style="filter:drop-shadow(0 22px 34px rgba(10,16,30,.28));{anim(unf_vis, 'linear')}"></div>
  </div>
  {fl}
</section>'''

# ---------- phone (C + D): real screens of plie/ on an iPhone ----------
PW, PH, PX, PY = 690, 1150, 195, 300
def phone(inner, k):
    return ('<div style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;border-radius:70px;background:#0E121B;padding:16px;box-sizing:border-box;box-shadow:0 60px 120px rgba(24,35,58,.32);%s">' % (PX, PY, PW, PH, anim(k)) +
            '<div style="position:relative;width:100%;height:100%;border-radius:56px;overflow:hidden;background:#000">' + inner +
            '<div style="position:absolute;top:14px;left:50%;width:150px;height:40px;margin-left:-75px;border-radius:20px;background:#0E121B"></div></div></div>')
def cap(a, b, kick, line, col=INK):
    return ('<div data-show="%.2f,%.2f" data-fade="0.25" style="position:absolute;left:60px;right:60px;top:1510px;text-align:center;color:%s">' % (a, b, col) +
            '<div style="font-family:%s;font-style:italic;font-size:46px;color:%s" dir="ltr">%s</div>' % (LAT, WINE, kick) +
            '<div style="font-family:%s;font-size:52px;line-height:1.25;margin-top:6px" dir="rtl">%s</div></div>' % (SERIF, line))
phin = kf('0%%,%s{transform:translateY(420px);opacity:0}%s,100%%{transform:none;opacity:1}' % (P(16.6), P(17.05)))
flapk = kf('0%%,%s{transform:rotateX(0)}%s,100%%{transform:rotateX(-178deg)}' % (P(21.9), P(22.55)))
card_flap = ('<div style="position:absolute;left:0;right:0;top:0;bottom:0;perspective:1600px">' +
             '<div style="position:absolute;left:4.27%;top:17.67%;width:91.45%;height:51.6%;transform-origin:50% 0;backface-visibility:hidden;background:url(s/card_01.jpg) -27.9px -196.6px/658px auto;' + anim(flapk, 'cubic-bezier(.55,.05,.3,1)') + '"></div></div>')
screens = ('<div class="stack" data-show="16.4,19.5" data-fade="0.2"><div class="stack" data-seq="s/run_%03d.jpg" data-from="1" data-to="40" data-start="16.8" data-step="0.068" data-pos="50% 0%"></div></div>'
           '<div class="stack" data-show="19.5,21.6" data-fade="0.3"><img class="cover" src="s/wall.jpg" alt="" style="object-position:50% 0%;transform-origin:50% 30%;' + anim(kf('0%%,%s{transform:scale(1)}%s,100%%{transform:scale(1.06)}' % (P(19.5), P(21.6))), 'linear') + '"></div>'
           '<div class="stack" data-show="21.6,23.3" data-fade="0.3"><img class="cover" src="s/card_13.jpg" alt="" style="object-position:50% 0%">' + card_flap + '</div>')
sC = f'''<section class="scene" data-show="16.75,23.3">
  <div class="stack" style="background:radial-gradient(120% 70% at 50% 30%,#FFFDF8 0%,{PAPER} 60%,#E9E3D6 100%)"></div>
  {phone(screens, phin)}
  {cap(17.15, 19.5, 'La Piste', 'גולשת אמיתית. העולם מנייר.')}
  {cap(19.5, 21.6, "Le Livre d'Or", 'כל הפתיתים נשמרים יחד.')}
  {cap(21.6, 23.3, 'Réserver', 'כרטיס הזמנה, מקופל לשניים.')}
</section>'''

# ---------- E · The Promise: her flake on night blue, turning slowly ----------
spin = kf('0%%,%s{transform:rotate(-20deg)}100%%{transform:rotate(30deg)}' % P(23.0))
sE = f'''<section class="scene" data-show="23.0,30">
  <div class="stack" style="background:radial-gradient(120% 80% at 50% 20%,#22304D 0%,{NIGHT} 50%,#0F1728 100%)"></div>
  <div data-in="23.3" style="position:absolute;top:330px;left:0;right:0;text-align:center;font-family:{LAT};font-style:italic;font-size:100px;color:{CREAM}" dir="ltr">No two alike.</div>
  <img data-flake="hagit" data-size="700" alt="" style="position:absolute;left:190px;top:560px;width:700px;height:700px;filter:drop-shadow(0 30px 50px rgba(0,0,0,.45));{anim(spin, 'linear')}">
  <div data-in="23.8" style="position:absolute;top:1330px;left:0;right:0;text-align:center;font-family:{SERIF};font-size:62px;color:{CREAM}" dir="rtl">אין שני אורחים זהים.</div>
  <div data-in="24.3" style="position:absolute;top:1430px;left:0;right:0;text-align:center;font-size:30px;letter-spacing:.06em;color:{AMBER}" dir="rtl">הפתית של חגית · פתית ראשון בספר</div>
</section>'''

sections = re.findall(r'  <!-- [A-E] · .*?</section>', T, re.S)
assert len(sections) == 5, len(sections)
for old, new in zip(sections, [sA, sB, '', sC, sE]):
    T = T.replace(old, new, 1)

# ---------- the site's own flake engine (same geometry as plie/index.html) ----------
engine = '''<script>
(function(){
  var HALF = 0.268, CUT = .085, HAGIT = %s;
  function wedgeCanvas(strokes, S, color){
    var c = document.createElement('canvas'); c.width = c.height = S; var g = c.getContext('2d');
    g.beginPath(); g.moveTo(.5 * S, S); g.lineTo((.5 - HALF) * S, 0); g.lineTo((.5 + HALF) * S, 0); g.closePath();
    g.fillStyle = color; g.fill(); g.globalCompositeOperation = 'destination-out';
    g.lineCap = g.lineJoin = 'round'; g.lineWidth = S * CUT;
    strokes.forEach(function(st){ g.beginPath(); g.moveTo(st[0][0] * S, st[0][1] * S); for(var i = 1; i < st.length; i++) g.lineTo(st[i][0] * S, st[i][1] * S); g.stroke(); });
    return c;
  }
  function drawFlake(ctx, size, strokes, t, color){
    var R = size * .48; ctx.clearRect(0, 0, size, size);
    if(t >= 1){
      ctx.save(); ctx.translate(size / 2, size / 2);
      var rr = R * Math.sqrt(1 + HALF * HALF), a0 = Math.atan(HALF); ctx.beginPath();
      for(var v = 0; v < 12; v++){ var an = a0 + v * Math.PI / 6; ctx.lineTo(Math.sin(an) * rr, -Math.cos(an) * rr); }
      ctx.closePath(); ctx.fillStyle = color; ctx.fill(); ctx.globalCompositeOperation = 'destination-out';
      ctx.lineCap = ctx.lineJoin = 'round'; ctx.lineWidth = R * CUT;
      for(var k = 0; k < 12; k++){ ctx.save(); ctx.rotate(k * Math.PI / 6); if(k %% 2) ctx.scale(-1, 1);
        strokes.forEach(function(st){ ctx.beginPath(); ctx.moveTo((st[0][0] - .5) * R, (st[0][1] - 1) * R); for(var i = 1; i < st.length; i++) ctx.lineTo((st[i][0] - .5) * R, (st[i][1] - 1) * R); ctx.stroke(); });
        ctx.restore(); }
      ctx.restore(); return;
    }
    var w = wedgeCanvas(strokes, 512, color);
    ctx.save(); ctx.translate(size / 2, size / 2);
    for(var k = 0; k < 12; k++){ ctx.save(); ctx.rotate(k * Math.PI / 6 * t); if(k %% 2) ctx.scale(-1, 1); ctx.drawImage(w, -.5 * R, -R, R, R); ctx.restore(); }
    ctx.restore();
  }
  function rng(a){ return function(){ a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  function seedPattern(seed){
    var r = rng(seed), n = 2 + Math.floor(r() * 3), out = [];
    for(var s = 0; s < n; s++){ var pts = [], m = 2 + Math.floor(r() * 3), side = r() < .5 ? -1 : 1;
      for(var i = 0; i < m; i++){ var y = .06 + r() * .86, hw = HALF * (1 - y); var u = i === 0 ? side * (1.15 + r() * .2) : side * (r() * 1.3 - .2); pts.push([+(.5 + u * hw).toFixed(3), +y.toFixed(3)]); }
      out.push(pts); }
    var nr = 1 + Math.floor(r() * 2);
    for(var q = 0; q < nr; q++){ var x0 = .5 + (r() * 1.4 - .7) * HALF, d = .08 + r() * .12, w = .05 + r() * .06;
      out.push([[+(x0 - w).toFixed(3), -.05], [+x0.toFixed(3), +d.toFixed(3)], [+(x0 + w).toFixed(3), -.05], [+(x0 - w).toFixed(3), -.05]]); }
    return out;
  }
  function pat(s){ return s === 'hagit' ? HAGIT : seedPattern(+s.split(':')[1]); }
  var PAPER = '#FFFDF8';
  document.querySelectorAll('[data-flake]').forEach(function(im){ var S = +im.dataset.size * 2, c = document.createElement('canvas'); c.width = c.height = S; drawFlake(c.getContext('2d'), S, pat(im.dataset.flake), 1, PAPER); im.src = c.toDataURL(); });
  document.querySelectorAll('[data-wedge]').forEach(function(im){ im.src = wedgeCanvas(pat(im.dataset.wedge), +im.dataset.size * 2, PAPER).toDataURL(); });
  document.querySelectorAll('[data-unfold]').forEach(function(el){
    var d = el.dataset, S = +d.size, n = +d.n, st = +d.start, sp = +d.step, p = pat(d.unfold);
    for(var i = 0; i < n; i++){ var u = (i + 1) / n, e = 1 - Math.pow(1 - u, 3), c = document.createElement('canvas'); c.width = c.height = S;
      drawFlake(c.getContext('2d'), S, p, i === n - 1 ? 1 : e, PAPER);
      var im = new Image(); im.src = c.toDataURL(); im.alt = ''; im.className = 'bf';
      im.style.cssText = 'position:absolute;inset:0;width:100%%;height:100%%;animation-delay:' + (i === n - 1 ? '0s;animation-name:holdU;animation-timing-function:linear' : (st + i * sp).toFixed(3) + 's');
      el.appendChild(im); }
  });
})();
</script>''' % json.dumps(HAGIT)
css.append('@keyframes holdU{0%%,%s{opacity:0}%s,100%%{opacity:1}}' % (P(U0 + (UN - 1) * US), P(U0 + (UN - 1) * US + .01)))
T = T.replace('<script>\n/* reel.js', engine + '\n<script>\n/* reel.js')
T = T.replace('/* ── WORLD scenes: EDIT — add each scene\'s own motion here (percent = s/30*100) ── */', '\n'.join(css))
open(os.path.join(HERE, 'reel.html'), 'w', encoding='utf-8').write(T)
print('wrote reel.html', len(T))
