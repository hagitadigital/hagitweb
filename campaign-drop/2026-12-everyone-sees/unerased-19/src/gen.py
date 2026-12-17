# Series "כולם רואים ___. אני רואה עולם." · episode No.19 UNERASED°
# Realistic cut: the street shots are Hagit's photoreal stills animated in Kling (seq/k1..k4), all type is added here.
# Corner for Hagit (top-left) stays a placeholder until her footage arrives. No voice-over: captions carry the lines.
# python3 gen.py  ->  reel.html   (render: node .claude/skills/brandos-brand-world-reel/scripts/render.js reel.html 32 ../out/unerased-19.mp4)
D = 32.0
def P(t): return f"{max(0,min(D,t))/D*100:.3f}%"

def kf(name, steps):
    body = "".join(f"{P(t)}{{{css}}}" for t, css in steps)
    return f"@keyframes {name}{{{body}}}\n.{name}{{animation-name:{name}}}\n"

css = ""
css += kf("hz", [(0, "transform:scale(1.02)"), (3.4, "transform:scale(1.13)"), (D, "transform:scale(1.13)")])
css += kf("hl", [(0, "stroke-dashoffset:1"), (0.3, "stroke-dashoffset:1"), (2.4, "stroke-dashoffset:0"), (D, "stroke-dashoffset:0")])
for i in range(6):
    t = 3.3 + i * 0.12
    css += kf(f"gc{i}", [(0, "opacity:0;transform:scale(.9)"), (t, "opacity:0;transform:scale(.9)"), (t + .35, "opacity:1;transform:none"), (D, "opacity:1;transform:none")])
css += kf("gx", [(0, "opacity:0"), (4.9, "opacity:0"), (5.2, "opacity:1"), (D, "opacity:1")])
css += kf("ez", [(0, "transform:scale(1.12) translateY(-2%)"), (5.9, "transform:scale(1.12) translateY(-2%)"), (9.4, "transform:scale(1.0) translateY(0)"), (D, "transform:scale(1)")])
css += kf("dz", [(0, "transform:scale(1)"), (9.0, "transform:scale(1)"), (12.8, "transform:scale(1.1)"), (D, "transform:scale(1.1)")])
css += kf("wm", [(0, "opacity:0;letter-spacing:.5em"), (9.6, "opacity:0;letter-spacing:.5em"), (10.6, "opacity:1;letter-spacing:.3em"), (D, "opacity:1;letter-spacing:.3em")])
for i in range(5):
    t = 12.6 + i * 0.32
    css += kf(f"cc{i}", [(0, "transform:translateY(100%)"), (t, "transform:translateY(100%)"), (t + .7, "transform:none"), (D, "transform:none")])
    css += kf(f"ct{i}", [(0, "opacity:0;transform:translateY(30px)"), (t + .5, "opacity:0;transform:translateY(30px)"), (t + 1.1, "opacity:1;transform:none"), (D, "opacity:1;transform:none")])
css += kf("sz", [(0, "transform:scale(1.0)"), (16.6, "transform:scale(1.0)"), (18.2, "transform:scale(1.08)"), (D, "transform:scale(1.08)")])
H = 4520 - 1082
css += kf("ps", [(0, "transform:translateY(0)"), (24.4, "transform:translateY(0)"), (25.4, f"transform:translateY(-{int(H*.3)}px)"),
                 (26.0, f"transform:translateY(-{int(H*.3)}px)"), (27.0, f"transform:translateY(-{int(H*.62)}px)"),
                 (27.6, f"transform:translateY(-{int(H*.62)}px)"), (28.6, f"transform:translateY(-{H}px)"), (D, f"transform:translateY(-{H}px)")])
css += kf("pin", [(0, "opacity:0;transform:translateY(80px) scale(.94)"), (23.6, "opacity:0;transform:translateY(80px) scale(.94)"), (24.2, "opacity:1;transform:none"), (D, "opacity:1;transform:none")])
css += kf("cl", [(0, "stroke-dashoffset:1"), (29.0, "stroke-dashoffset:1"), (30.2, "stroke-dashoffset:0"), (D, "stroke-dashoffset:0")])

caps = [
    (3.2, 5.9, "כל בושם מבטיח זיכרון,<br>אז משווים מחיר למ״ל."),
    (5.9, 9.0, "אז לא התחלתי מהבקבוק.<br>התחלתי <b>מהמחק</b> שהיה לכולנו בקלמר."),
    (9.0, 12.6, "<b>מחק אחד</b> לילדה שהיית.<br><b>בקבוק אחד</b> לאישה שאת."),
    (12.6, 16.6, "חמישה ריחות מהילדות,<br>חמישה צבעים.", 1560),
    (16.6, 23.6, "ואז העולם <b>יוצא לרחוב</b>."),
    (23.6, 28.9, "וזה <b>האתר</b>.", 1500),
]
cap_html = "".join(f'<div class="cap" data-show="{c[0]},{c[1]}" data-fade="0.18" style="top:{c[3] if len(c)>3 else 1470}px"><span>{c[2]}</span></div>' for c in caps)

# generic, no-name perfume bottle (never the world's own bottle)
bottle = '''<svg viewBox="0 0 120 150" aria-hidden="true"><rect x="48" y="6" width="24" height="16" rx="3" fill="#B9B4AF"/><rect x="44" y="20" width="32" height="10" rx="2" fill="#CFCAC4"/>
<rect x="16" y="30" width="88" height="112" rx="14" fill="#E9E6E2" stroke="#CFCAC4" stroke-width="2"/><rect x="24" y="40" width="20" height="90" rx="8" fill="#fff" opacity=".55"/><rect x="36" y="72" width="48" height="30" rx="3" fill="#F7F5F2" stroke="#D8D3CD"/></svg>'''
grid = ""
prices = ["₪6.8", "₪5.2", "₪7.4", "₪4.9", "₪8.1", "₪6.1"]
for i in range(6):
    x, y = 90 + (i % 3) * 310, 560 + (i // 3) * 450
    grid += f'<div class="gc{i} card" style="left:{x}px;top:{y}px"><div class="bt">{bottle}</div><div class="pr"><span>או דה פרפיום · 50 מ״ל</span><b>{prices[i]} למ״ל</b></div></div>'

scents = [("#E2A9B5", "01", "Strawberry", "תות בר, פלפל ורוד"), ("#F0BE9F", "02", "Peach", "אפרסק לבן, נרולי"),
          ("#B6C6A2", "03", "Apple", "תפוח ירוק"), ("#C2AEDA", "04", "Grape", "ענבים, סיגלית"), ("#EEDDA8", "05", "Vanilla", "וניל, חלב")]
cols = ""
for i, (hx, no, n, note) in enumerate(scents):
    cols += f'''<div class="col" style="right:{i*216}px"><div class="cc{i}" style="position:absolute;inset:0;background:{hx}">
      <div class="er" style="top:560px"><span>UNERASED</span><i>{no}</i></div>
      <div class="ct{i}" style="position:absolute;top:840px;left:0;right:0;text-align:center">
        <div style="font-family:'Cormorant Garamond',serif;font-size:30px;color:#5C3F4A">{no}</div>
        <div style="font-family:'Cormorant Garamond',serif;font-size:46px;color:#3A2A30;line-height:1.1">{n}</div>
        <div style="font-size:21px;color:#5C3F4A;margin-top:8px;padding:0 10px">{note}</div>
        <div style="font-family:'Plus Jakarta Sans',sans-serif;font-size:20px;letter-spacing:.1em;color:#3A2A30;margin-top:14px" dir="ltr">{hx}</div>
      </div></div></div>'''

# the street, animated in Kling: four clips played as frame sequences (30fps)
clips = [("k1", 16.6, 18.4), ("k2", 18.4, 20.1), ("k3", 20.1, 21.9), ("k4", 21.9, 23.8)]
street = ""
for k, a, b in clips:
    n = int(round((b - a) * 30)) + 1
    street += f'''<section class="scene" data-show="{a},{b}" data-fade="0.12"><div class="stack" data-seq="seq/{k}_%03d.jpg" data-from="1" data-to="{n}" data-by="1" data-start="{a}" data-step="0.0333"></div>
      <div class="stack" style="background:linear-gradient(180deg,rgba(58,42,48,0) 62%,rgba(58,42,48,.45) 100%)"></div></section>\n'''

html = f'''<!doctype html>
<html lang="he"><head><meta charset="utf-8"><title>UNERASED No.19 · כולם רואים</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&amp;family=Frank+Ruhl+Libre:wght@500;700&amp;family=Heebo:wght@300;400;500;600;700&amp;family=Plus+Jakarta+Sans:wght@400;500&amp;display=swap">
<style>
:root{{--blush:#F4E6E1;--cream:#FAF5EE;--paper:#FFFDF9;--ink:#3A2A30;--plum:#5C3F4A;--gold:#A8844E;--rose:#E2A9B5}}
html,body{{margin:0;background:var(--blush)}}
body{{font-family:'Heebo',sans-serif;color:var(--ink)}}
#stage{{position:relative;width:1080px;height:1920px;overflow:hidden;background:var(--blush)}}
.film *{{animation-duration:{D}s;animation-iteration-count:infinite;animation-timing-function:cubic-bezier(.4,0,.2,1);animation-fill-mode:both}}
.stack{{position:absolute;inset:0}}
.cover{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}}
.scene{{position:absolute;inset:0;overflow:hidden}}
.bf{{animation-name:bf;animation-timing-function:linear}}
@keyframes bf{{0%{{opacity:0;display:none}}.01%{{opacity:1;display:block}}.12%{{opacity:1;display:block}}.13%,100%{{opacity:0;display:none}}}}
.cap{{position:absolute;left:60px;right:60px;display:flex;justify-content:center;z-index:30}}
.cap span{{background:var(--paper);color:var(--ink);font-size:46px;font-weight:500;line-height:1.3;padding:16px 34px;border-radius:18px;text-align:center;box-shadow:0 12px 30px rgba(58,42,48,.18)}}
.cap b{{color:var(--plum);font-weight:700}}
.card{{position:absolute;width:280px;background:#fff;border-radius:16px;padding:12px;box-sizing:border-box;box-shadow:0 14px 34px rgba(58,42,48,.12)}}
.card .bt{{height:280px;border-radius:10px;background:#F1EFEC;display:grid;place-items:center}}
.card .bt svg{{width:150px;height:190px}}
.card .pr{{display:flex;flex-direction:column;gap:2px;padding:10px 4px 2px;font-size:20px;color:#8A8079}}
.card .pr b{{font-size:30px;color:#2E2A27}}
.col{{position:absolute;top:0;bottom:0;width:216px;overflow:hidden}}
.er{{position:absolute;left:38px;right:38px;height:200px;border-radius:26px;background:linear-gradient(180deg,rgba(255,255,255,.55),rgba(255,255,255,.15));box-shadow:inset 0 -14px 24px rgba(58,42,48,.12),0 18px 30px rgba(58,42,48,.18);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px}}
.er span{{font-family:'Cormorant Garamond',serif;font-size:19px;letter-spacing:.2em;color:#5C3F4A}}
.er i{{font-style:normal;font-family:'Cormorant Garamond',serif;font-size:40px;color:#3A2A30}}
{css}
</style></head>
<body data-duration="{int(D)}"><div id="stage"><div class="film stack">

<!-- 0 · HOOK (frame 0 = thumbnail: the line and the proof are already on screen) -->
<section class="scene" data-show="0,3.3" data-fade="0.25">
  <div class="stack" style="overflow:hidden"><img class="cover hz" src="a/erasers.webp" alt="" style="object-position:50% 45%"></div>
  <div class="stack" style="background:linear-gradient(180deg,rgba(58,42,48,0) 34%,rgba(58,42,48,.5) 62%,rgba(58,42,48,.78) 100%)"></div>
  <div style="position:absolute;left:70px;right:70px;top:1110px;text-align:right" dir="rtl">
    <div style="font-family:'Frank Ruhl Libre',serif;font-weight:500;font-size:116px;line-height:1.1;color:var(--paper)">כולם רואים מחק.</div>
    <div style="font-family:'Frank Ruhl Libre',serif;font-weight:700;font-size:116px;line-height:1.1;color:var(--rose)">אני רואה עולם.</div>
  </div>
  <svg class="stack" viewBox="0 0 1080 1920" aria-hidden="true"><path class="hl" pathLength="1" d="M1010 1420 C760 1450 520 1390 300 1430 S120 1470 70 1460" fill="none" stroke="#E2A9B5" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 1"/></svg>
</section>

<!-- 1 · HOW EVERYONE COMPARES (generic, no-name bottles) -->
<section class="scene" data-show="3.2,6.1" style="background:#EDE8E4">
  <div style="position:absolute;top:400px;left:0;right:0;text-align:center"><span style="display:inline-block;padding:10px 28px;border-radius:999px;background:#2E2A27;color:#F4F2EF;font-size:30px">ככה משווים</span></div>
  {grid}
  <svg class="gx stack" viewBox="0 0 1080 1920" aria-hidden="true"><path d="M110 1420 L970 540" stroke="#E2A9B5" stroke-width="9" stroke-linecap="round"/></svg>
</section>

<!-- 2 · THE DECISION: the eraser from the pencil case -->
<section class="scene" data-show="5.9,9.2">
  <div class="stack" style="overflow:hidden"><img class="cover ez" src="a/erasers.webp" alt="" style="object-position:50% 55%"></div>
</section>

<!-- 3 · THE PROMISE: one eraser, one bottle -->
<section class="scene" data-show="9.0,12.8">
  <div class="stack" style="overflow:hidden"><img class="cover dz" src="a/duo.webp" alt="" style="object-position:55% 50%"></div>
  <div class="stack" style="background:linear-gradient(180deg,rgba(244,230,225,.85) 0%,rgba(244,230,225,0) 24%)"></div>
  <div class="wm" style="position:absolute;left:0;right:0;top:600px;text-align:center;font-family:'Cormorant Garamond',serif;font-size:92px;color:var(--ink)" dir="ltr">UNERASED°<div style="font-family:'Plus Jakarta Sans',sans-serif;font-size:21px;letter-spacing:.42em;color:var(--gold);margin-top:4px">MAISON DE PARFUM</div></div>
</section>

<!-- 4 · FIVE SCENTS, FIVE COLOURS -->
<section class="scene" data-show="12.6,16.8" style="background:var(--blush)">{cols}</section>

<!-- 5 · THE STREET (Kling) -->
{street}
<!-- 6 · THE SITE on a phone -->
<section class="scene" data-show="23.6,29.1" style="background:linear-gradient(180deg,#EBD6CF,#F4E6E1)">
  <div class="pin" style="position:absolute;left:270px;top:250px;width:540px;height:1110px;border-radius:64px;background:#2B2024;padding:14px;box-sizing:border-box;box-shadow:0 40px 90px rgba(58,42,48,.3)">
    <div style="position:relative;width:100%;height:100%;border-radius:52px;overflow:hidden;background:#fff">
      <img class="ps" src="a/site.jpg" alt="" style="position:absolute;top:0;left:0;width:512px;display:block">
    </div>
  </div>
  <div style="position:absolute;left:0;right:0;top:1395px;text-align:center;font-family:'Plus Jakarta Sans',sans-serif;font-size:24px;letter-spacing:.3em;color:var(--plum)" dir="ltr">HAGITANTEBI.CO.IL/UNERASED</div>
</section>

<!-- 7 · CLOSE (holds to the last frame) -->
<section class="scene" data-show="28.9,{int(D)}" style="background:var(--blush)">
  <div data-in="29.0" style="position:absolute;left:70px;right:70px;top:640px;text-align:center" dir="rtl">
    <div style="font-family:'Frank Ruhl Libre',serif;font-weight:500;font-size:92px;line-height:1.15;color:var(--ink)">זה עולם מספר 19.</div>
    <div style="font-family:'Frank Ruhl Libre',serif;font-weight:700;font-size:92px;line-height:1.15;color:var(--plum)">מה יהיה העולם שלכם?</div>
  </div>
  <svg class="stack" viewBox="0 0 1080 1920" aria-hidden="true"><path class="cl" pathLength="1" d="M1010 1010 C760 1040 520 980 300 1020 S120 1060 70 1050" fill="none" stroke="#E2A9B5" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 1"/></svg>
  <div data-in="30.0" style="position:absolute;left:150px;right:150px;top:1130px;padding:34px 40px;background:var(--ink);color:var(--cream);border-radius:20px;text-align:center" dir="rtl">
    <div style="font-size:50px;font-weight:600">כתבו <span style="color:var(--rose)">עולם</span> בתגובות</div>
    <div style="font-size:32px;font-weight:300;margin-top:8px;color:#E8D9D3">ואשלח לכם את הכיוון לספר המותג שלכם</div>
  </div>
  <div data-in="30.6" style="position:absolute;left:0;right:0;top:1420px;text-align:center;font-family:'Plus Jakarta Sans',sans-serif;font-size:22px;letter-spacing:.3em;color:var(--gold)" dir="ltr">BRAND WORLDS STUDIO · HAGIT ANTEBI</div>
</section>

{cap_html}

<!-- series tag, fixed -->
<div style="position:absolute;top:150px;right:60px;z-index:40;display:flex;align-items:center;gap:14px;padding:10px 22px;background:rgba(255,253,249,.94);border-radius:999px" dir="ltr">
  <span style="font-family:'Cormorant Garamond',serif;font-size:38px;color:var(--plum);letter-spacing:.06em">No.19</span>
  <span style="width:1px;height:28px;background:var(--gold)"></span>
  <span style="font-family:'Cormorant Garamond',serif;font-size:28px;letter-spacing:.2em;color:var(--ink)">UNERASED°</span>
</div>

<!-- HAGIT · placeholder until her footage arrives (top-left) -->
<div id="hagit" style="position:absolute;top:150px;left:50px;width:300px;height:400px;z-index:40;border-radius:28px;overflow:hidden;background:linear-gradient(160deg,#F4E2DC,#E6C9C2);border:3px dashed var(--gold);box-sizing:border-box">
  <svg viewBox="0 0 300 400" style="position:absolute;inset:0" aria-hidden="true"><circle cx="150" cy="150" r="62" fill="#CFA6A0"/><path d="M40 400 C50 280 110 240 150 240 S250 280 260 400 Z" fill="#CFA6A0"/></svg>
  <div style="position:absolute;left:0;right:0;bottom:18px;text-align:center;font-size:22px;font-weight:500;color:var(--plum)" dir="rtl">חגית · צילום בהמשך</div>
</div>

<div style="position:absolute;left:0;right:0;bottom:0;height:6px;background:rgba(168,132,78,.18);z-index:50"><div class="prog" style="height:6px;background:var(--gold);transform-origin:right"></div></div>
</div></div>
<style>{kf("prog", [(0, "transform:scaleX(0)"), (D, "transform:scaleX(1)")]).replace(".prog{animation-name:prog}", ".prog{animation-name:prog;animation-timing-function:linear}")}</style>
<script src="reel.js"></script>
</body></html>'''
open("reel.html", "w", encoding="utf-8").write(html)
print("reel.html written")
