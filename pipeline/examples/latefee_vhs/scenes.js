// 2026-12-05 18:00 FUN FACT 2 — "Mum! The costume shop rang... you've had that Santa suit since LAST Christmas!" (look3 lounge + NEW VHS RETRO look)
const MUM={hair:'long',hairc:'#3a2216',col:'#c98a62',lashes:1};
const MUMS=Object.assign({},MUM,{jumper:'#d62828',tie:'#d62828',santasuit:1,santa:1,sbeard:1});
const KID={hair:'pigtails',hairc:'#e0a040',col:'#f2c9a8',jumper:'#3a86ff'};
const CLERK={hair:'curl',hairc:'#5a3a20',col:'#f0d0b8',cap:'#2f2f8a',jumper:'#2b5bd7'};
const MAN={hair:'quiff',hairc:'#6b4a2a',col:'#f2c9a8',jumper:'#7a8a3a',beard:1};
const STEPS={labels:['Text Memopai 💬','27 Dec: it pings ⏰','Back on time ✅']};
const phone=(x,y)=>{X.save();X.translate(x,y-30);rr(-34,-60,68,120,12,'#1b1b1f',5);rr(-26,-50,52,100,7,'#25d366',0);X.restore()};
function hanger(x,y,s,col){X.save();X.translate(x,y);X.scale(s,s);X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.arc(0,-40,14,Math.PI,0);X.lineTo(0,-20);X.moveTo(-80,10);X.lineTo(0,-20);X.lineTo(80,10);X.stroke();rr(-80,6,160,190,18,col,6);rr(-80,150,160,30,8,'#fbfbf6',4);rr(-84,92,168,22,4,'#1b1b1f',3);rr(-14,90,28,26,3,'#ffc93a',3);X.restore()}
function costumeShop(t){proom(t,{win:0,wall:'#ffe3c2',wall2:'#f2c9a0'});
 X.save();X.strokeStyle='#5a3a20';X.lineWidth=10;X.beginPath();X.moveTo(60,560);X.lineTo(1020,560);X.stroke();X.restore();
 const cs=['#e94f37','#8338ec','#06d6a0','#ffbe0b','#3a86ff','#ff006e','#2a9d8f','#f77f00'];for(let k=0;k<8;k++){X.save();X.translate(110+k*120,600);X.rotate(Math.sin(t*1.5+k)*.04);rr(-48,0,96,230,20,cs[k],5);X.fillStyle='rgba(255,255,255,.35)';X.fillRect(-36,30,72,10);X.restore()}
 rr(330,380,420,110,16,'#2b1f4f',6);X.fillStyle='#ffe14d';X.font="900 56px Inter";X.textAlign='center';X.textBaseline='middle';X.fillText('COSTUMES',540,437);
 fairyLights3(40,300,1040,300,60,t,16);bokeh(t,'255,210,140',6,300,900);
 }
function csCounter(){rr(-100,1450,1280,60,10,'#8f5a3a',6);rr(-100,1510,1280,500,0,'#6e432a',6)}
// A: HOOK. Push-out from Mum's face in a full Santa suit (beard under the chin) in the night lounge, the kid holds out the ringing phone
function shotA(t,r,lab=1){const k=eio(C((r-.5)/1.6));cam(lerp(640,560,k),lerp(820,1120,k),lerp(1.7,1.04,k),t,.3);
 lounge3(t,{night:1,lampOn:1});
 sm(330,1780,.74,Object.assign({t,talk:r>.05&&r<4.7?t:null,brow:'up',mouth:'open',eyes:'wide',look:[1,-.2],armR:150,bendR:-20,holdR:(x,y)=>{phone(x,y);if(r<4.7){X.save();X.strokeStyle='#ffe14d';X.lineWidth=5;for(let i=0;i<3;i++){X.globalAlpha=1-((t*2+i/3)%1);X.beginPath();X.arc(x,y-30,40+((t*2+i/3)%1)*60,-1,1);X.stroke()}X.restore()}},armL:-30},KID));
 sm(700,1800,.98,Object.assign({t,eyes:r>2.0?'wide':'happy',brow:r>2.0?'worried':'up',mouth:r>2.0?'o':'smile',sweat:r>2.6,look:[-1,0],armR:70,bendR:-70,holdR:(x,y)=>pmug(x,y-10,.6,'#5ac8b0'),armL:r>2.0?150:20,bendL:-30},MUMS));
 if(lab)label3('Rented: Dec 2025 🎅',C((r-1.2)/.3));}
sh(0,(t,r)=>shotA(t,r));
// B: last Christmas, daytime lounge: Mum in the suit, thumbs up: "I'll take it back on Monday 👍" -> calendar months fly past
sh(T('f1')-.1,(t,r)=>{const k=eio(C(r/2.2));cam(lerp(500,580,k),lerp(1100,1060,k),lerp(1.15,1.02,k),t,.25);
 lounge3(t,{dawn:1});confetti(r*.5,22);
 sm(lerp(860,640,eo(C(r/.9))),1800,.98,Object.assign({t,walk:r<.9?t:null,eyes:'happy',brow:'up',mouth:'grin',talk:r>.3&&r<1.9?t:null,look:[-.8,-.2],armR:150,bendR:-150,armL:20},MUMS));
 thought3(400,760,170,C((r-.4)/.3),640,980,()=>{txt("I'll take it",0,-26,36,'#151515',0,'800 ');txt('back Monday 👍',0,24,36,'#151515',0,'800 ')});
 label3('Last Christmas 🎄',C((r-.1)/.3))});
// C: the doormat, today: a LATE FEE letter prints out longer and longer; chip 'Suit price: €60'; Mum leans in, sweating
sh(T('f2')-.1,(t,r)=>{const k=eio(C(r/2));cam(lerp(560,540,k),lerp(1000,1060,k),lerp(1.25,1.1,k),t,.2);
 lounge3(t,{night:1,lampOn:1});
 sm(780,1840,.95,Object.assign({t,eyes:'wide',brow:'worried',mouth:'wavy',sweat:1,look:[-1,.3],lean:-14,armL:120,bendL:-40,armR:30},MUMS));
 lateFee3(430,700,1.15,{p:C(r/1.1),amt:'€365',title:'COSTUME SHOP',rot:-.06});
 if(r>1.2){X.save();X.setTransform(1,0,0,1,0,0);kinWord('Suit price: €60 😬',540,1420,62,C((r-1.2)/.25)*1.2,{bg:'#ffffff',col:'#151515'});X.restore()}});
// D: VHS 1997: video shop counter, the man slides a tape back, the clerk's receipt prints '$40.00 LATE FEE'
sh(T('b1')-.2,(t,r)=>{const k=eio(C(r/4));cam(lerp(540,560,k),lerp(1160,1080,k),lerp(1.0,1.12,k),t,.2);
 videoStore3(t,{});
 sm(270,1720,.8,Object.assign({t,eyes:'open',brow:'up',mouth:r>1.6?'grin':'smile',talk:r>.4&&r<1.4?t:null,look:[1,0],armR:60,armL:20},CLERK));vsCounter();
 sm(lerp(980,760,eo(C(r/1.0))),1880,1.0,Object.assign({t,walk:r<1.0?t:null,eyes:r>2.0?'wide':'open',brow:r>2.0?'worried':'up',mouth:r>2.0?'o':'smile',sweat:r>2.4,look:[-1,0],armL:r<1.6?120:40,bendL:-30,holdL:r<1.6?(x,y)=>vhsTape3(x-30,y-20,.38,{late:1,label:'SPACE FILM',t}):null,armR:20},MAN));
 if(r>1.4)lateFee3(560,660,.85,{p:C((r-1.4)/1.2),amt:'$40.00',title:'VIDEO RENTAL',rot:.05});
 vhsFX(t,{osd:'PLAY ▶',date:'1997',glitch:r<.4?1-r/.4:0})});
// E: he walks out into the street at night, a lightbulb thought 'No late fees? 💡' (the idea that became Netflix, by his account)
sh(T('b2')-.15,(t,r)=>{const k=eio(C(r/3));cam(lerp(560,540,k),lerp(1150,1060,k),lerp(1.12,1.0,k),t,.2);
 videoStore3(t,{});
 sm(lerp(420,600,eo(C(r/2.6))),1800,1.0,Object.assign({t,walk:t,eyes:r>1.0?'happy':'open',brow:'up',mouth:r>1.0?'grin':'smile',look:[.3,-.5],armR:r>1.0?170:20,bendR:-20,armL:20},MAN));
 thought3(lerp(420,600,eo(C(r/2.6))),780,170,C((r-.8)/.3),640,960,()=>{txt('💡 Movies with',0,-26,38,'#151515',0,'800 ');txt('NO late fees?',0,24,38,'#151515',0,'900 ')});
 if(r>1.0)glow(lerp(420,600,eo(C(r/2.6))),760,260,'255,230,120',.35);
 vhsFX(t,{osd:'PLAY ▶',date:'1997'})});
// F: 2000: tapes with LATE stickers rain onto the counter, a money counter climbs to $800,000,000
sh(T('b3')-.2,(t,r)=>{const k=eio(C(r/4.2));cam(540,lerp(1100,1040,k),lerp(1.0,1.08,k),t,.2);
 videoStore3(t,{counter:1});
 for(let i=0;i<14;i++){const ti=C((r-i*.18)/1.2);if(ti<=0)continue;const x=200+((i*173)%700),y=lerp(300,1400-(i%3)*40,eo(ti));vhsTape3(x,y,.42,{late:1,rot:(i%2?-1:1)*(.3+.2*ti),label:'',t})}
 const n=Math.round(800*eo(C((r-.6)/2.4)));X.save();X.setTransform(1,0,0,1,0,0);rr(170,640,740,230,30,'rgba(20,10,40,.85)',6);X.fillStyle='#7cf0a0';X.font="900 90px Inter";X.textAlign="center";X.textBaseline="middle";X.fillText("$"+n+',000,000',540,730);X.fillStyle='#ffe14d';X.font="800 44px Inter";X.fillText('LATE FEES · ONE YEAR',540,820);X.restore();
 if(r>3.0){const p=C((r-3.0)/.25);X.save();X.setTransform(1,0,0,1,0,0);X.translate(540,1200);X.scale(lerp(1.2,.5,p),lerp(1.2,.5,p));X.globalAlpha=C(p*3);stampFit('FROM FORGETTERS','#d62828',-10);X.restore()}
 vhsFX(t,{osd:'PLAY ▶',date:'2000'})});
// G: this year, costume shop: Mum (no costume) gets a NEW suit on a hanger and texts Memopai at the counter (step 1), then the chat full-screen
const G0=T('s1')-.2,GC=1.9;
sh(G0,(t,r)=>{const k=eio(C(r/GC));cam(lerp(560,600,k),lerp(1100,1060,k),lerp(1.0,1.14,k),t,.25);costumeShop(t);
 hanger(300,820,.9,'#d62828');csCounter();
 sm(660,1830,1.0,Object.assign({t,eyes:'open',brow:'up',mouth:'smile',look:[-.3,-.3],armR:150,bendR:-140,holdR:phone,armL:20,jumper:'#2a9d8f'},MUM));
 label3('This year 🎄',C(r/.3))});
sh(G0+GC,(t,r)=>{NOFX=1;X.fillStyle='#2b1f3f';X.fillRect(-500,-500,2200,3000);for(let k=0;k<20;k++){X.globalAlpha=.08;circ((k*197)%1080,(k*331+t*40)%1920,30+(k%4)*20,'#7cf0a0',0)}X.globalAlpha=1;
 const q=r+.4;phoneUI(540,980,1.0,q,{list:[{a:0,me:1,text:'Remind me Sun 27 Dec at 10: return the Santa suit 🎅',time:'17:42'},{a:.8,me:0,text:'✅ Got it! Sun 27 Dec · 10:00 🎅',time:'17:42'}]});
 steps3(1,1,STEPS)});
// H: 27 Dec morning, the reminder lands (step 2); she hands the suit back at the counter, receipt '€0.00' (step 3)
sh(T('s2')-.1,(t,r)=>{const k=eio(C(r/3.8));cam(lerp(600,540,k),lerp(1080,1100,k),lerp(1.15,1.0,k),t,.2);
 if(r<1.6){lounge3(t,{dawn:1});sm(560,1800,.98,Object.assign({t,eyes:'wide',brow:'up',mouth:'o',look:[.3,-.3],armR:140,bendR:-130,holdR:phone,armL:20,jumper:'#f4a261',pj:'#f4a261'},MUM));
  notif(338,C((r-.15)/.3)*(1-C((r-1.4)/.2)),'Memopai','⏰ Sun 27 Dec · 10:00 · Return the Santa suit 🎅');steps3(2,C(r/.3),STEPS)}
 else{const q=r-1.6;costumeShop(t);
  sm(330,1730,.8,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[1,0],armR:60,armL:20},CLERK));csCounter();
  sm(720,1840,1.0,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[-1,0],armL:110,bendL:-20,holdL:q<1.0?(x,y)=>hanger(x-20,y+40,.55,'#d62828'):null,armR:20,jumper:'#2a9d8f'},MUM));
  if(q>.8)lateFee3(560,690,.8,{p:C((q-.8)/.8),amt:'€0.00',title:'RETURNED ✓',rot:-.04});
  steps3(3,1,STEPS)}});
// I: PAYOFF. Same lounge framing as frame 1, reversed: Mum calm in a cosy jumper, the kid gives a thumbs up, no suit, no fee
sh(T('p1')-.3,(t,r)=>{const k=eio(C(r/2));cam(lerp(600,560,k),lerp(1060,1120,k),lerp(1.12,1.04,k),t,.3);
 lounge3(t,{night:1,lampOn:1});
 sm(330,1780,.74,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[1,-.2],armR:160,bendR:-160,armL:-30},KID));
 sm(700,1800,.98,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[-1,0],armR:70,bendR:-70,holdR:(x,y)=>pmug(x,y-10,.6,'#5ac8b0'),armL:20,jumper:'#2a9d8f'},MUM));
 label3('Mum, sorted 😌',C((r-.2)/.3))});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,3.2,0));
