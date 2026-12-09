// 2026-12-09 22:00 REMINDER FOR TOMORROW — "'Mum! We logged on ten minutes late... and it's sold out!'"
// look: kinetic type + phone with a look3 cast; NEW night ticket-sale street: the ONLINE queue drawn as a real queue of tiny people snaking to a glowing arena (after the 20:00 3D spotlight town)
// NEW cast: YOU = MUM (bun, deep-brown skin, mustard jumper), teen ZARA (braids + purple beads, headphones, purple hoodie)
// craft ladder (look3): miniPerson3, queueCrowd3, arenaFront3, ticketPair3, ticketLaptop3
const MUM=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bun',hairc:'#2a1a14',col:'#8d5a3b',jumper:'#e0a43a',lashes:1},o));
const ZARA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'braids',hairc:'#1a1010',beadc:'#b06ae8',col:'#a8704a',jumper:'#7b3fc4',lashes:1},o));
const SL={labels:['You text Memopai 💬','9:55: it pings ⏰','Tickets ✅']};
const phoneSO=(x,y,s=1)=>{X.save();X.translate(x,y);X.scale(s,s);rr(-48,-86,96,172,16,'#1d1d24',5);rr(-38,-72,76,140,9,'#ffffff',0);rr(-38,-72,76,26,9,'#1f2f6f',0);txt('SOLD OUT',0,-14,15,'#e53935',0,'900 ');txt('#48,312',0,14,15,'#333',0,'900 ');X.restore()};
const phoneH=(x,y,s=1)=>{X.save();X.translate(x,y);X.scale(s,s);rr(-34,-62,68,124,14,'#1d1d24',5);rr(-26,-50,52,96,8,'#2fd06e',0);circ(0,-30,9,'#ffffff',0);rr(-18,-12,36,6,3,'#ffffff',0);X.restore()};
function qSign(x,y,s,t){X.save();X.translate(x,y);X.scale(s,s);rr(-8,0,16,260,6,'#c9b25a',3);X.rotate(Math.sin(t*1.5)*.03);rr(-150,-110,300,110,18,'#ffffff',6);txt('ONLINE QUEUE',0,-74,34,'#1f2f6f',0,'900 ');txt('📶 you are here',0,-32,24,'#7b2ff7',0,'800 ');X.restore()}
// A: night street, the online queue as a real queue, crane down/back to the end of the line
function queueStreet(t,r,o={}){const _pb=pblur;pblur=(px,fn)=>fn();xmasStreet3(t,{lit:[1,1,1,1],walker:0});pblur=_pb;
 arenaFront3(560,1470,.86,{t,sold:o.sold!=null?o.sold:C((r-.9)/.5),name:'TICKET SALE'});
 queueCrowd3(t,{rows:[[470,150,1500,.3,13],[150,930,1560,.36,17],[930,150,1630,.44,14],[150,930,1715,.52,11]]});
 qSign(520,1800,.85,t);
 MUM(300,1900,.52,t,{armL:20,bendL:-30,armR:40,bendR:-50,mouth:r>1.2?'frown':'o',brow:'worried',sweat:r>1.6,look:[.6,-.1],scarf:1});
 ZARA(740,1900,.48,t,{flip:1,armL:120+Math.sin(t*9)*6,bendL:-110,holdL:(hx,hy)=>phoneSO(hx,hy-50,1.1),armR:150,bendR:-30,mouth:'open',talk:r<3.8?t:0,brow:'up',look:[-.5,-.2],tear:r>2.5});
}
sh(0,(t,r)=>{const k=eio(C(r/2.8));cam(lerp(560,540,k),lerp(1150,1400,k),lerp(1.6,1.0,k),t,.5);queueStreet(t,r);
 if(r>2.4)label3('You, 10:10 😩',C((r-2.4)/.3),400);});
// B: kinetic — on sale 10:00 vs you 10:10
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#12163a',c2:'#d0307a',words:['10:00','SOLD OUT','🎟️','QUEUE'],glow:'255,160,220',gy:1000});
 cam(540,lerp(990,950,eo(r/3)),lerp(1.06,1.0,eo(r/3)),t,.3,lerp(1,-1,eo(C(r/3))));
 X.setTransform(1,0,0,1,0,0);for(let i=0;i<26;i++){const sx=(rnd(i)*1080+t*20)%1080,sy=(rnd(i+3)*1920+t*(40+rnd(i)*40))%1920;X.globalAlpha=.4+.35*Math.sin(t*4+i);circ(sx,sy,2+rnd(i+1)*4,'#ffe0f0',0)}X.globalAlpha=1;
 kinWord('ON SALE: 10:00 🎟️',540,820,76,r-.1,{col:'#fff',bg:'#151515',rot:-4,maxW:700});
 if(r>1.3){kinWord('YOU: 10:10 ❌',540,1040,86,r-1.3,{col:'#151515',bg:'#ffd23f',rot:3,maxW:700});SHK=(r<1.55)?6:0}});
// C: the chat (step 1)
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#12163a',c2:'#2f8f83',words:['09:55','🎟️','WHATSAPP','10:00'],glow:'200,255,230',gy:1000});
 cam(540,lerp(1000,960,eo(r/4)),lerp(1.04,1.0,eo(r/4)),t,.3);
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1010,1.12,q,{typing:q>2.9&&q<3.4,list:[{a:-1,date:'WED 9 DEC · 22:00'},{a:.3,me:1,text:'"Tomorrow at 9:55, remind me: concert tickets at 10 🎟️"',time:'22:00'},{a:3.4,me:0,text:'✅ Got it! Thu 10 Dec · 09:55 🎟️',time:'22:00'}]});X.restore();
 steps3(1,C((r-.3)/.3),SL);});
// D: next morning, living room: the ping, laptop waiting room -> in the queue at 10:00
function room(t,r,o={}){lounge3(t,{tree:1});
 MUM(300,1770,.8,t,{armR:o.ph?60:20,bendR:o.ph?-70:-10,holdR:(hx,hy)=>{if(o.ph)phoneH(hx,hy-40,.9)},mouth:o.mouth||'o',brow:o.brow||'up',eyes:o.eyes,blush:o.blush,look:o.look||[.5,-.2],...(o.mo||{})});
 ZARA(800,1720,.72,t,{flip:1,armL:o.cheer?160:40,bendL:o.cheer?-20:-40,armR:o.cheer?160:30,bendR:o.cheer?-20:-30,mouth:o.zm||'smile',eyes:o.ze,brow:'up',blush:o.blush,look:[-.6,.3],...(o.zo||{})});
 rr(330,1500,420,30,10,'#8a5a36',5);rr(360,1530,24,250,6,'#6a4228',4);rr(696,1530,24,250,6,'#6a4228',4);
 ticketLaptop3(540,1500,.62,{state:o.state||'wait',clock:o.clock,t});}
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/3));cam(lerp(470,560,k),lerp(1160,1210,k),lerp(1.22,1.08,k),t,.4);
 const st=r<1.9?'wait':'in';room(t,r,{ph:r<1.9,state:st,clock:r<1.2?'09:55':'09:59',mouth:r<1.9?'o':'grin',zm:r<1.9?'o':'grin',ze:r>1.9?'happy':null});
 const n1=C((r-.15)/.3)*(1-C((r-1.7)/.25));notif(338,n1,'Memopai',"⏰ 09:55 · Concert tickets at 10 🎟️");
 if(r>1.95)steps3(2,C((r-1.95)/.3),SL);});
// E: same room, tickets bought — confetti + cheer; then 'SAME SALE. ON TIME'
sh(T('p2')-.1,(t,r)=>{const k=eio(C(r/2.4));cam(lerp(560,540,k),lerp(1210,1180,k),lerp(1.08,1.16,k),t,.5);
 const hop=Math.abs(Math.sin(t*6))*20;
 room(t,r,{state:'got',cheer:1,mouth:'grin',eyes:'happy',zm:'grin',ze:'happy',blush:1,mo:{armR:150,bendR:-20,holdR:(hx,hy)=>ticketPair3(hx,hy-60,.55,{rot:.2})},zo:{talk:r<1.8?t:0}});
 confetti(r,50);
 X.setTransform(1,0,0,1,0,0);
 if(T('p3')-T('p2')<r)kinWord('SAME SALE. ON TIME ✅',540,1290,70,r-(T('p3')-T('p2'))+.1,{col:'#151515',bg:'#ffd23f',rot:-3,maxW:690});
 steps3(3,C((r-.2)/.3),SL);});
// F: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean queue frame with SOLD OUT
sh(1000,(t,r)=>{cam(540,1380,1.04,2,0);queueStreet(2,3,{sold:1});});
// STILLS (t>=2000), label-free
sh(2000,(t,r)=>{cam(540,1380,1.0,2,0);queueStreet(2,3,{sold:1});});
sh(2001,(t,r)=>{cam(540,1180,1.1,2,0);room(2,2,{state:'got',cheer:1,mouth:'grin',eyes:'happy',zm:'grin',ze:'happy',blush:1,mo:{armR:150,bendR:-20,holdR:(hx,hy)=>ticketPair3(hx,hy-60,.55,{rot:.2})}});});
sh(2002,(t,r)=>{cam(540,1200,1.1,2,0);room(2,1,{ph:1,state:'wait',clock:'09:55'});notif(338,1,'Memopai',"⏰ 09:55 · Concert tickets at 10 🎟️");});
