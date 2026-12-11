let S={};
const BERRY='#8E1B3F';
module.exports={url:'/pardon-me/',dur:21.5,hookHide:'#peek .s-top',
 meta:{no:'No. 29',name:'PARDON ME°',he:'מנומס מבחוץ.<br>לא מתנצל מבפנים.',la:'I’m Not Sorry.',slug:'pardon-me'},
 async frame(t,{seg,ease,lerp,ev,finger,scroll,veil,page}){
  if(t<5.9){ await scroll(lerp(0,1152,seg(t,1.0,5.4,ease.sine))); }
  if(t>=5.4&&t<6.6){ const v=t<5.9?seg(t,5.4,5.9):1-seg(t,6.0,6.5); await veil(v,BERRY); if(t>=5.9&&t<6.0) await scroll(5732); }
  if(t>=6.8&&t<8.4){ // swipe across "Tear here"
    const y=6052-5732, k=seg(t,7.3,7.8,ease.io), x=lerp(130,250,k);
    await finger(x,y,seg(t,6.8,7.1)*(1-seg(t,7.9,8.2)),t>=7.3&&t<7.8);
    if(Math.abs(t-7.3)<1/60){await page.mouse.move(x,y);await page.mouse.down();}
    else if(t>7.3&&t<7.8) await page.mouse.move(x,y);
    else if(Math.abs(t-7.8)<1/60) await page.mouse.up();
  }
  if(t>=10.0&&t<11.2){ const v=t<10.5?seg(t,10.0,10.5):1-seg(t,10.6,11.1); await veil(v,BERRY); if(t>=10.5&&t<10.6) await scroll(6940); }
  const ads=[11.8,14.4,17.0];
  for(let i=0;i<3;i++){const tt=ads[i];
    if(i>0&&t>=tt-2.2&&t<tt-.9){
      if(S['y'+i]===undefined){ S['y'+i]=await ev(i=>scrollY,0); S['ty'+i]=await ev(i=>{const r=document.querySelectorAll('.cc--ad .ad')[i].getBoundingClientRect();return scrollY+r.top+r.height/2-340},i); }
      await scroll(lerp(S['y'+i],S['ty'+i],seg(t,tt-2.2,tt-1.0)));
    }
    if(t>=tt-.5&&t<tt+.4){
      const [x,y]=await ev(i=>{const r=document.querySelectorAll('.cc--ad .ad')[i].getBoundingClientRect();return [r.x+r.width/2,r.y+r.height*.55]},i);
      await finger(x,y,seg(t,tt-.5,tt-.3)*(1-seg(t,tt+.15,tt+.4)),t>=tt-.08&&t<tt+.1);
      if(Math.abs(t-tt)<1/60) await ev(i=>document.querySelectorAll('.cc--ad .ad')[i].click(),i);
    }
  }
 }};
