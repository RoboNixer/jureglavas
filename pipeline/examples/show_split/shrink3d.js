// ===== 3D kit v7 (2026-12-01 'In this town' #3): low-poly CAT with a tiny saddle (rideable), FLOWER STALL, bouquet in hand, cast DAD3 / MUM3 / KID3 =====
// catP(t,{x,z,ry,walk,s,sad,sit,tail,look}) poses the cat (faces +z at ry 0; walk = time for leg swing); ride(c,t,s,o) sits a character on the saddle (o.wave, o.phone)
// stall: FSTALL in the town at local (-5.9,0,-2.2), faces the road (+x). bouquet: BQ (attach with bqTo(c) -> right hand)
const CAT=new THREE.Group();SC.add(CAT);(function(){const g=CAT,O=0xe8873a,D=0xb85e1f,W=0xfff2e0;
 const body=new THREE.Group();body.position.y=.42;g.add(body);g.body=body;box(.42,.36,.86,O,0,0,0,body);box(.36,.06,.2,D,0,.18,.18,body,false);box(.36,.06,.2,D,0,.18,-.14,body,false);box(.3,.2,.5,W,0,-.12,.12,body,false);
 // saddle + stirrups
 box(.36,.06,.3,0xc0392b,0,.21,-.02,body);box(.2,.08,.06,0x8e1f1f,0,.26,.12,body);[-.2,.2].forEach(x=>box(.02,.16,.04,0x333333,x,.12,-.02,body,false));
 const hd=new THREE.Group();hd.position.set(0,.2,.5);body.add(hd);g.hd=hd;box(.4,.34,.34,O,0,0,0,hd);box(.22,.12,.1,W,0,-.08,.17,hd,false);box(.06,.05,.04,0xff7f9f,0,-.03,.19,hd,false);
 [-.13,.13].forEach(x=>{const e=new THREE.Mesh(new THREE.ConeGeometry(.08,.16,4),ML(O));e.position.set(x,.23,0);e.rotation.y=Math.PI/4;hd.add(e)});
 g.eyes=[];[-.1,.1].forEach(x=>{box(.1,.1,.02,0xfff6c8,x,.05,.175,hd,false);const p=box(.045,.08,.02,0x151515,x,.05,.186,hd,false);g.eyes.push(p);const l=box(.12,.05,.03,O,x,.12,.18,hd,false);l.rotation.z=x>0?-.4:.4;g.lids=(g.lids||[]).concat(l)});
 [-.07,.07].forEach(x=>{const w=box(.18,.01,.01,0xffffff,x*2.2,-.07,.18,hd,false);w.rotation.z=x>0?.15:-.15});
 g.legs=[];[[-.13,.3],[.13,.3],[-.13,-.3],[.13,-.3]].forEach(([x,z])=>{const p=new THREE.Group();p.position.set(x,.3,z);g.add(p);box(.11,.32,.11,O,0,-.16,0,p);box(.12,.05,.14,W,0,-.3,.02,p,false);g.legs.push(p)});
 g.tail=[];let par=body;for(let i=0;i<5;i++){const s=new THREE.Group();s.position.set(0,i?.13:.08,i?0:-.43);par.add(s);box(.08,.15,.08,i%2?D:O,0,.07,0,s);g.tail.push(s);par=s}
 g.visible=false;PHONES.push(g)})();
function catP(t,o={}){const g=CAT,s=o.s||1;g.visible=true;g.scale.set(s,s,s);const w=o.walk;g.position.set(o.x||0,(w!=null?Math.abs(Math.sin(w*8))*.03:0)+(o.y||0),o.z||0);g.rotation.y=o.ry||0;
 g.legs.forEach((l,i)=>l.rotation.x=w!=null?Math.sin(w*8+(i==0||i==3?0:Math.PI))*.55:0);
 if(o.sit){g.body.rotation.x=-.35;g.body.position.y=.4;g.legs[2].rotation.x=-1.2;g.legs[3].rotation.x=-1.2}else{g.body.rotation.x=0;g.body.position.y=.42}
 g.hd.rotation.set(o.sad?.25:(o.look?o.look[1]:0),o.look?o.look[0]:0,o.sad?.12:0);
 g.lids.forEach(l=>{l.position.y=o.sad?.09:.12;l.rotation.z=(l.position.x>0?1:-1)*(o.sad?.45:0)});
 const tw=o.sad?.15:1;g.tail.forEach((s,i)=>{s.rotation.x=(o.sad?.5:-.25)+Math.sin(t*3+i*.6)*.18*tw;s.rotation.z=Math.sin(t*2.2+i*.8)*.25*tw})}
// sit a character on the saddle (cat's local saddle top ≈ y .69, z -.02)
function ride(c,t,s,o={}){const g=CAT,k=g.scale.x,ry=g.rotation.y;const ly=(g.body.position.y+.24)*k,lz=-.04*k;
 const x=g.position.x+Math.sin(ry)*lz,z=g.position.z+Math.cos(ry)*lz,y=g.position.y+ly-.74*s;
 P(c,Object.assign({t,x,y,z,ry,s,face:'happy:grin'},o));c.LL.rotation.set(-1.25,0,-.35);c.LR.rotation.set(-1.25,0,.35);c.body.position.y=0}
// bouquet in the right hand
const BQ=new THREE.Group();(function(){[[0,.16,0,0xe8384f],[.09,.13,.05,0xff7fb0],[-.09,.13,.04,0xffd23f],[.05,.19,-.06,0xe8384f],[-.06,.2,-.05,0xffffff]].forEach(([x,y,z,c])=>{box(.1,.1,.1,c,x,y,z,BQ,false);box(.05,.05,.05,0xfff3a0,x,y+.05,z+.03,BQ,false)});
 const pp=new THREE.Mesh(new THREE.CylinderGeometry(.16,.04,.36,6),ML(0xf2e6c8));pp.position.y=-.02;BQ.add(pp);BQ.visible=false})();
function bqTo(c,on){if(BQ.parent!==c.AR){c.AR.add(BQ);BQ.position.set(0,-.82,.16);BQ.rotation.x=-.2}BQ.visible=!!on}
// FLOWER STALL on the left pavement
const FSTALL=new THREE.Group();(function(){const g=FSTALL;g.position.set(-5.9,0,-2.2);TOWN.add(g);
 box(1.1,.9,2.6,0x6b8f5a,0,.45,0,g);box(1.2,.08,2.7,0xf4efe6,0,.92,0,g);[[-.5,-1.25],[-.5,1.25],[.5,-1.25],[.5,1.25]].forEach(([x,z])=>box(.07,2.5,.07,0xeeeeee,x,1.25,z,g));
 const rf=box(1.6,.1,3.0,new THREE.MeshLambertMaterial({map:ctex(256,64,(c)=>{for(let i=0;i<8;i++){c.fillStyle=i%2?'#ffffff':'#2e9e6a';c.fillRect(i*32,0,32,64)}})}),.1,2.55,0,g);rf.rotation.z=-.18;
 box(.06,.55,2.2,label('FLOWERS 💐',512,120,'#2e9e6a','#ffffff',76),.58,2.05,0,g,false);
 const cols=[0xe8384f,0xffd23f,0xff7fb0,0xffffff,0xb06ad8,0xff8a3a];for(let i=0;i<6;i++){const b=new THREE.Group();b.position.set(.15,.96,-1.05+i*.42);g.add(b);cyl(.15,.3,0x4a6a8a,0,.15,0,b,8);for(let k=0;k<5;k++){box(.03,.3,.03,0x2f8a4a,Math.sin(k*1.3)*.07,.42,Math.cos(k*1.3)*.07,b,false);box(.1,.1,.1,cols[(i+k)%6],Math.sin(k*1.3)*.08,.6,Math.cos(k*1.3)*.08,b,false)}}
 box(.05,.4,.6,label('€8 💐',256,128,'#ffd23f','#151515',70),.58,.55,.7,g,false)})();
// cast
const DAD3=mkChar({shirt:0xb83a3a,pants:0x3b4a6b,hair:0x14100c,style:'spiky',stubble:1,skin:0x8d5a3b,shoes:0x5a3d24});
const MUM3=mkChar({shirt:0xf2b632,pants:0x2c3e50,skin:0xc68a5e,shoes:0x8e1f1f});addLong(MUM3,0x3a1a10);
const KID3=mkChar({shirt:0x3a7bd5,pants:0x34495e,hood:1,hair:0x14100c,style:'pony',tiec:0xffd23f,skin:0x8d5a3b,shoes:0xffffff});
const _b3s=begin3d;begin3d=function(s,o){CAT.visible=false;BQ.visible=false;return _b3s(s,o)};
