const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800,GBX=794.0,GBZ=-11.45;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1290);return _b3t(s,o)};
function fol(t,list){list.forEach(([c,x,z0,dir,s,sp])=>{const z=z0+dir*(sp||1)*t;P(c,{t,x,z,ry:dir>0?0:PI,walk:t,s:s||1,face:'happy:smile'})})}
function headTop(c){const v=new THREE.Vector3();c.hd.getWorldPosition(v);return[v.x,v.y+.76*c.g.scale.x,v.z]}
// WhatsApp chat panel (screen space)
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,540,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
// shop front: x=793.12 faces +x, door z -19.1; left pavement centre x=795.8
// 2026-12-04 20:00 'IN THIS TOWN' #9: when you forget something, your HOUSE LEANS OVER until you do it. Dad forgot his Friday call to Gran -> weekly reminder + SNOOZE.
const PX=795.6,HZ=-20,HX=790.8,MODE='night';
const LBL=['He texts Memopai 💬','It pings on time ⏰','Called Gran ✅'];
function base(t,fz){begin3d('town');townLight(t,MODE,fz)}
function finish3(t,o={}){townLife(t,Object.assign({motes:1,birds:0},o));townFX(t,MODE)}
// the other forgetters' houses in the opener: [sd,z,toward road,along street,phase]
const OTH=[[1,8,.16,0,0],[1,1,0,.22,1],[-1,1,.2,0,2],[1,-13,.12,-.18,3],[-1,8,0,-.2,4],[1,-27,.22,0,5],[-1,-27,.1,.14,6]];
function leanOthers(t,k=1){OTH.forEach(([sd,z,a,b,ph])=>lean(sd,z,(a+Math.sin(t*2+ph)*.012)*k,(b+Math.cos(t*1.7+ph)*.01)*k))}
function heroLean(v,t){lean(-1,HZ,.06*v/.3+Math.sin(t*2.3)*.006*(v>0),-v)}
// A: OPENER. top-down drone over the night town: houses lean over the street, owners stand in front looking up; lands on Dad + Mara at their leaning house
function shotA(t,r,still){base(t,HZ);const q=still?2.4:r;
 leanOthers(t,C(q/1.6));heroLean(.3*C((q-.6)/1.2),t);
 P(DAD7,{t,x:PX+.5,z:HZ+.6,ry:-1.2,hx:-.35,aL:-.3,aR:-.9,zR:.5,face:'wide:o'});
 P(MARA,{t,x:PX+1.5,z:HZ+1.0,ry:-1.6,s:.72,aR:-2.6,zR:.2,face:'wide:open'});
 [[T1,1,8],[T3,1,1],[BAKER,-1,1],[T4,1,-13],[HUSB,-1,8],[T2,1,-27],[MRSN,-1,-27]].forEach(([c,sd,z],i)=>P(c,{t,x:OX+sd*4.3,z:z+.8,ry:sd>0?PI/2:-PI/2,hx:-.35,aR:i%2?-2.4:-.4,aL:i%3?-.3:-2.4,face:i%2?'wide:o':'sad:o',hop:Math.abs(Math.sin(t*4+i))*.03}));
 if(still)return;
 droneOpen(t,r,{dur:4.4,h:30,end:[PX+10,2.5,HZ+.8],look:[HX+.6,2.7,HZ-1.0]});finish3(t);grade(MODE,.5);
 townTitle(C((r-.15)/3.4),{l1:'IN THIS TOWN...',l2:'forget something = your house leans 🏠',y:560});
 popTxt([560,860],'CREAK...',(r-3.6)/1.0,'#ffd23f',62)}
sh(0,(t,r)=>shotA(t,r,0));
// B: kid line. Mara points up and shouts, Dad scratches his head, the house tips onto Mrs Novak's; Mrs Novak at her door, hands up
sh(T('h0'),(t,r)=>{base(t,HZ);const k=eio(C(r/5)),v=leanSpring(r,[[.2,.08],[2.6,.06]],.3);heroLean(v,t);leanOthers(t,1);
 P(DAD7,{t,x:PX+.5,z:HZ+.6,ry:-1.0,hx:-.3,aR:-2.9,zR:-.2,face:'sad:o',hy:Math.sin(t*1.5)*.2});
 P(MARA,{t,x:PX+1.5,z:HZ+1.0,ry:-1.3+Math.sin(t*2)*.1,s:.72,aR:-2.7,zR:.2,face:'wide:open',talk:r<4.6?t:0,hop:r<4.4?Math.abs(Math.sin(t*6))*.05:0});
 P(MRSN,{t,x:PX-1.4,z:HZ-5.6,ry:1.0,aL:-2.8,aR:-2.8,face:'wide:open',hop:Math.abs(Math.sin(t*5))*.03});
 finish3(t,{cars:0});cam3(t,mix3([PX+10,2.5,HZ+.8],[PX+9.4,3.0,HZ-.6],k),mix3([HX+.6,2.7,HZ-1.0],[HX+.6,3.0,HZ-2.0],k),58,.35);grade(MODE,.5);
 popTxt([660,640],'MRS NOVAK 😱',(r-2.4)/2.2,'#ffffff',46)});
// C: three Fridays: orbit around the house, Dad strolls past with a mug, each Friday the house creaks further over; chip FRI 📞❌
sh(T('s1'),(t,r)=>{base(t,HZ);const L=(T('s2')-T('s1'))/3,i=Math.min(2,Math.floor(r/L)),q=r-i*L;
 const v=leanSpring(r,[[L*.45,.1],[L*1.45,.1],[L*2.45,.12]],.1);heroLean(v,t);leanOthers(t,1);
 const z=HZ+3.2-q*1.0;P(DAD7,{t,x:PX+.2,z,ry:PI,walk:t,holdL:'mug',face:'sleepy:smile'});
 const a=lerp(.45,-.25,eio(C(r/5.2))),R=14.5;cam3(t,[HX+Math.cos(a)*R,2.8,HZ-1.5+Math.sin(a)*R],[HX+.6,3.0,HZ-2.2],58,.3);finish3(t,{cars:0});grade(MODE,.5);
 popTxt([540,560],['FRI 📞❌','FRI 📞❌','FRI 📞❌'][i],(q-L*.1)/(L*.8),'#ffd23f',58);
 popTxt([560,1180],'creak',(q-L*.45)/(L*.5),'#ffffff',44)});
// D: 'So he texted Memopai... No app. Just one message.' Dad on the bench under the lamp, leaning house behind; WhatsApp chat
sh(T('s2'),(t,r)=>{base(t,GBZ);heroLean(.42,t);leanOthers(t,1);
 sitOn(DAD7,{t,x:GBX+.02,z:GBZ,ry:PI/2,hold:'phone',aR:-1.7,zR:.2,face:r>3?'happy:smile':'sad:flat',hx:.1});
 cam3(t,mix3([GBX+4.6,1.7,GBZ+3.4],[GBX+3.5,1.45,GBZ+2.5],eio(C(r/4.6))),[GBX+.2,1.1,GBZ-.8],46,.3);finish3(t,{cars:0});grade(MODE,.5);
 if(r>.5){chatPanel(C((r-.5)/.3));if(r>.8)waBubble(870,720,620,'Every Friday at 8 pm, remind me: call Gran 📞',1,C((r-.8)/.3),'19:02');
  if(r>2.6)waBubble(210,900,620,'✅ Got it! Every Friday · 20:00 📞',0,C((r-2.6)/.3),'19:02')}
 steps3(1,C((r-.5)/.35),{labels:LBL})});
// E: 'Friday, 8: ping. Hands full of shopping? He typed snooze.' tracking shot: Dad walks home with a bag, ping, he thumbs 'snooze'
sh(T('s3'),(t,r)=>{base(t,HZ);heroLean(.42,t);leanOthers(t,1);const z=HZ+9-r*.8,up=C((r-.4)/.3);
 P(DAD7,{t,x:PX+.1,z,ry:PI+.25,walk:r<1.2||r>3.2?t:null,holdL:'bag',hold:'phone',aR:up>0?-1.5:.2,face:up>0?'wide:o':'happy:smile',hx:up>0?.25:0});
 cam3(t,[PX+3.8-r*.15,1.7,z-4.2],[PX,1.3,z-.2],46,.3);finish3(t,{cars:0});grade(MODE,.5);
 notif(338,C((r-.4)/.25)*(1-C((r-2.0)/.25)),'Memopai · Fri 20:00','📞 Call Gran');
 if(r>2.0){chatPanel(C((r-2.0)/.25)*.85);waBubble(870,760,560,'snooze',1,C((r-2.1)/.25),'20:00');if(r>2.9)waBubble(210,900,620,'⏰ OK! Back in 10 min',0,C((r-2.9)/.25),'20:00')}
 steps3(2,C(r/.3),{y:r<2.0?480:330,labels:LBL})});
// F: '10 minutes later, ping again. He called Gran, and the house stood up straight.' Dad at the gate, phone to ear, house swings upright, Mara cheers
sh(T('s4'),(t,r)=>{base(t,HZ);const v=.42-.42*spring(C((r-1.6)/1.4));heroLean(v,t);leanOthers(t,1);const call=r>1.0;
 P(DAD7,{t,x:PX+.4,z:HZ+.6,ry:1.2,hold:'phone',aR:call?-2.5:-1.5,zR:call?.55:.2,face:call?'happy:grin':'wide:o',talk:call?t:0});
 P(MARA,{t,x:PX+1.5,z:HZ+1.0,ry:-.4,s:.72,aR:r>2.6?-2.8:-.4,aL:r>2.6?-2.8:-.4,face:'happy:grin',hop:r>2.6?Math.abs(Math.sin(t*8))*.07:0});
 const k=eio(C(r/3.4));cam3(t,mix3([PX+6.0,1.7,HZ+3.0],[PX+10,2.8,HZ+.8],k),mix3([PX,1.8,HZ+.4],[HX+.6,3.0,HZ-1.4],k),56,.3);finish3(t,{cars:0});grade(MODE,.5);
 notif(338,C((r-.1)/.2)*(1-C((r-1.0)/.2)),'Memopai · Fri 20:10','📞 Call Gran (again 😉)');
 callPill(C((r-1.1)/.4),'Gran 💛',7+(r-1.1));
 steps3(3,C(r/.3),{labels:LBL});popTxt([540,800],'STRAIGHT ✅',(r-2.2)/1.4,'#ffd23f',56)});
// G: square: every house straight, banner rises, happy townsfolk
sh(T('s5'),(t,r)=>{base(t,-42);bannerOn(t,C((r-.2)/1.3));
 [[HUSB,-3.2,-38.5],[COWK,3.0,-38.8],[T1,-1.5,-37.2],[MRSN,1.6,-37.0],[NEIGH,-4.4,-40.3],[T4,4.3,-40.4],[DAD7,-.2,-36.4],[MARA,.9,-36.0]].forEach(([c,x,z],i)=>P(c,{t,x:OX+x,z,ry:x>0?-.35:.35,s:c==MARA?.72:1,face:'happy:grin',hop:Math.abs(Math.sin(t*5+i))*.05,aL:i%2?-2.6:-.3,aR:i%3==0?-2.6:-.2}));
 const k=eio(C(r/3));cam3(t,mix3([OX,2.4,-30.5],[OX,3.6,-29],k),mix3([OX,2.6,-39],[OX,4.8,-46],k),50,.4);finish3(t,{cars:0});grade(MODE,.5)});
// H: 'Well... except the pizza place. The tourists love it.' the leaning pizzeria, tourists posing + taking photos, flash pops
sh(T('p1'),(t,r)=>{base(t,-13);pizzaOn(t);
 P(T3,{t,x:PX+.2,z:-12.2,ry:-1.2,hold:'phone',aR:-2.3,zR:.3,face:'happy:smile'});
 P(COWK,{t,x:PX+.8,z:-14.2,ry:-1.9,hold:'phone',aR:-2.3,zR:.3,face:'happy:grin'});
 P(T1,{t,x:PX-1.4,z:-13.6,ry:1.4,aL:-1.6,zL:-1.2,aR:-.2,face:'happy:grin',lean:-.12});
 P(BAKER,{t,x:PX-1.3,z:-11.6,ry:1.6,aR:-2.7,face:'happy:smile'});
 const k=eio(C(r/3.4));cam3(t,mix3([PX+8.4,2.4,-9.4],[PX+7.0,2.1,-10.6],k),[HX+.6,2.8,-13.4],50,.25);finish3(t,{cars:0});grade(MODE,.5);
 const fl=[1.0,1.9,2.7].some(f=>r>f&&r<f+.12);if(fl){UI();X.fillStyle='rgba(255,255,255,.35)';X.fillRect(0,0,1080,1920)}
 popTxt([560,700],'📸 TOURIST SPOT',(r-1.2)/2.2,'#ffffff',50)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: the opener mid-way, leaning houses + owners, camera high over the street (no captions/title)
sh(1000,(t,r)=>{shotA(2.4,0,1);townLife(2.4,{motes:1,birds:0,cars:0});cam3(2.4,[PX+10,4.4,HZ+3.0],[HX+.6,2.6,HZ-1.6],60,0);CAM.up.set(0,1,0);townFX(2.4,MODE);grade(MODE,.5)});
