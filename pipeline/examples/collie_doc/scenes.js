// 2026-12-07 10:00 FUN FACT — "Mum! Biscuit's chasing Dad's car... with my football boots again!" (Chaser the border collie learned 1,022 toy names)
// EXPERIMENT: the ANIMAL is the moving action of frame 1 (family collie sprints after Dad's car with the boots) + first CHASE / tracking-shot opener in FUN FACT.
// craft ladder: look3 collie3() (run/sit/lie border collie, carry in mouth) + boots3(); look4doc v11 docToyRoom() + plushToy()
const MUM=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'pixie',hairc:'#2a1a12',col:'#8a5a3c',jumper:'#2f9e8f',lashes:1,seed:3.3},o));
const DADC={hair:'manbun',hairc:'#d9a441',col:'#f1c9a5',jumper:'#e8a33a',beard:1,beardc:'#c08a30',seed:6.2};
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t},DADC,o));
const LEA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'puffs',hairc:'#2a1a12',col:'#8a5a3c',jumper:'#e8483b',lashes:1,seed:8.8},o));
const LAB=['You text Memopai 💬','Sat 8:30: ping ⏰','Boots in the car ✅'];
const GY=1560; // road ground line for car + dog
function street(t){const _pb=pblur;pblur=(px,f)=>f();snowStreet3(t,{});pblur=_pb;}
function fgPave(){const g=X.createLinearGradient(0,1700,0,1920);g.addColorStop(0,'#e9eef4');g.addColorStop(1,'#cfd7e0');X.fillStyle=g;X.fillRect(-800,1720,2800,400);X.fillStyle='#b8c2ce';X.fillRect(-800,1712,2800,14);}
function chip(txt,p,o={}){if(p<=0)return;X.save();X.setTransform(1,0,0,1,0,0);const k=sp(C(p)*1.6,12,.45),y=o.y||392;X.translate(540,y);X.scale(Math.max(0,k),Math.max(0,k));
 X.font="900 46px Inter,'Noto Color Emoji'";const w=Math.min(X.measureText(txt).width+70,740);rr(-w/2,-46,w,92,46,o.bg||'#14203a',6);X.textAlign='center';X.textBaseline='middle';X.fillStyle='#fff';X.fillText(txt,0,4,w-50);X.restore()}
function hookBoots(t){rr(612,1296,56,22,8,'#6a4a3a',5);circ(640,1306,9,'#c9a37a',4);boots3(640,1310,1.25,{t,mud:1,swing:.15});}
const bootsIn=(t)=>(x,y)=>boots3(x+6,y+4,.62,{t,mud:1});
function speedLines(t,x0,y0,a){X.save();X.globalAlpha=a;X.strokeStyle='rgba(255,255,255,.8)';X.lineWidth=6;for(let k=0;k<6;k++){const q=(t*3+k/6)%1;const yy=y0-200+k*60;X.beginPath();X.moveTo(x0-120-q*200,yy);X.lineTo(x0-260-q*200,yy);X.stroke()}X.restore()}
// chase world: car + dog run right; kid points from the foreground pavement, mum runs out behind her
function chase(t,r,o={}){street(t);const v=o.v??95;const cx=o.carX??(780+r*v),dx=o.dogX??(230+r*v);
 pcar(cx,GY,.62,{t,col:'#3d7fd6',col2:'#2a5fa8',spin:o.stop?0:1,driver:{eyes:'happy',mouth:o.stop?'grin':'smile',brow:'up'}});
 if(o.dog!==0){collie3(dx,GY+40,.85,{t,pose:'run',speed:1.15,look:[1,-.2],carry:o.boots!==0?bootsIn(t):null});speedLines(t,dx-60,GY-120,.5);}
 if(o.fg){fgPave();if(o.mum)MUM(560,1800,.86,t,{look:[1,-.2],eyes:'wide',brow:'worried',mouth:'open',armR:110,bendR:-10,armL:150,bendL:40,walk:t*1.3,sweat:1});
  LEA(300,1830,.8,t,{look:[1,-.3],eyes:'wide',brow:'up',mouth:o.talk?'open':'o',talk:o.talk?t:0,armR:lerp(30,95,eo(C(r/.4))),bendR:0,armL:-25,bendL:30,hop:t*1.2});}}
// A: HOOK. tight tracking on the collie + boots, pull out: Dad's car ahead, kid points from the pavement
sh(0,(t,r)=>{const k=eio(C((r-.2)/2.6)),dx=230+r*95;cam(lerp(dx+80,580,k),lerp(1400,1260,k),lerp(1.5,.98,k),t,.5);chase(t,r,{fg:k>.15,talk:r<4.3,mum:r>2.6});});
// B: every Saturday: front door, boots on the mat, YOU shout BOOTS!, Dad strolls past with keys + coffee
sh(T('f1')-.08,(t,r)=>{const k=eo(C(r/3)),dx=lerp(560,1080,C((r-.4)/2.8));cam(lerp(560,600,k),lerp(1180,1140,k),lerp(1.12,1.0,k),t,.4,lerp(-6,0,eo(r/.4)));
 const _pb=pblur;pblur=(px,f)=>f();porch3(t,{frost:1});pblur=_pb;hookBoots(t);
 collie3(860,1720,.7,{t,pose:'sit',look:[-1,0],tilt:Math.sin(t*2)*8});
 MUM(330,1760,.9,t,{look:[1,-.1],eyes:r>.6&&r<1.6?'closed':'open',brow:'angry',mouth:r>.5&&r<1.7?'open':'frown',armR:lerp(40,150,C((r-.4)/.2)),bendR:20,armL:-30,bendL:60,tilt:r>.5&&r<1.7?-6:0});
 DAD(dx,1760,.9,t,{look:[1,0],eyes:'happy',brow:'up',mouth:'smile',walk:t,armR:60,bendR:70,holdR:(x,y)=>{rr(x-20,y-60,40,56,8,'#fff',5);rr(x-20,y-60,40,14,4,'#e8483b',0)},armL:-20,bendL:20});
 if(r>.5&&r<1.9)kinWord('BOOTS!',470,700,120,r-.5,{bg:'#e8483b',col:'#fff',rot:-.06});
 if(r>1.9)label3('You, every Saturday 📢',C((r-1.9)/.3));});
// C: documentary: dark study full of toys, Chaser the collie sits in the spotlight, counter to 1,022 toy names
sh(T('b1')-.08,(t,r)=>{NOFX=0;const k=eio(C(r/4.2));cam(lerp(560,540,k),lerp(820,1180,k),lerp(1.3,1.04,k),t,.3,lerp(5,0,eo(r/.5)));docToyRoom(t,{spot:540});
 collie3(520,1640,1.15,{t,pose:'sit',look:[0,-.4],happy:r>2.2,tilt:r>1.4&&r<2.4?14:0});
 docChip('🐕 Border collie · South Carolina, USA',C((r-.3)/.4),{y:318});
 if(r>1.2)docCounter(540,700,1022,r-1.2,{dur:2.2,label:'TOY NAMES'});});
// D: she fetches the right toy, stamp, then whip home: the boots alone on the mat + score chip
sh(T('b2')-.08,(t,r)=>{const sw=2.0;
 if(r<sw){const k=eo(C(r/1.8));cam(lerp(600,540,k),1180,lerp(1.15,1.05,k),t,.35);docToyRoom(t,{spot:lerp(300,700,k)});
  collie3(lerp(160,620,eo(C(r/1.4))),1640,1.0,{t,pose:'run',speed:1.1,look:[1,0],happy:1,carry:(x,y)=>plushToy(x+10,y+10,.8,3)});
  docPill('1,022 NAMES ✓',540,680,64,r-.6,{bg:'#2bb673',col:'#fff'});}
 else{const q=r-sw,k=eo(C(q/1.3));cam(lerp(700,640,k),lerp(1420,1380,k),lerp(1.6,1.35,k),t,.4,lerp(-8,0,eo(q/.3)));const _pb=pblur;pblur=(px,f)=>f();porch3(t,{frost:1});pblur=_pb;
  hookBoots(t);chip('🐕 CHASER 1,022 · DAD 0 👟',C(q/.3),{y:400});}});
// E: Memopai beat: the exact message + ✅ reply
sh(T('s1')-.1,(t,r)=>{NOFX=1;docBg('#0f4a44','#16675d','#2f9e8f');cam(540,lerp(990,960,eo(r/3)),lerp(.97,1.0,eo(r/3)),t,.3,lerp(2,0,eo(r/1.2)));
 phoneUI(540,1070,1.0,r-.3,{typing:r>3.6&&r<4.2,list:[{a:-1,date:'FRI 4 DEC'},{a:.6,me:1,text:"Every Saturday at 8:30, remind Dad: Lea's football boots ⚽",time:'21:12'},{a:4.2,me:0,text:"✅ Done! Dad gets an invite. Every Sat · 8:30 🔁",time:'21:12'}]});
 steps3(1,C((r-.2)/.3),{labels:LAB});});
// F: Dad taps Accept once; Saturday 8:30 the ping lands on HIS phone, he grabs the boots
sh(T('s2')-.1,(t,r)=>{const k=eio(C(r/3));cam(lerp(520,560,k),lerp(1150,1110,k),lerp(1.2,1.08,k),t,.35);const _pb=pblur;pblur=(px,f)=>f();porch3(t,{frost:1});pblur=_pb;
 const got=r>2.2;if(!got)hookBoots(t);
 collie3(880,1720,.7,{t,pose:'sit',look:[-1,-.3],happy:got,tilt:got?0:12});
 DAD(450,1760,.92,t,{look:got?[1,-.2]:[.4,-.6],eyes:got?'happy':'open',brow:'up',mouth:got?'grin':'o',armR:lerp(95,150,C((r-.2)/.3)),bendR:-30,holdR:got?bootsIn(t):(x,y)=>{rr(x-22,y-70,44,80,10,'#222',5);rr(x-16,y-62,32,60,6,'#5ad1a0',0)},armL:20,bendL:20});
 if(r<1.3)acceptPhone3(740,880,1.0,{p:C((r-.4)/.4),name:'Memopai'});
 notif(338,C((r-1.3)/.3)*(1-C((r-2.6)/.25)),'Memopai',"⏰ Sat 8:30 · Lea's football boots ⚽");
 if(r<1.3||r>2.75)steps3(2,r<1.3?C((r-.1)/.3):C((r-2.75)/.3),{labels:LAB});});
// G: payoff = frame-1 street reversed: car parked, Lea waves the boots, Biscuit asleep on the pavement
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/3));cam(lerp(560,520,k),lerp(1380,1440,k),lerp(.98,1.1,k),t,.3);chase(t,r,{carX:720,stop:1,dog:0});
 LEA(420,GY+10,.62,t,{look:[1,0],eyes:'happy',brow:'up',mouth:'grin',armR:118,bendR:-20,holdR:bootsIn(t),armL:-20,bendL:30,hop:t*1.5});
 fgPave();collie3(330,1735,.9,{t,pose:'lie',zzz:1});
 if(r<1.6)steps3(3,C((r-.1)/.3),{labels:LAB});else chip('🐕 CHASER 1,022 · DAD 1 MESSAGE ✅',C((r-1.6)/.3),{y:400});});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean frame-1 picture, pulled out
sh(1000,(t,r)=>{cam(580,1260,.98,1.1,0);chase(1.1,2.2,{fg:1,talk:1,mum:0,dogX:560,carX:960});});
