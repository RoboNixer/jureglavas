// 2026-12-01 14:00 HALF-HALF "Dad! Is that your suit from 2009?!"
// craft ladder (look3.js): sm o.suit (1 | 'tight', o.pop), garment3(), dcTicket3(), dryClean3() dry-cleaner interior with moving garment conveyor, dryFront3() shop front with roller shutter, weddingHall3() reception set
// experiment: the popped button flies OUT of the top half, across the divider, and the bottom you catches it (cross-panel gag)
const DADB={hair:'curl',hairc:'#1e1410',col:'#c68b5e',beard:1};
const GOOD=Object.assign({jumper:'#2c3e66',suit:1,tie:'#e2508a'},DADB);
const OLD=Object.assign({jumper:'#8a6a3a',suit:'tight',tie:'#d9a020'},DADB);
const COAT=Object.assign({puffer:'#2a9d8f'},DADB);
const KID={hair:'pigtails',hairc:'#1e1410',col:'#c68b5e',dress:'#ff8fb1',tiec:'#ffffff'};
const ATT={hair:'bun',hairc:'#9aa0a8',col:'#f0c8a8',jumper:'#1f6f5c',tie:'#1f6f5c',lashes:1};
function withDY(dy,f){const c0=cam;cam=(cx,cy,z,t,a,rot)=>c0(cx,cy+dy,z*.93,t,a,rot);try{f()}finally{cam=c0}}
const LT='Without Memopai 😩',LB='With Memopai 😌',SP={lt:LT,lb:LB,lbY:1570};
function phoneH(hx,hy,rot=-.15,on=0){X.save();X.translate(hx,hy-30);X.rotate(rot);if(on)glow(0,0,130,'130,240,160',.5);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,on?'#25d366':'#3a4a66',0);X.restore()}
function hall(t,grey){hallway3(t,{coatCol:'#2a9d8f',lamp:grey?0:1})}

// ---------- A: Friday morning hallway. top: the 2009 suit, kid shouts; bottom: sharp suit, kid thumbs up ----------
function topA(t,r){const u=eio(C((r-.3)/2.2));cam(lerp(560,540,u),lerp(1180,1170,u),lerp(1.45,1.06,u),t,.12);hall(t,1);
 sm(560,1760,.96,Object.assign({t,eyes:'open',brow:'worried',mouth:'wavy',sweat:1,look:[-.3,0],armL:-30,bendL:20,armR:30,bendR:-20,tilt:Math.sin(t*3)*3},OLD));
 sm(830,1760,.66,Object.assign({t,flip:1,eyes:'open',brow:'up',mouth:r<2.4?'open':'grin',talk:r<2.4?t:null,look:[.7,-.3],armR:110+Math.sin(t*7)*6,bendR:-10,armL:20},KID))}
function botA(t,r){cam(lerp(520,560,eio(C(r/5))),1170,1.06,t,.1);hall(t,0);
 sm(560,1760,.96,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[-.2,-.1],armL:20,armR:150,bendR:-110,tilt:Math.sin(t*2)*3},GOOD));
 sm(830,1760,.66,Object.assign({t,flip:1,eyes:'happy',brow:'up',mouth:'grin',look:[.7,-.4],armR:150,bendR:-30,armL:20},KID));if(r>.8)sparkles(560,880,C((r-.8)/.8),8,200)}
function ovA(t,r){return (tt,y0,y1)=>{const a=C((r-.2)/.3)*(1-C((r-4.8)/.3));if(a>0)splitTag('Friday · wedding 💒',165,y0+450,'#5a6f9a','#fff',a)}}
sh(0,(t,r)=>{capMid(1040);splitPanel3(t,tt=>withDY(90,()=>topA(tt,r)),tt=>botA(tt,r),Object.assign({ovT:ovA(t,r)},SP))});

// ---------- B: Monday, the dry cleaner's (tracking walk-in): you hand over the good suit, get the pink ticket THU. top thinks 'Thursday. Easy. 🙃' ----------
function dropB(t,r,top){const u=eio(C(r/1.8));cam(lerp(330,560,u),1180,1.06,t,.1);dryClean3(t,{clock:[9,10]});
 const got=r>=2.3;sm(800,1700,.84,Object.assign({t,eyes:'happy',brow:'up',mouth:r<2?'open':'smile',talk:r<2?t:null,look:[-.6,0],armL:r>1.6&&r<2.6?100:20,bendL:-10,holdL:r>1.6&&r<2.4?(x,y)=>dcTicket3(x-40,y,.5,{rot:-.1}):null,armR:-20},ATT));
 rr(580,1330,420,60,14,'#f4efe6',7);rr(600,1390,380,420,10,'#1f6f5c',7);
 const yx=lerp(150,470,u);sm(yx,1760,.96,Object.assign({t,walk:u<1?t:null,eyes:'happy',brow:'up',mouth:'smile',look:[.6,-.1],armR:got?-60:80,bendR:got?60:-20,holdR:got?(x,y)=>dcTicket3(x+10,y-10,.45,{rot:.2}):(x,y)=>garment3(x,y-20,.55,{col:'#2c3e66',bag:0}),armL:-20},COAT));
 if(top){const a=C((r-2.7)/.3);thought3(yx+70,760,150,a,yx+40,880,(x,y)=>txt("Thursday. Easy 🙃",x,y,42,'#151515',0,'900 '))}}
function monT(t,r){return (tt,y0,y1)=>{const a=C(r/.25)*(1-C((r-4.2)/.3));if(a>0)splitTag('Monday 📅',165,y0+800,'#e2508a','#fff',a)}}
sh(T('s1')-.08,(t,r)=>{capMid(1040);splitPanel3(t,tt=>withDY(90,()=>dropB(tt,r,1)),tt=>dropB(tt,r,0),Object.assign({ovT:monT(t,r)},SP))});

// ---------- C: outside on the pavement. top: you stroll off, the ticket drops out of a pocket of receipts, a pigeon takes it; bottom: you text Memopai ----------
function topC(t,r){cam(lerp(420,620,C(r/3.4)),1220,1.08,t,.1);dryFront3(t,{walker:0});const u=eio(C((r-.2)/2.6));const yx=lerp(380,800,u);
 sm(yx,1760,.96,Object.assign({t,walk:u>0&&u<1?t:null,eyes:'happy',lid:.3,brow:'flat',mouth:'smirk',look:[.5,0],armL:30,armR:r<1.2?100:-30,bendR:r<1.2?-40:0,holdR:r<1.2?(x,y)=>dcTicket3(x,y-10,.32,{rot:.3}):null},COAT));
 pigeon3(lerp(980,690,C((r-1.4)/1.4)),1760,.8,{t,walk:r<2.8?t:0,flip:1,peck:r>2.8?(.5+.5*Math.sin(t*4))*.6:0})}
function botC(t,r){cam(lerp(500,540,C(r/3)),1200,1.08,t,.1);dryFront3(t,{});const up=eo(C(r/.4));
 sm(290,1760,.96,Object.assign({t,eyes:'open',brow:'up',mouth:r<1.6?'open':'smile',talk:r<1.6?t:null,look:[.4,-.2],armR:lerp(-20,140,up),bendR:-120,holdR:(x,y)=>phoneH(x,y,-.3,1),armL:-60,bendL:60,holdL:(x,y)=>dcTicket3(x-10,y,.4,{rot:-.2})},COAT));
 const mp=C((r-1.6)/.5);if(mp>0)memo(780,1500,.42,{t,wave:1,hop:mp,glow:1})}
function chatC(t,r){return (tt,y0,y1)=>{const y=y0+150;
 waBubble(900,y-20,440,'“Thursday at 5, remind me: pick up my suit 👔”',1,C((r-.2)/.3),'09:14');
 if(r>1.5)waBubble(470,y+215,430,'✅ Got it! Thu 17:00 · 👔 Pick up suit',0,C((r-1.5)/.3),'09:14');
 splitTag('① You text Memopai 💬',165,y0+800,'#1faa59','#fff',C((r-.1)/.3))}}
sh(T('s2')-.08,(t,r)=>{capMid(1040);splitPanel3(t,tt=>withDY(90,()=>topC(tt,r)),tt=>botC(tt,r),Object.assign({ovB:chatC(t,r)},SP))});

// ---------- D: Thursday. top 18:05: you run up, the shutter is down, CLOSED, your suit behind the glass; bottom 17:00: ping -> you collect the suit ----------
function topD(t,r){const run=eio(C(r/1.4));cam(lerp(700,460,eio(C(r/2.6))),1200,lerp(1.0,1.12,eio(C(r/3))),t,.1);dryFront3(t,{dusk:1,shut:.42+.04*Math.sin(t),sign:'closed'});
 const x=lerp(-60,440,run),at=r>1.4;sm(x,1760,.96,Object.assign({t,walk:!at?t*1.8:null,eyes:at?'open':'open',brow:at?'sad':'worried',mouth:at?'o':'open',sweat:1,look:[-.5,-.2],armL:at?150:40,bendL:at?-60:20,armR:at?150:-40,bendR:at?60:20,lean:at?-6:8},COAT))}
function botD(t,r){const u=eio(C(r/2.2));cam(lerp(600,520,u),1180,lerp(1.0,1.1,u),t,.1);dryClean3(t,{clock:[17,0]});
 const hand=r>1.6;sm(800,1700,.84,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[-.6,-.1],armL:hand&&r<2.6?100:20,bendL:-10,holdL:hand&&r<2.6?(x,y)=>garment3(x-30,y-40,.5,{col:'#2c3e66'}):null,armR:-20},ATT));
 rr(580,1330,420,60,14,'#f4efe6',7);rr(600,1390,380,420,10,'#1f6f5c',7);
 const yx=lerp(160,450,eio(C(r/1.5)));const has=r>=2.6;sm(yx,1760,.96,Object.assign({t,walk:r<1.5?t:null,eyes:has?'happy':'open',brow:'up',mouth:has?'grin':'smile',look:[.6,-.1],armR:has?100:-20,bendR:has?-30:0,holdR:has?(x,y)=>garment3(x,y-30,.55,{col:'#2c3e66'}):null,armL:-20},COAT));if(has)sparkles(yx+60,900,C((r-2.6)/.8),8,180)}
function pingD(t,r){return (tt,y0,y1)=>{const p=C((r-.05)/.3)*(1-C((r-1.5)/.2));if(p>0){X.save();X.globalAlpha=C(p*2);const yy=y0+150+lerp(-60,0,eo(p));X.shadowColor='rgba(0,0,0,.3)';X.shadowBlur=20;rr(160,yy,740,150,34,'rgba(250,250,252,.98)',5);X.shadowColor='transparent';avatar(240,yy+75,48,4);
  txt('Memopai · Thu 17:00',300,yy+48,30,'#6b7280',0,'700 ','left');txt('⏰ Pick up your suit 👔',300,yy+100,38,'#151515',0,'800 ','left');X.restore()}
  splitTag(r<2.6?'② 17:00: ping ⏰':'③ Suit collected ✅',165,y0+800,'#1faa59','#fff',C((r-.1)/.3))}}
function thuT(t,r){return (tt,y0,y1)=>{const a=C(r/.25)*(1-C((r-4)/.3));if(a>0)splitTag('Thursday 18:05',165,y0+800,'#5a6f9a','#fff',a)}}
sh(T('s3')-.08,(t,r)=>{capMid(1040);splitPanel3(t,tt=>withDY(90,()=>topD(tt,r)),tt=>botD(tt,r),Object.assign({ovT:thuT(t,r),ovB:pingD(t,r)},SP))});

// ---------- E: Saturday, hallway mirror push-in. top: breathe in... POP, the button shoots out of the top half; bottom: you catch it, wink ----------
const POPR=1.5;
function topE(t,r){const u=eio(C(r/1.6));cam(540,lerp(1180,1240,u),lerp(1.06,1.4,u),t,.08);hall(t,1);const pop=r>POPR;const inh=C((r-.4)/1.0);
 sm(540,1760,.96+(pop?0:inh*.03),Object.assign({t,pop:pop?1:0,eyes:pop?'open':'closed',brow:pop?'up':'worried',mouth:pop?'o':'wavy',sweat:1,look:[0,.3],armL:-20-inh*20,armR:20+inh*20},OLD))}
function botE(t,r){cam(lerp(540,560,C(r/3)),1170,1.06,t,.1);hall(t,0);const cat=r>POPR+.75;
 sm(540,1760,.96,Object.assign({t,eyes:cat?'wink':'happy',brow:'up',mouth:cat?'smirk':'smile',look:[.4,-.4],armL:20,armR:cat?130:lerp(20,120,C((r-POPR)/.6)),bendR:-30,holdR:cat?(x,y)=>{circ(x,y-10,16,'#3a2a1a',5)}:null},GOOD));if(cat)sparkles(640,820,C((r-POPR-.75)/.8),8,140)}
function popFly(r){const p=C((r-POPR)/.75);if(p<=0||p>=1)return;X.save();X.setTransform(1,0,0,1,0,0);const x=lerp(560,700,p),y=lerp(700,1290,p)-Math.sin(p*Math.PI)*260;
 X.translate(x,y);X.rotate(p*14);circ(0,0,22,'#3a2a1a',6);for(const[a,b]of[[-7,-6],[7,-6],[-7,6],[7,6]])circ(a,b,3.5,'#c9a77a',0);X.restore();
 if(p<.35){X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=1-p/.35;txt('POP!',560,600,90,'#ffd23f',16,'900 ');X.restore()}}
sh(T('k1')-.08,(t,r)=>{capMid(1040);splitPanel3(t,tt=>withDY(90,()=>topE(tt,r)),tt=>botE(tt,r),SP);popFly(r)});

// ---------- F: the wedding. top: you in the 2009 suit, gaping shirt, kid giggles; bottom: sharp, camera flash -> the warm half takes over ----------
function topF(t,r){cam(540,1180,1.06,t,.1);weddingHall3(t,{});
 sm(560,1760,.96,Object.assign({t,pop:1,eyes:'open',lid:.4,brow:'flat',mouth:'wavy',look:[-.3,0],armL:-10,armR:10},OLD));
 sm(800,1760,.66,Object.assign({t,flip:1,eyes:'closed',brow:'up',mouth:'grin',look:[.7,-.3],armR:110,bendR:-120,armL:-110,bendL:120,tilt:Math.sin(t*12)*5},KID))}
function sortedF(t,r){const fl=Math.max(0,1-Math.abs(r-1.2)/.15);cam(lerp(560,540,C(r/2)),lerp(1200,1150,C(r/2)),lerp(1.08,1.0,eo(r/2)),t,.1);weddingHall3(t,{flash:fl});
 sm(560,1760,.96,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.1,-.2],armL:150,bendL:-30,armR:-20,tilt:Math.sin(t*2)*4},GOOD));
 sm(800,1760,.66,Object.assign({t,flip:1,eyes:'happy',brow:'up',mouth:'grin',look:[.7,-.4],armR:150,bendR:-30,armL:20},KID));if(r>1.2)sparkles(560,860,C((r-1.2)/.8),10,240)}
sh(T('p1')-.08,(t,r)=>{const d=lerp(960,0,eio(C((r-1.1)/.9)));if(d<300)capLow();else capMid(1040);
 splitPanel3(t,tt=>withDY(90,()=>topF(tt,r)),tt=>sortedF(tt,r),Object.assign({div:d},SP));if(r>2.1)label3('You, sorted 😌',C((r-2.1)/.2))});
sh(T('cta'),(t,r)=>{capLow();endcard(t,r)});
// cover: clean copy of A (no tags)
function topCv(t){cam(600,1330,1.7,t,0);hall(t,1);sm(560,1760,.96,Object.assign({t,eyes:'open',brow:'worried',mouth:'wavy',sweat:1,look:[-.3,0],armL:-30,bendL:20,armR:30,bendR:-20},OLD));sm(830,1760,.66,Object.assign({t,flip:1,eyes:'open',brow:'up',mouth:'open',look:[.7,-.3],armR:115,bendR:-10,armL:20},KID))}
sh(1000,(t,r)=>{capMid(1040);splitPanel3(t,tt=>withDY(90,()=>topCv(tt)),tt=>botA(tt,3.0),SP)});
