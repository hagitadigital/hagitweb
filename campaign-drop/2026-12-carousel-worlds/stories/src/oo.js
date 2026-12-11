let S={};
module.exports={url:'/one-of-one/',dur:18,hookHide:'.rail-head',
 meta:{no:'No. 08',name:'ONE OF ONE°',he:'חולצה אחת.<br>שמונה מצבי רוח.',la:'My mood. My rules. My shirt.',slug:'one-of-one'},
 async setup(api){
  S=await api.ev(()=>{const sc=document.getElementById('rackScroll'),l0=sc.scrollLeft;
    const c=[...document.querySelectorAll('.rk')].map(b=>{const r=b.getBoundingClientRect();return l0+(r.x+r.width/2-180)});
    const r=sc.getBoundingClientRect();return {l0,c,ry:r.y+r.height*.45}});
  console.log(JSON.stringify(S));
 },
 async frame(t,{seg,ease,lerp,ev,finger,scroll,page}){
  const {l0,c,ry}=S;
  // three swipes along the rail, then a tap on SWEET
  let sl=l0, fx=300, fo=0, down=false;
  const a=l0, m=lerp(l0,c[6],.5), b=c[6], d=c[3];
  if(t<7.2){
    if(t<3.0){const k=seg(t,1.0,2.8,ease.sine);sl=lerp(a,m,k);fx=lerp(300,60,k);fo=seg(t,.7,1.0)*(1-seg(t,2.8,3.0));down=t>=1&&t<2.8;}
    else if(t<5.1){const k=seg(t,3.2,4.9,ease.sine);sl=lerp(m,b,k);fx=lerp(300,60,k);fo=seg(t,3.0,3.2)*(1-seg(t,4.9,5.1));down=t>=3.2&&t<4.9;}
    else {const k=seg(t,5.3,6.4,ease.sine);sl=lerp(b,d,k);fx=lerp(70,70+(b-d),k);fo=seg(t,5.1,5.3)*(1-seg(t,6.4,6.55));down=t>=5.3&&t<6.4;}
    if(t>=6.55){fx=180;fo=seg(t,6.55,6.8);down=t>=6.9&&t<7.1;}
    await ev(([sl])=>{document.getElementById('rackScroll').scrollLeft=sl},[sl]);
    await finger(fx,ry,fo,down);
    if(Math.abs(t-7.0)<1/60) await page.mouse.click(180,ry);
    return;
  }
  if(t<7.4){await finger(180,ry,1-seg(t,7.2,7.4),false);return;}
  // studio, then down to the add button
  if(t>=10.2&&t<=11.3){const y0=S.sy??(S.sy=await ev(()=>scrollY));await scroll(lerp(y0,1170,seg(t,10.2,11.2)));}
  if(t>=11.3){const ay=1670+21-1170;await finger(105,ay,seg(t,11.3,11.5)*(1-seg(t,12.0,12.2)),t>=11.7&&t<11.9);
    if(Math.abs(t-11.8)<1/60) await page.mouse.click(105,ay);}
 }};
