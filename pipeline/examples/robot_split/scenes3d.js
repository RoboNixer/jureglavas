// 2026-12-08 14:00 HALF-HALF #12: YOUR HAND vs MEMOPAI (3D LEFT/RIGHT split). Same dad, same Christmas morning: left wrote 'BATTERIES!' on his hand,
// washed the dishes, and now the toy robot is dead (he robs the TV remote); right texted Memopai, the 23 Dec 10:00 ping, the robot dances.
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),HX=497.5,HZ=-2.55,KX=504.55,KZ=-2.0,LX=497.0,LZ=-1.15;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:84px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.8)/.2);txt(text,0,0,sz,col,12,'900 ');X.restore()}
function chip(text,y,a,bg='#1e2a44',fg='#fff',cx=540){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font="900 42px 'Inter Display',Inter,'Noto Color Emoji'";const w=Math.min(720,X.measureText(text).width+64);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=18;rr(cx-w/2,y-38,w,76,38,bg,0);X.shadowColor='transparent';txt(text,cx,y+2,42,fg,0,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capLow();HOMECLK.grey.visible=HOMECLK.gold.visible=false;SUITC.visible=false;const r=_b3t(s,o);if(s=='home')[HOMECLK.grey,HOMECLK.gold].forEach(c=>c.visible=false);return r};
function memoNote(cx,y,a,time,l1,l2){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.translate(cx,y+(1-eo(C(a)))*-30);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=24;rr(-175,-110,350,230,36,'#ffffff',0);X.shadowColor='transparent';
 avatar(-118,-52,34,4);txt('Memopai',-70,-66,30,'#111',0,'900 ','left');txt('WhatsApp · '+time,-70,-30,22,'#6b7280',0,'600 ','left');
 txt(l1,-150,24,32,'#111',0,'800 ','left');txt(l2,-150,70,32,'#111',0,'800 ','left');X.restore()}
function livCam(t,r,d0,d1,dur,sx=0,ly=1.25,ox=.3){const d=lerp(d0,d1,eio(C(r/dur)))*1.25;cam3(t,[LX+sx+ox,2.15,LZ+d],[LX+sx,ly,LZ],46,.3)}
function kitCam(t,r,d0,d1,dur,sx=0,ly=1.85){const d=lerp(d0,d1,eio(C(r/dur)))*1.28;cam3(t,[KX+sx+.3,2.35,KZ+d],[KX+sx,ly+.1,KZ],46,.3)}
const LBL={ll:'Your hand 😩',lr:'Memopai 😌',grey:0};
function home(tt,m){begin3d('home');homeMood(m,tt);xmasOn(1,tt)}
// LEFT Christmas morning: dead robot on the rug, kid upset, dad in a Santa hat shaking the robot box
function leftXmas(tt,R,still,o={}){home(tt,'grey');santaHat(DADX,1);santaHat(NOA,0);robot(LX+.25,LZ+.55,.2,tt,{on:0});
 P(DADX,{t:tt,x:LX-.32,z:LZ,ry:.25,face:o.face||'wide:open',aL:-1.3,aR:-1.3,shake:still?0:.02,hx:.2});rboxAt(LX-.27,1.0+Math.sin(tt*14)*.03*(still?0:1),LZ+.42,.25);
 P(NOA,{t:tt,x:LX+.55,z:LZ+.3,ry:-.45,s:.72,face:'wide:shout',talk:still?0:tt,aR:-1.5,aL:-.2})}
function rightXmas(tt,R,o={}){home(tt,'gold');santaHat(DADX,1);santaHat(NOA,0);robot(LX+.2,LZ+.55,0,tt,{on:1,dance:1});const hp=Math.abs(Math.sin(tt*5))*.2;
 P(DADX,{t:tt,x:LX-.35,z:LZ,ry:.3,face:'happy:grin',aL:-2.6+Math.sin(tt*6)*.3,aR:-2.6-Math.sin(tt*6)*.3,hop:hp*.5});
 P(NOA,{t:tt,x:LX+.6,z:LZ+.3,ry:-.4,s:.72,hop:hp,face:'happy:grin',aL:-2.7,aR:-2.7+Math.sin(tt*8)*.4})}

// A: HOOK. 25 DEC. LEFT dead robot + kid's line; RIGHT dancing robot
function shotA(t,r,still){const R=still?1.2:r;split3LRd(t,tt=>{leftXmas(tt,R,still);livCam(tt,R,7.0,6.3,4,.15)},tt=>{rightXmas(tt,R);livCam(tt,R,7.0,6.3,4,.15)},LBL);
 if(still)return;chip('CHRISTMAS MORNING 🎄',440,1,'#b3202a');popTxt([300,640],'🔋 Not included',(r-.4)/2.6,'#ffffff',44);popTxt([770,640],'🤖 It dances!',(r-.7)/2.6,'#ffd23f',50)}
sh(0,(t,r)=>shotA(t,r,0));

// B: 'Same dad. Same Christmas...' both cameras crane up and back to show the tree; LEFT dad stares at his empty palm, RIGHT high five
sh(T('h1'),(t,r)=>{const dur=T('s1')-T('h1');split3LRd(t,tt=>{home(tt,'grey');santaHat(DADX,1);robot(LX+.25,LZ+.55,.2,tt,{on:0});
  P(DADX,{t:tt,x:LX-.32,z:LZ,ry:.15,face:'wide:flat',aR:-1.9,zR:-.3,aL:-.2,hx:.35});P(NOA,{t:tt,x:LX+.55,z:LZ+.3,ry:-.45,s:.72,face:'sad:sad',aL:-.2,aR:-.2});livCam(tt,r,6.0,7.6,dur,-.2,1.35)},
 tt=>{home(tt,'gold');santaHat(DADX,1);robot(LX+.2,LZ+.55,0,tt,{on:1,dance:1});const hf=C((r-1.0)/.4);P(DADX,{t:tt,x:LX-.32,z:LZ,ry:.6,face:'happy:grin',aR:-2.9*hf,aL:-.3});
  P(NOA,{t:tt,x:LX+.38,z:LZ+.35,ry:-.7,s:.72,hop:hf>0&&hf<1?.2:0,face:'happy:grin',aL:-2.9*hf});livCam(tt,r,6.0,7.6,dur,-.2,1.35)},LBL);
 popTxt([300,1150],'✋ ...it was here',(r-.9)/2.2,'#ffffff',42)});

// C: 'Early December, he wrote batteries on his hand.' full screen, orbit; dad holds the robot box, 2D close-up palm gets written on
sh(T('s1'),(t,r)=>{const dur=T('s2')-T('s1');home(t,'gold');santaHat(DADX,0);
 P(DADX,{t,x:LX,z:LZ,ry:-.1,face:r>1.2?'happy:smile':'wide:open',aL:-1.25,aR:-.9,hx:.25});const v=handPos(DADX,'L');rboxAt(v.x+.15,v.y-.25,v.z+.12,-.1);
 const a=lerp(-.45,.15,eio(C(r/dur)));const d=lerp(5.6,4.6,eio(C(r/dur)));cam3(t,[LX+Math.sin(a)*d,2.2,LZ+Math.cos(a)*d],[LX,1.45,LZ],46,.3);
 chip('8 DECEMBER',440,C(r/.3),'#1e2a44');handCard(560,1170,C((r-.5)/.3),C((r-.7)/1.1),0,{pen:1})});

// D: 'Left Dad washed the dishes.' + 'Right Dad texted Memopai...' LEFT kitchen sink, scrubbing, ink bubbles away. RIGHT the WhatsApp message + ✅
sh(T('s2'),(t,r)=>{const dur=T('s4')-T('s2'),m0=T('s3')-T('s2');
 split3LRd(t,tt=>{home(tt,'grey');santaHat(DADX,0);const sc=Math.sin(tt*9);P(DADX,{t:tt,x:KX,z:KZ,ry:-.1,face:'happy:smile',aL:-1.0+sc*.25,aR:-1.0-sc*.25});kitCam(tt,r,6.4,5.6,dur)},
  tt=>{home(tt,'gold');santaHat(DADX,0);P(DADX,{t:tt,x:LX,z:LZ,ry:-.15,hold:'phone',aR:-1.55,zR:.2,face:r>m0+2?'happy:grin':'happy:smile',hx:.2});livCam(tt,r,6.2,5.3,dur,0,1.45)},LBL);
 handCard(290,960,C(r/.3)*(1-C((r-m0-.3)/.4)),1,C((r-.3)/(m0-.2)),{s:.72,rot:-.12});
 UI();const rv=m0+.25;if(r>rv)waBubble(955,600,380,'On 23 Dec at 10, remind me: batteries for the robot 🔋',1,C((r-rv)/.3),'21:04');
 if(r>rv+1.6)waBubble(560,900,330,'✅ Got it! Wed 23 Dec · 10:00 🔋',0,C((r-rv-1.6)/.3),'21:04');
 if(r<m0)popTxt([300,640],'🧽 Gone',(r-.6)/(m0-.4),'#ffffff',52);steps3(1,C((r-rv+.2)/.35),{y:400})});

// E: 'December 23rd, ten o'clock, it pings...' LEFT dad on the sofa with a mug, nothing happens. RIGHT ping -> he walks in with a battery pack
sh(T('s4'),(t,r)=>{const dur=T('p1')-T('s4');
 split3LRd(t,tt=>{home(tt,'grey');santaHat(DADX,0);sitOn(DADX,{t:tt,x:HX,z:HZ,y:-.08,hold:'mug',aL:-1.2,face:'sleepy:smile',hy:Math.sin(tt*.8)*.2});
   const a=lerp(-.25,.15,eio(C(r/dur)));cam3(tt,[HX+Math.sin(a)*7.6,2.1,HZ+Math.cos(a)*7.6],[HX,1.2,HZ],46,.3)},
  tt=>{home(tt,'gold');santaHat(DADX,0);const k=eio(C((r-1.7)/1.4));
   P(DADX,{t:tt,x:lerp(LX+.8,LX,k),z:lerp(LZ-.6,LZ+.2,k),ry:lerp(-.8,0,k),walk:k>0&&k<1?tt*1.2:null,face:k>0?'happy:grin':'wide:open',hold:k>0?'':'phone',aR:k>0?-1.5:-1.55,zR:.2,aL:-.3});
   if(k>0)battAt(DADX,'R');livCam(tt,r,6.6,5.7,dur,.2,1.35)},LBL);
 chip('WED 23 DEC · 10:00',440,1-C((r-1.0)/.3),'#1e2a44');popTxt([300,640],'🙂 All good?',(r-.8)/2.4,'#ffffff',46);
 memoNote(760,700,C((r-.2)/.3)*(1-C((r-1.8)/.3)),'10:00','🔋 Batteries for','the robot');popTxt([780,1150],'🔋 x4',(r-2.4)/1.6,'#ffd23f',62);steps3(2,C((r-.3)/.35),{y:400})});

// F: 'Christmas morning. Only one dad is robbing the TV remote.' LEFT he pries the remote open, kid arms crossed. RIGHT robot dances. Then the warm half slides over.
sh(T('p1'),(t,r)=>{const dx=lerp(540,0,eio(C((r-2.6)/.9)));
 split3LRd(t,tt=>{home(tt,'grey');santaHat(DADX,1);robot(LX+.25,LZ+.55,.2,tt,{on:0});const op=C((r-.6)/.6);
   P(DADX,{t:tt,x:LX-.32,z:LZ,ry:.2,face:'wide:open',aL:-1.4,aR:-1.4,hx:.35,shake:.006});remoteAt(DADX,'L',op,tt);
   P(NOA,{t:tt,x:LX+.55,z:LZ+.3,ry:-.6,s:.72,face:'sad:flat',aL:-1.3,aR:-1.3,zL:.9,zR:-.9});const d=lerp(8.6,6.8,eio(C(r/2.2)));cam3(tt,[LX-.2,2.0,LZ+d],[LX-.05,1.2,LZ],46,.3)},
  tt=>{rightXmas(tt,r);const a=lerp(.35,-.2,eio(C(r/4)));cam3(tt,[LX+Math.sin(a)*8.2,2.2,LZ+Math.cos(a)*8.2],[LX+.15,1.2,LZ],46,.3)},Object.assign({dx},LBL));
 popTxt([300,1150],'📺 Sorry, TV',(r-.9)/1.7,'#ffffff',46);chip('Robot: dancing 🤖',460,C((r-3.1)/.35),'#1faa59');
 steps3(3,C((r-.2)/.35)*(1-C((r-2.9)/.3)),{y:400,labels:['You text Memopai 💬','It pings on time ⏰','Robot dances ✅']})});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: clean copy of A
sh(1000,(t,r)=>{split3LRd(t,tt=>{leftXmas(tt,1.2,1);livCam(tt,0,7.6,7.6,4,.15,1.95)},tt=>{rightXmas(tt,1.2);livCam(tt,0,7.6,7.6,4,.15,1.95)},LBL)});
