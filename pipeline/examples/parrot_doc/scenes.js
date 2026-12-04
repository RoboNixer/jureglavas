// 2026-12-04 10:00 FUN FACT — "Mum! Even the parrot says 'tomorrow' now!" (grey parrots copy the sounds they hear most)
// EXPERIMENT: the animal is IN the frame-1 home picture (pet grey parrot on the flat-tyre bike) -> short doc beats (rainforest + Alex lab) -> one-off 17:30 reminder.
// craft ladder: look3 parrot3()/parrotSay3()/bike3()/pump3(); look4doc v8 docJungle()/docSound(); score_core squawk()
const KID=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'pigtails',hairc:'#c0562a',tiec:'#2bb3a3',col:'#f1c9a5',jumper:'#7b5cd6',lashes:1,seed:7.1},o));
const YOU=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'long',hairc:'#1c1410',col:'#a8724a',jumper:'#e07a3a',lashes:1,seed:4.4},o));
const LAB=['You text Memopai 💬','It pings at 17:30 ⏰','Tyre pumped ✅'];
const nopb=fn=>{const _pb=pblur;pblur=(px,f)=>f();fn();pblur=_pb;};
const BKX=600,BKY=1660,BKS=1.0; // bike position in the hallway
function hall(t){nopb(()=>hallway3(t,{mess:1,coatCol:'#5a6f8a'}));}
// kid's bike + Kiwi on the handlebar; returns handlebar point
function bikeKiwi(t,o={}){const b=bike3(o.x??BKX,BKY,BKS,{flat:o.flat??1,roll:o.roll||0,col:'#2bb3a3',basket:1});
 if(!o.noBird)parrot3(b.bar[0]+6,b.bar[1]+4,.68,{t,talk:o.talk,bob:o.bob,flap:o.flap||0,look:o.look||[1,0]});return b;}
// A: HOOK. tight on Kiwi squawking TOMORROW over the flat tyre, pull out to the kid holding the bike, pointing at the parrot
sh(0,(t,r)=>{const k=eio(C((r-.2)/2.3));cam(lerp(580,560,k),lerp(1300,1230,k),lerp(1.4,1.0,k),t,.45);hall(t);
 KID(290,BKY,.8,t,{look:[1,-.4],eyes:'wide',brow:'angry',mouth:r<2.6?'open':'frown',talk:r<2.6?t:0,armR:lerp(30,62,eo(C(r/.4)))+Math.sin(t*7)*5,bendR:-10,armL:-30,bendL:40});
 const b=bikeKiwi(t,{talk:r<1.6?t:false,bob:1,flap:r<1.4?Math.abs(Math.sin(t*8)):0});
 parrotSay3('TOMORROW!',Math.min(700,b.bar[0]-10),b.bar[1]-280,C(r/.25),{t,tx:b.bar[0]+30,ty:b.bar[1]-170,size:62});});
// B: whip-pan right to YOU in the hallway with the phone, guilty push-in; Kiwi squawks again
sh(T('f1')-.08,(t,r)=>{const k=eo(C(r/3));cam(lerp(560,640,k),lerp(1230,1180,k),lerp(1.0,1.28,k),t,.4,lerp(-6,0,eo(r/.4)));hall(t);
 KID(290,BKY,.8,t,{look:[1,0],eyes:'open',brow:'angry',mouth:'flat',armL:150,bendL:40,armR:150,bendR:40});
 const b=bikeKiwi(t,{look:[1,0],bob:1});
 YOU(lerp(1000,800,eo(C(r/1))),BKY,.92,t,{flip:1,walk:r<1?t:null,eyes:'open',lid:.3,brow:'worried',mouth:'wavy',sweat:r>1.3,look:[-1,.1],armR:80,bendR:-95,holdR:(x,y)=>{rr(x-22,y-70,44,80,10,'#222',5);rr(x-16,y-62,32,60,6,'#5ad1a0',0)}});
 if(r>.3&&r<1.6)parrotSay3('TOMORROW!',Math.min(700,b.bar[0]-10),b.bar[1]-270,C((r-.3)/.25),{t,tx:b.bar[0]+30,ty:b.bar[1]-170,size:50});
 if(r>1.4)label3('You, 12 tomorrows later 😬',C((r-1.4)/.3));});
// C: whip to the rainforest at dawn: a little bird sings (orange arcs), the grey parrot copies the same sound; slow lateral pan
sh(T('b1')-.08,(t,r)=>{const k=eio(C(r/2.4));cam(lerp(420,560,k),lerp(1120,1100,k),lerp(1.3,1.38,k),t,.3,lerp(8,0,eo(r/.5)));
 docJungle(t,{branchY:1250});
 robin3(250,1238,.85,{t,sp:'tit',mood:'happy',hop:Math.abs(Math.sin(t*3))>.97?1:0});docSound(330,1150,C(r/.3)*(1-C((r-1.1)/.3)),{t,col:'#ffb43a',dir:1});
 parrot3(620,1244,.85,{t,flip:1,look:[-1,0],talk:r>1.1&&r<2.2?t:false,bob:r>1.1&&r<2.2});
 parrot3(900,1240,.7,{t:t+1.3,flip:1,look:[-1,.2]});
 docSound(545,1060,C((r-1.1)/.3),{t,col:'#ffb43a',dir:-1});
 docChip('Grey parrot · Congo rainforest',C((r-.2)/.4));
 if(r>1.3)docPill('SAME SOUND 🎵',540,560,74,r-1.3,{bg:DOC_OR,col:'#fff'});});
// D: Alex in the research lab: word cards pop around him, counter to 100+; then whip back home: Kiwi learned ONE word
sh(T('b2')-.08,(t,r)=>{const sw=2.45;
 if(r<sw){const k=eo(C(r/2.4));cam(lerp(540,560,k),lerp(1080,1040,k),lerp(1.0,1.12,k),t,.3);docLab(t,{bx:540});
  line([[540,1560],[540,1320]],16,'#8a6a4a');line([[380,1320],[700,1320]],18,'#8a6a4a');rr(460,1550,160,22,8,'#6a4a2a',4);
  parrot3(560,1312,1.25,{t,look:[1,-.1],talk:t,bob:1});
  const W=['KEY','GREEN','CORK','SIX','NUT','PAPER'];W.forEach((w,i)=>{const a=i/W.length*6.28+t*.6,p=C((r-.2-i*.18)/.3);if(p>0){X.save();X.globalAlpha=p;rr(540+Math.cos(a)*300-80,1050+Math.sin(a)*190-34,160,68,18,'#fff',5);txt(w,540+Math.cos(a)*300,1050+Math.sin(a)*190,36,'#151515',0);X.restore()}});
  docChip('Alex the grey parrot · USA',C((r-.1)/.4));
  docPill('100+ WORDS',540,560,96,r-.3,{bg:DOC_OR,col:'#fff'});
  if(r>1.2)docPill('30 YEARS OF TESTS',540,690,52,r-1.2,{bg:'#14203a',col:'#fff'});}
 else{const rr2=r-sw,k=eo(C(rr2/1.2));cam(lerp(640,610,k),lerp(1330,1300,k),lerp(2.0,1.8,k),t,.4,lerp(-8,0,eo(rr2/.3)));hall(t);
  const b=bikeKiwi(t,{talk:rr2<1?t:false,bob:1,flap:rr2<.8?Math.abs(Math.sin(t*8)):0});
  parrotSay3('TOMORROW!',Math.min(700,b.bar[0]-10),b.bar[1]-260,C(rr2/.2),{t,tx:b.bar[0]+30,ty:b.bar[1]-170,size:44});
}});
// E: Memopai beat: the chat (one-off, today 17:30)
sh(T('s1')-.1,(t,r)=>{NOFX=1;docBg('#0d3b30','#125c48','#1d8566');cam(540,lerp(990,960,eo(r/3)),lerp(.97,1.0,eo(r/3)),t,.3,lerp(2,0,eo(r/1.2)));
 phoneUI(540,980,1.12,r-.3,{typing:r>2.6&&r<3.2,list:[{a:-1,date:'TODAY'},{a:.5,me:1,text:"Remind me at 17:30: pump Ana's bike tyre 🚲",time:'08:10'},{a:3.2,me:0,text:"✅ Got it! Today · 17:30 🚲",time:'08:10'}]});
 steps3(1,C((r-.2)/.3),{labels:LAB});});
// F: 17:30, it pings; YOU pumps the tyre, it inflates; Kiwi bobs along (tracking push-in)
sh(T('s2')-.1,(t,r)=>{const k=eo(C(r/3.2));cam(lerp(620,600,k),lerp(1200,1250,k),lerp(1.05,1.25,k),t,.35);hall(t);const fl=1-C((r-1.0)/1.8);
 KID(300,BKY,.8,t,{look:[1,0],eyes:fl<.3?'happy':'open',brow:'up',mouth:fl<.3?'grin':'o',armL:fl<.3?160:20,bendL:fl<.3?20:30,armR:fl<.3?160:20,bendR:fl<.3?20:30,tilt:fl<.3?Math.sin(t*6)*4:0});
 const b=bikeKiwi(t,{flat:fl,bob:1,look:[1,.3]});const st=r>.9&&fl>0?Math.abs(Math.sin(t*5)):0;
 pump3(820,BKY,.9,{p:st,tx:b.front[0]+20,ty:b.front[1]-60});
 YOU(860,BKY,.92,t,{flip:1,eyes:'open',brow:'up',mouth:fl<.3?'grin':'smile',look:[-1,.4],lean:st*6,armR:110-st*30,bendR:-40,armL:110-st*30,bendL:-40});
 notif(338,C((r-.1)/.3)*(1-C((r-1.6)/.25)),'Memopai',"⏰ 17:30 · Pump Ana's bike tyre 🚲");
 if(r>1.7)steps3(2,C((r-1.7)/.3),{labels:LAB});});
// G: payoff in frame-1 framing: tyre full, Ana rides off, Kiwi flies along squawking DONE!
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/2.6));cam(lerp(540,600,k),lerp(1230,1220,k),lerp(1.0,1.08,k),t,.3);hall(t);
 YOU(220,BKY,.92,t,{eyes:'happy',brow:'up',mouth:'smile',look:[1,0],armL:40,bendL:10,armR:140,bendR:20});
 const bx=BKX-80+eo(C(r/2.8))*120;const b=bike3(bx,BKY,BKS,{flat:0,roll:-r*3,col:'#2bb3a3',basket:1});
 KID(b.seat[0]+6,b.seat[1]+205,.74,t,{eyes:'happy',brow:'up',mouth:'grin',look:[1,0],armR:70,bendR:-20,armL:70,bendL:-20,legR:lerp(-30,30,(Math.sin(r*6)+1)/2),legL:lerp(30,-30,(Math.sin(r*6)+1)/2)});
 const px=760+Math.sin(t*2)*16,py=lerp(1100,770,eo(C((r-.2)/1.0)))+Math.sin(t*5)*12;parrot3(px,py,.68,{t,fly:1,talk:r>1.5&&r<2.4?t:false,look:[-1,0],flip:1});
 parrotSay3('DONE! ✅',600,610,C((r-1.5)/.25),{t,tx:px-20,ty:py-120,size:62});
 if(r<1.45)steps3(3,C((r-.1)/.3),{labels:LAB});});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): frame-1 picture, clean: kid, flat-tyre bike, Kiwi squawking TOMORROW
sh(1000,(t,r)=>{cam(560,1080,1.0,t,0);hall(1.3);
 KID(290,BKY,.8,0,{look:[1,-.4],eyes:'wide',brow:'angry',mouth:'open',armR:62,bendR:-10,armL:-30,bendL:40});
 const b=bikeKiwi(0.2,{talk:0.1,flap:.6});
 parrotSay3('TOMORROW!',Math.min(700,b.bar[0]-10),b.bar[1]-280,1,{t:0,tx:b.bar[0]+30,ty:b.bar[1]-170,size:62});});
