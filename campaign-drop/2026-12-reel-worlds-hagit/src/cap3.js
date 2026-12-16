// CAP3=rue|velune|pm  laptop/tablet captures for reel 3 (bare, 5s)
const k=process.env.CAP3;
const C={rue:{url:'/rue/',vp:{w:1440,h:900,dsf:1,mobile:false},y:[0,745]},
 velune:{url:'/velune/',vp:{w:820,h:1180,dsf:1,mobile:true},y:[4956,9825]},
 pm:{url:'/pardon-me/',vp:{w:1440,h:900,dsf:1,mobile:false},y:[0,1620]}}[k];
module.exports={url:C.url,dur:5,bare:true,vp:C.vp,meta:{no:'',name:'',he:'',la:'',slug:k},
 async setup(api){ await api.scroll(C.y[0]); await api.page.clock.runFor(800); },
 async frame(t,{seg,ease,lerp,scroll}){ await scroll(lerp(C.y[0],C.y[1],seg(t,.2,4.6,ease.sine))); }};
