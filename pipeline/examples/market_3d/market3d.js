// ===== KIT v42 (2026-12-11 16:00 POLICEMAN 'shopping list'): SUPERMARKET set + cashier/hero/shopper cast + trolley, belt items, receipt, PA mic =====
// MKT set at x=1600 (local coords). Floor 18x16 (z -7..9). Back wall z=-6.5 = glowing MILK & EGGS fridge row. 4 two-sided shelf units along z
// (x -6,-2.6,2.6? see SHELFX) with ~700 instanced products + hanging aisle signs (BREAD / MILK & EGGS / BATTERIES / SNACKS).
// Front: TILL 3 at x=-3.4 and TILL 4 at x=0 (counter along z, centre z=2.2; cashier side +x at x=+.85 facing -x; customer side x=-.9 facing +x),
// moving conveyor belt, register screen, card reader, gooseneck PA mic, till-number pole with a beacon that flashes red (o.red).
// Right wall x=8 = glass shopfront onto a dusk car park (cars, lamp posts, police car with light bar when o.cops) + SLIDING DOORS at z=1.5 (o.door 0..1).
// Christmas: garland + bulbs along the ceiling beams, a tree by the doors. Shoppers MSH[0..2] wander the aisles; o.freeze stops them (heads turn to till 4).
// marketMood(t,o={cops,red,door,freeze,belt}) ; trolleyAt(x,z,ry,{full,push}) ; beltItems(k) (0 = all on the belt, 1 = all scanned into the bag area)
// props: TROLLEY, BITEMS[milk,eggs,bread,batt], RECEIPT (long paper with 4 ticks, pinTo a hand), MILKC (milk carton for anyone's hand), PAMIC.
// Cast: DINO (hero: rust jumper, grey side hair + beard, glasses, brown skin), CASH (cashier: red uniform + yellow apron, black ponytail), MSH shoppers.
const MKT=new THREE.Group();MKT.position.x=1600;SC.add(MKT);SETS.mkt=[MKT,1600];const MX=1600;
let MBELT,MBEACON,MBEACONL,MCOP=[],MDOOR=[],MPCAR,MBULBS=[],MFRIDGEL=[];
const SHELFX=[-6.2,-2.9,2.9,6.0];
(function(){const G=MKT;
 const tile=ctex(256,256,(c)=>{c.fillStyle='#eef0ea';c.fillRect(0,0,256,256);c.fillStyle='#dfe3da';for(let y=0;y<4;y++)for(let x=0;x<4;x++)if((x+y)%2)c.fillRect(x*64,y*64,64,64);c.strokeStyle='rgba(120,130,120,.25)';c.lineWidth=2;for(let i=0;i<=4;i++){c.beginPath();c.moveTo(i*64,0);c.lineTo(i*64,256);c.stroke();c.beginPath();c.moveTo(0,i*64);c.lineTo(256,i*64);c.stroke()}},[7,6]);
 const fl=new THREE.Mesh(new THREE.PlaneGeometry(18,16),new THREE.MeshLambertMaterial({map:tile}));fl.rotation.x=-Math.PI/2;fl.position.z=1;fl.receiveShadow=true;G.add(fl);
 // walls + ceiling
 const wall=ctex(256,256,(c)=>{c.fillStyle='#f4efe2';c.fillRect(0,0,256,256);c.fillStyle='#e1503c';c.fillRect(0,200,256,56);c.fillStyle='#ffffff';c.fillRect(0,196,256,6)},[6,1]);
 box(18,5,.2,new THREE.MeshLambertMaterial({map:wall}),0,2.5,-7,G);box(.2,5,16,new THREE.MeshLambertMaterial({map:wall}),-9,2.5,1,G);
 box(18,.2,16,0xf7f7f2,0,5,1,G,false);
 for(let z=-5;z<=7;z+=3){box(1.4,.04,.5,MB(0xfffdf0),-4.5,4.88,z,G,false);box(1.4,.04,.5,MB(0xfffdf0),0,4.88,z,G,false);box(1.4,.04,.5,MB(0xfffdf0),4.5,4.88,z,G,false)}
 box(10,1,.08,label('🛒 FRESH MART',1024,110,'#1f8a4c','#ffffff',84),0,4.2,-6.88,G,false);
 // FRIDGE ROW (back wall): glowing glass doors, milk + eggs inside
 for(let i=0;i<8;i++){const x=-7+i*2;const fr=new THREE.Group();fr.position.set(x,0,-6.4);G.add(fr);box(1.9,2.8,.9,0xd9dde2,0,1.4,0,fr);
  const glow=box(1.7,2.4,.02,new THREE.MeshBasicMaterial({color:0xeaf6ff}),0,1.45,.46,fr,false);MFRIDGEL.push(glow);
  for(let lv=0;lv<4;lv++){box(1.7,.04,.6,0xbfc8d0,0,.5+lv*.58,.1,fr,false);for(let k=0;k<6;k++){const milk=i%3!=2;box(.2,milk?.34:.12,.2,milk?MB(k%2?0xffffff:0xf3f7fb):MB(0xe9c46a),-.65+k*.26,.69+lv*.58,.18,fr,false);if(milk)box(.21,.08,.21,MB(k%3?0x2f7fd8:0xe63946),-.65+k*.26,.78+lv*.58,.18,fr,false)}}
  box(.04,2.4,.06,0x9aa4ae,0,1.45,.47,fr,false);box(1.9,.28,.92,0x2f7fd8,0,2.95,0,fr)}
 box(4.2,.5,.06,label('🥛 MILK & EGGS',600,72,'#2f7fd8','#ffffff',50),-1,3.55,-5.92,G,false);
 // SHELF UNITS with instanced products
 const N=SHELFX.length*2*4*18;const pg=new THREE.BoxGeometry(1,1,1);const pm=new THREE.MeshLambertMaterial();const IM=new THREE.InstancedMesh(pg,pm,N);G.add(IM);
 const pal=[0xe63946,0xf4a261,0x2a9d8f,0x264653,0xe9c46a,0x8338ec,0x3a86ff,0xff006e,0x06d6a0,0xffbe0b,0xfb5607,0x8ecae6];const mtx=new THREE.Matrix4(),col=new THREE.Color();let n=0;
 SHELFX.forEach((sx,u)=>{const U=new THREE.Group();U.position.set(sx,0,-3.2);G.add(U);box(.9,2.3,4.4,0xc9ced4,0,1.15,0,U);box(.2,2.3,4.4,0x8a939c,0,1.15,0,U,false);box(1.0,.12,4.5,0x1f8a4c,0,2.36,0,U,false);
  for(let lv=0;lv<4;lv++){box(1.04,.04,4.4,0xe8ebee,0,.22+lv*.55,0,U,false);box(1.06,.07,4.42,MB(0xffd23f),0,.2+lv*.55,0,U,false);
   for(let side=-1;side<=1;side+=2)for(let k=0;k<18;k++){const w=.16+rnd(n*3)*.06,h=.2+rnd(n*5)*.2;mtx.makeScale(.3,h,w);mtx.setPosition(MX+sx+side*.32,.25+lv*.55+h/2,-3.2-2.05+k*.24);IM.setMatrixAt(n,mtx);col.setHex(pal[Math.floor(rnd(n*7+u)*pal.length)]);IM.setColorAt(n,col);n++}}
  // end-cap promo
  const ec=new THREE.Group();ec.position.set(sx,0,-.85);G.add(ec);box(.9,1.2,.5,0xe63946,0,.6,0,ec);box(.92,.4,.04,label(['-20%','2 FOR 1','NEW!','XMAS'][u],256,110,'#ffd23f','#c0392b',70),0,1.45,.26,ec,false);
  for(let k=0;k<6;k++)box(.18,.24,.18,MB(pal[(k+u*3)%pal.length]),-.3+(k%3)*.3,1.32+Math.floor(k/3)*0,.05+Math.floor(k/3)*-.2,ec,false)});
 IM.instanceMatrix.needsUpdate=true;if(IM.instanceColor)IM.instanceColor.needsUpdate=true;IM.position.x=-MX;
 // hanging aisle signs between units
 [[-4.55,'1 · BREAD 🍞'],[0,'2 · MILK & EGGS 🥛'],[4.45,'3 · BATTERIES 🔋']].forEach(([x,txt])=>{box(.02,.8,.02,0x666666,x,4.5,-3,G,false);box(2.3,.5,.06,label(txt,512,110,'#ffffff','#1b4d3e',54),x,3.9,-3,G,false)});
 // garland + bulbs along two beams
 for(let i=0;i<34;i++){const x=-8+i*.5;const y=4.55-Math.abs(Math.sin(i*.9))*.25;const g=box(.5,.12,.12,0x2d6a4f,x,y,-.2,G,false);const b=new THREE.Mesh(new THREE.SphereGeometry(.06,6,4),MB([0xff3b30,0xffd23f,0x34c759,0x3a86ff][i%4]));b.position.set(x,y-.12,-.12);G.add(b);MBULBS.push(b)}
 // TILLS
 const till=(tx,num)=>{const T=new THREE.Group();T.position.set(tx,0,2.2);G.add(T);box(.9,.9,2.8,0x37474f,0,.45,0,T);box(.96,.06,2.86,0xb0bec5,0,.92,0,T,false);
  const bt=ctex(64,256,(c)=>{c.fillStyle='#1d1d22';c.fillRect(0,0,64,256);c.fillStyle='#2c2c33';for(let i=0;i<8;i++)c.fillRect(0,i*32,64,14)},[1,3]);const belt=new THREE.Mesh(new THREE.PlaneGeometry(.7,1.7),new THREE.MeshLambertMaterial({map:bt}));belt.rotation.x=-Math.PI/2;belt.position.set(0,.955,-.45);T.add(belt);
  box(.72,.1,.04,0x90a4ae,0,.96,.42,T,false);// divider bar
  box(.5,.04,.4,MB(0x111111),0,.96,.75,T,false);// scanner glass
  const sc=new THREE.Mesh(new THREE.PlaneGeometry(.46,.36),MB(0xff2a2a));sc.rotation.x=-Math.PI/2;sc.position.set(0,.985,.75);sc.material.transparent=true;sc.material.opacity=.35;T.add(sc);
  // register on a stand facing the cashier (+x)
  box(.08,.4,.08,0x9aa4ae,.32,1.15,-.95,T,false);const sg=box(.06,.34,.5,0x222222,.36,1.45,-.95,T);box(.01,.28,.44,label('TOTAL €23.40',256,160,'#0b3d2e','#7CFC9A',40,1),.32,1.45,-.95,T,false).rotation.y=-Math.PI/2;
  box(.12,.2,.08,0x263238,-.38,1.05,1.3,T,false);// card reader (customer side)
  // bagging area
  box(.9,.06,.9,0x90a4ae,0,.92,1.85,T,false);
  // till pole with number + beacon
  cyl(.04,1.8,0x9aa4ae,-.4,1.8,-1.3,T,6);const nb=box(.5,.5,.1,label(String(num),128,128,'#1f8a4c','#ffffff',96),-.4,2.85,-1.3,T,false);
  const bc=new THREE.Mesh(new THREE.CylinderGeometry(.13,.13,.18,10),new THREE.MeshBasicMaterial({color:0x553333}));bc.position.set(-.4,3.2,-1.3);T.add(bc);
  // gooseneck PA mic at the cashier side
  const pm=new THREE.Group();pm.position.set(.3,.95,.95);T.add(pm);cyl(.06,.04,0x333333,0,.02,0,pm,8);const nk=cyl(.015,.5,0x555555,0,.27,0,pm,5);nk.rotation.z=.3;const hd=new THREE.Mesh(new THREE.SphereGeometry(.05,8,6),ML(0x222222));hd.position.set(-.08,.52,0);pm.add(hd);
  return {T,belt,bc}};
 const t4=till(0,4),t3=till(-4.6,3);MBELT=[t4.belt,t3.belt];MBEACON=t4.bc;MBEACONL=new THREE.PointLight(0xff2020,0,6);MBEACONL.position.set(-.4,3.3,.9);G.add(MBEACONL);
 // impulse rack + magazines by till 4
 // RIGHT: glass shopfront x=8 with sliding doors at z=1.5, dusk car park outside
 const out=new THREE.Group();out.position.set(12,0,1);G.add(out);
 const sky=new THREE.Mesh(new THREE.PlaneGeometry(22,10),new THREE.MeshBasicMaterial({map:ctex(64,256,(c)=>{const g=c.createLinearGradient(0,0,0,256);g.addColorStop(0,'#2b2d5c');g.addColorStop(.55,'#c86a8a');g.addColorStop(1,'#ffb07a');c.fillStyle=g;c.fillRect(0,0,64,256)})}));sky.position.set(5,4,0);sky.rotation.y=-Math.PI/2;out.add(sky);
 box(10,.04,20,0x3b3f48,0,.01,0,out,false);for(let i=-3;i<=3;i++)box(.1,.02,1.6,MB(0xffffff),-1,.04,i*2.4,out,false);
 [[-1.6,-4,0xc0392b],[-1.6,4.2,0x2f7fd8],[1.4,-1.5,0xe9c46a],[1.4,5,0x7f8c8d]].forEach(([x,z,c])=>{box(1.6,.6,1,c,x,.45,z,out);box(1.0,.45,.9,0x2b3a4a,x+.1,.95,z,out)});
 [[0,-6],[0,6]].forEach(([x,z])=>{cyl(.07,3.6,0x333333,x,1.8,z,out,6);box(.5,.12,.3,MB(0xfff2b0),x,3.62,z,out,false)});
 // police car (hidden unless cops)
 MPCAR=new THREE.Group();MPCAR.position.set(-2.4,0,1.2);out.add(MPCAR);box(1.4,.6,2.6,0xf4f4f4,0,.45,0,MPCAR);box(1.42,.2,2.62,0x1f3566,0,.5,0,MPCAR,false);box(1.2,.45,1.3,0x2b3a4a,0,.97,-.1,MPCAR);
 const lr=box(.3,.12,.9,MB(0xff2a2a),0,1.27,-.1,MPCAR,false);const lb=box(.3,.12,.01,MB(0x2a5aff),0,1.27,-.1,MPCAR,false);lb.scale.z=1;MPCAR.lr=lr;MPCAR.visible=false;
 // frame + glass
 for(let z=-5;z<=7;z+=2)box(.12,4.6,.12,0x37474f,8,2.3,z,G,false);box(.12,.3,13,0x37474f,8,4.6,1,G,false);box(.12,.12,13,0x37474f,8,.06,1,G,false);
 box(.06,1.0,4,label('FRESH MART · OPEN 7-22',512,60,'#1f8a4c','#ffffff',40),7.95,3.7,1.5,G,false);
 [-1,1].forEach(d=>{const dr=new THREE.Mesh(new THREE.BoxGeometry(.06,3,1.2),new THREE.MeshLambertMaterial({color:0xbfe6ff,transparent:true,opacity:.28}));dr.position.set(8,1.5,1.5+d*.6);G.add(dr);MDOOR.push([dr,d])});
 // tree by the doors
 const tr=new THREE.Group();tr.position.set(6.9,0,-4.4);G.add(tr);for(let i=0;i<4;i++){const c=new THREE.Mesh(new THREE.ConeGeometry(.9-i*.18,.9,8),ML(0x2d6a4f));c.position.y=.7+i*.55;c.castShadow=true;tr.add(c)}box(.3,.3,.3,MB(0xffd23f),0,3.0,0,tr,false);
 for(let i=0;i<10;i++){const b=new THREE.Mesh(new THREE.SphereGeometry(.07,6,4),MB([0xff3b30,0xffd23f,0x3a86ff][i%3]));const a=i*2.1,h=.6+i*.2;b.position.set(Math.cos(a)*(.85-h*.25),h,Math.sin(a)*(.85-h*.25));tr.add(b);MBULBS.push(b)}
 // stacked trolleys by the door
 for(let i=0;i<4;i++){const s=new THREE.Group();s.position.set(6.6,0,-1.6+i*.25);G.add(s);mkTrolleyMesh(s,0xb0bec5)}
 // cop washes through the glass
 [[7,0xff2a2a,-1],[7,0x2a5aff,4]].forEach(([x,c,z])=>{const l=new THREE.PointLight(c,0,16);l.position.set(x,2.5,z);G.add(l);MCOP.push(l)});
})();
function mkTrolleyMesh(par,c=0xc0c6cc){const W=(w,h,d,x,y,z)=>box(w,h,d,c,x,y,z,par,false);
 W(.62,.03,.9,0,.5,0);W(.03,.5,.9,-.3,.75,0);W(.03,.5,.9,.3,.75,0);W(.62,.5,.03,0,.75,.44);W(.62,.5,.03,0,.75,-.44);for(let k=-2;k<=2;k++)W(.62,.02,.02,0,.75+k*.1,.45);
 W(.03,.5,.03,-.3,.25,-.4);W(.03,.5,.03,.3,.25,-.4);W(.03,.5,.03,-.3,.25,.4);W(.03,.5,.03,.3,.25,.4);W(.66,.04,.04,0,1.08,-.5);box(.66,.06,.06,0xe63946,0,1.1,-.52,par,false);
 [[-.28,-.4],[.28,-.4],[-.28,.4],[.28,.4]].forEach(([x,z])=>cyl(.05,.05,0x222222,x,.05,z,par,8))}
const TROLLEY=new THREE.Group();SC.add(TROLLEY);mkTrolleyMesh(TROLLEY);
const TFULL=new THREE.Group();TROLLEY.add(TFULL);(function(){box(.22,.4,.22,MB(0xffffff),-.15,.75,.15,TFULL,false);box(.23,.1,.23,MB(0x2f7fd8),-.15,.88,.15,TFULL,false);box(.3,.1,.2,MB(0xe9c46a),.12,.6,.25,TFULL,false);box(.4,.18,.2,0xc98a4b,.1,.65,-.15,TFULL,false);box(.16,.24,.06,MB(0xffbe0b),-.15,.62,-.2,TFULL,false);box(.25,.3,.2,0x2a9d8f,.15,.7,.05,TFULL,false);box(.2,.36,.14,0xe63946,-.1,.72,-.05,TFULL,false)})();TROLLEY.visible=false;
function trolleyAt(x,z,ry,o={}){TROLLEY.visible=true;TROLLEY.position.set(x,0,z);TROLLEY.rotation.y=ry;TFULL.visible=o.full!==0}
// belt items: milk, eggs, bread, batteries (move along the till-4 belt, local z -1.2 -> scanner .75 -> bagging 1.85)
const BITEMS=[];(function(){const mk=(fn)=>{const g=new THREE.Group();SC.add(g);fn(g);g.visible=false;BITEMS.push(g)};
 mk(g=>{box(.2,.34,.2,MB(0xffffff),0,.17,0,g,false);box(.21,.08,.21,MB(0x2f7fd8),0,.28,0,g,false);box(.14,.06,.14,MB(0xffffff),0,.37,0,g,false)});
 mk(g=>{box(.34,.1,.2,MB(0xe9c46a),0,.05,0,g,false);for(let k=0;k<3;k++){const e=new THREE.Mesh(new THREE.SphereGeometry(.045,6,4),MB(0xfff4e0));e.position.set(-.1+k*.1,.12,0);g.add(e)}});
 mk(g=>{box(.42,.18,.2,0xc98a4b,0,.09,0,g,false);for(let k=0;k<3;k++)box(.03,.02,.21,0x8a5a2b,-.12+k*.12,.185,0,g,false)});
 mk(g=>{box(.16,.24,.05,MB(0xffbe0b),0,.12,0,g,false);box(.17,.08,.051,MB(0x111111),0,.2,0,g,false)})})();
function beltItems(k,o={}){const tz=[-1.15,-.82,-.5,-.18];BITEMS.forEach((g,i)=>{g.visible=true;const p=C(k*4.5-i*.9);const z=2.2+(p<.5?lerp(tz[i],.75,p*2):lerp(.75,1.7,(p-.5)*2));g.position.set(MX+(p>.5?(i%2?.15:-.15):0),.96,z);g.rotation.y=p>.5?i*.5:0})}
// receipt with 4 ticks, milk carton for hands
const RECEIPT=new THREE.Group();SC.add(RECEIPT);(function(){const m=new THREE.MeshBasicMaterial({map:ctex(160,480,(c)=>{c.fillStyle='#fffdf6';c.fillRect(0,0,160,480);c.fillStyle='#222';c.font='900 22px Inter';c.textAlign='center';c.fillText('FRESH MART',80,32);c.font='700 18px Inter';c.textAlign='left';
  ['MILK','EGGS','BREAD','BATTERIES'].forEach((s,i)=>{c.fillStyle='#222';c.fillText(s,12,84+i*56);c.fillStyle='#1f9e4a';c.font='900 30px Inter';c.fillText('✓',118,90+i*56);c.font='700 18px Inter'});c.fillStyle='#222';c.font='900 22px Inter';c.fillText('TOTAL €23.40',12,330);c.fillStyle='#c0392b';c.fillText('FORGOT: 0',12,380);for(let i=0;i<160;i+=10){c.fillStyle='#fffdf6';c.fillRect(i,470,5,10)}}),side:THREE.DoubleSide});
 const pl=new THREE.Mesh(new THREE.PlaneGeometry(.3,.9),m);pl.position.y=-.35;RECEIPT.add(pl);RECEIPT.visible=false})();
const MILKC=new THREE.Group();SC.add(MILKC);box(.2,.34,.2,MB(0xffffff),0,0,0,MILKC,false);box(.21,.08,.21,MB(0x2f7fd8),0,.1,0,MILKC,false);box(.14,.06,.14,MB(0xffffff),0,.2,0,MILKC,false);MILKC.visible=false;
const _b3dm=begin3d;begin3d=function(s,o){[TROLLEY,RECEIPT,MILKC,...BITEMS].forEach(p=>p.visible=false);return _b3dm(s,o)};
// cast
const DINO=mkChar({shirt:0xb5482a,pants:0x2f3b52,hair:0x9a9a9a,style:'side',glasses:1,skin:0x8d5a3b,shoes:0x5a3d24});addBeard(DINO,0x9a9a9a);
const CASH=mkChar({shirt:0xd62828,pants:0x2b2b33,hair:0x141414,style:'pony',tiec:0xffd23f,skin:0xe8b896,shoes:0x111111});box(.5,.5,.03,0xffd23f,0,1.0,.19,CASH.body,false);box(.2,.08,.02,0xffffff,-.14,1.38,.19,CASH.body,false);
const MSH=[mkChar({shirt:0x6a4c93,pants:0x3b3f48,hair:0xd9a066,style:'bun',skin:0xf6d7b4,shoes:0xffffff}),mkChar({shirt:0x2a9d8f,pants:0x4a4a4a,hood:1,hair:0x1a1a1a,style:'spiky',skin:0x6b4428,shoes:0xe63946}),mkChar({shirt:0xf4a261,pants:0x264653,hair:0xe8e8e8,style:'bald',glasses:1,skin:0xf0c49a,shoes:0x5a3d24})];
const CASH3=mkChar({shirt:0xd62828,pants:0x2b2b33,hair:0x6b3a1f,style:'side',skin:0xc68a5e,shoes:0x111111});
function marketMood(t,o={}){const ph=Math.floor(t*6)%2;MCOP[0].intensity=o.cops&&ph?2.6:0;MCOP[1].intensity=o.cops&&!ph?2.6:0;MPCAR.visible=!!o.cops;if(o.cops){MPCAR.lr.material.color.setHex(ph?0xff2a2a:0x2a5aff)}
 const rd=o.red&&Math.floor(t*5)%2;MBEACON.material.color.setHex(o.red?(rd?0xff2020:0x661111):0x553333);MBEACONL.intensity=rd?2.2:0;
 MDOOR.forEach(([d,s])=>{d.position.z=1.5+s*(.6+(o.door||0)*1.1)});
 const bs=o.belt==null?1:o.belt;MBELT.forEach((b,i)=>{b.material.map.offset.y=(t*bs*.8+i*.3)%1});
 MBULBS.forEach((b,i)=>{b.visible=Math.floor(t*2+i*.7)%3!=0});
 // shoppers wander (o.freeze = stop + look at till 4)
 const paths=[[-4.5,-4.4,-1.2],[1.3,-4.6,-1.0],[4.4,-1.2,-4.5]];
 MSH.forEach((c,i)=>{const [x,z0,z1]=paths[i];const fz=o.freeze;const tt=fz?(o.ft||0):t;const k=(Math.sin(tt*.35+i*2)+1)/2;const z=lerp(z0,z1,k);const dir=Math.cos(tt*.35+i*2)>0?0:Math.PI;
  P(c,{t,x:MX+x,z,ry:fz?Math.atan2(0-x,2.2-z):(z1>z0?dir:Math.PI-dir),walk:fz?null:t+i,face:fz?'wide:o':'happy:smile',aL:fz?-.5:null,aR:fz?-.5:null,hy:0})});
 P(CASH3,{t,x:MX-4.6+.85,z:2.5,ry:-Math.PI/2,face:o.freeze?'wide:o':'happy:smile',aR:o.freeze?-.4:-1.0+Math.sin(t*4)*.3,zR:.1})}
function mkt(t,o={}){begin3d('mkt',{bg:0xf4efe2,dim:.86});marketMood(t,o)}
