let S={};
const NUIT='#16132E';
module.exports={url:'/rue/',dur:22,hookHide:'.hero h1',
 meta:{no:'No. 07',name:'RUE°',he:'אותה כתובת.<br>סטנדרט אחר.',la:'Same address. Another standard.',slug:'rue'},
 async setup(api){},
 async frame(t,{seg,ease,lerp,ev,finger,scroll,veil,page}){
  if(t<8.3){ await scroll(lerp(0,548,seg(t,.5,7.4,ease.sine))); }
  if(t>=7.9&&t<9.4){ const v=t<8.4?seg(t,7.9,8.4):1-seg(t,8.6,9.2); await veil(v,NUIT); if(t>=8.4&&t<8.6) await scroll(6990); }
  if(t>=9.2&&t<11){ await scroll(lerp(6990,7255,seg(t,9.2,10.8))); }
  const taps=[[11.3,1],[13.0,2],[14.7,3],[16.4,4]];
  for(const [tt,i] of taps){
    if(t>=tt-.45&&t<tt+.35){
      if(!S['p'+i]) S['p'+i]=await ev(i=>{const r=document.querySelectorAll('#fan .w .shade')[i].getBoundingClientRect();return [r.x+r.width*.5,r.y+r.height*.5]},i);
      const [x,y]=S['p'+i]; await finger(x,y,seg(t,tt-.45,tt-.25)*(1-seg(t,tt+.15,tt+.35)),t>=tt-.08&&t<tt+.1);
      if(Math.abs(t-tt)<1/60) await ev(i=>document.querySelectorAll('#fan .w')[i].dispatchEvent(new MouseEvent('click',{bubbles:true})),i);
    }
  }
  if(t>=17.3&&t<19.2){ await scroll(lerp(7255,7560,seg(t,17.3,18.6))); }
 }};
