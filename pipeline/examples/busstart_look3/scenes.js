// 2026-12-03 19:00 HOW TO START MEMOPAI #2 — direct tutorial (owner's own 1,751-view how-to format): phone + steps from frame 1
// look3 city bus (evening -> next morning), mascot Memo guides, stopwatch strip. craft ladder (look3.js): sitePhone3 (2D, chat msg/rep options), stopStrip3, stopwatch3
const YOU=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bob',hairc:'#b8432f',col:'#f1c9a5',lashes:1,jumper:'#ffb627'},o));
function phoneUp(hx,hy,lit){X.save();X.translate(hx,hy-50);X.rotate(-.12);rr(-34,-62,68,124,14,'#1b1b1f',5);rr(-27,-53,54,106,8,lit?'#25d366':'#2a3550',0);if(lit)txt('💬',0,4,30,'#fff',0,'400 ');X.restore()}
function phoneEar(hx,hy){X.save();X.translate(hx,hy);X.rotate(-.3);rr(-26,-60,52,110,12,'#1b1b1f',5);X.restore()}
function seatYou(t,o={},night=1){busInside3(t,{speed:1,night,sun:night?0:1});
 YOU(380,1830,.84,t,Object.assign({armR:120,bendR:-95,holdR:(x,y)=>phoneUp(x,y,1),look:[.3,-.2],mouth:'smile',brow:'up'},o));
 scarf3(380,1830,.84,'#2ea4a0');busSeatFront3(360,1440,.95);}
function dim(a){X.save();X.setTransform(1,0,0,1,0,0);X.fillStyle=`rgba(12,16,30,${a})`;X.fillRect(0,0,1080,1920);X.restore()}
const SW0=T('s1')+2.2,SW1=T('s5')+1.6;
function swSec(t){return Math.min(48,Math.max(0,(t-SW0)/(SW1-SW0)*48))}
function busBg(t,r,night=1,ang=0){cam(560+Math.sin(r*.5+ang)*60,1150+Math.cos(r*.4)*30,1.12+r*.015,t,.3);busInside3(t,{speed:1.3,night,sun:night?0:1});dim(.5)}
function guide(t,r,bx,by,hop=1){X.save();X.setTransform(1,0,0,1,0,0);memo(205,1330,.42,{t,hop,glow:1,wave:0});pointer3(245,1255,Math.min(bx,PH.x-PH.s*250+30),Math.max(by,1000),1);X.restore()}
const PH={x:560,y:990,s:.82};
function phoneAt(t,scr,o={}){X.save();X.setTransform(1,0,0,1,0,0);const sl=o.slide??1;X.translate((1-eo(C(sl)))*700,0);sitePhone3(t,scr,Object.assign({},PH,o));X.restore()}
const P2S=(px,py)=>[PH.x+(px-250)*PH.s,PH.y+(py-485)*PH.s];
// A: frame 1 = you on the evening bus, phone up; the phone flies to full screen (memopai.com home), Memo hops in
sh(0,(t,r)=>{const fly=eio(C((r-2.0)/.7));
 if(fly<1){const k=eio(C(r/2.0));cam(lerp(470,560,k),lerp(1010,1180,k),lerp(1.6,1.12,k),t,.4);seatYou(t,{mouth:r<2?'grin':'smile',eyes:r>1.2&&r<1.6?'happy':null});}
 if(fly>0){if(fly>=1)busBg(t,r-2.7);else dim(.5*fly);X.save();X.setTransform(1,0,0,1,0,0);const s=lerp(.18,PH.s,fly);sitePhone3(t,'home',{x:lerp(470,PH.x,fly),y:lerp(1020,PH.y,fly),s});X.restore()}
 if(r>3.0)guide(t,r,...P2S(250,880),C((r-3.0)/.6));
 if(r<2.0)label3('You, on the bus 🚌',C((r-.15)/.25)*(1-C((r-1.8)/.2)));
 else if(r>T('s1')-.2)stopStrip3(0,'Ready? Go! ⏱️',swSec(t),C((r-(T('s1')-.2))/.3));});
// 1 Start now
sh(T('s2')-.15,(t,r)=>{busBg(t,r+3,1,.3);phoneAt(t,'home',{slide:1,press:r>1.9&&r<2.2?1:0,tap:[250,880,C((r-1.9)/.5)]});guide(t,r,...P2S(250,880),0);stopStrip3(1,'memopai.com',swSec(t))});
// 2 Plans
sh(T('s3')-.15,(t,r)=>{busBg(t,r+6,1,.6);phoneAt(t,'plans',{slide:C(r/.35),sel:r>.9?0:-1,tap:[250,410,C((r-.9)/.5)]});guide(t,r,...P2S(250,lerp(560,410,C(r/.8))),0);stopStrip3(2,'Monthly or yearly',swSec(t))});
// 3 Number + pay
sh(T('s4')-.15,(t,r)=>{busBg(t,r+8,1,.9);const pay=r>1.15;
 if(!pay)phoneAt(t,'number',{slide:C(r/.35),type:C((r-.25)/.6),press:r>.9?1:0,tap:[250,610,C((r-.9)/.4)]});
 else phoneAt(t,'pay',{slide:C((r-1.15)/.3),press:r>1.75&&r<2.0?1:0,tap:[250,650,C((r-1.75)/.4)]});
 guide(t,r,...P2S(250,pay?650:610),0);stopStrip3(3,'Number, then pay',swSec(t))});
// 4 Open WhatsApp, say hi; stopwatch stops
sh(T('s5')-.15,(t,r)=>{busBg(t,r+11,1,1.2);const chat=r>1.1;
 if(!chat)phoneAt(t,'done',{slide:1,pop:C(r/.5),press:r>.8?1:0,tap:[250,730,C((r-.8)/.3)]});
 else phoneAt(t,'chat',{slide:1,hi:C((r-1.25)/.25)});
 guide(t,r,...P2S(chat?400:250,chat?230:730),0);stopStrip3(4,'Open WhatsApp 👋',swSec(t));
 if(r>1.6){X.save();X.setTransform(1,0,0,1,0,0);kinWord('0:48 ✓',540,520,96,r-1.6,{col:'#08301a',bg:'#25d366',rot:-4,maxW:420});X.restore();sparkles(840,350,C((r-1.6)/.9),10,160,'#8fff9f')}});
// 5 Tell it like a friend
sh(T('s6')-.2,(t,r)=>{busBg(t,r+14,1,1.5);X.save();X.setTransform(1,0,0,1,0,0);const z=lerp(1,1.05,eo(C(r/3)));X.translate(560,990);X.scale(z,z);X.translate(-560,-990);
 sitePhone3(t,'chat',Object.assign({},PH,{hi:1,msg:C((r-.3)/1.9),msgText:'Remind me tomorrow at 8 to call Mum 📞',rep:C((r-2.6)/.3),repY:420,repText:'✅ Got it! Tomorrow · 8:00 · Call Mum 📞'}));X.restore();
 guide(t,r,...P2S(300,330),0);stopStrip3(4,'Tell it 💬',48)});
// 6 Tomorrow 8:00, sunny bus: ping -> you call Mum
sh(T('p1')-.25,(t,r)=>{const k=eio(C(r/2.6));cam(lerp(600,540,k),lerp(1120,1160,k),lerp(1.3,1.12,k),t,.4);
 const call=r>1.3;seatYou(t,call?{armR:30,bendR:-20,holdR:null,armL:150,bendL:-150,holdL:phoneEar,mouth:'grin',talk:t,eyes:'happy',brow:'up',look:[.4,-.1]}:{eyes:'wide',mouth:'o',holdR:(x,y)=>phoneUp(x,y,1)},0);
 X.save();X.setTransform(1,0,0,1,0,0);X.restore();
 if(!call)notif(338,C(r/.3)*(1-C((r-1.15)/.2)),'Memopai','⏰ 8:00 · Call Mum 📞');
 else label3('You, 8:00: "Hi Mum!" 😌',C((r-1.3)/.25));});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean shot A wide, faces below the cover lines
sh(1000,(t,r)=>{cam(560,1010,1.0,2,0);seatYou(2,{mouth:'grin'});});
// label-free stills for the grid post (t>=2000)
sh(2000,(t,r)=>{cam(560,1080,1.06,2,0);seatYou(2,{mouth:'grin',eyes:'happy'})});
sh(2001,(t,r)=>{busBg(2,0);phoneAt(2,'home')});
sh(2002,(t,r)=>{busBg(2,1,1,.6);phoneAt(2,'plans',{sel:0})});
sh(2003,(t,r)=>{busBg(2,2,1,1.5);X.save();X.setTransform(1,0,0,1,0,0);sitePhone3(2,'chat',Object.assign({},PH,{hi:1,msg:1,msgText:'Remind me tomorrow at 8 to call Mum 📞',rep:1,repY:420,repText:'✅ Got it! Tomorrow · 8:00 · Call Mum 📞'}));X.restore()});
sh(2004,(t,r)=>{cam(540,1160,1.12,2,0);seatYou(2,{armR:30,bendR:-20,holdR:null,armL:150,bendL:-150,holdL:phoneEar,mouth:'grin',eyes:'happy',brow:'up'},0)});
