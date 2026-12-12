// 2026-12-12 16:00 POLICEMAN — "He picked up his parcel on day one. The post office called the police." (Officer Gary toon, good-deed satire)
// craft ladder (toonlib POST OFFICE kit): postOffice() red/cream post office (back-room parcel shelves with RETURN stamps, NOW SERVING board, 9:10 clock, snowy window, counter + glass window, alarm beacon, ticket machine, garland), parcelBox(), pickupCard(), queueBoard()
const HIM={hair:'buzz',hairc:'#c8682a',beard:1,beardc:'#b0551f',skin:'#f0c29a',hand:'#f0c29a',shirt:'#2f9e6e',pants:'#3d4a5c',shoes:'#2a2a2a'};
function him(x,y,s,o={}){toon(x,y,s,Object.assign({},HIM,o))}
const CLK={hair:'afro',hairc:'#2a1a10',skin:'#7a4a2c',hand:'#7a4a2c',glasses:1,shirt:'#c0392b',tie:1};
function clerk(x,y,s,o={}){toon(x,y,s,Object.assign({},CLK,o))}
function phoneH(x,y,s=1){glow(x,y-30,110*s,'130,240,160',.6);rr(x-22*s,y-70*s,44*s,76*s,10*s,'#1b1b1f',3);rr(x-17*s,y-64*s,34*s,62*s,5*s,'#bff3c8',0)}
function torch(t,x,y,dir=1){X.save();X.translate(x,y);X.rotate(-1.4*dir);rr(-14,-50,28,80,8,'#2a2a30',4);X.restore();X.save();X.globalCompositeOperation='screen';X.globalAlpha=.35;path(()=>{X.moveTo(x-20*dir,y);X.lineTo(x-260*dir,y-90);X.lineTo(x-260*dir,y+60);X.closePath()},'#fff6b0',0);X.restore()}
const camP=(a,b,z,t,w)=>cam(a,b+150,z,t,w);
const dg=(r,a)=>r<a?0:C(1-(r-a)/.6);   // ding flash
// A1 — the NOW SERVING board DINGs 47, crane down to him at window 2, the clerk hands over a parcel... and freezes
function shotA1(t,r){const d=eo(C((r-.5)/1.6));cam(lerp(360,620,d),lerp(820,1250,d),lerp(1.7,1.3,d),t,.2);
 postOffice(t,{num:47,ding:dg(r,.25),clerk:()=>clerk(700,1430,.62,{t,eyes:r>1.6?'wide':'happy',mouth:r>1.6?'o':'smile',armR:r<1.4?60:150,armL:r>1.6?150:-10})});
 him(480,1640,.68,{t,eyes:'happy',mouth:'smile',armR:120,holdR:(x,y)=>pickupCard(x,y-30,.6,{rot:-.2})});
 if(r<1.4)parcelBox(lerp(700,640,C(r/1.2)),1290,.6,{label:'HIM'});else parcelBox(640,1290,.6,{label:'HIM'});
 if(r>.25&&r<1)chirpFX(PO.board[0]+170,PO.board[1]-80,(r-.25)/.75,{txt:'DING!',col:'#ffe14d'});
 X.setTransform(1,0,0,1,0,0);if(r>.5)tag(540,330,'PARCEL · DAY 1 📦','#ffe14d',C((r-.5)/.25))}
sh(0,shotA1);
// A2 — wide: alarm, Gary bursts in through the door, tape around the counter, him with his hands up holding the parcel
function shotA2(t,r,cv){const pb=cv?1:eo(C(r/1.6));camP(lerp(600,570,pb),cv?1080:lerp(1180,1150,pb),lerp(1.5,1.32,pb),t,.25);
 postOffice(t,{num:47,alarm:1,tape:cv||r>.8,door:cv?1:C(r/.3),clerk:()=>clerk(760,1430,.6,{t,eyes:'wide',mouth:'scream',armL:150,armR:150})});
 him(430,1640,.68,{t,eyes:'wide',mouth:'o',sweat:1,armL:155,armR:150,holdR:(x,y)=>parcelBox(x-40,y+30,.5,{label:'HIM'})});
 gary(cv?700:lerp(80,700,eo(C((r-.15)/.7))),1700,.72,{t,eyes:'angry',mouth:'scream',flip:1,armR:-95,walk:!cv&&r<.85?t:null});
 copWash(t,.2);X.setTransform(1,0,0,1,0,0);if(!cv&&r>.3)tag(540,330,'🚨 PICKED UP ON TIME','#ff8a7a',C((r-.3)/.25))}
sh(2.4,(t,r)=>shotA2(t,r,0));
// B — his doorstep, morning: the card on the mat, he picks it up, reads, shrugs 'tomorrow', drops it on a pile of old cards
sh(T('h2'),(t,r)=>{const pi=eo(C(r/3));cam(lerp(560,520,pi),lerp(1280,1200,pi),lerp(1.25,1.5,pi),t,.2);dawnStreet(t,{off:-r*40});
 rr(260,1060,280,520,8,'#2f6f9a',8);rr(280,1080,240,500,4,'#3a3030',0);rr(560,1150,90,90,6,'#fff8ea',5);txt('12',605,1196,40,'#2f6f9a',0,'900 ');
 for(let k=0;k<5;k++)pickupCard(600+k*14,1570-k*10,.55,{rot:-.4+k*.25,crumple:.6});
 const pick=C((r-.6)/.6);him(400,1600,.7,{t,eyes:r>2.2?'sleepy':'squint',mouth:r>2.2?'flat':'o',armR:pick>0?lerp(-20,120,pick):-20,tilt:r>2.2?6:0,armL:r>2.2?60:-20,holdR:pick>0?(x,y)=>pickupCard(x,y-30,.6,{rot:.2}):null});
 if(pick<=0)pickupCard(520,1590,.55,{rot:.1});
 X.setTransform(1,0,0,1,0,0);if(r<2.1)tag(540,330,'SORRY, WE MISSED YOU 📦','#ffe14d',C((r-.1)/.25));else tag(540,330,'“TOMORROW.” 🙄','#ffe14d',C((r-2.1)/.25))});
// C — back room: crane along the parcel shelves, RETURN stamps thump on one after another
sh(T('b1'),(t,r)=>{const p=eo(C(r/2.6));cam(lerp(240,430,p),lerp(760,1020,p),lerp(1.8,1.5,p),t,.2);const n=Math.min(6,Math.floor(C((r-.4)/2.0)*7));
 postOffice(t,{num:47,ret:n});
 X.setTransform(1,0,0,1,0,0);if(r>.4)tag(540,330,'SENT BACK: '+n+' ↩️','#ff8a7a',C((r-.4)/.25))});
// D — 09:10: the door swings open, he strolls in holding the card; the clerk's jaw drops and she slams the alarm
sh(T('s0'),(t,r)=>{const w=eo(C(r/1.6));camP(lerp(420,620,w),lerp(1100,1060,w),lerp(1.4,1.3,w),t,.2);const al=r>2.6?1:0;
 postOffice(t,{num:47,door:C(1-r/.6)+C((r-.1)*3)*0,alarm:al,clerk:()=>clerk(700,1430,.62,{t,eyes:r>1.6?'wide':'happy',mouth:r>1.6?'scream':'smile',armR:r>2.4?(r>2.6?20:110):-10,armL:r>1.6?150:-10})});
 him(lerp(120,470,w),1640,.68,{t,walk:w<1?t:null,eyes:'happy',mouth:'grin',armR:120,holdR:(x,y)=>pickupCard(x,y-30,.6,{rot:-.15})});
 if(r>2.6&&r<2.7)SHK=8;X.setTransform(1,0,0,1,0,0);if(r<2.5)tag(540,330,'09:10 · DAY 1 😱','#bfe8ff',C((r-.1)/.25));else tag(540,330,'🚨 ALARM!','#ff8a7a',C((r-2.5)/.2))});
// E — Gary storms in, tapes the parcel, points
function shotE(t,r){const st=eo(C((r-.1)/.6));camP(lerp(640,580,eo(C(r/2.4))),lerp(1120,1080,eo(C(r/2.4))),lerp(1.15,1.35,eo(C(r/2.4))),t,.35);
 postOffice(t,{num:47,alarm:1,tape:r>.9,door:C(1-r/.4),clerk:()=>clerk(760,1430,.6,{t,eyes:'wide',mouth:'o',armL:150,armR:150})});
 parcelBox(560,1290,.6,{label:'HIM'});
 him(380,1640,.66,{t,eyes:'wide',mouth:'o',sweat:1,armL:150,armR:150});
 gary(lerp(-80,690,st),1700,.72,{t,eyes:'angry',mouth:'scream',talk:r>.3&&r<2.6?t:null,armR:-95,flip:1,walk:st<1?t:null});
 copWash(t,.2);if(r>.72&&r<.8)SHK=9;X.setTransform(1,0,0,1,0,0);if(r>1.0)tag(540,330,'CRIME SCENE: COUNTER 🚨','#ffe14d',C((r-1.0)/.25))}
sh(T('g1'),shotE);
// F — evidence file: the card, flawless
sh(T('s1'),(t,r)=>{const op=eo(C((r-.2)/.6));camP(lerp(520,540,r/3),lerp(1080,1040,r/3),lerp(1.2,1.32,eo(C(r/3))),t,.2);postOffice(t,{num:47,tape:1});
 gary(700,1700,.66,{t,eyes:r>2.2?'wide':'squint',mouth:r>2.2?'o':'flat',flip:1,armR:-60});
 caseFile(460,1150,1.0,{open:op,title:'EVIDENCE · THE CARD',lines:['CRUMPLED: NO','LOST: NO','WASHED: NO','STILL YELLOW 😱'],photo:()=>pickupCard(0,0,1.1,{rot:-.1})});
 copWash(t,.08);X.setTransform(1,0,0,1,0,0);if(r>2.2)tag(540,330,'NOT EVEN WASHED 🧺','#ffe14d',C((r-2.2)/.25))});
// G — torch interrogation at the counter
sh(T('g2'),(t,r)=>{camP(lerp(500,530,r/1.8),lerp(1130,1100,r/1.8),lerp(1.35,1.55,eo(C(r/1.8))),t,.35);postOffice(t,{num:47,tape:1,night:1});
 X.save();X.globalAlpha=.45;X.fillStyle='#0b1020';X.fillRect(-2000,-2000,5200,4400);X.restore();
 him(400,1640,.68,{t,eyes:'wide',mouth:'o',sweat:1,armL:150,armR:150});
 gary(lerp(760,660,eo(C(r/.5))),1700,.68,{t,eyes:'angry',talk:r<1.4?t:null,flip:1,tilt:-8,armR:-95,holdR:(x,y)=>torch(t,x,y)});copWash(t,.1)});
// H — he lifts his phone (push in) -> the voice note to Memopai from last night
sh(T('s2'),(t,r)=>{camP(lerp(470,450,r),lerp(1190,1120,eo(C(r/1.4))),lerp(1.35,1.75,eo(C(r/1.4))),t,.2);postOffice(t,{num:47,tape:1});
 him(420,1640,.68,{t,eyes:'happy',mouth:'grin',armR:150,holdR:(x,y)=>{glow(x,y-40,140,'130,240,160',.6);rr(x-30,y-90,60,104,12,'#1b1b1f',4);rr(x-24,y-82,48,86,6,'#e9fbe9',0);avatar(x,y-50,16,3)}});
 gary(640,1700,.66,{t,eyes:'wide',mouth:'o',flip:1,armR:20})});
sh(T('s2')+1.6,(t,r)=>{cam(540,960,1,t,.2);burst('#7a2e26','#8e3a30',t*.3);NOFX=1;
 phoneUI(540,930,1.16,r,{sub:'his chat',typing:r>1.9&&r<2.5,list:[{a:.1,date:'FRI 11 DEC'},{a:.25,me:1,voice:1,pl:C((r-.4)/1.4),dur:'0:04',time:'22:15'},{a:.9,me:1,text:'🎤 “Remind me tomorrow at nine: pick up my parcel”',time:'22:15'},{a:2.6,me:0,text:'✅ Got it! Sat 12 Dec · 09:00 📦',time:'22:15'}]})});
// I — 9:00 street: the ping, then a tracking shot as he walks to the post office with the card
sh(T('s3'),(t,r)=>{const w=eo(C((r-.8)/1.6));const mx=lerp(330,700,w);cam(lerp(360,640,w),1330,1.45,t,.3);dawnStreet(t,{off:-w*200});
 him(mx,1450,.6,{t,walk:r>.8&&w<1?t:null,eyes:r<.3?'sleepy':'happy',mouth:r<.6?'o':'smile',armR:r<.8?140:60,holdR:r<.8?(x,y)=>phoneH(x,y):(x,y)=>pickupCard(x,y-10,.45,{rot:.2})});
 X.setTransform(1,0,0,1,0,0);notif(338,C(r/.25)*C((3.2-r)/.3),'Memopai','⏰ 9:00 · pick up your parcel 📦');if(r>3.2)tag(540,330,'PARCEL #7: SAVED ✅','#8ff07a',C((r-3.2)/.25))});
// J — case closed... then DING: the board flips to 48
sh(T('s4'),(t,r)=>{const pb=eo(C(r/2.6));const dd=r>1.7;cam(dd?lerp(560,380,eo(C((r-1.7)/.5))):lerp(560,580,pb),dd?lerp(1080,840,eo(C((r-1.7)/.5))):lerp(1270,1230,pb),dd?lerp(1.3,1.7,eo(C((r-1.7)/.5))):lerp(1.2,1.3,pb),t,.25);
 postOffice(t,{num:dd?48:47,ding:dd?dg(r,1.75):0,clerk:()=>clerk(760,1430,.6,{t,eyes:'happy',mouth:'smile'})});
 him(400,1640,.66,{t,eyes:'happy',mouth:'smile',armR:120,holdR:(x,y)=>parcelBox(x-30,y+30,.45,{label:'HIM'})});
 gary(680,1700,.68,{t,eyes:dd?'wide':'happy',mouth:dd?'o':'smile',flip:1,armR:120});
 if(dd&&r<2.6)chirpFX(PO.board[0]+170,PO.board[1]-80,C((r-1.75)/.8),{txt:'DING!',col:'#ffe14d'});
 X.setTransform(1,0,0,1,0,0);if(r>.2&&r<1.7)tag(540,330,'CASE CLOSED ✓','#8ff07a',C((r-.2)/.25))});
// K — the clerk lifts a dusty parcel: GARY · DAY 14. Gary sweats.
sh(T('s5'),(t,r)=>{const up=eo(C((r-.3)/.8));camP(lerp(640,620,up),lerp(1120,1060,up),lerp(1.25,1.45,up),t,.25);
 postOffice(t,{num:48,clerk:()=>clerk(760,1430,.6,{t,eyes:'smug',mouth:'smirk',armL:150,armR:150})});
 parcelBox(700,lerp(1300,1170,up),.95,{label:'GARY',dusty:1});
 gary(560,1700,.7,{t,eyes:'wide',mouth:'o',sweat:1,armR:r>1.6?140:-30,holdR:r>1.6?(x,y)=>phoneH(x,y):null});
 X.setTransform(1,0,0,1,0,0);if(r>.5)tag(540,330,'NO. 48: GARY · DAY 14 😳','#ff8a7a',C((r-.5)/.25))});
sh(T('cta'),(t,r)=>endcard(t,r));
// cover (clean copy of A2)
sh(1000,(t,r)=>shotA2(t,3,1));
