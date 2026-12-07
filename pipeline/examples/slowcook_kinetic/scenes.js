// 2026-12-07 22:00 REMINDER FOR TOMORROW — "'Mate! It's nine o'clock... and you never switched the slow cooker on!'"
// look: kinetic type + phone with a look3 cast; NEW colour mood lilac flat + coral curtains + city-dusk window (after the 20:00 snowy-night 3D town)
// NEW cast: YOU (bob, warm-brown skin, mustard jumper), flatmate OLLIE (sandy curls + beard, blue jumper), guests ZARA (braids) + PIP (pink pixie)
// craft ladder: flatDiner3 / flatTable3 / slowCooker3 / slowLid3 / cereal3
const YOU=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bob',hairc:'#1d1410',col:'#b07a52',jumper:'#f2b632',lashes:1},o));
const OLL=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'curl',hairc:'#c9963f',beard:1,beardc:'#a8772c',col:'#f0c9a8',jumper:'#3d6fb6'},o));
const ZAR=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'braids',hairc:'#24140c',col:'#7a4a2a',jumper:'#ff7a6b',lashes:1},o));
const PIP=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'pixie',hairc:'#e2508a',col:'#f3d2b5',jumper:'#46c38a'},o));
const LAB=['Text Memopai tonight 💬','07:45: ping! ⏰','Dinner at six ✅'];
function leaf(x,y,s,rot){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.fillStyle='#3f8a4a';X.beginPath();X.ellipse(0,-30,16,40,0,0,7);X.fill();X.strokeStyle='#151515';X.lineWidth=4;X.stroke();line([[0,10],[0,-60]],3,'#2c6236');X.restore()}
// the dinner table: o.mode 'raw' (21:00 disaster) | 'cereal' | 'stew' (18:00 payoff)
function dinner(t,r,o={}){const m=o.mode||'raw',st=m==='stew';
 flatDiner3(t,{night:m!=='stew',clock:o.clock||[9,0]});
 const chew=Math.sin(t*16)*4;
 // seated guests behind the table
 ZAR(255,1700,.62,t,{armR:st?150:(m==='cereal'?70:120),bendR:st?-20:(m==='cereal'?-60:-110),armL:30,mouth:st?'grin':(m==='cereal'?'frown':'o'),eyes:st?'happy':null,brow:st?'up':'sad',tilt:m==='cereal'?-8:0,look:[.4,-.1],
  holdR:(hx,hy)=>{if(m==='raw'){X.save();X.translate(hx,hy+chew);rr(-12,-60,24,80,6,'#fff6e0',4);X.fillStyle='#fff6e0';for(let k=0;k<2;k++){X.beginPath();X.arc(-6+k*12,-60,7,Math.PI,0);X.fill()}X.restore()}else if(m==='cereal')cereal3(hx+20,hy-10,.6,{t,spoon:1});else cereal3(hx,hy-30,.55,{t})}});
 PIP(825,1700,.62,t,{flip:1,armL:st?150:(m==='cereal'?70:120),bendL:st?20:(m==='cereal'?60:110),armR:20,mouth:st?'grin':(m==='cereal'?'frown':'tongue'),eyes:st?'happy':(m==='raw'?'closed':null),brow:st?'up':'sad',tilt:m==='cereal'?8:0,look:[-.4,-.1],
  holdL:(hx,hy)=>{if(m==='raw')leaf(hx,hy+chew,1,.5);else if(m==='cereal')cereal3(hx-20,hy-10,.6,{t:t+1,spoon:1});else cereal3(hx,hy-30,.55,{t:t+2})}});
 // standing: flatmate + you
 const lift=o.lift??1;
 OLL(420,1790,.8,t,{armL:lerp(20,165,lift),bendL:-20,armR:st?150:40,bendR:st?-30:0,mouth:st?'grin':'open',talk:o.talk?t:0,eyes:st?'happy':'wide',brow:st?'up':'angry',look:[.5,.3],
  holdL:(hx,hy)=>{if(!st)slowLid3(hx+40,hy+10,.5,-.3)}});
 YOU(665,1790,.82,t,{flip:1,armR:st?160:40,bendR:st?-20:-90,armL:st?150:10,mouth:st?'grin':'wavy',eyes:st?'happy':'wide',brow:st?'up':'worried',sweat:st?0:1,look:[-.5,.4]});
 flatTable3(t,{candles:m==='raw'?[0,1]:(st?[1,1]:[0,0]),bitten:m==='cereal'?1:0});
 slowCooker3(540,1452,.62,{t,on:st?1:0,food:st?'stew':'raw',lid:(st||lift<1)?undefined:undefined,steam:st?1:0});
 if(m==='raw'&&r>.6){X.save();X.globalAlpha=C((r-.6)/.3);rr(520,1160,170,56,28,'#e24a4a',5);txt('OFF ❌',605,1190,34,'#fff',0,'900 ');X.restore()}}
// A: push-out from the raw chicken to the whole starving table
sh(0,(t,r)=>{const k=eio(C((r-.2)/2.6));cam(lerp(540,540,k),lerp(1290,1170,k),lerp(1.9,1.22,k),t,.5);
 dinner(t,r,{talk:r<4});label3('Last Tuesday, 21:00 🍗',C((r-.3)/.3),400);});
// B: kinetic world: date, the cooker swings in, FILLED ✓ / SWITCHED ON? ❌
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#3a1f5c',c2:'#ff7a3d',words:['TOMORROW','SLOW COOKER','ON?','🍲'],glow:'255,190,140',gy:1000});
 cam(540,lerp(990,950,eo(r/4)),lerp(1.06,1.0,eo(r/4)),t,.3,lerp(-1,1,eo(C(r/4))));
 kinDate(540,600,1.0,r,{wd:'TUESDAY',d:'8',m:'DECEMBER'});
 const ent=eo(C((r-.5)/.6));if(ent>0){X.save();X.translate((1-ent)*1200,0);X.translate(540,1180);X.rotate(Math.sin(t*2)*.04);slowCooker3(0,0,.95,{t,on:0,food:'raw',lid:0});X.restore()}
 X.setTransform(1,0,0,1,0,0);
 if(r<2.6)kinWord('FILLED ✓',540,1320,92,r-1.2,{col:'#08301a',bg:'#25d366',rot:-4,maxW:690});
 else kinWord('SWITCHED ON? ❌',540,1320,84,r-2.6,{col:'#fff',bg:'#151515',rot:3,maxW:690});
 SHK=(r>2.6&&r<2.85)?6:0;});
// C: same table, the clock spins 18:00 -> 21:00, then everyone eats cereal
sh(T('j1')-.1,(t,r)=>{const k=C(r/1.0);const mins=18*60+k*180;cam(lerp(500,580,eo(r/2.2)),1160,lerp(1.24,1.32,eo(r/2.2)),t,.4);
 X.save();dinner(t,r,{mode:r<1.0?'raw':'cereal',clock:[Math.floor(mins/60)%12,Math.floor(mins%60)],lift:0});X.restore();
 label3('Dinner at 6 → cereal at 9 🥣',C((r-.2)/.3),400);});
// D: the chat (step 1)
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#3a1f5c',c2:'#1f8a7a',words:['TONIGHT','07:45','SLOW COOKER','WHATSAPP'],glow:'140,255,210',gy:1000});
 cam(540,lerp(1000,960,eo(r/3)),lerp(1.04,1.0,eo(r/3)),t,.3);
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1010,1.12,q,{typing:q>2.4&&q<2.9,list:[{a:-1,date:'MON 7 DEC · 22:05'},{a:.2,me:1,text:'Tomorrow at 7:45, remind me: slow cooker ON 🍲',time:'22:05'},{a:2.9,me:0,text:'✅ Got it! Tue 8 Dec · 07:45 ⏰',time:'22:05'}]});X.restore();
 steps3(1,C((r-.3)/.3),{labels:LAB});});
// E: morning, you in your coat: ping, one button, out the door (tracking pan)
sh(T('p1')-.1,(t,r)=>{const w1=eio(C(r/1.1)),w2=eio(C((r-2.3)/1.1));const px=lerp(-60,640,w1)+w2*560;
 cam(lerp(420,640,eio(C(r/3.4))),1150,1.2,t,.4);
 flatDiner3(t,{morn:1,clock:[7,45]});
 const press=C((r-1.3)/.3)*(1-C((r-2.1)/.3)),on=r>1.6?1:0;
 YOU(px,1790,.82,t,{flip:w2>0?0:0,walk:(w1>0&&w1<1)||(w2>0&&w2<1)?t*2.2:null,puffer:'#2f8f8a',armR:lerp(30,95,press),bendR:lerp(0,-30,press),mouth:on?'grin':'smile',eyes:on&&r<2.4?'happy':null,brow:'up',look:[.5,.3]});
 flatTable3(t,{candles:[0,0]});
 slowCooker3(540,1452,.62,{t,on,food:'raw',lid:0});
 if(r>1.6&&r<2.5)sparkles(518,1420,C((r-1.6)/.8),10,120,'#4fe08a');
 notif(338,C(r/.3)*(1-C((r-1.6)/.3)),'Memopai','⏰ 07:45 · Slow cooker ON 🍲');
 if(r>1.6)steps3(2,C((r-1.6)/.3),{labels:LAB});});
// F: 18:00, same framing as A: steam, stew, everyone cheers
sh(T('p2')-.1,(t,r)=>{const k=eio(C(r/2.4));cam(540,lerp(1290,1170,k),lerp(1.9,1.22,k),t,.5);
 dinner(t,r,{mode:'stew',clock:[6,0]});
 X.setTransform(1,0,0,1,0,0);kinWord('DINNER AT SIX ✅',540,1270,80,r-1.4,{col:'#08301a',bg:'#25d366',rot:-3,maxW:690});
 steps3(3,C((r-.2)/.3),{labels:LAB});});
// G: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean copy of shot A, wide
sh(1000,(t,r)=>{cam(540,1170,1.22,2,0);dinner(2,0);});
