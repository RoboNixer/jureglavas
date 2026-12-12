// 2026-12-12 18:00 FUN FACT 2 — 'For 335 years, they were at war. Everyone forgot to make peace.' PAPER CUT-OUT sea (look6paper kit: seaP, islandP, shipP, cannonP, scrollP, gullP)
const YOU={hair:'braids',hairc:'#2a1a12',beadc:'#ffd23f',col:'#8a5a3c',lashes:1,jumper:'#e85d3f',limb:'#2a1d14'};
const GUARD={cap:'#2c3e66',jumper:'#2c3e66',limb:'#2a1d14',beard:1};
const CAPT={hair:'quiff',hairc:'#c9a36a',jumper:'#ae1c28',limb:'#2a1d14'};
const AMB={hair:'bald',suit:1,jumper:'#22304f',tie:'#ae1c28',col:'#f3cfae',limb:'#2a1d14'};
const HZ=1000;
function miaAv(x,y,r){r*=.82;circ(x-8,y,r,'#f2b134',0);txt('M',x-8,y+2,r,'#fff',0,'900 ')}
function phoneH(x,y,on){X.save();X.translate(x,y);X.rotate(-.15);if(on)glow(0,0,120,'130,240,160',.45);rr(-34,-60,68,120,12,'#1b1b1f',4);rr(-27,-50,54,100,7,on?'#25d366':'#7fa6d6',0);X.restore()}
// A: HOOK. Crane down from the sky onto the island: an old cannon with a bird's nest in it, a guard dozing, a Dutch ship drifting on the horizon
function shotA(t,r,cv){const q=pq(r),tq=pq(t),p=cv?1:eio(C(r/5));
 if(cv)cam(520,820,1.12,t,0);else cam(lerp(560,470,p),lerp(760,1180,p),lerp(1.0,1.22,p),t,.3);
 seaP(t,{hz:HZ,mid:(t)=>{shipP(lerp(980,760,C(r/6)),HZ+40,.34,{t,flip:1});gullP(300+Math.sin(t*.7)*120,620,.9,t);gullP(700+Math.cos(t*.5)*90,520,.7,t+1)},
  mid2:(t)=>{islandP(440,HZ+330,1.05,{t,lx:-150});cannonP(470,HZ+190,.82,{nest:1,t:tq});
   cutout(()=>sm(640,HZ+250,.52,Object.assign({t:tq,eyes:'closed',brow:'flat',mouth:'smile',tilt:-.12+pjit(r),armL:20,armR:-20,bendL:-30,bendR:30},GUARD)),{d:8});
   if(!cv){const z=(t*.8)%1;X.save();X.globalAlpha=1-z;txt('z',690+z*40,HZ-140-z*90,40+z*20,'#fff',0,'900 ');X.restore()}}});
 paperGrain();
 if(!cv)paperTag('AT WAR: 335 YEARS',540,560,C((r-.3)/.3),{size:64,bg:'#fde7a8'});}
sh(0,(t,r)=>shotA(t,r,0));
// B: 1651. Tracking pan: the Dutch ship sails up to the island, the captain waves a WAR scroll, the guard shrugs. Then: Shots fired: 0
sh(T('f1')-.25,(t,r)=>{const q=pq(r),tq=pq(t),sx=lerp(1050,700,eo(C(r/4)));
 cam(lerp(760,560,eio(C(r/5))),1150,lerp(1.18,1.05,eo(C(r/6))),t,.3);
 seaP(t,{hz:HZ,mid:(t)=>{gullP(500+Math.sin(t*.7)*120,600,.8,t)},
  mid2:(t)=>{islandP(250,HZ+330,1.0,{t});cannonP(170,HZ+190,.74,{nest:1,t:tq});
   cutout(()=>sm(380,HZ+250,.52,Object.assign({t:tq,eyes:'open',brow:r>3.6?'up':'flat',mouth:r>3.6?'smirk':'o',look:[.6,0],armL:r>3.6?120:20,armR:r>3.6?-120:-20,bendL:r>3.6?-80:-20,bendR:r>3.6?80:20},GUARD)),{d:8});
   shipP(sx,HZ+300,.62,{t,flip:1});
   cutout(()=>sm(sx+20,HZ+250,.38,Object.assign({t:tq,eyes:'open',brow:'angry',mouth:'open',talk:tq,look:[-.6,0],flip:1,armR:150,bendR:-10,holdR:(x,y)=>scrollP(x,y-60,.32,{text:'WAR!'})},CAPT)),{d:6})}});
 paperGrain();docChip('Isles of Scilly · 1651',1,{x:150,y:318});
 paperTag('1651',540,470,C(r/.25)*(1-C((r-3.0)/.2)),{size:80,bg:'#fde7a8'});
 if(r>3.2)paperTag('Shots fired: 0',540,470,(r-3.2)/.3,{size:66,bg:'#e9f2d6'});});
// C: 1986. Dusk. The ambassador in a suit walks up the island jetty, signs the dusty treaty, shakes the guard's hand. Paper confetti
sh(T('f2')-.2,(t,r)=>{const q=pq(r),tq=pq(t),wx=lerp(900,620,eo(C(q/1.6)));
 cam(lerp(560,520,eo(r/4)),lerp(1080,1160,eo(r/4)),lerp(1.05,1.25,eo(C(r/4.5))),t,.3);
 seaP(t,{hz:HZ,dusk:1,mid:(t)=>{shipP(820,HZ+30,.3,{t,flip:1})},
  mid2:(t)=>{islandP(460,HZ+330,1.25,{t});
   cutout(()=>{X.fillStyle='#7a4b2a';X.fillRect(380,HZ+120,180,30);X.fillRect(390,HZ+150,14,80);X.fillRect(536,HZ+150,14,80)},{d:6});
   scrollP(470,HZ+40,.45,{text:'PEACE',signed:(r-2.2)/1.0,dust:1-C((r-1.6)/.6)});
   const shake=r>3.3?Math.sin(t*14)*.25:0;
   cutout(()=>sm(320,HZ+290,.6,Object.assign({t:tq,eyes:r>3.3?'happy':'open',brow:'up',mouth:r>3.3?'grin':'smile',look:[.6,0],armR:r>3.3?60+shake*40:20,bendR:-10},GUARD)),{d:8});
   cutout(()=>sm(wx,HZ+290,.6,Object.assign({t:tq,walk:q<1.6?tq:null,eyes:r>3.3?'happy':'open',brow:'up',mouth:'smile',flip:1,look:[-.6,0],armR:r>1.8&&r<3.2?110:(r>3.3?60+shake*40:20),bendR:-30,holdR:r>1.8&&r<3.2?(x,y)=>{X.fillStyle='#1d2a6b';X.fillRect(x-4,y-40,8,44)}:null},AMB)),{d:8})}});
 if(r>3.3)paperDots(t,24);
 paperGrain();docChip('Isles of Scilly · 17 Apr 1986',1,{x:150,y:318});
 paperTag('1986: someone asked',540,470,C(r/.25)*(1-C((r-3.1)/.2)),{size:58,bg:'#fde7a8'});
 if(r>3.3)paperTag('PEACE. 335 years late',540,470,(r-3.3)/.3,{size:58,bg:'#e9f2d6'});});
// D: and you. Night kitchen, you on the floor cushion scrolling, the phone close-up: Mia's message, Seen, 3 weeks
sh(T('y1')-.3,(t,r)=>{const q=pq(r),tq=pq(t),z=eio(C(r/1.6));
 cam(lerp(560,470,z),lerp(1120,1180,z),lerp(1.0,1.15,z),t,.3,lerp(3,0,z));kitchenP(t,{night:1});
 cutout(()=>sm(480,1760,1.05,Object.assign({t:tq,eyes:r>1.6?'open':'open',brow:r>1.6?'worried':'flat',mouth:r>1.6?'wavy':'smile',look:[.5,-.2],sweat:r>2,armR:100,bendR:-110,tilt:pjit(r),holdR:(x,y)=>phoneH(x,y,0)},YOU)),{d:10});
 paperGrain();label3('You, 3 weeks later 🙈',C(r/.3)*(1-C((r-1.5)/.2)));
 if(r>1.5){const k=eo(C((r-1.5)/.35));X.save();X.setTransform(1,0,0,1,0,0);X.translate(0,lerp(500,0,k));
  phoneUI(540,1110,.8,r-1.5+2,{name:'Mia',sub:'last seen today',avf:miaAv,list:[{a:0,date:'21 NOV'},{a:0,me:0,text:'Miss you!! Call me this week? 🥹',time:'19:02'},{a:0,me:1,text:'yes!! will call 🙏',time:'19:40'},{a:0,date:'TODAY · 12 DEC'},{a:0,me:0,text:'...hello? 👀',time:'17:58'}]});X.restore();
  paperTag('3 weeks. No call.',540,420,(r-1.9)/.3,{size:58,bg:'#fde7a8'})}});
// E: the Memopai beat: chat on a paper-green desk, steps 1
sh(T('s1')-.2,(t,r)=>{NOFX=1;paperBg('#0b5c4a','#13886a');paperDots(t,14,['#25d366','#fff6e2','#f2b134']);
 cam(540,lerp(990,960,eo(r/3)),lerp(.97,1.0,eo(r/3)),t,.3,lerp(2,0,eo(r/1.2)));
 phoneUI(540,1080,1.0,r,{typing:r>2.3&&r<2.9,list:[{a:-1,date:'TODAY'},{a:.3,me:1,text:'"Saturday at 10: call Mia back 📞"',time:'18:02'},{a:2.9,me:0,text:'✅ Got it! Sat 10:00 ⏰ Call Mia back',time:'18:02'}]});
 paperGrain(.1);steps3(1,C((r-.1)/.3),{y:330});});
// F: Saturday 10:00. Sunny kitchen. Ping -> you pick up the phone and call, Mia's face on the screen. Steps 2 -> 3
sh(T('s2')-.2,(t,r)=>{const q=pq(r),tq=pq(t),on=r>1.1;
 cam(lerp(600,520,eio(C(r/2.4))),lerp(1100,1150,eio(C(r/2.4))),lerp(1.02,1.18,eio(C(r/2.4))),t,.3);kitchenP(t);
 X.fillStyle='rgba(255,200,120,.12)';X.fillRect(-500,0,2200,2200);
 cutout(()=>sm(on?520:lerp(780,560,C(q/1.0)),1760,1.05,Object.assign({t:tq,walk:!on?tq:null,eyes:on?'happy':'open',brow:'up',mouth:on?'grin':'o',look:[.4,-.2],armR:on?140:60,bendR:on?-150:-30,tilt:pjit(r),holdR:(x,y)=>phoneH(x,y,on)},YOU)),{d:10});
 notif(338,C((r-.05)/.3)*(1-C((r-1.0)/.2)),'Memopai','⏰ Sat 10:00 · Call Mia back');
 paperGrain();if(r>1.1)steps3(r>1.9?3:2,1,{y:330,labels:['You text Memopai 💬','It pings at 10:00 ⏰','You call Mia 📞']});});
// G: payoff. The island at golden hour (same set as A): the guard + ambassador wave from the jetty, the cannon nest chick hops. Inset: you laughing on the call
sh(T('p1')-.25,(t,r)=>{const q=pq(r),tq=pq(t),p=eio(C(r/3.6));
 cam(lerp(470,560,p),lerp(1180,1080,p),lerp(1.22,1.0,p),t,.3);
 seaP(t,{hz:HZ,dusk:1,mid:(t)=>{shipP(lerp(760,980,C(r/4)),HZ+40,.34,{t,flip:0});gullP(300+Math.sin(t*.7)*120,620,.9,t)},
  mid2:(t)=>{islandP(440,HZ+330,1.05,{t,lx:-150});cannonP(470,HZ+190,.82,{nest:1,t:tq});
   cutout(()=>sm(640,HZ+250,.52,Object.assign({t:tq,eyes:'happy',brow:'up',mouth:'grin',armR:150+Math.sin(t*8)*15,bendR:-10},GUARD)),{d:8})}});
 const k=eo(C((r-.9)/.4));if(k>0){X.save();X.setTransform(1,0,0,1,0,0);X.translate(700,1240);X.scale(k,k);X.rotate(.05);
  cutout(()=>{rr(-150,-200,300,400,30,'#1b1b1f',0);rr(-136,-186,272,372,22,'#2a6f5a',0)},{d:8});
  X.save();X.beginPath();X.roundRect(-136,-186,272,372,22);X.clip();sm(0,380,.62,Object.assign({t:tq,eyes:'happy',brow:'up',mouth:'grin',talk:tq,look:[0,0],armL:0,armR:0},{hair:'long',hairc:'#c9752e',lashes:1,jumper:'#7c5cc4',limb:'#2a1d14'}));X.restore();
  rr(-80,150,160,40,20,'#25d366',0);txt('📞 12:41',0,171,24,'#fff',0,'800 ');X.restore()}
 paperGrain();label3('You, sorted 😌',C((r-.2)/.3));});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): shot A, wide, clean
sh(1000,(t,r)=>shotA(t,6,1));
