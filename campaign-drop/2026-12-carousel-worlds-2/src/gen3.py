INK='#15202E';SOFT='#3D4A5C';COP='#C28A5A';CT='#825630';CREAM='#F2EBDC';DEEP='#E7DEC9'
HEB="'Heebo', sans-serif";DISP="'Cormorant Garamond', serif";LAB="'Plus Jakarta Sans', 'Heebo', sans-serif"
CAPS='/tmp/claude-0/s/625403941794/scratchpad/story/caps/'
W=[
 dict(k='signe',no='No. 17',name='SIGNÉ°',slug='signe',he='יש קינוחים שמוגשים.<br>ויש שנחתמים.',la='Chaque dessert est signé.',
  cap='גוללים, והשוקולד נמזג על כדור הווניל עד שהוא עוטף אותו כולו.'),
 dict(k='rosee',no='No. 15',name='ROSÉE°',slug='rosee',he='טיפוח שנולד בשחר.',la='Née à l’aube.',
  cap='טיפה אחת נופלת, נוגעת במשטח, והופכת לקרם שכמעט אפשר לגעת בו.'),
 dict(k='encore',no='No. 28',name='ENCORE°',slug='encore',he='תכשיט אחד. שנים עלייך.',la='Encore toi.',
  cap='התליון נופל אל הצוואר, השרשרת נסגרת סביבו, ומכאן הוא כבר לא יורד.'),
 dict(k='chasen',no='No. 22',name='CHASEN°',slug='chasen',he='מאצ׳ה לא מזמינים.<br>מרכיבים.',la='Le matcha ne se commande pas. Il se compose.',
  cap='בוחרים טעם, מוסיפים קצפת ושוקולד, עוברים לחם, והכוס משתנה מול העיניים.'),
 dict(k='etage',no='No. 12',name='ÉTAGE°',slug='etage',he='סיפור אהבה, בשכבות.',la='A love story, layered.',
  cap='גוללים, והעוגה הלבנה מתלבשת: ורד, סרט, פרחים, ובסוף הטופר.'),
 dict(k='souffle',no='No. 11',name='SOUFFLÉ°',slug='souffle.html',he='חמאת גוף מוקצפת,<br>בהשראת פטיסרי.',la='Whipped, not stirred.',
  cap='הצנצנת יורדת אל הצלחת, והמרכיבים מרחפים סביבה עד שהמתכון נחשף.'),
]
HEAD=f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Heebo:wght@300;400;500;600;700&family=Cormorant+Garamond:ital,wght@0,500;1,400;1,500&family=Plus+Jakarta+Sans:wght@500;600&display=block">
<style>body{{margin:0}}
@keyframes roll{{0%{{transform:translateX(0) rotate(0)}}100%{{transform:translateX(-1240px) rotate(-900deg)}}}}
img.fr{{display:block;width:100%;height:100%;object-fit:cover}}
</style></head><body>
<div style="width:1080px;height:1350px;position:relative;overflow:hidden;background:{CREAM};color:{INK};font-family:{HEB};direction:rtl">
'''
FOOT=f'''<div style="position:absolute;left:0;right:0;top:1250px;height:4px;background:{COP};border-radius:2px"></div>
<div style="position:absolute;top:1237px;right:-40px;width:30px;height:30px;border-radius:999px;background:radial-gradient(circle at 34% 30%,#F3D6B3,#C28A5A 55%,#87582F);box-shadow:0 0 0 10px rgba(217,174,133,.38),0 6px 14px rgba(20,30,45,.18);animation:roll 9s linear infinite"></div>
<div style="position:absolute;top:1286px;left:80px;right:80px;display:flex;justify-content:space-between;font-family:{LAB};font-size:20px;letter-spacing:.22em;color:{SOFT}">
<span>HAGITANTEBI.CO.IL</span><span style="font-family:{DISP};font-style:italic;letter-spacing:0;font-size:26px">Brand Worlds Studio</span></div>
</div><script>
window.setT=function(t){{document.getAnimations().forEach(a=>{{a.pause();a.currentTime=t;}});}};
// frames: {{selector: path}}; resolves when every picture is decoded
window.setF=async function(m){{const ps=[];for(const [id,src] of Object.entries(m)){{const im=document.getElementById(id);if(im.getAttribute('src')!==src){{im.setAttribute('src',src);ps.push(im.decode().catch(()=>0));}}}}await Promise.all(ps);}};
</script></body></html>'''
def world(i,w):
    n=i+2
    return HEAD+f'''<div style="position:absolute;top:80px;left:80px;right:80px;display:flex;flex-direction:column;gap:14px">
<div style="display:flex;justify-content:space-between;align-items:baseline;font-family:{LAB};font-size:22px;letter-spacing:.18em;color:{CT}">
<span><span style="direction:ltr;unicode-bidi:isolate">{w['no']} · {w['name']}</span> <span style="font-family:{HEB};letter-spacing:.04em">· עולם מותג קונספט</span></span>
<span style="direction:ltr;unicode-bidi:isolate;color:{SOFT}">0{n} / 08</span></div>
<h1 style="margin:18px 0 0;font-size:68px;line-height:1.12;font-weight:600;color:{INK}">{w['he']}</h1>
<p style="margin:0;font-family:{DISP};font-style:italic;font-size:50px;line-height:1.1;color:{COP};direction:ltr;text-align:right">{w['la']}</p></div>
<div style="position:absolute;top:470px;left:40px;width:1000px;height:560px">
<div style="position:absolute;top:10px;right:0;width:760px;height:438px;border-radius:18px;background:#fff;overflow:hidden;box-shadow:0 30px 60px rgba(20,30,45,.16),0 0 0 1px rgba(20,30,45,.08)">
<div style="height:36px;display:flex;align-items:center;gap:8px;padding:0 16px;background:{DEEP};direction:ltr">
<span style="width:11px;height:11px;border-radius:999px;background:#D9AE85"></span><span style="width:11px;height:11px;border-radius:999px;background:#D9AE85"></span><span style="width:11px;height:11px;border-radius:999px;background:#D9AE85"></span>
<span style="margin-left:18px;padding:3px 14px;border-radius:999px;background:{CREAM};font-family:{LAB};font-size:13px;color:{SOFT}">hagitantebi.co.il/{w['slug']}</span></div>
<div style="height:402px"><img class="fr" id="d" alt=""></div></div>
<div style="position:absolute;top:466px;right:0;font-size:22px;letter-spacing:.12em;color:{CT}">דסקטופ</div>
<div style="position:absolute;left:0;top:0;width:220px;height:460px;box-sizing:border-box;border-radius:40px;background:{INK};padding:8px;box-shadow:0 30px 60px rgba(20,30,45,.28)">
<div style="position:relative;width:204px;height:444px;border-radius:32px;overflow:hidden"><img class="fr" id="m" alt="">
<div style="position:absolute;top:9px;left:74px;width:56px;height:17px;border-radius:999px;background:{INK}"></div></div></div>
<div style="position:absolute;top:478px;left:0;width:220px;text-align:center;font-size:22px;letter-spacing:.12em;color:{CT}">מובייל</div></div>
<p style="position:absolute;top:1078px;left:80px;right:80px;margin:0;font-size:32px;line-height:1.45;color:{SOFT}"><b style="color:{INK};font-weight:600">הרגע:</b> {w['cap']}</p>
'''+FOOT
files={}
for i,w in enumerate(W): files[f'{i+2:02d}-{w["k"]}.html']=world(i,w)
tiles=''.join(f'''<div style="position:relative;height:250px;border-radius:20px;overflow:hidden;background:#fff;box-shadow:0 14px 30px rgba(20,30,45,.10)"><img class="fr" id="t{k}" alt="">
<span style="position:absolute;bottom:12px;right:12px;padding:5px 12px;border-radius:999px;background:rgba(242,235,220,.92);font-family:{LAB};font-size:15px;letter-spacing:.14em;color:{INK};direction:ltr">{w['name']}</span></div>''' for k,w in enumerate(W))
files['01-cover.html']=HEAD+f'''<div style="position:absolute;top:80px;left:80px;right:80px;display:flex;flex-direction:column;gap:24px">
<div style="display:flex;justify-content:space-between;font-family:{LAB};font-size:22px;letter-spacing:.18em;color:{CT}"><span style="font-family:{HEB};letter-spacing:.06em">6 עולמות מותג קונספט</span><span style="direction:ltr;unicode-bidi:isolate;color:{SOFT}">01 / 08</span></div>
<h1 style="margin:10px 0 0;font-size:84px;line-height:1.12;font-weight:600">מה אם הלקוחה הייתה<br>מרגישה את המוצר<br><span style="color:{COP}">לפני שקנתה?</span></h1>
<p style="margin:0;font-size:36px;line-height:1.45;color:{SOFT}">שש חוויות שטועמים, נוגעים ומריחים דרך המסך. בדסקטופ ובמובייל.</p></div>
<div style="position:absolute;top:640px;left:80px;right:80px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px">{tiles}</div>
<div style="position:absolute;top:1172px;left:80px;font-size:28px;color:{INK};font-weight:500">החליקי ←</div>
'''+FOOT
mini=''.join(f'''<div style="display:flex;flex-direction:column;align-items:center;gap:10px">
<div style="width:132px;height:280px;border-radius:24px;background:{INK};padding:6px;box-sizing:border-box;box-shadow:0 16px 30px rgba(20,30,45,.22)"><div style="width:120px;height:268px;border-radius:19px;overflow:hidden"><img class="fr" id="p{k}" alt=""></div></div>
<span style="font-family:{LAB};font-size:13px;letter-spacing:.12em;color:{SOFT};direction:ltr">{w['name']}</span></div>''' for k,w in enumerate(W))
files['08-cta.html']=HEAD+f'''<div style="position:absolute;top:80px;left:80px;right:80px;display:flex;flex-direction:column;gap:24px">
<div style="display:flex;justify-content:space-between;font-family:{LAB};font-size:22px;letter-spacing:.18em;color:{CT}"><span style="font-family:{HEB};letter-spacing:.06em">ומה הלקוחה מרגישה אצלך?</span><span style="direction:ltr;unicode-bidi:isolate;color:{SOFT}">08 / 08</span></div>
<h1 style="margin:10px 0 0;font-size:96px;line-height:1.08;font-weight:600">קודם מרגישים.<br><span style="color:{COP}">אחר כך קונים.</span></h1>
<p style="margin:0;font-size:38px;line-height:1.45;color:{SOFT}">עולם מותג נותן ללקוחה לחוות את המוצר שלך עוד לפני שהוא אצלה. ככה בוחרים בך, לא במחיר.</p></div>
<div style="position:absolute;top:560px;left:80px;right:80px;display:flex;justify-content:space-between">{mini}</div>
<div style="position:absolute;top:930px;left:80px;right:80px;display:flex;flex-direction:column;align-items:center;gap:14px">
<span style="display:inline-flex;align-items:center;justify-content:center;min-width:520px;height:104px;padding:0 48px;box-sizing:border-box;border-radius:12px;background:{INK};color:{CREAM};font-size:44px;font-weight:600">אבחון פער המותג</span>
<span style="font-size:30px;color:{SOFT}">30 דק׳ · בלי עלות</span></div>
'''+FOOT
import json
for f,c in files.items(): open(f,'w').write(c)
json.dump([w['k'] for w in W],open('order.json','w'))
print(list(files))
