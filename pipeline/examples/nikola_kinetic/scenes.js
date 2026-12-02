// 2026-12-02 08:00 REMINDER OF THE DAY — "'Mum! Saint Nicholas is on Sunday... and my boot's full of mud!'"
// look: kinetic type + phone with a look3 cast; cranberry/gold kinetic + cool-mint Wednesday kitchen + pink-dawn Sunday window
//       (after yesterday 22:00 honey/plum music room); NEW cast: mum (dark curly perm, cranberry jumper), boy LEO (blond spikes, orange pyjamas)
// craft ladder: nickBoot3() (mud, snail, shine, sweets) + winSill3() (window/sill/curtains/radiator set) in look3.js
const MUM=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'perm',hairc:'#3a2214',col:'#e8b48f',jumper:'#b0263c',lashes:1},o));
const LEO=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'spike',hairc:'#d9b04a',col:'#f6d3b8',pj:'#ffa64d'},o));
// A: tight on the muddy boot + snail, pull back: Leo holds it up, mum frozen with a mug
function kitA(t,r,o={}){kitchenIn3(t,{});
 LEO(370,1780,.8,t,{armR:150,bendR:-20,armL:30,mouth:o.happy?'grin':(r<4.2?'open':'frown'),talk:(!o.happy&&r<4.2)?t:0,eyes:o.happy?'happy':null,brow:o.happy?'up':'worried',look:[.3,-.2],
  holdR:(hx,hy)=>nickBoot3(hx-10,hy+180,.62,{mud:o.happy?0:1,snail:!o.happy,shine:o.happy?1:0,sweets:o.happy?1:0,t,rot:.05})});
 MUM(770,1780,.92,t,{flip:1,armR:60,bendR:-70,holdR:(hx,hy)=>mug3(hx,hy-10,.7,{t}),mouth:o.happy?'grin':'o',eyes:o.happy?'happy':'wide',brow:o.happy?'up':'worried',sweat:o.happy?0:1,look:[-.5,-.1]});}
sh(0,(t,r)=>{const k=eio(C(r/2.8));cam(lerp(450,560,k),lerp(1100,1250,k),lerp(1.8,1.18,k),t,.5);
 kitA(t,r);label3('Clean boot = sweets 🍬',C((r-.3)/.3),400);});
// B: cranberry/gold kinetic world: the date, the boot slides onto a windowsill, CLEAN BOOT = SWEETS
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#5a1426',c2:'#f2b33a',words:['SAINT NICHOLAS','SUNDAY','BOOT NIGHT','🍬'],glow:'255,210,130',gy:1000});
 cam(540,lerp(980,940,eo(r/3.2)),lerp(1.06,1.0,eo(r/3.2)),t,.3,lerp(-1,1,eo(C(r/3.2))));
 kinDate(540,620,1.0,r,{wd:'SUNDAY',d:'6',m:'DECEMBER'});
 rr(240,1240,600,40,12,'#fffaf2',7);
 const ent=eo(C((r-.7)/.5));if(ent>0)nickBoot3(lerp(1300,500,ent),1242,.62,{rot:lerp(.5,0,ent),t,mud:1});
 X.setTransform(1,0,0,1,0,0);kinWord('CLEAN BOOT = SWEETS 🍬',540,1400,78,r-1.6,{col:'#fff',bg:'#151515',rot:-4,maxW:690});
 SHK=(r>1.6&&r<1.85)?6:0;});
// C: smug 'Saturday 👍'... then SATURDAY-YOU: bags, football 9:00, party 15:00 orbiting
sh(T('j1')-.1,(t,r)=>{const ch=r>1.2,q=r-1.2;cam(lerp(560,540,eo(r/2.6)),lerp(1100,1060,eo(r/2.6)),lerp(1.1,ch?1.22:1.14,eo(r/2.6)),t,ch?1.2:.4,ch?Math.sin(t*8)*1.2:0);
 kitchenIn3(t,{warm:ch?1:0});
 if(!ch){MUM(540,1800,.95,t,{armR:60,bendR:-70,holdR:(hx,hy)=>mug3(hx,hy-10,.7,{t}),mouth:'smirk',lid:.3,brow:'smug',look:[-.3,-.2]});
  const bk=eo(C((r-.15)/.4));if(bk>0){X.save();X.translate(560,640);X.scale(bk,bk);for(const[cx,cy,rad]of[[60,140,24],[110,90,38]])circ(cx,cy,rad,'#fff',7);rr(-200,-100,400,160,80,'#fff',8);txt("Saturday 👍",0,-20,44,'#151515',0,'900 ');X.restore()}}
 else{const bob=Math.sin(t*9)*10;
  MUM(540+Math.sin(t*5)*30,1800,.95,t,{walk:t*2,armL:110,bendL:-20,armR:110,bendR:-20,mouth:'wavy',brow:'worried',sweat:1,eyes:'dizzy',
   holdL:(hx,hy)=>{rr(hx-50,hy,100,120,12,'#f4e3c3',6);txt('🛒',hx,hy+60,46,'#000',0)},holdR:(hx,hy)=>{rr(hx-50,hy,100,120,12,'#9fd3c7',6);txt('🎁',hx,hy+60,46,'#000',0)}});
  const items=['⚽ 9:00','🛒 shop','🎂 party 15:00','🧺 laundry'];
  items.forEach((s,i)=>{const a=t*1.8+i*Math.PI/2,px=540+Math.cos(a)*250,py=930+Math.sin(a)*80+bob*.3;X.save();X.globalAlpha=C(q/.3);rr(px-115,py-36,230,72,36,'#fff',6);txt(s,px,py,32,'#151515',0,'900 ');X.restore()});
  label3('Saturday-you 🫠',C(q/.25),400);}});
// D: the chat (step 1)
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#3a0f1e',c2:'#1f8a7a',words:['SATURDAY','10:00','ONE MESSAGE','WHATSAPP'],glow:'140,255,210',gy:1000});
 cam(540,lerp(1000,960,eo(r/3)),lerp(1.04,1.0,eo(r/3)),t,.3);
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1010,1.12,q,{typing:q>2.7&&q<3.2,list:[{a:-1,date:'WED 2 DEC · 07:52'},{a:.2,me:1,text:"Saturday at 10, remind me: clean Leo's boot + buy sweets 🍬",time:'07:52'},{a:3.2,me:0,text:'✅ Got it! Sat 5 Dec · 10:00 🍬',time:'07:52'}]});X.restore();
 steps3(1,C((r-.3)/.3));});
// E: Saturday 10:00 kitchen (step 2): ping, mum scrubs the boot at the counter, mandarins in a bag
sh(T('p1')-.1,(t,r)=>{cam(lerp(500,560,eio(C(r/3))),lerp(1100,1040,eo(r/3)),lerp(1.05,1.2,eio(C(r/3))),t,.5);
 kitchenIn3(t,{warm:1});
 rr(80,1420,920,60,10,'#e9dccb',7);X.fillStyle='#b98a62';X.fillRect(90,1480,900,500);
 const sc=C((r-1.0)/1.6);
 nickBoot3(620,1424,.58,{mud:1-sc,shine:sc,t,rot:Math.sin(t*14)*.04*(sc>0&&sc<1?1:0)});
 // mandarin bag
 rr(790,1250,150,175,20,'#f7f1e6',6);for(let i=0;i<5;i++)circ(815+(i%3)*45,1240+Math.floor(i/3)*-40,26,'#ff9a1f',5);
 MUM(380,1800,.95,t,{armR:lerp(40,75,(Math.sin(t*14)+1)/2*(sc>0&&sc<1?1:0)),bendR:-40,armL:20,mouth:r>2.6?'grin':'smile',eyes:r>2.6?'happy':null,brow:'up',look:[.5,.2],
  holdR:(hx,hy)=>{rr(hx-30,hy-14,70,34,10,'#ffd23f',5)}});
 if(sc>0&&sc<1)for(let i=0;i<4;i++){const ph=(t*1.4+i/4)%1;circ(600+Math.sin(i*3)*70,1250-ph*150,10+ph*10,'rgba(255,255,255,.8)',3)}
 if(r>2.6)sparkles(620,1260,C((r-2.6)/1),12,220,'#ffd23f');
 notif(338,C(r/.3)*(1-C((r-1.4)/.3)),'Memopai',"⏰ Sat 10:00 · Clean Leo's boot + sweets 🍬");
 if(r>1.5)steps3(2,C((r-1.5)/.3),{labels:['You text Memopai 💬','It pings Sat 10:00 ⏰','Done ✅']});});
// F: Sunday dawn window: shiny boot full of sweets on the sill, Leo jumps in
sh(T('p2')-.1,(t,r)=>{const k=eio(C(r/3.4));cam(lerp(540,540,k),lerp(1150,1200,k),lerp(1.45,1.15,k),t,.5);
 winSill3(t,{dawn:1,boot:(x,y)=>nickBoot3(x+20,y+2,.62,{shine:1,sweets:C((r-.2)/1.2),t})});
 const j=Math.abs(Math.sin(t*6))*C((r-1.2)/.3);
 LEO(lerp(1100,300,eo(C((r-.6)/.8))),1800-j*70,.82,t,{walk:r<1.4?t*2.4:0,armL:r>1.4?160:20,armR:r>1.4?160:20,mouth:'grin',eyes:'happy',brow:'up'});
 X.setTransform(1,0,0,1,0,0);kinWord('SUNDAY SORTED ✅',540,1440,80,r-1.6,{col:'#08301a',bg:'#25d366',rot:-3,maxW:690});
 steps3(3,C((r-.2)/.3),{labels:['You text Memopai 💬','It pings Sat 10:00 ⏰','Done ✅']});});
// G: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean copy of shot A, wide, lower so cover lines sit above the faces
sh(1000,(t,r)=>{cam(540,1150,1.22,2,0);kitA(2,1);});
// STILLS for Stories (t>=2000), label-free
sh(2000,(t,r)=>{cam(470,1180,1.9,2,0);kitA(2,1);});
sh(2001,(t,r)=>{cam(540,1180,1.35,2,0);winSill3(2,{dawn:1,boot:(x,y)=>nickBoot3(x+20,y+2,.62,{shine:1,sweets:1,t:2})});LEO(300,1800,.82,2,{armL:160,armR:160,mouth:'grin',eyes:'happy',brow:'up'});});
sh(2002,(t,r)=>{cam(520,1250,1.6,2,0);kitchenIn3(2,{warm:1});rr(80,1420,920,60,10,'#e9dccb',7);X.fillStyle='#b98a62';X.fillRect(90,1480,900,500);nickBoot3(620,1424,.58,{shine:1,t:2});MUM(380,1800,.95,2,{armR:60,bendR:-40,mouth:'grin',eyes:'happy',brow:'up'});notif(338,1,'Memopai',"⏰ Sat 10:00 · Clean Leo's boot 🥾");});
sh(2003,(t,r)=>{cam(540,1180,1.35,2,0);winSill3(2,{night:1,boot:(x,y)=>nickBoot3(x+20,y+2,.62,{mud:1,t:2})});});
