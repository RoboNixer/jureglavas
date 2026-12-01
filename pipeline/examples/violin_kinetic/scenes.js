// 2026-12-01 22:00 REMINDER FOR TOMORROW — "'Dad! Everyone brought their violin... I brought a hairbrush!' (Wednesday is music day.)"
// look: kinetic type + phone with a look3 cast; NEW school MUSIC ROOM set (winter window, staff-line banner, xylophone, drum, stands),
//       warm honey/plum mood (after the 20:00 pink-morning 3D town); NEW cast: bald dad + ginger beard, girl MIA in pigtails
// craft ladder: musicRoom3(), violin3() (with moving bow), hairbrush3(), violinCase3() (name tag) in look3.js
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bald',beard:1,beardc:'rgba(200,100,40,.95)',col:'#f3c6a8',jumper:'#1f8a7a'},o));
const MIA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'pigtails',hairc:'#2a1a12',col:'#c68a5c',jumper:'#ff5c8a',lashes:1},o));
const KA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'afro',hairc:'#1d1410',col:'#6b4430',jumper:'#ffc531'},o));
const KB=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bob',hairc:'#f1d27a',col:'#f6d3b8',jumper:'#4dabf7',lashes:1},o));
// a kid playing: violin under the chin in holdL, bow arm sawing
function player(F,x,y,s,t,ph,o={}){const b=Math.sin(t*5+ph);
 F(x,y,s,t,Object.assign({armL:120,bendL:-95,armR:70+b*18,bendR:-60,eyes:'closed',mouth:'smile',tilt:-6,
  holdL:(hx,hy)=>violin3(hx+18,hy-6,.42,{rot:-1.15,bow:b,t})},o));}
function room(t,o={}){musicRoom3(t,{clock:[9,0]});
 player(KA,300,1700,.68,t,0);player(KB,780,1700,.68,t,1.7);
 if(o.real){player(MIA,540,1780,.84,t,.8,{eyes:'happy',mouth:'grin'});}
 else{const r=o.r||0;MIA(540,1780,.84,t,{armL:120,bendL:-95,armR:lerp(40,80,(Math.sin(t*3)+1)/2),bendR:-50,mouth:r<3.6?'open':'frown',talk:r<3.6?t:0,brow:'worried',sweat:1,look:[-.4,-.1],tilt:-4,
   holdL:(hx,hy)=>hairbrush3(hx+14,hy-10,.62,{rot:-1.25})});}}
// A: tight on the pink hairbrush, pull back to reveal the row of real violins
sh(0,(t,r)=>{const k=eio(C(r/2.6));cam(lerp(560,540,k),lerp(1040,1220,k),lerp(2.1,1.24,k),t,.5);
 room(t,{r});label3('Your kid, TOMORROW 09:00 🎻',C((r-.3)/.3),400);});
// B: plum/gold kinetic world: the date, the case slides in, STILL AT HOME stamp
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#3b1f5a',c2:'#f2a33a',words:['WEDNESDAY','09:00','MUSIC DAY','🎻'],glow:'255,200,120',gy:1000});
 cam(540,lerp(980,940,eo(r/3.2)),lerp(1.06,1.0,eo(r/3.2)),t,.3,lerp(-1,1,eo(C(r/3.2))));
 kinDate(540,620,1.0,r,{wd:'WEDNESDAY',d:'2',m:'DECEMBER'});
 const ent=eo(C((r-.8)/.5));if(ent>0)violinCase3(lerp(1300,540,ent),1190,.58,{name:'MIA',rot:lerp(.5,-.05,ent),t});
 X.setTransform(1,0,0,1,0,0);kinWord('STILL AT HOME 🏠',540,1300,80,r-1.7,{col:'#fff',bg:'#e2483d',rot:-5,maxW:680});
 SHK=(r>1.7&&r<1.95)?8:0;});
// C: tonight, hallway by the front door: smug bubble... then LAST WEDNESDAY: they sprint right past the case
sh(T('j1')-.1,(t,r)=>{const ch=r>1.5,q=r-1.5;cam(lerp(560,520,eo(r/3)),lerp(1080,1040,eo(r/3)),lerp(1.05,ch?1.2:1.12,eo(r/3)),t,ch?1.4:.4,ch?Math.sin(t*9)*1.2:0);
 frontDoor3(t,{dusk:ch?0:1,lights:ch?0:1});
 violinCase3(420,1610,.8,{name:'MIA',rot:-.12,t});
 if(!ch){DAD(640,1800,.95,t,{armR:60,bendR:-70,holdR:(hx,hy)=>mug3(hx,hy-10,.7),mouth:'smirk',lid:.3,brow:'smug',look:[-.4,-.2],pj:'#6a5acd',jumper:null});
  const bk=eo(C((r-.2)/.5));if(bk>0){X.save();X.translate(560,620);X.scale(bk,bk);for(const[cx,cy,rad]of[[60,140,24],[110,90,38]])circ(cx,cy,rad,'#fff',7);rr(-290,-110,580,170,85,'#fff',8);txt("I'll see it on the way out 👍",0,-25,36,'#151515',0,'900 ');X.restore()}}
 else{const run=eio(C(q/1.2));
  DAD(lerp(1150,-150,run),1800,.95,t,{walk:t*2.2,armL:150,bendL:-40,armR:40,mouth:'o',eyes:'wide',brow:'worried',sweat:1,flip:1,holdL:(hx,hy)=>keys3?keys3(hx,hy,.6):0});
  MIA(lerp(1350,50,run),1800,.72,t,{walk:t*2.4,mouth:'open',brow:'worried',flip:1});
  X.save();X.setTransform(1,0,0,1,0,0);X.fillStyle='rgba(255,60,40,.07)';X.fillRect(0,0,1080,1920);X.restore();
  label3('Last Wednesday, 08:10 🏃',C(q/.25),400);
  X.setTransform(1,0,0,1,0,0);kinWord('WALKED RIGHT PAST 🙃',540,1240,84,q-.5,{col:'#fff',bg:'#151515',rot:-4,maxW:690});}});
// D: the chat (step 1): one message tonight, every Wednesday
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#2a1846',c2:'#1f8a7a',words:['EVERY WEDNESDAY','07:30','ONE MESSAGE','WHATSAPP'],glow:'140,255,210',gy:1000});
 cam(540,lerp(1000,960,eo(r/3)),lerp(1.04,1.0,eo(r/3)),t,.3);
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1010,1.12,q,{typing:q>2.6&&q<3.1,list:[{a:-1,date:'TUE 1 DEC · 21:58'},{a:.2,me:1,text:"Every Wednesday at 7:30, remind me: violin in Mia's bag 🎻",time:'21:58'},{a:3.1,me:0,text:'✅ Got it! Every Wednesday · 07:30 🎻',time:'21:58'}]});X.restore();
 steps3(1,C((r-.3)/.3));});
// E: 07:30 morning hallway (step 2): ping, dad grabs the case, hands it to Mia (one shoe still in her hand)
sh(T('p1')-.1,(t,r)=>{cam(lerp(520,560,eio(C(r/3.2))),lerp(1060,1010,eo(r/3.2)),lerp(1.0,1.14,eio(C(r/3.2))),t,.5);
 frontDoor3(t,{dusk:0});
 const g=eio(C((r-1.0)/.7)),cx=lerp(420,560,g),cy=lerp(1610,1300,g);
 if(g<1)violinCase3(cx,cy,.8,{name:'MIA',rot:lerp(-.12,.3,g),t,glow:C((r-.3)/.4)*(1-g)});
 DAD(470,1800,.95,t,{armR:lerp(30,95,g),bendR:-30,armL:20,mouth:r>1.7?'grin':'o',eyes:r>1.7?'happy':null,brow:'up',look:[.4,-.1]});
 MIA(760,1800,.78,t,{flip:1,armR:110,bendR:-40,holdR:(hx,hy)=>rr(hx-50,hy-20,100,40,18,'#151515',0),armL:lerp(20,100,g),mouth:r>1.7?'grin':'smile',brow:'up'});
 if(g>=1)violinCase3(640,1360,.62,{name:'MIA',rot:.25,t});
 if(r>1.7)sparkles(600,1100,C((r-1.7)/1),12,260,'#ffd23f');
 notif(338,C(r/.3)*(1-C((r-1.3)/.3)),'Memopai',"⏰ 07:30 · Violin in Mia's bag 🎻");
 if(r>1.4)steps3(2,C((r-1.4)/.3),{labels:['You text Memopai 💬','It pings at 07:30 ⏰','Done ✅']});});
// F: 09:00, same framing as A: Mia plays the real violin, golden notes fly
sh(T('p2')-.1,(t,r)=>{const k=eio(C(r/3.4));cam(540,lerp(1220,1180,k),lerp(1.24,1.34,k),t,.5);
 room(t,{real:1});
 for(let i=0;i<5;i++){const a=C((r-.3-i*.35)/1.6);if(a>0&&a<1)note3(540+Math.sin(i*2.1+a*3)*220,lerp(1000,420,a),.7,{a:1-a,rot:Math.sin(a*6)*.3})}
 X.setTransform(1,0,0,1,0,0);kinWord('EVERY WEDNESDAY ✅',540,1260,84,r-1.5,{col:'#08301a',bg:'#25d366',rot:-3,maxW:690});
 steps3(3,C((r-.2)/.3),{labels:['You text Memopai 💬','It pings at 07:30 ⏰','Done ✅']});});
// G: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean copy of shot A, wide, a bit lower so cover lines (y 440..800) sit above the faces
sh(1000,(t,r)=>{cam(540,1130,1.18,2,0);room(2,{r:1});});
