// ---------- kit v9 (2026-12-02 14:00 HALF-HALF 'phone alarm vs Memopai'): TRAIN PLATFORM set (x=1100), a 3-car TRAIN that pulls in + sliding doors,
// cast DAD2 (teal jumper, stubble) + GMA (lilac coat, grey bun, glasses, mustard scarf), SUITC suitcase, split3LRd() L/R split with an animated divider.
const PLAT=new THREE.Group();PLAT.position.x=1100;SC.add(PLAT);SETS.plat=[PLAT,1100];
let TRAIN,TDOORS=[],PCLK,PSKY;
(function(){const G=PLAT;
 // platform slab (top y=0) with tactile yellow edge strip; track pit z<-2 at y -1.1
 const pav=ctex(128,128,(c)=>{c.fillStyle='#b9b3a8';c.fillRect(0,0,128,128);c.strokeStyle='#a39d92';c.lineWidth=3;for(let i=0;i<=128;i+=32){c.beginPath();c.moveTo(i,0);c.lineTo(i,128);c.stroke();c.beginPath();c.moveTo(0,i);c.lineTo(128,i);c.stroke()}},[30,4]);
 box(70,1.1,9,new THREE.MeshLambertMaterial({map:pav}),0,-.55,2.5,G);box(70,.03,.45,0xf1c40f,0,.02,-1.6,G,false);box(70,.02,.1,0xffffff,0,.02,-1.1,G,false);
 const grav=ctex(128,128,(c)=>{c.fillStyle='#6d6660';c.fillRect(0,0,128,128);for(let i=0;i<500;i++){c.fillStyle=['#7c756e','#5e5852','#8a837b'][i%3];c.fillRect(rnd(i)*128,rnd(i+7)*128,3,3)}},[30,3]);
 box(70,.2,6,new THREE.MeshLambertMaterial({map:grav}),0,-1.2,-5,G);
 for(let i=0;i<70;i++)box(.25,.08,2.4,0x5a3d24,-35+i,-1.06,-4.4,G,false);[-5.1,-3.7].forEach(z=>box(70,.1,.1,0xb8c2cc,0,-.98,z,G,false));
 // far side: retaining wall with posters + fence + city skyline sky
 box(70,2.6,.3,0x9c8f84,0,.2,-8.2,G);for(let i=0;i<9;i++){const col=['#e74c3c','#2e86de','#27ae60','#f39c12','#8e44ad'][i%5];
  box(1.6,1.1,.04,new THREE.MeshLambertMaterial({map:ctex(128,96,(c)=>{c.fillStyle=col;c.fillRect(0,0,128,96);c.fillStyle='#fff';c.fillRect(10,58,108,10);c.fillRect(10,74,70,8);c.beginPath();c.arc(64,30,18,0,7);c.fill()})}),-24+i*6,.5,-8.03,G,false)}
 for(let i=0;i<70;i++)box(.05,.8,.05,0x3d4148,-35+i,1.9,-8.2,G,false);box(70,.05,.05,0x3d4148,0,2.25,-8.2,G,false);
 PSKY=new THREE.Mesh(new THREE.PlaneGeometry(120,30),new THREE.MeshBasicMaterial({map:ctex(1024,256,(c)=>{const g=c.createLinearGradient(0,0,0,256);g.addColorStop(0,'#6f86c9');g.addColorStop(.55,'#f5a98a');g.addColorStop(1,'#ffd9a0');c.fillStyle=g;c.fillRect(0,0,1024,256);
  for(let i=0;i<60;i++){const w=10+rnd(i)*26,h=30+rnd(i+3)*110,x=i*17;c.fillStyle=i%2?'#5b5f86':'#4c5078';c.fillRect(x,256-h,w,h);c.fillStyle='#ffe2a0';for(let yy=256-h+6;yy<250;yy+=10)for(let xx=x+3;xx<x+w-3;xx+=7)if(rnd(xx*3+yy)>.55)c.fillRect(xx,yy,3,4)}})}));PSKY.position.set(0,9,-30);G.add(PSKY);
 // canopy: green pillars + roof with valance, hanging station sign, platform clock, lamps
 for(let i=-6;i<=6;i++){cyl(.12,4.2,0x2e6b4f,i*5,2.1,4.6,G,8);box(.5,.12,.5,0x2e6b4f,i*5,.06,4.6,G)}
 box(70,.18,4.2,0x2e6b4f,0,4.3,3.2,G);for(let i=0;i<140;i++)box(.3,.3,.06,i%2?0xf2efe6:0x2e6b4f,-35+i*.5,4.05,1.1,G,false);
 const sign=new THREE.Group();sign.position.set(-1,3.35,1.6);G.add(sign);[-1.2,1.2].forEach(x=>box(.04,.6,.04,0x222222,x,.6,0,sign,false));
 box(3.2,.6,.12,new THREE.MeshLambertMaterial({map:ctex(320,60,(c)=>{c.fillStyle='#1e3a6e';c.fillRect(0,0,320,60);c.fillStyle='#fff';c.font='900 30px Inter';c.textAlign='center';c.fillText('MAPLE HILL',160,41)})}),0,0,0,sign);
 PCLK=new THREE.Group();PCLK.position.set(3.2,3.3,1.6);G.add(PCLK);box(.04,.6,.04,0x222222,0,.55,0,PCLK,false);clock3(PCLK,0,0,.06,'5:00',0,.7);clock3(PCLK,0,0,-.06,'5:00',Math.PI,.7);
 // departure board, benches, bins, vending machine, plants
 const db=new THREE.Group();db.position.set(-7,2.6,4.3);G.add(db);box(2.6,1.2,.15,0x111111,0,0,0,db);
 box(2.4,1.0,.02,MB(0xffffff),0,0,.09,db,false).material=new THREE.MeshBasicMaterial({map:ctex(256,100,(c)=>{c.fillStyle='#0b0b0b';c.fillRect(0,0,256,100);c.fillStyle='#ffb000';c.font='700 18px monospace';
  [['17:00','Coast Line','ON TIME'],['17:24','City Loop','ON TIME'],['17:41','Northbound','PLAT 2']].forEach((r,i)=>{c.fillText(r[0],10,28+i*28);c.fillText(r[1],72,28+i*28);c.fillText(r[2],178,28+i*28)})})});
 [[6,3.4],[-4,3.4],[13,3.4],[-13,3.4]].forEach(([x,z])=>{box(2.0,.1,.6,0x8a5a30,x,.5,z,G);box(2.0,.5,.08,0x8a5a30,x,.8,z+.28,G);[-.85,.85].forEach(d=>box(.08,.5,.5,0x2c2f36,x+d,.25,z,G,false))});
 [[9,4.0],[-10,4.0]].forEach(([x,z])=>{cyl(.25,.8,0x2e6b4f,x,.4,z,G,10);cyl(.27,.06,0x222222,x,.82,z,G,10)});
 box(.9,1.9,.7,0xc0392b,16,.95,4.2,G);box(.6,1.0,.02,MB(0xbfe4ff),15.95,1.25,3.84,G,false);
 plant3(G,10.5,4.1,1.1);plant3(G,-11.5,4.1,1.0);
 // TRAIN: 3 cars (cream + red stripe), blue windows, yellow sliding doors, headlights; floor ~ platform level
 TRAIN=new THREE.Group();G.add(TRAIN);TRAIN.position.set(60,0,0);
 for(let k=0;k<3;k++){const cx=k*9.4;box(9,3.0,2.8,0xf2efe6,cx,.65,-4.4,TRAIN);box(9.02,.35,2.82,0xc0392b,cx,-.45,-4.4,TRAIN,false);box(9.02,.12,2.82,0xc0392b,cx,1.95,-4.4,TRAIN,false);
  box(9,.25,2.6,0x8c949c,cx,2.25,-4.4,TRAIN);[-3.85,-.7,.7,3.85].forEach(wx=>box(1.1,.9,.04,MB(0x34598f),cx+wx,1.0,-2.99,TRAIN,false));
  for(let d of[-1,1]){const dr=new THREE.Group();dr.position.set(cx+d*2.2,0,0);TRAIN.add(dr);[-.4,.4].forEach(o=>{const l=box(.8,2.1,.05,0xf1c40f,o,.55,-2.98,dr,false);box(.5,.8,.02,MB(0x34598f),0,.4,.03,l,false);l.userData.o=o});TDOORS.push(dr)}
  [-3.2,3.2].forEach(x=>[-1,1].forEach(s=>cyl(.4,.2,0x222222,cx+x+s*.7,-.95,-4.4,TRAIN,10).rotation.x=Math.PI/2))}
 box(1.2,3.0,2.8,0xc0392b,-5.1,.65,-4.4,TRAIN);box(.1,1.0,2.2,MB(0x34598f),-5.72,1.2,-4.4,TRAIN,false);[-1,1].forEach(s=>box(.06,.2,.3,MB(0xfff3c4),-5.72,-.1,-4.4+s*.9,TRAIN,false));
})();
function trainAt(x,doors=0){TRAIN.position.x=x;TDOORS.forEach(dr=>dr.children.forEach(ch=>{if(ch.userData.o!=null)ch.position.x=ch.userData.o*(1+1.05*C(doors))}))}
const DAD2=mkChar({shirt:0x1f8a8a,pants:0x2d3a4a,hair:0x2b1a10,style:'side',stubble:1,skin:0x8d5a3b,shoes:0x3a2a1a});
const GMA=mkChar({shirt:0x9b6fb3,pants:0x5a4a6a,hair:0xe6e6e6,style:'bun',glasses:1,skin:0xf3d2b5,shoes:0x6b3e2a});addScarf(GMA,0xe0b030);
const SUITC=new THREE.Group();SC.add(SUITC);box(.55,.75,.28,0xe05a47,0,.45,0,SUITC);box(.57,.06,.3,0xb8402f,0,.6,0,SUITC,false);box(.06,.35,.06,0x333333,-.12,.95,0,SUITC,false);box(.06,.35,.06,0x333333,.12,.95,0,SUITC,false);box(.3,.05,.06,0x333333,0,1.12,0,SUITC,false);
[-.18,.18].forEach(x=>cyl(.05,.04,0x222222,x,.05,.1,SUITC,8).rotation.z=Math.PI/2);SUITC.visible=false;
function suitAt(x,z,ry=0){SUITC.visible=true;SUITC.position.set(x,0,z);SUITC.rotation.y=ry}
// split3LRd: like split3LR, but the divider sits at dx (540 = middle, 0 = right half takes the whole screen); each half's view is re-centred on its own width
function split3LRd(t,leftFn,rightFn,o={}){const dx=o.dx==null?540:o.dx;for(const sd of[-1,1]){const x0=sd<0?0:dx,w=sd<0?dx:1080-dx;if(w<2)continue;X.save();X.setTransform(1,0,0,1,0,0);X.beginPath();X.rect(x0,0,w,1920);X.clip();
  CAM.setViewOffset(1080,1920,540-(x0+w/2),0,1080,1920);try{(sd<0?leftFn:rightFn)(t)}finally{CAM.clearViewOffset()}
  if(sd<0&&o.grey!==0){X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='saturation';X.fillStyle='rgba(128,128,128,.7)';X.fillRect(0,0,dx,1920);X.globalCompositeOperation='multiply';X.fillStyle='rgba(175,188,215,.5)';X.fillRect(0,0,dx,1920);X.globalCompositeOperation='source-over'}X.restore()}
 X.save();X.setTransform(1,0,0,1,0,0);if(dx>6){X.fillStyle='#fff';X.fillRect(dx-6,0,12,1920);X.fillStyle='rgba(0,0,0,.25)';X.fillRect(dx+6,0,6,1920)}
 const pill=(text,cx,bg,a)=>{if(a<=0)return;X.font="900 40px 'Inter Display',Inter,'Noto Color Emoji'";let w=X.measureText(text).width+56;const k=Math.min(1,340/w);X.save();X.globalAlpha=a;X.translate(cx,330);X.scale(k,k);X.shadowColor='rgba(0,0,0,.3)';X.shadowBlur=14;rr(-w/2,-36,w,72,36,bg,0);X.shadowColor='transparent';txt(text,0,2,40,'#fff',0,'900 ');X.restore()};
 const la=C(dx/540);if(o.ll)pill(o.ll,lerp(340,dx/2+70,1-la),'#5b6472',la);if(o.lr)pill(o.lr,lerp(725,540,1-la),'#1faa59',1);X.restore()}
