// 2026-12-01 20:00 'IN THIS TOWN' #3: every time you forget something, you shrink. Dad rides the cat to work. Voice note -> ping -> flowers -> he grows back.
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
function chip(text,y,a,bg='#1faa59',fg='#fff'){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font="900 44px 'Inter Display',Inter,'Noto Color Emoji'";const w=Math.min(720,X.measureText(text).width+70);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=18;rr(540-w/2,y-40,w,80,40,bg,0);X.shadowColor='transparent';txt(text,540,y+2,44,fg,0,'900 ');X.restore()}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1290);return _b3t(s,o)};
// shrink with a little overshoot: from a to b starting at p
function shr(a,b,p){if(p<=0)return a;const k=1-Math.exp(-7*p)*Math.cos(14*p);return a+(b-a)*k}
function fol(t,list){list.forEach(([c,x,z0,dir,s,sp])=>{const z=z0+dir*(sp||1)*t;P(c,{t,x,z,ry:dir>0?0:PI,walk:t,s,face:s<.6?'sad:o':'happy:smile',wsp:s<.6?14:9})})}

// A: HOOK. morning street, low dolly back: a mug-sized dad rides a ginger cat down the pavement, waving; his daughter points and shouts
sh(0,(t,r)=>{begin3d('town');townLight(t,'morning',3);const cz=lerp(1.0,3.0,C(r/3.2));
 catP(t,{x:OX-4.0,z:cz,ry:0,walk:t,look:[.6,0]});ride(DAD3,t,.3,{aR:-2.7+Math.sin(t*9)*.25,zR:.3,face:'happy:grin',hx:-.1,hy:.9});
 P(KID3,{t,x:OX-5.7,z:cz+1.1-C(r/3.2)*1.2,ry:PI/2+.35,s:.72,aR:-1.65,zR:-.2,face:'wide:open',talk:r<2.8?t:0,hop:r<2.8?Math.abs(Math.sin(t*7))*.05:0});
 fol(r,[[HUSB,OX-4.1,-9,1,1],[COWK,OX-4.4,-16,1,.45],[T3,OX+4.3,-14,1,1,.8]]);
 cam3(t,[OX-1.45,lerp(1.0,1.12,C(r/3)),cz+lerp(1.9,1.4,C(r/3))],[OX-4.3,.62,cz+.1],46,.35)});

// B: 'In this town, every time you forget something, you shrink.' drone down the street: people of every size
sh(T('h1'),(t,r)=>{begin3d('town');townLight(t,'morning',-6);
 fol(r,[[HUSB,OX-4.1,-12,1,1],[COWK,OX-4.5,-4,1,.45,.7],[T1,OX+4.2,2,-1,.7],[T3,OX+4.5,-9,1,1,.8],[BOSS,OX-4.0,4,-1,.32,.6],[T2,OX+4.0,-18,1,.55],[T4,OX+4.3,8,-1,1],[NEIGH,OX-4.6,-20,1,.25,.5]]);
 const cz=lerp(-6,-4,C(r/3));catP(t,{x:OX+4.0,z:cz,walk:t});ride(DAD3,t,.3,{});
 const k=eio(C(r/3.0));cam3(t,mix3([OX+1,15,16],[OX+2.0,4.2,9],k),mix3([OX,0,-10],[OX+1,1.0,-3],k),46,.4)});

// C: 'Forgot your keys? One size down. Forgot your mum's birthday? Knee-high.' pan along the doors: he pats his pockets -> fwip; she reads 'Mum 🎂' -> fwip
sh(T('s1'),(t,r)=>{begin3d('town');townLight(t,'morning',1);const k1=.95,k2=3.35;
 P(T1,{t,x:OX-6.1,z:2.1,ry:PI/2+.25,s:shr(1,.74,(r-k1)/.8),face:r>k1?'wide:o':'sleepy:flat',aL:Math.sin(t*14)*.25,aR:-Math.sin(t*14)*.25,zL:.35,zR:-.35,hx:r>k1?-.2:.15});
 P(COWK,{t,x:OX-5.5,z:-.2,ry:PI/2-.35,s:shr(1,.38,(r-k2)/.8),hold:'phone',aR:-1.3,zR:.15,face:r>k2?'wide:o':'sleepy:flat',hx:r>k2?-.3:.3});
 const k=eio(C((r-1.6)/1.6));cam3(t,mix3([OX-2.7,1.7,4.8],[OX-2.4,1.25,2.6],k),mix3([OX-6.1,1.35,2.1],[OX-5.5,.85,-.2],k),48,.4);
 popTxt(proj(OX-6.1,2.9,2.1),'Keys? 🔑',(r-k1)/1.3);popTxt(proj(OX-5.5,1.8,-.2),'Mum 🎂?!',(r-k2)/1.2,'#ffd23f')});

// D: 'My husband forgot our anniversary. Twice. Hence the cat.' tilt down from her unimpressed face to him on the cat
sh(T('s2'),(t,r)=>{begin3d('town');townLight(t,'morning',4);
 P(MUM3,{t,x:OX-4.45,z:4.0,ry:.55,face:r<2.2?'sleepy:flat':'sleepy:smile',aL:-1.25,aR:-1.25,zL:.55,zR:-.55,hx:.25,tilt:Math.sin(t*2)*.02});
 catP(t,{x:OX-3.6,z:4.75,ry:-.5,tail:1,look:[Math.sin(t*1.5)*.2,0]});ride(DAD3,t,.3,{face:'sad:o',hx:-.45,aL:-.4,aR:-.4});
 const k=eio(C((r-.9)/1.8));cam3(t,mix3([OX-1.7,2.1,7.0],[OX-2.2,1.15,6.5],k),mix3([OX-4.2,2.15,3.9],[OX-3.65,.95,4.55],k),44,.3);
 popTxt(proj(OX-4.3,2.9,3.9),'💍 ×2 forgotten',(r-.6)/1.6,'#ffffff',48)});

// E: 'So he sent Memopai a voice note...' + his voice note. close on him on the cat, phone to his mouth; the WhatsApp chat: voice note -> ✅
function voiceNote(a,play,txtA){if(a<=0)return;UI();X.save();X.globalAlpha=a;const x=300,y=560,w=560,h=250;X.shadowColor='rgba(0,0,0,.25)';X.shadowBlur=14;rr(x,y,w,h,34,'#dcf8c6',0);X.shadowColor='transparent';
 avatar(x+62,y+70,36,0);X.fillStyle='#4a4f63';X.beginPath();X.moveTo(x+122,y+50);X.lineTo(x+122,y+92);X.lineTo(x+156,y+71);X.closePath();X.fill();
 for(let i=0;i<24;i++){const hh=10+Math.abs(Math.sin(i*1.7)*Math.cos(i*.6))*44;X.fillStyle=i/24<play?'#25a36a':'#9fb39a';rr(x+176+i*13,y+71-hh/2,7,hh,3,X.fillStyle,0)}
 txt('0:04',x+190,y+122,26,'#5b6b62',0,'700 ','left');txt('18:02 ✓✓',x+w-24,y+122,24,'#53bdeb',0,'600 ','right');
 X.globalAlpha=a*C(txtA);txt('“Remind me on the 12th at 5:',x+w/2,y+170,30,'#2c3e50',0,'italic 600 ');txt('anniversary flowers 💐”',x+w/2,y+212,30,'#2c3e50',0,'italic 600 ');X.restore()}
sh(T('s3'),(t,r)=>{begin3d('town');townLight(t,'morning',4);const rv=T('s3b')-T('s3');
 catP(t,{x:OX-3.55,z:4.55,ry:.55,look:[-.3,0]});ride(DAD3,t,.3,{hold:'phone',aR:-1.75,zR:.3,face:r>rv?'happy:open':'happy:smile',talk:r>rv&&r<rv+3.3?t:0,hx:.1});
 cam3(t,mix3([OX-2.0,1.3,6.5],[OX-2.35,1.2,6.0],eio(C(r/7))),[OX-3.6,.72,4.55],44,.3);
 if(r>1.1){const a=C((r-1.1)/.3);UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(190,360,700,860,56,'#ece5dd',0);X.shadowColor='transparent';rr(190,360,700,130,56,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(190,440,700,50);avatar(268,425,40,4);txt('Memopai',330,410,40,'#ffffff',0,'900 ','left');txt('online',330,452,26,'#d0f0e8',0,'600 ','left');X.restore();
  voiceNote(C((r-1.4)/.3),C((r-rv)/3.2),(r-rv-.2)/.4);
  if(r>rv+3.4)waBubble(220,880,620,'✅ Got it! Dec 12 · 17:00 · 💐 Anniversary flowers',0,C((r-rv-3.4)/.3),'18:02');
  chip('① You voice-note Memopai 🎤',1440,C((r-1.2)/.3))}});

// F: 'The 12th, at five... ping. He picked up the flowers, and grew back a whole size.' 17:00 notif; the cat trots to the flower stall; flowers; hop down; BOING up a size
sh(T('s4'),(t,r)=>{begin3d('town');townLight(t,'day',-1);const mv=eio(C((r-.5)/1.6)),cz=lerp(2.2,-1.0,mv),g0=3.05;
 P(T2,{t,x:OX-6.55,z:-2.0,ry:PI/2,face:'happy:smile',aR:r>1.9&&r<2.5?-1.2:-.1});
 catP(t,{x:OX-4.75,z:cz,ry:PI,walk:mv>0&&mv<1?t:null,look:r>2.6?[.6,0]:[0,0]});
 if(r<2.75){ride(DAD3,t,.3,{face:'happy:grin',aL:r>1.9?-1.0:-.3});bqTo(DAD3,r>2.15)}
 else{const s=shr(.3,.56,(r-g0)/.9);P(DAD3,{t,x:OX-4.15,z:-.6,ry:.7,s,face:'happy:grin',hop:r<g0?Math.sin(C((r-2.75)/.3)*PI)*.12:0,aL:r>g0?-2.6:-.4});bqTo(DAD3,1)}
 cam3(t,mix3([OX-1.9,1.35,4.6],[OX-2.1,1.05,1.9],eio(C(r/3.4))),[OX-4.6,.75,lerp(2.0,-.8,eio(C(r/3.0)))],50,.4);
 notif(338,C(r/.25)*(1-C((r-1.9)/.25)),'Memopai · Dec 12, 17:00','💐 Anniversary flowers');
 chip(r<2.5?'② 17:00: ping ⏰':'③ Flowers ✅ +1 size',1440,C((r-.15)/.3));popTxt(proj(OX-4.15,1.6,-.6),'BOING!',(r-g0)/1.1,'#ffd23f',70)});

// G: 'Soon the whole town was voice-noting Memopai. Everyone grew back.' crane up over the square: folk grow back one by one, MEMOPAI banner rises
sh(T('s5'),(t,r)=>{begin3d('town');townLight(t,'day',-42);bannerOn(t,C((r-.3)/1.4));
 const F=[[HUSB,-3.2,-38.5,.4],[COWK,3.0,-38.8,.38],[T1,-1.5,-37.2,.74],[BOSS,1.6,-37.0,.32],[NEIGH,-4.6,-40.5,.25],[T4,4.4,-40.6,.5],[MUM3,-.4,-36.6,1],[DAD3,.55,-36.7,.56]];
 F.forEach(([c,x,z,s0],i)=>{const g=(r-.7-i*.28)/.8;P(c,{t,x:OX+x,z,ry:(x>0?-.35:.35),s:shr(s0,1,g),face:g>0?'happy:grin':'sad:o',aL:g>.2?-2.6:null,aR:g>.2&&i%2?-2.6:null,hold:i==7?'':null})});
 bqTo(DAD3,1);const k=eio(C(r/3.4));cam3(t,mix3([OX,1.5,-30.5],[OX,5.8,-27.5],k),mix3([OX,1.2,-40],[OX,3.6,-46],k),50,.4)});

// H: 'Well... everyone except the cat. She liked the commute.' the cat alone on the pavement, empty saddle, ears down; the couple walks off full size
sh(T('p1'),(t,r)=>{begin3d('town');townLight(t,'morning',1);
 catP(t,{x:OX-4.2,z:2.0,ry:.45,sit:1,sad:r>.8,look:r<.8?[-.6,0]:[0,0]});
 fol(r,[[DAD3,OX-4.0,-2.6,-1,1,.7],[MUM3,OX-4.55,-2.7,-1,1,.7]]);bqTo(DAD3,1);
 const k=eio(C(r/3.6));cam3(t,mix3([OX-2.5,.85,5.3],[OX-3.25,.68,3.8],k),mix3([OX-4.0,.7,.5],[OX-4.2,.55,2.0],k),46,.3);
 popTxt(proj(OX-4.2,1.25,2.0),'…',(r-1.6)/1.8,'#ffffff',80)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: low angle, dad waving on the cat, daughter pointing
sh(1000,(t,r)=>{begin3d('town');townLight(t,'morning',0);catP(t,{x:OX-4.0,z:2.0,ry:0,walk:.12,look:[.6,0]});ride(DAD3,t,.3,{aR:-2.7,zR:.3,face:'happy:grin',hy:.9});
 P(KID3,{t,x:OX-5.6,z:1.0,ry:PI/2+.5,s:.72,aR:-1.65,zR:-.2,face:'wide:open'});cam3(t,[OX-1.55,1.15,3.9],[OX-4.2,1.25,1.9],46,0)});
