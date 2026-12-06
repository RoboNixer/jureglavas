// 2026-12-06 14:00 HALF-HALF #10: PAPER CALENDAR vs MEMOPAI (3D LEFT/RIGHT split). Same dad, same school winter show:
// left wrote it on the wall calendar (the November page fell back over it) and is on the sofa; right texted Memopai, the 17:00 ping, front row.
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),HX=497.5,HZ=-2.55,SX=400,CALX=500.9;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:84px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.8)/.2);txt(text,0,0,sz,col,12,'900 ');X.restore()}
function chip(text,y,a,bg='#1e2a44',fg='#fff',cx=540){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font="900 42px 'Inter Display',Inter,'Noto Color Emoji'";const w=Math.min(720,X.measureText(text).width+64);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=18;rr(cx-w/2,y-38,w,76,38,bg,0);X.shadowColor='transparent';txt(text,cx,y+2,42,fg,0,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capLow();HOMECLK.grey.visible=HOMECLK.gold.visible=false;SUITC&&(SUITC.visible=false);const r=_b3t(s,o);if(s=='home')[HOMECLK.grey,HOMECLK.gold].forEach(c=>c.visible=false);return r};
function memoNote(cx,y,a){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.translate(cx,y+(1-eo(C(a)))*-30);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=24;rr(-175,-110,350,230,36,'#ffffff',0);X.shadowColor='transparent';
 avatar(-118,-52,34,4);txt('Memopai',-70,-66,30,'#111',0,'900 ','left');txt('WhatsApp · 17:00',-70,-30,22,'#6b7280',0,'600 ','left');
 txt("⭐ Ela's show",-150,24,32,'#111',0,'800 ','left');txt('at 18:00',-150,70,32,'#111',0,'800 ','left');X.restore()}
// 2D calendar page that writes itself (left half)
function calCard(cx,y,a,p){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.translate(cx,y);X.rotate(-.04);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=20;rr(-160,-150,320,300,14,'#ffffff',0);X.shadowColor='transparent';
 rr(-160,-150,320,70,14,'#c0392b',0);X.fillStyle='#c0392b';X.fillRect(-160,-100,320,20);txt('THU 10 DEC',0,-112,38,'#fff',0,'900 ');const w=C(p);X.beginPath();X.rect(-160,-80,320*w,230);X.clip();
 txt("Ela's show",0,-6,48,'#1d2b5a',0,"900 ");txt('6 PM ⭐',0,66,52,'#1d2b5a',0,"900 ");X.restore()}
const LBL={ll:'Paper calendar 😩',lr:'Memopai 😌',grey:0};
function stageSet(tt,sp){begin3d('stage');STCROWD.forEach(h=>h.visible=!(Math.abs(h.position.x)<1.6&&h.position.z>3));stageLife(tt,1);showLife(tt);spot(0,0,.6,-.4,1);spot(1,0,.6,-.4,sp?1:0)}
// stage framing: from the audience aisle, low, so ELA on stage + the front-row centre seat both read
function stageCam(tt,r,d0,d1,dur,sx=0,ly=1.1,fz=1.0){const d=lerp(d0,d1,eio(C(r/dur)));cam3(tt,[SX+sx+.75,3.0,fz+d],[SX+sx*.4-.1,ly,fz],58,.3)}
function ela(tt,o){P(ELA,Object.assign({t:tt,x:SX,y:.6,z:-.3,s:.74},o));starOn(ELA,1)}
function dadSeat(tt,o){sitOn(DAD12,Object.assign({t:tt,x:SX,z:2.66,y:-.27,ry:PI},o))}
function calCam(t,r,d0,d1,dur,sx=0){const d=lerp(d0,d1,eio(C(r/dur)))*1.45;cam3(t,[CALX+sx+1.1,2.1,-3.8+d],[CALX+sx*.3-.15,1.75,-3.6],46,.3)}
function sofaCam(t,r,a0,a1,dur,R=5.4){const a=lerp(a0,a1,eio(C(r/dur)));cam3(t,[HX+Math.sin(a)*R,2.1,HZ+Math.cos(a)*R],[HX,1.6,HZ],46,.3)}

// A: HOOK. THU 18:00 the show. LEFT: Ela the star looks down at the empty RESERVED seat. RIGHT: same moment, dad in the front row filming, she waves.
function shotA(t,r,still){const R=still?1.2:r,LY=still?2.35:1.1;split3LRd(t,tt=>{stageSet(tt,0);ela(tt,{ry:.2,face:'sad:shout',talk:still?0:tt,aR:-1.3,hy:-.25});RSV.visible=true;stageCam(tt,R,4.3,3.9,4,0,LY)},
 tt=>{stageSet(tt,1);RSV.visible=false;ela(tt,{ry:.15,hop:Math.abs(Math.sin(tt*5))*.12,face:'happy:grin',aL:-2.8,aR:-.4});dadSeat(tt,{hold:'phone',aR:-2.2,zR:.2,face:'happy:grin'});stageCam(tt,R,4.3,3.9,4,0,LY)},LBL);
 if(still)return;chip('THU 18:00 · Winter show',440,1,'#0f5132');popTxt([300,1180],'🪑 empty',(r-.4)/2.4,'#ffffff',52);popTxt([760,1180],'📱 Front row!',(r-.7)/2.6,'#ffd23f',50)}
sh(0,(t,r)=>shotA(t,r,0));

// B: 'Same dad... only one of him came.' LEFT push-in on the empty seat, crowd turning. RIGHT dad stands and cheers, crane up.
sh(T('h1'),(t,r)=>{const dur=T('s1')-T('h1');split3LRd(t,tt=>{stageSet(tt,0);ela(tt,{ry:.25,face:'sad:flat',aL:-.2,aR:-.2,hy:-.3});RSV.visible=true;
  const d=lerp(3.4,2.4,eio(C(r/dur)));cam3(tt,[SX+.4,2.7,3.0+d],[SX+.26,1.2,2.9],52,.3)},
 tt=>{stageSet(tt,1);RSV.visible=false;ela(tt,{ry:.1,face:'happy:grin',aL:-2.8,aR:-2.8,hop:Math.abs(Math.sin(tt*5))*.1});const up=C((r-.5)/.6);
  if(up>0)P(DAD12,{t:tt,x:SX,z:2.66,ry:PI,aL:-2.9*up,aR:-2.9*up,face:'happy:grin'});else dadSeat(tt,{face:'happy:grin'});
  const d=lerp(3.2,3.8,eio(C(r/dur)));cam3(tt,[SX+.75,lerp(2.9,3.3,eio(C(r/dur))),1.0+d+.6],[SX-.1,1.15,.9],58,.3)},LBL);
 popTxt([300,640],"Where's Dad? 👀",(r-.9)/2.2,'#ffffff',44)});

// C: 'Monday. You write it on the calendar... then never look at it again.' LEFT: he lifts the November page, writes, lets it fall back. RIGHT: same kitchen, he takes out his phone.
sh(T('s1'),(t,r)=>{const dur=T('s2')-T('s1');split3LRd(t,tt=>{begin3d('home');homeMood('grey',tt);const lift=r<.4?C(r/.4):r<2.4?1:1-eio(C((r-2.4)/.35));calPage(lift);
  P(DAD12,{t:tt,x:CALX-.15,z:-3.25,ry:PI,aR:r<2.4?-2.4+Math.sin(tt*14)*.08:-.3,aL:lift>0&&r<2.4?-2.9:-.2,face:'happy:smile'});calCam(tt,r,3.6,3.0,dur,.2)},
 tt=>{begin3d('home');homeMood('grey',tt);calPage(0);P(DAD12,{t:tt,x:CALX-.15,z:-3.0,ry:r<1.2?PI:lerp(PI,2*PI,eio(C((r-1.2)/.6))),hold:r>1.6?'phone':'',aR:r>1.6?-1.55:-.2,zR:.2,face:'happy:smile'});calCam(tt,r,3.6,3.0,dur,.2)},LBL);
 chip('MONDAY',440,C(r/.3),'#1e2a44');calCard(300,760,C((r-.5)/.3)*(1-C((r-2.3)/.25)),C((r-.6)/1.3));popTxt([300,1150],'Page falls back 🙃',(r-2.6)/1.8,'#ffffff',42)});

// D: 'Or you text Memopai once...' RIGHT: WhatsApp message + ✅. LEFT: he walks off, the calendar shows NOVEMBER, camera drifts to it.
sh(T('s2'),(t,r)=>{const dur=T('s3')-T('s2');split3LRd(t,tt=>{begin3d('home');homeMood('grey',tt);calPage(0);const k=eio(C(r/2.5));P(DAD12,{t:tt,x:CALX-.15-k*2.0,z:-3.25+k*1.2,ry:lerp(PI,-PI/2,C(r/.5)),walk:tt,face:'happy:smile'});calCam(tt,r,3.2,2.2,dur,0)},
 tt=>{begin3d('home');homeMood('grey',tt);calPage(0);P(DAD12,{t:tt,x:CALX-.15,z:-3.0,ry:2*PI,hold:'phone',aR:-1.55,zR:.2,face:r>2.4?'happy:grin':'happy:smile',hx:.15});calCam(tt,r,3.4,2.8,dur,0)},LBL);
 UI();const rv=.6;if(r>rv)waBubble(955,600,380,"Thursday at 5, remind me: Ela's show at 6 ⭐",1,C((r-rv)/.3),'08:41');
 if(r>rv+1.6)waBubble(560,880,330,'✅ Got it! Thu 17:00 ⭐',0,C((r-rv-1.6)/.3),'08:41');steps3(1,C((r-rv+.3)/.35),{y:400})});

// E: 'Thursday at five, it pings you. So you grab your coat.' LEFT: sofa, TV glow, popcorn. RIGHT: ping, he jumps up and hurries out.
sh(T('s3'),(t,r)=>{const dur=T('s4')-T('s3');split3LRd(t,tt=>{begin3d('home');homeMood('gold',tt);sitOn(DAD12,{t:tt,x:HX,z:HZ,y:-.08,face:'sleepy:smile',aL:-.3,aR:-1.2+Math.max(0,Math.sin(tt*3))*.6});pinTo(POPCORN,DAD12,'R');sofaCam(tt,r,.35,-.05,dur)},
 tt=>{begin3d('home');homeMood('gold',tt);const k=eio(C((r-1.2)/2.0));if(k<=0)sitOn(DAD12,{t:tt,x:HX,z:HZ,y:-.08,hold:'phone',aR:-1.55,zR:.2,face:r>.6?'wide:open':'sleepy:smile'});
  else P(DAD12,{t:tt,x:HX+k*2.6,z:HZ+.6+k*1.4,ry:lerp(0,1.0,k),walk:tt*1.3,wsp:12,face:'happy:grin',aL:-.6});sofaCam(tt,r,-.05,.45,dur)},LBL);
 chip('THU 17:00',440,1-C((r-.6)/.3),'#1e2a44');memoNote(740,700,C((r-.3)/.3)*(1-C((r-2.6)/.3)));steps3(2,C((r-1.0)/.35),{y:400});popTxt([300,1150],'📺 Movie night',(r-.5)/2.4,'#ffffff',42)});

// F: 'The other you? On the sofa. Nobody flipped the calendar past November.' LEFT: pan from the sofa to the NOVEMBER calendar. RIGHT: front row, filming, Ela waves.
sh(T('s4'),(t,r)=>{const dur=T('p1')-T('s4');split3LRd(t,tt=>{begin3d('home');homeMood('grey',tt);calPage(0);sitOn(DAD12,{t:tt,x:HX,z:HZ,y:-.08,face:'sleepy:smile',aR:-1.0});pinTo(POPCORN,DAD12,'R');
  const k=eio(C((r-.6)/1.6));const lx=lerp(HX,CALX,k),lz=lerp(HZ,-3.8,k),ly=lerp(1.35,2.1,k);cam3(tt,[lerp(HX+1.2,CALX+.4,k),lerp(2.0,2.1,k),lerp(HZ+5.0,-3.8+1.9,k)],[lx,ly,lz],46,.3)},
 tt=>{stageSet(tt,1);RSV.visible=false;ela(tt,{ry:.15,face:'happy:grin',aL:-2.7,hop:Math.abs(Math.sin(tt*4))*.1});dadSeat(tt,{hold:'phone',aR:-2.2,zR:.2,face:'happy:grin'});stageCam(tt,r,3.8,4.3,dur,0)},LBL);
 popTxt([300,640],'STILL NOVEMBER 🗓️',(r-2.0)/1.8,'#ffd23f',44);steps3(3,C((r-1.2)/.35),{y:400,labels:['You text Memopai 💬','It pings on time ⏰','Dad was there ✅']})});

// G: 'Your kid looks for one face in the crowd. And there you are.' LEFT: push-in on Ela's face scanning the crowd. Then the warm half slides over: she finds him, hugs after the bow.
sh(T('p1'),(t,r)=>{const dx=lerp(540,0,eio(C((r-1.6)/.9)));
 split3LRd(t,tt=>{stageSet(tt,0);RSV.visible=true;ela(tt,{ry:Math.sin(tt*1.5)*.4,face:'sad:flat',aL:-.2,aR:-.2,hy:-.2});const d=lerp(3.6,2.5,eio(C(r/1.6)));cam3(tt,[SX+.3,1.7,-.3+d],[SX,1.35,-.3],46,.3)},
  tt=>{stageSet(tt,1);RSV.visible=false;const k=eio(C((r-1.8)/1.0));P(ELA,{t:tt,x:SX-.25,y:.6,z:lerp(-.3,.55,k),s:.74,ry:.25,face:'happy:grin',aL:-2.4,aR:-2.4});starOn(ELA,1);
   P(DAD12,{t:tt,x:SX+.35,y:lerp(0,.6,k),z:lerp(2.66,.75,k),ry:lerp(PI,-.5,C(r/.8)),face:'happy:grin',aL:-2.2,aR:-2.2,walk:k>0&&k<1?tt:null});
   const a=lerp(.35,-.1,eio(C(r/3)));cam3(tt,[SX+Math.sin(a)*4.6,1.8,.5+Math.cos(a)*4.6],[SX,1.3,.5],46,.3)},Object.assign({dx},LBL));
 chip('Front row 😌',460,C((r-2.4)/.35),'#1faa59')});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: clean copy of A
sh(1000,(t,r)=>shotA(t,1.2,1));
