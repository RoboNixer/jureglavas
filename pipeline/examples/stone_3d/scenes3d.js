// 2026-12-02 12:00 'IN THIS TOWN' #4: every time you forget something, you turn to stone for an hour. Grandpa forgets the Tuesday school run -> recurring reminder + snooze.
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800,GBX=794.0,GBZ=-11.45;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1290);return _b3t(s,o)};
function fol(t,list){list.forEach(([c,x,z0,dir,s,sp])=>{const z=z0+dir*(sp||1)*t;P(c,{t,x,z,ry:dir>0?0:PI,walk:t,s:s||1,face:'happy:smile'})})}
// grandpa on the bench (sitting, faces the road = +x)
function granSit(t,o={}){sitOn(GRAN,Object.assign({t,x:GBX+.02,z:GBZ,ry:PI/2,face:'sleepy:flat'},o))}
function headTop(c){const v=new THREE.Vector3();c.hd.getWorldPosition(v);return[v.x,v.y+.76*c.g.scale.x,v.z]}
// WhatsApp chat panel (screen space)
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,540,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}

// A: HOOK. golden afternoon, Grandpa is a STONE statue on the bench, pigeon on his cap; Mia (backpack) on the phone, pointing; low dolly arc
function shotA(t,r,still){begin3d('town');townLight(t,'gold',GBZ);const k=still?0:eio(C(r/4.2));
 granSit(t,{hx:.12,aL:-.9,aR:-.9,zL:.1,zR:-.1});stoneify(GRAN,1);const ht=headTop(GRAN);
 pig(0,ht[0],ht[1],ht[2],{t,ry:PI/2,s:1.15});pig(1,GBX+.05,1.24,GBZ-.42,{t,ry:PI/2+.6,s:1.05,peck:0});pig(2,GBX+.85,.14,GBZ+.5,{t,ry:-.4,peck:1});pig(3,GBX+1.2,.14,GBZ-.3,{t,ry:2.2,peck:1});
 P(MIA,{t,x:GBX+.9,z:GBZ-1.15,ry:1.1,s:.72,hold:'phone',aR:-1.45,zR:.15,aL:-1.55,zL:-.55,face:'wide:open',talk:still?0:(r<4?t:0),hop:still?0:(r<3.6?Math.abs(Math.sin(t*6))*.04:0)});
 fol(r,[[T2,OX+4.3,-22,1,1,.8],[T4,OX-4.0,-26,1,1,.7]]);
 cam3(t,mix3([GBX+6.2,1.2,GBZ+1.8],[GBX+5.2,1.3,GBZ+.8],k),mix3([GBX+.5,1.0,GBZ-.55],[GBX+.45,1.1,GBZ-.6],k),50,still?0:.35)}
sh(0,(t,r)=>shotA(t,r,0));

// B: 'In this town, when you forget something, you turn to stone. For an hour.' drone down to street level: statues mid-action, pigeons on their heads, people walk around them
sh(T('h1'),(t,r)=>{begin3d('town');townLight(t,'gold',-4);
 P(T1,{t,x:OX-4.2,z:-1.5,walk:.18,face:'wide:o',aL:-.6,aR:.6});stoneify(T1,1);
 P(NEIGH,{t,x:OX+4.0,z:-3.2,ry:PI,holdL:'bag',face:'sad:o',hx:-.2});stoneify(NEIGH,1);
 P(T3,{t,x:OX+3.9,z:3.0,ry:-PI/2,hold:'phone',aR:-1.4,face:'sleepy:flat'});stoneify(T3,1);
 granSit(t,{hx:.12});stoneify(GRAN,1);
 [[T1,0],[NEIGH,1],[T3,2],[GRAN,3]].forEach(([c,i])=>{const h=headTop(c);pig(i,h[0],h[1],h[2],{t,ry:i*1.3})});
 fol(r,[[T2,OX+4.6,-14,1,1,.9],[T4,OX-4.6,6,-1,1,.8],[HUSB,OX-3.6,-20,1,1,.7],[COWK,OX+4.4,8,-1,1,.9]]);
 for(let i=4;i<7;i++)pigFly(i,[OX-8+i*3,9,-20+i*2],[OX-4.2+(i-4)*.3,.14,-3+i*.4],(r-.4-(i-4)*.35)/1.4,t,{arc:.6});
 const k=eio(C(r/3.4));cam3(t,mix3([OX+1.2,13,13],[OX-1.5,1.9,3.4],k),mix3([OX,0,-8],[OX-4.1,1.25,-1.6],k),46,.35)});

// C: 'Dad does the Tuesday school run. Three Tuesdays, three statues. The pigeons named him.' orbit the bench: he feeds pigeons, checks the time... stone creeps up, pigeons land, 'Kevin'
sh(T('s1'),(t,r)=>{begin3d('town');townLight(t,'gold',GBZ);const ks=C((r-1.25)/1.1);
 granSit(t,{face:ks>0?'wide:o':'happy:smile',aR:ks>0?-1.2:-.9-Math.max(0,Math.sin(t*5))*.4,zR:-.1,aL:-.5,hx:ks>0?-.15:.2});stoneify(GRAN,ks);
 const ht=headTop(GRAN);pigFly(0,[GBX+3,5,GBZ-3],ht,(r-2.2)/1.1,t,{arc:.5});pigFly(1,[GBX+4,6,GBZ+3],[GBX+.05,1.24,GBZ-.42],(r-2.6)/1.1,t,{arc:.5});
 for(let i=2;i<6;i++)pig(i,GBX+.9+Math.sin(i*2.1)*.5,.14,GBZ+Math.cos(i*1.7)*.8,{t,ry:-PI/2+i,peck:1,flap:r>1.25&&r<1.6});
 const a=lerp(-.75,.45,eio(C(r/4.6))),R=4.6;cam3(t,[GBX+.35+Math.cos(a)*R,lerp(1.15,1.45,C(r/4.6)),GBZ+Math.sin(a)*R],[GBX+.3,1.05,GBZ],46,.3);
 popTxt(proj(GBX+.3,2.75,GBZ),'TUE 15:00 🏫',r/1.25,'#ffffff',52);popTxt(proj(GBX+.3,2.75,GBZ),'CRRRK! 🗿',(r-1.3)/1.3,'#ffd23f',62);
 popTxt(proj(GBX+.3,2.8,GBZ),'Tuesday ×3',(r-2.65)/1.1,'#ffffff',56);popTxt(proj(GBX+.3,2.9,GBZ),'“Kevin” 🐦',(r-3.7)/1.2,'#ffd23f',62)});

// D: 'So he texted Memopai...' + his line. Close on him (flesh again), phone up; WhatsApp: his message -> ✅ Got it
sh(T('s2'),(t,r)=>{begin3d('town');townLight(t,'gold',GBZ);const rv=T('s2b')-T('s2');
 granSit(t,{hold:'phone',aR:-1.6,zR:.25,face:r>rv?'happy:open':'happy:smile',talk:r>rv&&r<rv+3?t:0,hx:.25});
 pig(2,GBX+.9,.14,GBZ+.6,{t,ry:-1,peck:1});pig(3,GBX+.1,.5,GBZ+.85,{t,ry:PI/2+.3});
 cam3(t,mix3([GBX+2.4,1.45,GBZ+1.4],[GBX+1.9,1.4,GBZ+1.0],eio(C(r/6))),[GBX+.25,1.25,GBZ],44,.3);
 if(r>rv-.6){chatPanel(C((r-rv+.6)/.3));if(r>rv)waBubble(870,720,620,'Every Tuesday at 3, remind me: pick up Mia 🏫',1,C((r-rv)/.3),'14:52');
  if(r>rv+2.7)waBubble(210,900,620,'✅ Got it! Every Tuesday · 15:00 · 🏫 Pick up Mia',0,C((r-rv-2.7)/.3),'14:52')}
 steps3(1,C((r-rv+.55)/.35))});

// E: 'Tuesday, three o'clock: ping. He replied snooze... ten minutes later, ping again.' he dozes on the bench in the sun; ping -> 'snooze 😴' -> ping again, he jolts up
sh(T('s3'),(t,r)=>{begin3d('town');townLight(t,'gold',GBZ);const up=C((r-4.0)/.3);
 granSit(t,{face:r<1.4?'sleepy:flat':r<4?'sleepy:smile':'wide:open',hx:r<1.4?.35+Math.sin(t*2)*.04:.1,hold:r>1.5&&r<3.4?'phone':'',aR:r>1.5&&r<3.4?-1.5:-.5,aL:-.4,hop:up*.08});
 pig(2,GBX+.15,.5,GBZ+.8,{t,ry:-PI/2-.4,flap:r>1.3&&r<1.7});pig(3,GBX+1.0,.14,GBZ-.5,{t,ry:2,peck:1});pig(4,GBX+1.3,.14,GBZ+.4,{t,ry:-.8,peck:1});
 cam3(t,mix3([GBX+4.6,1.45,GBZ-2.1],[GBX+3.3,1.35,GBZ-1.2],eio(C(r/4.6))),[GBX+.3,1.55,GBZ],46,.3);
 notif(338,C((r-1.25)/.25)*(1-C((r-2.35)/.25)),'Memopai · Tue 15:00','🏫 Pick up Mia');
 if(r>2.4&&r<3.6)waBubble(860,640,560,'snooze 😴',1,C((r-2.4)/.25)*(1-C((r-3.35)/.25)),'15:00');
 notif(338,C((r-3.65)/.25),'Memopai · Tue 15:10','⏰ Pick up Mia (again!)');
 steps3(2,C(r/.3),{y:600,labels:['You text Memopai 💬','15:00 ping, snooze, 15:10 ping ⏰','Done ✅']})});

// F: 'So he went. Mia got picked up, and Grandpa stayed Grandpa.' tracking shot down the pavement: he walks, Mia runs to him, hug; pigeons left behind
sh(T('s4'),(t,r)=>{begin3d('town');townLight(t,'gold',-15);const zg=lerp(GBZ+.2,-16.2,eio(C(r/2.6))),zm=lerp(-21.5,-16.9,eio(C((r-.3)/2.3))),hug=C((r-2.5)/.4);
 P(GRAN,{t,x:OX-4.1,z:zg,ry:PI,walk:hug<1?t:null,face:'happy:grin',aL:hug>0?-1.3*hug:null,aR:hug>0?-1.3*hug:null});
 P(MIA,{t,x:OX-4.15,z:zm,ry:0,s:.72,walk:hug<1?t*1.4:null,wsp:12,face:'happy:grin',aL:hug>0?-2.5:null,aR:hug>0?-2.5:null,hop:hug>0?Math.abs(Math.sin(t*8))*.06:0});
 for(let i=0;i<3;i++)pig(i,GBX+.2+i*.3,.5,GBZ-.3+i*.35,{t,ry:PI/2+i*.4,angry:r>1.2});
 const zc=lerp(GBZ-1,-16.6,eio(C(r/3)));cam3(t,[OX+1.8,1.25,zc+3.0],[OX-4.1,1.15,zc-.5],50,.35);
 steps3(3,C(r/.3),{labels:['You text Memopai 💬','It pings on time ⏰','Mia picked up ✅']});popTxt(proj(OX-4.1,2.5,-16.5),'Grandpa: not stone 😎',(r-2.7)/1.2,'#ffd23f',50)});

// G: 'Now the whole town texts Memopai. No more statues.' crane over the square: statues turn back to people one by one (pop!), pigeons fly off, MEMOPAI banner rises
sh(T('s5'),(t,r)=>{begin3d('town');townLight(t,'gold',-42);bannerOn(t,C((r-.3)/1.4));
 const F=[[HUSB,-3.2,-38.5],[COWK,3.0,-38.8],[T1,-1.5,-37.2],[T3,1.6,-37.0],[NEIGH,-4.4,-40.3],[T4,4.3,-40.4],[T2,-.4,-36.5]];
 F.forEach(([c,x,z],i)=>{const g=(r-.5-i*.28)/.45;P(c,{t,x:OX+x,z,ry:(x>0?-.35:.35),face:g>0?'happy:grin':'sleepy:flat',aL:g>.3?-2.6:-.3,aR:g>.3&&i%2?-2.6:-.3,hop:g>0&&g<2?Math.abs(Math.sin(C(g/2)*PI*2))*.15:0});stoneify(c,1-C(g));
  const h=headTop(c);if(i<7&&i<PIGS.length)pigFly(i,h,[OX+x*3,9,z-12],g,t,{arc:1})});
 const k=eio(C(r/3));cam3(t,mix3([OX,1.6,-30.5],[OX,5.5,-27.8],k),mix3([OX,1.3,-39],[OX,3.4,-46],k),50,.4);
 popTxt(proj(OX-1.5,3.0,-37.2),'POP!',(r-1.0)/.8,'#ffd23f',64);popTxt(proj(OX+1.6,3.0,-37),'POP!',(r-1.4)/.8,'#ffffff',60)});

// H: 'Well... the pigeons are furious.' low push-in on the empty bench: a row of pigeons with angry brows glare at you
sh(T('p1'),(t,r)=>{begin3d('town');townLight(t,'gold',GBZ);
 for(let i=0;i<4;i++)pig(i,GBX-.02,.5,GBZ-.36+i*.24,{t,ry:PI/2+(i-1.5)*.1,s:1.45,angry:1,bob:false,flap:r>1.3&&i==1,look:Math.sin(t*.9+i)*.12});
 pig(4,GBX-.33,.98,GBZ+.05,{t,ry:PI/2,s:1.3,angry:1,bob:false});
 const k=eio(C(r/2.6));cam3(t,mix3([GBX+3.1,.98,GBZ+.1],[GBX+2.25,.86,GBZ+.02],k),mix3([GBX,.72,GBZ],[GBX,.74,GBZ],k),46,.25);
 popTxt(proj(GBX,1.45,GBZ),'😤',(r-.9)/1.6,'#ffffff',90)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: clean copy of A (no captions)
sh(1000,(t,r)=>{shotA(t,0,1);cam3(t,[GBX+6.0,.95,GBZ+1.6],[GBX+.55,1.9,GBZ-.55],52,0)});
