// ---------- SANTA RUN KIT v41 (2026-12-10 22:00 REMINDER FOR TOMORROW, first 3D reminder reel). Reusable in the TOWN set (OX=800).
// SANTAS: 22 jogging Santa runners (mkChar red suit + black belt + white beard + Santa hat, mixed skin/heights): santaRun(t,{z0,spd,dad,hide})
//   runs the crowd down the road toward +z in a looping pack (x OX-2.4..OX+2.4); dad = a character to put in the middle of the pack.
// santaHat(c,on) (from xmas3d), santaSuit(c) turns any mkChar into a Santa (hat + beard). gown(c,col) = fluffy dressing gown skirt + collar + sash + slippers.
// ARCH41 start/finish inflatable arch with 'SANTA RUN' banner + bunting (TOWN x=0, z=-8). TENT41 'SUIT PICK-UP' gazebo with stacked red packs (TOWN x=-4.4, z=2.6);
//   PACK41 a red race pack (suit poking out) + packAt(c) puts it in a hand.
// Cast: DADN (Dad, normal: navy parka, dark curls, stubble), DADG (same Dad in a pink dressing gown + slippers), DADS (same Dad as Santa), MUM41 (teal coat, black braid), KID41 (yellow coat, ginger).
function santaHat(c,on){if(!c.shat){const g=new THREE.Group();g.position.set(0,.66,0);c.hd.add(g);box(.6,.1,.54,0xffffff,0,0,0,g,false);
  const cn=new THREE.Mesh(new THREE.ConeGeometry(.27,.5,8),ML(0xd62828));cn.position.set(.04,.28,-.02);cn.rotation.z=-.35;g.add(cn);
  const pm=new THREE.Mesh(new THREE.SphereGeometry(.07,8,6),ML(0xffffff));pm.position.set(.2,.5,-.02);g.add(pm);c.shat=g}c.shat.visible=!!on}
function santaSuit(c){santaHat(c,1);addBeard(c,0xffffff);box(.64,.1,.36,0xffffff,0,.44,0,c.body,false)}
function gown(c,col=0xf7a1c4){box(.72,.62,.44,col,0,.62,0,c.g);box(.7,.12,.42,0xffffff,0,.33,0,c.g,false);box(.66,.07,.38,0xffffff,0,1.0,0,c.body,false);
 box(.22,.12,.06,0xffffff,-.12,1.48,.18,c.body,false);box(.22,.12,.06,0xffffff,.12,1.48,.18,c.body,false);
 [-.16,.16].forEach(x=>box(.3,.12,.44,0xffd6e7,x,.06,.06,c.g,false))}
const SKIN41=[0xf2c9a0,0x8d5a3b,0xe0b18f,0xc68642,0xf6d7b4,0x5c3a21,0xd9a066];
const SANTAS=[];for(let i=0;i<22;i++){const c=mkChar({shirt:0xd62828,pants:0xd62828,belt:1,belly:i%3==0,skin:SKIN41[i%7],hair:0xffffff,style:'side',shoes:0x111111});santaSuit(c);c.g.visible=false;SANTAS.push(c)}
const DADN=mkChar({shirt:0x22335a,pants:0x2c3340,hair:0x1b1410,style:'slick',skin:0xc68642,shoes:0x3a2a1a,hood:1});
const DADG=mkChar({shirt:0xf7a1c4,pants:0xf2c9a0,hair:0x1b1410,style:'slick',skin:0xc68642,shoes:0xffd6e7});gown(DADG);
const DADS=mkChar({shirt:0xd62828,pants:0xd62828,belt:1,hair:0x1b1410,style:'slick',skin:0xc68642,shoes:0x111111});santaSuit(DADS);
const MUM41=mkChar({shirt:0x1f8a8a,pants:0x2b2f3a,hair:0x161616,style:'bun',skin:0x8d5a3b,shoes:0x5a1f2a});
const KID41=mkChar({shirt:0xf4c430,pants:0x34495e,hair:0xd35400,style:'spiky',freck:1,skin:0xf6d7b4,shoes:0x2e86de});
// pack layout: rows of runners, stable random offsets
const PK41=SANTAS.map((c,i)=>({x:-2.3+((i*37)%10)/10*4.6,z:-(Math.floor(i/4))*1.35-((i*13)%7)/10,ph:i*.73,s:.92+((i*29)%9)/60}));
function santaRun(t,o={}){const spd=o.spd??1.6,z0=(o.z0??0)+(o.move===0?0:t*spd);SANTAS.forEach((c,i)=>{if(o.hide&&o.hide(i)){c.g.visible=false;return}const k=PK41[i];
  P(c,{t,x:OX+k.x,z:z0+k.z,s:k.s,ry:0,walk:t+k.ph,wsp:15,face:i%4==0?'happy:grin':'happy:smile',aL:Math.sin((t+k.ph)*15)*.9-.3,aR:-Math.sin((t+k.ph)*15)*.9-.3})});
 return z0}
// start arch
const ARCH41=new THREE.Group();TOWN.add(ARCH41);ARCH41.position.set(0,0,-8);(function(G){[-3.3,3.3].forEach(x=>{cyl(.42,4.4,0xd62828,x,2.2,0,G,10);
  for(let k=0;k<5;k++)cyl(.45,.12,0xffffff,x,.6+k*.9,0,G,10)});
 const tx=ctex(1024,192,(c,w,h)=>{c.fillStyle='#d62828';c.fillRect(0,0,w,h);c.fillStyle='#fff';for(let i=0;i<w;i+=48){c.beginPath();c.arc(i+24,0,16,0,7);c.fill();c.beginPath();c.arc(i+24,h,16,0,7);c.fill()}
  c.font='900 118px Inter, sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillText('🎅 SANTA RUN 🎅',w/2,h/2+6)});
 const b=new THREE.Mesh(new THREE.BoxGeometry(7.2,1.3,.4),[ML(0xb71c1c),ML(0xb71c1c),ML(0xffffff),ML(0xb71c1c),new THREE.MeshLambertMaterial({map:tx}),new THREE.MeshLambertMaterial({map:tx})]);b.position.y=4.6;G.add(b);
 const bc=[0xffd23f,0x25d366,0x2e86de,0xffffff];for(let i=0;i<14;i++){const f=new THREE.Mesh(new THREE.ConeGeometry(.14,.3,3),ML(bc[i%4]));f.position.set(-3+i*.46,3.75-Math.sin(i/13*Math.PI)*.35,.2);f.rotation.z=Math.PI;G.add(f)}})(ARCH41);
// suit pick-up tent with stacked packs
function mkPack(par){const g=new THREE.Group();par.add(g);box(.5,.36,.22,0xc62828,0,0,0,g);box(.52,.06,.24,0xffffff,0,.12,0,g,false);box(.18,.12,.02,0xffffff,0,-.04,.12,g,false);return g}
const TENT41=new THREE.Group();TOWN.add(TENT41);TENT41.position.set(-4.6,0,2.6);TENT41.rotation.y=Math.PI/2;(function(G){[[-1.4,-.9],[1.4,-.9],[-1.4,.9],[1.4,.9]].forEach(([x,z])=>cyl(.05,2.3,0xdddddd,x,1.15,z,G,6));
 const roof=new THREE.Mesh(new THREE.ConeGeometry(2.2,.9,4),[ML(0xd62828)][0]);roof.position.y=2.75;roof.rotation.y=Math.PI/4;roof.scale.set(1,1,.7);G.add(roof);
 const st=ctex(512,96,(c,w,h)=>{for(let i=0;i<8;i++){c.fillStyle=i%2?'#ffffff':'#d62828';c.fillRect(i*64,0,64,h)}});const val=new THREE.Mesh(new THREE.BoxGeometry(2.9,.3,.02),new THREE.MeshLambertMaterial({map:st}));val.position.set(0,2.2,.92);G.add(val);
 box(2.6,.08,.9,0xf0e6d2,0,.9,.1,G);[-1.2,1.2].forEach(x=>box(.06,.9,.8,0x8a8a8a,x,.45,.1,G));
 for(let i=0;i<9;i++){const p=mkPack(G);p.position.set(-.9+(i%3)*.6,1.12+Math.floor(i/3)*.38,.1)}
 const sg=ctex(512,160,(c,w,h)=>{c.fillStyle='#ffffff';c.fillRect(0,0,w,h);c.fillStyle='#d62828';c.font='900 64px Inter, sans-serif';c.textAlign='center';c.fillText('SUIT PICK-UP',w/2,70);c.fillStyle='#333';c.font='800 46px Inter, sans-serif';c.fillText('FRIDAY 14:00-19:00',w/2,130)});
 const s=new THREE.Mesh(new THREE.PlaneGeometry(1.8,.56),new THREE.MeshBasicMaterial({map:sg}));s.position.set(0,1.62,.62);G.add(s)})(TENT41);
const PACK41=mkPack(SC);PACK41.visible=false;
function packAt(c,on=1){if(!on){PACK41.visible=false;return}if(PACK41.parent!==c.AR){c.AR.add(PACK41)}PACK41.position.set(0,-.82,.12);PACK41.rotation.set(0,0,0);PACK41.visible=true}
// dog's dressing gown (pink coat on REX)
const RGOWN=new THREE.Group();REX.add(RGOWN);box(.4,.26,.6,0xf7a1c4,0,.5,0,RGOWN,false);box(.42,.06,.62,0xffffff,0,.37,0,RGOWN,false);box(.36,.1,.12,0xffffff,0,.6,.3,RGOWN,false);box(.06,.1,.5,0xffffff,-.21,.48,0,RGOWN,false);RGOWN.visible=false;
