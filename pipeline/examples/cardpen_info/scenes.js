// 2026-12-06 18:00 FUN FACT 2 — "'Dad! It froze on the penalty... it says your card expired!'" (look3 opener + DATA INFOGRAPHIC look8info v3)
const DAD={hair:'bald',beard:1,hairc:'#6a4a2c',col:'#f0c49a',jumper:'#2e9d5a'};
const KID={hair:'braids',beadc:'#ffd23f',hairc:'#1d1410',col:'#b07850',lashes:1,jumper:'#2e9d5a'};
// ---- new look3 props (craft ladder; promoted to look3.js) ----
// flatTV3(x,y,s,{t,run:0..1 penalty run-up,frozen,expired:0..1 panel,goal:0..1}) wall/stand flat TV showing a football penalty
function flatTV3(x,y,s=1,o={}){const t=o.t||0,W=520,H=300;X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.3;ell(0,H/2+140,300,22,'#000',0);X.globalAlpha=1;
 rr(-150,H/2+20,300,110,10,'#3a2a20',5);rr(-130,H/2+40,120,70,6,'#4a3628',0);rr(10,H/2+40,120,70,6,'#4a3628',0);circ(100,H/2+75,5,'#3ef0ff',0);
 rr(-30,H/2,60,28,6,'#222',0);
 rr(-W/2-16,-H/2-16,W+32,H+32,14,'#151518',5);
 X.save();X.beginPath();X.rect(-W/2,-H/2,W,H);X.clip();
 for(let i=0;i<8;i++){X.fillStyle=i%2?'#3fa34d':'#4bb85a';X.fillRect(-W/2,-H/2+i*H/8,W,H/8)}
 X.fillStyle='#2b2b40';X.fillRect(-W/2,-H/2,W,46);for(let i=0;i<40;i++){circ(-W/2+8+i*13.5,-H/2+14+(i%3)*10,5,['#e0453a','#fff','#ffd23f','#3a7fd0'][i%4],0)}
 X.strokeStyle='#fff';X.lineWidth=4;X.strokeRect(-110,-H/2+50,220,70);X.beginPath();X.arc(0,60,30,0,7);X.stroke();
 // goal net
 X.strokeStyle='#fff';X.lineWidth=6;X.strokeRect(-80,-H/2+40,160,44);X.lineWidth=1.5;for(let i=-80;i<=80;i+=12){X.beginPath();X.moveTo(i,-H/2+40);X.lineTo(i,-H/2+84);X.stroke()}
 const run=o.frozen?.7:C(o.run==null?1:o.run),g=C(o.goal||0);
 // keeper
 const kx=o.frozen?0:(g>0?lerp(0,-60,g):Math.sin(t*6)*14);rr(kx-12,-H/2+60,24,30,6,'#ffd23f',0);circ(kx,-H/2+54,9,'#f0c49a',0);
 // player running up + ball
 const px=lerp(-40,-8,run),py=lerp(120,70,run);rr(px-11,py-30,22,30,6,'#e0453a',0);circ(px,py-38,9,'#8a5a3c',0);
 const bx=g>0?lerp(10,50,g):10,by=g>0?lerp(56,-H/2+60,g):56;circ(bx,by,8,'#fff',2);
 X.fillStyle='rgba(0,0,0,.55)';rr(-W/2+12,H/2-44,150,32,8,'rgba(0,0,0,.6)',0);txt(g>0?'2 - 1':'1 - 1',-W/2+87,H/2-22,22,'#fff',0,'900 ');
 if(o.frozen){X.fillStyle='rgba(20,20,30,.45)';X.fillRect(-W/2,-H/2,W,H)}
 const e=C(o.expired||0);if(e>0){X.save();X.translate(0,10);X.scale(eo(e),eo(e));rr(-200,-78,400,156,18,'#fff',0);rr(-200,-78,400,52,18,'#e0453a',0);X.fillStyle='#e0453a';X.fillRect(-200,-40,400,14);
  txt('⚠ CARD EXPIRED',0,-50,30,'#fff',0,'900 ');txt('Update your payment',0,6,26,'#333',0,'700 ');rr(-90,30,180,36,18,'#3a7fd0',0);txt('Update',0,49,22,'#fff',0,'800 ');X.restore()}
 if(g>.3){X.globalAlpha=C((g-.3)/.2)*(.6+.4*Math.sin(t*14));txt('GOAL!',0,10,96,'#ffd23f',0,'900 ');X.globalAlpha=1}
 X.restore();
 X.globalAlpha=.12;X.fillStyle='#fff';X.beginPath();X.moveTo(-W/2,-H/2);X.lineTo(-W/2+140,-H/2);X.lineTo(-W/2+40,H/2);X.lineTo(-W/2,H/2);X.fill();X.globalAlpha=1;
 if(!o.frozen||e<.5)glow(0,0,320,o.expired?'255,80,90':'120,220,140',.18);
 X.restore()}
// bankCard3(x,y,s,{exp,name,expired:0..1 stamp,rot,col}) bank card with chip, contactless arcs, expiry date and an EXPIRED stamp
function bankCard3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 X.globalAlpha=.3;rr(-158,-92,330,200,22,'#000',0);X.globalAlpha=1;
 const g=X.createLinearGradient(-170,-100,170,100);g.addColorStop(0,o.col||'#3a4fd0');g.addColorStop(1,'#7a3ad0');X.fillStyle=g;rr(-170,-104,340,208,22,null,0);X.fill();X.lineWidth=5;X.strokeStyle='#151515';X.stroke();
 X.globalAlpha=.15;circ(110,-60,90,'#fff',0);circ(150,40,70,'#fff',0);X.globalAlpha=1;
 rr(-130,-40,62,48,8,'#e8c45a',3);X.strokeStyle='#a8892a';X.lineWidth=2;X.beginPath();X.moveTo(-130,-16);X.lineTo(-68,-16);X.moveTo(-99,-40);X.lineTo(-99,8);X.stroke();
 X.strokeStyle='#fff';X.lineWidth=4;for(let i=0;i<3;i++){X.beginPath();X.arc(-40,-16,10+i*9,-.8,.8);X.stroke()}
 txt('•••• •••• •••• 4821',-10,40,26,'#fff',0,'800 ');txt('EXP '+(o.exp||'11/26'),70,80,24,'#fff',0,'900 ');txt(o.name||'DAD',-110,80,20,'#dfe0ff',0,'800 ');
 const e=C(o.expired||0);if(e>0){X.save();X.rotate(-.18);X.scale(lerp(1.8,1,eo(e)),lerp(1.8,1,eo(e)));X.globalAlpha=C(e*3);X.strokeStyle='#e0453a';X.lineWidth=8;rr(-150,-40,300,80,10,null,0);X.stroke();txt('EXPIRED',0,14,56,'#e0453a',0,'900 ');X.restore()}
 X.restore()}
// ---- new look8info parts (promoted to look8info.js) ----
// infoCert(x,y,s,{title,valid,day,p,expired:0..1,t}) a digital certificate document with a seal, a flip calendar ticking towards the expiry day, and an EXPIRED stamp
function infoCert(x,y,s=1,o={}){const p=o.p==null?1:o.p;if(p<=0)return;const t=o.t||0;X.save();X.translate(x,y);const k=eo(C(p));X.scale(s*k,s*k);
 X.globalAlpha=.35;rr(-300,-372,620,760,26,'#000',0);X.globalAlpha=1;rr(-310,-380,620,760,26,'#f7f3e8',6);
 X.strokeStyle='#c9b98a';X.lineWidth=4;rr(-286,-356,572,712,18,null,0);X.stroke();
 txt('🔒',0,-290,60,'#000',0,'');txt(o.title||'NETWORK CERTIFICATE',0,-210,34,'#1d2a40',0,'900 ');
 for(let i=0;i<4;i++){rr(-220,-150+i*40,440-(i%2)*80,14,7,'#d8d0bc',0)}
 txt('VALID UNTIL',0,60,28,'#6a6a6a',0,'800 ');
 // flip calendar
 const day=o.day||6;rr(-110,90,220,200,18,'#fff',5);rr(-110,90,220,60,18,'#e0453a',0);X.fillStyle='#e0453a';X.fillRect(-110,130,220,20);txt('DEC 2018',0,130,30,'#fff',0,'900 ');
 txt(String(day).padStart(2,'0'),0,248,110,'#151515',0,'900 ');
 // seal
 X.save();X.translate(220,250);X.rotate(t*.6);for(let i=0;i<16;i++){X.rotate(Math.PI/8);rr(-10,-62,20,24,4,'#e8b23a',0)}X.restore();circ(220,250,46,'#e8b23a',4);txt('✓',220,268,48,'#fff',0,'900 ');
 const e=C(o.expired||0);if(e>0){X.save();X.translate(0,-30);X.rotate(-.2);X.scale(lerp(2,1,eo(e)),lerp(2,1,eo(e)));X.globalAlpha=C(e*3);X.strokeStyle='#e0453a';X.lineWidth=12;rr(-250,-70,500,140,16,null,0);X.stroke();txt('EXPIRED',0,26,104,'#e0453a',0,'900 ');X.restore()}
 X.restore()}
// infoPhones(x,y,{cols,rows,gap,s,dead:0..1 wave,t}) a grid of phones whose signal bars die in a wave (left->right, top->bottom), red cross when dead
function infoPhones(x,y,o={}){const c=o.cols||6,rw=o.rows||5,g=o.gap||120,s=o.s||1,t=o.t||0,d=o.dead||0;
 for(let j=0;j<rw;j++)for(let i=0;i<c;i++){const px=x+(i-(c-1)/2)*g,py=y+(j-(rw-1)/2)*g*1.45,idx=(i+j*1.3)/(c+rw*1.3),dead=d>idx;
  X.save();X.translate(px,py+Math.sin(t*2+i+j)*3);X.scale(s,s);rr(-34,-62,68,124,12,'#1b1b1f',4);rr(-27,-52,54,100,7,dead?'#2a2f3a':'#3a7fd0',0);
  if(!dead){for(let b=0;b<4;b++)rr(-18+b*10,-8-b*8,7,10+b*8,2,'#fff',0);txt('4G',0,30,18,'#fff',0,'900 ')}
  else{X.strokeStyle='#ff4d5e';X.lineWidth=7;X.lineCap='round';X.beginPath();X.moveTo(-14,-14);X.lineTo(14,14);X.moveTo(14,-14);X.lineTo(-14,14);X.stroke();txt('NO DATA',0,34,11,'#ff8a96',0,'900 ')}
  X.restore()}}
// ---- sets ----
function phoneH(hx,hy,rot=-.15,on=0){X.save();X.translate(hx,hy-30);X.rotate(rot);if(on)glow(0,0,130,'130,240,160',.45);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,on?'#25d366':'#3a4a66',0);X.restore()}
function room(t,o={}){lounge3(t,{night:1,cal:0,tree:0,sofa:0});
 // TV wall + bunting scarf
 flatTV3(340,890,o.tvs||1.12,{t,run:o.run,frozen:o.frozen,expired:o.expired,goal:o.goal});
 // sofa (front, lower)
 psofa(600,1420,1.05,'#3a6fa0','#2e5a86');}
function dadSofa(t,o={}){sm(o.x||640,1700,.96,Object.assign({t,sit:1},DAD,o.p||{}));scarf3(o.x||640,1700,.96,'#e0453a')}
// A: HOOK. Close on the TV: the penalty run-up, then FREEZE + CARD EXPIRED; pull out: kid points, dad frozen with popcorn
function shotA(t,r,lab=1){const k=eio(C((r-.5)/1.0));cam(lerp(330,560,k),lerp(900,1150,k),lerp(1.6,1.0,k),t,.3);
 const fr=r>.55;room(t,{run:C(r/.55),frozen:fr,expired:C((r-.6)/.3)});
 sm(640,1700,.96,Object.assign({t,sit:1,eyes:fr?'wide':'open',brow:fr?'worried':'up',mouth:fr?'o':'grin',sweat:r>1.6,look:[-.7,-.2],armR:fr?150:130,bendR:-40,holdR:(x,y)=>popcorn3(x,y,.5),armL:30,bendL:-30},DAD));scarf3(640,1700,.96,'#e0453a');
 const kw=eo(C((r-.2)/.8));sm(lerp(1150,800,kw),1780,.74,Object.assign({t,walk:r<1.0?t:null,talk:r>.05&&r<2.6?t:null,brow:'angry',mouth:'open',look:[-1,0],armL:fr?160:40,bendL:0,armR:30},KID));
 if(lab)label3('You, Sunday night ⚽',C((r-1.4)/.3));}
sh(0,(t,r)=>shotA(t,r));
// B: close-up: the card slides out of the wallet on the coffee table, EXPIRED stamps in
sh(T('f1')-.1,(t,r)=>{const k=eio(C(r/2.4));cam(lerp(520,540,k),lerp(1080,1000,k),lerp(1.0,1.15,k),t,.2);
 pblur(6,()=>room(t,{frozen:1,expired:1}));X.save();X.globalAlpha=.35;X.fillStyle='#1a1230';X.fillRect(-500,-500,2200,3000);X.restore();
 rr(80,1180,920,60,20,'#7a4f2c',6);rr(80,1220,920,400,10,'#8a5e34',0);
 rr(220,1080,260,120,16,'#3a2418',5);popcorn3(780,1180,.9);
 const sl=eo(C((r-.2)/.6));bankCard3(lerp(350,520,sl),lerp(1120,960,sl),lerp(.6,1.3,sl),{exp:'11/26',expired:C((r-1.1)/.25),rot:lerp(-.3,-.06,sl)});
 if(r>1.1&&r<1.4)impact(C((r-1.1)/.3));
 label3('Your card 💳',C((r-.05)/.3));});
// C: DATA INFOGRAPHIC: the network certificate, calendar ticks 03 -> 06 DEC 2018, EXPIRED slams in
sh(T('b1')-.15,(t,r)=>{const k=eio(C(r/4));cam(lerp(540,540,k),lerp(1060,1000,k),lerp(.95,1.12,k),t,.15);
 infoBg(t,{tapeY:300});
 const dEnd=T('b2')-T('b1')+.15,day=Math.min(6,3+Math.floor(C((r-.8)/(dEnd-.6))*4));
 infoCert(540,1010,.9,{t,p:C((r-.1)/.4),day,expired:C((r-dEnd-.5)/.25)});
 if(r>dEnd+.5&&r<dEnd+.8)impact(C((r-dEnd-.5)/.3));
 infoChip('📡 UK phone network · 6 Dec 2018',C((r-.3)/.3))});
// D: 40 phones lose their bars in a wave; counter to 32,000,000
sh(T('b3')-.1,(t,r)=>{const k=eo(C(r/4));cam(540,lerp(1080,1020,k),lerp(1.25,1.0,k),t,.1);
 infoBg(t,{tapeY:300,mid:'#1a1730'});
 infoPhones(540,1160,{cols:6,rows:5,gap:118,s:.9,t,dead:C((r-.3)/2.2)});
 infoCount(540,560,Math.round(lerp(0,32000000,Math.pow(C((r-.3)/2.2),1.4))),'PHONES WITHOUT DATA',C((r-.1)/.3),INFO_R);});
// E: back home: dad texts Memopai on the sofa, the expired card flies into the phone; then the chat full screen
const E0=T('s1')-.15,EC=2.8;
sh(E0,(t,r)=>{cam(lerp(500,560,eo(C(r/EC))),lerp(1120,1080,eo(C(r/EC))),lerp(1.0,1.12,eio(C(r/EC))),t,.2);
 room(t,{frozen:1,expired:1});
 sm(560,1700,.96,Object.assign({t,sit:1,eyes:'open',brow:'up',mouth:'smile',look:[.4,.3],armR:150,bendR:-140,holdR:(x,y)=>phoneH(x,y,.2,1),armL:30,bendL:-20},DAD));scarf3(560,1700,.96,'#e0453a');
 sm(800,1780,.74,Object.assign({t,brow:'up',mouth:'smirk',lid:.4,look:[-.7,0],armL:60,bendL:-120,armR:60,bendR:-120},KID));
 const fl=C((r-.8)/1.1);if(fl<1)bankCard3(lerp(330,600,eo(fl)),lerp(900,1000,eo(fl)),lerp(.5,.1,fl),{rot:fl*5});
 if(r>1.8)sparkles(600,1000,C((r-1.8)/.8),10,140,'#7cf0a0');
 label3('Text Memopai 💬',C((r-.1)/.3));});
sh(E0+EC,(t,r)=>{NOFX=1;X.fillStyle='#24183a';X.fillRect(-500,-500,2200,3000);for(let k=0;k<20;k++){X.globalAlpha=.08;circ((k*197)%1080,(k*331+t*40)%1920,30+(k%4)*20,'#7cf0a0',0)}X.globalAlpha=1;
 const q=r+.4;phoneUI(540,860,1.0,q,{list:[{a:0,me:1,text:'On 25 Feb, remind me: update my card on the TV 📺',time:'21:42'},{a:.9,me:0,text:'✅ Got it! Thu 25 Feb · 09:00 📺',time:'21:42'}]})});
// F: Thu 25 Feb 09:00 kitchen: the reminder lands, dad types the new card in, green tick
sh(T('s2')-.1,(t,r)=>{cam(lerp(620,520,eo(C(r/2.0))),1130,lerp(1.14,1.02,eo(C(r/2.0))),t,.2);
 proom(t,{win:820,plant:110,wall:'#e6f1ff',wall2:'#c8dcf2'});glow(860,560,300,'255,240,190',.35);
 wclock(230,860,.8,9,0);
 rr(120,1440,840,40,10,'#9a6b3c',5);rr(160,1480,30,300,6,'#7a4f2c',4);rr(890,1480,30,300,6,'#7a4f2c',4);
 rr(640,1250,190,190,14,'#fff',6);rr(640,1250,190,56,14,'#3a7fd0',0);txt('FEB',735,1278,34,'#fff',0,'900 ');txt('25',735,1375,84,'#151515',0,'900 ');
 pmug(430,1440,.7,'#e0453a');const done=r>1.3;bankCard3(300,1400,.45,{exp:'02/30',col:'#2e9d5a',rot:-.1});
 sm(560,1800,1.0,Object.assign({t,eyes:r>.25&&r<.9?'wide':'happy',brow:'up',mouth:done?'grin':'o',look:[-.3,.1],armR:done?140:80,bendR:done?-130:-60,holdR:(x,y)=>phoneH(x,y,done?.3:-.2,1),armL:20},DAD));
 if(r>.2&&r<1.3)notif(338,C((r-.2)/.3)*(1-C((r-1.1)/.2)),'Memopai','📺 Update your card on the TV');
 if(r>1.3)label3('Thu 25 Feb, 09:00 ✅',C((r-1.3)/.2))});
// G: PAYOFF = frame 1 reversed: same room, the penalty goes in, GOAL, both jump
sh(T('p1')-.3,(t,r)=>{const k=eio(C(r/2.4));cam(lerp(330,560,k),lerp(900,1150,k),lerp(1.5,1.0,k),t,.25);
 const g=C((r-.3)/.6);room(t,{run:C(r/.3),goal:g});
 const j=g>=1?Math.abs(Math.sin(t*7))*40:0;
 sm(640,1700-j,.96,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[-.6,-.3],armL:g>=1?170:40,bendL:0,armR:g>=1?170:40,bendR:0},DAD));scarf3(640,1700-j,.96,'#e0453a');
 sm(810,1780-j*.8,.74,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[-1,-.2],armL:g>=1?170:40,bendL:0,armR:g>=1?160:30,bendR:0},KID));
 if(g>=1)confetti(540,700,C((r-.9)/1.5));
 if(r>1.2)label3('You, every penalty ✅',C((r-1.2)/.3))});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,1.9,0));
