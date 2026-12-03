// 2026-12-03 08:00 REMINDER OF THE DAY — "'Dad! Door three of my calendar... it's a teabag?!'"
// look: kinetic type + phone with a look3 cast; warm rose/forest-green lounge (morning lamp), plum night, pink dawn (after yesterday's icy navy driveway)
// NEW cast: YOU = dad (afro, beard, light-tan skin, teal striped pyjamas), EMA (puffs, yellow star pyjamas). craft ladder: feltCal3/teabag3/chocCoin3/lounge3
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'afro',hairc:'#2b1a12',beard:1,beardc:'#2b1a12',col:'#e2b48c',pj:'#2f8f8a',stripe:1},o));
const EMA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'puffs',hairc:'#5a2e16',tiec:'#ff5a7a',col:'#c98e64',pj:'#ffcf3f',lashes:1},o));
// A: tight on the teabag dangling from Ema's hand by pocket 3, pull out to dad frozen with his mug
function loungeA(t,r,o={}){const happy=o.happy;
 lounge3(t,{dawn:happy?1:0,lampOn:1,cal:happy?{fill:24,open:[1,2,3],choc:4,chocP:o.chocP??1,hi:4}:{fill:2,open:[1,2,3],hi:3}});
 EMA(400,1790-(o.jump||0),.78,t,{armR:165,bendR:-10,armL:happy?160:25,mouth:happy?'grin':(r<3.6?'open':'frown'),talk:(!happy&&r<3.6)?t:0,eyes:happy?'happy':null,brow:happy?'up':'worried',look:[.4,-.4],
  holdR:(hx,hy)=>{if(happy)chocCoin3(hx,hy-10,1.1,{rot:Math.sin(t*3)*.3});else teabag3(hx,hy-6,.9,{t})}});
 DAD(715,1790,.9,t,{flip:1,armR:60,bendR:-70,holdR:(hx,hy)=>mug3(hx,hy-10,.7,{t}),mouth:happy?'grin':'wavy',eyes:happy?'happy':'wide',brow:happy?'up':'worried',sweat:happy?0:1,look:[-.5,-.2]});}
sh(0,(t,r)=>{const k=eio(C((r-.5)/2.6));cam(lerp(400,560,k),lerp(1240,1170,k),lerp(1.85,1.12,k),t,.5);
 loungeA(t,r);label3('Your kid, 07:05 🎄',C((r-.4)/.3),400);});
// B: kinetic world: the date, the calendar swings in, pockets 4..24 pulse, 21 POCKETS TO GO
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#123d2c',c2:'#c8283a',words:['ADVENT','DOOR 3','21 TO GO','🍫'],glow:'255,210,140',gy:1000});
 cam(540,lerp(990,950,eo(r/3.2)),lerp(1.06,1.0,eo(r/3.2)),t,.3,lerp(-1,1,eo(C(r/3.2))));
 kinDate(540,600,1.0,r,{wd:'THURSDAY',d:'3',m:'DECEMBER'});
 const ent=eo(C((r-.5)/.6));if(ent>0){X.save();X.translate(0,(1-ent)*-900);feltCal3(540,860,.92,{t,fill:0,open:[1,2,3],hi:4+Math.floor(C((r-1.1)/1.8)*20)});X.restore()}
 X.setTransform(1,0,0,1,0,0);kinWord('21 POCKETS TO GO',540,1310,80,r-1.5,{col:'#fff',bg:'#151515',rot:-4,maxW:690});
 SHK=(r>1.5&&r<1.75)?6:0;});
// C: smug 'I'll fill it tonight 👍' -> NIGHT 21:40: dad asleep on the sofa, remote dangling
sh(T('j1')-.1,(t,r)=>{const ch=r>1.35,q=r-1.35;
 if(!ch){cam(lerp(560,540,eo(r/1.4)),lerp(1150,1110,eo(r/1.4)),lerp(1.12,1.2,eo(r/1.4)),t,.4);lounge3(t,{lampOn:1,cal:{fill:2,open:[1,2,3]}});
  DAD(560,1790,.92,t,{armR:60,bendR:-70,holdR:(hx,hy)=>mug3(hx,hy-10,.7,{t}),armL:150,bendL:-60,mouth:'smirk',lid:.3,brow:'smug',look:[-.3,-.2]});
  const bk=eo(C((r-.1)/.35));if(bk>0){X.save();X.translate(560,720);X.scale(bk,bk);for(const[cx,cy,rad]of[[40,150,22],[90,100,34]])circ(cx,cy,rad,'#fff',7);rr(-250,-90,500,150,75,'#fff',8);txt("I'll fill it tonight 👍",0,0,42,'#151515',0,'900 ');X.restore()}}
 else{cam(lerp(600,640,eo(q/1.6)),lerp(1260,1220,eo(q/1.6)),lerp(1.2,1.34,eo(q/1.6)),t,.3);
  lounge3(t,{night:1,cal:{fill:3,open:[1,2,3],hi:4}});
  psofa(540,1640,.95,'#2f5a6b','#24485a');
  rr(300,1380,200,130,50,'#e9a23b',6);
  X.save();X.translate(890,1500);X.rotate(-Math.PI/2+.06);DAD(0,0,.66,t,{noshadow:1,armL:120,bendL:40,armR:200,bendR:20,legL:-6,legR:8,eyes:'closed',mouth:'o',brow:'sad',
   holdR:(hx,hy)=>{rr(hx-14,hy-6,28,70,10,'#222',4);circ(hx,hy+12,5,'#d33',0)}});X.restore();
  glow(930,830,300,'255,200,120',.3);
  for(let i=0;i<3;i++){const ph=(t*.8+i/3)%1;X.save();X.globalAlpha=1-ph;txt('z',460+ph*120+i*10,1180-ph*220,44+ph*30,'#fff',8,'900 ');X.restore()}
  label3('You, 21:40 😴',C(q/.3),400);}});
// D: the chat (step 1): COPY THIS
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#123d2c',c2:'#1f8a7a',words:['COPY THIS','21:00','EVERY NIGHT','WHATSAPP'],glow:'140,255,210',gy:1000});
 cam(540,lerp(1000,960,eo(r/3)),lerp(1.04,1.0,eo(r/3)),t,.3);
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1010,1.12,q,{typing:q>2.4&&q<2.9,list:[{a:-1,date:'THU 3 DEC · 07:08'},{a:.2,me:1,text:"Every night at 9, remind me: fill Ema's calendar 🍫",time:'07:08'},{a:2.9,me:0,text:'✅ Got it! Every night · 21:00 🔁',time:'07:08'}]});X.restore();
 steps3(1,C((r-.3)/.3),{labels:['Copy this into Memopai 💬','It pings at 21:00 ⏰','Door 4: chocolate ✅']});});
// E: 21:00 night lounge (step 2): ping, dad walks to the calendar and drops a coin into pocket 4
sh(T('p1')-.1,(t,r)=>{const w=eio(C((r-.5)/1.2));cam(lerp(700,560,w),lerp(1120,1000,w),lerp(1.12,1.32,eio(C(r/2.8))),t,.4);
 lounge3(t,{night:1,cal:{fill:r>2.0?4:3,open:[1,2,3],hi:4,glow:1}});
 const [px,py]=feltCalPos(540,500,.95,4);
 const dx=lerp(860,px+150,w),reach=C((r-1.5)/.4);
 DAD(dx,1790,.92,t,{flip:1,walk:w<1?t*2:null,armR:lerp(20,175,reach),bendR:lerp(0,-20,reach),mouth:r>2.0?'grin':'smile',eyes:r>2.1?'happy':null,brow:'up',look:[-.6,-.6],
  holdR:(hx,hy)=>{if(r<1.6)chocCoin3(hx,hy-6,.8);else if(r<2.0){const a=C((r-1.6)/.4);chocCoin3(lerp(hx,px,a),lerp(hy,py-10,a)-Math.sin(a*Math.PI)*160,.85,{rot:a*8})}}});
 if(r>2.0&&r<3.0)sparkles(px,py+20,C((r-2.0)/.8),12,140,'#ffd23f');
 notif(338,C(r/.3)*(1-C((r-1.5)/.3)),'Memopai',"⏰ 21:00 · Fill Ema's calendar 🍫");
 if(r>1.6)steps3(2,C((r-1.6)/.3),{labels:['Copy this into Memopai 💬','It pings at 21:00 ⏰','Door 4: chocolate ✅']});});
// F: next morning, same framing as A: Ema pulls a chocolate coin out of door 4; then the montage: pockets fill night after night
sh(T('p2')-.1,(t,r)=>{const k=eio(C(r/2.2));cam(lerp(470,540,k),lerp(900,1120,k),lerp(1.7,1.12,k),t,.5);
 const j=Math.abs(Math.sin(t*6))*C((r-.9)/.3)*60;
 loungeA(t,r,{happy:1,chocP:C(r/.6),jump:j});
 X.setTransform(1,0,0,1,0,0);kinWord('EVERY NIGHT ✅',540,1270,80,r-1.3,{col:'#08301a',bg:'#25d366',rot:-3,maxW:690});
 steps3(3,C((r-.2)/.3),{labels:['Copy this into Memopai 💬','It pings at 21:00 ⏰','Door 4: chocolate ✅']});});
// G: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean copy of shot A, wide
sh(1000,(t,r)=>{cam(540,1150,1.2,2,0);loungeA(2,1);});
// STILLS for Stories (t>=2000), label-free
sh(2000,(t,r)=>{cam(470,980,1.7,2,0);loungeA(2,1);});
sh(2001,(t,r)=>{cam(540,1120,1.2,2,0);loungeA(2,1,{happy:1,chocP:1});});
sh(2002,(t,r)=>{cam(560,1020,1.3,2,0);lounge3(2,{night:1,cal:{fill:4,open:[1,2,3],hi:4,glow:1}});const [px,py]=feltCalPos(540,500,.95,4);DAD(px+150,1790,.92,2,{flip:1,armR:175,bendR:-20,mouth:'grin',eyes:'happy',brow:'up',look:[-.6,-.6]});notif(338,1,'Memopai',"⏰ 21:00 · Fill Ema's calendar 🍫");});
sh(2003,(t,r)=>{cam(640,1220,1.34,2,0);lounge3(2,{night:1,cal:{fill:3,open:[1,2,3],hi:4}});psofa(540,1640,.95,'#2f5a6b','#24485a');rr(300,1380,200,130,50,'#e9a23b',6);X.save();X.translate(890,1500);X.rotate(-Math.PI/2+.06);DAD(0,0,.66,2,{noshadow:1,armL:120,bendL:40,armR:200,bendR:20,eyes:'closed',mouth:'o',brow:'sad'});X.restore();});
