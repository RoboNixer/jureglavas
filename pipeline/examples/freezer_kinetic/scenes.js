// 2026-12-04 08:00 REMINDER OF THE DAY — "'Dad! Your cola exploded in the freezer!'"
// look: kinetic type + phone with a look3 cast; NEW GARAGE set (cool freezer-cyan + tungsten amber, dusk snowy street through the open door)
// NEW cast: YOU = dad (ginger quiff + beard, pale skin, mustard puffer), LEA (braids with yellow beads, deep-brown skin, teal jumper). craft ladder: garage3/chestFreezer3/colaBottle3/pizzaBox3
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'quiff',hairc:'#c4622d',beard:1,beardc:'#c4622d',col:'#f3cfb0',puffer:'#d9a23b'},o));
const LEA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'braids',hairc:'#1d120c',beadc:'#ffcf3f',col:'#8a5a3b',jumper:'#2fb5a8',lashes:1},o));
const SL=['Voice-note Memopai 🎤','18:40: Lea gets a ping ⏰','Ice cold, not frozen ✅'];
function guests(t,k){if(k<=0)return;for(const[gx,c,h]of[[240,'#e2508a','bun'],[330,'#3f7fbf','curl'],[430,'#7b4fc9','bob']]){const j=Math.abs(Math.sin(t*5+gx))*14*k;sm(gx,1470-j,.36,{t,hair:h,hairc:'#3a2a1a',jumper:c,armL:150,armR:160,mouth:'grin',eyes:'happy',noshadow:1})}}
// A / F: garage, freezer open + fog, Lea holds the bottle up, dad arrives with pizza
function garA(t,r,o={}){const ok=o.ok;garage3(t,{flick:1});
 if(ok)guests(t,o.gk??1);
 chestFreezer3(600,1650,.92,{t,open:1,fog:ok?.4:1.3});
 LEA(370,1790-(o.jump||0),.8,t,{armR:150,bendR:-15,armL:ok?150:30,mouth:ok?'grin':(r<2?'open':'o'),talk:(!ok&&r<2)?t:0,eyes:ok?'happy':'wide',brow:ok?'up':'worried',look:[.5,-.5],
  holdR:(hx,hy)=>colaBottle3(hx,hy-40,.95,ok?{cold:1,t}:{frozen:1,erupt:1,t,rot:Math.sin(t*4)*.05})});
 DAD(735,1790,.86,t,{flip:1,armR:80,bendR:-50,armL:80,bendL:-50,mouth:ok?'grin':'wavy',eyes:ok?'happy':'wide',brow:ok?'up':'worried',sweat:ok?0:1,look:[-.6,-.3],
  holdR:(hx,hy)=>pizzaBox3(hx+20,hy-30,.62,{n:2})});}
sh(0,(t,r)=>{const k=eio(C((r-.4)/1.7));cam(lerp(420,545,k),lerp(1000,1170,k),lerp(1.6,1.12,k),t,.5);
 garA(t,r);label3('Friday, 18:50 🍕',C((r-.3)/.3),400);});
// B: kinetic: the date, the bottle drops into a mini freezer, lid shuts, GUESTS 19:00
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#0f2440',c2:'#1f8fb0',words:['FRIDAY','GUESTS 19:00','🍕','🥤'],glow:'150,230,255',gy:1000});
 cam(540,lerp(990,950,eo(r/4)),lerp(1.06,1.0,eo(r/4)),t,.3,lerp(-1,1,eo(C(r/4))));
 kinDate(540,540,.85,r,{wd:'FRIDAY',d:'4',m:'DECEMBER'});
 const lid=C((r-1.6)/.4);chestFreezer3(540,1250,.6,{t,open:1-lid,fog:1-lid});
 const dr=eo(C((r-.7)/.7));if(r<1.75)colaBottle3(540,lerp(800,1010,dr),.6,{rot:dr*.3});
 if(r>2.2){X.setTransform(1,0,0,1,0,0);kinWord('GUESTS 19:00 🍕',540,1340,84,r-2.2,{col:'#fff',bg:'#151515',rot:-4,maxW:690});}
 SHK=(r>2.2&&r<2.4)?6:0;});
// C: top-down INSIDE the freezer: frost, peas, ice; clock 18:20 -> 20:20; the bottle freezes, bulges, ERUPTS
sh(T('j1')-.1,(t,r)=>{const k=eio(C(r/2.6));cam(540,lerp(1000,960,k),lerp(1.0,1.18,k),t,.3,lerp(2,-2,k));
 let g=X.createRadialGradient(540,960,100,540,960,900);g.addColorStop(0,'#2a7fa0');g.addColorStop(1,'#08202e');X.fillStyle=g;X.fillRect(-300,-300,1700,2500);
 for(let i=0;i<60;i++){X.save();X.globalAlpha=.25;line([[rnd(i)*1080,rnd(i+1)*1920],[rnd(i)*1080+30,rnd(i+1)*1920+18]],3,'#dff6ff');X.restore()}
 rr(170,1250,230,140,30,'#5fb84a',6);txt('PEAS',285,1320,40,'#fff',0);rr(700,560,220,150,30,'#ff9a6a',6);txt('🍦',810,635,64,'#000',0);
 for(let i=0;i<8;i++){X.save();X.translate(200+rnd(i+20)*700,600+rnd(i+30)*900);X.rotate(rnd(i)*3);rr(-30,-30,60,60,10,'rgba(230,248,255,.75)',4);X.restore()}
 const fz=C((r-.3)/1.0),er=C((r-1.1)/.6);colaBottle3(540,1000,1.5,{frozen:fz,erupt:er,t,rot:.15});
 if(er>0&&er<1)sparkles(540,700,er,14,240,'#e9f6ff');
 X.setTransform(1,0,0,1,0,0);const hh=18+Math.floor(C(r/1.6)*2),mm=Math.floor(C(r/1.6)*120)%60;rr(330,330,420,120,60,'#151515',0);txt(`🕒 ${hh}:${String(20+mm>59?(20+mm-60):(20+mm)).padStart(2,'0')}`,540,392,62,'#fff',0);
 if(r>1.7)kinWord('MODERN ART 🧊',540,1450,84,r-1.7,{col:'#fff',bg:'#7a4a2a',rot:-3,maxW:690});
 SHK=(r>1.1&&r<1.5)?9:0;});
// D: on the way out: dad at the garage with keys, holds the mic (voice note), then the chat (step 1)
sh(T('s1')-.1,(t,r)=>{if(r<1.8){const w=eio(C(r/1.8));cam(lerp(620,560,w),lerp(1180,1120,w),lerp(1.2,1.32,w),t,.4);garage3(t,{flick:1});chestFreezer3(640,1650,.92,{t,open:0});
  DAD(lerp(820,600,w),1790,.86,t,{flip:1,walk:t*2,armR:150,bendR:-120,armL:40,mouth:'open',talk:t,brow:'up',look:[-.2,-.4],
   holdR:(hx,hy)=>{rr(hx-24,hy-46,48,92,10,'#1b1b1f',4);rr(hx-18,hy-38,36,72,6,'#25d366',0)},holdL:(hx,hy)=>{circ(hx,hy+20,12,null,5);rr(hx-6,hy+30,12,40,4,'#c9b04a',3)}});
  voiceRec3(470,1330,.9,t,{sec:r*2+1,live:1});label3('Hands full? Talk 🎤',C((r-.2)/.3),400);}
 else{const q=r-1.8;NOFX=1;kinBg(t,{c1:'#0f2440',c2:'#1f8a7a',words:['VOICE NOTE','18:40','REMIND LEA','WHATSAPP'],glow:'140,255,210',gy:1000});
  cam(540,lerp(1000,960,eo(q/3)),lerp(1.04,1.0,eo(q/3)),t,.3);
  const k=eo(C(q/.4));X.save();X.translate(0,(1-k)*900);
  phoneUI(540,1010,1.12,q+.2,{list:[{a:-1,date:'FRI 4 DEC · 18:20'},{a:.2,me:1,voice:1,dur:'0:05',time:'18:20'},{a:.7,me:1,text:'"In 20 minutes, remind Lea: drinks out of the freezer 🥤"',time:'18:20'},{a:1.6,me:0,text:"✅ Got it! Lea · today 18:40 🥤",time:'18:20'}]});X.restore();}
 steps3(1,C((r-.3)/.3),{labels:SL});});
// E: Lea taps Accept (once), then 18:40 the ping lands on HER phone; she opens the freezer and lifts the bottles out (step 2)
sh(T('p1')-.1,(t,r)=>{const w=eio(C(r/3.4));cam(lerp(480,560,w),lerp(1080,1160,w),lerp(1.42,1.16,w),t,.4);
 garage3(t,{flick:0});const op=C((r-2.0)/.5);chestFreezer3(640,1650,.92,{t,open:op,fog:op});
 const lift=C((r-2.6)/.6);
 LEA(420,1790,.8,t,{armL:r<2.2?70:lerp(70,120,lift),bendL:r<2.2?-90:-30,armR:r<2.2?60:lerp(80,150,lift),bendR:r<2.2?-60:-20,mouth:r>1.4?'grin':'smile',eyes:r>2.8?'happy':null,brow:'up',look:r<2.2?[.1,.4]:[.7,.1],
  holdL:(hx,hy)=>{if(r<2.2)acceptPhone3(hx+60,hy-170,.8,{p:C((r-.8)/.3),name:'Lea',what:'🥤 Drinks out'})},
  holdR:(hx,hy)=>{if(r>2.6)colaBottle3(hx,hy-40,.9,{cold:1,t})}});
 if(r<1.4)label3('Lea, once: Accept ✅',C((r-.2)/.3),400);
 notif(338,C((r-1.5)/.3)*(1-C((r-3.1)/.3)),'Memopai','⏰ 18:40 · From Dad: drinks out of the freezer 🥤');
 if(r>1.5)steps3(2,C((r-1.5)/.3),{labels:SL});});
// F: same framing as A: cold bottle, guests at the door (step 3)
sh(T('p2')-.1,(t,r)=>{const k=eio(C(r/2.2));cam(lerp(420,545,k),lerp(1000,1170,k),lerp(1.6,1.12,k),t,.5);
 const j=Math.abs(Math.sin(t*6))*C((r-.9)/.3)*50;garA(t,r,{ok:1,jump:j,gk:C((r-.4)/.5)});
 X.setTransform(1,0,0,1,0,0);if(r>1.2)kinWord('ICE COLD ✅',540,1300,84,r-1.2,{col:'#08301a',bg:'#25d366',rot:-3,maxW:690});
 steps3(3,C((r-.2)/.3),{labels:SL});});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean copy of shot A
sh(1000,(t,r)=>{cam(560,830,1.0,2,0);garA(2,3);});
// STILLS (t>=2000) label-free, for Stories
sh(2000,(t,r)=>{cam(470,960,1.6,2,0);garA(2,3);});
sh(2001,(t,r)=>{cam(540,1150,1.15,2,0);garA(2,3,{ok:1,gk:1});});
sh(2002,(t,r)=>{cam(560,1160,1.16,2,0);garage3(2,{});chestFreezer3(640,1650,.92,{t:2,open:1,fog:1});LEA(420,1790,.8,2,{armR:150,bendR:-20,armL:70,bendL:-90,mouth:'grin',eyes:'happy',brow:'up',holdR:(hx,hy)=>colaBottle3(hx,hy-40,.9,{cold:1,t:2})});notif(338,1,'Memopai','⏰ 18:40 · From Dad: drinks out of the freezer 🥤');});
sh(2003,(t,r)=>{cam(540,1000,1.15,2,0,-2);let g=X.createRadialGradient(540,960,100,540,960,900);g.addColorStop(0,'#2a7fa0');g.addColorStop(1,'#08202e');X.fillStyle=g;X.fillRect(-300,-300,1700,2500);colaBottle3(540,1050,1.5,{frozen:1,erupt:1,t:2,rot:.15});});
