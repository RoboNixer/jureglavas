// 2026-12-04 19:00 LIFE WITH vs WITHOUT: the fuel light. Without: 'tomorrow' every night -> Friday, pushing the car to school. Take two: Monday-night text to Memopai -> Tue 7:30 ping -> 2 minutes at the pump -> Friday drive past the neighbour pushing his.
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800,LANE=799.1;
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,540,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
const LBL=['You text Memopai 💬','It pings at 7:30 ⏰','Full tank ✅'];
function base(t,mode,fz){begin3d('town');townLight(t,mode,fz);snowGround(1);petrolLight(t,mode!='day')}
function fin(t,mode,o={}){townLife(t,Object.assign({snow:1,motes:0,birds:1,cars:0},o));townFX(t,mode);grade(mode,.5)}
// pushers behind a car at zc (car faces +z)
function pushers(t,zc,o={}){const z=zc-2.45,sw=o.still?0:t;
 P(DAD9,{t,x:LANE-.45,z,ry:0,walk:o.still?null:sw*.55,wsp:6,lean:.42,aL:-1.25,aR:-1.25,zL:.12,zR:-.12,face:o.dface||'wide:flat',hx:-.25,shake:.004});
 P(LEO9,{t,x:LANE+.5,z:z+.15,ry:o.kry||0,s:.72,walk:o.still?null:sw*.6,wsp:7,lean:o.klean??.35,aL:-1.3,aR:o.kaR??-1.3,zL:.12,zR:-.12,face:o.kface||'wide:open',talk:o.talk?t:0,hy:o.khy||0,hx:-.15})}
// A: Friday 7:52, snowy morning street: Dad + Leo push the orange car toward school; camera 3/4 front, tracking back as they come
function shotA(t,r,still){const q=still?1.2:r,zc=-15+q*.42;base(t,'morning',zc);
 famCar(FAMCAR,LANE,zc,0,t,{roll:zc,fuel:1});pushers(t,zc,{still,talk:!still&&r<3.3,khy:!still&&r>.3&&r<3.2?-.5:0,kry:!still&&r>.3&&r<3.2?-.3:0});
 const k=eio(C(q/4));if(!still)cam3(t,[LANE+6.4-k*.9,3.6-k*.4,zc+3.4-k*.8],[LANE-.1,1.05,zc-1.5],46,.4)}
sh(0,(t,r)=>{shotA(t,r,0);fin(t,'morning');label3('FRI 7:52 · school at 8 😬',C((r-.15)/.25))});
// B: the week: night, the car parks outside the house, Dad gets out, shrugs, walks in. MON..THU, fuel gauge on E blinking
const HX=802.3,HZ=-10;
sh(T('h1'),(t,r)=>{base(t,'night',HZ);const D=T('r1')-T('h1'),L=D/4,i=Math.min(3,Math.floor(r/L)),q=(r-i*L)/L;
 famCar(FAMCAR,HX,HZ,0,t,{lights:q<.25?1:0,fuel:1});
 const wk=C((q-.15)/.75);const sx=lerp(HX+1.2,806.5,wk),sz=lerp(HZ+.2,HZ+1.6,wk);
 P(DAD9,{t,x:sx,z:sz,ry:wk>0?PI/2-.3:PI/2,walk:wk>0&&wk<1?t:null,face:q>.15&&q<.5?'sleepy:smile':'sleepy:flat',aL:q>.15&&q<.45?-.6:null,aR:q>.15&&q<.45?-.6:null,zL:q>.15&&q<.45?-.7:null,zR:q>.15&&q<.45?.7:null,hy:q>.15&&q<.45?-.6:0});
 const k=eio(C(r/D));cam3(t,[HX-4.6+k*.8,2.1,HZ+6.4-k*1.4],[HX+1.6,1.2,HZ+.2],46,.3);fin(t,'night',{birds:0});
 fuelGauge(540,720,.9,{t,lvl:.04-i*.008,day:['MON','TUE','WED','THU'][i]});popTxt(proj(sx,2.7,sz),'"Tomorrow."',(q-.18)/.6,'#ffd23f',58)});
// C: rewind (shot A played backwards + VHS)
sh(T('r1'),(t,r)=>{const tt=Math.max(.05,T('r1')-.05-r*1.9);shotA(tt,tt,0);fin(tt,'morning');UI();
 X.save();X.globalAlpha=.18;for(let y=0;y<1920;y+=6){X.fillStyle=y%12?'#000':'#fff';X.fillRect(0,y,1080,2)}X.restore();
 const jy=(t*900)%1920;X.fillStyle='rgba(255,255,255,.25)';X.fillRect(0,jy,1080,26);
 txt('◀◀ REWIND',540,470,70,'#ffffff',12,'900 ');txt('MONDAY',540,560,48,'#ffd23f',10,'900 ')});
// D: Monday night, take two: Dad leans on the parked car, texts Memopai
sh(T('s1'),(t,r)=>{base(t,'dusk',HZ);famCar(FAMCAR,HX,HZ,0,t,{fuel:1});
 P(DAD9,{t,x:HX+1.25,z:HZ+.9,ry:-.95,hold:'phone',aR:-1.35,zR:-.25,lean:-.05,face:r>3.2?'happy:smile':'sleepy:flat',hx:.14,hy:.2});
 const k=eio(C(r/4.4));cam3(t,mix3([HX-3.4,2.0,HZ+5.4],[HX-2.3,1.75,HZ+4.0],k),[HX+1.5,1.3,HZ+.7],44,.3);fin(t,'dusk',{birds:0});
 if(r>.7){chatPanel(C((r-.7)/.3));if(r>1.0)waBubble(870,720,620,'Tomorrow at 7:30, remind me: petrol before school ⛽',1,C((r-1.0)/.3),'21:14');
  if(r>2.9)waBubble(210,930,620,'✅ Got it! Tue · 7:30 ⛽',0,C((r-2.9)/.3),'21:14')}
 steps3(1,C((r-.4)/.35),{labels:LBL})});
// E: Tuesday 7:30, morning: Dad + Leo come out of the house toward the car, ping
sh(T('s2'),(t,r)=>{base(t,'morning',HZ);famCar(FAMCAR,HX,HZ,0,t,{fuel:1});const w=C(r/1.6),up=C((r-.35)/.25);
 P(DAD9,{t,x:lerp(806.6,804.4,w),z:HZ+1.2,ry:-PI/2+.4,walk:t,hold:up>0?'phone':null,aR:up>0?-1.5:null,face:up>0?'wide:open':'happy:smile'});
 P(LEO9,{t,x:lerp(807.4,805.3,w),z:HZ+2.0,ry:-PI/2+.5,s:.72,walk:t,face:'happy:smile'});
 const k=eio(C(r/1.6));cam3(t,mix3([HX-2.6,1.9,HZ+6.6],[HX-2.0,1.7,HZ+5.6],k),[HX+2.6,1.3,HZ+1.2],46,.3);fin(t,'morning');
 notif(338,C((r-.3)/.25),'Memopai · Tue 7:30','⛽ Petrol before school');steps3(2,C(r/.3),{y:620,labels:LBL})});
// F: two minutes at the pump: Dad fills up, litres count, Leo waves from the back seat; orbit
sh(T('s3'),(t,r)=>{const PZ=PS.z-2.2;base(t,'morning',PS.z);const cx=OX+PS.x-1.95;famCar(FAMCAR,cx,PZ,0,t,{});
 kidIn(LEO9,FAMCAR,t,{wave:1,side:.45,p:{face:'happy:grin',ry:PI/2}});
 P(DAD9,{t,x:cx+1.25,z:PZ-.9,ry:-PI/2,aR:-1.1,zR:.05,face:'happy:smile',hy:Math.sin(t*1.5)*.2});pumpHose(DAD9,1,PZ);pumpCount(C(r/2.3)*38);
 const a=lerp(-.55,.05,eio(C(r/2.4))),R=6;cam3(t,[cx+.6+Math.sin(a)*R,2.4,PZ+Math.cos(a)*R],[cx+.7,1.1,PZ-.2],46,.3);fin(t,'morning',{birds:0});
 steps3(3,C(r/.3),{labels:LBL})});
// G: Friday: same street as frame 1; the orange car drives past toward school, Leo waves out of the window; behind, the neighbour pushes his grey car
sh(T('p1'),(t,r)=>{const zc=-11+r*1.8;base(t,'morning',zc);pumpHose(DAD9,0);famCar(FAMCAR,LANE,zc,0,t,{roll:zc});
 kidIn(DAD9,FAMCAR,t,{side:-.42,fz:.25,s:.66,y:.3,p:{face:'happy:smile',aL:-1.2,aR:-1.2}});
 kidIn(LEO9,FAMCAR,t,{wave:1,side:.42,p:{face:'happy:grin',ry:-.4}});
 const nz=-15.5+r*.3;famCar(NCAR,LANE+2.0,nz,0,t,{roll:nz});P(HUSB,{t,x:LANE+2.2,z:nz-2.45,ry:0,walk:t*.55,wsp:6,lean:.42,aL:-1.25,aR:-1.25,face:'wide:flat',hx:-.25,shake:.004});
 const k=eio(C(r/4));cam3(t,[LANE-4.6+k*.5,2.8-k*.2,.8],[LANE+.9,1.0,lerp(-10,-7.5,k)],48,.35);fin(t,'morning');
 popTxt([540,520],'FRIDAY 7:44 😌',(r-.2)/3.4,'#ffffff',58)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: frame-1 framing, still
sh(1000,(t,r)=>{shotA(2,1.2,1);const zc=-15+1.2*.42;cam3(2,[LANE+5.8,3.4,zc+3.0],[LANE-.1,1.05,zc-1.5],46,0);fin(2,'morning')});
// label-free stills for the grid post (2000+)
sh(2000,(t,r)=>{const q=r;if(q<1){shotA(2,1.4,1);const zc=-15+1.4*.42;cam3(2,[LANE+4.2,2.9,zc+2.1],[LANE-.1,1.05,zc-1.5],46,0);fin(2,'morning');return}
 if(q<2){base(2,'night',HZ);famCar(FAMCAR,HX,HZ,0,2,{fuel:1});P(DAD9,{t:2,x:HX+1.25,z:HZ+.9,ry:.5,hold:'phone',aR:-1.55,zR:.15,face:'happy:smile',hx:.14,hy:-.2});cam3(2,[HX+3.9,1.75,HZ+3.7],[HX+1.0,1.25,HZ+.6],44,0);fin(2,'dusk',{birds:0});return}
 if(q<3){const PZ=PS.z-2.2,cx=OX+PS.x-1.95;base(2,'morning',PS.z);famCar(FAMCAR,cx,PZ,0,2,{});kidIn(LEO9,FAMCAR,2,{wave:1,side:.45,p:{face:'happy:grin',ry:PI/2}});
  P(DAD9,{t:2,x:cx+1.25,z:PZ-.9,ry:-PI/2,aR:-1.1,face:'happy:smile'});pumpHose(DAD9,1,PZ);pumpCount(38);cam3(2,[cx+.6+Math.sin(-.3)*6,2.4,PZ+Math.cos(-.3)*6],[cx+.7,1.1,PZ-.2],46,0);fin(2,'morning',{birds:0});return}
 const zc=-1;base(2,'morning',zc);famCar(FAMCAR,LANE,zc,0,2,{});kidIn(DAD9,FAMCAR,2,{side:-.42,fz:.25,s:.66,y:.3,p:{face:'happy:smile',aL:-1.2,aR:-1.2}});
 kidIn(LEO9,FAMCAR,2,{wave:1,side:.42,p:{face:'happy:grin',ry:-.4}});const nz=-8;famCar(NCAR,LANE+2.0,nz,0,2,{});P(HUSB,{t:2,x:LANE+2.2,z:nz-2.45,ry:0,lean:.42,aL:-1.25,aR:-1.25,face:'wide:flat',hx:-.25});
 cam3(2,[LANE-4.4,2.6,2.5],[LANE+.9,1.0,-4.5],48,0);fin(2,'morning')});
