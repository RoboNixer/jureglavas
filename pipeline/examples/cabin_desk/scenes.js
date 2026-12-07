// 2026-12-07 18:00 FUN FACT 2 — "Dad! Another family's in our Christmas cabin... you forgot to book it!" (look3 snowy cabin + NEW RETRO DESKTOP look)
const DAD={hair:'manbun',hairc:'#24160f',col:'#a8693f',beard:1,jumper:'#c1121f',beanie:'#2a9d8f'};
const KID={hair:'spike',hairc:'#d9a441',col:'#f2c9a8',jumper:'#ffbe0b',beanie:'#3a86ff'};
const MUM={hair:'long',hairc:'#5a2e1a',col:'#f0c8a8',lashes:1,jumper:'#2a9d8f'};
const S1={hair:'perm',hairc:'#7a2e2e',col:'#f0d0b8',lashes:1,jumper:'#6a4c93',santa:1};
const S2={hair:'puffs',hairc:'#1b1b1b',col:'#6b4423',jumper:'#f77f00',santa:1};
const S3={hair:'bald',col:'#e8b894',beard:1,jumper:'#2b5bd7',santa:1};
const STEPS={labels:['Voice note to Memopai 🎙️','1 Oct: it pings ⏰','Booked first ✅']};
const phone=(x,y)=>{X.save();X.translate(x,y-30);rr(-34,-60,68,120,12,'#1b1b1f',5);rr(-26,-50,52,100,7,'#25d366',0);X.restore()};
const wave=(t,ph=0)=>150+Math.sin(t*9+ph)*22;
// booking card: cabin photo + dates + status
function bookCard(x,y,s,o={}){const p=o.p==null?1:o.p;if(p<=0)return;X.save();X.translate(x,y);X.scale(s*lerp(.6,1,eo(p)),s*lerp(.6,1,eo(p)));X.globalAlpha=C(p*3);
 rr(-330,-260,660,520,34,'#ffffff',7);X.save();X.beginPath();X.roundRect(-300,-230,600,250,22);X.clip();X.fillStyle='#2c3466';X.fillRect(-300,-230,600,250);X.fillStyle='#dfe6f6';X.fillRect(-300,-40,600,80);
 rr(-140,-150,280,120,6,'#9c603c',4);path(()=>{X.moveTo(-170,-145);X.lineTo(0,-215);X.lineTo(170,-145);X.closePath()},'#fbfbff',4);rr(-100,-120,80,60,4,'#ffcf86',3);rr(40,-120,60,90,4,'#2e5a4a',3);X.restore();
 txt(o.title||'Snow Cabin 🏡',0,70,46,'#151515',0,"900 ");txt(o.dates||'23–27 Dec',0,130,38,'#555',0,"700 ");
 if(o.status){rr(-230,170,460,70,35,o.col||'#25a55f',0);txt(o.status,0,206,36,'#fff',0,"900 ")}X.restore()}
function inStrangers(t){sm(330,1530,.42,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.3,.2],armR:wave(t),bendR:-20,armL:20},S1));
 sm(470,1540,.40,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[-.2,.2],armL:-wave(t,1),bendL:20,armR:20},S2))}
function inUs(t){sm(310,1530,.42,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.3,.2],armR:wave(t),bendR:-20,armL:20},DAD));
 sm(410,1560,.34,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[0,.2],armR:wave(t,2),armL:-wave(t,2.5)},KID));
 sm(500,1535,.41,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[-.3,.2],armL:-wave(t,1),bendL:20,armR:20},MUM))}
const doorMan=t=>sm(735,1500,.5,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[-.6,.3],armL:-wave(t,.5),bendL:20,armR:70,bendR:-70,holdR:(x,y)=>pmug(x,y-6,.5,'#e2353a')},S3));
// A: HOOK. Push-out from the strangers waving in OUR cabin window to the wide: Dad with the suitcase + kid pointing, snow falling
function shotA(t,r,lab=1){const k=eio(C((r-.3)/2.2));cam(lerp(440,540,k),lerp(1250,1160,k),lerp(1.9,1.0,k),t,.25);
 cabin3(t,{inside:inStrangers,door:C((r-.6)/.6),doorFn:doorMan});
 suitcase3(110,1800,.8,{col:'#e76f51'});
 sm(lerp(230,200,k),1840,.86,Object.assign({t,eyes:r>1.2?'wide':'open',brow:r>1.2?'worried':'up',mouth:r>1.2?'o':'smile',sweat:r>1.8,look:[.6,-.4],armL:30,armR:20},DAD));
 sm(850,1860,.6,Object.assign({t,talk:r<4.2?t:null,eyes:'wide',brow:'angry',mouth:'open',look:[-.6,-.5],armL:-150,bendL:10,armR:30,hop:r<.6},KID));
 psnow(t,.8,90);
 if(lab)label3('Your Christmas cabin 🏡',C((r-.4)/.3))}
sh(0,(t,r)=>shotA(t,r));
// B: last October, Dad on the sofa scrolling, thought 'I'll book it in October 👍' -> month chips flip -> booking card TAKEN (not by you)
sh(T('f1')-.1,(t,r)=>{const k=eio(C(r/3.2));cam(lerp(500,580,k),lerp(1120,1060,k),lerp(1.05,1.16,k),t,.25);
 lounge3(t,{});
 sm(560,1800,.96,Object.assign({t,eyes:'open',lid:.35,brow:'smug',mouth:'smirk',look:[.4,-.4],armR:140,bendR:-130,holdR:phone,armL:20,beanie:0},DAD));
 if(r<2.3)thought3(560,700,190,C((r-.2)/.3)*(1-C((r-2.1)/.2)),600,900,()=>{txt("I'll book it",0,-26,40,'#151515',0,'800 ');txt('in October 👍',0,26,40,'#151515',0,'900 ')});
 const mo=['OCTOBER','NOVEMBER','DECEMBER'];const mi=Math.min(2,Math.floor(C((r-.4)/2.1)*3));if(r<2.3)weekChip3(mo[mi]+' 📅',C(r/.3),'#7a3e8a');
 if(r>2.3){bookCard(560,980,.95,{p:C((r-2.3)/.35),status:'BOOKED ✓ (not you)',col:'#d62828'});}
});
// C: RETRO DESKTOP. 2015 laptop, a domain search: 'google.com' typed letter by letter -> 'Available · $12'
sh(T('b1')-.25,(t,r)=>{const k=eio(C(r/4.6));cam(lerp(540,560,k),lerp(900,860,k),lerp(1.0,1.28,k),t,.15);
 browser15(t,{url:'domains',title:'Domain search',fn:t=>{txt('Find your domain',380,70,40,'#1b1b1f',0,"900 ");
  const q='google.com',n=Math.floor(C((r-.5)/1.4)*q.length);rr(60,120,640,80,40,'#f2f3f5',4);txt(q.slice(0,n)+(t%0.6<.3&&n<q.length?'|':''),100,160,40,'#1b1b1f',0,"700 ",'left');
  if(r>2.1){const p=C((r-2.1)/.3);X.save();X.globalAlpha=p;rr(40,250,680,150,20,'#eaf8ee',4);txt('google.com',80,300,46,'#1b1b1f',0,"900 ",'left');txt('✓ Available',80,360,32,'#1e8e3e',0,"800 ",'left');
   rr(470,282,210,86,43,'#1a73e8',0);txt('BUY · $12',575,325,34,'#fff',0,"900 ");X.restore()}}});
 if(r>2.6){const q=C((r-2.6)/1.0);cursor3(lerp(700,740,eo(q)),lerp(1150,1000,eo(q)),C((r-3.7)/.5))}
 label3('Sept 2015 · true story 💻',C((r-.1)/.3))});
// D: click -> 'You own google.com ✓', a one-minute ring fills -> 'ORDER CANCELLED'
sh(T('b2')-.15,(t,r)=>{const k=eio(C(r/3.2));cam(lerp(560,540,k),lerp(880,900,k),lerp(1.22,1.1,k),t,.15);
 browser15(t,{url:'domains',title:'Order complete',fn:t=>{if(r<2.4){txt('✓ Order complete',380,110,48,'#1e8e3e',0,"900 ");txt('You now own',380,200,40,'#333',0,"700 ");txt('google.com',380,270,64,'#1b1b1f',0,"900 ");
   const q=C((r-.8)/1.5);X.save();X.lineWidth=18;X.strokeStyle='#e3e6ea';X.beginPath();X.arc(380,420,70,0,7);X.stroke();X.strokeStyle='#1a73e8';X.beginPath();X.arc(380,420,70,-Math.PI/2,-Math.PI/2+q*Math.PI*2);X.stroke();X.restore();
   txt('0:'+String(Math.round(q*60)).padStart(2,'0'),380,424,40,'#1b1b1f',0,"900 ")}
  else{txt('Order cancelled',380,200,54,'#d62828',0,"900 ");txt('google.com',380,290,46,'#555',0,"700 ")}}});
 if(r>2.4){const p=C((r-2.4)/.25);X.save();X.setTransform(1,0,0,1,0,0);X.translate(540,1350);X.scale(lerp(1.4,.62,p),lerp(1.4,.62,p));X.globalAlpha=C(p*3);stampFit('1 MINUTE','#d62828',-8);X.restore()}
 label3('Owner of google.com ⏱️',C((r-.1)/.3))});
// E: the reward cheque spins in '$6,006.13' -> 'Read it again': digits flip to G O O G L E
sh(T('b3')-.2,(t,r)=>{const k=eio(C(r/4.4));cam(540,lerp(1000,960,k),lerp(1.0,1.08,k),t,.15);
 browser15(t,{url:'mail',title:'Inbox',fn:t=>{for(let i=0;i<6;i++){rr(20,20+i*86,720,72,10,i%2?'#f6f7f9':'#fff',0);txt(['Security team','Security team','Re: google.com','Reward 🎉','Thank you!','Security team'][i],50,56+i*86,28,'#1b1b1f',0,"800 ",'left')}}});
 X.save();X.globalAlpha=.55;X.fillStyle='#000';X.fillRect(-500,-500,2200,3200);X.restore();
 cheque3(540,820,.98,{p:C((r-.15)/.5),amt:'$6,006.13'});
 if(r>2.5){leetFlip(540,1180,104,'600613','GOOGLE',C((r-2.6)/1.4));if(r>4.1)sparkles(540,1180,C((r-4.1)/.6),14,360)}
});
// F: in the snow outside the taken cabin, Dad records a voice note (step 1), then the chat full-screen
const F0=T('s1')-.25,FC=1.5;
sh(F0,(t,r)=>{const k=eio(C(r/FC));cam(lerp(520,470,k),lerp(1150,1080,k),lerp(1.05,1.25,k),t,.2);
 cabin3(t,{inside:inStrangers});
 sm(560,1840,.9,Object.assign({t,eyes:'open',brow:'up',mouth:'open',talk:t,look:[.3,-.3],armR:150,bendR:-150,holdR:phone,armL:20},DAD));
 for(let i=0;i<3;i++){X.save();X.globalAlpha=.6*(1-((t*1.6+i/3)%1));X.strokeStyle='#ffe14d';X.lineWidth=6;X.beginPath();X.arc(690,1000,40+((t*1.6+i/3)%1)*80,-.8,.8);X.stroke();X.restore()}
 psnow(t,.7,80);steps3(1,C(r/.3),STEPS)});
sh(F0+FC,(t,r)=>{NOFX=1;X.fillStyle='#1f2a4a';X.fillRect(-500,-500,2200,3000);for(let k=0;k<30;k++){X.globalAlpha=.25;circ((k*197)%1080,(k*331+t*60)%1920,4+(k%4)*3,'#fff',0)}X.globalAlpha=1;
 const q=r+.3;phoneUI(540,990,1.0,q,{list:[{a:0,me:1,voice:1,pl:C(q/1.0),dur:'0:04',time:'20:14'},{a:.9,me:1,text:'"On 1 October, remind me: book the cabin for Christmas 🏡"',time:'20:14'},{a:1.7,me:0,text:'✅ Got it! Fri 1 Oct · 09:00 🏡',time:'20:14'}]});
 steps3(1,1,STEPS)});
// G: 1 October morning in the lounge, the reminder lands (step 2), he books it: card 'BOOKED ✓ by you' (step 3)
sh(T('s2')-.1,(t,r)=>{const k=eio(C(r/3.2));cam(lerp(580,540,k),lerp(1080,1060,k),lerp(1.12,1.02,k),t,.2);
 lounge3(t,{});
 sm(560,1800,.98,Object.assign({t,eyes:r<1.4?'wide':'happy',brow:'up',mouth:r<1.4?'o':'grin',look:[.3,-.3],armR:140,bendR:-130,holdR:phone,armL:r>1.6?160:20,bendL:-20,beanie:0},DAD));
 if(r<1.5){notif(338,C((r-.1)/.3)*(1-C((r-1.3)/.2)),'Memopai','⏰ Fri 1 Oct · 09:00 · Book the cabin for Christmas 🏡');steps3(2,C(r/.3),STEPS)}
 else{bookCard(540,900,.9,{p:C((r-1.5)/.35),status:'BOOKED ✓ by you',col:'#25a55f'});steps3(3,1,STEPS)}});
// H: PAYOFF. Same cabin framing as frame 1, reversed: OUR family waves from the window, snow, lights
sh(T('p1')-.3,(t,r)=>{const k=eio(C(r/2.6));cam(lerp(540,430,k),lerp(1160,1220,k),lerp(1.0,1.6,k),t,.25);
 cabin3(t,{inside:inUs});psnow(t,.7,80);
 label3('You, next Christmas 😌',C((r-.2)/.3))});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,3.6,0));
