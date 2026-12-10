# UNERASED° — 8 interactive stories: the process, the why, and an invitation to get in touch.
# Run:  python3 build.py            → 01.html … 08.html next to this file
# Render: node ../../../.claude/skills/brandos-brand-world-reel/scripts/render.js 01.html 6 ../01-hook.mp4
# Every time is in seconds. Instagram covers ~220px at the top and ~260px at the bottom: content stays between.
import os
HERE = os.path.dirname(os.path.abspath(__file__))

BG, INK, COPPER, MUTED, GOLD = '#FAF8F3', '#4A3128', '#B5644A', '#8B7B6E', '#A8844E'
STICKER_GUIDE = os.environ.get('GUIDE') == '1'   # GUIDE=1 draws dashed boxes where the stickers go (preview only)

BASE = f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>UNERASED° stories · {{n}}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@400;500;700;900&amp;family=Heebo:wght@300;400;500;700&amp;family=Cormorant+Garamond:ital,wght@0,500;1,400;1,500&amp;display=swap">
<style>
html,body{{margin:0;background:{BG}}}
*{{box-sizing:border-box}}
#stage{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{BG};font-family:'Heebo',sans-serif;color:{INK}}}
.glow{{position:absolute;border-radius:50%;filter:blur(90px);animation:drift {{dur}}s linear both}}
@keyframes drift{{from{{transform:translate(0,0)}}to{{transform:translate(-60px,50px)}}}}
.abs{{position:absolute}}
.tag{{position:absolute;top:236px;left:0;right:0;text-align:center;font-size:25px;font-weight:500;letter-spacing:.32em;color:{COPPER};direction:ltr}}
.count{{position:absolute;top:236px;right:90px;font-size:27px;font-weight:500;letter-spacing:.24em;color:{COPPER};direction:ltr}}
.h{{font-family:'Frank Ruhl Libre',serif;font-weight:700;line-height:1.08;color:{INK}}}
.cu{{color:{COPPER}}}
.rule{{position:absolute;height:2px;background:{COPPER};opacity:.75;transform-origin:right}}
.dot{{position:absolute;width:30px;height:30px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#E2A48A,{COPPER} 70%);box-shadow:0 4px 10px rgba(181,100,74,.35)}}
.sub{{font-size:40px;line-height:1.4;color:{INK}}}
.card{{position:absolute;border-radius:36px;overflow:hidden;box-shadow:0 40px 90px rgba(90,50,40,.20),0 6px 18px rgba(90,50,40,.10);background:#fff}}
.card img{{width:100%;height:100%;object-fit:cover;display:block}}
.foot{{position:absolute;bottom:250px;left:0;right:0;text-align:center;font-size:24px;color:{MUTED};letter-spacing:.04em}}
.en{{font-family:'Cormorant Garamond',serif;direction:ltr;unicode-bidi:isolate}}
.guide{{position:absolute;border:4px dashed rgba(181,100,74,.7);border-radius:30px;display:flex;align-items:center;justify-content:center;font-size:30px;color:{COPPER};background:rgba(255,255,255,.35)}}
/* motion */
.up{{animation:up .9s cubic-bezier(.2,.7,.2,1) both}}
@keyframes up{{from{{opacity:0;transform:translateY(40px)}}to{{opacity:1;transform:none}}}}
.fade{{animation:fade .9s ease both}}
@keyframes fade{{from{{opacity:0}}to{{opacity:1}}}}
.grow{{animation:grow 1.1s cubic-bezier(.2,.7,.2,1) both}}
@keyframes grow{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
.pop{{animation:pop .9s cubic-bezier(.2,.9,.25,1.15) both}}
@keyframes pop{{from{{opacity:0;transform:translateY(60px) scale(.9)}}to{{opacity:1;transform:none}}}}
.kb{{animation:kb {{dur}}s linear both}}
@keyframes kb{{from{{transform:scale(1)}}to{{transform:scale(1.09)}}}}
.wipe{{animation:wipe 1.6s cubic-bezier(.5,0,.2,1) both}}
@keyframes wipe{{from{{clip-path:inset(0 100% 0 0)}}to{{clip-path:inset(0 0 0 0)}}}}
.nudge{{animation:nudge 1.4s ease-in-out infinite both}}
@keyframes nudge{{0%,100%{{transform:translateX(0)}}50%{{transform:translateX(-14px)}}}}
</style></head><body><div id="stage">
<div class="glow" style="width:900px;height:900px;top:-300px;right:-300px;background:#F2D9CE;opacity:.85"></div>
<div class="glow" style="width:800px;height:800px;bottom:-260px;left:-320px;background:#F5E4DA;opacity:.7"></div>
{{body}}
</div></body></html>'''

def d(t):  # animation delay
    return f'animation-delay:{t:.2f}s'

def heading_block(count, title, sub, top=300):
    """the reel's chapter look: 01 / 03 · big title · copper dot + line · one sentence"""
    return f'''
<div class="count">{count}</div>
<div class="abs h" style="top:{top}px;right:86px;font-size:178px">{title}</div>
<div class="rule grow" style="top:{top+222}px;right:90px;width:820px;{d(.3)}"></div>
<div class="dot pop" style="top:{top+208}px;left:86px;{d(.5)}"></div>
<div class="abs sub up" style="top:{top+262}px;right:90px;left:90px;{d(.6)}">{sub}</div>'''

FRAMES = []

# 01 · HOOK — the question and its proof are both on frame 0 (it is the thumbnail)
FRAMES.append(('01-hook', 6, f'''
<div class="tag">BRAND WORLDS STUDIO</div>
<div class="abs h" style="top:300px;left:70px;right:70px;text-align:center;font-size:92px">זוכרים את<br>המחקים הריחניים?</div>
<div class="abs h cu" style="top:520px;left:70px;right:70px;text-align:center;font-size:58px;font-weight:500">הפכנו אותם לבית בישום שלם.</div>
<div class="card" style="top:660px;left:110px;width:860px;height:860px"><img class="kb" src="assets/erasers.jpg" style="object-position:50% 60%"></div>
<div class="abs fade" style="top:1560px;left:0;right:0;text-align:center;font-size:36px;color:{INK};{d(1.4)}">ככה זה נבנה, שלב אחרי שלב <span class="nudge" style="display:inline-block;color:{COPPER}">←</span></div>
<div class="foot">UNERASED° · עולם מותג קונספט של הסטודיו</div>'''))

# 02 · ENGAGE — poll sticker goes in the empty band (1180–1480)
FRAMES.append(('02-poll', 7, f'''
<div class="tag">רגע לפני שמתחילים</div>
<div class="abs h up" style="top:300px;left:70px;right:70px;text-align:center;font-size:120px">איזה מחק<br><span class="cu">היה שלך?</span></div>
<div class="card pop" style="top:640px;left:90px;width:900px;height:510px;{d(.5)}"><img class="kb" src="assets/line.jpg"></div>
{'<div class="guide" style="top:1200px;left:170px;width:740px;height:300px">סטיקר סקר: תות / אפרסק / תפוח / ענבים</div>' if STICKER_GUIDE else ''}
<div class="abs fade" style="top:1540px;left:0;right:0;text-align:center;font-size:34px;color:{MUTED};{d(1.6)}">בחרו למטה. אני כבר יודעת מה שלי.</div>'''))

# 03 · WHY — product vs feeling, the eraser that casts a perfume's shadow
FRAMES.append(('03-why', 6, f'''
<div class="tag">למה בכלל</div>
<div class="abs h up" style="top:300px;left:70px;right:70px;text-align:center;font-size:92px">עסקים מוכרים מוצר.</div>
<div class="abs h cu up" style="top:420px;left:70px;right:70px;text-align:center;font-size:92px;{d(1.0)}">מותגים מוכרים רגש.</div>
<div class="card fade" style="top:600px;left:150px;width:780px;height:880px;{d(.4)}"><img class="kb" src="assets/shadow.jpg" style="object-position:40% 50%"></div>
<div class="abs up" style="top:1530px;left:60px;right:60px;text-align:center;font-size:46px;font-weight:500;{d(2.4)}">ובלי רגש? <span class="cu">משווים אותך במחיר.</span></div>'''))

# 04 · STEP 1 — the insight: one sentence everything is cut from
FRAMES.append(('04-insight', 6.5, heading_block('01 / 03', 'התובנה', 'הכול מתחיל ממשפט אחד.') + f'''
<div class="card" style="top:690px;left:150px;width:780px;height:760px">
  <img src="assets/key1.jpg" style="position:absolute;inset:0;object-position:50% 40%">
  <img class="fade" src="assets/key3.jpg" style="position:absolute;inset:0;object-position:50% 30%;{d(2.0)};animation-duration:1.4s">
  <div class="fade" style="position:absolute;left:0;right:0;bottom:0;height:230px;background:linear-gradient(to top,rgba(250,248,243,.97) 55%,rgba(250,248,243,0));{d(2.6)}"></div>
  <div class="en wipe" style="position:absolute;left:0;right:0;bottom:92px;text-align:center;font-style:italic;font-size:62px;color:{INK};{d(3.0)}">We grew up. Our memories didn’t.</div>
  <div class="fade" style="position:absolute;left:0;right:0;bottom:44px;text-align:center;font-size:30px;color:{MUTED};{d(4.2)}">גדלנו. הזיכרונות לא.</div>
</div>
<div class="abs up" style="top:1510px;left:60px;right:60px;text-align:center;font-size:38px;{d(4.6)}">משפט אחד שהוא הבטחה. <span class="cu">ממנו נגזר כל השאר.</span></div>'''))

# 05 · STEP 2 — the product: the promise becomes an object
FRAMES.append(('05-product', 6.5, heading_block('02 / 03', 'המוצר', 'ההבטחה הופכת לחפץ שאפשר להחזיק ביד.') + f'''
<div class="card pop" style="top:700px;left:80px;width:920px;height:690px;{d(.7)}"><img class="kb" src="assets/duo.jpg"></div>
<div class="abs up" style="top:1420px;right:90px;padding:16px 34px;border-radius:60px;background:#fff;box-shadow:0 10px 30px rgba(90,50,40,.12);font-size:34px;{d(2.0)}">מחק לילדה שהיית</div>
<div class="abs up" style="top:1420px;left:90px;padding:16px 34px;border-radius:60px;background:{INK};color:#FAF5EE;font-size:34px;{d(2.6)}">בושם לאישה שאת</div>
<div class="abs fade" style="top:1540px;left:0;right:0;text-align:center;font-size:32px;color:{MUTED};{d(3.6)}">חמישה ריחות. חמישה צבעים. אותו זיכרון.</div>'''))

# 06 · STEP 3 — the world: every touchpoint in one language (fan of cards)
fan = [  # (img, label, x-center, rotate, delay, w, h, z)
    ('site-collection', 'האתר', 540, 0, 1.0, 420, 820, 5),
    ('presenter', 'הסרט', 270, -8, 1.5, 360, 640, 4),
    ('card', 'המועדון', 810, 8, 1.9, 360, 640, 4),
]
cards = ''
for img, label, cx, rot, t, w, h, z in fan:
    top = 700 + (820 - h) // 2 + abs(rot) * 6
    cards += f'''<div class="pop" style="position:absolute;top:{top}px;left:{cx - w//2}px;width:{w}px;height:{h + 70}px;z-index:{z};{d(t)}">
  <div style="transform:rotate({rot}deg);transform-origin:50% 120%">
    <div class="card" style="position:relative;width:{w}px;height:{h}px;border-radius:30px"><img src="assets/{img}.jpg" style="object-position:50% 20%">
      <div style="position:absolute;bottom:18px;{'left:50%;transform:translateX(-50%)' if rot==0 else ('left:16px' if rot<0 else 'right:16px')};padding:8px 26px;border-radius:40px;background:rgba(250,248,243,.94);font-family:'Frank Ruhl Libre',serif;font-weight:700;font-size:32px;white-space:nowrap;box-shadow:0 6px 16px rgba(90,50,40,.15)">{label}</div></div>
  </div></div>'''
FRAMES.append(('06-world', 7, heading_block('03 / 03', 'העולם', 'כל נקודת מגע מדברת באותה שפה.') + cards + f'''
<div class="abs up" style="top:1590px;left:0;right:0;text-align:center;font-size:44px;font-weight:500;{d(4.0)}">לא עוד לוגו. <span class="cu">עולם שלם.</span></div>'''))

# 07 · FOR YOU — poll sticker in the empty band (1240–1520)
FRAMES.append(('07-you', 7, f'''
<div class="tag">ועכשיו אלייך</div>
<div class="abs h up" style="top:300px;left:60px;right:60px;text-align:center;font-size:96px">זה לא רק בשמים.</div>
<div class="abs h cu up" style="top:420px;left:60px;right:60px;text-align:center;font-size:96px;{d(.9)}">לכל עסק יש רגש כזה.</div>
<div class="abs up" style="top:560px;left:60px;right:60px;text-align:center;font-size:42px;{d(1.7)}">צריך רק למצוא אותו, ולבנות סביבו.</div>
<div class="card fade" style="top:680px;left:190px;width:700px;height:520px;{d(1.2)}"><img class="kb" src="assets/collector.jpg"></div>
{'<div class="guide" style="top:1250px;left:170px;width:740px;height:280px">סטיקר סקר: יש לך מוצר אחד שמגיע לו עולם?</div>' if STICKER_GUIDE else ''}'''))

# 08 · CTA — Hagit's portrait, the DM word, link sticker under it
FRAMES.append(('08-contact', 7, f'''
<div class="abs fade" style="top:250px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:26px">
  <div style="text-align:left;direction:rtl"><div style="font-size:40px;font-weight:500;text-align:right">חגית אנטבי</div><div style="font-size:22px;letter-spacing:.3em;color:{COPPER};direction:ltr">BRAND WORLDS STUDIO</div></div>
  <div style="width:150px;height:150px;border-radius:50%;overflow:hidden;border:4px solid #fff;box-shadow:0 10px 30px rgba(90,50,40,.18)"><img src="assets/hagit.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 25%"></div>
</div>
<div class="abs h up" style="top:470px;left:60px;right:60px;text-align:center;font-size:104px;{d(.3)}">רוצים עולם כזה<br><span class="cu">לעסק שלכם?</span></div>
<div class="rule grow" style="top:735px;left:240px;width:600px;transform-origin:center;{d(.8)}"></div>
<div class="abs pop" style="top:800px;left:0;right:0;display:flex;justify-content:center;{d(1.2)}">
  <div style="padding:34px 64px;border-radius:90px;background:{INK};color:#FAF5EE;font-size:56px;font-weight:500;box-shadow:0 20px 50px rgba(74,49,40,.28)">שלחו לי <b style="color:#F0C2A8">״עולם״</b> בהודעה</div>
</div>
<div class="abs up" style="top:990px;left:80px;right:80px;text-align:center;font-size:40px;line-height:1.45;{d(2.0)}">ואגיד לכם מה הרגש<br>שהמותג שלכם מחכה לו.</div>
{'<div class="guide" style="top:1200px;left:290px;width:500px;height:130px">סטיקר לינק: לעולם UNERASED°</div>' if STICKER_GUIDE else ''}
<div class="abs fade" style="top:1380px;left:0;right:0;display:flex;justify-content:center;gap:22px;{d(2.6)}">
  <div class="card" style="position:relative;width:200px;height:250px;border-radius:24px;transform:rotate(-6deg)"><img src="assets/erasers.jpg"></div>
  <div class="card" style="position:relative;width:200px;height:250px;border-radius:24px;transform:translateY(-16px)"><img src="assets/bottle.jpg"></div>
  <div class="card" style="position:relative;width:200px;height:250px;border-radius:24px;transform:rotate(6deg)"><img src="assets/card.jpg"></div>
</div>'''))

for name, dur, body in FRAMES:
    html = BASE.replace('{n}', name).replace('{dur}', str(dur)).replace('{body}', body)
    open(os.path.join(HERE, name + ('-guide' if STICKER_GUIDE else '') + '.html'), 'w', encoding='utf-8').write(html)
print('\n'.join(f'{n} {d}s' for n, d, _ in FRAMES))
