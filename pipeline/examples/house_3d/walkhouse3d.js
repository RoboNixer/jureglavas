// ===== 3D kit v26 (2026-12-07 12:00 'In this town' #14): forget something = your HOUSE gets legs and follows you until you do it =====
// mkWalkHouse({col,roof,door,w,h,d,leg,eyes})  low-poly house on two legs: window EYES (pupils + brows) and a door MOUTH, chimney; hidden by begin3d
// walkHouse(H,{x,z,ry,t,walk,wsp,sit:0..1,mood:'sad'|'happy'|'wide',look:[x,y],s,hop,smoke})  waddle-walk (legs swing, body rocks + bobs), sit = legs fold + body drops onto the plot
// KENNEL = a small walking dog kennel (same rig), XTREE + xtreeAt(c,t,o) = a Christmas tree carried upright at a character's side
// WHOUSES = [OURS, H1, H2, H3]  (OURS = yellow + red roof)
function mkWalkHouse(o={}){const W=o.w||2.4,Hh=o.h||2.0,D=o.d||2.2,L=o.leg||1.0;const g=new THREE.Group();SC.add(g);
 const b=new THREE.Group();g.add(b);b.position.y=L;
 box(W,Hh,D,o.col||0xf2b33d,0,Hh/2,0,b);box(W+.06,.12,D+.06,0xffffff,0,.06,0,b,false);
 const roof=new THREE.Mesh(new THREE.CylinderGeometry(W*.72,W*.72,D+.4,3),ML(o.roof||0xc0392b));roof.rotation.set(-Math.PI/2,0,0);roof.scale.set(1,1,.42);roof.position.set(0,Hh+W*.3,0);roof.castShadow=true;b.add(roof);
 if(o.chim!==0)box(W*.16,W*.42,W*.16,0x7a3b2e,W*.27,Hh+W*.45,-D*.15,b);
 const f=D/2+.02,eyes=[],pup=[],brow=[];
 if(o.eyes!==0)for(const sx of[-1,1]){const e=box(W*.26,W*.24,.05,MB(0xfff3c4),sx*W*.24,Hh*.7,f,b,false);eyes.push(e);box(W*.3,.06,.06,0xffffff,sx*W*.24,Hh*.7-W*.13,f+.01,b,false);
  const p=box(W*.09,W*.11,.05,0x1b1b22,sx*W*.24,Hh*.68,f+.03,b,false);pup.push(p);const br=box(W*.26,W*.05,.06,0x3a2a1a,sx*W*.24,Hh*.7+W*.17,f+.02,b,false);brow.push(br)}
 const door=box(W*.3,Hh*.46,.06,o.door||0x2e86c1,0,Hh*.23,f,b,false);box(W*.05,W*.05,.04,0xffd23f,W*.09,Hh*.22,f+.04,b,false);
 const mouth=box(W*.26,W*.05,.06,0x1b1b22,0,Hh*.52,f+.02,b,false);
 box(W*.9,.08,.5,o.roof||0xc0392b,0,Hh*.5,f+.24,b,false);// little porch awning over the door
 const legs=[];for(const sx of[-1,1]){const pv=new THREE.Group();pv.position.set(sx*W*.24,L,0);g.add(pv);const lg=new THREE.Mesh(new THREE.CylinderGeometry(W*.06,W*.07,L,6),ML(o.legc||0x3a3f4a));lg.position.y=-L/2;lg.castShadow=true;pv.add(lg);
  box(W*.2,W*.1,W*.3,o.shoe||0xd62839,0,-L+.05,W*.06,pv);legs.push(pv)}
 g.userData={b,legs,eyes,pup,brow,mouth,W,Hh,L};g.visible=false;PHONES.push(g);return g}
function walkHouse(H,o={}){const u=H.userData,t=o.t||0,w=o.walk,sp=o.wsp||6,s=o.s||1,sit=C(o.sit||0);H.visible=true;H.scale.setScalar(s);
 const ph=w!=null?Math.sin(w*sp):0,bob=w!=null?Math.abs(Math.sin(w*sp))*.14:0;
 H.position.set(o.x||0,(o.hop||0)+bob*(1-sit),o.z||0);H.rotation.y=o.ry||0;
 u.legs.forEach((l,i)=>{l.rotation.x=(w!=null?(i?ph:-ph)*.6:0)*(1-sit)-sit*1.45;l.position.y=u.L*(1-sit*.82)});
 u.b.position.y=u.L*(1-sit*.86);u.b.rotation.z=(w!=null?ph*.07:0)*(1-sit)+(o.rock||0);u.b.rotation.x=(o.lean||0);
 const m=o.mood||'sad',lk=o.look||[0,0];
 u.pup.forEach((p,i)=>{p.position.x=(i?1:-1)*u.W*.24+lk[0]*u.W*.06;p.position.y=u.Hh*.68+lk[1]*u.W*.05;p.scale.y=m=='happy'?.45:1});
 u.brow.forEach((br,i)=>{br.rotation.z=(i?-1:1)*(m=='sad'?-.35:m=='happy'?.12:0);br.position.y=u.Hh*.7+u.W*(m=='wide'?.22:.17)});
 u.mouth.scale.set(m=='wide'?.6:1,m=='wide'?3:1,1);u.mouth.rotation.z=0;u.mouth.position.y=u.Hh*.52+(m=='happy'?.02:0);
 u.eyes.forEach(e=>e.material.color.setHex(o.lit===0?0x9fb6cc:0xfff3c4))}
const OURS=mkWalkHouse({col:0xf2b33d,roof:0xc0392b,door:0x2e86c1});
const H1=mkWalkHouse({col:0x7fa6d8,roof:0x4a4f63,door:0xc0392b,shoe:0x27ae60});
const H2=mkWalkHouse({col:0xd27f9e,roof:0x6b4a2e,door:0x27ae60,shoe:0x2e86c1});
const H3=mkWalkHouse({col:0x9cc48a,roof:0x8a3b2e,door:0x8a5a30,shoe:0xf1c40f});
const WHOUSES=[OURS,H1,H2,H3];
const KENNEL=mkWalkHouse({col:0xb5651d,roof:0xc0392b,door:0x1b1b22,w:.9,h:.7,d:.9,leg:.32,chim:0,shoe:0x1b1b22,legc:0x5a3d24});
// Christmas tree prop
const XTREE=new THREE.Group();SC.add(XTREE);(function(g){cyl(.09,.4,0x6b3e1f,0,.2,0,g);[[.62,.7,.6],[.48,.6,1.0],[.32,.5,1.36]].forEach(([r,h,y],i)=>{const m=new THREE.Mesh(new THREE.ConeGeometry(r,h,7),ML(i%2?0x1e8449:0x239b56));m.position.y=y;m.castShadow=true;g.add(m)});
 const st=new THREE.Mesh(new THREE.OctahedronGeometry(.11,0),MB(0xffd23f));st.position.y=1.68;g.add(st);[0xd62839,0xffd23f,0x2e86c1,0xffffff,0xd62839].forEach((c,i)=>{const bl=new THREE.Mesh(new THREE.IcosahedronGeometry(.05,0),MB(c));const a=i*2.3;bl.position.set(Math.cos(a)*.4,.55+i*.18,Math.sin(a)*.4);g.add(bl)})})(XTREE);
XTREE.visible=false;PHONES.push(XTREE);
function xtreeAt(c,t,o={}){const v=new THREE.Vector3(o.dx!=null?o.dx:.55,o.dy!=null?o.dy:.15,o.dz!=null?o.dz:.15);c.g.localToWorld(v);XTREE.position.copy(v);XTREE.rotation.set(0,c.g.rotation.y,(o.tilt||.12)+Math.sin(t*9)*.03);XTREE.scale.setScalar((o.s||1)*c.g.scale.x);XTREE.visible=true}
// cast
const DAD14=mkChar({shirt:0x2a5d8f,pants:0x2f3640,hair:0x111111,style:'slick',mus:'#111111',skin:0xa86a44,shoes:0x5a3d24});
const MUM14=mkChar({shirt:0x16a085,pants:0x34495e,skin:0xf0c8a8,shoes:0xc0392b});addLong(MUM14,0xe2b84c);
const ELA=mkChar({shirt:0xf1c40f,pants:0x8e44ad,hood:1,hair:0x111111,style:'pony',tiec:0xe84393,skin:0x8d5a3b,shoes:0xe84393});
