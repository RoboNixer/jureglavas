// ---------- HOME (x=500): family kitchen-living room (2026-11-28 19:00 PocketMoney). Living zone left (sofa facing +z, TV unit, rug, floor lamp,
// frames, big window with sky + optional rain), kitchen zone right (counter + upper cabinets, hob with kettle, fridge with magnets + kid drawing,
// dining table + 2 chairs, pendant lamp that sways, wall clocks 8:40 / 9:00, wall calendar 'SAT'). homeMood('grey'|'gold') sets the light.
// Props: PIGGY (pink piggy bank, .fat 0..1), INVOICE (kid's paper bill, 3D plane), INV_L/INV_R (torn halves), CALC (calculator), COIN3.
// Cast helpers: addCurly(c,col) curly hair, addBeard(c,col) short beard, handPos(c,'R'|'L') world pos of a hand, scr3(x,y,z) 3D→screen px.
const HOME=new THREE.Group();HOME.position.x=500;SC.add(HOME);SETS.home=[HOME,500];
let HOMESKY={},HOMERAIN,HOMELAMP,HOMETV,HOMECLK={},HOMEPLANT;
(function(){const G=HOME;
 const oak=ctex(256,256,(c)=>{c.fillStyle='#c79a6b';c.fillRect(0,0,256,256);c.strokeStyle='#a97d52';c.lineWidth=4;for(let i=0;i<8;i++){c.beginPath();c.moveTo(0,i*32);c.lineTo(256,i*32);c.stroke();c.beginPath();c.moveTo((i*71)%256,i*32);c.lineTo((i*71)%256,i*32+32);c.stroke()}},[7,7]);
 const f=new THREE.Mesh(new THREE.PlaneGeometry(16,16),new THREE.MeshLambertMaterial({map:oak}));f.rotation.x=-Math.PI/2;f.receiveShadow=true;G.add(f);
 const wp=ctex(256,256,(c)=>{c.fillStyle='#e9eef0';c.fillRect(0,0,256,256);c.fillStyle='#dde5e8';for(let i=0;i<256;i+=64)for(let j=0;j<256;j+=64){c.beginPath();c.arc(i+32,j+32,6,0,7);c.fill()}},[10,4]);const WM=new THREE.MeshLambertMaterial({map:wp});
 box(16,6,.3,WM,0,3,-4,G);box(.3,6,16,WM,-6,3,0,G);box(.3,6,16,WM,6,3,0,G);box(16,.4,.06,0xffffff,0,.2,-3.83,G,false);
 // kitchen tiles splashback
 box(4.6,1.0,.04,new THREE.MeshLambertMaterial({map:ctex(128,128,(c)=>{c.fillStyle='#7fc3b8';c.fillRect(0,0,128,128);c.strokeStyle='#e8f4f1';c.lineWidth=4;for(let i=0;i<=128;i+=32){c.beginPath();c.moveTo(i,0);c.lineTo(i,128);c.moveTo(0,i);c.lineTo(128,i);c.stroke()}},[6,2])}),3.4,1.55,-3.84,G,false);
 // window (living zone) with two sky textures + rain overlay
 const skyC=(sunny)=>ctex(512,384,(c)=>{const gr=c.createLinearGradient(0,0,0,384);gr.addColorStop(0,sunny?'#69b4f0':'#8d99a8');gr.addColorStop(1,sunny?'#fff1c9':'#c6ccd4');c.fillStyle=gr;c.fillRect(0,0,512,384);
  if(sunny){c.fillStyle='rgba(255,236,170,.9)';c.beginPath();c.arc(400,90,40,0,7);c.fill()}
  c.fillStyle=sunny?'rgba(255,255,255,.85)':'rgba(120,128,140,.8)';for(let i=0;i<5;i++){const x=rnd(i+2)*512,y=40+rnd(i+9)*120;[0,30,60].forEach((d,k)=>{c.beginPath();c.arc(x+d,y-(k==1?14:0),26,0,7);c.fill()})}
  for(let i=0;i<10;i++){const w=36+rnd(i)*40,h=80+rnd(i+3)*150,x=i*54-8;c.fillStyle=sunny?'#c98f6d':'#6f7682';c.fillRect(x,384-h,w,h);c.fillStyle=sunny?'#ffe8b0':'#9aa3ae';for(let yy=384-h+10;yy<370;yy+=20)for(let xx=x+6;xx<x+w-8;xx+=12)if(rnd(xx*3+yy)>.45)c.fillRect(xx,yy,6,9)}
  c.fillStyle=sunny?'#4f9c55':'#4c5f55';for(let i=0;i<9;i++){c.beginPath();c.arc(i*64+20,384,40+rnd(i)*14,0,7);c.fill()}});
 ['grey','gold'].forEach(k=>{const tx=skyC(k=='gold');tx.wrapS=THREE.RepeatWrapping;const m=new THREE.Mesh(new THREE.PlaneGeometry(3.4,2.4),new THREE.MeshBasicMaterial({map:tx}));m.position.set(-2.5,3.25,-3.86);G.add(m);HOMESKY[k]=m});
 const rt=ctex(128,256,(c)=>{c.clearRect(0,0,128,256);c.strokeStyle='rgba(225,235,255,.75)';c.lineWidth=2;for(let i=0;i<40;i++){const x=rnd(i)*128,y=rnd(i+5)*256;c.beginPath();c.moveTo(x,y);c.lineTo(x-4,y+22);c.stroke()}},[3,1]);
 HOMERAIN=new THREE.Mesh(new THREE.PlaneGeometry(3.4,2.4),new THREE.MeshBasicMaterial({map:rt,transparent:true}));HOMERAIN.position.set(-2.5,3.25,-3.84);G.add(HOMERAIN);
 box(3.7,.14,.22,0xffffff,-2.5,1.98,-3.74,G);box(3.7,.14,.22,0xffffff,-2.5,4.52,-3.74,G);box(.14,2.6,.22,0xffffff,-4.3,3.25,-3.74,G);box(.14,2.6,.22,0xffffff,-.7,3.25,-3.74,G);box(.08,2.5,.16,0xffffff,-2.5,3.25,-3.74,G);
 box(.6,3.2,.1,0xe07a5f,-4.75,3.1,-3.6,G);box(.6,3.2,.1,0xe07a5f,-.25,3.1,-3.6,G);box(4.6,.08,.08,0x6b4a2e,-2.5,4.75,-3.6,G);
 // sofa (mustard) facing +z, cushions, throw
 const SOF=0xd9a441,SOF2=0xc28e30;box(3.2,.5,1.1,SOF,-2.5,.45,-2.6,G);box(3.2,.85,.3,SOF,-2.5,1.05,-3.1,G);box(.3,.72,1.1,SOF2,-4.05,.6,-2.6,G);box(.3,.72,1.1,SOF2,-.95,.6,-2.6,G);
 box(.55,.45,.18,0x2e8b8b,-3.5,.95,-2.85,G).rotation.z=.15;box(.55,.45,.18,0xe07a5f,-1.5,.95,-2.85,G).rotation.z=-.15;box(.9,.06,1.1,0x6c5ce7,-3.2,.73,-2.55,G,false);
 for(let i=0;i<4;i++)box(.08,.2,.08,0x3a2814,-2.5+(i%2?1.5:-1.5),.1,-2.6+(i<2?.45:-.45),G,false);
 // rug + side table + floor lamp + TV unit on the left wall
 box(3.8,.02,2.6,new THREE.MeshLambertMaterial({map:ctex(128,128,(c)=>{c.fillStyle='#3b5b8c';c.fillRect(0,0,128,128);c.strokeStyle='#f0e2c0';c.lineWidth=6;c.strokeRect(10,10,108,108);c.strokeRect(30,30,68,68)})}),-2.5,.012,-.9,G,false);
 box(.6,.6,.6,0x8a5a30,-4.6,.3,-2.6,G);box(.24,.24,.24,0xffffff,-4.6,.72,-2.6,G);
 const fl=new THREE.Group();fl.position.set(-5.2,0,-3.1);G.add(fl);box(.4,.06,.4,0x2c2f36,0,.03,0,fl);box(.06,2.2,.06,0x2c2f36,0,1.1,0,fl);box(.5,.4,.5,MB(0xfff1c4),0,2.3,0,fl,false);
 box(.5,.7,2.4,0x5c3d23,-5.6,.35,.6,G);HOMETV=box(.08,1.0,1.8,MB(0x223355),-5.7,1.35,.6,G,false);box(.1,1.1,1.9,0x111111,-5.75,1.35,.6,G);
 // frames + shelf with books + plant
 frame3(G,-2.5,5.25,-3.83,0x7dc383,0,.9,.35);frame3(G,-5.83,2.9,-1.6,0xe9a23b,Math.PI/2,.8,.6);frame3(G,-5.83,3.2,-.5,0x6fb3ee,Math.PI/2,.5,.7);
 HOMEPLANT=plant3(G,-.2,-3.3,1.1);
 // KITCHEN: base cabinets + worktop + upper cabinets + hob + kettle + sink + fridge
 box(4.6,.9,.7,0x2f6f73,3.4,.45,-3.45,G);box(4.7,.08,.76,0xe8e2d6,3.4,.94,-3.45,G);for(let i=0;i<5;i++){box(.85,.75,.02,0x3b858a,1.5+i*.95,.45,-3.09,G,false);box(.2,.04,.04,0xd4af37,1.5+i*.95,.75,-3.07,G,false)}
 for(let i=0;i<4;i++){box(1.05,.8,.45,0x2f6f73,1.85+i*1.1,2.65,-3.6,G);box(.04,.2,.04,0xd4af37,1.85+i*1.1+.4,2.4,-3.36,G,false)}
 box(.8,.04,.5,0x222222,2.0,.99,-3.45,G,false);cyl(.14,.28,0xc0392b,2.0,1.15,-3.5,G,10);box(.7,.05,.45,0xb8c2cc,4.0,.99,-3.45,G,false);box(.06,.35,.06,0xb8c2cc,4.0,1.15,-3.7,G);
 box(.3,.3,.3,0xf1c40f,3.0,1.1,-3.5,G);box(.12,.5,.12,0x27ae60,3.3,1.2,-3.55,G);
 box(1.1,2.3,.8,0xf4f6f8,5.35,1.15,-3.3,G);box(.04,1.0,.06,0x9aa3ad,4.85,1.4,-2.88,G,false);box(1.06,.02,.02,0xc9d0d6,5.35,1.65,-2.9,G,false);
 box(.4,.3,.02,new THREE.MeshLambertMaterial({map:ctex(128,96,(c)=>{c.fillStyle='#fff';c.fillRect(0,0,128,96);c.strokeStyle='#e67e22';c.lineWidth=6;c.beginPath();c.arc(40,50,22,0,7);c.stroke();c.strokeStyle='#2980b9';c.beginPath();c.moveTo(70,80);c.lineTo(90,20);c.lineTo(110,80);c.stroke()})}),5.2,1.95,-2.89,G,false);
 [[5.0,1.3,0xe74c3c],[5.6,1.1,0x3498db],[5.5,2.05,0xf1c40f]].forEach(([x,y,c])=>box(.1,.1,.04,c,x,y,-2.88,G,false));
 // wall calendar 'SAT' + two clocks (8:40 grey morning, 9:00 golden)
 box(.6,.75,.03,new THREE.MeshLambertMaterial({map:ctex(128,160,(c)=>{c.fillStyle='#fff';c.fillRect(0,0,128,160);c.fillStyle='#e74c3c';c.fillRect(0,0,128,40);c.fillStyle='#fff';c.font='900 26px Inter';c.textAlign='center';c.fillText('NOV',64,30);c.fillStyle='#222';c.font='900 64px Inter';c.fillText('SAT',64,118)})}),.9,2.0,-3.82,G,false);
 HOMECLK.grey=clock3(G,.3,3.0,-3.82,'8:40',0,.62);HOMECLK.gold=clock3(G,.3,3.0,-3.82,'9:00',0,.62);
 // dining table + chairs + pendant lamp
 box(1.8,.08,1.0,0x8a5a30,2.8,.76,-.9,G);[[-.8,-.4],[.8,-.4],[-.8,.4],[.8,.4]].forEach(([a,b])=>box(.08,.74,.08,0x6b4a2e,2.8+a,.37,-.9+b,G));
 [[2.3,-1.7],[3.4,-1.7]].forEach(([x,z])=>{box(.5,.06,.5,0x6b4a2e,x,.48,z,G);box(.5,.6,.06,0x6b4a2e,x,.8,z-.24,G);[[-.2,-.2],[.2,-.2],[-.2,.2],[.2,.2]].forEach(([a,b])=>box(.05,.46,.05,0x6b4a2e,x+a,.23,z+b,G,false))});
 box(.3,.02,.3,0xffffff,3.4,.81,-.7,G,false);
 HOMELAMP=new THREE.Group();HOMELAMP.position.set(2.8,6,-.9);G.add(HOMELAMP);box(.02,2.6,.02,0x222222,0,-1.3,0,HOMELAMP,false);const sh_=box(.6,.32,.6,0x2f6f73,0,-2.7,0,HOMELAMP,false);box(.3,.08,.3,MB(0xfff3c8),0,-2.88,0,HOMELAMP,false);
})();
// PROPS
const PIGGY=new THREE.Group();SC.add(PIGGY);(function(){const P_=0xf7a1c4;box(.34,.26,.22,P_,0,.15,0,PIGGY);box(.1,.1,.12,0xf48fb1,.2,.15,0,PIGGY);[[-.1,-.07],[.1,-.07],[-.1,.07],[.1,.07]].forEach(([a,b])=>box(.05,.06,.05,P_,a,.03,b,PIGGY,false));
 box(.06,.07,.04,P_,.12,.31,-.07,PIGGY,false);box(.06,.07,.04,P_,.12,.31,.07,PIGGY,false);box(.1,.012,.03,0x5a2a40,0,.285,0,PIGGY,false);box(.02,.02,.02,0x222222,.18,.21,-.06,PIGGY,false);box(.02,.02,.02,0x222222,.18,.21,.06,PIGGY,false)})();PIGGY.visible=false;
const invTex=ctex(256,330,(c)=>{c.fillStyle='#fffdf5';c.fillRect(0,0,256,330);c.strokeStyle='#bcd3ee';c.lineWidth=2;for(let y=70;y<330;y+=26){c.beginPath();c.moveTo(10,y);c.lineTo(246,y);c.stroke()}
 c.fillStyle='#c0392b';c.font="900 40px 'Comic Sans MS',Inter";c.textAlign='center';c.fillText('INVOICE',128,50);c.fillStyle='#1d3c7a';c.font="800 26px 'Comic Sans MS',Inter";c.textAlign='left';
 ['To: DAD','Pocket money','6 x €2 = €12','+ interest €1'].forEach((l,i)=>c.fillText(l,18,98+i*44));c.fillStyle='#c0392b';c.font="900 34px 'Comic Sans MS',Inter";c.fillText('TOTAL €13',18,292)});
const INVOICE=new THREE.Mesh(new THREE.PlaneGeometry(.42,.54),new THREE.MeshBasicMaterial({map:invTex,side:THREE.DoubleSide}));SC.add(INVOICE);INVOICE.visible=false;
function halfInv(left){const t=invTex.clone();t.needsUpdate=true;t.repeat.set(.5,1);t.offset.set(left?0:.5,0);const m=new THREE.Mesh(new THREE.PlaneGeometry(.21,.54),new THREE.MeshBasicMaterial({map:t,side:THREE.DoubleSide}));SC.add(m);m.visible=false;return m}
const INV_L=halfInv(1),INV_R=halfInv(0);
const CALC=new THREE.Group();SC.add(CALC);box(.22,.04,.3,0x2c3e50,0,.02,0,CALC);box(.17,.01,.07,MB(0x9fe2a0),0,.045,-.09,CALC,false);for(let i=0;i<9;i++)box(.04,.012,.04,0xecf0f1,-.055+(i%3)*.055,.045,-.01+Math.floor(i/3)*.05,CALC,false);CALC.visible=false;
const COIN3=new THREE.Mesh(new THREE.CylinderGeometry(.07,.07,.02,16),new THREE.MeshLambertMaterial({color:0xf2c94c,emissive:0x5a4300}));SC.add(COIN3);COIN3.visible=false;
const _b3dh=begin3d;begin3d=function(s,o){[PIGGY,INVOICE,INV_L,INV_R,CALC,COIN3].forEach(p=>p.visible=false);return _b3dh(s,o)};
function homeMood(k,t=0){const g=k=='gold';HOMESKY.grey.visible=!g;HOMESKY.gold.visible=g;HOMERAIN.visible=!g;HOMECLK.grey.visible=!g;HOMECLK.gold.visible=g;
 HOMESKY[k].material.map.offset.x=t*.01;HOMERAIN.material.map.offset.y=t*1.6;HOMELAMP.rotation.z=Math.sin(t*1.2)*.03;HOMELAMP.rotation.x=Math.cos(t*.9)*.02;
 HOMETV.material.color.setHSL(.6+Math.sin(t*3)*.05,.5,.25+Math.abs(Math.sin(t*5.3))*.12);if(HOMEPLANT)HOMEPLANT.leaves.forEach((l,i)=>l.rotation.z=Math.sin(t*2+i)*.06);
 HEMI.color.set(g?0xfff2dc:0xb9c9e2);HEMI.groundColor.set(g?0xb08a5a:0x6c7a8c);HEMI.intensity=g?.92:.78;SUN.color.set(g?0xffcf8a:0xd6e2f2);SUN.intensity=g?1.0:.42;
 SC.background=new THREE.Color(g?0xf3e2c4:0xc9d2dc)}
// CAST helpers
function addCurly(c,col){for(let i=0;i<14;i++){const a=i/14*Math.PI*2;box(.16,.16,.16,col,Math.cos(a)*.24,.66+(i%2)*.06,Math.sin(a)*.21,c.hd)}box(.4,.16,.36,col,0,.74,0,c.hd);box(.18,.14,.18,col,.1,.84,-.02,c.hd);box(.56,.34,.1,col,0,.46,-.25,c.hd)}
function addBeard(c,col){box(.54,.2,.06,col,0,.12,.24,c.hd,false);box(.07,.3,.42,col,-.265,.22,.03,c.hd,false);box(.07,.3,.42,col,.265,.22,.03,c.hd,false);box(.22,.05,.04,col,0,.22,.25,c.hd,false)}
function handPos(c,side='R'){const arm=side=='R'?c.AR:c.AL;const v=new THREE.Vector3(0,-.78,.12);arm.updateMatrixWorld(true);arm.localToWorld(v);return v}
function scr3(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return [(v.x+1)/2*1080,(1-v.y)/2*1920]}
// DAD (= YOU): plum jumper, side-parted dark hair + beard, medium-brown skin. LEO: kid with curly hair + glasses, orange tee.
const DAD=mkChar({shirt:0x7a3b69,pants:0x2f3640,hair:0x2a1c14,style:'side',skin:0xc68a5e,shoes:0x8a5a30});addBeard(DAD,0x2a1c14);
const LEO=mkChar({shirt:0xf39c12,pants:0x2c6e9a,skin:0xc68a5e,glasses:1,shoes:0xe74c3c});addCurly(LEO,0x1a1210);
