// ===== 3D kit v20 (2026-12-04 19:00 LIFE 'fuel light'): PETROL STATION + hero FAMILY CAR you can push / drive / sit kids in =====
// Placed inside the TOWN set (x=800), past the north end of the road (town z +16..+30, right side) + a little SCHOOL facade on the left (z≈+17).
// famCar(car,x,z,ry,t,o)  o.roll = wheel clock (distance), o.bob, o.lights (0..1 headlights), o.fuel (0..1 amber dash glow), o.door
//   FAMCAR (orange hatchback, see-through windows so a kid inside reads), NCAR (grey, neighbour). Both hidden by begin3d (PHONES list).
// kidIn(c,car,t,o) seats a character in the back seat of a car (follows the car); o.wave = hand out of the window
// pumpHose(c,on) = nozzle in the character's right hand + a hose from pump 1 to the hand (petrol station), NOZ prop
// petrolLight(t,on) = canopy lights + price sign glow; PUMPSCR = pump screen meshes (use pumpCount(v) to show litres)
// 2D: fuelGauge(x,y,s,{lvl,blink,t,day,sub}) dashboard fuel gauge with a blinking amber pump light + a day chip
const PS={x:7.6,z:22};
const FAMCAR=mkFamCar(0xe8742a),NCAR=mkFamCar(0x8d96a3);
function mkFamCar(col){const g=new THREE.Group();TOWN.add(g);const glass=new THREE.MeshLambertMaterial({color:0xbfe2f5,transparent:true,opacity:.28});
 box(1.9,.5,3.9,col,0,.6,0,g);box(1.92,.18,3.92,0x2b2f38,0,.38,0,g,false);
 box(1.78,.08,2.2,col,0,1.42,-.25,g);// roof
 [[.86,1.08],[-.86,1.08],[.86,-1.3],[-.86,-1.3]].forEach(([x,z])=>box(.08,.62,.1,col,x,1.1,z,g,false));
 const gs=box(1.76,.6,2.2,glass,0,1.1,-.25,g,false);gs.castShadow=false;
 box(1.7,.06,.6,0x3b3f48,0,.86,.4,g,false);box(1.6,.36,.12,0x3b3f48,0,1.0,-.55,g,false);// dash + back seat
 g.wh=[[.95,1.2],[-.95,1.2],[.95,-1.2],[-.95,-1.2]].map(([a,b])=>{const w=cyl(.33,.26,0x151515,a,.33,b,g,12);w.rotation.z=Math.PI/2;box(.27,.16,.16,0xd0d4da,a*1.03,.33,b,g,false);return w});
 g.hl=[-.6,.6].map(x=>box(.38,.18,.05,MB(0xfff6c8),x,.68,1.96,g,false));g.tl=[-.62,.62].map(x=>box(.32,.16,.05,MB(0xff3030),x,.68,-1.96,g,false));
 box(.5,.16,.04,label('ZG·2026',128,40,'#ffffff','#1b2a4a',26),0,.45,1.97,g,false);box(.5,.16,.04,label('ZG·2026',128,40,'#ffffff','#1b2a4a',26),0,.45,-1.97,g,false);
 g.dash=box(.18,.1,.04,MB(0xffa000),-.45,.95,.68,g,false);
 g.visible=false;PHONES.push(g);return g}
function famCar(car,x,z,ry,t,o={}){car.visible=true;car.position.set(x-800,(o.bob||0)*Math.sin(t*9),z);car.rotation.set(o.pitch||0,ry,0);car.scale.setScalar(o.s||.86);const r=o.roll||0;car.wh.forEach(w=>w.rotation.x=r*3);
 const L=C(o.lights||0);car.hl.forEach(h=>h.material.color.setRGB(.75+.25*L,.75+.23*L,.7+.1*L));
 const f=o.fuel?(.5+.5*Math.sin(t*9))*o.fuel:0;car.dash.material.color.setRGB(.25+.75*f,.18+.45*f,0)}
function kidIn(c,car,t,o={}){const v=new THREE.Vector3(o.side==null?.42:o.side,0,o.fz==null?-.55:o.fz);car.updateMatrixWorld(true);car.localToWorld(v);
 sitOn(c,Object.assign({t,x:v.x,z:v.z,y:o.y==null?.36:o.y,ry:car.rotation.y,s:o.s||.62},o.p||{}));if(o.wave){c.AR.rotation.set(-2.6+Math.sin(t*10)*.35,0,.4)}}
// ---- petrol station + school (town-local coords) ----
const PUMPSCR=[];let NOZ,HOSE,PSLIGHT=[],PSSIGN;
(function(){const G=TOWN,X0=PS.x,Z0=PS.z;
 const slab=new THREE.Mesh(new THREE.BoxGeometry(9.5,.1,14),new THREE.MeshLambertMaterial({map:ctex(128,128,(c)=>{c.fillStyle='#b9bec6';c.fillRect(0,0,128,128);c.fillStyle='#a9aeb7';for(let i=0;i<30;i++)c.fillRect(rnd(i)*128,rnd(i+7)*128,10,3)},[3,4])}));slab.position.set(X0,.05,Z0);slab.receiveShadow=true;G.add(slab);
 const road2=new THREE.Mesh(new THREE.PlaneGeometry(6,6),ML(0x3a3f4a));road2.rotation.x=-Math.PI/2;road2.position.set(0,.011,Z0+12);G.add(road2);
 // canopy
 const cy=4.3;[[-3,-5],[3,-5],[-3,5],[3,5]].forEach(([a,b])=>box(.3,cy,.3,0xeeeeee,X0-.6+a*.6,cy/2,Z0+b,G));
 box(5.4,.5,10.6,0xf4f4f4,X0-.6,cy+.25,Z0,G);box(5.5,.22,10.7,0x1aa35a,X0-.6,cy+.02,Z0,G,false);
 box(.06,.42,5,label('FUEL  ⛽  24/7',768,64,'#1aa35a','#ffffff',46),X0-3.36,cy+.25,Z0,G,false);
 for(let i=-2;i<=2;i++){const l=box(1.2,.04,.5,MB(0xfffbe6),X0-.6,cy-.01,Z0+i*1.9,G,false);PSLIGHT.push(l)}
 const pl=new THREE.PointLight(0xfff2d0,0,14,1.4);pl.position.set(X0-.6,cy-.4,Z0);G.add(pl);PSLIGHT.pl=pl;
 // two pump islands
 [-2.2,2.2].forEach((dz,k)=>{const z=Z0+dz;box(1.1,.22,2.4,0xd0d4da,X0,.16,z,G);const p=new THREE.Group();p.position.set(X0,.27,z);G.add(p);
  box(.7,1.6,.9,0xf4f4f4,0,.8,0,p);box(.72,.3,.92,0x1aa35a,0,1.55,0,p,false);const s=box(.04,.36,.5,MB(0x1b2a4a),-.37,1.05,0,p,false);PUMPSCR.push(s);
  box(.06,.2,.12,0x222222,-.38,.7,.28,p,false);box(.05,.5,.08,0x222222,-.38,.48,-.3,p,false);});
 // kiosk shop
 const ks=new THREE.Group();ks.position.set(X0+3.6,0,Z0+1);G.add(ks);box(3.2,3,6,0xf7f2e8,0,1.5,0,ks);box(3.3,.4,6.1,0x1aa35a,0,3.1,0,ks,false);
 box(.06,1.7,3.6,MB(0xfff1c2),-1.62,1.25,.6,ks,false);box(.07,1.9,.9,0x6b4a2e,-1.62,.95,-1.9,ks,false);
 box(.06,.5,2.4,label('SHOP · COFFEE ☕',512,96,'#ffffff','#1aa35a',54),-1.64,2.55,.6,ks,false);
 for(let i=0;i<5;i++)box(.3,.5,.3,[0xe74c3c,0xf1c40f,0x3498db,0x2ecc71,0x9b59b6][i],-1.2,.25,-.9+i*.55,ks);// drinks crates
 // price pole
 const pp=new THREE.Group();pp.position.set(X0-4.4,0,Z0-6.4);G.add(pp);box(.22,4.4,.22,0x2c2f36,0,2.2,0,pp);
 PSSIGN=box(1.8,1.9,.18,label('⛽ FUEL',256,270,'#1aa35a','#ffffff',58),0,4.6,0,pp);
 box(1.7,1.1,.2,new THREE.MeshBasicMaterial({map:ctex(256,170,(c)=>{c.fillStyle='#10161f';c.fillRect(0,0,256,170);c.font="900 40px Inter";c.fillStyle='#ffd23f';c.textAlign='left';c.fillText('PETROL',14,62);c.fillText('DIESEL',14,138);c.textAlign='right';c.fillStyle='#ff5a3c';c.fillText('1.48',244,62);c.fillText('1.42',244,138)})}),0,3.2,0,pp,false);
 // nozzle + hose
 NOZ=new THREE.Group();box(.1,.22,.12,0x1aa35a,0,0,0,NOZ);const sp=box(.05,.05,.3,0x333333,0,.08,.18,NOZ,false);sp.rotation.x=-.4;SC.add(NOZ);NOZ.visible=false;PHONES.push(NOZ);
 HOSE=new THREE.Mesh(new THREE.CylinderGeometry(.035,.035,1,6),ML(0x1b1b1b));SC.add(HOSE);HOSE.visible=false;PHONES.push(HOSE);
 // SCHOOL facade (left of the road, past the last houses)
 const sc=new THREE.Group();sc.position.set(-9.6,0,17.5);G.add(sc);box(5.2,4.6,9,0xf2c86b,0,2.3,0,sc);box(5.4,.4,9.2,0xc0392b,0,4.7,0,sc,false);
 box(.06,.7,4.2,label('SCHOOL 🏫',512,96,'#ffffff','#c0392b',66),2.62,3.8,0,sc,false);
 for(let i=0;i<4;i++){const w=box(.06,1,1.1,MB(0xffe7a8),2.62,2.2,-3.2+i*2.1,sc,false);TWIN.push(w)}
 box(.08,1.9,1.4,0x2e86c1,2.62,.95,.1,sc,false);
 box(.06,.08,9.2,0x2c2f36,-5.0,.95,17.5,G,false);box(.06,.08,9.2,0x2c2f36,-5.0,.55,17.5,G,false);
 for(let i=0;i<14;i++)box(.07,1.05,.07,0x2c2f36,-5.0,.52,13+i*.7,G,false);
 const ss=new THREE.Group();ss.position.set(-4.6,0,9.5);G.add(ss);box(.12,2.6,.12,0x2c2f36,0,1.3,0,ss);box(.9,.9,.08,label('🚸',128,128,'#ffd23f','#111',90),0,2.4,0,ss,false);
})();
function petrolLight(t,on){PSLIGHT.forEach(l=>l.material.color.setRGB(on?1:.75,on?.98:.75,on?.9:.72));if(PSLIGHT.pl)PSLIGHT.pl.intensity=on?1.1:0}
function pumpHose(c,on,pumpZ){if(!on){NOZ.visible=HOSE.visible=false;return}pinTo(NOZ,c,'R',-.82,.16);NOZ.rotation.set(0,c.g.rotation.y,0);
 const a=new THREE.Vector3(800+PS.x-.38,.75,(pumpZ!=null?pumpZ:PS.z-2.2)+.28),b=NOZ.position.clone();HOSE.visible=true;const m=a.clone().add(b).multiplyScalar(.5);m.y-=.25;
 HOSE.position.copy(m);HOSE.scale.set(1,a.distanceTo(b)*1.05,1);HOSE.lookAt(b);HOSE.rotateX(Math.PI/2)}
function pumpCount(v){PUMPSCR.forEach(s=>{if(!s.userData.c){const cv=document.createElement('canvas');cv.width=128;cv.height=96;s.userData.c=cv;s.material=new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(cv)})}
 const g=s.userData.c.getContext('2d');g.fillStyle='#0f1d33';g.fillRect(0,0,128,96);g.fillStyle='#7dffb0';g.font="900 40px Inter";g.textAlign='center';g.fillText(v.toFixed(1)+' L',64,60);s.material.map.needsUpdate=true})}
// 2D fuel gauge (screen space): arc E..F, needle at lvl, amber pump light blinking, day chip under it
function fuelGauge(x,y,s,o={}){UI();X.save();X.translate(x,y);X.scale(s,s);const t=o.t||0,lvl=o.lvl==null?.03:o.lvl;
 X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=30;X.fillStyle='#14161c';X.beginPath();X.arc(0,0,170,0,Math.PI*2);X.fill();X.shadowBlur=0;
 X.strokeStyle='#2c313c';X.lineWidth=10;X.beginPath();X.arc(0,0,158,0,Math.PI*2);X.stroke();
 const a0=Math.PI*.8,a1=Math.PI*2.2;X.lineWidth=12;X.strokeStyle='#e9edf3';X.lineCap='round';X.beginPath();X.arc(0,0,120,a0,a1);X.stroke();
 X.strokeStyle='#ff3b30';X.beginPath();X.arc(0,0,120,a0,a0+(a1-a0)*.14);X.stroke();
 for(let i=0;i<=4;i++){const a=a0+(a1-a0)*i/4;X.lineWidth=6;X.strokeStyle='#e9edf3';X.beginPath();X.moveTo(Math.cos(a)*96,Math.sin(a)*96);X.lineTo(Math.cos(a)*82,Math.sin(a)*82);X.stroke()}
 txt('E',Math.cos(a0)*72,Math.sin(a0)*72-4,34,'#ff3b30',0,'900 ');txt('F',Math.cos(a1)*72,Math.sin(a1)*72-4,34,'#e9edf3',0,'900 ');
 const a=a0+(a1-a0)*lvl+Math.sin(t*14)*.012;X.strokeStyle='#ff6b2c';X.lineWidth=9;X.beginPath();X.moveTo(-Math.cos(a)*20,-Math.sin(a)*20);X.lineTo(Math.cos(a)*112,Math.sin(a)*112);X.stroke();
 X.fillStyle='#3a3f4a';X.beginPath();X.arc(0,0,22,0,Math.PI*2);X.fill();
 const on=o.blink==null||(Math.sin(t*8)>-.2);if(on){X.shadowColor='#ffa000';X.shadowBlur=40}txt('⛽',0,62,58,on?'#ffa000':'#4a3a20',0,'900 ');X.shadowBlur=0;
 X.restore();if(o.day){UI();const w=Math.max(220,o.day.length*34+70);rr(x-w/2,y+190*s,w,78,39,'#ffd23f',0);txt(o.day,x,y+190*s+52,44,'#14161c',0,'900 ')}
 if(o.sub){UI();txt(o.sub,x,y+190*s+(o.day?150:52),54,'#ffffff',10,'900 ')}}
// cast
const DAD9=mkChar({shirt:0xc0392b,pants:0x2d3446,hair:0x15100c,style:'side',mus:1,skin:0xc68642,shoes:0x2b2b2b});addScarf(DAD9,0xf1c40f);
const LEO9=mkChar({shirt:0x7b5cd6,pants:0x34495e,hood:1,hair:0x3b2314,style:'spiky',skin:0xc68642,shoes:0xffd23f});addBackpack(LEO9,0x1aa35a);
