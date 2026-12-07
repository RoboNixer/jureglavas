const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1450);return _b3t(s,o)};
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,540,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
// Accept card on Dad's phone (screen space): "Mum wants me to remind you" + green Accept that gets tapped -> ✓ Accepted
function acceptCard(p,tap){if(p<=0)return;UI();X.save();X.globalAlpha=C(p*3)*(1-C((p-.9)/.1));const k=spring(C(p*2.5));X.translate(540,820);X.scale(.6+.4*k,.6+.4*k);X.translate(-540,-820);
 X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=30;rr(200,600,680,440,44,'#ffffff',0);X.shadowColor='transparent';avatar(290,690,46,4);txt('Memopai',360,672,40,'#111',0,'900 ','left');txt('WhatsApp',360,712,26,'#667781',0,'600 ','left');
 txt('Mum wants me to remind you:',540,800,34,'#333',0,'600 ');txt('🎄 Sat 10:00 · buy the tree',540,852,38,'#111',0,'800 ');
 const on=tap>0;rr(300,912,480,96,48,on?'#d9fdd3':'#25d366',0);txt(on?'✓ Accepted':'Accept',540,960,42,on?'#128c7e':'#ffffff',0,'900 ');
 if(tap>0&&tap<1){X.globalAlpha=1-tap;X.strokeStyle='#25d366';X.lineWidth=8;X.beginPath();X.arc(560,960,30+tap*90,0,7);X.stroke()}X.restore()}
// 2026-12-07 12:00 'IN THIS TOWN' #14: forget something = your HOUSE follows you until you do it. Dad forgets the Christmas tree -> Mum has Memopai remind him (Accept once).
const LBL=['Mum texts Memopai 💬','Sat 10:00: ping! ⏰','Tree home ✅'];
function base(t,fz,m){begin3d('town');townLight(t,m||'morning',fz)}
function finish3(t,o={},m='morning'){townLife(t,Object.assign({snow:1,birds:1,smoke:1},o));townFX(t,m);grade(m,.42)}
// hide the parked red car + lamp at (2.2,2)/(5.2,5) (walkers' houses pass there) and OUR house at (-9.2,1) = the empty plot it walked off
TOWN.children.forEach(ch=>{const p=ch.position;if((Math.abs(p.x-5.2)<.01&&Math.abs(p.z-5)<.01)||(Math.abs(p.x-2.2)<.01&&Math.abs(p.z-2)<.01)||(Math.abs(p.x+9.2)<.01&&Math.abs(p.z-1)<.01))ch.visible=false});
const PX=OX-7.4,PZ=1;// our plot (house sits here facing the road)
// townsfolk + their walking houses: [char, house, x, z0, dir, houseX]
const WK=[[T1,H1,OX+4.2,-14,1,OX+2.3],[T3,H2,OX-4.2,-20,-1,OX-2.3],[T4,H3,OX+4.2,-26,1,OX+2.3]];
function walkers(t){WK.forEach(([c,h,x,z0,dir,hx],i)=>{const z=z0+dir*((.8*t)%10);
 P(c,{t,x,z,ry:dir>0?0:PI,walk:t,face:'sad:o',hx:-.2});
 walkHouse(h,{t,x:hx,z:z-dir*2.7,ry:dir>0?0:PI,walk:t+i,mood:'sad'})})}
function squashH(h,p){const e=Math.sin(p*PI)*Math.exp(-p*2.5);h.scale.set(h.scale.x*(1+e*.2),h.scale.y*(1-e*.24),h.scale.z*(1+e*.2))}
function walkersHome(t,r){WK.forEach(([c,h,x,z0,dir,hx],i)=>{const z=z0+dir*6;const st=.4+i*.55;P(c,{t,x,z,ry:dir>0?0:PI,face:r>st?'happy:grin':'sad:o',aR:r>st?-2.5+Math.sin(t*7+i)*.3:-.2,hop:r>st?Math.abs(Math.sin(t*6+i))*.06:0});
 walkHouse(h,{t,x:hx,z:z-dir*2.7,ry:dir>0?0:PI,sit:C((r-st)/.5),mood:r>st?'happy':'sad'});if(r>st&&r<st+.6)squashH(h,(r-st)/.6)})}
const dadZ=t=>1-.8*t;// Dad's z on the left pavement in the opener
function dadWalk(t,z,o={}){P(DAD14,Object.assign({t,x:OX-4.2,z,ry:PI,walk:t,holdL:'bag',face:'sad:flat',hx:.1},o))}
function oursBehind(t,z,o={}){walkHouse(OURS,Object.assign({t,x:OX-2.3,z:z+2.7,ry:PI,walk:t,mood:'sad',look:[0,-.5]},o))}
// A: OPENER. top-down drone over the winter-morning town: houses on legs waddle after their owners; lands in front of Dad + our yellow house
function shotA(t,r,still){base(t,-4);walkers(t);const z=dadZ(t);dadWalk(t,z);oursBehind(t,z);
 P(MUM14,{t,x:OX-5.6,z:3.2,ry:PI*.9,face:'wide:o',aR:-2.6,zR:-.3});P(ELA,{t,x:OX-4.8,z:3.4,s:.72,ry:PI,face:'wide:open',aR:-2.4});
 if(still)return;
 droneOpen(t,r,{dur:4.5,h:30,end:[OX-1.5,2.6,-13.4],look:[OX-2.9,2.4,-1.4]});finish3(t,{cars:0});
 townTitle(C((r-.15)/3.8),{l1:'IN THIS TOWN...',l2:'forget = your house follows you 🏠',y:560})}
sh(0,(t,r)=>shotA(t,r,0));
// B: kid line. dolly in on Mum + Ela at the empty plot; Ela shouts + points, Mum facepalms; Dad + house walk away down the street behind them
sh(T('h0'),(t,r)=>{base(t,0);const k=eio(C(r/4.4)),z=dadZ(t);dadWalk(t,z);oursBehind(t,z);walkers(t);
 P(ELA,{t,x:OX-4.3,z:3.4,s:.72,ry:-.5,face:r<3.6?'wide:open':'sad:o',talk:r<3.8?t:0,aR:-1.6,zR:.5,hop:r<3.4?Math.abs(Math.sin(t*6))*.05:0});
 P(MUM14,{t,x:OX-5.3,z:2.9,ry:PI*.85+Math.sin(t*1.2)*.1,face:r>2.4?'sad:flat':'wide:o',aR:r>2.2?-2.9:-.3,zR:r>2.2?.5:.06,hx:r>2.2?.25:0});
 cam3(t,mix3([OX-2.6,1.6,9.6],[OX-3.0,1.7,8.4],k),mix3([OX-3.9,1.9,-1],[OX-3.8,2.0,-2],k),56,.3);finish3(t,{cars:0});
 const v=new THREE.Vector3();OURS.getWorldPosition(v);popTxt([540,640],'OUR HOUSE 🏠',(r-1.0)/2.8,'#ffd23f',52)});
// C: three Mondays: tracking ahead of Dad walking to work, the house waddling behind him
sh(T('s1'),(t,r)=>{base(t,-10);const L=(T('s2')-T('s1'))/3,i=Math.min(2,Math.floor(r/L)),q=r-i*L;const z=-6-q*1.2;
 dadWalk(t,z,{face:i==0?'sad:flat':'sleepy:flat',hx:.2});oursBehind(t,z,{mood:'sad',look:[0,-.6]});
 if(r<L*1.05)P(MUM14,{t,x:OX-4.4,z:z+4.8,ry:PI,face:'angry:flat',aR:-2.2+Math.sin(t*9)*.3,talk:t});
 cam3(t,[OX-1.8+Math.sin(r*.5)*.4,2.5,z-9.6+i*.3],[OX-3.0,2.6,z+1.6],52,.3);finish3(t,{cars:0});
 popTxt([540,620],['MONDAY 1 🏠','MONDAY 2 🏠','MONDAY 3 🏠'][i],(q-L*.05)/(L*.9),'#ffd23f',58)});
// D: Mum at the empty plot, phone, texts Memopai -> chat panel with her message + Memopai's reply
sh(T('s2'),(t,r)=>{base(t,PZ);P(MUM14,{t,x:OX-5.4,z:2.6,ry:.6,hold:'phone',aR:-1.4,face:r<1.0?'sad:flat':'happy:smile'});P(ELA,{t,x:OX-4.6,z:2.2,s:.72,ry:-.4,face:'happy:o',hop:Math.abs(Math.sin(t*4))*.03});
 cam3(t,mix3([OX-3.4,1.9,5.6],[OX-3.9,1.85,4.6],eio(C(r/3))),[OX-5.2,1.6,2.4],46,.3);finish3(t,{cars:0});
 if(r>.6){chatPanel(C((r-.6)/.3));waBubble(870,710,620,'Remind Dad Sat 10:00: buy the Christmas tree 🎄',1,C((r-.85)/.4),'Fri 19:02');
  if(r>2.4)waBubble(210,900,640,"✅ Got it! I'll remind Dad · Sat 10:00 🎄",0,C((r-2.4)/.35),'19:02')}
 steps3(1,C((r-.6)/.35),{labels:LBL})});
// E: Dad in front of the house: Accept card -> Saturday 10:00 notification -> his face lights up
sh(T('s3'),(t,r)=>{base(t,-3);const k=eio(C(r/2.8));
 P(DAD14,{t,x:OX-4.2,z:-3,ry:.3,hold:'phone',aR:-1.5,face:r>1.6?'wide:open':'happy:o'});walkHouse(OURS,{t,x:OX-2.4,z:-5.4,ry:.25,mood:r>1.6?'wide':'sad',hop:r>1.6?Math.abs(Math.sin(t*7))*.1:0});
 cam3(t,mix3([OX-2.6,1.9,2.6],[OX-3.0,1.85,1.6],k),[OX-3.7,2.1,-3.8],50,.3);finish3(t,{cars:0});
 acceptCard(C(r/1.45),C((r-.75)/.5));
 notif(338,C((r-1.5)/.25)*(1-C((r-2.85)/.2)),'Memopai · Sat 10:00','🎄 Buy the Christmas tree! (from Mum)');
 steps3(2,C((r-1.55)/.3),{y:560,labels:LBL})});
// F: Dad carries the tree home; the house waddles back onto its plot and SITS down (squash), happy
sh(T('s4'),(t,r)=>{base(t,PZ);const w=C(r/1.7),sit=C((r-1.8)/.5);
 P(DAD14,{t,x:OX-3.3,z:-.6+r*.75,ry:0,walk:t,face:'happy:grin',aL:-.5});xtreeAt(DAD14,t);
 walkHouse(OURS,{t,x:lerp(OX-5.2,PX,eio(w)),z:lerp(-2.4,PZ,eio(w)),ry:lerp(PI*.6,PI/2,w),walk:w<1?t:null,sit,mood:'happy'});if(sit>0&&sit<1)squashH(OURS,sit);
 P(ELA,{t,x:OX-4.9,z:3.4,s:.72,ry:PI*.85,face:'happy:grin',aR:-2.6,aL:-2.6,hop:Math.abs(Math.sin(t*7))*.08});P(MUM14,{t,x:OX-5.8,z:3.6,ry:PI*.8,face:'happy:smile'});
 const k=eio(C(r/3.4));cam3(t,mix3([OX+1.4,2.5,6.6],[OX+.6,2.3,5.8],k),mix3([OX-4.4,1.7,.6],[OX-4.7,1.6,1.2],k),52,.3);finish3(t,{cars:0});
 steps3(3,C((r-.2)/.3)*(1-C((r-2.4)/.3)),{y:600,labels:LBL});popTxt([540,700],'TREE HOME ✅',(r-2.4)/1.2,'#ffffff',58)});
// G: drone pull-up: everyone else's walking house sits down too, owners cheer
sh(T('s5'),(t,r)=>{base(t,-8);walkersHome(t,r);walkHouse(OURS,{t,x:PX,z:PZ,ry:PI/2,sit:1,mood:'happy'});XTREE.visible=true;XTREE.position.set(OX-5.2,0,1.6);XTREE.rotation.set(0,0,0);XTREE.scale.setScalar(1);
 P(DAD14,{t,x:OX-4.6,z:2.4,ry:-.4,face:'happy:grin',aR:-2.5});P(MUM14,{t,x:OX-5.4,z:2.8,ry:-.2,face:'happy:smile'});P(ELA,{t,x:OX-4.0,z:2.9,s:.72,face:'happy:grin',hop:Math.abs(Math.sin(t*6))*.06});
 const k=eio(C(r/3.1));cam3(t,mix3([OX+5,3.2,6],[OX+2.4,15,3],k),mix3([OX-2,1.2,-6],[OX,0,-7],k),58,.2);finish3(t,{cars:1});
 popTxt([540,640],'EVERY HOUSE HOME 🏠',(r-1.6)/1.4,'#ffd23f',54)});
// H: callback: the dog trots by on the pavement... its KENNEL waddles happily behind it; Ela laughs
sh(T('p1'),(t,r)=>{base(t,-2);const z=-3.6+r*.9;rex(OX-4.0,z,0,t,{walk:t,s:1.2});walkHouse(KENNEL,{t,x:OX-3.3,z:z-1.9,walk:t*1.4,wsp:7,mood:'happy',s:1.1});
 P(ELA,{t,x:OX-5.3,z:1.6,s:.72,ry:.7,face:r>1.4?'happy:grin':'wide:o',hop:r>1.4?Math.abs(Math.sin(t*8))*.06:0,aR:r>1.4?-2.6:-.3});
 const k=eio(C(r/3.4));cam3(t,mix3([OX-1.6,1.4,z+3.4],[OX-1.9,1.3,z+2.8],k),[OX-4.0,.8,z-.6],52,.25);finish3(t,{cars:0});
 popTxt([540,620],'IT JUST LIKES WALKS 🐕',(r-1.9)/1.6,'#ffffff',54)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: high three-quarter view down the street: Dad + our house on legs following him, the other walking houses behind
sh(1000,(t,r)=>{shotA(3.0,3.5,1);townLife(3.0,{snow:1,birds:1,cars:0});const z=dadZ(3.0);cam3(3.0,[OX-0.2,3.3,z-10.5],[OX-3.0,2.3,z+2.0],54,0);CAM.up.set(0,1,0);townFX(3.0,'morning');grade('morning',.38)});
