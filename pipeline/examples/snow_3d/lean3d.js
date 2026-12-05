// lean3d.js: kit v20 (2026-12-04 20:00 IN THIS TOWN #9 'when you forget something, your house leans over until you do it')
// HOUSES            all street houses of the town (both sides, z 8..-27), each a Group pivoting at its base
// lean(sd,z,a,b)    lean the house on side sd (-1 left, 1 right) at town z: a = toward the road (rad), b = along the street (+z / -z). begin3d() resets every house upright.
// leanSpring(r,list,base)  helper: stepwise lean with a springy overshoot (list = [[t0,delta],...])
// PIZZA             'PIZZA 🍕' leaning pizzeria that replaces the bakery (town local -9.2,-13), always leaning (tourist attraction); pizzaOn(t)
// DAD7 (curly black hair + beard, green jumper), MARA (kid, yellow raincoat with hood, red-tied ponytail), MRSN (Mrs Novak: grey bun, lilac cardigan)
// callPill(p,name,secs) 2D WhatsApp call pill (green, phone icon, timer) in screen space
const HOUSES=TOWN.children.filter(g=>g.type=='Group'&&Math.abs(Math.abs(g.position.x)-9.2)<.01&&g.position.z<9&&g.position.z>-34&&!(g.position.x>0&&Math.abs(g.position.z+6)<.5)&&!(g.position.x<0&&Math.abs(g.position.z+13)<.5));
const BAKERYG=TOWN.children.find(g=>g.type=='Group'&&g.position.x<-9&&Math.abs(g.position.z+13)<.5);
function houseAt(sd,z){return HOUSES.find(h=>Math.sign(h.position.x)==sd&&Math.abs(h.position.z-z)<.5)}
function lean(sd,z,a=0,b=0){const h=houseAt(sd,z);if(!h)return;h.rotation.set(b,0,sd*a)}
function leanSpring(r,list,base=0){let v=base;list.forEach(([t0,d])=>{v+=d*spring((r-t0)/1.1)});return v}
const PIZZA=new THREE.Group();TOWN.add(PIZZA);PIZZA.position.set(-9.2,0,-13);(function(g){
 box(4.4,4.4,5.2,0xf3e3c3,0,2.2,0,g);box(4.6,.4,5.4,0xb03a2e,0,4.5,0,g);
 const roof=new THREE.Mesh(new THREE.CylinderGeometry(3.1,3.1,5.4,3),ML(0xb03a2e));roof.rotation.set(-Math.PI/2,0,0);roof.scale.set(1,1,.45);roof.position.set(0,5.4,0);roof.castShadow=true;g.add(roof);
 box(.08,2.0,3.0,MB(0xffd59a),2.22,1.3,.4,g,false);box(.1,1.0,4.0,label('PIZZA 🍕',512,128,'#b03a2e','#fff3d6',86),2.28,3.5,0,g,false);
 const aw=box(1.2,.12,5.0,new THREE.MeshLambertMaterial({map:ctex(256,64,(c)=>{for(let i=0;i<8;i++){c.fillStyle=['#2e9e4f','#ffffff','#d62828'][i%3];c.fillRect(i*32,0,32,64)}})}),2.75,2.6,0,g);aw.rotation.z=-.35;
 box(.06,1.6,.9,0x5a3d24,2.24,.8,-1.7,g,false);
 [[2.3,.9],[2.3,-.3]].forEach(([x,z])=>{box(.6,.05,.6,0xffffff,x+.6,.75,z,g);box(.08,.75,.08,0x2c2f36,x+.6,.37,z,g)});
 for(let i=0;i<6;i++){const b=box(.18,.18,.02,MB([0xffd23f,0xff6b6b,0x7fe08a][i%3]),2.3,4.05,-2.2+i*.85,g,false)}
 g.rotation.x=-.2;g.rotation.z=-.04;g.visible=false})(PIZZA);
function pizzaOn(t){PIZZA.visible=true;if(BAKERYG)BAKERYG.visible=false;PIZZA.rotation.x=-.2+Math.sin(t*1.3)*.004}
const _b3l=begin3d;begin3d=function(s,o){HOUSES.forEach(h=>h.rotation.set(0,0,0));PIZZA.visible=false;if(BAKERYG)BAKERYG.visible=true;if(typeof SHOP3!='undefined')SHOP3.visible=false;return _b3l(s,o)};
const DAD7=mkChar({shirt:0x2e8b57,pants:0x34495e,skin:0x8d5a3b,shoes:0x222222});addCurly(DAD7,0x111111);addBeard(DAD7,0x111111);
const MARA=mkChar({shirt:0xf4d03f,pants:0x2c3e50,skin:0x8d5a3b,hood:1,hair:0x111111,style:'pony',tiec:0xe74c3c,shoes:0xe74c3c});
const MRSN=mkChar({shirt:0xb39ddb,pants:0x5d4e6d,hair:0xd8d8d8,style:'bun',glasses:1,skin:0xf2c9a0,shoes:0x5a3d24});
function callPill(p,name,secs){if(p<=0)return;UI();X.save();X.globalAlpha=C(p*3);const k=spring(p*1.5),w=440,x=540-w/2,y=520;X.translate(540,y+40);X.scale(.6+.4*k,.6+.4*k);X.translate(-540,-y-40);
 X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=24;rr(x,y,w,96,48,'#1faa59',0);X.shadowColor='transparent';X.beginPath();X.arc(x+50,y+48,32,0,7);X.fillStyle='#ffffff';X.fill();txt('📞',x+50,y+60,34,'#1faa59',0,'900 ');
 txt(name,x+96,y+44,36,'#ffffff',0,'900 ','left');const s=Math.floor(secs);txt('00:'+String(s).padStart(2,'0')+'  · on call',x+96,y+80,26,'#e6ffef',0,'700 ','left');X.restore()}
// the street tree in front of the left house at z=-20 hides the lean: removed
TOWN.children.filter(g=>g.type=='Group'&&Math.abs(g.position.x+6.4)<.01&&Math.abs(g.position.z+20.5)<.6).forEach(g=>g.visible=false);
// the yellow parked car at town (2.2,-20) sits in the low camera's foreground in front of the leaning house: removed
TOWN.children.filter(g=>g.type=='Group'&&Math.abs(g.position.x-2.2)<.01&&Math.abs(g.position.z+20)<.5).forEach(g=>g.visible=false);
