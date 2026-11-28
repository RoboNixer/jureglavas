// 2026-11-28 16:00 POLICEMAN — "He forgot his court date. So the court came to him." (Officer Gary toon)
// craft ladder: toonlib judge() (wig, robe, jabot, pj+slippers), toon o.wig/o.jabot, skin-tinted ears, lockPhone(day);
// sets here: livingCourt() (court moved into a living room), suburbStreet() (parallax houses), courthouseExt(), courtroom(), judgeBed()
const DEF={hair:'buzz',skin:'#c68a5e',hand:'#c68a5e',shirt:'#e7e1d3',pants:'#7fb8a0',shoes:'#6a5a4a',eyes:'sleepy'};
const SUIT={hair:'buzz',skin:'#c68a5e',hand:'#c68a5e',shirt:'#3b4659',pants:'#2b3342',tie:1,shoes:'#1a1a1a'};
const JURY=[{hair:'bun',shirt:'#c0563f',eyes:'sleepy'},{hair:'afro',skin:'#a8714d',hand:'#a8714d',shirt:'#3f8f6a',eyes:'wide'},{hair:'bald',hairc:'#cfcfcf',shirt:'#8a6bb8',glasses:1,eyes:'sleepy'},{hair:'pinkbun',shirt:'#f2b33d',eyes:'wide'}];
function grade(c,a){X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='multiply';X.fillStyle=`rgba(${c},${a})`;X.fillRect(0,0,1080,1920);X.restore()}
// ---------- props ----------
function bench(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);gshadow(0,0,300,.3);
 rr(-280,-330,560,330,14,'#8a5a32',8);rr(-260,-310,520,40,8,'#a8703f',0);for(let k=0;k<3;k++)rr(-240+k*170,-250,140,220,8,'#7a4d2a',5);
 rr(-300,-360,600,46,10,'#6e4424',8);circ(0,-170,52,'#f2c94c',6);txt('⚖️',0,-152,58,'#000',0);
 if(o.note){X.save();X.translate(170,-300);X.rotate(.12);rr(-70,-62,140,124,4,'#ffe866',4);txt('BRING',0,-18,30,'#333',0);txt('GAVEL!',0,22,30,'#c0392b',0);X.restore()}
 X.restore()}
function flag(x,y,s,t){X.save();X.translate(x,y);X.scale(s,s);line([[0,0],[0,-620]],12,'#5a4a3a');circ(0,-630,16,'#f2c94c',5);
 path(()=>{X.moveTo(6,-600);for(let k=0;k<=10;k++)X.lineTo(6+k*26,-600+Math.sin(t*4+k*.7)*10);X.lineTo(266,-420+Math.sin(t*4+7)*10);for(let k=10;k>=0;k--)X.lineTo(6+k*26,-420+Math.sin(t*4+k*.7)*10);X.closePath()},'#24346b',6);
 txt('⚖',136,-490,64,'#f2c94c',0);X.restore()}
function tvset(x,y,s,t){X.save();X.translate(x,y);X.scale(s,s);rr(-170,-10,340,60,8,'#6b4a2e',6);rr(-200,-250,400,240,14,'#1b1b22',8);const g=X.createLinearGradient(0,-235,0,-25);g.addColorStop(0,'#355a9a');g.addColorStop(1,'#1d2f58');X.fillStyle=g;X.fillRect(-182,-232,364,204);X.globalAlpha=.4+.2*Math.sin(t*9);circ(-40,-140,60,'#9fd0ff',0);X.globalAlpha=1;X.restore()}
function kchair(x,y,s){X.save();X.translate(x,y);X.scale(s,s);rr(-70,-260,140,40,10,'#c99a62',6);line([[-60,-230],[-60,0]],12,'#8a6238');line([[60,-230],[60,0]],12,'#8a6238');rr(-80,-120,160,26,8,'#b5854f',6);X.restore()}
function frameP(x,y,w,h,c){rr(x-w/2,y-h/2,w,h,6,'#7a5230',6);rr(x-w/2+12,y-h/2+12,w-24,h-24,3,c,0);ell(x,y+h*.12,w*.22,h*.18,'rgba(255,255,255,.35)',0)}
function shelf(x,y){rr(x-120,y-260,240,520,8,'#8a5a32',7);for(let k=0;k<4;k++){rr(x-110,y-240+k*125,220,14,3,'#6e4424',0);for(let b=0;b<6;b++)rr(x-100+b*34,y-226+k*125-70+((b*7)%3)*8,26,70-((b*7)%3)*8,3,['#c0563f','#3f8f6a','#e2b33d','#4a6ab0','#8a6bb8','#e07a5f'][(b+k)%6],3)}}
function plantPot(x,y,s,t){X.save();X.translate(x,y);X.scale(s,s);for(let k=0;k<7;k++){const a=-Math.PI/2+(k-3)*.32+Math.sin(t*1.5+k)*.04;path(()=>{X.moveTo(0,-60);X.quadraticCurveTo(Math.cos(a)*90,-60+Math.sin(a)*120,Math.cos(a)*170,-60+Math.sin(a)*200)},null,16,'#3f8f4a')}path(()=>{X.moveTo(-60,-70);X.lineTo(60,-70);X.lineTo(44,0);X.lineTo(-44,0);X.closePath()},'#c0563f',6);X.restore()}
function scroll(x,y,len,t){// unrolled list of broken promises across the floor
 X.save();X.translate(x,y);rr(0,-40,len,80,6,'#f5ecd2',5);const L=["Mar 3: 'I'll remember next time'","May 12: 'next time, promise'","Jul 7: 'I'll remember next time'","Aug 30: 'definitely next time'","Oct 2: 'I'll remember next time'","Nov 9: 'next time!'"];
 for(let k=0;k<6;k++){const xx=40+k*400;if(xx+380<len)txt(L[k],xx+190,10,27,'#5a3a22',0,'800 ')}ell(len,0,30,52,'#e8dcb8',5);X.restore()}
// ---------- sets ----------
function livingCourt(t,o={}){proom(t,{win:300,lamp:null,wall:'#f0d9bd',wall2:'#dcbf9c',floor:'#b98656',floor2:'#8f6238',curtain:'#3f6fa8',curtain2:'#2f5a8a'});
 // street life outside the window: a car passes, a bird
 X.save();X.beginPath();X.rect(110,280,380,520);X.clip();const cx=((t*260)%1100)-300;rr(cx,700,200,70,24,'#e85d4a',6);circ(cx+45,775,22,'#222',5);circ(cx+155,775,22,'#222',5);bird(200+((t*90)%300),400+Math.sin(t*3)*20,.5,t);X.restore();
 frameP(700,430,170,130,'#9fc7e8');frameP(900,470,120,160,'#e8b49f');shelf(-150,1000);plantPot(1180,1240,1,t);if(o.tv)tvset(540,1240,.9,t);
 X.globalAlpha=.25;ell(560,1500,520,90,'#a33b2b',0);X.globalAlpha=1;rays(300,300,t,'255,240,200',.1,6,1800)}
function suburbStreet(t,off){const g=X.createLinearGradient(0,-400,0,1300);g.addColorStop(0,'#7cc0f2');g.addColorStop(1,'#dff1ff');X.fillStyle=g;X.fillRect(-3000,-3000,9000,4400);clouds(t,260,off*.1);
 X.save();X.translate(off*.35,0);for(let k=-4;k<14;k++){const hx=k*420;ell(hx+200,1180,240,170,'#8cc47a',0)}X.restore();
 for(let k=-3;k<12;k++){const hx=k*520,c=['#e8b07a','#d98a6a','#f1d6a6','#b9c9e0','#e6a3a3'][((k%5)+5)%5];rr(hx,780,440,520,6,c,7);path(()=>{X.moveTo(hx-30,790);X.lineTo(hx+220,600);X.lineTo(hx+470,790);X.closePath()},'#7a3b2a',7);
  for(let w=0;w<2;w++){rr(hx+50+w*230,860,120,120,6,'#fff8e6',6);rr(hx+60+w*230,870,100,100,3,'#9fd3f2',0);line([[hx+110+w*230,870],[hx+110+w*230,970]],5,'#fff8e6')}rr(hx+170,1080,100,220,6,'#5a3a2a',6);circ(hx+250,1190,8,'#f2c94c',3);
  plantPot(hx+420,1300,.6,t)}
 X.fillStyle='#c9c4bb';X.fillRect(-3000,1300,9000,140);X.fillStyle='#e0dbd2';for(let k=-30;k<60;k++)X.fillRect(k*160,1300,6,140);X.fillStyle='#55585e';X.fillRect(-3000,1440,9000,600);X.fillStyle='#f2f2f2';for(let k=-30;k<60;k++)X.fillRect(k*260,1700,140,16);
 for(let k=-2;k<10;k++){const lx=k*700+300;line([[lx,1320],[lx,860]],12,'#3a3f48');ell(lx+40,860,50,16,'#3a3f48',5)}}
function courthouseExt(t){const g=X.createLinearGradient(0,-400,0,1300);g.addColorStop(0,'#f7c98a');g.addColorStop(1,'#fde9c8');X.fillStyle=g;X.fillRect(-3000,-3000,8000,4400);psun(860,380,90,t);
 hills(1150,'#9cc48a',t,0,50,3);rr(-60,520,1200,820,0,'#e9e2d3',8);path(()=>{X.moveTo(-100,540);X.lineTo(540,240);X.lineTo(1180,540);X.closePath()},'#f2ece0',8);txt('COURT',540,500,80,'#6b5a45',0);
 circ(540,360,52,'#fff',6);const a=(t*.0)+Math.PI*1.5;line([[540,360],[540,322]],6);line([[540,360],[572,372]],6);
 for(let k=0;k<6;k++){const cx=40+k*200;rr(cx,580,90,640,6,'#f7f2e8',6);for(let f=0;f<3;f++)line([[cx+22+f*23,600],[cx+22+f*23,1200]],3,'rgba(0,0,0,.12)')}
 rr(400,900,280,320,10,'#6e4424',7);for(let k=0;k<6;k++)rr(-100+k*-0,1220+k*40,1280,40,0,k%2?'#d9d2c3':'#e4ddcf',4)}
function courtroom(t,o={}){X.fillStyle='#7a4f2c';X.fillRect(-3000,-3000,8000,8000);for(let k=-10;k<20;k++){rr(k*180,200,170,1000,6,'#8a5a32',5);rr(k*180+20,240,130,300,6,'#7a4d2a',4);rr(k*180+20,600,130,500,6,'#7a4d2a',4)}
 for(let w=0;w<2;w++){const wx=170+w*740;rr(wx-110,300,220,420,110,'#fdf3d6',8);X.fillStyle='#bfe3ff';X.beginPath();X.roundRect(wx-90,320,180,380,90);X.fill();line([[wx,320],[wx,700]],6,'#fdf3d6')}
 rays(170,420,t,'255,240,200',.12,6,1600);rays(910,420,t,'255,240,200',.12,6,1600);
 circ(540,420,110,'#f2c94c',8);circ(540,420,80,'#24346b',6);txt('⚖',540,450,90,'#f2c94c',0);
 // wall clock
 circ(780,250,58,'#fff',7);const m=o.min||0;line([[780,250],[780,206]],6);line([[780,250],[780+Math.sin(m/60*6.283)*48,250-Math.cos(m/60*6.283)*48]],4,'#c0392b');
 rr(180,780,720,300,16,'#5e3a1f',9);rr(200,800,680,40,8,'#7a4d2a',0);
 X.fillStyle='#9a6a3a';X.fillRect(-3000,1080,8000,1200);for(let r=0;r<3;r++){rr(-120,1200+r*170,560,60,10,'#5e3a1f',7);rr(640,1200+r*170,560,60,10,'#5e3a1f',7)}}
function judgeBed(t){proom(t,{win:780,night:0,wall:'#cfd8ea',wall2:'#b3bfd8',floor:'#8f7a6a',floor2:'#6e5a4a',curtain:'#8a6bb8',curtain2:'#6e539a'});
 rr(80,1060,860,380,24,'#6e4a2e',8);rr(200,1000,260,150,40,'#fff',6);line([[800,1060],[800,900]],16,'#6e4a2e');}
// a 'lying in bed' judge: toon rotated, blanket on top
function judgeSleeping(t,woke){const jy=woke?1360-Math.abs(Math.sin(t*14))*30:1400;judge(330,jy,.62,{t,eyes:woke?'wide':'closed',mouth:woke?'scream':'o',wig:0,hair:'bald',hairc:'#e0e0e0',shirt:'#8fb4e6',jabot:0,noshadow:1,armR:woke?-160:0});
 rr(110,1190,820,240,40,'#e2508a',8);for(let k=0;k<6;k++)circ(200+k*130,1260,10,'#f7a8c8',0);
 X.save();X.translate(800,1010);for(let k=0;k<3;k++){circ(-30,k*30,20,'#f3efe6',5);circ(30,k*30,20,'#f3efe6',5)}ell(0,-20,46,30,'#f3efe6',5);X.restore();
 if(!woke){for(let k=0;k<3;k++)txt('z',470+k*44,1020-k*60-((t*40)%40),60-k*10,'#fff',8)}}
function phoneSmall(x,y,s,rot,on){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);if(on)glow(0,0,140,'130,240,160',.5);rr(-40,-70,80,140,14,'#1b1b1f',5);rr(-32,-60,64,120,8,on?'#25d366':'#3a4a66',0);X.restore()}
// ================= SHOTS =================
function shotA(t,r,cv){cam(lerp(540,560,eo(C(r/2.5))),lerp(cv?1250:1050,1250,cv?1:eo(C(r/1.6))),lerp(cv?1.05:1.7,1.05,cv?1:eo(C(r/1.6))),t,.3);
 livingCourt(t);flag(800,1500,1,t);judge(560,1480,.8,{t,eyes:'angry',talk:null,armR:-40});bench(560,1490,.7,{note:1});
 kchair(210,1640,1);kchair(340,1650,1);toon(210,1600,.58,Object.assign({t},JURY[0]));toon(350,1610,.58,Object.assign({t},JURY[1]));rr(120,1470,330,60,10,'#c99a62',6);txt('JURY',285,1512,34,'#5a3a22',0);
 psofa(760,1660,.85,'#5a7fb5','#4a6a9a');toon(760,1680,.78,Object.assign({t,eyes:'wide',mouth:'o',holdR:(x,y)=>{ell(x,y-6,46,20,'#fff',5);ell(x,y-14,38,10,'#f2c94c',0)}},DEF));
 X.setTransform(1,0,0,1,0,0);if(!cv)tag(540,330,'COURT DATE #7 · MISSED','#ffe14d',C((r-.3)/.25))}
sh(0,(t,r)=>shotA(t,r,0));
sh(T('h2'),(t,r)=>{// tracking pan: Gary leads the procession down the street
 const off=-r*330;cam(20+r*330,1240,1.05,t,.25);suburbStreet(t,off);const bx=200+r*330;
 judge(bx-330,1620,.72,{t,walk:t,eyes:'angry',holdR:(x,y)=>{line([[x,y],[x,y-260]],8,'#5a4a3a');rr(x,y-260,90,60,4,'#24346b',4)}});
 for(let k=0;k<3;k++)toon(bx-500-k*150,1630,.62,Object.assign({t,walk:t+k*.3},JURY[k+1]));
 gary(bx,1640,.9,{t,walk:t,eyes:'wide',mouth:'grin',sweat:1,armL:-80,armR:80});X.save();X.translate(bx+40,1420+Math.sin(t*20)*6);X.rotate(Math.sin(t*10)*.04);rr(-150,-80,300,150,12,'#8a5a32',8);rr(-160,-96,320,30,8,'#6e4424',6);circ(0,0,30,'#f2c94c',5);X.restore();
 X.setTransform(1,0,0,1,0,0);tag(540,330,'THE COURT 🚶‍♂️🚶‍♀️🚶','#ffe14d',C((r-.2)/.25))});
sh(T('s1')+1.6,(t,r)=>{// back in the living room: the bench lands (squash), jury sits
 const land=C(r/.5);cam(lerp(620,540,eo(C(r/2))),1250,lerp(1.25,1.05,eo(C(r/2))),t,.3);livingCourt(t);flag(820,1500,1,t);
 judge(560,1480,.8,{t,eyes:'sleepy',armR:-20});squash(560,1490,land<1?0:Math.max(0,1-(r-.5)*4),()=>bench(560,lerp(900,1490,land*land),.7,{note:1}));if(r>.5&&r<.6)SHK=10;
 for(let k=0;k<4;k++){const sit=C((r-.8-k*.25)/.3);kchair(100+k*120,1640,.9);toon(100+k*120,lerp(1700,1600,sit),.52,Object.assign({t},JURY[k]))}rr(30,1470,480,60,10,'#c99a62',6);txt('JURY',270,1512,34,'#5a3a22',0);
 gary(840,1700,.85,{t,eyes:'happy',mouth:'grin',armR:-150,sweat:1});psofa(860,1760,.8,'#5a7fb5','#4a6a9a');
 X.setTransform(1,0,0,1,0,0);tag(540,330,'SUNDAY · 9:00','#ffe14d',C((r-.2)/.25))});
sh(T('j1'),(t,r)=>{// judge, close: bangs a TV REMOTE (forgot the gavel)
 cam(560,1180,lerp(1.5,1.75,eo(C(r/2))),t,.6);livingCourt(t);flag(820,1500,1,t);const bang=Math.abs(Math.sin(t*7));
 judge(560,1480,.8,{t,eyes:'angry',talk:t,armR:lerp(-170,-80,bang),holdR:(x,y)=>{X.save();X.translate(x,y);X.rotate(.4);rr(-18,-70,36,120,10,'#2a2a30',5);for(let k=0;k<3;k++)circ(0,-44+k*26,6,['#e53935','#fff','#fff'][k],0);X.restore()}});
 bench(560,1490,.7,{note:1});if(bang>.95)SHK=5;
 X.setTransform(1,0,0,1,0,0);if(r>.9)tag(540,330,'GAVEL: FORGOTTEN 📺','#ffe14d',C((r-.9)/.25))});
sh(T('d1'),(t,r)=>{// over-the-shoulder: the defendant on the sofa in pyjamas
 cam(lerp(600,640,r/2),1300,lerp(1.45,1.6,r/2),t,.3);livingCourt(t);psofa(640,1660,1.0,'#5a7fb5','#4a6a9a');
 toon(640,1660,.9,Object.assign({t,talk:t,eyes:'sleepy',mouth:'smile',armL:-130,holdR:(x,y)=>{ell(x,y-6,46,20,'#fff',5);ell(x,y-14,38,10,'#f2c94c',0)}},DEF));
 judge(260,1900,1.0,{t,flip:1,eyes:'angry',noshadow:1});grade('255,240,220',.15)});
sh(T('j2'),(t,r)=>{// the scroll of broken promises unrolls across the floor (camera follows)
 const L=lerp(0,2400,eo(C((r-.4)/2.2)));cam(lerp(560,1250,eo(C((r-.6)/2.6))),1250,lerp(1.4,1.0,eo(C(r/1))),t,.3);livingCourt(t);
 judge(560,1480,.8,{t,eyes:'sleepy',talk:r<2.6?t:null,armR:-70,holdR:(x,y)=>{rr(x-20,y-30,40,60,10,'#e8dcb8',5)}});bench(560,1490,.7,{note:1});
 psofa(1150,1760,.9,'#5a7fb5','#4a6a9a');toon(1150,1750,.8,Object.assign({t,eyes:'wide',mouth:'o',sweat:1},DEF));scroll(600,1620,Math.max(40,L),t);
 X.setTransform(1,0,0,1,0,0);if(r>2.6)tag(540,330,'6 × "NEXT TIME" 📜','#ffe14d',C((r-2.6)/.25))});
sh(T('s2'),(t,r)=>{// the judge texts Memopai on the man's phone
 cam(540,960,1,t,.2);burst('#1d2b4f','#22355e',t*.3);NOFX=1;
 phoneUI(540,930,1.16,r,{typing:r>1.5&&r<2.1,list:[{a:.3,me:1,text:'Remind me Dec 14 at 8:00: COURT at 9 ⚖️',time:'09:14'},{a:2.1,me:0,text:'✅ Got it! Mon 14 Dec · 08:00 → ⚖️ COURT at 9',time:'09:14'}]})});
sh(T('s3'),(t,r)=>{lockPhone(t,C(r/1),'⏰ COURT at 9 ⚖️','08:00','Monday 14 December')});
sh(T('s3')+1.7,(t,r)=>{// crane down the courthouse steps while he walks up, early
 cam(lerp(540,560,r/2.3),lerp(900,1250,eo(C(r/2))),lerp(1.0,1.2,eo(C(r/2.3))),t,.25);courthouseExt(t);
 const wy=lerp(1680,1300,eo(C(r/2.3)));toon(lerp(300,520,C(r/2.3)),wy,.8,Object.assign({t,walk:t,eyes:'happy',mouth:'grin'},SUIT));bird(200+r*200,700,.6,t);
 X.setTransform(1,0,0,1,0,0);if(r>.6)tag(540,330,'08:40 · EARLY 😎','#8ff07a',C((r-.6)/.25))});
sh(T('s4'),(t,r)=>{// empty courtroom, slow dolly, crickets
 cam(lerp(480,420,r/1.6),lerp(1250,1300,r/1.6),lerp(1.15,1.3,r/1.6),t,.15);courtroom(t,{min:0});toon(300,1500,.72,Object.assign({t,eyes:'sleepy',look:lerp(-20,20,(Math.sin(t*2)+1)/2)},SUIT));rr(-100,1380,640,70,10,'#5e3a1f',7);
 X.setTransform(1,0,0,1,0,0);if(r>.3)tag(540,330,'09:00 · NOBODY 🦗','#cfd6e2',C((r-.3)/.25))});
sh(T('g1'),(t,r)=>{// Gary peeks in through the door
 cam(700,1250,lerp(1.2,1.35,r/1.2),t,.3);courtroom(t,{min:2});rr(780,760,300,700,8,'#3a2412',8);const peek=eo(C(r/.4));
 X.save();X.beginPath();X.rect(780,0,600,2000);X.clip();gary(lerp(1150,920,peek),1640,.85,{t,eyes:'wide',talk:r>.3?t:null,tilt:-14});X.restore();
 rr(1060,760,40,700,6,'#6e4424',6);toon(300,1500,.72,Object.assign({t,eyes:'wide',look:30},SUIT));rr(-100,1380,640,70,10,'#5e3a1f',7)});
sh(T('s5'),(t,r)=>{cam(540,960,1,t,.2);burst('#1d2b4f','#22355e',t*.3);NOFX=1;
 phoneUI(540,930,1.16,r,{typing:r>.9&&r<1.4,list:[{a:.1,me:1,text:'Remind Judge Harlow now: court at 9. You\'re the judge ⚖️',time:'09:06'},{a:1.4,me:0,text:'✅ Reminding Judge Harlow now 😇',time:'09:06'}]})});
sh(T('s5')+2.6,(t,r)=>{// the judge, asleep at home: Accept once, then the reminder lands
 cam(lerp(520,560,r/2),1150,lerp(1.15,1.3,r/2.2),t,.3);judgeBed(t);const woke=r>1.3;judgeSleeping(t,woke);if(woke&&r<1.4)SHK=8;
 X.setTransform(1,0,0,1,0,0);
 if(r<1.0){const p=C(r/.25);X.save();X.globalAlpha=p;rr(170,340,740,250,30,'rgba(255,255,255,.96)',6);avatar(250,420,42);txt('Memopai',470,420,40,'#111',0,'800 ','left');txt('Max wants to send you reminders',540,490,30,'#333',0,'600 ');
  const tap=r>.6;rr(420,515,240,60,30,tap?'#1aa34a':'#25d366',5);txt(tap?'Accepted ✓':'Accept',540,556,32,'#fff',0,'800 ');if(tap){X.globalAlpha=.4*(1-C((r-.6)/.4));circ(540,545,40+(r-.6)*120,'#fff',0)}X.restore()}
 else notif(338,C((r-1.0)/.25),'Memopai','⏰ Court at 9. You\'re the judge ⚖️')});
sh(T('s5')+4.6,(t,r)=>{// tracking: the judge sprints in, robe over pyjamas, slippers
 const run=eo(C(r/1.6));cam(lerp(250,620,run),1260,1.15,t,.5);courtroom(t,{min:9});
 judge(lerp(-200,700,run),1560,.8,{t,walk:t*1.6,pj:1,eyes:'wide',mouth:'o',sweat:1,tilt:10});toon(250,1500,.72,Object.assign({t,eyes:'happy',mouth:'smile'},SUIT));rr(-160,1380,640,70,10,'#5e3a1f',7);
 X.setTransform(1,0,0,1,0,0);if(r>.4)tag(540,330,'PYJAMAS · 09:12 🩴','#ffe14d',C((r-.4)/.25))});
sh(T('g2'),(t,r)=>{// Gary cuffs the judge, punch-in
 cam(600,1280,lerp(1.25,1.55,eo(C(r/.4))),t,.6);courtroom(t,{min:13});judge(460,1560,.85,{t,pj:1,eyes:'crazy',mouth:'scream',sweat:1,armL:30,armR:-30});
 gary(760,1580,.88,{t,eyes:'sleepy',talk:r<1.3?t:null,armR:-100});
 X.setTransform(1,0,0,1,0,0);cuffs(540,520,.8,-.15,C(sp(r-.5,14,.5)));if(r>.5&&r<.6)SHK=10});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,3,1));
