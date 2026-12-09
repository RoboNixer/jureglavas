const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1450);return _b3t(s,o)};
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,560,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
// Accept card on Dad's phone (2D): 'Mum wants Memopai to remind you' -> Accept tapped -> Accepted
function acceptCard(a,tap){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.4)';X.fillRect(0,0,1080,1920);const y=560+(1-eo(a))*80;
 X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=34;rr(200,y,680,560,54,'#ffffff',0);X.shadowColor='transparent';avatar(540,y+105,56,4);
 txt('Memopai',540,y+205,40,'#128c7e',0,'900 ');txt('Mum wants me to remind you:',540,y+262,32,'#333',0,'600 ');txt('🚗 Every Wed · 20:00',540,y+318,38,'#111',0,'800 ');txt('Move the car',540,y+364,34,'#555',0,'600 ');
 const done=tap>.5,bx=540,by=y+460;rr(bx-200,by-46,400,92,46,done?'#e7f7ee':'#25d366',0);txt(done?'✓ Accepted':'Accept',bx,by+12,40,done?'#128c7e':'#ffffff',0,'900 ');
 if(tap>0&&tap<1){X.globalAlpha=a*(1-tap);X.strokeStyle='#25d366';X.lineWidth=8;X.beginPath();X.arc(bx+40,by,30+tap*90,0,7);X.stroke()}X.restore()}
// 2026-12-09 20:00 'IN THIS TOWN' #19: forget something = a SPOTLIGHT from the sky follows you. Dad forgets to move the car for Thursday's street sweeper -> Mum sets a weekly reminder FOR DAD (he taps Accept once) -> 20:00 ping -> car moved -> spotlight off. Callback: Mr Horvat likes his spotlight.
const LBL=['Mum texts Memopai 💬','20:00: ping! ⏰','Car moved ✅'];
function base(t,fz){window._ft=t;begin3d('town');townLight(t,'night',fz)}
function finish3(t,o={}){townLife(t,Object.assign({snow:1,birds:0,smoke:1,cars:0},o));townFX(t,'night');grade('night',.4)}
TOWN.children.forEach(ch=>{const p=ch.position;if((Math.abs(p.x-5.2)<.01&&Math.abs(p.z-5)<.01)||(Math.abs(p.x-2.2)<.01&&Math.abs(p.z-2)<.01))ch.visible=false});
const CX=OX+2.2,CZ=1.0,HX=OX+2.9;
// other forgetters walking with their own beams: [char, x, z0, dir, spot index]
const WK=[[T1,OX-1.4,-6,1,1],[NEIGH,OX+1.2,-16,-1,2],[T4,OX-3.9,-12,1,3]];
function walkers(t,off){WK.forEach(([c,x,z0,dir,si],i)=>{const z=z0+dir*((.7*t)%9);const k=off!=null?1-C((off-i*.25)/.25):1;
 P(c,{t,x,z,ry:dir>0?0:PI,walk:t+i,wsp:8,face:k>.5?'wide:o':'happy:smile',hy:k>.5?Math.sin(t*3+i)*.3:0});skySpot(si,x,z,{k,r:1.1,dx:-3+i*2.5,dz:2})})}
// A: OPENER top-down drone over the night town: searchlight beams chase three forgetters; lands low on Dad by his parked car, pinned in a beam, Tina pointing
function shotA(t,r,still){base(t,CZ);walkers(t);carAt(CX,CZ,0,0);
 const dx=OX+.6+Math.sin(t*1.6)*.25;P(DAD35,{t,x:dx,z:CZ+.4,ry:.4,face:'wide:o',aL:-.4,aR:-.4,hx:-.25,shake:.01});skySpot(0,dx,CZ+.4,{r:1.35});
 P(TINA,{t,x:OX-1.6,z:CZ+4.6,s:.72,ry:.6,face:'wide:open',aR:-2.8,aL:-.4});
 if(still)return;
 droneOpen(t,r,{dur:4.8,h:30,end:[OX+3.4,1.5,CZ+11.5],look:[OX+.4,1.3,CZ]});finish3(t);
 townTitle(C((r-.15)/4.2),{l1:'IN THIS TOWN...',l2:'forget something = a spotlight follows you 🔦',y:560})}
sh(0,(t,r)=>shotA(t,r,0));
// B: kid line: Tina runs in shouting; Dad sidesteps left, right... the beam follows him; low dolly
sh(T('h0'),(t,r)=>{base(t,CZ);walkers(t);carAt(CX,CZ,0,0);const k=eio(C(r/4.2));
 const dx=OX+.6+Math.sin(r*2.2)*1.3,dir=Math.cos(r*2.2);P(DAD35,{t,x:dx,z:CZ+.4,ry:dir>0?PI/2:-PI/2,walk:t,wsp:11,face:'wide:o',aL:-1.2,aR:-1.2});skySpot(0,dx-dir*.15,CZ+.4,{r:1.35});
 const run=C(r/1.4);P(TINA,{t,x:lerp(OX-3.4,OX-1.7,eo(run)),z:lerp(CZ+6.4,CZ+4.4,eo(run)),s:.72,ry:lerp(1.2,.6,run),walk:run<1?t:null,wsp:10,face:'wide:open',talk:r<3.8?t:0,aR:r>1.2?-2.8:null});
 cam3(t,mix3([OX-1.0,1.0,CZ+11.0],[OX-.2,1.2,CZ+9.4],k),[OX+.3,1.6,CZ],52,.3);finish3(t);
 popTxt([540,700],'DAD = SPOTLIGHT 🔦',(r-.6)/3.4,'#ffd23f',58)});
// C: why: Thursday the sweeper comes (truck rolls up honking at the parked car) / Wednesday night Dad strolls past the car / the beam SLAMS down on him
sh(T('s1'),(t,r)=>{base(t,CZ);const L=(T('s2')-T('s1'))/3,i=Math.min(2,Math.floor(r/L)),q=r-i*L;carAt(CX,CZ,0,0);
 if(i==0){const sz=lerp(-16,CZ-4.6,eo(C(q/(L*.7))));sweepAt(CX,sz,0,t);cam3(t,[OX-2.6,1.4,CZ+6.6+q*.3],[CX,1.0,CZ-2],52,.3)}
 else{const wx=lerp(OX-3.2,OX+2.6,C(q/L)),pin=i==2?C(q/(L*.35)):0;P(DAD35,{t,x:i==2?lerp(OX-.6,OX-.2,pin):wx,z:CZ+1.9,ry:i==2?.3:PI/2,walk:i==1?t:null,face:i==2?'wide:o':'happy:smile',aL:i==2?-2.6:null,aR:i==2?-2.6:null,hy:i==2?0:.5});
  if(i==2)skySpot(0,lerp(OX-.6,OX-.2,pin),CZ+1.9,{k:pin*1.05,r:1.35});
  const fx=i==2?OX-.3:wx,a=.15-r*.05;cam3(t,[fx+Math.sin(a)*7.5,1.6+(i==2?C(q/L)*1.2:0),CZ+1.9+Math.cos(a)*7.5],[fx,1.4,CZ+1.4],50,.3)}
 finish3(t);if(i==0&&q>L*.7)popTxt([540,820],'BEEP BEEP 📯',(q-L*.7)/(L*.3),'#ffffff',52);
 popTxt([540,620],['THURSDAY: SWEEPER 🧹','WEDNESDAY: FORGETS ❌','LIGHT ON 🔦'][i],(q-L*.05)/(L*.9),i==1?'#ff7b7b':'#ffd23f',58)});
// D: Mum on the doorstep (Dad in his beam by the car behind her) texts Memopai: weekly reminder FOR DAD
sh(T('s2'),(t,r)=>{base(t,CZ);carAt(CX,CZ,0,0);P(MUM35,{t,x:OX-2.4,z:CZ+3.2,ry:.5,hold:'phone',aR:-1.5,face:r>4.8?'happy:grin':'happy:smile'});
 P(DAD35,{t,x:OX+.5,z:CZ+.2,ry:.3,face:'sleepy:flat',hy:Math.sin(t)*.3});skySpot(0,OX+.5,CZ+.2,{r:1.3});
 cam3(t,mix3([OX-.4,1.8,CZ+8.6],[OX-.9,1.75,CZ+7.4],eio(C(r/3))),[OX-1.2,1.5,CZ+1.8],48,.3);finish3(t);
 if(r>.5){chatPanel(C((r-.5)/.3));
  if(r>.8)waBubble(870,720,620,'Every Wednesday at 20:00, remind Dad: move the car (sweeper on Thursday) 🚗',1,C((r-.8)/.4),'19:58');
  if(r>3.6)waBubble(210,950,640,"✅ Got it! I'll remind Dad · every Wed · 20:00 🔁",0,C((r-3.6)/.35),'19:58')}
 steps3(1,C((r-.5)/.35),{labels:LBL})});
// E: Dad's phone buzzes: Accept card -> he taps Accept, once
sh(T('s2b'),(t,r)=>{base(t,CZ);carAt(CX,CZ,0,0);P(DAD35,{t,x:OX+.5,z:CZ+.2,ry:.3,hold:'phone',aR:-1.5,face:r>1.4?'happy:grin':'wide:o'});skySpot(0,OX+.5,CZ+.2,{r:1.3});
 cam3(t,mix3([OX+1.6,1.9,CZ+5.2],[OX+1.3,1.85,CZ+4.4],eio(C(r/2.4))),[OX+.5,1.7,CZ+.2],46,.3);finish3(t);
 acceptCard(C((r-.2)/.3),C((r-1.1)/.6));steps3(1,1,{labels:LBL})});
// F: Wednesday 20:00 ping -> Dad grabs the keys, gets in, the car pulls out and drives off; the beam chases the car down the road
sh(T('s3'),(t,r)=>{base(t,CZ-4);const go=C((r-1.7)/1.8),cz=lerp(CZ,CZ-9,go*go);carAt(CX,cz,PI,go*8);
 if(r<1.7){const w=C((r-.7)/.9);P(DAD35,{t,x:lerp(OX+.4,CX-1.2,w),z:CZ+.3,ry:w>0&&w<1?PI/2:.3,walk:w>0&&w<1?t:null,hold:r<.8?'phone':null,aR:r<.8?-1.5:null,face:'happy:smile'});skySpot(0,lerp(OX+.4,CX-1.2,w),CZ+.3,{r:1.3})}
 else skySpot(0,CX,cz,{r:1.9});
 DCAR.hl.forEach(h=>h.material.color.setHex(go>0?0xffffff:0x8a8a70));
 cam3(t,mix3([OX-3.6,2.4,CZ+9.6],[OX-2.2,3.6,CZ+8.0],eio(C(r/3.4))),[CX-.4,.9,lerp(CZ,cz,.6)],52,.3);finish3(t);
 notif(338,C((r-.1)/.25)*(1-C((r-1.5)/.2)),'Memopai · 20:00','🚗 Move the car! Sweeper tomorrow');
 popTxt([540,1150],'KEYS. COAT. GO 🔑',(r-1.6)/1.7,'#ffd23f',54);steps3(2,C((r-.1)/.3),{labels:LBL})});
// G: Dad parked round the corner on the driveway: the beam is pulled back up into the sky; Tina runs in and they high-five in the dark
sh(T('s4'),(t,r)=>{base(t,-8);carAt(OX-2.2,-8,0,0);const off=C((r-.2)/.7);
 P(DAD35,{t,x:OX-.8,z:-6.6,ry:-.2,face:off>.6?'happy:grin':'wide:o',aL:off>.6?-2.8:-.3,aR:off>.6?-2.8:-.3,hop:off>.6?Math.abs(Math.sin(t*7))*.12:0});skySpot(0,OX-.8,-6.6,{k:1-off,r:1.35});
 P(TINA,{t,x:lerp(OX+1.6,OX+.3,C(r/1.2)),z:-6.1,s:.72,ry:-.9,walk:r<1.2?t:null,face:'happy:grin',aR:r>1.1?-2.8:-.3});
 cam3(t,mix3([OX+1.6,1.6,.2],[OX+1.2,1.5,-.8],eio(C(r/1.6))),[OX-.7,1.55,-7],50,.3);finish3(t);
 popTxt([540,640],'SPOTLIGHT OFF ✅',(r-.5)/1.1,'#ffd23f',58);steps3(3,C((r-.1)/.3),{labels:LBL})});
// H: drone pull-up over the dark street: the other beams switch off one by one, the sweeper rolls down the empty lane
sh(T('s5'),(t,r)=>{base(t,-6);walkers(t,r/2.6);sweepAt(CX,lerp(-22,2,r/3.7),0,t);
 const k=eio(C(r/3.4));cam3(t,mix3([OX+5,3.0,7],[OX+2.6,11,5],k),mix3([OX,1.4,-8],[OX,0,-9],k),58,.2);finish3(t)});
// I: callback: Mr Horvat (dressing gown colours) dances in HIS spotlight in front of his house, the beam goes disco; Dad + Tina watch from the dark
sh(T('p1'),(t,r)=>{base(t,CZ);const d=r>.9;const col=d?[0xff6fb5,0x6fd3ff,0xffe14d,0x8affc1][Math.floor(t*3)%4]:null;
 if(typeof BOOKDROP!='undefined')BOOKDROP.visible=false;P(HORV35,{t,x:HX,z:CZ+.2,ry:-.3+(d?Math.sin(t*5)*.5:0),face:d?'happy:grin':'happy:smile',aL:d?-2.6+Math.sin(t*8)*.5:-.3,aR:d?-2.6-Math.sin(t*8)*.5:-.3,hop:d?Math.abs(Math.sin(t*8))*.14:0,tilt:d?Math.sin(t*4)*.12:0});
 skySpot(0,HX,CZ+.2,{r:1.4,col});
 P(DAD35,{t,x:OX+.3,z:CZ+2.8,ry:.9,face:r>1.4?'sleepy:flat':'happy:smile'});P(TINA,{t,x:OX-.4,z:CZ+3.3,s:.72,ry:.8,face:'happy:grin'});
 cam3(t,mix3([OX+.6,1.6,CZ+9.4],[OX+1.2,1.5,CZ+8.0],eio(C(r/3.4))),[OX+1.6,1.4,CZ+.6],50,.25);finish3(t);
 popTxt([540,620],'HE LIKES IT 🕺',(r-1.6)/1.9,'#ffd23f',60)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: high three-quarter over the night street: Dad pinned in the beam by his car, other beams over the street, Tina pointing
sh(1000,(t,r)=>{shotA(3.1,3.5,1);townLife(3.1,{snow:1,birds:0,cars:0});cam3(3.1,[OX+1.8,3.0,CZ+8.4],[OX+.6,1.5,CZ-.4],52,0);CAM.up.set(0,1,0);townFX(3.1,'night');grade('night',.35)});
