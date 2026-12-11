// 2026-12-11 10:00 FUN FACT — 'Your pizza dough's been rising since lunch. It just ate the toaster.' (cuttlefish time dinner to the hour; your dough got five hours)
// EXPERIMENT: NARRATOR deadpan claim at 0.3 s (not the kid line) over ONE absurd moving picture (a dough monster swallowing the toaster), kid line second.
// NEW: first CUTTLEFISH (look4doc cuttlefish() + docShrimp()), look3 doughBlob3() rising-dough monster, cool mint kitchen, cast DAD11 (quiff, deep-brown skin) + teen MIA11; remind-someone-else (Accept).
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'quiff',hairc:'#141010',col:'#8a5638',beard:1,beardc:'rgba(25,16,12,.9)',jumper:'#e0603f',seed:2.2},o));
const MIA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bob',hairc:'#1d1410',col:'#a86e4c',jumper:'#7b5cd6',lashes:1,seed:6.4},o));
const LAB={labels:['Voice-note Memopai 🎙️','Mia: 16:00 ping ⏰','Pizza on time ✅']};
const phoneH=(x,y,s=1)=>{X.save();X.translate(x,y);X.scale(s,s);rr(-34,-62,68,124,14,'#1d1d24',5);rr(-26,-50,52,96,8,'#2fd06e',0);circ(0,-30,9,'#ffffff',0);rr(-18,-12,36,6,3,'#ffffff',0);X.restore()};
const bagH=(x,y,s=1)=>{X.save();X.translate(x,y);X.scale(s,s);rr(-70,0,140,80,26,'#2a2a34',5);rr(-50,-24,100,30,14,'rgba(0,0,0,0)',6);txt('⚽',0,44,40,'#fff',0);X.restore()};
// cool mint kitchen + worktop (top y 1330) + wall shelf where the cat hides
function kitchen(t,o={}){kitchenIn3(t,{});
 // pendant lamps
 for(const lx of[300,780]){line([[lx,-200],[lx,250]],4,'#2a2a2a');path(()=>{X.moveTo(lx-60,300);X.lineTo(lx+60,300);X.lineTo(lx+34,250);X.lineTo(lx-34,250);X.closePath()},'#2f8f83',5);X.save();X.globalAlpha=.18+.04*Math.sin(t*3);glow(lx,320,160,'255,230,170',.5);X.restore()}
 // wall shelf (right) with jars + plant
 rr(660,880,300,18,6,'#7a5432',4);for(let k=0;k<2;k++)rr(680+k*58,806,46,74,10,['#f4efe6','#ffe0a3'][k],4);
 ell(915,850,26,30,'#3a9a5a',4);rr(898,850,34,30,6,'#c46a3a',4);
 // fridge magnet calendar on the left wall
 rr(110,1010,120,150,10,'#fff',4);txt('SAT',170,1050,24,'#e0603f',0,'900 ');txt(o.cal||'⚽ 14:00',170,1110,22,'#333',0,'800 ');
 // worktop + cabinets
 rr(60,1330,960,40,10,'#e8e1d6',6);rr(70,1370,940,560,0,'#3f8f8a',6);for(let k=0;k<4;k++){rr(90+k*232,1400,212,480,12,'#48a19b',4);rr(176+k*232,1430,40,10,5,'#e8e1d6',0)}
 // oven door on the right (dial lights when on)
 rr(780,1400,212,300,12,'#2a2f36',5);rr(800,1460,172,170,10,o.oven?'#ffb84a':'#3a4250',4);if(o.oven){X.save();X.globalAlpha=.35;glow(886,1545,160,'255,170,80',.6);X.restore()}
}
function cat(t,o={}){cat3(o.x||800,o.y||880,o.s||.28,{t,col:'#2a2a2a',stripe:'#111',flip:1,look:o.look||[-.6,.4],eyes:o.eyes||'wide',lid:o.lid||0,mouth:o.mouth||'meow'})}
function scene1(t,r,o={}){kitchen(t);cat(t,o.cat||{});
 if(!o.fixed){const g=o.grow==null?1:o.grow;doughBlob3(470,1336,.8,{t,grow:g,face:1});X.save();X.save();X.translate(610,1085+Math.sin(t*2)*5);X.rotate(-.38+Math.sin(t*1.5)*.05);toaster3(0,0,.7,{pop:.3});X.restore();ell(600,1092,128,40,'#f3dfb8',6);ell(592,1082,100,24,'#fff2da',0)}
 else{toaster3(300,1330,.62,{pop:.4});X.save();X.translate(300,1250);X.rotate(.5);rr(-40,-12,80,24,8,'#f2c9a0',3);X.restore();pizza3(560,1318,.7,{t})}}
// A: HOOK — tight on the toaster sinking into the dough, crane out: monster dough, cat on the shelf, Mia points, Dad in the door with his football bag
sh(0,(t,r)=>{const k=eio(C((r-.2)/3));cam(lerp(560,540,k),lerp(1080,1180,k),lerp(1.55,1.0,k),t,.4);scene1(t,r,{grow:lerp(.82,1,C(r/6))});
 MIA(250,1790,.72,t,{look:[1,-.3],eyes:'wide',brow:'up',mouth:r>3.6&&r<6?'open':'o',talk:r>3.6&&r<6?t:0,armR:110+Math.sin(t*10)*6,bendR:0});
 DAD(830,1800,.78,t,{flip:1,puffer:'#24365a',look:[-1,-.2],eyes:'wide',brow:'worried',mouth:'o',sweat:1,armL:-30,bendL:30,holdL:(x,y)=>bagH(x,y+40,.8)});
 if(r>1.2)label3('You, 5 hours later 😬',C((r-1.2)/.3));});
// B: documentary sea — clock runs 3 hours, the shrimp comes back, the cuttlefish arrives right on time
sh(T('b1')-.08,(t,r)=>{docBg('#0b6a96','#06395e','#021426');const k=eio(C(r/4.6));cam(lerp(420,600,k),lerp(1060,1020,k),lerp(1.12,1.0,k),t,.3,lerp(5,0,eo(r/.5)));docOcean(t);
 const back=r>2.4,arr=C((r-2.2)/1.6);
 if(back)docShrimp(760,1080,.8,{t,glow:C((r-2.4)/.3)*(1-C((r-3.9)/.3)),flip:1});
 cuttlefish(lerp(330,380,eio(arr))+(r<2.2?Math.sin(t*1.3)*60:0),r<2.2?1250+Math.cos(t*1.3)*30:lerp(1250,1080,eio(arr)),.85,{t,look:[1,0],strike:C((r-3.8)/.35)*(1-C((r-4.4)/.3)),happy:r>4.1});
 docChip('🦑 Cuttlefish · Univ. of Cambridge',C((r-.15)/.35),{y:318});
 const hh=12+3*eio(C((r-.4)/2));docClock(540,600,86,hh%12,(hh%1)*60,{p:C((r-.3)/.3)*(1-C((r-3.6)/.3))});
 if(r>3.6)docPill('3 HOURS LATER: THERE ✓',540,600,52,C((r-3.6)/.3),{bg:'#2bb673',col:'#fff'});});
// C: back in the kitchen, close: the dough swallows the toaster further; score pill
sh(T('b2')-.08,(t,r)=>{cam(lerp(440,500,eo(r/2)),lerp(1190,1160,eo(r/2)),lerp(1.25,1.4,eo(r/2.2)),t,.5);scene1(t,r,{grow:1,cat:{eyes:'wide',mouth:'meow'}});
 MIA(250,1790,.72,t,{look:[1,-.3],eyes:'wide',brow:'up',mouth:'o',armL:150,bendL:-20,armR:150,bendR:-20});
 docPill('🦑 3 hours ✓ · 🍕 dough: 5 hours ✗',540,600,38,C(r/.25),{bg:'#14203a',col:'#fff'});});
// D: chat — Saturday 13:05, voice note -> transcript -> Memopai confirms it reminds Mia
sh(T('s1')-.08,(t,r)=>{NOFX=1;docBg('#2f8f83','#5fb8a8','#d8f0e4');cam(540,lerp(990,960,eo(r/3)),lerp(.97,1.0,eo(r/3)),t,.3,lerp(2,0,eo(r/1.2)));
 const q=r-.3;phoneUI(540,1070,1.0,q,{list:[{a:-1,date:'SAT 13:05'},{a:.3,me:1,voice:1,dur:'0:04',pl:C((q-.3)/3),time:'13:05'},{a:3.4,me:1,text:'🎙️ "At 4, remind Mia: dough in the oven 🍕"',time:'13:05'},{a:4.6,me:0,text:'✅ Got it! I\'ll remind Mia at 16:00 🍕',time:'13:05'}]});
 steps3(1,C((r-.2)/.3),LAB);});
// E: 16:00 — Mia's phone pings, she slides the neat dough into the oven
sh(T('s2')-.1,(t,r)=>{const k=eio(C(r/3.4));cam(lerp(420,600,k),lerp(1170,1150,k),lerp(1.2,1.05,k),t,.35);kitchen(t,{oven:r>2.4,cal:'⚽ 14:00 · Dad'});cat(t,{eyes:'open',lid:.4,mouth:'w',look:[-.4,.6]});
 toaster3(300,1330,.62,{pop:0});X.save();X.translate(540,1330);X.scale(.6,.6);ell(0,-40,120,48,'#f3dfb8',5);rr(-150,-46,300,52,24,'#5aa0d8',6);X.restore();
 if(r<1.3){acceptPhone3(560,1000,.9,{p:C((r-.1)/1.1),name:'Dad'})}
 const walk=r>2.2,mx=walk?lerp(420,760,eo(C((r-2.2)/1.2))):420;
 MIA(mx,1790,.72,t,{look:r<2.2?[0,.3]:[1,0],eyes:r>1.3?'happy':'open',mouth:r>1.3?'grin':'o',walk:walk&&r<3.4?t*1.4:null,armR:120,bendR:-100,holdR:r<2.2?(x,y)=>phoneH(x,y,.9):(x,y)=>{rr(x-20,y-30,180,20,6,'#555',4);ell(x+70,y-44,70,22,'#f3dfb8',4)}});
 if(r>1.25&&r<2.4)notif(338,C((r-1.25)/.25)*(1-C((r-2.25)/.15)),'Memopai','⏰ 16:00 · From Dad: dough in the oven 🍕');
 if(r>2.4)steps3(r>3?3:2,C((r-2.4)/.3),LAB);
 else if(r>1.25)steps3(2,1,LAB);});
// F: payoff — same framing as frame 1: pizza on the worktop, toaster with a sticking plaster, Dad home from football, high five
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/2.6));cam(lerp(330,540,k),lerp(1210,1180,k),lerp(1.6,1.0,k),t,.3);scene1(t,r,{fixed:1,cat:{eyes:'happy',lid:.3,mouth:'w',look:[-.3,.6]}});
 const hf=C((r-1.2)/.3);
 MIA(300,1790,.72,t,{look:[1,-.2],eyes:'happy',mouth:'grin',armR:lerp(40,150,hf),bendR:0});
 DAD(lerp(900,720,eo(C(r/1.2))),1800,.78,t,{flip:1,jumper:'#e0603f',look:[-1,-.1],eyes:'happy',brow:'up',mouth:'grin',walk:r<1.2?t*1.4:null,armR:lerp(40,150,hf),bendR:0,armL:-30,bendL:30,holdL:(x,y)=>bagH(x,y+40,.8)});
 sparkles(510,1020,C((r-1.5)/.8),12);
 docChip('🍕 In the oven at 16:00 ✅',C((r-.2)/.3),{y:318});});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean frame-1 wide
sh(1000,(t,r)=>{cam(540,1180,1.0,1.3,0);scene1(1.3,2,{grow:1});
 MIA(250,1790,.72,1.3,{look:[1,-.3],eyes:'wide',brow:'up',mouth:'open',armR:110,bendR:0});
 DAD(830,1800,.78,1.3,{flip:1,puffer:'#24365a',look:[-1,-.2],eyes:'wide',brow:'worried',mouth:'o',sweat:1,armL:-30,bendL:30,holdL:(x,y)=>bagH(x,y+40,.8)});});
