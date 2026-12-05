// 2026-12-05 08:00 REMINDER OF THE DAY — "'Mum! Our Christmas turkey is... one nugget?!'"
// look: kinetic type + phone with a look3 cast; NEW sets: Christmas-Day dining room (bottle-green damask, snowy daytime window, garland, tree) + Saturday-market BUTCHER stall (striped awning, CHRISTMAS ORDERS chalkboard, turkeys getting SOLD tags)
// NEW cast: YOU = Ana, mum (auburn pixie, warm-tan skin, green Christmas knit), IVO = dad (black afro + beard, deep-brown skin, burgundy jumper), KID = Mia (blond curls, paper crown, blue jumper), GRANDPA (bald, white beard), BUTCHER (white cap + apron). craft ladder: xmasDining3/xmasTable3/turkey3/nugget3/butcherStall3/orderTicket3
const MUM=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'pixie',hairc:'#9a4422',col:'#d9a07a',jumper:'#2f8f5a',xmas:1,lashes:1},o));
const IVO=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'afro',hairc:'#1a110b',beard:1,beardc:'#1a110b',col:'#6b4630',jumper:'#8a2a3a'},o));
const KID=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'curl',hairc:'#e8c25a',col:'#f6d6bd',jumper:'#3f7fbf'},o));
const GPA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bald',beard:1,beardc:'#f2f2f2',col:'#f0c9a8',jumper:'#c9a24a'},o));
const BUT=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bald',col:'#f3cfb0',jumper:'#f4f4f4',cap:'#ffffff',beard:1,beardc:'#7a4a2a'},o));
const SL=['You text Memopai 💬',"Dad's phone pings ⏰",'Done ✅'];
// A / F: the Christmas table. ok = the turkey version
function tableA(t,r,o={}){const ok=o.ok;xmasDining3(t);
 GPA(225,1720,.95,t,{armL:ok?150:60,bendL:ok?-30:-60,armR:40,mouth:ok?'grin':'o',eyes:ok?'happy':'wide',brow:ok?'up':'worried',look:[.4,.4]});
 const hop=ok?Math.abs(Math.sin(t*6))*30:0;
 KID(450,1660-hop,.9,t,{armR:ok?150:75,bendR:ok?-20:15,armL:ok?150:40,mouth:ok?'grin':(r<3.4?'open':'o'),talk:(!ok&&r<3.4)?t:0,eyes:ok?'happy':'wide',brow:ok?'up':'worried',look:[.5,.6],
  });
 MUM(790,1720,.97,t,{flip:1,armR:60,bendR:-80,armL:60,bendL:-80,mouth:ok?'grin':'wavy',eyes:ok?'happy':'wide',brow:ok?'up':'worried',sweat:ok?0:1,look:[-.5,.5],
  holdR:(hx,hy)=>{line([[hx,hy],[hx-10,hy-120]],10,'#c9ced6');rr(hx-14,hy-6,28,60,8,'#3a2a1a',4)},holdL:(hx,hy)=>{line([[hx,hy],[hx+6,hy-110]],8,'#c9ced6');line([[hx-12,hy-110],[hx-12,hy-150]],5,'#c9ced6');line([[hx+24,hy-110],[hx+24,hy-150]],5,'#c9ced6')}});
 xmasTable3(540,1430,.84,{t,dish:ok?'turkey':'nugget',lid:o.lid??1});
 if(ok)nugget3(330,1400,.3,{crown:1,t});}
sh(0,(t,r)=>{const k=eio(C((r-1.0)/1.8));cam(lerp(540,545,k),lerp(1260,1120,k),lerp(1.45,1.05,k),t,.5);
 tableA(t,r,{lid:C((r-.25)/.9)});label3('Christmas Day, 13:00 🎄',C((r-1.6)/.3),400);});
// B: Saturday market butcher: kinetic date over the stall, then SOLD tags pop as the camera pushes in
sh(T('h2')-.1,(t,r)=>{const k=eio(C(r/5));cam(lerp(540,560,k),lerp(900,1040,k),lerp(1.0,1.22,k),t,.4,lerp(-1.5,1,k));
 butcherStall3(t,{sold:Math.floor(C((r-2.6)/2.2)*4.99)});
 X.setTransform(1,0,0,1,0,0);if(r<2.6){X.save();X.globalAlpha=1-C((r-2.2)/.4);X.fillStyle='rgba(20,40,30,.55)';X.fillRect(0,0,1080,1920);kinDate(540,760,.9,r,{wd:'SATURDAY',d:'5',m:'DECEMBER'});X.restore();}
 if(r>3.0)kinWord('BIG ONES GO FIRST 🦃',540,1440,80,r-3.0,{col:'#fff',bg:'#c8323c',rot:-3,maxW:690});
 SHK=(r>2.6&&r<2.8)?5:0;});
// C: the lie: mum on the sofa, thought "I'll order it next week", the week chip flips 5 -> 12 -> 19 DEC
sh(T('j1')-.1,(t,r)=>{const w=eio(C(r/2.6));cam(lerp(600,540,w),lerp(1180,1120,w),lerp(1.3,1.15,w),t,.4);
 lounge3(t,{dawn:0,lampOn:1});
 MUM(600,1800,1.0,t,{armR:150,bendR:-110,armL:40,mouth:'smirk',lid:.4,brow:'smug',look:[.3,-.2],
  holdR:(hx,hy)=>{rr(hx-24,hy-46,48,92,10,'#1b1b1f',4);rr(hx-18,hy-38,36,72,6,'#7fb8ff',0)}});
 thought3(400,900,135,C((r-.2)/.4),560,960,(x,y)=>{txt('Next week',x,y-18,40,'#151515',0,'800 ');txt('👍',x,y+30,40,'#151515',0)});
 const wk=r<1.0?'5 DEC':(r<1.7?'12 DEC':'19 DEC');weekChip3(wk,C((r-.5)/.25),r<1.7?'#2f7038':'#c8323c');
 if(r>1.9)kinWord('SOLD OUT 🦃',540,1440,84,r-1.9,{col:'#fff',bg:'#151515',rot:4,maxW:690});});
// D: this morning: dad leaves with market bags, mum texts (step 1), then the chat full screen
sh(T('s1')-.1,(t,r)=>{if(r<1.5){const w=eio(C(r/1.5));cam(lerp(560,540,w),lerp(1160,1120,w),lerp(1.2,1.3,w),t,.4);kitchenIn3(t,{});
  IVO(lerp(560,860,w),1790,.84,t,{walk:t*2,flip:1,armL:30,armR:150,bendR:-20,mouth:'smile',look:[.6,0],holdL:(hx,hy)=>{rr(hx-40,hy,80,100,14,'#d8b27a',5);txt('🥕',hx,hy+40,40,'#000',0)}});
  MUM(330,1790,.84,t,{armR:150,bendR:-120,armL:40,mouth:'smile',brow:'up',look:[.6,-.3],holdR:(hx,hy)=>{rr(hx-24,hy-46,48,92,10,'#1b1b1f',4);rr(hx-18,hy-38,36,72,6,'#25d366',0)}});
  label3('You, Saturday 08:00 ☕',C((r-.1)/.3),400);}
 else{const q=r-1.5;NOFX=1;kinBg(t,{c1:'#123a2a',c2:'#1f8a5a',words:['SATURDAY','10:00','REMIND DAD','🦃'],glow:'140,255,190',gy:1000});
  cam(540,lerp(1000,960,eo(q/3)),lerp(1.04,1.0,eo(q/3)),t,.3);
  const k=eo(C(q/.4));X.save();X.translate(0,(1-k)*900);
  phoneUI(540,1010,1.12,q+.2,{list:[{a:-1,date:'SAT 5 DEC · 08:02'},{a:.2,me:1,text:'"At 10:00, remind Ivo: order the Christmas turkey at the butcher\'s 🦃"',time:'08:02'},{a:1.2,me:0,text:"✅ Got it! Ivo · today 10:00 🦃",time:'08:02'}]});X.restore();}
 steps3(1,C((r-.3)/.3),{labels:SL});});
// E: market: dad taps Accept, 10:00 ping, points at the biggest turkey, the ticket gets written (step 2)
sh(T('p1')-.1,(t,r)=>{const w=eio(C(r/3.6));cam(lerp(420,560,w),lerp(1150,1120,w),lerp(1.35,1.12,w),t,.4);
 butcherStall3(t,{sold:2,behind:()=>BUT(560,1600,.78,t,{armR:r>2.2?140:60,bendR:-60,armL:40,mouth:'grin',brow:'up',look:[-.5,.1],noshadow:1})});
 IVO(330,1790,.84,t,{armL:r<2.2?70:150,bendL:r<2.2?-90:-10,armR:60,bendR:-60,mouth:r>1.5?'grin':'smile',eyes:r>2.4?'happy':null,brow:'up',look:r<2.2?[.1,.4]:[.7,-.2],
  holdL:(hx,hy)=>{if(r<2.2)acceptPhone3(hx+170,hy-120,.72,{p:C((r-.5)/.3),name:'Ivo',what:'🦃 Turkey order'})}});
 if(r>2.3)orderTicket3(720,1160,.85,{p:C((r-2.4)/.9),name:'IVO'});
 if(r<1.3)label3('Dad, once: Accept ✅',C((r-.1)/.3),400);
 if(r>2.75)steps3(2,C((r-2.75)/.3),{labels:SL});
 notif(338,C((r-1.2)/.3)*(1-C((r-2.6)/.25)),'Memopai','⏰ 10:00 · From Ana: order the Christmas turkey 🦃');});
// F: same framing as A: the big turkey, the nugget on Mia's plate (step 3)
sh(T('p2')-.1,(t,r)=>{const k=eio(C(r/2.0));cam(lerp(540,545,k),lerp(1250,1120,k),lerp(1.5,1.05,k),t,.5);
 tableA(t,r,{ok:1});
 X.setTransform(1,0,0,1,0,0);if(r>1.1)kinWord('BIG TURKEY ✅',540,1440,84,r-1.1,{col:'#08301a',bg:'#25d366',rot:-3,maxW:690});
 steps3(3,C((r-.2)/.3),{labels:SL});});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean copy of shot A, lid off, nugget visible
sh(1000,(t,r)=>{cam(545,1080,1.05,2,0);tableA(2,5,{lid:1});});
// STILLS (t>=2000) label-free, for Stories
sh(2000,(t,r)=>{cam(545,1160,1.3,2,0);tableA(2,5,{lid:1});});
sh(2001,(t,r)=>{cam(545,1130,1.08,2,0);tableA(2,5,{ok:1});});
sh(2002,(t,r)=>{cam(520,1120,1.12,2,0);butcherStall3(2,{sold:2,behind:()=>BUT(560,1600,.78,2,{armR:140,bendR:-60,armL:40,mouth:'grin',noshadow:1})});IVO(330,1790,.84,2,{armL:150,bendL:-10,armR:60,bendR:-60,mouth:'grin',eyes:'happy',brow:'up',look:[.7,-.2]});orderTicket3(720,1160,.85,{p:1,name:'IVO'});notif(338,1,'Memopai','⏰ 10:00 · From Ana: order the Christmas turkey 🦃');});
sh(2003,(t,r)=>{cam(540,1000,1.0,2,0);butcherStall3(2,{sold:3});});
sh(2004,(t,r)=>{cam(545,1000,1.05,2,0);tableA(2,5,{lid:1});});
sh(2005,(t,r)=>{cam(545,1000,1.05,2,0);tableA(2,5,{ok:1});});
