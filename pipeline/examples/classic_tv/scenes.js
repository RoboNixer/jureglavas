// 2026-12-08 18:00 FUN FACT 2 — "Mum! Our car's stuck up on the lift... with all of Gran's presents!" (look3 garage + NEW 1970s TV-LISTINGS / TV-WALL look)
const MUM={hair:'afro',hairc:'#2a1a12',col:'#8a5a3a',lashes:1,puffer:'#3d5a80',beanie:'#f4a261'};
const KID={hair:'pigtails',hairc:'#e0b040',col:'#f5d0b0',jumper:'#8338ec',beanie:'#ff006e'};
const MECH={hair:'bald',col:'#e8b894',beard:1,beardc:'#6b4a2a',cap:'#1f2f4f',jumper:'#3a6ea5'};
const GRAN={hair:'bun',hairc:'#ececec',col:'#f2d2b6',lashes:1,jumper:'#9d4edd'};
const P1={hair:'curl',hairc:'#3a2418',col:'#c68e5c',puffer:'#2a9d8f',beanie:'#e63946'};
const P2={hair:'long',hairc:'#c0703a',col:'#f2d0b5',lashes:1,puffer:'#ffbe0b'};
const STEPS={labels:['You text Memopai 💬','1 Nov: it pings ⏰','Check booked ✅']};
const phone=(x,y)=>{X.save();X.translate(x,y-30);rr(-34,-60,68,120,12,'#1b1b1f',5);rr(-26,-50,52,100,7,'#25d366',0);X.restore()};
const clip=(x,y)=>{X.save();X.translate(x,y-40);X.rotate(-.15);rr(-55,-75,110,150,8,'#c8a26a',5);rr(-45,-60,90,125,4,'#fff',0);for(let k=0;k<4;k++)line([[-35,-40+k*25],[35,-40+k*25]],4,'#999');rr(-20,-82,40,16,4,'#666',0);X.restore()};
const car=(t,tag)=>(x,y)=>loadedCar3(x,y,.7,{t,tag:tag?'CHECK EXPIRED':0,wob:1});
const film=t=>bwFilm3(t,360,270);
// A: HOOK. Garage on Christmas Eve: the loaded car rises on the lift out of reach, kid points up, mum with the suitcase, mechanic shrugs with the clipboard
function shotA(t,r,lab=1){const k=eio(C(r/2.4));cam(lerp(540,560,k),lerp(1330,1130,k),lerp(1.22,1.0,k),t,.25);
 const lift=eio(C((r-.05)/1.5));garage3(t,{lift,car:car(t,1),dusk:1});
 suitcase3(170,1830,.7,{col:'#e76f51'});
 sm(330,1850,.82,Object.assign({t,eyes:r>1?'wide':'open',brow:'worried',mouth:r>1?'o':'open',sweat:r>1.6,look:[.4,-.9],armL:25,armR:-20},MUM));
 sm(520,1880,.58,Object.assign({t,talk:r<3.4?t:null,eyes:'wide',brow:'angry',mouth:'open',look:[.2,-.9],armR:-160,bendR:10,armL:30,hop:r<.5},KID));
 sm(790,1860,.78,Object.assign({t,eyes:'open',lid:.3,brow:'sad',mouth:'frown',look:[-.5,-.2],armR:120,bendR:-110,holdR:clip,armL:-40,bendL:60},MECH));
 if(lab)label3(r<3.6?'Your car, Christmas Eve 🎄':'Off the road till Jan 🚫',r<3.6?C((r-.4)/.3):1)}
sh(0,(t,r)=>shotA(t,r));
// A2: f1 — push in on the hanging red tag + mechanic shaking his head
sh(T('f1')-.1,(t,r)=>{const k=eio(C(r/3.4));cam(lerp(560,600,k),lerp(1130,1020,k),lerp(1.0,1.2,k),t,.2);
 garage3(t,{lift:1,car:car(t,1),dusk:1});
 sm(330,1850,.82,Object.assign({t,eyes:'closed',brow:'sad',mouth:'wavy',look:[.4,-.6],armL:150,bendL:-150,armR:-20},MUM));
 sm(790,1860,.78,Object.assign({t,eyes:'open',lid:.3,brow:'sad',mouth:'frown',tilt:Math.sin(t*6)*.08,look:[-.5,-.2],armR:120,bendR:-110,holdR:clip,armL:-40,bendL:60},MECH));
 label3('Off the road till Jan 🚫',C(r/.3))});
// B: 1974 office. The phone rings to nobody, the chair spins empty, the renewal form with no signature -> NOT RENEWED stamp
sh(T('b1')-.3,(t,r)=>{const k=eio(C(r/4.6));cam(lerp(540,540,k),lerp(1060,1000,k),lerp(1.0,1.28,k),t,.15);
 office74(t,{ring:r<2.2,chair:t*2.2});
 renewForm3(540,1010,.92,{stamp:C((r-3.5)/.35),rot:-.03});
 label3('True story · USA 1974 📝',C((r-.2)/.3))});
// C: TV guide: the same film title stamps into channel after channel
sh(T('b2')-.15,(t,r)=>{const k=eio(C(r/4.4));cam(lerp(540,540,k),lerp(860,1120,k),lerp(1.16,1.04,k),t,.15);
 X.fillStyle='#2b1d14';X.fillRect(-500,-500,2200,3000);X.fillStyle='rgba(255,255,255,.04)';for(let i=0;i<30;i++)X.fillRect(-500,i*70,2200,30);
 pmug(900,1500,1.2,'#e63946');tvGuide3(540,1010,1.0,{fill:(r-1.5)*3.4,title:'THE FILM ⭐'});
 label3('The TV guide, 1980s 📺',C((r-.1)/.3))});
// D: shop window wall of TVs, all showing the same film; pull out from one screen; passers-by stop; CLASSIC stamp
sh(T('b3')-.25,(t,r)=>{const k=eio(C(r/2.6));cam(lerp(540,540,k),lerp(940,1020,k),lerp(2.3,1.06,k),t,.2);
 tvWall3(t,{fn:film,crowd:t=>{const w1=eo(C(r/1.6));sm(lerp(-80,250,w1),1720,.6,Object.assign({t,walk:w1<1?t:null,eyes:'wide',brow:'up',mouth:'o',look:[.4,-.8],armL:30,armR:-30},P1));
  sm(lerp(1160,820,w1),1730,.58,Object.assign({t,walk:w1<1?t:null,flip:1,eyes:r>1.6?'happy':'wide',brow:'up',mouth:r>1.6?'grin':'o',look:[-.4,-.8],armL:20,armR:-20},P2))}});
 if(r>2.3){const p=C((r-2.3)/.25);X.save();X.setTransform(1,0,0,1,0,0);X.translate(540,900);X.scale(lerp(1.4,.66,p),lerp(1.4,.66,p));X.globalAlpha=C(p*3);stampFit('⭐ CLASSIC','#e0a100',-8);X.restore()}});
// E: j1 — back in the garage, the car still up there: 'not a classic'
sh(T('j1')-.2,(t,r)=>{const k=eio(C(r/2.4));cam(lerp(620,500,k),lerp(1020,1080,k),lerp(1.2,1.1,k),t,.2);
 garage3(t,{lift:1,car:car(t,1),dusk:1});
 sm(380,1850,.82,Object.assign({t,eyes:'open',lid:.5,brow:'sad',mouth:'frown',look:[.5,-.8],armL:-20,armR:20},MUM));
 sm(560,1880,.58,Object.assign({t,eyes:'open',lid:.4,brow:'sad',mouth:'frown',look:[.2,-.9],armL:20,armR:-20},KID));
 label3('Your car: not a classic 🙃',C((r-.1)/.3))});
// F: chat full-screen (step 1)
sh(T('s1')-.3,(t,r)=>{NOFX=1;X.fillStyle='#1d2b3a';X.fillRect(-500,-500,2200,3000);for(let k=0;k<30;k++){X.globalAlpha=.22;circ((k*197)%1080,(k*331+t*60)%1920,4+(k%4)*3,'#fff',0)}X.globalAlpha=1;
 const q=r+.3;phoneUI(540,990,1.0,q,{list:[{a:.2,me:1,text:'"On 1 November, remind me: book the car check 🚗"',time:'18:02'},{a:1.4,me:0,text:'✅ Got it! Mon 1 Nov · 09:00 🚗',time:'18:02'}]});
 steps3(1,C(r/.3),STEPS)});
// G: 1 November morning in the lounge: the reminder lands (step 2) -> 'Car check booked' card (step 3)
function okCard(x,y,s,p){if(p<=0)return;X.save();X.translate(x,y);X.scale(s*lerp(.6,1,eo(p)),s*lerp(.6,1,eo(p)));X.globalAlpha=C(p*3);rr(-320,-150,640,300,34,'#fff',7);txt('🚗 Car check',0,-60,54,'#151515',0,'900 ');txt('Fri 12 Nov · 10:00',0,10,38,'#555',0,'700 ');rr(-200,60,400,64,32,'#25a55f',0);txt('BOOKED ✓',0,93,36,'#fff',0,'900 ');X.restore()}
sh(T('s2')-.1,(t,r)=>{const k=eio(C(r/3.2));cam(lerp(600,540,k),lerp(1080,1050,k),lerp(1.14,1.02,k),t,.2);
 lounge3(t,{wall:'sage'});
 sm(560,1800,.96,Object.assign({t,eyes:r<1.4?'wide':'happy',brow:'up',mouth:r<1.4?'o':'grin',look:[.3,-.3],armR:140,bendR:-130,holdR:phone,armL:r>1.6?160:20,bendL:-20},Object.assign({},MUM,{puffer:0,beanie:0,jumper:'#e76f51'})));
 if(r<1.5){notif(338,C((r-.1)/.3)*(1-C((r-1.3)/.2)),'Memopai','⏰ Mon 1 Nov · 09:00 · Book the car check 🚗');steps3(2,C(r/.3),STEPS)}
 else{okCard(540,900,.95,C((r-1.5)/.35));steps3(3,1,STEPS)}});
// H: PAYOFF. Christmas Eve at Gran's: the same black-and-white film on her old TV, everyone together
sh(T('p1')-.3,(t,r)=>{const k=eio(C(r/3.4));cam(lerp(560,520,k),lerp(1120,1150,k),lerp(1.0,1.08,k),t,.2);
 lounge3(t,{night:1});
 retroTV3(260,1760,.72,{t,fn:film});
 sm(560,1800,.86,Object.assign({t,eyes:'happy',brow:'up',mouth:r>2?'grin':'smile',look:[-.6,-.1],armR:120,bendR:-100,holdR:(x,y)=>pmug(x,y-6,.55,'#e63946'),armL:20},GRAN));
 sm(820,1810,.84,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[-.6,0],armL:-40,bendL:40,armR:20},Object.assign({},MUM,{puffer:0,beanie:0,jumper:'#e76f51'})));
 sm(680,1830,.58,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[-.8,-.2],armL:-150,armR:150,hop:(r%1.4)<.4?((r%1.4)/.4):0},KID));
 label3('You, next Christmas 😌',C((r-.3)/.3))});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>{shotA(t,2.6,0);});
sh(1100,(t,r)=>{cam(540,750,1.0,t,.1);garage3(t,{lift:1,car:car(t,1),dusk:1});suitcase3(170,1830,.7,{col:'#e76f51'});
 sm(330,1850,.82,Object.assign({t,eyes:'wide',brow:'worried',mouth:'o',look:[.4,-.9],armL:25,armR:-20},MUM));sm(520,1880,.58,Object.assign({t,eyes:'wide',brow:'angry',mouth:'open',look:[.2,-.9],armR:-160,bendR:10,armL:30},KID));
 sm(790,1860,.78,Object.assign({t,eyes:'open',lid:.3,brow:'sad',mouth:'frown',look:[-.5,-.2],armR:120,bendR:-110,holdR:clip,armL:-40,bendL:60},MECH));});
