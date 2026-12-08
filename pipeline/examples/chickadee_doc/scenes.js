// 2026-12-08 10:00 FUN FACT — "Mum! The bus is leaving... you forgot to sign my trip slip!" (chickadee: thousands of seeds, each in a different spot)
// EXPERIMENT: the INTERACTIVE viewer memory test returns (chimp 1,021 was the only FUN FACT hit with one): 3 seeds go into 9 bark holes, snow covers them, 'Which three?' + 1.3 s silence, reveal.
// + a whole-place MOVING frame 1 (the school coach pulling away full of waving kids, Mia left on the pavement with the unsigned slip) + first SNOOZE in FUN FACT.
// craft ladder: look3 robin3 sp:'chick' (black-capped chickadee), coach3() school coach with waving kids, tripSlip3() permission slip (signed stroke, NOT SIGNED stamp); look4doc v12 cacheTrunk() viewer memory test + docForest()
const MUM=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bun',hairc:'#7a3a1e',col:'#f2c9a0',jumper:'#7a5cc8',lashes:1,seed:4.1},o));
const MIA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'braids',hairc:'#2a1a12',beadc:'#ffd23f',col:'#8d5a3b',jumper:'#e8483b',lashes:1,seed:9.3},o));
const LAB=['You voice-note Memopai 💬','20:00: ping ⏰','Slip signed ✅'];
const GY=1560;
function street(t){const _pb=pblur;pblur=(px,f)=>f();snowStreet3(t,{});pblur=_pb;}
function fgPave(){const g=X.createLinearGradient(0,1700,0,1920);g.addColorStop(0,'#e9eef4');g.addColorStop(1,'#cfd7e0');X.fillStyle=g;X.fillRect(-800,1720,2800,400);X.fillStyle='#b8c2ce';X.fillRect(-800,1712,2800,14);}
function chip(txt,p,o={}){if(p<=0)return;X.save();X.setTransform(1,0,0,1,0,0);const k=sp(C(p)*1.6,12,.45),y=o.y||392;X.translate(540,y);X.scale(Math.max(0,k),Math.max(0,k));
 X.font="900 46px Inter,'Noto Color Emoji'";const w=Math.min(X.measureText(txt).width+70,740);rr(-w/2,-46,w,92,46,o.bg||'#14203a',6);X.textAlign='center';X.textBaseline='middle';X.fillStyle=o.col||'#fff';X.fillText(txt,0,4,w-50);X.restore()}
const slipIn=(o)=>(x,y)=>tripSlip3(x+10,y-120,.5,Object.assign({rot:-.12},o));
function schoolBag(x,y,s,t){X.save();X.translate(x,y);X.scale(s,s);gshadow(0,6,150,.25);rr(-130,-260,260,260,40,'#2f7ae0',7);rr(-100,-120,200,100,24,'#2563c4',5);rr(-60,-300,120,60,30,'rgba(0,0,0,0)',7);
 X.save();X.translate(40,-250);X.rotate(.18+Math.sin(t*2)*.03);rr(-70,-120,140,170,6,'#fffdf5',6);rr(-55,-105,110,22,4,'#2f5fb0',0);X.restore();X.restore();}
// A: HOOK. close on Mia + the slip, pull out: the coach pulls away full of waving kids, Mum runs out in slippers
sh(0,(t,r)=>{const k=eio(C((r-.3)/2.4));cam(lerp(420,560,k),lerp(1250,1180,k),lerp(1.55,1.0,k),t,.5);street(t);
 coach3(lerp(600,760,eio(C(r/4.2))),GY,.5,{t,drive:1,exhaust:1,sign:'SCIENCE MUSEUM'});
 fgPave();
 if(r>1.6)MUM(lerp(1060,780,eo(C((r-1.6)/1.4))),1820,.82,t,{flip:1,look:[-1,-.2],eyes:'wide',brow:'worried',mouth:'o',walk:r<3?t*1.4:null,armR:120,bendR:-60,holdR:(x,y)=>{rr(x-22,y-48,44,50,8,'#fff',5)},sweat:1});
 MIA(330,1830,.86,t,{look:r<2?[-.2,-.1]:[1,-.1],eyes:'wide',brow:'worried',mouth:r<3.9?'open':'frown',talk:r<3.9?t:0,armR:lerp(40,120,eo(C(r/.5))),bendR:-30,holdR:slipIn({}),armL:-20,bendL:30,tear:r>2.8});
 if(r>2.6)label3('Your kid, 8:45 🚌',C((r-2.6)/.3));});
// B: every night: the slip pokes out of her school bag; YOU on the sofa, phone glow; day chip flips MON..SUN, 'tonight...'
sh(T('f1')-.08,(t,r)=>{const k=eo(C(r/3.6));cam(lerp(420,560,k),lerp(1300,1180,k),lerp(1.3,1.02,k),t,.4,lerp(-6,0,eo(r/.4)));lounge3(t,{night:1,cal:0});
 schoolBag(250,1640,.9,t);
 MUM(640,1640,.84,t,{look:[-.1,.5],eyes:'open',lid:.35,brow:'flat',mouth:r>1.6?'open':'smile',talk:r>1.6&&r<2.6?t:0,armR:110,bendR:-110,holdR:(x,y)=>{rr(x-26,y-52,52,92,10,'#222',5);rr(x-20,y-46,40,78,6,'#7cc8ff',0);glow(x,y-10,90,'140,200,255',.35)},armL:40,bendL:-40});
 const days=['MON','TUE','WED','THU','FRI','SAT','SUN'],di=Math.min(6,Math.floor(C(r/3.3)*7));
 chip('📅 '+days[di]+' · 21:00 · still not signed',C(r/.3),{y:400});
 if(r>1.6){X.setTransform(1,0,0,1,0,0);kinWord('"TONIGHT." 🙃',540,640,104,r-1.6,{bg:'#ffd23f',col:'#151515',rot:-.05});}});
// C: documentary: snowy dawn forest, a chickadee tucks seeds into the bark one by one; pins pop over every trunk = thousands of spots
sh(T('b1')-.08,(t,r)=>{const k=eio(C(r/5.4));cam(lerp(540,560,k),lerp(820,1180,k),lerp(1.35,1.0,k),t,.3,lerp(5,0,eo(r/.5)));docForest(t,{});
 const tr=[[300,1500,70],[760,1520,90]];for(const[x,y,w]of tr){rr(x-w/2,300,w,y-300,20,'#efece4',7);X.fillStyle='#2a2a2a';for(let q=0;q<10;q++){X.beginPath();X.ellipse(x-w/4+rnd(q+x)*w/2,360+q*110,w*.3,5,0,0,7);X.fill()}}
 const pins=[];for(let q=0;q<26;q++)pins.push([q%2?760+(rnd(q)-.5)*60:300+(rnd(q)-.5)*40,420+rnd(q+5)*1000]);
 pins.forEach((p,q)=>docPin(p[0],p[1],C((r-1.4-q*.12)/.3)));
 robin3(lerp(560,520,eo(C(r/1.2))),lerp(980,1060,eo(C(r/1.2))),1.0,{t,sp:'chick',peck:r>1.2&&r<3.8?t:null,look:[1,.2],hop:r<1.0?r:null});
 line([[420,1070],[700,1050]],14,'#5a4030');docSeed(600,1030,1.3,.4);
 docChip('🐦 Black-capped chickadee · North America',C((r-.3)/.4),{y:318});
 if(r>3.6)docWord('THOUSANDS 😮',540,1300,104,r-3.6,{key:1,bg:'#14203a'});
 docSnow(t,60,{a:.7});});
// D: VIEWER TEST: 9 bark holes, 3 seeds drop in, snow covers them all, '?' pulses, countdown, then the reveal
const TD0=T('b2')-.1;
sh(TD0,(t,r)=>{NOFX=0;cam(540,lerp(1060,1020,eo(r/6)),lerp(1.06,1.0,eo(r/6)),t,.2);docForest(t,{});
 const drop=C((r-.9)/1.8),cover=C((r-3.0)/.5),reveal=C((r-5.7)/.8);
 cacheTrunk(540,1060,.95,{t,seeds:[1,5,6],drop,cover,reveal,q:1});
 robin3(lerp(640,700,eo(C(r/1))),540,.62,{t,sp:'chick',look:[-.6,.6],hop:r>5.7&&r<6.2?r:null,mood:reveal>0?'happy':null});
 if(r<3.0)docChip('🧠 Watch: 3 seeds go in',C((r-.2)/.3),{y:318});
 else if(reveal<=0){const cd=Math.max(1,3-Math.floor((r-4.3)/.5));docChip('🧠 YOUR TURN: which 3?'+(r>4.3?'  '+cd+'…':''),C((r-3.0)/.3),{y:318,bg:'#ff7a1a'});}
 else docPill('🐦 CHICKADEE: THOUSANDS ✓',540,420,52,reveal*1.5,{bg:'#2bb673',col:'#fff'});
 docSnow(t,40,{a:.6});});
// E: Memopai beat: voice note + transcript + ✅ reply
sh(T('s1')+.85,(t,r)=>{NOFX=1;docBg('#2a1f5c','#4b3a9a','#7a5cc8');cam(540,lerp(990,960,eo(r/3)),lerp(.97,1.0,eo(r/3)),t,.3,lerp(2,0,eo(r/1.2)));
 phoneUI(540,1070,1.0,r-.2,{typing:r>3.0&&r<3.5,list:[{a:-1,date:'NEXT TRIP · TODAY 15:40'},{a:.3,me:1,voice:1,dur:'0:03',pl:C((r-.3)/1.4),time:'15:40'},{a:1.5,me:1,text:'"Tonight at 8, remind me: sign Mia\'s trip slip ✍️"',time:'15:40'},{a:3.5,me:0,text:'✅ Got it! Today · 20:00 · Sign Mia\'s trip slip ✍️',time:'15:40'}]});
 steps3(1,C((r-.2)/.3),{labels:LAB});});
// F: 20:00 ping on the sofa -> 'snooze' -> 20:10 ping again -> she signs the slip
sh(T('s2')-.1,(t,r)=>{const k=eio(C(r/4));cam(lerp(560,600,k),lerp(1200,1250,k),lerp(1.12,1.3,k),t,.35);lounge3(t,{night:1,cal:0});schoolBag(250,1640,.9,t);
 const sign=C((r-3.0)/.8);
 MUM(640,1640,.84,t,{look:sign>0?[-.4,.6]:[-.1,.5],eyes:r>2.4?'open':'open',lid:r<1.5?.3:0,brow:r>2.4?'up':'flat',mouth:r>2.4?'smile':'o',armR:110,bendR:-110,holdR:sign>0?(x,y)=>{tripSlip3(x-60,y-30,.42,{signed:sign,rot:-.08})}:(x,y)=>{rr(x-26,y-52,52,92,10,'#222',5);rr(x-20,y-46,40,78,6,'#7cc8ff',0)},armL:40,bendL:-40});
 notif(338,C((r-.1)/.3)*(1-C((r-1.15)/.2)),'Memopai',"⏰ 20:00 · Sign Mia's trip slip ✍️");
 if(r>1.25&&r<2.2){X.setTransform(1,0,0,1,0,0);kinWord('snooze 😴',540,640,100,r-1.25,{bg:'#14203a',col:'#fff',rot:-.04});}
 notif(338,C((r-2.2)/.3)*(1-C((r-3.4)/.2)),'Memopai',"⏰ 20:10 · Sign Mia's trip slip ✍️");
 if(r>3.4)steps3(2,C((r-3.4)/.3),{labels:LAB});});
// G: payoff = frame-1 street reversed: coach parked, door open, Mia hops on with the signed slip, Mum waves
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/2.6));cam(lerp(520,560,k),lerp(1300,1220,k),lerp(1.15,1.0,k),t,.3);street(t);
 coach3(620,GY,.5,{t,drive:0,door:1,kids:5,sign:'NEXT TRIP · ZOO 🦁'});
 fgPave();MUM(780,1820,.82,t,{flip:1,look:[-1,-.2],eyes:'happy',brow:'up',mouth:'grin',armR:150,bendR:-20,armL:20});
 MIA(lerp(330,520,eo(C(r/2))),lerp(1830,1600,eo(C((r-1.2)/.8))),lerp(.86,.6,eo(C((r-1.2)/.8))),t,{look:[1,-.2],eyes:'happy',brow:'up',mouth:'grin',armR:130,bendR:-20,holdR:slipIn({signed:1}),walk:r<2?t:null});
 if(r<1.5)steps3(3,C((r-.1)/.3),{labels:LAB});else chip('🔁 Next trip: on the bus ✅',C((r-1.5)/.3),{y:400});});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean frame-1 picture, pulled out
sh(1000,(t,r)=>{cam(560,1180,1.0,1.1,0);street(1.1);coach3(700,GY,.5,{t:1.1,drive:1,exhaust:1,sign:'SCIENCE MUSEUM'});fgPave();
 MUM(800,1820,.82,1.1,{flip:1,look:[-1,-.2],eyes:'wide',brow:'worried',mouth:'o',armR:120,bendR:-60,holdR:(x,y)=>{rr(x-22,y-48,44,50,8,'#fff',5)},sweat:1});
 MIA(330,1830,.86,1.1,{look:[1,-.1],eyes:'wide',brow:'worried',mouth:'open',armR:120,bendR:-30,holdR:slipIn({}),armL:-20,bendL:30});});
