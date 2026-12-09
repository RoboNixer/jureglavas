// ===== KIT v33 (2026-12-09 16:00 POLICEMAN 'dentist on time'): DENTAL CLINIC set + dentist/patient cast + X-ray/drill/bib props =====
// DENT set at x=1300 (local coords). Floor 14x12 mint tiles, back wall z=-4 (snowy street window x -5.4..-3, X-ray light box x 2.6, tooth sign, clock),
// reclining DENTAL CHAIR at the origin facing +z (patient: P(c,{x:DX,y:-.08,z:-.05,ry:0,lean:-.32}) + sitPose(c)), swinging chair LAMP DLAMP
// (dLamp(t,{swing,aim})) with a SpotLight = the interrogation lamp, tool tray, sink cabinet, waiting room on the left (chairs, fish tank, plant,
// reception desk 'SMILE CLINIC'), door at x 5 z -4. dentMood(t,{cops,xr,lamp}) = red/blue cop washes + X-ray screen 'SCANNING' -> 'SAME TEETH ✓'.
// Cast: DENTI (dentist: white coat, teal scrubs, black bun, glasses), PATI (patient: green tracksuit, ginger slick hair, moustache) + BIB, DRILL3.
const DENT=new THREE.Group();DENT.position.x=1300;SC.add(DENT);SETS.dent=[DENT,1300];
let DLAMP,DSPOT,DXR,DXRT={},DCOP=[],DFISH=[],DSNOW=[];
(function(){const G=DENT;
 const tile=ctex(256,256,(c)=>{for(let y=0;y<4;y++)for(let x=0;x<4;x++){c.fillStyle=(x+y)%2?'#e8f4f0':'#d3ebe4';c.fillRect(x*64,y*64,64,64)}c.strokeStyle='rgba(90,140,130,.3)';c.lineWidth=2;for(let i=0;i<=4;i++){c.beginPath();c.moveTo(i*64,0);c.lineTo(i*64,256);c.stroke();c.beginPath();c.moveTo(0,i*64);c.lineTo(256,i*64);c.stroke()}},[5,5]);
 const fl=new THREE.Mesh(new THREE.PlaneGeometry(14,12),new THREE.MeshLambertMaterial({map:tile}));fl.rotation.x=-Math.PI/2;fl.position.z=2;fl.receiveShadow=true;G.add(fl);
 // walls: mint with a white dado rail + wainscot
 const wall=ctex(256,256,(c)=>{c.fillStyle='#bfe3d6';c.fillRect(0,0,256,256);c.fillStyle='rgba(255,255,255,.18)';for(let i=0;i<16;i++)c.fillRect(i*16,0,6,256)},[4,2]);
 const WM=new THREE.MeshLambertMaterial({map:wall});box(1.55,5,.2,WM,-6.225,2.5,-4,G);box(9.95,5,.2,WM,2.025,2.5,-4,G);box(2.5,1.25,.2,WM,-4.2,.625,-4,G);box(2.5,1.5,.2,WM,-4.2,4.25,-4,G);box(.2,5,12,new THREE.MeshLambertMaterial({map:wall}),-7,2.5,2,G);box(.2,5,12,new THREE.MeshLambertMaterial({map:wall}),7,2.5,2,G);
 box(14,1,.06,0xf7fbfa,0,.5,-3.88,G,false);box(14,.08,.1,0xffffff,0,1.02,-3.86,G,false);box(14,.2,12,0xf3f6f5,0,5,2,G,false);
 for(let i=-2;i<=2;i++)box(1.6,.05,.6,MB(0xfffdf2),i*2.8,4.88,0,G,false);
 // window onto a snowy street (back wall left)
 const out=new THREE.Group();out.position.set(-4.2,0,-6);G.add(out);
 const sky=new THREE.Mesh(new THREE.PlaneGeometry(12,8),new THREE.MeshBasicMaterial({map:ctex(256,256,(c)=>{const g=c.createLinearGradient(0,0,0,256);g.addColorStop(0,'#9cc4e8');g.addColorStop(1,'#e8f2fb');c.fillStyle=g;c.fillRect(0,0,256,256)})}));sky.position.set(0,4,-3);out.add(sky);
 [[-2.4,0xc0675a],[-.6,0xe0b25a],[1.3,0x6a8fc0],[3,0xd9d2c4]].forEach(([x,c],i)=>{box(1.7,2.6+i%2*.5,.8,c,x,1.3,-1.6,out);box(1.8,.3,.9,0xffffff,x,2.75+i%2*.5,-1.6,out,false);for(let k=0;k<2;k++)box(.35,.4,.02,MB(0xffe7a0),x-.4+k*.8,1.8,-1.18,out,false)});
 box(12,.1,3,0xffffff,0,.05,-.5,out,false);cyl(.06,2.2,0x333333,2.2,1.1,-.4,out,6);box(.3,.15,.3,MB(0xfff2b0),2.2,2.25,-.4,out,false);
 for(let i=0;i<26;i++){const f=box(.05,.05,.01,MB(0xffffff),0,0,0,out,false);f.userData={x:(rnd(i)-.5)*3.4,s:.3+rnd(i+9)*.4,o:rnd(i+3)};DSNOW.push(f)}
 box(2.6,.12,.2,0xffffff,-4.2,1.25,-3.88,G);box(2.6,.12,.2,0xffffff,-4.2,3.5,-3.88,G);box(.12,2.37,.2,0xffffff,-5.45,2.37,-3.88,G);box(.12,2.37,.2,0xffffff,-2.95,2.37,-3.88,G);box(.08,2.3,.15,0xffffff,-4.2,2.37,-3.88,G,false);
 // cut the wall behind the window: dark-mint frame plane replaced by the open view (the wall box already covers it, so punch a hole with a sky-coloured inset)
 // X-ray light box (back wall right of centre)
 const xb=new THREE.Group();xb.position.set(2.4,2.55,-3.86);G.add(xb);box(1.9,1.1,.08,0xdfe6e4,0,0,0,xb);
 const teeth=(ok)=>new THREE.MeshBasicMaterial({map:ctex(384,220,(c)=>{c.fillStyle='#0d1a24';c.fillRect(0,0,384,220);c.strokeStyle='rgba(200,230,255,.85)';c.fillStyle='rgba(220,240,255,.8)';
   for(let j=0;j<2;j++)for(let i=0;i<12;i++){const x=40+i*26,y=j?132:62,w=20,h=j?44:44;c.beginPath();c.roundRect(x,y+(j?0:-0),w,h,8);c.fill()}
   c.fillStyle=ok?'#7CFC9A':'#6fd3ff';c.font='900 26px Inter';c.textAlign='center';c.fillText(ok?'SAME TEETH ✓':'X-RAY · SCANNING…',192,206)})});
 DXRT.a=teeth(0);DXRT.b=teeth(1);DXR=box(1.75,.98,.01,DXRT.a,0,0,.05,xb,false);
 // tooth sign + clock + poster + certificates
 box(2.4,.62,.06,label('🦷 SMILE CLINIC',512,130,'#ffffff','#1f7a6a',66),-.2,4.2,-3.86,G,false);
 clock3(G,4.6,3.7,-3.84,'08:55',0,.42);
 box(.9,1.2,.04,label('🪥 2x a day',256,340,'#fff6d6','#c0392b',38),5.6,2.4,-3.86,G,false);
 [[ -1.6,3.0],[-1.0,3.0]].forEach(([x,y],i)=>frame3(G,x,y,-3.86,[0xf2c94c,0x7fb8e6][i],0,.45,.36));
 // sink cabinet along the back wall (right)
 box(2.4,.9,.7,0xffffff,4.6,.45,-3.5,G);box(2.5,.06,.76,0x9fb5b0,4.6,.92,-3.5,G);cyl(.25,.06,0xdfe6e4,4.0,.95,-3.5,G,14);box(.06,.35,.06,0xc0c6cc,4.0,1.12,-3.75,G,false);
 for(let i=0;i<3;i++)box(.12,.22,.12,[0x3aa6d6,0xe8a33c,0xd65a7a][i],5.0+i*.22,1.06,-3.6,G,false);
 // waiting room (left): chairs, reception, fish tank, plant
 for(let s=0;s<3;s++){const b=new THREE.Group();b.position.set(-6.3,0,-1.4+s*.8);b.rotation.y=Math.PI/2;G.add(b);box(.6,.08,.6,0xf28c38,0,.46,0,b);box(.6,.5,.08,0xf28c38,0,.72,-.28,b);box(.05,.44,.05,0x888888,0,.22,0,b,false)}
 const ft=new THREE.Group();ft.position.set(-6.3,0,2.4);G.add(ft);box(.8,.8,1.6,0x6a4a30,0,.4,0,ft);
 const gl=new THREE.Mesh(new THREE.BoxGeometry(.7,.8,1.5),new THREE.MeshLambertMaterial({color:0x6fc7e0,transparent:true,opacity:.55}));gl.position.y=1.2;ft.add(gl);box(.72,.05,1.52,0x333333,0,1.62,0,ft,false);
 [0xff8c2a,0xffd23f,0xe84393].forEach(c=>{const f=box(.14,.08,.04,MB(c),0,1.2,0,ft,false);f.rotation.y=Math.PI/2;DFISH.push(f)});
 plant3(G,-6.3,-3.3,1.3);plant3(G,6.3,3.6,1.1);
 // patient reading-table + magazines
 box(.5,.4,.5,0xffffff,-6.3,.2,-2.3,G);box(.3,.03,.22,MB(0xe74c3c),-6.3,.42,-2.3,G,false);
 // door (right back)
 box(1.2,2.4,.08,0xf4f4f4,6.2,1.2,-3.86,G);box(.08,.08,.12,0xc9a227,5.75,1.2,-3.8,G,false);box(1.2,.35,.04,label('EXIT',256,72,'#2ecc71','#ffffff',48),6.2,2.65,-3.84,G,false);
 // DENTAL CHAIR at origin facing +z
 const ch=new THREE.Group();G.add(ch);cyl(.32,.08,0xdfe6e4,0,.04,0,ch,16);cyl(.12,.45,0xc0c6cc,0,.3,0,ch,10);
 box(.8,.16,.9,0x1f9e8a,0,.55,0,ch);const bk=box(.8,1.1,.16,0x1f9e8a,0,1.0,-.5,ch);bk.rotation.x=-.32;box(.44,.26,.14,0x1f9e8a,0,1.62,-.72,ch).rotation.x=-.32;
 const lr=box(.7,.12,.95,0x1f9e8a,0,.42,.8,ch);lr.rotation.x=.42;box(.08,.08,.5,0xc0c6cc,-.45,.75,.05,ch,false);box(.08,.08,.5,0xc0c6cc,.45,.75,.05,ch,false);
 // spittoon + tray on an arm
 cyl(.06,.9,0xdfe6e4,-.75,.45,.1,ch,8);cyl(.18,.12,0xffffff,-.75,.95,.1,ch,14);cyl(.12,.02,MB(0x7fd6e8),-.75,1.01,.1,ch,14);
 const tr=new THREE.Group();tr.position.set(.95,1.18,.45);ch.add(tr);box(.04,1.18,.04,0xc0c6cc,0,-.59,-.1,tr,false);box(.7,.04,.42,0xe9eef0,0,0,0,tr);
 for(let i=0;i<5;i++)box(.025,.025,.3,0x9aa4ae,-.25+i*.12,.04,0,tr,false);box(.1,.08,.1,MB(0xffffff),.22,.06,.12,tr,false);
 // LAMP: pole behind the chair, arm reaching over the head
 cyl(.05,2.7,0xdfe6e4,-.9,1.35,-.95,G,8);box(1.0,.06,.06,0xdfe6e4,-.45,2.7,-.95,G,false);
 DLAMP=new THREE.Group();DLAMP.position.set(0,2.7,-.95);G.add(DLAMP);box(.06,.06,1.0,0xdfe6e4,0,0,.5,DLAMP,false);
 const hd=new THREE.Group();hd.position.set(0,-.05,1.0);DLAMP.add(hd);DLAMP.head=hd;box(.6,.18,.3,0xf4f7f8,0,0,0,hd);box(.5,.02,.22,new THREE.MeshBasicMaterial({color:0xfffbe0}),0,-.1,0,hd,false);
 const cone=new THREE.Mesh(new THREE.ConeGeometry(.55,1.6,16,1,true),new THREE.MeshBasicMaterial({color:0xfff6c8,transparent:true,opacity:.0,depthWrite:false,side:THREE.DoubleSide}));cone.position.y=-.9;hd.add(cone);DLAMP.cone=cone;
 DSPOT=new THREE.SpotLight(0xfff4d0,0,8,.5,.5);DSPOT.position.set(0,0,0);hd.add(DSPOT);const tg=new THREE.Object3D();tg.position.set(0,-3,0);hd.add(tg);DSPOT.target=tg;
 // cop washes through the window/door
 [[-4.2,0xff2a2a],[5.5,0x2a5aff]].forEach(([x,c])=>{const l=new THREE.PointLight(c,0,14);l.position.set(x,2.6,-2.6);G.add(l);DCOP.push(l)});
})();
const BIB=new THREE.Group();SC.add(BIB);box(.4,.36,.02,0x7fc8f0,0,0,0,BIB);BIB.visible=false;
const DRILL3=new THREE.Group();SC.add(DRILL3);(function(){cyl(.035,.32,0xe9eef0,0,0,0,DRILL3,8);const t=cyl(.012,.12,0x9aa4ae,0,.2,0,DRILL3,6);DRILL3.visible=false})();
const DENTI=mkChar({shirt:0xf4f7fa,pants:0x2aa198,hair:0x1a1a1a,style:'bun',skin:0xc68a5e,glasses:1,shoes:0xffffff});box(.06,.5,.02,0x2aa198,-.1,1.25,.18,DENTI.body,false);box(.06,.5,.02,0x2aa198,.1,1.25,.18,DENTI.body,false);
const PATI=mkChar({shirt:0x2e8b57,pants:0x2e8b57,hood:1,hair:0xb5532a,style:'slick',mus:'#b5532a',skin:0xf3cfb0,shoes:0xffffff});
function dLamp(t,o={}){const s=o.swing||0;DLAMP.rotation.y=(o.aim||0)+Math.sin(t*1.6)*s;DLAMP.head.rotation.z=Math.sin(t*1.3)*s*.5;DSPOT.intensity=o.lamp?3.2:1.2;DLAMP.cone.material.opacity=o.lamp?.16:.05}
function dentMood(t,o={}){const ph=Math.floor(t*6)%2;DCOP[0].intensity=o.cops&&ph?2.4:0;DCOP[1].intensity=o.cops&&!ph?2.4:0;DXR.material=o.xr?DXRT.b:DXRT.a;
 DFISH.forEach((f,i)=>{const a=t*(.6+i*.25)+i*2;f.position.set(Math.sin(a*1.3)*.2,1.05+i*.15+Math.sin(a*2)*.04,Math.sin(a)*.6);f.rotation.y=Math.cos(a)>0?Math.PI/2:-Math.PI/2});
 DSNOW.forEach(f=>{const u=f.userData;f.position.set(u.x+Math.sin(t+u.o*6)*.1,3.4-((t*u.s+u.o*3)%3.2),-.6)});dLamp(t,o)}
function patSit(t,o={}){P(PATI,Object.assign({t,x:1300,y:-.08,z:-.05,ry:0,lean:-.3},o));sitPose(PATI);BIB.visible=true;BIB.rotation.set(-.3,0,0);const v=new THREE.Vector3(0,1.25,.2);PATI.body.updateMatrixWorld(true);PATI.body.localToWorld(v);BIB.position.copy(v)}
const _b3dd=begin3d;begin3d=function(s,o){[BIB,DRILL3].forEach(p=>p.visible=false);return _b3dd(s,o)};
const PCARD=new THREE.Group();SC.add(PCARD);(function(){box(.42,.3,.02,label('',8,8,'#ffffff','#000',8),0,0,0,PCARD,false);box(.4,.28,.005,new THREE.MeshBasicMaterial({map:ctex(320,224,(c)=>{c.fillStyle='#ffffff';c.fillRect(0,0,320,224);c.fillStyle='#1f9e8a';c.fillRect(0,0,320,46);c.fillStyle='#fff';c.font='900 26px Inter';c.fillText('🦷 PATIENT CARD',14,32);c.fillStyle='#222';c.font='900 30px Inter';c.fillText('NAME: CHIEF',14,96);c.fillStyle='#c0392b';c.fillText('LAST VISIT:',14,146);c.font='900 40px Inter';c.fillText('2017 ❌',14,196)})}),0,0,.014,PCARD,false);PCARD.visible=false})();
const _b3de=begin3d;begin3d=function(s,o){PCARD.visible=false;return _b3de(s,o)};
