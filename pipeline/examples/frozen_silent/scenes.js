// 2026-12-03 18:00 FUN FACT 2 — "'Dad! Your jeans are standing up on their own!'" (look3 frosty garden + NEW SILENT-FILM 1905 look)
const YOU={hair:'quiff',hairc:'#6b3d1f',col:'#e8b48a',beard:1,beardc:'#6b3d1f'};
const KID={hair:'puffs',hairc:'#1d1410',col:'#8a5a3c',lashes:1,pj:'#b48ae0',puffer:'#ffb02e'};
const BOY={cap:'#6a5a48',jumper:'#7a5a3a',col:'#f0d0b0'};
const ITEMS=[{k:'shirt',x:250,col:'#ff7a5a',s:.8},{k:'sock',x:390,col:'#ffd23f',s:.9},{k:'towel',x:520,col:'#5ac8b0',s:.85},{k:'shirt',x:680,col:'#7a8cff',s:.8},{k:'sock',x:820,col:'#ff5f8f',s:.9}];
function phoneH(hx,hy,rot=-.15,on=0){X.save();X.translate(hx,hy-30);X.rotate(rot);if(on)glow(0,0,130,'130,240,160',.45);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,on?'#25d366':'#3a4a66',0);X.restore()}
function basket(x,y,s,full){X.save();X.translate(x,y);X.scale(s,s);if(full){circ(-40,-90,46,'#3d6fb8',5);circ(20,-100,44,'#ff7a5a',5);circ(60,-80,36,'#5ac8b0',5)}rr(-110,-90,220,100,22,'#e8dcc0',7);for(let i=0;i<5;i++)line([[-90+i*45,-80],[-90+i*45,0]],4,'#b8a888');X.restore()}
// A: HOOK. Close on frozen jeans STANDING on the frosty lawn, pull out: frozen washing line, your daughter points, you arrive with a mug
function shotA(t,r,lab=1){const k=eio(C((r-.9)/1.3));cam(lerp(730,540,k),lerp(1380,1110,k),lerp(1.75,1.0,k),t,.3);
 frostGarden3(t,{frost:1});washLine3(t,{items:ITEMS,frozen:1});
 jeans3(575,1560,.95,{stand:1,frozen:1,t});gshadow(575,1560,120,.3);
 sm(320,1740,.72,Object.assign({t,talk:r>.05&&r<2.6?t:null,brow:'up',mouth:'open',eyes:'wide',look:[1,0],armR:r>.2?150:40,bendR:-10,armL:30},KID));breath3(360,1740-.72*700,t,1);
 const dw=eo(C((r-1.3)/1.0));if(r>1.3)sm(lerp(1150,800,dw),1800,.95,Object.assign({t,walk:dw<1?t:null,eyes:dw>.9?'wide':'open',brow:dw>.9?'worried':'flat',mouth:dw>.9?'o':'smile',look:[-1,.2],pj:'#d86b5a',armR:75,bendR:-70,holdR:(x,y)=>pmug(x,y-10,.6,'#ffd23f'),armL:20},YOU));
 if(lab)label3('Your jeans, 07:30 🥶',C((r-1.0)/.3));}
sh(0,(t,r)=>shotA(t,r));
// B: yesterday 9:00 sun: you peg the jeans out, 'I'll bring it in at 4 👍'; time-lapse to night, the washing freezes
const NB=T('f2')-T('f1');
sh(T('f1')-.1,(t,r)=>{const n=C((r-NB+.1)/1.2),pan=eio(C(r/NB));cam(lerp(420,600,pan),lerp(1080,1000,pan)+n*20,lerp(1.12,1.0,pan),t,.25);
 frostGarden3(t,{night:n,frost:n});washLine3(t,{items:ITEMS.concat([{k:'jeans',x:560,s:.55}]).filter(i=>i.k!='towel'),frozen:n,wind:1-n});
 if(n<.6){X.save();X.globalAlpha=1-C(n/.6);sm(lerp(330,420,pan),1760,.95,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',talk:r>.3&&r<NB?t:null,look:[.6,-.6],armR:160,bendR:-20,armL:150,bendL:-30,jumper:'#2f8f83'},YOU));X.restore();
  thought3(700,860,120,C((r-.6)/.4)*(1-C((r-NB+.3)/.3)),470,980,()=>{txt("I'll bring it",0,-30,40,'#151515',0,'800 ');txt('in at 4 👍',0,25,40,'#151515',0,'800 ')})}
 label3(n<.5?'Yesterday, 9:00 ☀️':'Yesterday, 23:00 🌙',n<.5?C((r-.1)/.3):1)});
// C: 1905 silent film. Title card, then the porch at night: a boy sets his drink (stick in it) on the rail and runs inside
sh(T('b1')-.2,(t,r)=>{const k=eio(C((r-1.2)/2.4));cam(lerp(560,600,k),lerp(1150,1080,k),lerp(1.3,1.05,k),t,.2+Math.sin(t*30)*.0);
 oldPorch3(t,{night:1,door:r>2.6?C((r-2.6)/.4):0});
 const bw=C((r-1.2)/1.0),put=r>2.2;
 if(r<3.0)sm(lerp(120,560,eo(bw))+(r>2.4?lerp(0,-260,eo(C((r-2.4)/.6))):0),1720,.72,Object.assign({t,walk:(r<2.2||r>2.4)?t:null,eyes:'open',brow:'up',mouth:'smile',look:[r>2.4?-1:1,0],armR:put?90:60,bendR:put?-20:-90,holdR:put?null:(x,y)=>sodaCup3(x,y+10,.5,{}),armL:20,flip:r>2.4},BOY));
 if(put)sodaCup3(640,1128,.62,{});
 silentFilm3(t,1);interTitle3(['1905','An 11-year-old','forgets his drink','outside.'],C(r/.25)*(1-C((r-1.15)/.15)),t,{big:1})});
// D: dawn, frost. Push into the cup: frozen solid. The boy runs out, pulls the stick: a frozen pop
sh(T('b2')-.1,(t,r)=>{const k=eio(C(r/1.3)),b=eio(C((r-1.5)/1.0));cam(lerp(640,560,b),lerp(1060,1120,b),lerp(2.0,1.15,b),t,.2);
 oldPorch3(t,{night:.15,frost:1});
 const lift=C((r-2.0)/.4);
 if(r>1.3)sm(lerp(200,480,eo(C((r-1.3)/.7))),1720,.72,Object.assign({t,walk:r<2.0?t:null,eyes:lift>.5?'wide':'open',brow:'up',mouth:lift>.5?'o':'smile',look:[1,-.3],armR:lift>0?lerp(60,150,lift):60,bendR:-10,holdR:lift>0?(x,y)=>popsicle3(x,y+20,.5,{col:'#d8406a',rot:.1}):null,armL:20},BOY));
 if(lift<.1)sodaCup3(640,1128,.62,{frozen:1});else sodaCup3(640,1128,.62,{frozen:0});
 if(r>2.3)sparkles(560,860,C((r-2.3)/.8),10,160,'#ffffff');
 silentFilm3(t,1)});
// E: title card '1924: patented', then the film burns into colour: a giant pop on a stick spins in
sh(T('b3')-.1,(t,r)=>{const col=C((r-1.0)/.6);cam(540,1000,lerp(1.0,1.08,eo(C(r/2.4))),t,.2);
 X.save();X.setTransform(1,0,0,1,0,0);const g=X.createRadialGradient(540,900,50,540,900,1100);g.addColorStop(0,'#ffe9a8');g.addColorStop(1,'#ff8a5a');X.fillStyle=g;X.fillRect(0,0,1080,1920);rays(540,900,t,'255,255,255',.25,14,1600);X.restore();
 const sp=eo(C((r-.9)/.6));popsicle3(540,1290,lerp(.6,1.6,sp),{col:'#ff4f7a',rot:Math.sin(t*2)*.08+(1-sp)*1.2});
 for(let i=0;i<5;i++){const a=t*.8+i*1.26;popsicle3(540+Math.cos(a)*330,1050+Math.sin(a)*380,.5,{col:['#ffd23f','#5ac8b0','#7a8cff','#ff8a3a','#9ae04a'][i],rot:a})}
 silentFilm3(t,1-col);
 if(col>0&&col<1){X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=Math.sin(col*Math.PI)*.8;const bg=X.createRadialGradient(540,960,0,540,960,lerp(100,1400,col));bg.addColorStop(0,'rgba(255,240,200,0)');bg.addColorStop(.8,'rgba(255,170,60,.9)');bg.addColorStop(1,'rgba(40,10,0,0)');X.fillStyle=bg;X.fillRect(0,0,1080,1920);X.restore()}
 interTitle3(['1924','Patented.','The Popsicle.'],C(r/.2)*(1-C((r-.85)/.15)),t,{big:1});
 if(r>1.4)label3('The Popsicle, 1924 📜',C((r-1.4)/.3))});
// F: today 9:00, sunny garden: you peg the washing, hands full, and voice-note Memopai (step 1); the jeans fly into the phone
const F0=T('s1')-.2,FC=2.5;
sh(F0,(t,r)=>{cam(lerp(500,560,eo(C(r/FC))),lerp(1120,1060,eo(C(r/FC))),lerp(1.0,1.14,eio(C(r/FC))),t,.2);
 frostGarden3(t,{});washLine3(t,{items:ITEMS.filter(i=>i.k!='towel')});basket(760,1700,.9,1);
 sm(430,1770,.96,Object.assign({t,eyes:'open',brow:'up',mouth:'open',talk:r>.6?t:null,look:[.5,-.2],jumper:'#2f8f83',armR:150,bendR:-140,holdR:(x,y)=>phoneH(x,y,.2,1),armL:60,bendL:-40,holdL:(x,y)=>jeans3(x,y,.32,{flop:1,t})},YOU));
 if(r>1.0)sparkles(520,900,C((r-1.0)/.8),10,140,'#7cf0a0');
 steps3(1,C((r-.3)/.3),{labels:['You voice-note Memopai 🎤','16:00: it pings ⏰','Washing in, soft ✅']})});
sh(F0+FC,(t,r)=>{NOFX=1;X.fillStyle='#1d2a40';X.fillRect(-500,-500,2200,3000);for(let k=0;k<20;k++){X.globalAlpha=.08;circ((k*197)%1080,(k*331+t*40)%1920,30+(k%4)*20,'#7cf0a0',0)}X.globalAlpha=1;
 const q=r+.4;phoneUI(540,980,1.0,q,{list:[{a:0,me:1,voice:1,dur:'0:03',pl:C(q/.8),time:'09:02'},{a:.35,me:1,text:'At 4, remind me: bring the washing in 🧺',time:'09:02'},{a:1.0,me:0,text:'✅ Got it! Today · 16:00 🧺',time:'09:02'}]});
 steps3(1,1,{labels:['You voice-note Memopai 🎤','16:00: it pings ⏰','Washing in, soft ✅']})});
// G: 16:00 dusk: the reminder lands (step 2), you unpeg everything into the basket before the frost (step 3)
sh(T('s2')-.1,(t,r)=>{const k=eio(C(r/3.2));cam(lerp(620,520,k),lerp(1060,1100,k),lerp(1.15,1.0,k),t,.2);
 frostGarden3(t,{dusk:.8});const took=C((r-1.4)/1.6);
 washLine3(t,{items:ITEMS.filter((i,j)=>i.k!='towel'&&j/5>=took)});basket(700,1700,.9,took>.3);
 sm(lerp(380,520,took),1770,.96,Object.assign({t,walk:took>0&&took<1?t:null,eyes:r>.3&&r<1.3?'wide':'happy',brow:'up',mouth:r>1.3?'grin':'o',look:[.4,-.4],jumper:'#2f8f83',armR:r>1.3?160:120,bendR:r>1.3?-20:-120,holdR:r<1.3?(x,y)=>phoneH(x,y,.2,1):null,armL:r>1.3?150:20,bendL:-20,holdL:r>1.6?(x,y)=>jeans3(x,y,.3,{flop:1,t}):null},YOU));
 if(r<1.4)notif(338,C((r-.15)/.3)*(1-C((r-1.15)/.2)),'Memopai','⏰ 16:00 · Bring the washing in 🧺');
 else steps3(r>2.4?3:2,C((r-1.4)/.3),{labels:['You voice-note Memopai 🎤','16:00: it pings ⏰','Washing in, soft ✅']})});
// H: PAYOFF = frame 1 reversed: same frosty morning, empty line, you flop your SOFT jeans, your daughter laughs with an ice pop
sh(T('p1')-.3,(t,r)=>{const k=eio(C(r/2.4));cam(lerp(620,540,k),lerp(1240,1110,k),lerp(1.3,1.0,k),t,.25);
 frostGarden3(t,{frost:1});washLine3(t,{items:ITEMS,empty:1});
 sm(320,1740,.72,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[1,-.2],armR:120,bendR:-90,holdR:(x,y)=>popsicle3(x,y+20,.36,{col:'#ff4f7a',rot:-.2}),armL:30},KID));breath3(360,1740-.72*700,t,1);
 sm(700,1790,.95,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[-.6,0],pj:'#d86b5a',armR:150,bendR:-30,holdR:(x,y)=>jeans3(x,y,.42,{flop:1,t:t*1.3}),armL:40,bendL:-30},YOU));
 if(r>1.4)sparkles(640,900,C((r-1.4)/.8),8,180,'#ffd23f');
 if(r>.4)label3('You, sorted 😌',C((r-.4)/.3))});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,2.2,0));
