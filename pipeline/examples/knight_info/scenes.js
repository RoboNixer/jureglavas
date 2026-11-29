// 2026-11-29 18:00 FUN FACT 2 — "'Dad! The Wi-Fi's dead... did you forget to pay it?'" (look3 opener + DATA INFOGRAPHIC look8info)
const YOU={hair:'afro',hairc:'#1d1410',col:'#8a5a3c',jumper:'#d9822b'};
const KID={hair:'pigtails',hairc:'#1d1410',col:'#8a5a3c',lashes:1,jumper:'#8a5ad0'};
function phoneH(hx,hy,rot=-.15,on=0){X.save();X.translate(hx,hy-30);X.rotate(rot);if(on)glow(0,0,130,'130,240,160',.45);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,on?'#25d366':'#3a4a66',0);X.restore()}
function laptop(x,y,s,t,on){X.save();X.translate(x,y);X.scale(s,s);rr(-120,-150,240,150,12,'#2b2b33',5);
 if(on){const g=X.createLinearGradient(0,-140,0,-10);g.addColorStop(0,'#5ac8ff');g.addColorStop(1,'#ffd23f');X.fillStyle=g;X.fillRect(-108,-138,216,126);circ(-30+Math.sin(t*3)*30,-80,22,'#ff6a8a',0);circ(40,-60+Math.sin(t*5)*10,14,'#fff',0)}
 else{rr(-108,-138,216,126,6,'#11151f',0);loadWheel3(0,-75,26,t)}
 rr(-150,0,300,20,8,'#9aa0aa',5);X.restore()}
function living(t,o={}){proom(t,{win:640,plant:990,frame:[180,600],wall:o.warm?'#fbe3c6':'#dfe4ee',wall2:o.warm?'#f0c99c':'#c5cede'});
 if(!o.warm){X.save();X.globalAlpha=.18;X.fillStyle='#1a2340';X.fillRect(-2000,-2000,5000,5000);X.restore()}
 // shelf with books + the router
 rr(130,880,330,22,6,'#8a5e34',4);for(let i=0;i<4;i++)rr(340+i*28,790+(i%2)*14,24,90-(i%2)*14,4,['#e0453a','#3a7fd0','#ffd23f','#5aa060'][i],3);
 router3(240,878,.62,{t,on:!!o.on});
 // lamp + rug
 rr(880,1060,16,300,6,'#3a3a40',0);X.save();X.fillStyle=o.warm?'#ffe7a8':'#d8d2c0';X.beginPath();X.moveTo(830,1060);X.lineTo(946,1060);X.lineTo(920,980);X.lineTo(856,980);X.closePath();X.fill();X.restore();if(o.warm)glow(888,1040,200,'255,220,150',.45);
 X.save();X.globalAlpha=.9;X.fillStyle='#4a6fa0';X.beginPath();X.ellipse(540,1600,520,90,0,0,7);X.fill();X.strokeStyle='#f3d8a0';X.lineWidth=10;X.beginPath();X.ellipse(540,1600,470,70,0,0,7);X.stroke();X.restore();
 // night window life: a plane blinking across
 const bx=((t*70)%700)+300;X.save();X.globalAlpha=.8;circ(bx,520+Math.sin(t)*6,5,Math.sin(t*8)>0?'#ff5050':'#fff',0);X.restore()}
// A: HOOK. Close on the sad router (red light, droopy antennas), whip-pan to your daughter with a frozen laptop and you with a fan of paid bills
function shotA(t,r,lab=1){const k=eio(C((r-.5)/.9));cam(lerp(270,560,k),lerp(820,1140,k),lerp(1.55,1.0,k),t,.3);
 living(t);psofa(560,1330,1.0,'#7a5fa8','#64508c');
 const kw=eo(C((r-.3)/1.0));sm(lerp(-120,330,kw),1800,.76,Object.assign({t,walk:r<1.3?t:null,talk:r>.05&&r<2.6?t:null,brow:'angry',mouth:'open',look:[.8,0],armL:120,bendL:-80,holdL:(x,y)=>laptop(x+40,y+10,.55,t,0),armR:r>1.2?lerp(30,150,C((r-1.2)/.2)):40,bendR:-20},KID));
 sm(740,1800,.98,Object.assign({t,eyes:r>1.6?'wide':'open',brow:r>1.6?'worried':'flat',mouth:r>1.6?'o':'smile',sweat:r>1.8,look:[-.6,.1],armR:75,bendR:-60,holdR:(x,y)=>{for(let i=0;i<4;i++)billCard3(x-50+i*12,y-40-i*8,.42,{title:'',icon:'🧾',rot:-.3+i*.18,stamp:0})},armL:20},YOU));
 if(lab)label3('You, Sunday night 😬',C((r-1.3)/.3));}
sh(0,(t,r)=>shotA(t,r));
// B: the bills board: 7 PAID stamps land one by one, camera tracks along; the 8th (WI-FI) slams UNPAID
sh(T('f1')-.1,(t,r)=>{const pan=eio(C(r/1.6)),pin=eio(C((r-1.9)/.6));cam(lerp(lerp(420,560,pan),780,pin),lerp(lerp(900,1000,pan),1100,pin),lerp(lerp(1.1,.98,pan),1.45,pin),t,.25);
 proom(t,{wall:'#e9e2d2',wall2:'#d6ccb6'});
 rr(120,640,840,700,24,'#b98a55',8);rr(140,660,800,660,16,'#d7ad78',0);for(let i=0;i<60;i++){X.globalAlpha=.25;circ(160+infoRnd(i)*760,680+infoRnd(i+3)*620,4,'#8a6238',0)}X.globalAlpha=1;
 const B=[['RENT','🏠'],['POWER','💡'],['WATER','💧'],['PHONE','📱'],['CAR','🚗'],['GYM','🏋️'],['TV','📺'],['WI-FI','📶']];
 B.forEach(([n,ic],i)=>{const x=250+(i%4)*195,y=820+Math.floor(i/4)*300;circ(x,y-62,9,'#e0453a',0);billCard3(x+(i==7&&r>2.0?Math.sin(t*50)*4:0),y,.9,{title:n,icon:ic,rot:(infoRnd(i)-.5)*.12,paid:i<7,stamp:C((r-.25-i*.22)/.2)})});
 if(r>2.0)glow(835,1120,180,'255,77,94',.35);
 label3('Your bills 🧾',C((r-.05)/.3));});
// C: DATA INFOGRAPHIC. Pull out from rack #1: eight servers, update bars sweep across, seven turn UPDATED ✓; #8 stays dark
const RX=[230,420,610,800],RY=[930,1440];
function racks(t,r,f){for(let i=0;i<8;i++){const x=RX[i%4],y=RY[Math.floor(i/4)];const o=f(i);infoRack(x,y,.82,Object.assign({t,n:i+1},o))}}
sh(T('b1')-.15,(t,r)=>{const k=eio(C((r-.2)/2.2));cam(lerp(240,540,k),lerp(780,1020,k),lerp(1.7,.98,k),t,.15);
 infoBg(t,{tapeY:300});
 racks(t,r,i=>{if(i==7)return{st:'idle'};const s0=1.6+i*.3;return r<s0?{st:'idle'}:(r<s0+.45?{st:'upd',p:(r-s0)/.45}:{st:'ok',p:C((r-s0-.45)/.25)})});
 infoChip('📈 Knight Capital · 1 Aug 2012',C((r-.3)/.3))});
// D: push in on #8: a sleepy technician with a mug walks past it; the bar never comes; OLD CODE pops + red cross
sh(T('b2')-.1,(t,r)=>{const k=eio(C(r/1.6));cam(lerp(620,760,k),lerp(1240,1240,k),lerp(1.2,1.55,k),t,.15);
 infoBg(t,{tapeY:300});
 racks(t,r,i=>i==7?(r>1.0?{st:'old',p:C((r-1.0)/.25)}:{st:'idle'}):{st:'ok'});
 const w=C(r/1.4);sm(lerp(460,1000,w),1640,.42,{t,walk:t,eyes:'closed',brow:'flat',mouth:'o',jumper:'#3a7fd0',hair:'short',hairc:'#5a3a22',col:'#f0c49a',look:[1,0],armR:80,bendR:-90,holdR:(x,y)=>pmug(x,y-10,.5,'#ffd23f'),armL:20});
 if(r>1.1)infoTick(800,1020,1.1,false,C((r-1.1)/.25))});
// E: #8 goes rogue: red pulse, LEDs strobe, BUY/SELL orders spray out of it; camera shakes and drifts back
sh(T('b3')-.1,(t,r)=>{const k=eo(C(r/3.6));cam(lerp(760,560,k),lerp(1200,1080,k),lerp(1.45,1.05,k),t,.15+C((r-.4)/.3)*1.4);
 infoBg(t,{tapeY:300,mid:r>.4?'#2a1426':INFO_BG});
 racks(t,r,i=>i==7?{st:'bad'}:{st:'ok'});
 infoOrders(800,1100,t,C((r-.4)/.4),{n:34,spread:640});
 if(r>.5&&r<.9)impact(C((r-.5)/.4));
 infoChip('⚠ 1 forgotten server',C((r-.2)/.3))});
// F: the money ticker: $0 → $440,000,000+ while a clock runs 09:30 → 10:15; stamp 45 MINUTES
sh(T('b4')-.1,(t,r)=>{cam(540,lerp(1060,980,eo(C(r/4))),lerp(1.12,1.0,eo(C(r/4))),t,.1);
 infoBg(t,{tapeY:300,mid:'#1a1730'});
 for(let i=0;i<6;i++){const x=180+i*144,h=lerp(420,40,C((r-.3-i*.25)/1.2))*(1-i*.06);rr(x-40,1420-h,80,h,8,i%2?'#ff6b78':INFO_R,0)}
 const m=Math.min(45,Math.floor(lerp(0,45,C((r-.2)/2.6))));docClock(540,770,120,m>=30?10:9,(30+m)%60,{p:C(r/.3)});
 infoTicker(540,1140,lerp(0,440000000,Math.pow(C((r-.2)/2.6),1.6)),{label:'LOST IN 45 MINUTES',plus:r>2.8,p:C((r-.1)/.3)});
 if(r>3.0)stampBig('45 MINUTES',INFO_R,-.08,C((r-3.0)/.25),560)});
// G: home, sofa: you voice-note Memopai while your daughter stands arms folded; the UNPAID bill flies into the phone
const G0=T('s1')-.15,GC=2.6;
sh(G0,(t,r)=>{cam(lerp(480,560,eo(C(r/GC))),lerp(1140,1060,eo(C(r/GC))),lerp(1.0,1.12,eio(C(r/GC))),t,.2);
 living(t);psofa(560,1330,1.0,'#7a5fa8','#64508c');
 sm(420,1640,.98,Object.assign({t,sit:1,eyes:'open',brow:'up',mouth:r>.3?'open':'smile',talk:r>.3?t:null,look:[.5,-.2],armR:150,bendR:-140,holdR:(x,y)=>phoneH(x,y,.2,1),armL:30,bendL:-20},YOU));
 sm(780,1800,.74,Object.assign({t,brow:'up',mouth:'smirk',lid:.4,look:[-.7,0],armL:60,bendL:-120,armR:60,bendR:-120},KID));
 const fl=C((r-.9)/1.1);if(fl<1)billCard3(lerp(250,500,eo(fl)),lerp(860,1000,eo(fl)),lerp(.6,.15,fl),{title:'WI-FI',icon:'📶',paid:false,rot:fl*4});
 if(r>1.8)sparkles(500,1000,C((r-1.8)/.8),10,140,'#7cf0a0');
 label3('Voice note 🎙️',C((r-.1)/.3));});
sh(G0+GC,(t,r)=>{NOFX=1;X.fillStyle='#1d2a40';X.fillRect(-500,-500,2200,3000);for(let k=0;k<20;k++){X.globalAlpha=.08;circ((k*197)%1080,(k*331+t*40)%1920,30+(k%4)*20,'#7cf0a0',0)}X.globalAlpha=1;
 const q=r+.5;phoneUI(540,860,1.0,q,{list:[{a:0,me:1,voice:1,dur:'0:04',pl:C(q/.8),time:'21:14'},{a:.3,me:1,text:'Every 1st of the month at 9: pay the internet 📶',time:'21:14'},{a:.9,me:0,text:'✅ Got it! Every month on the 1st · 09:00 🔁 Next: Tue 1 Dec',time:'21:14'}]})});
// H: Tue 1 Dec, 09:00 kitchen: the reminder lands, you pay on the phone, the router on the counter turns green
sh(T('s2')-.1,(t,r)=>{cam(lerp(620,520,eo(C(r/2.0))),1130,lerp(1.14,1.02,eo(C(r/2.0))),t,.2);
 proom(t,{win:820,plant:110,wall:'#fff1d6',wall2:'#f5d9a8'});glow(860,560,300,'255,240,190',.35);
 wclock(230,860,.8,9,0);
 rr(120,1440,840,40,10,'#9a6b3c',5);rr(160,1480,30,300,6,'#7a4f2c',4);rr(890,1480,30,300,6,'#7a4f2c',4);
 rr(640,1250,190,190,14,'#fff',6);rr(640,1250,190,56,14,'#e0453a',0);txt('DEC',735,1278,34,'#fff',0,'900 ');txt('1',735,1375,90,'#151515',0,'900 ');
 router3(260,1440,.55,{t,on:r>1.3});pmug(430,1440,.7,'#3a7fd0');
 const pay=r>.9;sm(560,1800,1.0,Object.assign({t,eyes:r>.25&&r<.9?'wide':'happy',brow:'up',mouth:pay?'grin':'o',look:[pay?-.4:-.3,.1],armR:pay?140:80,bendR:pay?-130:-60,holdR:(x,y)=>phoneH(x,y,pay?.3:-.2,1),armL:20},YOU));
 if(r>.2&&r<1.3)notif(338,C((r-.2)/.3)*(1-C((r-1.1)/.2)),'Memopai','📶 Pay the internet · Tue 09:00');
 if(r>1.3)label3('Tue 1 Dec, 09:00 ✅',C((r-1.3)/.2))});
// I: PAYOFF = frame 1 reversed: warm living room, router smiling green, laptop playing, your daughter hugs you
sh(T('p1')-.3,(t,r)=>{const k=eio(C(r/2.6));cam(lerp(300,560,k),lerp(860,1120,k),lerp(1.4,.98,k),t,.25);
 living(t,{warm:1,on:1});glow(240,760,260,'62,224,138',.25);psofa(560,1330,1.0,'#7a5fa8','#64508c');
 sm(450,1800,.76,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.6,-.2],armL:120,bendL:-80,holdL:(x,y)=>laptop(x+40,y+10,.55,t,1),armR:r>1.2?lerp(40,100,C((r-1.2)/.3)):40,bendR:-10},KID));
 sm(760,1800,.98,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[-.5,0],armL:r>1.2?lerp(20,80,C((r-1.2)/.3)):20,bendL:-60,armR:20,bendR:-10},YOU));
 if(r>1.6)sparkles(600,900,C((r-1.6)/.8),8,180,'#ff8ab0');
 if(r>.5)label3('You, 8 out of 8 😌',C((r-.5)/.3))});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,1.9,0));
