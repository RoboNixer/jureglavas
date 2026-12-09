// ===== 3D kit v32 (2026-12-09 12:00 'In this town' #18): forget something = you GROW. Huge. Until you do it =====
// growK(k)            size factor 1..GMAX with an elastic overshoot (k 0..1)
// giantP(c,o)         P() for a giant: o.gs = size; heavy slow walk (o.walk) + squash on each footfall; returns the footfall 0..1 (use for stompShake)
// stompShake(t,a)     camera offset [dx,dy,dz] for heavy footsteps (add to a cam3 position)
// BOOKS               stack of 3 library books (spines + white page edges); books(c,{dy,dz}) carries it in front of a character's chest (scales with the character)
// BOOKDROP            blue metal 'BOOK RETURN' box with a slot (town pavement, right side, x=OX+4.4, z=2.2); bookDrop(p) slides BOOKS into the slot
// LIBSIGN             'LIBRARY' facade sign + arched green door + book posters on the right house at town z=1 (front x=OX+6.88, faces -x)
// cast GPA21 (white side hair, glasses, white moustache-beard, brown cardigan), NORA (kid, red coat, black pony with green tie)
const GMAX=3.6;
function growK(k){k=C(k);if(k<=0)return 1;return 1+(GMAX-1)*(1-Math.exp(-k*5)*Math.cos(k*9))}
function giantP(c,o){const s=o.gs||1,oo=Object.assign({},o);oo.s=s;let ff=0;if(o.walk!=null){const w=o.walk*1.6;ff=Math.pow(Math.abs(Math.cos(w*Math.PI)),8);oo.walk=null;
 const sw=Math.sin(w*Math.PI);P(c,oo);c.LL.rotation.x=sw*.5;c.LR.rotation.x=-sw*.5;if(oo.aL==null)c.AL.rotation.x=-sw*.35;if(oo.aR==null)c.AR.rotation.x=sw*.35;c.g.position.y+=Math.abs(sw)*.06*s}else P(c,oo);
 if(ff>.5){const e=(ff-.5)*.06;c.g.scale.set(s*(1+e),s*(1-e),s*(1+e))}return ff}
function stompShake(t,a){return[Math.sin(t*61)*.05*a,Math.abs(Math.sin(t*47))*.08*a,Math.cos(t*53)*.04*a]}
const BOOKS=new THREE.Group();SC.add(BOOKS);(function(G){[[0xc0392b,0,.0],[0x1f6fb2,.03,.11],[0x2e8b57,-.02,.22]].forEach(([c,dx,y],i)=>{const b=new THREE.Group();G.add(b);b.position.set(dx,y,0);b.rotation.y=(i-1)*.12;
 box(.5,.1,.36,c,0,.05,0,b);box(.47,.08,.02,0xfdf6e3,0,.05,.18,b,false);box(.02,.08,.33,0xfdf6e3,.25,.05,0,b,false);box(.05,.102,.37,0xf2d16b,-.18,.05,0,b,false)});G.visible=false})(BOOKS);PHONES.push(BOOKS);
function books(c,o={}){c.g.updateMatrixWorld(true);const v=new THREE.Vector3(0,o.dy??.92,o.dz??.42);c.g.localToWorld(v);BOOKS.visible=true;BOOKS.position.copy(v);BOOKS.rotation.set(0,c.g.rotation.y,0);BOOKS.scale.setScalar(c.g.scale.y)}
const BOOKDROP=new THREE.Group();TOWN.add(BOOKDROP);BOOKDROP.position.set(4.4,0,2.2);(function(G){box(.9,1.15,.8,0x1f5fa8,0,.72,0,G);const top=new THREE.Mesh(new THREE.CylinderGeometry(.45,.45,.8,14,1,false,0,Math.PI),ML(0x1f5fa8));top.rotation.set(Math.PI/2,0,Math.PI/2);top.position.y=1.3;top.castShadow=true;G.add(top);
 box(.05,.1,.6,0x0d2a4a,-.46,1.12,0,G,false);[-.3,.3].forEach(z=>box(.12,.14,.12,0x333333,0,.07,z,G));
 const lab=new THREE.Mesh(new THREE.PlaneGeometry(.66,.42),new THREE.MeshLambertMaterial({map:ctex(256,160,(c)=>{c.fillStyle='#ffffff';c.fillRect(0,0,256,160);c.fillStyle='#1f5fa8';c.font='900 52px sans-serif';c.textAlign='center';c.fillText('BOOK',128,66);c.fillText('RETURN',128,126)})}));
 lab.rotation.y=-Math.PI/2;lab.position.set(-.46,.72,0);G.add(lab)})(BOOKDROP);
const LIBSIGN=new THREE.Group();TOWN.add(LIBSIGN);LIBSIGN.position.set(6.84,0,1);(function(G){const sg=new THREE.Mesh(new THREE.PlaneGeometry(3.6,.8),new THREE.MeshBasicMaterial({map:ctex(512,112,(c)=>{c.fillStyle='#24413a';c.fillRect(0,0,512,112);c.strokeStyle='#f2d16b';c.lineWidth=6;c.strokeRect(6,6,500,100);c.fillStyle='#f2d16b';c.font='900 70px serif';c.textAlign='center';c.fillText('LIBRARY',256,82)})}));
 sg.rotation.y=-Math.PI/2;sg.position.set(-.02,3.0,0);G.add(sg);box(.06,1.9,1.2,0x2e6b4f,-.02,.95,-1.4,G);box(.07,.1,1.3,0xf2d16b,-.03,1.9,-1.4,G,false);
 [[-.9,0xe74c3c],[.5,0x3498db],[1.6,0xf39c12]].forEach(([z,c])=>{box(.05,.7,.5,0xfdf6e3,-.03,1.5,z,G,false);box(.06,.4,.3,c,-.04,1.55,z,G,false)})})(LIBSIGN);
const GPA21=mkChar({shirt:0x8b5a2b,pants:0x3d4552,hair:0xf0f0f0,style:'side',glasses:1,skin:0xe8b48f,shoes:0x4a2f1f});addBeard(GPA21,0xf0f0f0);
const NORA=mkChar({shirt:0xd62839,pants:0x2c3e50,hair:0x1a1410,style:'pony',tiec:0x3ddc84,skin:0x6b4226,shoes:0xffd23f});
