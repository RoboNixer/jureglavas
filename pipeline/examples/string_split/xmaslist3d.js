// ===== 2026-12-11 19:00 HOW TO START #6 'Your Christmas list just rolled across the whole living room.' =====
// KIT v43 (xmaslist3d): inside the HOME set (x=500):
//  XTREE Christmas tree with blinking bulbs + star (xtree(t,{on})), LIST3 paper to-do list that UNROLLS from a character's hands across the floor
//  (listRoll(c,u,o): hanging strip + floor strip + tumbling roll end, u 0..1 of LMAX metres, dir [dx,dz]), GIFTS under the tree (giftsSet(wrapped)),
//  GIFT1 table present that gets wrapped (giftWrap(k)), SCROLL3 small rolled-up list; cast YOU43 (woman, long dark-red hair, green Christmas jumper).
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),HO=500;
function C3(v,a,b){return Math.max(a,Math.min(b,v))}
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
function handAt(c,side='R'){const v=new THREE.Vector3(0,-.75,0);(side=='R'?c.AR:c.AL).localToWorld(v);return v}
// --- Christmas tree ---
const XTREE=new THREE.Group();XTREE.position.set(-.55,0,-2.75);HOME.add(XTREE);const XBULBS=[];
(function(g){cyl(.12,.35,0x6b3f1f,0,.17,0,g,8);box(.6,.3,.6,0xc0392b,0,.15,0,g);
 [[1.05,.9,.55],[.85,.8,1.15],[.62,.7,1.7],[.38,.55,2.15]].forEach(([r,h,y],i)=>{const m=new THREE.Mesh(new THREE.ConeGeometry(r,h,8),new THREE.MeshLambertMaterial({color:i%2?0x1f7a44:0x23874c,flatShading:true}));m.position.y=y;m.castShadow=true;g.add(m)});
 const st=new THREE.Mesh(new THREE.OctahedronGeometry(.16,0),new THREE.MeshBasicMaterial({color:0xffd23f}));st.position.y=2.55;g.add(st);g.star=st;
 const cols=[0xff4d4d,0xffd23f,0x4dd2ff,0xff8ad8,0x7dff7a];for(let i=0;i<34;i++){const y=.45+rnd(i)*1.9,rr_=(1-(y-.3)/2.3)*1.0+.04,a=i*2.399;const b=box(.075,.075,.075,MB(cols[i%5]),Math.cos(a)*rr_,y,Math.sin(a)*rr_,g,false);b.base=cols[i%5];XBULBS.push(b)}
 for(let i=0;i<3;i++){const tz=new THREE.Mesh(new THREE.TorusGeometry(.7-i*.18,.02,4,24),MB(0xffe08a));tz.rotation.x=PI/2;tz.position.y=.75+i*.55;g.add(tz)}})(XTREE);
function xtree(t,o={}){XTREE.visible=true;XBULBS.forEach((b,i)=>{const on=o.on===0?0:(Math.sin(t*3+i*1.7)>-.2?1:.25);b.material.color.setHex(b.base);b.material.color.multiplyScalar(on)});XTREE.star.rotation.y=t*1.2;const s=1+Math.sin(t*4)*.06;XTREE.star.scale.set(s,s,s)}
// --- gifts under the tree ---
function giftMesh(col,rib,w=.36,h=.28,d=.32){const g=new THREE.Group();box(w,h,d,col,0,h/2,0,g);box(w+.01,h+.01,.06,rib,0,h/2,0,g,false);box(.06,h+.01,d+.01,rib,0,h/2,0,g,false);box(.14,.07,.14,rib,0,h+.04,0,g,false);return g}
const GIFTS=[];[[-1.1,-2.2,0xd62828,0xffd23f],[-.15,-2.05,0x2f6fae,0xffffff],[.45,-2.6,0x8e44ad,0xffd23f],[-.6,-1.95,0x27ae60,0xd62828]].forEach(([x,z,c,r],i)=>{const w=giftMesh(c,r,.36+i%2*.1,.26+i%3*.06),u=giftMesh(0xb98a5a,0xb98a5a,.36+i%2*.1,.26+i%3*.06);[w,u].forEach(m=>{m.position.set(x,0,z);m.rotation.y=i*.5;HOME.add(m)});GIFTS.push([w,u])});
function giftsSet(wr){GIFTS.forEach(([w,u],i)=>{const on=wr>i/GIFTS.length;w.visible=on;u.visible=!on})}
const GIFT1W=giftMesh(0xd62828,0xffd23f,.5,.32,.4),GIFT1U=giftMesh(0xb98a5a,0x9c7046,.5,.32,.4);[GIFT1W,GIFT1U].forEach(m=>{m.position.set(2.75,.8,-.75);HOME.add(m);m.visible=false});
function giftWrap(k,t){GIFT1W.visible=k>=.5;GIFT1U.visible=k<.5;const sq=k>.4&&k<.75?1+Math.sin((k-.4)/.35*PI)*.25:1;[GIFT1W,GIFT1U].forEach(m=>{m.scale.set(1/Math.sqrt(sq),sq,1/Math.sqrt(sq));m.rotation.y=k*PI*.5})}
// --- paper list ---
const LTEX=ctex(256,512,(c)=>{c.fillStyle='#fffaf0';c.fillRect(0,0,256,512);c.strokeStyle='#b9d1ee';c.lineWidth=2;for(let y=20;y<512;y+=32){c.beginPath();c.moveTo(14,y);c.lineTo(242,y);c.stroke()}
 c.strokeStyle='#e8a0a0';c.beginPath();c.moveTo(36,0);c.lineTo(36,512);c.stroke();c.fillStyle='#24427a';c.font="700 22px 'Comic Relief','Comic Sans MS',Inter";
 ['☐ gifts: mum','☐ wrap presents','☐ call Gran','☐ cards x 20','☐ book the oven','☐ tree lights','☐ school play','☐ teacher gift','☐ order turkey','☐ post office','☐ wine for Ivo','☐ advent choc','☐ elf on shelf','☐ grandma train','☐ jumper day','☐ batteries!!'].forEach((s,i)=>c.fillText(s,44,14+i*32))},[1,1]);
LTEX.wrapS=LTEX.wrapT=THREE.RepeatWrapping;
const LISTG=new THREE.Group();SC.add(LISTG);const LMAT=new THREE.MeshLambertMaterial({map:LTEX,side:THREE.DoubleSide});
const LFLOOR=new THREE.Mesh(new THREE.PlaneGeometry(1,1),LMAT);LFLOOR.rotation.x=-PI/2;LFLOOR.receiveShadow=true;LISTG.add(LFLOOR);
const LHANG=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshLambertMaterial({map:LTEX.clone(),side:THREE.DoubleSide}));LHANG.material.map.wrapS=LHANG.material.map.wrapT=THREE.RepeatWrapping;LISTG.add(LHANG);
const LROLL=new THREE.Mesh(new THREE.CylinderGeometry(.11,.11,.46,14),new THREE.MeshLambertMaterial({color:0xfff6e6}));LROLL.castShadow=true;LISTG.add(LROLL);
const LMAX=6.0,LW=.55;let LIST_END=[0,0,0];
function listRoll(c,u,o={}){c.g.updateMatrixWorld(true);const a=handAt(c,'R'),b=handAt(c,'L');const hx=(a.x+b.x)/2,hy=(a.y+b.y)/2,hz=(a.z+b.z)/2+.08;
 const d=o.dir||[.8,.6],ang=Math.atan2(d[0],d[1]);LISTG.visible=true;LISTG.position.set(hx,0,hz);LISTG.rotation.y=ang;
 const L=Math.max(.02,u*LMAX);LFLOOR.position.set(0,.012,L/2);LFLOOR.scale.set(LW,L,1);LMAT.map.repeat.set(1,L/1.3);LMAT.map.offset.y=-L/1.3;
 LHANG.position.set(0,hy/2,0);LHANG.scale.set(LW,hy,1);LHANG.material.map.repeat.set(1,hy/1.3);
 const rr_=.11*(1-u*.55);LROLL.scale.set(rr_/.11,1,rr_/.11);LROLL.rotation.set(L/.11,0,PI/2);LROLL.position.set(0,rr_,L+rr_*.6);LROLL.visible=o.roll!==0;
 const v=new THREE.Vector3(0,0,L);LISTG.localToWorld(v);LIST_END=[v.x,v.y,v.z]}
const SCROLL3=new THREE.Group();(function(g){const m=new THREE.Mesh(new THREE.CylinderGeometry(.07,.07,.42,12),new THREE.MeshLambertMaterial({color:0xfff6e6}));m.rotation.z=PI/2;m.position.y=.07;g.add(m);box(.05,.15,.15,0xd62828,0,.07,0,g,false)})(SCROLL3);SCROLL3.position.set(2.3,.8,-.6);SCROLL3.rotation.y=.5;HOME.add(SCROLL3);
const _b3dx=begin3d;begin3d=function(s,o){[LISTG,GIFT1W,GIFT1U,SCROLL3].forEach(p=>p.visible=false);XTREE.visible=s=='home';return _b3dx(s,o)};
const YOU43=mkChar({shirt:0x1f8a5b,pants:0x34405a,hair:0x7a2318,skin:0xc68642,shoes:0xe84393});addLong(YOU43,0x7a2318);
[[0,1.3],[-.18,1.05],[.18,1.05],[0,.9]].forEach(([x,y])=>box(.07,.07,.02,0xffffff,x,y,.18,YOU43.body,false));box(.64,.07,.36,0xd62828,0,1.38,0,YOU43.body,false);
function hroom(t){begin3d('home');homeMood('gold',t);xtree(t)}
