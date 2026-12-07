// 2026-12-07 08:00 REMINDER OF THE DAY — "'Mum! It's snowing... in my bedroom!'"
// look: kinetic type + phone with a look3 cast; NEW icy-blue winter BEDROOM with the window wide open (winterRoom3) vs the same room warm peach;
// kitchen mornings in mint; kinetic world ice blue -> warm orange (after yesterday's sage-green lounge + the 22:00 sunny classroom)
// NEW cast: YOU = MUM (chestnut perm, warm-tan skin, mustard jumper), TEO (spiky blond, blue pyjamas)
// craft ladder: winterRoom3 (casement window that swings into the room, snowy street outside, thermometer, radiator icicles/heat, curtains in the wind, frost ferns, outside-sill snowman), snowIn3 (flakes streaming in toward camera), snowDrift3, miniSnowman3, breath3
const MUM=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'perm',hairc:'#5a2a14',col:'#d9a074',jumper:'#e3a21a',lashes:1},o));
const TEO=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'spike',hairc:'#f2c84b',col:'#f6dcc6',pj:'#3f7fd6'},o));
const SL={labels:['You text Memopai 💬','It pings: what + when ⏰','Window shut ✅']};
const phoneH=(x,y,s=1)=>{X.save();X.translate(x,y);X.scale(s,s);rr(-34,-62,68,124,14,'#1d1d24',5);rr(-26,-50,52,96,8,'#2fd06e',0);circ(0,-30,9,'#ffffff',0);rr(-18,-12,36,6,3,'#ffffff',0);rr(-18,0,26,6,3,'#ffffff',0);X.restore()};
const toastS=(x,y,r)=>{X.save();X.translate(x,y);X.rotate(r);path(()=>{X.moveTo(-34,30);X.lineTo(-34,-14);X.quadraticCurveTo(-40,-44,-12,-44);X.quadraticCurveTo(0,-56,12,-44);X.quadraticCurveTo(40,-44,34,-14);X.lineTo(34,30);X.closePath()},'#e8a85a',5);rr(-22,-28,44,48,10,'#f6d49a',0);X.restore()};
const shoeS=(x,y,r)=>{X.save();X.translate(x,y);X.rotate(r);path(()=>{X.moveTo(-40,10);X.lineTo(-40,-24);X.lineTo(-6,-24);X.quadraticCurveTo(10,-6,40,-2);X.quadraticCurveTo(48,10,40,14);X.lineTo(-40,14);X.closePath()},'#d8343f',5);line([[-28,-16],[-10,-16]],4,'#fff');X.restore()};
const boxS=(x,y,r)=>{X.save();X.translate(x,y);X.rotate(r);rr(-42,-28,84,56,12,'#3fb7a6',5);rr(-42,-28,84,16,8,'#2a8f82',4);X.restore()};
// bedroom (A open / F closed)
function room(t,r,o={}){const shut=o.shut;
 winterRoom3(t,{open:shut?0:1,cold:shut?0:1,drift:shut?0:1,temp:shut?'21°':'12°',outMan:shut?1:0,frost:shut?.6:0,sill:shut?.5:1});
 if(!shut){miniSnowman3(250,1800,.72,{t,look:[.5,0],hat:'#e0484f',wave:1});}
 bed3(640,1700,.74,{t,fresh:1,under:shut?null:()=>{TEO(-150,-175,.8,t,{armL:150,bendL:-30,armR:140,bendR:20,mouth:r<3?'open':'o',talk:r<3?t:0,brow:'up',eyes:'wide',look:[-.5,-.4],sweat:0})}});
 if(!shut){snowDrift3(790,1470,150,46,t);breath3(560,1110,t,.9,-1)}
 if(shut){const hop=Math.abs(Math.sin(t*6))*C((r-1)/.3)*40;TEO(470,1790-hop,.66,t,{jumper:'#3f7fd6',pj:0,mouth:'grin',eyes:'happy',brow:'up',armL:150,armR:150,bendL:-20,bendR:-20});
  MUM(800,1790,.82,t,{flip:1,armR:60,bendR:-70,holdR:(hx,hy)=>mug3(hx,hy-10,.7,{t}),mouth:'smile',eyes:'happy',brow:'up',look:[-.5,-.2]});glow(560,1200,420,'255,190,120',.18)}}
// A: tight on Teo with snow on his hair, pull out to the open window + snowman + snow streaming in
sh(0,(t,r)=>{const k=eio(C((r-.3)/2.6));cam(lerp(540,560,k),lerp(1250,1150,k),lerp(1.8,1.04,k),t,.6);room(t,r);snowIn3(t,1);
 label3('Aired at 7. Now 7:40 🥶',C((r-.6)/.3),400);});
// B: kinetic: MONDAY 7 DECEMBER, AIRING: 10 MIN vs YOURS: 40 MIN
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#0f2b4a',c2:'#3a7fc2',words:['AIRING','10 MIN','MONDAY','🪟'],glow:'190,230,255',gy:1000});
 cam(540,lerp(990,950,eo(r/3.8)),lerp(1.06,1.0,eo(r/3.8)),t,.3,lerp(-1,1,eo(C(r/3.8))));
 kinDate(540,600,1.0,r,{wd:'MONDAY',d:'7',m:'DECEMBER'});
 X.setTransform(1,0,0,1,0,0);for(let i=0;i<40;i++){const sx=(rnd(i)*1080+t*30)%1080,sy=(rnd(i+3)*1920+t*(90+rnd(i)*80))%1920;X.globalAlpha=.6;circ(sx,sy,3+rnd(i+1)*6,'#ffffff',0)}X.globalAlpha=1;
 kinWord('AIRING: 10 MIN 🪟',540,1000,80,r-1.0,{col:'#fff',bg:'#151515',rot:-4,maxW:690});
 if(r>2.6){kinWord('YOURS: 40 MIN 🥶',540,1160,80,r-2.6,{col:'#151515',bg:'#7fd0ff',rot:3,maxW:690});SHK=(r<2.85)?6:0}});
// C: kitchen time-lapse (Mum juggles toast, lunchbox, shoe; clock 07:00 -> 07:40) -> close-up thermometer 12°
sh(T('j1')-.1,(t,r)=>{const ch=r>2.1,q=r-2.1;
 if(!ch){const mm=Math.min(40,Math.floor(C(r/2)*40));cam(lerp(520,560,eo(r/2.1)),lerp(1130,1100,eo(r/2.1)),lerp(1.12,1.2,eo(r/2.1)),t,.4);kitchenIn3(t,{clock:[7,mm],warm:0});
  const jt=t*5;MUM(540,1790,.9,t,{armL:150+Math.sin(jt)*15,armR:150-Math.sin(jt)*15,bendL:-40,bendR:-40,mouth:'wavy',brow:'worried',sweat:1,look:[0,-.6],walk:r*.6});
  const items=[toastS,boxS,shoeS];items.forEach((f,i)=>{const a=jt*.8+i*2.09;f(540+Math.cos(a)*150,960+Math.sin(a)*90-Math.abs(Math.sin(a*1.5))*40,a)});
  X.setTransform(1,0,0,1,0,0);kinWord(`07:${String(mm).padStart(2,'0')}`,540,1260,84,r-.2,{col:'#fff',bg:'#c4372f',rot:-3,maxW:500});}
 else{const k=eio(C(q/1.3));cam(lerp(200,200,k),lerp(600,580,k),lerp(2.0,2.3,k),t,.25);winterRoom3(t,{open:1,cold:1,temp:'12°'});snowIn3(t,.8);
  X.setTransform(1,0,0,1,0,0);kinWord('HEATING THE STREET 💸',540,1250,70,q-.3,{col:'#fff',bg:'#1f5fae',rot:-3,maxW:700});}});
// D: the chat (step 1), Mum types one-handed, toast in the other
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#123a5a',c2:'#e08a3a',words:['10 MIN','WINDOW','WHATSAPP','07:00'],glow:'255,210,150',gy:1000});
 cam(540,lerp(1000,960,eo(r/3)),lerp(1.04,1.0,eo(r/3)),t,.3);
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1010,1.12,q,{typing:q>2.3&&q<2.8,list:[{a:-1,date:'MON 7 DEC · 07:00'},{a:.2,me:1,text:"In 10 minutes, remind me: close Teo's window 🪟",time:'07:00'},{a:2.8,me:0,text:'✅ Got it! Today 07:10 ⏰',time:'07:00'}]});X.restore();
 steps3(1,C((r-.3)/.3),SL);});
// E: kitchen: 07:10 ping (says WHAT), 'snooze', 07:20 ping again, Mum hurries off
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/5.2));cam(lerp(560,500,k),lerp(1120,1150,k),lerp(1.2,1.1,k),t,.4);
 kitchenIn3(t,{clock:r<3.9?[7,10]:[7,20],warm:0});const run=C((r-4.4)/.9);
 MUM(lerp(560,240,run),1790,.9,t,{armR:run>0?40:70,bendR:run>0?-20:-80,holdR:(hx,hy)=>phoneH(hx,hy-40,.9),armL:run>0?140:30,mouth:r>4.2?'open':(r>3.2&&r<4.0?'smirk':'smile'),brow:r>4.2?'up':null,look:[.3,-.3],walk:run>0?t:null,flip:run>0?1:0});
 toaster3(820,1290,.7,{pop:C((r-2)/.3)});
 const n1=C((r-.8)/.3)*(1-C((r-2.6)/.25)),n2=C((r-4.0)/.3)*(1-C((r-5.3)/.3));
 notif(338,n1,'Memopai',"⏰ 07:10 · Close Teo's window 🪟");notif(338,n2,'Memopai',"⏰ 07:20 · Close Teo's window 🪟");
 const bk=eo(C((r-2.9)/.3))*(1-C((r-4.0)/.2));if(bk>0){X.save();X.setTransform(1,0,0,1,0,0);X.translate(600,680);X.scale(bk,bk);for(const[cx,cy,rad]of[[-60,95,16],[-95,130,10]])circ(cx,cy,rad,'#fff',6);rr(-190,-70,380,130,65,'#fff',7);txt('snooze 💤',0,-5,58,'#151515',0,'900 ');X.restore()}
 if(r>2.75&&r<4.0)steps3(2,C((r-2.75)/.3)*(1-C((r-3.8)/.2)),SL);});
// F: same framing as A, window shut, warm room, snowman outside on the sill
sh(T('p2')-.1,(t,r)=>{const k=eio(C(r/2.6));cam(560,lerp(1220,1150,k),lerp(1.3,1.04,k),t,.5);room(t,r,{shut:1});
 X.setTransform(1,0,0,1,0,0);kinWord('STILL WARM ✅',540,1400,80,r-1.4,{col:'#4a1e00',bg:'#ffd23f',rot:-3,maxW:690});
 steps3(3,C((r-.2)/.3),SL);});
// G: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean snowy-bedroom wide
sh(1000,(t,r)=>{cam(560,1150,1.04,2,0);room(2,1.2);snowIn3(2,1);});
// STILLS (t>=2000), label-free
sh(2000,(t,r)=>{cam(560,1180,1.35,2,0);room(2,1.2);snowIn3(2,1);});
sh(2001,(t,r)=>{cam(560,1190,1.06,2,0);room(2,2,{shut:1});});
sh(2002,(t,r)=>{cam(540,1120,1.15,2,0);kitchenIn3(2,{clock:[7,10]});MUM(540,1790,.9,2,{armR:70,bendR:-80,holdR:(hx,hy)=>phoneH(hx,hy-40,.9),mouth:'smile',look:[.3,-.3]});toaster3(820,1290,.7,{pop:1});});
sh(2003,(t,r)=>{cam(560,1190,1.06,2,0);winterRoom3(2,{open:0,cold:0,temp:'21°',outMan:1,frost:.6,sill:.5});miniSnowman3(560,980,1.0,{t:2,look:[0,0],sad:1,hat:'#e0484f'});});
sh(2004,(t,r)=>{cam(540,1100,1.0,2,0);kitchenIn3(2,{clock:[7,10]});MUM(540,1790,.9,2,{armR:70,bendR:-80,holdR:(hx,hy)=>phoneH(hx,hy-40,.9),mouth:'o',brow:'up',look:[.3,-.6]});toaster3(820,1290,.7,{pop:0});notif(338,1,'Memopai',"⏰ 07:10 · Close Teo's window 🪟");});
