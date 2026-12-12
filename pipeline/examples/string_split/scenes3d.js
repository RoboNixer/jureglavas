// 2026-12-12 14:00 HALF-HALF #16: STRING ON YOUR FINGER vs MEMOPAI (3D LEFT/RIGHT split). Same dad, same Saturday, tree market closes at 18:00.
// Left: he ties a string round his finger, naps, 18:05 the market is shut, the family's 'tree' is a coat stand in tinsel and his finger is a ball of string.
// Right: he texts Memopai 'Today at 4 PM, remind me: pick up the Christmas tree', 16:00 ping, he carries a netted tree home, lit tree.
const TX=HO-.55,TZ=-2.0;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:84px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.8)/.2);txt(text,0,0,sz,col,12,'900 ');X.restore()}
function chipS(text,y,a,bg='#1e2a44',fg='#fff',cx=540,sz=42){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font=`900 ${sz}px 'Inter Display',Inter,'Noto Color Emoji'`;const w=Math.min(cx==540?740:400,X.measureText(text).width+64);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=18;rr(cx-w/2,y-38,w,76,38,bg,0);X.shadowColor='transparent';
 const k=Math.min(1,(w-40)/X.measureText(text).width);X.translate(cx,y+2);X.scale(k,k);txt(text,0,0,sz,fg,0,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capLow();return _b3t(s,o)};
function memoNote(cx,y,a,time,l1,l2){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.translate(cx,y+(1-eo(C(a)))*-30);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=24;rr(-175,-110,350,230,36,'#ffffff',0);X.shadowColor='transparent';
 avatar(-118,-52,34,4);txt('Memopai',-70,-66,30,'#111',0,'900 ','left');txt('WhatsApp · '+time,-70,-30,22,'#6b7280',0,'600 ','left');
 txt(l1,-150,24,32,'#111',0,'800 ','left');txt(l2,-150,70,32,'#111',0,'800 ','left');X.restore()}
const LBL={ll:'String on finger 😩',lr:'Memopai 😌'};
// room: 'tree' = real lit tree, 'stand' = coat stand in tinsel, 'none' = empty corner
function room(t,which){begin3d('home');homeMood('gold',t);xtree(t);if(which!='tree')XTREE.visible=false;coatStand(which=='stand',t);giftsSet(which=='tree'?1:0)}
let SIDE=0;const _sp3=split3LRd;split3LRd=function(t,l,r,o){return _sp3(t,tt=>{SIDE=-1;l(tt)},tt=>{SIDE=1;r(tt)},o)};
// SIDE shift keeps each half's pair inside its safe column (x 100..540 / 540..980)
function tcam(t,r,d0,d1,dur,o={}){const d=lerp(d0,d1,eio(C(r/dur))),sx=SIDE*.32;cam3(t,[TX+sx+(o.ox||.2),o.cy||2.1,TZ+d],[TX+sx+(o.lx||0),o.ly||1.2,TZ],46,.3)}
function dad(o){P(DADS,Object.assign({},o));yarnHand(DADS,o.yarn||0,o.t||0)}
function lila(o){P(LILS,Object.assign({s:.72},o))}
// LEFT 18:05: coat stand 'tree', dad holding up the string ball, kid shouting at him
function leftPM(tt,still,o={}){room(tt,'stand');const sw=still?0:Math.sin(tt*3);
 dad({t:tt,x:TX-.72,z:-1.3,ry:.55,face:o.dface||'wide:open',aR:-1.25+sw*.08,zR:.1,aL:-.4,yarn:o.yarn==null?1:o.yarn,hx:.15});
 lila({t:tt,x:TX+.62,z:-1.25,ry:-.5,face:o.face||'wide:shout',talk:still?0:tt,aR:-1.5,zR:-.35,aL:-.2})}
function rightPM(tt,o={}){room(tt,'tree');const hp=Math.abs(Math.sin(tt*5))*.14;
 dad({t:tt,x:TX-.72,z:-1.3,ry:.35,face:'happy:grin',aR:-.4,aL:-2.5+Math.sin(tt*6)*.2});
 lila({t:tt,x:TX+.62,z:-1.25,ry:-.4,hop:o.still?0:hp,face:'happy:grin',aL:-2.7,aR:-2.7+Math.sin(tt*8)*.4})}

// A: HOOK. LEFT coat stand + string ball + kid's line; RIGHT real lit tree, kid hopping
function shotA(t,r,still){const R=still?1.4:r;split3LRd(t,tt=>{leftPM(tt,still);tcam(tt,R,11.6,10.6,4)},tt=>{rightPM(tt,{still});tcam(tt,R,11.6,10.6,4)},LBL);
 if(still)return;chipS('TREE MARKET CLOSES 18:00 🎄',450,C(r/.3),'#b3202a');popTxt([290,700],'🧥 Coat stand',(r-.6)/2.4,'#ffffff',46);popTxt([790,700],'🎄 Real tree!',(r-.9)/2.4,'#ffd23f',48)}
sh(0,(t,r)=>shotA(t,r,0));

// B: 'Same dad. Same Saturday...' crane up + back in both halves; left he stares at the string ball
sh(T('h1'),(t,r)=>{const dur=T('s1')-T('h1'),cy=lerp(1.8,3.0,eio(C(r/dur)));
 split3LRd(t,tt=>{leftPM(tt,0,{face:'sad:flat',dface:'wide:flat'});tcam(tt,r,9.6,11.2,dur,{cy})},tt=>{rightPM(tt);tcam(tt,r,9.6,11.2,dur,{cy})},LBL);
 chipS('SATURDAY · 18:05',450,C(r/.3),'#1e2a44');popTxt([290,1150],'🧶 ...what for?',(r-1.0)/2.2,'#ffffff',44)});

// C: morning. LEFT he ties a red string round his finger at the dining table. RIGHT he texts Memopai (bubble + ✅)
const TBX=HO+2.75;
sh(T('s1'),(t,r)=>{const dur=T('s3')-T('s1'),m0=T('s2')-T('s1');
 split3LRd(t,tt=>{room(tt,'none');const tie=C((r-.4)/1.6),wig=tie>0&&tie<1?Math.sin(tt*14)*.15:0;
   dad({t:tt,x:TBX,z:-1.6,ry:0,face:tie<1?'wide:o':'happy:smile',aR:-1.3,zR:.25,aL:-1.25+wig,zL:-.35,hx:.4,yarn:.04+tie*.08});
   const a=lerp(-.25,.1,eio(C(r/dur)));cam3(tt,[TBX+Math.sin(a)*5.6,1.9,-1.0+Math.cos(a)*5.6],[TBX,1.05,-1.2],46,.3)},
  tt=>{room(tt,'none');dad({t:tt,x:TBX,z:-1.6,ry:0,hold:'phone',aR:-1.55,zR:.2,aL:-.25,face:r>m0+1.8?'happy:grin':'happy:smile',hx:.3});
   cam3(tt,[TBX+.15,1.95,lerp(3.8,3.1,eio(C(r/dur)))],[TBX,1.15,-1.3],46,.3)},LBL);
 chipS('SATURDAY · 10:00',450,C(r/.3)*(1-C((r-m0+.2)/.3)),'#1e2a44');popTxt([290,1120],'🧶 Tied! Can\'t forget',(r-1.6)/(m0-1.2),'#ffffff',40);
 UI();const rv=m0+.2;if(r>rv)waBubble(1000,1040,420,'Today at 4 PM, remind me: pick up the Christmas tree 🎄',1,C((r-rv)/.3),'10:02');
 if(r>rv+1.5)waBubble(560,1300,380,'✅ Got it! Today · 16:00 🎄',0,C((r-rv-1.5)/.3),'10:02');steps3(1,C((r-rv+.2)/.35),{y:400})});

// D: 'Four o'clock: ping.' LEFT 16:00 asleep on the sofa, string on his finger. RIGHT ping -> grabs the car keys, walks off
sh(T('s3'),(t,r)=>{const dur=T('s4')-T('s3');
 split3LRd(t,tt=>{room(tt,'stand');P(DADS,{t:tt,x:HO-2.55,z:-2.32,y:-.06,ry:.1,face:'sleepy:flat',hx:.35,hz:.15+Math.sin(tt*1.2)*.04,aL:-.3,aR:-.9,zR:.2});sitPose(DADS);yarnHand(DADS,.08,tt);
   const k=eio(C(r/dur));cam3(tt,[HO-2.4,lerp(2.4,2.0,k),lerp(4.4,3.4,k)],[HO-2.5,1.0,-2.3],46,.3)},
  tt=>{room(tt,'none');const go=C((r-1.3)/1.2);dad({t:tt,x:lerp(TBX,TBX+1.4,eio(go)),z:-1.5,ry:go>0?1.4:0,walk:go>0&&go<1?tt*1.3:null,hold:go>0?'':'phone',aR:go>0?null:-1.55,zR:.2,face:go>0?'happy:grin':'wide:o',hx:go>0?0:.3});
   cam3(tt,[TBX+.4+go*.9,2.0,2.9],[TBX+.2+go*.9,1.3,-1.3],46,.3)},LBL);
 chipS('16:00',450,C(r/.3),'#1e2a44');popTxt([290,760],'z z z',(r-.3)/2.2,'#ffffff',60);
 memoNote(780,760,C((r-.05)/.3)*(1-C((r-1.5)/.3)),'16:00','🎄 Pick up the','Christmas tree');popTxt([790,1120],'🔑 Go!',(r-1.4)/1.0,'#ffd23f',60);steps3(2,C((r-.2)/.35),{y:400})});

// E: 'Left Dad? Six o'clock. More string.' LEFT 18:05 string ball grows, market closed. RIGHT he walks in with a netted tree, Lila jumps
sh(T('s4'),(t,r)=>{const dur=T('p1')-T('s4');
 split3LRd(t,tt=>{room(tt,'stand');const g=C(r/dur);dad({t:tt,x:TX-.6,z:-1.55,ry:.15,face:g<.5?'wide:o':'wide:flat',aR:-1.0-g*.4,zR:.1,aL:-1.1,zL:-.2,yarn:.15+g*.85,hx:.35});
   tcam(tt,r,7.0,6.0,dur,{ox:-.4,lx:-.5,ly:1.3,cy:2.0})},
  tt=>{room(tt,'none');const k=eio(C((r-.2)/2.2)),z=lerp(-3.4,-1.6,k),x=TX-.2;
   dad({t:tt,x,z,ry:0,walk:k>0&&k<1?tt*1.2:null,face:'happy:grin',aL:-1.2,aR:-1.2,zL:-.15,zR:.15});netTreeAt(x,1.05,z+.42,0,tt);
   lila({t:tt,x:TX+.85,z:-1.3,ry:-.6,hop:k>.7?Math.abs(Math.sin(tt*6))*.2:0,face:k>.6?'happy:grin':'wide:o',aL:k>.7?-2.7:-.3,aR:k>.7?-2.7:-.3});tcam(tt,r,8.6,7.8,dur,{ly:1.1})},LBL);
 chipS('18:05',450,C(r/.3),'#1e2a44');chipS('MARKET: CLOSED 🔒',1040,C((r-.6)/.3),'#5b6472','#fff',330,32);popTxt([290,1150],'🧶 ...but what for?',(r-1.4)/2.4,'#ffffff',40);
 popTxt([790,1150],'🎄 Tree home!',(r-1.8)/1.8,'#ffd23f',50);steps3(3,C((r-.2)/.35),{y:400,labels:['You text Memopai 💬','It pings on time ⏰','Tree home ✅']})});

// F: PAYOFF in frame 1's framing: coat stand vs real lit tree; the warm half slides over the whole screen
sh(T('p1'),(t,r)=>{const dx=lerp(540,0,eio(C((r-2.3)/.9)));
 split3LRd(t,tt=>{leftPM(tt,0,{face:'sad:flat',dface:'sad:flat'});tcam(tt,r,11.4,10.4,3)},
  tt=>{rightPM(tt);const a=lerp(.25,-.15,eio(C(r/4)));cam3(tt,[TX+.5+Math.sin(a)*10.2,2.1,TZ+Math.cos(a)*10.2],[TX+.3,1.2,TZ],46,.3)},Object.assign({dx},LBL));
 popTxt([290,1150],'🧶 Says: you forgot',(r-.3)/1.8,'#ffffff',40);popTxt([790,1150],'💬 Says: tree · 16:00',(r-.9)/1.6,'#ffd23f',40);
 chipS('One message. One real tree 🎄',460,C((r-2.8)/.35),'#1faa59')});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: clean copy of A (no chip/pop)
sh(1000,(t,r)=>{split3LRd(t,tt=>{leftPM(tt,1);tcam(tt,0,11.2,11.2,4,{cy:1.85,ly:1.45})},tt=>{rightPM(tt,{still:1});tcam(tt,0,11.2,11.2,4,{cy:1.85,ly:1.45})},LBL)});
