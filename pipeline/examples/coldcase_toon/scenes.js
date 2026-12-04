// 2026-12-04 16:00 POLICEMAN — "He borrowed a ladder in 2014. The police opened a cold case." (Officer Gary toon, cold-case noir parody)
const TOM={hair:'buzz',hairc:'#4a2a18',cap:'#e2574c',skin:'#e8b48a',hand:'#e8b48a',shirt:'#f2a03d',pants:'#34507a',shoes:'#f4f4f4'};
const KOS={hair:'bun',hairc:'#d9d9d9',skin:'#f2c49c',hand:'#f2c49c',shirt:'#c96aa0',cardigan:1,glasses:1,pants:'#5a4a7a'};
function tom(x,y,s,o={}){toon(x,y,s,Object.assign({},TOM,o))}
function kos(x,y,s,o={}){toon(x,y,s,Object.assign({},KOS,o))}
function desk(t,steam=1){rr(-200,1330,1480,60,10,'#5a3a22',8);rr(-200,1390,1480,600,0,'#3e2816',0);
 rr(150,1250,150,90,8,'#e7c47c',5);rr(170,1235,150,90,8,'#d8b26a',5);
 rr(350,1235,60,90,10,'#f4f4f4',5);if(steam)for(let k=0;k<3;k++){X.globalAlpha=.35;line([[365+k*15,1225-((t*60+k*30)%60)],[375+k*15,1180-((t*60+k*30)%60)]],5,'#fff');X.globalAlpha=1}
 line([[930,1330],[930,1180],[880,1150]],10,'#222');path(()=>{X.moveTo(820,1150);X.lineTo(940,1150);X.lineTo(920,1110);X.lineTo(840,1110);X.closePath()},'#2d6a4a',6);
 X.save();X.globalCompositeOperation='screen';X.globalAlpha=.25;ell(880,1300,130,30,'#ffe2a0',0);X.restore()}
function heldLadder(x,y,s,t){X.save();X.translate(x,y);X.rotate(-1.45+Math.sin(t*10)*.03);ladderT(0,260*s,s,{});X.restore()}
// A — 2014 sepia flashback: Mrs Kos hands it over, he walks off with the ladder waving
sh(0,(t,r)=>{const w=eo(C((r-.3)/3.2));const mx=lerp(520,700,w);cam(lerp(520,640,w),1210,lerp(1.5,1.42,eo(C(r/3))),t,.25);
 dawnStreet(t,{});kos(lerp(400,430,w),1440,.58,{t,eyes:'happy',mouth:'smile',armR:-120+Math.sin(t*8)*25});
 tom(mx,1450,.6,{t,walk:r>.3&&w<1?t:null,eyes:'happy',mouth:r>3.4?'open':'grin',talk:r>3.5?t:null,armL:-160+Math.sin(t*9)*20,holdR:(x,y)=>heldLadder(x-10,y-20,.5,t)});
 sepia(t,1);X.setTransform(1,0,0,1,0,0);if(r>.4&&r<3.4)tag(540,330,'2014 📼','#f4e1b0',C((r-.4)/.25));if(r>3.5)tag(540,330,'“BACK TOMORROW!” 👋','#f4e1b0',C((r-3.5)/.25))});
// B — calendar years fly 2014 -> 2025, pull back into the cold-case room
sh(T('h3'),(t,r)=>{const yr=Math.floor(lerp(2014,2025.99,eo(C(r/1.8))));const pb=eo(C((r-.2)/2.2));cam(lerp(560,560,pb),lerp(780,1000,pb),lerp(2.6,1.15,pb),t,.2);
 coldRoom(t,{});evidenceBoard(560,800,.85,{n:2,str:.2});rr(470,640,180,0,0,null,0);
 // big wall calendar in front of the board
 X.save();X.globalAlpha=1-C((r-1.9)/.4);rr(450,620,220,260,10,'#fff',7);rr(450,620,220,70,10,'#c0392b',7);txt(String(yr),560,800,70,'#151515',0);
 for(let k=0;k<3;k++){const ph=((r*6+k*.33)%1);if(r<1.9){X.save();X.translate(560+ph*420*(k%2?1:-1),760-ph*300);X.rotate(ph*3*(k%2?1:-1));X.globalAlpha=1-ph;rr(-80,-90,160,180,6,'#f7f4ea',4);X.restore()}}X.restore();
 desk(t);gary(560,1440,.55,{t,eyes:'sleepy',mouth:'flat',armR:-100,holdR:(x,y)=>{rr(x-14,y-30,28,36,6,'#f4f4f4',4)}});
 X.setTransform(1,0,0,1,0,0);if(r>.3)tag(540,330,r>1.9?'COLD CASE #2014 🗂️':'11 YEARS LATER ⏳','#ffe14d',C((r-.3)/.25))});
// C — Gary slams the desk in front of the board, rookie flinches
function shotC(t,r,cv){const pi=cv?1:eo(C(r/2.4));cam(lerp(560,540,pi),lerp(1060,1020,pi),cv?1.18:lerp(1.05,1.3,pi),t,.3);coldRoom(t,{});evidenceBoard(540,780,.85,{n:cv?6:2,str:cv?1:.3,big:cv?1:0});
 const sl=!cv&&r>1.9&&r<2.2;toon(770,1420,.5,Object.assign({t,eyes:sl?'wide':'happy',mouth:sl?'o':'smile',flip:1,armR:-100,holdR:(x,y)=>{rr(x-20,y-30,40,50,4,'#fff8d0',4);line([[x-12,y-10],[x+10,y-10]],3,'#888')}},ROOK));
 gary(520,1500,.66,{t,eyes:'angry',mouth:cv?'buck':'scream',talk:!cv&&r<3.6?t:null,armR:cv?-160:(r<1.9?-150:-40),armL:-30});desk(t);
 if(sl)SHK=10;X.setTransform(1,0,0,1,0,0);if(!cv&&r>.3)tag(540,330,'MISSING: 1 LADDER 🔍','#ffe14d',C((r-.3)/.25))}
sh(T('g1'),(t,r)=>shotC(t,r,0));
// D — board fills: polaroids pin in, red string races between them, the spool runs out
sh(T('s1'),(t,r)=>{const pn=eo(C(r/3.6));cam(lerp(420,660,pn),lerp(880,920,pn),1.45,t,.2);coldRoom(t,{});
 evidenceBoard(540,780,.85,{n:6,pin:r*1.4,str:C((r-.6)/2.4)});
 const out=r>3.0;gary(lerp(360,720,pn),1400,.55,{t,eyes:out?'sad':'squint',mouth:out?'flat':'o',armR:-150,holdR:(x,y)=>{circ(x,y-20,26,'#a7774a',4);circ(x,y-20,9,'#5a3a1a',0);if(!out)line([[x,y-20],[x+40,y-140]],4,'#d42a2a')}});
 X.setTransform(1,0,0,1,0,0);if(r>2.9)tag(540,330,'RED STRING: 0 m (2019) ❌','#ff8a7a',C((r-2.9)/.25))});
// E — garage raid: Tom ON the ladder changing a bulb; Gary bursts in
function garageShot(t,r,mode){// mode 0 wide raid, 1 Tom close, 2 Gary close
 if(mode==0){const wp=eo(C(r/.6));cam(lerp(780,600,eo(C((r-.3)/.8))),lerp(1100,1080,wp),lerp(1.35,1.2,wp),t,.35)}
 else if(mode==1)cam(560,lerp(1190,1170,r),lerp(1.5,1.7,eo(C(r/1.4))),t,.3);
 else cam(lerp(740,760,r),lerp(1420,1400,r),lerp(1.4,1.6,eo(C(r/1.6))),t,.3);
 garage(t,{});ladderT(560,1560,.95,{tag:1});
 const bulb=mode==0&&r<.5;tom(560,1560-80*.95*3,.55,{t,eyes:mode==0?'wide':(mode==1?'happy':'sleepy'),mouth:mode==1?'grin':'o',talk:mode==1&&r<1.3?t:null,sweat:mode!=1,armR:mode==0?160:-170,armL:mode==0?-160:-30,
  holdR:mode==1?null:(x,y)=>{circ(x,y-26,20,'#fff7c2',4);glow(x,y-26,60,'255,240,160',.5)}});
 const gin=mode==0?eo(C(r/.45)):1;gary(mode==1?1150:lerp(1200,780,gin),1640,.7,{t,flip:1,eyes:mode==2?'sleepy':'angry',mouth:mode==2?'flat':'scream',talk:(mode==0&&r>.3&&r<1.8)||(mode==2&&r<1.5)?t:null,armR:mode==2?-60:-95});
 if(mode==0&&r>.4&&r<.55)SHK=10;
 X.setTransform(1,0,0,1,0,0);if(mode==0&&r>.6)tag(540,330,'RAID: HIS GARAGE 🚨','#ffe14d',C((r-.6)/.25));if(mode==2&&r>.2)tag(540,330,'2014 · 2015 · 2016 ... 📅','#ff8a7a',C((r-.2)/.25))}
sh(T('g2'),(t,r)=>garageShot(t,r,0));
sh(T('m1'),(t,r)=>garageShot(t,r,1));
sh(T('g3'),(t,r)=>garageShot(t,r,2));
// F — chat: Gary sets the reminder for Tom; invite; accepted
sh(T('s2'),(t,r)=>{cam(540,960,1,t,.2);burst('#16323a','#24494f',t*.3);NOFX=1;
 phoneUI(540,930,1.16,r,{typing:r>1.2&&r<1.8,list:[{a:.2,me:1,text:"Tomorrow at 9:00, remind Tom: return Mrs Kos's ladder 🏠",time:'17:42'},{a:1.8,me:0,text:'✅ Invite sent to Tom 👋',time:'17:42'},{a:3.3,me:0,text:'✓ Tom accepted. Tomorrow · 09:00',time:'17:44'}]})});
// G — 09:00: the ping in the garage, then tracking as he carries it down the street; Mrs Kos hugs her ladder
sh(T('s3'),(t,r)=>{if(r<1.4){cam(lerp(540,560,r),lerp(1330,1310,r),1.4,t,.2);garage(t,{});ladderT(700,1560,.95,{tag:1});
  tom(470,1560,.62,{t,eyes:'wide',mouth:'o',armR:-170,holdR:(x,y)=>{glow(x,y-30,110,'130,240,160',.6);rr(x-22,y-70,44,76,10,'#1b1b1f',3);rr(x-17,y-64,34,62,5,'#bff3c8',0)}});
  X.setTransform(1,0,0,1,0,0);notif(338,C(r/.25),'Memopai',"⏰ 09:00 · Return Mrs Kos's ladder 🏠");return}
 const k=r-1.4,w=eo(C(k/1.8));const mx=lerp(760,DSX(0)+200,w);cam(lerp(700,DSX(0)+160,w),1210,1.45,t,.3);dawnStreet(t,{});
 const hug=k>1.8;kos(DSX(0)+60,1440,.58,{t,eyes:'happy',mouth:hug?'grin':'o',armL:hug?-100:-30,armR:hug?100:-160});
 if(!hug)tom(mx,1450,.6,{t,walk:t,eyes:'happy',mouth:'smile',holdR:(x,y)=>heldLadder(x-10,y-20,.42,t)});else{ladderT(DSX(0)+110,1460,.42,{rot:.15});tom(DSX(0)+260,1450,.6,{t,eyes:'happy',mouth:'grin',armR:-150+Math.sin(t*8)*20});sparkles(DSX(0)+90,1260,C((k-1.8)/.8),10,160,'#ff8ccf')}
 X.setTransform(1,0,0,1,0,0);if(k>.3)tag(540,330,hug?'RETURNED ✓ (11 YEARS LATE)':'09:05 · ON HIS WAY 🏠','#8ff07a',C((k-.3)/.25))});
// H — case closed stamp; Gary pulls the next file from the box
sh(T('s4'),(t,r)=>{const pb=eo(C(r/2.6));cam(lerp(560,600,pb),lerp(1080,1040,pb),lerp(1.25,1.4,pb),t,.25);coldRoom(t,{});evidenceBoard(540,780,.85,{n:6,str:1});
 X.save();X.translate(540,780);X.rotate(-.18);X.globalAlpha=C((r-.25)/.15);rr(-260,-60,520,120,12,null,12);X.strokeStyle='#c0392b';X.lineWidth=12;X.strokeRect(-260,-60,520,120);txt('CASE CLOSED',0,30,74,'#c0392b',0);X.restore();
 if(r>.25&&r<.35)SHK=8;
 gary(lerp(420,640,eo(C((r-1.2)/1.2))),1480,.64,{t,eyes:'happy',mouth:'grin',walk:r>1.2&&r<2.4?t:null,armR:r>2.2?-150:-40,holdR:r>2.2?(x,y)=>{rr(x-40,y-50,80,60,6,'#d8b26a',4)}:null});desk(t);
 X.setTransform(1,0,0,1,0,0)});
// I — close: the next file: MUM'S LUNCHBOX · BORROWED BY: GARY · 2009; he sweats, then reaches for his phone
sh(T('g4'),(t,r)=>{const op=eo(C(r/.6));cam(lerp(520,530,r/4),lerp(1000,1040,r/4),lerp(1.15,1.35,eo(C(r/3))),t,.2);coldRoom(t,{});
 gary(680,1520,.62,{t,eyes:r>1.2?'wide':'squint',mouth:r>1.2?'o':'flat',sweat:r>1.6,talk:r<3.8?t:null,flip:1,armR:r>3?-170:-60,holdR:r>3?(x,y)=>{glow(x,y-30,100,'130,240,160',.5);rr(x-22,y-70,44,76,10,'#1b1b1f',3);rr(x-17,y-64,34,62,5,'#bff3c8',0)}:null});
 caseFile(430,1000,1.0,{open:op,title:'COLD CASE #2009',lines:["MUM'S LUNCHBOX",'BORROWED BY:','GARY 😳','2009'],photo:()=>lunchbox(0,-10,.9)});
 X.setTransform(1,0,0,1,0,0)});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotC(t,2.5,1));
