// 2026-12-01 'IN THIS TOWN' trend reel: every time you forget something, your neck gets longer. Except mine.
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800;
// trend-style ONE-WORD captions, centred, smaller
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
function headXY(c,neck){const p=c.g.position,s=c.g.scale.y;return proj(p.x,p.y+(2.35+neck)*s,p.z)}
function boingTxt(xy,p,sz=74){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,200,880),C(y-90,330,1300));const k=spring(p*1.6);X.scale(.4+.6*k,.4+.6*k);X.rotate(-.12+Math.sin(p*20)*.05);X.globalAlpha=1-C((p-.7)/.3);txt('BOING!',0,0,sz,'#ffd23f',13,'900 ');X.restore()}
function chip(text,y,a,bg='#1faa59',fg='#fff'){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font="900 44px 'Inter Display',Inter,'Noto Color Emoji'";const w=Math.min(720,X.measureText(text).width+70);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=18;rr(540-w/2,y-40,w,80,40,bg,0);X.shadowColor='transparent';txt(text,540,y+2,44,fg,0,'900 ');X.restore()}
function C3(v,a,b){return Math.max(a,Math.min(b,v))}
function walkers(t,list){list.forEach(([c,x,z0,dir,neck,sp])=>{const z=z0+dir*(sp||1.1)*t;P(c,{t,x,z,ry:dir>0?0:PI,walk:t,neck,face:'sleepy:flat',hx:.1})})}
// ladder for the barber (static in the town)
const BENCH=new THREE.Group();TOWN.add(BENCH);BENCH.position.set(6.25,0,-4.6);box(.6,.1,1.6,0x8a5a30,0,.45,0,BENCH);[-.6,.6].forEach(z=>box(.5,.45,.1,0x2c2f36,0,.22,z,BENCH));box(.1,.5,1.6,0x8a5a30,.28,.75,0,BENCH);
const LADDER=new THREE.Group();TOWN.add(LADDER);LADDER.position.set(5.9,0,-5.0);[-.35,.35].forEach(x=>box(.08,1.9,.08,0x8a5a30,x,.95,0,LADDER));for(let i=0;i<4;i++)box(.7,.06,.08,0x8a5a30,0,.35+i*.45,0,LADDER);
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1290);LADDER.visible=false;if(typeof MEGA!=='undefined')MEGA.visible=false;return _b3t(s,o)};

// A: HOOK. night drone descends over the whole town; long-necked townsfolk stroll the pavements
sh(0,(t,r)=>{begin3d('town');townLight(t,'night',-4);
 walkers(r,[[HUSB,OX-4.2,-14,1,1.6],[WIFE,OX-4.6,-6,1,2.4,.9],[T1,OX+4.2,2,-1,1.2],[T3,OX+4.5,-10,1,2.8,.8],[BOSS,OX-4.0,4,-1,2.0],[T2,OX+4.0,-20,1,3.0],[SUS,OX-4.3,-24,1,1.4],[T4,OX+4.3,8,-1,2.2]]);
 const k=eio(C(r/3.7));cam3(t,mix3([OX+1,17,24],[OX+2.4,3.4,10.5],k),mix3([OX,0,-14],[OX,2.6,-2],k),42,.4)});

// B: 'Forgot your keys? BOING.' at a front door: he pats his pockets, his neck shoots up; she checks the date on her phone: BOING, BOING
sh(T('s1'),(t,r)=>{begin3d('town');townLight(t,'night',1);const b1=.85,b2=2.62,b3=3.08;
 const nh=nkAt(r,[[b1,1.1]],0),nw=nkAt(r,[[b2,1.0],[b3,1.1]],0);
 P(HUSB,{t,x:OX-5.7,z:2.6,ry:PI/2,neck:nh,face:r>b1?'wide:o':'sad:flat',aL:r<b1?-.3+Math.sin(t*14)*.3:-.2,aR:r<b1?-.3-Math.sin(t*14)*.3:-.2,zL:.25,zR:-.25,hx:r>b1?-.15:.15});
 P(WIFE,{t,x:OX-5.6,z:4.1,ry:PI/2-.3,neck:nw,hold:'phone',aR:-1.35,zR:.2,face:r>b2?'wide:o':'sleepy:flat',hx:r>b2?-.1:.35});
 const up=(nh+nw)/2;cam3(t,mix3([OX+.4,2.1,9.6],[OX,2.4+up*.35,9.0],eio(C(r/3.6))),[OX-5.6,2.1+up*.7,3.3],52,.5);
 boingTxt(headXY(HUSB,nh),(r-b1)/.9);boingTxt(headXY(WIFE,nw),(r-b2)/.8,64);boingTxt(headXY(WIFE,nw),(r-b3)/.8,80)});

// C: the barber, up a ladder, trims a neck three metres tall. Sign: '€5 / METRE'
sh(T('s2'),(t,r)=>{begin3d('town');townLight(t,'night',-6);LADDER.visible=true;
 P(COWK,{t,x:OX+5.9,z:-6.3,ry:-PI/2+.5,neck:2.7,face:'sleepy:smile'});
 P(BARB,{t,x:OX+5.9,y:1.72,z:-5.0,ry:PI,face:'happy:smile',aR:-2.5+Math.sin(t*18)*.15,aL:-2.2,zR:.2,zL:-.2});
 const k=eio(C(r/2.1));cam3(t,mix3([OX+.3,1.9,.8],[OX+1.0,2.5,-.4],k),mix3([OX+6.1,3.0,-6.0],[OX+6.0,3.6,-6.0],k),46,.5)});

// D: 'Everyone's neck grew. Except mine.' tracking back down the road: a short-necked me walks through two rows of necks looking down at me
sh(T('s3'),(t,r)=>{begin3d('town');townLight(t,'night',-8);const z=lerp(-11,-7.6,r/2.2);
 P(ME,{t,x:OX,z,ry:0,walk:t,face:'happy:smile',wsp:8});
 [[HUSB,-2.4,-6.5,2.2],[WIFE,-2.6,-9.0,3.0],[T1,-2.5,-11.5,1.8],[BOSS,-2.8,-13.5,2.6],[T3,2.5,-6.8,3.2],[T2,2.6,-9.4,2.4],[SUS,2.4,-11.8,1.6],[T4,2.8,-14,2.8]].forEach(([c,dx,cz,nk],i)=>P(c,{t,x:OX+dx,z:cz,ry:dx<0?PI/2-.3:-PI/2+.3,neck:nk,hx:.55,face:i%2?'wide:o':'sleepy:o'}));
 cam3(t,[OX+.3,1.5,z+6.6],[OX,2.7,z-2],46,.5);chip('Me 🙂',360,C((r-.9)/.25),'#ffffff','#1b1b1f')});

// E: 'My secret? Memopai...' she pulls out her phone; the mascot pops up: 'Memopai = your reminder friend in WhatsApp'
sh(T('s4'),(t,r)=>{begin3d('town');townLight(t,'night',-6);
 P(ME,{t,x:OX,z:-6,ry:0,hold:r>.4?'phone':null,aR:r>.4?-1.25:-.1,zR:.15,face:'happy:smile',hx:r>.4?.25:0});
 P(T3,{t,x:OX+2.1,z:-8.4,ry:-.5,neck:3.0,hx:.5,face:'wide:o'});P(T2,{t,x:OX-2.2,z:-8.8,ry:.5,neck:2.4,hx:.5,face:'sleepy:o'});
 const k=eio(C(r/3.3));cam3(t,mix3([OX+2.6,1.9,-1.4],[OX-1.8,1.8,-1.7],k),[OX,1.5,-6.3],42,.4);
 UI();const a=C((r-.9)/.3);if(a>0){X.save();X.globalAlpha=a;X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=20;rr(170,330,740,150,40,'#ffffff',0);X.shadowColor='transparent';avatar(250,405,52,4);txt('Memopai',320,375,44,'#128c7e',0,'900 ','left');txt('your reminder friend in WhatsApp',320,430,34,'#1b1b1f',0,'700 ','left');X.restore()}
 memo(800,1330,.5,{t,wave:1,hop:C((r-1.2)/.5),glow:1})});

// F: 'I text it like a friend...' the chat, big: my message -> ✅ Got it
sh(T('s5'),(t,r)=>{begin3d('town');townLight(t,'night',-6);
 P(ME,{t,x:OX,z:-6,ry:0,hold:'phone',aR:-1.25,zR:.15,face:'happy:smile',hx:.3});
 cam3(t,mix3([OX+1.4,1.85,-3.2],[OX+.9,1.95,-3.6],eio(C(r/4))),[OX,1.7,-6.2],40,.3);
 UI();X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);
 X.save();X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(190,360,700,900,56,'#ece5dd',0);X.shadowColor='transparent';rr(190,360,700,130,56,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(190,440,700,50);avatar(268,425,40,4);txt('Memopai',330,410,40,'#ffffff',0,'900 ','left');txt('online',330,452,26,'#d0f0e8',0,'600 ','left');X.restore();
 waBubble(860,560,560,'Friday at 9, remind me: Mum’s birthday 🎂',1,C((r-.3)/.3),'21:14');
 if(r>2.2)waBubble(220,800,560,'✅ Got it! Fri 09:00 · 🎂 Mum’s birthday',0,C((r-2.2)/.3),'21:14');
 chip('① You text Memopai 💬',1430,C((r-.1)/.3))});

// G: Friday morning: ping. I call Mum. No boing. (behind me, a neighbour forgets something: BOING)
sh(T('s6'),(t,r)=>{begin3d('town');townLight(t,'morning',0);const call=r>1.5;
 P(ME,{t,x:OX-4.3,z:1.2,ry:.95,hold:'phone',aR:call?-2.45:-1.2,zR:call?-1.0:.15,face:call?'happy:grin':'wide:o',talk:call&&r<2.8});
 const n1=nkAt(r,[[2.35,1.2]],1.0);P(T1,{t,x:OX-3.2,z:-4.4,ry:.4,neck:n1,face:r>2.35?'wide:o':'sleepy:flat'});P(NEIGH,{t,x:OX+4.2,z:-6,ry:-.6,neck:1.4,face:'sleepy:smile'});
 const k=eio(C(r/3));cam3(t,mix3([OX-.8,1.9,7.6],[OX-1.6,1.9,6.0],k),[OX-4.0,1.6,.4],42,.4);
 notif(338,C(r/.25)*(1-C((r-1.6)/.25)),'Memopai · Fri 09:00','⏰ Mum’s birthday 🎂 Call her!');
 chip(r<1.6?'② 09:00: ping ⏰':'③ Called Mum ✅ No boing',1430,C((r-.15)/.3));boingTxt(headXY(T1,n1),(r-2.35)/.8,56)});

// H: 'I told my neighbour. He told the baker. The baker told everyone.' tracking shot down the pavement to the bakery; the baker grabs a megaphone
sh(T('s7'),(t,r)=>{begin3d('town');townLight(t,'day',-8);const run=eio(C((r-1.2)/1.4));
 P(ME,{t,x:OX-4.4,z:-3.6,ry:PI,face:'happy:smile',aL:-1.4,zL:.4});
 P(NEIGH,{t,x:OX-4.5,z:lerp(-4.9,-11.6,run),ry:run>0&&run<1?PI:0,walk:run>0&&run<1?t*1.4:null,neck:1.4,face:run>0?'happy:open':'wide:o',hx:r<1.2?.15:0});
 const sh_=r>2.6;P(BAKER,{t,x:OX-6.1,z:-13,ry:PI/2-.4,neck:2.0,face:sh_?'happy:shout':'wide:o',aR:sh_?-1.6:-.2,zR:.1});if(sh_){pinTo(MEGA,BAKER,'R',-.75,.25);MEGA.rotation.set(0,BAKER.g.rotation.y,0)}
 P(T4,{t,x:OX+4.3,z:-15,ry:-PI/2,neck:2.2,face:sh_?'wide:o':'sleepy:flat',hx:.2});P(T2,{t,x:OX+4.0,z:-11,ry:-PI/2,neck:1.8,face:sh_?'wide:o':'sleepy:flat'});
 const k=eio(C(r/3.8));cam3(t,mix3([OX+1.8,2.3,-.2],[OX+1.6,2.7,-8.0],k),mix3([OX-4.5,2.0,-4.8],[OX-5.6,2.4,-12.0],k),58,.4);
 if(sh_){UI();X.save();X.globalAlpha=C((r-2.6)/.2);txt('📣',300,620,90,'#fff',0,'400 ');X.restore()}});

// I: 'By Sunday, the whole town was texting Memopai. And the necks came down.' town square: phones up, banner rises, necks spring back down one by one
sh(T('s8'),(t,r)=>{begin3d('town');townLight(t,'day',-40);bannerOn(t,C((r-.2)/.9));
 const F=[[ME,0,-37.5],[HUSB,-1.6,-38.6],[WIFE,1.6,-38.6],[T1,-3.1,-39.4],[T3,3.1,-39.4],[BOSS,-1.0,-40.2],[T2,1.0,-40.2],[SUS,-2.4,-40.8],[T4,2.4,-40.8],[NEIGH,0,-41],[BAKER,-4.2,-38.8],[COWK,4.2,-38.8]];
 F.forEach(([c,dx,z],i)=>{const n0=c===ME?0:1.6+((i*37)%10)/6;const p=(r-1.4-i*.13)/.9;const nk=c===ME?0:n0*(1-spring(p));P(c,{t,x:OX+dx,z,ry:0,neck:Math.max(0,nk),hold:'phone',aR:-2.65,zR:-.15,face:p>0?'happy:grin':'wide:o',hop:p>.4?Math.abs(Math.sin(t*7+i))*.12:0})});
 PHONES.forEach(()=>{});const k=eio(C(r/4));cam3(t,mix3([OX,1.8,-30.5],[OX+3.0,5.6,-27.8],k),mix3([OX,3.0,-41],[OX,2.6,-41],k),44,.4);
 if(r>2.4)sparkles(540,700,C((r-2.4)/1.2),14,320)});

// J: 'That's how Memopai saved a city. Well... except the barber.' sunny drone over the town, swoop down to the barber sitting alone outside his empty shop
sh(T('p1'),(t,r)=>{begin3d('town');townLight(t,'day',-5);
 walkers(r,[[HUSB,OX-4.2,-14,1,0],[WIFE,OX-4.6,-8,1,0,.9],[T1,OX+4.2,2,-1,0],[T3,OX+4.5,-16,1,0,.8],[T2,OX-4.0,6,-1,0],[T4,OX+4.3,10,-1,0]]);
 P(BARB,{t,x:OX+6.25,y:.5,z:-4.6,ry:-PI/2,face:r>2.4?'sad:sad':'sleepy:flat',aR:-.5,aL:-.5,zR:-.2,zL:.2,hx:.2});sitPose(BARB);
 const k=eio(C(r/2.6));cam3(t,mix3([OX,15,12],[OX+1.2,2.0,-3.2],k),mix3([OX,0,-14],[OX+6.4,1.5,-5.4],k),48,.3);
 if(r>2.6){UI();X.save();X.globalAlpha=C((r-2.6)/.3);txt('🦗',700,1050,70,'#fff',0,'400 ');X.restore()}});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: me in the middle of the long necks, low angle (clean, no chips)
sh(1000,(t,r)=>{begin3d('town');townLight(t,'night',-8);P(ME,{t,x:OX,z:-8.5,ry:0,face:'happy:smile'});
 [[HUSB,-1.8,-9.6,2.2],[WIFE,-2.4,-11.4,3.0],[T1,-1.4,-12.6,1.8],[T3,1.9,-9.8,3.2],[T2,2.5,-11.6,2.4],[T4,1.3,-13,2.8]].forEach(([c,dx,cz,nk],i)=>P(c,{t,x:OX+dx,z:cz,ry:dx<0?PI/2-.6:-PI/2+.6,neck:nk,hx:.55,face:i%2?'wide:o':'sleepy:o'}));
 cam3(t,[OX+.2,.9,-3.6],[OX,3.2,-10],50,0)});
