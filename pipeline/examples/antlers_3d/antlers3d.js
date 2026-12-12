// ===== 3D kit v48 (2026-12-12 20:00 'In this town' #25): forget something = you grow REINDEER ANTLERS. Until you do it =====
// antlers(c,size,t,o)  reindeer antlers on ANY character's head (call AFTER P(c,...)). size 0..2.4 (1 = normal reindeer, 2+ = huge,
//                      grows by days), o: {nose:1 (glowing red nose), lights:1 (blinking fairy bulbs on the tines), wob:1 (springy sway),
//                      grow:0..1 (spring 'boing' scale-in: pass a progress to animate sprouting)}. hideAntlers() is automatic in begin3d.
// BOWL3 + bowlAt(x,z,fill,o)  cat food bowl on the ground (fill 0..1 = biscuit mound, o.pour:t = biscuits falling in from above).
// catPlain()           hides the saddle/stirrups of shrink3d's CAT so it is an ordinary orange cat again (call once).
// Cast LUKA48 (teen, blue hoodie, spiky dark hair) + SIS48 (little sister, yellow, pony).
const ANTL=new Map();
function _mkAntl(c){const g=new THREE.Group();c.hd.add(g);g.position.set(0,.66,0);const BR=0x8a5a2e,TP=0xc89a62;
 const side=s=>{const a=new THREE.Group();a.position.set(s*.17,0,0);g.add(a);
  const beam=new THREE.Group();beam.rotation.z=-s*.42;a.add(beam);box(.07,.46,.07,BR,0,.23,0,beam);
  const up=new THREE.Group();up.position.y=.44;up.rotation.z=s*.55;beam.add(up);box(.06,.36,.06,BR,0,.18,0,up);box(.07,.07,.07,TP,0,.37,0,up,false);
  [[.16,-s*.9,.24],[.3,s*1.0,.2],[.12,s*1.25,.15]].forEach(([y,rz,h],i)=>{const tn=new THREE.Group();tn.position.y=y;tn.rotation.z=rz;(i==2?up:beam).add(tn);box(.05,h,.05,BR,0,h/2,0,tn);box(.06,.06,.06,TP,0,h,0,tn,false)});
  a.bulbs=[];[[beam,.46],[up,.38],[beam,.2]].forEach(([par,y],i)=>{const b=new THREE.Mesh(new THREE.SphereGeometry(.035,8,6),new THREE.MeshBasicMaterial({color:[0xff4d4d,0xffd23f,0x3ddc84][i]}));b.position.set(s*.05,y,.05);par.add(b);a.bulbs.push(b)});
  return a};
 g.sides=[side(-1),side(1)];
 const n=new THREE.Mesh(new THREE.SphereGeometry(.075,12,10),new THREE.MeshBasicMaterial({color:0xff2a2a}));n.position.set(0,.26,.26);c.hd.add(n);g.nose=n;
 const halo=new THREE.Mesh(new THREE.SphereGeometry(.13,12,10),new THREE.MeshBasicMaterial({color:0xff5050,transparent:true,opacity:.25,depthWrite:false}));n.add(halo);g.halo=halo;
 ANTL.set(c,g);return g}
function antlers(c,size,t,o={}){const g=ANTL.get(c)||_mkAntl(c);const gr=o.grow!=null?spring(C(o.grow)):1;const s=size*gr;g.visible=s>.02;g.nose.visible=!!o.nose&&s>.02;
 g.scale.setScalar(Math.max(s,.001));const w=(o.wob==null?1:o.wob);g.rotation.z=Math.sin(t*5.5)*.05*w;g.rotation.x=Math.sin(t*4.1)*.03*w;
 g.sides.forEach((a,i)=>{a.rotation.z=Math.sin(t*6+i)*.03*w;a.bulbs.forEach((b,j)=>b.visible=!!o.lights&&Math.sin(t*6+j*2.1+i)>-.2)});
 if(g.nose.visible){const k=1+Math.sin(t*7)*.12;g.halo.scale.setScalar(k);g.halo.material.opacity=.18+.12*(Math.sin(t*7)+1)/2}}
function hideAntlers(){ANTL.forEach(g=>{g.visible=false;g.nose.visible=false})}
const BOWL3=new THREE.Group();SC.add(BOWL3);(function(g){const bw=new THREE.Mesh(new THREE.CylinderGeometry(.2,.15,.09,16,1,true),ML(0x2e86de));bw.position.y=.045;bw.material.side=THREE.DoubleSide;g.add(bw);
 const bt=new THREE.Mesh(new THREE.CylinderGeometry(.15,.15,.02,16),ML(0x1f5f9e));bt.position.y=.01;g.add(bt);
 const rim=new THREE.Mesh(new THREE.TorusGeometry(.2,.018,6,20),ML(0x5dade2));rim.rotation.x=Math.PI/2;rim.position.y=.09;g.add(rim);
 const fd=new THREE.Group();g.add(fd);g.food=fd;for(let i=0;i<22;i++){const a=i*2.4,r=.03+((i*37)%10)/80;box(.045,.03,.045,i%3?0x9b5b2b:0xc27a3a,Math.cos(a)*r,.04+((i*13)%5)/60,Math.sin(a)*r,fd,false)}
 g.fall=[];for(let i=0;i<8;i++){const b=box(.04,.03,.04,0xa8652f,0,0,0,g,false);g.fall.push(b)}
 g.visible=false;PHONES.push(g)})(BOWL3);
function bowlAt(x,z,fill,o={}){const g=BOWL3;g.visible=true;g.position.set(x,0,z);g.scale.setScalar(o.s||1);g.food.visible=fill>.02;g.food.scale.set(1,Math.max(.01,fill)*1.6,1);
 g.fall.forEach((b,i)=>{const on=o.pour!=null;b.visible=on;if(on){const q=(o.pour*1.6+i/8)%1;b.position.set(Math.sin(i*2.3)*.06,.9-q*.85,Math.cos(i*1.7)*.06)}})}
function catPlain(){CAT.body.children.forEach(m=>{if(m.material&&m.material.color){const h=m.material.color.getHex();if(h==0xc0392b||h==0x8e1f1f||h==0x333333)m.visible=false}})}
catPlain();
const LUKA48=mkChar({shirt:0x2b6cb0,pants:0x2c3e50,hood:1,hair:0x2a1a10,style:'spiky',skin:0xc68642,shoes:0xf2f2f2});
const SIS48=mkChar({shirt:0xf1c40f,pants:0x6c5ce7,hair:0x3a2414,style:'pony',tiec:0xe84393,skin:0xc68642,shoes:0xe84393});
const _b3a=begin3d;begin3d=function(s,o){hideAntlers();return _b3a(s,o)};
