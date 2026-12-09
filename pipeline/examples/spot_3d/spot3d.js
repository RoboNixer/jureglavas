// ===== 3D kit v35 (2026-12-09 20:00 'In this town' #19): forget something = a SPOTLIGHT from the sky follows you. Until you do it =====
// skySpot(i,x,z,{k,h,r,dx,dz,I,col}) searchlight i (0..5): real THREE.SpotLight + additive beam cone + bright ground disc on world (x,z); k 0..1 = on/off (beam grows/shrinks from the sky)
// skySpotOff()  all searchlights off (begin3d calls it). spotSweep(i,x,z,t,k) = searchlight that wanders over the roofs looking for someone (opener life).
// DCAR family car (group, world coords; DCAR.hl headlights, DCAR.wh wheels), carAt(x,z,ry,drive)
// SWEEP street-sweeper truck with spinning brushes + amber beacon, sweepAt(x,z,ry,t)
// cast DAD35 (ginger beard, red beanie, green parka), TINA (kid, blue coat, pony + pink tie), MUM35 (plum coat, blonde bun), HORV35 (round old neighbour, moustache, glasses, maroon cardigan)
const SKYS=[];(function(){for(let i=0;i<6;i++){const sl=new THREE.SpotLight(0xfff4d0,0,60,.2,.45,1);SC.add(sl);SC.add(sl.target);
 const bm=new THREE.Mesh(new THREE.ConeGeometry(1,1,28,1,true),new THREE.MeshBasicMaterial({color:0xfff1c8,transparent:true,opacity:.17,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide}));SC.add(bm);
 const dk=new THREE.Mesh(new THREE.CircleGeometry(1,40),new THREE.MeshBasicMaterial({color:0xfff6d8,transparent:true,opacity:.42,blending:THREE.AdditiveBlending,depthWrite:false}));dk.rotation.x=-Math.PI/2;SC.add(dk);
 const rim=new THREE.Mesh(new THREE.RingGeometry(.92,1.05,40),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.5,blending:THREE.AdditiveBlending,depthWrite:false}));rim.rotation.x=-Math.PI/2;SC.add(rim);
 SKYS.push({sl,bm,dk,rim})}})();
function skySpotOff(){SKYS.forEach(s=>{s.sl.intensity=0;s.bm.visible=false;s.dk.visible=false;s.rim.visible=false})}
function skySpot(i,x,z,o={}){const s=SKYS[i],k=o.k==null?1:C(o.k);if(k<=0){s.sl.intensity=0;s.bm.visible=s.dk.visible=s.rim.visible=false;return}
 const r=(o.r||1.25),h=o.h||18,top=new THREE.Vector3(x+(o.dx??-4),h,z+(o.dz??3)),bot=new THREE.Vector3(x,0,z);
 // k<1: the beam is pulled up into the sky (bottom end rises)
 const end=top.clone().lerp(bot,eo(k)),L=top.distanceTo(end),rr=r*(.25+.75*eo(k));
 s.sl.position.copy(top);s.sl.target.position.copy(bot);s.sl.target.updateMatrixWorld();s.sl.intensity=(o.I||4)*k;s.sl.angle=Math.atan(r*1.3/top.distanceTo(bot));if(o.col)s.sl.color.setHex(o.col);else s.sl.color.setHex(0xfff4d0);
 s.bm.visible=true;s.bm.scale.set(rr,L,rr);s.bm.position.copy(top.clone().add(end).multiplyScalar(.5));s.bm.lookAt(end);s.bm.rotateX(-Math.PI/2);s.bm.material.color.setHex(o.col||0xfff1c8);
 const g=k>.92;s.dk.visible=s.rim.visible=g;if(g){s.dk.position.set(x,.03,z);s.dk.scale.setScalar(r);s.rim.position.set(x,.035,z);s.rim.scale.setScalar(r);s.dk.material.color.setHex(o.col||0xfff6d8)}}
function spotSweep(i,x,z,t,k=1){skySpot(i,x+Math.sin(t*.9+i)*3,z+Math.cos(t*.7+i*2)*4,{k,r:1.6,h:22,dx:-6+i*3,dz:-2})}
const _b3spot=begin3d;begin3d=function(s,o){skySpotOff();return _b3spot(s,o)};
// family car
const DCAR=new THREE.Group();(function(){const g=DCAR,c=0x2f6fd6;box(2,.55,4,c,0,.55,0,g);box(1.8,.6,2.2,c,0,1.12,-.25,g);box(1.84,.44,2.24,0x9fc6e0,0,1.1,-.25,g,false);box(2.02,.12,4.02,0xd9d9d9,0,.32,0,g,false);
 DCAR.wh=[];[[.95,1.25],[-.95,1.25],[.95,-1.25],[-.95,-1.25]].forEach(([x,z])=>{const w=cyl(.36,.28,0x1b1b1b,x,.36,z,g,12);w.rotation.z=Math.PI/2;DCAR.wh.push(w)});
 DCAR.hl=[-.6,.6].map(x=>box(.4,.18,.06,0xfff6c8,x,.62,2.02,g,false));[-.6,.6].forEach(x=>box(.4,.16,.06,0xff3030,x,.62,-2.02,g,false));
 box(.5,.14,.04,0xffd23f,0,.42,2.03,g,false);SC.add(g);PHONES.push(g)})();
function carAt(x,z,ry=0,drive=0){DCAR.visible=true;DCAR.position.set(x,0,z);DCAR.rotation.y=ry;DCAR.wh.forEach(w=>w.rotation.x=drive*3)}
// street sweeper truck
const SWEEP=new THREE.Group();(function(){const g=SWEEP;box(2.1,1.6,2.0,0xf39c12,0,1.2,1.3,g);box(1.9,.7,.06,0x9fc6e0,0,1.55,2.31,g,false);box(2.2,1.9,3.0,0xe67e22,0,1.35,-1.3,g);box(2.24,.2,3.04,0xffffff,0,1.0,-1.3,g,false);
 SWEEP.br=[-.8,.8].map(x=>{const b=cyl(.42,.18,0x2d2d2d,x,.25,2.0,g,10);return b});SWEEP.bc=box(.28,.22,.28,0xffb300,0,2.42,1.4,g,false);
 SWEEP.wh=[];[[1.0,1.3],[-1.0,1.3],[1.0,-1.8],[-1.0,-1.8]].forEach(([x,z])=>{const w=cyl(.42,.3,0x1b1b1b,x,.42,z,g,12);w.rotation.z=Math.PI/2;SWEEP.wh.push(w)});SC.add(g);PHONES.push(g)})();
function sweepAt(x,z,ry,t){SWEEP.visible=true;SWEEP.position.set(x,0,z);SWEEP.rotation.y=ry;SWEEP.br.forEach((b,i)=>b.rotation.y=t*(i?12:-12));SWEEP.wh.forEach(w=>w.rotation.x=t*5);SWEEP.bc.material.color.setHex(Math.sin(t*14)>0?0xffd23f:0x7a4a00)}
// cast
const DAD35=mkChar({shirt:0x2e7d4f,pants:0x3b3b4f,hair:0xb5562a,style:'side',skin:0xf0c8a8,shoes:0x4a2d1a});addBeard(DAD35,0xb5562a);
(function(){const H=new THREE.Group();box(.6,.24,.54,0xd63031,0,.72,0,H,false);box(.62,.1,.56,0xf5f5f5,0,.6,0,H,false);box(.16,.16,.16,0xffffff,0,.92,0,H,false);DAD35.hd.add(H)})();
const TINA=mkChar({shirt:0x3a7bd5,pants:0x2c2c3c,hair:0x1a1a1a,style:'pony',tiec:0xff6fb5,skin:0x7a4a2e,shoes:0xff6fb5});
const MUM35=mkChar({shirt:0x8e2b5a,pants:0x222831,hair:0xd9c27a,style:'bun',skin:0xf6d7b4,shoes:0x2b2b2b});
const HORV35=mkChar({shirt:0x8b2d3a,pants:0x4a4a52,hair:0xcfcfcf,style:'bald',glasses:1,mus:1,belly:1,skin:0xf2c2a0,shoes:0x3a2a1a});
