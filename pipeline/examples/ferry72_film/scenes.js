// 2026-12-09 18:00 FUN FACT 2 — "Dad! The ferry's leaving without us!" (look3 HARBOUR + NEW 1970s faded colour-film sports look)
const DAD={hair:'perm',hairc:'#1d1712',col:'#b07850',beard:1,beardc:'#1d1712',puffer:'#2a9d8f'};
const KID={hair:'spike',hairc:'#d4a017',col:'#f5d0b0',puffer:'#e63946',beanie:'#118ab2'};
const SP1={hair:'afro',hairc:'#1a1a1a',col:'#8a5a3a',tee:'#f4f1e8',num:4};
const SP2={hair:'quiff',hairc:'#6a4424',col:'#eac0a0',tee:'#ffd166',num:6};
const STEPS={labels:['You text Memopai 💬','7:00: it pings ⏰','Out the door ✅']};
const phone=(x,y)=>{X.save();X.translate(x,y-30);rr(-34,-60,68,120,12,'#1b1b1f',5);rr(-26,-50,52,100,7,'#25d366',0);X.restore()};
const giftB=(x,y,c)=>{X.save();X.translate(x,y);rr(-40,-80,80,80,6,c,5);line([[0,-80],[0,0]],8,'#ffd166');line([[-40,-40],[40,-40]],8,'#ffd166');X.restore()};
// ferry pulling away LEFT (wake trails right); pax = tiny strangers waving, or YOU + kid at the stern rail (payoff)
const paxStr=t=>{for(let k=0;k<6;k++){const px=-300+k*80,py=-262;circ(px,py-26,14,['#f2d0b5','#8a5a3a','#eac0a0','#c68e5c','#f2d0b5','#6b4a2a'][k],4);rr(px-14,py-12,28,22,6,['#e76f51','#118ab2','#ffd166','#8338ec','#2a9d8f','#ef476f'][k],0);if(k%2)line([[px+12,py-10],[px+26,py-40-Math.sin(t*9+k)*8]],5,'#151515')}};
const paxUs=t=>{paxStr(t);
 sm(300,-150,.42,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.3,.2],armR:150+Math.sin(t*8)*20,bendR:-20,armL:20,noshadow:1},DAD));
 sm(380,-150,.3,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.3,.2],armL:-150-Math.sin(t*9)*20,armR:150+Math.sin(t*9)*20,noshadow:1},KID))};
function harbourShot(t,r,o){harbour3(t,{clock:o.clock||[8,2],ferry:t=>ferry3(o.fx,o.fy||1380,o.fs||.66,{t,pax:o.pax||paxStr}),gull:o.gull})}
// A: HOOK. The ferry pulls away; dad + kid run onto the quay with suitcases + presents; the gull laughs on the bollard
function shotA(t,r,lab=1,cv=0){const k=cv?1:eio(C(r/2.3));cam(lerp(470,540,k),lerp(1250,1120,k),lerp(1.28,1.0,k),t,.25);
 const fx=lerp(760,560,C(r/6));
 harbourShot(t,r,{fx,fy:1290,fs:.6,gull:t=>gull3(BOLL3[1][0],BOLL3[1][1]-60,.9,{t,laugh:1,look:-1,flip:1})});
 const run=cv?1:eo(C(r/1.0));
 suitcase3(lerp(40,170,run),1800,.66,{col:'#e76f51',tilt:-.05});giftB(lerp(100,220,run),1810,'#8338ec');
 sm(lerp(160,290,run),1830,.74,Object.assign({t,walk:run<1?t:null,eyes:'wide',brow:'worried',mouth:'o',sweat:r>1.2||cv,look:[.6,-.3],armL:30,armR:-60,bendR:-30,holdR:(x,y)=>giftB(x+30,y+40,'#e63946')},DAD));
 sm(lerp(330,470,run),1840,.54,Object.assign({t,walk:run<1?t:null,talk:(!cv&&r<2.4)?t:null,eyes:'wide',brow:'angry',mouth:'open',look:[.2,-.5],armR:-150,bendR:10,armL:30,hop:(!cv&&r>1&&r<2.4)?Math.abs(Math.sin(t*7)):0},KID));
 if(lab)label3('You, 8:02 🚢',C((r-.35)/.3))}
sh(0,(t,r)=>shotA(t,r));
// A2: f1 — close on the ticket in your hand: DEP 08:00 gets circled; '9:00?' in your head crosses out
sh(T('f1')-.1,(t,r)=>{const k=eio(C(r/3.8));cam(lerp(520,560,k),lerp(1150,1080,k),lerp(1.15,1.3,k),t,.15);
 harbourShot(t,r,{fx:lerp(400,300,C(r/4)),gull:t=>gull3(BOLL3[1][0],BOLL3[1][1]-60,.9,{t,laugh:1,flip:1})});
 X.fillStyle='rgba(20,30,50,.32)';X.fillRect(-600,-600,2300,3000);
 sm(330,1900,1.05,Object.assign({t,eyes:r>2.6?'closed':'wide',brow:'sad',mouth:r>2.6?'wavy':'o',look:[.8,-.2],armR:60,bendR:-80,armL:20},DAD));
 const tk=eo(C((r-.1)/.4));ferryTicket3(640,1060,lerp(.6,1.0,tk),{rot:lerp(.3,-.06,tk),hl:C((r-1.6)/.8)});
 if(r>.6){const q=C((r-.6)/.3);X.save();X.globalAlpha=q;rr(470,760,240,96,40,'#fff',6);txt('9:00?',590,808,48,'#151515',0,'900 ');if(r>2.4){X.strokeStyle='#e53935';X.lineWidth=12;line([[490,780],[690,840]],12,'#e53935')}X.restore()}
 label3('Booked in October 🎟️',C(r/.3))});
// B: 1972 TV room, faded film. Close on the TV (a race, LIVE bug), pull out to two sprinters with tea. b2: they realise, jump, tea flies
function room72(t,r,real){const k=eio(C(r/2.6));cam(lerp(270,540,k),lerp(1290,1130,k),lerp(2.4,1.0,k),t,.15);
 tvRoom72(t,{fn:t=>race72(t,360,270,{run:1}),tvX:310,tvY:1560,tvS:.8});
 rr(160,1560,300,200,10,'#5a3a20',6);
 const jump=real?Math.abs(Math.sin(C(real/.5)*Math.PI))*90:0;
 sm(650,1790-jump,.76,Object.assign({t,flip:1,eyes:real?'wide':'open',lid:real?0:.35,brow:real?'up':'smug',mouth:real?'o':'smile',look:[-.8,-.1],armR:real?150:100,bendR:real?-10:-100,armL:real?-150:20,holdR:(x,y)=>{if(!real)pmug(x,y-6,.5,'#e76f51')}},SP1));
 sm(830,1800-jump*.8,.72,Object.assign({t,flip:1,eyes:real?'wide':'open',lid:real?0:.4,brow:real?'up':'smug',mouth:real?'open':'smirk',look:[-.8,-.1],armL:real?150:30,armR:real?-150:100,bendR:real?0:-100,holdR:(x,y)=>{if(!real)pmug(x,y-6,.5,'#2a9d8f')}},SP2));
 if(real){for(let i=0;i<10;i++){const p=C(real/.8);X.globalAlpha=1-p;circ(640+i*18-90,1200-p*200+i*p*30,10,'#a0622a',0)}X.globalAlpha=1}}
sh(T('b1')-.3,(t,r)=>{const tb=T('b2')-T('b1')+.3;const real=r>tb?r-tb:0;room72(t,r,real);film72(t,1);
 if(!real)label3('True story · 1972 📺',C((r-.2)/.3));else label3('It was LIVE 😱',C(real/.25))});
// C: j1 — they sprint into the stadium; scoreboard 'FINISHED'; TOO LATE stamp
sh(T('j1')-.2,(t,r)=>{const k=eio(C(r/3.6));cam(lerp(420,560,k),lerp(1150,1080,k),lerp(1.2,1.04,k),t,.2);
 track72(t,{done:1});
 const w=eo(C(r/2.2));
 sm(lerp(-120,470,w),1800,.82,Object.assign({t,walk:w<1?t*1.7:null,eyes:'wide',brow:'worried',mouth:'open',sweat:1,look:[.6,-.4],armL:w<1?60:150,armR:w<1?-60:-150,lean:w<1?.15:0},SP1));
 sm(lerp(-300,690,w),1810,.8,Object.assign({t,walk:w<1?t*1.7:null,eyes:'wide',brow:'worried',mouth:'o',sweat:1,look:[.6,-.4],armL:w<1?60:20,armR:w<1?-60:-30,lean:w<1?.15:0},SP2));
 if(r<2.5)label3('An old timetable 📄',C(r/.3));
 film72(t,1);
 if(r>=2.5){const p=C((r-2.5)/.25);X.save();X.setTransform(1,0,0,1,0,0);X.translate(540,720);X.scale(lerp(1.5,.82,p),lerp(1.5,.82,p));X.globalAlpha=C(p*3);stampFit('TOO LATE','#e53935',-8);X.restore()}});
// D: chat full-screen (step 1)
sh(T('s1')-.3,(t,r)=>{NOFX=1;X.fillStyle='#173447';X.fillRect(-500,-500,2200,3000);for(let k=0;k<30;k++){X.globalAlpha=.22;circ((k*197)%1080,(k*331+t*60)%1920,4+(k%4)*3,'#fff',0)}X.globalAlpha=1;
 const q=r+.3;phoneUI(540,1060,1.0,q,{list:[{a:.3,me:1,text:'"Sat 19 Dec, remind me at 7:00: leave for the 8:00 ferry 🚢"',time:'Oct 12'},{a:1.6,me:0,text:'✅ Got it! Sat 19 Dec · 07:00 🚢',time:'Oct 12'}]});
 steps3(1,C(r/.3),STEPS)});
// E: Saturday 07:00 hallway (dark morning): the reminder lands (step 2) -> grab the bags, out the door (step 3)
sh(T('s2')-.1,(t,r)=>{const k=eio(C(r/2.8));cam(lerp(520,600,k),lerp(1150,1120,k),lerp(1.1,1.0,k),t,.2);
 frontDoor3(t,{dusk:1,lights:1,mess:0});
 const go=eo(C((r-1.3)/1.4));
 suitcase3(lerp(330,700,go),1700,.6,{col:'#e76f51'});
 sm(lerp(420,760,go),1760,.8,Object.assign({t,walk:go>0&&go<1?t:null,eyes:r<1.3?'wide':'happy',brow:'up',mouth:r<1.3?'o':'grin',look:[.4,-.2],armR:r<1.3?140:40,bendR:r<1.3?-130:-20,holdR:r<1.3?phone:(x,y)=>giftB(x+30,y+40,'#e63946'),armL:30},DAD));
 sm(lerp(250,640,go),1780,.56,Object.assign({t,walk:go>0&&go<1?t:null,eyes:'happy',brow:'up',mouth:'grin',look:[.5,-.3],armL:150,armR:150,hop:r>1.3?Math.abs(Math.sin(t*7)):0},KID));
 if(r<1.3){notif(338,C((r-.05)/.3)*(1-C((r-1.15)/.2)),'Memopai','⏰ Sat 07:00 · Leave for the 8:00 ferry 🚢');steps3(2,C(r/.3),Object.assign({y:640},STEPS))}
 else steps3(3,1,STEPS)});
// F: PAYOFF. Same harbour framing as frame 1: the ferry pulls away with YOU + kid waving from the stern; the gull alone on the dock waves a wing
sh(T('p1')-.35,(t,r)=>{const k=eio(C(r/2.6));cam(lerp(560,540,k),lerp(1160,1120,k),lerp(1.12,1.0,k),t,.2);
 harbourShot(t,r,{clock:[7,58],fx:lerp(620,480,C(r/3)),fy:1300,fs:.72,pax:paxUs,gull:t=>gull3(BOLL3[1][0],BOLL3[1][1]-60,.9,{t,wave:1,look:-1,flip:1})});
 label3('You, on board 😌',C((r-.3)/.3))});
sh(T('cta'),(t,r)=>endcard(t,r));
// cover: clean frame of A (no label), mid-action
sh(1000,(t,r)=>{shotA(t,1.1,0,1);});
// stills for posts
sh(2000,(t,r)=>{shotA(t,1.1,0,1);});
