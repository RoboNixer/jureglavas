// 2026-12-12 13:00 WHAT IS MEMOPAI — "Is Memopai a real person?" No: an AI reminder friend in your WhatsApp.
// look3 + kinetic; set frontDoor3 dusk hallway (+fairy lights); NEW craft ladder: doorShut3 (door swings shut + deadbolt slides + green click)
// NEW cast: GRAN (grey bun, lilac cardigan), YOU = mum (auburn bob, teal jumper), kid OTTO (afro, orange jumper)
const GRAN=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bun',hairc:'#dcdce2',col:'#f1c9a6',jumper:'#a98ad0',lashes:1},o));
const YOU=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bob',hairc:'#7a3a1e',col:'#c98f62',jumper:'#2a9a8a',lashes:1},o));
const KID=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'afro',hairc:'#1a1a1a',col:'#7a4a2e',jumper:'#f08a2a'},o));
const SL={labels:['You text Memopai 💬','9 PM: it pings Gran ⏰','Gran locks up ✅']};
// cake held in front (hx,hy = hand), little flag 'for him ♥'
const CAKE=(flag)=>(hx,hy)=>{cake(hx-20,hy+30,.46,{});if(flag){line([[hx+40,hy-150],[hx+40,hy-250]],5,'#151515');X.save();X.translate(hx+40,hy-250);rr(0,0,170,60,8,'#fff',5);txt('for him ♥',85,30,32,'#e2353a',0,'900 ');X.restore()}};
const PH=(hx,hy)=>{X.save();X.translate(hx+2,hy-50);X.rotate(-.12);rr(-30,-56,60,112,10,'#151515',0);rr(-24,-48,48,96,6,'#ece5dd',0);rr(-24,-48,48,18,6,'#075e54',0);circ(0,-6,9,'#25d366',0);X.restore()};
function hall(t,o={}){frontDoor3(t,{dusk:1,lights:1});if(o.shut!=null)doorShut3(o.shut,{t,lock:o.lock||0,night:o.night||0});}
// A: tracking pan: Gran marches the cake toward the open door, kid points
sh(0,(t,r)=>{const k=eo(C(r/4));cam(lerp(430,560,k),lerp(1330,1290,k),lerp(1.12,1.03,k),t,.5);hall(t);
 const gx=lerp(380,620,eio(C(r/3.6)));
 KID(250,1775,.7,t,{armR:lerp(40,95,C(r/.5)),bendR:0,armL:30,mouth:'open',talk:r<3.8?t:0,brow:'up',eyes:'wide',look:[1,0]});
 GRAN(gx,1760,.9,t,{walk:r<3.6?t:0,armR:70,bendR:-70,armL:70,bendL:-70,mouth:'smile',blush:1,brow:'up',look:[1,-.2],holdR:CAKE(1)});
 if(r>2.6)label3('Gran\'s cake for "him" 🎂',C((r-2.6)/.3),400);});
// B: push in on Gran + her phone: the 21:00 message every night
sh(T('h2')-.1,(t,r)=>{const k=eio(C(r/3));cam(lerp(640,600,k),lerp(1150,980,k),lerp(1.15,1.45,k),t,.4);hall(t,{shut:0,night:.6});
 GRAN(620,1760,.9,t,{armL:120,bendL:-60,armR:40,bendR:-20,mouth:r>1?'grin':'smile',blush:1,eyes:r>1.2?'happy':0,brow:'up',look:[-.6,-.5],tilt:Math.sin(t*2)*4,holdL:PH});
 if(r<1.7)notif(338,C((r-.15)/.35),'Memopai · 21:00','Lock the front door 🔑');
 else{X.setTransform(1,0,0,1,0,0);kinWord('EVERY NIGHT · 21:00 🔑',540,560,76,r-1.7,{col:'#151515',bg:'#ffd23f',rot:-3,maxW:690});}});
// C: a real person? NO, it's an AI. Mum walks in with her phone, Memo hops in
sh(T('q1')-.1,(t,r)=>{const k=eio(C(r/5));cam(lerp(600,540,k),lerp(1300,1270,k),lerp(1.2,1.05,k),t,.4);hall(t);
 const yx=lerp(120,330,eo(C(r/1.2)));
 YOU(yx,1765,.86,t,{walk:r<1.2?t:0,armR:115,bendR:-60,armL:30,mouth:r>2.5?'smirk':'o',brow:'up',look:[1,-.1],holdR:PH});
 GRAN(800,1760,.86,t,{flip:1,armR:70,bendR:-70,armL:70,bendL:-70,mouth:'smile',blush:1,look:[-.8,0],holdR:CAKE(1)});
 const hop=C((r-1.6)/.8);memo(560,1330,.5,{t,hop,wave:r>2.4?1:0,glow:1});if(r>2.4)glow(540,1260,200,'90,230,150',.3*C((r-2.4)/.4));
 if(r<2.3)qBubble3('A real person? 🤔',C((r-.1)/.3)*(1-C((r-2.1)/.2)),{y:400});
 else if(r<3.8){X.setTransform(1,0,0,1,0,0);kinWord("NO · IT'S AN AI 🤖",540,520,86,r-2.3,{col:'#fff',bg:'#c8323a',rot:-4,maxW:690});SHK=(r<2.55)?6:0}
 else label3('Lives in WhatsApp 💬',C((r-3.8)/.3),400);});
// D: the chat (step 1)
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#3a1f4a',c2:'#a24a7a',words:['WHATSAPP','EVERY NIGHT','21:00','🔑'],glow:'255,170,220',gy:1000});
 cam(540,lerp(1000,960,eo(r/3)),lerp(1.04,1.0,eo(r/3)),t,.3);
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1030,1.1,q,{typing:q>1.9&&q<2.3,list:[{a:-1,date:'SAT 12 DEC · 18:30'},{a:.2,me:1,text:'Remind Mum every night at 9 to lock the front door 🔑',time:'18:30'},{a:2.3,me:0,text:"✅ I'll remind Mum · every day · 21:00",time:'18:30'}]});X.restore();
 steps3(1,C((r-.3)/.3),SL);});
// E: Gran taps Accept once, then 21:00: ping, she shuts the door and slides the bolt herself (step 2)
sh(T('s2')-.1,(t,r)=>{if(r<1.35){NOFX=1;kinBg(t,{c1:'#14402a',c2:'#25a35a',words:['ACCEPT','ONCE','✓'],glow:'150,255,190',gy:1000});cam(540,960,lerp(1.08,1.0,eo(r/1.3)),t,.3);
  X.setTransform(1,0,0,1,0,0);acceptPhone3(540,900,1.6,{p:C((r-.45)/.4),name:"Gran's phone"});if(r>.45)tapRipple3(540,1060,C((r-.45)/.4));}
 else{const q=r-1.35;cam(lerp(700,680,eo(q/1.5)),lerp(1100,1040,eo(q/1.5)),lerp(1.2,1.3,eo(q/1.5)),t,.4);hall(t,{shut:C(q/.6),lock:C((q-.8)/.4),night:1});
  GRAN(640,1760,.9,t,{armR:lerp(60,105,C(q/.6)),bendR:-10,armL:40,bendL:-20,mouth:q>1.2?'smile':'o',brow:'up',look:[1,-.3],eyes:q>1.3?'happy':0});
  if(q<.9){X.setTransform(1,0,0,1,0,0);kinWord('21:00 · PING 🔔',540,700,72,q,{col:'#08301a',bg:'#25d366',rot:-3,maxW:690});}}
 steps3(2,C((r-.1)/.3),SL);});
// F: same framing as A: door locked, Gran hands the cake to YOU, kid hops
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/3));cam(lerp(560,540,k),lerp(1270,1240,k),lerp(1.18,1.04,k),t,.4);hall(t,{shut:1,lock:1,night:.5});
 const give=C((r-.6)/1);
 YOU(lerp(380,430,give),1765,.86,t,{armR:lerp(30,75,give),bendR:-60,armL:lerp(30,75,give),bendL:-60,mouth:r>1.6?'grin':'o',eyes:r>2?'happy':0,brow:'up',look:[1,0],holdR:give>=1?CAKE(0):null});
 GRAN(720,1760,.88,t,{flip:1,armR:lerp(75,40,give),bendR:-70,armL:70,bendL:-70,mouth:'grin',blush:1,eyes:'happy',look:[-.8,0],holdR:give<1?CAKE(0):null});
 const hop=r>1.4?Math.abs(Math.sin(t*7))*22:0;KID(210,1775-hop,.7,t,{armR:150,bendR:-20,armL:150,bendL:-20,mouth:'grin',eyes:'happy',brow:'up',look:[1,-.2]});
 if(r<1.9)steps3(3,C((r-.1)/.3),SL);else label3('You, sorted 😌',C((r-1.9)/.3),400);});
// G: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean wide of shot A
sh(1000,(t,r)=>{cam(520,1120,1.0,2,0);hall(2);KID(250,1775,.7,2,{armR:95,armL:30,mouth:'open',brow:'up',eyes:'wide',look:[1,0]});GRAN(560,1760,.9,2,{armR:70,bendR:-70,armL:70,bendL:-70,mouth:'smile',blush:1,brow:'up',look:[1,-.2],holdR:CAKE(1)});});
// STILLS (t>=2000), label-free, pushed down for 4:5 slides
const SD=260;
sh(2000,(t,r)=>{cam(520,1300-SD,1.06,2,0);hall(2);KID(250,1775,.7,2,{armR:95,armL:30,mouth:'open',brow:'up',eyes:'wide',look:[1,0]});GRAN(560,1760,.9,2,{armR:70,bendR:-70,armL:70,bendL:-70,mouth:'smile',blush:1,brow:'up',look:[1,-.2],holdR:CAKE(1)});});
sh(2001,(t,r)=>{cam(680,1040-SD*.6,1.25,2,0);hall(2,{shut:1,lock:1,night:1});GRAN(640,1760,.9,2,{armR:105,bendR:-10,armL:40,bendL:-20,mouth:'smile',brow:'up',look:[1,-.3],eyes:'happy'});});
sh(2002,(t,r)=>{cam(540,1290-SD,1.04,2,0);hall(2,{shut:1,lock:1,night:.5});YOU(430,1765,.86,2,{armR:75,bendR:-60,armL:75,bendL:-60,mouth:'grin',eyes:'happy',brow:'up',look:[1,0],holdR:CAKE(0)});GRAN(720,1760,.88,2,{flip:1,armR:40,bendR:-70,armL:70,bendL:-70,mouth:'grin',blush:1,eyes:'happy',look:[-.8,0]});KID(210,1775,.7,2,{armR:150,bendR:-20,armL:150,bendL:-20,mouth:'grin',eyes:'happy',brow:'up',look:[1,-.2]});});
sh(2003,(t,r)=>{cam(600,1150-SD*.6,1.3,2,0);hall(2,{shut:0,night:.6});GRAN(620,1760,.9,2,{armL:120,bendL:-60,armR:40,bendR:-20,mouth:'grin',blush:1,eyes:'happy',brow:'up',look:[-.6,-.5],holdL:PH});});
