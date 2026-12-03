// 2026-12-03 13:00 WHAT IS MEMOPAI — "Can it remind me in 10 minutes?" REWIND explainer (craft ladder look3: stairHall3, stairPt3, bathroom3, rubberDuck3, rewindFX3)
const YOU={hair:'bob',hairc:'#7a2e1c',col:'#f1c7a5',jumper:'#e0a526',lashes:1};
const KID={hair:'puffs',tiec:'#ff5a8a',col:'#6b4226',tee:'#5ad1ff'};
const L3=['You voice-note it 🎤','19:40: ping ⏰','Tap off ✅'];
const phoneEar=(x,y)=>{rr(x-17,y-38,34,70,9,'#1b1b1f',4);rr(x-11,y-30,22,52,5,'#3a4a6a',0)};
const phoneHand=(on)=>(x,y)=>{rr(x-26,y-60,52,100,11,'#1b1b1f',4);rr(x-19,y-51,38,80,6,on?'#25d366':'#3a4a6a',0);if(on)glow(x,y-10,90,'120,255,190',.5)};
function grade(c,a){X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='multiply';X.fillStyle=`rgba(${c},${a})`;X.fillRect(0,0,1080,1920);X.restore()}
// mum on the phone at the foot of the stairs (chatty), kid pointing at the duck
function mumCall(t,x,o={}){sm(x,1760,.62,Object.assign({t},YOU,{eyes:'happy',mouth:'grin',talk:t,look:[.3,-.1],tilt:Math.sin(t*1.5)*5,armR:150,bendR:-150,holdR:phoneEar,armL:40+Math.sin(t*2)*15,bendL:60},o))}
function kidPoint(t,x,o={}){sm(x,1720,.48,Object.assign({t},KID,{flip:1,eyes:'wide',brow:'up',mouth:'open',look:[-.7,-.6],armL:150,bendL:5,armR:30,bendR:30},o))}
// A: frame 1 = the duck surfing down the flooded stairs (camera rides with it), pull out: kid points, mum chats on the phone
function shotA(t,r,cv){const u=cv?.5:lerp(.82,.12,eio(C(r/3.4)));const [dx,dy]=stairPt3(u);
 if(cv)cam(600,1180,1.0,t,0);else{const po=eo(C((r-1.3)/1.6)),pu=eio(C((r-4.6)/1.8));
  cam(lerp(lerp(dx-40,600,po),720,pu),lerp(lerp(dy-60,1180,po),1150,pu),lerp(1.75,1.0,po)+pu*.3,t,.06)}
 stairHall3(t,{water:1});
 rubberDuck3(dx+10,dy-26+Math.sin(t*9)*4,.85,{t,rot:.5+Math.sin(t*7)*.08,surf:1});
 const late=!cv&&r>6.2;
 mumCall(t,790,late?{eyes:'wide',brow:'up',mouth:'o',talk:null,sweat:1,look:[-.6,-.4]}:{});
 kidPoint(t,560,{talk:(!cv&&r<2.6)?t:null});
 if(cv)return;
 if(r>2.7&&r<6.2)label3('You, "just 2 min" 📞',C((r-2.7)/.25)*(1-C((r-6.0)/.2)));
 if(r>6.2)stampBig('40 MIN ⏰','#ff5a5a',-6,C((r-6.2)/.25),560)}
sh(0,(t,r)=>shotA(t,r));
// B: REWIND — the water runs back up the stairs into the bathroom, then 40 min earlier: tap on, Memo hops onto the tub; 'Can it do 10 minutes?' -> YES
sh(T('q1')-.12,(t,r)=>{if(r<1.15){const k=eio(C(r/1.15));const [dx,dy]=stairPt3(lerp(.12,.95,k));
   cam(lerp(640,260,k),lerp(1180,700,k),lerp(1.0,1.45,k),t,.05);stairHall3(t,{water:1-k*.9,flow:-1});
   rubberDuck3(dx,dy-18,.62,{t,rot:.5,surf:1});kidPoint(t,560,{eyes:'wide'});mumCall(t,790);
   rewindFX3(1,{t,label:'40 MIN EARLIER'});return}
 const q=r-1.15;cam(lerp(560,540,eo(q/4)),lerp(1150,1110,eo(q/4)),lerp(1.12,1.0,eo(q/4)),t,.05);
 bathroom3(t,{tap:1,level:.3,steam:.5});
 const ex=lerp(980,720,eo(C(q/.7)));
 sm(ex,1800,.6,Object.assign({t},YOU,{walk:q<.7?t:null,flip:1,eyes:'open',mouth:'smile',look:[-.6,.1],armL:q>.7?80:30,bendL:20,armR:40,bendR:60,holdR:phoneHand(0)}));
 const mp=C((q-.8)/.6);if(mp>0){memo(470,1330,.42,{t,hop:mp,glow:1,wave:q>1.6});if(mp<1)sparkles(470,1220,mp,10,160)}
 if(q<3.0)label3('Memopai 💬 in WhatsApp',C((q-.9)/.25));
 else qBubble3('Can it do 10 minutes? 🤔',C((q-3.0)/.25));
 if(r>T('q1')+5.0-T('q1')+.0&&r>5.05)exWord('YES ✓',540,820,170,r-5.05,{col:'#7dffc4',side:'#0b4a36',rot:-5});});
// C: step 1 — WhatsApp: voice note -> ✅ Got it 19:40
sh(T('s1')-.12,(t,r)=>{NOFX=1;cam(540,960,1.0,t,0);bathroom3(t,{tap:1,level:.35,steam:.6});grade('40,60,70',.35);
 const g=eo(C(r/.4));phoneUI(540,1060,lerp(.8,1.0,g),r,{list:[{a:-1,date:'TODAY'},{a:.35,me:1,voice:1,pl:C((r-.4)/1.1),dur:'0:03',time:'19:30'},{a:1.55,me:0,text:'✅ Got it! 19:40 ⏰ Bath off 🛁',time:'19:30'}],typing:r>1.0&&r<1.55});
 if(r>.1&&r<.9)ffinger(lerp(820,780,eo(C((r-.1)/.4))),lerp(1690,1600,eo(C((r-.1)/.4))),1,-.4);
 steps3(1,C((r-.2)/.3),{labels:L3});});
// D: 19:40 — mum mid-call at the stairs, the ping lands, she runs up; then the tap goes off
sh(T('s2')-.1,(t,r)=>{if(r<2.35){const run=eio(C((r-1.1)/1.2));const [mx,my]=stairPt3(lerp(-.05,.55,run));
   cam(lerp(700,lerp(700,mx,.6),run),lerp(1180,lerp(1180,my-80,.7),run),lerp(1.15,1.2,run),t,.06);
   stairHall3(t,{water:0});
   const pinged=r>.5;
   sm(run>0?mx:790,run>0?my+150:1760,.62,Object.assign({t},YOU,{flip:run>0?1:0,walk:run>0&&run<1?t*1.6:null,eyes:pinged?'wide':'happy',brow:pinged?'up':null,mouth:pinged?'o':'grin',talk:pinged?null:t,look:pinged?[.2,.5]:[.3,-.1],
     armR:pinged&&run===0?95:150,bendR:pinged&&run===0?20:-150,holdR:pinged&&run===0?phoneHand(1):phoneEar,armL:40,bendL:60}));
   notif(338,C((r-.25)/.3)*(1-C((r-1.6)/.25)),'Memopai','⏰ 19:40 · Bath off 🛁');
   if(r>.6)steps3(2,C((r-.6)/.3),{labels:L3});return}
 const q=r-2.35;cam(lerp(480,520,eo(q/1.5)),lerp(1180,1150,eo(q/1.5)),lerp(1.3,1.18,eo(q/1.5)),t,.04);
 bathroom3(t,{tap:1-C(q/.25),level:.85,steam:.5});
 sm(420,1800,.62,Object.assign({t},YOU,{eyes:'happy',mouth:'grin',armL:120,bendL:-40,armR:140,bendR:-130,holdR:phoneEar,look:[-.4,.3]}));
 if(q>.2&&q<1)sparkles(330,1180,C((q-.2)/.8),10,160,'#25d366');
 steps3(3,C(q/.3),{labels:L3});});
// E: payoff — frame-1 framing reversed: dry stairs, kid holds the duck up, mum still chatting, thumbs up
sh(T('p1')-.35,(t,r)=>{const k=eio(C(r/2.2));const [dx,dy]=stairPt3(lerp(.82,.12,k));
 cam(lerp(dx-40,600,k),lerp(dy-60,1180,k),lerp(1.6,1.0,k),t,.05);
 stairHall3(t,{water:0,calm:1});
 mumCall(t,790,{armL:155,bendL:-20,eyes:'happy'});
 sm(560,1720,.48,Object.assign({t},KID,{flip:1,eyes:'happy',mouth:'grin',look:[.3,-.3],armL:160,bendL:10,armR:30,bendR:30,holdL:(x,y)=>rubberDuck3(x+10,y-30,.42,{t,happy:1})}));
 if(r>1.4&&r<2.0)sparkles(560,1150,C((r-1.4)/.6),10,160);
 if(r>1.3)label3('You, sorted 😌',C((r-1.3)/.25));});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER: clean frame-1
sh(1000,(t,r)=>shotA(2,0,1));
// STILLS (label-free) for the grid post; push content down ~250 px for 4:5 crops
sh(2000,(t,r)=>{cam(600,1180-250,1.05,3,0);stairHall3(3,{water:1});const [dx,dy]=stairPt3(.5);rubberDuck3(dx+10,dy-18,.62,{t:3,rot:.5,surf:1});mumCall(3,790);kidPoint(3,560);});
sh(2001,(t,r)=>{cam(560,1110-200,1.05,3,0);bathroom3(3,{tap:1,level:.3,steam:.5});sm(720,1800,.6,Object.assign({t:3},YOU,{flip:1,eyes:'happy',mouth:'smile',look:[-.6,.1],armL:80,bendL:20,armR:95,bendR:20,holdR:phoneHand(1)}));memo(470,1330,.42,{t:3,glow:1,wave:1});});
sh(2002,(t,r)=>{cam(700,1150-200,1.1,3,0);stairHall3(3,{water:0});sm(790,1760,.62,Object.assign({t:3},YOU,{eyes:'wide',brow:'up',mouth:'o',look:[.2,.5],armR:95,bendR:20,holdR:phoneHand(1),armL:40,bendL:60}));});
sh(2003,(t,r)=>{cam(600,1180-250,1.05,3,0);stairHall3(3,{water:0,calm:1});mumCall(3,790,{armL:155,bendL:-20});sm(560,1720,.48,Object.assign({t:3},KID,{flip:1,eyes:'happy',mouth:'grin',look:[.3,-.3],armL:160,bendL:10,armR:30,bendR:30,holdL:(x,y)=>rubberDuck3(x+10,y-30,.42,{t:3,happy:1})}));});
sh(2004,(t,r)=>{cam(760,1240,1.75,3,0);stairHall3(3,{water:0});sm(790,1760,.62,Object.assign({t:3},YOU,{eyes:'wide',brow:'up',mouth:'o',look:[.2,.5],armR:95,bendR:20,holdR:phoneHand(1),armL:40,bendL:60}));});
sh(2005,(t,r)=>{cam(660,1270,1.6,3,0);stairHall3(3,{water:0,calm:1});mumCall(3,790,{armL:155,bendL:-20});sm(560,1720,.48,Object.assign({t:3},KID,{flip:1,eyes:'happy',mouth:'grin',look:[.3,-.3],armL:160,bendL:10,armR:30,bendR:30,holdL:(x,y)=>rubberDuck3(x+10,y-30,.42,{t:3,happy:1})}));});
sh(2006,(t,r)=>{const [dx,dy]=stairPt3(.72);cam(dx+230,dy+190,1.2,3,0);stairHall3(3,{water:1});rubberDuck3(dx+10,dy-26,.85,{t:3,rot:.5,surf:1});mumCall(3,790);kidPoint(3,560);});
sh(2007,(t,r)=>{const [dx,dy]=stairPt3(.82);cam(560,1188,1.0,3,0);stairHall3(3,{water:1});rubberDuck3(dx+10,dy-26,.95,{t:3,rot:.5,surf:1});mumCall(3,790);kidPoint(3,560);});
