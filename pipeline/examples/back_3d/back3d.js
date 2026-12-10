// ===== 3D kit v36 (2026-12-10 12:00 'In this town' #20): forget something = you walk BACKWARDS, beeping like a reversing truck. Until you do it =====
// beacon(c,on,t)     amber rotating beacon on top of a character's head (built lazily per character, flashes + glow halo); on=0 hides it
// backP(c,o)         P() for a reverse-walker: o.ry = where the body FACES, o.dir = unit [dx,dz] it actually MOVES (opposite of facing), o.d = distance along it; leans back, arms forward for balance, beacon on
// BEEPS              screen-space 'BEEP' word pops over a world point: beepTxt(xyz,t,phase)
// POSTBOX            red pillar post box (TOWN coords x=-3.6, z=4.2, left pavement) with slot, 'POST' plate, crown cap; postAt(x,z) moves it (TOWN-local)
// CARDS              fan of Christmas-card envelopes (red / green / white, gold seals); cardsIn(c,{dy,dz,s}) held in front of the chest; cardsTo(p,from,to) flies the stack into the slot
// DANCESIGN          'DANCE SCHOOL' facade sign + A-board 'MOONWALK CLASS TODAY!' (TOWN x=-6.84, z=-3, faces +x) for callbacks
// cast DAD36 (navy duffel coat, ginger side hair + stubble), GRAN36 (red coat, white bun, glasses), MUM36 (teal coat, long dark hair), ELLA (kid, yellow coat, pony + red tie), TEACH36 (purple top, black slick hair, belt)
const BEAC=new Map();
function beacon(c,on,t=0){let b=BEAC.get(c);if(!b){b=new THREE.Group();c.hd.add(b);b.position.set(0,.88,0);
  box(.2,.06,.2,0x333333,0,0,0,b,false);const dome=new THREE.Mesh(new THREE.SphereGeometry(.12,10,8,0,Math.PI*2,0,Math.PI/2),new THREE.MeshBasicMaterial({color:0xffa31a}));dome.position.y=.03;b.add(dome);
  const halo=new THREE.Mesh(new THREE.SphereGeometry(.3,12,10),new THREE.MeshBasicMaterial({color:0xffb030,transparent:true,opacity:.0,blending:THREE.AdditiveBlending,depthWrite:false}));halo.position.y=.08;b.add(halo);
  const fin=box(.04,.1,.16,0xfff2c0,0,.08,0,b,false);b.dome=dome;b.halo=halo;b.fin=b.children[b.children.length-1];BEAC.set(c,b)}
 b.visible=!!on;if(!on)return;const f=.5+.5*Math.sin(t*14);b.dome.material.color.setHex(f>.5?0xffc23a:0xb35a00);b.halo.material.opacity=.15+.35*f;b.halo.scale.setScalar(.8+.5*f);b.fin.rotation.y=t*9;if(typeof on=='number')b.scale.setScalar(on)}
function backP(c,o){const d=o.d||0,dir=o.dir||[0,-1];const oo=Object.assign({},o,{x:(o.x||0)+dir[0]*d,z:(o.z||0)+dir[1]*d,lean:-.12,aL:o.aL??(-1.1+Math.sin((o.walk||0)*9)*.15),aR:o.aR??(-1.1-Math.sin((o.walk||0)*9)*.15),face:o.face||'wide:o'});
 P(c,oo);if(o.walk!=null){const sw=Math.sin(o.walk*(o.wsp||9))*.55;c.LL.rotation.x=-sw;c.LR.rotation.x=sw}beacon(c,o.beacon??1,o.t||0);return [oo.x,oo.z]}
function beepTxt(xyz,t,ph=0,col='#ffb030'){const k=((t*1.43+ph)%1);if(k>.45)return;const v=new THREE.Vector3(xyz[0],xyz[1],xyz[2]).project(CAM);if(v.z>1)return;const x=(v.x*.5+.5)*1080,y=(-v.y*.5+.5)*1920;
 UI();X.save();X.translate(C(x,230,850),C(y-40-k*90,330,1300));X.rotate(-.12+ph*.2);const s=.7+eo(C(k/.12))*.4;X.scale(s,s);X.globalAlpha=1-C((k-.3)/.15);txt('BEEP',0,0,50,col,10,'900 ');X.restore()}
const POSTBOX=new THREE.Group();TOWN.add(POSTBOX);POSTBOX.position.set(-3.6,0,4.2);(function(G){const R=0xc8102e;const body=new THREE.Mesh(new THREE.CylinderGeometry(.34,.38,1.3,16),ML(R));body.position.y=.75;body.castShadow=true;G.add(body);
 const cap=new THREE.Mesh(new THREE.SphereGeometry(.4,16,8,0,Math.PI*2,0,Math.PI/2),ML(R));cap.position.y=1.42;cap.castShadow=true;G.add(cap);cyl(.42,.08,0xa50d26,0,1.42,0,G,16);cyl(.42,.12,0x222222,0,.06,0,G,16);
 box(.36,.05,.06,0x111111,0,1.18,.36,G,false);const pl=new THREE.Mesh(new THREE.PlaneGeometry(.42,.3),new THREE.MeshBasicMaterial({map:ctex(128,90,(c)=>{c.fillStyle='#f2d16b';c.fillRect(0,0,128,90);c.fillStyle='#8a0b1f';c.font='900 40px sans-serif';c.textAlign='center';c.fillText('POST',64,58)})}));pl.position.set(0,.85,.375);G.add(pl);
 const sn=new THREE.Mesh(new THREE.SphereGeometry(.36,12,6,0,Math.PI*2,0,Math.PI/3),ML(0xffffff));sn.position.y=1.47;G.add(sn)})(POSTBOX);
function postAt(x,z){POSTBOX.position.set(x,0,z)}
const CARDS=new THREE.Group();SC.add(CARDS);(function(G){[[0xc0392b,-.12,0,.2],[0x1e8449,0,.05,0],[0xfdf6e3,.12,.1,-.2],[0xc0392b,.04,.15,.1],[0x1e8449,-.06,.2,-.1]].forEach(([c,x,y,r])=>{const e=new THREE.Group();G.add(e);e.position.set(x,y,0);e.rotation.z=r;
 box(.34,.24,.02,c,0,0,0,e,false);box(.08,.08,.024,0xf2c94c,0,.02,.002,e,false)});G.visible=false})(CARDS);PHONES.push(CARDS);
function cardsIn(c,o={}){c.g.updateMatrixWorld(true);const v=new THREE.Vector3(0,o.dy??1.05,o.dz??.38);c.g.localToWorld(v);CARDS.visible=true;CARDS.position.copy(v);CARDS.rotation.set(0,c.g.rotation.y,0);CARDS.scale.setScalar((o.s||1)*c.g.scale.y)}
function cardsTo(p,from,to){CARDS.visible=p<1;const e=eio(C(p));CARDS.position.set(lerp(from[0],to[0],e),lerp(from[1],to[1],e)+Math.sin(e*Math.PI)*.4,lerp(from[2],to[2],e));CARDS.scale.setScalar(lerp(1,.35,e));CARDS.rotation.set(0,0,e*.6)}
const DANCESIGN=new THREE.Group();TOWN.add(DANCESIGN);DANCESIGN.position.set(-6.84,0,-3);(function(G){const sg=new THREE.Mesh(new THREE.PlaneGeometry(3.4,.8),new THREE.MeshBasicMaterial({map:ctex(512,120,(c)=>{const g=c.createLinearGradient(0,0,512,0);g.addColorStop(0,'#6c2bd9');g.addColorStop(1,'#e0409a');c.fillStyle=g;c.fillRect(0,0,512,120);c.fillStyle='#fff';c.font='900 62px sans-serif';c.textAlign='center';c.fillText('DANCE SCHOOL',256,82)})}));
 sg.rotation.y=Math.PI/2;sg.position.set(.03,3.0,0);G.add(sg);
 const ab=new THREE.Group();G.add(ab);ab.position.set(1.4,0,1.2);ab.rotation.y=Math.PI/2-.35;const bd=new THREE.Mesh(new THREE.PlaneGeometry(.9,1.1),new THREE.MeshBasicMaterial({map:ctex(180,220,(c)=>{c.fillStyle='#1d1d2b';c.fillRect(0,0,180,220);c.strokeStyle='#c9a27e';c.lineWidth=10;c.strokeRect(5,5,170,210);c.fillStyle='#fff';c.font='900 30px sans-serif';c.textAlign='center';c.fillText('MOONWALK',90,70);c.fillText('CLASS',90,108);c.fillStyle='#ffd23f';c.font='900 26px sans-serif';c.fillText('TODAY!',90,150);c.fillStyle='#ff7bb5';c.fillText('⏪ ⏪ ⏪',90,190)})}));
 bd.position.set(0,.7,.06);bd.rotation.x=-.12;ab.add(bd);box(.92,.04,.04,0x8a5a30,0,1.27,.02,ab,false);box(.04,1.3,.04,0x8a5a30,-.44,.65,-.1,ab,false);box(.04,1.3,.04,0x8a5a30,.44,.65,-.1,ab,false);
 [[0,1.0,0xff7bb5],[.6,1.0,0xffd23f],[-.6,1.0,0x6fd3ff]].forEach(([z,y,c])=>{const s=new THREE.Mesh(new THREE.SphereGeometry(.07,8,6),new THREE.MeshBasicMaterial({color:c}));s.position.set(.05,2.45,z);G.add(s)})})(DANCESIGN);
const DAD36=mkChar({shirt:0x22305a,pants:0x3a3f4a,hair:0xc4622d,style:'side',stubble:1,skin:0xf3cfb0,shoes:0x5a3d24});
const GRAN36=mkChar({shirt:0xc0392b,pants:0x4a3f55,hair:0xf2f2f2,style:'bun',glasses:1,skin:0xf0cdb0,shoes:0x3a2a1a});
const MUM36=mkChar({shirt:0x13a89e,pants:0x2b2f3a,skin:0xc68a5e,shoes:0x8e3b2f});addLong(MUM36,0x1a1410);
const ELLA=mkChar({shirt:0xf2c12e,pants:0x2c3e50,hair:0x3b2416,style:'pony',tiec:0xd62839,skin:0xf1c6a5,shoes:0xd62839});
const TEACH36=mkChar({shirt:0x7d3cc8,pants:0x1d1d2b,hair:0x111111,style:'slick',belt:1,skin:0x8d5a3b,shoes:0xffffff});
