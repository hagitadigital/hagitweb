# Six Instagram stories (9:16) cut from the desserts reel, each with an empty zone for a sticker
# (poll / quiz / slider / question) that Hagit adds in the app.  python3 stories_gen.py → story1.html … story6.html
# IG safe zones: keep text out of the top ~250px and bottom ~340px. Sticker zone ≈ y 1180–1520.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
H = "font-family: 'Heebo', sans-serif"
SER = "font-family: 'Cormorant Garamond', serif"
JK = "font-family: 'Plus Jakarta Sans', sans-serif"
INK, COP, CREAM, DARK = '#6B563F', '#C4765A', '#FAF8F3', '#3E2F25'
tpl = open(os.path.join(HERE, '..', '..', '..', '.claude/skills/brandos-brand-world-reel/assets/reel-template.html')).read()
SCRIPT = tpl[tpl.index('<script>'):]


class S:
    def __init__(self, D): self.D, self.css = D, []
    def p(self, t): return '%.3f%%' % (max(0, min(self.D, t)) / self.D * 100)

    def kf(self, name, body): self.css.append(f'.{name}{{animation-name:{name}}}@keyframes {name}{{{body}}}')

    def lines(self, l1, l2, t, c1, c2, size=80, w1=300, w2=700):
        k = len(self.css); p = self.p
        self.kf(f'm{k}a', f'0%,{p(t)}{{transform:translateY(110%)}}{p(t + .5)},100%{{transform:none}}')
        self.kf(f'm{k}b', f'0%,{p(t + .3)}{{transform:translateY(110%)}}{p(t + .8)},100%{{transform:none}}')
        return (f'<span class="mask"><span class="m{k}a" style="display: block; {H}; font-size: {size}px; font-weight: {w1}; line-height: 1.15; color: {c1}">{l1}</span></span>'
                f'<span class="mask"><span class="m{k}b" style="display: block; {H}; font-size: {size}px; font-weight: {w2}; line-height: 1.15; color: {c2}">{l2}</span></span>')

    def title(self, name, sub, ink, accent, l1, l2, t=.2, top=280, size=72):
        return f'''<div style="position: absolute; top: {top}px; left: 60px; right: 60px; display: flex; flex-direction: column; align-items: center; text-align: center">
      <div data-in="{t}" style="{SER}; font-size: 96px; font-weight: 500; line-height: 1; color: {ink}" dir="ltr">{name}</div>
      <div data-in="{t + .1}" style="margin-top: 8px; {JK}; font-size: 20px; font-weight: 500; letter-spacing: .34em; color: {accent}" dir="ltr">{sub}</div>
      <div style="margin-top: 26px; display: flex; flex-direction: column; align-items: center" dir="rtl">{self.lines(l1, l2, t + .3, ink, accent, size)}</div></div>'''

    def push(self, name, a, b, s0=1.1):
        self.kf(name, f'0%,{self.p(a)}{{transform:scale({s0})}}{self.p(b)},100%{{transform:scale(1)}}')

    def page(self, body, title):
        return f'''<!doctype html>
<html lang="he"><head><meta charset="utf-8"><title>{title}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&amp;family=Heebo:wght@300;400;500;600;700&amp;family=Plus+Jakarta+Sans:wght@400;500&amp;display=swap">
<style>
html,body{{margin:0;background:{CREAM}}}body{{font-family:'Heebo',sans-serif}}
#stage{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{CREAM}}}
.film *{{animation-duration:{self.D}s;animation-iteration-count:infinite;animation-timing-function:cubic-bezier(.4,0,.2,1);animation-fill-mode:both}}
.stack{{position:absolute;inset:0}}.mask{{overflow:hidden;display:block}}
.bf{{animation-name:bf;animation-timing-function:linear}}
@keyframes bf{{0%{{opacity:0}}0.01%{{opacity:1}}{.11 / self.D * 100:.3f}%{{opacity:1}}{.111 / self.D * 100:.3f}%,100%{{opacity:0}}}}
{chr(10).join(self.css)}
</style></head>
<body data-duration="{self.D}"><div id="stage"><div class="film stack">
{body}
</div></div>
''' + SCRIPT


def grad(color, top=True, h=760):
    side, to = ('top', 'bottom') if top else ('bottom', 'top')
    return f'<div style="position: absolute; left: 0; right: 0; {side}: 0; height: {h}px; background: linear-gradient(to {to}, {color} 45%, transparent)"></div>'


def hint(text, a, color, top=1110):
    return f'<div data-in="{a}" style="position: absolute; top: {top}px; left: 0; right: 0; text-align: center; {H}; font-size: 34px; font-weight: 500; color: {color}" dir="rtl">{text}</div>'


def answer(text, b, dark=False):
    bg, fg = ('rgba(20,12,8,.55)', '#F5EDE2') if dark else ('rgba(250,248,243,.94)', DARK)
    return (f'<div data-show="0,{b}" data-fade="0.3" style="position: absolute; top: 1480px; left: 0; right: 0; display: flex; justify-content: center">'
            f'<div style="padding: 14px 30px; border-radius: 999px; background: {bg}; border: 1.5px solid {COP}; {H}; font-size: 28px; font-weight: 500; color: {fg}" dir="rtl">{text}</div></div>')


def seq(path, n, start, step, frame, a=None, b=None, fit='contain'):
    inner = f'<div class="stack" data-seq="{path}" data-from="1" data-to="{n}" data-start="{start}" data-step="{step}" data-fit="{fit}"></div>'
    w = f'<div style="position: absolute; {frame}">{inner}</div>'
    return f'<div class="stack" data-show="{a},{b}" data-fade="0.1">{w}</div>' if a is not None else w


ARCH = [('assets/melte/scene-1-m.webp', 'cover', '#2D1912', 'MELTÉ°'), ('assets/pancakerie/dish-pistache.webp', 'contain', '#D9D7C2', 'PANCAKERIE°'),
        ('assets/miel/b/f041.webp', 'cover', '#FBF0E6', 'MIEL°'), ('assets/signe/box-open-sans.webp', 'cover', '#000', 'SIGNÉ°')]


def arches(s, top, w=214, h=480, gap=24, numbers=True, t0=.2, names=True):
    left = (1080 - (4 * w + 3 * gap)) // 2; out = []
    for i, (src, fit, bg, nm) in enumerate(ARCH):
        x = left + i * (w + gap)
        sc = 'transform: scale(1.5);' if fit == 'contain' else ''
        cap = ''
        if numbers or names:
            num = f'<span style="{SER}; font-size: 44px; font-weight: 500; line-height: 1; color: {COP}">{i + 1}</span>' if numbers else ''
            nmh = f'<span style="{SER}; font-size: 28px; font-weight: 500; color: {DARK}">{nm}</span>' if names else ''
            cap = f'<div style="position: absolute; left: -20px; right: -20px; top: {h + 16}px; display: flex; flex-direction: column; align-items: center; gap: 4px" dir="ltr">{num}{nmh}</div>'
        din = f' data-in="{t0 + i * .15:.2f}"' if t0 is not None else ''
        out.append(f'<div{din} style="position: absolute; left: {x}px; top: {top}px; width: {w}px; height: {h}px">'
                   f'<div style="position: absolute; inset: 0; border-radius: {w // 2}px {w // 2}px 18px 18px; overflow: hidden; background: {bg}; box-shadow: 0 24px 50px rgba(62,47,37,.18)">'
                   f'<img src="{src}" alt="" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: {fit}; object-position: 50% 60%; {sc} display: block"></div>{cap}</div>')
    return ''.join(out)


SQ = '-webkit-mask-image: radial-gradient(circle at 50% 50%, #000 52%, transparent 71%); mask-image: radial-gradient(circle at 50% 50%, #000 52%, transparent 71%)'
FM = '-webkit-mask-image: linear-gradient(to bottom, transparent 0, #000 12%, #000 88%, transparent 100%); mask-image: linear-gradient(to bottom, transparent 0, #000 12%, #000 88%, transparent 100%)'
stories = {}

# 1 · hook + poll "איזה מהם הייתם קונים בלי לטעום?"
s = S(7)
stories[1] = (s, f'''<div class="stack" style="background: #EEE6D8">
  <div style="position: absolute; top: 250px; left: 0; right: 0; text-align: center; {SER}; font-style: italic; font-size: 34px; color: {DARK}" dir="ltr">Brand Worlds Studio</div>
  <div style="position: absolute; top: 320px; left: 60px; right: 60px; text-align: center; {H}; line-height: 1.12" dir="rtl">
    <div style="font-size: 96px; font-weight: 300; color: {DARK}">כולם רואים קינוח.</div>
    <div style="font-size: 96px; font-weight: 700; color: {COP}">אני רואה עולם.</div></div>
  {arches(s, 600, h=400, t0=None)}
  {hint('איזה מהם הייתם קונים בלי לטעום? 👇', .9, DARK, 1200)}
</div>''')

# 2 · MELTÉ° + quiz "כמה טעמים יש ל-MELTÉ°?"
s = S(8.5)
MF = ['#2C1912', '#633615', '#351122', '#654530', '#323C23']
fl = ''.join(f'<div class="stack" data-show="{3.75 + i * .75:.2f},{(4.5 + i * .75) if i < 4 else 8.5:.2f}" data-fade="0.04" style="background: {c}">'
             f'<div style="position: absolute; left: -60px; top: 520px; width: 1200px; height: 1200px; {SQ}"><div class="stack" data-seq="assets/melte/s{i + 1}/f_%03d.jpg" data-from="1" data-to="23" data-start="{3.75 + i * .75:.2f}" data-step="0.0333"></div></div></div>'
             for i, c in enumerate(MF))
s.css.append('@property --mi{syntax:"<color>";inherits:true;initial-value:#3B2416}@property --ma{syntax:"<color>";inherits:true;initial-value:#8A5A2B}')
s.kf('mink', f'0%,{s.p(3.7)}{{--mi:#3B2416;--ma:#8A5A2B}}{s.p(3.8)},100%{{--mi:#F5EDE2;--ma:#CFA978}}')
stories[2] = (s, f'''<div class="stack mink">
  <div class="stack" data-show="0,3.8" data-fade="0.05" style="background: linear-gradient(to bottom, #C8B79E 0, #C8B79E 560px, #E4D8C8 1640px, #E4D8C8 100%)">
    <div style="position: absolute; left: 0; top: 560px; width: 1080px; height: 1080px; {FM}"><div class="stack" data-seq="assets/melte/film/f_%03d.jpg" data-from="1" data-to="113" data-start="0" data-step="0.0333"></div></div>
    {grad('rgba(200,183,158,.95)', True, 760)}
  </div>
  {fl}
  <div data-show="3.75,8.5" data-fade="0.05">{grad('rgba(30,16,10,.82)', True, 820)}</div>
  {s.title('MELTÉ°', 'CIOCCOLATO ARTIGIANALE', 'var(--mi)', 'var(--ma)', 'הטעם מתחלף.', 'החדר מתחלף איתו.')}
  {hint('חידון: כמה טעמים יש ל־<span dir="ltr">MELTÉ°</span>? 👇', 5.2, '#F5EDE2', 1540)}
</div>''')

# 3 · PANCAKERIE° + poll "פיסטוק או תות?"
s = S(7)
PF = [('pistache', '#E4E2D2'), ('fraise', '#F1DDD6'), ('noisette', '#5E4130'), ('citron', '#F7E6C1')]
cyc = ''.join(f'<div class="stack" data-show="{i * .95:.2f},{(i + 1) * .95:.2f}" data-fade="0.05" style="background: {bg}"><img src="assets/pancakerie/dish-{k}.webp" alt="" style="position: absolute; left: -10px; top: 640px; width: 1100px; height: 825px; display: block"></div>'
              for i, (k, bg) in enumerate(PF))
s.css.append('@property --pi{syntax:"<color>";inherits:true;initial-value:#402613}')
s.kf('pink', f'0%,{s.p(1.9)}{{--pi:#402613}}{s.p(1.95)},{s.p(2.85)}{{--pi:#F5EDE2}}{s.p(2.9)},100%{{--pi:#402613}}')
split = (f'<div class="stack" data-show="3.8,7" data-fade="0.35">'
         f'<div style="position: absolute; left: 0; top: 0; width: 540px; height: 1920px; background: #E4E2D2"></div><div style="position: absolute; left: 540px; top: 0; width: 540px; height: 1920px; background: #F1DDD6"></div>'
         f'<img src="assets/pancakerie/dish-pistache.webp" alt="" style="position: absolute; left: -10px; top: 640px; width: 560px; height: 420px">'
         f'<img src="assets/pancakerie/dish-fraise.webp" alt="" style="position: absolute; left: 530px; top: 640px; width: 560px; height: 420px">'
         f'<div style="position: absolute; top: 1060px; left: 0; width: 540px; text-align: center; {H}; font-size: 40px; font-weight: 600; color: #6F6E4C">פיסטוק</div>'
         f'<div style="position: absolute; top: 1060px; left: 540px; width: 540px; text-align: center; {H}; font-size: 40px; font-weight: 600; color: #B5654F">תות</div></div>')
stories[3] = (s, f'''<div class="stack pink">{cyc}{split}
  {s.title('PANCAKERIE°', 'MORNING PATISSERIE', 'var(--pi)', '#B5654F', 'טעם שרואים', 'לפני שטועמים.', t=.6)}
  {hint('ומה אתם מזמינים? 👇', 4.4, '#402613', 1160)}
  {answer('התשובה מהחידון: 5 טעמים 🍫', 2.2)}
</div>''')

# 4 · MIEL° + emoji slider "כמה רומנטי?"
s = S(7)
s.push('lpush', 2.4, 7, 1.08)
stories[4] = (s, f'''<div class="stack" style="background: #FBF0E6">
  {seq('assets/miel/b/f%03d.webp', 41, .3, .05, 'left: -40px; top: 560px; width: 1160px; height: 1160px; ' + FM, 0, 2.6)}
  <div class="stack" data-show="2.4,7" data-fade="0.45" style="background: #F6E6E0; overflow: hidden"><img class="lpush" src="assets/miel/07-still-cut-slice-lift.webp" alt="" style="position: absolute; left: -540px; top: 560px; width: 2160px; height: 1215px; object-fit: cover; display: block; {FM}"></div>
  {grad('rgba(251,240,230,.96)', True, 720)}
  {s.title('MIEL°', 'MAISON MIEL PÂTISSERIE', '#4A2C24', '#A8505F', 'רומנטיקה', 'מתחילה מבפנים.')}
  {hint('כמה רומנטי זה? 💗', 3.4, '#4A2C24', 1540)}
</div>''')

# 5 · SIGNÉ° + quiz "מה החתימה של SIGNÉ°?"
s = S(8)
s.push('spush', 2.3, 8, 1.08)
tp = ''.join(f'<div class="stack" data-show="{a},{b}" data-fade="0.3"><img src="assets/signe/{f}.webp" alt="" style="position: absolute; left: 0; top: 260px; width: 1080px; height: 1620px; display: block"></div>'
             for f, a, b in [('bag-sans', 2.3, 3.95), ('box-open-sans', 3.9, 5.55), ('box-sans', 5.5, 8)])
stories[5] = (s, f'''<div class="stack" style="background: #000">
  {seq('assets/signe/pour/f%02d.webp', 41, .3, .05, 'left: -260px; top: 560px; width: 1600px; height: 900px', 0, 2.55)}
  <div class="stack" data-show="2.3,8" data-fade="0.3" style="overflow: hidden"><div class="stack spush">{tp}</div></div>
  {grad('rgba(0,0,0,.9)', True, 760)}
  {s.title('SIGNÉ°', 'MAISON DE DESSERTS', '#F0E3CE', '#C9A25E', 'קינוח לא יוצא מהמטבח', 'בלי חתימה ביד.', size=66)}
  {hint('חידון: מה החתימה של <span dir="ltr">SIGNÉ°</span>? 👇', 4.2, '#F0E3CE', 1540)}
</div>''')

# 6 · close + question box "מה העסק שלך מוכר?" + DM keyword
s = S(8)
stories[6] = (s, f'''<div class="stack" style="background: {CREAM}">
  {answer('התשובה מהחידון: קו קרם אחד, בלי לוגו ✍️', 2.4)}
  <div style="position: absolute; top: 260px; left: 60px; right: 60px; display: flex; flex-direction: column; align-items: center; text-align: center" dir="rtl">{s.lines('ארבעה קינוחים.', 'ארבעה עולמות.', .3, DARK, COP, 84)}</div>
  {arches(s, 520, w=180, h=330, gap=22, numbers=False, t0=.6)}
  <div data-in="1.6" style="position: absolute; top: 960px; left: 60px; right: 60px; text-align: center; {H}; font-size: 60px; font-weight: 700; line-height: 1.2; color: {DARK}" dir="rtl">מה יהיה העולם שלכם?</div>
  <div data-in="2.6" style="position: absolute; top: 1460px; left: 0; right: 0; display: flex; justify-content: center">
    <div style="display: flex; flex-direction: column; align-items: center; gap: 4px; padding: 18px 46px; background: {INK}; color: {CREAM}; border-radius: 14px" dir="rtl"><span style="font-size: 36px; font-weight: 500">שלחו לי <b style="color: #F1C9A8">״עולם״</b> בהודעה</span><span style="font-size: 22px; opacity: .85">ואשלח לכם ספר מותג מקוצר</span></div></div>
</div>''')

for n, (st, body) in stories.items():
    open(os.path.join(HERE, f'story{n}.html'), 'w').write(st.page(body, f'Desserts story {n}'))
print('ok', {n: st.D for n, (st, b) in stories.items()})
