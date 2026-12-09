// 2026-12-09 14:00 HALF-HALF #13: THE FORECAST vs MEMOPAI (3D UP/DOWN split, first FRONT-STREET split, first CAR premise in HALF-HALF).
// Same mum, same -5°C Thursday morning. Top = the car is frozen inside a giant ICE CUBE, mum hacks at it with a kitchen spatula, kid shouts;
// bottom = she texted Memopai the night before ('Tonight at nine, remind me: cover on the car'), 21:00 ping, cover on; morning: cover off, done.
// ---------- kit v31: icecar3d (on the police3d HOUSE front set at x=600): houseFrost(on) snowy lawns/hedges/roof + kerb snow, two morning skies
// (SKYDAWN cold dawn / SKYWARM warm sunrise) + streetLight(mode), FCAR family hatchback (headlights, plates, wheels), ICEB ice-cube shell grown with iceCube(k)
// (translucent block + faceted chunks + icicles), FCOVER windscreen frost cover (coverAt(k,lift)), SPAT kitchen spatula in a hand (spatOn(c)),
// ice chips flying off the screen (chips3(tt,on)), exhaust puffs; cast MUMI (plum coat, long black hair, pink bobble hat) + KAI (orange coat, backpack).
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),HX=600,CX=.4,CZ=7.6;
const PH=(c,o={})=>new THREE.MeshPhongMaterial(Object.assign({color:c,shininess:110,specular:0xffffff},o));
const FROST=new THREE.Group();HOUSE.add(FROST);
(function(){const sn=new THREE.MeshLambertMaterial({color:0xf3f7fc});
 const g=new THREE.Mesh(new THREE.PlaneGeometry(80,25),sn);g.rotation.x=-PI/2;g.position.set(0,.05,-8.6);g.receiveShadow=true;FROST.add(g);
 const roof=new THREE.Mesh(new THREE.CylinderGeometry(3.8,3.8,10.3,3),sn);roof.rotation.set(-PI/2,0,PI/2);roof.position.set(0,4.4+1.88,-7);FROST.add(roof);
 [[-12.5,3.3],[12.5,3.3]].forEach(([x,r])=>{const rf=new THREE.Mesh(new THREE.CylinderGeometry(r,r,8.7,3),sn);rf.rotation.set(-PI/2,0,PI/2);rf.position.set(x,3.8+1.63,-8);FROST.add(rf)});
 [[-2.6,-3.3],[2.6,-3.3]].forEach(([x,z])=>{box(2.3,.14,.75,0xf3f7fc,x,.86,z,FROST,false);box(1.7,.14,.65,0xf3f7fc,x+.2,1.25,z,FROST,false)});
 box(80,.08,1.5,0xe9eef5,0,.14,5.2,FROST,false);box(80,.1,.5,0xf3f7fc,0,.06,6.3,FROST,false);box(80,.1,.4,0xf3f7fc,0,.06,15.8,FROST,false);
 for(let x=-14;x<=14;x+=.45){if(Math.abs(x)<1.0)continue;box(.14,.06,.08,0xf3f7fc,x,.93,3.9,FROST,false)}
 [[-7,-1.5],[7.5,-2],[-17,2]].forEach(([x,z])=>{box(2.0,.2,2.0,0xf3f7fc,x,3.25,z,FROST,false);box(1.4,.2,1.4,0xf3f7fc,x+.15,3.9,z+.1,FROST,false)});
 // snowman in the front garden + a wreath on the door (life)
 const sm=new THREE.Group();sm.position.set(-4.6,0,-1.2);FROST.add(sm);[[.55,.5],[.4,1.25],[.28,1.8]].forEach(([r,y])=>{const b=new THREE.Mesh(new THREE.IcosahedronGeometry(r,1),new THREE.MeshLambertMaterial({color:0xf8fbff,flatShading:true}));b.position.y=y;b.castShadow=true;sm.add(b)});
 box(.06,.06,.25,0xff8c1a,0,1.82,.32,sm,false);box(.36,.08,.36,0xd62828,0,1.55,0,sm,false);
 const wr=new THREE.Mesh(new THREE.TorusGeometry(.28,.08,6,14),ML(0x1f6e3a));wr.position.set(0,1.85,-3.78);FROST.add(wr);box(.12,.12,.04,0xd62828,0,1.6,-3.74,FROST,false)})();
const SKYDAWN=new THREE.Mesh(new THREE.PlaneGeometry(140,50),new THREE.MeshBasicMaterial({map:ctex(512,256,c=>{const g=c.createLinearGradient(0,0,0,256);g.addColorStop(0,'#3d5a86');g.addColorStop(.6,'#8fa9cc');g.addColorStop(1,'#c9d6e6');c.fillStyle=g;c.fillRect(0,0,512,256);c.fillStyle='rgba(255,255,255,.25)';for(let i=0;i<9;i++){c.beginPath();c.ellipse(rnd(i)*512,40+rnd(i+3)*110,60+rnd(i+5)*60,14,0,0,7);c.fill()}c.fillStyle='#55647d';for(let i=0;i<40;i++){const w=10+rnd(i)*22,h=10+rnd(i+3)*36;c.fillRect(i*13,256-h,w,h)}})}));SKYDAWN.position.set(0,18,-25.5);HOUSE.add(SKYDAWN);
const SKYWARM=new THREE.Mesh(new THREE.PlaneGeometry(140,50),new THREE.MeshBasicMaterial({map:ctex(512,256,c=>{const g=c.createLinearGradient(0,0,0,256);g.addColorStop(0,'#6fa8e0');g.addColorStop(.55,'#ffd29a');g.addColorStop(1,'#ffb07a');c.fillStyle=g;c.fillRect(0,0,512,256);c.fillStyle='rgba(255,240,200,.9)';c.beginPath();c.arc(380,170,34,0,7);c.fill();c.fillStyle='rgba(255,240,200,.25)';c.beginPath();c.arc(380,170,70,0,7);c.fill();c.fillStyle='#c98a6a';for(let i=0;i<40;i++){const w=10+rnd(i)*22,h=10+rnd(i+3)*36;c.fillRect(i*13,256-h,w,h)}})}));SKYWARM.position.set(0,18,-25.4);HOUSE.add(SKYWARM);
// the family car (hatchback, front faces -x)
const FCAR=new THREE.Group();HOUSE.add(FCAR);FCAR.position.set(CX,0,CZ);FCAR.rotation.y=-PI/2;
(function(){const g=FCAR,col=0xd94b3d,glass=new THREE.MeshLambertMaterial({color:0x9fc8e6,transparent:true,opacity:.55});
 box(1.9,.55,3.9,col,0,.62,0,g);box(1.92,.18,3.92,0x2b2f38,0,.38,0,g,false);box(1.8,.08,2.3,col,0,1.46,-.3,g);
 [[.88,1.0],[-.88,1.0],[.88,-1.4],[-.88,-1.4]].forEach(([x,z])=>box(.08,.6,.1,col,x,1.15,z,g,false));
 const gs=box(1.76,.58,2.3,glass,0,1.16,-.3,g,false);gs.castShadow=false;
 g.wh=[[.95,1.2],[-.95,1.2],[.95,-1.2],[-.95,-1.2]].map(([a,b])=>{const w=cyl(.34,.26,0x151515,a,.34,b,g,12);w.rotation.z=PI/2;box(.27,.16,.16,0xd0d4da,a*1.03,.34,b,g,false);return w});
 g.hl=[-.6,.6].map(x=>box(.38,.18,.05,MB(0xfff6c8),x,.72,1.96,g,false));[-.62,.62].forEach(x=>box(.32,.16,.05,MB(0xff3030),x,.72,-1.96,g,false));
 box(.55,.16,.04,label('ICE·0',128,40,'#ffffff','#1b2a4a',26),0,.48,1.97,g,false);box(.55,.16,.04,label('ICE·0',128,40,'#ffffff','#1b2a4a',26),0,.48,-1.97,g,false);
 box(.06,.06,.3,0x111111,.98,1.0,.7,g,false);box(.06,.06,.3,0x111111,-.98,1.0,.7,g,false);// mirrors
})();
// ice cube shell
const ICEB=new THREE.Group();FCAR.add(ICEB);const ICEM=PH(0xcdeeff,{transparent:true,opacity:.62,shininess:180,flatShading:true});
(function(){const b=new THREE.Mesh(new THREE.BoxGeometry(2.5,2.1,4.6),ICEM);b.position.y=1.05;ICEB.add(b);
 const e=new THREE.LineSegments(new THREE.EdgesGeometry(b.geometry),new THREE.LineBasicMaterial({color:0xffffff}));e.position.y=1.05;ICEB.add(e);
 for(let i=0;i<9;i++){const m=new THREE.Mesh(new THREE.IcosahedronGeometry(.35+rnd(i)*.3,0),ICEM);m.position.set(-.9+rnd(i+2)*1.8,2.1+rnd(i+4)*.15,-2+i*.5);m.scale.y=.6;ICEB.add(m)}
 for(let i=0;i<22;i++){const L=.2+rnd(i+9)*.45,m=new THREE.Mesh(new THREE.ConeGeometry(.06,L,5),ICEM);m.rotation.x=PI;const side=i%2?1:-1;m.position.set(side*1.27,2.1-L/2,-2.2+(i>>1)*.42);ICEB.add(m)}
 // frost streaks on the faces
 const tx=ctex(256,256,x=>{x.clearRect(0,0,256,256);x.strokeStyle='rgba(255,255,255,.8)';x.lineWidth=2;for(let i=0;i<30;i++){x.beginPath();let px=rnd(i)*256,py=rnd(i+1)*256;x.moveTo(px,py);for(let k=0;k<4;k++){px+=(rnd(i*5+k)-.5)*60;py+=(rnd(i*7+k)-.5)*60;x.lineTo(px,py)}x.stroke()}});
 [[1.26,PI/2],[-1.26,-PI/2]].forEach(([x,ry])=>{const p=new THREE.Mesh(new THREE.PlaneGeometry(4.6,2.1),new THREE.MeshBasicMaterial({map:tx,transparent:true}));p.position.set(x*1.005,1.05,0);p.rotation.y=ry;ICEB.add(p)})})();
function iceCube(k){k=C(k);ICEB.visible=k>.01;ICEB.scale.set(.6+.4*k,Math.max(.01,k),.85+.15*k);ICEM.opacity=.3+.22*k}
// windscreen frost cover (silver with straps) over the screen; lift raises + tilts it off toward the driver side
const FCOVER=new THREE.Group();FCAR.add(FCOVER);
(function(){const m=new THREE.MeshPhongMaterial({color:0xb9c2cc,shininess:60,side:THREE.DoubleSide});const s=box(2.05,.03,1.25,m,0,0,0,FCOVER,false);
 [-1.03,1.03].forEach(x=>box(.03,.5,1.0,m,x,-.25,0,FCOVER,false));box(2.06,.035,.12,0x2e86de,0,.01,.45,FCOVER,false);box(2.06,.035,.12,0x2e86de,0,.01,-.45,FCOVER,false)})();
function coverAt(k,lift=0){k=C(k);FCOVER.visible=k>.01;const l=C(lift);FCOVER.position.set(-l*1.6,1.25+(1-k)*1.6+l*1.4,.75-l*.6);FCOVER.rotation.set(-.55+l*1.2,0,l*.5);FCOVER.scale.setScalar(.4+.6*k)}
// spatula
const SPAT=new THREE.Group();box(.05,.05,.42,0x222222,0,0,.1,SPAT);box(.24,.025,.3,0xff7a1a,0,0,.42,SPAT);SPAT.visible=false;
function spatOn(c,on=1){if(SPAT.parent!==c.AR)c.AR.add(SPAT);SPAT.position.set(0,-.82,.08);SPAT.rotation.x=-1.4;SPAT.visible=!!on}
// flying ice chips + exhaust puffs
const ICHIPS=[];for(let i=0;i<10;i++){const m=new THREE.Mesh(new THREE.IcosahedronGeometry(.07+rnd(i)*.06,0),new THREE.MeshLambertMaterial({color:0xeaf7ff,flatShading:true}));HOUSE.add(m);ICHIPS.push(m)}
function chips3(tt,on){ICHIPS.forEach((m,i)=>{m.visible=!!on;if(!on)return;const ph=(tt*1.7+i/10)%1,vx=-1.2-(i%3)*.5,vz=(i%2?1:-1)*(.4+(i%4)*.2);m.position.set(CX-1.7+vx*ph,1.25+3.2*ph-6*ph*ph,CZ+.6+vz*ph);m.rotation.set(tt*7+i,tt*5,0)})}
const EXPUFF=[];for(let i=0;i<5;i++){const m=new THREE.Mesh(new THREE.IcosahedronGeometry(.18,1),new THREE.MeshLambertMaterial({color:0xffffff,transparent:true,opacity:.6}));HOUSE.add(m);EXPUFF.push(m)}
function puffs3(tt,on){EXPUFF.forEach((m,i)=>{m.visible=!!on;if(!on)return;const ph=(tt*.9+i/5)%1;m.position.set(CX+2.1+ph*1.2,.45+ph*.7,CZ-.5+ph*.3);m.scale.setScalar(.5+ph*1.6);m.material.opacity=.55*(1-ph)})}
function streetLight(mode){TAPE.visible=false;SKYDAWN.visible=mode=='dawn';SKYWARM.visible=mode=='sun';HSWIN.forEach(w=>w.material.color.setHex(mode=='sun'?0xffe8b0:0xffcf7a));
 if(mode=='dawn'){SC.background=new THREE.Color(0x8fa3bf);HEMI.color.set(0xc4d4ff);HEMI.groundColor.set(0x6a7690);HEMI.intensity=.75;SUN.color.set(0xd8e6ff);SUN.intensity=.45}
 else if(mode=='sun'){SC.background=new THREE.Color(0xffd2a6);HEMI.color.set(0xfff0dc);HEMI.groundColor.set(0xb59a8a);HEMI.intensity=.95;SUN.color.set(0xffb46b);SUN.intensity=.95}
 else houseNight(0,{dusk:0});TAPE.visible=false;COPS.forEach(g=>g.visible=false);COPL.forEach(l=>l.intensity=0)}
function beanie(c,col,pom=0xffffff){box(.62,.26,.56,col,0,.74,0,c.hd);box(.64,.08,.58,0xffffff,0,.62,0,c.hd);box(.16,.16,.16,pom,0,.94,0,c.hd)}
const MUMI=mkChar({shirt:0x7b2d5b,pants:0x2d2d3a,skin:0x6b3f2a,shoes:0x3b2a20});addLong(MUMI,0x141010);beanie(MUMI,0xff7fb0);addScarf(MUMI,0xf2c94c);
const KAI=mkChar({shirt:0xff8c42,pants:0x22335a,hair:0x2a1a10,style:'spiky',skin:0xc68e63,shoes:0x2e86de});addBackpack(KAI,0x3d5af1);addScarf(KAI,0x2ecc71);
const _b3g=begin3d;begin3d=function(s,o){SPAT.visible=false;SNOWMEN.forEach(g=>g.visible=false);return _b3g(s,o)};

// ---------- 2D helpers ----------
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:80px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1560));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
function chip(text,y,a,bg='#1e2a44',fg='#fff',cx=540){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font="900 40px 'Inter Display',Inter,'Noto Color Emoji'";const w=Math.min(720,X.measureText(text).width+64);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=18;rr(cx-w/2,y-36,w,72,36,bg,0);X.shadowColor='transparent';txt(text,cx,y+2,40,fg,0,'900 ');X.restore()}
function flakes(t,y0,h,n=46){UI();X.save();X.fillStyle='rgba(255,255,255,.85)';for(let i=0;i<n;i++){const sp=40+(i*53)%60,x=((i*197.3)+Math.sin(t*.9+i)*30)%1080,y=y0+((i*131.7+t*sp)%h);const r=2+(i%4);X.globalAlpha=.4+(i%5)*.12;X.beginPath();X.arc(x,y,r,0,7);X.fill()}X.restore()}
function memoNote(cx,y,a,title,body){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.translate(cx,y+(1-eo(C(a)))*-30);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=24;rr(-230,-95,460,200,36,'#ffffff',0);X.shadowColor='transparent';
 avatar(-172,-40,34,4);txt('Memopai',-124,-54,30,'#111',0,'900 ','left');txt(title,-124,-18,22,'#6b7280',0,'600 ','left');txt(body,-200,50,30,'#111',0,'800 ','left');X.restore()}
// 2D weather-app card (the 'THIS' symbol): big -5°C, snowflake, 'Frost tonight' and nothing else
function weatherCard(cx,y,a,shrug){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.translate(cx,y+(1-eo(C(a)))*30);X.rotate(Math.sin((shrug||0)*12)*.03);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=24;
 const g=X.createLinearGradient(0,-120,0,120);g.addColorStop(0,'#2b4f8c');g.addColorStop(1,'#5b86c5');rr(-210,-120,420,240,40,g,0);X.shadowColor='transparent';
 txt('❄️',-120,-10,84,'#fff',0,'900 ');txt('−5°',70,-14,96,'#fff',0,'900 ');txt('Frost tonight',0,82,32,'#dbe8ff',0,'800 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1062);return _b3t(s,o)};
const LBL={lt:'The forecast 😩',lb:'Memopai 😌',lbY:1580,grey:0};

// ---------- the street, framed for one half. mode: 'ice' (top morning) | 'sun' (bottom morning) | 'night' ----------
// o: d, a, cy, ly, lx, ice 0..1, cover 0..1, lift 0..1, mum: 'scrape'|'pull'|'fold'|'walk'|'phone'|'lay'|'hi'|'shrug', wk, kid: 'shout'|'hop'|'hi'|0, half -1/1
function street(tt,mode,o={}){const half=o.half||(mode=='ice'?-1:1);begin3d('house',{bg:0x8fa3bf});streetLight(mode=='ice'?'dawn':mode=='sun'?'sun':'night');FROST.visible=true;
 iceCube(o.ice!=null?o.ice:(mode=='ice'?1:0));coverAt(o.cover||0,o.lift||0);FCAR.position.x=CX+(o.drive||0);FCAR.wh.forEach(w=>w.rotation.x=-(o.drive||0)*3);
 const L=mode=='night'?1:0;FCAR.hl.forEach(h=>h.material.color.setHex(o.lights?0xfffbe0:0xd8d2b0));
 const md=o.mum||(mode=='ice'?'scrape':'hi');const fx=HX+CX-2.75,fz=CZ+.9;
 if(md=='scrape'){P(MUMI,{t:tt,x:fx,z:fz,ry:.75,aR:-1.5+Math.sin(tt*11)*.45,aL:-.9,face:'wide:o',lean:.18+Math.sin(tt*11)*.05,shake:.01});spatOn(MUMI);chips3(tt,1)}
 else{chips3(tt,0);
  if(md=='pull'){const k=C(o.pk||0);P(MUMI,{t:tt,x:fx,z:fz,ry:.9,aR:-2.6*k-.6,aL:-2.4*k-.5,face:k>.6?'happy:grin':'happy:smile',hop:k>.8?Math.abs(Math.sin(tt*6))*.05:0})}
  else if(md=='fold'){P(MUMI,{t:tt,x:fx-.2,z:fz+.2,ry:.5,aR:-1.4+Math.sin(tt*4)*.25,aL:-1.4-Math.sin(tt*4)*.25,face:'happy:smile'})}
  else if(md=='walk'){const k=C(o.wk||0);P(MUMI,{t:tt,x:lerp(o.x0!=null?HX+o.x0:HX-4.6,o.x1!=null?HX+o.x1:fx-.4,k),z:fz+.3,ry:PI/2*(o.x1>o.x0||o.x1==null?1:-1),walk:k<1?tt:null,holdL:'bag',aR:o.phone?-1.5:null,face:'sleepy:flat'});MUMI.phone.visible=!!o.phone}
  else if(md=='shrug'){P(MUMI,{t:tt,x:fx-.4,z:fz+.3,ry:.4,holdL:'bag',aR:-1.0,aL:-1.0,zR:.6,zL:-.6,hz:Math.sin(tt*3)*.1,face:'sleepy:smile'})}
  else if(md=='phone'){P(MUMI,{t:tt,x:fx-.4,z:fz+.3,ry:.35,hold:'phone',aR:-1.55,aL:-.4,face:o.grin?'happy:grin':'happy:smile',hy:Math.sin(tt)*.1})}
  else if(md=='lay'){const k=C(o.lk||0);P(MUMI,{t:tt,x:fx+.1,z:fz-.1,ry:1.2,aR:-2.2+k*.9,aL:-2.2+k*.9,face:'happy:smile',walk:k<.4?tt:null})}
  else{P(MUMI,{t:tt,x:fx,z:fz,ry:.6,aR:o.hi?-2.9:-1.2+Math.sin(tt*2)*.2,aL:-.6,face:'happy:grin',hop:o.hi?Math.abs(Math.sin(tt*6))*.06:0})}}
 const kd=o.kid==null?(mode=='ice'?'shout':'hop'):o.kid;
 if(kd=='shout')P(KAI,{t:tt,x:HX+CX-4.0,z:CZ-.5,ry:.5,s:.72,aR:-1.6,zR:-.5,aL:-.3,face:'wide:open',talk:tt,hop:Math.abs(Math.sin(tt*6))*.05});
 else if(kd=='hop'||kd=='hi')P(KAI,{t:tt,x:HX+CX-3.9,z:CZ-.4,ry:.4,s:.72,aR:kd=='hi'?-2.9:-1.0+Math.sin(tt*3)*.3,aL:kd=='hi'?-2.9:-.8,face:'happy:grin',hop:Math.abs(Math.sin(tt*4.5))*.07});
 puffs3(tt,!!o.puff);
 const d=(o.d||12)*.82,a=o.a||0,lx=HX+CX-2.2+(o.lx||0),lz=CZ;cam3(tt,[lx+Math.sin(a)*d,2.6+(o.cy||0),lz+Math.cos(a)*d],[lx,1.15+(o.ly||0)+(half<0?.4:-.8),lz],50,.3);
 UI();X.save();X.globalCompositeOperation=half<0?'multiply':'soft-light';X.fillStyle=mode=='night'?'rgba(120,140,210,.25)':half<0?'rgba(150,180,225,.35)':'rgba(255,190,110,.35)';X.fillRect(0,0,1080,1920);X.restore();
 flakes(tt,half<0?0:960,960,half<0?60:30)}

// A HOOK: top = car frozen in an ice cube, mum hacking with a spatula, kid shouting; bottom = mum whips the cover off, kid hops
function shotA(t,r,still){const R=still?1.2:r,k=eio(C(R/4.2));
 split3UDd(t,tt=>street(tt,'ice',still?{d:15.5,a:.3,ly:1.75,cy:1.5,lx:.6}:{d:lerp(12.5,11,k),a:lerp(-.2,.05,k)}),tt=>street(tt,'sun',{mum:'pull',pk:still?0:(r-1.0)/.8,cover:1,lift:still?0:(r-1.0)/.8,d:lerp(12.5,11,k),a:lerp(.2,-.05,k)}),LBL);
 chip('🧊 −5°C · THU 07:50',885,still?0:C((r-.3)/.3),'#1e3a5f','#fff',540);if(still)return;
 popTxt([700,560],'ICE CUBE?!',(r-1.4)/2.2,'#cdeeff',58)}
sh(0,(t,r)=>shotA(t,r,0));
// B 'Same frosty morning. Only one mum texted Memopai...' both cameras crane up + orbit
sh(T('h1'),(t,r)=>{const dur=T('s1')-T('h1'),k=eio(C(r/dur));
 split3UDd(t,tt=>street(tt,'ice',{d:lerp(11,13,k),a:lerp(.05,-.45,k),cy:lerp(0,2.2,k)}),tt=>street(tt,'sun',{mum:'fold',kid:'hi',puff:1,d:lerp(11,13,k),a:lerp(-.05,.45,k),cy:lerp(0,2.2,k)}),LBL);
 chip('🚗 Same car. Same frost.',885,C((r-.6)/.3),'#1e2a44','#fff',540)});
// C 'Last night the forecast said minus five. It didn't say: cover the car.' both halves: WED night, she walks home with shopping, the weather card
sh(T('s1'),(t,r)=>{const dur=T('s2')-T('s1'),k=eio(C(r/dur));
 split3UDd(t,tt=>street(tt,'night',{half:-1,ice:0,kid:0,mum:r<1.6?'walk':'shrug',wk:r/1.6,phone:r<1.6,d:lerp(11,10,k),a:lerp(-.3,.05,k)}),
  tt=>street(tt,'night',{half:1,ice:0,kid:0,mum:r<1.6?'walk':'phone',wk:r/1.6,phone:1,d:lerp(11,9.6,k),a:lerp(.3,.1,k)}),LBL);
 chip('WED 20:55 🌙',885,1,'#1e2a44','#fff',540);
 weatherCard(540,560,C((r-.4)/.3),r>1.8?r:0);popTxt([720,700],'"Later" 👋',(r-1.9)/1.4,'#ffffff',52)});
// D 'So she texted: Tonight at nine, remind me: cover on the car.' top: night falls, ice starts; bottom: the message + ✅
sh(T('s2'),(t,r)=>{const dur=T('s3')-T('s2');
 split3UDd(t,tt=>street(tt,'night',{half:-1,ice:C(r/dur)*.45,kid:0,mum:'walk',wk:0,x0:20,x1:20,d:lerp(10,9,C(r/dur)),a:.15}),
  tt=>street(tt,'night',{half:1,ice:0,kid:0,mum:'phone',grin:r>2.4,d:lerp(9.6,8.4,C(r/dur)),a:.25,lx:-.3,ly:-.1}),LBL);
 chip(r<1.7?'🥶 Night 1 hour':'🧊 Night 3 hours',885,1,'#1e3a5f','#fff',540);
 steps3(1,C((r-.2)/.35),{y:1112});UI();
 waBubble(890,1330,600,"Tonight at 21:00 remind me: cover on the car ❄️",1,C((r-.4)/.3),'20:56');
 chip('✅ Got it! Today · 21:00',1566,C((r-2.3)/.3),'#ffffff','#111',540)});
// E 'Nine o'clock, ping. Cover on, in her slippers. Two minutes.' top: ice fully grows by 03:00; bottom: ping + she lays the cover
sh(T('s3'),(t,r)=>{const dur=T('p1')-T('s3');
 split3UDd(t,tt=>street(tt,'night',{half:-1,ice:.45+C(r/dur)*.55,kid:0,mum:'walk',wk:0,x0:20,x1:20,d:lerp(9.5,10.5,C(r/dur)),a:lerp(.2,-.25,C(r/dur)),cy:.6}),
  tt=>street(tt,'night',{half:1,ice:0,kid:0,mum:r<1.2?'phone':'lay',lk:(r-1.2)/1.2,cover:C((r-1.4)/.9),d:lerp(9.5,8.6,C(r/dur)),a:-.15}),LBL);
 chip(r<1.6?'🧊 03:00 · −5°C':'🧊🧊 06:00 · −5°C',885,1,'#1e3a5f','#fff',540);
 memoNote(540,1400,C((r-.15)/.3)*(1-C((r-1.4)/.3)),'Wed · 21:00','❄️ Cover on the car');
 steps3(r<1.5?2:3,1,{y:1112,labels:['You text Memopai 💬','It pings at 21:00 ⏰','Cover on ✅']})});
// F 'Same frost. Only one mum's scraping with a spatula.' warm half takes over: cover off, high five, engine puffs, car rolls out
sh(T('p1'),(t,r)=>{const dy=lerp(960,0,eio(C((r-.4)/1.0)));if(dy<500)capLow();const hi=r>1.5;
 split3UDd(t,tt=>street(tt,'ice',{d:10.5}),tt=>street(tt,'sun',{mum:'hi',hi,kid:hi?'hi':'hop',cover:1,lift:1.2,puff:1,lights:1,d:lerp(10,8.6,eio(C(r/3))),a:lerp(-.3,.2,eio(C(r/3))),ly:dy<10?.95:0}),Object.assign({dy},LBL));
 sparkles(540,820,C((r-1.5)/1.2),14,340);chip('Cover off. Off to school. 😌',460,C((r-1.6)/.35),'#1faa59')});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
sh(1000,(t,r)=>shotA(t,1.2,1));
sh(2000,(t,r)=>{street(t,'ice',{half:1,d:11})});
sh(2100,(t,r)=>{street(t,'sun',{half:1,d:11,cover:1,lift:1.2})});
