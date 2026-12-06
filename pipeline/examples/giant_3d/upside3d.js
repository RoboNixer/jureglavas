// ===== 3D kit v16 (2026-12-03 20:00 'In this town' #7): UPSIDE-DOWN townsfolk + DUSK light + WHEELIE BINS + YOGA MATS + cast BAKA/TOMA =====
// flip(c,o)       = P(c,o) turned upside down: o.k 0..1 (0 = normal, 1 = handstand; in between = the flip itself), o.hw = hand-walk clock (hands step), legs wiggle in the air, o.calm = still legs (yoga)
// townLight(t,'dusk',fz) = purple-orange dusk sky, warm lit windows, street lamps on
// mkBin(col,par) / BINS[0..1] = wheelie bins (green, blue) with hinged lid (b.lid.rotation.x), binAt(i,x,z,ry,lid)
// MATS[0..3] = yoga mats, matAt(i,x,z,ry)
// cast BAKA (grey bun, glasses, plum cardigan), TOMA (kid, blue hoodie, spiky brown hair)
const SKYK=ctex(512,512,(c)=>{const g=c.createLinearGradient(0,0,0,512);g.addColorStop(0,'#2b2f6b');g.addColorStop(.45,'#8a4f9e');g.addColorStop(.75,'#f28a6b');g.addColorStop(1,'#ffc27a');c.fillStyle=g;c.fillRect(0,0,512,512);
 c.fillStyle='rgba(255,255,255,.8)';for(let i=0;i<26;i++)c.fillRect(rnd(i+40)*512,rnd(i+80)*200,2,2);c.fillStyle='#fff6d0';c.beginPath();c.arc(410,90,16,0,7);c.fill();c.fillStyle='#8a4f9e';c.beginPath();c.arc(402,84,14,0,7);c.fill();
 for(let i=0;i<12;i++){const w=26+rnd(i)*36,h=50+rnd(i+3)*100,x=i*44;c.fillStyle='#4a3466';c.fillRect(x,512-h,w,h);c.fillStyle='#ffd36a';if(rnd(i+9)>.4)c.fillRect(x+6,512-h+14,6,8)}});
const _tl16=townLight;townLight=function(t,mode,fz=0){if(mode!='dusk')return _tl16(t,mode,fz);_tl16(t,'night',fz);SC.background=new THREE.Color(0x7a4a8a);TSKY.material.map=SKYK;TSKY.material.needsUpdate=true;TSTARS.visible=false;
 HEMI.color.set(0xe8c8ff);HEMI.groundColor.set(0x5a4a6a);HEMI.intensity=.78;SUN.color.set(0xffa070);SUN.intensity=.62;SUN.position.set(812,7,fz+8);SUN.target.position.set(800,0,fz-1);SUN.target.updateMatrixWorld();TLAMPL.forEach(l=>l.intensity=1.1)};
function mkBin(col,par){const g=new THREE.Group();(par||SC).add(g);const dk=new THREE.Color(col).multiplyScalar(.6).getHex();box(.7,1.0,.75,col,0,.62,0,g);[-.3,.3].forEach(x=>cyl(.13,.1,0x151515,x,.13,-.35,g,10).rotation.z=Math.PI/2);box(.4,.06,.06,dk,0,1.1,-.42,g);
 const lid=new THREE.Group();lid.position.set(0,1.13,-.38);g.add(lid);box(.76,.08,.82,dk,0,0,.38,lid);g.lid=lid;
 box(.02,.22,.3,0xffffff,.36,.75,0,g,false);return g}
const BINS=[mkBin(0x2e7d32),mkBin(0x1f5fa8)];BINS.forEach(b=>{b.visible=false;PHONES.push(b)});
function binAt(i,x,z,ry=0,lid=0,tilt=0){const b=BINS[i];b.visible=true;b.position.set(x,0,z);b.rotation.set(0,ry,0);b.rotation.x=tilt;b.lid.rotation.x=-lid}
const MATS=[0x9b59b6,0x1abc9c,0xf39c12,0xe84393].map(col=>{const m=box(.75,.03,1.9,col,0,.015,0,SC);m.visible=false;PHONES.push(m);return m});
function matAt(i,x,z,ry=0){const m=MATS[i];m.visible=true;m.position.set(x,.015,z);m.rotation.y=ry}
function flip(c,o){const t=o.t||0,ph=o.ph||0,k=o.k==null?1:C(o.k),s=o.s||1;const q=Object.assign({},o);
 if(k>.5){const sw=o.hw!=null?Math.sin(o.hw*6+ph)*.32:Math.sin(t*2.2+ph)*.05;q.aL=Math.PI-sw;q.aR=Math.PI+sw;q.zL=-.1;q.zR=.1;q.walk=null}
 q.y=(o.y||0)+Math.sin(k*Math.PI/2)*2.3*s+Math.sin(k*Math.PI)*.6*s;P(c,q);c.g.rotation.z=k*Math.PI;
 if(k>.5){if(o.calm){c.LL.rotation.z=-.12;c.LR.rotation.z=.12;c.LL.rotation.x=c.LR.rotation.x=0}else{c.LL.rotation.x=Math.sin(t*4+ph)*.45;c.LR.rotation.x=-Math.sin(t*4+ph+.7)*.45;c.LL.rotation.z=-.25;c.LR.rotation.z=.25}
  if(o.hw!=null)c.g.position.y+=Math.abs(Math.sin(o.hw*6+ph))*.04}}
const BAKA=mkChar({shirt:0x8e3b6a,pants:0x3a3f55,hair:0xe2e2e2,style:'bun',glasses:1,skin:0xf0c8a8,shoes:0x5a3d24});
const TOMA=mkChar({shirt:0x2d9cdb,pants:0x2c3e50,hair:0x4a2c17,style:'spiky',skin:0xd9a67a,shoes:0xffffff,hood:1});
