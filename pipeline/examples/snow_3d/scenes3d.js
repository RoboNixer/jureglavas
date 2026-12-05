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
const PX=795.6,HZ=-20,HX=790.8,MODE='day';
const LBL=['Grandpa voice-notes Memopai 🎤','It pings at 16:00 ⏰','Rex walked ✅'];
function base(t,fz){begin3d('town');townLight(t,MODE,fz);snowGround(1)}
function finish3(t,o={}){townLife(t,Object.assign({motes:0,snow:1,birds:1},o));townFX(t,MODE)}
// townsfolk snowmen in the opener: [x,z,scarf,hat,hs, poof time (null = already a snowman)]
const SM=[[OX+4.3,8.8,0x3b5bdb,0xf4d03f,'beanie',null],[OX-4.3,2.0,0x8e44ad,null,'',null],[OX+4.3,-12.4,0xf39c12,0x2c3e50,'beanie',null],[OX-4.4,-26.4,0x16a085,0xc0392b,'beanie',null],[OX+4.3,-27,0xe84393,null,'',null]];
const POP=[[T1,OX+4.4,1.6,1.4,0xe67e22,0xc0392b],[COWK,OX-4.4,7.4,2.3,0xc0392b,null],[NEIGH,OX-4.3,-12.8,3.0,0x5f8f5a,0x5f8f5a]];
function townSnowmen(t,r,still){SM.forEach(([x,z,sc,h,hs],i)=>snowman(i+1,x,z,x>OX?-PI/2:PI/2,t,{scarf:sc,hat:h,hs}));
 POP.forEach(([c,x,z,tp,sc,h],i)=>{const k=still?1:C((r-tp)/.7);snowify(c,{t,x,z,ry:x>OX?-PI/2:PI/2,walk:k<=0?t:null,face:k>0?'wide:o':'happy:smile'},6+i,k,{scarf:sc,hat:h,hs:'beanie',pj:i+1})})}
function gpaSnow(t,o={}){snowman(0,PX+.5,HZ+.6,-1.2,t,Object.assign({scarf:0xd62828,hat:0x2e7d4f,mus:1,sad:1},o))}
// A: OPENER. top-down drone over the snowy town: snowmen in scarves on the pavements, 3 people POOF into snowmen during the descent; lands on Grandpa-snowman at his gate, Rex sad beside him, Lili pointing
function shotA(t,r,still){base(t,HZ);townSnowmen(t,still?5:r,still);gpaSnow(t);
 rex(PX+1.3,HZ-.2,-1.9,t,{sit:1,sad:1});P(LILI,{t,x:PX+1.4,z:HZ+1.45,ry:-1.6,s:.72,aR:-2.6,zR:.2,face:'wide:open'});
 if(still)return;
 droneOpen(t,r,{dur:4.4,h:30,end:[PX+9.5,2.6,HZ+1.2],look:[PX+.8,1.5,HZ+.1]});finish3(t);grade(MODE,.45);
 townTitle(C((r-.15)/3.4),{l1:'IN THIS TOWN...',l2:'forget something = snowman ⛄',y:560})}
sh(0,(t,r)=>shotA(t,r,0));
// B: kid line. Lili hops + points, Rex barks at the snowman, camera dollies in low
sh(T('h0'),(t,r)=>{base(t,HZ);townSnowmen(t,9,1);const k=eio(C(r/4));gpaSnow(t,{wob:r>2.8&&r<3.4?1:0});
 rex(PX+1.3,HZ-.2,-2.2,t,{bark:Math.max(0,Math.sin(t*5))>.5?1:0,hop:Math.abs(Math.sin(t*10))*.05,wag:.6});
 P(LILI,{t,x:PX+1.5,z:HZ+1.5,ry:-1.3+Math.sin(t*2)*.1,s:.72,aR:-2.7,zR:.2,face:'wide:open',talk:r<4?t:0,hop:r<3.8?Math.abs(Math.sin(t*6))*.05:0});
 finish3(t,{cars:0});cam3(t,mix3([PX+9.5,2.6,HZ+1.2],[PX+6.4,1.8,HZ+1.0],k),mix3([PX+.8,1.5,HZ+.1],[PX+.8,1.3,HZ+.3],k),56,.35);grade(MODE,.45);
 popTxt([560,640],'GRANDPA ⛄',(r-1.6)/2.2,'#ffffff',52)});
// C: three days: orbit; Grandpa strolls down the path with a mug, at 16:00 POOF -> snowman, Rex lies down; chip MON/TUE/WED 16:00 🐕❌
sh(T('s1'),(t,r)=>{base(t,HZ);townSnowmen(t,9,1);const L=(T('s2')-T('s1'))/3,i=Math.min(2,Math.floor(r/L)),q=r-i*L;
 const z=HZ+2.2-Math.min(q,L*.5)*1.1;snowify(GPA9,{t,x:PX+.3,z,ry:PI,walk:q<L*.5?t:null,holdL:'mug',face:'happy:smile'},0,C((q-L*.5)/(L*.3)),{scarf:0xd62828,hat:0x2e7d4f,mus:1,sad:1,ry:-1.0});
 rex(PX+1.3,HZ-.2,-1.9,t,{sit:q>L*.8,sad:q>L*.8,walk:q<L*.8?t:null});
 const a=lerp(.5,-.2,eio(C(r/4.4))),R=9.5;cam3(t,[PX+Math.cos(a)*R,3.0,HZ+.4+Math.sin(a)*R],[PX,1.3,HZ-.4],52,.3);finish3(t,{cars:0});grade(MODE,.45);
 popTxt([540,560],['MON 16:00 🐕❌','TUE 16:00 🐕❌','WED 16:00 🐕❌'][i],(q-L*.05)/(L*.85),'#ffd23f',56);
 popTxt([560,1150],'POOF!',(q-L*.62)/(L*.36),'#ffffff',58)});
// D: voice note. Grandpa (human) on the bench, holds the phone to his mouth; WhatsApp chat: voice note 0:04 + what he said + ✅
sh(T('s2'),(t,r)=>{base(t,GBZ);townSnowmen(t,9,1);rex(GBX+.9,GBZ+.9,-1.0,t,{sit:1,wag:1});
 sitOn(GPA9,{t,x:GBX+.02,z:GBZ,ry:PI/2,hold:'phone',aR:-2.2,zR:.35,face:r>3?'happy:smile':'happy:o',talk:r<2.6?t:0,hx:.1});
 cam3(t,mix3([GBX+4.6,1.7,GBZ+3.4],[GBX+3.5,1.45,GBZ+2.5],eio(C(r/4.6))),[GBX+.3,1.1,GBZ-.6],46,.3);finish3(t,{cars:0});grade(MODE,.45);
 if(r>.5){chatPanel(C((r-.5)/.3));if(r>.8)waBubble(870,720,560,'🎤 ▶ ━━━━━━━━  0:04',1,C((r-.8)/.3),'15:02');
  if(r>1.7)waBubble(870,830,600,'"Every day at 4, remind me: walk Rex 🐕"',1,C((r-1.7)/.3),'');
  if(r>2.9)waBubble(210,990,620,'✅ Got it! Every day · 16:00 🐕',0,C((r-2.9)/.3),'15:02')}
 steps3(1,C((r-.5)/.35),{labels:LBL})});
// E: 16:00 ping at the front door: Grandpa reads it, Rex races to the door and hops
sh(T('s3'),(t,r)=>{base(t,HZ);townSnowmen(t,9,1);const k=eio(C(r/2.6));
 P(GPA9,{t,x:PX-1.6,z:HZ+.4,ry:.9,hold:'phone',aR:-1.6,zR:.2,face:r>.6?'wide:o':'happy:smile',hx:.2});
 const dx=lerp(PX+3,PX-.6,eo(C(r/1.2)));rex(dx,HZ+1.2,r<1.2?-PI/2:-2.4,t,{walk:r<1.2?t*1.4:null,hop:r>1.2?Math.abs(Math.sin(t*9))*.12:0,bark:r>1.4?1:0});
 cam3(t,mix3([PX+5.5,1.8,HZ+4.6],[PX+3.6,1.6,HZ+3.4],k),[PX-.6,1.2,HZ+.4],50,.3);finish3(t,{cars:0});grade(MODE,.45);
 notif(338,C((r-.2)/.25),'Memopai · 16:00','🐕 Walk Rex');steps3(2,C((r-.5)/.3),{y:540,labels:LBL})});
// F: tracking shot down the snowy street: Grandpa + Rex on the red lead, townsfolk wave, not one snowflake on him
sh(T('s4'),(t,r)=>{base(t,HZ+2);const z=HZ+6-r*1.3;townSnowmen(t,9,1);
 P(GPA9,{t,x:PX+.1,z,ry:PI,walk:t,face:'happy:grin',aR:-.7,zR:.1});rex(PX+.7,z-1.4,PI,t,{walk:t*1.2,wag:1});
 const h=handW(GPA9);lead3(h,[PX+.7,.95*1.25,z-1.05]);
 P(BAKER,{t,x:PX+.3,z:z-6.5,ry:0,aR:-2.6,face:'happy:grin'});
 cam3(t,[PX+4.6-r*.12,2.3,z+5.4],[PX+.3,1.2,z-1.4],50,.3);finish3(t,{cars:0});grade(MODE,.45);
 steps3(3,C(r/.3),{labels:LBL});popTxt([540,800],'NO SNOW ✅',(r-1.4)/1.5,'#ffd23f',56)});
// G: square: the last snowmen POOF back into people, banner rises, everybody cheers
sh(T('s5'),(t,r)=>{base(t,-42);capMid(1540);bannerOn(t,C((r-.6)/1.3));
 [[HUSB,-3.2,-39.5],[COWK,3.0,-39.8],[T1,-1.5,-38.6],[NEIGH,-4.4,-41.3],[GPA9,-.4,-38.2],[LILI,1.0,-37.8]].forEach(([c,x,z],i)=>{
  const back=i<3,k=back?1-C((r-.3-i*.35)/.7):0;if(back&&k>0){snowify(c,{t,x:OX+x,z,ry:x>0?-.35:.35,face:'happy:grin'},i+1,k,{scarf:[0xd62828,0x3b5bdb,0xf39c12][i],pj:i+1})}
  else P(c,{t,x:OX+x,z,ry:x>0?-.35:.35,s:c==LILI?.72:1,face:'happy:grin',hop:Math.abs(Math.sin(t*5+i))*.05,aL:i%2?-2.6:-.3,aR:i%3==0?-2.6:-.2})});
 rex(OX+2.0,-38.0,-.4,t,{hop:Math.abs(Math.sin(t*7))*.08,wag:1});
 const k=eio(C(r/3));cam3(t,mix3([OX,2.4,-30.5],[OX,3.0,-29.5],k),mix3([OX,2.6,-39],[OX,3.7,-46],k),52,.4);finish3(t,{cars:0});grade(MODE,.45)});
// H: callback. Lili hugs a REAL snowman in a front garden ('Hi Grandpa!'), Grandpa + Rex walk past behind and wave
sh(T('p1'),(t,r)=>{base(t,HZ);townSnowmen(t,9,1);snowman(0,PX-1.4,HZ+1.0,.9,t,{});
 P(LILI,{t,x:PX-.75,z:HZ+.45,ry:-.97,s:.72,aL:-1.5,aR:-1.5,zL:-.4,zR:.4,face:'happy:grin'});
 const z=HZ-2.4+r*.5;P(GPA9,{t,x:PX-1.0,z,ry:.25,walk:r<1.6||r>2.6?t:null,aR:r>1.6&&r<2.6?-2.8:-.3,face:'happy:grin'});rex(PX-.3,z+.9,0,t,{walk:t*1.2,wag:1});
 const k=eio(C(r/3));cam3(t,mix3([PX+5.6,1.7,HZ+4.8],[PX+4.4,1.5,HZ+3.8],k),[PX-.4,1.1,HZ+1.2],48,.25);finish3(t,{cars:0});grade(MODE,.45);
 popTxt([560,640],'JUST A SNOWMAN ⛄',(r-1.0)/1.9,'#ffffff',50)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: the opener at the end of the descent, clean
sh(1000,(t,r)=>{shotA(2.4,0,1);townLife(2.4,{motes:0,snow:1,birds:1,cars:0});cam3(2.4,[PX+8.5,3.6,HZ+4.0],[PX+.4,1.4,HZ-1.0],58,0);CAM.up.set(0,1,0);townFX(2.4,MODE);grade(MODE,.45)});
