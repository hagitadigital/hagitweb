// story for carousel-2 worlds: WORLD=signe|etage|souffle|rosee|encore|chasen
const w=process.env.WORLD;
const M={
 signe:{url:'/signe/',no:'No. 17',name:'SIGNÉ°',he:'יש קינוחים שמוגשים.<br>ויש שנחתמים.',la:'Chaque dessert est signé.',y:[0,1350]},
 etage:{url:'/etage/',no:'No. 12',name:'ÉTAGE°',he:'סיפור אהבה, בשכבות.',la:'A love story, layered.',y:[0,2150]},
 souffle:{url:'/souffle.html',no:'No. 11',name:'SOUFFLÉ°',he:'חמאת גוף מוקצפת,<br>בהשראת פטיסרי.',la:'Whipped, not stirred.',y:[0,1650]},
 rosee:{url:'/rosee/',no:'No. 15',name:'ROSÉE°',he:'טיפוח שנולד בשחר.',la:'Née à l’aube.',y:[0,2450]},
 encore:{url:'/encore/',no:'No. 28',name:'ENCORE°',he:'תכשיט אחד. שנים עלייך.',la:'Encore toi.',y:[0,1650]},
 chasen:{url:'/chasen/',no:'No. 22',name:'CHASEN°',he:'מאצ׳ה לא מזמינים.<br>מרכיבים.',la:'Le matcha ne se commande pas. Il se compose.'},
}[w];
const K=+(process.env.K||1); // scroll scale for 360x640
let S={},Y=0;
const base={dur:16,meta:{no:M.no,name:M.name,he:M.he,la:M.la,slug:w},url:M.url};
if(w==='chasen'){
  module.exports={...base,
    async setup(api){ Y=await api.ev(()=>{const r=document.querySelector('#tgCream').getBoundingClientRect();return Math.round(scrollY+r.top-520)}); if(process.env.Y)Y=+process.env.Y; await api.scroll(Y); await api.page.clock.runFor(1200);},
    async frame(t,{seg,ev,finger,scroll}){
      await scroll(Y);
      const taps=[[3.6,'#rail .chip:nth-child(2)'],[5.9,'#tgCream'],[8.2,'#tgChoco'],[10.5,'#tgHot']];
      for(const [tt,sel] of taps){
        if(t>=tt-.5&&t<tt+.4){
          if(!S[sel]) S[sel]=await ev(s=>{const r=document.querySelector(s).getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]},sel);
          const [x,y]=S[sel]; await finger(x,y,seg(t,tt-.5,tt-.3)*(1-seg(t,tt+.15,tt+.4)),t>=tt-.08&&t<tt+.1);
          if(Math.abs(t-tt)<1/60) await ev(s=>document.querySelector(s).click(),sel);
        }
      }
    }};
} else {
  const [a,b]=M.y.map(v=>v*K);
  module.exports={...base,
    async setup(api){ await api.page.clock.runFor(w==='signe'?3000:0); },
    async frame(t,{seg,ease,lerp,scroll}){ await scroll(lerp(a,b,seg(t,2.4,12.8,ease.sine))); }};
}
