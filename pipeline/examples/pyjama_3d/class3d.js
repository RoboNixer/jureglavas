// ---------- CLASSROOM (x=1300, kit v10, 2026-12-02 19:00 LIFE 'pyjama day'): primary-school classroom. Back wall (z=-4) with a DOORWAY at x=-1.5
// (door leaf CLDOOR swings, corridor with lockers behind), whiteboard right of it (CLBOARD texture: 'PYJAMA DAY' or 'FRIDAY: PYJAMA DAY'), alphabet strip,
// bunting with fairy lights, wall clock, left wall with 2 snowy windows + radiator, right wall with coat pegs + kids' drawings, reading corner
// (bookshelf, bean bag, plant), teacher desk with apple + mug, small tables + chairs, round rainbow rug. classLight(t,'morning'|'warm'|'after').
// ONESIE KIT: addOnesie(c,kind,col) kind 'dino'|'unicorn'|'bear'|'bunny'|'panda'|'fox' (hood + ears/horn/spikes + tail), addCollar(c) school shirt collar.
const CLASS=new THREE.Group();CLASS.position.x=1300;SC.add(CLASS);SETS.class=[CLASS,1300];
let CLDOOR,CLBOARD={},CLBULBS=[],CLSKY,CLFLAKES=[];
(function(){const G=CLASS;
 const lino=ctex(256,256,(c)=>{c.fillStyle='#b9cfd8';c.fillRect(0,0,256,256);c.fillStyle='#a9c1cc';c.fillRect(0,0,128,128);c.fillRect(128,128,128,128);c.fillStyle='rgba(255,255,255,.18)';for(let i=0;i<30;i++)c.fillRect(rnd(i)*256,rnd(i+7)*256,6,3)},[8,8]);
 const f=new THREE.Mesh(new THREE.PlaneGeometry(16,16),new THREE.MeshLambertMaterial({map:lino}));f.rotation.x=-Math.PI/2;f.receiveShadow=true;G.add(f);
 const wp=ctex(256,256,(c)=>{c.fillStyle='#f7edd2';c.fillRect(0,0,256,256);c.fillStyle='#f1e4c2';for(let i=0;i<256;i+=32)c.fillRect(i,0,14,256)},[10,4]);const WM=new THREE.MeshLambertMaterial({map:wp});
 // back wall in 3 pieces around the doorway (x -2.15..-0.85, h 2.5)
 box(5.85,6,.3,WM,-5.075,3,-4,G);box(8.85,6,.3,WM,3.575,3,-4,G);box(1.3,3.5,.3,WM,-1.5,4.25,-4,G);
 box(.12,2.62,.36,0x2f5d8a,-2.2,1.31,-4,G);box(.12,2.62,.36,0x2f5d8a,-.8,1.31,-4,G);box(1.52,.12,.36,0x2f5d8a,-1.5,2.56,-4,G);
 CLDOOR=new THREE.Group();CLDOOR.position.set(-2.15,0,-3.86);G.add(CLDOOR);box(1.28,2.48,.07,0x3f7fbf,.64,1.24,0,CLDOOR);box(.4,.6,.02,0xcfe6f5,.64,1.75,.045,CLDOOR,false);box(.14,.06,.08,0xd4af37,1.12,1.2,.06,CLDOOR,false);
 box(.9,.3,.02,label('CLASS 2B',256,84,'#ffffff','#2f5d8a',52),-1.5,2.9,-3.83,G,false);
 // corridor behind: lockers + floor
 const lk=ctex(256,256,(c)=>{c.fillStyle='#e8eef0';c.fillRect(0,0,256,256);const cols=['#e74c3c','#f1c40f','#3498db','#2ecc71'];for(let i=0;i<4;i++){c.fillStyle=cols[i];c.fillRect(8+i*62,40,54,200);c.fillStyle='rgba(0,0,0,.25)';c.fillRect(16+i*62,60,38,6);c.fillRect(16+i*62,72,38,6);c.fillRect(46+i*62,140,6,20)}},[3,1]);
 box(8,4,.2,new THREE.MeshLambertMaterial({map:lk}),-1.5,2,-6.6,G,false);const cf=new THREE.Mesh(new THREE.PlaneGeometry(8,3),ML(0xcfd8dc));cf.rotation.x=-Math.PI/2;cf.position.set(-1.5,.005,-5.3);G.add(cf);
 // whiteboard + tray + marker
 ['pj','fri'].forEach(k=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(3.0,1.45),new THREE.MeshLambertMaterial({map:ctex(680,320,(c)=>{c.fillStyle='#fbfdff';c.fillRect(0,0,680,320);c.textAlign='center';
   if(k=='pj'){c.fillStyle='#e8458b';c.font="900 92px 'Comic Relief',Inter";c.fillText('PYJAMA DAY!',340,150);c.font="72px 'Noto Color Emoji'";c.fillText('🧸 🦖 🦄',340,262)}
   else{c.fillStyle='#2b56c4';c.font="900 64px 'Comic Relief',Inter";c.fillText('FRIDAY =',340,110);c.fillStyle='#e8458b';c.font="900 78px 'Comic Relief',Inter";c.fillText('PYJAMA DAY',340,205);c.font="56px 'Noto Color Emoji'";c.fillText('🧸',340,285)}})}));
  m.position.set(.85,2.55,-3.84);G.add(m);CLBOARD[k]=m});
 box(3.2,1.65,.06,0xb0b8c0,.85,2.55,-3.88,G,false);box(3.1,.08,.16,0xb0b8c0,.85,1.76,-3.8,G);box(.25,.05,.05,0xc0392b,.4,1.82,-3.78,G,false);box(.25,.05,.05,0x2b56c4,.8,1.82,-3.78,G,false);
 // alphabet strip
 box(6,.4,.02,new THREE.MeshLambertMaterial({map:ctex(1024,68,(c)=>{const cl=['#e74c3c','#f39c12','#27ae60','#2980b9','#8e44ad'];for(let i=0;i<14;i++){c.fillStyle=cl[i%5];c.fillRect(i*73,0,70,68);c.fillStyle='#fff';c.font='900 46px Inter';c.textAlign='center';c.fillText('ABCDEFGHIJKLMN'[i],i*73+35,52)}})}),1.6,4.0,-3.83,G,false);
 clock3(G,4.6,3.0,-3.82,'8:00',0,.6);
 // bunting + fairy bulbs across the back wall
 for(let i=0;i<16;i++){const x=-5.4+i*.72,y=4.85-Math.sin(i/15*Math.PI)*.35;const fl=box(.32,.36,.02,[0xe74c3c,0xf1c40f,0x2ecc71,0x3498db,0xe84393][i%5],x,y,-3.82,G,false);fl.rotation.z=Math.PI/4;fl.scale.set(1,1,1);
  const b=box(.07,.07,.07,MB(0xfff1a8),x+.36,y+.12,-3.8,G,false);CLBULBS.push(b)}
 // left wall: windows with snowy sky + flakes, radiator
 box(.3,6,16,WM,-6,3,0,G);CLSKY=ctex(512,384,(c)=>{const g=c.createLinearGradient(0,0,0,384);g.addColorStop(0,'#9ec9ea');g.addColorStop(1,'#eef6fb');c.fillStyle=g;c.fillRect(0,0,512,384);
  c.fillStyle='#c7d6e2';for(let i=0;i<8;i++){c.beginPath();c.moveTo(i*70-20,384);c.lineTo(i*70+30,250-rnd(i)*60);c.lineTo(i*70+80,384);c.fill()}c.fillStyle='#ffffff';c.fillRect(0,330,512,54);
  c.fillStyle='#5f8a6a';for(let i=0;i<6;i++){c.beginPath();c.moveTo(40+i*85,340);c.lineTo(70+i*85,240);c.lineTo(100+i*85,340);c.fill();c.fillStyle='#fff';c.fillRect(62+i*85,262,16,6);c.fillStyle='#5f8a6a'}});
 [-1.4,1.6].forEach(z=>{const s=new THREE.Mesh(new THREE.PlaneGeometry(2.2,1.9),new THREE.MeshBasicMaterial({map:CLSKY}));s.rotation.y=Math.PI/2;s.position.set(-5.84,3.0,z);G.add(s);
  box(.22,.12,2.4,0xffffff,-5.8,1.98,z,G);box(.22,.12,2.4,0xffffff,-5.8,4.02,z,G);box(.22,2.1,.12,0xffffff,-5.8,3,z-1.14,G);box(.22,2.1,.12,0xffffff,-5.8,3,z+1.14,G);box(.16,2,.07,0xffffff,-5.8,3,z,G);
  box(.18,.7,1.8,0xf2f2f2,-5.75,.75,z,G);for(let k=0;k<8;k++)box(.2,.6,.06,0xdedede,-5.72,.75,z-.8+k*.23,G,false);
  for(let k=0;k<14;k++){const fl=box(.04,.04,.01,MB(0xffffff),-5.82,3,z,G,false);fl.rotation.y=Math.PI/2;fl.userData={z,k};CLFLAKES.push(fl)}});
 // right wall: drawings + coat pegs with coats and bags
 box(.3,6,16,WM,6,3,0,G);
 for(let i=0;i<6;i++){const d=box(.02,.6,.75,new THREE.MeshLambertMaterial({map:ctex(128,100,(c)=>{c.fillStyle='#fff';c.fillRect(0,0,128,100);c.lineWidth=6;c.strokeStyle=['#e74c3c','#27ae60','#2980b9','#f39c12','#8e44ad','#e84393'][i];c.beginPath();c.arc(40,50,22,0,7);c.stroke();c.beginPath();c.moveTo(70,85);c.lineTo(92,20);c.lineTo(114,85);c.stroke();c.fillStyle='#f1c40f';c.beginPath();c.arc(110,16,10,0,7);c.fill()})}),5.83,3.4+(i%2)*.8,-2.6+Math.floor(i/2)*1.1,G,false)}
 box(.08,.12,4.6,0x8a5a30,5.8,1.75,1.6,G);for(let i=0;i<7;i++){box(.12,.06,.12,0xd4af37,5.72,1.72,-.4+i*.66,G,false);box(.35,.75,.4,[0xc0392b,0x2980b9,0xf1c40f,0x27ae60,0x8e44ad,0xe67e22,0x16a085][i],5.6,1.3,-.4+i*.66,G)}
 // reading corner (left front): bookshelf, bean bag, plant
 box(.5,1.3,2.2,0x8a5a30,-5.5,.65,-2.6,G);for(let r=0;r<3;r++)for(let i=0;i<8;i++)box(.3,.32,.14,[0xc0392b,0x2980b9,0xf1c40f,0x27ae60,0x8e44ad][(i+r)%5],-5.4,.28+r*.42,-3.5+i*.25,G,false);
 const bb=new THREE.Mesh(new THREE.SphereGeometry(.55,8,6),ML(0xe84393));bb.scale.set(1,.6,1);bb.position.set(-4.6,.33,-.2);bb.castShadow=true;G.add(bb);plant3(G,-5.4,-3.5,1.1);
 // teacher desk (right back) with apple + mug + papers
 box(1.6,.08,.8,0x8a5a30,4.2,.85,-2.8,G);box(1.5,.8,.06,0x6b4a2e,4.2,.42,-2.42,G);box(.06,.8,.7,0x6b4a2e,3.45,.42,-2.8,G);box(.06,.8,.7,0x6b4a2e,4.95,.42,-2.8,G);
 box(.16,.16,.16,0xd7263d,4.6,.97,-2.7,G);box(.03,.07,.03,0x5a3d24,4.6,1.08,-2.7,G,false);box(.14,.18,.14,0xffffff,3.9,.98,-2.9,G);box(.5,.03,.36,0xffffff,4.2,.9,-2.8,G,false);
 // small tables + chairs (pushed to the sides) + round rainbow rug
 const tbl=(x,z,ry=0)=>{const g=new THREE.Group();g.position.set(x,0,z);g.rotation.y=ry;G.add(g);box(1.4,.06,.8,0xf3c26b,0,.6,0,g);[[-.62,-.32],[.62,-.32],[-.62,.32],[.62,.32]].forEach(([a,b])=>box(.06,.58,.06,0x6b6f78,a,.29,b,g,false));
  [[-.4,.62],[.4,.62]].forEach(([a,b],i)=>{box(.36,.05,.36,[0xe74c3c,0x3498db,0x2ecc71,0xf1c40f][(x*3+i)&3],a,.36,b,g);box(.36,.36,.05,[0xe74c3c,0x3498db,0x2ecc71,0xf1c40f][(x*3+i)&3],a,.56,b+.17,g,false);[[-.15,-.15],[.15,-.15],[-.15,.15],[.15,.15]].forEach(([c,d])=>box(.04,.34,.04,0x6b6f78,a+c,.17,b+d,g,false))});
  box(.3,.02,.22,0xffffff,-.3,.64,0,g,false);box(.08,.18,.08,0x27ae60,.3,.7,-.1,g,false);return g};
 tbl(-4.4,1.6,.2);tbl(4.6,.6,-.15);tbl(4.4,2.6,.1);tbl(-3.4,3.4,-.1);
 const rug=new THREE.Mesh(new THREE.CircleGeometry(2.2,24),new THREE.MeshLambertMaterial({map:ctex(256,256,(c)=>{['#e74c3c','#f39c12','#f1c40f','#2ecc71','#3498db','#8e44ad'].forEach((col,i)=>{c.fillStyle=col;c.beginPath();c.arc(128,128,128-i*20,0,7);c.fill()})})}));
 rug.rotation.x=-Math.PI/2;rug.position.set(.4,.012,-.4);rug.receiveShadow=true;G.add(rug);
 // ceiling + strip lights
 box(16,.2,16,0xf7f4ec,0,6,0,G,false);for(let i=-1;i<=1;i++)box(2.2,.06,.4,MB(0xffffff),i*3.5,5.88,0,G,false);
})();
function classLight(t,mode='morning'){const w=mode=='warm',a=mode=='after';CLBULBS.forEach((b,i)=>b.material.color.setHSL(.13,1,.55+.35*Math.max(0,Math.sin(t*4+i*1.7))));
 CLFLAKES.forEach(f=>{const{z,k}=f.userData;const y=((k*.37+t*.35)%1.9);f.position.set(-5.82,4.0-y,z-1+((k*.53)%2)+Math.sin(t*2+k)*.05)});
 HEMI.color.set(w?0xfff0d8:a?0xffe3c0:0xf2f6ff);HEMI.groundColor.set(w?0xb48a5a:0x8a96a6);HEMI.intensity=w?.95:.9;SUN.color.set(w?0xffd29a:a?0xffc58a:0xf4f8ff);SUN.intensity=w?.95:.8;
 SC.background=new THREE.Color(w?0xf6e4c6:0xe7eef4)}
// ---------- ONESIE KIT ----------
function addOnesie(c,kind,col){const H=c.hd;const sk=c.o.skin||0xf2c9a0;
 box(.62,.14,.56,col,0,.67,0,H);box(.62,.66,.1,col,0,.33,-.27,H);box(.07,.62,.48,col,-.3,.33,-.03,H);box(.07,.62,.48,col,.3,.33,-.03,H);
 box(.4,.42,.04,kind=='panda'?0xffffff:new THREE.Color(col).offsetHSL(0,-.05,.15).getHex(),0,1.08,c.o.belly?.24:.18,c.body,false);
 if(kind=='dino'){[[.8,.12],[.83,-.06],[.75,-.24],[.57,-.33],[.37,-.33]].forEach(([y,z])=>{const s=box(.12,.13,.12,0xf39c12,0,y,z,H);s.rotation.x=.78});
  for(let i=0;i<3;i++){const s=box(.12,.14,.12,0xf39c12,0,1.4-i*.25,-.22,c.body);s.rotation.x=.78}
  const tl=new THREE.Group();tl.position.set(0,.85,-.2);c.body.add(tl);box(.24,.22,.5,col,0,0,-.2,tl);box(.16,.16,.4,col,0,-.06,-.6,tl);box(.1,.12,.12,0xf39c12,0,.12,-.3,tl);c.tail=tl;
  box(.08,.06,.03,0xffffff,-.12,.64,.27,H,false);box(.08,.06,.03,0xffffff,.12,.64,.27,H,false)}
 if(kind=='unicorn'){const h=new THREE.Mesh(new THREE.ConeGeometry(.07,.32,6),ML(0xf7d14c));h.position.set(0,.88,.12);h.rotation.x=.3;H.add(h);[0xe74c3c,0xf39c12,0x2ecc71,0x3498db,0x9b59b6].forEach((m,i)=>box(.1,.24,.1,m,0,.72-i*.1,-.2-i*.03,H));box(.1,.14,.08,col,-.2,.8,0,H);box(.1,.14,.08,col,.2,.8,0,H)}
 if(kind=='bear'||kind=='panda'){const ec=kind=='panda'?0x222222:col;[-.22,.22].forEach(x=>{const e=new THREE.Mesh(new THREE.CylinderGeometry(.11,.11,.07,10),ML(ec));e.rotation.x=Math.PI/2;e.position.set(x,.82,0);H.add(e)})}
 if(kind=='bunny'){[-.13,.13].forEach((x,i)=>{const e=box(.11,.46,.06,col,x,1.0,-.02,H);e.rotation.z=(i?-1:1)*.12;box(.05,.34,.02,0xf7a1c4,x,1.0,.02,H,false).rotation.z=(i?-1:1)*.12})}
 if(kind=='fox'){[-.18,.18].forEach((x,i)=>{const e=new THREE.Mesh(new THREE.ConeGeometry(.11,.26,4),ML(col));e.position.set(x,.86,0);H.add(e);const t=new THREE.Mesh(new THREE.ConeGeometry(.05,.1,4),ML(0xffffff));t.position.set(x,.96,0);H.add(t)});
  const tl=new THREE.Group();tl.position.set(0,.85,-.2);c.body.add(tl);box(.2,.2,.5,col,0,-.05,-.25,tl).rotation.x=-.5;box(.16,.16,.16,0xffffff,0,-.22,-.52,tl);c.tail=tl}
}
function addCollar(c){box(.3,.08,.06,0xffffff,0,1.48,.17,c.body,false)}
function addMask(c){box(.54,.1,.04,0x2c2c54,0,.66,.24,c.hd,false);box(.12,.06,.02,0xf7a1c4,-.12,.66,.27,c.hd,false);box(.12,.06,.02,0xf7a1c4,.12,.66,.27,c.hd,false)}
// ---------- CAST v10 ----------
// YOU = dad (blond swept hair + short blond beard, glasses, rust parka, light skin). NOAH = kid in uniform (grey jumper, red tie, collar). NOAHD = same kid in the green DINO onesie.
const PAPI=mkChar({shirt:0xb5562f,pants:0x34495e,hair:0xd4a94e,style:'slick',glasses:1,skin:0xf2c9a0,shoes:0x5a3d24});addBeard(PAPI,0xc2953f);
const NOAH=mkChar({shirt:0x6f7a88,pants:0x2b2f3a,tie:0xc0392b,skin:0x8d5a3b,hair:0x14100c,shoes:0x111111});addCollar(NOAH);addBackpack(NOAH,0x2e86de);
const NOAHD=mkChar({shirt:0x58b947,pants:0x58b947,skin:0x8d5a3b,shoes:0x3f8f34});addOnesie(NOAHD,'dino',0x58b947);addBackpack(NOAHD,0x2e86de);
const TEACH=mkChar({shirt:0x16a085,pants:0x4a3a5a,skin:0xc68a5e,shoes:0x8e1f1f,glasses:1});addLong(TEACH,0x3a2010);
const TEACHP=mkChar({shirt:0xf5a3c7,pants:0xf5a3c7,skin:0xc68a5e,shoes:0xffffff,glasses:1});addLong(TEACHP,0x3a2010);addMask(TEACHP);
const KIDS=[['unicorn',0xf7b6d2,0xf3cfae],['bear',0x9a6a44,0x6e4630],['bunny',0xf2f2f2,0xe0ac7e],['panda',0xf4f4f4,0xf8dcc0],['fox',0xe67e22,0x9a6440],['dino',0x6fc3e8,0xc68a5e]].map(([k,col,sk])=>{const c=mkChar({shirt:col,pants:col,skin:sk,shoes:col,freck:k=='fox'});addOnesie(c,k,col);return c});
const _b3cl=begin3d;begin3d=function(s,o){CLDOOR.rotation.y=0;CLBOARD.pj.visible=true;CLBOARD.fri.visible=false;if(HOMESKY.grey)HOMESKY.grey.material.color.set(0xffffff);return _b3cl(s,o)};
function homeNight(t){homeMood('grey',t);HOMERAIN.visible=false;HOMESKY.grey.material.color.set(0x34406a);HEMI.color.set(0xffd9a8);HEMI.groundColor.set(0x3a3048);HEMI.intensity=.62;SUN.color.set(0xffc27a);SUN.intensity=.45;SC.background=new THREE.Color(0x232a45)}
