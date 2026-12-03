// ===== 3D kit v5 (2026-12-01 'In this town' trend): TOWN set (x=800) + long-neck townsfolk =====
// set `town`: a whole little town along one road (z from +12 to -70): 2 rows of gabled houses with lit windows, lamps, trees, parked cars,
// BARBER shop (right, z≈-4, spinning pole, '€5 / METRE' sign), BAKERY (left, z≈-14, striped awning), TOWN SQUARE (z≈-40: fountain, clock tower, MEMOPAI banner)
// townLight(t,mode:'night'|'morning'|'day',fz) = lighting + windows + sky per shot (fz = z of the action, moves the shadow box)
// lib3d P() now takes o.neck (extra neck length in units, 0 = normal): the head rides up on a stretched neck
const TOWN=new THREE.Group();TOWN.position.x=800;SC.add(TOWN);SETS.town=[TOWN,800];
const TWIN=[],TBULB=[],TLAMPL=[];let TPOLE,TBANNER,TSKY,TSTARS,TWATER,TFIRE=[];
const SKYN=skyTex(1),SKYD=ctex(512,512,(c)=>{const g=c.createLinearGradient(0,0,0,512);g.addColorStop(0,'#5fb4f0');g.addColorStop(.7,'#bfe4ff');g.addColorStop(1,'#ffe7c2');c.fillStyle=g;c.fillRect(0,0,512,512);c.fillStyle='rgba(255,255,255,.85)';[[80,120,60],[300,80,80],[420,170,50]].forEach(([x,y,r])=>{c.beginPath();c.arc(x,y,r*.6,0,7);c.arc(x+r*.6,y+8,r*.5,0,7);c.arc(x-r*.6,y+10,r*.45,0,7);c.fill()});
 for(let i=0;i<10;i++){const w=30+rnd(i)*40,h=60+rnd(i+3)*110,x=i*52;c.fillStyle='#9fb6cc';c.fillRect(x,512-h,w,h)}});
const SKYM=ctex(512,512,(c)=>{const g=c.createLinearGradient(0,0,0,512);g.addColorStop(0,'#5a78c8');g.addColorStop(.6,'#f2a6a0');g.addColorStop(1,'#ffd59a');c.fillStyle=g;c.fillRect(0,0,512,512);for(let i=0;i<10;i++){const w=30+rnd(i)*40,h=60+rnd(i+3)*110,x=i*52;c.fillStyle='#7d6f9a';c.fillRect(x,512-h,w,h)}});
(function(){const G=TOWN;
 const grass=new THREE.Mesh(new THREE.PlaneGeometry(90,160),new THREE.MeshLambertMaterial({map:ctex(128,128,(c)=>{c.fillStyle='#5f9e4f';c.fillRect(0,0,128,128);c.fillStyle='#6aab58';for(let i=0;i<40;i++)c.fillRect(rnd(i)*128,rnd(i+1)*128,6,6)},[30,50])}));grass.rotation.x=-Math.PI/2;grass.position.z=-30;grass.receiveShadow=true;G.add(grass);
 const road=new THREE.Mesh(new THREE.PlaneGeometry(6,120),ML(0x3a3f4a));road.rotation.x=-Math.PI/2;road.position.set(0,.01,-24);road.receiveShadow=true;G.add(road);
 for(let z=12;z>-34;z-=3)box(.16,.02,1.4,0xf2d16b,0,.02,z,G,false);
 const tiles=ctex(128,128,(c)=>{c.fillStyle='#c9c4b8';c.fillRect(0,0,128,128);c.strokeStyle='#aaa597';c.lineWidth=4;c.strokeRect(0,0,64,64);c.strokeRect(64,64,64,64)},[2,60]);
 [-4.2,4.2].forEach(x=>{const s=new THREE.Mesh(new THREE.BoxGeometry(2.4,.14,120),new THREE.MeshLambertMaterial({map:tiles}));s.position.set(x,.07,-24);s.receiveShadow=true;G.add(s)});
 const winTex=ctex(64,64,(c)=>{c.fillStyle='#fff';c.fillRect(0,0,64,64)});
 const hc=[0xd9a066,0x7fa6d8,0xe8c46a,0xc96a5a,0x9cc48a,0xe6e0d0,0xb08ad0,0xf0a07a,0x6fb0a8,0xd27f9e];

 let k=0;for(let z=8;z>-34;z-=7){for(const sd of[-1,1]){if((sd==1&&Math.abs(z+6)<1)||(sd==-1&&Math.abs(z+13)<1)){k++;continue}
  const g=new THREE.Group();g.position.set(sd*9.2,0,z);G.add(g);const h=3.2+rnd(k)*1.6,c=hc[k%hc.length];box(4.6,h,5,c,0,h/2,0,g);
  const roof=new THREE.Mesh(new THREE.CylinderGeometry(3.3,3.3,5.4,3),ML([0x8a3b2e,0x4a4f63,0x6b4a2e][k%3]));roof.rotation.set(-Math.PI/2,0,0);roof.scale.set(1,1,.45);roof.position.set(0,h+.74,0);roof.castShadow=true;g.add(roof);
  box(.5,1.4,.5,0x7a3b2e,1.2,h+1.6,-1,g);
  const fx=-sd*2.32;box(.08,1.7,1.0,[0x8a5a30,0xc0392b,0x2e86c1,0x27ae60][k%4],fx,.85,.9,g);box(.1,.5,1.6,0xffffff,fx-sd*.05,1.85,.9,g,false);
  for(const[wy,wz]of[[1.4,-1.2],[h-.9,-1.2],[h-.9,.9]]){const w=box(.06,.8,.9,MB(0xffe08a),fx,wy,wz,g,false);TWIN.push(w);box(.08,.95,.08,0xffffff,fx,wy,wz,g,false)}
  box(.6,.5,.12,0x3d7a3d,fx-sd*.4,.25,-2.2,g);k++}}
 // lamps
 for(let z=10;z>-36;z-=9)for(const sd of[-1,1]){const l=new THREE.Group();l.position.set(sd*5.2,0,z+(sd>0?4:0));G.add(l);box(.14,4,.14,0x2c2f36,0,2,0,l);box(1,.1,.14,0x2c2f36,-sd*.4,4,0,l);const b=box(.4,.18,.34,MB(0xfff2c0),-sd*.85,3.88,0,l,false);TBULB.push(b)}
 for(let i=0;i<4;i++){const pl=new THREE.PointLight(0xffd59a,0,9,1.6);pl.position.set(i%2?4.4:-4.4,3.6,6-i*9);G.add(pl);TLAMPL.push(pl)}
 // trees
 for(let z=11;z>-36;z-=7)for(const sd of[-1,1]){const t=new THREE.Group();t.position.set(sd*6.4,0,z-3.5);G.add(t);box(.24,1.4,.24,0x6b4a2e,0,.7,0,t);box(1.3,1.2,1.3,0x3f8f4a,0,1.9,0,t);box(.9,.8,.9,0x4fa95a,.1,2.7,.1,t)}
 // parked cars
 const car=(c,x,z,ry)=>{const g=new THREE.Group();g.position.set(x,0,z);g.rotation.y=ry;box(2,.55,4,c,0,.55,0,g);box(1.8,.55,2.1,c,0,1.1,-.2,g);box(1.84,.42,2.14,0x9fc6e0,0,1.08,-.2,g,false);[[.95,1.2],[-.95,1.2],[.95,-1.2],[-.95,-1.2]].forEach(([a,b])=>cyl(.32,.25,0x151515,a,.32,b,g,10).rotation.z=Math.PI/2);G.add(g)};
 car(0xe74c3c,2.2,2,0);car(0x3498db,2.2,-31,0);car(0xf1c40f,2.2,-20,0);car(0xffffff,-2.2,-27,Math.PI);
 // BARBER shop (right side, z≈-6, faces the road -x)
 {const g=new THREE.Group();g.position.set(9.2,0,-6);G.add(g);box(4.6,4.2,5.4,0xf4efe6,0,2.1,0,g);box(4.8,.5,5.6,0x2b3a55,0,4.4,0,g);
  box(.08,2.4,3.4,MB(0xbfe3f5),-2.32,1.5,.2,g,false);box(.1,.12,3.6,0x2b3a55,-2.34,2.75,.2,g,false);
  box(.1,1.0,4.2,label('BARBER  ✂️',512,120,'#2b3a55','#ffffff',78),-2.36,3.5,0,g,false);
  box(.06,.9,1.7,label('€5 / METRE',360,190,'#ffd23f','#151515',74),-2.38,1.8,-1.85,g,false);
  TPOLE=cyl(.16,1.6,new THREE.MeshLambertMaterial({map:ctex(64,128,(c)=>{c.fillStyle='#fff';c.fillRect(0,0,64,128);c.fillStyle='#d62828';for(let i=-2;i<8;i++){c.save();c.translate(0,i*24);c.rotate(-.5);c.fillRect(-20,0,120,9);c.restore()}c.fillStyle='#1d4e9e';for(let i=-2;i<8;i++){c.save();c.translate(0,i*24+12);c.rotate(-.5);c.fillRect(-20,0,120,6);c.restore()}})}),-2.45,2.0,2.4,g,12);
  box(.7,.9,.7,0x8a5a30,-1,.45,1.2,g)}
 // BAKERY (left side, z≈-13, faces +x)
 {const g=new THREE.Group();g.position.set(-9.2,0,-13);G.add(g);box(4.6,4,5.4,0xf6d9b8,0,2,0,g);
  box(.08,2.2,3.2,MB(0xffe9b0),2.32,1.4,.3,g,false);
  const aw=box(1.3,.12,5.2,new THREE.MeshLambertMaterial({map:ctex(256,64,(c)=>{for(let i=0;i<8;i++){c.fillStyle=i%2?'#ffffff':'#e2508a';c.fillRect(i*32,0,32,64)}})}),2.8,2.85,0,g);aw.rotation.z=-.35;
  box(.1,.9,3.8,label('BAKERY 🥐',512,120,'#8a4b2a','#fff3d6',80),2.36,3.5,0,g,false);
  for(let i=0;i<4;i++)box(.3,.2,.4,0xd4924a,2.15,.95,-.9+i*.6,g,false)}
 // TOWN SQUARE (z≈-40)
 {const sq=new THREE.Mesh(new THREE.PlaneGeometry(26,22),new THREE.MeshLambertMaterial({map:ctex(128,128,(c)=>{c.fillStyle='#d8cfbf';c.fillRect(0,0,128,128);c.strokeStyle='#bdb3a2';c.lineWidth=3;for(let i=0;i<4;i++){c.strokeRect(i*32,0,32,128);c.strokeRect(0,i*32,128,32)}},[8,7])}));sq.rotation.x=-Math.PI/2;sq.position.set(0,.03,-42);sq.receiveShadow=true;G.add(sq);
  cyl(2.2,.6,0xb8b0a0,0,.3,-42,G,16);TWATER=cyl(1.95,.1,MB(0x7fc8ff),0,.58,-42,G,16);cyl(.35,1.8,0xb8b0a0,0,1.2,-42,G,10);cyl(.9,.2,0xb8b0a0,0,2.1,-42,G,12);
  const tw=new THREE.Group();tw.position.set(0,0,-54);G.add(tw);box(4,12,4,0xc8a27a,0,6,0,tw);const r=new THREE.Mesh(new THREE.ConeGeometry(3.2,3.2,4),ML(0x8a3b2e));r.position.y=13.6;r.rotation.y=Math.PI/4;tw.add(r);clock3(tw,0,9.5,2.05,'9:00',0,2.2);
  for(const sd of[-1,1]){const h=new THREE.Group();h.position.set(sd*11,0,-44);G.add(h);box(5,6,7,sd>0?0xe3b06a:0x9fb8d8,0,3,0,h);for(let i=0;i<3;i++){const w=box(.06,1,1,MB(0xffe08a),-sd*2.52,2+i%2*2.2,-2+i*1.6,h,false);TWIN.push(w)}}
  TBANNER=new THREE.Group();TBANNER.position.set(0,0,-47.5);G.add(TBANNER);for(const sd of[-1,1])box(.18,6,.18,0x2c2f36,sd*5,3,0,TBANNER);box(7.2,1.6,.1,label('MEMOPAI ✅',768,170,'#25d366','#ffffff',110),0,5.2,0,TBANNER,false);
  for(let i=0;i<16;i++){const f=box(.25,.35,.02,MB([0xe2508a,0xffd23f,0x25d366,0x3498db][i%4]),-4.7+i*.63,4.15-Math.sin(i/15*Math.PI)*.4,0,TBANNER,false);TFIRE.push(f)}}
 // sky backdrop
 TSKY=new THREE.Mesh(new THREE.PlaneGeometry(700,220),new THREE.MeshBasicMaterial({map:SKYN,fog:false}));TSKY.position.set(0,60,-95);G.add(TSKY);
 TSTARS=new THREE.Group();G.add(TSTARS);for(let i=0;i<60;i++){const s=box(.25,.25,.02,MB(0xffffff),-90+rnd(i)*180,20+rnd(i+4)*45,-94,TSTARS,false)}
 box(4,4,.02,MB(0xfff6d8),30,50,-94,TSTARS,false);
})();
function townLight(t,mode='night',fz=0){const n=mode=='night',m=mode=='morning';
 SC.background=new THREE.Color(n?0x0e1630:m?0xf2a6a0:0xa8d8ff);TSKY.material.map=n?SKYN:m?SKYM:SKYD;TSKY.material.needsUpdate=true;TSTARS.visible=n;
 HEMI.color.set(n?0x8fa6ff:0xffffff);HEMI.groundColor.set(n?0x2a3050:0x8a9a7a);HEMI.intensity=n?.55:m?.8:.95;SUN.color.set(n?0x9fb2ff:m?0xffc890:0xfff4e0);SUN.intensity=n?.35:m?.75:.85;
 SUN.position.set(806,14,fz+10);SUN.target.position.set(800,0,fz-2);SUN.target.updateMatrixWorld();
 TWIN.forEach((w,i)=>w.material.color.setHex(n?((Math.sin(t*.7+i*1.7)>-.85)?0xffd36a:0x6a5a3a):0x9cc8e8));TBULB.forEach(b=>b.material.color.setHex(n?0xfff2c0:0xcfd6dd));TLAMPL.forEach((l,i)=>{l.intensity=n?1.6:0;l.position.z=fz+6-i*5});
 if(TPOLE)TPOLE.rotation.y=t*3;if(TWATER)TWATER.scale.set(1+Math.sin(t*3)*.02,1,1+Math.cos(t*3)*.02);TBANNER.visible=false}
function bannerOn(t,p){TBANNER.visible=p>0;TBANNER.position.y=lerp(-6.5,0,eo(C(p)));TFIRE.forEach((f,i)=>f.rotation.x=Math.sin(t*6+i)*.4)}
// spring for neck growth: 0 -> 1 with overshoot wobble
function spring(p){p=C(p);return 1-Math.exp(-6*p)*Math.cos(13*p)}
function nkAt(r,list,base){let v=base;list.forEach(([t0,d])=>{v+=d*spring((r-t0)/.9)});return v}
// cast for the town
const ME=mkChar({shirt:0x8e44ad,pants:0x2c3e50,hood:1,hair:0x1a1210,style:'bun',skin:0xc68a5e,shoes:0xffffff});
const NEIGH=mkChar({shirt:0x5f8f5a,pants:0x6b5a4a,hair:0xd0d0d0,style:'bald',glasses:1,skin:0xf2c9a0,shoes:0x5a3d24});
const BAKER=mkChar({shirt:0xffffff,pants:0x8a8f99,hair:0x6b3e1f,mus:'#6b3e1f',skin:0xe8b48a,belly:1});(function(){box(.5,.12,.48,0xffffff,0,.68,0,BAKER.hd);box(.56,.34,.52,0xffffff,0,.88,0,BAKER.hd)})();
const BARB=mkChar({shirt:0xf4f4f4,pants:0x2b3a55,hair:0x2a1a10,style:'slick',stubble:1,skin:0xb98060,tie:0x2b3a55});
const T1=mkChar({shirt:0xe67e22,pants:0x34495e,hair:0xc0392b,style:'spiky',freck:1,skin:0xf8dcc0});
const T2=mkChar({shirt:0x16a085,pants:0x2c3e50,skin:0x6e4630});addLong(T2,0x111111);
const T3=mkChar({shirt:0xf1c40f,pants:0x7f8c8d,hair:0x555555,style:'side',glasses:1,skin:0xf6d7b4});
const T4=mkChar({shirt:0xd35400,pants:0x1d2b4f,hair:0x1a1a1a,style:'pony',tiec:0xffd23f,skin:0x9a6440});
const TFOLK=[HUSB,WIFE,COWK,BOSS,SUS,T1,T2,T3,T4,NEIGH];
// split3LR(t,leftFn,rightFn,{ll,lr,grey}) LEFT/RIGHT split screen in 3D (2026-12-01): each fn(t) poses its characters and calls cam3() as for a full shot;
// the half is clipped and the camera view is offset so the shot's centre lands in the middle of that half. ll/lr = top labels ('Sticky notes 😩' / 'Memopai 😌'), grey = desaturate the left half
function split3LR(t,leftFn,rightFn,o={}){for(const sd of[-1,1]){X.save();X.setTransform(1,0,0,1,0,0);X.beginPath();X.rect(sd<0?0:540,0,540,1920);X.clip();CAM.setViewOffset(1080,1920,sd<0?270:-270,0,1080,1920);try{(sd<0?leftFn:rightFn)(t)}finally{CAM.clearViewOffset()}
  if(sd<0&&o.grey!==0){X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='saturation';X.fillStyle='rgba(128,128,128,.7)';X.fillRect(0,0,540,1920);X.globalCompositeOperation='multiply';X.fillStyle='rgba(175,188,215,.5)';X.fillRect(0,0,540,1920);X.globalCompositeOperation='source-over'}X.restore()}
 X.save();X.setTransform(1,0,0,1,0,0);X.fillStyle='#fff';X.fillRect(534,0,12,1920);X.fillStyle='rgba(0,0,0,.25)';X.fillRect(546,0,6,1920);
 const pill=(text,cx,bg)=>{X.font="900 40px 'Inter Display',Inter,'Noto Color Emoji'";let w=X.measureText(text).width+56;const k=Math.min(1,340/w);X.save();X.translate(cx,330);X.scale(k,k);X.shadowColor='rgba(0,0,0,.3)';X.shadowBlur=14;rr(-w/2,-36,w,72,36,bg,0);X.shadowColor='transparent';txt(text,0,2,40,'#fff',0,'900 ');X.restore()};
 if(o.ll)pill(o.ll,340,'#5b6472');if(o.lr)pill(o.lr,725,'#1faa59');X.restore()}
