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
const SX=793.12,SZ=-20,PX=795.6;
// 2026-12-04 12:00 'IN THIS TOWN' #8: when you forget something, a GOOSE follows you, honking, until you do it. Dad forgot Nika's pocket money 3 months -> monthly reminder.
SHOP3.visible=false;
const HZ=-20,HX=794.6,MODE='morning';
const LBL=['He texts Memopai 💬','It pings on the 1st ⏰','Paid ✅'];
function base(t,fz,o={}){begin3d('town');townLight(t,MODE,fz);snowGround(1)}
function finish3(t,o={}){townLife(t,Object.assign({snow:1,motes:0,birds:0},o));townFX(t,MODE)}
// walker with geese behind: c walks from z0 in dir at sp, n geese
function walkG(c,x,z0,dir,sp,t,gi0,n,face,s){const z=z0+dir*sp*t;P(c,{t,x,z,ry:dir>0?0:PI,walk:t,s:s||1,face:face||'sad:flat'});gooseTrail(gi0,n,[x,z],dir,t);return z}
// A: OPENER. top-down drone over the snowy morning town: lines of geese trail the forgetters; lands on Dad + his 3 geese, Nika at her gate
function shotA(t,r,still){base(t,HZ);const q=still?2:r;
 const dz=HZ-2.2+C(q/9)*1.6;P(DAD6,{t,x:PX+.1,z:dz,ry:0,walk:still?null:t,face:'sad:flat'});gooseTrail(0,3,[PX+.1,dz],1,t,{still});
 P(NIKA,{t,x:PX+1.55,z:HZ+2.6,ry:1.0,s:.72,aR:-2.9,zR:.15,aL:-.4,face:'wide:open'});
 walkG(T1,OX-4.0,-8,-1,.7,q,3,3,'wide:o');walkG(T3,OX+4.2,-30,1,.6,q,6,4,'sad:o');walkG(BAKER,OX+3.9,-6,-1,.8,q,10,2,'wide:open');walkG(T4,OX-4.2,-36,1,.7,q,12,3,'sad:flat');
 fol(q,[[T2,OX+4.4,-16,1,1,.8],[HUSB,OX-4.4,-26,-1,1,.7]]);
 if(still)return;
 droneOpen(t,r,{dur:4.6,h:30,end:[PX+7.0,1.2,HZ+7.4],look:[PX+.4,1.0,HZ-.8]});finish3(t);grade(MODE,.5);
 townTitle(C((r-.15)/3.4),{l1:'IN THIS TOWN...',l2:'forget something = a goose follows you',y:560});
 popTxt([700,900],'HONK!',(r-4.4)/.9,'#ffd23f',64)}
sh(0,(t,r)=>shotA(t,r,0));
// B: kid line. low dolly: Dad trudges toward us, 3 geese honking behind, Nika points and shouts to Mum (camera = Mum)
sh(T('h0'),(t,r)=>{base(t,HZ);const k=eio(C(r/4.5)),dz=HZ-.8+r*.32;
 P(DAD6,{t,x:PX+.1,z:dz,ry:0,walk:t,face:'sad:flat',hy:Math.sin(t*2)*.15});gooseTrail(0,3,[PX+.1,dz],1,t);
 P(NIKA,{t,x:PX+1.55,z:HZ+2.6,ry:1.05,s:.72,aR:-2.9,zR:.15,aL:-.4,hx:.1,face:'wide:open',talk:r<4.3?t:0,hop:r<4.2?Math.abs(Math.sin(t*6))*.04:0});
 fol(r,[[T2,OX+4.3,-30,1,1,.8]]);finish3(t,{cars:0});
 cam3(t,mix3([PX+7.0,1.2,HZ+7.4],[PX+6.2,1.1,HZ+6.4],k),mix3([PX+.4,1.0,HZ-.8],[PX+.4,1.0,HZ-.1],k),46,.35);grade(MODE,.5)});
// C: 'September, October, November... honk x3': orbit; Dad strolls, each loop a new goose drops out of the sky and lands in the line
sh(T('s1'),(t,r)=>{base(t,HZ);const L=(T('s2')-T('s1'))/3.1,i=Math.min(2,Math.floor(r/L)),q=r-i*L,dz=HZ-2+r*.35;
 P(DAD6,{t,x:PX+.1,z:dz,ry:0,walk:t,face:q>L*.55?'wide:open':'sad:flat'});
 gooseTrail(0,i,[PX+.1,dz],1,t);const lz=dz-1.0-.85*i,ld=C((q-L*.2)/(L*.45));
 goose(i,PX+.1+(1-ld)*1.5,lz,0,t,{fly:1-C((ld-.8)/.2),y:(1-eio(ld))*3.2,honk:ld>=1?C((q-L*.65)/.2):0,walk:ld>=1?t:null});
 const a=lerp(.6,1.35,eio(C(r/4.8))),R=7.4;cam3(t,[PX+Math.cos(a)*R,2.3,dz-1.4+Math.sin(a)*R],[PX,1.05,dz-1.3],48,.3);finish3(t,{cars:0});grade(MODE,.5);
 popTxt(proj(PX,3.1,dz-1.6),['SEPT 💶❌','OCT 💶❌','NOV 💶❌'][i],(q-L*.15)/(L*.75),'#ffd23f',60)});
// D: 'So Dad texted Memopai... Just once.' bench, 3 geese pecking around, WhatsApp: exact message -> ✅
sh(T('s2'),(t,r)=>{base(t,GBZ);
 sitOn(DAD6,{t,x:GBX+.02,z:GBZ,ry:PI/2,hold:'phone',aR:-1.7,zR:.2,face:r>2.8?'happy:smile':'sad:flat',hx:.08});
 [[GBX+1.2,GBZ+1.0,2.2],[GBX+1.5,GBZ-.4,1.2],[GBX+.6,GBZ-1.4,.3]].forEach(([x,z,ry],k)=>goose(k,x,z,ry,t,{peck:Math.max(0,Math.sin(t*2+k*1.7)),honk:k==1?Math.max(0,Math.sin(t*1.3)-.7)/.3:0}));
 cam3(t,mix3([GBX+4.4,1.6,GBZ+3.8],[GBX+3.4,1.4,GBZ+2.8],eio(C(r/4.3))),[GBX+.4,1.0,GBZ],44,.3);finish3(t,{cars:0});grade(MODE,.5);
 if(r>.5){chatPanel(C((r-.5)/.3));if(r>.8)waBubble(870,720,620,'Remind me on the 1st of every month at 9: Nika’s pocket money 💶',1,C((r-.8)/.3),'08:12');
  if(r>2.6)waBubble(210,930,620,'✅ Got it! Every month · 1st · 9:00 💶',0,C((r-2.6)/.3),'08:12')}
 steps3(1,C((r-.5)/.35),{labels:LBL})});
// E: 'December first, nine o'clock: ping.' Dad on his front path with a coffee, geese dozing; ping, he jolts
sh(T('s3'),(t,r)=>{base(t,HZ);const up=C((r-.5)/.25);
 P(DAD6,{t,x:PX-.3,z:HZ-.2,ry:.9,hold:up>0?'phone':'mug',aR:-1.5,face:up>0?'wide:open':'sleepy:smile',hop:up>0&&up<1?.06:0});
 [[PX+.9,HZ-1.2,-.5],[PX+1.1,HZ-.1,-1.2],[PX+.7,HZ+.9,-2]].forEach(([x,z,ry],k)=>goose(k,x,z,ry,t,{sit:1,honk:up>0?C((r-.7-k*.15)/.2):0}));
 const k=eio(C(r/2));cam3(t,mix3([PX+5.2,1.7,HZ+3.6],[PX+3.8,1.55,HZ+2.4],k),[PX+.2,1.35,HZ-.1],44,.3);finish3(t,{cars:0});grade(MODE,.5);
 notif(338,C((r-.4)/.25),'Memopai · Dec 1 · 9:00','💶 Nika’s pocket money');
 steps3(2,C(r/.3),{y:620,labels:LBL})});
// F: 'He paid Nika, and the geese waddled off.' handover + high five, geese turn and waddle away down the pavement
sh(T('s4'),(t,r)=>{base(t,HZ);const hf=C((r-.9)/.3);
 P(DAD6,{t,x:PX,z:HZ,ry:PI/2,aR:hf>0?-2.6:-1.3,face:'happy:grin'});P(NIKA,{t,x:PX+1.1,z:HZ,ry:-PI/2,s:.72,aL:hf>0?-2.6:-1.2,face:'happy:grin',hop:hf>0?Math.abs(Math.sin(t*8))*.06:0});
 note3(PX+.55,1.0,HZ+.05,PI/2,r<1.0);
 const w=C(r/2.2);for(let k=0;k<3;k++)goose(k,PX+.4+Math.sin(t*2+k)*.15,HZ-1.6-k*.8-w*3.5,PI,t,{walk:t*1.3+k,honk:k==2?Math.max(0,Math.sin(t*3)-.6)/.4:0});
 cam3(t,mix3([PX+5.4,1.4,HZ+4.8],[PX+5.9,1.7,HZ+3.6],eio(C(r/2.2))),[PX+.4,1.2,HZ-.8],46,.3);finish3(t,{cars:0});grade(MODE,.5);
 steps3(3,C(r/.3),{labels:LBL});popTxt([540,700],'GOOSE-FREE ✅',(r-.3)/1.8,'#ffd23f',52)});
// G: 'Now the whole town texts Memopai. The geese are out of work.' square: happy townsfolk, the geese fly off in a V over the clock tower, banner rises
sh(T('s5'),(t,r)=>{base(t,-42);bannerOn(t,C((r-.2)/1.3));
 [[HUSB,-3.2,-38.5],[COWK,3.0,-38.8],[T1,-1.5,-37.2],[T3,1.6,-37.0],[NEIGH,-4.4,-40.3],[T4,4.3,-40.4],[DAD6,-.2,-36.4]].forEach(([c,x,z],i)=>P(c,{t,x:OX+x,z,ry:x>0?-.35:.35,face:'happy:grin',hop:Math.abs(Math.sin(t*5+i))*.05,aL:i%2?-2.6:-.3,aR:i%3==0?-2.6:-.2}));
 const p=C(r/3.1);flyGeese(0,7,[OX-8+p*16,4.6+p*1.6,-43.5-p*2],PI/2,t,{s:1.1});
 const k=eio(C(r/3));cam3(t,mix3([OX,2.4,-30.5],[OX,3.6,-29],k),mix3([OX,2.6,-39],[OX,4.8,-46],k),50,.4);finish3(t,{cars:0,birds:0});grade(MODE,.5)});
// H: 'Well... except Mr Horvat. He forgets on purpose. He likes the company.' bench, Mr Horvat beaming, 6 geese around him (one on the bench), slow push-in
sh(T('p1'),(t,r)=>{base(t,GBZ);
 sitOn(NEIGH,{t,x:GBX+.02,z:GBZ+.2,ry:PI/2,aR:-.9+Math.sin(t*2)*.15,zR:-.3,face:'happy:smile',hy:Math.sin(t*.9)*.25});
 goose(0,GBX+.05,GBZ-.75,PI/2,t,{y:.36,sit:1,honk:Math.max(0,Math.sin(t*1.1+1)-.8)/.2});
 [[GBX+1.0,GBZ-1.3,1.2],[GBX+1.9,GBZ-.6,1.6],[GBX+2.7,GBZ+.2,2.2],[GBX-.25,GBZ+1.5,2.4],[GBX+1.6,GBZ-2.0,.6]].forEach(([x,z,ry],k)=>goose(k+1,x,z,ry,t,{sit:k%2,peck:k%2?0:Math.max(0,Math.sin(t*1.8+k)),honk:k==3?Math.max(0,Math.sin(t*1.5)-.75)/.25:0}));
 const k=eio(C(r/5));cam3(t,mix3([GBX+5.0,2.8,GBZ+3.6],[GBX+3.8,2.3,GBZ+2.6],k),[GBX+.4,.8,GBZ-.3],44,.25);finish3(t,{cars:0});grade(MODE,.5);
 popTxt([540,470],'ON PURPOSE.',(r-2.4)/2.4,'#ffffff',50)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: top-down-ish drone frame (no captions/title): geese lines on the snowy street + Dad's 3 geese
sh(1000,(t,r)=>{shotA(2,0,1);townLife(2,{snow:1,motes:0,birds:0,cars:0});townFX(2,MODE);cam3(2,[PX+5.0,1.25,HZ+5.0],[PX+.4,2.0,HZ-2.6],46,0);CAM.up.set(0,1,0);grade(MODE,.5)});
