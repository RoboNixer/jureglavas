// 2026-11-30 22:00 REMINDER FOR TOMORROW — "'Mum! The ticket inspector's here... and my bus pass ran out!' (Tomorrow's the 1st. Top it up tonight.)"
// look: kinetic type + phone with a look3 cast; NEW bus-interior set (one-point perspective down the aisle, scrolling street in the side windows),
//       sunny-morning teal/yellow bus + tangerine/teal kinetic world + warm evening kitchen (after the 20:00 snowy blue night street)
// craft ladder: busInside3(), busSeatFront3(), ticketReader3(), busPass3(), toaster3() (scene file), inspector cast
const TEEN=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'afro',hairc:'#1d1410',col:'#8d5a3b',jumper:'#ff8a3d'},o));
const MUM=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'braids',hairc:'#151515',beadc:'#ffd23f',col:'#8d5a3b',lashes:1,jumper:'#d9486b'},o));
const INSP=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,cap:'#1f2f4f',jumper:'#24365a',col:'#f1c9a5',beard:1,beardc:'rgba(90,64,44,.85)',lid:.35,brow:'angry',mouth:'frown',flip:1},o));
function phoneEar(hx,hy){X.save();X.translate(hx,hy);X.rotate(-.3);rr(-26,-60,52,110,12,'#1b1b1f',5);X.restore()}
function toaster3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);const pop=o.pop||0;
 for(const dx of[-38,38]){rr(dx-30,-150-pop*90,60,80,14,'#e6b36a',5);rr(dx-24,-150-pop*90,48,20,8,'#c98a3e',0)}
 rr(-110,-130,220,140,34,'#d9dde2',8);rr(-96,-118,192,30,14,'rgba(255,255,255,.5)',0);for(const dx of[-38,38])rr(dx-34,-138,68,14,6,'#2b2f38',3);rr(96,-80,22,40,6,'#e53935',4);X.restore()}
function bus(t,o={}){busInside3(t,{speed:o.speed??1,sun:1});
 const tO=o.teen||{},iO=o.insp||{};
 // inspector stands in the aisle (drawn before the teen's seat so the seat-back sits in front of his legs only where they overlap)
 INSP(iO.x??720,1930,.98,t,Object.assign({armR:110,bendR:-40,armL:10,holdR:(hx,hy)=>ticketReader3(hx-30,hy-40,.85,{state:o.reader||'red',p:o.rp??1,t,rot:.15})},iO));
 TEEN(380,1830,.84,t,Object.assign({armL:150,bendL:-150,holdL:phoneEar,armR:30,mouth:'open',talk:t,brow:'worried',sweat:1,look:[.5,-.1]},tO));
 busSeatFront3(360,1440,.95);}
// A: tight on the red reader, pull back to the inspector looming over YOUR kid on the phone
sh(0,(t,r)=>{const k=eio(C(r/2.4));cam(lerp(600,560,k),lerp(1080,1180,k),lerp(1.9,1.12,k),t,.6);
 bus(t,{rp:C(r/.6)%1,teen:{mouth:r<3.3?'open':'frown',talk:r<3.3?t:0,eyes:r<.4?'wide':null}});
 label3('Your kid, TOMORROW 07:40 🚌',C((r-.25)/.3),400);});
// B: tangerine/teal kinetic world: the date stamp + the NOV pass gets stamped EXPIRED
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#0f5c5a',c2:'#ff8a3d',words:['1 DEC','NEW MONTH','07:40','EXPIRED'],glow:'255,190,120',gy:1000});
 cam(540,lerp(980,940,eo(r/3.6)),lerp(1.06,1.0,eo(r/3.6)),t,.3,lerp(-1,1,eo(C(r/3.6))));
 kinDate(540,720,1.0,r,{wd:'TUESDAY',d:'1',m:'DECEMBER'});
 const ent=eo(C((r-.9)/.5));if(ent>0)busPass3(lerp(1300,540,ent),1230,1.05,{month:'NOV',name:'LEO',exp:C((r-2.1)/.25),rot:lerp(.4,-.05,ent)});
 if(r>2.1&&r<2.4)SHK=8;else SHK=0;});
// C: tonight, warm kitchen: 'I'll remember in the morning 👍' ... flash of the morning chaos, the bubble POPs
sh(T('j1')-.1,(t,r)=>{const ch=r>1.55;cam(lerp(560,520,eo(r/3)),lerp(1080,1040,eo(r/3)),lerp(1.05,ch?1.25:1.12,eo(r/3)),t,ch?1.6:.4,ch?Math.sin(t*9)*1.5:0);
 kitchenIn3(t,{warm:!ch,clock:ch?[7,38]:[21,55]});
 if(!ch){MUM(540,1800,.95,t,{armR:60,bendR:-70,holdR:(hx,hy)=>mug3(hx,hy-10,.7),mouth:'smirk',lid:.3,brow:'smug',look:[.3,-.3]});
  rr(150,1480,780,500,20,'#c98a5a',8);toaster3(760,1490,.9,{});
  const bk=eo(C((r-.2)/.5));if(bk>0){X.save();X.translate(560,640);X.scale(bk,bk);for(const[cx,cy,rad]of[[-120,140,24],[-70,90,38]])circ(cx,cy,rad,'#fff',7);rr(-280,-110,560,170,85,'#fff',8);txt("I'll remember in the morning 👍",0,-25,36,'#151515',0,'900 ');X.restore()}}
 else{const q=r-1.55;MUM(540+Math.sin(q*14)*30,1800,.95,t,{armL:150+Math.sin(q*16)*20,armR:150-Math.sin(q*16)*20,bendL:-30,bendR:-30,holdL:(hx,hy)=>bread3(hx,hy-20,.5),holdR:(hx,hy)=>mug3(hx,hy-10,.7),mouth:'o',eyes:'wide',brow:'worried',sweat:1,walk:t});
  rr(150,1480,780,500,20,'#c98a5a',8);toaster3(760,1490,.9,{pop:C(q/.2)});
  // a school shoe flies across + the kid hopping in one sock
  const sx=lerp(1150,-100,C(q/1.1));X.save();X.translate(sx,700+Math.sin(q*6)*60);X.rotate(q*8);rr(-60,-26,120,52,22,'#151515',0);X.restore();
  TEEN(lerp(1200,860,eo(C(q/.5))),1800+Math.abs(Math.sin(q*12))*-40,.7,t,{legR:60,kneeR:90,armL:140,armR:150,mouth:'open',brow:'worried',flip:1,noshadow:1});
  X.save();X.setTransform(1,0,0,1,0,0);X.fillStyle='rgba(255,60,40,.08)';X.fillRect(0,0,1080,1920);X.restore();
  if(q<.25)sparkles(560,640,C(q/.25),16,260,'#ffffff');
  X.setTransform(1,0,0,1,0,0);kinWord('FAMOUSLY CALM 🙃',540,520,92,q-.15,{col:'#fff',bg:'#151515',rot:-4,maxW:680});}});
// D: the chat (step 1): tonight's one message, recurring every 1st
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#0e3f4f',c2:'#1f8a7a',words:['EVERY 1ST','07:00','ONE MESSAGE','WHATSAPP'],glow:'140,255,210',gy:1000});
 cam(540,lerp(1000,960,eo(r/3)),lerp(1.04,1.0,eo(r/3)),t,.3);
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1010,1.12,q,{typing:q>2.4&&q<2.9,list:[{a:-1,date:'MON 30 NOV · 21:58'},{a:.2,me:1,text:"Every 1st of the month at 07:00, remind me: top up Leo's bus pass 🚌",time:'21:58'},{a:2.9,me:0,text:'✅ Got it! Every month · 1st · 07:00 🚌',time:'21:58'}]});X.restore();
 steps3(1,C((r-.3)/.3));});
// E: 07:00 morning kitchen (step 2): the ping, you open the bus app, PAID, the toast pops after
sh(T('p1')-.1,(t,r)=>{cam(lerp(520,560,eio(C(r/3.2))),lerp(1060,1000,eo(r/3.2)),lerp(1.0,1.14,eio(C(r/3.2))),t,.5);
 kitchenIn3(t,{clock:[7,0]});
 const paid=r>1.6;MUM(470,1800,.95,t,{pj:'#9a7fd8',jumper:null,armR:lerp(60,125,eo(C((r-.5)/.4))),bendR:-55,mouth:paid?'grin':'o',eyes:paid?'happy':null,brow:'up',look:[.5,-.1],
  holdR:(hx,hy)=>{const s=lerp(.3,.8,eo(C((r-.5)/.4)));X.save();X.translate(hx+10,hy-150*s/.62);X.scale(s,s);rr(-130,-230,260,460,40,'#1b1b1f',8);rr(-114,-212,228,424,28,'#f4f7fb',0);
   rr(-114,-212,228,70,28,'#2f6fd6',0);X.fillStyle='#2f6fd6';X.fillRect(-114,-170,228,28);txt('🚌 Bus app',0,-172,30,'#fff',0,'900 ');
   busPass3(0,-60,.48,{month:paid?'DEC':'NOV',name:'LEO',valid:paid?C((r-1.6)/.3):0});
   rr(-90,60,180,70,35,paid?'#25d366':'#2f6fd6',5);txt(paid?'PAID ✅':'Top up →',0,97,32,'#fff',0,'900 ');X.restore();}});
 rr(150,1480,780,500,20,'#c98a5a',8);toaster3(760,1490,.9,{pop:C((r-2.3)/.2)});
 if(r>1.6)sparkles(560,1050,C((r-1.6)/1),12,280,'#ffd23f');
 notif(338,C(r/.3)*(1-C((r-1.25)/.3)),'Memopai',"⏰ 07:00 · Top up Leo's bus pass 🚌");
 if(r>1.4)steps3(2,C((r-1.4)/.3),{labels:['You text Memopai 💬','It pings at 07:00 ⏰','Done ✅']});});
// F: 07:40, same framing as A: reader beeps GREEN, inspector nods + walks on, your kid grins (step 3)
sh(T('p2')-.1,(t,r)=>{const k=eio(C(r/3));cam(lerp(560,540,k),lerp(1180,1160,k),lerp(1.12,1.2,k),t,.5);
 const go=C((r-1.2)/1.6);
 bus(t,{reader:'green',rp:C(r/.6),insp:{x:lerp(720,1250,eio(go)),mouth:r>.7?'smile':'frown',lid:r>.7?0:.35,brow:r>.7?'up':'angry',walk:go>0&&go<1?t:null,tilt:r>.6&&r<1.1?8:0},
  teen:{armL:150,bendL:-150,armR:lerp(30,150,eo(C((r-.9)/.3))),bendR:-30,mouth:'grin',eyes:r>1?'happy':null,brow:'up',sweat:0,talk:0,look:[.4,-.2]}});
 X.setTransform(1,0,0,1,0,0);kinWord('EVERY MONTH ✅',540,1260,88,r-1.4,{col:'#08301a',bg:'#25d366',rot:-3,maxW:680});
 steps3(3,C((r-.2)/.3),{labels:['You text Memopai 💬','It pings at 07:00 ⏰','Done ✅']});});
// G: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean copy of shot A, a bit lower so the cover lines (y 440..800) sit above the faces
sh(1000,(t,r)=>{cam(560,1060,1.04,2,0);bus(2,{rp:1,teen:{mouth:'open',talk:0,eyes:'wide'}});});
