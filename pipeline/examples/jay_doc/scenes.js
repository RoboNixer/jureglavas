// 2026-12-05 10:00 FUN FACT — "Mum! Dad's out of coffee... he's talking to the toaster!" (scrub-jays plan tomorrow's breakfast tonight; Nature 2007)
// EXPERIMENT: SCOREBOARD frame 1 (chip '🐦 JAY 1 · DAD 0', the Chimp hit's score device) on the home sight gag; feature = VOICE NOTE.
// craft ladder: look3 coffeeJar3()/toaster3()/zzzWords3(); look4doc v9 scrubJay() + docAviary() (two-room experiment set, AV coords)
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'spike',hairc:'#c0562a',beard:1,col:'#f1c9a5',pj:'#7fa7d9',seed:3.3},o));
const KID=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'braids',hairc:'#1c1410',beadc:'#ff5a7a',col:'#8a5a3a',jumper:'#f2c14e',lashes:1,seed:8.2},o));
const LAB=['You voice-note Memopai 🎤','Fri 17:30: ping ⏰','Coffee bought ✅'];
const FY=1760; // feet line in the kitchen
function scoreChip(dad,p,o={}){if(p<=0)return;X.save();X.setTransform(1,0,0,1,0,0);const k=sp(C(p)*1.6,12,.45),y=o.y||392;X.translate(540,y);X.scale(Math.max(0,k),Math.max(0,k));
 X.font="900 52px Inter,'Noto Color Emoji'";const s1='🐦 JAY 1',s2=' · ',s3='DAD '+dad;const w=X.measureText(s1+s2+s3).width+70;rr(-w/2,-50,w,100,50,'#14203a',6);
 X.textAlign='left';X.textBaseline='middle';let x=-w/2+35;X.fillStyle='#7fc6ff';X.fillText(s1,x,4);x+=X.measureText(s1).width;X.fillStyle='#fff';X.fillText(s2,x,4);x+=X.measureText(s2).width;X.fillStyle=dad?'#7cf0a0':'#ff8a5a';X.fillText(s3,x,4);X.restore()}
// the jay outside the kitchen window with its nut stash on the snowy ledge
function jayOut(t,o={}){return ()=>{for(let k=0;k<(o.nuts??7);k++)ell(560+(k%4)*22+(k>3?11:0),872-(k>3?14:0),11,8,'#c99a5a',3);scrubJay(470,880,.55,{t,peck:o.peck?t:0,look:o.look||[1,0],mood:o.mood,hop:o.hop?t*.5:null});}}
function kitch(t,o={}){kitchenIn3(t,{clock:o.clock||[7,2],outside:jayOut(t,o.jay||{}),warm:o.warm});toaster3(745,1180,.95,{pop:o.pop||0,face:o.tface});
 if(o.night){X.save();X.globalAlpha=.42;X.fillStyle='#0d1838';X.fillRect(-2000,-2000,5000,5000);X.restore();glow(540,300,500,'255,210,140',.35);}}
function bean(x,y,t){const u=(t*1.1)%1;X.save();X.globalAlpha=1-u*.6;X.translate(x,y+u*120);X.rotate(u*8);ell(0,0,10,7,'#4a2c18',3);X.restore();}
const ZJ=t=>(x,y)=>{coffeeJar3(x,y-12,.62,{rot:Math.PI,fill:0,t,lid:0});bean(x,y+120,t);};
const zombie=(t,r)=>({eyes:'closed',lid:.8,brow:'sad',mouth:'wavy',talk:t,tilt:6+Math.sin(t*1.3)*3,lean:8});
// A: HOOK. tight on the upside-down empty jar over the toaster, pull out: zombie dad mumbling at the toaster, kid points; jay + stash outside; score chip
sh(0,(t,r)=>{const k=eio(C((r-.2)/2.4));cam(lerp(640,560,k),lerp(1060,1130,k),lerp(1.55,1.0,k),t,.4);kitch(t,{jay:{peck:1},tface:1});
 DAD(510,FY,.98,t,Object.assign(zombie(t,r),{look:[1,.2],armR:lerp(130,138,Math.sin(t*2)*.5+.5),bendR:-30,armL:20,bendL:20,holdR:ZJ(t)}));
 zzzWords3(600,760,'mmorning...',C((r-.4)/.3),t);
 KID(250,FY,.78,t,{look:[1,-.2],eyes:'wide',brow:'up',mouth:r<3.6?'open':'grin',talk:r<3.6?t:0,armR:lerp(30,85,eo(C(r/.4))),bendR:0,armL:-20,bendL:30});
 scoreChip(0,C((r-.6)/.3));});
// B: Thursday night: same kitchen, dark; dad shakes the nearly-empty jar, taps his head 'I'll remember'; push-in
sh(T('f1')-.08,(t,r)=>{const k=eo(C(r/3));cam(lerp(560,560,k),lerp(1130,1080,k),lerp(1.05,1.3,k),t,.4,lerp(-6,0,eo(r/.4)));kitch(t,{night:1,clock:[21,40]});
 const sh_=r<1.4?Math.sin(t*22)*.25:0;
 DAD(510,FY,.98,t,{look:[.3,-.2],eyes:r>1.6?'happy':'open',brow:r>1.6?'smug':'up',mouth:r>1.6?'smirk':'o',armR:lerp(70,95,eo(C(r/.5))),bendR:-60,holdR:(x,y)=>coffeeJar3(x,y+10,.62,{rot:sh_,fill:.06,t}),armL:r>1.5?168:20,bendL:r>1.5?-135:20});
 if(r>1.3)label3('You, Thursday 😌',C((r-1.3)/.3));});
// C: the Cambridge aviary by day: two rooms, A with breakfast + sunlight, B empty bowl; the jay pecks breakfast in A; camera pans A -> B
sh(T('b1')-.08,(t,r)=>{const k=eio(C(r/3.8));cam(lerp(440,620,k),lerp(990,980,k),lerp(1.2,1.12,k),t,.3,lerp(8,0,eo(r/.5)));docAviary(t,{night:0,bowlA:1,bowlB:0,cacheA:0,cacheB:0});
 scrubJay(AV.ax-70,AV.floor-36,.8,{t,peck:r<2.2?t:0,look:[1,.4],hop:r>2.2&&r<2.8?t:null});
 scrubJay(AV.bx-40,AV.perch,.66,{t:t+1,flip:1,look:[-1,.3]});
 docChip('Western scrub-jay · Cambridge lab',C((r-.2)/.4));
 if(r>1.0)docPill('BREAKFAST ☀️',AV.ax,720,40,r-1.0,{bg:DOC_OR,col:'#fff'});
 if(r>2.3)docPill('NO BREAKFAST',AV.bx,720,40,r-2.3,{bg:'#5b6b82',col:'#fff'});});
// D: night: the jay flies nuts from A into B and buries them in B's sand tray (cache count climbs); then whip home to the zombie dad, score pulses
sh(T('b2')-.08,(t,r)=>{const sw=2.7;
 if(r<sw){const k=eio(C(r/2.6));cam(lerp(560,640,k),lerp(1000,1010,k),lerp(1.1,1.22,k),t,.3);const nB=Math.min(12,Math.floor(C((r-.4)/2.0)*12));
  docAviary(t,{night:1,bowlA:.15,bowlB:0,cacheA:1,cacheB:nB});
  const u=(r*1.3)%1,fx=lerp(AV.ax,AV.bx+70,eio(u)),fy=lerp(AV.perch,AV.floor-60,u)-Math.sin(u*Math.PI)*260;
  scrubJay(fx,fy,.72,{t,fly:u<.85,carry:u<.85?'nut':0,look:[1,.3],peck:u>.85?t:0});
  docPill('PLANNED TOMORROW 🧠',540,1250,50,r-.9,{bg:DOC_OR,col:'#fff'});if(nB>0)docPill('🥜 '+nB+' hidden',AV.bx+40,1090,40,1,{bg:'#14203a',col:'#fff'});}
 else{const rr2=r-sw,k=eo(C(rr2/1.2));cam(lerp(660,620,k),lerp(1080,1070,k),lerp(1.6,1.4,k),t,.4,lerp(-8,0,eo(rr2/.3)));kitch(t,{jay:{peck:1},tface:1});
  DAD(510,FY,.98,t,Object.assign(zombie(t,rr2),{look:[1,.2],armR:134,bendR:-30,armL:20,bendL:20,holdR:ZJ(t)}));
  scoreChip(0,.6+C(rr2/.3)*.4,{y:430});}});
// E: Memopai beat: Thursday-night voice note -> ✅ Fri 17:30
sh(T('s1')-.1,(t,r)=>{NOFX=1;docBg('#0d3b30','#125c48','#1d8566');cam(540,lerp(990,960,eo(r/3)),lerp(.97,1.0,eo(r/3)),t,.3,lerp(2,0,eo(r/1.2)));
 phoneUI(540,1070,1.0,r-.3,{typing:r>3.0&&r<3.6,list:[{a:-1,date:'THURSDAY'},{a:.5,me:1,voice:1,pl:C((r-1.0)/1.6),dur:'0:03',time:'21:40'},{a:3.6,me:0,text:"✅ Got it! Friday · 17:30 · Buy coffee ☕",time:'21:40'}]});
 steps3(1,C((r-.2)/.3),{labels:LAB});});
// F: Friday 17:30, dusk street: dad walks home (tracking), it pings, then he's holding a full jar of coffee
sh(T('s2')-.1,(t,r)=>{const wx=lerp(260,560,eo(C(r/3.4)));cam(lerp(420,600,eo(C(r/3.4))),1150,1.12,t,.35);const _pb=pblur;pblur=(px,f)=>f();street3(t,{dusk:1});pblur=_pb;
 const got=r>2.0;DAD(wx,FY,.98,t,{walk:r<3.2?t:null,look:[1,0],eyes:'open',brow:got?'up':'flat',mouth:got?'grin':'smile',jumper:'#3a4d6b',pj:0,
  armR:got?150:80,bendR:got?10:-90,holdR:got?(x,y)=>coffeeJar3(x,y+20,.6,{fill:1,t}):(x,y)=>{rr(x-22,y-70,44,80,10,'#222',5);rr(x-16,y-62,32,60,6,'#5ad1a0',0)}});
 notif(338,C((r-.1)/.3)*(1-C((r-1.7)/.25)),'Memopai',"⏰ 17:30 · Buy coffee ☕");
 if(r>1.8)steps3(2,C((r-1.8)/.3),{labels:LAB});});
// G: payoff in frame-1 framing: Saturday morning, dad awake with a steaming mug, toast pops, jay eats too, score 1-1
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/2.6));cam(lerp(560,560,k),lerp(1130,1110,k),lerp(1.0,1.08,k),t,.3);kitch(t,{warm:1,pop:eo(C((r-.6)/.25)),jay:{peck:1,mood:'happy'}});
 DAD(510,FY,.98,t,{look:[-1,0],eyes:'happy',brow:'up',mouth:'smile',armR:95,bendR:-60,holdR:(x,y)=>mug3(x,y+30,.7,{t}),armL:20,bendL:20,tilt:Math.sin(t*2)*2});
 KID(250,FY,.78,t,{look:[1,0],eyes:'happy',brow:'up',mouth:'grin',armL:150,bendL:20,armR:150,bendR:20});
 if(r<1.3)steps3(3,C((r-.1)/.3),{labels:LAB});else scoreChip(1,C((r-1.3)/.3));});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): frame-1 picture, clean
sh(1000,(t,r)=>{cam(560,1130,1.0,t,0);kitch(1.2,{jay:{},tface:1});
 DAD(510,FY,.98,1.2,Object.assign(zombie(1.2,0),{look:[1,.2],armR:134,bendR:-30,armL:20,bendL:20,holdR:ZJ(1.2)}));
 KID(250,FY,.78,1.2,{look:[1,-.2],eyes:'wide',brow:'up',mouth:'open',armR:85,bendR:0,armL:-20,bendL:30});});
