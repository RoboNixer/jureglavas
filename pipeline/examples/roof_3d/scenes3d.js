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
// 2026-12-05 12:00 'IN THIS TOWN' #10: forget something = you turn into a SNOWMAN until you do it. Grandpa forgot Rex's 16:00 walk -> DAILY reminder by voice note.
// 2026-12-05 20:00 'IN THIS TOWN' #11: forget something = your ROOF lights up in Christmas bulbs and tells the whole street. Dad forgot Nina's Monday swimming -> Mum: weekly reminder for DAD (remind someone else, Accept once).
const PX=795.6,HZ=-20,HX=790.8;
const LBL=['Mum texts Memopai 💬','Dad gets pinged ⏰','Off to swimming ✅'];
function base(t,fz,m){begin3d('town');townLight(t,m||'night',fz)}
function finish3(t,m,o={}){townLife(t,Object.assign({motes:1,birds:0},o));townFX(t,m||'night')}
const OTH=[[1,-20,'BINS!','#ff6b6b'],[-1,-6,'CALL MUM','#7fe3ff'],[1,-13,'MILK','#ffffff'],[-1,-27,'GYM BAG','#ffb347'],[1,1,'PAY RENT','#ff9de2'],[-1,1,'KEYS?','#9dff8a']];
function othSigns(t,r,o={}){OTH.forEach(([sd,z,tx,col],i)=>roofSign(sd,z,tx,{t,col,ph:i,on:o.off?flick(r,o.off+i*.32):(o.k!=null?C((o.k-i*.08)/.3):1),u:o.u||1.25}))}
function heroSign(t,o={}){roofSign(-1,HZ,'SWIMMING',Object.assign({t,col:'#ffd23f',blink:1,u:1.35,clamp:1},o))}
function kosSign(t,o={}){roofSign(1,-27,'MERRY CHRISTMAS',Object.assign({t,col:'#ff4d4d',blink:1,u:1.0,ph:2,clamp:1},o))}
// forgetters in front of their houses, looking up
function folk(t){[[T1,1,8],[T3,-1,-6],[BAKER,-1,1],[T4,1,-13],[HUSB,1,1],[T2,-1,-27]].forEach(([c,sd,z],i)=>P(c,{t,x:OX+sd*4.3,z:z+.8,ry:sd>0?PI/2:-PI/2,hx:-.4,aR:i%2?-2.4:-.4,aL:i%3?-.3:-2.6,face:i%2?'wide:o':'sad:o',hop:Math.abs(Math.sin(t*4+i))*.03}))}
function family(t,o={}){swimGear(NINA,{});
 P(DAD11,{t,x:PX+.4,z:HZ+.4,ry:-1.2,hx:.25,aR:-2.9,zR:-.35,aL:-.2,face:'sad:flat'});
 P(NINA,{t,x:PX+1.5,z:HZ+1.1,ry:-1.6+(o.turn||0),s:.72,aR:-2.7,zR:.2,face:'wide:open',talk:o.talk?t:0,hop:o.hop?Math.abs(Math.sin(t*6))*.05:0});
 P(MUM11,{t,x:HX+3.0,z:HZ-1.6,ry:1.3,aL:-1.2,aR:-1.2,zL:-.6,zR:.6,face:'sleepy:flat'})}
// A: OPENER. top-down drone over the night town: roofs glow with giant bulb words (what each house forgot); lands on the SWIMMING roof, Nina in swim gear pointing up
function shotA(t,r,still){base(t,HZ);folk(t);family(t);
 if(still)return;
 droneOpen(t,r,{dur:4.4,h:30,end:[PX+10,2.6,HZ+1.0],look:[HX+.6,3.4,HZ-1.0]});finish3(t);grade('night',.5);
 othSigns(t,r,{k:r/2.2,u:1.5});heroSign(t,{on:C((r-1.0)/.4),u:1.6,minY:700});
 townTitle(C((r-.15)/3.4),{l1:'IN THIS TOWN...',l2:'forget = your roof lights up 💡',y:560})}
sh(0,(t,r)=>shotA(t,r,0));
// B: kid line. low dolly toward the house: Nina hops + points at the roof, Dad facepalms, Mum at the door, arms crossed
sh(T('h0'),(t,r)=>{base(t,HZ);folk(t);family(t,{talk:r<3.2,hop:r<3.0,turn:Math.sin(t*2)*.1});const k=eio(C(r/3.5));
 cam3(t,mix3([PX+10,2.6,HZ+1.0],[PX+7.6,2.0,HZ+.6],k),mix3([HX+.6,3.4,HZ-1.0],[HX+1.4,3.0,HZ-.4],k),58,.35);finish3(t,'night',{cars:0});grade('night',.5);
 othSigns(t,9);heroSign(t,{u:1.5})});
// C: three Mondays: orbit; neighbours walk past, point up + laugh; Dad strolls by with a mug; chip MON 🏊❌
sh(T('s1'),(t,r)=>{base(t,HZ);const L=(T('s2')-T('s1'))/3,i=Math.min(2,Math.floor(r/L)),q=r-i*L;swimGear(NINA,{});
 P(NINA,{t,x:PX+1.0,z:HZ+.6,ry:-1.4,s:.72,aL:-.2,aR:-.2,face:'sad:flat',hx:.2});
 P(DAD11,{t,x:PX+.1,z:HZ+3.6-q*1.1,ry:PI,walk:t,holdL:'mug',face:'sleepy:smile'});
 [[T1,PX+.6,HZ-5],[T3,PX+.3,HZ-7.5],[T4,PX+.8,HZ-4]].forEach(([c,x,z],j)=>{if(j!=i)return;const zz=z+q*1.2;P(c,{t,x,z:zz,ry:0,walk:q<L*.45?t:null,aR:q>=L*.45?-2.8:-.2,zR:-.3,face:'happy:grin',hop:q>=L*.45?Math.abs(Math.sin(t*9))*.05:0})});
 const a=lerp(.5,-.2,eio(C(r/4.4))),R=11.5;cam3(t,[HX+Math.cos(a)*R,3.2,HZ-.5+Math.sin(a)*R],[HX+1.2,3.4,HZ-1.0],58,.3);finish3(t,'night',{cars:0});grade('night',.5);
 heroSign(t,{u:1.4});
 popTxt([540,620],['MON 🏊❌','MON 🏊❌','MON 🏊❌'][i],(q-L*.05)/(L*.85),'#ffd23f',58);
 popTxt([600,860],'HA HA!',(q-L*.5)/(L*.48),'#ffffff',48)});
// D: Mum on the bench under the lamp, texts Memopai for DAD; chat panel
sh(T('s2'),(t,r)=>{base(t,GBZ);
 sitOn(MUM11,{t,x:GBX+.02,z:GBZ,ry:PI/2,hold:'phone',aR:-1.7,zR:.2,face:r>3?'happy:smile':'sleepy:flat',hx:.1});
 cam3(t,mix3([GBX+4.6,1.7,GBZ+3.4],[GBX+3.5,1.45,GBZ+2.5],eio(C(r/4.2))),[GBX+.2,1.1,GBZ-.8],46,.3);finish3(t,'night',{cars:0});grade('night',.5);
 if(r>.5){chatPanel(C((r-.5)/.3));if(r>.8)waBubble(870,720,620,"Every Monday at 4:30, remind Dad: Nina's swimming 🏊",1,C((r-.8)/.3),'20:01');
  if(r>2.4)waBubble(210,930,620,"✅ Got it! I'll remind Dad · every Mon 16:30",0,C((r-2.4)/.3),'20:01')}
 steps3(1,C((r-.5)/.35),{labels:LBL})});
// E: Monday dusk. Dad at the front door: invite card -> Accept tapped -> later the 16:30 ping
sh(T('s3'),(t,r)=>{base(t,HZ,'dusk');const k=eio(C(r/4));swimGear(NINA,{});
 P(DAD11,{t,x:PX-.6,z:HZ+1.1,ry:.9,hold:'phone',aR:-1.6,zR:.2,face:r>1.6?'happy:smile':'wide:o',hx:.25});
 P(NINA,{t,x:PX,z:HZ-.15,ry:-1.9,s:.72,aR:-.3,aL:-.3,face:'sleepy:flat'});
 cam3(t,mix3([PX+5.5,1.9,HZ+4.6],[PX+3.8,1.7,HZ+3.4],k),[PX-.6,1.9,HZ+.4],52,.3);finish3(t,'dusk',{cars:0});grade('dusk',.45);
 heroSign(t,{u:1.3});
 const ap=C((r-.15)/.25)*(1-C((r-2.1)/.25));if(ap>0){UI();X.save();X.globalAlpha=ap;acceptPhone3(540,900,1.6,{p:C((r-.7)/1.0),name:'Dad',what:"🏊 Nina's swimming"});X.restore()}
 notif(338,C((r-2.35)/.25),'Memopai · Mon 16:30',"🏊 Nina's swimming");if(r>2.35)steps3(2,C((r-2.4)/.3),{y:560,labels:LBL})});
// F: tracking: Dad + Nina (goggles down) march off, crane up to the roof: the sign flickers off
sh(T('s4'),(t,r)=>{base(t,HZ,'dusk');const z=HZ+1.2-r*.9;swimGear(NINA,{});
 P(DAD11,{t,x:PX+.3,z,ry:PI,walk:t,face:'happy:grin',aR:-.5});P(NINA,{t,x:PX+1.1,z:z+.3,ry:PI,s:.72,walk:t*1.2,aL:-2.6,face:'happy:grin',hop:Math.abs(Math.sin(t*8))*.04});
 const k=eio(C((r-.6)/1.4));cam3(t,mix3([PX+5.2,1.6,z+3.6],[PX+6.8,2.4,HZ+3.6],k),mix3([PX+.4,1.1,z-.4],[HX+.6,3.4,HZ-.6],k),52,.3);finish3(t,'dusk',{cars:0});grade('dusk',.45);
 heroSign(t,{on:flick(r,1.7),u:1.4});steps3(3,C(r/.3)*(1-C((r-1.3)/.3)),{y:600,labels:LBL});popTxt([560,880],'bzzt.',(r-1.75)/1.0,'#ffffff',50)});
// G: drone pull-up over the night town: every roof sign switches off one by one; only Mr Kos's stays on
sh(T('s5'),(t,r)=>{base(t,-14);folk(t);const k=eio(C(r/3.0));
 cam3(t,mix3([OX+6.5,4.5,-3],[OX+3,24,2],k),mix3([OX,1.5,-12],[OX,0,-13],k),58,.2);finish3(t,'night');grade('night',.5);
 othSigns(t,r,{off:.5,u:1.4});heroSign(t,{on:0});kosSign(t,{u:1.2})});
// H: callback. Mr Kos at his door waves, his roof says MERRY CHRISTMAS; Dad + Nina walk past and wave back
sh(T('p1'),(t,r)=>{base(t,-27);const k=eio(C(r/3.4));swimGear(NINA,{});
 P(KOS,{t,x:OX+4.6,z:-26.6,ry:-PI/2,aR:-2.7+Math.sin(t*7)*.25,zR:.3,face:'happy:grin',hop:Math.abs(Math.sin(t*3))*.02});
 const z=-23.2-r*.55;P(DAD11,{t,x:OX+1.6,z,ry:PI+.3,walk:t,aL:r>1.4?-2.6:-.3,face:'happy:smile'});P(NINA,{t,x:OX+2.4,z:z+.5,ry:PI+.3,s:.72,walk:t*1.2,face:'happy:grin'});
 cam3(t,mix3([OX-5.2,2.3,-24.0],[OX-4.2,2.6,-25.0],k),[OX+8.4,2.5,-27.4],56,.25);finish3(t,'night',{cars:0});grade('night',.5);
 kosSign(t,{u:1.1});popTxt([540,1000],'JUST CHRISTMAS LIGHTS 🎄',(r-1.6)/2.0,'#ffffff',46)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: end of the descent, high enough to see several glowing roofs
sh(1000,(t,r)=>{shotA(2.4,0,1);townLife(2.4,{motes:1,birds:0,cars:0});cam3(2.4,[PX+13,10,HZ+9],[HX+1.5,5.2,HZ-3],58,0);CAM.up.set(0,1,0);townFX(2.4,'night');grade('night',.5);heroSign(2.4,{u:2.2,maxH:150})});
