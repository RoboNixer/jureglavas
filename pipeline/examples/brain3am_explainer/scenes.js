// 2026-12-05 13:00 WHAT IS MEMOPAI — "Can I text it at 3 AM?" ANSWER-IN-FRAME-1 explainer (craft ladder look3: nightRoom3, alarmClock3, cymbals3, clang3, nightcap3)
const YOU={hair:'bob',hairc:'#2b1a12',col:'#c98e64',pj:'#9b7fd9',lashes:1};
const L3=['You text it now 💬','08:00: ping ⏰','You call ✅'];
const BDX=560,BDY=1600,BDS=.8;
const phoneHand=(on)=>(x,y)=>{rr(x-26,y-60,52,100,11,'#1b1b1f',4);rr(x-19,y-51,38,80,6,on?'#25d366':'#3a4a6a',0);if(on)glow(x,y-10,90,'120,255,190',.5)};
// sleeper / sitter drawn inside bed3's local coords
const sleeper=(t,o={})=>()=>{X.save();X.translate(200,-300);X.rotate(-Math.PI/2);sm(0,0,.66,Object.assign({t,eyes:'closed',mouth:'o',noshadow:1,armL:20,armR:20},YOU,o));X.restore()};
const sitter=(t,o={})=>()=>{sm(-150,-175,.6,Object.assign({t,noshadow:1,armL:30,bendL:30,armR:30,bendR:30},YOU,o))};
function brain(x,y,s,t,o={}){brainGuy3(x,y,s,Object.assign({t},o));if(o.cap)nightcap3(x,y-767*s,s*.95,{t})}
function room(t,o={}){nightRoom3(t,o)}
// A: 03:12, YOU asleep; brain pops up on the duvet and clangs; YOU bolts upright
function shotA(t,r,cv){
 if(cv)cam(560,1080,1.06,t,0);else{const k=eio(C(r/2.4));if(r<2.6)cam(lerp(520,600,k),lerp(1020,1090,k),lerp(1.0,1.14,k),t,.03);else{const k2=eio(C((r-2.6)/5));cam(lerp(600,520,k2),lerp(1090,1060,k2),lerp(1.14,1.04,k2),t,.04)}}
 room(t,{clock:'03:12',blink:1});
 const up=cv?1:C((r-.75)/.25);
 bed3(BDX,BDY,BDS,{t,fresh:1,under:up<.5?sleeper(t):sitter(t,{eyes:'wide',brow:'worried',mouth:'open',sweat:1,look:[.7,-.2],armL:60+up*40,bendL:20,armR:50,bendR:30})});
 const pop=cv?1:eo(C((r-.05)/.4)),cl=cv?0:Math.max(0,Math.sin(r*9));
 const bx=780,by=1340+(1-pop)*120,bs=.3;
 if(pop>0){const a1=cv?120:lerp(160,95,cl),a2=cv?60:lerp(20,85,cl);
  brain(bx,by,bs,t,{eyes:'wide',brow:'angry',mouth:'open',talk:(!cv&&r<2.3)?t:null,look:[-.6,.1],armL:a1,bendL:-20,armR:a2,bendR:20,
   holdL:(x,y)=>cymbals3(x,y,.45,{rot:-.9+cl*.5}),holdR:(x,y)=>cymbals3(x,y,.45,{rot:.9-cl*.5})})}
 if(!cv&&r>.1&&r<.75)clang3(bx,1000,(r-.1)/.65);
 if(!cv&&r>1.1&&r<1.8)clang3(bx+20,990,(r-1.1)/.7);
 if(cv)return;
 if(r>2.4&&r<4.4)label3('03:12 · Your brain 🧠',C((r-2.4)/.25)*(1-C((r-4.2)/.2)));
 else if(r>4.4&&r<6.0)qBubble3('Text Memopai at 3 AM? 🌙',C((r-4.4)/.25));
 if(r>6.0)exWord('YES ✓',540,820,170,r-6.0,{col:'#7dffc4',side:'#0b4a36',rot:-5});}
sh(0,(t,r)=>shotA(t,r));
// B: Memo hops onto the duvet with a glow; 'reminder friend in WhatsApp, no new app'
sh(T('q1')-.12,(t,r)=>{const k=eio(C(r/3.5));cam(lerp(600,560,k),lerp(1120,1080,k),lerp(1.18,1.08,k),t,.04);
 room(t,{clock:'03:13',blink:1});
 bed3(BDX,BDY,BDS,{t,fresh:1,under:sitter(t,{eyes:'open',mouth:'smile',look:[.8,-.1],armR:95,bendR:25,holdR:phoneHand(1),armL:30,bendL:40})});
 brain(820,1340,.28,t,{eyes:'tired',lid:.5,mouth:'wavy',look:[-.6,0],armL:30,bendL:20,armR:30,bendR:20,holdR:(x,y)=>cymbals3(x,y+10,.4,{rot:1.4})});
 const mp=C((r-.25)/.6);if(mp>0){memo(640,1330,.36,{t,hop:mp,glow:1,wave:r>1.0});if(mp<1)sparkles(640,1230,mp,10,160)}
 if(r<2.2)label3('Memopai 💬 in WhatsApp',C((r-.35)/.25));
 else exWord('NO NEW APP',540,820,120,r-2.2,{col:'#ffe14d',side:'#6a4a00',rot:-4});});
// C: step 1 — the message at 03:13
sh(T('s1')-.12,(t,r)=>{NOFX=1;cam(560,1060,1.0,t,0);room(t,{clock:'03:13'});X.save();X.setTransform(1,0,0,1,0,0);X.fillStyle='rgba(10,12,30,.45)';X.fillRect(0,0,1080,1920);X.restore();
 const g=eo(C(r/.4));phoneUI(540,1060,lerp(.8,1.0,g),r,{list:[{a:-1,date:'TODAY'},{a:.35,me:1,text:'Remind me at 8 to call the doctor 📞',time:'03:13'},{a:1.5,me:0,text:'✅ Got it! Today · 08:00 ⏰',time:'03:13'}],typing:r>.9&&r<1.5});
 if(r>.05&&r<.6)tapRipple3(820,1560,C((r-.05)/.5));
 steps3(1,C((r-.2)/.3),{labels:L3});});
// D: night melts into morning in the same framing; everyone sleeps; 08:00 ping; YOU sits up and calls
sh(T('s2')-.1,(t,r)=>{const k=eio(C(r/2.7));cam(lerp(540,600,k),lerp(1080,1100,k),lerp(1.04,1.14,k),t,.04);
 const dawn=C((r-.2)/.9),ping=r>1.2;room(t,{dawn,clock:dawn<.5?'03:14':'08:00'});
 bed3(BDX,BDY,BDS,{t,fresh:1,under:ping?sitter(t,{eyes:'open',mouth:r>1.7?'open':'smile',talk:r>1.7?t:null,look:[.6,-.2],armR:150,bendR:-60,holdR:phoneHand(1),armL:30,bendL:40}):sleeper(t)});
 brain(820,1340,.28,t,{eyes:'closed',mouth:'o',cap:1,armL:20,armR:20});
 if(!ping)zzzWords3(860,1050,'zzz',1,t);
 if(r<1.7)notif(338,C((r-1.0)/.3)*(1-C((r-1.6)/.12)),'Memopai','⏰ 08:00 · Call the doctor 📞');
 if(r<1.0)steps3(1,1,{labels:L3});else if(r>1.72)steps3(r<2.1?2:3,1,{labels:L3});
 if(r>1.8&&r<2.6)sparkles(380,980,C((r-1.8)/.8),10,160,'#25d366');});
// E: payoff — frame-1 framing in morning light: brain asleep in its nightcap, YOU on the phone, smiling
sh(T('p1')-.35,(t,r)=>{const k=eio(C(r/2.4));cam(lerp(520,580,k),lerp(1020,1080,k),lerp(1.0,1.12,k),t,.04);
 room(t,{dawn:1,clock:'08:02'});
 bed3(BDX,BDY,BDS,{t,fresh:1,under:sitter(t,{eyes:'happy',mouth:'grin',look:[.6,-.2],armR:150,bendR:-60,holdR:phoneHand(1),armL:30,bendL:40})});
 brain(800,1340,.3,t,{eyes:'closed',mouth:'smile',cap:1,armL:20,armR:20,holdR:(x,y)=>cymbals3(x,y+20,.4,{rot:1.5})});
 zzzWords3(850,1030,'zzz',1,t);
 if(r>.5)label3('Your brain, off duty 😴',C((r-.5)/.25));});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER: clean frame-1 (clang moment, no text)
sh(1000,(t,r)=>shotA(2,0,1));
// STILLS (label-free) for the grid post; push content down for 4:5 crops
const SD=250;
sh(2000,(t,r)=>{cam(560,1080-SD,1.06,3,0);room(3,{clock:'03:12'});bed3(BDX,BDY,BDS,{t:3,fresh:1,under:sitter(3,{eyes:'wide',brow:'worried',mouth:'open',sweat:1,look:[.7,-.2],armL:100,bendL:20,armR:50,bendR:30})});brain(780,1340,.3,3,{eyes:'wide',brow:'angry',mouth:'open',look:[-.6,.1],armL:120,bendL:-20,armR:60,bendR:20,holdL:(x,y)=>cymbals3(x,y,.45,{rot:-.6}),holdR:(x,y)=>cymbals3(x,y,.45,{rot:.6})});clang3(780,1000,.45);});
sh(2001,(t,r)=>{cam(560,1080-SD,1.08,3,0);room(3,{clock:'03:13'});bed3(BDX,BDY,BDS,{t:3,fresh:1,under:sitter(3,{eyes:'open',mouth:'smile',look:[.8,-.1],armR:95,bendR:25,holdR:phoneHand(1),armL:30,bendL:40})});memo(640,1330,.36,{t:3,glow:1,wave:1});brain(820,1340,.28,3,{eyes:'tired',lid:.5,mouth:'wavy',armL:30,armR:30});});
sh(2002,(t,r)=>{cam(580,1080-SD,1.08,3,0);room(3,{dawn:1,clock:'08:02'});bed3(BDX,BDY,BDS,{t:3,fresh:1,under:sitter(3,{eyes:'happy',mouth:'grin',look:[.6,-.2],armR:150,bendR:-60,holdR:phoneHand(1),armL:30,bendL:40})});brain(800,1340,.3,3,{eyes:'closed',mouth:'smile',cap:1,armL:20,armR:20});zzzWords3(850,1030,'zzz',1,3);});
sh(2003,(t,r)=>{cam(560,1080-SD,1.06,3,0);room(3,{clock:'03:12'});bed3(BDX,BDY,BDS,{t:3,fresh:1,under:sleeper(3)});brain(780,1340,.3,3,{eyes:'wide',brow:'angry',mouth:'open',armL:120,bendL:-20,armR:60,bendR:20,holdL:(x,y)=>cymbals3(x,y,.45,{rot:-.6}),holdR:(x,y)=>cymbals3(x,y,.45,{rot:.6})});});
sh(2004,(t,r)=>{cam(560,1080-SD,1.06,3,0);room(3,{clock:'03:20'});bed3(BDX,BDY,BDS,{t:3,fresh:1,under:sleeper(3,{mouth:'smile'})});brain(800,1340,.3,3,{eyes:'closed',mouth:'smile',cap:1,armL:20,armR:20});zzzWords3(850,1030,'zzz',1,3);});
