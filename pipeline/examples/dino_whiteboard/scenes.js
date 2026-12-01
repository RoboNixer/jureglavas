// 2026-12-01 13:00 WHAT IS MEMOPAI — "Dad! I drew a dinosaur over Grandad's birthday... when was it again?" (Q: Does it speak my language? WHITEBOARD DOODLE)
// craft ladder: look7chalk.js WHITEBOARD kit (whiteBoard3, mkLine, mkText, wbSmudge, dinoDoodle, mkPhone, mkBubble, wbWipe)
const DAD={hair:'manbun',hairc:'#4a2c1a',tiec:'#4a2c1a',col:'#f3cfae',beard:1,jumper:'#e8742c'};
const KID={hair:'pigtails',hairc:'#f2c14e',col:'#f3cfae',lashes:1,pj:'#8fd0b0'};
const GD={hair:'bald',col:'#f0c8a8',beard:'#f2f2f2',jumper:'#3f6fb5'};
const BX0=170,BX1=790,BY0=500,BY1=980; // kitchen board (world)
function marker(x,y,rot=.4,c=MK_G){X.save();X.translate(x,y);X.rotate(rot);rr(-12,-50,24,70,8,'#f4f4f4',4);rr(-12,-62,24,18,6,c,3);X.restore()}
function phoneH(hx,hy,rot=-.15,on=0){X.save();X.translate(hx,hy-30);X.rotate(rot);if(on)glow(0,0,130,'130,240,160',.45);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,on?'#25d366':'#3a4a66',0);X.restore()}
function kitchen(t,o={}){kitchenIn3(t,{warm:o.warm});
 // wall shelf with jars + a plant for depth, wall clock
 rr(830,560,260,20,6,'#8a5e34',4);[['#e0453a',0],['#ffd23f',1],['#5aa060',2]].forEach(([c,i])=>{rr(850+i*70,480,52,80,10,c,4);rr(846+i*70,470,60,18,6,'#fff',3)});
 wclock(960,380,.6,o.h??8,o.m??10);
 // fridge on the far left edge (background)
 rr(-180,520,300,1100,24,'#e9eef2',6);rr(-180,900,300,8,0,'#c3cbd3',0);rr(90,620,14,160,7,'#9aa4ae',0);rr(90,960,14,220,7,'#9aa4ae',0);
 // counter
 rr(-200,1380,1500,60,10,'#c98b52',5);rr(-200,1440,1500,500,0,'#7fa9a0',4);for(let i=0;i<6;i++)rr(-160+i*240,1480,200,300,14,'#8fbab0',4);
 pmug(1000,1380,.7,'#2f6fd0');
 whiteBoard3(BX0,BY0,BX1,BY1,{t,magnets:[[230,540,'#ff5a7a'],[740,545,'#ffd23f']],photo:o.nophoto?null:[700,880]})}
// board contents for frame 1: smudged old notes under the dinosaur
function boardFrame1(t,dp,o={}){if(!o.clean){wbSmudge(420,600,360,70,1);if(!o.noTxt)mkText('GRANDAD 🎂 SA',395,600,54,1,MK_B);wbSmudge(380,610,300,60,1);}
 mkText('milk · bins',300,900,38,1,MK_K,'left');
 dinoDoodle(470,820,.82,dp,{t,fill:o.fill||0,hat:o.hat||0,roar:o.roar||0})}
// A: HOOK. tight on the board + kid finishing the dino, pull out to Dad frozen with a mug. Stake visible: red 'SAT? SUN? 3rd?'
function shotA(t,r,lab=1){const k=eio(C(r/3));if(lab===2)cam(560,640,.92,t,0);else cam(lerp(560,540,k),lerp(980,1080,k),lerp(1.14,1.0,k),t,.25);
 kitchen(t);boardFrame1(t,lerp(.82,1,C(r/.9)),{roar:C((r-.6)/.3)});
 const q=C((r-1.4)/1.2);mkText('SAT?',300,700,46,C(q*3),MK_R);mkText('SUN?',470,700,46,C(q*3-1),MK_R);mkText('3rd?',640,700,46,C(q*3-2),MK_R);
 sm(360,1830,.76,Object.assign({t,eyes:'happy',brow:'up',mouth:r<3.6?'open':'grin',talk:r<3.6?t:null,look:[.8,-.3],armL:r<1?lerp(150,170,Math.sin(t*14)*.5+.5):60,bendL:-30,holdL:(x,y)=>marker(x,y,.5),armR:20},KID));
 sm(760,1840,1.0,Object.assign({t,eyes:r>1.2?'wide':'open',brow:r>1.2?'worried':'flat',mouth:r>1.2?'o':'smile',sweat:r>2,look:[-.7,-.3],armR:110,bendR:-40,holdR:(x,y)=>pmug(x,y-10,.7,'#ffd23f'),armL:20,bendL:-10,lean:r>1.2?-4:0},DAD));
 if(lab===1)label3('You, Tuesday 😳',C((r-.2)/.3));}
sh(0,(t,r)=>shotA(t,r));
// B: push-in on the board: the dino covers the only copy, a red stamp ONLY COPY, Dad's head rises into frame scratching it
sh(T('f1')-.1,(t,r)=>{const k=eio(C(r/2.8));cam(lerp(560,480,k),lerp(820,760,k),lerp(1.2,1.35,k),t,.2);
 kitchen(t);boardFrame1(t,1,{noTxt:1});mkText('SAT?',300,700,46,1,MK_R);mkText('SUN?',470,700,46,1,MK_R);mkText('3rd?',640,700,46,1,MK_R);
 if(r>1.2)chStamp('ONLY COPY ❌',470,600,50,C((r-1.2)/.3),MK_R,-.08);
 const up=eo(C((r-.3)/.7));sm(660,lerp(2150,1690,up),.95,Object.assign({t,eyes:'wide',brow:'worried',mouth:'wavy',sweat:1,look:[-.6,-.6],armR:lerp(20,165,C((r-.9)/.3)),bendR:-120+Math.sin(t*16)*10,armL:20},DAD));});
// C: the eraser wipes the board clean, and the whiteboard becomes the explainer: phone doodle, '+ Memopai', NO NEW APP; Memo hops in
const C0=T('q1')-.15;
function wbC(t,r){whiteBoard3(BX0,BY0,BX1,BY1,{t,ghost:0,magnets:[[230,540,'#ff5a7a'],[740,545,'#ffd23f']]})}
sh(C0,(t,r)=>{const k=eio(C(r/3.6));cam(lerp(480,500,k),lerp(780,880,k),lerp(1.5,1.12,k),t,.15);
 kitchen(t,{nophoto:r>.7});
 if(r<.7){boardFrame1(t,1,{});wbWipe(BX0,BX1,620,260,C(r/.35));wbWipe(BX0,BX1,860,260,C((r-.3)/.35))}
 else{mkPhone(310,760,.95,C((r-.7)/.9),{bubble:'Remind me…'});
  mkArrowR(420,740,500,740,C((r-1.5)/.3));
  mkText('Memopai',630,700,52,C((r-1.7)/.4),MK_G);mkText('in WhatsApp',630,762,36,C((r-2.0)/.4),MK_K);
  mkText('NO NEW APP ✓',600,880,44,C((r-2.6)/.4),MK_B)}
 memo(640,1330,.75,{t,hop:C((r-1.0)/.6),wave:r>1.8?t:0,glow:1});
 label3('Memopai 💬 = WhatsApp contact',C((r-.9)/.3));});
function mkArrowR(ax,ay,bx,by,p){mkLine([[ax,ay],[bx,by]],p,9,MK_K,77);if(p>.8){mkLine([[bx-26,by-18],[bx,by],[bx-26,by+18]],C((p-.8)/.2),9,MK_K,79)}}
// D: Q&A header 'Does it speak my language?', four marker bubbles EN / HR / BS / SR draw themselves, a big green YES; crane across the board
sh(T('q2')-.1,(t,r)=>{const k=eio(C(r/4.2));cam(lerp(420,560,k),lerp(700,820,k),lerp(1.32,1.15,k),t,.12);
 kitchen(t);wbC(t,r);
 mkBubble(330,630,280,110,C((r-.4)/.7),MK_B,'EN','Remind me…',{tail:-1});
 mkBubble(630,630,280,110,C((r-1.0)/.7),MK_R,'HR','Podsjeti me…',{tail:1});
 mkBubble(330,850,280,110,C((r-1.6)/.7),MK_P,'BS','Podsjeti me…',{tail:-1});
 mkBubble(630,850,280,110,C((r-2.2)/.7),MK_O,'SR','Podseti me…',{tail:1});
 if(r>3.0)chStamp('YES ✓',480,740,80,C((r-3.0)/.3),MK_G,-.1);
 memo(lerp(820,700,eo(C(r/1))),1330,.62,{t,hop:C((r-3.0)/.5),glow:1});
 qBubble3('Does it speak my language? 🌍',C(r/.25));});
// E: the chat as the hero, in Croatian: message -> ✅ reply; steps3 step 1
sh(T('s1')-.15,(t,r)=>{NOFX=1;X.fillStyle='#e8f3ee';X.fillRect(-500,-500,2200,3000);
 for(let k=0;k<18;k++){X.globalAlpha=.10;circ((k*197)%1080,(k*331+t*40)%1920,30+(k%4)*20,'#25a35a',0)}X.globalAlpha=1;
 const q=r+.3;phoneUI(540,950,1.0,q,{list:[{a:.2,me:1,text:'Subota u 9, podsjeti me: djedov rođendan 🎂',time:'19:12'},{a:1.6,me:0,text:'✅ Sub 5.12. · 09:00 🎂',time:'19:12'}]});
 steps3(1,C((r-.1)/.3),{labels:['You text it in Croatian 💬','It pings on time ⏰','You call Grandad ✅']});});
// F: Saturday 09:00, warm kitchen: the ping lands, Dad grabs the phone and video-calls Grandad (laptop), Grandad beams in a party hat
const F0=T('s2')-.1;
function gdCam(tt,o){const g=X.createLinearGradient(0,-400,0,0);g.addColorStop(0,'#ffe6b0');g.addColorStop(1,'#f3c98a');X.fillStyle=g;X.fillRect(-300,-420,600,420);
 rr(-240,-360,120,90,6,'#fff',4);rr(-230,-350,100,70,4,'#9fd0ff',0);
 sm(0,500,.72,{t:tt,eyes:'happy',brow:'up',mouth:'grin',talk:o.talk?tt:null,look:[0,.1],armR:150,bendR:-10+Math.sin(tt*8)*20,armL:20,...GD});partyHat3(0,-310,.48,-.1)}
sh(F0,(t,r)=>{const k=eio(C(r/3.2));cam(lerp(600,540,k),lerp(1060,1120,k),lerp(1.12,1.0,k),t,.2);
 kitchen(t,{warm:1,h:9,m:0});glow(900,500,380,'255,225,160',.35);
 boardFrame1(t,1,{});
 const call=r>1.1;
 videoCall3(400,1400,.8,{t,name:'Grandad',time:'SAT 09:01',fn:tt=>{if(call)gdCam(tt,{talk:1});else{X.fillStyle='#1f2633';X.fillRect(-300,-420,600,420)}}});
 sm(790,1860,.95,Object.assign({t,eyes:r<.9?'wide':'happy',brow:'up',mouth:call?'open':'o',talk:call?t:null,look:[call?-.7:-.2,.1],armR:call?60:120,bendR:call?-40:-90,holdR:(x,y)=>phoneH(x,y,-.2,1),armL:call?150:20,bendL:call?-20+Math.sin(t*7)*14:-10},DAD));
 if(r<1.2)notif(338,C((r-.1)/.25)*(1-C((r-1.0)/.2)),'Memopai','⏰ 09:00 · 🎂 Djedov rođendan');
 else steps3(r<2.1?2:3,C((r-1.2)/.25),{labels:['You text it in Croatian 💬','It pings on time ⏰','You call Grandad ✅']});});
// G: PAYOFF = frame 1 reversed: same board, the dino in a party hat + fill, kid adds HAPPY BDAY DJED, Dad laughing with his mug
sh(T('p1')-.3,(t,r)=>{const k=eio(C(r/3));cam(lerp(500,540,k),lerp(900,1080,k),lerp(1.3,1.0,k),t,.25);
 kitchen(t,{warm:1,h:9,m:20});glow(900,500,380,'255,225,160',.35);
 boardFrame1(t,1,{fill:1,hat:C((r-.3)/.4),clean:1});
 mkText('HAPPY BDAY DJED!',370,580,44,C((r-.6)/1.2),MK_R);
 sm(360,1830,.76,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.6,-.4],armL:lerp(150,165,Math.sin(t*12)*.5+.5),bendL:-30,holdL:(x,y)=>marker(x,y,.5,MK_R),armR:20},KID));
 sm(760,1840,1.0,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[-.6,-.2],armR:110,bendR:-40,holdR:(x,y)=>pmug(x,y-10,.7,'#ffd23f'),armL:20},DAD));
 if(r>.5)label3('You, sorted 😌',C((r-.5)/.3));});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,2.8,2));
// label-free stills for the grid post (t>=2000)
var NOOV=0;{const _l=label3,_q=qBubble3,_s=steps3,_n=notif;label3=(...a)=>{if(!NOOV)_l(...a)};qBubble3=(...a)=>{if(!NOOV)_q(...a)};steps3=(...a)=>{if(!NOOV)_s(...a)};notif=(...a)=>{if(!NOOV)_n(...a)};}
sh(2000,(t,r)=>{NOOV=1;S[0].fn(t,2.8)});
sh(2001,(t,r)=>{NOOV=1;S[3].fn(t,4.0)});
sh(2002,(t,r)=>{NOOV=1;S[5].fn(t,2.6)});
sh(2003,(t,r)=>{NOOV=1;S[6].fn(t,2.8)});
sh(2004,(t,r)=>{NOOV=1;S[2].fn(t,3.6)});
