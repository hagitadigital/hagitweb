# Series "כולם רואים ___. אני רואה עולם." · episode No.24 ORÉVA°
# Draft with a placeholder for Hagit (top-left). Timings follow the approved script; re-time to her voice later.
# python3 gen.py  ->  reel.html   (render: node <skill>/scripts/render.js reel.html 42 ../out/oreva-24.mp4)
D = 42.0
def P(t): return f"{max(0,min(D,t))/D*100:.3f}%"

def kf(name, steps):
    """steps: list of (t, css)"""
    body = "".join(f"{P(t)}{{{css}}}" for t, css in steps)
    return f"@keyframes {name}{{{body}}}\n.{name}{{animation-name:{name}}}\n"

css = ""
# hook: slow push on the hero
css += kf("hz", [(0, "transform:scale(1.04)"), (3.6, "transform:scale(1.14)"), (D, "transform:scale(1.14)")])
css += kf("hl", [(0, "stroke-dashoffset:1"), (0.3, "stroke-dashoffset:1"), (2.6, "stroke-dashoffset:0"), (D, "stroke-dashoffset:0")])
# comparison cards pop in
for i in range(6):
    t = 3.5 + i * 0.12
    css += kf(f"gc{i}", [(0, "opacity:0;transform:scale(.9)"), (t, "opacity:0;transform:scale(.9)"), (t + .35, "opacity:1;transform:none"), (D, "opacity:1;transform:none")])
css += kf("gx", [(0, "opacity:0"), (5.0, "opacity:0"), (5.3, "opacity:1"), (D, "opacity:1")])
# promise: push on the hand, wordmark
css += kf("pz", [(0, "transform:scale(1)"), (8.4, "transform:scale(1)"), (12.2, "transform:scale(1.1)"), (D, "transform:scale(1.1)")])
css += kf("wm", [(0, "opacity:0;letter-spacing:.5em"), (9.4, "opacity:0;letter-spacing:.5em"), (10.4, "opacity:1;letter-spacing:.3em"), (D, "opacity:1;letter-spacing:.3em")])
# signature: the copper ribbon draws from the hand to the bottle
css += kf("rb", [(0, "stroke-dashoffset:1"), (12.2, "stroke-dashoffset:1"), (16.4, "stroke-dashoffset:0"), (D, "stroke-dashoffset:0")])
css += kf("rball", [(0, "offset-distance:0%;opacity:0"), (12.1, "offset-distance:0%;opacity:0"), (12.3, "offset-distance:0%;opacity:1"), (16.4, "offset-distance:100%;opacity:1"), (D, "offset-distance:100%;opacity:1")])
for i, t in enumerate([12.3, 13.6, 14.9]):
    css += kf(f"rp{i}", [(0, "opacity:0;transform:translateY(40px) rotate(var(--r))"), (t, "opacity:0;transform:translateY(40px) rotate(var(--r))"), (t + .6, "opacity:1;transform:rotate(var(--r))"), (D, "opacity:1;transform:rotate(var(--r))")])
# colours: three columns rise
for i, t in enumerate([17.1, 17.7, 18.3]):
    css += kf(f"cc{i}", [(0, "transform:translateY(100%)"), (t, "transform:translateY(100%)"), (t + .7, "transform:none"), (D, "transform:none")])
    css += kf(f"ct{i}", [(0, "opacity:0;transform:translateY(30px)"), (t + .5, "opacity:0;transform:translateY(30px)"), (t + 1.1, "opacity:1;transform:none"), (D, "opacity:1;transform:none")])
# site: the phone scrolls with pauses on the sections
H = 6827 - 1082
css += kf("ps", [(0, "transform:translateY(0)"), (23.9, "transform:translateY(0)"), (25.0, f"transform:translateY(-{int(H*.28)}px)"),
                 (25.8, f"transform:translateY(-{int(H*.28)}px)"), (27.0, f"transform:translateY(-{int(H*.56)}px)"),
                 (27.8, f"transform:translateY(-{int(H*.56)}px)"), (29.2, f"transform:translateY(-{int(H*.82)}px)"), (D, f"transform:translateY(-{int(H*.82)}px)")])
css += kf("pin", [(0, "opacity:0;transform:translateY(80px) scale(.94)"), (23.0, "opacity:0;transform:translateY(80px) scale(.94)"), (23.6, "opacity:1;transform:none"), (D, "opacity:1;transform:none")])
# close
css += kf("cl", [(0, "stroke-dashoffset:1"), (35.6, "stroke-dashoffset:1"), (37.0, "stroke-dashoffset:0"), (D, "stroke-dashoffset:0")])

# captions (her lines, as spoken)
caps = [
    (3.4, 6.2, "כל הבקבוקים בטיפוח נראים אותו דבר,<br>אז משווים מחיר למ״ל."),
    (6.2, 8.4, "אז לא התחלתי מהבקבוק.<br>התחלתי <b>מהידיים</b>."),
    (8.4, 12.0, "כל מוצר בליין<br>יצא קודם <b>מהידיים שלי</b>."),
    (12.0, 17.0, "וקו אחד מחבר הכול:<br><b>סרט נחושת</b>, מהיד עד הבקבוק."),
    (17.0, 23.0, "שלושה גוונים, לשלוש שעות של העור:<br><b>DEW</b> בוקר · <b>GLOW</b> ערב · <b>CALM</b> כשהעור מבקש"),
    (23.0, 29.5, "וזה <b>האתר</b>."),
    (29.5, 35.5, "וזה <b>הסרט</b> שלו.", 1180),
]
cap_html = "".join(f'<div class="cap" dir="rtl" data-show="{c[0]},{c[1]}" data-fade="0.18" style="top:{c[3] if len(c)>3 else 1430}px"><span>{c[2]}</span></div>' for c in caps)

grid = ""
prices = ["₪4.2", "₪3.9", "₪5.1", "₪4.6", "₪3.7", "₪4.9"]
for i in range(6):
    x, y = 90 + (i % 3) * 310, 560 + (i // 3) * 470
    grid += f'''<div class="gc{i} card" dir="rtl" style="left:{x}px;top:{y}px"><img src="a/generic-serum.jpg" alt=""><div class="pr"><span>סרום · 30 מ״ל</span><b>{prices[i]} למ״ל</b></div></div>'''

swatches = [("#F1D3A6", "DEW", "בוקר", "לחות שנשארת עד הערב", "p-dew"),
            ("#F0BFB0", "GLOW", "ערב", "זוהר שרואים במראה", "p-glow"),
            ("#D9B8C0", "CALM", "כשהעור מבקש", "הרגעה לעור שמגיב", "p-calm")]
cols = ""
for i, (hx, n, when, mean, img) in enumerate(swatches):
    cols += f'''<div class="col" style="right:{i*360}px"><div class="cc{i}" style="position:absolute;inset:0;background:{hx}">
      <img src="a/{img}.webp" alt="" style="position:absolute;left:0;right:0;bottom:250px;margin:auto;width:300px;height:620px;object-fit:contain">
      <div class="ct{i}" style="position:absolute;top:640px;left:0;right:0;text-align:center">
        <div style="font-family:'Cormorant Garamond',serif;font-size:76px;letter-spacing:.14em;color:#3A2E29">{n}</div>
        <div style="font-size:30px;font-weight:500;color:#3A2E29">{when}</div>
        <div style="font-size:24px;color:#6B5A50;margin-top:6px">{mean}</div>
        <div style="font-family:'Plus Jakarta Sans',sans-serif;font-size:22px;letter-spacing:.14em;color:#8F5A3C;margin-top:14px" dir="ltr">{hx}</div>
      </div></div></div>'''

html = f'''<!doctype html>
<html lang="he"><head><meta charset="utf-8"><title>ORÉVA No.24 · כולם רואים</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&amp;family=Frank+Ruhl+Libre:wght@500;700&amp;family=Heebo:wght@300;400;500;600;700&amp;family=Plus+Jakarta+Sans:wght@400;500&amp;display=swap">
<style>
:root{{--cream:#F6EFE7;--paper:#FBF7F2;--copper:#B87A57;--deep:#8F5A3C;--ink:#3A2E29;--dew:#F1D3A6}}
html,body{{margin:0;background:var(--cream)}}
body{{font-family:'Heebo',sans-serif;color:var(--ink)}}
#stage{{position:relative;width:1080px;height:1920px;overflow:hidden;background:var(--cream)}}
.film *{{animation-duration:{D}s;animation-iteration-count:infinite;animation-timing-function:cubic-bezier(.4,0,.2,1);animation-fill-mode:both}}
.stack{{position:absolute;inset:0}}
.cover{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}}
.scene{{position:absolute;inset:0;overflow:hidden}}
.bf{{animation-name:bf;animation-timing-function:linear}}
@keyframes bf{{0%{{opacity:0}}.01%{{opacity:1}}.26%{{opacity:1}}.27%,100%{{opacity:0}}}}
.cap{{position:absolute;left:60px;right:60px;top:1430px;display:flex;justify-content:center;z-index:30}}
.cap span{{background:#FFFFFF;color:var(--ink);font-size:46px;font-weight:500;line-height:1.3;padding:16px 34px;border-radius:18px;text-align:center;box-shadow:0 12px 30px rgba(58,46,41,.18)}}
.cap b{{color:var(--deep);font-weight:700}}
.card{{position:absolute;width:280px;background:#fff;border-radius:16px;padding:12px;box-sizing:border-box;box-shadow:0 14px 34px rgba(58,46,41,.12)}}
.card img{{width:100%;height:300px;object-fit:cover;border-radius:10px;display:block;filter:saturate(.6)}}
.card .pr{{display:flex;flex-direction:column;gap:2px;padding:10px 4px 2px;font-size:20px;color:#8A7D73}}
.card .pr b{{font-size:30px;color:#2E2A27}}
.col{{position:absolute;top:0;bottom:0;width:360px;overflow:hidden}}
.ph{{position:absolute;width:300px;height:360px;object-fit:cover;border:10px solid #fff;box-shadow:0 20px 50px rgba(58,46,41,.22)}}
{css}
</style></head>
<body data-duration="{int(D)}"><div id="stage"><div class="film stack">

<!-- 0 · HOOK (frame 0 = thumbnail: the line and the proof are both already on screen) -->
<section class="scene" data-show="0,3.4" data-fade="0.25">
  <div class="stack" style="overflow:hidden"><img class="cover hz" src="a/hero-glow-serum-splash.webp" alt="" style="object-position:50% 40%"></div>
  <div class="stack" style="background:linear-gradient(180deg,rgba(40,26,20,.0) 30%,rgba(40,26,20,.55) 62%,rgba(40,26,20,.75) 100%)"></div>
  <div style="position:absolute;left:70px;right:70px;top:1080px;text-align:right" dir="rtl">
    <div style="font-family:'Frank Ruhl Libre',serif;font-weight:500;font-size:112px;line-height:1.1;color:#FBF7F2">כולם רואים סרום.</div>
    <div style="font-family:'Frank Ruhl Libre',serif;font-weight:700;font-size:112px;line-height:1.1;color:var(--dew)">אני רואה עולם.</div>
  </div>
  <svg class="stack" viewBox="0 0 1080 1920" aria-hidden="true"><path class="hl" pathLength="1" d="M1010 1390 C760 1420 520 1360 300 1400 S120 1440 70 1430" fill="none" stroke="#D9A07A" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 1"/></svg>
</section>

<!-- 1 · THE INSIGHT: how everyone compares (generic, no-name), then the hands -->
<section class="scene" data-show="3.4,6.4" style="background:#EDE6DE">
  <div style="position:absolute;top:400px;left:0;right:0;text-align:center"><span style="display:inline-block;padding:10px 28px;border-radius:999px;background:#2E2A27;color:#F4F2EF;font-size:30px">ככה משווים</span></div>
  {grid}
  <svg class="gx stack" viewBox="0 0 1080 1920" aria-hidden="true"><path d="M110 1440 L970 540" stroke="var(--copper)" stroke-width="8" stroke-linecap="round"/></svg>
</section>
<section class="scene" data-show="6.2,8.6">
  <div class="stack" data-seq="seq/h_%03d.jpg" data-from="1" data-to="45" data-by="1" data-start="6.2" data-step="0.1" data-pos="50% 50%"></div>
</section>

<!-- 2 · THE PROMISE -->
<section class="scene" data-show="8.4,12.2">
  <div class="stack" style="overflow:hidden"><img class="cover pz" src="a/founder-cream-on-hand.webp" alt="" style="object-position:40% 50%"></div>
  <div class="stack" style="background:linear-gradient(180deg,rgba(246,239,231,.0) 55%,rgba(246,239,231,.85) 100%)"></div>
  <div class="wm" style="position:absolute;left:0;right:0;top:1180px;text-align:center;font-family:'Cormorant Garamond',serif;font-size:96px;color:var(--ink)" dir="ltr">ORÉVA°<div style="font-family:'Plus Jakarta Sans',sans-serif;font-size:22px;letter-spacing:.42em;color:var(--copper);margin-top:4px">SKIN STUDIO</div></div>
</section>

<!-- 3 · SIGNATURE: one copper ribbon, from the hand to the bottle -->
<section class="scene" data-show="12.0,17.2" style="background:var(--cream)">
  <svg class="stack" viewBox="0 0 1080 1920" aria-hidden="true"><path id="rib" class="rb" pathLength="1" d="M1100 220 C900 260 820 380 760 520 S560 760 420 860 S170 1020 280 1180 S760 1250 820 1400" fill="none" stroke="var(--copper)" stroke-width="7" stroke-linecap="round" stroke-dasharray="1 1"/></svg>
  <img class="ph rp0" src="a/founder-facial-treatment.webp" alt="" style="--r:3deg;right:110px;top:300px">
  <img class="ph rp1" src="a/packaging-set-ribbon.webp" alt="" style="--r:-3deg;left:90px;top:640px">
  <img class="ph rp2" src="a/lineup-three-serums-podiums.webp" alt="" style="--r:2deg;right:160px;top:980px">
  <div class="rball" style="position:absolute;left:0;top:0;width:30px;height:30px;margin:-15px 0 0 -15px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#F2C9A0,#B87A57 55%,#6E3F22);box-shadow:0 0 0 6px rgba(184,122,87,.18);offset-path:path('M1100 220 C900 260 820 380 760 520 S560 760 420 860 S170 1020 280 1180 S760 1250 820 1400');offset-rotate:0deg"></div>
</section>

<!-- 4 · COLOURS: three shades, three hours of the skin -->
<section class="scene" data-show="17.0,23.2" style="background:var(--cream)">{cols}</section>

<!-- 5 · THE SITE on a phone -->
<section class="scene" data-show="23.0,29.7" style="background:linear-gradient(180deg,#EFE3D6,#F6EFE7)">
  <div class="pin" style="position:absolute;left:270px;top:250px;width:540px;height:1110px;border-radius:64px;background:#2A211D;padding:14px;box-sizing:border-box;box-shadow:0 40px 90px rgba(58,46,41,.3)">
    <div style="position:relative;width:100%;height:100%;border-radius:52px;overflow:hidden;background:#fff">
      <img class="ps" src="a/site.png" alt="" style="position:absolute;top:0;left:0;width:512px;display:block">
    </div>
  </div>
  <div style="position:absolute;left:0;right:0;top:150px;text-align:center;font-family:'Plus Jakarta Sans',sans-serif;font-size:24px;letter-spacing:.3em;color:var(--deep)" dir="ltr">HAGITANTEBI.CO.IL/OREVA</div>
</section>

<!-- 6 · THE FILM -->
<section class="scene" data-show="29.5,35.7">
  <div class="stack" data-seq="seq/j_%03d.jpg" data-from="1" data-to="60" data-by="1" data-start="29.5" data-step="0.1"></div>
</section>

<!-- 7 · CLOSE (holds to the last frame) -->
<section class="scene" data-show="35.5,{int(D)}" style="background:var(--cream)">
  <div data-show="36.300000000000004,{int(D)}" data-fade="0.6" style="position:absolute;left:70px;right:70px;top:640px;text-align:center" dir="rtl">
    <div style="font-family:'Frank Ruhl Libre',serif;font-weight:500;font-size:92px;line-height:1.15;color:var(--ink)">זה עולם מספר 24.</div>
    <div style="font-family:'Frank Ruhl Libre',serif;font-weight:700;font-size:92px;line-height:1.15;color:var(--deep)">מה יהיה העולם שלכם?</div>
  </div>
  <svg class="stack" viewBox="0 0 1080 1920" aria-hidden="true"><path class="cl" pathLength="1" d="M1010 1010 C760 1040 520 980 300 1020 S120 1060 70 1050" fill="none" stroke="var(--copper)" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 1"/></svg>
  <div data-show="38.0,{int(D)}" data-fade="0.6" style="position:absolute;left:150px;right:150px;top:1130px;padding:34px 40px;background:var(--ink);color:var(--cream);border-radius:20px;text-align:center" dir="rtl">
    <div style="font-size:50px;font-weight:600">כתבו <span style="color:var(--dew)">עולם</span> בתגובות</div>
    <div style="font-size:32px;font-weight:300;margin-top:8px;color:#E5D9CE">ואשלח לכם את הכיוון לספר המותג שלכם</div>
  </div>
  <div data-show="38.800000000000004,{int(D)}" data-fade="0.6" style="position:absolute;left:0;right:0;top:1420px;text-align:center;font-family:'Plus Jakarta Sans',sans-serif;font-size:22px;letter-spacing:.3em;color:#8B7355" dir="ltr">BRAND WORLDS STUDIO · HAGIT ANTEBI</div>
</section>

{cap_html}

<!-- series tag, fixed -->
<div style="position:absolute;top:150px;right:60px;z-index:40;display:flex;align-items:center;gap:14px;padding:10px 22px;background:rgba(251,247,242,.94);border-radius:999px" dir="ltr">
  <span style="font-family:'Cormorant Garamond',serif;font-size:38px;color:var(--deep);letter-spacing:.06em">No.24</span>
  <span style="width:1px;height:28px;background:var(--copper)"></span>
  <span style="font-family:'Cormorant Garamond',serif;font-size:28px;letter-spacing:.2em;color:var(--ink)">ORÉVA°</span>
</div>

<!-- HAGIT · placeholder until her footage arrives (cut-out, top-left) -->
<div id="hagit" style="position:absolute;top:150px;left:50px;width:300px;height:400px;z-index:40;border-radius:28px;overflow:hidden;background:linear-gradient(160deg,#F3DCCF,#E7C7B6);border:3px dashed var(--copper);box-sizing:border-box">
  <svg viewBox="0 0 300 400" style="position:absolute;inset:0" aria-hidden="true"><circle cx="150" cy="150" r="62" fill="#C99A82"/><path d="M40 400 C50 280 110 240 150 240 S250 280 260 400 Z" fill="#C99A82"/></svg>
  <div style="position:absolute;left:0;right:0;bottom:18px;text-align:center;font-size:22px;font-weight:500;color:var(--deep)" dir="rtl">חגית · צילום בהמשך</div>
</div>

<div style="position:absolute;left:0;right:0;bottom:0;height:6px;background:rgba(184,122,87,.18);z-index:50"><div class="prog" style="height:6px;background:var(--copper);transform-origin:right"></div></div>
</div></div>
<style>{kf("prog", [(0, "transform:scaleX(0)"), (D, "transform:scaleX(1)")]).replace(".prog{animation-name:prog}", ".prog{animation-name:prog;animation-timing-function:linear}")}</style>
<script src="reel.js"></script>
</body></html>'''
open("reel.html", "w", encoding="utf-8").write(html)
print("reel.html written")
