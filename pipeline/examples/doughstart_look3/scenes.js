// 2026-12-07 19:00 HOW TO START MEMOPAI #4 — WHOLE-ROOM moving disaster frame 1 (Christmas bread dough left 5 h eats the night kitchen, cat riding on top) + 4-step setup as the fix
// look3 NIGHT BAKING KITCHEN (craft ladder: bakeKitchen3, dough3, loaf3), stopwatch strip, Memo guides, typed first reminder for yourself, loop payoff
const KID=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'puffs',hairc:'#2a1a12',tiec:'#ff6b9a',col:'#8a5a3a',jumper:'#7ee0a0'},o));
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'manbun',hairc:'#c8642a',tiec:'#c8642a',col:'#f3c9a8',beard:1,beardc:'rgba(170,80,30,.9)',jumper:'#2f6f8f'},o));
function phoneUp(hx,hy,lit){X.save();X.translate(hx,hy-50);X.rotate(-.12);rr(-34,-62,68,124,14,'#1b1b1f',5);rr(-27,-53,54,106,8,lit?'#25d366':'#2a3550',0);if(lit)txt('💬',0,4,30,'#fff',0,'400 ');X.restore()}
function remote(x,y){X.save();X.translate(x,y-30);X.rotate(.2);rr(-14,-40,28,80,8,'#222',4);circ(0,-24,6,'#e33',0);X.restore()}
function dim(a){X.save();X.setTransform(1,0,0,1,0,0);X.fillStyle=`rgba(20,12,10,${a})`;X.fillRect(0,0,1080,1920);X.restore()}
const DBX=470,DBY=1180,DBS=.8;
function doughTop(g){const R=lerp(150,420,g);return DBY+(-110-R*.35-R*.62*.8)*DBS}
function room(t,o={}){bakeKitchen3(t,{clock:o.clock||[23,0],oven:o.oven||0});
 if(o.g!==undefined){dough3(DBX,DBY,DBS,{t,grow:o.g,flow:o.fl||0});catNap3(DBX+10,doughTop(o.g)+30,.42,{t,zzz:1})}}
const SW0=T('s2')-.15,SW1=T('s5')+1.6;
function swSec(t){return Math.min(48,Math.max(0,(t-SW0)/(SW1-SW0)*48))}
function roomBg(t,r,ang=0){cam(540+Math.sin(r*.5+ang)*70,1100+Math.cos(r*.4)*40,1.1+r*.015,t,.3);room(t,{g:1,fl:1});dim(.55)}
function guide(t,r,bx,by,hop=1){X.save();X.setTransform(1,0,0,1,0,0);memo(205,1330,.42,{t,hop,glow:1,wave:0});pointer3(245,1255,Math.min(bx,PH.x-PH.s*250+30),Math.max(by,1000),1);X.restore()}
const PH={x:560,y:990,s:.82};
function phoneAt(t,scr,o={}){X.save();X.setTransform(1,0,0,1,0,0);const sl=o.slide??1;X.translate((1-eo(C(sl)))*700,0);sitePhone3(t,scr,Object.assign({},PH,o));X.restore()}
const P2S=(px,py)=>[PH.x+(px-250)*PH.s,PH.y+(py-485)*PH.s];
// A: frame 1 = push-out from the cat asleep on top of a dough mountain that keeps GROWING; kid ankle-deep in dough, dad walks in with the remote
sh(0,(t,r)=>{const k=eio(C((r-.15)/2.6)),g=lerp(.8,1,C(r/3.5)),fl=lerp(.55,1,C(r/3.5));cam(lerp(DBX+130,540,k),lerp(doughTop(g)+40,1120,k),lerp(2.3,1.0,k),t,.3);
 room(t,{g,fl});
 KID(240,1580,.78,t,{armR:150,bendR:-30,armL:120,bendL:-60,look:[.7,-.2],mouth:'open',brow:'worried',eyes:r>1.2?'wide':null,talk:r<3.4?t:0});
 const dx=lerp(1060,810,eo(C(r/1.6)));DAD(dx,1570,.92,t,{walk:r<1.6?t:0,flip:1,look:[-.7,-.3],mouth:r>1.6?'o':'smile',brow:r>1.6?'up':null,eyes:r>1.7?'wide':null,armR:40,bendR:-60,holdR:(x,y)=>remote(x,y)});
 if(r>2.2&&r<3.3){X.save();X.setTransform(1,0,0,1,0,0);kinWord('SQUELCH! 🍞',540,560,92,r-2.2,{col:'#4a2a10',bg:'#ffe3a8',rot:-5,maxW:520});X.restore()}
 if(r>.1)label3('Dough: 1 hour. Dad: 5 hours 🍞',C((r-.1)/.2)*(r>2.2&&r<3.3?0:1));});
// B: dad close: 'never again' -> phone flies to full screen + what it is
sh(T('h1')-.1,(t,r)=>{const fly=eio(C((r-1.7)/.7));
 if(fly<1){const k=eio(C(r/1.7));cam(lerp(760,730,k),lerp(1060,1000,k),lerp(1.45,1.7,k),t,.3);room(t,{g:1,fl:1});
  DAD(810,1570,.92,t,{flip:1,look:[-.2,-.1],brow:'angry',mouth:'smirk',armR:120,bendR:-95,holdR:(x,y)=>phoneUp(x,y,1),armL:30,bendL:-20});}
 if(fly>0){if(fly>=1)roomBg(t,r-2.4);else dim(.55*fly);X.save();X.setTransform(1,0,0,1,0,0);const s=lerp(.16,PH.s,fly);sitePhone3(t,'home',{x:lerp(700,PH.x,fly),y:lerp(900,PH.y,fly),s});X.restore()}
 if(r>2.6)guide(t,r,...P2S(250,880),C((r-2.6)/.6));
 if(r>2.5)label3('Reminders in WhatsApp 💬',C((r-2.5)/.3));});
sh(T('s2')-.15,(t,r)=>{roomBg(t,r+3,.3);phoneAt(t,'home',{slide:1,press:r>1.9&&r<2.2?1:0,tap:[250,880,C((r-1.9)/.5)]});guide(t,r,...P2S(250,880),0);stopStrip3(1,'memopai.com',swSec(t),C(r/.3))});
sh(T('s3')-.15,(t,r)=>{roomBg(t,r+6,.6);phoneAt(t,'plans',{slide:C(r/.35),sel:r>.9?0:-1,tap:[250,410,C((r-.9)/.5)]});guide(t,r,...P2S(250,lerp(560,410,C(r/.8))),0);stopStrip3(2,'Monthly or yearly',swSec(t))});
sh(T('s4')-.15,(t,r)=>{roomBg(t,r+8,.9);const pay=r>1.15;
 if(!pay)phoneAt(t,'number',{slide:C(r/.35),type:C((r-.25)/.6),press:r>.9?1:0,tap:[250,610,C((r-.9)/.4)]});
 else phoneAt(t,'pay',{slide:C((r-1.15)/.3),press:r>1.75&&r<2.0?1:0,tap:[250,650,C((r-1.75)/.4)]});
 guide(t,r,...P2S(250,pay?650:610),0);stopStrip3(3,'Number, then pay',swSec(t))});
sh(T('s5')-.15,(t,r)=>{roomBg(t,r+11,1.2);const chat=r>1.1;
 if(!chat)phoneAt(t,'done',{slide:1,pop:C(r/.5),press:r>.8?1:0,tap:[250,730,C((r-.8)/.3)]});
 else phoneAt(t,'chat',{slide:1,hi:C((r-1.25)/.25)});
 guide(t,r,...P2S(chat?400:250,chat?230:730),0);stopStrip3(4,'Open WhatsApp 👋',swSec(t));
 if(r>1.6){X.save();X.setTransform(1,0,0,1,0,0);kinWord('0:48 ✓',540,520,96,r-1.6,{col:'#08301a',bg:'#25d366',rot:-4,maxW:420});X.restore();sparkles(840,350,C((r-1.6)/.9),10,160,'#8fff9f')}});
// typed reminder for yourself -> Got it
sh(T('s6')-.2,(t,r)=>{roomBg(t,r+14,1.5);X.save();X.setTransform(1,0,0,1,0,0);const z=lerp(1.04,1.16,eo(C(r/3)));X.translate(560,990);X.scale(z,z);X.translate(-560,-990);
 sitePhone3(t,'chat',Object.assign({},PH,{hi:1,msg:C((r-.3)/1.9),msgText:'In 1 hour, remind me: bread in the oven 🍞',rep:C((r-2.6)/.3),repY:420,repText:'✅ Got it! 20:10 · Bread in the oven 🍞'}));X.restore();
 guide(t,r,...P2S(320,335),0);stopStrip3(4,'Tell it 💬',48)});
// 20:10 ping -> tray into the glowing oven -> golden loaf, frame-1 framing (loop)
sh(T('p1')-.25,(t,r)=>{const k=eio(C(r/3.2));cam(lerp(640,560,k),lerp(1150,1110,k),lerp(1.3,1.02,k),t,.3);const ph=r<1.3,ov=C((r-1.6)/.6),out=r>2.6;
 room(t,{clock:[20,ph?10:out?50:12],oven:ov*(out?0.4:1)});
 rr(DBX-170,DBY-110,340,110,30,'#5a8fd0',6);
 if(out)loaf3(DBX,DBY,.8,{t,gold:1,steam:1});
 KID(240,1580,.78,t,out?{armR:150,bendR:-40,armL:150,bendL:-40,look:[.6,-.2],mouth:'grin',eyes:'happy',brow:'up'}:{look:[.6,-.1],mouth:'smile'});
 const dx=ph?810:lerp(810,770,C((r-1.3)/.4));
 DAD(dx,1570,.92,t,ph?{flip:1,armR:120,bendR:-95,holdR:(x,y)=>phoneUp(x,y,1),look:[-.3,-.3],mouth:'o',eyes:'wide',brow:'up'}:out?{flip:1,look:[-.6,.1],mouth:'grin',eyes:'happy',armR:70,bendR:-40,armL:70,bendL:-40}:{flip:1,look:[-.4,.3],mouth:'smile',armR:60,bendR:-30,holdR:(x,y)=>loaf3(x-60,y+10,.35,{t,gold:0})});
 if(ph)notif(338,C(r/.3)*(1-C((r-1.15)/.2)),'Memopai · 20:10','⏰ Bread in the oven 🍞');
 else if(out)label3('Next bake: real bread ✅',C((r-2.6)/.25));});
// callback: close on the golden loaf, the cat wakes and sniffs it
sh(T('p2')-.15,(t,r)=>{const k=eo(C(r/1.6));cam(lerp(430,440,k),lerp(1100,1060,k),lerp(1.5,1.7,k),t,.3);room(t,{clock:[20,51]});
 loaf3(DBX,DBY,.8,{t,gold:1,steam:1});catNap3(DBX+150,DBY,.34,{t,flip:1,zzz:0});
 KID(285,1580,.78,t,{armR:150,bendR:-40,look:[.7,-.3],mouth:'grin',eyes:'happy',brow:'up',talk:t});
 label3("It's actually bread! 🍞",C((r-.1)/.25))});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000.6): clean frame 1, characters low so the cover lines stay clear
sh(1000,(t,r)=>{cam(540,1000,.98,2,0);room(2,{g:1,fl:1});KID(240,1580,.78,2,{armR:150,bendR:-30,armL:120,bendL:-60,look:[.7,-.2],mouth:'open',brow:'worried',eyes:'wide'});DAD(810,1570,.92,2,{flip:1,look:[-.7,-.3],mouth:'o',brow:'up',eyes:'wide',armR:40,bendR:-60,holdR:(x,y)=>remote(x,y)})});
// label-free stills for the grid post (t>=2000); SD pushes content down for 4:5 slides
const SD=150;
sh(2000,(t,r)=>{cam(540,1120-SD,1.05,2,0);room(2,{g:1,fl:1});KID(240,1580,.78,2,{armR:150,bendR:-30,armL:120,bendL:-60,look:[.7,-.2],mouth:'open',brow:'worried',eyes:'wide'});DAD(810,1570,.92,2,{flip:1,look:[-.7,-.3],mouth:'o',brow:'up',eyes:'wide',armR:40,bendR:-60,holdR:(x,y)=>remote(x,y)})});
sh(2001,(t,r)=>{cam(540,1110-SD,1.05,2,0);room(2,{clock:[20,50],oven:.4});rr(DBX-170,DBY-110,340,110,30,'#5a8fd0',6);loaf3(DBX,DBY,.8,{t:2,gold:1,steam:1});KID(240,1580,.78,2,{armR:150,bendR:-40,armL:150,bendL:-40,look:[.6,-.2],mouth:'grin',eyes:'happy',brow:'up'});DAD(770,1570,.92,2,{flip:1,look:[-.6,.1],mouth:'grin',eyes:'happy',armR:70,bendR:-40,armL:70,bendL:-40})});
sh(2002,(t,r)=>{cam(DBX,doughTop(1)+60,2.0,2,0);room(2,{g:1,fl:1})});
sh(2003,(t,r)=>{roomBg(2,1,.6);phoneAt(2,'home')});
