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
// A: HOOK. bright noon: Dad floats 3 m above the SHOP sign, flailing; Zoe on the pavement points up; low angle, slow push + tilt up
function shotA(t,r,still){begin3d('town');townLight(t,'day',SZ);const k=still?0:eio(C(r/4.2));
 floaty(DAD5,{t,x:SX+1.7,z:SZ+.4,ry:PI/2-.3,h:3.1,face:'wide:open',talk:0});
 P(ZOE,{t,x:PX+.9,z:SZ+2.6,ry:.9,s:.72,aR:-2.9,zR:.2,aL:-.4,hx:.12,face:'wide:open',talk:still?0:(r<3.9?t:0),hop:still?0:(r<3.6?Math.abs(Math.sin(t*6))*.04:0)});
 pig(0,SX+1.9,5.5+Math.sin(t*2)*.2,SZ-.6,{t,ry:-1,fly:1,s:1.1});pig(1,SX+1.2,5.0,SZ+1.2,{t,ry:2,fly:1,s:1.1});
 fol(r,[[T2,OX+4.3,-28,1,1,.8],[T4,OX-4.3,-30,1,1,.7]]);
 cam3(t,mix3([SX+6.4,.7,SZ+6.2],[SX+5.6,.9,SZ+5.0],k),mix3([SX+1.3,2.9,SZ+.3],[SX+1.5,3.4,SZ+.2],k),50,still?0:.35)}
sh(0,(t,r)=>shotA(t,r,0));

// B: 'In this town, when you forget something, you float. For an hour.' drone down the main street: townsfolk bob at different heights, others walk below
sh(T('h1'),(t,r)=>{begin3d('town');townLight(t,'day',-8);
 floaty(T1,{t,x:OX-4.0,z:-3,h:2.4,ph:1,face:'wide:o'});floaty(NEIGH,{t,x:OX+3.8,z:-6,h:4.2,ph:2,holdL:'bag',face:'sad:o',ry:-.8});
 floaty(T3,{t,x:OX+4.2,z:1.5,h:1.5,ph:3,face:'sleepy:flat',hold:'phone',aR:-1.4,calm:1,ry:-PI/2});floaty(BAKER,{t,x:OX-3.6,z:-12,h:3.3,ph:4,face:'wide:open',ry:.6});
 floaty(COWK,{t,x:OX+1.0,z:-15,h:5.2,ph:5,face:'happy:o',ry:PI});
 fol(r,[[T2,OX+4.6,-14,1,1,.9],[T4,OX-4.6,6,-1,1,.8],[HUSB,OX-3.6,-20,1,1,.7],[BARB,OX+4.4,8,-1,1,.9]]);
 const k=eio(C(r/3.3));cam3(t,mix3([OX+1.5,14,12],[OX-.8,2.2,5.5],k),mix3([OX,0,-8],[OX-.5,2.6,-4],k),48,.35);
 popTxt(proj(OX-4,4.8,-3),'FORGOT 🔑',(r-1.6)/1.4,'#ffffff',48)});

// C: 'Dad forgets the milk every day. Monday, Tuesday, Wednesday... up he goes.' orbit at the shop: 3 loops, he strolls past the door, FWIP up
sh(T('s1'),(t,r)=>{begin3d('town');townLight(t,'day',SZ);const L=(T('s2')-T('s1'))/3.15,i=Math.min(2,Math.floor(r/L)),q=r-i*L;
 const z=lerp(SZ+3.5,SZ-1.5,C(q/(L*.7))),up=spring(C((q-L*.55)/(L*.45)));
 floaty(DAD5,{t,x:PX,z,ry:up>.05?1.1:PI,walk:up<.05?t:null,h:up*2.6,face:up>.05?'wide:open':'happy:smile',ph:i,calm:up<.05,aL:up<.05?null:undefined,aR:up<.05?null:undefined});
 if(i>0)pig(2,SX+2,4.5+Math.sin(t*2)*.3,SZ-1,{t,ry:1,fly:1});
 const a=lerp(.15,.75,eio(C(r/4.4))),R=6.5;cam3(t,[PX+Math.cos(a)*R,1.4+up*.9,z+Math.sin(a)*R],[PX-.2,1.5+up*2.0,z],50,.3);
 popTxt(proj(PX,3.2+up*2.6,z),['MON 🥛❌','TUE 🥛❌','WED 🥛❌'][i],(q-L*.3)/(L*.7),'#ffd23f',58)});

// D: 'So he texted Memopai...' + his line. back on the ground in front of the shop, phone up; WhatsApp: his message -> ✅
sh(T('s2'),(t,r)=>{begin3d('town');townLight(t,'day',SZ);const rv=T('s2b')-T('s2');
 P(DAD5,{t,x:PX+.2,z:SZ+1.2,ry:PI/2+.5,hold:'phone',aR:-1.6,zR:.25,face:r>rv?'happy:open':'happy:smile',talk:r>rv&&r<rv+3.2?t:0});
 fol(r,[[T2,OX-4.6,-30,1,1,.8]]);
 cam3(t,mix3([PX+3.0,1.7,SZ+3.6],[PX+2.2,1.65,SZ+2.8],eio(C(r/6.5))),[PX+.1,1.5,SZ+1],44,.3);
 if(r>rv-.6){chatPanel(C((r-rv+.6)/.3));if(r>rv)waBubble(870,720,620,'Today at 5, remind me: buy milk on the way home 🥛',1,C((r-rv)/.3),'09:12');
  if(r>rv+2.6)waBubble(210,900,620,'✅ Got it! Today · 17:00 · 🥛 Buy milk',0,C((r-rv-2.6)/.3),'09:12')}
 steps3(1,C((r-rv+.55)/.35))});

// E: 'Five o'clock: ping. Right outside the shop.' tracking shot: walking home down the pavement, ping, he stops dead at the shop door
sh(T('s3'),(t,r)=>{begin3d('town');townLight(t,'day',SZ);const stop=C((r-1.0)/.3),z=lerp(SZ+7,SZ-.2,eo(C(r/1.3)));
 P(DAD5,{t,x:PX,z,ry:stop>.5?1.2:PI,walk:stop<1?t:null,hold:stop>0?'phone':'',aR:stop>0?-1.5:null,face:stop>0?'wide:open':'sleepy:flat',hop:stop>0&&stop<1?.06:0});
 cam3(t,[PX+2.6,1.5,z+3.2],[PX-.2,1.5,z-.6],48,.3);
 notif(338,C((r-.95)/.25),'Memopai · 17:00','🥛 Buy milk on the way home');
 steps3(2,C(r/.3),{y:600,labels:['You text Memopai 💬','17:00: ping ⏰','Done ✅']})});

// F: 'He bought the milk, and his feet stayed on the ground.' he walks out with the milk, Zoe runs in, hug; camera low on his FEET then tilts up
sh(T('s4'),(t,r)=>{begin3d('town');townLight(t,'day',SZ);const hug=C((r-1.6)/.4),zd=lerp(SZ+.9,SZ+2.2,eio(C(r/1.6)));
 P(DAD5,{t,x:PX-.2,z:zd,ry:0,walk:hug<1?t:null,face:'happy:grin',aL:hug>0?-1.3*hug:null,aR:-1.0});pinTo(MILK3,DAD5,'R');
 P(ZOE,{t,x:PX+.1,z:lerp(SZ+6,zd+.75,eio(C((r-.2)/1.5))),ry:PI,s:.72,walk:hug<1?t*1.4:null,wsp:12,face:'happy:grin',aL:hug>0?-2.5:null,aR:hug>0?-2.5:null,hop:hug>0?Math.abs(Math.sin(t*8))*.06:0});
 const k=eio(C(r/2.4));cam3(t,mix3([PX+3.6,.45,SZ+6.0],[PX+4.3,1.5,SZ+7.6],k),mix3([PX,.6,SZ+1.6],[PX,1.25,SZ+1.8],k),46,.3);
 steps3(3,C(r/.3),{labels:['You text Memopai 💬','It pings on time ⏰','Milk bought ✅']});popTxt(proj(PX,.25,zd),'FEET: ON THE GROUND ✅',(r-.3)/1.6,'#ffd23f',46)});

// G: 'Now the whole town texts Memopai. Nobody floats.' town square: floating people drift down one by one and land, MEMOPAI banner rises
sh(T('s5'),(t,r)=>{begin3d('town');townLight(t,'day',-42);bannerOn(t,C((r-.3)/1.4));
 const F=[[HUSB,-3.2,-38.5],[COWK,3.0,-38.8],[T1,-1.5,-37.2],[T3,1.6,-37.0],[NEIGH,-4.4,-40.3],[T4,4.3,-40.4],[T2,-.4,-36.5]];
 F.forEach(([c,x,z],i)=>{const g=C((r-.4-i*.25)/.7);floaty(c,{t,x:OX+x,z,ry:(x>0?-.35:.35),h:(1-eo(g))*(2.2+i%3*1.1),ph:i,face:g>=1?'happy:grin':'wide:o',calm:g>=1,hop:g>=1?Math.abs(Math.sin(t*6+i))*.06:0,aL:g>=1?-2.6:undefined,aR:g>=1&&i%2?-2.6:undefined})});
 const k=eio(C(r/3));cam3(t,mix3([OX,2.4,-30.5],[OX,4.5,-28.4],k),mix3([OX,3.0,-39],[OX,3.2,-46],k),50,.4);
 popTxt(proj(OX-1.5,3.0,-37.2),'THUD 👣',(r-1.1)/.9,'#ffd23f',58)});

// H: 'Well... except Grandpa. He forgets on purpose. He likes the view.' above the rooftops: Grandpa floats cross-legged with a cup of tea, pigeons around, smug
sh(T('p1'),(t,r)=>{begin3d('town');townLight(t,'day',-13);
 floaty(GRAN,{t,x:OX-1.5,z:-13,h:7.2,sit:1,calm:1,hold:'mug',aL:-1.2,zL:.2,aR:-.3,face:r>2.2?'happy:grin':'sleepy:smile',ry:.5});
 pig(0,OX-.7,8.6+Math.sin(t*3)*.15,-12.4,{t,ry:-1.2,fly:1});pig(1,OX-2.5,8.1,-13.8,{t,ry:2,fly:1});pig(3,OX-.9,7.0+Math.sin(t*2.5)*.1,-13.6,{t,ry:-2.4,fly:1});
 const k=eio(C(r/4.6));cam3(t,mix3([OX+4.2,7.0,-6.8],[OX+1.6,8.1,-9.6],k),mix3([OX-1.5,8.0,-13],[OX-1.5,8.2,-13],k),46,.25);
 popTxt(proj(OX-1.5,9.9,-13),'Grandpa: by choice 😌',(r-2.3)/2.2,'#ffffff',50)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: clean copy of A (no captions)
sh(1000,(t,r)=>{shotA(t,0,1);cam3(t,[SX+9.4,2.2,SZ+8.6],[SX+1.4,4.3,SZ+.4],50,0)});
