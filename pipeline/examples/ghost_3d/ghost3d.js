// ===== 3D kit v24 (2026-12-06 12:00 'In this town' #12: forget something = you turn INVISIBLE until you do it; only your hat, glasses + scarf stay) =====
// ghost(c,a)            per-character fade: clones that character's materials once (shared ML() colours stay untouched), a = 1 solid .. 0 gone;
//                       meshes flagged userData.keep (ghostKit items) never fade, so an invisible person = a floating hat + glasses + scarf that still walks
// ghostKit(c,{hat,pom,scarf,glasses,keys})  bobble beanie (+ pompom), round glasses, knitted scarf with a tail, all 'keep' items; returns c
// ghostPuff(j,x,y,z,p)  sparkle ring when someone vanishes / comes back (reuses poof() pool from snow3d.js, tinted)
// FBALL + ball3(x,y,z,t,{spin})  low-poly football;  dogHat(on,col) bobble hat on REX (snow3d.js)
// Cast: MUM12 (brown skin, long dark curls, mustard coat, red bobble hat, round glasses, teal scarf), TEO (kid, black spiky hair, green football kit, white shorts)
function ghostInit(c){if(c.gh)return;c.gh=[];c.g.traverse(m=>{if(!m.isMesh||m.userData.keep)return;
 const one=x=>{if(x===c.fm){x.transparent=true;return x}const y=x.clone();y.transparent=true;return y};
 m.material=Array.isArray(m.material)?m.material.map(one):one(m.material);c.gh.push(m)})}
function ghost(c,a){ghostInit(c);a=C(a);c.gh.forEach(m=>{(Array.isArray(m.material)?m.material:[m.material]).forEach(x=>{x.opacity=a;x.depthWrite=a>.97});m.visible=a>.02;m.castShadow=a>.6})}
function keepBox(w,h,d,col,x,y,z,par){const b=box(w,h,d,col,x,y,z,par,true);b.userData.keep=1;return b}
function ghostKit(c,o={}){const hd=c.hd,hc=o.hat==null?0xd62839:o.hat;
 if(hc!==0){keepBox(.6,.3,.56,hc,0,.68,0,hd);keepBox(.62,.1,.58,0xf5f0e6,0,.55,0,hd);if(o.pom!==0){const p=new THREE.Mesh(new THREE.IcosahedronGeometry(.11,0),new THREE.MeshLambertMaterial({color:0xf5f0e6,flatShading:true}));p.position.set(0,.9,0);p.userData.keep=1;hd.add(p)}}
 if(o.glasses){const gc=o.glasses===1?0x1a1a1a:o.glasses;[-.13,.13].forEach(x=>{keepBox(.16,.03,.02,gc,x,.4,.245,hd);keepBox(.16,.03,.02,gc,x,.27,.245,hd);keepBox(.03,.13,.02,gc,x-.08,.335,.245,hd);keepBox(.03,.13,.02,gc,x+.08,.335,.245,hd)});keepBox(.1,.025,.02,gc,0,.37,.245,hd)}
 if(o.scarf!=null){keepBox(.66,.15,.46,o.scarf,0,1.5,0,c.body);const tl=keepBox(.16,.46,.06,o.scarf,.16,1.25,.21,c.body);tl.rotation.z=.12;keepBox(.17,.04,.07,0xffffff,.16,1.1,.22,c.body)}
 return c}
function ghostPuff(j,x,y,z,p){poof(j,x,y,z,p);const g=PUFFS[j];if(g.visible)g.children.forEach((m,q)=>{m.material.color.setHex(q%2?0xfff3b0:0xbfe8ff);m.scale.multiplyScalar(.55)})}
const FBALL=new THREE.Group();SC.add(FBALL);(function(g){const m=new THREE.Mesh(new THREE.IcosahedronGeometry(.17,1),new THREE.MeshLambertMaterial({color:0xffffff,flatShading:true}));m.castShadow=true;g.add(m);
 [[0,0,1],[0,1,0],[1,0,0],[-.7,-.4,-.6],[.6,-.5,.6],[-.5,.6,-.5]].forEach(v=>{const b=new THREE.Mesh(new THREE.IcosahedronGeometry(.06,0),ML(0x1a1a1a));const n=new THREE.Vector3(...v).normalize().multiplyScalar(.15);b.position.copy(n);g.add(b)});g.visible=false;PHONES.push(g)})(FBALL);
function ball3(x,y,z,t,o={}){FBALL.visible=true;FBALL.position.set(x,y,z);FBALL.rotation.set((o.spin||0)*t*6,(o.spin||0)*t*3,0)}
const DHAT=new THREE.Group();REX.hd.add(DHAT);DHAT.position.set(0,.2,.04);(function(g){box(.36,.18,.34,0xd62839,0,0,0,g);box(.38,.06,.36,0xf5f0e6,0,-.08,0,g);const p=new THREE.Mesh(new THREE.IcosahedronGeometry(.08,0),ML(0xf5f0e6));p.position.y=.14;g.add(p)})(DHAT);
function dogHat(on){DHAT.visible=!!on}
const MUM12=ghostKit(mkChar({shirt:0xe0a030,pants:0x34495e,skin:0x8d5a3b,shoes:0x5a2e1a}),{hat:0xd62839,glasses:1,scarf:0x17a589});addLong(MUM12,0x2a1a10);
const TEO=mkChar({shirt:0x27ae60,pants:0xf4f4f4,skin:0xe8b896,hair:0x1a1a1a,style:'spiky',shoes:0x111111});box(.2,.2,.02,0xffffff,0,1.2,.18,TEO.body,false);
// townsfolk ghost kits (hats in their own colours) for the opener + finale
ghostKit(T1,{hat:0x3b5bdb,scarf:0xf1c40f});ghostKit(T3,{hat:0x8e44ad,scarf:0xe74c3c});ghostKit(T4,{hat:0x16a085,scarf:0xffffff});ghostKit(HUSB,{hat:0xf39c12,scarf:0x2c3e50});
