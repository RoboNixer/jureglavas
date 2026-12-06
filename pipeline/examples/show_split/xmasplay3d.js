// ---------- kit v25 (2026-12-06 14:00 HALF-HALF): SCHOOL WINTER SHOW on the STAGE set + paper WALL CALENDAR in HOME.
// SHOWSIGN covers the awards sign ('WINTER SHOW'), STREE3 lit Christmas tree on stage, SNOWF paper snowflakes hanging over the stage,
// RSV 'RESERVED: DAD' card on the front-row centre seat (stage-local x 0, z 2.6), starOn(c,on) = a big yellow star costume behind any head,
// WALLCAL big paper calendar on the HOME back wall (x 500.9, y 2.15, z -3.79): calPage(lift 0..1) lifts the NOVEMBER page up on its hinge to show
// DECEMBER ('10 Ela's show 6pm' circled) and lets it fall back. Cast DAD12 (maroon jumper, black side hair, beard, warm skin) + ELA (kid, star costume).
const SHOWSIGN=box(6.6,1.45,.08,label('⭐ WINTER SHOW ⭐',1024,220,'#0f5132','#fff4c2',96,1),0,5.0,-3.92,STAGE,false);
const STREE3=new THREE.Group();STREE3.position.set(-4.0,.6,-2.6);STAGE.add(STREE3);
(function(){const g=new THREE.MeshLambertMaterial({color:0x1f7a3d});cyl(.12,.5,0x5a3a1a,0,.25,0,STREE3,6);
 [[1.3,1.2,.9],[1.0,1.0,1.6],[.7,.9,2.25],[.4,.7,2.8]].forEach(([r,h,y])=>{const m=new THREE.Mesh(new THREE.ConeGeometry(r,h,9),g);m.position.y=y;m.castShadow=true;STREE3.add(m)});
 STREE3.bulbs=[];for(let i=0;i<26;i++){const a=i*2.4,y=.6+i*.09,r=1.25-i*.04;const b=box(.09,.09,.09,MB(0xffd23f),Math.cos(a)*r,y,Math.sin(a)*r,STREE3,false);STREE3.bulbs.push(b)}
 const st=new THREE.Mesh(new THREE.OctahedronGeometry(.22),MB(0xffd23f));st.position.y=3.25;STREE3.add(st)})();
const SNOWF=[];for(let i=0;i<9;i++){const s=box(.38,.38,.02,new THREE.MeshBasicMaterial({map:ctex(64,64,(c)=>{c.strokeStyle='#ffffff';c.lineWidth=5;c.lineCap='round';c.translate(32,32);for(let k=0;k<6;k++){c.rotate(Math.PI/3);c.beginPath();c.moveTo(0,0);c.lineTo(0,26);c.moveTo(0,15);c.lineTo(7,21);c.moveTo(0,15);c.lineTo(-7,21);c.stroke()}}),transparent:true}),-4.5+i*1.12,5.6-(i%3)*.5,-.6-(i%2)*.8,STAGE,false);s.ph=i;SNOWF.push(s)}
const RSV=box(.7,.34,.03,label('RESERVED: DAD',256,124,'#ffffff','#b3261e',34,1),0.28,1.5,3.08,STAGE,false);RSV.rotation.x=-.35;
const STARC=(function(){const sh=new THREE.Shape();for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,r=i%2?.32:.72;i?sh.lineTo(Math.cos(a)*r,-Math.sin(a)*r):sh.moveTo(Math.cos(a)*r,-Math.sin(a)*r)}
 const g=new THREE.ExtrudeGeometry(sh,{depth:.08,bevelEnabled:true,bevelSize:.03,bevelThickness:.03,bevelSegments:1});return g})();
function starOn(c,on){if(!c.star){c.star=new THREE.Mesh(STARC,new THREE.MeshLambertMaterial({color:0xffd23f,emissive:0x4a3a00}));c.star.position.set(0,.3,-.3);c.hd.add(c.star)}c.star.visible=!!on}
// WALL CALENDAR
const WALLCAL=new THREE.Group();WALLCAL.position.set(.9,2.15,-3.79);HOME.add(WALLCAL);
(function(){const page=(m,fn)=>new THREE.MeshLambertMaterial({map:ctex(256,320,(c)=>{c.fillStyle='#ffffff';c.fillRect(0,0,256,320);c.fillStyle=m=='NOVEMBER'?'#5b6472':'#c0392b';c.fillRect(0,0,256,64);
   c.fillStyle='#fff';c.font='900 40px Inter';c.textAlign='center';c.fillText(m,128,46);c.strokeStyle='#d5d9de';c.lineWidth=2;for(let i=0;i<=7;i++){c.beginPath();c.moveTo(8+i*34.3,80);c.lineTo(8+i*34.3,310);c.stroke()}for(let j=0;j<=5;j++){c.beginPath();c.moveTo(8,80+j*46);c.lineTo(248,80+j*46);c.stroke()}
   c.fillStyle='#8a929c';c.font='700 14px Inter';for(let d=0;d<30;d++)c.fillText(String(d+1),22+(d%7)*34.3,96+Math.floor(d/7)*46);if(fn)fn(c)})});
 box(1.0,1.25,.02,0x8a5a30,0,0,-.01,WALLCAL,false);
 const dec=new THREE.Mesh(new THREE.PlaneGeometry(.92,1.15),page('DECEMBER',(c)=>{c.strokeStyle='#e53935';c.lineWidth=5;c.beginPath();c.ellipse(127,172,24,20,0,0,7);c.stroke();
   c.fillStyle='#1d2b5a';c.font="900 22px 'Comic Relief',Inter";c.textAlign='left';c.fillText("Ela's show",124,212);c.fillText('6pm ⭐',150,236)}));dec.position.z=.01;WALLCAL.add(dec);
 const hinge=new THREE.Group();hinge.position.set(0,.575,.03);WALLCAL.add(hinge);const nov=new THREE.Mesh(new THREE.PlaneGeometry(.92,1.15),page('NOVEMBER'));nov.position.y=-.575;hinge.add(nov);
 const bk=new THREE.Mesh(new THREE.PlaneGeometry(.92,1.15),ML(0xeeeeee));bk.position.set(0,-.575,-.002);bk.rotation.y=Math.PI;hinge.add(bk);WALLCAL.hinge=hinge;
 box(.12,.08,.06,0x333333,0,.62,.04,WALLCAL,false)})();
function calPage(lift){WALLCAL.hinge.rotation.x=-lift*2.9}
function showLife(t){STREE3.bulbs.forEach((b,i)=>b.material.color.setHex([0xffd23f,0xe53935,0x4fc3f7,0x7a5a10][(Math.floor(t*4)+i)%4]));SNOWF.forEach(s=>{s.rotation.z=t*.4+s.ph;s.position.y+=Math.sin(t*1.3+s.ph)*.002})}
const DAD12=mkChar({shirt:0x8e2445,pants:0x2c3e50,hair:0x1c1c1c,style:'side',skin:0xc98d64,shoes:0x3a2814});addBeard(DAD12,0x1c1c1c);
const ELA=mkChar({shirt:0xffd23f,pants:0xffc21a,hair:0x3b2416,style:'pony',tiec:0xe53935,skin:0xd9a87e,shoes:0xffffff});
const _b3dxp=begin3d;begin3d=function(s,o){const r=_b3dxp(s,o);if(DAD12.star)DAD12.star.visible=false;calPage(0);return r};
