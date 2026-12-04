// 2026-12-04 22:00 REMINDER FOR TOMORROW (Forgot it Friday) — "'Dad! Everyone's in blue... and I'm in my tutu?!'"
// look: kinetic type + phone with a look3 cast; NEW sunny frosty SATURDAY-MORNING football pitch (pitchDay3: low sun, bare trees, red FC clubhouse,
//       parents' sideline with steaming coffee, corner flags, bulging net) — after the 20:00 night 3D town; mood = frost blue + grass green + tutu pink
// craft ladder: pitchDay3(), treeBare3(), goal3d() (net bulge), ballK(), kitBag3() (muddy holdall + stink), hairdryer3(), sm o.tutu
const EMA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'puffs',hairc:'#2a1a12',tiec:'#ff5c9e',col:'#c68a5c',lashes:1},o));
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'curl',hairc:'#3b2a1a',col:'#8d5a3b',beard:1,beardc:'rgba(40,25,15,.95)'},o));
const MUM=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'long',hairc:'#d9a441',col:'#f3c6a8',lashes:1,jumper:'#7a3fd0'},o));
const P1=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'afro',hairc:'#1d1410',col:'#6b4430',tee:'#2f7de1',num:4},o));
const P2=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bob',hairc:'#f1d27a',col:'#f6d3b8',tee:'#2f7de1',num:9,lashes:1},o));
const P3=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'spiky',hairc:'#7a4a22',col:'#f3c6a8',tee:'#2f7de1',num:2},o));
function shirt3(x,y,s,t,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);const c=o.col||'#2f7de1';X.fillStyle=c;X.strokeStyle='#151515';X.lineWidth=7;X.lineJoin='round';
 X.beginPath();X.moveTo(-60,-80);X.lineTo(-120,-40);X.lineTo(-95,0);X.lineTo(-70,-15);X.lineTo(-70,90);X.lineTo(70,90);X.lineTo(70,-15);X.lineTo(95,0);X.lineTo(120,-40);X.lineTo(60,-80);X.quadraticCurveTo(0,-50,-60,-80);X.fill();X.stroke();
 txt(String(o.num||7),0,20,70,'#fff',7);
 if(o.wet){X.fillStyle='rgba(140,200,255,.95)';for(let k=0;k<5;k++){const ph=(t*1.6+k/5)%1;X.beginPath();X.ellipse(-50+k*25,95+ph*260,6,10,0,0,7);X.fill()}X.fillStyle='rgba(0,30,80,.18)';X.fillRect(-70,40,140,50)}
 if(o.mud){X.fillStyle='#6b4a2a';for(let i=0;i<6;i++){X.beginPath();X.arc(-50+rnd(i)*100,-30+rnd(i+3)*110,8+rnd(i+1)*12,0,7);X.fill()}}
 X.restore()}
function team(t,o={}){const j=Math.sin(t*4);
 P1(250,1690,.62,t,{walk:o.kick?0:t*1.4,armR:60+j*20,armL:-60-j*20,mouth:o.cheer?'grin':'smile',eyes:o.cheer?'happy':null});
 P3(830,1690,.62,t,{flip:1,walk:t*1.3,armR:o.cheer?160:40,armL:o.cheer?-160:-40,mouth:o.cheer?'grin':'o'});
 P2(690,1610,.5,t,{walk:t*1.5,mouth:'smile',flip:1});}
// A: tight on the tutu, pull back to the whole blue team
sh(0,(t,r)=>{const k=eio(C(r/2.6));pitchDay3(t,{frost:1,cx:lerp(560,540,k),cy:lerp(1420,1230,k),z:lerp(2.0,1.22,k),amp:.4});
 team(t);ballK(330+Math.sin(t*2)*30,1740,.7,t*3);
 EMA(540,1780,.84,t,{tee:'#ff8fc8',num:'',tutu:1,armL:lerp(40,150,(Math.sin(t*3)+1)/2),bendL:-30,armR:40,mouth:r<3.4?'open':'frown',talk:r<3.4?t:0,brow:'worried',sweat:1,look:[-.3,-.1]});
 label3('Your kid, SATURDAY 09:00 ⚽',C((r-.3)/.3),400);});
// B: frost-blue/green kinetic world: Forgot it Friday chip, the date, the muddy bag slides in
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#14325a',c2:'#3f8a46',words:['FORGOT IT FRIDAY','SATURDAY','09:00','⚽'],glow:'160,230,255',gy:1000});
 cam(540,lerp(980,940,eo(r/3.4)),lerp(1.06,1.0,eo(r/3.4)),t,.3,lerp(-1,1,eo(C(r/3.4))));
 X.setTransform(1,0,0,1,0,0);kinWord('FORGOT IT FRIDAY 🏆',540,430,62,r,{col:'#151515',bg:'#ffd23f',rot:-3,maxW:680});
 kinDate(540,720,.9,r-.4,{wd:'SATURDAY',d:'5',m:'DECEMBER'});
 const ent=eo(C((r-1.3)/.5));if(ent>0)kitBag3(lerp(1400,540,ent),1330,.85,{t,open:C((r-2)/.4),mud:C((r-2)/.4),rot:lerp(.4,-.04,ent)});
 X.setTransform(1,0,0,1,0,0);kinWord('STILL MUDDY 🤢',540,1460,84,r-2.6,{col:'#fff',bg:'#7a4a22',rot:-5,maxW:680});
 SHK=(r>2.6&&r<2.85)?8:0;});
// C: LAST SATURDAY 08:50 kitchen: dad hair-drying the dripping kit, Ema in her tutu tapping her foot
sh(T('j1')-.1,(t,r)=>{cam(lerp(500,560,eo(r/3.6)),lerp(1120,1080,eo(r/3.6)),lerp(1.08,1.16,eo(r/3.6)),t,1.0,Math.sin(t*7)*.8);
 kitchenIn3(t,{clock:[8,50]});
 DAD(420,1800,.95,t,{pj:'#4d7fd6',armL:110,bendL:-60,armR:95+Math.sin(t*14)*6,bendR:-50,mouth:'o',eyes:'wide',brow:'worried',sweat:1,look:[.5,-.2],
  holdL:(hx,hy)=>shirt3(hx+150,hy-40,.75,t,{wet:1,rot:.1+Math.sin(t*3)*.05}),
  holdR:(hx,hy)=>hairdryer3(hx-10,hy-40,.8,{t,on:1,rot:-.15+Math.sin(t*14)*.05})});
 EMA(800,1800,.74,t,{flip:1,tee:'#ff8fc8',num:'',tutu:1,armL:-140,bendL:120,armR:140,bendR:-120,mouth:'frown',brow:'angry',lid:.3,legR:Math.max(0,Math.sin(t*10))*-14});
 label3('Last Saturday, 08:50 😩',C((r-.2)/.3),400);
 X.setTransform(1,0,0,1,0,0);kinWord('STILL WET 💦',540,1300,84,r-1.8,{col:'#fff',bg:'#1f6fd0',rot:-4,maxW:680});});
// D: tonight 21:58: mum puts the kit in the machine (it spins), then the chat slides up (step 1: remind DAD)
sh(T('s1')-.1,(t,r)=>{const ph=r>1.7;
 if(!ph){cam(lerp(560,520,eo(r/1.7)),lerp(1120,1080,eo(r/1.7)),lerp(1.04,1.14,eo(r/1.7)),t,.5);kitchenIn3(t,{warm:1,clock:[9,58]});
  washer(720,1720,.72,{t,spin:r>.8,on:r>.8,door:1-C((r-.3)/.4)});
  const f=eio(C(r/.7));if(f<1)shirt3(lerp(470,720,f),lerp(1260,1560,f),lerp(.6,.3,f),t,{mud:1,rot:f*3});
  MUM(380,1800,.92,t,{armR:lerp(140,70,C(r/.7)),bendR:-20,armL:20,mouth:r>.9?'smile':'o',brow:'up',look:[.6,0]});
  label3('You, tonight 21:58 🌙',C(r/.3),400);}
 else{const q=r-1.7;NOFX=1;kinBg(t,{c1:'#14325a',c2:'#1f8a7a',words:['REMIND TOM','07:30','ONE MESSAGE','WHATSAPP'],glow:'140,255,210',gy:1000});
  cam(540,lerp(1000,960,eo(q/3)),lerp(1.04,1.0,eo(q/3)),t,.3);
  const k=eo(C(q/.5));X.save();X.translate(0,(1-k)*900);
  phoneUI(540,1010,1.12,q,{typing:q>2.4&&q<2.9,list:[{a:-1,date:'FRI 4 DEC · 21:58'},{a:.2,me:1,text:"Tomorrow at 7:30, remind Tom: Ema's kit out of the machine, into her bag ⚽",time:'21:58'},{a:2.9,me:0,text:"✅ Got it! I'll remind Tom · Sat 07:30 ⚽",time:'21:58'}]});X.restore();
  steps3(1,C((q-.3)/.3),{labels:['You text Memopai 💬',"Dad's phone pings ⏰",'Done ✅']});}});
// E: SAT 07:30 kitchen: Dad's phone pings, he pulls the clean kit out of the machine and drops it in the bag (step 2)
sh(T('p1')-.1,(t,r)=>{cam(lerp(520,560,eio(C(r/3.4))),lerp(1100,1060,eo(r/3.4)),lerp(1.02,1.14,eio(C(r/3.4))),t,.5);
 kitchenIn3(t,{clock:[7,30]});
 kitBag3(280,1760,.5,{t,name:'EMA'});
 washer(720,1720,.66,{t,door:C((r-.6)/.4)});
 const g=eio(C((r-1.2)/.8));if(g<1&&r>1.0)shirt3(lerp(715,290,g),lerp(1510,1560,g)-Math.sin(g*Math.PI)*380,lerp(.32,.42,g),t,{rot:g*-5});
 DAD(480,1800,.92,t,{pj:'#4d7fd6',armR:lerp(40,110,C((r-.6)/.4)),bendR:-30,armL:r<1?120:20,bendL:-80,mouth:r>2.1?'grin':'o',eyes:r>2.1?'happy':null,brow:'up',look:[.5,-.1],
  holdL:r<1?(hx,hy)=>{rr(hx-30,hy-110,60,104,12,'#151515',0);rr(hx-24,hy-102,48,88,8,'#25d366',0);glow(hx,hy-60,120,'130,240,160',.5)}:null});
 if(r>2.0)sparkles(300,1450,C((r-2.0)/1),12,240,'#ffd23f');
 notif(338,C(r/.3)*(1-C((r-1.4)/.3)),'Memopai',"⏰ 07:30 · From Mum: Ema's kit out of the machine ⚽");
 if(r>1.4)steps3(2,C((r-1.4)/.3),{labels:['You text Memopai 💬',"Dad's phone pings ⏰",'Done ✅']});});
// F: 09:00 same pitch framing as A: Ema in blue #7 kicks, the net bulges, parents cheer (step 3) — loops back to frame 1
sh(T('p2')-.1,(t,r)=>{const k=eio(C(r/3.2));const kick=C((r-.5)/.25),fly=C((r-.75)/.7),net=C((r-1.4)/.6);
 pitchDay3(t,{frost:1,cx:540,cy:lerp(1230,1180,k),z:lerp(1.22,1.3,k),amp:.4,net,cheer:r>1.4});
 team(t,{cheer:r>1.4});
 EMA(540,1780,.84,t,{tee:'#2f7de1',num:7,legR:lerp(0,-75,kick)*(1-C((r-1.1)/.4)),armL:r>1.4?160:-40,armR:r>1.4?-160:40,mouth:r>1.4?'grin':'o',eyes:r>1.4?'happy':null,brow:'up'});
 if(fly<1)ballK(lerp(600,560,fly),lerp(1750,900,fly)-Math.sin(fly*Math.PI)*120,lerp(.75,.32,fly),t*9);else ballK(560,930,.32,0);
 if(r>1.4)confetti(r-1.4,50);
 X.setTransform(1,0,0,1,0,0);kinWord('ALL IN BLUE ✅',540,1260,84,r-1.6,{col:'#08301a',bg:'#25d366',rot:-3,maxW:690});
 steps3(3,C((r-.2)/.3),{labels:['You text Memopai 💬',"Dad's phone pings ⏰",'Done ✅']});});
// G: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean copy of shot A, wide, lower so cover lines (y 440..800) sit above the faces
sh(1000,(t,r)=>{pitchDay3(2,{frost:1,cx:540,cy:1150,z:1.16,amp:0});team(2);ballK(330,1740,.7,1);
 EMA(540,1780,.84,2,{tee:'#ff8fc8',num:'',tutu:1,armL:150,bendL:-30,armR:40,mouth:'open',brow:'worried',sweat:1,look:[-.3,-.1]});});
