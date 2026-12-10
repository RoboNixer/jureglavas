// ===== 3D kit v40 (2026-12-10 20:00 'In this town' #21): forget something = you turn into a CHRISTMAS TREE. Lights and all. Until you do it =====
// treeify(c,k,t,o)   wraps any character in a 3-tier Christmas tree (feet shuffle out the bottom, head pokes out the top under a spinning gold star), blinking bulbs + gold garlands; k 0..1 = pop scale (0 hides). o.dim dims the bulbs
// mkXTree(s,o)       standalone real Christmas tree group (trunk, 3 tiers, optional netting stripes o.net); returns the group (add it where you like)
// XTREE40 / xtreeCarry(c,p)  the real tree Dad buys: carried on his shoulder (p 0..1 = how far it has swung up from the lot)
// TREESTAND          Christmas-tree lot on the right pavement (TOWN x=4.4, z=3.4): 8 netted/unnetted trees, picket fence, string lights between posts, wooden hut with 'CHRISTMAS TREES' sign + lit window
// cast DAD40 (red jumper, dark spiky hair, moustache), MUM40 (plum coat, auburn bun), KID40 (blue coat, blond side hair, freckles), SELL40 (green coat, maroon cap, moustache)
const TRF=new Map(),BULBC=[0xff3b3b,0xffd23f,0x3ba4ff,0xffffff,0xff6bd6,0x5cff8a];
function _tierTree(G,o={}){const gr=[0x1d6b35,0x23803f,0x2a924a];[[.8,.72,.72],[.64,.62,1.1],[.46,.52,1.44]].forEach(([r,h,y],i)=>{const m=new THREE.Mesh(new THREE.ConeGeometry(r,h,12),ML(gr[i]));m.position.y=y;m.castShadow=true;G.add(m);
  if(o.snow){const sn=new THREE.Mesh(new THREE.ConeGeometry(r*.55,h*.28,12),ML(0xffffff));sn.position.y=y+h*.36;G.add(sn)}})}
function treeify(c,k,t=0,o={}){let g=TRF.get(c);if(!g){g=new THREE.Group();c.g.add(g);_tierTree(g);
  [[.66,.86,.0],[.5,1.22,1.4]].forEach(([r,y,ph])=>{const tor=new THREE.Mesh(new THREE.TorusGeometry(r,.028,6,24),ML(0xf2c94c));tor.position.y=y;tor.rotation.x=Math.PI/2+.18;tor.rotation.z=ph;g.add(tor)});
  g.bulbs=[];let sd=7;const rnd=()=>{sd=(sd*9301+49297)%233280;return sd/233280};
  for(let i=0;i<22;i++){const y=.42+rnd()*1.12,r=Math.max(.12,.84-(y-.35)*.5)*.96,a=rnd()*Math.PI*2;const col=BULBC[i%BULBC.length];
   const b=new THREE.Mesh(new THREE.SphereGeometry(.055,8,6),new THREE.MeshBasicMaterial({color:col}));b.position.set(Math.cos(a)*r,y,Math.sin(a)*r);b.base=new THREE.Color(col);b.ph=rnd()*6;g.add(b);g.bulbs.push(b);
   if(i%3==0){const h=new THREE.Mesh(new THREE.SphereGeometry(.14,8,6),new THREE.MeshBasicMaterial({color:col,transparent:true,opacity:.35,blending:THREE.AdditiveBlending,depthWrite:false}));h.position.copy(b.position);g.add(h);b.halo=h}}
  const st=new THREE.Group();c.hd.add(st);st.position.set(0,.86,0);const sm=new THREE.Mesh(new THREE.OctahedronGeometry(.17,0),new THREE.MeshBasicMaterial({color:0xffd23f}));sm.scale.set(1,1.25,.45);st.add(sm);
  const sh=new THREE.Mesh(new THREE.SphereGeometry(.32,10,8),new THREE.MeshBasicMaterial({color:0xffe27a,transparent:true,opacity:.3,blending:THREE.AdditiveBlending,depthWrite:false}));st.add(sh);g.star=st;g.sm=sm;g.sh=sh;TRF.set(c,g)}
 const on=k>0.001;g.visible=on;g.star.visible=on;if(!on)return;const e=k<1?(1+Math.sin(k*Math.PI)*.25)*k:1;g.scale.set(e,e,e);g.star.scale.setScalar(e);
 g.star.rotation.y=t*2.4;g.sh.material.opacity=.22+.15*Math.sin(t*5);const dim=o.dim||0;
 g.bulbs.forEach((b,i)=>{const f=(Math.sin(t*6+b.ph)>-.2?1:.25)*(1-dim);b.material.color.copy(b.base).multiplyScalar(.3+.7*f);if(b.halo)b.halo.material.opacity=.38*f})}
function mkXTree(s=1,o={}){const G=new THREE.Group();box(.14,.4,.14,0x6b4423,0,.2,0,G);const T=new THREE.Group();T.position.y=-.02;G.add(T);_tierTree(T,o);
 if(o.net)[.7,1.0,1.3].forEach(y=>{const tor=new THREE.Mesh(new THREE.TorusGeometry(.72-(y-.6)*.55,.02,4,18),ML(0xdddddd));tor.position.y=y;tor.rotation.x=Math.PI/2;G.add(tor)});
 G.scale.setScalar(s);return G}
const XTREE40=mkXTree(.95,{net:1});SC.add(XTREE40);XTREE40.visible=false;PHONES.push(XTREE40);
function xtreeCarry(c,p=1){c.g.updateMatrixWorld(true);const v=new THREE.Vector3(.62,lerp(0,.3,p),.12);c.g.localToWorld(v);XTREE40.visible=true;XTREE40.position.copy(v);XTREE40.rotation.set(0,c.g.rotation.y,lerp(0,.22,eio(C(p))));XTREE40.scale.setScalar(.72*c.g.scale.y)}
const TREESTAND=new THREE.Group();TOWN.add(TREESTAND);TREESTAND.position.set(4.4,0,3.4);TREESTAND.bulbs=[];(function(G){
 [[-.7,-.8,1.0,1],[.1,-.9,1.1,0],[.9,-.7,.9,1],[-.8,.2,1.05,0],[.85,.3,1.0,1],[-.2,1.0,.85,1],[.7,1.1,.95,0],[-.3,.1,1.15,0]].forEach(([x,z,s,n])=>{const tr=mkXTree(s,{net:n,snow:1});tr.position.set(x,0,z);tr.rotation.y=x*3;G.add(tr)});
 const posts=[[-1.4,-1.5],[1.4,-1.5],[1.4,1.6],[-1.4,1.6]];posts.forEach(([x,z])=>box(.1,1.6,.1,0x7a5230,x,.8,z,G));
 for(let i=0;i<4;i++){const a=posts[i],b=posts[(i+1)%4];if(i==3)continue;for(let q=0;q<=10;q++){const u=q/10,x=lerp(a[0],b[0],u),z=lerp(a[1],b[1],u);box(.07,.42,.04,0xf4efe6,x,.24,z,G,false);
   const bl=new THREE.Mesh(new THREE.SphereGeometry(.05,6,5),new THREE.MeshBasicMaterial({color:BULBC[q%5]}));bl.position.set(x,1.55-Math.sin(u*Math.PI)*.25,z);bl.base=new THREE.Color(BULBC[q%5]);bl.ph=q;G.add(bl);G.bulbs.push(bl)}
  box(Math.hypot(b[0]-a[0],b[1]-a[1])||.1,.04,.04,0xf4efe6,(a[0]+b[0])/2,.34,(a[1]+b[1])/2,G,false).rotation.y=Math.atan2(-(b[1]-a[1]),b[0]-a[0])}
 const hut=new THREE.Group();G.add(hut);hut.position.set(.2,0,-2.3);box(1.6,1.5,1.0,0x9a5b34,0,.75,0,hut);const rf=box(1.9,.12,1.3,0xffffff,0,1.58,0,hut);rf.rotation.z=.05;
 box(.6,.45,.02,MB(0xffc861),-.35,.95,.51,hut,false);box(.38,.9,.02,0x5a3420,.45,.45,.51,hut,false);
 const sg=new THREE.Mesh(new THREE.PlaneGeometry(1.9,.5),new THREE.MeshBasicMaterial({map:ctex(512,135,(c)=>{c.fillStyle='#1e5631';c.fillRect(0,0,512,135);c.strokeStyle='#f2c94c';c.lineWidth=10;c.strokeRect(5,5,502,125);c.fillStyle='#fff';c.font='900 64px sans-serif';c.textAlign='center';c.fillText('CHRISTMAS TREES',256,90)})}));
 sg.position.set(0,2.0,.56);hut.add(sg)})(TREESTAND);
function standLights(t){TREESTAND.bulbs.forEach(b=>{const f=Math.sin(t*5+b.ph*1.3)>0?1:.3;b.material.color.copy(b.base).multiplyScalar(.35+.65*f)})}
const DAD40=mkChar({shirt:0x9b2226,pants:0x2c3340,hair:0x2b1d14,style:'spiky',mus:1,skin:0xe0b18f,shoes:0x3a2a1a});
const MUM40=mkChar({shirt:0x6a3d7a,pants:0x2b2f3a,hair:0x8a3b12,style:'bun',skin:0xf3d3bd,shoes:0x5a1f2a});
const KID40=mkChar({shirt:0x2e86de,pants:0x34495e,hair:0xe0a030,style:'side',freck:1,skin:0xf6d7b4,shoes:0xd62839});
const SELL40=mkChar({shirt:0x2d5a27,pants:0x3a2f25,cap:1,capc:0x7a1f1f,mus:1,skin:0x9a6a48,shoes:0x222222});
