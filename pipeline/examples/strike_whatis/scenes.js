// 2026-12-09 13:00 WHAT IS MEMOPAI — "Can Memopai remind me every month?" Yes: every 1st, until you say stop.
// look3 + kinetic; set lounge3({wall:'sage',cal:0}) ; NEW craft ladder: teddy3 (marching teddy + picket sign), picket3, monthCal3 (flipping wall calendar, 1st ringed + ping)
// NEW cast: YOU = dad (curly dark hair, beard, olive skin, navy jumper), kid MIA (ginger pigtails, pink jumper), 4 teddies
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'curl',hairc:'#2a1a12',beard:1,beardc:'#2a1a12',col:'#c98f62',jumper:'#2d4f8a'},o));
const MIA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'pigtails',hairc:'#d9772a',col:'#f2cfae',jumper:'#e8508a'},o));
const SL={labels:['You text Memopai 💬','It pings every 1st ⏰','Dad pays on time ✅']};
const TED=[['#b9814a','NO MONEY\nNO HUGS'],['#8a6a9a','PAY DAY\nWAS THE 1ST'],['#d9a05a','€5 OR\nNO NAPS'],['#6a8aa8','STRIKE!']];
const TEDOK=[['#b9814a','WE WANT\nA RAISE'],['#8a6a9a','€6 NOW?'],['#d9a05a','THANKS\nDAD'],['#6a8aa8','BONUS?']];
const MUG=(hx,hy)=>{rr(hx-22,hy-40,44,52,8,'#f2f2f2',5);X.lineWidth=6;X.strokeStyle='#151515';X.beginPath();X.arc(hx+26,hy-14,12,-1.4,1.4);X.stroke();for(let k=0;k<2;k++){X.globalAlpha=.4;line([[hx-6+k*12,hy-50],[hx-10+k*12+Math.sin(T0*3+k)*6,hy-80]],4,'#ffffff');X.globalAlpha=1}};
let T0=0;
const PHUP=(hx,hy)=>{X.save();X.translate(hx+4,hy-56);X.rotate(-.1);rr(-42,-76,84,152,14,'#151515',0);rr(-35,-68,70,136,9,'#ece5dd',0);rr(-35,-68,70,24,9,'#075e54',0);for(let i=0;i<3;i++){circ(-16,-24+i*36,10,i==0?'#25d366':'#c9c2b8',0);rr(-2,-29+i*36,32,6,3,'#7a7a7a',0)}X.restore()};
function jar(x,y,s,full){X.save();X.translate(x,y);X.scale(s,s);rr(-50,-120,100,120,20,'rgba(220,240,255,.55)',6);rr(-40,-140,80,22,6,'#e8508a',5);for(let k=0;k<full;k++)circ(-26+(k%3)*26,-18-Math.floor(k/3)*22,12,'#ffd23f',3);X.restore()}
// the march: kid leads, 4 teddies behind. x0 = kid x. ok = happy payoff
function march(t,x0,o={}){const ok=o.ok;const L=ok?TEDOK:TED;
 for(let i=3;i>=0;i--){const tx=x0-150-i*128,ty=1716-(i%2)*24;teddy3(tx,ty,.8,{t,col:L[i][0],walk:!ok,phase:i*1.3,sign:L[i][1],ink:ok?'#1f8a4a':'#c8323a',mood:ok?'happy':'mad',look:ok?[.4,0]:[1,0]})}
 if(!ok)MIA(x0,1760,.78,t,{walk:t,armR:165,bendR:-10,armL:30,mouth:'open',talk:o.talk?t:0,brow:'angry',look:[1,0],holdR:(hx,hy)=>picket3(hx,hy+95,.72,{text:'PAY DAY\nWAS THE 1ST!',rot:Math.sin(t*4)*.08})});}
function room(t){T0=t;lounge3(t,{wall:'sage',cal:0,lampOn:1});monthCal3(520,340,.62,{month:'DECEMBER',ring:0})}
// A: tracking pan with the march across the rug; Dad frozen on the right with his coffee
sh(0,(t,r)=>{const k=eo(C(r/3.6));cam(lerp(450,560,k),lerp(1400,1360,k),lerp(1.12,1.05,k),t,.5);room(t);
 DAD(875,1750,.92,t,{flip:1,armR:110,bendR:-120,armL:30,mouth:'o',eyes:'wide',brow:'worried',sweat:r>2?1:0,look:[-.8,0],holdR:MUG});
 march(t,lerp(330,680,eio(C(r/3.4))),{talk:r<3.6});
 if(r>2.9)label3('Pocket money strike ✊',C((r-2.9)/.3),400);});
// B: push in on Dad + the calendar: due the 1st, today the 9th
sh(T('h2')-.1,(t,r)=>{const k=eio(C(r/3.2));cam(lerp(680,640,k),lerp(1100,860,k),lerp(1.1,1.4,k),t,.4);room(t);monthCal3(520,340,.62,{month:'DECEMBER',ring:0,today:C((r-1.4)/.2)>0?9:0});
 DAD(760,1750,.95,t,{flip:1,armR:110,bendR:-120,armL:60,bendL:-60,mouth:'wavy',eyes:'wide',brow:'worried',sweat:1,look:[-.5,-.4],tilt:Math.sin(t*2)*3,holdR:MUG});
 X.setTransform(1,0,0,1,0,0);
 if(r<1.6)kinWord('DUE: THE 1ST 💶',540,1250,80,r-.1,{col:'#151515',bg:'#ffd23f',rot:-3,maxW:690});
 else kinWord('TODAY: THE 9TH 😬',540,1250,80,r-1.6,{col:'#fff',bg:'#c8323a',rot:3,maxW:690});});
// C: every month? YES. Memo hops onto the sofa, Dad lifts his phone
sh(T('q1')-.1,(t,r)=>{const k=eio(C(r/4.6));cam(lerp(620,560,k),lerp(1280,1260,k),lerp(1.25,1.1,k),t,.4);room(t);
 DAD(760,1750,.95,t,{flip:1,armR:120,bendR:-50,armL:40,mouth:r>2.4?'smile':'o',brow:'up',look:[-.6,-.1],holdR:PHUP});
 const hop=C((r-.9)/.8);memo(380,1420,.6,{t,hop,wave:r>1.8?1:0,glow:1});if(r>1.8)glow(380,1220,220,'90,230,150',.3*C((r-1.8)/.4));
 teddy3(240,1700,.8,{t,col:TED[0][0],sign:TED[0][1],look:[1,-.2]});
 if(r<2.4)qBubble3('Every month? 🤔',C((r-.1)/.3)*(1-C((r-2.2)/.2)),{y:400});
 if(r>2.3&&r<3.4){X.setTransform(1,0,0,1,0,0);kinWord('YES ✓ EVERY MONTH',540,520,90,r-2.3,{col:'#08301a',bg:'#25d366',rot:-4,maxW:690});SHK=(r<2.55)?6:0}
 if(r>3.4)label3('Lives in WhatsApp 💬',C((r-3.4)/.3),400);});
// D: the chat (step 1)
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#1f4033',c2:'#2f8a6a',words:['WHATSAPP','EVERY 1ST','08:00','💶'],glow:'140,255,210',gy:1000});
 cam(540,lerp(1000,960,eo(r/3)),lerp(1.04,1.0,eo(r/3)),t,.3);
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1030,1.1,q,{typing:q>1.9&&q<2.3,list:[{a:-1,date:'WED 9 DEC · 08:14'},{a:.2,me:1,text:"Every 1st of the month at 8:00: Mia's pocket money 💶",time:'08:14'},{a:2.3,me:0,text:'✅ Got it! Every month · the 1st · 08:00',time:'08:14'}]});X.restore();
 steps3(1,C((r-.3)/.3),SL);});
// E: the calendar flips month after month, a ping on every 1st (step 2)
const MON=['JANUARY','FEBRUARY','MARCH','APRIL','MAY'];
sh(T('s2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#14402a',c2:'#25a35a',words:['PING','EVERY 1ST','⏰'],glow:'150,255,190',gy:1000});
 cam(540,960,lerp(1.06,1.0,eo(r/3)),t,.3,lerp(-1,1,eo(C(r/3))));
 const per=.72,i=Math.min(3,Math.floor(r/per)),f=C((r-i*per)/.3),pp=C((r-i*per-.3)/.35);
 X.setTransform(1,0,0,1,0,0);monthCal3(540,700,1.55,{month:MON[i],next:MON[Math.min(4,i+1)],flip:r>i*per+.45&&i<3?C((r-i*per-.45)/.27):0,ring:C(f*2),coin:1,ping:1-C((r-i*per-.45)/.25)});
 const cnt=Math.min(4,i+1);kinWord(cnt+(cnt>1?' MONTHS':' MONTH')+' · '+cnt+' PINGS 🔔',540,1440,64,r-.1,{col:'#08301a',bg:'#ffffff',rot:-2,maxW:690});
 steps3(2,C((r-.1)/.3),SL);});
// F: same framing as A: Dad hands over the coins, the teddies want a raise
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/2.8));cam(lerp(560,540,k),lerp(1330,1290,k),lerp(1.2,1.05,k),t,.4);room(t);
 const give=C(r/1.2);
 DAD(830,1750,.92,t,{flip:1,armR:lerp(60,95,give),bendR:-10,armL:30,mouth:'grin',eyes:r>1.4?'happy':0,brow:'up',look:[-.8,.2],holdR:(hx,hy)=>{if(give<1)for(let c=0;c<3;c++)circ(hx-8+c*10,hy-6-c*4,12,'#ffd23f',3)}});
 const hop=r>1.2?Math.abs(Math.sin(t*7))*22:0;
 MIA(620,1760-hop,.78,t,{armR:150,bendR:-30,armL:150,bendL:-30,mouth:'grin',eyes:'happy',brow:'up',look:[.5,-.2],holdL:(hx,hy)=>jar(hx+10,hy+60,.8,give>=1?6:3)});
 march(t,640,{ok:1});
 if(r>2.2)confetti(r-2.2,40);
 if(r<1.9)steps3(3,C((r-.1)/.3),SL);else label3('Pocket money, sorted 😌',C((r-1.9)/.3),400);});
// G: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean wide of the strike
sh(1000,(t,r)=>{cam(520,1060,1.0,2,0);room(2);DAD(875,1750,.92,2,{flip:1,armR:110,bendR:-120,armL:30,mouth:'o',eyes:'wide',brow:'worried',sweat:1,look:[-.8,0],holdR:MUG});march(2.3,680);});
// STILLS (t>=2000), label-free, content pushed down for 4:5 feed slides
const SD=260;
sh(2000,(t,r)=>{cam(520,1360-SD,1.06,2,0);room(2);DAD(875,1750,.92,2,{flip:1,armR:110,bendR:-120,armL:30,mouth:'o',eyes:'wide',brow:'worried',sweat:1,look:[-.8,0],holdR:MUG});march(2.3,680);});
sh(2001,(t,r)=>{cam(540,1360-SD,1.06,2,0);room(2);DAD(830,1750,.92,2,{flip:1,armR:95,bendR:-10,armL:30,mouth:'grin',eyes:'happy',brow:'up',look:[-.8,.2]});MIA(620,1760,.78,2,{armR:150,bendR:-30,armL:150,bendL:-30,mouth:'grin',eyes:'happy',brow:'up',look:[.5,-.2],holdL:(hx,hy)=>jar(hx+10,hy+60,.8,6)});march(2,640,{ok:1});});
sh(2002,(t,r)=>{NOFX=1;kinBg(2,{c1:'#14402a',c2:'#25a35a',words:['PING','EVERY 1ST'],glow:'150,255,190',gy:1000});cam(540,960,1,2,0);X.setTransform(1,0,0,1,0,0);monthCal3(540,820,1.6,{month:'MARCH',ring:1,coin:1,ping:1});});
sh(2003,(t,r)=>{cam(560,1200-SD,1.1,2,0);room(2);DAD(760,1750,.95,2,{flip:1,armR:120,bendR:-50,armL:40,mouth:'smile',brow:'up',look:[-.6,-.1],holdR:PHUP});memo(380,1420,.6,{t:2,wave:1,glow:1});teddy3(240,1700,.8,{t:2,col:TED[0][0],sign:TED[0][1],look:[1,-.2]});});
