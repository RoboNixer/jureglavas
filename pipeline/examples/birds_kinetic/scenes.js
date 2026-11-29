// 2026-11-29 08:00 REMINDER OF THE DAY — "'Mum... why are the birds staring at us?' (Winter starts Tuesday. The feeder's empty.)"
// look: kinetic type + phone with look3 cast; NEW reverse-angle opener from OUTSIDE the window (birds' POV), snowy white + robin red palette
// craft ladder: robin3() garden birds (robin/tit/sparrow, back view, moods, hop/flap/peck/tap), feeder3(), gardenOut3() exterior window set, kitchenIn3() kitchen with garden window, sm hair 'pigtails'
const KID=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'pigtails',hairc:'#d0682c',tiec:'#ff4f8b',pj:'#7cc576'},o));
const MUM=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'afro',hairc:'#2a1a14',col:'#9a6440',lashes:1,jumper:'#e07a2e'},o));
const BIRDS=[{x:400,sp:'robin'},{x:520,sp:'tit'},{x:660,sp:'sparrow'},{x:780,sp:'tit'}];
function insideRoom(t,r,o={}){ // what we see through the window from the garden
 X.fillStyle='#e9a35c';X.fillRect(230,520,620,560);X.fillStyle='rgba(255,255,255,.18)';X.fillRect(560,560,200,140);wclock(700,620,.45,9,0);
 X.fillStyle='#b77a45';X.fillRect(560,700,240,10);for(let k=0;k<3;k++)rr(580+k*70,650,44,50,8,['#f2c14e','#9ed0c8','#e8907a'][k],4);
 KID(470,1260,.6,t,o.kid||{});MUM(700,1270,.6,t,o.mum||{});
 X.fillStyle='#6d4426';X.fillRect(230,1000,620,24);}
function sillBirds(t,r,o={}){BIRDS.forEach((b,i)=>robin3(b.x,1090,.62,Object.assign({t,sp:b.sp,back:o.back,peek:o.back&&i==0&&r>.8,hop:null,look:[0,.25],mood:b.sp=='robin'?'mad':'sad'},o.over&&o.over(i)||{})));}
// A: OUTSIDE (birds' POV): row of birds on the sill from behind, staring in at you; camera pushes in through the glass
sh(0,(t,r)=>{cam(lerp(540,560,eo(r/2)),lerp(980,880,eo(r/2)),lerp(.98,1.28,eio(C(r/2.1))),t,.5);gardenOut3(t,{inside:(tt)=>insideRoom(tt,r,{kid:{armR:lerp(20,150,eo(C(r/.5))),bendR:-10,mouth:r<1.9?'open':'o',talk:r<1.9?t:0,brow:'up',look:[0,.2]},mum:{armR:110,bendR:-80,mouth:'o',brow:'worried',sweat:r>1.2,look:[-.1,.3],holdR:(hx,hy)=>mug3?rr(hx-22,hy-44,44,46,8,'#fff',5):0}})});
 feeder3(290,1000,.74,{t,fill:0});
 BIRDS.forEach((b,i)=>robin3(b.x,1090,.62,{t,sp:b.sp,back:1,peek:i==1,hop:i==2&&r>.9&&r<1.25?r:null}));
 label3('Your kid, Sunday 🐦',C(r/.3),400);});
// B: INSIDE reverse shot: the birds stare in through the glass, kid points, you walk in with a coffee and freeze
sh(T('h2')-.1,(t,r)=>{cam(lerp(420,600,eio(C(r/3.2))),lerp(1060,1000,eo(r/4)),lerp(1.18,1.0,eo(C(r/3.4))),t,.5);kitchenIn3(t,{notable:1,clock:[9,0],outside:(tt)=>{feeder3(400,930,.62,{t:tt,fill:0,swing:Math.sin(tt*2.2)*.12});BIRDS.forEach((b,i)=>robin3([300,470,570,660][i],975,.6,{t:tt,sp:b.sp,mood:b.sp=='robin'?'mad':'sad',look:[lerp(-.6,.6,C((r-1.4)/1.2)),.3],hop:i==3&&r>2.6&&r<2.9?r:null}))}});
 KID(320,1850,.84,t,{armR:lerp(30,150,eo(C(r/.4))),bendR:-5,flip:0,mouth:'open',brow:'up',look:[.6,-.3]});
 const wk=C((r-.8)/1.4);
 MUM(lerp(1100,720,eo(wk)),1850,.84,t,{walk:wk>0&&wk<1?t:null,flip:1,armL:120,bendL:-80,holdL:(hx,hy)=>{rr(hx-24,hy-50,48,52,10,'#ffffff',6);},mouth:r>2.4?'o':'smile',brow:r>2.4?'worried':'up',sweat:r>2.7,look:[-.7,-.4]});
 label3('You, Sunday 9:00 😬',C((r-1.8)/.3)*(1-C((r-3.2)/.2)),400);
 X.setTransform(1,0,0,1,0,0);kinWord('EMPTY ALL WEEK 🫠',540,470,82,r-3.35,{col:'#fff',bg:'#d62e2e',rot:-3,maxW:640});});
// C: close-up on the robin through the glass: angry... then disappointed (push-in, lids drop, tap tap)
sh(T('j1')-.1,(t,r)=>{cam(lerp(345,315,eo(r/3)),lerp(930,900,eo(r/3)),lerp(1.9,2.35,eo(r/3)),t,.3);kitchenIn3(t,{notable:1,clock:[9,1],outside:(tt)=>{feeder3(400,930,.62,{t:tt,fill:0});BIRDS.forEach((b,i)=>robin3([300,470,570,660][i],975,.6,{t:tt,sp:b.sp,mood:i==0?(r>1.5?'sad':'mad'):'sad',lid:i==0&&r>1.5?.55:null,look:[0,.35],tap:i==0&&r>.4&&r<1.3?r:null}))}});
 X.setTransform(1,0,0,1,0,0);
 kinWord('NOT ANGRY.',540,1180,96,r-.25,{from:'left',col:'#fff',bg:'#151515',rot:-2});
 kinWord('DISAPPOINTED 😑',540,1320,92,r-1.55,{col:'#151515',bg:'#ffd23f',rot:2,maxW:680});});
// D: icy kinetic world: Tuesday = winter, then the WhatsApp message (the hero)
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#0b3d4a',c2:'#3fa7b5',words:['WINTER','TUESDAY','COPY THIS','09:00'],glow:'190,240,255',gy:1000});
 cam(540,lerp(1000,960,eo(r/3)),lerp(1.04,1.0,eo(r/3)),t,.3);psnow(t,.5,50);
 const out=C((r-1.6)/.4);
 if(out<1){X.save();X.globalAlpha=1-out;X.translate(0,-out*500);kinDate(540,860,1.0,r,{wd:'TUESDAY',d:'1',m:'DECEMBER'});
  X.setTransform(1,0,0,1,0,-out*500);kinWord('WINTER STARTS ❄️',540,1300,84,r-.55,{col:'#0b3d4a',bg:'#ffffff',rot:-3,maxW:640});X.restore()}
 if(r>1.6){const k=eo(C((r-1.6)/.5));X.save();X.translate(0,(1-k)*900);
  phoneUI(540,960,1.16,r-1.7,{typing:r>3.0&&r<3.5,list:[{a:-1,date:'SUN 29 NOV · 09:02'},{a:.3,me:1,text:'Every Sunday at 9, remind me: fill the bird feeder 🐦',time:'09:02'},{a:1.6,me:0,text:'✅ Got it! Every Sunday · 09:00 🔁 Fill the bird feeder 🐦',time:'09:02'}]});X.restore()}});
// E: Sunday 09:00 ping; you walk out into the snow and fill the feeder, the birds flock in (tracking pan + crane)
sh(T('p1')-.1,(t,r)=>{cam(lerp(640,500,eio(C(r/2.4))),lerp(1060,990,eo(r/3)),lerp(1.0,1.1,eo(r/3)),t,.5);gardenOut3(t,{day:1,inside:(tt)=>{X.fillStyle='#e9a35c';X.fillRect(230,520,620,560);wclock(700,620,.45,9,0);KID(420,1260,.6,tt,{armR:lerp(120,160,(Math.sin(tt*9)+1)/2),armL:140,mouth:'grin',eyes:'happy',brow:'up'});X.fillStyle='#6d4426';X.fillRect(230,1000,620,24);}});
 const wk=C((r-.2)/1.3),pour=C((r-1.5)/1.0);
 feeder3(330,1010,.78,{t,fill:pour,pour:r>1.5&&r<2.5?pour:0});
 MUM(lerp(980,520,eo(wk)),1740,.95,t,{puffer:'#2f6fb5',beanie:'#d62e2e',walk:wk>0&&wk<1?t:null,flip:1,armL:wk>=1?lerp(20,150,eo(C((r-1.3)/.3))):20,bendL:-30,holdL:wk>=1?(hx,hy)=>{rr(hx-34,hy-60,68,80,12,'#c99a5a',6);X.fillStyle='#151515';X.font='700 22px Inter';X.textAlign='center';X.fillText('SEED',hx,hy-14)}:null,mouth:'smile',brow:'up'});
 BIRDS.forEach((b,i)=>{const fly=C((r-1.6-i*.15)/.6);const tx=[260,400,640,770][i],ty=[1090,1240,1090,1090][i];
  robin3(lerp(tx+(i%2?400:-400),tx,eo(fly)),lerp(300,ty,eo(fly)),.6,{t,sp:b.sp,mood:'happy',flap:fly<1?t:null,peck:fly>=1?t+i:null,flip:i==1});});
 notif(338,C(r/.3)*(1-C((r-1.2)/.3)),'Memopai','⏰ Sun 09:00 · Fill the bird feeder 🐦');
 X.setTransform(1,0,0,1,0,0);kinWord('EVERY SUNDAY 🔁',540,470,96,r-2.0,{col:'#08301a',bg:'#25d366',rot:-3});});
// F: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): outside, the bird row staring in, family inside (window low so the cover lines sit over the wall)
sh(1000,(t,r)=>{cam(540,760,.86,2,0);gardenOut3(2,{inside:(tt)=>insideRoom(2,2,{kid:{armR:150,bendR:-10,mouth:'open',brow:'up'},mum:{mouth:'o',brow:'worried',sweat:1}})});feeder3(290,1000,.74,{t:2,fill:0});BIRDS.forEach((b,i)=>robin3(b.x,1090,.62,{t:2,sp:b.sp,back:1,peek:i==1}));});
