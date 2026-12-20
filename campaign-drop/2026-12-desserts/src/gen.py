# Desserts reel (studio mode, multi-world): MELTÉ° · PANCAKERIE° · MIEL° · SIGNÉ°
# Hook: "כולם רואים קינוח. אני רואה עולם."  ·  python3 gen.py  →  reel.html (30s, 1080×1920)
import os
HERE = os.path.dirname(os.path.abspath(__file__))
D = 30.0
def p(t): return '%.3f%%' % (max(0, min(D, t)) / D * 100)

H = "font-family: 'Heebo', sans-serif"
SER = "font-family: 'Cormorant Garamond', serif"
JK = "font-family: 'Plus Jakarta Sans', sans-serif"
INK, COP, CREAM, DARK = '#6B563F', '#C4765A', '#FAF8F3', '#3E2F25'

css = []

def portal(cls, t, x, y, dur=.8):
    css.append(f'.{cls}{{animation-name:{cls}}}@keyframes {cls}{{0%,{p(t)}{{clip-path:circle(0px at {x}px {y}px)}}{p(t + dur)},100%{{clip-path:circle(2300px at {x}px {y}px)}}}}')
    css.append(f'.{cls}r{{animation-name:{cls}r}}@keyframes {cls}r{{0%,{p(t)}{{opacity:0;transform:scale(.02)}}{p(t + .05)}{{opacity:1}}{p(t + dur)}{{opacity:1;transform:scale(1)}}{p(t + dur + .25)},100%{{opacity:0;transform:scale(1)}}}}')
    return (f'<div class="{cls}r" style="position: absolute; left: {x - 2000}px; top: {y - 2000}px; width: 4000px; height: 4000px; border-radius: 50%; '
            f'border: 10px solid {COP}; box-sizing: border-box; pointer-events: none"></div>')

def chip(text, a, b, dark=False):
    bg = 'rgba(20,12,8,.42)' if dark else 'rgba(250,248,243,.9)'
    fg = '#F5EDE2' if dark else INK
    bd = 'rgba(245,237,226,.35)' if dark else '#D4C9BC'
    return (f'<div data-show="{a},{b}" data-fade="0.25" style="position: absolute; top: 56px; right: 56px; padding: 14px 26px; background: {bg}; '
            f'border: 1px solid {bd}; border-radius: 999px; {H}; font-size: 24px; font-weight: 500; color: {fg}" dir="rtl">{text}</div>')

def mask_lines(l1, l2, t, c1, c2, size=84, w1=300, w2=600):
    k = len(css)
    css.append(f'.m{k}a{{animation-name:m{k}a}}@keyframes m{k}a{{0%,{p(t)}{{transform:translateY(110%)}}{p(t + .55)},100%{{transform:none}}}}')
    css.append(f'.m{k}b{{animation-name:m{k}b}}@keyframes m{k}b{{0%,{p(t + .35)}{{transform:translateY(110%)}}{p(t + .9)},100%{{transform:none}}}}')
    return (f'<span class="mask"><span class="m{k}a" style="display: block; {H}; font-size: {size}px; font-weight: {w1}; line-height: 1.14; color: {c1}">{l1}</span></span>'
            f'<span class="mask"><span class="m{k}b" style="display: block; {H}; font-size: {size}px; font-weight: {w2}; line-height: 1.14; color: {c2}">{l2}</span></span>')

def title(name, sub, t, ink, accent, l1, l2, top=150):
    return f'''<div style="position: absolute; top: {top}px; left: 60px; right: 60px; display: flex; flex-direction: column; align-items: center; text-align: center">
      <div data-in="{t}" style="{SER}; font-size: 104px; font-weight: 500; line-height: 1; color: {ink}" dir="ltr">{name}</div>
      <div data-in="{t + .15}" style="margin-top: 10px; {JK}; font-size: 22px; font-weight: 500; letter-spacing: .34em; color: {accent}" dir="ltr">{sub}</div>
      <div style="margin-top: 34px; display: flex; flex-direction: column; align-items: center" dir="rtl">{mask_lines(l1, l2, t + .35, ink, accent)}</div>
    </div>'''

def label(he, fr, a, b, ink, accent, top=1600):
    return (f'<div data-show="{a:.2f},{b:.2f}" data-fade="0.06" style="position: absolute; top: {top}px; left: 0; right: 0; display: flex; flex-direction: column; align-items: center; gap: 6px; text-align: center">'
            f'<span style="{SER}; font-style: italic; font-size: 50px; line-height: 1; color: {accent}" dir="ltr">{fr}</span>'
            f'<span style="{H}; font-size: 40px; font-weight: 400; color: {ink}" dir="rtl">{he}</span></div>')

def grad(color, top=True, h=640, alpha='.92'):
    side = 'top' if top else 'bottom'
    to = 'bottom' if top else 'top'
    return f'<div style="position: absolute; left: 0; right: 0; {side}: 0; height: {h}px; background: linear-gradient(to {to}, {color} 40%, transparent)"></div>'

def seq(path, n, start, step, extra_style, a, b):
    return (f'<div data-show="{a},{b}" data-fade="0.12" style="position: absolute; {extra_style}"><div class="stack" data-seq="{path}" data-from="1" data-to="{n}" '
            f'data-start="{start}" data-step="{step}" data-fit="contain"></div></div>')

# ── hook / close arches ──
ARCH = [('assets/melte/scene-1-m.webp', 'cover', '#2D1912', 'MELTÉ°', 'Cioccolato'),
        ('assets/pancakerie/dish-pistache.webp', 'contain', '#D9D7C2', 'PANCAKERIE°', 'Morning Patisserie'),
        ('assets/miel/b/f041.webp', 'cover', '#FBF0E6', 'MIEL°', 'Pâtisserie'),
        ('assets/signe/box-open-sans.webp', 'cover', '#000000', 'SIGNÉ°', 'Maison de Desserts')]
AW, AH, AG, AT = 214, 500, 24, 800
AL = (1080 - (4 * AW + 3 * AG)) // 2

def arches(top, names=False, t_names=0):
    out = []
    for i, (src, fit, bg, nm, sub) in enumerate(ARCH):
        x = AL + i * (AW + AG)
        pos = '50% 62%' if fit == 'cover' else '50% 50%'
        scale = 'transform: scale(1.5);' if fit == 'contain' else ''
        out.append(f'<div style="position: absolute; left: {x}px; top: {top}px; width: {AW}px; height: {AH}px; border-radius: {AW // 2}px {AW // 2}px 18px 18px; overflow: hidden; background: {bg}; box-shadow: 0 24px 50px rgba(62,47,37,.18)">'
                   f'<img src="{src}" alt="" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: {fit}; object-position: {pos}; {scale} display: block"></div>')
        if names:
            out.append(f'<div data-in="{t_names + i * .15:.2f}" style="position: absolute; left: {x - 20}px; top: {top + AH + 22}px; width: {AW + 40}px; text-align: center; display: flex; flex-direction: column; gap: 4px">'
                       f'<span style="{SER}; font-size: 34px; font-weight: 500; line-height: 1; color: {DARK}" dir="ltr">{nm}</span>'
                       f'<span style="{JK}; font-size: 13px; letter-spacing: .14em; text-transform: uppercase; color: {COP}" dir="ltr">{sub}</span></div>')
    return ''.join(out)

LINE = 'M1140 1560 H540'
hook = f'''<div class="hookL stack" style="background: #EEE6D8">
  <div style="position: absolute; top: 88px; right: 80px; display: flex; flex-direction: column; align-items: flex-end; gap: 4px">
    <div style="{SER}; font-style: italic; font-size: 36px; color: {DARK}" dir="ltr">Brand Worlds Studio</div>
    <div style="font-size: 17px; letter-spacing: .3em; color: #8B7B6E">חגית אנטבי</div>
  </div>
  <div style="position: absolute; top: 300px; left: 70px; right: 70px; text-align: right; {H}; line-height: 1.12" dir="rtl">
    <div style="font-size: 108px; font-weight: 300; color: {DARK}">כולם רואים קינוח.</div>
    <div style="font-size: 108px; font-weight: 700; color: {COP}">אני רואה עולם.</div>
  </div>
  {arches(AT)}
  <svg class="stack" width="1080" height="1920" viewBox="0 0 1080 1920" aria-hidden="true"><path class="line ln0" pathLength="1" d="{LINE}"></path></svg>
  <div class="ball bl0" style="offset-path: path('{LINE}')"><div class="halo"></div><div class="sph"><div class="rl0"><div style="position: absolute; left: 13px; top: 13px; width: 52px; height: 52px; border-radius: 50%; border: 1px solid rgba(250,228,200,.65)"></div><div style="position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; {SER}; font-size: 21px; color: #F5DEC4" dir="ltr">BW</div><div style="position: absolute; left: 12px; top: 46px; width: 14px; height: 14px; border-radius: 50%; background: #FFF7EC; box-shadow: 0 0 12px 4px rgba(255,240,215,.8)"></div></div></div></div>
</div>'''
css.append(f'.ln0{{animation-name:ln0;animation-timing-function:linear}}@keyframes ln0{{0%,{p(.25)}{{stroke-dashoffset:1}}{p(2.3)},100%{{stroke-dashoffset:0}}}}')
css.append(f'.bl0{{animation-name:bl0;animation-timing-function:linear}}@keyframes bl0{{0%,{p(.2)}{{offset-distance:0%;opacity:0}}{p(.25)}{{offset-distance:0%;opacity:1}}{p(2.3)},{p(2.55)}{{offset-distance:100%;opacity:1;transform:scale(1)}}{p(2.9)},100%{{offset-distance:100%;opacity:0;transform:scale(1.5)}}}}')
css.append(f'.rl0{{position:absolute;inset:0;animation-name:rl0;animation-timing-function:linear}}@keyframes rl0{{0%,{p(.25)}{{transform:rotate(0deg)}}{p(2.3)},100%{{transform:rotate(-400deg)}}}}')
css.append(f'.hookL{{animation-name:hookL}}@keyframes hookL{{0%,{p(3.2)}{{opacity:1}}{p(3.3)},100%{{opacity:0}}}}')

# ── 1 · MELTÉ° (2.5–10.1): the brand film (pour → dome closes), then the five flavour films ──
MF = [('קטיפה מרירה', 'Dark Velvet', '#2C1912'), ('קרמל זהוב', 'Golden Caramel', '#633615'), ('ברי מעודן', 'Wild Berry', '#351122'),
      ('חלב קלאסי', 'Classic Milk', '#654530'), ('פיסטוק קטיפתי', 'Pistachio', '#323C23')]
MW = [(6.25, 7.0), (7.0, 7.75), (7.75, 8.5), (8.5, 9.25), (9.25, 10.15)]
SQ = 'position: absolute; left: -60px; top: 520px; width: 1200px; height: 1200px; -webkit-mask-image: radial-gradient(circle at 50% 50%, #000 52%, transparent 71%); mask-image: radial-gradient(circle at 50% 50%, #000 52%, transparent 71%)'
melte_fl = ''.join(f'<div class="stack" data-show="{a},{b}" data-fade="0.04" style="background: {c}"><div style="{SQ}"><div class="stack" data-seq="assets/melte/s{i + 1}/f_%03d.jpg" data-from="1" data-to="23" data-start="{a}" data-step="0.0333"></div></div></div>'
                   for i, ((he, fr, c), (a, b)) in enumerate(zip(MF, MW)))
melte_lb = ''.join(label(he, fr, a, b, '#F5EDE2', '#CFA978', 1690) for (he, fr, c), (a, b) in zip(MF, MW))
FM = '-webkit-mask-image: linear-gradient(to bottom, transparent 0, #000 12%, #000 88%, transparent 100%); mask-image: linear-gradient(to bottom, transparent 0, #000 12%, #000 88%, transparent 100%)'
css.append(f'@property --mi{{syntax:"<color>";inherits:true;initial-value:#3B2416}}@property --ma{{syntax:"<color>";inherits:true;initial-value:#8A5A2B}}')
css.append(f'.mink{{animation-name:mink}}@keyframes mink{{0%,{p(6.2)}{{--mi:#3B2416;--ma:#8A5A2B}}{p(6.3)},100%{{--mi:#F5EDE2;--ma:#CFA978}}}}')
melte = f'''<section class="scene" data-show="0,10.15" data-fade="0.05">
  <div class="stack pt1"><div class="stack mink">
    <div class="stack" data-show="0,6.3" data-fade="0.05" style="background: linear-gradient(to bottom, #C8B79E 0, #C8B79E 560px, #E4D8C8 1640px, #E4D8C8 100%)">
      <div style="position: absolute; left: 0; top: 560px; width: 1080px; height: 1080px; {FM}"><div class="stack" data-seq="assets/melte/film/f_%03d.jpg" data-from="1" data-to="113" data-start="2.5" data-step="0.0333"></div></div>
      {grad('rgba(200,183,158,.95)', True, 700)}
      {label('נמזג לכוס. נסגר בכיפה.', 'Il Film', 3.4, 6.25, '#3B2416', '#8A5A2B', 1690)}
    </div>
    {melte_fl}
    <div data-show="6.25,10.2" data-fade="0.05">{grad('rgba(30,16,10,.82)', True, 760)}</div>
    {title('MELTÉ°', 'CIOCCOLATO ARTIGIANALE', 2.9, 'var(--mi)', 'var(--ma)', 'חמישה טעמים.', 'שפה אחת.')}
    {melte_lb}
    {chip('חדש בסטודיו · <span dir="ltr">MELTÉ°</span>', 3.2, 9.9, True)}
  </div>
  </div>
  {portal('pt1', 2.5, 540, 1560)}
</section>'''

# ── 2 · PANCAKERIE° (8.6–14.1) ──
PF = [('pistache', 'פיסטוק', 'Pistache', '#E4E2D2', '#A5A57F'), ('fraise', 'תות', 'Fraise', '#F1DDD6', '#D39483'),
      ('noisette', 'אגוזי לוז', 'Noisette', '#5E4130', '#C99A6B'), ('citron', 'לימון', 'Citron', '#F7E6C1', '#C9972F')]
PW = [(9.8, 10.95), (10.95, 11.75), (11.75, 12.55), (12.55, 13.45)]
pan_fl = ''.join(f'<div class="stack" data-show="{a},{b}" data-fade="0.05" style="background: {bg}"><img src="assets/pancakerie/dish-{k}.webp" alt="" style="position: absolute; left: -10px; top: 640px; width: 1100px; height: 825px; display: block"></div>'
                 for (k, he, fr, bg, ac), (a, b) in zip(PF, PW))
pan_lb = ''.join(label(he, fr, a, b, '#F5EDE2' if k == 'noisette' else '#402613', ac, 1560) for (k, he, fr, bg, ac), (a, b) in zip(PF, PW))
# headline colour follows the dish (noisette is dark)
css.append(f'@property --pi{{syntax:"<color>";inherits:true;initial-value:#402613}}')
css.append(f'.pink{{animation-name:pink}}@keyframes pink{{0%,{p(11.75)}{{--pi:#402613}}{p(11.8)},{p(12.55)}{{--pi:#F5EDE2}}{p(12.6)},100%{{--pi:#402613}}}}')
css.append(f'.ppush{{animation-name:ppush}}@keyframes ppush{{0%,{p(13.35)}{{transform:scale(1.1)}}{p(14.75)},100%{{transform:scale(1)}}}}')
pan = f'''<section class="scene" data-show="9.8,14.75" data-fade="0.05">
  <div class="stack pt2"><div class="stack pink">{pan_fl}
    <div class="stack" data-show="13.4,14.8" data-fade="0.4" style="overflow: hidden"><img class="ppush" src="assets/pancakerie/takeaway-cup.webp" alt="" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block"></div>
    <div data-show="13.4,14.8" data-fade="0.4">{grad('rgba(250,240,226,.9)', True, 760)}</div>
    {title('PANCAKERIE°', 'MORNING PATISSERIE', 10.2, 'var(--pi)', '#B5654F', 'טעם שרואים', 'לפני שטועמים.')}
    {pan_lb}
    {chip('עולם מותג <span dir="ltr">No.26</span>', 10.2, 14.5)}
  </div>
  </div>
  {portal('pt2', 9.8, 540, 1560)}
</section>'''

# ── 3 · MIEL° (13.9–19.5) ──
css.append(f'.lpush{{animation-name:lpush}}@keyframes lpush{{0%,{p(16.9)}{{transform:scale(1.08)}}{p(19.3)},100%{{transform:scale(1)}}}}')
miel = f'''<section class="scene" data-show="14.4,19.3" data-fade="0.05">
  <div class="stack pt3" style="background: #FBF0E6">
    {seq('assets/miel/b/f%03d.webp', 41, 14.9, 0.05, 'left: -40px; top: 560px; width: 1160px; height: 1160px; -webkit-mask-image: linear-gradient(to bottom, transparent 0, #000 14%, #000 86%, transparent 100%); mask-image: linear-gradient(to bottom, transparent 0, #000 14%, #000 86%, transparent 100%)', 14.4, 17.2)}
    <div class="stack" data-show="16.9,19.35" data-fade="0.45" style="background: #F6E6E0; overflow: hidden"><img class="lpush" src="assets/miel/07-still-cut-slice-lift.webp" alt="" style="position: absolute; left: -540px; top: 560px; width: 2160px; height: 1215px; object-fit: cover; display: block; -webkit-mask-image: linear-gradient(to bottom, transparent 0, #000 14%, #000 86%, transparent 100%); mask-image: linear-gradient(to bottom, transparent 0, #000 14%, #000 86%, transparent 100%)"></div>
    {grad('rgba(251,240,230,.96)', True, 700)}
    {title('MIEL°', 'MAISON MIEL PÂTISSERIE', 14.8, '#4A2C24', '#A8505F', 'רומנטיקה', 'מתחילה מבפנים.')}
    {label('כל שכבה נבחרת. טאפ אחד חותך.', 'La Tranche', 17.1, 19.35, '#4A2C24', '#A8505F', 1660)}
    {chip('עולם מותג <span dir="ltr">No.27</span>', 14.8, 19.1)}
  </div>
  {portal('pt3', 14.4, 540, 1560)}
</section>'''

# ── 4 · SIGNÉ° (19.4–24.9) ──
css.append(f'.spush{{animation-name:spush}}@keyframes spush{{0%,{p(21.6)}{{transform:scale(1.08)}}{p(25)},100%{{transform:scale(1)}}}}')
signe = f'''<section class="scene" data-show="19.25,24.95" data-fade="0.05">
  <div class="stack pt4" style="background: #000">
    {seq('assets/signe/pour/f%02d.webp', 41, 19.6, 0.05, 'left: -260px; top: 560px; width: 1600px; height: 900px', 19.25, 21.9)}
    <div class="stack" data-show="21.6,25" data-fade="0.3" style="background: #000; overflow: hidden"><div class="stack spush"><div class="stack" data-show="21.65,22.85" data-fade="0.3"><img src="assets/signe/bag-sans.webp" alt="" style="position: absolute; left: 0; top: 260px; width: 1080px; height: 1620px; display: block"></div><div class="stack" data-show="22.8,24.0" data-fade="0.3"><img src="assets/signe/box-open-sans.webp" alt="" style="position: absolute; left: 0; top: 260px; width: 1080px; height: 1620px; display: block"></div><div class="stack" data-show="23.95,25" data-fade="0.3"><img src="assets/signe/box-sans.webp" alt="" style="position: absolute; left: 0; top: 260px; width: 1080px; height: 1620px; display: block"></div></div></div>
    {grad('rgba(0,0,0,.9)', True, 700)}
    {title('SIGNÉ°', 'MAISON DE DESSERTS', 19.6, '#F0E3CE', '#C9A25E', 'קינוח לא יוצא מהמטבח', 'בלי חתימה ביד.')}
    {label('קו קרם אחד. בלי לוגו.', 'La Signature', 21.9, 25, '#F0E3CE', '#C9A25E', 1700)}
    {chip('עולם מותג <span dir="ltr">No.17</span>', 19.6, 24.7, True)}
  </div>
  {portal('pt4', 19.25, 540, 1560)}
</section>'''

# ── CLOSE (24.8–30, holds to the last frame) ──
close = f'''<section class="scene" data-show="24.8,30" data-fade="0.05">
  <div class="stack pt5" style="background: {CREAM}">
    <div data-in="25.0" style="position: absolute; top: 110px; left: 0; right: 0; text-align: center; {JK}; font-size: 22px; font-weight: 500; letter-spacing: .32em; color: {COP}" dir="ltr">BRAND WORLDS STUDIO · HAGIT ANTEBI</div>
    <div style="position: absolute; top: 200px; left: 60px; right: 60px; display: flex; flex-direction: column; align-items: center; text-align: center" dir="rtl">{mask_lines('ארבעה קינוחים.', 'ארבעה עולמות.', 25.1, DARK, COP, 96, 300, 700)}</div>
    {arches(520, True, 25.6)}
    <div data-in="26.9" style="position: absolute; top: 1210px; left: 60px; right: 60px; text-align: center; {H}; font-size: 54px; font-weight: 500; line-height: 1.25; color: {INK}" dir="rtl">אלה עולמות קונספט.<br><b style="font-weight: 700; color: {DARK}">מה יהיה העולם שלכם?</b></div>
    <div data-in="27.6" style="position: absolute; top: 1440px; left: 0; right: 0; display: flex; flex-direction: column; align-items: center; gap: 22px">
      <div style="display: flex; flex-direction: column; align-items: center; gap: 6px; padding: 24px 60px; background: {INK}; color: {CREAM}; border-radius: 14px" dir="rtl"><span style="font-size: 42px; font-weight: 500">כתבו <b style="color: #F1C9A8">״עולם״</b> בתגובות</span><span style="font-size: 24px; opacity: .85">ואשלח לכם ספר מותג מקוצר</span></div>
      <div style="{H}; font-size: 26px; color: {INK}" dir="rtl">אבחון פער המותג · 30 דק׳ · בלי עלות</div>
      <div style="{JK}; font-size: 22px; letter-spacing: .3em; color: #8B7355" dir="ltr">HAGITANTEBI.CO.IL</div>
    </div>
  </div>
  {portal('pt5', 24.8, 540, 1560)}
</section>'''

css.append(f'.progress{{animation-name:prog;animation-timing-function:linear;transform-origin:right}}@keyframes prog{{0%{{transform:scaleX(0)}}100%{{transform:scaleX(1)}}}}')

html = f'''<!doctype html>
<html lang="he"><head><meta charset="utf-8"><title>Desserts reel · MELTÉ° PANCAKERIE° MIEL° SIGNÉ°</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&amp;family=Heebo:wght@300;400;500;600;700&amp;family=Plus+Jakarta+Sans:wght@400;500&amp;display=swap">
<style>
html,body{{margin:0;background:{CREAM}}}
body{{font-family:'Heebo',sans-serif}}
#stage{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{CREAM}}}
.film *{{animation-duration:30s;animation-iteration-count:infinite;animation-timing-function:cubic-bezier(.4,0,.2,1);animation-fill-mode:both}}
.stack{{position:absolute;inset:0}}
.mask{{overflow:hidden;display:block}}
.scene{{position:absolute;inset:0;overflow:hidden}}
.bf{{animation-name:bf;animation-timing-function:linear}}
@keyframes bf{{0%{{opacity:0}}.01%{{opacity:1}}.36%{{opacity:1}}.37%,100%{{opacity:0}}}}
.line{{fill:none;stroke:#C4814F;stroke-width:4;stroke-linecap:round;stroke-dasharray:1 1}}
.ball{{position:absolute;left:0;top:0;width:104px;height:104px;offset-rotate:0deg}}
.halo{{position:absolute;inset:0;border-radius:50%;background:rgba(246,239,229,.6);border:1.5px solid #D8CCBD;box-shadow:0 10px 28px rgba(62,40,24,.28)}}
.sph{{position:absolute;left:13px;top:13px;width:78px;height:78px;border-radius:50%;overflow:hidden;background:radial-gradient(circle at 38% 30%,#F2C9A0 0%,#C98552 32%,#8A4F28 68%,#4E2A14 100%)}}
{chr(10).join(css)}
</style></head>
<body data-duration="30"><div id="stage"><div class="film stack">
{close}
{signe}
{miel}
{pan}
{melte}
{hook}
<div style="position: absolute; left: 0; right: 0; bottom: 0; height: 6px; background: rgba(196,118,90,.18)"><div class="progress" style="height: 6px; background: {COP}"></div></div>
</div></div>
'''
# later scenes must sit above earlier ones: reverse order above is wrong for portals, fix below
order = [hook, melte, pan, miel, signe, close]
html = html.replace(f'{close}\n{signe}\n{miel}\n{pan}\n{melte}\n{hook}', '\n'.join([hook, melte, pan, miel, signe, close]))
tpl = open(os.path.join(HERE, '..', '..', '..', '.claude/skills/brandos-brand-world-reel/assets/reel-template.html')).read()
script = tpl[tpl.index('<script>'):]
open(os.path.join(HERE, 'reel.html'), 'w').write(html + script)
print('ok')
