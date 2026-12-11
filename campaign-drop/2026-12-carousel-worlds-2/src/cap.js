// CAP=world:device  (device d = desktop 1440x762, m = phone 390x848)
const [world,dev]=(process.env.CAP||'signe:m').split(':');
const D=dev==='d';
const VP=D?{w:1440,h:762,dsf:1,mobile:false}:{w:390,h:848,dsf:1,mobile:true};
const SC={ // scroll from -> to, per device
  signe:{url:'/signe/',d:[0,1676],m:[0,1857]},
  etage:{url:'/etage/',d:[0,2200],m:[0,2450]},
  souffle:{url:'/souffle.html',d:[0,2300],m:[0,1950]},
  rosee:{url:'/rosee/',d:[0,2600],m:[0,3000]},
  encore:{url:'/encore/',d:[0,1800],m:[0,2040]},
};
let S={};
const base={dur:11,bare:true,vp:VP,meta:{no:'',name:'',he:'',la:'',slug:world}};
if(world==='chasen'){
  const Y=D?2520:3290;
  module.exports={...base,url:'/chasen/',
    async setup(api){await api.scroll(Y);await api.page.clock.runFor(1200);},
    async frame(t,{seg,ev,finger,scroll}){
      await scroll(Y);
      const taps=[[1.8,'#rail .chip:nth-child(2)'],[4.0,'#tgCream'],[6.0,'#tgChoco'],[8.0,'#tgHot']];
      for(const [tt,sel] of taps){
        if(t>=tt-.5&&t<tt+.4){
          if(!S[sel]) S[sel]=await ev(s=>{const r=document.querySelector(s).getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]},sel);
          const [x,y]=S[sel]; await finger(x,y,seg(t,tt-.5,tt-.3)*(1-seg(t,tt+.15,tt+.4)),t>=tt-.08&&t<tt+.1);
          if(Math.abs(t-tt)<1/60) await ev(s=>document.querySelector(s).click(),sel);
        }
      }
    }};
} else {
  const c=SC[world], [a,b]=c[dev];
  module.exports={...base,url:c.url,
    async setup(api){ await api.page.clock.runFor(world==='signe'?3000:0); },
    async frame(t,{seg,ease,lerp,scroll}){ await scroll(lerp(a,b,seg(t,.6,8.6,ease.sine))); }};
}
