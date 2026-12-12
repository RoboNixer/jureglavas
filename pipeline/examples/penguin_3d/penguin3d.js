// ===== 3D kit v45 (2026-12-12 12:00 'In this town' #24): forget something = you turn into a PENGUIN. Until you do it =====
// penguin(c,k,t,o)  turns ANY character into a penguin (call AFTER P(c,...)): k 0..1 (>.5 = penguin, character hidden; use poof() at the switch).
//                   o: {waddle:t (side-to-side sway + flipper flap), slide:0..1 (belly-slide: lies flat, flippers back), flap:t (fast flap),
//                   col: scarf colour (keeps who it is readable), glasses:1, cap:0xcolour (flat cap), bow:1 (red bow tie = 'tuxedo'), blink}
//                   hidePengs() in base(). Penguin height ≈ 1.25 x character scale (so kids' penguins are small).
// SCHOOL53          SNOWHILL SCHOOL front in the town square (TOWN x 0, z -11; replaces RINK52 there): red-brick 2-storey front at z -14,
//                   12 windows with paper snowflakes, blue double door at TOWN x 1.6, gable clock, 'SNOWHILL SCHOOL' sign, railings along z -9 with
//                   a gate gap at TOWN x 1.6 (world gate OX+1.6, z -8.9), bike rack, snowy hedge, a ringing bell (schoolBell(t,ring)).
// LBOX53/lunchAt(c,n) one or two lunch boxes (red + blue, with handles) in c's right hand.
const PENGS=new Map();
function _mkPeng(o){const g=new THREE.Group(),b=new THREE.Group();g.add(b);g.body=b;const BK=0x1d2330,WH=0xf6f6f2,OR=0xff9a1f;
 const sp=(r,c,x,y,z,sx,sy,sz,par=b)=>{const m=new THREE.Mesh(new THREE.SphereGeometry(r,16,12),ML(c));m.position.set(x,y,z);m.scale.set(sx,sy,sz);m.castShadow=true;par.add(m);return m};
 sp(.42,BK,0,.62,0,1,1.35,.95);sp(.36,WH,0,.58,.12,.92,1.22,.82);           // body + belly
 const hd=new THREE.Group();hd.position.y=1.18;b.add(hd);g.head=hd;sp(.27,BK,0,0,0,1,.95,1,hd);sp(.17,WH,0,-.02,.17,1.1,.9,.6,hd);
 [-.09,.09].forEach(x=>{sp(.05,0xffffff,x,.05,.24,1,1,.5,hd);sp(.028,0x111111,x,.05,.265,1,1,.5,hd)});
 const bk=new THREE.Mesh(new THREE.ConeGeometry(.07,.2,8),ML(OR));bk.rotation.x=Math.PI/2;bk.position.set(0,-.04,.32);hd.add(bk);
 const fl=[-1,1].map(s=>{const p=new THREE.Group();p.position.set(s*.38,.85,0);b.add(p);sp(.1,BK,0,-.25,0,.45,1.5,.9,p);return p});g.fl=fl;
 [-.13,.13].forEach(x=>{const f=box(.16,.05,.24,OR,x,.03,.1,g,false)});
 if(o.col!=null){const sc=new THREE.Mesh(new THREE.TorusGeometry(.2,.065,8,20),ML(o.col));sc.rotation.x=Math.PI/2;sc.position.y=.96;b.add(sc);box(.1,.28,.05,o.col,.12,.82,.2,b,false)}
 if(o.glasses){const gm=MB(0x222222);[-.09,.09].forEach(x=>{const r=new THREE.Mesh(new THREE.TorusGeometry(.065,.012,6,16),gm);r.position.set(x,.05,.27);hd.add(r)});box(.07,.012,.01,0x222222,0,.06,.28,hd,false)}
 if(o.cap!=null){sp(.25,o.cap,0,.16,-.02,1.05,.4,1.05,hd);box(.3,.03,.16,o.cap,0,.12,.22,hd,false)}
 if(o.bow){box(.09,.07,.04,0xd62b2b,0,.98,.33,b,false);[-1,1].forEach(s=>{const w=new THREE.Mesh(new THREE.ConeGeometry(.06,.12,4),ML(0xd62b2b));w.rotation.z=s*Math.PI/2;w.position.set(s*.08,.98,.33);b.add(w)})}
 return g}
function penguin(c,k,t=0,o={}){let g=PENGS.get(c);if(!g){g=_mkPeng(o);SC.add(g);PENGS.set(c,g)}const on=k>.5;g.visible=on;if(!on)return;c.g.visible=false;
 const s=c.g.scale.x;g.position.copy(c.g.position);g.position.y=0;g.rotation.set(0,c.g.rotation.y,0);g.scale.setScalar(s*1.05);
 const sl=C(o.slide||0),w=o.waddle;g.body.rotation.set(-sl*1.45,0,w!=null?Math.sin(w*9)*.2*(1-sl):0);g.body.position.set(0,sl*.42,sl*.55);
 g.fl.forEach((f,i)=>{const fl=o.flap!=null?Math.sin(o.flap*22+i*3)*.9:w!=null?Math.sin(w*9+i*Math.PI)*.35:.1;f.rotation.z=(i?1:-1)*(.15+Math.abs(fl)*.6)*(1-sl)+(i?1:-1)*sl*.1;f.rotation.x=sl*1.2});
 g.head.rotation.set(sl*1.1,0,w!=null?Math.sin(w*9+1)*.12:0)}
function hidePengs(){PENGS.forEach(g=>g.visible=false)}
// ---- SNOWHILL SCHOOL front in the town square ----
let BELL53=null;const SCHOOL53=new THREE.Group();TOWN.add(SCHOOL53);SCHOOL53.position.set(0,0,-11);(function(G){
 const brick=ctex(256,256,(c)=>{c.fillStyle='#a8452f';c.fillRect(0,0,256,256);c.fillStyle='rgba(255,230,210,.25)';for(let y=0;y<256;y+=16){c.fillRect(0,y,256,2);for(let x=(y/16)%2*16;x<256;x+=32)c.fillRect(x,y,2,16)}});
 const wm=new THREE.MeshLambertMaterial({map:brick});const wall=new THREE.Mesh(new THREE.BoxGeometry(7.4,3.6,1.2),wm);wall.position.set(0,1.8,-3.2);wall.castShadow=wall.receiveShadow=true;G.add(wall);
 const roof=new THREE.Mesh(new THREE.CylinderGeometry(.1,.1,7.8,3),ML(0x3b3f4a));// placeholder thin ridge
 box(7.8,.25,1.6,0xffffff,0,3.72,-3.2,G); // snowy roof edge
 const gab=new THREE.Mesh(new THREE.ConeGeometry(1.3,1.1,4),new THREE.MeshLambertMaterial({map:brick}));gab.rotation.y=Math.PI/4;gab.position.set(1.6,4.3,-3.0);gab.scale.set(1,1,.5);G.add(gab);
 const clk=new THREE.Mesh(new THREE.CircleGeometry(.36,24),MB(0xfff7e0));clk.position.set(1.6,4.25,-2.55);G.add(clk);
 [[.0,.24,.04],[.5,.18,.05]].forEach(([a,l,w])=>{const h=box(w,l,.02,0x222222,1.6,4.25+l/2,-2.53,G,false)});
 const snow=ctex(64,64,(c)=>{c.fillStyle='#bfe3ff';c.fillRect(0,0,64,64);c.strokeStyle='#fff';c.lineWidth=4;for(let i=0;i<3;i++){c.beginPath();const a=i*Math.PI/3;c.moveTo(32-Math.cos(a)*22,32-Math.sin(a)*22);c.lineTo(32+Math.cos(a)*22,32+Math.sin(a)*22);c.stroke()}});
 const winM=new THREE.MeshBasicMaterial({map:snow});
 for(let r=0;r<2;r++)for(let i=0;i<6;i++){const x=-3.0+i*1.2;if(r==0&&Math.abs(x-1.6)<.7)continue;box(.82,.82,.04,0xffffff,x,1.1+r*1.45,-2.58,G,false);const w=new THREE.Mesh(new THREE.PlaneGeometry(.7,.7),winM);w.position.set(x,1.1+r*1.45,-2.55);G.add(w)}
 box(1.2,2.0,.06,0x2f6fd1,1.6,1.0,-2.57,G);box(.03,2.0,.08,0x1b4a99,1.6,1.0,-2.54,G,false);box(1.5,.15,.3,0xffffff,1.6,2.1,-2.5,G,false);
 const sg=new THREE.Mesh(new THREE.PlaneGeometry(3.0,.55),new THREE.MeshBasicMaterial({map:ctex(560,104,(c)=>{c.fillStyle='#173a6b';c.fillRect(0,0,560,104);c.strokeStyle='#ffd23f';c.lineWidth=6;c.strokeRect(4,4,552,96);c.fillStyle='#fff';c.font='900 58px sans-serif';c.textAlign='center';c.fillText('SNOWHILL SCHOOL',280,74)})}));
 sg.position.set(-1.2,3.25,-2.55);G.add(sg);
 // bell on a bracket
 const bg=new THREE.Group();bg.position.set(3.2,3.1,-2.4);G.add(bg);box(.6,.06,.06,0x333333,-.25,.15,0,bg,false);const bell=new THREE.Mesh(new THREE.ConeGeometry(.16,.24,12,1,true),MB(0xe0b23a));bell.material.side=THREE.DoubleSide;bell.position.y=-.02;const bp=new THREE.Group();bp.add(bell);bg.add(bp);BELL53=bp;
 // railings with gate gap at x 1.6 (z +2.1 local = world -8.9)
 for(let x=-3.6;x<=3.6;x+=.3){if(Math.abs(x-1.6)<.55)continue;box(.04,.9,.04,0x2b3a2f,x,.45,2.1,G,false)}box(3.1,.05,.06,0x2b3a2f,-2.1,.88,2.1,G,false);box(2.6,.05,.06,0x2b3a2f,2.4,.88,2.1,G,false);
 box(3.1,.04,.06,0x2b3a2f,-2.1,.3,2.1,G,false);box(2.6,.04,.06,0x2b3a2f,2.4,.3,2.1,G,false);
 [1.05,2.15].forEach(x=>box(.14,1.2,.14,0x2b3a2f,x,.6,2.1,G));
 // bike rack + bikes (simple), snowy hedge, playground snow
 for(let i=0;i<3;i++){const x=-2.8+i*.5;[-.25,.25].forEach(z=>{const w=new THREE.Mesh(new THREE.TorusGeometry(.2,.03,6,14),ML(0x222222));w.position.set(x,.22,z+.2);w.rotation.y=Math.PI/2;G.add(w)});box(.04,.04,.5,[0xff6b81,0x25d366,0xffd23f][i],x,.38,.2,G,false)}
 [[-3.0,-1.9,2.2],[3.0,-1.9,1.8]].forEach(([x,z,w])=>{const h=new THREE.Mesh(new THREE.SphereGeometry(.5,10,6),ML(0x2f6b3a));h.scale.set(w,.7,.6);h.position.set(x,.35,z);G.add(h);const s=new THREE.Mesh(new THREE.SphereGeometry(.5,10,6),ML(0xffffff));s.scale.set(w*.95,.25,.55);s.position.set(x,.72,z);G.add(s)});
 const sn=new THREE.Mesh(new THREE.PlaneGeometry(7.6,4.6),ML(0xf4f8ff));sn.rotation.x=-Math.PI/2;sn.position.set(0,.025,-.4);sn.receiveShadow=true;G.add(sn);
 const L=new THREE.PointLight(0xffe2b8,.8,10);L.position.set(1.6,2.6,-1.6);G.add(L)})(SCHOOL53);
function schoolBell(t,ring){if(BELL53)BELL53.rotation.z=ring?Math.sin(t*18)*.45:0}
// ---- lunch boxes in hand ----
const LBOX53=new THREE.Group();SC.add(LBOX53);(function(g){[[0xe74c3c,-.13],[0x2f7de1,.13]].forEach(([c,x],i)=>{const b=new THREE.Group();b.position.x=x;g.add(b);box(.22,.16,.12,c,0,-.12,0,b);box(.24,.03,.14,0xffffff,0,-.03,0,b,false);box(.1,.05,.02,0x333333,0,.03,0,b,false)})})(LBOX53);LBOX53.visible=false;PHONES.push(LBOX53);
function lunchAt(c,n=2){const v=new THREE.Vector3(0,-.72,.08);c.AR.localToWorld(v);LBOX53.position.copy(v);LBOX53.rotation.set(0,c.g.rotation.y,0);LBOX53.scale.setScalar(c.g.scale.x);LBOX53.children[1].visible=n>1;LBOX53.visible=true}
// cast
const DAD53=mkChar({shirt:0x2e7d5b,pants:0x2b2f3a,hair:0x1a1210,style:'side',glasses:1,stubble:1,skin:0x8d5a3b,shoes:0x3a2a1a});
const MUM53=mkChar({shirt:0xf0a030,pants:0x34495e,hair:0xe8c070,style:'bun',skin:0xf2c9a0,shoes:0x222222});
const KID53=mkChar({shirt:0xd6336c,pants:0x2c3e50,hair:0x1a1210,style:'pony',tiec:0xffd23f,skin:0xa8714a,shoes:0xffffff});
const KID53B=mkChar({shirt:0x2f7de1,pants:0x3b3f4a,hair:0x1a1210,style:'side',skin:0xa8714a,shoes:0xffffff});
const GPA53=mkChar({shirt:0x6b4f3a,pants:0x3a3a3a,hair:0xdddddd,style:'bald',skin:0xf2c9a0,shoes:0x3a2a1a});
addLong(MUM53,0xe8c070);
