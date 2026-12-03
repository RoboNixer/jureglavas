// 2026-12-03 22:00 REMINDER FOR TOMORROW — "'Mum! Everyone's Christmas wheat is green... ours is spring onions?!'"
// look: kinetic type + phone with a look3 cast; candle-warm Christmas Eve kitchen at night (navy window, fairy lights), wheat-gold kinetic world, bright Friday morning
// NEW cast: YOU = mum (long black hair, deep-brown skin, red Christmas knit), NOA (blond curls, blue jumper). craft ladder: wheatDish3 + seedBag3
const MUM=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'long',hairc:'#1d1210',col:'#8d5a3b',jumper:'#c8323c',xmas:1,lashes:1},o));
const NOA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'curl',hairc:'#d9a441',col:'#f1c9a5',jumper:'#2f6fd0'},o));
function nightWin(t){X.fillStyle='#16224a';X.fillRect(250,380,580,600);for(let k=0;k<24;k++){const a=.4+.6*Math.abs(Math.sin(t*1.3+k));X.globalAlpha=a;circ(270+(k*97)%560,400+(k*53)%260,3,'#fff',0);}X.globalAlpha=1;
 X.fillStyle='#2a355e';for(let k=0;k<6;k++)X.fillRect(240+k*100,700+(k%2)*40,80,300);X.fillStyle='#ffcf6a';for(let k=0;k<6;k++){X.fillRect(260+k*100,740+(k%2)*40,18,22);X.fillRect(290+k*100,790+(k%2)*40,18,22)}}
function fairy(t){X.strokeStyle='#2c5a2c';X.lineWidth=5;X.beginPath();X.moveTo(-100,300);X.quadraticCurveTo(540,420,1180,300);X.stroke();
 for(let k=0;k<16;k++){const u=k/15,x=-100+u*1280,y=300+Math.sin(u*Math.PI)*120*.85;const on=Math.sin(t*3+k*1.7)>-.3;circ(x,y+10,11,on?['#ff5a5a','#ffd23f','#5ad1ff','#7cf0a0'][k%4]:'#555',3);if(on)glow(x,y+10,40,'255,220,150',.25)}}
function table3(y){const g=X.createLinearGradient(0,y,0,2000);g.addColorStop(0,'#b0242c');g.addColorStop(1,'#7c1218');X.fillStyle=g;X.fillRect(-300,y,1700,900);
 X.fillStyle='rgba(255,255,255,.9)';for(let k=-8;k<20;k++)X.fillRect(k*80,y,40,900);X.fillStyle='rgba(176,36,44,.55)';for(let r=0;r<12;r++)X.fillRect(-300,y+20+r*80,1700,40);
 X.fillStyle='#f6efe0';X.fillRect(-300,y-14,1700,20);X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.moveTo(-300,y-14);X.lineTo(1400,y-14);X.stroke()}
function kitchenEve(t,o={}){kitchenIn3(t,{warm:1,outside:o.day?null:nightWin,clock:o.clock||[19,30]});if(!o.day){X.fillStyle='rgba(30,20,60,.18)';X.fillRect(-300,-300,1700,2400);fairy(t)}}
// A / F: Christmas Eve, the dish on the table between NOA and YOU
function eve(t,r,o={}){const ok=o.ok;kitchenEve(t,{clock:[19,30]});
 NOA(330,1790-(o.jump||0),.8,t,{armR:ok?150:140,bendR:ok?-10:-20,armL:ok?160:20,mouth:ok?'grin':(r<3.4?'open':'frown'),talk:(!ok&&r<3.4)?t:0,eyes:ok?'happy':null,brow:ok?'up':'angry',look:[.5,.3]});
 MUM(760,1790,.92,t,{flip:1,armR:ok?40:150,bendR:ok?20:-90,armL:20,mouth:ok?'grin':'wavy',eyes:ok?'happy':'wide',brow:ok?'up':'worried',sweat:ok?0:1,look:[-.6,.4]});
 table3(1420);wheatDish3(540,1430,.82,{t,grow:ok?(o.g??1):0,onion:!ok,ribbon:ok});
 if(ok&&r>.4)sparkles(540,1250,C((r-.4)/1.2),14,170,'#ffd23f');}
sh(0,(t,r)=>{const k=eio(C((r-.6)/2.4));cam(lerp(540,560,k),lerp(1330,1150,k),lerp(2.0,1.12,k),t,.5);eve(t,r);
 label3('Your Christmas wheat 🌾',C((r-.3)/.3),400);});
// B: kinetic world: FRIDAY 4 DECEMBER, a dish grows in fast-forward, 20 DAYS TO GROW
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#3d2a0c',c2:'#2f8a3a',words:['4 DEC','WHEAT','20 DAYS','🌾'],glow:'255,220,140',gy:1000});
 cam(540,lerp(990,950,eo(r/3.4)),lerp(1.06,1.0,eo(r/3.4)),t,.3,lerp(-1,1,eo(C(r/3.4))));
 kinDate(540,600,1.0,r,{wd:'FRIDAY',d:'4',m:'DECEMBER'});
 const ent=eo(C((r-.6)/.5));if(ent>0){X.save();X.translate(0,(1-ent)*700);wheatDish3(540,1180,.95,{t,grow:C((r-1.2)/2.0)});X.restore()}
 X.setTransform(1,0,0,1,0,0);kinWord('20 DAYS TO GROW 🌾',540,1340,76,r-2.0,{col:'#fff',bg:'#151515',rot:-4,maxW:690});
 SHK=(r>2.0&&r<2.25)?6:0;});
// C: smug 'I'll do it tomorrow' -> FRIDAY 23:00 yawning, the seed bag still shut
sh(T('j1')-.1,(t,r)=>{const ch=r>1.5,q=r-1.5;
 if(!ch){cam(lerp(600,560,eo(r/1.5)),lerp(1160,1110,eo(r/1.5)),lerp(1.1,1.22,eo(r/1.5)),t,.4);kitchenIn3(t,{warm:1,clock:[21,50],outside:nightWin});
  MUM(560,1790,.94,t,{armR:150,bendR:-60,armL:20,mouth:'smirk',lid:.3,brow:'smug',look:[-.3,-.2]});table3(1500);seedBag3(300,1440,.8,{rot:-.1});
  const bk=eo(C((r-.1)/.35));if(bk>0){X.save();X.translate(560,700);X.scale(bk,bk);for(const[cx,cy,rad]of[[40,150,22],[90,100,34]])circ(cx,cy,rad,'#fff',7);rr(-260,-90,520,150,75,'#fff',8);txt("I'll do it tomorrow 👍",0,0,42,'#151515',0,'900 ');X.restore()}}
 else{cam(lerp(480,540,eo(q/1.5)),lerp(1180,1120,eo(q/1.5)),lerp(1.3,1.18,eo(q/1.5)),t,.3);kitchenIn3(t,{clock:[23,0],outside:nightWin});X.fillStyle='rgba(20,20,60,.35)';X.fillRect(-300,-300,1700,2400);
  MUM(600,1790,.94,t,{armL:170,bendL:-30,armR:160,bendR:-40,eyes:'closed',mouth:'open',brow:'sad'});table3(1500);seedBag3(330,1440,.8,{rot:-.1});
  for(let i=0;i<3;i++){const ph=(t*.8+i/3)%1;X.save();X.globalAlpha=1-ph;txt('z',720+ph*90,860-ph*200,44+ph*30,'#fff',8,'900 ');X.restore()}
  label3('You, Friday 23:00 🥱',C(q/.3),400);}});
const L3=['Send this to Memopai 💬','It pings at 9:00 ⏰','Tall by Christmas Eve ✅'];
// D: the chat (step 1)
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#123d2c',c2:'#c8963a',words:['TONIGHT','9:00','WHATSAPP','🌾'],glow:'160,255,190',gy:1000});
 cam(540,lerp(1000,960,eo(r/3)),lerp(1.04,1.0,eo(r/3)),t,.3);
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1010,1.12,q,{typing:q>2.3&&q<2.8,list:[{a:-1,date:'THU 3 DEC · 22:04'},{a:.2,me:1,text:'Tomorrow at 9, remind me: plant the Christmas wheat 🌾',time:'22:04'},{a:2.8,me:0,text:'✅ Got it! Fri 4 Dec · 09:00 🌾',time:'22:04'}]});X.restore();
 steps3(1,C((r-.3)/.3),{labels:L3});});
// E: Friday 9:00 bright kitchen (step 2): ping, NOA pours seeds, mum waters
sh(T('p1')-.1,(t,r)=>{cam(lerp(620,540,eio(C(r/2.6))),lerp(1120,1080,eio(C(r/2.6))),lerp(1.12,1.28,eio(C(r/2.6))),t,.4);
 kitchenIn3(t,{clock:[9,0]});
 const w=eio(C((r-.3)/1.0));
 NOA(lerp(140,330,w),1790,.8,t,{walk:w<1?t*2:null,armR:120,bendR:-30,mouth:'grin',eyes:r>1.4?'happy':null,brow:'up',look:[.6,.4],holdR:(hx,hy)=>seedBag3(hx+20,hy-30,.55,{rot:r>1.3?1.9:.2,open:r>1.3})});
 MUM(760,1790,.92,t,{flip:1,armR:120,bendR:-30,mouth:'smile',brow:'up',look:[-.6,.4],holdR:(hx,hy)=>wateringCan3(hx-20,hy-10,.5,{tilt:r>2.1?.6:0,pour:r>2.1,t})});
 table3(1420);wheatDish3(540,1430,.82,{t,grow:0,soil:r>1.6?1:0,seeds:r>1.3&&r<2.1?(r-1.3)/.8:0,water:r>2.1?C((r-2.1)/1.0)*.99:0});
 notif(338,C(r/.3)*(1-C((r-1.4)/.3)),'Memopai','⏰ 09:00 · Plant the Christmas wheat 🌾');
 if(r>1.4)steps3(2,C((r-1.4)/.3),{labels:L3});});
// F: Christmas Eve, same framing as A: real wheat, ribbon, NOA jumps
sh(T('p2')-.1,(t,r)=>{const k=eio(C(r/2.2));cam(lerp(540,560,k),lerp(1330,1150,k),lerp(2.0,1.12,k),t,.5);
 const j=Math.abs(Math.sin(t*6))*C((r-.9)/.3)*50;eve(t,r,{ok:1,jump:j,g:lerp(.15,1,eo(C(r/.9)))});
 X.setTransform(1,0,0,1,0,0);kinWord('4 → 24 DEC 🌾',540,1260,76,r-1.2,{col:'#08301a',bg:'#25d366',rot:-3,maxW:690});
 steps3(3,C((r-.2)/.3),{labels:L3});});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// cover (clean copy of A)
sh(1000,(t,r)=>{cam(560,1150,1.12,2,0);eve(2,3);});
