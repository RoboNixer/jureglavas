// ===== KIT v15 (2026-12-03 16:00 POLICEMAN 'library book returned early'): LIBRARY set + librarian/reader cast + book props =====
// LIB set at x=700 (local coords): back wall z=-6 with two tall arched snowy windows, wall-to-wall bookshelves (instanced coloured books),
// RETURNS desk at z=-2.6 (librarian stands behind at z=-3.3 facing +z, visitor in front at z≈-1.6 facing -z), entrance double door in the LEFT wall (x=-6.9, z=1.2),
// reading tables with green banker lamps, pendant lights, globe, ladder, book trolley, sleeping library cat on the desk, QUIET PLEASE sign, clock 10:00.
// libMood(t,{cops,snow}) sets the light (warm day + falling snow; cops = red/blue flashing through the windows/door). Props: BOOK3, OPENBK (openBook(flip)), MAG3, HANDSET, BRUSH3.
const LIB=new THREE.Group();LIB.position.x=700;SC.add(LIB);SETS.lib=[LIB,700];
let LIBSNOW,LIBCAT,LIBMON,LIBMONT={},LIBCOPL=[],LIBLAMPS=[];
(function(){const G=LIB;
 const par=ctex(256,256,(c)=>{for(let y=0;y<8;y++)for(let x=0;x<4;x++){c.fillStyle=['#a8743f','#b9824a','#9c6a38','#c08d55'][(x+y*3)%4];c.fillRect(x*64+(y%2)*32-32,y*32,64,32);c.strokeStyle='rgba(60,35,15,.35)';c.lineWidth=2;c.strokeRect(x*64+(y%2)*32-32,y*32,64,32)}},[10,10]);
 const fl=new THREE.Mesh(new THREE.PlaneGeometry(16,16),new THREE.MeshLambertMaterial({map:par}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;G.add(fl);
 const rug=new THREE.Mesh(new THREE.PlaneGeometry(4.6,3),new THREE.MeshLambertMaterial({map:ctex(256,170,(c)=>{c.fillStyle='#8e2f3a';c.fillRect(0,0,256,170);c.strokeStyle='#e8c070';c.lineWidth=8;c.strokeRect(14,14,228,142);c.strokeStyle='#2c4a6e';c.lineWidth=5;c.strokeRect(32,32,192,106);c.fillStyle='#e8c070';c.beginPath();c.ellipse(128,85,40,24,0,0,7);c.fill()})}));rug.rotation.x=-Math.PI/2;rug.position.set(0,.01,0.4);rug.receiveShadow=true;G.add(rug);
 const WALL=0xf1e3c6,TRIM=0x5a3a22;
 box(16,7,.3,WALL,0,3.5,-6.15,G);box(.3,7,16,WALL,-7,3.5,0,G);box(.3,7,16,WALL,7,3.5,0,G);box(16,.3,16,0xe8d8b8,0,7,0,G,false);
 box(16,.9,.06,TRIM,0,.45,-5.98,G,false);box(16,.12,.1,0x7a5232,0,5.2,-5.96,G,false);
 // windows (snowy street outside) with arches
 const out=ctex(256,512,(c)=>{const g=c.createLinearGradient(0,0,0,512);g.addColorStop(0,'#bcd7ee');g.addColorStop(1,'#eef5fb');c.fillStyle=g;c.fillRect(0,0,256,512);
  for(let i=0;i<6;i++){const x=i*48-10,h=170+rnd(i+4)*120;c.fillStyle=['#c7a48a','#a9b9c9','#d9b3a0'][i%3];c.fillRect(x,512-h-60,44,h);c.fillStyle='#ffffff';c.fillRect(x-4,512-h-66,52,12);c.fillStyle='#ffe9a8';for(let yy=512-h-40;yy<440;yy+=30)for(let xx=x+6;xx<x+38;xx+=16)c.fillRect(xx,yy,8,12)}
  c.fillStyle='#ffffff';c.fillRect(0,452,256,60);c.fillStyle='#2f5a3a';for(let i=0;i<3;i++){const x=40+i*90;c.beginPath();c.moveTo(x,330);c.lineTo(x-26,450);c.lineTo(x+26,450);c.fill()}c.fillStyle='#fff';for(let i=0;i<3;i++){const x=40+i*90;c.beginPath();c.moveTo(x,330);c.lineTo(x-12,390);c.lineTo(x+12,390);c.fill()}});
 [-2.6,2.6].forEach(x=>{box(1.9,3.2,.02,new THREE.MeshBasicMaterial({map:out}),x,2.9,-5.99,G,false);const ar=new THREE.Mesh(new THREE.CircleGeometry(.95,20,0,Math.PI),new THREE.MeshBasicMaterial({color:0xd6e6f4}));ar.position.set(x,4.5,-5.985);G.add(ar);
  box(2.1,.14,.2,TRIM,x,1.25,-5.92,G);box(.1,3.2,.08,TRIM,x,2.9,-5.95,G,false);box(1.9,.08,.08,TRIM,x,2.9,-5.95,G,false);box(.12,3.3,.14,TRIM,x-1.0,2.9,-5.95,G);box(.12,3.3,.14,TRIM,x+1.0,2.9,-5.95,G)});
 LIBSNOW=new THREE.Group();G.add(LIBSNOW);for(let i=0;i<70;i++){const s=box(.05,.05,.01,MB(0xffffff),0,0,0,LIBSNOW,false);s.userData={x:(rnd(i)*2-1)*.9+(i%2?2.6:-2.6),v:.3+rnd(i+9)*.4,o:rnd(i+3)*3.2}}
 // bookshelves with instanced books
 const units=[[-5.6,-5.75,0],[-4.0,-5.75,0],[4.0,-5.75,0],[5.6,-5.75,0],[0,-5.75,0,1]];
 [-4.4,-2.8,3.4,5.0].forEach(z=>units.push([6.75,z,-Math.PI/2]));[-4.4,-2.8].forEach(z=>units.push([-6.75,z,Math.PI/2]));[3.6].forEach(z=>units.push([-6.75,z,Math.PI/2]));
 const BC=[0xb03a2e,0x2e5e8e,0x3f7d4f,0xd9a03f,0x6d3f8e,0x2a2a35,0xc4683a,0x8a2f4f,0x3d8f8f,0xe6d6b0,0x5a7a3a];
 const bim=new THREE.InstancedMesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshLambertMaterial({color:0xffffff}),1400);let q=0;const M4=new THREE.Matrix4(),Q=new THREE.Quaternion(),S3=new THREE.Vector3(),V3=new THREE.Vector3(),E=new THREE.Euler(),col=new THREE.Color();
 units.forEach(([x,z,ry,low],ui)=>{const u=new THREE.Group();u.position.set(x,0,z);u.rotation.y=ry;G.add(u);const H=low?2.0:4.4,W=1.55;
  box(W,H,.5,0x6e4628,0,H/2,-.05,u);box(W-.1,H-.1,.05,0x4a2e18,0,H/2,-.27,u,false);const n=low?3:6;
  for(let s=0;s<n;s++){const y0=.12+s*(H-.2)/n;box(W-.08,.06,.46,0x8a5a34,0,y0,0,u,false);let bx=-W/2+.1;while(bx<W/2-.12&&q<1400){const w=.05+rnd(q*1.7+ui)*.07,h=.28+rnd(q*2.3+ui)*.16,lean=rnd(q*5.1)>.93?.25:0;
   V3.set(bx+w/2,y0+.03+h/2,.02);u.updateMatrixWorld(true);E.set(0,0,lean);Q.setFromEuler(E);S3.set(w,h,.32);M4.compose(V3,Q,S3);M4.premultiply(u.matrix);bim.setMatrixAt(q,M4);col.setHex(BC[Math.floor(rnd(q*3.3+ui)*BC.length)]);bim.setColorAt(q,col);q++;bx+=w+.008}}});
 bim.count=q;bim.castShadow=false;bim.receiveShadow=true;G.add(bim);
 // RETURNS desk
 box(3.4,.95,.9,0x5e3a20,0,.475,-2.6,G);box(3.6,.08,1.05,0x8a5a34,0,.99,-2.6,G);box(3.3,.6,.04,0x744a2a,0,.5,-2.13,G,false);
 box(1.5,.36,.04,label('RETURNS 📚',512,120,'#2f4a3a','#f6e7b8',68),0,.62,-2.12,G,false);
 const sg=new THREE.Group();sg.position.set(0,3.25,-2.6);G.add(sg);box(1.7,.42,.06,label('📚 RETURNS',512,128,'#7a2a2a','#fff3d0',70),0,0,0,sg);box(.02,.9,.02,0x333333,-.7,.6,0,sg,false);box(.02,.9,.02,0x333333,.7,.6,0,sg,false);
 for(let i=0;i<4;i++)box(.42,.08,.3,BC[i+2],-1.25,1.07+i*.08,-2.55,G).rotation.y=i*.2;
 LIBMON=new THREE.Group();LIBMON.position.set(1.0,1.03,-2.85);G.add(LIBMON);box(.7,.48,.06,0x22252c,0,.42,0,LIBMON);box(.1,.2,.1,0x22252c,0,.1,0,LIBMON);box(.3,.03,.2,0x22252c,0,.015,0,LIBMON);
 LIBMONT.a=new THREE.MeshBasicMaterial({map:ctex(256,170,(c)=>{c.fillStyle='#e9f1fb';c.fillRect(0,0,256,170);c.fillStyle='#2e5e8e';c.fillRect(0,0,256,30);c.fillStyle='#fff';c.font='900 20px Inter';c.fillText('LIBRARY · LOANS',10,22);c.fillStyle='#9ab';for(let y=46;y<160;y+=20)c.fillRect(12,y,150+rnd(y)*80,9)})});
 LIBMONT.b=new THREE.MeshBasicMaterial({map:ctex(256,170,(c)=>{c.fillStyle='#fff3f0';c.fillRect(0,0,256,170);c.fillStyle='#c0392b';c.fillRect(0,0,256,30);c.fillStyle='#fff';c.font='900 20px Inter';c.fillText('CARD: CHIEF',10,22);c.fillStyle='#c0392b';c.font='900 30px Inter';c.fillText('DUE: 2003',20,84);c.font='900 24px Inter';c.fillText('OVERDUE ⚠',20,130)})});
 LIBMON.scr=box(.62,.4,.01,LIBMONT.a,0,.42,.035,LIBMON,false);
 // brass bell + date stamp
 cyl(.08,.06,0xd4a72c,-.35,1.06,-2.4,G,12);box(.1,.12,.1,0x333333,.35,1.09,-2.45,G);box(.16,.04,.12,0x7a2a2a,.35,1.04,-2.45,G);
 // sleeping library cat on the desk
 LIBCAT=new THREE.Group();LIBCAT.position.set(-.55,1.03,-2.75);G.add(LIBCAT);const cc=0xe0913a;box(.42,.18,.26,cc,0,.09,0,LIBCAT);box(.2,.17,.2,cc,.26,.12,.02,LIBCAT);box(.05,.07,.04,cc,.22,.24,-.05,LIBCAT);box(.05,.07,.04,cc,.31,.24,-.05,LIBCAT);LIBCAT.tail=new THREE.Group();LIBCAT.tail.position.set(-.21,.05,0);LIBCAT.add(LIBCAT.tail);box(.32,.06,.06,cc,-.15,0,.08,LIBCAT.tail);
 // reading tables + green banker lamps + chairs
 [[3.6,1.6],[-3.6,1.6]].forEach(([x,z],i)=>{box(2.2,.08,1.1,0x7a4a28,x,.86,z,G);[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>box(.08,.84,.08,0x5a3418,x+a*1.0,.42,z+b*.45,G));
  const l=new THREE.Group();l.position.set(x+.4,.9,z-.2);G.add(l);box(.06,.3,.06,0xc9a43a,0,.15,0,l);const sh=box(.46,.1,.2,new THREE.MeshLambertMaterial({color:0x1f8a4c,emissive:0x0b3a1e}),0,.34,0,l);LIBLAMPS.push(sh);const pl=new THREE.PointLight(0xffe2a0,.5,3.2);pl.position.set(0,.2,0);l.add(pl);
  box(.34,.05,.24,0xd9cba0,x-.4,.92,z+.1,G).rotation.y=.3;box(.3,.06,.22,0x2e5e8e,x-.5,.95,z-.15,G);
  [[-.6,.75],[.6,.75]].forEach(([a,b])=>{box(.46,.06,.46,0x8a3a2a,x+a,.5,z+b,G);box(.46,.6,.06,0x6a2a1f,x+a,.8,z+b+.22,G)})});
 // pendant lights
 for(let i=-1;i<=1;i++){box(.02,1.4,.02,0x333333,i*3.4,6.3,-1,G,false);const sh=new THREE.Mesh(new THREE.ConeGeometry(.4,.32,12,1,true),new THREE.MeshLambertMaterial({color:0x1f5a3a,side:THREE.DoubleSide}));sh.position.set(i*3.4,5.5,-1);G.add(sh);box(.16,.12,.16,MB(0xfff2c0),i*3.4,5.36,-1,G,false)}
 // globe, ladder, trolley, signs, clock, plant
 const gl=new THREE.Group();gl.position.set(-5.2,0,-.6);G.add(gl);cyl(.05,.9,0x6a4426,0,.45,0,gl);const sp=new THREE.Mesh(new THREE.SphereGeometry(.32,14,10),new THREE.MeshLambertMaterial({map:ctex(256,128,(c)=>{c.fillStyle='#3d7fb8';c.fillRect(0,0,256,128);c.fillStyle='#7fae5a';[[40,40,30,20],[120,50,40,28],[190,40,26,34],[90,90,30,16]].forEach(([x,y,w,h])=>{c.beginPath();c.ellipse(x,y,w,h,0,0,7);c.fill()})})}));sp.position.y=1.15;gl.add(sp);gl.sp=sp;LIB.globe=gl;
 const ld=new THREE.Group();ld.position.set(6.3,0,-3.6);ld.rotation.set(0,-Math.PI/2,-.18);G.add(ld);box(.06,4,.06,0x8a5a34,-.3,2,0,ld);box(.06,4,.06,0x8a5a34,.3,2,0,ld);for(let y=.3;y<4;y+=.42)box(.6,.05,.05,0x8a5a34,0,y,0,ld,false);
 const tr=new THREE.Group();tr.position.set(2.4,0,-1.1);tr.rotation.y=-.4;G.add(tr);box(1.0,.06,.45,0x5a3a22,0,.4,0,tr);box(1.0,.06,.45,0x5a3a22,0,.9,0,tr);box(.04,.9,.45,0x5a3a22,-.5,.65,0,tr);box(.04,.9,.45,0x5a3a22,.5,.65,0,tr);for(let i=0;i<9;i++)box(.08,.3,.3,BC[i%BC.length],-.4+i*.1,1.08,0,tr);[-.42,.42].forEach(x=>cyl(.06,.04,0x222222,x,.06,.15,tr,10).rotation.x=Math.PI/2);
 box(1.5,.4,.04,label('QUIET PLEASE 🤫',512,136,'#2f4a3a','#f6e7b8',62),0,5.7,-5.97,G,false);
 clock3(G,-1.05,4.6,-5.96,'10:00',0,.6);
 box(.9,.62,.04,label('📖 READ!',300,200,'#f4d35e','#7a2a2a',64),-6.83,2.9,-1.2,G,false).rotation.y=Math.PI/2;
 plant3(G,6.3,-5.2,1.3);plant3(G,-6.3,5.2,1.2);
 // entrance double door (left wall)
 box(.12,3.0,2.4,0x6e4628,-6.82,1.5,1.2,G);box(.05,2.7,1.0,MB(0xdcecf8),-6.76,1.45,.65,G,false);box(.05,2.7,1.0,MB(0xdcecf8),-6.76,1.45,1.75,G,false);box(.14,.18,2.6,TRIM,-6.8,3.05,1.2,G);box(.04,.5,.06,0xd4a72c,-6.72,1.4,1.12,G,false);box(.04,.5,.06,0xd4a72c,-6.72,1.4,1.28,G,false);
 // cop light washes (hidden unless cops)
 [[-3.5,3,-5.2,0xff2a2a],[3.5,3,-5.2,0x2a6bff],[-6.2,2,1.2,0xff2a2a]].forEach(([x,y,z,c])=>{const l=new THREE.PointLight(c,0,9);l.position.set(x,y,z);G.add(l);LIBCOPL.push(l)});
})();
function libMood(t,o={}){SC.background=new THREE.Color(0xd6e6f4);HEMI.color.set(0xfff4e2);HEMI.groundColor.set(0x8a6a4a);HEMI.intensity=.82;SUN.color.set(0xfff0d8);SUN.intensity=.62;
 SUN.position.set(700+3,12,8);SUN.target.position.set(700,0,-2);SUN.target.updateMatrixWorld();
 LIBSNOW.children.forEach(s=>{const u=s.userData;s.position.set(u.x+Math.sin(t*1.3+u.o*3)*.06,4.4-((t*u.v+u.o)%3.2),-5.96)});
 LIBCAT.tail.rotation.y=Math.sin(t*2.2)*.45;LIBCAT.children[1].rotation.z=Math.sin(t*1.1)*.05;LIB.globe.sp.rotation.y=t*.4;
 const ph=Math.floor(t*6)%2;LIBCOPL.forEach((l,i)=>l.intensity=o.cops?((ph+i)%2?3.2:0):0);if(o.cops)HEMI.intensity=.7;
 LIBMON.scr.material=o.mon?LIBMONT.b:LIBMONT.a}
// props
function mkBook3(col=0xb03a2e,s=1){const g=new THREE.Group();SC.add(g);g.scale.set(s,s,s);box(.34,.07,.46,col,0,0,0,g);box(.3,.055,.44,0xf7efd8,.025,0,0,g,false);box(.18,.012,.08,MB(0xf2c94c),0,.04,-.08,g,false);return g}
const BOOK3=mkBook3(0xb03a2e),BOOKC=mkBook3(0x2e5e8e);
const OPENBK=new THREE.Group();SC.add(OPENBK);(function(){const pm=new THREE.MeshLambertMaterial({color:0xf7efd8,side:THREE.DoubleSide});box(.36,.03,.48,0xb03a2e,-.18,0,0,OPENBK);box(.36,.03,.48,0xb03a2e,.18,0,0,OPENBK);box(.33,.04,.45,0xf7efd8,-.17,.025,0,OPENBK,false);box(.33,.04,.45,0xf7efd8,.17,.025,0,OPENBK,false);
 const lt=ctex(128,170,(c)=>{c.fillStyle='#f7efd8';c.fillRect(0,0,128,170);c.fillStyle='#8a7a6a';for(let y=14;y<160;y+=10)c.fillRect(10,y,100-rnd(y)*30,3)});const lm=new THREE.MeshLambertMaterial({map:lt,side:THREE.DoubleSide});
 OPENBK.pg=new THREE.Group();OPENBK.pg.position.y=.05;OPENBK.add(OPENBK.pg);const p=new THREE.Mesh(new THREE.PlaneGeometry(.32,.44),lm);p.rotation.x=-Math.PI/2;p.position.x=.17;OPENBK.pg.add(p);
 const fp=new THREE.Mesh(new THREE.PlaneGeometry(.12,.12),new THREE.MeshBasicMaterial({map:ctex(64,64,(c)=>{c.strokeStyle='#3a5a8a';c.lineWidth=3;for(let r=6;r<30;r+=5){c.beginPath();c.ellipse(32,34,r*.75,r,0,0,7);c.stroke()}}),transparent:true}));fp.rotation.x=-Math.PI/2;fp.position.set(-.17,.05,.05);OPENBK.add(fp);OPENBK.fp=fp})();
function openBook(x,y,z,t,flip){OPENBK.visible=true;OPENBK.position.set(x,y,z);OPENBK.pg.rotation.z=flip?((t*3.2)%1)*Math.PI:0}
const MAG3=new THREE.Group();SC.add(MAG3);(function(){const r=new THREE.Mesh(new THREE.TorusGeometry(.16,.025,8,20),ML(0x2a2a2a));MAG3.add(r);const gl=new THREE.Mesh(new THREE.CircleGeometry(.15,20),new THREE.MeshBasicMaterial({color:0xcfe8ff,transparent:true,opacity:.45}));MAG3.add(gl);box(.05,.3,.05,0x6a3a1f,0,-.3,0,MAG3)})();
const BRUSH3=new THREE.Group();SC.add(BRUSH3);box(.04,.32,.04,0x333333,0,0,0,BRUSH3);box(.1,.12,.08,0x1a1a1a,0,.2,0,BRUSH3);
const HANDSET=new THREE.Group();SC.add(HANDSET);box(.09,.36,.09,0xc0392b,0,0,0,HANDSET);box(.12,.1,.12,0xc0392b,0,.18,.04,HANDSET);box(.12,.1,.12,0xc0392b,0,-.18,.04,HANDSET);
const DESKPH=new THREE.Group();LIB.add(DESKPH);DESKPH.position.set(1.45,1.04,-2.35);box(.3,.1,.24,0xc0392b,0,.05,0,DESKPH);DESKPH.h=box(.32,.07,.08,0xc0392b,0,.13,0,DESKPH);
// cast: LIBR (librarian: silver bun, round glasses, teal cardigan, beads), READER (him: mustard beanie, red scarf, navy peacoat, ginger beard)
function addBeanie(c,col){box(.6,.24,.54,col,0,.72,0,c.hd);box(.62,.1,.56,0xc9901c,0,.6,0,c.hd);box(.14,.14,.14,0xffffff,0,.9,0,c.hd)}
function addScarf(c,col){box(.48,.14,.38,col,0,1.52,0,c.body,false);box(.13,.42,.05,col,.12,1.26,.2,c.body,false)}
const LIBR=mkChar({shirt:0x2f8f8a,pants:0x4a3a5a,skin:0xa8714a,glasses:1,hair:0xd8d8dc,style:'bun',shoes:0x6a2a3a,blush:1});
for(let i=0;i<7;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(.035,6,6),ML([0xe8a23a,0xc0392b,0x2e5e8e][i%3]));m.position.set(-.18+i*.06,1.5-Math.abs(i-3)*.025,.18);LIBR.body.add(m)}
const READER=mkChar({shirt:0x22355e,pants:0x3b3f48,skin:0xf2c9a0,shoes:0x5a3d24});addBeanie(READER,0xe0a526);addScarf(READER,0xc0392b);addBeard(READER,0xb5602a);
const _b3dl=begin3d;begin3d=function(s,o){[BOOK3,BOOKC,OPENBK,MAG3,BRUSH3,HANDSET].forEach(p=>p.visible=false);if(DESKPH)DESKPH.h.visible=true;return _b3dl(s,o)};
// 2D: Memopai invite card on the chief's phone (remind-someone-else: Accept once)
function acceptCard(p,tap,y=780){if(p<=0)return;X.save();X.setTransform(1,0,0,1,0,0);X.translate(540,y);const k=eo(C(p));X.scale(k,k);X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=30;X.fillStyle='#ffffff';X.beginPath();X.roundRect(-330,-170,660,340,40);X.fill();X.shadowColor='transparent';
 X.fillStyle='#25d366';X.beginPath();X.arc(-245,-95,40,0,7);X.fill();X.fillStyle='#fff';X.font="900 40px Inter";X.textAlign='center';X.textBaseline='middle';X.fillText('M',-245,-92);
 X.textAlign='left';X.fillStyle='#111';X.font="900 40px Inter,'Noto Color Emoji'";X.fillText('Memopai',-185,-112);X.fillStyle='#555';X.font="600 30px Inter,'Noto Color Emoji'";X.fillText('Rookie wants to remind you 📕',-185,-70);
 X.fillStyle='#1b1b1f';X.font="700 32px Inter,'Noto Color Emoji'";X.fillText('Tomorrow 9:00 · return your book',-280,5);
 const ok=tap>0;X.fillStyle=ok?'#128c7e':'#25d366';X.beginPath();X.roundRect(-250,55,500,86,43);X.fill();X.fillStyle='#fff';X.textAlign='center';X.font="900 42px Inter,'Noto Color Emoji'";X.fillText(ok?'✓ Accepted':'Accept',0,100);
 if(tap>0&&tap<1){X.strokeStyle='rgba(255,255,255,.9)';X.lineWidth=6;X.globalAlpha=1-tap;X.beginPath();X.arc(60,98,20+tap*90,0,7);X.stroke()}X.restore()}
