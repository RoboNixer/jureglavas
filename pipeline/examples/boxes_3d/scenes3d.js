// 2026-12-06 19:00 LIFE WITH vs WITHOUT: the box mountain. Without: December parcels, the recycling never goes out ('next week') -> Saturday the sofa is buried.
// Take two: Sunday Dad texts Memopai to remind MIA every Monday 20:00 -> Mon ping on Mia's phone -> 5 minutes, flat boxes, bin out -> Saturday: the sofa + the lost remote.
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),HO=500,LANE=799.1,HX=802.3,HZ=-10;
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,560,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
const LBL=['You text Memopai 💬',"Mia's phone pings ⏰",'Bin out ✅'];
function hroom(t,mode){begin3d('home');if(mode=='night')homeNight(t);else homeMood(mode||'gold',t)}
// A: Saturday: the living room is a cardboard mountain; Mia on the summit shouting, Dad in front with yet another parcel. Crane up.
const TOPX=497.7,TOPZ=-1.2;let TOPY=null;
function shotA(t,r,still){hroom(t,'gold');boxPile(BOXN,{t,wob:1});if(TOPY==null)TOPY=pileTop(TOPX,TOPZ);
 const sh_=still?0:Math.sin(t*14);P(MIA13,{t,x:TOPX,y:TOPY+(still?0:Math.abs(Math.sin(t*5))*.06),z:TOPZ,ry:.25,s:.74,face:'wide:open',talk:!still&&r<3.6?t:0,aL:-2.6+sh_*.3,aR:-2.6-sh_*.3,zL:-.3,zR:.3});
 P(DAD13,{t,x:HO+.55,z:2.7,ry:-.45,face:'wide:o',aL:-1.2,aR:-1.2,zL:.25,zR:-.25,hx:-.35,hy:-.2});pinTo(PARCEL,DAD13,'R',-.8,.35);PARCEL.position.x-=.2;PARCEL.rotation.y=-.55;
 const k=eio(C((still?1.3:r)/3.8));if(!still)cam3(t,mix3([HO+1.0,1.5,9.4],[HO+.3,3.0,6.9],k),mix3([HO-1.0,1.8,-1],[HO-1.7,2.75,-1.2],k),lerp(56,50,k),.4)}
sh(0,(t,r)=>{shotA(t,r,0);UI();label3('SAT · 6 weeks of parcels 📦',C((r-.2)/.25))});
// B: the weeks: night, Dad carries in a parcel, drops it on the growing pile, shrugs 'Next week.'
sh(T('h1'),(t,r)=>{hroom(t,'night');const D=T('r1')-T('h1'),L=D/4,i=Math.min(3,Math.floor(r/L)),q=(r-i*L)/L;boxPile([28,70,120,170][i]+Math.floor(q*14),{t});
 const w=C(q/.45),dx=lerp(HO+3.2,HO+1.1,eo(w)),drop=q>.45;
 P(DAD13,{t,x:dx,z:.9,ry:drop?.2:-PI/2+.2,walk:w<1?t:null,face:drop?'sleepy:smile':'sleepy:flat',aL:drop?-.5:-1.2,aR:drop?-.5:-1.2,zL:drop?-.8:.25,zR:drop?.8:-.25,hy:drop?-.4:0});
 if(!drop){pinTo(PARCEL,DAD13,'R',-.8,.35);PARCEL.position.x+=.2}else{PARCEL.visible=true;const f=C((q-.45)/.2);PARCEL.position.set(lerp(HO+.6,HO-.4,f),lerp(1.3,1.0+[.6,1.1,1.7,2.2][i],f)+Math.sin(f*PI)*.6,lerp(.9,.2,f))}
 const k=eio(C(r/D));cam3(t,mix3([HO+3.9,2.0,7.6],[HO+3.0,2.3,6.6],k),[HO-.6,1.4+i*.25,-.6],52,.3);
 UI();label3('MON · week '+(i+1)+' ♻️',C((q-.02)/.12));popTxt(proj(dx,2.5,.9),'"Next week."',(q-.5)/.48,'#ffd23f',60)});
// C: rewind (shot A backwards + VHS)
sh(T('r1'),(t,r)=>{const tt=Math.max(.05,T('r1')-.05-r*1.9);shotA(tt,tt,0);UI();
 X.save();X.globalAlpha=.18;for(let y=0;y<1920;y+=6){X.fillStyle=y%12?'#000':'#fff';X.fillRect(0,y,1080,2)}X.restore();
 const jy=(t*900)%1920;X.fillStyle='rgba(255,255,255,.25)';X.fillRect(0,jy,1080,26);
 txt('◀◀ REWIND',540,470,70,'#ffffff',12,'900 ');txt('NOVEMBER',540,560,48,'#ffd23f',10,'900 ')});
// D: Sunday: a few boxes, Dad on the sofa texts Memopai to remind Mia; Mia builds a box fort on the rug
sh(T('s1'),(t,r)=>{hroom(t,'gold');boxPile(6);
 sitOn(DAD13,{t,x:HO-2.1,z:-2.35,y:-.06,ry:.15,hold:'phone',aR:-1.35,zR:-.25,face:r>3.6?'happy:smile':'sleepy:flat',hx:.2});
 P(MIA13,{t,x:HO-.3,z:-.2,ry:-.7,s:.74,face:'happy:smile',walk:r<1.2?t:null,aL:-.9,aR:-.9});
 const k=eio(C(r/4.6));cam3(t,mix3([HO+1.6,2.0,5.6],[HO+.2,1.75,3.6],k),[HO-1.7,1.15,-2],46,.3);
 if(r>.8){chatPanel(C((r-.8)/.3));if(r>1.1)waBubble(870,720,620,'Every Monday at 8 PM, remind Mia: recycling out ♻️',1,C((r-1.1)/.3),'17:42');
  if(r>3.1)waBubble(210,960,620,'✅ Got it! I\'ll remind Mia every Monday · 20:00 🔁',0,C((r-3.1)/.3),'17:42')}
 steps3(1,C((r-.4)/.35),{labels:LBL})});
// E: Monday 20:00, night: Mia on the rug, her phone pings, she hops up and grabs Dad's hand
sh(T('s2'),(t,r)=>{hroom(t,'night');boxPile(18,{t});const up=C((r-.5)/.4);
 sitOn(DAD13,{t,x:HO-2.1,z:-2.35,y:-.06,ry:.15,face:r>1.3?'wide:o':'sleepy:flat',aR:r>1.3?-1.3:null,zR:-.3});
 P(MIA13,{t,x:HO+.1,z:1.3,ry:.3,s:.74,hop:Math.sin(up*PI)*.35,hold:'phone',aR:-1.45,zR:-.2,face:up>0?'happy:grin':'wide:o',aL:up>.5?-1.6:null});
 const k=eio(C(r/2.4));cam3(t,mix3([HO+1.7,1.9,5.4],[HO+1.1,1.7,4.5],k),[HO-1.1,1.15,-.5],50,.3);
 notif(338,C((r-.15)/.25),'Memopai · Mon 20:00','♻️ Recycling out, Mia!');steps3(2,C(r/.3),{y:620,labels:LBL})});
// F: the kerb at night: Dad wheels the blue bin out, Mia stomps the last box flat, Monday ticks
sh(T('s3'),(t,r)=>{begin3d('town');townLight(t,'night',HZ);snowGround(1);
 const w=C(r/2.2),bx=lerp(HX+2.2,HX-.9,eo(w));binAt(1,bx,HZ+2.6,-PI/2,0,w<1?-.18:0);
 P(DAD13,{t,x:bx+.75,z:HZ+2.6,ry:-PI/2,walk:w<1?t:null,aL:-.9,aR:-.9,lean:.1,face:'happy:smile'});
 const st=C((r-1.0)/.25)-C((r-1.4)/.3);P(MIA13,{t,x:HX-.1,z:HZ+3.6,ry:-.3,s:.74,face:'happy:grin',y:0,hop:st*.25,aL:-.6,aR:-.6});
 STOMPB.visible=true;STOMPB.position.set(HX-.1,0,HZ+3.6+.45);STOMPB.scale.set(1,r>1.2?.08:1,1);FLATS.visible=true;FLATS.position.set(HX-.9,0,HZ+3.4);
 const k=eio(C(r/3.4));cam3(t,mix3([HX-3.9,2.3,HZ+10.2],[HX-3.1,2.1,HZ+9.0],k),[HX+.2,1.45,HZ+2.8],46,.3);townLife(t,{snow:1,motes:0,birds:0,cars:0});townFX(t,'night');grade('night',.5);
 UI();['MON ✅','MON ✅','MON ✅'].forEach((s,i)=>{const p=C((r-1.3-i*.45)/.3);if(p>0)pill2x(s,300+i*180,1330,p)});steps3(3,C(r/.3),{labels:LBL})});
function pill2x(s,x,y,p){X.save();X.translate(x+60,y);const k=spring(p);X.scale(k,k);rr(-80,-38,160,76,38,'rgba(14,18,34,.88)',0);txt(s,0,2,34,'#7CFC9A',0,'900 ');X.restore()}
// G: Saturday, sunny, no boxes: Mia flops onto the sofa, Dad lifts a cushion: the remote
sh(T('p1'),(t,r)=>{hroom(t,'gold');const j=C((r-.2)/.7);
 P(MIA13,{t,x:lerp(HO-.6,HO-2.9,eo(j)),y:j<1?Math.sin(j*PI)*.7:-.06,z:lerp(-.4,-2.3,eo(j)),ry:j<1?-1.2:.2,s:.74,face:'happy:grin',aL:j<1?-2.8:-.4,aR:j<1?-2.8:-.4});
 if(j>=1){MIA13.LL.rotation.x=MIA13.LR.rotation.x=-1.45}
 const lf=C((r-1.3)/.5);P(DAD13,{t,x:HO-1.3,z:-1.5,ry:-.6+lf*.4,face:lf>.6?'happy:grin':'happy:smile',aL:-.6-lf*1.6,zL:.1,aR:lf>.6?-2.6:-.3,zR:lf>.6?.2:.06,lean:lf<.6?lf*.4:.1});
 CUSH3.visible=true;if(lf<.05){CUSH3.position.set(HO-1.65,.95,-2.85);CUSH3.rotation.set(0,0,-.15)}else{pinTo(CUSH3,DAD13,'L',-.85,.2);CUSH3.rotation.set(0,-.6,.4)}
 REMOTE3.visible=true;if(lf<.6){REMOTE3.position.set(HO-1.6,.73,-2.6);REMOTE3.rotation.set(0,.4,0)}else{pinTo(REMOTE3,DAD13,'R',-.86,.1);REMOTE3.rotation.set(-PI/2,0,0)}
 const k=eio(C(r/3.8));cam3(t,mix3([HO+1.8,2.2,5.8],[HO+.6,1.8,3.4],k),[HO-1.9,1.2,-2],48,.3);
 UI();popTxt([540,1250],'📺 Found it!',(r-2.0)/1.9,'#ffffff',64)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: frame-1 framing, still
sh(1000,(t,r)=>{shotA(2,1.3,1);P(DAD13,{t:2,x:HO+.1,z:1.7,ry:-.3,face:'wide:o',aL:-1.2,aR:-1.2,zL:.25,zR:-.25,hx:-.35,hy:-.2});pinTo(PARCEL,DAD13,'R',-.8,.35);PARCEL.position.x-=.2;PARCEL.rotation.y=-.3;cam3(2,[HO+.35,3.7,8.8],[HO-1.0,3.55,-1.1],56,0)});
// label-free stills for the grid post (2000+): pushed down for 4:5
sh(2000,(t,r)=>{const q=r;if(q<1){shotA(2,1.3,1);P(DAD13,{t:2,x:HO+.1,z:1.7,ry:-.3,face:'wide:o',aL:-1.2,aR:-1.2,zL:.25,zR:-.25,hx:-.35,hy:-.2});pinTo(PARCEL,DAD13,'R',-.8,.35);PARCEL.position.x-=.2;PARCEL.rotation.y=-.3;cam3(2,[HO+.45,3.1,7.8],[HO-1.5,2.95,-1.1],54,0);return}
 if(q<2){hroom(2,'gold');boxPile(6);sitOn(DAD13,{t:2,x:HO-2.1,z:-2.35,y:-.06,ry:.15,hold:'phone',aR:-1.35,zR:-.25,face:'happy:smile',hx:.2});P(MIA13,{t:2,x:HO-.3,z:-.2,ry:-.7,s:.74,face:'happy:smile'});cam3(2,[HO+.6,2.1,4.4],[HO-1.6,1.45,-2],48,0);return}
 if(q<3){begin3d('town');townLight(2,'night',HZ);snowGround(1);binAt(1,HX-.6,HZ+2.6,-PI/2,0,0);P(DAD13,{t:2,x:HX+.15,z:HZ+2.6,ry:-PI/2,aL:-.9,aR:-.9,face:'happy:smile'});P(MIA13,{t:2,x:HX-.1,z:HZ+3.6,ry:-.3,s:.74,face:'happy:grin',aL:-2.6,aR:-2.6});FLATS.visible=true;FLATS.position.set(HX-.9,0,HZ+3.4);
  cam3(2,[HX-2.4,2.0,HZ+7.6],[HX,1.3,HZ+2.8],48,0);townFX(2,'night');grade('night',.5);return}
 hroom(2,'gold');sitOn(MIA13,{t:2,x:HO-2.9,z:-2.3,y:-.06,ry:.2,s:.74,face:'happy:grin',aL:-.4,aR:-.4});P(DAD13,{t:2,x:HO-1.3,z:-1.5,ry:-.2,face:'happy:grin',aL:-2.2,zL:.1,aR:-2.6,zR:.2,lean:.1});pinTo(CUSH3,DAD13,'L',-.85,.2);CUSH3.rotation.set(0,-.6,.4);pinTo(REMOTE3,DAD13,'R',-.86,.1);REMOTE3.rotation.set(-PI/2,0,0);
 cam3(2,[HO+.8,2.3,4.0],[HO-1.9,1.6,-2],48,0)});
sh(2010,(t,r)=>{shotA(2,1.3,1);P(DAD13,{t:2,x:HO+.1,z:1.7,ry:-.3,face:'wide:o',aL:-1.2,aR:-1.2,zL:.25,zR:-.25,hx:-.35,hy:-.2});pinTo(PARCEL,DAD13,'R',-.8,.35);PARCEL.position.x-=.2;PARCEL.rotation.y=-.3;cam3(2,[HO+.35,4.2,9.6],[HO-1.0,4.1,-1.1],58,0)});
