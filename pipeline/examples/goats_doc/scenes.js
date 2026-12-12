// 2026-12-12 10:00 FUN FACT — 'Mum! Grandad's goats are in the living room... again!' (goats remember a 2-step puzzle box 10 months later; the gate is open again by teatime)
// EXPERIMENT: the fact is the CAUSE of frame 1 (clever goats + a gate nobody locks) instead of a detour, and frame 1 is a CROWD of animals taking over a home (cats-on-car FF did 481 on TikTok).
// NEW: look3 goat3() (+kid goat), goatBox3() puzzle feeder, farmYard3() farmhouse gate set at dusk, padlock3(); cast GRANDAD (bald, white beard, brown cap, olive jacket) + kid TEO12 (afro, orange jumper).
const GPA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bald',beard:1,beardc:'#f2f2f2',cap:'#6b4a2a',jumper:'#5a6a3a',col:'#f0c7a6',seed:3.1},o));
const KID=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'afro',hairc:'#1d1410',col:'#a86e4c',jumper:'#ff8a3a',seed:7.7},o));
const LAB={labels:['You text Memopai 💬','18:00: Dad\'s ping ⏰','Gate locked ✅']};
const phoneH=(x,y,s=1)=>{X.save();X.translate(x,y);X.scale(s,s);rr(-34,-62,68,124,14,'#1d1d24',5);rr(-26,-50,52,96,8,'#2fd06e',0);circ(0,-30,9,'#ffffff',0);rr(-18,-12,36,6,3,'#ffffff',0);X.restore()};
const paperH=(torn)=>(x,y)=>{X.save();X.translate(x-60,y-20);rr(-90,-70,180,140,6,'#f3efe6',5);for(let k=0;k<5;k++)line([[-70,-44+k*22],[torn&&k>2?10:70,-44+k*22]],5,'#9a9a9a');txt('NEWS',0,-56,22,'#333',0,'900 ');if(torn){X.fillStyle='#f3efe6';}X.restore()};
const W=['#f4efe6','#8a5a3a','#2a2a2a','#d9c09a'];
// living room full of goats
function room(t,o={}){snugRoom3(t,{clock:[o.calm?19:17,(t*20)%60],cat:()=>{
  if(!o.calm){goat3(880,1420,.72,{t,col:W[0],flip:1,chew:1,look:[-1,.2],eyes:'open',seed:1});}}});
 // wreath on the wall above the bookcase gap (chewed in chaos)
 X.save();X.translate(560,940);X.strokeStyle='#2f6b3a';X.lineWidth=26;X.beginPath();X.arc(0,0,58,o.calm?0:.9,7);X.stroke();for(let k=0;k<7;k++){if(o.calm||k>1)circ(Math.cos(k*.9)*58,Math.sin(k*.9)*58,9,'#d43a3a',3)}rr(-16,-70,32,20,6,'#d43a3a',3);X.restore();
 if(!o.calm){
  goat3(330,1190,.5,{t,col:W[3],spot:'#8a5a3a',chew:1,flip:1,look:[-1,-.3],seed:9,eat:(x,y)=>{line([[x,y],[x-60,y-80]],10,'#b8433f')}});// goat on the radiator chewing the curtain
  goat3(250,1418,.55,{t,kid:1,col:W[3],flip:0,look:[1,0],eyes:'happy',hop:((t*.6)%1<.3)?((t*.6)%1)/.3:0,seed:2});// baby goat hopping on the side table
  goat3(250,1880,.85,{t,col:W[1],spot:'#f4efe6',walk:t*.9,look:[1,-.2],seed:3,eat:(x,y)=>{X.save();X.translate(x+6,y+8);X.rotate(.4);rr(-28,-6,56,30,6,'#2f6b3a',4);circ(10,4,6,'#d43a3a',2);X.restore()}});// one walks off with wreath leaves
 }}
function goatPaper(t,x,y,s){goat3(x,y,s,{t,col:W[2],chew:1,rear:.85+Math.sin(t*3)*.05,look:[1,-.4],eyes:'open',lid:.3,seed:4})}
// A: HOOK — push in across the goat-filled snug; Grandad reads while a black goat eats his paper; kid points
sh(0,(t,r)=>{const k=eio(C(r/3.4));cam(lerp(620,540,k),lerp(1200,1260,k),lerp(1.3,1.0,k),t,.45);room(t);
 goatPaper(t,440,1850,.9);
 GPA(690,1800,.82,t,{look:[0,.3],lid:.35,mouth:'smile',armR:70,bendR:-90,armL:-70,bendL:90,holdR:paperH(1)});
 KID(235,1830,.6,t,{look:[1,-.2],eyes:'wide',brow:'up',mouth:r<3.6?'open':'o',talk:r<3.6?t:0,armR:100+Math.sin(t*10)*6,bendR:0});
 if(r>1.0)label3('Grandad\'s goats 🐐',C((r-1.0)/.3));});
// A2: dusk yard — crane down, gate wide open, goats trot in a line toward the lit door; Grandad waves 'later'
sh(T('b0')-.08,(t,r)=>{const k=eio(C(r/3.6));cam(lerp(560,540,k),lerp(900,1260,k),lerp(1.15,1.0,k),t,.3,lerp(3,0,eo(r/.5)));farmYard3(t,{dusk:.85,gate:1});
 for(let i=0;i<5;i++){const q=((r*.22+i*.2)%1),gy=lerp(1900,1300,q),gx=lerp(540+((i%2)?90:-70),560,q),sc=lerp(.75,.14,q);goat3(gx,gy,sc,{t:t+i,col:W[i%4],flip:i%2,walk:t*1.2+i,seed:i})}
 GPA(540,1560,.32,t,{look:[0,.2],mouth:'smile',armR:150+Math.sin(t*8)*15,bendR:-20,noshadow:1});
 if(r>.4)label3('Every night: "Later" 🙄',C((r-.4)/.3));});
// B: documentary — research meadow: the goat pulls the rope, then lifts the lever, food drops; '10 MONTHS LATER' — does it again
sh(T('b1')-.08,(t,r)=>{const k=eio(C(r/4.4));cam(lerp(480,560,k),lerp(1250,1200,k),lerp(1.12,1.0,k),t,.3,lerp(-4,0,eo(r/.5)));docMeadow(t);
 const cyc=r<2.6?r:r-2.9,fast=r>2.9?1.4:1,c=cyc*fast;const rope=C(c/.7)*(1-C((c-1.0)/.3)),lever=C((c-1.0)/.5),food=C((c-1.4)/.6);
 goatBox3(660,1560,1.0,{rope,lever:r>2.6&&r<2.9?0:lever,food:r>2.6&&r<2.9?0:food});
 goat3(390,1610,1.02,{t,col:'#e9dcc6',spot:'#7a5a3a',look:[1,.3],tilt:c<1?20*Math.sin(C(c/.7)*Math.PI):(c<1.5?-25:0),eyes:food>.5?'happy':'open',chew:food>.6,seed:5});
 docChip('🐐 Goats · Queen Mary Univ. of London',C((r-.15)/.35),{y:318});
 if(r>2.6&&r<3.2)docPill('10 MONTHS LATER…',540,620,56,C((r-2.6)/.2),{bg:'#14203a',col:'#fff'});
 if(r>3.2)docPill('STILL KNOWS IT ✓',540,620,58,C((r-3.2)/.3),{bg:'#2bb673',col:'#fff'});});
// C: back in the snug, close: a goat walks off with Grandad's cap; score pill
sh(T('b2')-.08,(t,r)=>{cam(lerp(640,600,eo(r/2)),lerp(1200,1170,eo(r/2)),lerp(1.3,1.45,eo(r/2.4)),t,.5,lerp(5,0,eo(r/.4)));room(t);
 GPA(700,1800,.82,t,{cap:null,look:[-1,.1],eyes:'wide',brow:'up',mouth:'o',armR:70,bendR:-90,holdR:paperH(1)});
 goat3(lerp(560,420,eo(r/2.6)),1810,.62,{t,col:W[2],flip:1,walk:t*1.2,look:[-1,0],eyes:'happy',seed:4,eat:(x,y)=>{X.save();X.translate(x-10,y+6);X.rotate(-.3);path(()=>{X.moveTo(-40,10);X.quadraticCurveTo(0,-40,40,10);X.closePath()},'#6b4a2a',5);X.restore()}});
 docPill('🐐 10 months ✓ · 🚪 gate: open ✗',540,600,46,C(r/.25),{bg:'#14203a',col:'#fff'});});
// D: chat — you text Memopai, it confirms it will ask Dad to tap Accept
sh(T('s1')-.08,(t,r)=>{NOFX=1;docBg('#2c5646','#4a8266','#d8efe0');cam(540,lerp(990,960,eo(r/3)),lerp(.97,1.0,eo(r/3)),t,.3,lerp(2,0,eo(r/1.2)));
 const q=r-.3;phoneUI(540,1070,1.0,q,{list:[{a:-1,date:'SAT 16:40'},{a:.4,me:1,text:'Every day at 6 PM, remind Dad: lock the goat gate 🐐',time:'16:40'},{a:2.4,me:0,text:'✅ Got it! I\'ll ask Dad to tap Accept. Every day · 18:00 🐐',time:'16:40'}]});
 steps3(1,C((r-.2)/.3),LAB);});
// E: dusk yard from the field: Accept card, 18:00 ping, Grandad walks to the gate, shuts it, padlock clicks; goats in the foreground stare
sh(T('s2')-.1,(t,r)=>{const k=eio(C(r/3.6));cam(lerp(560,540,k),lerp(1300,1360,k),lerp(1.12,1.22,k),t,.3);
 const gate=1-eo(C((r-2.1)/.7)),lock=C((r-2.9)/.25);farmYard3(t,{dusk:.75,gate,lock});
 const gx=r<2.1?lerp(520,660,eo(C((r-1.3)/.8))):660;
 GPA(gx,1640,.52,t,{look:r<1.2?[0,.3]:[1,0],eyes:r>1.2&&r<2?'wide':'open',mouth:lock>.5?'grin':'smile',walk:r>1.3&&r<2.1?t*1.4:null,armR:r<1.3?120:60,bendR:r<1.3?-100:-40,holdR:r<1.3?(x,y)=>phoneH(x,y,.5):null});
 for(let i=0;i<3;i++)goat3(300+i*230,1900,.62,{t:t+i,col:W[(i+1)%4],flip:i==2,look:[i==2?-1:1,-.5],eyes:lock>.5?'wide':'open',seed:i+7});
 if(r<1.2)acceptPhone3(540,1000,.9,{p:C((r-.1)/1.0),name:'You'});
 if(r>1.2&&r<2.2)notif(338,C((r-1.2)/.25)*(1-C((r-2.05)/.15)),'Memopai','⏰ 18:00 · Lock the goat gate 🐐 (from your daughter)');
 if(r>2.2)steps3(lock>.5?3:2,C((r-2.2)/.3),LAB);else if(r>1.2)steps3(2,1,LAB);
 if(lock>0)sparkles(730,1540,C((r-2.95)/.7),10,160);});
// F: payoff in frame-1 framing: calm snug, Grandad with tea + an intact paper, the goats' noses pressed to the window
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/2.8));cam(lerp(420,540,k),lerp(1060,1220,k),lerp(1.5,1.0,k),t,.3);room(t,{calm:1});
 X.save();X.beginPath();X.rect(160,440,300,550);X.clip();for(let i=0;i<3;i++){const bob=Math.sin(t*2+i)*8;goat3(190+i*105,1010+bob+(i==1?-30:0),.42,{t:t+i,col:W[i],flip:i==2,look:[i==2?-1:1,.4],eyes:'wide',mouth:i==1?'o':'smile',seed:i+11})}X.restore();
 X.strokeStyle='#f3efe6';X.lineWidth=14;X.strokeRect(153,433,314,564);X.beginPath();X.moveTo(310,436);X.lineTo(310,996);X.moveTo(156,700);X.lineTo(464,700);X.stroke();
 GPA(700,1800,.82,t,{look:[-.6,.2],eyes:'happy',mouth:'grin',armR:70,bendR:-90,armL:-60,bendL:100,holdR:paperH(0),holdL:(x,y)=>mug3(x,y-20,.6,{t})});
 KID(330,1830,.6,t,{look:[1,-.3],eyes:'happy',mouth:'grin',armR:150+Math.sin(t*9)*10,bendR:-20});
 docChip('🔒 Gate locked at 18:00 ✅',C((r-.2)/.3),{y:318});});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean frame-1 wide
sh(1000,(t,r)=>{cam(540,1260,1.0,1.3,0);room(1.3);goatPaper(1.3,440,1850,.9);
 GPA(700,1800,.82,1.3,{look:[0,.3],lid:.35,mouth:'smile',armR:70,bendR:-90,armL:-70,bendL:90,holdR:paperH(1)});
 KID(235,1830,.6,1.3,{look:[1,-.2],eyes:'wide',brow:'up',mouth:'open',armR:110,bendR:0});});
