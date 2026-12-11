let S={};
module.exports={url:'/bol/',dur:20,hookHide:'.carte .hook',
 meta:{no:'No. 09',name:'BOL°',he:'בול מה שבחרת.',la:'Le blanc d’abord. La couleur, c’est vous.',slug:'bol'},
 async setup(api){ await api.scroll(250); await api.page.clock.runFor(200); },
 async frame(t,{seg,ease,lerp,ev,finger,scroll,veil,page}){
  if(t<7.6){
    await scroll(250);
    // three swipes on the bowl: right to left = next
    for(const tt of [1.6,3.8,6.0]){
      if(t>=tt-.5&&t<tt+.45){const k=seg(t,tt-.3,tt+.15,ease.io);
        await finger(lerp(250,110,k),370,seg(t,tt-.5,tt-.3)*(1-seg(t,tt+.25,tt+.45)),t>=tt-.3&&t<tt+.15);}
      if(Math.abs(t-(tt+.1))<1/60) await ev(()=>document.getElementById('cNext').click());
    }
    return;
  }
  if(t<9.0){ const v=t<8.1?seg(t,7.6,8.1):1-seg(t,8.3,8.9); await veil(v,'#F7F5F0'); if(t>=8.1&&t<8.3) await scroll(3230); return; }
  if(t<10.4){ await scroll(lerp(3230,3400,seg(t,9.3,10.3))); return; }
  const taps=[[10.9,0],[12.5,1],[14.1,2],[15.7,3]];
  for(const [tt,i] of taps){
    if(t>=tt-.45&&t<tt+.35){
      if(!S['p'+i]) S['p'+i]=await ev(i=>{const r=document.querySelectorAll('#rows .tick')[i].getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]},i);
      const [x,y]=S['p'+i]; await finger(x,y,seg(t,tt-.45,tt-.25)*(1-seg(t,tt+.15,tt+.35)),t>=tt-.08&&t<tt+.1);
      if(Math.abs(t-tt)<1/60) await page.mouse.click(x,y);
    }
  }
 }};
