// 2026-11-28 18:00 FUN FACT 2 — "'Mum... why is the cat covered in sticky notes?'" (look3 opener + CHALKBOARD LECTURE look7chalk)
const YOU={hair:'curl',hairc:'#3b2416',col:'#f0c49a',lashes:1,jumper:'#2f8f86'};
const KID={hair:'bun',hairc:'#7a3d1a',col:'#f0c49a',lashes:1,jumper:'#ffb02e'};
function phoneH(hx,hy,rot=-.15,on=0){X.save();X.translate(hx,hy-30);X.rotate(rot);if(on)glow(0,0,130,'130,240,160',.45);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,on?'#25d366':'#3a4a66',0);X.restore()}
function living(t,o={}){proom(t,{win:600,plant:980,frame:[200,640],wall:o.warm?'#fbe3c6':'#f2dcc6',wall2:o.warm?'#f0c99c':'#e3c3a6'});
 // shelf with books + a picture row for depth
 rr(860,520,300,22,6,'#8a5e34',4);for(let i=0;i<6;i++)rr(870+i*40,420+(i%2)*14,32,100-(i%2)*14,4,['#e0453a','#3a7fd0','#ffd23f','#5aa060','#a05ac8','#ff8a3d'][i],3);
 rr(-160,1340,1400,40,0,'rgba(0,0,0,.05)',0);
 // rug
 X.save();X.globalAlpha=.9;X.fillStyle='#c85a54';X.beginPath();X.ellipse(540,1560,520,90,0,0,7);X.fill();X.strokeStyle='#f3d8a0';X.lineWidth=10;X.beginPath();X.ellipse(540,1560,470,70,0,0,7);X.stroke();X.restore();
 // a bird outside the window
 const bx=((t*90)%900)+80;X.save();X.translate(bx,560+Math.sin(t*2)*10);X.strokeStyle='#333';X.lineWidth=4;X.beginPath();X.moveTo(-14,0);X.quadraticCurveTo(-7,-10+Math.sin(t*18)*6,0,0);X.quadraticCurveTo(7,-10+Math.sin(t*18)*6,14,0);X.stroke();X.restore()}
// A: HOOK. The kid walks in, stops, points at the cat wearing your to-do list; you freeze, a note in your hand
function shotA(t,r,lab=1){const kw=eo(C(r/1.1));cam(lerp(560,540,eo(r/2.4)),lerp(1080,1180,eo(r/2.4)),lerp(.92,1.08,eio(C(r/2.4))),t,.3);
 living(t);psofa(540,1330,1.0,'#5a7fb5','#4a6a9a');
 noteCat3(560,1560,.9,{t});
 sm(lerp(-80,270,kw),1800,.74,Object.assign({t,walk:r<1.1?t:null,talk:r>.1&&r<2.3?t:null,brow:'up',mouth:'o',look:[.7,.1],armR:r>1.0?lerp(30,120,C((r-1)/.2)):30,bendR:-10,armL:20},KID));
 sm(820,1800,.98,Object.assign({t,eyes:r>1.2?'wide':'open',brow:r>1.2?'worried':'flat',mouth:r>1.2?'o':'smile',sweat:r>1.5,look:[-.6,.2],armL:110,bendL:-40,holdL:(x,y)=>stickyNote3(x,y-30,.5,.2,'#b8f28a','KEYS?'),armR:20,bendR:-10},YOU));
 if(lab)label3('You, Monday 😅',C((r-.15)/.3));}
sh(0,(t,r)=>shotA(t,r));
// B: the fridge is FULL of notes (one drops), pan right to you sticking one more on the cat's head; cat glares
sh(T('f1')-.1,(t,r)=>{const pan=eio(C((r-.6)/1.2));cam(lerp(360,640,pan),lerp(1000,1120,pan),lerp(1.12,1.0,pan),t,.3);
 proom(t,{wall:'#e8f1ec',wall2:'#cfe0d6',floor:'#d9c3a0',floor2:'#b89a74'});
 for(let i=0;i<5;i++){rr(-200+i*140,420,120,180,8,'#f7f7f2',4);}rr(-220,600,760,30,6,'#8a5e34',4);
 fridge3(330,1640,1.15,{});
 for(let i=0;i<16;i++){const nx=200+(i%4)*90,ny=930+Math.floor(i/4)*130;stickyNote3(nx,ny,.6,(chRnd(i)*.5),['#ffe45c','#ff9ec4','#9fe0ff','#b8f28a'][i%4],['MILK','GYM','PAY 💡','TAX','BINS','VET','GRAN','CAR'][i%8])}
 const fall=C((r-.3)/1.0);stickyNote3(470,lerp(1440,1720,fall*fall),.6,fall*3,'#ffb86b','DENTIST');
 noteCat3(820,1690,.78,{t,brow:'angry'});
 const wk=eo(C((r-.4)/1.2));sm(lerp(420,640,wk),1840,1.0,Object.assign({t,walk:r>.4&&r<1.6?t:null,eyes:'open',brow:'flat',mouth:'smirk',look:[.6,0],armR:lerp(40,135,C((r-1.6)/.3)),bendR:-30,holdR:(x,y)=>{if(r<2.0)stickyNote3(x,y-20,.5,.1,'#ffe45c','MORE')},armL:20},YOU));
 if(r>2.0)stickyNote3(820,1240,.56,-.2,'#ffe45c','MORE');
 label3('The fridge: full 🧊',C((r-.1)/.3));});
// C: CHALKBOARD. Whip to a classroom board, camera pans as the study draws itself: 2015, students, two lists of words
const BOARD={x0:-300,x1:1380,y0:300,y1:1480};
sh(T('b1')-.15,(t,r)=>{cam(lerp(470,610,eio(C(r/4.6))),lerp(900,960,eo(C(r/4.6))),lerp(1.06,.98,eo(C(r/4.6))),t,.15);
 chalkBoard(t,BOARD);
 chText('A 2015 STUDY',540,450,76,C((r-.1)/.6),CH_Y);
 chLine([[330,505],[750,505]],C((r-.6)/.4),7,CH_Y,61);
 for(let i=0;i<3;i++){const d=.9+i*.35;chDesk(300+i*220,1330,.85,C((r-d)/.4));chFigure(300+i*220-10,1250,.62,C((r-d-.1)/.5),{sit:1,arm:140,hair:i==1})}
 chFile(420,760,.9,C((r-2.2)/.7),'LIST 1');chFile(700,760,.9,C((r-2.8)/.7),'LIST 2');
 chText('words to learn',560,975,46,C((r-3.4)/.5),CH_W);
 docChip('🧪 Psychological Science · 2015',C((r-.2)/.3))});
// D: half of them SAVE list 1 first: floppy pops, arrow into a chalk computer; the others don't. Push-in on the save icon
sh(T('b2')-.1,(t,r)=>{cam(545,lerp(960,900,eo(C(r/3))),lerp(.98,1.1,eio(C(r/3))),t,.15);
 chalkBoard(t,BOARD);
 chLine([[540,360],[540,1440]],1,6,'rgba(246,244,232,.5)',71);
 chText('SAVED IT',330,470,60,C(r/.4),CH_Y);chText("DIDN'T",760,470,60,C((r-.3)/.4),CH_W);
 chFile(330,800,.85,1,'LIST 1',CH_Y);chFile(760,800,.85,1,'LIST 1');
 chSave(330,600,.8,C((r-.6)/.5));chArrow(330,920,330,1130,C((r-1.0)/.5),CH_Y);
 // chalk computer
 X.save();chLine([[220,1140],[440,1140],[440,1290],[220,1290],[220,1140]],C((r-1.2)/.5),8,CH_Y,73);chLine([[330,1290],[330,1340],[270,1360],[390,1360]],C((r-1.4)/.4),7,CH_Y,75);X.restore();
 if(r>1.7)chStamp('SAVED ✓',330,1215,44,C((r-1.7)/.3),CH_Y,-.06);
 chLine([[700,1180],[820,1300]],C((r-1.9)/.3),10,'#ff8a8a',77);chLine([[820,1180],[700,1300]],C((r-2.05)/.3),10,'#ff8a8a',79);
 chFigure(lerp(1100,860,eo(C(r/1.2))),1400,.7,1,{walk:r<1.2?t:null,arm:lerp(40,150,C((r-1.2)/.3))})});
// E: the result: bars for 'remembered from list 2'. Saved = taller. Crane up from the bars to the stamp
sh(T('b3')-.1,(t,r)=>{cam(540,lerp(1080,960,eio(C(r/2.4))),lerp(1.1,1.0,eo(C(r/2.4))),t,.15);
 chalkBoard(t,BOARD);
 chText('REMEMBERED FROM LIST 2',540,560,52,C(r/.6)*(1-C((r-1.2)/.2)),CH_W);
 chLine([[180,1300],[900,1300]],C(r/.3),8,CH_W,81);
 chBar(360,1300,190,430,C((r-.3)/.8),CH_Y,'MORE');chBar(720,1300,190,280,C((r-.5)/.8),CH_W,'');
 chText('saved first',360,1360,46,C((r-.4)/.4),CH_Y);chText("didn't save",720,1360,46,C((r-.6)/.4),CH_W);
 if(r>1.3)chStamp('SAVE ONE = ROOM FOR THE NEXT',540,600,40,C((r-1.3)/.3),CH_O,-.04);
 docChip('Storm & Stone, UC Santa Cruz',C((r-.1)/.3))});
// F: back home, sofa. You voice-note Memopai and the notes peel off the cat and fly INTO the phone
const F0=T('s1')-.15,FC=2.3;
sh(F0,(t,r)=>{cam(lerp(500,560,eo(C(r/FC))),lerp(1120,1060,eo(C(r/FC))),lerp(1.0,1.1,eio(C(r/FC))),t,.2);
 living(t);psofa(540,1330,1.0,'#5a7fb5','#4a6a9a');
 sm(380,1640,.98,Object.assign({t,sit:1,eyes:'open',brow:'up',mouth:r>.3?'open':'smile',talk:r>.3?t:null,look:[.5,-.2],armR:150,bendR:-140,holdR:(x,y)=>phoneH(x,y,.2,1),armL:30,bendL:-20},YOU));
 noteCat3(720,1500,.82,{t,fly:C((r-.5)/1.6),tx:470,ty:1060,eyes:r>1.6?'happy':'open'});
 if(r>1.2)sparkles(470,1060,C((r-1.2)/.8),10,140,'#7cf0a0');
 label3('Voice note 🎙️',C((r-.1)/.3));});
sh(F0+FC,(t,r)=>{NOFX=1;X.fillStyle='#24323a';X.fillRect(-500,-500,2200,3000);for(let k=0;k<20;k++){X.globalAlpha=.08;circ((k*197)%1080,(k*331+t*40)%1920,30+(k%4)*20,'#7cf0a0',0)}X.globalAlpha=1;
 const q=r+.5;phoneUI(540,860,1.0,q,{list:[{a:0,me:1,voice:1,dur:'0:03',pl:C(q/.8),time:'18:02'},{a:.3,me:1,text:'Remind me Thursday at 9: book the dentist',time:'18:02'},{a:.9,me:0,text:'✅ Got it! Thu 3 Dec · 09:00 → 📞 Book the dentist',time:'18:02'},{a:1.6,me:1,text:'Every Monday at 7pm: bins out 🗑️',time:'18:03'},{a:2.2,me:0,text:'✅ Every Monday · 19:00 🔁',time:'18:03'}]})});
// G: Thursday 09:00, kitchen table with laptop: the reminder lands, you pick up and call the dentist
sh(T('s2')-.1,(t,r)=>{cam(lerp(600,520,eo(C(r/2.2))),1130,lerp(1.12,1.02,eo(C(r/2.2))),t,.2);
 proom(t,{win:820,plant:110,wall:'#fff1d6',wall2:'#f5d9a8'});glow(860,560,300,'255,240,190',.35);
 wclock(250,600,.85,9,0);
 rr(120,1440,840,40,10,'#9a6b3c',5);rr(160,1480,30,300,6,'#7a4f2c',4);rr(890,1480,30,300,6,'#7a4f2c',4);
 rr(640,1250,190,190,14,'#fff',6);rr(640,1250,190,56,14,'#e0453a',0);txt('THU',735,1278,34,'#fff',0,'900 ');txt('3',735,1375,90,'#151515',0,'900 ');pmug(300,1440,.8,'#ffd23f');
 const call=r>1.0;sm(520,1800,1.0,Object.assign({t,eyes:r>.3&&r<1.0?'wide':'happy',brow:'up',mouth:call?'open':'o',talk:call?t:null,look:[call?.2:-.3,.1],armR:call?150:80,bendR:call?-140:-60,holdR:(x,y)=>phoneH(x,y,call?.3:-.2,1),armL:20},YOU));
 cat3(880,1430,.42,{t,curl:1,purr:1});
 if(r>.25&&r<1.6)notif(338,C((r-.25)/.3)*(1-C((r-1.4)/.2)),'Memopai','📞 Book the dentist · Thu 09:00');
 if(r>1.6)label3('Thursday, 09:00 📞',C((r-1.6)/.2))});
// H: PAYOFF = frame 1 reversed: same living room, warm light, the cat clean and purring on the sofa, the kid strokes it, you with tea, no notes anywhere
sh(T('p1')-.3,(t,r)=>{cam(lerp(540,560,eo(C(r/3))),lerp(1180,1080,eo(C(r/3))),lerp(1.1,.95,eio(C(r/3))),t,.25);
 living(t,{warm:1});glow(900,600,420,'255,220,160',.4);psofa(540,1330,1.0,'#5a7fb5','#4a6a9a');
 cat3(560,1270,.5,{t,curl:1,purr:1});
 sm(300,1800,.74,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.6,-.2],armR:110,bendR:-20+Math.sin(t*5)*12,armL:20},KID));
 sm(800,1800,.98,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[-.5,0],armL:80,bendL:-80,holdL:(x,y)=>pmug(x,y-10,.6,'#e0453a'),armR:20,bendR:-10},YOU));
 if(r>.4)label3('You, sorted 😌',C((r-.4)/.3))});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,1.6,0));
