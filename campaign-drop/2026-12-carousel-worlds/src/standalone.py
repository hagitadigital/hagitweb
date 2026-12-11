import os,re,json,shutil,sys
sys.path.insert(0,'/tmp/claude-0/s/625403941794/scratchpad/gen')
from ids2 import IDS2
S='/tmp/claude-0/s/625403941794/scratchpad/'
SITE=S+'render/site/'
A1={'bol-foret':'4fba5eeb90be47dafde483accde7db04','bol-jardin':'bbc3bc128156ba26f78d7dc51395c698','bol-nu':'954da60268cc695f93541a5dae320db2','bol-soleil':'f35f13acd9622e371bee78dd7c53bc26','d-bol':'ebe26c57c2ce71dcd20ce0df88cfcd15','d-miel':'bcfd62bb02ff73e8da58e627624acfc7','d-oneofone':'6d4b9253f4049e04fe80b695f292f8a0','d-pardon':'7cc383998e5ea23ca4f67e5c05861979','d-rue':'6b847bfd10c6e855f5c394c1fbb35f0c','d-velune':'f413812937fbd5fe2f8f681771f64dc7','miel-cake':'04b6c1ce0ada05c7958e64d3c2424473','miel-slice':'c4bc3426f2428cb230f1ce1e052c8e3f','oo-bloom':'b14ef6c3482365606779528d74795ad1','oo-heart':'1d7de155e337a2b52288f8b4983bf9f0','oo-kiss':'0d9af1b2dd0abb965885afe7587885a9','oo-loud':'29a690360e2eea5ad48221d6cc753ade','oo-stand':'b7846cdacb32d7cd731d15f3ef29c3d7','oo-top':'99ae4a8fada90c83d74d123f2006caf2','pm-print':'1378358d66db730579a4039857e54cfe','rue-new':'76eef9122956eb69cdd7df4037213646','rue-old':'4ba00d82f127f7bf98611404a0f59632','vel-1':'aec85566bde3ad9f9a23169b1a538f13','vel-2':'802c79972d9b9b9448a224af1dc1eb8e','vel-3':'a39adf5be8ebad1a7584f245ad282443','vel-4':'59022cb71d75f0f0ceee1ef53be9706f'}
idmap={v:S+'up/'+k+'.webp' for k,v in A1.items()}
for fn,v in zip(sorted(os.listdir(S+'up2')),IDS2.values()): idmap[v]=S+'up2/'+fn
os.makedirs(SITE+'img',exist_ok=True)
for v,p in idmap.items(): shutil.copy(p,SITE+'img/'+v+'.webp')
FR=None
for f in sorted(os.listdir(S+'root/project')):
    if not f.endswith('.dc.html'): continue
    s=open(S+'root/project/'+f).read()
    helm=re.search(r'<helmet>(.*?)</helmet>',s,re.S).group(1)
    body=re.search(r'</helmet>\n(.*)</x-dc>',s,re.S).group(1)
    FR=json.loads(re.search(r'const FRAMES = (\[.*?\]);',s).group(1))
    body=body.replace('--ps: {{ps}};','--ps: running;')
    body=body.replace('{{rueN}}','<span data-rn>0</span>').replace('{{rueLbl}}','<span data-rl></span>')
    body=re.sub(r'opacity: \{\{b(\d)\}\}"',r'opacity: 0" data-b="\1"',body)
    body=body.replace('<i style="position: absolute; top: 0; bottom: 0; right: 0; width: {{bar}};','<i data-bar style="position: absolute; top: 0; bottom: 0; right: 0; width: 0%;')
    def frs(m):
        return ''.join(f'<img data-fi="{i}" alt="" src="{u}" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: 0">' for i,u in enumerate(FR))
    body=re.sub(r'<sc-for list="\{\{fr\}\}".*?</sc-for>',frs,body,flags=re.S)
    assert '{{' not in body, (f,re.findall(r'\{\{[^}]*\}\}',body)[:3])
    html=f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8">{helm}</head><body>{body}
<script>
window.setT=function(t){{
 document.getAnimations().forEach(a=>{{a.pause();a.currentTime=t;}});
 var rt=t%12000,n=0;for(var i=0;i<12;i++){{var s=1500+400*i;if(rt>=s&&rt<s+8400)n++;}}
 document.querySelectorAll('[data-rn]').forEach(e=>e.textContent=n);
 document.querySelectorAll('[data-rl]').forEach(e=>e.textContent=n===0?'שעת הדמדומים':n===1?'משפחה אחת חזרה הביתה':'משפחות חזרו הביתה');
 var f=Math.min(29,Math.floor((t%7500)/200));
 document.querySelectorAll('[data-fi]').forEach(e=>e.style.opacity=(+e.dataset.fi===f)?1:0);
 document.querySelectorAll('[data-b]').forEach(e=>e.style.opacity=(+e.dataset.b===(f<10?0:f<20?1:2))?1:0);
 document.querySelectorAll('[data-bar]').forEach(e=>e.style.width=Math.round(f/29*100)+'%');
}};
</script></body></html>'''
    html=re.sub(r'/_blob/([0-9a-f]{32})',r'img/\1.webp',html)
    open(SITE+f.replace('.dc.html','.html'),'w').write(html)
    print(f)
