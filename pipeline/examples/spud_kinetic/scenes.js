// 2026-12-06 22:00 REMINDER FOR TOMORROW (Sunday 'Set up your week') — "'Dad! Everyone brought a toy for show and tell... and I brought a potato?!'"
// look: kinetic type + phone with a look3 cast; sunny SHOW & TELL classroom (classroom3 warm + bunting + showRug3) — after the 20:00 snowy-dusk 3D town;
// mood = butter yellow + cobalt + potato brown
// craft ladder: spud3() potato with a marker face + googly eyes, googlyFall3(), toyRocket3(), teddy3(), robotToy3(), fruitBowl3(), showRug3()
const NIA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'curl',hairc:'#1d1410',col:'#8d5a3b',lashes:1,overalls:'#ffd23f',tee:'#ffffff'},o));
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'spiky',hairc:'#2b2b2b',col:'#e8b896',jumper:'#3a6ea5',beard:1},o));
const K1=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'afro',hairc:'#1d1410',col:'#6b4430',tee:'#5ad1ff'},o));
const K2=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bob',hairc:'#f1d27a',col:'#f6d3b8',tee:'#ff8fc8',lashes:1},o));
const K3=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'spiky',hairc:'#8a4a22',col:'#f0c8a0',tee:'#7bc86c'},o));
const PH=(hx,hy)=>{rr(hx-30,hy-110,60,104,12,'#151515',0);rr(hx-24,hy-102,48,88,8,'#25d366',0);glow(hx,hy-60,120,'130,240,160',.5)};
function room(t,cx,cy,z,rot){cam(cx,cy,z,t,.4,rot||0);classroom3(t,{clock:[9,0],warm:1,bunting:1,board:['SHOW & TELL ⭐','Monday']});showRug3(540,1600,1.0,{t});}
function kids(t,o={}){const j=Math.sin(t*3),ch=o.cheer,lg=o.laugh;
 K1(250,1560,.56,t,{armR:ch?160+Math.sin(t*9)*15:70+j*8,bendR:ch?-10:-60,armL:ch?-160:-20,mouth:ch||lg?'grin':'smile',eyes:ch||lg?'happy':null,look:[.5,0],tilt:lg?Math.sin(t*14)*4:0,
  holdR:(hx,hy)=>teddy3(hx,hy-40,.45,{rot:.1})});
 K2(830,1560,.56,t,{flip:1,armR:ch?160:70-j*8,bendR:ch?-10:-60,armL:ch?-160+Math.sin(t*9)*15:-20,mouth:ch||lg?'grin':'o',eyes:ch||lg?'happy':null,look:[-.5,0],tilt:lg?Math.sin(t*13)*4:0,
  holdR:(hx,hy)=>robotToy3(hx,hy+40,.42,{t})});
 K3(700,1450,.4,t,{flip:1,armR:ch?150:30,armL:ch?-150:-30,mouth:ch||lg?'grin':'smile',eyes:ch||lg?'happy':null,hop:0});}
// A: tight on the potato with the face, pull back to the classroom; one googly eye falls off (BOING), kids laugh
sh(0,(t,r)=>{const k=eio(C(r/2.6));room(t,lerp(640,540,k),lerp(1020,1150,k),lerp(1.75,1.16,k));
 kids(t,{laugh:r>2.6});
 const up=eo(C(r/.5));
 NIA(500,1790,.86,t,{armL:40,bendL:-20,armR:lerp(90,140,up),bendR:-20,mouth:r<3.9?'open':'frown',talk:r<3.9?t:0,brow:'worried',sweat:1,look:[-.2,-.2],
  holdR:(hx,hy)=>{spud3(hx+20,hy-90,.95,{t,eyes:r<2.4?2:1,rot:Math.sin(t*4)*.06+(r>2.4&&r<2.7?.15:0)});googlyFall3(hx+52,hy-109,(r-2.4)/.8,t)}});
 if(r>2.55&&r<3.1){X.setTransform(1,0,0,1,0,0);kinWord('BOING! 👀',540,900,96,(r-2.55)*3,{col:'#151515',bg:'#ffd23f',rot:-6,maxW:600})}
 SHK=(r>2.55&&r<2.75)?7:0;
 label3('Your kid, LAST MONDAY 🥔',C((r-.3)/.3),400);});
// B: cobalt kinetic world: EVERY MONDAY, the 8:52 stamp, the potato tumbles in
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#1f3d8a',c2:'#c8955a',words:['MONDAY','SHOW & TELL','8:52','🥔'],glow:'255,210,63',gy:1000});
 cam(540,lerp(980,940,eo(r/4)),lerp(1.06,1.0,eo(r/4)),t,.3,lerp(-1,1,eo(C(r/4))));
 X.setTransform(1,0,0,1,0,0);kinWord('SHOW & TELL 🧸',540,430,66,r,{col:'#151515',bg:'#ffd23f',rot:-3,maxW:680});
 kinWord('EVERY MONDAY',540,600,74,r-.5,{col:'#fff',bg:'#1f3d8a',rot:3,maxW:680});
 const ent=eo(C((r-1.4)/.6));if(ent>0){spud3(540,lerp(-200,1080,ent),lerp(.6,1.5,ent),{t,face:0,eyes:0,rot:(1-ent)*6})}
 X.setTransform(1,0,0,1,0,0);kinWord('YOU REMEMBER: 8:52 😱',540,1420,70,r-2.0,{col:'#fff',bg:'#e8584a',rot:-4,maxW:690});
 SHK=(r>2.0&&r<2.2)?6:0;});
// C: LAST MONDAY 08:52 kitchen: dad draws a face on a potato, the googly eyes go on; Nia stares
sh(T('j1')-.1,(t,r)=>{cam(lerp(560,520,eo(r/2.6)),lerp(1110,1080,eo(r/2.6)),lerp(1.08,1.2,eo(r/2.6)),t,1.0,Math.sin(t*7)*.5);
 kitchenIn3(t,{clock:[8,52]});
 const dr=C(r/1.4);
 DAD(420,1800,.95,t,{armL:110,bendL:-70,armR:lerp(80,100,Math.abs(Math.sin(t*16))),bendR:-70,mouth:'o',eyes:'wide',brow:'worried',sweat:1,look:[.3,-.2],
  holdL:(hx,hy)=>spud3(hx+30,hy-50,.8,{t,face:dr,eyes:r>1.5?2:0}),
  holdR:(hx,hy)=>{X.save();X.translate(hx,hy);X.rotate(-.7);rr(-9,-80,18,90,6,'#151515',0);rr(-6,-76,12,60,4,'#e8584a',0);X.restore()}});
 NIA(790,1800,.74,t,{flip:1,armL:-30,armR:40,mouth:r>1.2?'flat':'o',brow:r>1.2?'angry':'up',lid:r>1.2?.35:0,look:[-.5,0],overalls:'#ffd23f'});
 label3('Last Monday, 08:52 😩',C((r-.2)/.3),400);
 X.setTransform(1,0,0,1,0,0);kinWord('NEW TOY! 🥔',540,1290,84,r-1.5,{col:'#fff',bg:'#c8955a',rot:-4,maxW:680});});
// D: tonight (Sunday) 21:58 lounge: dad on the sofa, then the chat slides up (step 1)
sh(T('s1')-.1,(t,r)=>{const ph=r>1.7;
 if(!ph){cam(lerp(560,520,eo(r/1.7)),lerp(1150,1100,eo(r/1.7)),lerp(1.04,1.16,eo(r/1.7)),t,.5);lounge3(t,{night:1,lampOn:1,tree:1});
  DAD(560,1800,.9,t,{armR:110,bendR:-80,armL:-20,mouth:r>.9?'smile':'o',brow:'up',look:[.3,-.3],holdR:PH});
  label3('You, tonight 21:58 🌙',C(r/.3),400);}
 else{const q=r-1.7;NOFX=1;kinBg(t,{c1:'#1f3d8a',c2:'#2a9d8f',words:['EVERY MONDAY','07:30','ONE MESSAGE','NO APP'],glow:'140,255,210',gy:1000});
  cam(540,lerp(1000,960,eo(q/3)),lerp(1.04,1.0,eo(q/3)),t,.3);
  const k=eo(C(q/.5));X.save();X.translate(0,(1-k)*900);
  phoneUI(540,1010,1.12,q,{typing:q>2.2&&q<2.7,list:[{a:-1,date:'SUN 6 DEC · 21:58'},{a:.2,me:1,text:"Every Monday at 7:30, remind me: Nia's show-and-tell toy 🚀",time:'21:58'},{a:2.7,me:0,text:"✅ Got it! Every Monday · 7:30 🔁🚀",time:'21:58'}]});X.restore();
  steps3(1,C((q-.3)/.3));}});
// E: MON 07:30 kitchen: ping, Nia runs in with her rocket, into the bag by the door (step 2)
sh(T('p1')-.1,(t,r)=>{cam(lerp(520,560,eio(C(r/3.8))),lerp(1100,1060,eo(r/3.8)),lerp(1.02,1.14,eio(C(r/3.8))),t,.5);
 kitchenIn3(t,{clock:[7,30]});
 schoolbag3(720,1790,.42,{open:1,col:'#e8584a'});
 const w=eo(C((r-.9)/1.0)),dn=eio(C((r-1.9)/.6));
 DAD(330,1800,.9,t,{armR:120,bendR:-80,armL:20,mouth:r>2.4?'grin':'smile',eyes:r>2.4?'happy':null,brow:'up',look:[.4,-.2],holdR:PH});
 NIA(lerp(380,610,w),1800,.74,t,{walk:w>0&&w<1?t*2:0,armR:lerp(150,60,dn),bendR:-20,armL:-30,mouth:'grin',eyes:r>2.5?'happy':null,brow:'up',look:[.5,0],
  holdR:dn<1?(hx,hy)=>toyRocket3(hx,hy+20,.6,{rot:lerp(0,.4,dn)}):null});
 if(dn>=1)toyRocket3(720,1600,.5,{rot:.15});
 if(r>2.5)sparkles(720,1560,C((r-2.5)/1),12,220,'#ffd23f');
 notif(338,C(r/.3)*(1-C((r-1.5)/.3)),'Memopai',"⏰ 07:30 · Nia's show-and-tell toy 🚀");
 if(r>1.5)steps3(2,C((r-1.5)/.3));});
// F: 9:00 same classroom framing as A: Nia launches the rocket, kids cheer; then the potato winks from the fruit bowl at home (step 3)
sh(T('p2')-.1,(t,r)=>{if(r<2.3){const k=eio(C(r/2.3));room(t,540,lerp(1150,1110,k),lerp(1.16,1.24,k));
  kids(t,{cheer:r>.9});const up=eo(C((r-.3)/.5));
  NIA(540,1790,.86,t,{armL:r>.9?-150:40,bendL:-20,armR:lerp(90,165,up),bendR:-10,mouth:r>.6?'grin':'o',eyes:r>.9?'happy':null,brow:'up',
   holdR:(hx,hy)=>toyRocket3(hx,hy-20+(-Math.max(0,r-.6))*40,.8,{t,flame:r>.6?1:0})});
  if(r>.9)confetti(r-.9,40);
  X.setTransform(1,0,0,1,0,0);kinWord('ROCKET ✅',540,1260,84,r-1.0,{col:'#08301a',bg:'#25d366',rot:-3,maxW:690});}
 else{const q=r-2.3;cam(540,lerp(1250,1220,eo(q/1.5)),lerp(1.5,1.65,eo(q/1.5)),t,.3);kitchenIn3(t,{clock:[9,0]});
  fruitBowl3(540,1520,1.1,{t,spud:{eyes:2,wink:q>.5&&q<1.1,face:1}});
  label3('Meanwhile, at home 🥔',C(q/.3),400);}
 steps3(3,C((r-.2)/.3));});
// G: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean copy of shot A, wide and lower so cover lines (y 440..800) sit above the faces
sh(1000,(t,r)=>{room(2,540,1110,1.16);kids(2,{laugh:1});
 NIA(540,1790,.86,2,{armL:40,bendL:-20,armR:150,bendR:-20,mouth:'open',brow:'worried',sweat:1,look:[-.2,-.2],holdR:(hx,hy)=>spud3(hx+20,hy-90,.95,{t:2,eyes:2})});});
