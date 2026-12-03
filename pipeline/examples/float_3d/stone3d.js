// ===== 3D kit v8 (2026-12-02 'In this town' #4): STONE STATUES + PIGEONS + town BENCH/SCHOOL sign + flat cap, scarf, backpack + GOLDEN afternoon light =====
// stoneify(c,k)   k 0..1: grey stone creeps up a character from the feet (1 = full statue, face greyed too). Call AFTER P(). begin3d resets all statues.
// mkPigeon pool:  pig(i,x,y,z,{t,ry,s,peck,flap,fly,angry,bob}) 10 low-poly town pigeons (iridescent neck, orange eye, flapping wings, angry brows)
//                 pigFly(i,from[x,y,z],to[x,y,z],p,t,o) arcs a pigeon from A to B (flapping) and lands it at p>=1
// props:          BENCH2 (town local -6.0,0,-11.2, faces the road) + litter bin + signpost 'SCHOOL 🏫 →'; addCap/addScarf/addBackpack(c,col)
// light:          townLight(t,'gold',fz) = warm 15:00 afternoon (amber sky, low sun, long shadows)
const STONET=ctex(64,64,(g)=>{g.fillStyle='#a3a19a';g.fillRect(0,0,64,64);for(let i=0;i<160;i++){g.fillStyle=rnd(i)>.5?'rgba(60,58,54,.22)':'rgba(255,255,255,.18)';g.fillRect(rnd(i+3)*64,rnd(i+7)*64,2+rnd(i+1)*3,2+rnd(i+2)*3)}g.strokeStyle='rgba(50,48,44,.35)';g.lineWidth=1.5;g.beginPath();g.moveTo(10,0);g.lineTo(18,22);g.lineTo(12,40);g.moveTo(44,64);g.lineTo(50,40);g.stroke()});
const STONEM=new THREE.MeshLambertMaterial({map:STONET,color:0xd8d6d0});
function stoneFace(c){const mp=c.fm.map;if(!mp||!mp.image)return STONEM;c._sf=c._sf||{};if(!c._sf[mp.uuid]){const cv=document.createElement('canvas');cv.width=mp.image.width;cv.height=mp.image.height;const g=cv.getContext('2d');g.filter='grayscale(1) brightness(.92) contrast(1.15)';g.drawImage(mp.image,0,0);g.filter='none';g.globalAlpha=.35;g.drawImage(STONET.image,0,0,cv.width,cv.height);c._sf[mp.uuid]=new THREE.MeshLambertMaterial({map:new THREE.CanvasTexture(cv)})}return c._sf[mp.uuid]}
function stoneify(c,k){const g=c.g;g.updateMatrixWorld(true);const base=g.position.y,s=g.scale.x||1,lim=k*2.5;c._st=k>0;const v=new THREE.Vector3();
 g.traverse(m=>{if(!m.isMesh)return;if(m.userData.om===undefined)m.userData.om=m.material;if(k<=0){m.material=m.userData.om;return}
  m.getWorldPosition(v);const h=(v.y-base)/s;if(h<=lim)m.material=Array.isArray(m.userData.om)?m.userData.om.map((mm,i)=>i==4?stoneFace(c):STONEM):STONEM;else m.material=m.userData.om})}
// ---- pigeons ----
const PIGS=[];function mkPigeon(){const g=new THREE.Group();SC.add(g);const body=new THREE.Group();g.add(body);g.body=body;
 box(.17,.15,.27,0x8f96a3,0,.15,0,body);box(.13,.06,.14,0x5f6672,0,.15,-.19,body);box(.15,.04,.1,0x3d434d,0,.1,-.08,body,false);
 const hd=new THREE.Group();hd.position.set(0,.26,.1);body.add(hd);g.hd=hd;box(.11,.11,.11,0x626a78,0,0,0,hd);box(.125,.07,.11,0x3f8f7d,0,-.075,-.005,hd,false);box(.12,.03,.1,0x8a5aa0,0,-.105,0,hd,false);
 box(.035,.03,.07,0xe8b04a,0,-.012,.085,hd,false);[-1,1].forEach(d=>box(.022,.03,.03,0xff7a2a,d*.056,.018,.03,hd,false));
 g.brows=new THREE.Group();hd.add(g.brows);[-1,1].forEach(d=>{const b=box(.012,.016,.05,0x1a1a1a,d*.058,.045,.03,g.brows,false);b.rotation.x=d*0;b.rotation.y=0;b.rotation.z=0;b.rotation.x=.0;b.position.y=.045;b.rotation.set(0,0,0);b.rotation.x=0;b.rotation.z=0;b.rotation.y=d*-.0;b.rotation.x=-.6});[-1,1].forEach(d=>{const b=box(.05,.016,.012,0x111111,d*.026,.042,.058,g.brows,false);b.rotation.z=d*.55});g.brows.visible=false;
 g.wl=new THREE.Group();g.wl.position.set(-.09,.2,0);body.add(g.wl);box(.025,.11,.24,0x7a8290,0,-.04,-.02,g.wl);box(.026,.05,.12,0x2f343c,0,-.07,-.1,g.wl,false);
 g.wr=new THREE.Group();g.wr.position.set(.09,.2,0);body.add(g.wr);box(.025,.11,.24,0x7a8290,0,-.04,-.02,g.wr);box(.026,.05,.12,0x2f343c,0,-.07,-.1,g.wr,false);
 [-1,1].forEach(d=>box(.02,.08,.02,0xd9707a,d*.04,.04,.02,g,false));g.visible=false;PHONES.push(g);PIGS.push(g)}
for(let i=0;i<10;i++)mkPigeon();
function pig(i,x,y,z,o={}){const g=PIGS[i];g.visible=true;const s=o.s||1,t=o.t||0,ph=i*1.7;g.scale.set(s,s,s);g.position.set(x,y,z);g.rotation.y=o.ry||0;
 g.hd.position.z=.1+(o.bob!==false&&!o.fly?Math.max(0,Math.sin(t*5+ph))*.035:0);g.body.rotation.x=o.peck?Math.max(0,Math.sin(t*6+ph))*.7:(o.fly?-.25:0);g.hd.rotation.y=o.look!=null?o.look:Math.sin(t*1.3+ph)*.5*(o.fly?0:1);
 const f=o.fly?Math.sin(t*32+ph)*1.0:(o.flap?Math.max(0,Math.sin(t*22+ph))*.7:0);g.wl.rotation.z=-f-(o.fly?.3:0);g.wr.rotation.z=f+(o.fly?.3:0);g.brows.visible=!!o.angry;
 g.children.forEach(ch=>{if(ch!==g.body)ch.visible=!o.fly})}
function pigFly(i,a,b,p,t,o={}){const k=C(p),e=eio(k);const x=a[0]+(b[0]-a[0])*e,z=a[2]+(b[2]-a[2])*e,y=a[1]+(b[1]-a[1])*e+Math.sin(k*Math.PI)*(o.arc||.8);
 pig(i,x,y,z,Object.assign({},o,{t,ry:Math.atan2(b[0]-a[0],b[2]-a[2]),fly:k<1,flap:k>=1&&k<1.2}))}
// ---- props in the town ----
const BENCH2=new THREE.Group();TOWN.add(BENCH2);BENCH2.position.set(-6.0,0,-11.2);(function(g){const W=0x9a6234,I=0x2c2f36;
 for(let i=0;i<3;i++)box(.18,.06,1.9,W,-.2+i*.2,.47,0,g);for(let i=0;i<2;i++)box(.06,.16,1.9,W,-.33,.68+i*.2,0,g).rotation.z=.12;
 [-.8,.8].forEach(z=>{box(.55,.06,.07,I,0,.42,z,g);box(.06,.42,.07,I,.22,.21,z,g);box(.06,.42,.07,I,-.22,.21,z,g);box(.06,.5,.07,I,-.34,.7,z,g).rotation.z=.12});
 const bin=cyl(.24,.7,0x2e6b45,0,.35,1.35,g,10);cyl(.26,.06,0x1f4d31,0,.72,1.35,g,10);
 const sp=new THREE.Group();sp.position.set(.75,0,-1.5);g.add(sp);box(.08,2.2,.08,0x6a6f78,0,1.1,0,sp);box(.06,.42,1.2,label('SCHOOL 🏫  →',512,170,'#1f5fa8','#ffffff',84),.06,1.95,-.1,sp,false)})(BENCH2);
function addCap(c,col){box(.6,.12,.54,col,0,.69,0,c.hd);box(.54,.05,.24,col,0,.64,.33,c.hd);box(.6,.03,.55,0x3a2e22,0,.635,0,c.hd,false)}
function addScarf(c,col){box(.56,.14,.4,col,0,1.5,0,c.body);box(.14,.36,.06,col,.12,1.28,.2,c.body,false)}
function addBackpack(c,col){box(.5,.58,.22,col,0,1.12,-.28,c.body);box(.34,.2,.07,0xffffff,0,.98,-.41,c.body,false);[-1,1].forEach(d=>box(.07,.52,.03,col,d*.17,1.2,.18,c.body,false))}
// ---- golden afternoon ----
const SKYG=ctex(512,512,(c)=>{const g=c.createLinearGradient(0,0,0,512);g.addColorStop(0,'#6fa8e0');g.addColorStop(.55,'#ffd29a');g.addColorStop(1,'#ffb877');c.fillStyle=g;c.fillRect(0,0,512,512);c.fillStyle='rgba(255,246,220,.75)';[[90,140,50],[330,95,70],[440,200,40]].forEach(([x,y,r])=>{c.beginPath();c.arc(x,y,r*.6,0,7);c.arc(x+r*.6,y+8,r*.5,0,7);c.arc(x-r*.6,y+10,r*.45,0,7);c.fill()});for(let i=0;i<10;i++){const w=30+rnd(i)*40,h=60+rnd(i+3)*110,x=i*52;c.fillStyle='#c89a86';c.fillRect(x,512-h,w,h)}});
const _tl4=townLight;townLight=function(t,mode,fz=0){if(mode!='gold')return _tl4(t,mode,fz);_tl4(t,'day',fz);SC.background=new THREE.Color(0xffcf9a);TSKY.material.map=SKYG;TSKY.material.needsUpdate=true;
 HEMI.color.set(0xfff0d8);HEMI.groundColor.set(0x9a8a6a);HEMI.intensity=.82;SUN.color.set(0xffc27a);SUN.intensity=1.0;SUN.position.set(814,8,fz+7);SUN.target.position.set(800,0,fz-1);SUN.target.updateMatrixWorld()};
// cast
const GRAN=mkChar({shirt:0x8a7454,pants:0x4a4a52,hair:0xdedede,style:'bald',mus:'#e6e6e6',glasses:1,skin:0xf0c8a8,shoes:0x5a3d24});addCap(GRAN,0x6b5a45);addScarf(GRAN,0xc0392b);
const MIA=mkChar({shirt:0xf4c430,pants:0x2c5aa0,hood:1,hair:0x2a1810,style:'pony',tiec:0xe84393,skin:0xe0ac7e,shoes:0xe74c3c,phoneCol:0x25d366});addBackpack(MIA,0x2e86c1);
const _b3st=begin3d;begin3d=function(s,o){const r=_b3st(s,o);CHARS.forEach(c=>{if(c._st)stoneify(c,0)});return r};
function sitOn(c,o){P(c,Object.assign({y:-.28},o));c.LL.rotation.x=c.LR.rotation.x=-1.45}
