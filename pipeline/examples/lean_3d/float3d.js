// ===== 3D kit v12 (2026-12-03 'In this town' #6): FLOATING townsfolk + CORNER SHOP + MILK carton + cast DAD5/ZOE =====
// floaty(c,o)  = P(c,o) + lift o.h units off the ground with a balloon bob, slow sway/tilt, dangling legs, flailing arms (o.calm = relaxed arms, o.sit = cross-legged)
// SHOP3        = 'SHOP 🥛' facade glued onto the left house at town z=-20 (front x=793.12, faces +x; door z≈-19.1; window z≈-21.2 with milk cartons)
// MILK3        = milk carton prop (pinTo(MILK3,c,'R') to hold it; begin3d hides it)
// cast         = DAD5 (ginger curls + beard, green raincoat), ZOE (kid, red coat, dark bun)
const MILKTEX=ctex(128,192,(g)=>{g.fillStyle='#ffffff';g.fillRect(0,0,128,192);g.fillStyle='#2e86de';g.fillRect(0,70,128,70);g.fillStyle='#fff';g.font='900 38px Inter,Arial';g.textAlign='center';g.fillText('MILK',64,118);g.fillStyle='#2e86de';g.beginPath();g.arc(64,40,16,0,7);g.fill()});
function mkMilk(par,s=1){const g=new THREE.Group();g.scale.set(s,s,s);(par||SC).add(g);box(.2,.3,.2,new THREE.MeshLambertMaterial({map:MILKTEX}),0,0,0,g);const r=new THREE.Mesh(new THREE.CylinderGeometry(.145,.145,.2,3),ML(0xffffff));r.rotation.set(0,0,Math.PI/2);r.scale.set(1,1,1);r.position.y=.19;r.rotation.y=Math.PI/2;g.add(r);box(.05,.05,.05,0x2e86de,0,.3,.04,g);return g}
const MILK3=mkMilk(null,1);MILK3.visible=false;PHONES.push(MILK3);
const SHOP3=new THREE.Group();TOWN.add(SHOP3);SHOP3.position.set(-6.88,0,-20);(function(g){
 box(.1,.9,4.2,label('SHOP  🥛',512,120,'#1e7d4f','#ffffff',84),.06,3.0,0,g,false);
 const aw=box(1.2,.1,4.4,new THREE.MeshLambertMaterial({map:ctex(256,64,(c)=>{for(let i=0;i<8;i++){c.fillStyle=i%2?'#ffffff':'#27ae60';c.fillRect(i*32,0,32,64)}})}),.6,2.4,0,g);aw.rotation.z=-.35;
 box(.06,1.3,1.5,MB(0xdff3ff),.05,1.25,-1.2,g,false);for(let i=0;i<5;i++)for(let j=0;j<2;j++){const m=mkMilk(g,.75);m.position.set(.12,.85+j*.45,-1.75+i*.27)}
 const sb=new THREE.Group();sb.position.set(.9,0,1.9);g.add(sb);box(.06,.9,.6,0x2c2f36,0,.45,0,sb);box(.05,.6,.62,label('MILK €1',256,256,'#ffd23f','#151515',60),.04,.62,0,sb,false);sb.rotation.z=.08;
 [0,1,2].forEach(i=>{const cr=new THREE.Group();cr.position.set(.5,0,-2.0+i*.45);g.add(cr);box(.38,.32,.38,0x8a5a30,0,.16,0,cr);[0xe74c3c,0xf39c12,0x27ae60][i]&&box(.3,.12,.3,[0xe74c3c,0xf39c12,0x7fbf3f][i],0,.36,0,cr,false)})})(SHOP3);
function floaty(c,o){const t=o.t||0,ph=(o.ph||0),h=o.h||0;const q=Object.assign({},o);q.y=(o.y||0)+h+(h>0?Math.sin(t*1.7+ph)*.09:0);
 if(h>0&&!o.calm){q.aL=o.aL!=null?o.aL:-2.5+Math.sin(t*8+ph)*.45;q.aR=o.aR!=null?o.aR:-2.5+Math.sin(t*8+ph+1.6)*.45;q.zL=o.zL!=null?o.zL:-.5;q.zR=o.zR!=null?o.zR:.5}
 P(c,q);if(h>0){c.g.rotation.z=Math.sin(t*1.1+ph)*.1*(o.calm?.5:1);c.g.rotation.x=Math.sin(t*.9+ph)*.06;
  if(o.sit){c.LL.rotation.x=c.LR.rotation.x=-1.45;c.LL.rotation.z=.35;c.LR.rotation.z=-.35}else{c.LL.rotation.x=Math.sin(t*3.2+ph)*.35;c.LR.rotation.x=-Math.sin(t*3.2+ph+.5)*.35}}}
const _b3fl=begin3d;begin3d=function(s,o){const r=_b3fl(s,o);CHARS.forEach(c=>{c.g.rotation.z=0;c.g.rotation.x=0;c.LL.rotation.z=0;c.LR.rotation.z=0});MILK3.visible=false;return r};
const DAD5=mkChar({shirt:0x2f8f5b,pants:0x2b3245,skin:0xf3cfb0,shoes:0x6b4423});addCurly(DAD5,0xc8581e);addBeard(DAD5,0xb04a18);
const ZOE=mkChar({shirt:0xd63031,pants:0x34495e,hair:0x1a1210,style:'bun',skin:0x8d5a3b,shoes:0xffd23f,hood:1});
