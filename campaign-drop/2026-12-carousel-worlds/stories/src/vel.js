const sunPt=(h,b)=>{const th=h/2*Math.PI;return [b.x+(200+170*Math.cos(th))*b.w/400, b.y+(200-170*Math.sin(th))*b.w/400];};
let B=null;
module.exports={url:'/velune/',dur:21,
 meta:{no:'No. 25',name:'VELUNE°',he:'בושם הוא לא ריח.<br>הוא מקום.',la:'Un parfum n’est pas une odeur. C’est un lieu.',slug:'velune'},
 async setup(api){ await api.ev(()=>{const s=document.createElement('style');s.textContent='#sun{bottom:78px!important}';document.head.appendChild(s);}); },
 async frame(t,{seg,ease,lerp,ev,finger,scroll,page,box}){
  if(t<9.7) await scroll(t<8.5? lerp(2176,3968,seg(t,.4,8.3,ease.sine)) : lerp(3968,4608,seg(t,8.5,9.6)));
  if(t<9.7) return;
  if(!B) B=await box('#sun');
  let h=0, down=false;
  if(t<12.7) h=2*0+1*seg(t,10.3,12.6,ease.io)*1; else if(t<13.9) h=1; else h=1+seg(t,13.9,16.3,ease.io);
  down=t>=10.2&&t<16.4;
  const [x,y]=sunPt(h,B);
  await finger(x,y,seg(t,9.8,10.1)*(1-seg(t,16.5,16.8)),down);
  if(Math.abs(t-10.2)<1/60){await page.mouse.move(x,y);await page.mouse.down();}
  else if(t>10.2&&t<16.4) await page.mouse.move(x,y);
  else if(Math.abs(t-16.4)<1/60) await page.mouse.up();
 }};
