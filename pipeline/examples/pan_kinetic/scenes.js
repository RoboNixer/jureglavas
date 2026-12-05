// 2026-12-05 22:00 REMINDER FOR TOMORROW — "'Mum! Everyone's got a racket... and I've got a frying pan?!'"
// look: kinetic type + phone with a look3 cast; NEW indoor TENNIS CLUB hall (tennisHall3: steel trusses, window strip, banner, scoreboard,
//   green curtain, terracotta court, net, coach) — after the 20:00 night 3D town; mood = teal + terracotta + tennis-ball yellow
// craft ladder: tennisHall3(), racket3(), fryPan3({egg}), tball3()
const LANA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'pigtails',hairc:'#c9471f',tiec:'#d7f04a',col:'#f3c6a8',lashes:1,tee:'#ffffff'},o));
const MUM=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'pixie',hairc:'#c9471f',col:'#f3c6a8',lashes:1,jumper:'#2a9d8f'},o));
const K1=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'afro',hairc:'#1d1410',col:'#6b4430',tee:'#5ad1ff'},o));
const K2=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bob',hairc:'#f1d27a',col:'#f6d3b8',tee:'#ff8fc8',lashes:1},o));
const K3=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'spiky',hairc:'#3b2a1a',col:'#c68a5c',tee:'#ffd23f'},o));
function kids(t,o={}){const j=Math.sin(t*3);const ch=o.cheer;
 K1(230,1700,.6,t,{armR:ch?160+Math.sin(t*9)*15:60+j*8,bendR:ch?-10:-60,armL:ch?-160:-30,mouth:ch?'grin':(o.laugh?'grin':'smile'),eyes:ch||o.laugh?'happy':null,look:[.5,0],
  holdR:(hx,hy)=>racket3(hx,hy,.5,{rot:ch?.3:.15+j*.05,col:'#2f7de1'})});
 K2(850,1700,.6,t,{flip:1,armR:ch?160:60-j*8,bendR:ch?-10:-60,armL:ch?-160+Math.sin(t*9)*15:-30,mouth:ch?'grin':'o',eyes:ch?'happy':null,look:[-.5,0],
  holdR:(hx,hy)=>racket3(hx,hy,.5,{rot:-.15,col:'#e2508a'})});
 K3(700,1590,.46,t,{flip:1,walk:o.walk?t*1.4:0,armR:ch?150:50,bendR:-50,mouth:ch?'grin':'smile',
  holdR:(hx,hy)=>racket3(hx,hy,.4,{rot:-.2,col:'#7bc86c'})});}
// A: tight on the frying pan, pull back to the hall; she swings, CLANG, the ball pings off
sh(0,(t,r)=>{const k=eio(C(r/2.4));tennisHall3(t,{cx:lerp(600,540,k),cy:lerp(1250,1180,k),z:lerp(1.75,1.2,k),amp:.4});
 kids(t,{laugh:r>2.4});
 const sw=C((r-1.8)/.5),back=C((r-1.2)/.6);const ang=r<1.8?lerp(60,150,back):lerp(150,20,eo(sw));
 LANA(540,1790,.86,t,{tee:'#ffffff',armL:40,bendL:-20,armR:ang,bendR:-10,mouth:r<3.6?'open':'frown',talk:r<3.6?t:0,brow:'worried',sweat:1,look:[-.3,-.1],
  holdR:(hx,hy)=>fryPan3(hx,hy,.62,{rot:(ang-90)*Math.PI/180*.6,egg:1,shine:r>2.3&&r<2.7?1-C((r-2.3)/.4):0})});
 const bf=C((r-2.35)/.9);if(r<2.35)tball3(lerp(980,600,C((r-1.4)/.95)),lerp(1150,1150,0)-Math.sin(C((r-1.4)/.95)*Math.PI)*160,.9,t*8);
 else if(bf<1)tball3(lerp(600,1250,bf),lerp(1150,500,bf),lerp(.9,.5,bf),t*12);
 if(r>2.35&&r<2.8){X.setTransform(1,0,0,1,0,0);kinWord('CLANG! 🍳',540,900,96,(r-2.35)*3,{col:'#151515',bg:'#ffd23f',rot:-6,maxW:600})}
 SHK=(r>2.35&&r<2.6)?9:0;
 label3('Your kid, SUNDAY 10:00 🎾',C((r-.3)/.3),400);});
// B: teal kinetic world: SUNDAY chip, date, the racket left by the door
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#163742',c2:'#c86a3f',words:['SUNDAY','10:00','TENNIS','🎾'],glow:'215,240,74',gy:1000});
 cam(540,lerp(980,940,eo(r/4)),lerp(1.06,1.0,eo(r/4)),t,.3,lerp(-1,1,eo(C(r/4))));
 X.setTransform(1,0,0,1,0,0);kinWord('TENNIS 🎾 10:00',540,430,62,r,{col:'#151515',bg:'#d7f04a',rot:-3,maxW:680});
 kinDate(540,720,.9,r-.4,{wd:'SUNDAY',d:'6',m:'DECEMBER'});
 const ent=eo(C((r-1.6)/.5));if(ent>0){X.save();X.translate(0,(1-ent)*700);
  rr(600,960,260,470,14,'#8a5a32',8);rr(625,990,210,420,8,'#a86d3f',0);circ(810,1200,12,'#ffd23f',4);rr(560,1430,340,22,6,'#5a3a22',4);
  racket3(560,1440,.95,{rot:-.18,col:'#2f7de1'});tball3(470,1420,1.1,0);X.restore();}
 X.setTransform(1,0,0,1,0,0);kinWord('LEFT BY THE DOOR 🙄',540,1540,74,r-2.8,{col:'#fff',bg:'#163742',rot:-4,maxW:680});
 SHK=(r>2.8&&r<3.0)?6:0;});
// C: LAST SUNDAY 09:58 kitchen: mum dashes, yanks the frying pan off the hob and hands it over; Lana in tennis whites stares
sh(T('j1')-.1,(t,r)=>{cam(lerp(560,500,eo(r/2.8)),lerp(1120,1090,eo(r/2.8)),lerp(1.06,1.16,eo(r/2.8)),t,1.0,Math.sin(t*7)*.6);
 kitchenIn3(t,{clock:[9,58]});
 const hand=eio(C((r-.6)/.7));
 MUM(lerp(300,430,eo(C(r/.6))),1800,.95,t,{walk:r<.6?t*2:0,armR:lerp(150,80,hand),bendR:-20,armL:40,mouth:'o',eyes:'wide',brow:'worried',sweat:1,look:[.6,-.1],
  holdR:(hx,hy)=>fryPan3(hx,hy,.55,{rot:lerp(-.4,.6,hand),egg:1})});
 LANA(800,1800,.74,t,{flip:1,armL:-30,armR:40,mouth:r>1.3?'frown':'o',brow:r>1.3?'angry':'up',lid:r>1.3?.3:0,look:[-.5,0]});
 label3('Last Sunday, 09:58 😩',C((r-.2)/.3),400);
 X.setTransform(1,0,0,1,0,0);kinWord('GRAB ANYTHING 🍳',540,1300,80,r-1.4,{col:'#fff',bg:'#c9471f',rot:-4,maxW:680});});
// D: tonight 21:58 lounge: mum on the sofa with her phone, then the chat slides up (step 1)
sh(T('s1')-.1,(t,r)=>{const ph=r>1.7;
 if(!ph){cam(lerp(560,520,eo(r/1.7)),lerp(1150,1100,eo(r/1.7)),lerp(1.04,1.16,eo(r/1.7)),t,.5);lounge3(t,{night:1,lampOn:1,tree:0});
  MUM(560,1800,.9,t,{armR:110,bendR:-80,armL:-20,mouth:r>.9?'smile':'o',brow:'up',look:[.3,-.3],
   holdR:(hx,hy)=>{rr(hx-30,hy-110,60,104,12,'#151515',0);rr(hx-24,hy-102,48,88,8,'#25d366',0);glow(hx,hy-60,120,'130,240,160',.5)}});
  label3('You, tonight 21:58 🌙',C(r/.3),400);}
 else{const q=r-1.7;NOFX=1;kinBg(t,{c1:'#163742',c2:'#1f8a7a',words:['EVERY SUNDAY','09:15','ONE MESSAGE','WHATSAPP'],glow:'140,255,210',gy:1000});
  cam(540,lerp(1000,960,eo(q/3)),lerp(1.04,1.0,eo(q/3)),t,.3);
  const k=eo(C(q/.5));X.save();X.translate(0,(1-k)*900);
  phoneUI(540,1010,1.12,q,{typing:q>2.2&&q<2.7,list:[{a:-1,date:'SAT 5 DEC · 21:58'},{a:.2,me:1,text:"Every Sunday at 9:15, remind me: Lana's tennis racket 🎾",time:'21:58'},{a:2.7,me:0,text:"✅ Got it! Every Sunday · 9:15 🔁🎾",time:'21:58'}]});X.restore();
  steps3(1,C((q-.3)/.3),{labels:['You text Memopai 💬','It pings on time ⏰','Done ✅']});}});
// E: SUN 09:15 kitchen: ping, mum grabs the racket from the door, into the bag (step 2)
sh(T('p1')-.1,(t,r)=>{cam(lerp(520,560,eio(C(r/3.4))),lerp(1100,1060,eo(r/3.4)),lerp(1.02,1.14,eio(C(r/3.4))),t,.5);
 kitchenIn3(t,{clock:[9,15]});
 kitBag3(760,1780,.5,{t,name:'LANA'});
 const g=eio(C((r-1.3)/.8));
 MUM(460,1800,.92,t,{armR:lerp(60,140,C((r-.9)/.4))*(1-g*.5),bendR:-30,armL:r<1?120:20,bendL:-80,mouth:r>2.1?'grin':'o',eyes:r>2.1?'happy':null,brow:'up',look:[.5,-.1],
  holdL:r<1?(hx,hy)=>{rr(hx-30,hy-110,60,104,12,'#151515',0);rr(hx-24,hy-102,48,88,8,'#25d366',0);glow(hx,hy-60,120,'130,240,160',.5)}:null,
  holdR:r>.9&&g<1?(hx,hy)=>racket3(hx,hy,.6,{rot:lerp(-.3,1.2,g),col:'#2f7de1'}):null});
 if(g>=1)racket3(800,1640,.5,{rot:.25,col:'#2f7de1'});
 if(r>2.1)sparkles(780,1550,C((r-2.1)/1),12,220,'#d7f04a');
 notif(338,C(r/.3)*(1-C((r-1.4)/.3)),'Memopai',"⏰ 09:15 · Lana's tennis racket 🎾");
 if(r>1.4)steps3(2,C((r-1.4)/.3),{labels:['You text Memopai 💬','It pings on time ⏰','Done ✅']});});
// F: 10:00 same hall framing as A: Lana WITH a racket, the ball whizzes over the net, kids + coach cheer (step 3)
sh(T('p2')-.1,(t,r)=>{const k=eio(C(r/3.2));tennisHall3(t,{cx:540,cy:lerp(1180,1140,k),z:lerp(1.2,1.28,k),amp:.4,cheer:r>1.3});
 kids(t,{cheer:r>1.3});
 const sw=C((r-.8)/.35);const ang=r<.8?lerp(60,150,C(r/.7)):lerp(150,20,eo(sw));
 LANA(540,1790,.86,t,{armL:r>1.3?-160:40,bendL:-20,armR:ang,bendR:-10,mouth:r>1.0?'grin':'o',eyes:r>1.3?'happy':null,brow:'up',
  holdR:(hx,hy)=>racket3(hx,hy,.6,{rot:(ang-90)*Math.PI/180*.6,col:'#ffd23f',swing:sw>0&&sw<1?1:0})});
 const bf=C((r-.95)/.8);if(r<.95)tball3(lerp(980,600,C(r/.95)),1150-Math.sin(C(r/.95)*Math.PI)*160,.9,t*8);else if(bf<1)tball3(lerp(600,520,bf),lerp(1150,1080,bf)-Math.sin(bf*Math.PI)*260,lerp(.9,.35,bf),t*12);
 if(r>1.3)confetti(r-1.3,40);
 X.setTransform(1,0,0,1,0,0);kinWord('RACKET ✅',540,1260,84,r-1.5,{col:'#08301a',bg:'#25d366',rot:-3,maxW:690});
 steps3(3,C((r-.2)/.3),{labels:['You text Memopai 💬','It pings on time ⏰','Done ✅']});});
// G: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean copy of shot A, wide and lower so cover lines (y 440..800) sit above the faces
sh(1000,(t,r)=>{tennisHall3(2,{cx:540,cy:1120,z:1.18,amp:0});kids(2,{laugh:1});
 LANA(540,1790,.86,2,{armL:40,bendL:-20,armR:120,bendR:-10,mouth:'open',brow:'worried',sweat:1,look:[-.3,-.1],holdR:(hx,hy)=>fryPan3(hx,hy,.62,{rot:.3,egg:1})});});
