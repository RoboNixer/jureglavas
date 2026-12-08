// 2026-12-08 16:00 POLICEMAN — "He remembered his mother-in-law's birthday. She called the police." (Officer Gary toon, good-deed satire)
// craft ladder (toonlib in-law kit): inlawPorch() frosty morning cottage front, parlour() mother-in-law's parlour (cuckoo clock, budgie, china cabinet, cards), curlersOn(), bdayCake(), inviteCard()
const BEN={hair:'afro',skin:'#c98a5e',hand:'#c98a5e',glasses:1,shirt:'#e0a526',pants:'#4a4f5a',shoes:'#2a2a2a'};
const MIL={hair:'bun',skin:'#f2c49c',hand:'#f2c49c',glasses:1,robe:'#d97aa8',pj:'#fff0f5',belt:'#a8457a',shirt:'#d97aa8',pants:'#fff0f5',shoes:'#ff9fc4'};
function ben(x,y,s,o={}){toon(x,y,s,Object.assign({},BEN,o))}
function mil(x,y,s,o={}){toon(x,y,s,Object.assign({},MIL,o));curlersOn(x,y,s,{flip:o.flip})}
function phoneH(x,y,s=1){glow(x,y-30,110*s,'130,240,160',.6);rr(x-22*s,y-70*s,44*s,76*s,10*s,'#1b1b1f',3);rr(x-17*s,y-64*s,34*s,62*s,5*s,'#bff3c8',0)}
function torch(t,x,y){X.save();X.translate(x,y);X.rotate(-1.4);rr(-14,-50,28,80,8,'#2a2a30',4);X.restore();X.save();X.globalCompositeOperation='screen';X.globalAlpha=.35;path(()=>{X.moveTo(x-20,y);X.lineTo(x-260,y-90);X.lineTo(x-260,y+60);X.closePath()},'#fff6b0',0);X.restore()}
function cal2019(x,y,s){X.save();X.translate(x,y);X.scale(s,s);X.rotate(-.06);rr(-70,-80,140,160,10,'#fff',5);rr(-70,-80,140,44,10,'#3c6fd6',5);txt('JAN',0,-58,24,'#fff',0);txt('2019',0,10,40,'#151515',0);for(let k=0;k<5;k++)rr(-54+k*24,44,16,12,2,'#ddd',0);X.restore()}
// ================= SHOTS =================
// A — 08:00 at her door: dolly back from the blue door as it opens on her (curlers + dressing gown); he grins with a cake; she dials 911
function shotA(t,r,cv){const pb=cv?1:eo(C((r-.1)/2.2));cam(lerp(600,540,pb),lerp(1080,1150,pb),lerp(1.75,1.3,pb),t,.2);
 inlawPorch(t,{open:cv?1:C((r-.2)/.6),ring:!cv&&r<.5});const call=cv||r>2.2;
 mil(600,1338,.64,{t,eyes:'wide',mouth:'o',armL:call?140:-30,holdL:call?(x,y)=>phoneH(x,y,.85):null,armR:-40});
 const by=1530;ben(360,by,.7,{t,eyes:'happy',mouth:'grin',armR:-70,armL:-70});bdayCake(372,by-.7*175,.42,{t,name:'MUM'});
 if(cv){cruiser(1040,1800,.62,{t,siren:1,flip:1});copWash(t,.2)}else if(r>2.7)copWash(t,.14*C((r-2.7)/.4));
 X.setTransform(1,0,0,1,0,0);if(!cv){if(r>.4&&r<2.3)tag(540,330,'HER BIRTHDAY · 08:00 🎂','#ffe14d',C((r-.4)/.25));if(r>=2.3)tag(540,330,'📞 911','#ff8a7a',C((r-2.3)/.2))}}
sh(0,(t,r)=>shotA(t,r,0));
// B — two-shot push-in: he rang the bell; she inspects the cake (poke, lifts it, checks under it)
sh(T('h2'),(t,r)=>{const pi=eo(C(r/3.6));cam(lerp(500,540,pi),lerp(1140,1120,pi),lerp(1.4,1.65,pi),t,.2);inlawPorch(t,{open:1,ring:r<1.2});
 const lift=C((r-2.4)/.6)*(1-C((r-3.6)/.5));mil(650,1340,.64,{t,eyes:r>1.2?'squint':'wide',mouth:r>1.2?'flat':'o',armL:r>1.2&&r<2.4?-95+Math.sin(t*10)*8:-30,armR:-40,tilt:r>2.4?-10:0});
 ben(400,1430,.66,{t,eyes:'happy',mouth:'grin',sweat:r>2.4,armR:-80,armL:-80,armL:r<1.2?(r<.8?150:20):-80});
 bdayCake(500,1430-.66*170-lift*120,.4,{t,name:'MUM',poke:r>1.6});
 X.setTransform(1,0,0,1,0,0);if(r>.3&&r<2.6)tag(540,330,'15 YEARS: FORGOTTEN 😬','#ff8a7a',C((r-.3)/.25));if(r>=2.6)tag(540,330,'TODAY: A CAKE?! 🎂','#ffe14d',C((r-2.6)/.25))});
// C — Gary's cruiser slides in, he storms up the path, tape round the cake, hands up
function shotC(t,r){const st=eo(C((r-.3)/.7));cam(lerp(640,580,eo(C(r/2.4))),lerp(1240,1180,eo(C(r/2.4))),lerp(1.0,1.12,eo(C(r/2.4))),t,.35);inlawPorch(t,{open:1});
 cruiser(lerp(1700,1010,eo(C(r/.6))),1800,.62,{t,siren:1,flip:1,speed:r<.6?1:0});
 mil(600,1338,.62,{t,eyes:'wide',mouth:'o',armL:140,holdL:(x,y)=>phoneH(x,y,.85),armR:-40});
 bdayCake(560,1380,.38,{t,name:'MUM'});if(r>1.0){policeTape(380,1330,760,1300,t);policeTape(380,1420,760,1400,t+.6)}
 ben(330,1540,.68,{t,eyes:'wide',mouth:'o',sweat:1,armL:150,armR:150});
 gary(lerp(1000,760,st),1600,.7,{t,eyes:'angry',mouth:'scream',talk:r>.4&&r<2.6?t:null,armR:-95,flip:1,walk:st<1?t:null});
 copWash(t,.22);if(r>.62&&r<.7)SHK=9;X.setTransform(1,0,0,1,0,0);if(r>1.1)tag(540,330,'CRIME SCENE: CAKE 🎂🚨','#ffe14d',C((r-1.1)/.25))}
sh(T('g1'),shotC);
// D — inside her parlour: the evidence file, last year's present = a 2019 calendar
sh(T('s1'),(t,r)=>{const op=eo(C((r-.3)/.6));cam(lerp(520,540,r/4),lerp(1060,1020,r/4),lerp(1.2,1.4,eo(C(r/3))),t,.2);parlour(t,{cards:3,cuckoo:r>2.6&&r<3.4?Math.sin((r-2.6)/.8*Math.PI):0});
 gary(700,1560,.62,{t,eyes:r>2.2?'wide':'squint',mouth:r>2.2?'o':'flat',flip:1,armR:-60});
 caseFile(470,1020,1.0,{open:op,title:'EVIDENCE · HER BIRTHDAY 2025',lines:['GIFT FOR HER:','1 CALENDAR','YEAR ON IT:','2019 📅'],photo:()=>cal2019(0,0,.8)});
 copWash(t,.08);X.setTransform(1,0,0,1,0,0);if(r>2.4)tag(540,330,'LAST YEAR: A 2019 CALENDAR','#ffe14d',C((r-2.4)/.25))});
// E — torch interrogation in front of the china cabinet; the cuckoo pops out on cue
sh(T('g2'),(t,r)=>{cam(lerp(500,540,r/2),lerp(1100,1080,r/2),lerp(1.4,1.6,eo(C(r/2))),t,.35);parlour(t,{cards:3,cuckoo:r>1.1&&r<1.8?Math.sin((r-1.1)/.7*Math.PI):0});
 ben(400,1520,.64,{t,eyes:'wide',mouth:'o',sweat:1,armL:150,armR:150});
 gary(lerp(720,640,eo(C(r/.5))),1540,.64,{t,eyes:'angry',talk:r<1.5?t:null,flip:1,tilt:-8,armR:-95,holdR:(x,y)=>torch(t,x,y)});copWash(t,.1)});
// F — he lifts his phone (push in) -> the wife's chat with Memopai: reminder for Ben, invite accepted
sh(T('s2'),(t,r)=>{cam(lerp(480,470,r),lerp(1160,1090,eo(C(r/1.4))),lerp(1.4,1.75,eo(C(r/1.4))),t,.2);parlour(t,{cards:3});
 ben(420,1520,.64,{t,eyes:'happy',mouth:'grin',armR:150,holdR:(x,y)=>{glow(x,y-40,140,'130,240,160',.6);rr(x-30,y-90,60,104,12,'#1b1b1f',4);rr(x-24,y-82,48,86,6,'#e9fbe9',0);avatar(x,y-50,16,3)}});
 gary(600,1540,.62,{t,eyes:'wide',mouth:'o',flip:1,armR:20})});
sh(T('s2')+1.6,(t,r)=>{cam(540,960,1,t,.2);burst('#5a7a9a','#6a8aaa',t*.3);NOFX=1;
 phoneUI(540,930,1.16,r,{sub:'his wife’s chat',typing:r>1.6&&r<2.1,list:[{a:.1,date:'SUN 15 NOV'},{a:.25,me:1,text:'Remind Ben on 8 Dec at 7:30: Mum’s birthday, get a cake 🎂',time:'21:04'},{a:1.2,me:0,text:'📨 Invite sent to Ben',time:'21:04'},{a:2.2,me:0,text:'✅ Ben tapped Accept · Tue 8 Dec · 7:30 🎂',time:'21:06'}]})});
// G — 7:30 street: the ping, he turns into the bakery, tracking shot as he carries the cake
sh(T('s3'),(t,r)=>{const w=eo(C((r-.9)/2.0));const mx=lerp(330,700,w);cam(lerp(360,660,w),1230,1.45,t,.3);dawnStreet(t,{});
 ben(mx,1450,.6,{t,walk:r>.9&&w<1?t:null,eyes:r<.25?'sleepy':'happy',mouth:r<.6?'o':'smile',armR:r<.9?140:-70,armL:-70,holdR:r<.9?(x,y)=>phoneH(x,y):null});
 if(r>.9)bdayCake(mx+12,1450-.6*175,.36,{t,name:'MUM'});
 X.setTransform(1,0,0,1,0,0);if(r<1.7)notif(338,C(r/.25),'Memopai','⏰ 7:30 · Mum’s birthday, get a cake 🎂');else tag(540,330,'HE BUYS IT HIMSELF ✅','#8ff07a',C((r-1.7)/.25))});
// H — case closed: tape comes off, she sits in her armchair with the cake lit... and gets her phone out
sh(T('s4'),(t,r)=>{const pb=eo(C(r/3.4));cam(lerp(440,500,pb),lerp(1120,1100,pb),lerp(1.35,1.5,pb),t,.25);parlour(t,{cards:4});
 bdayCake(600,1060,.36,{t,name:'MUM'});armchair(290,1560,.62,{});
 const ph=r>1.8;mil(290,1540,.6,{t,eyes:ph?'squint':'happy',mouth:ph?'smirk':'grin',armR:ph?100:-30,holdR:ph?(x,y)=>phoneH(x,y,.9):null,armL:-30});armchair(290,1560,.62,{front:1});
 ben(520,1540,.58,{t,eyes:'happy',mouth:'smile',flip:1});gary(690,1560,.6,{t,eyes:'happy',mouth:'smile',flip:1,armR:r<1.2?120:-40,holdR:r<1.2?(x,y)=>policeTape(x-60,y,x+60,y+30,t):null});
 X.setTransform(1,0,0,1,0,0);if(r>.3&&r<1.9)tag(540,330,'CASE CLOSED ✓','#8ff07a',C((r-.3)/.25));if(r>=1.9)tag(540,330,'NOW SHE HAS MEMOPAI 📱','#ffe14d',C((r-1.9)/.25))});
// I — his phone: her invite 'Every Sunday · 17:00 · Call me' -> he taps Accept; Gary gives a thumbs up
sh(T('s5'),(t,r)=>{cam(lerp(520,540,r/4),1080,lerp(1.3,1.42,r/4),t,.2);parlour(t,{cards:4,night:0});
 ben(355,1540,.64,{t,eyes:r>2.3?'happy':'wide',mouth:r>2.3?'smile':'o',sweat:r<2.3,armR:120});
 gary(735,1560,.64,{t,eyes:'happy',mouth:'grin',flip:1,armR:r>2.6?150:-40});
 X.setTransform(1,0,0,1,0,0);const up=eo(C((r-.2)/.5));inviteCard(540,lerp(1800,880,up),1.05,{p:1,tap:C((r-1.9)/.4)});
 if(r>2.6)tag(540,330,'GARY APPROVED 👍','#8ff07a',C((r-2.6)/.25))});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,3,1));
