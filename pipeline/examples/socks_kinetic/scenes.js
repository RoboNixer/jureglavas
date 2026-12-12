// 2026-12-12 08:00 REMINDER OF THE DAY — "Mum! Everyone's got gloves... and I've got socks on my hands!"
// look: kinetic type + phone with a look3 cast; NEW snowy Saturday-morning PARK (snowPark3: sledging hill, snowy roofs + spire, firs, bench, snowman) + daytime shopping street
// NEW cast: MIA (pigtails, brown skin, violet puffer, yellow beanie, striped SOCKS on her hands), YOU = MUM (long red hair, green puffer), DAD (curly, beard, orange puffer, navy beanie), 4 park kids in mittens
// craft ladder: sm gloves / sockHands (handWear3), snowball3 (flight + splat), snowPark3
const MIA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'pigtails',hairc:'#2a1a10',col:'#8a5a3c',puffer:'#7b4fd6',beanie:'#ffd23f',lashes:1,sockHands:'#3a6ac8'},o));
const MUM=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'long',hairc:'#b8432a',col:'#f2c9a0',puffer:'#2f7a5a',lashes:1},o));
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'curl',hairc:'#3a2414',beard:1,col:'#e8b48a',puffer:'#d8662a',beanie:'#1f2f4f'},o));
const SL={labels:['You text Memopai 💬','11:00: ping, Dad! ⏰','Warm hands ✅']};
const phoneH=(x,y,s=1)=>{X.save();X.translate(x,y);X.scale(s,s);rr(-34,-62,68,124,14,'#1d1d24',5);rr(-26,-50,52,96,8,'#2fd06e',0);circ(0,-30,9,'#ffffff',0);rr(-18,-12,36,6,3,'#ffffff',0);rr(-18,0,26,6,3,'#ffffff',0);X.restore()};
// park kids in mittens throwing snowballs (midground)
function parkKids(t,o={}){const K=[[170,'#c8323c','#ffd23f','spike','#151515','#f2c9a0'],[350,'#3a6ac8','#ff7a3d','bun','#e2508a','#ffffff'],[760,'#2f7a3a','#d23c3c','mop','#d8662a','#c08457'],[920,'#e0a43a','#7b4fd6','curl',null,'#8d5a3b']];
 K.forEach((k,i)=>{const ph=(t*.8+i*.27)%1,throwA=ph<.25?lerp(40,170,ph/.25):lerp(170,40,C((ph-.25)/.3));const x=k[0]+Math.sin(t*.7+i*2)*25;
  sm(x,1420,.5,{t:t+i,puffer:k[1],gloves:k[2],hair:k[3],hairc:k[4],col:k[5],beanie:i%2?k[2]:null,armR:o.stare?20:throwA,bendR:-30,armL:30,mouth:o.stare?'o':(i%2?'grin':'open'),eyes:o.stare?'wide':'happy',look:o.stare?[(540-x)/400,.2]:[i<2?.6:-.6,-.1],flip:i>=2?1:0});
  if(!o.stare){const q=C((ph-.12)/.5);if(q>0&&q<1){const dir=i<2?1:-1,sx=x+dir*60,ex=x+dir*380;snowball3(lerp(sx,ex,q),1150-Math.sin(q*Math.PI)*200,.45,{trail:[dir,-.5]})}}})}
function parkScene(t,r,o={}){snowPark3(t,{crowd:(tt)=>parkKids(tt,o)});}
// A: the stand-in: Mia waves her sock hands among gloved kids, a snowball splats on her sock; push-in
sh(0,(t,r)=>{const k=eio(C((r-.2)/3.6));cam(lerp(540,575,k),lerp(1150,1210,k),lerp(1.0,1.16,k),t,.5);parkScene(t,r);
 const wave=Math.sin(t*7)*25;
 MUM(290,1760,.78,t,{armR:60,bendR:-70,holdR:(hx,hy)=>mug3(hx,hy-10,.7,{t}),mouth:r>1.5?'o':'smile',brow:r>1.5?'up':null,eyes:r>1.5?'wide':null,look:[.7,-.1]});breath3(300,1030,t,.8,1);
 const hit=C((r-1.1)/.25);
 MIA(660,1780,.9,t,{armR:95+wave*.5,bendR:-20,armL:122-wave*.4,bendL:-12,mouth:r<4?'open':'frown',talk:r<4?t:0,brow:'worried',eyes:'wide',look:[-.7,-.1]});breath3(600,1040,t,.9,-1);
 if(r>.6&&r<1.1){const q=C((r-.6)/.5);snowball3(lerp(980,760,q),lerp(1000,930,q),.6,{trail:[1,-.3]})}
 if(hit>0&&hit<1||r>1.1&&r<1.6){snowball3(770,930,.6,{splat:C((r-1.1)/.5)});SHK=r<1.3?7:0}
 label3('Socks as gloves 🧦',C((r-1.6)/.3),400);});
// B: kinetic week card: 'tomorrow' x5 -> SAT: SOCKS
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#18324f',c2:'#8fc3ea',words:['TOMORROW','🧤','GLOVES','❄️'],glow:'210,235,255',gy:1000});
 cam(540,lerp(990,950,eo(r/4)),lerp(1.06,1.0,eo(r/4)),t,.3,lerp(1,-1,eo(C(r/4))));
 X.setTransform(1,0,0,1,0,0);for(let i=0;i<34;i++){const sx=(rnd(i)*1080+t*20)%1080,sy=(rnd(i+3)*1920+t*(40+rnd(i)*40))%1920;X.globalAlpha=.5+.4*Math.sin(t*4+i);circ(sx,sy,2+rnd(i+1)*4,'#ffffff',0)}X.globalAlpha=1;
 const D=['MON','TUE','WED','THU','FRI'];D.forEach((d,i)=>kinWord(d+': "tomorrow" 🧤',540,560+i*120,60,r-.15-i*.32,{col:'#fff',bg:i%2?'#2b4a72':'#151515',rot:i%2?2:-2,maxW:640}));
 if(r>2.1){kinWord('SAT: SOCKS 🧦',540,1300,104,r-2.1,{col:'#151515',bg:'#ffd23f',rot:-4,maxW:700});SHK=(r<2.35)?7:0}});
// C: the chat (step 1)
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#1c3d36',c2:'#f0b27a',words:['11:00','DAD','WHATSAPP','🧤'],glow:'255,220,160',gy:1000});
 cam(540,lerp(1000,960,eo(r/3)),lerp(1.04,1.0,eo(r/3)),t,.3);const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1010,1.12,q,{typing:q>1.7&&q<2.2,list:[{a:-1,date:'SAT 12 DEC · 08:05'},{a:.1,me:1,text:'At 11, remind Dad: buy Mia gloves in town 🧤',time:'08:05'},{a:2.2,me:0,text:"✅ Got it! I'll remind Dad · today 11:00 🧤",time:'08:05'}]});X.restore();
 steps3(1,C((r-.3)/.3),SL);});
// D: town street: Dad taps Accept, strolls (tracking), 11:00 ping outside the hats & gloves shop
sh(T('p1')-.1,(t,r)=>{const w=C((r-.9)/2.2),dx=lerp(330,470,eio(w));cam(lerp(430,560,eio(C(r/4.6))),lerp(1160,1190,eio(C(r/4.6))),lerp(1.2,1.06,eio(C(r/4.6))),t,.4);
 const _pb=pblur;pblur=(px,fn)=>fn();xmasStreet3(t,{lit:[1,1,1,1],walker:0,day:1});pblur=_pb;
 cornerShop3(760,1500,.95,{t,sign:'HATS & GLOVES'});
 psnow(t,.4,40);
 const ping=r>3.0;
 DAD(dx,1770,.84,t,{walk:w>0&&w<1?t:null,armR:60,bendR:-70,holdR:(hx,hy)=>phoneH(hx,hy-40,.9),mouth:ping?'o':'smile',brow:ping?'up':null,eyes:ping?'wide':null,look:ping?[.8,-.2]:[.3,-.4],flip:0});
 if(r<1.0)acceptPhone3(560,1000,.9,{p:C((r-.3)/.3),name:'Dad',what:'🧤 Reminders from Mum'});
 const n1=C((r-2.9)/.3);notif(338,n1,'Memopai',"⏰ 11:00 · Buy Mia gloves 🧤 (from Mum)");
 if(r>1.0&&r<2.9)steps3(2,C((r-1.0)/.3),SL);});
// E: same park framing as A: Mia in red mittens catches a snowball, socks on her feet, Dad + Mum cheer
sh(T('p2')-.1,(t,r)=>{const k=eio(C(r/3));cam(lerp(620,560,k),lerp(1240,1180,k),lerp(1.25,1.02,k),t,.5);parkScene(t,r);
 const cat=r>1.0;
 MUM(250,1760,.78,t,{armR:60,bendR:-70,holdR:(hx,hy)=>mug3(hx,hy-10,.7,{t}),mouth:'grin',eyes:'happy',look:[.7,-.1]});
 DAD(400,1770,.7,t,{armR:150+Math.sin(t*6)*15,bendR:-30,armL:30,mouth:'grin',eyes:'happy',look:[.6,-.2]});
 if(r<1.0){const q=C(r/1.0);snowball3(lerp(980,850,q),lerp(1000,1060,q),.6,{trail:[1,0]})}
 MIA(700,1780-(cat?Math.abs(Math.sin(t*6))*20*C((r-1)/.3):0),.9,t,{sockHands:0,gloves:'#d23c3c',armR:cat?120:100,bendR:-40,armL:cat?100+Math.sin(t*6)*20:100,bendL:-20,
  holdR:(hx,hy)=>{if(cat)snowball3(hx,hy-40,.6)},mouth:'grin',eyes:cat?'happy':'wide',brow:'up',blush:1,look:[.5,-.3]});
 X.setTransform(1,0,0,1,0,0);kinWord('WARM HANDS ✅',540,1290,84,r-1.4,{col:'#4a1e00',bg:'#ffd23f',rot:-3,maxW:690});
 steps3(3,C((r-.2)/.3),SL);});
// F: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean park wide with Mia showing the sock hands
sh(1000,(t,r)=>{cam(580,1190,1.1,1.3,0);parkScene(1.3,2);MUM(260,1760,.78,1.3,{armR:60,bendR:-70,holdR:(hx,hy)=>mug3(hx,hy-10,.7,{t:1.3}),mouth:'o',brow:'up',eyes:'wide',look:[.7,-.1]});MIA(640,1780,.9,1.3,{armR:95,bendR:-20,armL:122,bendL:-12,mouth:'open',brow:'worried',eyes:'wide',look:[-.7,-.1]});});
// STILLS (t>=2000), label-free
sh(2000,(t,r)=>{cam(600,1230,1.25,1.3,0);parkScene(1.3,2);MUM(260,1760,.78,1.3,{armR:60,bendR:-70,holdR:(hx,hy)=>mug3(hx,hy-10,.7,{t:1.3}),mouth:'o',brow:'up',eyes:'wide',look:[.7,-.1]});MIA(640,1780,.9,1.3,{armR:95,bendR:-20,armL:122,bendL:-12,mouth:'open',brow:'worried',eyes:'wide',look:[-.7,-.1]});});
sh(2001,(t,r)=>{cam(560,1180,1.02,2,0);parkScene(2,2);MUM(250,1760,.78,2,{armR:60,bendR:-70,holdR:(hx,hy)=>mug3(hx,hy-10,.7,{t:2}),mouth:'grin',eyes:'happy',look:[.7,-.1]});DAD(400,1770,.7,2,{armR:150,bendR:-30,armL:30,mouth:'grin',eyes:'happy',look:[.6,-.2]});MIA(700,1780,.9,2,{sockHands:0,gloves:'#d23c3c',armR:120,bendR:-40,armL:100,bendL:-20,holdR:(hx,hy)=>snowball3(hx,hy-40,.6),mouth:'grin',eyes:'happy',brow:'up',blush:1,look:[.5,-.3]});});
sh(2002,(t,r)=>{cam(500,1190,1.1,2,0);const _pb=pblur;pblur=(px,fn)=>fn();xmasStreet3(2,{lit:[1,1,1,1],walker:0,day:1});pblur=_pb;cornerShop3(760,1500,.95,{t:2,sign:'HATS & GLOVES'});DAD(450,1770,.84,2,{armR:60,bendR:-70,holdR:(hx,hy)=>phoneH(hx,hy-40,.9),mouth:'o',brow:'up',eyes:'wide',look:[.8,-.2]});});
sh(2003,(t,r)=>{cam(660,1100,1.8,1.3,0);parkScene(1.3,2);MIA(640,1780,.9,1.3,{armR:95,bendR:-20,armL:122,bendL:-12,mouth:'open',brow:'worried',eyes:'wide',look:[-.7,-.1]});});
