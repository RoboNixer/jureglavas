// 2026-12-05 19:00 HOW TO START MEMOPAI #3 — hit-recipe disaster frame 1 (frog in the washer, kid line) + the 4-step setup as the fix
// look3 UTILITY ROOM (craft ladder: utilityRoom3, laundryBasket3, frog3, fly3), stopwatch strip, Memo guides, voice-note first reminder, loop payoff
const KID=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'mop',hairc:'#e8c46a',col:'#f6d7bd',overalls:'#2f9e7a',jumper:'#ffd23f'},o));
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'quiff',hairc:'#2a2a2a',col:'#c68c5a',beard:1,beardc:'rgba(30,22,18,.9)',jumper:'#e07a2f'},o));
function phoneUp(hx,hy,lit){X.save();X.translate(hx,hy-50);X.rotate(-.12);rr(-34,-62,68,124,14,'#1b1b1f',5);rr(-27,-53,54,106,8,lit?'#25d366':'#2a3550',0);if(lit)txt('💬',0,4,30,'#fff',0,'400 ');X.restore()}
function dim(a){X.save();X.setTransform(1,0,0,1,0,0);X.fillStyle=`rgba(12,22,26,${a})`;X.fillRect(0,0,1080,1920);X.restore()}
// washer on the plinth + what's inside: murk 1 = grey towels + frog + stink, fresh 1 = fluffy towels
const WX=560,WY=1440,WS=.9,DY=WY-185*WS;
function washSet(t,o={}){washer(WX,WY,WS,{t,door:o.door??1,spin:o.spin,on:o.spin});
 if(o.door!==0&&!o.spin){X.save();X.beginPath();X.arc(WX,DY,94,0,7);X.clip();X.fillStyle=o.fresh?'#f6f0e4':'#6f7a6a';X.fillRect(WX-100,DY-100,200,200);
  [['#9aa38a',-40,40],['#808a74',30,50],['#a3a896',0,10]].forEach(([c,dx,dy])=>ell(WX+dx,DY+dy,60,34,o.fresh?['#f2c94c','#e86a5a','#5a8fe8'][Math.abs(dx)%3]:c,4));X.restore()}
 if(o.frog)frog3(WX,DY+82,.78,{t,croak:o.croak||0,look:o.look||[0,-.3],sad:o.sad});
 if(o.murk){stink(WX,DY-40,t,o.murk,.7);for(let k=0;k<3;k++)fly3(WX-60+k*60,DY-160-k*30,t,k)}
 if(o.fresh&&o.sp)sparkles(WX,DY-60,((t*.8)%1),10,180,'#fffbe0')}
function room(t,o={}){utilityRoom3(t,o);laundryBasket3(840,1560,.85,{t,fresh:o.fresh?1:0})}
const SW0=T('s2')-.15,SW1=T('s5')+1.6;
function swSec(t){return Math.min(48,Math.max(0,(t-SW0)/(SW1-SW0)*48))}
function roomBg(t,r,ang=0){cam(560+Math.sin(r*.5+ang)*70,1150+Math.cos(r*.4)*40,1.1+r*.015,t,.3);room(t,{murk:.6});washSet(t,{door:0,spin:1});dim(.55)}
function guide(t,r,bx,by,hop=1){X.save();X.setTransform(1,0,0,1,0,0);memo(205,1330,.42,{t,hop,glow:1,wave:0});pointer3(245,1255,Math.min(bx,PH.x-PH.s*250+30),Math.max(by,1000),1);X.restore()}
const PH={x:560,y:990,s:.82};
function phoneAt(t,scr,o={}){X.save();X.setTransform(1,0,0,1,0,0);const sl=o.slide??1;X.translate((1-eo(C(sl)))*700,0);sitePhone3(t,scr,Object.assign({},PH,o));X.restore()}
const P2S=(px,py)=>[PH.x+(px-250)*PH.s,PH.y+(py-485)*PH.s];
// A: frame 1 = push-out from the frog on 4-day-old towels; kid holds his nose, dad walks in with his mug
sh(0,(t,r)=>{const k=eio(C((r-.2)/2.6));cam(lerp(WX,560,k),lerp(DY+30,1130,k),lerp(2.4,1.0,k),t,.3);
 room(t,{murk:1});washSet(t,{frog:1,murk:1,croak:r>1.9&&r<2.6?Math.sin((r-1.9)/.7*Math.PI*3)**2:0,look:[r<2?-.6:.5,-.2]});
 KID(285,1560,.8,t,{armR:60,bendR:-30,armL:150,bendL:-150,look:[.6,.1],mouth:'open',brow:'worried',eyes:r>1.5?'wide':null,talk:r<3.9?t:0});
 const dx=lerp(1040,800,eo(C(r/1.6)));DAD(dx,1560,.92,t,{walk:r<1.6?t:0,flip:1,look:[-.7,.1],mouth:r>1.6?'o':'smile',brow:r>1.6?'up':null,eyes:r>1.7?'wide':null,armR:40,bendR:-60,holdR:(x,y)=>{rr(x-20,y-30,40,44,8,'#fff',4)}});
 if(r>1.9&&r<3.2){X.save();X.setTransform(1,0,0,1,0,0);kinWord('RIBBIT! 🐸',560,560,92,r-1.9,{col:'#123a12',bg:'#9be36a',rot:-5,maxW:520});X.restore()}
 if(r>.6)label3('Forgot the towels. Again 🐸',C((r-.6)/.25)*(r>1.9&&r<3.2?0:1));});
// B: dad, close: 'never again' -> phone flies to full screen (memopai.com home) + what it is
sh(T('h1')-.1,(t,r)=>{const fly=eio(C((r-1.7)/.7));
 if(fly<1){const k=eio(C(r/1.7));cam(lerp(760,720,k),lerp(1060,1000,k),lerp(1.45,1.7,k),t,.3);room(t,{murk:1});washSet(t,{frog:1,murk:.8,look:[.6,-.3]});
  DAD(800,1560,.92,t,{flip:1,look:[-.2,-.1],brow:'angry',mouth:'smirk',armR:120,bendR:-95,holdR:(x,y)=>phoneUp(x,y,1),armL:30,bendL:-20});}
 if(fly>0){if(fly>=1)roomBg(t,r-2.4);else dim(.55*fly);X.save();X.setTransform(1,0,0,1,0,0);const s=lerp(.16,PH.s,fly);sitePhone3(t,'home',{x:lerp(700,PH.x,fly),y:lerp(900,PH.y,fly),s});X.restore()}
 if(r>2.6)guide(t,r,...P2S(250,880),C((r-2.6)/.6));
 if(r>2.5)label3('Reminders in WhatsApp 💬',C((r-2.5)/.3));});
// 1 Start now
sh(T('s2')-.15,(t,r)=>{roomBg(t,r+3,.3);phoneAt(t,'home',{slide:1,press:r>1.9&&r<2.2?1:0,tap:[250,880,C((r-1.9)/.5)]});guide(t,r,...P2S(250,880),0);stopStrip3(1,'memopai.com',swSec(t),C(r/.3))});
// 2 Plans
sh(T('s3')-.15,(t,r)=>{roomBg(t,r+6,.6);phoneAt(t,'plans',{slide:C(r/.35),sel:r>.9?0:-1,tap:[250,410,C((r-.9)/.5)]});guide(t,r,...P2S(250,lerp(560,410,C(r/.8))),0);stopStrip3(2,'Monthly or yearly',swSec(t))});
// 3 Number + pay
sh(T('s4')-.15,(t,r)=>{roomBg(t,r+8,.9);const pay=r>1.15;
 if(!pay)phoneAt(t,'number',{slide:C(r/.35),type:C((r-.25)/.6),press:r>.9?1:0,tap:[250,610,C((r-.9)/.4)]});
 else phoneAt(t,'pay',{slide:C((r-1.15)/.3),press:r>1.75&&r<2.0?1:0,tap:[250,650,C((r-1.75)/.4)]});
 guide(t,r,...P2S(250,pay?650:610),0);stopStrip3(3,'Number, then pay',swSec(t))});
// 4 Open WhatsApp, say hi; stopwatch stops at 0:48
sh(T('s5')-.15,(t,r)=>{roomBg(t,r+11,1.2);const chat=r>1.1;
 if(!chat)phoneAt(t,'done',{slide:1,pop:C(r/.5),press:r>.8?1:0,tap:[250,730,C((r-.8)/.3)]});
 else phoneAt(t,'chat',{slide:1,hi:C((r-1.25)/.25)});
 guide(t,r,...P2S(chat?400:250,chat?230:730),0);stopStrip3(4,'Open WhatsApp 👋',swSec(t));
 if(r>1.6){X.save();X.setTransform(1,0,0,1,0,0);kinWord('0:48 ✓',540,520,96,r-1.6,{col:'#08301a',bg:'#25d366',rot:-4,maxW:420});X.restore();sparkles(840,350,C((r-1.6)/.9),10,160,'#8fff9f')}});
// 5 Tell it: voice note -> Got it
sh(T('s6')-.2,(t,r)=>{roomBg(t,r+14,1.5);X.save();X.setTransform(1,0,0,1,0,0);const z=lerp(1.04,1.16,eo(C(r/3)));X.translate(560,990);X.scale(z,z);X.translate(-560,-990);
 sitePhone3(t,'chat',Object.assign({},PH,{hi:1,vn:C((r-.3)/.4),vnPlay:r>.7&&r<2.6,rep:C((r-2.6)/.3),repY:420,repText:'✅ Got it! I\'ll remind Leo · 19:10 🧺'}));X.restore();
 guide(t,r,...P2S(320,335),0);stopStrip3(4,'Tell it 🎤',48);
 if(r>2.9){const a=eo(C((r-2.9)/.35));X.save();X.setTransform(1,0,0,1,0,0);X.translate((1-a)*400,0);acceptPhone3(790,1210,1.0,{p:C((r-3.1)/.6),name:'Leo'});X.restore()}
 if(r>.8&&r<2.7){X.save();X.setTransform(1,0,0,1,0,0);kinWord('🎤 "In 1 hour, remind Leo: towels!"',540,515,46,r-.8,{col:'#08301a',bg:'#ffffff',rot:-2,maxW:720});X.restore()}});
// 6 19:10 ping -> towels out fresh, frame-1 framing (loop)
sh(T('p1')-.25,(t,r)=>{const k=eio(C(r/3.2));cam(lerp(600,560,k),lerp(1180,1130,k),lerp(1.25,1.02,k),t,.3);const out=r>1.4;
 room(t,{warm:1,fresh:out,clock:[19,10]});washSet(t,{fresh:1,sp:out,door:out?1:C((r-1.0)/.4)});
 KID(285,1560,.8,t,out?{armR:150,bendR:-40,look:[.6,-.1],mouth:'grin',eyes:'happy',brow:'up'}:{armR:120,bendR:-95,holdR:(x,y)=>phoneUp(x,y,1),look:[.3,-.3],mouth:'o',eyes:'wide',brow:'up'});
 DAD(800,1560,.92,t,out?{flip:1,look:[-.5,.1],mouth:'grin',eyes:'happy',armR:70,bendR:-40,armL:70,bendL:-40}:{flip:1,look:[-.7,.1],mouth:'smile',brow:'up'});
 if(!out)notif(338,C(r/.3)*(1-C((r-1.25)/.2)),'Memopai · for Leo','⏰ 19:10 · Hang up the towels 🧺');
 else label3('Leo, 19:10: fresh towels ✅',C((r-1.4)/.25));});
// 7 callback: the frog on the windowsill in a tiny towel, waving bye
sh(T('p2')-.15,(t,r)=>{const k=eo(C(r/1.3));cam(lerp(330,300,k),lerp(860,800,k),lerp(1.7,2.0,k),t,.3);room(t,{warm:1,clock:[19,11]});
 frog3(290,858,.5,{t,towel:1,wave:C((r-.2)/.3),look:[.2,.3],hop:C(r/.4)});label3('Bye, frog! 🐸',C((r-.1)/.25))});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean frame 1, characters low so the cover lines stay clear
sh(1000,(t,r)=>{cam(560,1010,.98,2,0);room(2,{murk:1});washSet(2,{frog:1,murk:1,croak:.6});KID(285,1560,.8,2,{armR:60,bendR:-30,armL:150,bendL:-150,look:[.6,.1],mouth:'open',brow:'worried',eyes:'wide'});DAD(800,1560,.92,2,{flip:1,look:[-.7,.1],mouth:'o',brow:'up',eyes:'wide',armR:40,bendR:-60,holdR:(x,y)=>{rr(x-20,y-30,40,44,8,'#fff',4)}})});
// label-free stills for the grid post (t>=2000); SD pushes content down for 4:5 slides
const SD=150;
sh(2000,(t,r)=>{cam(560,1130-SD,1.05,2,0);room(2,{murk:1});washSet(2,{frog:1,murk:1,croak:.6});KID(285,1560,.8,2,{armR:60,bendR:-30,armL:150,bendL:-150,look:[.6,.1],mouth:'open',brow:'worried',eyes:'wide'});DAD(800,1560,.92,2,{flip:1,look:[-.7,.1],mouth:'o',brow:'up',eyes:'wide'})});
sh(2001,(t,r)=>{cam(560,1130-SD,1.05,2,0);room(2,{warm:1,fresh:1,clock:[19,10]});washSet(2,{fresh:1,sp:1});KID(285,1560,.8,2,{armR:150,bendR:-40,look:[.6,-.1],mouth:'grin',eyes:'happy',brow:'up'});DAD(800,1560,.92,2,{flip:1,look:[-.5,.1],mouth:'grin',eyes:'happy',armR:70,bendR:-40,armL:70,bendL:-40})});
sh(2002,(t,r)=>{cam(560,1150,1.1,2,0);room(2,{murk:.6});washSet(2,{door:0,spin:1})});
sh(2003,(t,r)=>{cam(300,800-SD*.5,2.0,2,0);room(2,{warm:1});frog3(290,858,.5,{t:2,towel:1,wave:1,look:[.2,.3]})});
sh(2004,(t,r)=>{roomBg(2,1,.6);phoneAt(2,'home')});
