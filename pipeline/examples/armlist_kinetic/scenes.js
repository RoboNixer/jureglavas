// 2026-11-29 22:00 REMINDER FOR TOMORROW (Sunday: Set up your week) — "'Dad... why is your arm a to-do list?'"
// look: kinetic type + phone with a look3 opener; NEW warm amber Sunday-night living room + teal bathroom + indigo/coral kinetic world (after the 20:00 grey car park)
// craft ladder: sm hair 'manbun' (top-knot dad), inkArm3() forearm close-up with handwritten ink notes (wash / gone / heart / drops / pen), inkFly3() note flying into the phone
const ASKIN='#c98d63';
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'manbun',hairc:'#2a1c14',tiec:'#e2353a',col:ASKIN,beard:1,beardc:'rgba(42,28,20,.9)',jumper:'#2f8f83'},o));
const KID=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bob',hairc:'#1e1714',col:'#d29a72',lashes:1,pj:'#f29bbf'},o));
const NOTES=()=>[{txt:'BINS MONDAY!',col:'#1f3fbf',x:215,y:-86,size:40},{txt:'DENTIST TUE 3PM',col:'#1f3fbf',ul:1,x:675,y:-98,size:40},{txt:'RENT WED!!',col:'#c0262d',x:250,y:4},{txt:'SWIM BAG THU',col:'#1f3fbf',x:640,y:6},{txt:'CALL MUM FRI',col:'#1f3fbf',x:440,y:98}];
function nightRoom(t,o={}){proom(t,{wall:'#e9b77a',wall2:'#c98a52',floor:'#7a4a33',floor2:'#5a3424',win:o.win??760,night:1,lamp:o.lamp??180,frame:[420,560],plant:o.plant??980,curtain:'#3d7f8f',curtain2:'#2c6070'});
 wclock(600,400,.5,21,10);psofa(560,1500,1.05,'#c2524a','#9c3c37');}
function dayRoom(t){proom(t,{wall:'#fbe3c0',wall2:'#f2c993',floor:'#c58f62',floor2:'#9c6a44',win:760,frame:[420,560],plant:980,curtain:'#3d7f8f',curtain2:'#2c6070'});psofa(560,1500,1.05,'#c2524a','#9c3c37');}
// A: frame 1 = the arm, tight; tracking pan along the notes, the kid's hand pokes in
sh(0,(t,r)=>{const k=eio(C(r/1.9));cam(lerp(420,640,k),lerp(1120,980,k),lerp(1.3,.92,eo(C(r/2))),t,.4);
 pblur(6,()=>nightRoom(t));X.fillStyle='rgba(40,20,10,.25)';X.fillRect(-3000,-3000,8000,8000);
 inkArm3(220,1200,1.0,{t,rot:-.3,skin:ASKIN,notes:NOTES()});
 const pk=eo(C((r-.3)/.5));reachArm(380,300,lerp(380,520,pk),lerp(500,800,pk),1.3);
 label3('Your kid, Sunday 21:10 🖊️',C((r-.2)/.3),380);});
// B: wide: you on the sofa writing on your arm, the kid walks in pointing; camera tracks the kid then pushes in on you
sh(T('h2')-.1,(t,r)=>{const wk=C(r/1.4);cam(lerp(420,600,eio(C(r/3.2))),lerp(1060,1000,eo(r/3)),lerp(1.05,1.2,eio(C((r-1.6)/2.2))),t,.5);nightRoom(t);
 DAD(640,1640,.92,t,{armL:95,bendL:-10,armR:110,bendR:-95,holdR:(hx,hy)=>{rr(hx-10,hy-70,20,90,8,'#e2353a',4)},mouth:r>2.4?'o':'smirk',brow:r>2.4?'worried':'up',look:[-.5,.2],sweat:r>2.6,lid:r<2.4?.25:0});
 KID(lerp(-120,300,eo(wk)),1720,.7,t,{walk:wk<1?t:null,armR:wk>=1?150:20,bendR:-5,mouth:'open',brow:'up',look:[.6,-.2]});
 label3('You, Sunday 21:10 😅',C((r-.3)/.3)*(1-C((r-2.3)/.2)),380);
 X.setTransform(1,0,0,1,0,0);kinWord('YOUR WHOLE WEEK 🫠',540,470,84,r-2.5,{col:'#fff',bg:'#c0262d',rot:-3,maxW:640});});
// C: shower: water runs down the arm, the Tuesday note washes off (push-in on it)
sh(T('j1')-.1,(t,r)=>{cam(lerp(560,760,eio(C(r/2.6))),lerp(1000,900,eio(C(r/2.6))),lerp(.95,1.12,eio(C(r/2.6))),t,.3);bathroom(t,{water:1,steam:.9,sx:420});
 const N=NOTES();N[1].wash=C((r-.9)/1.3);N[1].gone=C((r-2.3)/.6);inkArm3(130,1150,1.1,{t,rot:-.25,skin:ASKIN,notes:N,drops:1});
 X.setTransform(1,0,0,1,0,0);kinWord('TUESDAY: GONE 🫧',540,470,88,r-1.8,{col:'#0b3d4a',bg:'#ffffff',rot:-3,maxW:640});});
// D: kinetic world: SET UP YOUR WEEK, then the notes fly into the WhatsApp chat, one message each
const MSG=['Every Mon: bins 🗑️','Tue 2pm: dentist','Wed 9am: pay rent 🏠','Thu 7am: swim bag','Fri 6pm: call Mum 📞'];
const INK=['BINS MONDAY!','DENTIST TUE 3PM','RENT WED!!','SWIM BAG THU','CALL MUM FRI'];
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#2b1a4f',c2:'#ff7a59',words:['MON','TUE','WED','THU','FRI','SET UP YOUR WEEK'],glow:'255,190,150',gy:900});
 const out=C((r-1.1)/.35);
 if(out<1){X.save();X.globalAlpha=1-out;X.translate(0,-out*400);kinWord('SUNDAY NIGHT 🗓️',540,700,96,r-.1,{col:'#2b1a4f',bg:'#ffd23f',rot:-4});kinWord('SET UP YOUR WEEK',540,880,84,r-.45,{from:'right',col:'#fff',bg:'#151515',rot:2});X.restore()}
 if(r>1.1){const k=eo(C((r-1.1)/.5));X.save();X.translate(0,(1-k)*900);
  const pt=r-1.3,A=[.5,1.0,1.5,2.0,2.5];
  phoneUI(540,960,1.16,pt,{typing:pt>2.7&&pt<3.1,list:[{a:-1,date:'SUN 29 NOV · 21:14'}].concat(MSG.map((m,i)=>({a:A[i],me:1,text:m,time:'21:14'}))).concat([{a:3.1,me:0,text:'✅ Got it! 5 reminders set 🗓️',time:'21:15'}])});X.restore();
  A.forEach((a,i)=>inkFly3(INK[i],[460,620,460,620,540][i],420,640,560+i*120,C((pt-a+.5)/.5),i==2?'#c0262d':'#1f3fbf'));}});
// E: Monday 08:00: the ping, you wheel the bin out (tracking pan with you)
sh(T('p1')-.1,(t,r)=>{const wk=C((r-.4)/2.2);cam(lerp(700,460,eio(C(r/2.8))),lerp(1060,1000,eo(r/3)),lerp(1.12,1.0,eo(r/3)),t,.5);housefront(t,{});
 const dx=lerp(940,420,eo(wk));wbin(dx-150,1700,.95,{col:'#2f7d4f',tilt:wk>0&&wk<1?-12:0});
 DAD(dx+40,1720,.9,t,{jumper:'#f2a03a',walk:wk>0&&wk<1?t:null,flip:1,armL:70,bendL:-20,mouth:'smile',brow:'up',look:[-.4,0]});
 notif(338,C(r/.3)*(1-C((r-1.5)/.3)),'Memopai','⏰ Mon 08:00 · Bins out 🗑️');
 X.setTransform(1,0,0,1,0,0);kinWord('MONDAY 08:00 ✅',540,470,92,r-1.9,{col:'#08301a',bg:'#25d366',rot:-3});});
// F: payoff = frame 1 reversed: same arm, clean, morning light; the kid draws a heart
sh(T('w1')-.1,(t,r)=>{cam(lerp(640,660,eo(r/3)),lerp(980,950,eo(r/3)),lerp(.92,1.02,eo(r/3.4)),t,.3);
 pblur(6,()=>dayRoom(t));X.fillStyle='rgba(255,220,160,.12)';X.fillRect(-3000,-3000,8000,8000);
 const hk=C((r-.6)/1.8);inkArm3(220,1200,1.0,{t,rot:-.3,skin:ASKIN,notes:[],heart:hk});
 // kid's hand with the marker following the heart
 const a=hk*Math.PI*2,lx=16*Math.pow(Math.sin(a),3)*5.2*.95,ly=-(13*Math.cos(a)-5*Math.cos(2*a))*5.2*.95-20*.95;const c=Math.cos(-.3),s=Math.sin(-.3);
 const wx=220+1.0*((480+lx)*c-(ly-14)*s),wy=1200+1.0*((480+lx)*s+(ly-14)*c);
 if(r>.3&&hk<1){reachArm(1100,420,wx+40,wy-120,1.3);X.save();X.translate(wx,wy);X.rotate(.5);rr(-14,-170,28,170,8,'#e2353a',5);X.restore()}
 label3('You, sorted 😌',C((r-.2)/.3),380);});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): the arm full of notes + the kid's finger, wider so the cover lines sit above
sh(1000,(t,r)=>{cam(640,920,.92,2,0);pblur(6,()=>nightRoom(2));X.fillStyle='rgba(40,20,10,.25)';X.fillRect(-3000,-3000,8000,8000);inkArm3(220,1200,1.0,{t:2,rot:-.3,skin:ASKIN,notes:NOTES()});reachArm(380,300,520,800,1.3);});
