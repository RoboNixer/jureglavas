// 2026-11-30 16:00 POLICEMAN — "He forgot to cancel his free trials. So they moved in." (Officer Gary toon)
// craft ladder: toonlib subBox() subscription creature + coinFly(); sets here: eveLounge() warm evening lounge (TV glow, night window w/ passing car lights, shelf, lamp), garyPorch() night porch
const MAN={hair:'messy',hairc:'#c8642a',skin:'#f0c7a0',hand:'#f0c7a0',glasses:1,shirt:'#3f8f6a',shirt2:'#357a5a',pants:'#3a4660',shoes:'#c0563f'};
const SUBS=[{label:'Streaming',icon:'📺',col:'#e94b3c',col2:'#b8352a'},{label:'Meal box',icon:'🍜',col:'#f2a03d',col2:'#c97a1e'},{label:'Gym app',icon:'💪',col:'#3fb07a',col2:'#2b8a5c'},
 {label:'Music',icon:'🎵',col:'#8a6bd8',col2:'#6a4fb0'},{label:'Magazine',icon:'📰',col:'#4aa3e0',col2:'#2f7fb8'},{label:'Games',icon:'🎮',col:'#e86aa6',col2:'#c04a84'}];
function grade(c,a){X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='multiply';X.fillStyle=`rgba(${c},${a})`;X.fillRect(0,0,1080,1920);X.restore()}
function shelf(x,y){rr(x-120,y-260,240,520,8,'#6e4a30',7);for(let k=0;k<4;k++){rr(x-110,y-240+k*125,220,14,3,'#55361f',0);for(let b=0;b<6;b++)rr(x-100+b*34,y-226+k*125-70+((b*7)%3)*8,26,70-((b*7)%3)*8,3,['#c0563f','#3f8f6a','#e2b33d','#4a6ab0','#8a6bb8','#e07a5f'][(b+k)%6],3)}}
function floorLamp(x,y,t){line([[x,y],[x,y-560]],10,'#2a2a2a');ell(x,y,60,14,'#2a2a2a',0);glow(x,y-560,260,'255,200,120',.55);path(()=>{X.moveTo(x-80,y-520);X.lineTo(x+80,y-520);X.lineTo(x+50,y-640);X.lineTo(x-50,y-640);X.closePath()},'#f5d9a0',6)}
function tv(x,y,s,t){X.save();X.translate(x,y);X.scale(s,s);rr(-220,-20,440,70,8,'#4a3424',6);rr(-250,-300,500,280,14,'#141418',8);
 const g=X.createLinearGradient(0,-285,0,-35);g.addColorStop(0,'#3a6fd0');g.addColorStop(1,'#1d2f68');X.fillStyle=g;X.fillRect(-232,-282,464,246);
 X.globalAlpha=.6+.25*Math.sin(t*7);circ(-60+Math.sin(t*2)*80,-160,70,'#9fd0ff',0);X.globalAlpha=1;txt('▶ NEXT EPISODE IN 5',0,-60,26,'#fff',0,'800 ');X.restore();glow(x,y-160*s,520,'110,160,255',.25)}
function eveLounge(t,o={}){proom(t,{win:820,night:1,wall:'#e8b98f',wall2:'#c98f66',floor:'#8f5f3c',floor2:'#6e4428',curtain:'#7a3b5a',curtain2:'#5e2a45',lamp:null});
 // night window: city lights + a car's headlights sweeping past + a cat on the sill
 X.save();X.beginPath();X.rect(640,280,380,520);X.clip();for(let k=0;k<9;k++){rr(650+k*44,560-((k*37)%120),40,300,0,'#1c2244',0);for(let w=0;w<4;w++)if((k+w)%3)rr(658+k*44,580-((k*37)%120)+w*50,10,14,2,'rgba(255,214,120,'+(.5+.4*Math.sin(t*2+k+w))+')',0)}
 const cx=((t*300)%900)+400;X.globalAlpha=.5;ell(cx,770,120,20,'#fff1b0',0);X.globalAlpha=1;X.restore();
 shelf(150,1000);floorLamp(380,1320,t);
 // wall frames
 rr(470,430,140,110,6,'#5a3a22',6);rr(482,442,116,86,3,'#e8b49f',0);ell(540,500,30,20,'rgba(255,255,255,.35)',0);
 if(o.tv!==0)tv(o.tvx||900,1330,.8,t);
 // rug
 X.globalAlpha=.35;ell(560,1560,520,90,'#3f2a5a',0);X.globalAlpha=1;
 // snack mess on the floor
 if(o.mess){for(let k=0;k<5;k++){X.save();X.translate(240+k*150,1600+(k%2)*24);X.rotate(k*.6);rr(-30,-18,60,36,6,['#e94b3c','#f2c94c','#4aa3e0','#3fb07a','#e86aa6'][k],4);X.restore()}}}
function boxSofa(t,o={}){const sx=o.x||560,sy=o.y||1560,ss=o.s||1.05;psofa(sx,sy,ss,'#3f5f9a','#2f4a7a');
 const n=o.n||6;for(let k=0;k<n;k++){const S=SUBS[k%6];const bx=sx-320*ss+k*(640*ss/(n-1)),by=sy-150*ss+(k%2)*10;
  subBox(bx,by,.72*ss,Object.assign({t,sit:1,seed:k*1.7,eyes:o.eyes||(k%3?'smug':'happy'),mouth:o.mouth||(k%2?'chomp':'grin'),noshadow:1,arm:o.arm,
   hold:o.hold===0?null:(x,y)=>{if(k%3==0)popcorn3(x,y-10,.35);else if(k%3==1){rr(x-14,y-40,28,44,6,'#e94b3c',4)}else{ell(x,y-6,22,12,'#f2c94c',4)}}},S))}}
// ================= SHOTS =================
function shotA(t,r,cv){// frame 1: tight on him on the floor with an empty wallet -> pull back to reveal the sofa full of trials
 const rv=cv?1:eo(C((r-1.9)/1.4));cam(lerp(330,560,rv),lerp(1420,1260,rv),lerp(1.9,1.0,rv),t,.25);eveLounge(t,{mess:1});boxSofa(t,{});
 toon(300,1790,.82,Object.assign({t,eyes:'sleepy',mouth:'o',sweat:1,armL:-60,holdL:(x,y)=>{rr(x-50,y-36,100,64,10,'#6e4424',5);rr(x-40,y-20,80,8,3,'#4a2e18',0);txt('0.00',x,y+18,22,'#f2c94c',0,'900 ')}},MAN));
 X.setTransform(1,0,0,1,0,0);if(!cv&&r>2.2)tag(540,330,'FREE TRIALS: 6 · CANCELLED: 0','#ffe14d',C((r-2.2)/.25))}
sh(0,(t,r)=>shotA(t,r,0));
sh(T('s1'),(t,r)=>{// tracking pan along the sofa; coins fly from his wallet into each box's mouth
 cam(lerp(300,820,eo(C(r/4))),1240,1.35,t,.3);eveLounge(t,{mess:1});boxSofa(t,{mouth:'chomp'});
 toon(lerp(220,300,r/4),1790,.82,Object.assign({t,eyes:'wide',mouth:'o',sweat:1,armR:-120,holdR:(x,y)=>{rr(x-50,y-36,100,64,10,'#6e4424',5)}},MAN));
 for(let k=0;k<6;k++){const p=C((r-.4-k*.5)/.7);coinFly(330,1500,560-336+k*134,1380,p,1)}
 X.setTransform(1,0,0,1,0,0);if(r>.5)tag(540,330,'EVERY MONTH 💸','#ffe14d',C((r-.5)/.25))});
sh(T('g1'),(t,r)=>{// Gary bursts in through the front door (whip), points: OUT!
 const run=eo(C(r/.6));cam(lerp(380,520,run),1250,lerp(1.15,1.3,eo(C(r/1.5))),t,.5);eveLounge(t,{mess:1,tv:0});
 door(170,1620,.95,{open:1,inside:'#1e2448'});boxSofa(t,{x:720,y:1600,s:.85,eyes:'wide',mouth:'o',hold:0});
 gary(lerp(60,330,run),1700,.92,{t,walk:r<.6?t:null,eyes:'angry',talk:r>.6?t:null,mouth:'scream',armR:r>.6?-95:null});if(r>.6&&r<.7)SHK=8;
 X.setTransform(1,0,0,1,0,0);if(r>.7)tag(540,330,'EVICTION! 👮','#ffe14d',C((r-.7)/.2))});
sh(T('s2'),(t,r)=>{// the boxes unroll a giant contract: I AGREE ✓  (Gary deflates)
 cam(lerp(560,600,r/2.2),lerp(1180,1240,r/2.2),lerp(1.25,1.1,eo(C(r/2.2))),t,.3);eveLounge(t,{mess:1,tv:0});
 boxSofa(t,{x:720,y:1600,s:.85,eyes:'smug',mouth:'grin',hold:0,arm:60});
 const u=eo(C((r-.2)/.8));X.save();X.translate(620,lerp(1300,980,u));X.rotate(-.04);rr(-260,-60,520,lerp(80,520,u),10,'#f7f0de',7);
 if(u>.5){txt('TERMS & CONDITIONS',0,0,34,'#333',0,'900 ');for(let k=0;k<6;k++)rr(-210,40+k*34,420-(k%3)*60,10,4,'#c9bfa8',0);
  if(r>1.0){X.save();X.translate(0,330);X.rotate(-.12);X.scale(lerp(1.6,1,eo(C((r-1)/.2))),lerp(1.6,1,eo(C((r-1)/.2))));rr(-200,-50,400,100,14,'rgba(0,0,0,0)',0);X.strokeStyle='#1aa34a';X.lineWidth=10;X.strokeRect(-190,-46,380,92);txt('I AGREE ✓',0,22,62,'#1aa34a',0,'900 ');X.restore()}}
 X.restore();if(r>1.0&&r<1.1)SHK=6;
 gary(300,1720,.92,{t,eyes:r>1.1?'sleepy':'wide',mouth:r>1.1?'o':'scream',sweat:r>1.1?1:0,armR:r>1.1?10:-95,tilt:r>1.1?-6:0})});
sh(T('s3'),(t,r)=>{// he texts Memopai
 cam(540,960,1,t,.2);burst('#3a1f4f','#45255e',t*.3);NOFX=1;
 phoneUI(540,930,1.16,r,{typing:r>2.4&&r<3.0,list:[{a:.3,me:1,text:'Remind me Thursday at 20:00: cancel all my trials 📦',time:'19:02'},{a:3.0,me:0,text:'✅ Got it! Thu · 20:00 → cancel all my trials 📦',time:'19:02'}]})});
sh(T('s4'),(t,r)=>{// Thursday 20:00: the reminder lands, he cancels on the laptop
 cam(lerp(440,480,r/2),1350,lerp(1.15,1.25,r/2),t,.3);eveLounge(t,{tv:0});boxSofa(t,{x:760,y:1600,s:.8,eyes:r>1.2?'wide':'smug',mouth:r>1.2?'o':'chomp',hold:0});
 toon(380,1720,.85,Object.assign({t,eyes:r>.4?'wide':'sleepy',mouth:r>1.2?'grin':'o',armR:-70,armL:-70},MAN));
 X.save();X.translate(380,1800);rr(-120,-150,240,150,12,'#2a2a30',6);rr(-108,-138,216,126,6,r>1.2?'#1aa34a':'#e8eef8',0);txt(r>1.2?'Cancelled ✓':'Cancel trial?',0,-66,28,r>1.2?'#fff':'#222',0,'900 ');rr(-150,0,300,20,6,'#3a3a40',5);X.restore();
 X.setTransform(1,0,0,1,0,0);if(r<1.5)notif(338,C(r/.25),'Memopai','⏰ 20:00 · Cancel all your trials 📦');else tag(540,330,'THURSDAY · 20:00','#ffe14d',1)});
sh(T('s4')+2.0,(t,r)=>{// Gary escorts them out of the door one by one (tracking)
 cam(lerp(620,420,eo(C(r/2))),1250,1.15,t,.35);eveLounge(t,{tv:0});door(200,1620,.95,{open:1,inside:'#1e2448'});
 for(let k=0;k<6;k++){const p=C((r-k*.28)/1.0);if(p>=1)continue;subBox(lerp(980,170,p),1690,.7,Object.assign({t,walk:t+k,seed:k,eyes:'sad',mouth:'frown',hold:(x,y)=>{rr(x-24,y-30,48,40,4,'#c9a06a',4)}},SUBS[k]))}
 gary(640,1720,.9,{t,eyes:'happy',mouth:'grin',armR:-150,armL:30});
 X.setTransform(1,0,0,1,0,0);tag(540,330,'CANCELLED: 6 ✓','#8ff07a',C((r-.2)/.25))});
function garyHome(t){proom(t,{win:300,night:1,wall:'#a9b9d8',wall2:'#8a9bc0',floor:'#5e5a6e',floor2:'#45414f',curtain:'#3a4a7a',curtain2:'#2a3860',lamp:null});
 rr(700,420,200,150,6,'#3a3040',6);rr(712,432,176,126,3,'#e7d27a',0);txt('BEST COP',800,505,28,'#3a3040',0,'900 ');
 tv(860,1330,.75,t);X.globalAlpha=.3;ell(540,1560,520,90,'#2a2a40',0);X.globalAlpha=1}
sh(T('s5'),(t,r)=>{// Gary opens his OWN front door: his sofa is full too (seen through the doorway, push-in)
 cam(540,lerp(1100,1180,eo(C(r/2))),lerp(1.0,1.25,eo(C(r/2.4))),t,.25);
 X.fillStyle='#2a3156';X.fillRect(-2000,-2000,5000,5000);for(let k=0;k<30;k++){X.globalAlpha=.4+.4*Math.sin(t*2+k);circ(rnd(k)*1080,rnd(k+9)*700+120,3,'#fff',0)}X.globalAlpha=1;
 rr(-200,1500,1500,600,0,'#4a4a58',0);rr(150,500,780,1060,10,'#6e4a30',9);
 const op=eo(C((r-.3)/.6));X.save();X.beginPath();X.rect(180,530,720,1020);X.clip();X.translate(0,0);
 X.save();X.translate(540,1040);X.scale(.6,.6);X.translate(-540,-1240);garyHome(t);psofa(560,1560,1.05,'#a33b2b','#82301f');
 for(let k=0;k<9;k++){const S=SUBS[k%6];subBox(110+k*110,1430+(k%2)*30,.6,Object.assign({t,sit:1,seed:k,eyes:'happy',mouth:'chomp',noshadow:1},S))}X.restore();
 X.restore();X.save();X.translate(180,530);X.scale(1-op*.92,1);rr(0,0,720,1020,4,'#8a5a32',6);circ(640,520,16,'#f2c94c',5);X.restore();
 gary(560,1830,1.15,{t,eyes:r>1.0?'wide':'happy',mouth:r>1.0?'o':'grin',sweat:r>1.3?1:0,noshadow:1});
 X.setTransform(1,0,0,1,0,0);if(r>1.2)tag(540,330,"GARY'S SOFA 😳",'#ffe14d',C((r-1.2)/.25))});
sh(T('s6'),(t,r)=>{// the man texts Memopai for Gary (remind someone else)
 cam(540,960,1,t,.2);burst('#1d2b4f','#22355e',t*.3);NOFX=1;
 phoneUI(540,930,1.16,r,{typing:r>2.0&&r<2.6,list:[{a:.2,me:1,text:'Remind Officer Gary on the 1st at 9:00: check your subscriptions 💳',time:'21:15'},{a:2.6,me:0,text:'✅ Invite sent to Gary 👮',time:'21:15'}]})});
sh(T('s6')+3.6,(t,r)=>{// Gary taps Accept; on the 1st the reminder lands and the boxes tiptoe out
 cam(lerp(520,560,r/2.4),1260,lerp(1.15,1.3,r/2.4),t,.3);garyHome(t);psofa(640,1600,.9,'#a33b2b','#82301f');
 const leave=C((r-1.4)/1.2);for(let k=0;k<4;k++){const S=SUBS[k];subBox(lerp(420+k*140,-200,C(leave*1.4-k*.15)),1650,.62,Object.assign({t,walk:leave>0?t+k:null,seed:k,eyes:leave>0?'sad':'smug',mouth:leave>0?'frown':'chomp'},S))}
 gary(780,1740,.9,{t,eyes:r>1.4?'happy':'wide',mouth:r>1.4?'grin':'o',armR:-120,holdR:(x,y)=>{rr(x-30,y-56,60,100,10,'#1b1b1f',4);rr(x-24,y-48,48,84,6,'#25d366',0)}});
 X.setTransform(1,0,0,1,0,0);
 if(r<1.3){const p=C(r/.25);X.save();X.globalAlpha=p;rr(170,340,740,250,30,'rgba(255,255,255,.96)',6);avatar(250,420,42);txt('Memopai',470,420,40,'#111',0,'800 ','left');txt('Max wants to send you reminders',540,490,30,'#333',0,'600 ');
  const tap=r>.7;rr(420,515,240,60,30,tap?'#1aa34a':'#25d366',5);txt(tap?'Accepted ✓':'Accept',540,556,32,'#fff',0,'800 ');if(tap){X.globalAlpha=.4*(1-C((r-.7)/.4));circ(540,545,40+(r-.7)*120,'#fff',0)}X.restore()}
 else notif(338,C((r-1.3)/.25),'Memopai','⏰ 1st · 9:00 · Check your subscriptions 💳')});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,3,1));
