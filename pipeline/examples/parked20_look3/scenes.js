// 2026-12-11 18:00 FUN FACT 2 — 'He forgot where he parked. Police found his car 20 years later.' (look3 car-park TIME-LAPSE)
// craft ladder (look3.js): oldCar3() ageing 1990s car (dust, WASH ME, cobwebs, flat tyres, weed tree), yearFlip3() split-flap year counter, wreckBall3()
const YOU={hair:'pixie',hairc:'#3a2418',col:'#c98e62',lashes:1,jumper:'#1f9a8a'};
const COP={cap:'#1f2f4f',jumper:'#24365a',col:'#f0c7a0'};
const HD=(y,s)=>y-767*s;
function grade(c,a){X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='multiply';X.fillStyle=`rgba(${c},${a})`;X.fillRect(0,0,1080,1920);X.restore()}
function phoneH(hx,hy,rot=-.15,on=0){X.save();X.translate(hx,hy-30);X.rotate(rot);if(on)glow(0,0,130,'130,240,160',.45);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,on?'#25d366':'#3a4a66',0);X.restore()}
function ticketH(x,y,s=1){X.save();X.translate(x,y-40);X.rotate(-.12);X.scale(s,s);rr(-70,-46,140,92,8,'#fffbe8',4);txt('🅿️ PAID',0,-20,22,'#151515',0,'900 ');txt('UNTIL 18:00',0,16,24,'#e2533d',0,'900 ');X.restore()}
const OLD={lvl:'3',name:'GREY',col:'#7a7f88'};
// A: TIME-LAPSE 1997 -> 2017. The owner walks away, the years flip, dust, cobwebs, leaves, a tree grows on the roof, lights flicker day/night
function shotA(t,r,cv){const yp=cv?1:C((r-.9)/4.3),yr=Math.floor(lerp(1997,2017,yp)+.0001),fl=(lerp(1997,2017,yp)%1);
 const p=cv?1:eo(C(r/5.6));cam(lerp(540,550,p),lerp(1170,1130,p),lerp(1.0,1.18,p),t,.04,lerp(-1.5,0,p));
 carPark3(t*(1+yp*6),Object.assign({flick:1,cars:[],pillars:[-180,1260],exitX:-600,sweep:yp<1?1:0,puddle:900},OLD));
 // other cars come and go during the time-lapse (ghosts)
 if(!cv&&yp>0&&yp<1)for(let k=0;k<3;k++){const ph=(yp*7+k*.37)%1;X.save();X.globalAlpha=Math.sin(ph*Math.PI)*.55;pcar(k==1?1180:-120,1350,.44,{t,col:['#e2533d','#ffd23f','#7cc47c'][(Math.floor(yp*7)+k)%3],flip:k%2});X.restore()}
 oldCar3(540,1350,.8,{t,dust:yp,web:C((yp-.25)/.5),tree:C((yp-.45)/.55),flat:C((yp-.6)/.3),leaves:yp,col:'#2f6fd6'});
 // the owner walks off at the start
 if(!cv&&r<1.6){const w=C(r/1.6);sm(lerp(760,1150,w),1760,.62,{t,walk:t,look:[.6,0],armL:20,bendL:-15,armR:-20,bendR:-10,cap:'#3a3a3a',jumper:'#8a4ab0',col:'#e8b48a',mouth:'smile'})}
 // day/night flicker during the lapse
 if(!cv&&yp>0&&yp<1){X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=.18*(.5+.5*Math.sin(yp*90));X.fillStyle='#0a0c20';X.fillRect(0,0,1080,1920);X.restore()}
 grade('200,205,225',.1);
 if(!cv)yearFlip3(yr,540,450,.86,{flip:cv?0:fl,col:yp>=1?'#ff6b4a':'#ffd23f',sub:cv?null:'Germany · '+(r<1?'he parks here':'still parked')})}
sh(0,(t,r)=>shotA(t,r));
// B: night, a police torch finds the car (2017). Behind the far wall a wrecking ball swings. Stamp FOUND · 2017
const B0=T('b1')-.25;
sh(B0,(t,r)=>{const w=eo(C(r/3.4));cam(lerp(440,600,w),1160,lerp(1.2,1.06,w),t,.05);
 carPark3(t,Object.assign({flick:1,cars:[],pillars:[-180,1260],exitX:-600,sweep:0,puddle:900},OLD));
 // wrecking ball in the far slot
 X.save();X.beginPath();X.rect(-2000,690,5200,250);X.clip();wreckBall3(820,520,330,Math.sin(t*1.4)*.6,1.2);X.restore();
 rr(640,1040,250,64,10,'#ffd23f',5);txt('⚠ DEMOLITION',765,1072,26,'#151515',0,'900 ');
 oldCar3(560,1350,.66,{t,dust:1,web:1,tree:1,flat:1,leaves:1,col:'#2f6fd6'});
 // darkness + torch cone
 X.save();X.setTransform(1,0,0,1,0,0);X.fillStyle='rgba(5,8,20,.32)';X.fillRect(0,0,1080,1920);X.restore();
 const cx=lerp(120,260,w),ang=lerp(-.5,.05,eo(C(r/2)));
 X.save();X.globalCompositeOperation='screen';const lg=X.createRadialGradient(cx+70,1180,10,cx+70,1180,620);lg.addColorStop(0,'rgba(255,245,200,.75)');lg.addColorStop(1,'rgba(255,245,200,0)');X.fillStyle=lg;
 X.beginPath();X.moveTo(cx+70,1180);X.arc(cx+70,1180,640,ang-.28,ang+.28);X.closePath();X.fill();X.restore();
 sm(cx,1790,.78,Object.assign({t,walk:r<2.6?t:null,look:[.7,0],brow:r>2.4?'up':'worried',mouth:r>2.4?'o':'flat',eyes:r>2.4?'open':'open',armL:20,bendL:-15,armR:75,bendR:-10,holdR:(x,y)=>{rr(x-10,y-18,64,30,10,'#2a2a2a',4);circ(x+58,y-3,16,'#fff8c0',3)}},COP));
 grade('170,185,230',.1);
 if(r>2.6){const k=C((r-2.6)/.3);X.save();X.setTransform(1,0,0,1,0,0);X.translate(560,620);X.rotate(-.1);X.scale(lerp(2,1,eo(k)),lerp(2,1,eo(k)));X.globalAlpha=C(k*3);rr(-300,-80,600,160,18,'rgba(255,255,255,.12)',0);X.strokeStyle='#e2533d';X.lineWidth=12;X.strokeRect(-290,-72,580,144);txt('FOUND · 2017',0,4,92,'#e2533d',0,'900 ');X.restore()}});
// C: today. YOU at the pay machine, ticket UNTIL 18:00 held up to camera. Push-in
const C0=T('b2')-.3;
sh(C0,(t,r)=>{const z=eo(C(r/2.6));cam(lerp(560,520,z),lerp(1150,HD(1760,.95)+160,z),lerp(1.05,1.3,z),t,.06);
 carPark3(t,{lvl:'3',name:'BLUE',col:'#2f6fd6',dusk:1,cars:[{x:-160,col:'#ffd23f'},{x:1250,col:'#e2533d',flip:1}],pillars:[180,1300],exitX:-700,pay:760,sweep:1});
 sm(420,1760,.95,Object.assign({t,eyes:'open',brow:r>1.2?'up':'flat',mouth:r>1.2?'smirk':'smile',look:[.5,-.1],armL:20,bendL:-15,armR:110,bendR:-110,holdR:(x,y)=>ticketH(x,y,1.2),walk:r<.7?t:null},YOU));
 grade('255,215,180',.06);
 if(r>.25)label3('You, today: 2 hours ⏳',C((r-.25)/.2))});
// D: the chat (screen) + steps3 1
const D0=T('s1')-.3;
sh(D0,(t,r)=>{NOFX=1;X.setTransform(1,0,0,1,0,0);const g=X.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#1d3f6e');g.addColorStop(1,'#16806e');X.fillStyle=g;X.fillRect(0,0,1080,1920);glow(540,1000,700,'180,240,220',.3);
 for(let k=0;k<16;k++){const x=(k*173)%1080,y=((k*311)+t*60)%1920;X.save();X.globalAlpha=.2;txt(k%2?'🅿️':'⏰',x,y,46,'#fff',0,'900 ');X.restore()}
 const q=r+.4;phoneUI(540,1170,.95,q,{typing:q>2.6&&q<3.2,list:[{a:.3,me:1,text:'"At 17:30 remind me: parking ends at 18:00, car\'s on level 3 🅿️"',time:'16:02'},{a:3.2,me:0,text:'✅ Got it! Today 17:30 ⏰ Parking ends 18:00 · 🅿️ level 3',time:'16:02'}]});
 steps3(1,C((r-.1)/.3),{y:330})});
// E: café. Cake, fork. 17:30 ping -> 'snooze' -> 17:40 ping again, you stand up
const E0=T('s2')-.2;
function cafe(t){proom(t,{win:1,plant:1,lamp:1,wall:'#f6dcc8',wall2:'#e9c2a6'});
 // counter with cakes in the back
 rr(620,1080,560,170,12,'#8a5a3a',6);rr(640,980,520,110,10,'rgba(220,240,255,.55)',4);
 for(let k=0;k<4;k++)cake(700+k*120,1078,.28,{t});
 // steam from a cup
 for(let k=0;k<3;k++){const q=(t*.6+k*.33)%1;X.save();X.globalAlpha=(1-q)*.5;circ(905+Math.sin(q*6+k)*12,1050-q*120,10+q*14,'#fff',0);X.restore()}}
sh(E0,(t,r)=>{const z=eo(C(r/5.4));cam(lerp(520,560,z),lerp(1230,1180,z),lerp(1.22,1.1,z),t,.05);
 cafe(t);
 const up=C((r-4.3)/.6);
 sm(430,1800-up*20,.9,Object.assign({t,eyes:r>.4&&r<2.0?'open':'happy',brow:r>.4?'up':'flat',mouth:r<.4?'smile':(r<2.4?'o':'grin'),look:r>.4?[.3,.5]:[.4,-.1],armL:r>.3?60:30,bendL:r>.3?-80:-20,armR:40,bendR:-60,
  holdL:(x,y)=>{if(r>.3)phoneH(x,y,.2,1)},holdR:(x,y)=>{line([[x,y],[x+40,y-30]],6,'#c9ced6')}},YOU));
 // table + cake slice
 rr(240,1440,640,40,14,'#a8754a',6);rr(530,1480,40,300,8,'#8a5a3a',5);
 cake(660,1440,.42,{t});
 // overlays: one at a time
 if(r>.3&&r<2.0)notif(600,C((r-.3)/.3)*(1-C((r-1.8)/.2)),'Memopai','⏰ 17:30 · Parking ends 18:00 · 🅿️ level 3');
 if(r>2.1&&r<3.5){const a=C((r-2.1)/.25)*(1-C((r-3.3)/.2));X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=a;X.translate(560,760);X.scale(lerp(.7,1,eo(a)),lerp(.7,1,eo(a)));
  rr(-200,-60,400,120,40,'#dcf8c6',6);txt('snooze 💤',0,4,58,'#151515',0,'900 ');txt('You · 17:31 ✓✓',110,90,26,'#fff',8,'800 ');X.restore()}
 if(r>3.6)notif(600,C((r-3.6)/.3),'Memopai','⏰ 17:40 · Parking ends 18:00 · 🅿️ level 3');
 steps3(2,C((r-.1)/.3),{y:330})});
// F: level 3 BLUE, you walk straight to your car, it blinks open
const F0=T('s3')-.2;
sh(F0,(t,r)=>{const wk=eo(C(r/2.4)),wx=lerp(120,560,wk);cam(lerp(360,640,wk),1150,lerp(1.15,1.04,wk),t,.06);
 carPark3(t,{lvl:'3',name:'BLUE',col:'#2f6fd6',cars:[{x:-420,col:'#ffd23f'},{x:1000,col:'#c8553d',col2:'#9a3a28',flip:1,blink:r>2.0?r-2.0:0}],pillars:[-700,320,1560],exitX:420,sweep:1});
 sm(wx,1760,.88,Object.assign({t,walk:wk<1?t:null,eyes:'happy',brow:'up',mouth:'grin',look:[.6,0],armL:20,bendL:-15,armR:r>1.8?80:20,bendR:-20,holdR:(x,y)=>{if(r>1.8)carFob3(x,y,.8,r-1.8)}},YOU));
 grade('200,215,245',.06);
 steps3(3,C((r-.1)/.3),{y:330,labels:['You text Memopai 💬','It pings on time ⏰','Ticket still valid ✅']})});
// G: payoff = frame-1 framing: his dusty car (tree, cobwebs) on the left, pan right to your clean car driving out with 10 minutes spare
const G0=T('p1')-.35;
sh(G0,(t,r)=>{const pn=eo(C((r-1.4)/1.4));cam(lerp(420,760,pn),1150,1.1,t,.05);
 carPark3(t,Object.assign({flick:1,cars:[],pillars:[-260,640,1700],exitX:1250,sweep:1,puddle:1300},OLD));
 oldCar3(250,1350,.6,{t,dust:1,web:1,tree:1,flat:1,leaves:1,col:'#2f6fd6'});
 const dr=C((r-3.5)/1.2);pcar(lerp(880,1500,eo(dr)),1350,.46,{t,col:'#c8553d',col2:'#9a3a28',driver:1,bounce:dr>0});
 if(dr<.05)sm(640,1760,.8,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[-.6,-.1],armL:150,bendL:-30,armR:20,bendR:-15},YOU));
 sparkles(880,1050,C((r-1.6)/.8),10,260,'#7cf0a0');
 if(r<1.5)label3('His: 20 years 🕸️',C((r-.15)/.2));else label3('Yours: 10 min spare 😌',C((r-1.5)/.2))});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,6,1));
