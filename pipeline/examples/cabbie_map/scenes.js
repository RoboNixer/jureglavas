// 2026-11-30 18:00 FUN FACT 2 — "'Dad! We were meant to be at the dentist at four!'" (look3 opener + MAP INFOGRAPHIC look8info v2)
const YOU={hair:'spike',hairc:'#1d1410',col:'#a86b45',jumper:'#c99a2e'};
const KID={hair:'braids',hairc:'#1d1410',beadc:'#ffd23f',col:'#a86b45',lashes:1,jumper:'#e0453a'};
function phoneK(x,y,rot,t,ring){X.save();X.translate(x,y);X.rotate(rot);if(ring)glow(0,-20,120,'255,90,90',.35+.15*Math.sin(t*20));
 rr(-44,-80,88,160,14,'#1b1b1f',5);rr(-36,-70,72,140,8,'#222c3d',0);circ(0,-30,18,'#fff',0);txt('🦷',0,-28,22,'#000',0);
 txt('Dentist',0,8,15,'#fff',0,'800 ');txt('3 missed',0,30,13,'#ff6b78',0,'800 ');circ(-18,56,10,'#ff4d5e',0);circ(18,56,10,'#3ee08a',0);X.restore()}
function phoneH(hx,hy,rot=-.15,on=0){X.save();X.translate(hx,hy-30);X.rotate(rot);if(on)glow(0,0,130,'130,240,160',.45);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,on?'#25d366':'#3a4a66',0);X.restore()}
function calWall(x,y,s,circled){X.save();X.translate(x,y);X.scale(s,s);rr(-120,-150,240,300,14,'#fff',6);rr(-120,-150,240,62,14,'#3a7fd0',0);txt('NOVEMBER',0,-118,26,'#fff',0,'900 ');
 for(let i=0;i<20;i++){const cx=-90+(i%5)*45,cy=-60+Math.floor(i/5)*50;txt(String(10+i),cx,cy,18,'#5a6070',0,'700 ')}
 txt('DENTIST 4PM',0,128,26,'#e0453a',0,'900 ');X.strokeStyle='#e0453a';X.lineWidth=6;X.beginPath();X.ellipse(0,126,104,26,-.05,0,6.3*C(circled));X.stroke();X.restore()}
function kitchen(t,o={}){proom(t,{win:780,plant:120,wall:o.eve?'#e9dcc4':'#fbe9cf',wall2:o.eve?'#d4c19e':'#f2d4a6',night:!!o.eve});
 // counters + cupboards (depth)
 rr(80,1180,920,30,8,'#7a5534',5);rr(100,1210,880,340,10,'#e7e1d6',5);for(let i=0;i<4;i++){rr(120+i*215,1240,195,280,8,'#f3efe8',4);circ(300+i*215-90,1380,7,'#8a8f99',0)}
 rr(120,520,260,150,10,'#efe6d8',5);rr(130,530,115,130,6,'#f7f1e7',3);rr(255,530,115,130,6,'#f7f1e7',3);
 // kettle steam = background life
 rr(560,1090,90,90,22,'#d64545',5);rr(640,1110,30,14,6,'#d64545',0);for(let i=0;i<4;i++){const ph=(t*.7+i/4)%1;X.globalAlpha=(1-ph)*.5;circ(600+Math.sin(ph*6+i)*14,1080-ph*160,14+ph*20,'#fff',0)}X.globalAlpha=1;
 pmug(470,1180,.55,'#3a7fd0');calWall(300,860,.95,o.circ==null?1:o.circ);wclock(820,640,.75,o.h==null?4:o.h,o.m==null?40:o.m)}
// A: HOOK. Close on the ringing phone in your daughter's hand, pull out: she bursts in, you freeze with a mug; calendar 'DENTIST 4PM' circled, clock 16:40
function shotA(t,r,lab=1){const k=eio(C((r-.4)/1.0));cam(lerp(330,560,k),lerp(1200,1110,k),lerp(1.45,1.0,k),t,.3);
 kitchen(t,{circ:C((r-1.0)/.5)});
 const kw=eo(C(r/.9));sm(lerp(160,360,kw),1800,.78,Object.assign({t,walk:r<.9?t:null,talk:r<2.8?t:null,brow:'angry',mouth:'open',look:[.8,-.1],armL:150,bendL:-40,holdL:(x,y)=>phoneK(x+10,y-40,.15,t,1),armR:30},KID));
 sm(720,1800,1.0,Object.assign({t,eyes:r>1.3?'wide':'open',brow:r>1.3?'worried':'flat',mouth:r>1.3?'o':'smile',sweat:r>1.6,look:[-.7,0],armR:70,bendR:-90,holdR:(x,y)=>pmug(x,y-8,.6,'#ffd23f'),armL:r>1.5?60:20,bendL:r>1.5?-130:0},YOU));
 if(lab)label3('You, 16:40 😬',C((r-1.4)/.3));}
sh(0,(t,r)=>shotA(t,r));
// B: close-up: a cloud of to-dos circling your head; the 🦷 card slips out and flies off frame
sh(T('f1')-.1,(t,r)=>{cam(lerp(560,600,eo(C(r/2.4))),lerp(1000,960,eo(C(r/2.4))),lerp(1.45,1.65,eio(C(r/2.4))),t,.2);
 kitchen(t,{});X.save();X.globalAlpha=.35;X.fillStyle='#1a2340';X.fillRect(-500,-500,2200,3000);X.restore();
 sm(600,1800,1.0,Object.assign({t,eyes:'dizzy',brow:'worried',mouth:'wavy',look:[0,-.4],armL:20,armR:20,tilt:Math.sin(t*2)*.05},YOU));
 const I=['🧺','📧','🎂','🧾','🛒','🔑','🐶','💡'];I.forEach((e,i)=>{const a=t*1.6+i/I.length*Math.PI*2;rr(600+Math.cos(a)*190-34,740+Math.sin(a)*50-30,68,60,14,'#fff',4);txt(e,600+Math.cos(a)*190,742+Math.sin(a)*50,34,'#000',0)});
 const f=C((r-.6)/1.2);rr(lerp(640,1150,eo(f))-50,lerp(700,420,eo(f))-34,100,68,14,'#ffe0e0',5);txt('🦷 4PM',lerp(640,1150,eo(f)),lerp(702,422,eo(f)),24,'#e0453a',0,'900 ');
 label3('Your brain 🫠',C((r-.1)/.3));});
// C: MAP INFOGRAPHIC. A blueprint city map draws itself street by street, a black cab traces a route; counter to 25,000 STREETS
sh(T('b1')-.15,(t,r)=>{const k=eio(C((r-.1)/3.0));cam(lerp(320,540,k),lerp(780,1000,k),lerp(1.8,1.0,k),t,.12);
 infoBg(t,{tape:0});infoMap(t,{p:C((r-.1)/3.2),route:C((r-1.0)/3.0),pins:12,cy:1020,w:780,h:740,center:0});
 infoCount(540,470,lerp(0,25000,Math.pow(C((r-.4)/3.0),1.3)),'STREETS 🚕',C((r-.3)/.3));});
// D: the 6-mile ring around Charing Cross closes, calendar years flip, stamp THE KNOWLEDGE
sh(T('b2')-.1,(t,r)=>{const k=eio(C(r/2.6));cam(540,lerp(1020,980,k),lerp(1.05,1.18,k),t,.12);
 infoBg(t,{tape:0});infoMap(t,{p:1,route:1,pins:12,cy:1020,w:780,h:740,ring:C((r-.1)/1.3),label:'📍 Charing Cross · 6 miles'});
 if(r<1.7)infoCount(540,470,r<.7?String(Math.max(1,Math.ceil(r/.25))):'3-4','YEARS OF STUDY 📚',C((r-.1)/.3),'#ffffff');
 if(r>1.7)stampBig('THE KNOWLEDGE',INFO_Y,-.07,C((r-1.7)/.25),470)});
// E: brain scan: the hippocampus glows and grows; scan rings
sh(T('b3')-.1,(t,r)=>{const k=eio(C(r/3.0));cam(lerp(540,560,k),lerp(1000,980,k),lerp(.95,1.15,k),t,.1);
 infoBg(t,{tape:0,mid:'#0b1f30'});infoBrain(540,1000,1.25,{t,p:C(r/.4),grow:C((r-1.0)/1.4)});
 if(r>1.2)infoPill(600,770,'+ memory centre',INFO_G,C((r-1.2)/.3),32);
 infoChip('🧠 Brain scans · UCL',C((r-.2)/.3))});
// G: evening kitchen: you voice-note Memopai, your daughter watches arms folded; the 🦷 card flies into the phone
const G0=T('s1')-.15,GC=3.2;
sh(G0,(t,r)=>{cam(lerp(480,560,eo(C(r/GC))),lerp(1120,1040,eo(C(r/GC))),lerp(1.0,1.12,eio(C(r/GC))),t,.2);
 kitchen(t,{eve:1,h:8,m:10});
 sm(460,1800,1.0,Object.assign({t,eyes:'open',brow:'up',mouth:r>.3?'open':'smile',talk:r>.3?t:null,look:[.5,-.2],armR:150,bendR:-140,holdR:(x,y)=>phoneH(x,y,.2,1),armL:30,bendL:-20},YOU));
 sm(790,1800,.76,Object.assign({t,brow:'up',mouth:'smirk',lid:.4,look:[-.7,0],armL:60,bendL:-120,armR:60,bendR:-120},KID));
 const fl=C((r-.9)/1.1);if(fl<1){rr(lerp(260,560,eo(fl))-50*(1-fl),lerp(700,960,eo(fl))-34*(1-fl),100*(1-fl)+1,68*(1-fl)+1,14,'#ffe0e0',4)}
 if(r>1.8)sparkles(560,960,C((r-1.8)/.8),10,140,'#7cf0a0');
 label3('Voice note 🎙️',C((r-.1)/.3));});
sh(G0+GC,(t,r)=>{NOFX=1;X.fillStyle='#1d2a40';X.fillRect(-500,-500,2200,3000);for(let k=0;k<20;k++){X.globalAlpha=.08;circ((k*197)%1080,(k*331+t*40)%1920,30+(k%4)*20,'#7cf0a0',0)}X.globalAlpha=1;
 const q=r+.5;phoneUI(540,860,1.0,q,{list:[{a:0,me:1,voice:1,dur:'0:03',pl:C(q/.7),time:'20:10'},{a:.3,me:1,text:'Remind me Thursday at 15:30: dentist at 4 🦷',time:'20:10'},{a:.9,me:0,text:'✅ Got it! Thu 3 Dec · 15:30',time:'20:10'}]})});
// H: Thursday 15:30 hallway: the reminder lands, you grab the keys, she pulls on her coat
function hall(t){proom(t,{win:0,frame:[700,620],wall:'#dff0ea',wall2:'#bfe0d4'});
 rr(140,560,300,1100,16,'#e0453a',6);rr(170,600,240,460,10,'#c93a30',3);circ(390,1120,14,'#ffd23f',0);
 rr(500,1250,330,26,8,'#8a5e34',4);rr(520,1276,20,300,5,'#6a4628',0);rr(790,1276,20,300,5,'#6a4628',0);
 for(let i=0;i<3;i++){rr(560+i*90,820,14,60,5,'#5a5f6a',0);}rr(560,840,40,120,12,'#3a7fd0',3);rr(650,840,40,120,12,'#ff8a3d',3);
 const lx=((t*60)%900)+100;X.globalAlpha=.25;circ(lx,420,60,'#fff',0);X.globalAlpha=1}
sh(T('s2')-.1,(t,r)=>{cam(lerp(620,540,eo(C(r/2.4))),1080,lerp(1.14,1.02,eo(C(r/2.4))),t,.25);
 hall(t);wclock(300,460,.6,3,30);
 const go=r>1.0;sm(560,1800,1.0,Object.assign({t,walk:go&&r>1.8?t:null,eyes:r>.25&&r<1.0?'wide':'happy',brow:'up',mouth:go?'grin':'o',look:[-.3,.1],armR:go?150:80,bendR:go?-30:-60,holdR:(x,y)=>go?keys3(x,y-10,.7,{}):phoneH(x,y,-.2,1),armL:20},YOU));
 sm(lerp(860,800,C((r-.8)/.8)),1800,.76,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[-.7,0],armL:120,bendL:-90,armR:40,puffer:'#3a7fd0'},KID));
 if(r>.15&&r<1.4)notif(338,C((r-.15)/.3)*(1-C((r-1.2)/.2)),'Memopai','🦷 Dentist at 4 · Thu 15:30');
 if(r>1.4)label3('Thursday, 15:30 ✅',C((r-1.4)/.2))});
// I: PAYOFF: dentist waiting room (NEW set: tooth poster, fish tank with swimming fish, chairs, clock 15:58); she grins with a BRAVE sticker
function dentWait3(t){proom(t,{win:0,wall:'#e6f4fb',wall2:'#c8e6f4'});
 rr(160,520,240,300,14,'#fff',6);txt('🦷',280,640,110,'#000',0);txt('SMILE!',280,770,34,'#3a7fd0',0,'900 ');
 rr(600,700,320,220,16,'#2f6f9a',6);rr(612,712,296,196,10,'#5ac8ff',0);for(let i=0;i<4;i++){const fx=612+((t*(40+i*12)+i*90)%296),fy=740+i*40+Math.sin(t*2+i)*8;X.save();X.fillStyle=['#ff8a3d','#ffd23f','#ff6b9a','#7cf0a0'][i];X.beginPath();X.ellipse(fx,fy,16,9,0,0,7);X.fill();X.beginPath();X.moveTo(fx-14,fy);X.lineTo(fx-26,fy-9);X.lineTo(fx-26,fy+9);X.fill();X.restore()}
 for(let i=0;i<6;i++){const ph=(t*.5+i/6)%1;X.globalAlpha=.7*(1-ph);circ(680+i*30,900-ph*180,5,'#fff',3)}X.globalAlpha=1;
 for(let i=0;i<4;i++){rr(150+i*200,1340,170,40,12,'#3a7fd0',4);rr(160+i*200,1220,150,130,14,'#4f93e0',4)}
 wclock(780,520,.55,3,58)}
sh(T('p1')-.3,(t,r)=>{const k=eio(C(r/3.0));cam(lerp(500,540,k),lerp(1020,1100,k),lerp(1.3,1.0,k),t,.25);
 dentWait3(t);
 sm(430,1800,.78,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.6,-.2],armL:r>1.0?150:30,bendL:-20,armR:30},KID));
 if(r>.6){const k2=eo(C((r-.6)/.3));X.save();X.translate(430,1330);X.scale(k2,k2);circ(0,0,46,'#ffd23f',5);txt('BRAVE',0,4,20,'#e0453a',0,'900 ');X.restore()}
 sm(700,1800,1.0,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[-.5,0],armL:r>1.2?lerp(20,80,C((r-1.2)/.3)):20,bendL:-60,armR:20},YOU));
 if(r>1.8)sparkles(560,1000,C((r-1.8)/.8),8,180,'#ffd23f');
 if(r>.4)label3('You, 15:58 😌',C((r-.4)/.3))});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,1.9,0));
