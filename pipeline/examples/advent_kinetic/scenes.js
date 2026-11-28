// 2026-11-28 22:00 REMINDER FOR TOMORROW — "'Dad! It's nearly Christmas... and we've lit ONE candle!'" (Tomorrow's the first Advent Sunday.)
// look: kinetic type + phone (Coat structure: look3 kid's line -> kinetic slams -> phone hero -> payoff), NEW candle-lit plum / pine palette
// craft ladder: adventWreath3() (4 candles, burn heights, flicker, price tags, number badges), matchStrike3()
const SK='#f6d5bd';
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,col:SK,hair:'spike',hairc:'#c8642a',beard:1,beardc:'rgba(181,86,42,.95)',jumper:'#2e6b4f'},o));
const KID=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,col:SK,hair:'mop',hairc:'#c8642a',jumper:'#f2b632'},o));
function dimRoom(a){X.save();X.setTransform(1,0,0,1,0,0);const g=X.createRadialGradient(540,1250,200,540,1100,1200);g.addColorStop(0,`rgba(40,14,30,${a*.3})`);g.addColorStop(1,`rgba(20,6,24,${a})`);X.fillStyle=g;X.fillRect(0,0,1080,1920);X.restore()}
function room(t,o={}){proom(t,{win:780,plant:0,lamp:o.lamp??0,night:1,frame:[250,520],wall:'#8e5a6e',wall2:'#6e4256',floor:'#7a4a32',floor2:'#5a3322',curtain:'#7a1f3a',curtain2:'#5a1229'});
 strlights(t,300,4,70);xtree(170,1520,.95,t);if(o.snow!==0)psnow&&psnow(t,.6,30);dimRoom(o.dim??.55)}
// A: Dec 20 evening: camera starts tight on the wreath (1 stub lit, 3 untouched with price tags), pulls out to your kid pointing + you with a mug
sh(0,(t,r)=>{const k=eo(C(r/1.6));room(t);cam(560,lerp(1250,1000,k),lerp(2.0,1.0,k),t,.5);

 const pt=C((r-.2)/.4);KID(330,1660,.64,t,{armR:lerp(20,100,eo(pt)),bendR:-10,armL:-20,mouth:r<2.9?'open':'frown',talk:r<2.9?t:0,brow:'angry',look:[.4,.2],hop:0});
 DAD(790,1650,.8,t,{armR:140,bendR:-70,mouth:'o',brow:'worried',sweat:r>1.2?1:0,look:[-.4,.3],holdR:(hx,hy)=>{rr(hx-28,hy-64,56,64,10,'#ffffff',6);txt('🎄',hx,hy-32,30,'#000',0)}});
 rtable(560,1610,1.3,{flowers:0});adventWreath3(560,1400,1.12,{t,h:[.5,1,1,1],lit:[1,0,0,0],tags:[0,1,1,1]});label3('You, Dec 20 😬',C((r-.3)/.3),400);});
// B: plum kinetic world: the wreath alone, numbers 1-4 pop over the candles, 4 SUNDAYS / 4 CANDLES / YOU: 1
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#2a0a2e',c2:'#8a1f52',words:['4 SUNDAYS','4 CANDLES','YOU: 1'],glow:'255,170,110',gy:1150});
 cam(540,lerp(1080,1000,eo(r/3.3)),lerp(.94,1.06,eo(r/3.3)),t,.4,lerp(-3,2,eo(r/3.3)));
 adventWreath3(540,1330,1.45,{t,h:[.5,1,1,1],lit:[1,0,0,0],tags:[0,0,0,0],num:C((r-.2)/1.3)*4});
 kinWord('4 SUNDAYS',540,450,104,r-.05,{from:'left',col:'#fff',rot:-3});
 kinWord('4 CANDLES',540,590,104,r-.75,{from:'right',col:'#ffd23f',rot:2});
 kinWord('YOU LIT: 1 🫠',540,740,84,r-2.1,{col:'#2a0a2e',bg:'#ffffff',rot:-2});});
// C: extreme close-up: crane past the stub to three brand-new candles with swinging €2.99 tags (stand-alone joke)
sh(T('j1')-.1,(t,r)=>{const k=eio(C(r/2.2));room(t,{dim:.6});cam(lerp(470,720,k),lerp(1230,1260,k),lerp(2.3,1.8,k),t,.4,lerp(-4,0,k));
 rtable(560,1610,1.3,{flowers:0});adventWreath3(560,1400,1.12,{t,h:[.5,1,1,1],lit:[1,0,0,0],tags:[0,1,1,1]});
 X.save();X.setTransform(1,0,0,1,0,0);kinWord('STILL GOT',540,440,92,r-.9,{col:'#fff',rot:-3});kinWord('THE PRICE TAG 🏷️',540,575,84,r-1.15,{col:'#2a0a2e',bg:'#ffd23f',rot:2,maxW:680});X.restore();});
// D: pine-green kinetic world: tonight's date page, TOMORROW = ADVENT 1, then the phone = hero (copy this)
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#04261a',c2:'#1f7a4c',words:['TOMORROW','1ST ADVENT','COPY THIS'],glow:'150,255,190',gy:950});
 cam(540,lerp(1000,960,eo(r/3)),lerp(1.05,1.0,eo(r/3)),t,.3);
 const out=C((r-1.2)/.4);
 if(out<1){X.save();X.globalAlpha=1-out;X.translate(0,-out*500);kinDate(540,860,1.0,r,{wd:'SATURDAY',d:'28',m:'NOVEMBER',head:'#7b2d8e'});
  kinWord('TOMORROW: ADVENT 1 🎄',540,1330,78,r-.6,{col:'#04261a',bg:'#ffd23f',rot:-2,maxW:700});X.restore()}
 if(r>1.2){const k=eo(C((r-1.2)/.5));X.save();X.translate(0,(1-k)*900);
  phoneUI(540,960,1.16,r-1.3,{typing:r>2.4&&r<2.9,list:[{a:-1,date:'SAT 28 NOV · 21:58'},{a:.3,me:1,text:'Every Sunday at 5pm, remind me to light the next Advent candle 🎄',time:'21:58'},{a:1.2,me:0,text:'✅ Got it! Every Sunday at 17:00 🎄 First one: tomorrow',time:'21:58'}]});X.restore()}});
// E: the four Sundays: 17:00 ping, you strike a match, the next candle lights; date chip flips; camera orbits slowly round the table
sh(T('p1')-.1,(t,r)=>{const D=T('k2')-T('p1'),st=Math.min(3,Math.floor(C(r/D)*4)),ph=(C(r/D)*4)%1;
 room(t,{dim:lerp(.55,.3,st/3)});cam(lerp(500,600,eio(r/D)),lerp(1050,1010,eio(r/D)),lerp(1.15,1.05,eio(r/D)),t,.4,lerp(2,-2,eio(r/D)));
const lit=[0,1,2,3].map(i=>i<st||(i==st&&ph>.55)?1:0),H=[0,1,2,3].map(i=>i<st?1-(st-i)*.22:1);
 
 const reach=Math.sin(C((ph-.15)/.6)*Math.PI);
 DAD(lerp(790,740,reach),1650,.8,t,{armL:lerp(20,70,reach),bendL:-20,mouth:'smile',brow:'up',look:[-.5,.4],holdL:(hx,hy)=>{if(reach>.05)matchStrike3(hx,hy,1,{t,lit:ph>.25&&ph<.9})}});
 KID(330,1660-Math.abs(Math.sin(ph*Math.PI))*(ph>.55?40:0),.64,t,{armL:ph>.55?150:30,armR:ph>.55?150:30,mouth:ph>.55?'grin':'smile',eyes:ph>.55?'happy':null,brow:'up'});
 rtable(560,1610,1.3,{flowers:0});
 adventWreath3(560,1400,1.12,{t,h:H,lit,tags:[0,0,0,0]});const dates=['SUN 29 NOV','SUN 6 DEC','SUN 13 DEC','SUN 20 DEC'];
 if(st==0)notif(338,C(r/.3)*(1-C((r-1.2)/.3)),'Memopai','⏰ 17:00 · Light the next Advent candle 🎄');
 else{X.save();X.setTransform(1,0,0,1,0,0);kinWord(dates[st]+' · 17:00',540,430,70,ph*4,{col:'#fff',bg:'#7b2d8e',rot:-2,maxW:620});X.restore()}});
// F: payoff = frame 1 reversed: Dec 20, all four burning, your kid jumps into your arms
sh(T('k2')-.1,(t,r)=>{const k=eo(C(r/1.4));room(t,{dim:.25});cam(560,lerp(1060,980,k),lerp(1.15,1.0,k),t,.5);

 const j=Math.abs(Math.sin(r*6))*(r<1.2?50:0);KID(340,1660-j,.64,t,{armL:150,armR:150,mouth:'open',talk:r<1.2?t:0,eyes:'happy',brow:'up'});
 DAD(790,1650,.8,t,{armL:60,armR:60,mouth:'grin',eyes:'happy',brow:'up'});
 rtable(560,1610,1.3,{flowers:0});adventWreath3(560,1400,1.12,{t,h:[.35,.55,.75,.95],lit:[1,1,1,1],tags:[0,0,0,0]});sparkles(560,1250,C(r/1.2),14,300);label3('You, Dec 20 😌',C((r-.1)/.3),400);});
// G: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): frame 1 composition, characters low (cover lines sit at y 440..800)
sh(1000,(t,r)=>{room(2);cam(560,860,.95,2,0);
 KID(330,1660,.64,2,{armR:100,bendR:-10,armL:-20,mouth:'open',brow:'angry',look:[.4,.2]});DAD(790,1650,.8,2,{armR:140,bendR:-70,mouth:'o',brow:'worried',sweat:1,look:[-.4,.3],holdR:(hx,hy)=>{rr(hx-28,hy-64,56,64,10,'#ffffff',6)}});
 rtable(560,1610,1.3,{flowers:0});adventWreath3(560,1400,1.12,{t:2,h:[.5,1,1,1],lit:[1,0,0,0],tags:[0,1,1,1]});});
