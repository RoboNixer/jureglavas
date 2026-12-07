// ===== KIT v27 (2026-12-07 16:00 POLICEMAN 'valid passport'): AIRPORT check-in hall set + traveller/agent cast + passport/X-ray/plane props =====
// AIR set at x=1100 (local coords). Floor 18x18 polished tiles. Back wall z=-7 = floor-to-ceiling GLASS (mullions only) onto a sunny apron:
// tarmac, runway stripes, a parked jet PLANE3 (planeGo(p) = taxi + take-off, p 0..1), distant terminal + control tower, sky backdrop with clouds.
// Check-in desks at z=-2.5 (x=-3.6, 0, 3.6; agent behind at z=-3.2 ry=0, traveller in front at z=-1.5 ry=PI), monitors 'CHECK-IN 12',
// red ALARM beacon on desk 0 (airMood(t,{alarm,cops})), hanging DEPARTURE board (z=-4.6, y=4.6), queue stanchions, pillars, palms,
// X-RAY machine along x at local x=4.6..6.6, z=1.6 (belt, tunnel, screen XRSCR 'VALID ✓'), extras PAX1/PAX2 pulling suitcases (paxWalk(t)).
// Props: PASS3 (burgundy passport, pinTo a hand), XBAG tray. Cast: TRAV (traveller: mustard coat, beard, side hair), AGENT (navy uniform, red scarf, pony).
const AIR=new THREE.Group();AIR.position.x=1100;SC.add(AIR);SETS.air=[AIR,1100];
let AIRALARM,AIRALARML,AIRBOARD,XRSCR,XRTEX={},PLANE3,AIRCOP=[];
(function(){const G=AIR;
 const tile=ctex(256,256,(c)=>{for(let y=0;y<4;y++)for(let x=0;x<4;x++){c.fillStyle=(x+y)%2?'#e9edf2':'#d9dfe7';c.fillRect(x*64,y*64,64,64)}c.strokeStyle='rgba(120,130,150,.35)';c.lineWidth=2;for(let i=0;i<=4;i++){c.beginPath();c.moveTo(i*64,0);c.lineTo(i*64,256);c.stroke();c.beginPath();c.moveTo(0,i*64);c.lineTo(256,i*64);c.stroke()}},[6,6]);
 const fl=new THREE.Mesh(new THREE.PlaneGeometry(18,18),new THREE.MeshLambertMaterial({map:tile}));fl.rotation.x=-Math.PI/2;fl.position.z=2;fl.receiveShadow=true;G.add(fl);
 // walking line (yellow) + carpet runner
 box(18,.012,.12,MB(0xf2c94c),0,.012,.6,G,false);box(2.2,.012,10,0x2b4a7a,0,.008,5,G,false);
 // side walls + ceiling
 box(.3,7,18,0xf4f1ea,-9,3.5,2,G);box(.3,7,18,0xf4f1ea,9,3.5,2,G);box(18,.3,18,0xf7f7f4,0,7,2,G,false);
 for(let i=-3;i<=3;i++){box(.9,.06,10,MB(0xfffbe8),i*2.4,6.84,1,G,false)}
 // glass back wall: mullions + top beam (no glass pane so the apron is real 3D behind)
 box(18,.5,.4,0x5a6578,0,6.75,-7,G);box(18,.25,.4,0x5a6578,0,.12,-7,G);for(let i=-4;i<=4;i++)box(.14,6.6,.3,0x5a6578,i*2.2,3.4,-7,G);box(18,.1,.2,0x5a6578,0,3.6,-7,G,false);
 // outside: tarmac, runway, terminal, tower, sky
 const tar=new THREE.Mesh(new THREE.PlaneGeometry(80,60),new THREE.MeshLambertMaterial({color:0x7b8088}));tar.rotation.x=-Math.PI/2;tar.position.set(0,-.02,-37);G.add(tar);
 for(let i=-10;i<=10;i++)box(1.8,.02,.3,MB(0xffffff),i*4,.0,-22,G,false);box(80,.02,.12,MB(0xf2c94c),0,.0,-12,G,false);box(80,.02,4,0x5d626a,0,-.01,-22,G,false);
 const sky=new THREE.Mesh(new THREE.PlaneGeometry(140,60),new THREE.MeshBasicMaterial({map:ctex(512,256,(c)=>{const g=c.createLinearGradient(0,0,0,256);g.addColorStop(0,'#5fa8e8');g.addColorStop(1,'#d8ecfa');c.fillStyle=g;c.fillRect(0,0,512,256);c.fillStyle='rgba(255,255,255,.9)';[[60,60,40],[200,40,55],[360,70,45],[460,36,30],[290,110,30]].forEach(([x,y,r])=>{c.beginPath();c.ellipse(x,y,r,r*.4,0,0,7);c.ellipse(x+r*.6,y-6,r*.6,r*.35,0,0,7);c.fill()});c.fillStyle='#8aa0b8';for(let i=0;i<14;i++){const h=10+rnd(i+3)*30;c.fillRect(i*38,236-h,30,h+20)}})}));sky.position.set(0,22,-62);G.add(sky);
 box(30,5,4,0xc9d3dc,-18,2.5,-44,G);for(let i=0;i<10;i++)box(2,1.4,.1,MB(0x9fc4e6),-30+i*2.6,3,-41.9,G,false);
 const tw=new THREE.Group();tw.position.set(16,0,-46);G.add(tw);cyl(1,12,0xd9dfe6,0,6,0,tw,10);cyl(2.2,1.8,0x2f4a6a,0,12.6,0,tw,10);cyl(2.4,.3,0xe9eef3,0,13.6,0,tw,10);
 // the jet
 PLANE3=new THREE.Group();G.add(PLANE3);(function(){const W=0xf6f8fb,B=0x2a6fd6;const fu=new THREE.Mesh(new THREE.CylinderGeometry(1.1,1.1,16,14),ML(W));fu.rotation.z=Math.PI/2;fu.castShadow=true;PLANE3.add(fu);
  const nose=new THREE.Mesh(new THREE.SphereGeometry(1.1,14,10,0,Math.PI*2,0,Math.PI/2),ML(W));nose.rotation.z=-Math.PI/2;nose.position.x=8;PLANE3.add(nose);
  const tl=new THREE.Mesh(new THREE.ConeGeometry(1.1,3,14),ML(W));tl.rotation.z=Math.PI/2;tl.position.x=-9.5;PLANE3.add(tl);
  box(16.2,.35,2.24,B,0,-.35,0,PLANE3,false);box(4,.18,18,0xdfe5ee,0,-.4,0,PLANE3);box(1.8,3.4,.2,B,-9.4,2.2,0,PLANE3);box(2,.15,6,0xdfe5ee,-9.6,.6,0,PLANE3);
  [-4,4].forEach(z=>{const e=cyl(.6,2.2,0x9aa4b2,1,-1.1,z,PLANE3,12);e.rotation.z=Math.PI/2});
  for(let i=0;i<16;i++)box(.3,.32,.02,MB(0x1f2c44),-6+i*.8,.45,1.1,PLANE3,false);box(.6,.5,.02,MB(0x1f2c44),7.6,.65,.9,PLANE3,false);
  [[6,0],[-1,-1.6],[-1,1.6]].forEach(([x,z])=>{box(.1,1.2,.1,0x444444,x,-1.6,z,PLANE3,false);cyl(.35,.3,0x222222,x,-2.2,z,PLANE3,10).rotation.x=Math.PI/2});
  PLANE3.position.set(-2,2.5,-17);PLANE3.rotation.y=Math.PI})();
 // check-in desks
 const mon=(txt,col)=>label(txt,320,160,col,'#ffffff',44);
 [-3.6,0,3.6].forEach((x,i)=>{box(2.6,1.05,.9,0xdfe3ea,x,.525,-2.5,G);box(2.8,.08,1.0,0x2d3a52,x,1.09,-2.5,G);box(2.4,.5,.04,0x2a6fd6,x,.6,-2.04,G,false);
  const m=new THREE.Group();m.position.set(x,2.6,-2.9);G.add(m);box(.04,1.4,.04,0x333333,0,.7,0,m,false);box(1.3,.62,.08,0x222831,0,1.4,0,m);box(1.2,.54,.01,mon(['CHECK-IN 12 ✈️','CHECK-IN 13','CHECK-IN 14'][i],['#1f6fd6','#3a4558','#3a4558'][i]),0,1.4,.045,m,false);
  box(1.2,.18,.6,0x33373f,x+1.7,.2,-2.3,G);box(1.1,.04,.55,0x111111,x+1.7,.31,-2.3,G,false);box(.5,.4,.06,0x22252c,x-.6,1.35,-2.75,G)});
 AIRALARM=new THREE.Mesh(new THREE.CylinderGeometry(.13,.15,.26,12),new THREE.MeshLambertMaterial({color:0x661111,emissive:0x220000}));AIRALARM.position.set(.9,1.26,-2.55);G.add(AIRALARM);
 AIRALARML=new THREE.PointLight(0xff2222,0,9);AIRALARML.position.set(.9,1.8,-2.2);G.add(AIRALARML);
 // departure board
 AIRBOARD=new THREE.Group();AIRBOARD.position.set(0,5.75,-5.8);G.add(AIRBOARD);box(.04,1.4,.04,0x333333,-2.5,1.3,0,AIRBOARD,false);box(.04,1.4,.04,0x333333,2.5,1.3,0,AIRBOARD,false);box(6.2,1.9,.14,0x15181f,0,0,0,AIRBOARD);
 const brd=(closed)=>new THREE.MeshBasicMaterial({map:ctex(640,200,(c)=>{c.fillStyle='#0d1016';c.fillRect(0,0,640,200);c.font='900 22px Inter';c.fillStyle='#f2c94c';c.fillText('DEPARTURES ✈',14,26);c.fillStyle='#8aa0b8';c.fillText('TIME   DESTINATION      GATE  STATUS',14,54);
  [['16:05','SUNNY BEACH','12'],['16:20','SNOW PEAKS','7'],['16:40','BIG CITY','3'],['17:10','ISLAND HOP','9']].forEach(([a,b,g],i)=>{const y=86+i*30;c.fillStyle='#fff';c.fillText(a,14,y);c.fillText(b,100,y);c.fillText(g,330,y);c.fillStyle=closed?'#ff5252':(i==0?'#7CFC9A':'#ffffff');c.fillText(closed?'CLOSED':(i==0?'BOARDING':'ON TIME'),420,y)})})});
 XRTEX.open=brd(0);XRTEX.closed=brd(1);AIRBOARD.scr=box(6,1.75,.01,XRTEX.open,0,0,.075,AIRBOARD,false);
 // queue stanchions with belts
 for(let i=0;i<6;i++){const x=-5+i*2;cyl(.05,1,0xb8bec8,x,.5,0,G,8);cyl(.18,.04,0x8a909a,x,.02,0,G,10);if(i<5)box(2,.07,.02,MB(0x2a6fd6),x+1,.92,0,G,false)}
 // pillars, palms, signs, benches
 [-7.2,7.2].forEach(x=>[-4.5,1.5,6].forEach(z=>box(.7,7,.7,0xe2e6ec,x,3.5,z,G)));
 [[-7.6,-5.8],[7.6,-5.8],[-7.6,4.5]].forEach(([x,z])=>{const g=new THREE.Group();g.position.set(x,0,z);G.add(g);cyl(.4,.7,0x7a5a3a,0,.35,0,g,10);cyl(.08,2.2,0x8a6a40,0,1.8,0,g,6);for(let k=0;k<6;k++){const l=box(1.3,.05,.3,0x3f8f4f,0,2.9,0,g,false);l.rotation.y=k*1.05;l.rotation.z=-.4;l.position.set(Math.cos(k*1.05)*.5,2.8,-Math.sin(k*1.05)*.5)}});
 box(2.6,.6,.06,label('GATES 1-20 →',512,120,'#f2c94c','#1a1a1a',70),5.4,5.6,-6.7,G,false);box(2.2,.6,.06,label('🛂 SECURITY',512,140,'#1f6fd6','#ffffff',70),-5.4,5.6,-6.7,G,false);
 clock3(G,0,6.2,-6.75,'16:00',0,.5);
 for(let k=0;k<2;k++){const b=new THREE.Group();b.position.set(-5.6,0,3.8+k*1.6);G.add(b);for(let s=0;s<3;s++){box(.6,.08,.6,0x2a6fd6,s*.66,.48,0,b);box(.6,.5,.08,0x2a6fd6,s*.66,.75,-.28,b)}box(2,.06,.06,0x888888,.66,.25,0,b,false)}
 // X-ray machine (along x)
 const xr=new THREE.Group();xr.position.set(5.6,0,1.8);G.add(xr);box(3.4,.08,.8,0x222222,0,.82,0,xr);box(3.6,.8,.9,0xbfc6d0,0,.4,0,xr);box(1.5,1.2,1.0,0x8fa0b6,0,1.45,0,xr);box(1.3,.8,.04,MB(0x111111),-.76,1.3,0,xr,false).rotation.y=Math.PI/2;
 for(let i=0;i<8;i++)box(.18,.14,.02,0x333333,-.72,1.3+(i%2)*.18,-.4+i*.1,xr,false);
 const sm=new THREE.Group();sm.position.set(1.0,1.6,.7);sm.rotation.y=-.5;xr.add(sm);box(.06,.6,.06,0x333333,0,-.3,0,sm,false);box(1.0,.66,.08,0x222831,0,.2,0,sm);
 XRTEX.v0=new THREE.MeshBasicMaterial({map:ctex(256,170,(c)=>{c.fillStyle='#0b2a3a';c.fillRect(0,0,256,170);c.fillStyle='#6fd3ff';c.font='900 22px Inter';c.fillText('X-RAY · SCANNING',14,28);c.fillStyle='rgba(111,211,255,.5)';c.fillRect(70,60,116,80)})});
 XRTEX.v1=new THREE.MeshBasicMaterial({map:ctex(256,170,(c)=>{c.fillStyle='#0b3a20';c.fillRect(0,0,256,170);c.fillStyle='#7CFC9A';c.font='900 22px Inter';c.fillText('X-RAY RESULT',14,28);c.font='900 46px Inter';c.fillText('VALID ✓',30,110)})});
 XRSCR=box(.92,.58,.01,XRTEX.v0,0,.2,.045,sm,false);
 // cop light washes through the glass
 [[-4,0xff2a2a],[4,0x2a5aff]].forEach(([x,c])=>{const l=new THREE.PointLight(c,0,16);l.position.set(x,3,-5);G.add(l);AIRCOP.push(l)});
})();
// props
const PASS3=new THREE.Group();SC.add(PASS3);(function(){box(.22,.3,.04,0x7a1f2b,0,0,0,PASS3);box(.1,.1,.01,MB(0xe8c25a),0,.03,.025,PASS3,false);box(.14,.02,.01,MB(0xe8c25a),0,-.08,.025,PASS3,false);PASS3.visible=false})();
const PASSC=PASS3.clone();SC.add(PASSC);PASSC.visible=false;
const XBAG=new THREE.Group();SC.add(XBAG);box(.6,.08,.42,0x4a5568,0,0,0,XBAG);XBAG.visible=false;
const PAX1=mkChar({shirt:0x8e44ad,pants:0x2c3e50,hair:0xe0c080,style:'pony',tiec:0x2ecc71,skin:0xf6d7b4,shoes:0xffffff});
const PAX2=mkChar({shirt:0x16a085,pants:0x3b3f48,hair:0x1a1a1a,style:'spiky',skin:0x6b4428,shoes:0xe74c3c});
const TRAV=mkChar({shirt:0xd9a020,pants:0x2f3b52,hair:0x2a1a10,style:'side',skin:0xb07850,shoes:0x8a5a30});addBeard(TRAV,0x2a1a10);
const AGENT=mkChar({shirt:0x1d3b6e,pants:0x1d3b6e,hair:0x5a2e14,style:'pony',tiec:0xc0392b,skin:0xf1c7a1,shoes:0x111111});addScarf(AGENT,0xc0392b);addLong(AGENT,0x5a2e14);
const PSUIT=[0xe74c3c,0xf1c40f].map(c=>{const g=new THREE.Group();SC.add(g);box(.5,.7,.28,c,0,.42,0,g);box(.06,.5,.06,0x333333,0,1.0,0,g,false);box(.3,.05,.05,0x333333,0,1.25,0,g,false);g.visible=false;return g});
function paxWalk(t,on=1){[[PAX1,-8,8,1,PSUIT[0],5.2],[PAX2,9,-7,-1,PSUIT[1],3.4]].forEach(([c,a,b,d,s,z],i)=>{const q=((t*.09+i*.45)%1);const x=1100+lerp(a,b,q);P(c,{t,x,z,ry:d>0?PI/2:-PI/2,walk:t,face:'happy:smile',aL:-.2});s.visible=on;s.position.set(x-d*.55,0,z+.05);c.g.visible=!!on})}
function airMood(t,o={}){const a=o.alarm?(Math.sin(t*14)>0?1:0):0;AIRALARM.material.color.setHex(o.alarm?(a?0xff2222:0x661111):0x661111);AIRALARM.material.emissive.setHex(a?0xaa0000:0x220000);AIRALARML.intensity=a*1.6;
 const ph=Math.floor(t*6)%2;AIRCOP[0].intensity=o.cops&&ph?2.2:0;AIRCOP[1].intensity=o.cops&&!ph?2.2:0;AIRBOARD.scr.material=o.closed?XRTEX.closed:XRTEX.open;XRSCR.material=o.xr?XRTEX.v1:XRTEX.v0}
function planeGo(p){const k=C(p);PLANE3.position.set(-2-k*k*34,2.5+Math.max(0,k-.55)*k*18,-17);PLANE3.rotation.set(0,Math.PI,-Math.max(0,k-.5)*.35)}
const _b3da=begin3d;begin3d=function(s,o){[PASS3,PASSC,XBAG].concat(PSUIT).forEach(p=>p.visible=false);PASS3.scale.set(1,1,1);if(typeof DOG3!='undefined')DOG3.scale.set(1,1,1);PLANE3.position.set(-2,2.5,-17);PLANE3.rotation.set(0,Math.PI,0);return _b3da(s,o)};
