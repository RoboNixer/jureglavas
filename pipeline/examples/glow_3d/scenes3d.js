// 2026-12-02 20:00 'IN THIS TOWN' #5: every time you forget something, you GLOW all night. Mum has Memopai remind her teen son (he taps Accept once) to text he's home.
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800,DX=793.12,DZ=1.9,PX=795.8;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1290);return _b3t(s,o)};
function chest(c){const v=new THREE.Vector3();c.body.getWorldPosition(v);return[v.x,v.y+1.25*(c.g.scale.x||1),v.z]}
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,540,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
const L3=['Mum texts Memopai 💬','23:00: Luka gets a ping ⏰','"Home!" No glow ✅'];
function nina(t,r,o={}){P(NINA,Object.assign({t,x:PX+1.0,z:DZ+.8,ry:.17,s:.62,aL:-2.8,zL:-.2,face:'wide:open'},o))}
function mumDoor(t,o={}){P(MUMG,Object.assign({t,x:DX+.55,z:DZ,ry:PI/2,face:'sleepy:frown',aL:-.2,aR:-.2},o))}

// A: HOOK. night street, Luka walks home GLOWING like a lamp with moths; little sister in pyjamas on the path points, Mum unimpressed in the doorway; dolly arc
function shotA(t,r,still){begin3d('town');townLight(t,'night',-1);const k=still?0:eio(C(r/4.3));
 const lz=still?-4.2:lerp(-10,-4.4,eio(C(r/4.2)));P(LUKA,{t,x:PX+.75,z:lz,ry:.05,walk:still?null:t,hold:'phone',aR:-1.35,zR:.1,face:'sleepy:smile',hy:.2});glowify(LUKA,1,0,0,t);
 mothsAround(0,9,chest(LUKA),t,{r:.85});
 nina(t,r,{talk:still?0:(r<4?t:0),hop:still?0:Math.abs(Math.sin(t*6))*.03});mumDoor(t,{face:'sleepy:flat',aL:-1.1,zL:.5,aR:-1.1,zR:-.5});
 cam3(t,mix3([PX+2.1,1.1,DZ+6.0],[PX+1.6,1.3,DZ+5.2],k),mix3([PX+.85,1.25,-2],[PX+.8,1.4,-2.4],k),50,still?0:.35)}
sh(0,(t,r)=>shotA(t,r,0));

// B: 'In this town, when you forget something, you glow. All night.' drone over the night street: glowing forgetters dotted along it, moths swarming each one
sh(T('h1'),(t,r)=>{begin3d('town');townLight(t,'night',-8);
 P(T1,{t,x:OX-4.4,z:lerp(-13,-11,r/4),walk:t,face:'sleepy:frown'});glowify(T1,1,0,0,t);
 P(NEIGH,{t,x:OX+4.0,z:-6.5,ry:PI,holdL:'bag',face:'sad:o'});glowify(NEIGH,1,1,1,t);
 P(T3,{t,x:OX+4.3,z:lerp(-20,-18,r/4),walk:t,ry:0,hold:'phone',aR:-1.4,face:'sleepy:flat'});glowify(T3,1,2,2,t);
 P(T4,{t,x:OX-4.1,z:-24,ry:.4,face:'wide:o'});glowify(T4,1,3,-1,t);
 P(LUKA,{t,x:PX+.2,z:lerp(-4,-2.5,r/4),walk:t,face:'sleepy:smile'});glowify(LUKA,1,4,-1,t);
 mothsAround(0,4,chest(T1),t,{r:.8});mothsAround(4,4,chest(NEIGH),t,{r:.8});mothsAround(8,4,chest(T3),t,{r:.8});mothsAround(12,4,chest(LUKA),t,{r:.8});
 const k=eio(C(r/3.3));cam3(t,mix3([OX+1.5,14,12],[OX-1.2,2.3,3.2],k),mix3([OX,0,-10],[OX-3.6,1.2,-5],k),46,.35)});

// C: 'My son never texts me when he gets home. Three Fridays, he glowed like a lamp. The moths adore him.' orbit Luka on the pavement: headphones, scrolling... FWOOM, he lights up, moths arrive
sh(T('s1'),(t,r)=>{begin3d('town');townLight(t,'night',-2);const g=C((r-1.0)/.5),nm=Math.round(C((r-1.2)/3)*14);
 P(LUKA,{t,x:PX+.1,z:-2,ry:.4,hold:'phone',aR:-1.4,zR:.12,face:g>0&&g<1?'wide:o':r>4?'happy:smile':'sleepy:smile',hx:.25,hop:g>0&&g<1?.06:0});glowify(LUKA,g,0,0,t);
 if(nm>0)mothsAround(0,nm,chest(LUKA),t,{r:.75+.25*C((r-3.8)/1)});
 const a=lerp(-.2,1.1,eio(C(r/5.3))),R=4.5;cam3(t,[PX+.1+Math.cos(a)*R,lerp(1.35,1.6,C(r/5)),-2+Math.sin(a)*R],[PX+.1,1.3,-2],46,.3);
 const hp=proj(PX+.1,2.75,-2);popTxt(hp,'FRI 23:40 · no text 📵',r/1.2,'#ffffff',50);popTxt(hp,'FWOOM! ✨',(r-1.1)/1.1,'#ffd23f',64);
 popTxt(hp,'Friday ×3',(r-2.3)/1.4,'#ffffff',58);popTxt(hp,'Moth fan club 🦋',(r-3.8)/1.4,'#ffd23f',56)});

// D: 'So I texted Memopai...' + her message. Mum under the porch light in her dressing gown, phone up; WhatsApp: her message -> ✅ Got it
sh(T('s2'),(t,r)=>{begin3d('town');townLight(t,'night',DZ);const rv=T('s2b')-T('s2');
 mumDoor(t,{hold:'phone',aR:-1.6,zR:.25,face:r>rv?'happy:open':'sleepy:smile',talk:r>rv&&r<rv+2.8?t:0,hx:.2});
 mothsAround(0,4,[DX+2.3,3.9,1],t,{r:.4,sp:.6});
 cam3(t,mix3([DX+4.4,1.8,DZ+2.4],[DX+3.6,1.75,DZ+1.9],eio(C(r/6))),[DX+.6,1.7,DZ],44,.3);
 if(r>rv-.6){chatPanel(C((r-rv+.6)/.3));if(r>rv)waBubble(870,720,620,"Tonight at 11, remind Luka: text Mum you're home 🏠",1,C((r-rv)/.3),'21:58');
  if(r>rv+1.9)waBubble(210,920,620,"✅ Got it! I'll remind Luka at 23:00 🏠",0,C((r-rv-1.9)/.3),'21:58')}
 steps3(1,C((r-rv+.55)/.35),{labels:L3})});

// E: 'Luka tapped Accept, once. Eleven o'clock: ping, on his phone.' Luka at the bus stop end of the street; the invite card -> Accept; walking home, 23:00 notification on HIS phone
sh(T('s3'),(t,r)=>{begin3d('town');townLight(t,'night',-14);const z=lerp(-17,-13.5,C(r/3.6));
 P(LUKA,{t,x:PX+.15,z,ry:0,walk:r>1.8?t:null,hold:'phone',aR:-1.45,zR:.12,face:r<1.8?'sleepy:smile':r>2.2?'wide:open':'sleepy:flat',hx:.2});
 P(T2,{t,x:OX+4.3,z:lerp(-6,-14,r/3.6),ry:PI,walk:t,face:'happy:smile'});
 const zc=lerp(-13.6,-10.8,eio(C(r/3.6)));cam3(t,[PX+1.6,1.5,zc+.8],[PX+.1,1.35,z],50,.35);
 const ap=C(r/1.6);if(r<1.95){UI();X.save();X.globalAlpha=C(r/.2)*(1-C((r-1.75)/.2));acceptPhone3(540,820,1.7,{p:C((r-.5)/.9),name:'Memopai',what:'🏠 Mum: text her'});X.restore()}
 notif(338,C((r-1.95)/.25),'Memopai · 23:00',"🏠 Text Mum you're home");
 steps3(2,C((r-1.9)/.3),{y:600,labels:L3})});

// F: 'He texted me home... and stayed nice and dark.' at the front door: Luka types 'Home! 🏠', Mum opens the door in her robe, thumbs up; no glow
sh(T('s4'),(t,r)=>{begin3d('town');townLight(t,'night',DZ);const wk=C(r/1.3);
 P(LUKA,{t,x:lerp(PX+.1,DX+1.45,eio(wk)),z:lerp(DZ-2.2,DZ+1.0,eio(wk)),ry:wk<1?-.6:.9,walk:wk<1?t:null,hold:'phone',aR:-1.45,zR:.12,face:r>2?'happy:grin':'sleepy:smile',hx:.2});
 const md=C((r-1.4)/.4);mumDoor(t,{x:DX+.25+md*.35,face:md>0?'happy:grin':'sleepy:flat',aR:md>0?-2.6:-.2,zR:md>0?-.3:-.2,aL:-.4});
 cam3(t,mix3([DX+5.4,1.75,DZ+4.6],[DX+4.6,1.7,DZ+3.8],eio(C(r/2.7))),[DX+.9,1.45,DZ+.1],46,.3);
 if(r>.5)waBubble(870,700,560,'Home! 🏠',1,C((r-.5)/.3)*(1-C((r-2.1)/.25)),'23:02');
 steps3(3,C(r/.3),{labels:L3});popTxt([540,1060],'Glow: 0% 😎',(r-1.6)/1.15,'#ffd23f',58)});

// G: 'Now the whole town texts Memopai. The streets went dark again.' crane over the square: glowing townsfolk switch off one by one (click!), moths drift up, MEMOPAI banner
sh(T('s5'),(t,r)=>{begin3d('town');townLight(t,'night',-42);bannerOn(t,C((r-.3)/1.4));
 const F=[[HUSB,-3.2,-38.5],[COWK,3.0,-38.8],[T1,-1.5,-37.2],[T3,1.6,-37.0],[NEIGH,-4.4,-40.3],[T4,4.3,-40.4],[T2,-.4,-36.5]];
 F.forEach(([c,x,z],i)=>{const g=(r-.5-i*.3)/.3;P(c,{t,x:OX+x,z,ry:(x>0?-.35:.35),face:g>0?'happy:grin':'sleepy:flat',hold:g>0?'':'phone',aR:g>.3?-2.6:-1.3,aL:g>.3&&i%2?-2.6:-.3,hop:g>0&&g<2?Math.abs(Math.sin(C(g/2)*PI*2))*.15:0});glowify(c,1-C(g),i,i<3?i:-1,t);
  if(i<4){const h=chest(c);const up=C(g)*4;mothsAround(i*4,4,[h[0],h[1]+up,h[2]],t,{r:.7})}});
 const k=eio(C(r/3));cam3(t,mix3([OX,1.7,-30.5],[OX,5.5,-27.8],k),mix3([OX,1.3,-39],[OX,3.4,-46],k),50,.4);
 popTxt(proj(OX-1.5,3.0,-37.2),'click',(r-1.1)/.8,'#ffffff',58);popTxt(proj(OX+1.6,3.0,-37),'click',(r-1.4)/.8,'#ffffff',58)});

// H: 'Well... the moths are heartbroken.' low angle up at a plain street lamp: a few moths circle it slowly, unimpressed
sh(T('p1'),(t,r)=>{begin3d('town');townLight(t,'night',DZ);const B=[PX-.15,3.86,1];
 mothsAround(0,7,B,t,{r:.55,sp:.35,flap:14,s:1.5});
 const k=eio(C(r/2.4));cam3(t,mix3([PX+2.6,2.4,4.6],[PX+1.9,2.8,3.6],k),mix3([PX-.3,3.5,1],[PX-.2,3.7,1],k),44,.25);
 popTxt(proj(B[0],B[1]+1.0,B[2]),'💔',(r-.8)/1.5,'#ffffff',90)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: clean copy of A (no captions)
sh(1000,(t,r)=>{shotA(t,0,1);cam3(t,[PX+1.8,.95,DZ+5.0],[PX+.85,1.75,-1.5],52,0)});
