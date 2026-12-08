const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1450);return _b3t(s,o)};
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,560,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
// 2026-12-08 20:00 'IN THIS TOWN' #17: forget something = you turn GREY like an old photo. Luka forgets to walk Rex -> Mum sets a daily reminder FOR LUKA (Accept once).
const LBL=['Mum texts Memopai 💬','17:00: ping! ⏰','Rex walked ✅'];
function base(t,fz){window._ft=t;begin3d('town');townLight(t,'dusk',fz)}
function finish3(t,o={}){townLife(t,Object.assign({snow:0,birds:1,smoke:1},o));townFX(t,'dusk');grade('dusk',.45)}
TOWN.children.forEach(ch=>{const p=ch.position;if((Math.abs(p.x-5.2)<.01&&Math.abs(p.z-5)<.01)||(Math.abs(p.x-2.2)<.01&&Math.abs(p.z-2)<.01))ch.visible=false});
const GX=OX-4.6,GZ=1.0;
// townsfolk: [char, x, z0, dir, grey?]; col = 0..1 brings their colour back one by one
const WK=[[T1,OX+4.2,-12,1,1],[T3,OX+4.4,-1,-1,0],[T4,OX-4.2,-7,-1,1],[NEIGH,OX+3.9,-6,1,1]];
function walkers(t,col){WK.forEach(([c,x,z0,dir,gr],i)=>{const k=col!=null?C((col-i*.2)/.25):0;greyify(c,gr?1-k:0);const z=z0+dir*((.9*t)%10);
 P(c,{t,x,z,ry:dir>0?0:PI,walk:t+i,wsp:7,face:gr&&k<.5?'sleepy:flat':'happy:smile'})})}
function luka(t,o={}){P(LUKA,Object.assign({t,x:GX+.3,z:GZ+.2,ry:.5,hold:'phone',aR:-1.5,hx:.25,face:'sleepy:flat'},o))}
// A: OPENER top-down drone over the dusk town: grey forgetters walk among coloured people; lands on Luka (grey) at his gate with Rex (grey)
function shotA(t,r,still){base(t,0);walkers(t);greyify(LUKA,1);luka(t);greyObj(REX,1);rex(GX+1.0,GZ+.6,-.6,t,{sit:1,sad:1});
 P(MIRA,{t,x:OX+1.6,z:GZ+3.0,s:.72,ry:-1.9,face:'wide:open',aR:-2.4});
 if(still)return;
 droneOpen(t,r,{dur:4.6,h:30,end:[GX+3.4,2.4,GZ+5.2],look:[GX+.5,1.0,GZ+.2]});finish3(t,{cars:0});
 townTitle(C((r-.15)/4.0),{l1:'IN THIS TOWN...',l2:'forget = you turn grey 📷',y:560})}
sh(0,(t,r)=>shotA(t,r,0));
// B: kid line. Mira runs in shouting; dolly past grey Luka + grey Rex
sh(T('h0'),(t,r)=>{base(t,1);const k=eio(C(r/3.8));walkers(t);greyify(LUKA,1);luka(t,{hy:Math.sin(t*.8)*.1});greyObj(REX,1);rex(GX+1.0,GZ+.6,-.3+Math.sin(t)*.2,t,{sit:1,sad:1});
 const run=C(r/1.4);P(MIRA,{t,x:lerp(GX-1.4,GX-.4,eo(run)),z:lerp(GZ+2.6,GZ+1.9,eo(run)),s:.72,ry:lerp(1.6,.7,run),walk:run<1?t:null,wsp:10,face:'wide:open',talk:r<3.4?t:0,aR:r>1.2?-2.6:null,zR:.3});
 cam3(t,mix3([GX+4.6,1.4,GZ+5.2],[GX+3.4,1.3,GZ+4.6],k),[GX+1.2,1.0,GZ+1.0],52,.3);finish3(t,{cars:0});photoEdge(.35);
 popTxt([540,640],'LUKA + REX = GREY 🐕',(r-.5)/3.2,'#e0e0e0',56)});
// C: the daily loop, orbit around the gate: Luka in colour scrolling + Rex waiting / Mum nags / grey creeps over both
sh(T('s1'),(t,r)=>{base(t,GZ);const L=(T('s2')-T('s1'))/3,i=Math.min(2,Math.floor(r/L)),q=r-i*L;const g=i<2?0:C(q/(L*.7));
 greyify(LUKA,g);luka(t,{hx:.3,face:i==2&&g>.5?'sleepy:flat':'happy:smile'});greyObj(REX,g);rex(GX+1.0,GZ+.6,-.5,t,{sit:i<2?0:1,sad:i==2,hop:i==0?Math.abs(Math.sin(t*5))*.06:0,bark:i==0?1:0});
 if(i>=1)P(MUM20,{t,x:GX-1.1,z:GZ+.9,ry:1.0,face:'angry:shout',talk:i==1?t:0,aR:i==1?-1.6+Math.sin(t*8)*.25:-.2,zR:i==1?-.2:.06,aL:-.3});
 const a=-.2+r*.09;cam3(t,[GX+.3+Math.sin(a)*4.6,1.9,GZ+.4+Math.cos(a)*4.6],[GX+.2,1.0,GZ+.4],50,.3);finish3(t,{cars:0});if(i==2)photoEdge(g*.4);
 popTxt([540,620],['FORGETS REX ❌','MUM NAGS 🗣️','GREY AGAIN 📷'][i],(q-L*.05)/(L*.9),i==2?'#e0e0e0':'#ffd23f',58)});
// D: Mum at her gate texts Memopai: the daily reminder FOR LUKA
sh(T('s2'),(t,r)=>{base(t,GZ);P(MUM20,{t,x:GX-.6,z:GZ+.6,ry:.45,hold:'phone',aR:-1.5,face:r>3.6?'happy:grin':'happy:smile'});
 greyify(LUKA,1);luka(t,{x:GX+1.2,z:GZ-.6,ry:-.2});greyObj(REX,1);rex(GX+1.9,GZ-.2,-.8,t,{sit:1,sad:1});
 cam3(t,mix3([GX+1.4,1.8,GZ+4.8],[GX+1.0,1.75,GZ+3.9],eio(C(r/3))),[GX+.2,1.5,GZ],46,.3);finish3(t,{cars:0});
 if(r>.5){chatPanel(C((r-.5)/.3));
  if(r>.8)waBubble(870,720,620,'Every day at 17:00, remind Luka: walk Rex 🐕',1,C((r-.8)/.4),'Tue 16:20');
  if(r>3.0)waBubble(210,900,640,"✅ Got it! I'll remind Luka every day · 17:00 🔁",0,C((r-3.0)/.35),'16:20')}
 steps3(1,C((r-.5)/.35),{labels:LBL})});
// E: Luka's own phone: Memopai wants to remind you -> Accept (once)
sh(T('s2b'),(t,r)=>{base(t,GZ);greyify(LUKA,1);luka(t,{hx:.35,ry:.3});greyObj(REX,1);rex(GX+1.0,GZ+.6,-.5,t,{sit:1,sad:1});
 cam3(t,mix3([GX-.9,1.9,GZ+3.4],[GX-.6,1.85,GZ+2.8],eio(C(r/2.2))),[GX+.9,1.3,GZ+.2],46,.3);finish3(t,{cars:0});
 UI();X.globalAlpha=C(r/.25);acceptPhone3(690,980,1.7,{p:C((r-.8)/1.0),name:'Luka',what:'🐕 Walk Rex · daily 17:00'});X.globalAlpha=1;
 popTxt([600,1320],'TAPPED ONCE 👆',(r-1.3)/.9,'#ffffff',54)});
// F: 17:00 ping on Luka's phone: he reads it, grins, gets up; Rex jumps
sh(T('s3'),(t,r)=>{base(t,GZ);greyify(LUKA,1);const up=C((r-1.6)/.6);
 luka(t,{hx:lerp(.3,0,up),ry:lerp(.4,1.2,up),face:r>1.2?'happy:grin':'wide:o',aR:r<1.8?-1.5:-.3,hold:r<1.8?'phone':null});greyObj(REX,1);rex(GX+1.0,GZ+.6,-.5,t,{sit:r<1.8,hop:r>1.8?Math.abs(Math.sin(t*6))*.12:0,wag:r>1.4?1:.2,bark:r>2.0?1:0});
 cam3(t,mix3([GX+3.6,2.1,GZ+4.6],[GX+2.9,1.8,GZ+3.6],eio(C(r/3))),[GX+.5,1.1,GZ+.4],50,.3);finish3(t,{cars:0});
 notif(338,C((r-.3)/.25)*(1-C((r-1.7)/.2)),'Memopai · 17:00','🐕 Walk Rex! (every day)');
 steps3(2,C((r-1.95)/.3),{labels:LBL})});
// G: out the gate on the lead, walking toward camera: the colour floods back into Luka and Rex (rainbow burst)
sh(T('s4'),(t,r)=>{base(t,-1);const z=GZ+.4-r*.75,cb=C((r-1.6)/.8);greyify(LUKA,1-cb);greyObj(REX,1-cb);
 P(LUKA,{t,x:GX+1.6,z,ry:PI,walk:t,wsp:7,aL:-.5,face:cb>.3?'happy:grin':'happy:smile'});const h=handPos(LUKA,'L');
 rex(GX+2.2,z-1.4,PI,t,{walk:t,wag:1});lead3([h.x,h.y,h.z],[GX+2.2,.95,z-1.4]);
 cam3(t,[GX+2.6+Math.sin(r*.4)*.3,1.7,z-5.6],[GX+1.9,1.0,z-.6],50,.3);finish3(t,{cars:0});
 const sp=scr3(GX+1.8,1.3,z-.7);colourBurst(sp,(r-1.55)/1.2);photoEdge(.4*(1-cb));
 popTxt([540,620],'COLOUR BACK 🌈',(r-1.9)/1.6,'#ffd23f',60);steps3(3,C((r-2.2)/.3),{labels:LBL})});
// H: drone pull-up over the street: the grey townsfolk get their colour back one by one
sh(T('s5'),(t,r)=>{base(t,-4);walkers(t,r/2.2);
 const k=eio(C(r/3.0));cam3(t,mix3([OX+5,3.0,6],[OX+2.6,9,4],k),mix3([OX,1.0,-4],[OX,0,-5],k),58,.2);finish3(t,{cars:1});
 WK.forEach(([c,x,z0,dir,gr],i)=>{if(!gr)return;const z=z0+dir*((.9*t)%10);colourBurst(scr3(x,1.4,z),(r/2.2-i*.2-.05)/.45)})});
// I: callback: back at the gate, everyone in colour, Rex barks at a little flock of pigeons that stay grey; they turn their heads to camera
sh(T('p1'),(t,r)=>{base(t,GZ);
 [[GX+1.7,GZ+2.2],[GX+2.1,GZ+2.6],[GX+2.5,GZ+2.1],[GX+1.9,GZ+3.0],[GX+2.8,GZ+2.8]].forEach(([x,z],i)=>{pig(i,x,0,z,{t,ry:r>1.8?.9:-.6+.4*Math.sin(i),s:1.1,peck:r<1.8&&i%2==0,bob:1,flap:r>.9&&r<1.5});greyObj(PIGS[i],1)});
 P(LUKA,{t,x:GX+.3,z:GZ+.6,ry:.7,face:r>2.0?'happy:grin':'wide:o',aR:r>2.0?-.4:-.2,hy:r>1?.3:0});rex(GX+1.0,GZ+1.4,.7,t,{bark:r>.6&&r<1.9?1:0,wag:1,hop:r>.6&&r<1.9?Math.abs(Math.sin(t*7))*.08:0});
 P(MIRA,{t,x:GX-.6,z:GZ+1.3,s:.72,ry:.9,face:'happy:grin'});
 cam3(t,mix3([GX+4.2,1.7,GZ+5.4],[GX+3.6,1.5,GZ+4.6],eio(C(r/3.4))),[GX+1.5,.45,GZ+1.6],50,.25);finish3(t,{cars:0});
 popTxt([540,640],'ALWAYS GREY 🐦',(r-1.8)/1.8,'#e0e0e0',58)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: high three-quarter over the street, grey forgetters among coloured townsfolk, Luka grey at the gate
sh(1000,(t,r)=>{shotA(3.1,3.5,1);townLife(3.1,{snow:0,birds:1,cars:0});cam3(3.1,[GX+2.9,2.0,GZ+4.6],[GX+.7,2.0,GZ+.1],50,0);CAM.up.set(0,1,0);townFX(3.1,'dusk');grade('dusk',.4)});
