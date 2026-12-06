// 2026-12-06 08:00 REMINDER OF THE DAY — "'Dad! The tree's gone bald... we got it last Sunday!'"
// look: kinetic type + phone with a look3 cast; NEW sage-green morning lounge (lounge3 wall:'sage') / deep-teal Christmas Eve night (after the 22:00 terracotta tennis hall)
// NEW cast: DAD = Marko (black quiff + beard, deep-brown skin, navy jumper), NORA (ginger mop, pink pyjamas), REX-less: a golden dog covered in needles
// craft ladder: xmasTree3 (needles 0..1, bare branches keep their baubles), treeStand3 (water/crack), needlePile3, needleSpecks, lounge3 {wall:'sage', cal:0}
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'quiff',hairc:'#161616',beard:1,beardc:'#161616',col:'#8a5a3b',jumper:'#2c3f78'},o));
const NORA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'mop',hairc:'#c4501f',col:'#f3cfb0',pj:'#ff7aa8',lashes:1},o));
const glassW=(x,y,s=1)=>{X.save();X.translate(x,y);X.scale(s,s);X.fillStyle='rgba(120,200,255,.75)';X.fillRect(-20,-30,40,48);X.lineWidth=5;X.strokeStyle='#151515';X.beginPath();X.moveTo(-24,-62);X.lineTo(-20,20);X.lineTo(20,20);X.lineTo(24,-62);X.stroke();X.fillStyle='rgba(255,255,255,.5)';X.fillRect(-14,-56,7,60);X.restore()};
const presents=(n)=>{for(const[px,pw,pc]of[[170,110,'#3e8fd0'],[300,90,'#f2c230'],[470,100,'#d8343f'],[230,70,'#7cd06a']].slice(0,n)){rr(px-pw/2,1600-pw*.8,pw,pw*.8,8,pc,5);X.fillStyle='#fff';X.fillRect(px-6,1600-pw*.8,12,pw*.8);X.fillRect(px-pw/2,1600-pw*.5,pw,10)}};
const SL={labels:['Dad texts Memopai 💬','It pings Nora at 8 ⏰','Still green ✅']};
// A / F: the tree shot (bald morning vs Christmas Eve night)
function treeShot(t,r,o={}){const eve=o.eve;
 lounge3(t,{wall:'sage',night:eve?1:0,lampOn:1,tree:0,cal:0,sofa:0});
 if(eve)presents(4);
 xmasTree3(360,1600,.95,{t,needles:eve?1:C(.18-r*.06),lights:eve?1:0,fall:eve?0:1,water:eve?1:0,crack:!eve});
 if(!eve){needlePile3(360,1625,1.15,{amt:1});}
 dog(575,1720,.5,{t,wag:eve?1:0,col:'#e3b46e'});if(!eve)needleSpecks(575,1640,170,90,46,5,'#2f6a2a');
 NORA(615,1790-(o.jump||0),.74,t,{armR:eve?160:140,bendR:eve?-10:-20,armL:eve?150:30,mouth:eve?'grin':(r<3.8?'open':'frown'),talk:(!eve&&r<3.8)?t:0,eyes:eve?'happy':null,brow:eve?'up':'worried',look:[-.6,-.3],flip:1});
 DAD(775,1790,.9,t,{flip:1,armR:60,bendR:-70,holdR:(hx,hy)=>{if(eve)mug3(hx,hy-10,.7,{t});else glassW(hx,hy-20,.9)},mouth:eve?'grin':'wavy',eyes:eve?'happy':'wide',brow:eve?'up':'worried',sweat:eve?0:1,look:[-.6,-.2]});
 if(eve)glow(360,1200,360,'255,210,140',.25);}
// A: tight on the bald tree, last tufts fall, pull out to Nora pointing + Dad with one glass
sh(0,(t,r)=>{const k=eio(C((r-.4)/2.8));cam(lerp(380,560,k),lerp(1150,1210,k),lerp(1.65,1.1,k),t,.5);
 treeShot(t,r);label3('Your tree, day 7 🎄',C((r-.5)/.3),400);});
// B: kinetic: the date, a giant drop, 1 LITRE A DAY vs YOURS: 1 GLASS
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#123528',c2:'#2f7a52',words:['WATER','1 LITRE','DAY 7','🎄'],glow:'150,230,255',gy:1000});
 cam(540,lerp(990,950,eo(r/3.6)),lerp(1.06,1.0,eo(r/3.6)),t,.3,lerp(-1,1,eo(C(r/3.6))));
 kinDate(540,600,1.0,r,{wd:'SUNDAY',d:'6',m:'DECEMBER'});
 const d=eo(C((r-.5)/.5)),fall=C((r-1.0)/.4);if(d>0){X.save();X.translate(540,920+Math.sin(t*3)*8);X.scale(.62*d*(1-.15*Math.sin(fall*Math.PI)),0.62*d*(1+.15*Math.sin(fall*Math.PI)));
  path(()=>{X.moveTo(0,-150);X.bezierCurveTo(70,-60,110,-10,110,40);X.arc(0,40,110,0,Math.PI);X.bezierCurveTo(-110,-10,-70,-60,0,-150)},'#5ab8ff',8);X.fillStyle='rgba(255,255,255,.5)';X.beginPath();X.ellipse(-40,20,20,40,-.4,0,7);X.fill();X.restore()}
 X.setTransform(1,0,0,1,0,0);kinWord('1 LITRE A DAY 💧',540,1120,80,r-1.0,{col:'#fff',bg:'#151515',rot:-4,maxW:690});
 if(r>2.4){kinWord('YOURS: 1 GLASS 🥛',540,1275,76,r-2.4,{col:'#151515',bg:'#ffd23f',rot:3,maxW:690});SHK=(r<2.65)?6:0}});
// C: Dad smug by the sofa 'Someone will water it 👍' -> close-up: the dry cracked stand, a needle drops
sh(T('j1')-.1,(t,r)=>{const ch=r>1.45,q=r-1.45;
 if(!ch){cam(lerp(600,580,eo(r/1.5)),lerp(1170,1120,eo(r/1.5)),lerp(1.1,1.2,eo(r/1.5)),t,.4);lounge3(t,{wall:'sage',lampOn:1,tree:0,cal:0});
  xmasTree3(150,1600,.8,{t,needles:.55,fall:.5,water:0});
  DAD(600,1790,.92,t,{armR:60,bendR:-70,holdR:(hx,hy)=>mug3(hx,hy-10,.7,{t}),armL:150,bendL:-60,mouth:'smirk',lid:.3,brow:'smug',look:[-.3,-.2]});
  const bk=eo(C((r-.1)/.35));if(bk>0){X.save();X.translate(600,720);X.scale(bk,bk);for(const[cx,cy,rad]of[[40,150,22],[90,100,34]])circ(cx,cy,rad,'#fff',7);rr(-280,-90,560,150,75,'#fff',8);txt('Someone will water it 👍',0,0,40,'#151515',0,'900 ');X.restore()}}
 else{const k=eio(C(q/1.3));cam(lerp(300,360,k),lerp(1480,1530,k),lerp(2.1,2.5,k),t,.25);lounge3(t,{wall:'sage',tree:0,cal:0,sofa:0});
  xmasTree3(360,1600,.95,{t,needles:.12,fall:.8,water:0,crack:1});needlePile3(360,1625,1.15,{amt:.7});
  X.setTransform(1,0,0,1,0,0);kinWord('WATER: 0 💧',540,1180,84,q-.3,{col:'#fff',bg:'#c4372f',rot:-3,maxW:690});}});
// D: the chat (step 1)
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#123528',c2:'#1f8a7a',words:['TREE #2','08:00','EVERY DAY','WHATSAPP'],glow:'140,255,210',gy:1000});
 cam(540,lerp(1000,960,eo(r/3)),lerp(1.04,1.0,eo(r/3)),t,.3);
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1010,1.12,q,{typing:q>2.3&&q<2.8,list:[{a:-1,date:'SUN 6 DEC · 08:05'},{a:.2,me:1,text:'Every day at 8, remind Nora: water the tree 🎄',time:'08:05'},{a:2.8,me:0,text:'✅ Got it! Nora · every day 08:00 🔁',time:'08:05'}]});X.restore();
 steps3(1,C((r-.3)/.3),SL);});
// E: tree #2 morning: Nora taps Accept, 08:00 ping, she waters it
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/4.2));cam(lerp(560,500,k),lerp(1150,1190,k),lerp(1.22,1.12,k),t,.4);
 lounge3(t,{wall:'sage',lampOn:0,tree:0,cal:0,sofa:0,dawn:1});
 const pour=C((r-2.7)/.4);xmasTree3(360,1600,.95,{t,needles:1,lights:1,water:lerp(.2,1,C((r-2.9)/1.2))});
 dog(780,1730,.45,{t,wag:1,col:'#e3b46e',flip:1});
 NORA(600,1790,.76,t,{flip:1,armR:r<2.6?120:lerp(120,80,pour),bendR:r<2.6?-60:-10,mouth:r>1.4?'grin':'smile',eyes:r>3?'happy':null,brow:'up',look:[-.4,-.2],
  holdR:(hx,hy)=>{if(r<2.6)acceptPhone3(hx-10,hy-120,.55,{p:C((r-.5)/.5),name:'Dad'});else{X.save();X.translate(hx,hy);X.scale(-1,1);wateringCan3(0,-10,.9,{t,tilt:pour*.8});X.restore();
   if(pour>.6){X.strokeStyle='rgba(90,184,255,.85)';X.lineWidth=10;X.lineCap='round';X.beginPath();const sx=hx-120,sy=hy-30;X.moveTo(sx,sy);X.quadraticCurveTo(sx-40,sy+40,375,1540);X.stroke()}}}});
 notif(338,C((r-1.4)/.3)*(1-C((r-2.8)/.3)),'Memopai','⏰ 08:00 · Water the tree 🎄');
 if(r>3.0)steps3(2,C((r-3.0)/.3),SL);});
// F: Christmas Eve, same framing as A: full glowing tree, presents, clean dog
sh(T('p2')-.1,(t,r)=>{const k=eio(C(r/2.4));cam(lerp(380,560,k),lerp(1150,1210,k),lerp(1.65,1.1,k),t,.5);
 const j=Math.abs(Math.sin(t*6))*C((r-1)/.3)*50;treeShot(t,r,{eve:1,jump:j});
 X.setTransform(1,0,0,1,0,0);kinWord('STILL GREEN ✅',540,1240,80,r-1.4,{col:'#08301a',bg:'#25d366',rot:-3,maxW:690});
 steps3(3,C((r-.2)/.3),SL);});
// G: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean bald-tree wide
sh(1000,(t,r)=>{cam(540,1200,1.12,2,0);treeShot(2,1.2);});
// STILLS (t>=2000), label-free
sh(2000,(t,r)=>{cam(420,1180,1.45,2,0);treeShot(2,1.2);});
sh(2001,(t,r)=>{cam(540,1200,1.12,2,0);treeShot(2,1,{eve:1});});
sh(2002,(t,r)=>{cam(520,1190,1.15,2,0);lounge3(2,{wall:'sage',tree:0,cal:0,sofa:0,dawn:1});xmasTree3(360,1600,.95,{t:2,needles:1,lights:1,water:1});dog(780,1730,.45,{t:2,wag:1,col:'#e3b46e',flip:1});NORA(600,1790,.76,2,{flip:1,armR:80,bendR:-10,mouth:'grin',eyes:'happy',brow:'up',holdR:(hx,hy)=>{X.save();X.translate(hx,hy);X.scale(-1,1);wateringCan3(0,-10,.9,{t:2,tilt:.8});X.restore();X.strokeStyle='rgba(90,184,255,.85)';X.lineWidth=10;X.lineCap='round';X.beginPath();X.moveTo(hx-120,hy-30);X.quadraticCurveTo(hx-160,hy+10,375,1540);X.stroke()}});});
sh(2003,(t,r)=>{cam(520,1190,1.15,2,0);lounge3(2,{wall:'sage',tree:0,cal:0,sofa:0,dawn:1});xmasTree3(360,1600,.95,{t:2,needles:1,lights:1,water:1});NORA(600,1790,.76,2,{flip:1,armR:120,bendR:-60,mouth:'smile',brow:'up',look:[-.4,-.2],holdR:(hx,hy)=>acceptPhone3(hx-10,hy-120,.55,{p:1,name:'Dad'})});});
