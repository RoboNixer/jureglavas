// ===== 3D kit v25 (2026-12-06 20:00 'In this town' #13): forget something = a GIANT one floats over your head until you do it =====
// mkCookie(burnt,par)    low-poly cookie (faceted disc + chocolate chips + a bite); burnt = charred black-brown
// GIANT = {cookie (burnt), milk (giant carton), bin (giant wheelie bin), gift (giant present)}: floating giant props, hidden by begin3d
// giantOver(g,c,t,p,{h,s,spin}) floats giant prop g over character c's head (springs in with p 0..1, bobs + turns slowly)
// smoke3(x,y,z,t,a)      rising grey smoke puffs (8-puff pool) above a burnt thing / a chimney
// TRAY3 + trayAt(c,t,{n})  baking tray of 6 golden cookies held in both hands in front of c (steam wisps)
// CROIS + croisAt(x,y,z,t,s) giant golden croissant (the bakery's sign gag)
// apron3(c,col)          kitchen apron on any character; cast GRAN13 (white bun, glasses, raspberry cardigan, apron) + IVO (kid, red beanie)
function mkCookie(burnt,par){const g=new THREE.Group();(par||SC).add(g);const base=burnt?0x3b2416:0xd9a05b,chip=burnt?0x140a05:0x4a2a17;
 const d=new THREE.Mesh(new THREE.CylinderGeometry(1,1,.26,11),ML(base));d.castShadow=true;g.add(d);
 const top=new THREE.Mesh(new THREE.CylinderGeometry(.82,1,.06,11),ML(burnt?0x2a170c:0xe6b46e));top.position.y=.16;g.add(top);
 for(let i=0;i<9;i++){const a=i*2.4,r=.25+rnd(i+5)*.5;box(.17,.1,.15,chip,Math.cos(a)*r,.2,Math.sin(a)*r,g,false).rotation.y=a}
 const bite=new THREE.Mesh(new THREE.CylinderGeometry(.34,.34,.4,8),ML(0x000000));bite.visible=false;g.add(bite);return g}
const GIANT={cookie:mkCookie(1),milk:mkMilk(null,7),bin:mkBin(0x2e7d32),gift:new THREE.Group()};SC.add(GIANT.gift);
(function(g){box(1.4,1.1,1.4,0xd62839,0,0,0,g);box(1.46,1.16,.24,0xffd23f,0,0,0,g,false);box(.24,1.16,1.46,0xffd23f,0,0,0,g,false);
 const b1=box(.5,.3,.14,0xffd23f,-.22,.68,0,g,false);b1.rotation.z=.5;const b2=box(.5,.3,.14,0xffd23f,.22,.68,0,g,false);b2.rotation.z=-.5})(GIANT.gift);
GIANT.bin.scale.set(2.2,2.2,2.2);
Object.values(GIANT).forEach(o=>{o.visible=false;PHONES.push(o)});
function giantOver(g,c,t,p,o={}){if(p<=0){g.visible=false;return}const v=new THREE.Vector3();c.hd.getWorldPosition(v);const k=spring(p)*(o.s||1);g.visible=true;
 g.position.set(v.x,v.y+(o.h||2.0)+Math.sin(t*2.1+(o.ph||0))*.12,v.z);g.scale.setScalar(k*(o.base||1));g.rotation.set(o.tilt!=null?o.tilt:.35,t*(o.spin!=null?o.spin:.5),Math.sin(t*1.3)*.08)}
GIANT.milk.userData.base=7;GIANT.bin.userData.base=2.2;
const SMK=[];for(let i=0;i<8;i++){const m=new THREE.Mesh(new THREE.IcosahedronGeometry(.3,0),new THREE.MeshLambertMaterial({color:0x6d6d72,transparent:true,opacity:.7}));m.visible=false;SC.add(m);SMK.push(m);PHONES.push(m)}
function smoke3(x,y,z,t,a=1){SMK.forEach((m,i)=>{const q=((t*.45+i/8)%1);m.visible=a>0;m.position.set(x+Math.sin(i*1.7+t)*.25*q*3,y+q*2.4,z+Math.cos(i*2.3)*.2);m.scale.setScalar((.5+q*1.6)*a);m.material.opacity=.7*(1-q)*a})}
const TRAY3=new THREE.Group();SC.add(TRAY3);(function(g){box(.7,.04,.5,0x9aa3ad,0,0,0,g);box(.74,.06,.04,0x7c858f,0,.02,.25,g);box(.74,.06,.04,0x7c858f,0,.02,-.25,g);
 for(let i=0;i<6;i++){const ck=new THREE.Mesh(new THREE.CylinderGeometry(.09,.1,.04,9),ML(0xe0a85e));ck.position.set(-.22+(i%3)*.22,.04,-.11+Math.floor(i/3)*.22);g.add(ck);box(.03,.02,.03,0x4a2a17,ck.position.x+.02,.065,ck.position.z,g,false)}})(TRAY3);
TRAY3.visible=false;PHONES.push(TRAY3);
function trayAt(c,t){const v=new THREE.Vector3(0,1.02,.42);c.g.localToWorld(v);TRAY3.position.copy(v);TRAY3.rotation.set(0,c.g.rotation.y,0);TRAY3.scale.setScalar(c.g.scale.x);TRAY3.visible=true;
 smoke3(v.x,v.y+.1,v.z,t,.22)}
const CROIS=new THREE.Group();SC.add(CROIS);(function(g){const m=new THREE.Mesh(new THREE.TorusGeometry(1,.42,6,9,Math.PI*1.25),ML(0xdf9a45));m.rotation.z=-Math.PI*.12;g.add(m);
 for(let i=0;i<5;i++){const s=new THREE.Mesh(new THREE.TorusGeometry(1,.45,4,2,.08),ML(0xb8742e));s.rotation.z=-Math.PI*.12+.35+i*.62;g.add(s)}})(CROIS);CROIS.visible=false;PHONES.push(CROIS);
function croisAt(x,y,z,t,s=1){CROIS.visible=true;CROIS.position.set(x,y+Math.sin(t*2)*.1,z);CROIS.scale.setScalar(s);CROIS.rotation.set(0,Math.PI/2+Math.sin(t*.8)*.25,0)}
function apron3(c,col){box(.5,.62,.03,col,0,1.02,.19,c.body,false);box(.66,.06,.03,col,0,1.33,.18,c.body,false)}
const GRAN13=mkChar({shirt:0xb03a5b,pants:0x4a4f63,hair:0xeeeeee,style:'bun',glasses:1,skin:0xf2c9a8,shoes:0x6b3e1f});apron3(GRAN13,0xfff6e8);
const IVO=mkChar({shirt:0x2e86c1,pants:0x2c3e50,hair:0x7a4a1a,style:'spiky',skin:0xc98e62,shoes:0xe74c3c});(function(){box(.6,.22,.54,0xd62828,0,.7,0,IVO.hd);box(.18,.16,.18,0xffffff,0,.88,0,IVO.hd)})();
