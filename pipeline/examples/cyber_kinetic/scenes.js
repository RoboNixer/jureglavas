// 2026-11-30 08:00 REMINDER OF THE DAY — "'Mum! The headphones are half price... only today!' (Monday. Cyber Monday ends at midnight.)"
// look: kinetic type + phone with a look3 cast; NEW car-interior school-run set (dashboard cam looking back), steel-blue morning + cyber purple -> night teal
// craft ladder: sm hair 'pixie', carInside3()/carFront3()/carDash3()/seatbelt3(), headphones3(), shopLaptop3()
const KID=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'spike',hairc:'#1d1410',col:'#f1c9a5',jumper:'#e53935'},o));
const MUM=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'pixie',hairc:'#5a2f1c',col:'#b97a52',lashes:1,jumper:'#e0a526'},o));
function dealTab(w,h){X.fillStyle='#2a0f5a';X.fillRect(-w/2,-h/2,w,h);headphones3(-60,10,.6,{col:'#ff4f8b'});txt('-50%',80,-20,54,'#ffd23f',0,'900 ');txt('TODAY ONLY',80,36,24,'#fff',0,'800 ');}
function car(t,r,o={}){carInside3(t,o);
 const ko=o.kid||{};KID(ko.kx||720,1430,.6,t,Object.assign({armL:120,bendL:-70,armR:30,holdL:(hx,hy)=>tablet3(hx,hy-60,.62,{rot:-.08,fn:dealTab}),mouth:'smile',look:[-.3,0]},o.kid||{}));
 if(!ko.kx)seatbelt3(640,1010,790,1240,.6);
 rr(560,1170,420,900,110,'#252a36',10);rr(600,1200,340,40,20,'rgba(255,255,255,.06)',0);
 carFront3(t,o);MUM(360,1985,.95,t,Object.assign({look:[.2,-.1],mouth:'smile',armL:40,armR:40,bendL:-75,bendR:-75},o.mum||{}));
 seatbelt3(210,1290,500,1700,1);carDash3(t,o);}
// A: tight on the kid in the back seat holding up the deal, pull out to reveal you driving (kid ON SCREEN + close in frame 1)
sh(0,(t,r)=>{cam(lerp(700,560,eio(C(r/2.6))),lerp(900,1060,eio(C(r/2.6))),lerp(1.9,1.0,eio(C(r/2.6))),t,.6);
 car(t,r,{kid:{armR:lerp(30,150,eo(C(r/.4))),bendR:-20,mouth:r<2.9?'open':'grin',talk:r<2.9?t:0,brow:'up',look:[-.5,-.1]},mum:{look:[.1,-.2],mouth:'o',brow:'up'}});
 label3('Your kid, Monday 8:10 🎧',C((r-.2)/.3),400);});
// B: wide, camera drifts across the cabin; CYBER MONDAY / ENDS MIDNIGHT slam in
sh(T('h2')-.1,(t,r)=>{cam(lerp(500,600,eio(C(r/4))),lerp(1060,1000,eo(r/4)),lerp(1.0,1.08,eo(C(r/4))),t,.6,lerp(-1.5,1,eo(C(r/4))));
 car(t,r,{kid:{armR:lerp(150,60,eo(C(r/.6))),mouth:'smile',look:[-.6,0],tilt:Math.sin(t*3)*3},mum:{look:[.1,-.2],mouth:r>2.5?'smile':'o',brow:'up'}});
 X.setTransform(1,0,0,1,0,0);
 kinWord('CYBER MONDAY 🛒',540,520,92,r-.55,{from:'left',col:'#fff',bg:'#7b2ff7',rot:-3,maxW:660});
 kinWord('ENDS MIDNIGHT ⏳',540,660,84,r-2.3,{col:'#151515',bg:'#ffd23f',rot:2,maxW:640});});
// C: 'I'll remember 👍' thought bubble grows... the car pulls up at the school gate, kid hops out waving, the bubble POPs
sh(T('j1')-.1,(t,r)=>{const park=C((r-1.4)/.6);cam(lerp(420,470,eo(r/3.4)),lerp(1060,1080,eo(r/3.4)),lerp(1.15,1.25,eo(r/3.4)),t,.5);
 const out=C((r-1.9)/.7);
 car(t,r,{speed:lerp(160,0,eo(park)),school:park>.5,kid:{kx:lerp(720,1150,eio(out)),armR:lerp(40,160,C((r-2)/.3)),bendR:-10,mouth:'grin',eyes:r>2.2?'happy':null,flip:1,walk:out>0&&out<1?t:null},mum:{look:[.4,-.4],mouth:r>2.6?'o':'smirk',lid:r<2.6?.3:0,brow:r>2.6?'worried':'smug',sweat:r>2.8}});
 // kid leaves: cover the back seat area where he was (fade him by drawing seat over)
 const pop=C((r-2.55)/.25),bk=r<2.55?eo(C((r-.2)/.5)):0;
 if(bk>0){X.save();X.translate(560,640);X.scale(bk*(1+Math.sin(t*4)*.02),bk);for(const[cx,cy,rad]of[[-120,120,26],[-80,70,40]])circ(cx,cy,rad,'#fff',7);rr(-240,-110,480,170,85,'#fff',8);txt("I'll remember 👍",0,-25,50,'#151515',0,'900 ');X.restore();}
 if(pop>0&&pop<1){sparkles(560,620,pop,16,260,'#ffffff');}
 X.setTransform(1,0,0,1,0,0);
 if(r>2.7)kinWord('GONE 🫧',540,540,110,r-2.7,{col:'#fff',bg:'#151515',rot:-4});
});
// D: cyber-purple kinetic world: PARKED chip, then the WhatsApp chat (voice note -> transcript -> ✅)
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#24104f',c2:'#7b2ff7',words:['PARKED','COPY THIS','21:00','MIDNIGHT'],glow:'200,160,255',gy:1000});
 cam(540,lerp(1000,960,eo(r/3)),lerp(1.04,1.0,eo(r/3)),t,.3);
 const out=C((r-1.4)/.4);
 if(out<1){X.save();X.globalAlpha=1-out;X.translate(0,-out*500);kinDate(540,820,1.0,r,{wd:'MONDAY',d:'30',m:'NOVEMBER'});X.setTransform(1,0,0,1,0,-out*500);kinWord('PARKED 🅿️ SAFE',540,1290,84,r-.45,{col:'#24104f',bg:'#ffffff',rot:-3,maxW:640});X.restore()}
 if(r>1.4){const k=eo(C((r-1.4)/.5));X.save();X.translate(0,(1-k)*900);const q=r-1.5;
  phoneUI(540,960,1.16,q,{typing:q>2.2&&q<2.7,list:[{a:-1,date:'MON 30 NOV · 08:12'},{a:0,me:1,voice:1,dur:'0:04',pl:C(q/1),time:'08:12'},{a:.5,me:1,text:'"Tonight at 9, remind me: order the headphones, Cyber Monday ends at midnight 🎧"',time:'08:12'},{a:2.7,me:0,text:'✅ Got it! Today · 21:00 ⏰ Order the headphones 🎧',time:'08:12'}]});X.restore()}});
// E: 21:00, night living room: the ping, you tap ORDER NOW -> ORDERED, kid peeks in pyjamas (push-in + slight crane)
sh(T('p1')-.1,(t,r)=>{cam(lerp(560,520,eio(C(r/3.2))),lerp(1080,1000,eo(r/3.2)),lerp(1.0,1.16,eio(C(r/3.2))),t,.5);
 proom(t,{night:1,win:780,curtain:'#8a4a6a',curtain2:'#6a3450',wall:'#2c4a5a',wall2:'#1f3644'});wclock(420,560,.5,9,0);
 // doorway on the left with the kid peeking
 rr(90,640,200,700,10,'#f6d38a',8);const pk=C((r-2.2)/.5);KID(lerp(40,170,eo(pk)),1560,.62,t,{pj:'#7cc576',jumper:null,mouth:'grin',eyes:'happy',armR:160,bendR:-20,brow:'up'});X.fillStyle='#2c4a5a';X.fillRect(-300,600,390,900);
 psofa(560,1580,1.05,'#3f8f8a','#2f7470');
 MUM(560,1720,.9,t,{pj:'#9a7fd8',jumper:null,armL:110,armR:lerp(110,70,C((r-1.3)/.2)),bendL:-60,bendR:-60,mouth:r>1.6?'grin':'o',eyes:r>1.6?'happy':null,brow:'up',look:[0,.5]});
 shopLaptop3(560,1330,.62,{p:C((r-1.1)/.3),ordered:r>1.5});
 if(r>1.5)sparkles(560,1120,C((r-1.5)/1),14,300,'#ffd23f');
 notif(338,C(r/.3)*(1-C((r-1.15)/.3)),'Memopai','⏰ 21:00 · Order the headphones 🎧');
 X.setTransform(1,0,0,1,0,0);kinWord('3 HOURS TO SPARE ✅',540,470,82,r-1.7,{col:'#08301a',bg:'#25d366',rot:-3,maxW:680});});
// F: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): the kid in the back seat holding up the -50% deal, you driving (low enough for the cover lines at y 440..800)
sh(1000,(t,r)=>{cam(580,900,.95,2,0);car(2,2,{kid:{armR:150,bendR:-20,mouth:'open',brow:'up',look:[-.5,-.1]},mum:{mouth:'o',brow:'up',look:[.1,-.2]}});});
