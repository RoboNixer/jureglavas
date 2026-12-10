// 2026-12-10 14:00 HALF-HALF #14: LEAVING IT BY THE DOOR vs MEMOPAI (3D LEFT/RIGHT split). Same mum, same school morning, Christmas jumper day.
// Left: the jumper she left on the hall bench is buried under coats, bags and shoes; Ivy goes in uniform, mum still digging.
// Right: she texted Memopai 'Tomorrow at 7:30, remind me: Ivy's Christmas jumper', 07:30 ping, jumper on, Ivy blinks like a tree.
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),CX=1701.15,CZ=-2.0;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:84px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.8)/.2);txt(text,0,0,sz,col,12,'900 ');X.restore()}
function chip(text,y,a,bg='#1e2a44',fg='#fff',cx=540){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font="900 42px 'Inter Display',Inter,'Noto Color Emoji'";const w=Math.min(720,X.measureText(text).width+64);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=18;rr(cx-w/2,y-38,w,76,38,bg,0);X.shadowColor='transparent';txt(text,cx,y+2,42,fg,0,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capLow();return _b3t(s,o)};
function memoNote(cx,y,a,time,l1,l2){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.translate(cx,y+(1-eo(C(a)))*-30);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=24;rr(-175,-110,350,230,36,'#ffffff',0);X.shadowColor='transparent';
 avatar(-118,-52,34,4);txt('Memopai',-70,-66,30,'#111',0,'900 ','left');txt('WhatsApp · '+time,-70,-30,22,'#6b7280',0,'600 ','left');
 txt(l1,-150,24,32,'#111',0,'800 ','left');txt(l2,-150,70,32,'#111',0,'800 ','left');X.restore()}
function hcam(t,r,d0,d1,dur,sx=0,ly=1.2,ox=.25,cy=2.1){const d=lerp(d0,d1,eio(C(r/dur)));cam3(t,[CX+sx+ox,cy,CZ+d],[CX+sx,ly,CZ],46,.3)}
const LBL={ll:'By the door 😩',lr:'Memopai 😌'};
function hall(tt,m){begin3d('hall');hallMood(m,tt)}
function ivy(c,o){P(c,Object.assign({s:.72},o));if(c===IVYX)xjBlink(c,o.t||0)}
// LEFT 08:30: Ivy in uniform shouting, mum digging in the pile, stuff flying
function leftAM(tt,still,o={}){hall(tt,'grey');hallClock('8:30');pileOn(1,tt,{dig:!still});const sw=still?0:Math.sin(tt*10);
 P(MUMJ,{t:tt,x:CX+.12,z:-2.05,ry:1.25,lean:.35,face:'wide:open',aL:-1.6+sw*.5,aR:-1.6-sw*.5,shake:still?0:.01});
 ivy(IVYG,{t:tt,x:CX-.42,z:-1.45,ry:.35,face:o.face||'wide:shout',talk:still?0:tt,aL:-.3,aR:-1.6,zR:.4})}
function rightAM(tt,o={}){hall(tt,'gold');hallClock('8:30');pileOn(1,tt);const hp=Math.abs(Math.sin(tt*5))*.15;
 P(MUMJ,{t:tt,x:CX+.12,z:-2.0,ry:-.35,face:'happy:grin',holdL:'bag',aL:-.2,aR:-2.5+Math.sin(tt*6)*.25});
 ivy(IVYX,{t:tt,x:CX-.4,z:-1.45,ry:.3+Math.sin(tt*3)*.3,hop:hp,face:'happy:grin',aL:-2.7,aR:-2.7+Math.sin(tt*8)*.4})}

// A: HOOK. LEFT uniform + buried jumper + kid's line; RIGHT red Christmas jumper, blinking
function shotA(t,r,still){const R=still?1.2:r;split3LRd(t,tt=>{leftAM(tt,still);hcam(tt,R,9.4,8.6,4,-.12)},tt=>{rightAM(tt);hcam(tt,R,9.4,8.6,4,-.12)},LBL);
 if(still)return;chip('CHRISTMAS JUMPER DAY 🎄',440,1,'#b3202a');popTxt([300,640],'🧥 Under the coats',(r-.5)/2.6,'#ffffff',40);popTxt([770,640],'🎄 Jumper on!',(r-.8)/2.6,'#ffd23f',48)}
sh(0,(t,r)=>shotA(t,r,0));

// B: 'Same mum. Same morning...' cameras crane up and back; LEFT mum holds up an odd shoe, RIGHT high five
sh(T('h1'),(t,r)=>{const dur=T('s1')-T('h1');
 split3LRd(t,tt=>{hall(tt,'grey');hallClock('8:30');pileOn(1,tt);P(MUMJ,{t:tt,x:CX+.12,z:-2.0,ry:.3,face:'wide:flat',aR:-2.2,aL:-.2,hx:.3});
   ivy(IVYG,{t:tt,x:CX-.42,z:-1.45,ry:.4,face:'sad:sad',aL:-.2,aR:-.2});hcam(tt,r,8.2,9.8,dur,-.12,1.3,.25,lerp(1.8,2.8,eio(C(r/dur))))},
  tt=>{hall(tt,'gold');hallClock('8:30');pileOn(1,tt);const hf=C((r-.9)/.4);P(MUMJ,{t:tt,x:CX+.15,z:-1.9,ry:-.6,face:'happy:grin',aR:-.3,aL:-2.9*hf});
   ivy(IVYX,{t:tt,x:CX-.45,z:-1.5,ry:.7,hop:hf>0&&hf<1?.2:0,face:'happy:grin',aR:-2.9*hf,aL:-.3});hcam(tt,r,8.2,9.8,dur,-.12,1.3,.25,lerp(1.8,2.8,eio(C(r/dur))))},LBL);
 popTxt([300,1150],'👟 ...one shoe',(r-.9)/2.2,'#ffffff',42)});

// C: 'Last night, both mums left the jumper by the door...' full screen, NIGHT hall, orbit; mum lays the folded jumper on the bench and pats it
sh(T('s1'),(t,r)=>{const dur=T('s2')-T('s1');hall(t,'night');const k=eio(C((r-.3)/1.4));
 P(MUMJ,{t,x:lerp(CX-.7,CX+.55,k),z:lerp(-1.4,-2.0,k),ry:lerp(.6,1.0,k),walk:k>0&&k<1?t*1.1:null,face:r>2.0?'happy:smile':'sleepy:smile',aL:k<1?-1.0:-1.3+Math.sin(t*9)*.15*C(r-1.8),aR:k<1?-1.0:-.3});
 if(k<1)xjHand(MUMJ,'L');else xjAt(BENCH.x-.2,BENCH.y+.05,BENCH.z+.05,.1);
 const a=lerp(-.35,.12,eio(C(r/dur))),d=lerp(7.4,6.2,eio(C(r/dur)));cam3(t,[CX+.4+Math.sin(a)*d,2.3,CZ+Math.cos(a)*d],[CX+.4,1.15,CZ],46,.3);
 chip('THE NIGHT BEFORE · 21:00',440,C(r/.3),'#1e2a44');popTxt([560,760],"👀 Can't miss it!",(r-1.9)/(dur-1.8),'#ffd23f',52)});

// D: 'Left Mum? By morning, coats, bags and shoes landed on top.' + 'Right Mum texted Memopai...'
// LEFT time-lapse: stuff drops on the jumper one item at a time; RIGHT mum by the stairs texting, bubble + ✅
sh(T('s2'),(t,r)=>{const dur=T('s4')-T('s2'),m0=T('s3')-T('s2');
 split3LRd(t,tt=>{hall(tt,'grey');xjAt(BENCH.x-.2,BENCH.y+.05,BENCH.z+.05,.1);pileOn(C((r-.3)/(m0+.6)),tt);
   const a=lerp(.15,-.1,eio(C(r/dur)));cam3(tt,[BENCH.x-.3+Math.sin(a)*4.6,2.0,BENCH.z+Math.cos(a)*4.6],[BENCH.x-.3,.85,BENCH.z],46,.3)},
  tt=>{hall(tt,'night');xjAt(BENCH.x-.2,BENCH.y+.05,BENCH.z+.05,.1);P(MUMJ,{t:tt,x:CX-.3,z:-1.6,ry:.25,hold:'phone',aR:-1.55,zR:.2,face:r>m0+2?'happy:grin':'happy:smile',hx:.25});
   hcam(tt,r,6.6,5.6,dur,-.15,1.5,.2,2.2)},LBL);
 if(r<m0+.6){chip('22:00 → 07:00',440,C((r-.2)/.3)*(1-C((r-m0-.3)/.3)),'#5b6472','#fff',300)}
 if(r<m0)popTxt([300,1150],['🧥','🎒','👟','🧣'][Math.min(3,Math.floor(r/(m0/4)))]+' Thud.',((r%(m0/4))/(m0/4)),'#ffffff',54);
 UI();const rv=m0+.25;if(r>rv)waBubble(955,620,380,"Tomorrow at 7:30, remind me: Ivy's Christmas jumper 🎄",1,C((r-rv)/.3),'21:04');
 if(r>rv+1.6)waBubble(560,940,330,'✅ Got it! Tomorrow · 07:30 🎄',0,C((r-rv-1.6)/.3),'21:04');steps3(1,C((r-rv+.2)/.35),{y:400})});

// E: 'Seven thirty, it pings. Jumper on, before the coats win.' LEFT 07:30 mum rushes past the pile. RIGHT ping -> she pulls the jumper out -> Ivy in red
sh(T('s4'),(t,r)=>{const dur=T('p1')-T('s4');
 split3LRd(t,tt=>{hall(tt,'grey');hallClock('7:30');pileOn(1,tt);const k=C(r/dur);
   P(MUMJ,{t:tt,x:lerp(CX+1.0,CX-.4,k),z:-1.7,ry:-1.3,walk:tt*1.4,wsp:12,face:'wide:open',hold:'phone',aR:-1.2,aL:-.3});
   ivy(IVYG,{t:tt,x:lerp(CX+.4,CX-.9,k),z:-1.25,ry:-1.3,walk:tt*1.5,wsp:12,face:'sleepy:flat'});hcam(tt,r,7.6,7.0,dur,-.05,1.2)},
  tt=>{hall(tt,'gold');hallClock('7:30');pileOn(1,tt);const pull=C((r-1.2)/.6),on=r>2.3;
   P(MUMJ,{t:tt,x:CX+.15,z:-2.0,ry:pull<1?1.1:-.3,lean:pull>0&&pull<1?.3:0,hold:pull>0?'':'phone',face:pull>0?'happy:grin':'wide:open',aR:pull>0?-1.4:-1.55,zR:.2,aL:pull>0?-1.4:-.3});
   if(pull>0&&!on)xjHand(MUMJ,'L');ivy(on?IVYX:IVYG,{t:tt,x:CX-.38,z:-1.45,ry:.3,hop:on?Math.abs(Math.sin(tt*5))*.12:0,face:on?'happy:grin':'sleepy:flat',aL:on?-2.6:-.2,aR:on?-2.6:-.2});
   hcam(tt,r,8.4,7.6,dur,-.1,1.25)},LBL);
 chip('07:30',440,1-C((r-1.0)/.3),'#1e2a44');popTxt([300,640],'⏰ Late! Go go go',(r-.5)/2.4,'#ffffff',40);
 memoNote(760,700,C((r-.1)/.3)*(1-C((r-1.4)/.3)),'07:30',"🎄 Ivy's Christmas",'jumper');popTxt([780,1150],'🎄 On!',(r-2.3)/1.0,'#ffd23f',64);steps3(2,C((r-.2)/.35),{y:400})});

// F: 'Half past eight. Only one mum is still digging.' LEFT digging + Ivy arms crossed; RIGHT Ivy blinks like a tree; warm half slides over
sh(T('p1'),(t,r)=>{const dx=lerp(540,0,eio(C((r-2.4)/.9)));
 split3LRd(t,tt=>{leftAM(tt,0,{face:'sad:flat'});P(IVYG,{t:tt,s:.72,x:CX-.42,z:-1.45,ry:.2,face:'sad:flat',aL:-1.3,aR:-1.3,zL:.9,zR:-.9});const d=lerp(9.8,8.2,eio(C(r/2.2)));cam3(tt,[CX-.15,2.0,CZ+d],[CX-.05,1.15,CZ],46,.3)},
  tt=>{rightAM(tt);const a=lerp(.3,-.15,eio(C(r/4)));cam3(tt,[CX-.1+Math.sin(a)*9.0,2.2,CZ+Math.cos(a)*9.0],[CX-.12,1.15,CZ],46,.3)},Object.assign({dx},LBL));
 popTxt([300,1150],'🧥 Still digging',(r-.8)/1.6,'#ffffff',44);chip('Ivy: a Christmas tree 🎄',460,C((r-2.9)/.35),'#1faa59');
 steps3(3,C((r-.2)/.35)*(1-C((r-2.7)/.3)),{y:400,labels:['You text Memopai 💬','It pings on time ⏰','Jumper on ✅']})});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: clean copy of A (no chip/pop)
sh(1000,(t,r)=>{split3LRd(t,tt=>{leftAM(tt,1);hcam(tt,0,9.6,9.6,4,-.12,1.75)},tt=>{rightAM(tt);hcam(tt,0,9.6,9.6,4,-.12,1.75)},LBL)});
