const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1450);return _b3t(s,o)};
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,560,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
// 2026-12-09 12:00 'IN THIS TOWN' #18: forget something = you GROW, huge. Grandpa forgets the library books -> monthly reminder for himself + SNOOZE (keeps growing while he snoozes) -> books in the box -> normal size.
const LBL=['Grandpa texts Memopai 💬','10:00: ping! ⏰','Books back ✅'];
function base(t,fz){window._ft=t;begin3d('town');townLight(t,'day',fz)}
function finish3(t,o={}){townLife(t,Object.assign({snow:0,birds:1,smoke:1},o));townFX(t,'day');grade('day',.4)}
TOWN.children.forEach(ch=>{const p=ch.position;if((Math.abs(p.x-5.2)<.01&&Math.abs(p.z-5)<.01)||(Math.abs(p.x-2.2)<.01&&Math.abs(p.z-2)<.01))ch.visible=false});
const GX=OX-4.6,GZ=1.0,LX=OX+4.4,LZ=2.2;
// townsfolk: [char, x, z0, dir, giant size (1 = normal)]; sk = 0..1 shrinks the giants back one by one
const WK=[[T1,OX+1.6,-14,1,2.7],[T3,OX+4.4,-1,-1,1],[T4,OX-4.2,-7,-1,1],[NEIGH,OX-1.4,-22,1,2.4]];
function walkers(t,sk){WK.forEach(([c,x,z0,dir,gs],i)=>{const k=sk!=null?C((sk-i*.2)/.25):0;const s=gs>1?lerp(gs,1,eo(k)):1;const z=z0+dir*((.6*t)%10);
 if(s>1.05)giantP(c,{t,x,z,ry:dir>0?0:PI,gs:s,walk:t+i,face:'wide:o'});else P(c,{t,x,z,ry:dir>0?0:PI,s,walk:t+i,wsp:7,face:'happy:smile'})})}
// A: OPENER top-down drone over the sunny town: two giant townsfolk stomp among normal people; lands low on GIANT Grandpa in the road holding his library books, Nora pointing up
function shotA(t,r,still){base(t,0);walkers(t);
 const ff=giantP(GPA21,{t,x:OX-1.0,z:GZ-1.2,ry:.35,gs:GMAX,aL:-1.25,aR:-1.25,face:'wide:o'});books(GPA21);
 P(NORA,{t,x:OX+1.9,z:GZ+6.0,s:.72,ry:-.5,face:'wide:open',aR:-2.8,aL:-.4});
 if(still)return;
 droneOpen(t,r,{dur:4.6,h:30,end:[OX+4.4,1.6,GZ+12.8],look:[OX-.6,4.0,GZ-1.0]});finish3(t,{cars:0});
 townTitle(C((r-.15)/4.0),{l1:'IN THIS TOWN...',l2:'forget something = you grow 👣',y:560})}
sh(0,(t,r)=>shotA(t,r,0));
// B: kid line. Nora runs in shouting; low dolly looking UP past giant Grandpa (books in his hands) - he stomps a step, camera shakes
sh(T('h0'),(t,r)=>{base(t,1);walkers(t);const k=eio(C(r/4.2));
 const ff=giantP(GPA21,{t,x:OX-1.0,z:lerp(GZ-1.2,GZ-.2,k),ry:.25,gs:GMAX,walk:t*.6,aL:-1.25,aR:-1.25,face:'wide:o'});books(GPA21);
 const run=C(r/1.4);P(NORA,{t,x:lerp(OX+3.6,OX+2.0,eo(run)),z:lerp(GZ+7.4,GZ+6.4,eo(run)),s:.72,ry:lerp(-1.6,-.6,run),walk:run<1?t:null,wsp:10,face:'wide:open',talk:r<3.6?t:0,aR:r>1.2?-2.8:null,zR:-.3});
 const sk=stompShake(t,ff);cam3(t,mix3([OX+4.6+sk[0],1.0+sk[1],GZ+12.8],[OX+3.7,1.1,GZ+11.6],k),[OX-.4,4.1,GZ-.6],55,.3);finish3(t,{cars:0});
 popTxt([540,700],'GRANDPA = GIANT 📚',(r-.6)/3.4,'#ffd23f',58)});
// C: the monthly loop at his gate, orbit: reading the books / books forgotten on the wall / he GROWS (camera tilts up with him)
sh(T('s1'),(t,r)=>{base(t,GZ);const L=(T('s2')-T('s1'))/3,i=Math.min(2,Math.floor(r/L)),q=r-i*L;const gk=i<2?0:C(q/(L*.8)),gs=i<2?1:growK(gk);
 giantP(GPA21,{t,x:GX+.4,z:GZ+.2,ry:i==1?-1.2:.5,gs,aL:i==0?-1.25:-.2,aR:i==0?-1.25:-.2,walk:i==1?t*.8:null,face:i==2?'wide:o':'happy:smile'});
 if(i==0)books(GPA21);else{BOOKS.visible=true;BOOKS.position.set(GX+1.25,.02,GZ+1.0);BOOKS.scale.setScalar(1);BOOKS.rotation.set(0,.3,0)}
 
 const a=-.1+r*.09,up=i==2?eo(C(gk*2.5)):0;cam3(t,[GX+.4+Math.sin(a)*(5+up*7.5),1.7+up*1.0,GZ+.4+Math.cos(a)*(5+up*7.5)],[GX+.4,1.1+up*4.0,GZ+.2],50,.3);finish3(t,{cars:0});
 popTxt([540,i==2?1180:620],['BOOKS DUE 📚','FORGETS ❌','GIANT AGAIN 👣'][i],(q-L*.05)/(L*.9),i==1?'#ff7b7b':'#ffd23f',58)});
// low garden wall at Grandpa's gate (books sit on it)
let _wall=null;function box3wall(){if(!_wall){_wall=new THREE.Group();SC.add(_wall);box(2.6,.8,.4,0xc9a27e,0,.4,0,_wall);box(2.7,.1,.5,0xb08a66,0,.85,0,_wall,false);_wall.position.set(GX+1.2,0,GZ+1.0);PHONES.push(_wall)}_wall.visible=true}
// D: normal-size Grandpa at his gate texts Memopai: monthly reminder for himself
sh(T('s2'),(t,r)=>{base(t,GZ);P(GPA21,{t,x:GX+.4,z:GZ+.2,ry:.45,hold:'phone',aR:-1.5,face:r>4.6?'happy:grin':'happy:smile'});
 BOOKS.visible=true;BOOKS.position.set(GX+1.25,.02,GZ+1.0);BOOKS.scale.setScalar(1);BOOKS.rotation.set(0,.3,0);
 P(NORA,{t,x:GX+2.2,z:GZ+1.9,s:.72,ry:-.8,face:'happy:smile'});
 cam3(t,mix3([GX+2.4,1.8,GZ+4.8],[GX+1.9,1.75,GZ+3.9],eio(C(r/3))),[GX+.6,1.4,GZ+.3],46,.3);finish3(t,{cars:0});
 if(r>.5){chatPanel(C((r-.5)/.3));
  if(r>.8)waBubble(870,720,620,'Remind me on the 1st of every month at 10:00: library books 📚',1,C((r-.8)/.4),'Sat 9:12');
  if(r>3.4)waBubble(210,930,640,"✅ Got it! Every month · 1st · 10:00 🔁",0,C((r-3.4)/.35),'9:12')}
 steps3(1,C((r-.5)/.35),{labels:LBL})});
// E: the 1st, 10:00: ping. Grandpa reads it... replies 'snooze'... and starts to GROW while he snoozes
sh(T('s3'),(t,r)=>{base(t,GZ);const g=C((r-2.0)/1.4),gs=1+.7*eo(g);
 giantP(GPA21,{t,x:GX+.4,z:GZ+.2,ry:.5,gs,hold:'phone',aR:-1.5,face:r>2.2?'wide:o':'sleepy:flat'});
 BOOKS.visible=true;BOOKS.position.set(GX+1.25,.02,GZ+1.0);BOOKS.scale.setScalar(1);BOOKS.rotation.set(0,.3,0);
 cam3(t,mix3([GX+3.0,1.7,GZ+5.0],[GX+3.4,2.1,GZ+5.8],eio(C(r/3.4))),[GX+.6,1.7+g*.8,GZ+.3],50,.3);finish3(t,{cars:0});
 notif(338,C((r-.2)/.25)*(1-C((r-1.5)/.2)),'Memopai · 10:00','📚 Library books! (every 1st)');
 if(r>1.4)waBubble(870,900,520,'snooze 😴',1,C((r-1.4)/.3),'10:00');
 popTxt([540,1180],'GROWING... 😬',(r-2.2)/1.3,'#ffd23f',56);steps3(2,C((r-1.75)/.3),{labels:LBL})});
// F: 10:10 ping again: he grabs the books and stomps off across the road toward the library (camera tracks him)
sh(T('s3b'),(t,r)=>{base(t,GZ);const gs=1.7,go=C((r-1.3)/1.9);
 giantP(GPA21,{t,x:lerp(GX+.4,OX+1.6,eio(go)),z:lerp(GZ+.2,GZ+1.4,go),ry:go>0?1.45:.5,gs,walk:go>0&&go<1?t*.8:null,aL:-1.25,aR:-1.25,hold:r<1.2?'phone':null,face:r>1.0?'sleepy:flat':'wide:o'});
 if(r>1.1)books(GPA21);else{BOOKS.visible=true;BOOKS.position.set(GX+1.25,.02,GZ+1.0);BOOKS.scale.setScalar(1)}
 const gx=lerp(GX+.4,OX+1.6,eio(go));cam3(t,[gx+.6,2.2,GZ+7.6],[gx+.3,2.2,GZ+.8],52,.3);finish3(t,{cars:0});
 notif(338,C((r-.1)/.25)*(1-C((r-1.2)/.2)),'Memopai · 10:10','📚 Library books! (snoozed)')});
// G: the BOOK RETURN box in front of the LIBRARY: books slide in the slot -> POOF -> Grandpa back to normal size, Nora cheers
sh(T('s4'),(t,r)=>{base(t,LZ);const dp=C((r-.3)/.7),sh_=C((r-1.0)/.6),gs=lerp(1.7,1,eo(sh_));
 giantP(GPA21,{t,x:LX-1.2,z:LZ+.3,ry:1.5,gs,aL:dp<1?-1.3:-.3,aR:dp<1?-1.3:-2.6,face:sh_>.5?'happy:grin':'happy:smile'});
 if(dp<1){GPA21.g.updateMatrixWorld(true);const v=new THREE.Vector3(0,.92,.42);GPA21.g.localToWorld(v);BOOKS.visible=true;BOOKS.position.set(lerp(v.x,LX-.35,eio(dp)),lerp(v.y,1.15,eio(dp)),lerp(v.z,LZ,eio(dp)));BOOKS.rotation.set(0,0,-.2*dp);BOOKS.scale.setScalar(lerp(gs,.8,dp))}
 poof(0,LX-1.2,1.4,LZ+.3,(r-.95)/.9);
 P(NORA,{t,x:LX-2.5,z:LZ-.5,s:.72,ry:1.0,face:'happy:grin',aL:r>1.5?-2.8:-.3,aR:r>1.5?-2.8:-.3,hop:r>1.5?Math.abs(Math.sin(t*7))*.15:0});
 cam3(t,mix3([LX-5.8,2.0,LZ+5.8],[LX-5.2,1.8,LZ+5.0],eio(C(r/2.6))),[LX-.9,2.3,LZ+.2],50,.3);finish3(t,{cars:0});
 popTxt([540,640],'NORMAL SIZE ✅',(r-1.3)/1.3,'#ffd23f',58);steps3(3,C((r-.2)/.3),{labels:LBL})});
// H: drone pull-up over the street: the giant townsfolk shrink back one by one (poofs)
sh(T('s5'),(t,r)=>{base(t,-6);walkers(t,r/2.4);P(GPA21,{t,x:LX-1.2,z:LZ+.3,ry:PI*.8,face:'happy:smile'});
 const k=eio(C(r/3.2));cam3(t,mix3([OX+5,3.0,6],[OX+2.6,10,4],k),mix3([OX,1.4,-8],[OX,0,-9],k),58,.2);finish3(t,{cars:1});
 WK.forEach(([c,x,z0,dir,gs],i)=>{if(gs<=1)return;const z=z0+dir*((.6*t)%10);poof(1+i,x,2.2,z,(r/2.4-i*.2-.05)/.3)})});
// I: callback: Grandpa (normal) at his gate looks up... Nora is GIANT behind the roofs, grinning, waving, homework sheet in her hand
sh(T('p1'),(t,r)=>{base(t,GZ);const gk=C((r-.8)/1.0);const ns=.72*growK(gk)*1.25;
 giantP(NORA,{t,x:GX+2.4,z:GZ-3.2,ry:.5,gs:Math.max(.72,ns),aR:r>2.0?-2.9+Math.sin(t*6)*.3:-.3,face:r>1.8?'happy:grin':'happy:smile'});
 P(GPA21,{t,x:GX+.6,z:GZ+.8,ry:.6,face:r>1.2?'wide:o':'happy:smile',hy:r>1.0?.35:0,aL:r>2?-1.2:-.2,zL:.3});
 cam3(t,mix3([GX+6.6,1.5,GZ+11.2],[GX+6.0,1.3,GZ+10.2],eio(C(r/3.4))),[GX+2.3,1.6+gk*1.9,GZ-1.0],52,.25);finish3(t,{cars:0});
 popTxt([540,620],'ON PURPOSE 😏',(r-2.0)/1.9,'#ffd23f',60)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: high three-quarter over the street: giant Grandpa with his books among the roofs, Nora pointing up
sh(1000,(t,r)=>{shotA(3.1,3.5,1);townLife(3.1,{snow:0,birds:1,cars:0});cam3(3.1,[OX+5.0,3.2,GZ+11],[OX-.6,3.4,GZ-1.0],52,0);CAM.up.set(0,1,0);townFX(3.1,'day');grade('day',.35)});
