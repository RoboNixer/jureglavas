// ===== 3D kit v44 (2026-12-11 20:00 'In this town' #23): forget something = you SPIN like a top. Until you do it =====
// spinFX(c,k,t,o)   whirl around ANY character: 3 white swirl arcs at knee/waist/head height spinning fast (additive), a snow-dust ring on the ground,
//                   motion streaks. k 0..1 fades it in (0 hides). Spin the character itself with P(c,{ry:t*rate,zL:-1.2,zR:1.2}) (arms out = top).
//                   hideSpins() in base().
// RINK52            outdoor TOWN ICE RINK in the closed-off square (TOWN x 0, z -11: ice x -2.8..2.8, z -13.2..-8.8, world x OX±2.8):
//                   glowing ice with skate scratches, white boards with a blue rail, gate gap at the front-right (TOWN x 1.6, z -8.8),
//                   'ICE RINK' arch over the gate, 4 light posts with blinking bulb strings (rinkLights(t)), SKATES hut behind, snow banks, a warm PointLight.
// SKATEB52/skatesAt(c)  a pair of white skates held by the laces in c's right hand.
// cast DAD52 (navy duffel coat, ginger side-part, glasses, moustache), MUM52 (red coat, brown bun), KID52 Mia (purple coat, white bobble... pony, white tie).
const SPINS=new Map();
function _mkSpin(){const g=new THREE.Group();const mats=[];
 [.35,.95,1.6].forEach((y,i)=>{const m=new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.5,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide});mats.push(m);
  const a=new THREE.Mesh(new THREE.TorusGeometry(.62+(i==1?.08:0),.035,6,40,Math.PI*1.3),m);a.rotation.x=Math.PI/2;a.position.y=y;const h=new THREE.Group();h.add(a);g.add(h);
  const b=new THREE.Mesh(new THREE.TorusGeometry(.5,.02,5,30,Math.PI*.8),m);b.rotation.x=Math.PI/2;b.rotation.z=Math.PI;b.position.y=y+.1;h.add(b)});
 const dm=new THREE.MeshBasicMaterial({color:0xeaf4ff,transparent:true,opacity:.35,depthWrite:false});mats.push(dm);
 const d=new THREE.Mesh(new THREE.RingGeometry(.45,.85,32),dm);d.rotation.x=-Math.PI/2;d.position.y=.03;g.add(d);g.mats=mats;g.dust=d;return g}
function spinFX(c,k,t=0,o={}){let s=SPINS.get(c);if(!s){s=_mkSpin();SC.add(s);SPINS.set(c,s)}const on=k>0.001&&c.g.visible;s.visible=on;if(!on)return;
 const sc=c.g.scale.x;s.position.set(c.g.position.x,c.g.position.y,c.g.position.z);s.scale.setScalar(sc*(.85+.15*k));
 s.children.forEach((h,i)=>{if(h.isGroup)h.rotation.y=-(t*(o.rate||14))*(1+i*.15)-i*1.9});
 s.mats.forEach((m,i)=>m.opacity=(i<3?.5:.35)*k*(o.a??1));s.dust.scale.setScalar(1+.12*Math.sin(t*9))}
function hideSpins(){SPINS.forEach(s=>s.visible=false)}
// ---- ICE RINK in the town square ----
const RLB=[];const RINK52=new THREE.Group();TOWN.add(RINK52);RINK52.position.set(0,0,-11);(function(G){
 const iceM=new THREE.MeshLambertMaterial({color:0xdaf0fb,emissive:0x2f5566,map:ctex(512,512,(c)=>{c.fillStyle='#ffffff';c.fillRect(0,0,512,512);c.strokeStyle='rgba(120,170,200,.35)';c.lineWidth=2;
   for(let i=0;i<60;i++){c.beginPath();const x=Math.random()*512,y=Math.random()*512,r=40+Math.random()*160;c.arc(x,y,r,Math.random()*6,Math.random()*6+1.2);c.stroke()}
   c.strokeStyle='rgba(220,60,60,.55)';c.lineWidth=6;c.beginPath();c.moveTo(256,0);c.lineTo(256,512);c.stroke();c.strokeStyle='rgba(60,110,220,.5)';c.beginPath();c.arc(256,256,70,0,7);c.stroke()})});
 const ice=new THREE.Mesh(new THREE.PlaneGeometry(5.6,4.4),iceM);ice.rotation.x=-Math.PI/2;ice.position.y=.04;ice.receiveShadow=true;G.add(ice);
 // boards (gate gap front-right)
 const W=0xf7f7f7,Bc=0x2f7de1;
 box(5.8,.55,.1,W,0,.28,-2.25,G);box(5.8,.07,.14,Bc,0,.57,-2.25,G,false);
 box(.1,.55,4.6,W,-2.9,.28,0,G);box(.14,.07,4.6,Bc,-2.9,.57,0,G,false);box(.1,.55,4.6,W,2.9,.28,0,G);box(.14,.07,4.6,Bc,2.9,.57,0,G,false);
 box(4.0,.55,.1,W,-.9,.28,2.25,G);box(4.0,.07,.14,Bc,-.9,.57,2.25,G,false);box(.6,.55,.1,W,2.6,.28,2.25,G);box(.6,.07,.14,Bc,2.6,.57,2.25,G,false);
 for(let i=0;i<7;i++){const ad=box(.5,.3,.02,[0xffd23f,0xff6b81,0x25d366,0x7fd1ff][i%4],-2.4+i*.62,.3,2.31,G,false)}
 // arch over the gate (gate centre x 1.6)
 box(.12,2.6,.12,0x8a5a34,1.05,1.3,2.25,G);box(.12,2.6,.12,0x8a5a34,2.15,1.3,2.25,G);
 const sg=new THREE.Mesh(new THREE.PlaneGeometry(1.7,.5),new THREE.MeshBasicMaterial({map:ctex(400,118,(c)=>{c.fillStyle='#1d3f7a';c.fillRect(0,0,400,118);c.strokeStyle='#ffffff';c.lineWidth=7;c.strokeRect(5,5,390,108);c.fillStyle='#fff';c.font='900 64px sans-serif';c.textAlign='center';c.fillText('ICE RINK',200,82)})}));
 sg.position.set(1.6,2.55,2.32);G.add(sg);
 // light posts + bulb strings
 const posts=[[-2.9,-2.25],[2.9,-2.25],[-2.9,2.25],[2.9,2.25]];posts.forEach(([x,z])=>{box(.1,3.2,.1,0x333a44,x,1.6,z,G);box(.3,.12,.3,0x333a44,x,3.2,z,G)});
 const cols=[0xff4d4d,0xffd23f,0x2ecc71,0x4aa3ff,0xff8ad8,0xffffff];
 const str=(a,b)=>{for(let i=1;i<12;i++){const u=i/12,x=a[0]+(b[0]-a[0])*u,z=a[1]+(b[1]-a[1])*u,y=3.1-Math.sin(u*Math.PI)*.45;const m=new THREE.Mesh(new THREE.SphereGeometry(.06,8,6),MB(cols[(i+RLB.length)%6]));m.position.set(x,y,z);G.add(m);RLB.push(m)}};
 str(posts[0],posts[3]);str(posts[1],posts[2]);str(posts[0],posts[1]);str(posts[2],posts[3]);
 // skates hut behind
 const hut=new THREE.Group();G.add(hut);hut.position.set(-1.6,0,-3.3);box(1.6,1.6,1.0,0x9b3d2e,0,.8,0,hut);const rf=box(1.9,.12,1.3,0xffffff,0,1.7,0,hut);rf.rotation.z=.05;box(.9,.5,.04,MB(0xffe6a8),0,1.0,.52,hut,false);
 const hs=new THREE.Mesh(new THREE.PlaneGeometry(1.0,.26),new THREE.MeshBasicMaterial({map:ctex(256,66,(c)=>{c.fillStyle='#fff6e0';c.fillRect(0,0,256,66);c.fillStyle='#9b3d2e';c.font='900 46px sans-serif';c.textAlign='center';c.fillText('SKATES',128,50)})}));hs.position.set(0,1.42,.53);hut.add(hs);
 // snow banks
 [[-3.4,0,1.2],[3.4,-.8,1.0],[-.4,-2.8,1.4],[3.3,1.6,.7]].forEach(([x,z,s])=>{const m=new THREE.Mesh(new THREE.SphereGeometry(.5,10,6),ML(0xffffff));m.scale.set(s*1.6,.35,s);m.position.set(x,.05,z);G.add(m)});
 const L=new THREE.PointLight(0xfff0d0,1.5,12);L.position.set(0,3.4,0);G.add(L);RINK52.lamp=L})(RINK52);
function rinkLights(t){RLB.forEach((b,i)=>{const on=Math.sin(t*3+i*1.3)>-.3;b.scale.setScalar(on?1.25:.7)})}
// skates in hand
const SKATEB52=new THREE.Group();SC.add(SKATEB52);(function(g){[-.07,.07].forEach(x=>{box(.1,.18,.24,0xffffff,x,-.25,.02,g);box(.02,.03,.3,0xb7bec7,x,-.35,.02,g,false);box(.01,.22,.01,0xdddddd,x,-.08,0,g,false)})})(SKATEB52);SKATEB52.visible=false;PHONES.push(SKATEB52);
function skatesAt(c){const v=new THREE.Vector3(0,-.75,.05);c.AR.localToWorld(v);SKATEB52.position.copy(v);SKATEB52.rotation.set(0,c.g.rotation.y,0);SKATEB52.scale.setScalar(c.g.scale.x);SKATEB52.visible=true}
const DAD52=mkChar({shirt:0x22406e,pants:0x3b2f2a,hair:0xb5651d,style:'side',glasses:1,mus:1,skin:0xf1c7a5,shoes:0x5a3d24});
const MUM52=mkChar({shirt:0xc0392b,pants:0x2b2f3a,hair:0x6b4a2b,style:'bun',skin:0xd9a27a,shoes:0x222222});
const KID52=mkChar({shirt:0x8e44ad,pants:0x2c3e50,hair:0x2a1a10,style:'pony',tiec:0xffffff,skin:0xd9a27a,shoes:0xffffff});
