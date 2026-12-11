let S={};
const Y=7950;
const spotX=(x0,w,sl)=>x0+w/2-sl-300;  // spot centre in the viewport for a given scrollLeft
module.exports={url:'/miel/',dur:21,hookHide:'#vitrine .vt-head',
 meta:{no:'No. 27',name:'MIEL°',he:'רומנטיקה מתחילה מבפנים.',la:'La romance commence à l’intérieur.',slug:'miel'},
 async setup(api){ await api.ev(()=>{const s=document.createElement('style');
   s.textContent='.vt-dock{bottom:74px!important;border-bottom:1px solid #E9CFC0!important;border-radius:26px!important}.vt-dock:not(.on){opacity:0}.vt-bar{bottom:84px!important}';document.head.appendChild(s);});
   await api.scroll(Y); await api.page.clock.runFor(300); },
 async frame(t,{seg,ease,lerp,ev,finger,scroll,page}){
  let sl=null;
  if(t<2.6){const k=seg(t,.8,2.4,ease.sine); sl=lerp(-300,0,k); await finger(lerp(270,90,k),300,seg(t,.5,.8)*(1-seg(t,2.4,2.6)),t>=.8&&t<2.4);}
  else if(t<4.9){const k=seg(t,2.9,4.6,ease.sine); sl=lerp(0,-540,k); await finger(lerp(70,310,k),300,seg(t,2.6,2.9)*(1-seg(t,4.6,4.8)),t>=2.9&&t<4.6);}
  else if(t>=8.2&&t<9.7){const k=seg(t,8.4,9.5,ease.sine); sl=lerp(-540,-300,k); await finger(lerp(90,330,k),300,seg(t,8.2,8.4)*(1-seg(t,9.5,9.7)),t>=8.4&&t<9.5);}
  if(sl!==null){ await ev(sl=>{document.getElementById('vtScroll').scrollLeft=sl},sl); if(t<9.7) {}; }
  // two drags into the bag
  const drags=[[5.0,[-219,8207,142,225],-540],[9.9,[148,8198,126,203],-300]];
  for(const [t0,sp,sl0] of drags){
    if(t<t0-.2||t>t0+3.2) continue;
    const x0=spotX(sp[0],sp[2],sl0), y0=sp[1]+sp[3]*.5-Y, x1=180, y1=640-74-80;
    let x=x0,y=y0;
    if(t>=t0+.25){const k=seg(t,t0+.25,t0+1.9,ease.io); x=lerp(x0,x1,k); y=lerp(y0,y1,k)-Math.sin(k*Math.PI)*60;}
    const down=t>=t0&&t<t0+2.3;
    await finger(x,y,seg(t,t0-.2,t0)*(1-seg(t,t0+2.35,t0+2.6)),down);
    if(Math.abs(t-t0)<1/60){await page.mouse.move(x,y);await page.mouse.down();}
    else if(down) await page.mouse.move(x,y);
    else if(Math.abs(t-(t0+2.3))<1/60) await page.mouse.up();
  }
  if(t>=13.4&&t<14.8) await scroll(lerp(Y,8545,seg(t,13.4,14.6)));
 }};
