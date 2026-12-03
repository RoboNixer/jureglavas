// ===== 3D kit v6 (2026-12-01 'In this town' #2): personal RAIN CLOUDS, wheelie bin, umbrella kiosk, cast PAPA / LILA / USELL =====
// putCloud(i,x,y,z,{s,dark,rain,t,pop}) places pool cloud i (24 in the pool); pop 0..1 = burst (swell + fade). cloudStack(c,n,t,o) stacks n clouds above a character's head
const CLOUDS=[];(function(){const geo=new THREE.IcosahedronGeometry(1,0);for(let i=0;i<24;i++){const g=new THREE.Group();SC.add(g);g.visible=false;const mat=new THREE.MeshLambertMaterial({color:0xf4f6fa,flatShading:true,transparent:true});g.mat=mat;
 [[0,0,0,.55],[.5,.05,.05,.42],[-.5,.02,-.05,.44],[.15,.28,0,.4],[-.2,.25,.05,.36]].forEach(([x,y,z,r])=>{const m=new THREE.Mesh(geo,mat);m.position.set(x,y,z);m.scale.set(r,r*.85,r);m.castShadow=true;g.add(m)});
 g.drops=[];const dm=new THREE.MeshBasicMaterial({color:0x7fb8ff,transparent:true,opacity:.85});for(let k=0;k<9;k++){const d=new THREE.Mesh(new THREE.BoxGeometry(.03,.32,.03),dm);d.position.set(-.55+k*.14,-.5,(k%3-1)*.15);g.add(d);g.drops.push(d)}
 CLOUDS.push(g)}})();
function putCloud(i,x,y,z,o={}){const g=CLOUDS[i];if(!g)return;const pp=o.pop||0;if(pp>=1){g.visible=false;return}g.visible=true;const s=(o.s||1)*(1+pp*.6);g.position.set(x+Math.sin((o.t||0)*1.3+i)*.04,y+Math.sin((o.t||0)*2+i)*.05,z);g.scale.set(s,s,s);
 g.mat.color.setHex(o.dark?0x6b7385:0xf4f6fa);g.mat.opacity=1-pp;const t=o.t||0;g.drops.forEach((d,k)=>{d.visible=o.rain!==0&&pp<.2;d.position.y=-.45-((t*2.2+k*.37)%1)*1.6})}
function cloudsOff(){CLOUDS.forEach(g=>g.visible=false)}
// stack n clouds above a character (base index i0); pops = array of pop values per cloud (bottom first)
function cloudStack(c,n,t,o={}){const p=c.g.position,top=p.y+2.55+(o.neck||0);for(let k=0;k<n;k++){const pop=o.pops?o.pops[k]||0:0;putCloud((o.i0||0)+k,p.x+((k*7)%3-1)*.12,top+.55+k*.62,p.z,{t,s:o.s||.8,dark:o.dark&&k==0,rain:k==0?1:0,pop})}}
// wheelie bin
const WBIN=new THREE.Group();SC.add(WBIN);box(.7,1.0,.75,0x2e7d32,0,.62,0,WBIN);box(.76,.08,.82,0x1b5e20,0,1.15,0,WBIN);[-.3,.3].forEach(x=>cyl(.13,.1,0x151515,x,.13,-.35,WBIN,10).rotation.z=Math.PI/2);box(.4,.06,.06,0x1b5e20,0,1.1,-.42,WBIN);PHONES.push(WBIN);
// umbrella kiosk on the right pavement (town local x 4.3, z -17)
(function(){const g=new THREE.Group();g.position.set(4.3,0,-17);TOWN.add(g);box(1.0,1.0,2.4,0x3a3f8a,0,.5,0,g);box(1.1,.08,2.6,0xf4efe6,0,1.04,0,g);[[-.45,-1.15],[-.45,1.15],[.45,-1.15],[.45,1.15]].forEach(([x,z])=>box(.08,2.6,.08,0xdddddd,x,1.3,z,g));
 const rf=box(1.5,.12,2.9,new THREE.MeshLambertMaterial({map:ctex(256,64,(c)=>{for(let i=0;i<8;i++){c.fillStyle=i%2?'#ffffff':'#3a7bd5';c.fillRect(i*32,0,32,64)}})}),0,2.65,0,g);rf.rotation.z=.18;
 box(.06,.55,2.0,label('UMBRELLAS ☂️',512,120,'#3a7bd5','#ffffff',72),-.55,2.2,0,g,false);
 g.sale=box(.05,.5,.9,label('SALE -90%',300,150,'#e2353a','#ffffff',70),-.53,.62,.55,g,false);
 [0xe2353a,0xffd23f,0x25d366,0x3a7bd5,0xe2508a].forEach((col,i)=>{const u=new THREE.Group();u.position.set(-.1,1.08,-1+i*.5);g.add(u);const cn=new THREE.Mesh(new THREE.ConeGeometry(.22,.6,8),ML(col));cn.position.y=.5;cn.rotation.z=Math.PI;u.add(cn);box(.03,.5,.03,0x333333,0,.15,0,u)})})();
// cast
const PAPA=mkChar({shirt:0x8a5a3a,pants:0x4a4f63,belly:1,hair:0x3a2a1a,style:'side',stubble:1,glasses:1,skin:0xe0ac7e,shoes:0x5a3d24});
const LILA=mkChar({shirt:0x2ecc71,pants:0x34495e,hood:1,hair:0x7a3418,style:'pony',tiec:0xffd23f,skin:0xf3cfae,shoes:0xffffff});
const USELL=mkChar({shirt:0x3a3f8a,pants:0x222222,hair:0x111111,style:'spiky',mus:'#111111',skin:0x9a6440});
const _b3c=begin3d;begin3d=function(s,o){cloudsOff();WBIN.visible=false;return _b3c(s,o)};
