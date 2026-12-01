// 2026-12-01 'IN THIS TOWN' trend reel: every time you forget something, your a rain cloud follows you. My dad had eleven. (In this town #2)
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800;
// trend-style ONE-WORD captions, centred, smaller
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
function headXY(c,neck){const p=c.g.position,s=c.g.scale.y;return proj(p.x,p.y+(2.35+neck)*s,p.z)}
function boingTxt(xy,p,sz=74){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,200,880),C(y-90,330,1300));const k=spring(p*1.6);X.scale(.4+.6*k,.4+.6*k);X.rotate(-.12+Math.sin(p*20)*.05);X.globalAlpha=1-C((p-.7)/.3);txt('BOING!',0,0,sz,'#ffd23f',13,'900 ');X.restore()}
function chip(text,y,a,bg='#1faa59',fg='#fff'){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font="900 44px 'Inter Display',Inter,'Noto Color Emoji'";const w=Math.min(720,X.measureText(text).width+70);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=18;rr(540-w/2,y-40,w,80,40,bg,0);X.shadowColor='transparent';txt(text,540,y+2,44,fg,0,'900 ');X.restore()}
function C3(v,a,b){return Math.max(a,Math.min(b,v))}
function walkers(t,list){list.forEach(([c,x,z0,dir,neck,sp])=>{const z=z0+dir*(sp||1.1)*t;P(c,{t,x,z,ry:dir>0?0:PI,walk:t,neck,face:'sleepy:flat',hx:.1})})}
// ladder for the barber (static in the town)
const BENCH=new THREE.Group();TOWN.add(BENCH);BENCH.position.set(6.25,0,-4.6);box(.6,.1,1.6,0x8a5a30,0,.45,0,BENCH);[-.6,.6].forEach(z=>box(.5,.45,.1,0x2c2f36,0,.22,z,BENCH));box(.1,.5,1.6,0x8a5a30,.28,.75,0,BENCH);
const LADDER=new THREE.Group();TOWN.add(LADDER);LADDER.position.set(5.9,0,-5.0);[-.35,.35].forEach(x=>box(.08,1.9,.08,0x8a5a30,x,.95,0,LADDER));for(let i=0;i<4;i++)box(.7,.06,.08,0x8a5a30,0,.35+i*.45,0,LADDER);
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1290);LADDER.visible=false;if(typeof MEGA!=='undefined')MEGA.visible=false;return _b3t(s,o)};
const _b3u=begin3d;begin3d=function(s,o){ow();capMid(1290);LADDER.visible=false;BENCH.visible=false;if(typeof MEGA!=='undefined')MEGA.visible=false;return _b3u(s,o)};
sh(0,(t,r)=>{split3LR(t,tt=>{begin3d('town');townLight(tt,'day',2);P(PAPA,{t:tt,x:OX-5.0,z:2.4,ry:.6,face:'sad:sad'});cloudStack(PAPA,3,tt,{dark:1});cam3(tt,[OX-1.5,2.4,9],[OX-5,2.6,2.4],46,.3)},
 tt=>{begin3d('town');townLight(tt,'day',2);P(LILA,{t:tt,x:OX-5.0,z:2.4,ry:.6,face:'happy:grin',hold:'phone',aR:-1.25});cam3(tt,[OX-1.5,2.4,9],[OX-5,2.2,2.4],46,.3)},{ll:'Sticky notes 😩',lr:'Memopai 😌'})});
