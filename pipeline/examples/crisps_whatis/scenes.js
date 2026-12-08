// 2026-12-08 13:00 WHAT IS MEMOPAI — "How many people can Memopai remind?" Up to 10. Christmas lunch: all 10 relatives brought crisps.
// look3 + kinetic; sets xmasDining3/xmasTable3 (reused) ; NEW craft ladder: crispBag3, chip3, crispPile3 (avalanche), phoneWall3 (10 phones: seen/accept/ping/done)
// NEW cast: YOU = mum (high bun, black hair, deep-brown skin, mustard Christmas knit), kid ZARA (puffs, red jumper), UNCLE IVO (bald, ginger beard, green jumper), GRAN (grey bun, glasses, lilac)
const MUM=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bun',hairc:'#1a1210',col:'#7a4a32',jumper:'#d9a12a',xmas:1,lashes:1},o));
const ZARA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'puffs',hairc:'#2a1a12',tiec:'#ff5a7a',col:'#a8704a',jumper:'#d63a3a'},o));
const IVO=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bald',beard:1,beardc:'#c8642a',col:'#f2cfae',jumper:'#2f8a5a'},o));
const GRANA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bun',hairc:'#d8d8de',col:'#e9c2a0',jumper:'#9a7ac8',lashes:1},o));
const NAMES=['Gran','Uncle Ivo','Aunt Mia','Leo','Sara','Grandpa','Nina','Marko','Tea','Dino'];
const SL={labels:['You text Memopai 💬','10 phones ping ⏰','Food on the table ✅']};
const PHUP=(hx,hy)=>{X.save();X.translate(hx+4,hy-56);X.rotate(-.1);rr(-42,-76,84,152,14,'#151515',0);rr(-35,-68,70,136,9,'#ece5dd',0);rr(-35,-68,70,24,9,'#075e54',0);for(let i=0;i<3;i++){circ(-16,-24+i*36,10,i==0?'#25d366':'#c9c2b8',0);rr(-2,-29+i*36,32,6,3,'#7a7a7a',0)}X.restore()};
// the table scene. ok = payoff with real food
let IVH=null;
function tableA(t,r,o={}){IVH=null;const ok=o.ok;xmasDining3(t);
 if(ok){GRANA(275,1720,.9,t,{specs:0,armL:150,bendL:-30,armR:40,mouth:'grin',eyes:'happy',brow:'up',look:[.4,.4]});specs(275,1720-845*.9+82*.9,.9)}
 const kx=ok?445:300,hop=ok?Math.abs(Math.sin(t*6))*26:Math.abs(Math.sin(t*9))*10*(r<3.6?1:0);
 ZARA(kx,1690-hop,.86,t,{armR:ok?150:80,bendR:ok?-20:10,armL:ok?150:40,mouth:ok?'grin':(r<3.8?'open':'o'),talk:(!ok&&r<3.8)?t:0,eyes:ok?'happy':'wide',brow:ok?'up':'worried',look:ok?[.4,.5]:[.9,.1]});
 if(ok)IVO(625,1720,.92,t,{armR:165+Math.sin(t*5)*8,bendR:-15,armL:40,mouth:'grin',eyes:'happy',brow:'smug',lid:.3,look:[-.3,.2],holdR:(hx,hy)=>{IVH=[hx,hy]}});
 MUM(ok?805:780,1720,.96,t,{flip:1,armR:ok?150:120,bendR:ok?-30:-150,armL:ok?150:60,bendL:ok?-30:-60,mouth:ok?'grin':'wavy',eyes:ok?'happy':'wide',brow:ok?'up':'worried',sweat:ok?0:1,look:ok?[-.4,.4]:[-.6,-.1],tilt:ok?0:Math.sin(t*2)*3});
 if(ok)crispBag3(640+Math.sin(t*5)*6,820,.5,{col:'#2f6fd6',rot:.15+Math.sin(t*5)*.08,t,puff:1});
 xmasTable3(540,1430,.84,{t,dish:ok?'turkey':null,lid:1});
 if(ok){// salad + pie
  ell(250,1388,78,22,'#ffffff',5);for(let k=0;k<7;k++)ell(205+k*15,1372-(k%3)*8,16,10,['#5aa83a','#7cc47c','#e8443a'][k%3],3,k);
  ell(830,1388,80,22,'#d9a05a',5);ell(830,1380,64,15,'#b8642a',0);for(let k=0;k<5;k++)line([[790+k*20,1372],[800+k*20,1388]],4,'#f2d08a');glow(540,1260,260,'255,210,150',.25)}
 else crispPile3(540,1398,.5,{t,slide:o.slide||0});}
// A: tight on the crisp mountain, pull out as the top bags avalanche; kid points, Mum frozen
sh(0,(t,r)=>{const k=eio(C((r-.3)/2.6));cam(lerp(560,540,k),lerp(1180,1150,k),lerp(1.35,1.05,k),t,.5);
 tableA(t,r,{slide:C((r-1.1)/1.6)});SHK=(r>1.3&&r<1.6)?5:0;
 if(r>2.9)label3('Christmas lunch 🎄',C((r-2.9)/.3),400);});
// B: ten phones, all 'Seen' since November
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#2a2f3a',c2:'#5a6478',words:['SEEN ✓✓','14 NOV','BRING THE TURKEY'],glow:'200,210,230',gy:1000});
 cam(540,960,lerp(1.0,1.04,eo(r/4)),t,.3,lerp(1,-1,eo(C(r/4))));
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*400);phoneWall3(t,{mode:'seen',names:NAMES,y0:600,sc:.9});X.restore();
 X.setTransform(1,0,0,1,0,0);
 if(r<1.5)kinWord('FAMILY CHAT · NOV 🗓️',540,420,66,r-.2,{col:'#151515',bg:'#ffd23f',rot:-3,maxW:690});
 else if(r<2.9)kinWord('10 RELATIVES',540,420,76,r-1.5,{col:'#fff',bg:'#151515',rot:3,maxW:690});
 else kinWord('0 REMEMBERED 🙃',540,420,80,r-2.9,{col:'#fff',bg:'#c8323a',rot:-3,maxW:690});});
// C: Remind all 10? YES. Mum lifts her phone, Memo hops onto the table among the crisps
sh(T('q1')-.1,(t,r)=>{const k=eio(C(r/4.6));cam(lerp(620,560,k),lerp(1200,1210,k),lerp(1.3,1.16,k),t,.4);
 xmasDining3(t);
 MUM(700,1720,.96,t,{flip:1,armR:120,bendR:-50,armL:40,mouth:r>2.4?'smile':'o',brow:'up',look:[-.6,-.1],holdR:PHUP});
 xmasTable3(540,1430,.84,{t,dish:null,lid:1});crispPile3(540,1398,.5,{t,slide:1});
 const hop=C((r-.9)/.8);memo(300,1395,.6,{t,hop,wave:r>1.8?1:0,glow:1});
 if(r>1.8)glow(300,1190,220,'90,230,150',.3*C((r-1.8)/.4));
 if(r<2.6)qBubble3('Remind all 10? 🤔',C((r-.1)/.3)*(1-C((r-2.4)/.2)),{y:400});
 if(r>2.5&&r<3.5){X.setTransform(1,0,0,1,0,0);kinWord('YES ✓ UP TO 10',540,520,96,r-2.5,{col:'#08301a',bg:'#25d366',rot:-4,maxW:680});SHK=(r<2.75)?6:0}
 if(r>3.5)label3('Lives in WhatsApp 💬',C((r-3.5)/.3),400);});
// D: the chat (step 1)
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#1f4033',c2:'#2f8a6a',words:['WHATSAPP','SAT 10:00','ALL 10','🍗'],glow:'140,255,210',gy:1000});
 cam(540,lerp(1000,960,eo(r/4)),lerp(1.04,1.0,eo(r/4)),t,.3);
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1030,1.1,q,{typing:q>2.4&&q<2.9,list:[{a:-1,date:'MON 7 DEC · 19:12'},{a:.2,me:1,text:'Sat 10:00 remind the family: bring your dish for Christmas lunch 🍗',time:'19:12'},{a:2.9,me:0,text:"✅ Got it! I'll remind all 10 · Sat 10:00",time:'19:12'}]});X.restore();
 steps3(1,C((r-.3)/.3),SL);});
// E: each taps Accept once
sh(T('s1b')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#1f4033',c2:'#2f8a6a',words:['ACCEPT','ONCE','👆'],glow:'140,255,210',gy:1000});
 cam(540,960,lerp(1.02,1.0,eo(r/2)),t,.3);
 phoneWall3(t,{mode:'accept',names:NAMES,p:C((r-.2)/1.4),y0:760,sc:.8});
 steps3(1,1,SL);});
// F: Saturday 10:00 — ten phones ping in a ripple (step 2)
sh(T('s2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#14402a',c2:'#25a35a',words:['PING','SAT 10:00','⏰'],glow:'150,255,190',gy:1000});
 cam(540,960,lerp(1.06,1.0,eo(r/2.3)),t,.3,lerp(-1,1,eo(C(r/2.3))));
 phoneWall3(t,{mode:'ping',names:NAMES,p:C((r-.15)/1.2),y0:760,sc:.8,msg:'Bring your dish 🍗'});
 steps3(2,C((r-.1)/.3),SL);});
// G: same framing as A, the food is real; Uncle Ivo still brought crisps
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/2.8));cam(lerp(560,540,k),lerp(1180,1150,k),lerp(1.4,1.05,k),t,.4);
 tableA(t,r,{ok:1});
 if(r>2.6)confetti(r-2.6,40);
 if(r<2.0)steps3(3,C((r-.1)/.3),SL);else label3('Christmas, sorted 😌',C((r-2.0)/.3),400);});
// H: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean wide of the crisp avalanche
sh(1000,(t,r)=>{cam(540,1020,1.0,2,0);tableA(2.2,2.5,{slide:.35});});
// STILLS (t>=2000), label-free, content pushed ~300 px down for 4:5 feed slides
const SD=260;
sh(2000,(t,r)=>{cam(540,1160-SD,1.08,2,0);tableA(2.2,2.5,{slide:.35});});
sh(2001,(t,r)=>{cam(540,1150-SD,1.05,2,0);tableA(2.2,5,{ok:1});});
sh(2002,(t,r)=>{NOFX=1;kinBg(2,{c1:'#14402a',c2:'#25a35a',words:['PING','SAT 10:00'],glow:'150,255,190',gy:1000});cam(540,960,1,2,0);phoneWall3(2,{mode:'ping',names:NAMES,p:1,y0:620,sc:.85,msg:'Bring your dish 🍗'});});
sh(2003,(t,r)=>{cam(560,1210-SD,1.16,2,0);xmasDining3(2);MUM(700,1720,.96,2,{flip:1,armR:120,bendR:-50,armL:40,mouth:'smile',brow:'up',look:[-.6,-.1],holdR:PHUP});xmasTable3(540,1430,.84,{t:2,dish:null,lid:1});crispPile3(540,1398,.5,{t:2,slide:1});memo(300,1395,.6,{t:2,wave:1,glow:1});});
