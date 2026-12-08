// ===== 3D kit v30 (2026-12-08 19:00 LIFE 'lunch boxes walk out of the fridge'): forgotten LUNCH-BOX creatures + clean lunch box + October yoghurt + teen backpack + cast MUM19/LEO19 =====
// LUNCH[i] (i 0..5): a plastic lunch tub with a clear-ish lid, a fuzzy green mould cap and googly eyes on two little feet.
//   lunchSet(i,{x,y,z,ry,mould:0..1,eyes:0|1,hop:0..1,t,sq}) places one (world coords); mould 0 = a fresh packed lunch (sandwich visible), 1 = full fuzzy cap.
//   lunchHop(i,{x0,z0,x1,z1,y0,p,t,ph}) = hop from (x0,y0,z0) to (x1,0,z1) along p 0..1 with squash on landing (a little parade).
// LBOX = clean hand-held lunch box (pinTo a hand). YOG = fuzzy yoghurt pot with eyes + a waving arm: yogSet({x,y,z,wave,t,ry}).
// BACKPACK: addBackpack(c,col) on any mkChar. homeFridgeDay(): fridge interior lit (FRIN) for the clean-fridge payoff.
// Cast: MUM19 (deep-brown skin, black curls, plum jumper), LEO19 (teen: blond side hair, orange hoodie, navy backpack, s .92).
const LUNCH=[];const MOULD=new THREE.MeshLambertMaterial({color:0x7fbf3f,flatShading:true});const MOULD2=new THREE.MeshLambertMaterial({color:0x5e9e2c,flatShading:true});
const EYEW=new THREE.MeshLambertMaterial({color:0xffffff}),EYEB=new THREE.MeshBasicMaterial({color:0x111111});
const FUZ=new THREE.IcosahedronGeometry(.1,0),EYEG=new THREE.SphereGeometry(.055,10,8),PUPG=new THREE.SphereGeometry(.028,8,6);
[0x5aa9e6,0xff8fab,0xffd166,0x7bdcb5,0xc39bd3,0xff9f43].forEach((col,i)=>{const g=new THREE.Group();SC.add(g);const b=new THREE.Group();g.add(b);g.b=b;
 box(.44,.17,.32,col,0,.13,0,b);box(.46,.045,.34,0xeaf6ff,0,.24,0,b);box(.1,.03,.05,col,.2,.24,.17,b,false);
 const sw=box(.22,.06,.16,0xf3d29b,-.06,.2,.02,b,false);sw.rotation.y=.5;g.sw=sw;
 g.cap=new THREE.Group();b.add(g.cap);g.cap.position.y=.27;for(let k=0;k<9;k++){const m=new THREE.Mesh(FUZ,k%3?MOULD:MOULD2);const a=k/9*6.28;m.position.set(Math.cos(a)*.13*(k%2?1:.5),.02+rnd(i*9+k)*.06,Math.sin(a)*.09*(k%2?1:.5));m.scale.setScalar(.9+rnd(k+i)*.8);g.cap.add(m)}
 g.eyes=new THREE.Group();b.add(g.eyes);[-1,1].forEach(d=>{const e=new THREE.Mesh(EYEG,EYEW);e.position.set(d*.09,.3,.15);g.eyes.add(e);const p=new THREE.Mesh(PUPG,EYEB);p.position.set(d*.09,.3,.2);g.eyes.add(p);g.eyes['p'+d]=p});
 g.feet=[-1,1].map(d=>box(.07,.06,.1,0x333333,d*.12,.02,.04,g,false));g.visible=false;LUNCH.push(g)});
function lunchSet(i,o){const g=LUNCH[i];g.visible=true;const t=o.t||0,m=o.mould==null?1:o.mould;g.position.set(o.x,o.y||0,o.z);g.rotation.y=o.ry||0;g.scale.setScalar(o.s||1.35);
 g.cap.visible=m>.02;g.cap.scale.set(m,m*(1+.15*Math.sin(t*5+i)),m);g.sw.visible=m<.6;g.eyes.visible=!!o.eyes;g.feet.forEach(f=>f.visible=!!o.eyes);
 const sq=o.sq||0;g.b.scale.set(1+sq*.25,1-sq*.35,1+sq*.25);if(o.eyes){const lk=Math.sin(t*3+i)*.015;g.eyes.p1.position.x=.09+lk;g.eyes['p-1'].position.x=-.09+lk}}
function lunchHop(i,o){const p=C(o.p),n=o.n||5,ph=p*n,k=ph%1,base=lerp(o.y0||0,0,C(p*3));const x=lerp(o.x0,o.x1,p),z=lerp(o.z0,o.z1,p);
 const h=Math.sin(k*Math.PI)*(o.h||.28),sq=p>0&&p<1?Math.max(0,1-k*6)*.8+Math.max(0,(k-.88)*6)*.5:0;lunchSet(i,{x,z,y:base+h,ry:Math.atan2(o.x1-o.x0,o.z1-o.z0),mould:1,eyes:1,t:o.t,sq})}
const LBOX=new THREE.Group();SC.add(LBOX);box(.4,.15,.28,0x2e86de,0,0,0,LBOX);box(.42,.04,.3,0xeaf6ff,0,.09,0,LBOX);const _sw=box(.2,.05,.14,0xf3d29b,-.05,.07,0,LBOX,false);_sw.rotation.y=.5;box(.08,.03,.06,0x2ecc71,.11,.08,.03,LBOX,false);
const YOG=new THREE.Group();SC.add(YOG);cyl(.09,.17,0xffffff,0,.085,0,YOG,12);box(.17,.06,.02,0xff7aa2,0,.09,.088,YOG,false);
(function(){for(let k=0;k<6;k++){const m=new THREE.Mesh(FUZ,k%2?MOULD:MOULD2);m.scale.setScalar(.7);m.position.set((rnd(k)-.5)*.1,.19+rnd(k+3)*.04,(rnd(k+6)-.5)*.1);YOG.add(m)}
 [-1,1].forEach(d=>{const e=new THREE.Mesh(EYEG,EYEW);e.scale.setScalar(.7);e.position.set(d*.04,.13,.085);YOG.add(e);const p=new THREE.Mesh(PUPG,EYEB);p.scale.setScalar(.7);p.position.set(d*.04,.13,.115);YOG.add(p)});
 YOG.arm=new THREE.Group();YOG.arm.position.set(.09,.1,0);YOG.add(YOG.arm);box(.025,.14,.025,0x7fbf3f,0,.07,0,YOG.arm,false)})();
function yogSet(o){YOG.visible=true;YOG.position.set(o.x,o.y,o.z);YOG.rotation.y=o.ry||0;YOG.arm.rotation.z=o.wave?-1.2+Math.sin((o.t||0)*12)*.6:-.2;YOG.scale.setScalar(o.s||1)}
function addBackpack(c,col){const g=new THREE.Group();c.body.add(g);box(.5,.56,.22,col,0,1.12,-.29,g);box(.42,.22,.08,0xf2c94c,0,.98,-.42,g);box(.06,.62,.05,0x222a3a,-.2,1.2,.16,g,false);box(.06,.62,.05,0x222a3a,.2,1.2,.16,g,false);c.pack=g}
const MUM19=mkChar({shirt:0x7b3f8c,pants:0x2d3446,skin:0x8d5a3b,shoes:0xe8e1d4});addCurly(MUM19,0x1b120c);
const LEO19=mkChar({shirt:0xff7a2f,pants:0x2c3e50,hood:1,hair:0xd9b26a,style:'side',skin:0xf1c8a4,shoes:0xffffff,phoneCol:0x25d366});addBackpack(LEO19,0x24365a);
const _b3lu=begin3d;begin3d=function(s,o){LUNCH.forEach(g=>g.visible=false);LBOX.visible=false;YOG.visible=false;return _b3lu(s,o)};
