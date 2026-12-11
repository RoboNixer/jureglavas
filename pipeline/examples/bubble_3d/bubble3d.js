// ===== 3D kit v41 (2026-12-11 12:00 'In this town' #22): forget something = you're stuck in a giant SOAP BUBBLE and you roll. Until you do it =====
// bubble(c,k,t,o)    wraps any character in a rolling iridescent soap bubble (fresnel rainbow shader with swirling bands, white highlight, rim). k 0..1 pops it in (0 hides).
//                    o.roll = distance rolled (bands rotate with it), o.bonk 0..1 = squash against a wall/post (o.bx = squash axis 'x'|'z'), o.R radius (default 1.18)
//                    The character should stand at y = .06 inside (feet on the bottom of the sphere) and walk (hamster-ball run).
// LAUNDRETTE         laundrette shopfront on the right pavement (TOWN x=4.6, z=3.4, front faces the street): mint facade, striped awning, LAUNDRETTE sign,
//                    big lit window with 3 washing machines whose drums spin (laundSpin(t)), door, soap bubbles drifting out of a vent, bench in front.
// BASKET49 / basketAt(c)  laundry basket of folded clothes held in front of c.  FBUB(j,x,y,z,p) small free-floating bubble that rises and pops at p→1.
// cast BRO49 (Uncle Marko: teal hoodie, slick black hair, stubble), MUM49 (mustard coat, black bun), KID49 (pink coat, pony, green tie), all brown skin.
const BUBV=`varying vec3 vN;varying vec3 vV;varying vec3 vP;void main(){vP=position;vec4 mv=modelViewMatrix*vec4(position,1.);vN=normalize(normalMatrix*normal);vV=normalize(-mv.xyz);gl_Position=projectionMatrix*mv;}`;
const BUBF=`uniform float uT;uniform float uA;varying vec3 vN;varying vec3 vV;varying vec3 vP;
vec3 hue(float h){return clamp(abs(mod(h*6.+vec3(0.,4.,2.),6.)-3.)-1.,0.,1.);}
void main(){float f=1.-abs(dot(normalize(vN),normalize(vV)));float fr=pow(f,2.2);
 float band=sin(vP.y*5.+vP.x*3.+uT*1.3)*.5+.5;vec3 c=mix(vec3(.75,.92,1.),hue(fract(vP.y*.45+vP.x*.25+band*.35+uT*.08)),.75);
 float a=(.07+fr*.85)*uA;gl_FragColor=vec4(c*(.55+fr*.9),a);}`;
const BUBS=new Map();
function _mkBubble(R){const g=new THREE.Group();const mat=new THREE.ShaderMaterial({vertexShader:BUBV,fragmentShader:BUBF,uniforms:{uT:{value:0},uA:{value:1}},transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide});
 const s=new THREE.Mesh(new THREE.SphereGeometry(R,40,28),mat);g.add(s);g.sph=s;g.mat=mat;
 const hl=new THREE.Mesh(new THREE.CircleGeometry(R*.2,20),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.75,depthWrite:false}));hl.scale.set(1,.6,1);g.add(hl);g.hl=hl;
 const hl2=new THREE.Mesh(new THREE.CircleGeometry(R*.07,12),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.6,depthWrite:false}));g.add(hl2);g.hl2=hl2;
 const sh=new THREE.Mesh(new THREE.CircleGeometry(R*.9,24),new THREE.MeshBasicMaterial({color:0x000000,transparent:true,opacity:.16,depthWrite:false}));sh.rotation.x=-Math.PI/2;sh.position.y=-R+.02;g.add(sh);
 return g}
function bubble(c,k,t=0,o={}){const R=o.R||1.18;let b=BUBS.get(c);if(!b){b=_mkBubble(R);SC.add(b);BUBS.set(c,b)}
 const on=k>0.001&&c.g.visible;b.visible=on;if(!on)return;c.g.updateMatrixWorld(true);const s=c.g.scale.x;
 b.position.set(c.g.position.x,c.g.position.y-(o.y||0)+R*s-.02,c.g.position.z);
 const e=k<1?(1+Math.sin(k*Math.PI)*.3)*k:1;let sx=e,sy=e,sz=e;const bk=o.bonk||0;
 if(bk>0&&bk<1){const q=Math.sin(bk*Math.PI)*Math.exp(-bk*2)*.35;sy*=1+q*.4;if(o.bx=='z')sz*=1-q;else sx*=1-q}
 const wob=.025*Math.sin(t*7);b.scale.set(s*sx*(1+wob),s*sy*(1-wob),s*sz*(1+wob*.5));
 b.sph.rotation.set((o.roll||0)/R*Math.cos(c.g.rotation.y),t*.15,-(o.roll||0)/R*Math.sin(c.g.rotation.y));b.mat.uniforms.uT.value=t;b.mat.uniforms.uA.value=o.a??1;
 // highlights face the camera: place them on the camera-facing upper-left of the sphere
 const v=new THREE.Vector3().subVectors(CAM.position,b.position).normalize();const up=new THREE.Vector3(0,1,0),rt=new THREE.Vector3().crossVectors(v,up).normalize();
 const hp=v.clone().multiplyScalar(R*.93).add(up.clone().multiplyScalar(R*.38)).add(rt.clone().multiplyScalar(-R*.32));b.hl.position.copy(hp);b.hl.lookAt(CAM.position);
 b.hl2.position.copy(v.clone().multiplyScalar(R*.9).add(up.clone().multiplyScalar(R*.12)).add(rt.clone().multiplyScalar(-R*.52)));b.hl2.lookAt(CAM.position)}
function hideBubbles(){BUBS.forEach(b=>b.visible=false)}
// small free bubbles (decor + 'tiny bubble pops' gag)
const FB=[];for(let j=0;j<10;j++){const g=_mkBubble(.22);g.children[3].visible=false;SC.add(g);g.visible=false;FB.push(g);PHONES.push(g)}
function FBUB(j,x,y,z,p,t=0){const g=FB[j];if(p<=0||p>=1){g.visible=false;return}g.visible=true;g.position.set(x+Math.sin(p*9+j)*.15,y+p*.9,z);const e=p>.9?1+(p-.9)*4:1;g.scale.setScalar(e*(p<.08?p/.08:1));g.mat.uniforms.uT.value=t+j;
 g.hl.position.set(-.06,.1,.2);g.hl2.position.set(-.12,.02,.2);g.mat.uniforms.uA.value=p>.9?1-(p-.9)*10:1}
// LAUNDRETTE shopfront
const LDRUMS=[];const LAUNDRETTE=new THREE.Group();TOWN.add(LAUNDRETTE);LAUNDRETTE.position.set(4.6,0,3.4);LAUNDRETTE.rotation.y=-Math.PI/2;LAUNDRETTE.vents=[];(function(G){
 box(3.6,2.9,1.4,0x7fd1b9,0,1.45,-.7,G);box(3.8,.18,1.5,0xf4efe6,0,2.95,-.65,G);
 // big window (lit interior) with 3 machines
 box(2.5,1.35,.04,MB(0xfff3d6),-.3,1.25,.02,G,false);box(2.62,.08,.08,0xf4efe6,-.3,1.95,.04,G,false);box(2.62,.08,.08,0xf4efe6,-.3,.55,.04,G,false);
 for(let i=0;i<3;i++){const x=-1.12+i*.82;box(.68,.86,.05,0xf7f7f7,x,1.05,.05,G,false);box(.6,.1,.02,0xd9dde2,x,1.38,.08,G,false);
  const ring=new THREE.Mesh(new THREE.TorusGeometry(.24,.045,8,24),ML(0xb7bec7));ring.position.set(x,.98,.09);G.add(ring);
  const dr=new THREE.Mesh(new THREE.CircleGeometry(.22,24),new THREE.MeshBasicMaterial({map:ctex(128,128,(c)=>{c.fillStyle='#4aa3df';c.fillRect(0,0,128,128);const cols=['#ff6b81','#ffd23f','#ffffff','#2ecc71','#9b59b6'];
   for(let q=0;q<9;q++){c.fillStyle=cols[q%5];c.beginPath();c.ellipse(30+((q*37)%70),30+((q*53)%70),18,10,q,0,7);c.fill()}c.fillStyle='rgba(255,255,255,.35)';c.beginPath();c.arc(64,64,64,3.6,5.2);c.lineTo(64,64);c.fill()})}));
  dr.position.set(x,.98,.1);G.add(dr);LDRUMS.push(dr)}
 // door
 box(.66,1.75,.05,0x2f6f5e,1.35,.88,.03,G,false);box(.44,.8,.02,MB(0xfff3d6),1.35,1.2,.07,G,false);box(.05,.2,.06,0xf2c94c,1.12,.95,.09,G,false);
 // awning stripes
 for(let i=0;i<9;i++){const a=box(.4,.06,.75,i%2?0xffffff:0x1f8f74,-1.6+i*.4,2.18,.36,G,false);a.rotation.x=.38}
 // sign
 const sg=new THREE.Mesh(new THREE.PlaneGeometry(3.0,.55),new THREE.MeshBasicMaterial({map:ctex(640,118,(c)=>{c.fillStyle='#1f5f50';c.fillRect(0,0,640,118);c.strokeStyle='#fff';c.lineWidth=8;c.strokeRect(6,6,628,106);c.fillStyle='#fff';c.font='900 70px sans-serif';c.textAlign='center';c.fillText('LAUNDRETTE',320,84)})}));
 sg.position.set(0,2.58,.04);G.add(sg);
 // vent + bench
 box(.3,.22,.1,0xcfd6dc,1.35,2.45,.05,G,false);
 const bn=new THREE.Group();G.add(bn);bn.position.set(-.4,0,.95);box(1.6,.08,.42,0x8a5a34,0,.48,0,bn);box(1.6,.36,.06,0x8a5a34,0,.78,-.2,bn);[-.7,.7].forEach(x=>{box(.06,.48,.4,0x333333,x,.24,0,bn)});
 // laundry basket by the door
 const bk=new THREE.Group();G.add(bk);bk.position.set(.75,0,.55);box(.5,.32,.36,0xffffff,0,.16,0,bk);box(.42,.1,.3,0xff6b81,0,.34,0,bk,false);box(.3,.06,.24,0x4aa3df,.04,.41,0,bk,false)})(LAUNDRETTE);
function laundSpin(t){LDRUMS.forEach((d,i)=>d.rotation.z=-t*(5+i*1.3))}
// basket carried in front
const BASKET49=new THREE.Group();SC.add(BASKET49);(function(g){box(.62,.34,.42,0xffffff,0,0,0,g);for(let i=0;i<5;i++)box(.6,.02,.02,0xdddddd,0,-.12+i*.06,.215,g,false);box(.54,.1,.36,0xff6b81,0,.2,0,g,false);box(.4,.08,.3,0xffd23f,.02,.28,0,g,false);box(.3,.06,.24,0x4aa3df,-.04,.34,0,g,false)})(BASKET49);
BASKET49.visible=false;PHONES.push(BASKET49);
function basketAt(c){const v=new THREE.Vector3(0,.95,.42);c.g.localToWorld(v);BASKET49.position.copy(v);BASKET49.rotation.set(0,c.g.rotation.y,0);BASKET49.scale.setScalar(c.g.scale.x);BASKET49.visible=true}
const BRO49=mkChar({shirt:0x16a3a0,pants:0x2c3340,hood:1,hair:0x15100c,style:'slick',stubble:1,skin:0xa86b45,shoes:0xffffff});
const MUM49=mkChar({shirt:0xe1a12a,pants:0x2b2f3a,hair:0x15100c,style:'bun',skin:0xa86b45,shoes:0x5a1f2a});
const KID49=mkChar({shirt:0xff6b81,pants:0x2c3e50,hair:0x3a2414,style:'pony',tiec:0x25d366,skin:0xa86b45,shoes:0xffd23f});
