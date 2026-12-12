// ---------- KIT v46 string3d (2026-12-12 14:00 HALF-HALF 'STRING ON YOUR FINGER vs MEMOPAI')
// COATSTAND: a coat stand dressed up as a Christmas tree (tinsel spiral, baubles, droopy paper star, coat + scarf on the hooks) in the HOME set,
//   standing exactly where XTREE stands, so a split can swap 'coat stand' vs 'real tree' in the same spot: coatStand(on,t).
// yarnHand(c,k,t): the 'string on your finger' gag. A red string tied round the finger that grows into a ball of string (k 0..1,
//   k .05 = one string, k 1 = beach-ball-sized ball) with two dangling loose ends that swing. Attached to the right hand of any mkChar.
// NETTREE: a netted Christmas tree carried home horizontally: netTreeAt(x,y,z,ry,t).
// Cast: DADS (ginger hair + beard, navy cable jumper, light skin) + LILS (kid, long black hair, yellow star jumper, deep-brown skin).
const COATSTAND=new THREE.Group();COATSTAND.position.set(-.55,0,-2.75);COATSTAND.scale.set(1.3,1.2,1.3);HOME.add(COATSTAND);COATSTAND.visible=false;
(function(g){const wood=0x6b4a2e;const pole=new THREE.Mesh(new THREE.CylinderGeometry(.05,.06,2.3,8),ML(wood));pole.position.y=1.15;pole.castShadow=true;g.add(pole);
 for(let i=0;i<3;i++){const l=box(.5,.05,.07,wood,0,.05,0,g);l.rotation.y=i*2.09;l.position.set(Math.cos(i*2.09)*.22,.05,-Math.sin(i*2.09)*.22)}
 for(let i=0;i<4;i++){const h=box(.26,.05,.05,wood,0,2.15,0,g);h.rotation.y=i*1.57+.4;h.rotation.z=.5;h.position.set(Math.cos(i*1.57+.4)*.12,2.18,-Math.sin(i*1.57+.4)*.12)}
 // a brown coat hanging on one hook + a striped scarf
 box(.5,.95,.18,0x7a5230,.22,1.62,.06,g);box(.16,.62,.2,0x7a5230,.48,1.58,.06,g).rotation.z=-.08;box(.5,.1,.2,0x5c3d22,.22,2.08,.06,g,false);
 [0xd62828,0xffffff,0xd62828,0xffffff,0xd62828].forEach((c,i)=>box(.12,.12,.06,c,-.18,1.95-i*.12,.1,g,false));
 // tinsel spiral
 g.tinsel=[];for(let i=0;i<70;i++){const a=i*.42,y=.35+i*.024,r=.13+.02*Math.sin(i);const m=box(.07,.03,.07,MB(i%2?0xffd23f:0xf2f2f2),Math.cos(a)*r,y,Math.sin(a)*r,g,false);m.rotation.y=a;g.tinsel.push(m)}
 // baubles
 g.baub=[];[[.16,1.1,.12,0xd62828],[-.14,.8,.1,0x2f6fae],[.1,.55,-.12,0x8e44ad],[-.12,1.4,.08,0xffd23f],[.15,1.85,-.05,0x27ae60],[-.16,1.7,.1,0xe84393]].forEach(([x,y,z,c])=>{const b=new THREE.Mesh(new THREE.SphereGeometry(.08,10,8),new THREE.MeshLambertMaterial({color:c,emissive:c,emissiveIntensity:.15}));b.position.set(x,y,z);b.castShadow=true;g.add(b);g.baub.push(b)});
 // droopy paper star on top
 const st=new THREE.Group();st.position.set(0,2.42,0);g.add(st);const sh=new THREE.Shape();for(let i=0;i<10;i++){const r=i%2?.08:.2,a=i/10*Math.PI*2+Math.PI/2;i?sh.lineTo(Math.cos(a)*r,Math.sin(a)*r):sh.moveTo(Math.cos(a)*r,Math.sin(a)*r)}
 const sm=new THREE.Mesh(new THREE.ShapeGeometry(sh),new THREE.MeshLambertMaterial({color:0xf2d16b,side:THREE.DoubleSide}));st.add(sm);st.rotation.z=.55;g.star=st})(COATSTAND);
function coatStand(on,t=0){COATSTAND.visible=!!on;if(!on)return;COATSTAND.star.rotation.z=.55+Math.sin(t*1.3)*.08;COATSTAND.baub.forEach((b,i)=>b.position.x+=Math.sin(t*2+i)*.0008)}
// string ball on the right hand
const YTEX=ctex(128,128,(c)=>{c.fillStyle='#c81d25';c.fillRect(0,0,128,128);c.strokeStyle='#8f1219';c.lineWidth=3;for(let i=0;i<26;i++){c.beginPath();c.moveTo(rnd(i)*128,0);c.bezierCurveTo(rnd(i+3)*128,40,rnd(i+7)*128,90,rnd(i+11)*128,128);c.stroke()}
 c.strokeStyle='#ff5a5f';c.lineWidth=2;for(let i=0;i<18;i++){c.beginPath();c.moveTo(0,rnd(i+30)*128);c.bezierCurveTo(40,rnd(i+33)*128,90,rnd(i+37)*128,128,rnd(i+41)*128);c.stroke()}});
function yarnHand(c,k,t=0){if(!c.yarn){const g=new THREE.Group();g.position.set(0,-.78,.06);c.AR.add(g);const b=new THREE.Mesh(new THREE.SphereGeometry(1,14,10),new THREE.MeshLambertMaterial({map:YTEX}));b.castShadow=true;g.add(b);g.ball=b;
  g.ends=[0,1].map(i=>{const e=new THREE.Group();g.add(e);box(.02,.5,.02,0xc81d25,0,-.25,0,e,false);return e});c.yarn=g}
 const g=c.yarn;g.visible=k>0;if(k<=0)return;const r=.06+k*.32;g.ball.scale.set(r*1.05,r,r);g.ends.forEach((e,i)=>{e.position.set((i?.6:-.5)*r,-r*.6,.1*r);e.rotation.z=(i?-.3:.35)+Math.sin(t*3+i*2)*.25;e.rotation.x=Math.sin(t*2.3+i)*.15;e.scale.y=.5+k*.8})}
// netted tree carried home
const NETTREE=new THREE.Group();SC.add(NETTREE);NETTREE.visible=false;
(function(g){const cone=new THREE.Mesh(new THREE.ConeGeometry(.42,1.9,9),ML(0x1f7a3a));cone.rotation.z=Math.PI/2;cone.castShadow=true;g.add(cone);
 const net=new THREE.Mesh(new THREE.ConeGeometry(.44,1.92,9,6),new THREE.MeshBasicMaterial({color:0xf5f5f5,wireframe:true}));net.rotation.z=Math.PI/2;g.add(net);
 const tr=new THREE.Mesh(new THREE.CylinderGeometry(.06,.06,.4,8),ML(0x6b4a2e));tr.rotation.z=Math.PI/2;tr.position.x=-1.12;g.add(tr)})(NETTREE);
function netTreeAt(x,y,z,ry,t=0){NETTREE.visible=true;NETTREE.position.set(x,y+Math.sin(t*9)*.02,z);NETTREE.rotation.set(0,ry,Math.sin(t*4.5)*.04)}
const _b3ds=begin3d;begin3d=function(s,o){COATSTAND.visible=false;NETTREE.visible=false;return _b3ds(s,o)};
const DADS=mkChar({shirt:0x22385e,pants:0x3b3b44,hair:0xb5541c,style:'side',skin:0xf0c7a4,shoes:0x6b3a1e});addBeard(DADS,0xb5541c);
const LILS=mkChar({shirt:0xf4c430,pants:0x7b3fa0,skin:0x6b4226,shoes:0xe84393});addLong(LILS,0x15100c);
