// ===== 3D kit v47 (2026-12-12 19:00 LIFE 'every week you forget your shopping bags'): carrier-bag AVALANCHE + under-sink cupboard + hand bags + cast DAD47/ROSA47 =====
// mkBag(col,stripe,{logo}) = low-poly carrier bag (origin at the top of the handles; body hangs below, so pinTo a hand and it dangles).
// BAGS[0..69] pile bags: bagAvalanche(k,{x,z,cx,cz,rx,rz,t}) k 0..1 = bags fly out of the cupboard mouth (x,z) in a tumbling arc and settle into a mound
//   centred (cx,cz) with radii (rx,rz); bags keep a tiny breathing wobble. FLYB[0..3] drifting bags in the air: flyBags(t,{cx,cy,cz,n}).
// UDOOR under-sink cupboard door in the HOME kitchen (over base door i=3, world x 504.35): sinkDoor(open,{t,bulge}) 0..1 swing + dark interior; bulge = creaky ajar wobble.
// HBAG[0..2] hand bags: handBag(i,c,side,col) pins one to a character's hand (dangles). bagCol(i) palette.
const BAGCOLS=[0xffffff,0x2e86de,0x27ae60,0xf1c40f,0xe74c3c,0x9b59b6,0xff8fab,0x1abc9c,0xf39c12,0xecf0f1];
function bagCol(i){return BAGCOLS[i%BAGCOLS.length]}
function mkBag(col,stripe,o={}){const g=new THREE.Group();SC.add(g);const b=new THREE.Group();g.add(b);b.position.y=-.44;
 box(.42,.4,.2,col,0,0,0,b);box(.44,.06,.22,stripe,0,.12,0,b,false);box(.12,.12,.01,stripe,0,-.04,.105,b,false);
 [-1,1].forEach(d=>{box(.025,.24,.025,col==0xffffff?0xdfe6e9:col,d*.1,.3,0,b,false)});box(.23,.025,.025,col==0xffffff?0xdfe6e9:col,0,.42,0,b,false);
 // crinkle: two slanted top flaps
 const f1=box(.2,.08,.02,col,-.1,.22,.09,b,false);f1.rotation.z=.25;const f2=box(.2,.08,.02,col,.1,.22,-.09,b,false);f2.rotation.z=-.25;
 g.visible=false;return g}
const BAGS=[];for(let i=0;i<70;i++){BAGS.push(mkBag(bagCol(i),bagCol(i+3)==bagCol(i)?0x34495e:bagCol(i+3)))}
const FLYB=[0,1,2,3].map(i=>mkBag(bagCol(i*3+1),0xffffff));
const HBAG=[0,1,2].map(i=>mkBag([0x27ae60,0x2e86de,0xe74c3c][i],0xffffff));
function bagAvalanche(k,o){const t=o.t||0;BAGS.forEach((g,i)=>{const r1=rnd(i*7+1),r2=rnd(i*13+2),r3=rnd(i*5+3);
 const a=r1*6.283,rr_=Math.sqrt(r2);const ex=o.cx+Math.cos(a)*rr_*o.rx,ez=o.cz+Math.sin(a)*rr_*o.rz;const h=(1-rr_*rr_)*(o.h||1.0)*(.75+r3*.35)+.12;
 const s=C((k*(1+70*.022)-i*.022)/.9);if(s<=0){g.visible=false;return}g.visible=true;const e=eo(s);
 const x=lerp(o.x,ex,e),z=lerp(o.z,ez,e),y=lerp(.55,h,e)+Math.sin(Math.PI*s)*(.5+r3*.6);
 g.position.set(x,y+(s>=1?Math.sin(t*2+i)*.01:0)+.44*0,z);g.rotation.set(lerp(0,(r1-.5)*2.4,e)+(1-e)*s*7,r2*6.28,lerp(0,(r3-.5)*2.4,e)+(1-e)*s*5);g.scale.setScalar(1.05)})}
function bagsHide(){BAGS.forEach(g=>g.visible=false);FLYB.forEach(g=>g.visible=false);HBAG.forEach(g=>g.visible=false)}
function flyBags(t,o){FLYB.forEach((g,i)=>{if(i>=(o.n||4)){g.visible=false;return}g.visible=true;const ph=t*.7+i*1.7;
 g.position.set(o.cx+Math.sin(ph)*1.1+(i-1.5)*.8,o.cy+Math.sin(ph*1.3+i)*.35+i*.18,o.cz+Math.cos(ph*.8)*.6);g.rotation.set(Math.sin(ph)*.6,ph*.5,Math.cos(ph*1.2)*.5);g.scale.setScalar(1+.08*Math.sin(t*3+i))})}
function handBag(i,c,side='R',dz=.05){const g=HBAG[i];c.g.updateMatrixWorld(true);pinTo(g,c,side,-.84,dz);g.rotation.set(0,c.g.rotation.y,Math.sin((performance?0:0))*0);g.scale.setScalar(.95)}
// under-sink door (HOME at x=500; base doors local x 1.5+i*.95, front z -3.09)
const UDOOR=new THREE.Group();UDOOR.position.set(500+4.35-.425,.45,-3.065);SC.add(UDOOR);
box(.85,.75,.03,0x3b858a,.425,0,0,UDOOR);box(.04,.2,.05,0xd4af37,.78,.2,.02,UDOOR,false);
const UHOLE=box(.83,.73,.01,0x0d1114,500+4.35,.45,-3.08,SC,false);
function sinkDoor(open,o={}){UDOOR.visible=true;const b=o.bulge?Math.max(0,Math.sin((o.t||0)*9))*.12*o.bulge:0;UDOOR.rotation.y=-(open*1.75+b);UHOLE.visible=open+b>.02}
const DAD47=mkChar({shirt:0x3a7d44,pants:0x34495e,hair:0xc0632a,style:'slick',skin:0xf0c7a5,shoes:0x5a3d24,phoneCol:0x25d366});addBeard(DAD47,0xb5542a);
const ROSA47=mkChar({shirt:0xffb703,pants:0x6c5ce7,hair:0x2b1a10,style:'pony',tiec:0x00b894,skin:0xc68c5f,shoes:0xffffff});
const _b3bags=begin3d;begin3d=function(s,o){bagsHide();UDOOR.visible=false;UHOLE.visible=false;return _b3bags(s,o)};
