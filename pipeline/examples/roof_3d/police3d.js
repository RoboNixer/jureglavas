// ===== KIT v4 (2026-11-29 16:00 POLICEMAN 'anniversary'): NIGHT SUBURB HOUSE set + police cordon kit =====
// set 'house' (x=600): family house front at night (gable roof, porch light + warm windows, swinging front door HSDOOR, garden path,
// picket fence, lawn, hedges, neighbour houses, street lamps, star sky), 2 police cars with flashing light bars (copLights(t,on)),
// POLICE LINE tape (TAPE), props FLOWERS (bouquet), MEGA (megaphone), EVBAG (evidence bag), TORCH beam, and a hinged FRIDGE door in the home set.
const HOUSE=new THREE.Group();HOUSE.position.x=600;SC.add(HOUSE);SETS.house=[HOUSE,600];let HSDOOR,HSPORCH,HSWIN=[];const COPS=[],COPL=[];
(function(){const G=HOUSE;
 const grass=ctex(128,128,(c)=>{c.fillStyle='#2f5a34';c.fillRect(0,0,128,128);for(let i=0;i<300;i++){c.fillStyle=rnd(i)>.5?'#386b3e':'#274c2c';c.fillRect(rnd(i+1)*128,rnd(i+2)*128,2,5)}},[20,10]);
 const gr=new THREE.Mesh(new THREE.PlaneGeometry(80,30),new THREE.MeshLambertMaterial({map:grass}));gr.rotation.x=-Math.PI/2;gr.position.z=-7;gr.receiveShadow=true;G.add(gr);
 const road=new THREE.Mesh(new THREE.PlaneGeometry(80,12),ML(0x2b2f38));road.rotation.x=-Math.PI/2;road.position.set(0,.005,11);road.receiveShadow=true;G.add(road);
 for(let i=-12;i<12;i++)box(1.4,.02,.15,0xd8d8d8,i*3.2,.02,11,G,false);
 box(80,.12,1.6,0x8f8f96,0,.06,5.2,G);box(80,.16,.18,0xb5b5bb,0,.08,6.05,G,false);
 box(1.2,.04,8.6,0xb7ab98,0,.02,0,G,false);for(let k=0;k<8;k++)box(1.1,.01,.06,0x9b907e,0,.045,-3.6+k*1.05,G,false);
 // house body + roof
 const brick=ctex(256,256,(c)=>{c.fillStyle='#b9634a';c.fillRect(0,0,256,256);c.strokeStyle='#8e4634';c.lineWidth=3;for(let y=0;y<256;y+=21){c.beginPath();c.moveTo(0,y);c.lineTo(256,y);c.stroke();for(let x=(y/21%2)*21;x<256;x+=42){c.beginPath();c.moveTo(x,y);c.lineTo(x,y+21);c.stroke()}}},[5,3]);
 const hb=new THREE.Mesh(new THREE.BoxGeometry(9.4,4.4,6),new THREE.MeshLambertMaterial({map:brick}));hb.position.set(0,2.2,-7);hb.castShadow=hb.receiveShadow=true;G.add(hb);
 const roof=new THREE.Mesh(new THREE.CylinderGeometry(3.7,3.7,10.2,3),ML(0x3b3f4a));roof.rotation.set(-Math.PI/2,0,Math.PI/2);roof.position.set(0,4.4+1.85,-7);roof.castShadow=true;G.add(roof);
 box(.7,1.6,.7,0x8e4634,2.6,6.6,-7.5,G);
 // door + frame + porch
 box(1.5,2.6,.12,0xf2efe6,0,1.3,-3.96,G);HSDOOR=new THREE.Group();HSDOOR.position.set(-.55,0,-3.86);G.add(HSDOOR);box(1.1,2.3,.08,0x2c5f8a,.55,1.15,0,HSDOOR);box(.08,.08,.08,0xd4af37,.95,1.15,.06,HSDOOR,false);box(.5,.08,.02,0xd4af37,.55,1.6,.05,HSDOOR,false);
 box(1.0,2.2,.02,MB(0xffd99a),0,1.1,-3.93,G,false);
 box(2.2,.12,1.3,0xf2efe6,0,2.75,-3.4,G);[[-.95,-2.85],[.95,-2.85]].forEach(([x,z])=>box(.12,2.7,.12,0xf2efe6,x,1.35,z,G));box(2.2,.18,1.4,0xd9d4c8,0,.09,-3.3,G);
 HSPORCH=box(.2,.25,.2,MB(0xffe2a0),.85,2.35,-3.85,G,false);const pl=new THREE.PointLight(0xffc977,1.1,7);pl.position.set(.85,2.2,-3.2);G.add(pl);
 // windows (warm), frames, flower boxes
 [[-3,1.5],[3,1.5],[-3,3.4],[3,3.4],[0,3.4]].forEach(([x,y],i)=>{box(1.4,1.1,.1,0xf2efe6,x,y,-3.97,G,false);const w=box(1.2,.9,.02,MB(i%2?0xffcf7a:0xffe0a0),x,y,-3.9,G,false);HSWIN.push(w);box(.06,.9,.03,0xf2efe6,x,y,-3.88,G,false);box(1.2,.06,.03,0xf2efe6,x,y,-3.88,G,false);
  if(y<2){box(1.4,.25,.3,0x6b4a2e,x,y-.7,-3.8,G);for(let k=0;k<5;k++)box(.18,.18,.18,[0xe74c3c,0xf1c40f,0xff7fb0][k%3],x-.5+k*.25,y-.5,-3.78,G,false)}});
 // hedges + fence (gap at the path)
 [[-2.6,-3.3],[2.6,-3.3]].forEach(([x,z])=>{box(2.2,.8,.7,0x2e6b3a,x,.4,z,G);box(1.6,.5,.6,0x3a7d47,x+.2,.95,z,G)});
 for(let x=-14;x<=14;x+=.45){if(Math.abs(x)<1.0)continue;box(.12,.9,.06,0xf4f4f0,x,.45,3.9,G,false)}[-1,1].forEach(d=>{box(13,.08,.05,0xf4f4f0,d*7.6,.65,3.92,G,false);box(13,.08,.05,0xf4f4f0,d*7.6,.3,3.92,G,false)});
 // neighbour houses + trees + lamps + mailbox
 [[-12.5,0xc9b48f,0x5a4a3a],[12.5,0x8fa5b5,0x45505e]].forEach(([x,c,r],i)=>{box(8,3.8,6,c,x,1.9,-8,G);const rf=new THREE.Mesh(new THREE.CylinderGeometry(3.2,3.2,8.6,3),ML(r));rf.rotation.set(-Math.PI/2,0,Math.PI/2);rf.position.set(x,3.8+1.6,-8);rf.castShadow=true;G.add(rf);
  [[-2,1.6],[2,1.6],[0,1.2]].forEach(([dx,y],k)=>{box(1.1,.9,.05,MB(k==2?0x3d4a6a:(i?0x2a3352:0xffd27a)),x+dx,y+(k==2?0:0),-4.97,G,false)});box(1,2,.05,0x5a3d24,x,1,-4.96,G,false)});
 [[-7,-1.5],[7.5,-2],[-17,2]].forEach(([x,z])=>{const t=new THREE.Group();t.position.set(x,0,z);G.add(t);box(.3,1.8,.3,0x5a3d24,0,.9,0,t);box(1.9,1.6,1.9,0x24553a,0,2.4,0,t);box(1.3,1.1,1.3,0x2f6a46,.15,3.3,.1,t)});
 [-6,6].forEach(x=>{box(.14,4.2,.14,0x2c2f36,x,2.1,5.9,G);box(.9,.1,.14,0x2c2f36,x-.4,4.2,5.9,G);box(.4,.16,.3,MB(0xfff0c0),x-.8,4.1,5.9,G,false);const l=new THREE.PointLight(0xffd99a,.6,8);l.position.set(x-.8,3.8,5.9);G.add(l)});
 box(.12,1.1,.12,0x2c2f36,1.6,.55,3.6,G);box(.5,.35,.3,0x2b4a8a,1.6,1.2,3.6,G);box(.06,.25,.06,0xe74c3c,1.9,1.35,3.6,G,false);
 // star sky backdrop
 const sky=new THREE.Mesh(new THREE.PlaneGeometry(140,50),new THREE.MeshBasicMaterial({map:ctex(1024,400,(c)=>{const g=c.createLinearGradient(0,0,0,400);g.addColorStop(0,'#070b22');g.addColorStop(.7,'#1b2752');g.addColorStop(1,'#3b3a6a');c.fillStyle=g;c.fillRect(0,0,1024,400);
  for(let i=0;i<260;i++){c.fillStyle='rgba(255,255,255,'+(.3+rnd(i)*.7)+')';c.fillRect(rnd(i+7)*1024,rnd(i+11)*300,rnd(i)>.92?3:1.6,rnd(i)>.92?3:1.6)}c.fillStyle='#fff8dc';c.beginPath();c.arc(800,70,26,0,7);c.fill();c.fillStyle='rgba(255,248,220,.15)';c.beginPath();c.arc(800,70,50,0,7);c.fill();
  c.fillStyle='#151b38';for(let i=0;i<40;i++){const w=20+rnd(i)*40,h=20+rnd(i+3)*60;c.fillRect(i*27,400-h,w,h)}})}));sky.position.set(0,18,-26);G.add(sky);
 // police cars (light bars)
 const mkCar=()=>{const g=new THREE.Group();box(4.2,.62,1.9,0xf4f4f4,0,.62,0,g);box(2.3,.6,1.75,0xf4f4f4,-.2,1.22,0,g);box(2.34,.42,1.79,0x6f8fb0,-.2,1.2,0,g,false);box(4.22,.22,1.92,0x1f3566,0,.72,0,g,false);
  box(1.4,.04,.02,label('POLICE',256,48,'#1f3566','#ffffff',40,1),0,.95,.97,g,false);[[1.3,1],[1.3,-1],[-1.3,1],[-1.3,-1]].forEach(([a,z])=>cyl(.33,.25,0x151515,a,.33,z,g,10).rotation.x=Math.PI/2);
  box(.9,.12,.5,0x222222,-.2,1.58,0,g);const r=box(.42,.16,.44,MB(0xff2a2a),-.42,1.7,0,g,false),b=box(.42,.16,.44,MB(0x2a5bff),.02,1.7,0,g,false);g.lr=[r,b];
  box(.15,.12,.3,MB(0xfff6cc),2.1,.7,.6,g,false);box(.15,.12,.3,MB(0xfff6cc),2.1,.7,-.6,g,false);G.add(g);COPS.push(g);return g};mkCar();mkCar();
 [0xff2a2a,0x2a5bff].forEach(c=>{const l=new THREE.PointLight(c,0,16);G.add(l);COPL.push(l)});
})();
const TAPE=new THREE.Group();HOUSE.add(TAPE);(function(){const tt=ctex(512,64,(c)=>{c.fillStyle='#ffd400';c.fillRect(0,0,512,64);c.fillStyle='#111';c.font='900 34px Inter';c.textAlign='center';c.fillText('POLICE LINE · DO NOT CROSS',256,44)},[6,1]);
 const m=new THREE.MeshLambertMaterial({map:tt,side:THREE.DoubleSide,emissive:0x332a00});const s=new THREE.Mesh(new THREE.PlaneGeometry(17,.22),m);s.position.set(0,1.05,4.35);TAPE.add(s);[-8.5,-3,3,8.5].forEach(x=>{box(.1,1.2,.1,0xff8c00,x,.6,4.35,TAPE)})})();
function copLights(t,on=1){const ph=Math.floor(t*6)%2;COPS.forEach((g,i)=>{g.visible=on>=0;g.lr[0].material.color.setHex(on&&ph==i%2?0xff3b3b:0x551010);g.lr[1].material.color.setHex(on&&ph!=i%2?0x3b6bff:0x101a55)});
 COPL[0].intensity=on?(ph?2.2:.2):0;COPL[1].intensity=on?(ph?.2:2.4):0}
function placeCops(a,b,ox){COPS[0].position.set(ox+a[0],0,a[1]);COPS[0].rotation.y=a[2]||0;COPS[1].position.set(ox+b[0],0,b[1]);COPS[1].rotation.y=b[2]||0;
 COPL[0].position.set(a[0],2.2,a[1]-1.5);COPL[1].position.set(b[0],2.2,b[1]-1.5)}
function houseNight(t,o={}){SC.background=new THREE.Color(0x0e1630);HEMI.color.set(0x8fa6ff);HEMI.groundColor.set(0x2a3050);HEMI.intensity=o.dusk?.8:.5;SUN.color.set(o.dusk?0xffb070:0xaabbff);SUN.intensity=o.dusk?.7:.38;
 HSWIN.forEach((w,i)=>w.material.color.setHSL(.11,.9,.68+Math.sin(t*2+i)*.03));TAPE.visible=!!o.tape;copLights(t,o.cops?1:0);COPS.forEach(g=>g.visible=!!o.cops);HSDOOR.rotation.y=-(o.door||0)*1.7}
// PROPS
const FLOWERS=new THREE.Group();SC.add(FLOWERS);(function(){const pp=new THREE.Mesh(new THREE.CylinderGeometry(.17,.035,.42,6),ML(0xd9b98a));pp.position.y=-.1;FLOWERS.add(pp);
 [[0,.16,0,0xe8384f],[.09,.13,.05,0xff7fb0],[-.09,.13,.04,0xffd23f],[.05,.18,-.07,0xe8384f],[-.06,.19,-.05,0xffffff],[.12,.1,-.04,0xff7fb0],[-.12,.1,-.03,0xe8384f]].forEach(([x,y,z,c])=>{box(.1,.1,.1,c,x,y,z,FLOWERS,false);box(.06,.06,.06,0xfff3a0,x,y+.04,z+.03,FLOWERS,false)});
 for(let i=0;i<5;i++){const l=box(.04,.16,.02,0x2f8a4a,Math.sin(i*1.3)*.13,.07,Math.cos(i*1.3)*.1,FLOWERS,false);l.rotation.z=Math.sin(i*1.3)*.6}FLOWERS.visible=false})();
const MEGA=new THREE.Group();SC.add(MEGA);(function(){const c=new THREE.Mesh(new THREE.CylinderGeometry(.17,.06,.38,10,1,true),new THREE.MeshLambertMaterial({color:0xf4f4f4,side:THREE.DoubleSide}));c.rotation.x=Math.PI/2;c.position.z=.15;MEGA.add(c);
 box(.05,.05,.14,0xe74c3c,0,0,-.08,MEGA,false);box(.05,.16,.05,0x222222,0,-.1,-.05,MEGA,false);const ring=new THREE.Mesh(new THREE.TorusGeometry(.17,.02,5,14),ML(0xe74c3c));ring.position.z=.34;MEGA.add(ring);MEGA.visible=false})();
const EVBAG=new THREE.Mesh(new THREE.PlaneGeometry(.6,.78),new THREE.MeshBasicMaterial({map:ctex(256,330,(c)=>{c.fillStyle='rgba(235,245,255,.55)';c.fillRect(0,0,256,330);c.fillStyle='#d32f2f';c.fillRect(0,0,256,64);c.fillStyle='#fff';c.font='900 36px Inter';c.textAlign='center';c.fillText('EVIDENCE',128,45);c.strokeStyle='rgba(255,255,255,.8)';c.lineWidth=6;c.strokeRect(3,3,250,324);c.fillStyle='#222';c.font='700 20px Inter';c.fillText('CASE #14 · FLOWERS',128,310)}),transparent:true,side:THREE.DoubleSide,depthWrite:false}));SC.add(EVBAG);EVBAG.visible=false;
const TORCH=new THREE.Mesh(new THREE.ConeGeometry(.45,2.2,16,1,true),new THREE.MeshBasicMaterial({color:0xfff2b0,transparent:true,opacity:.22,depthWrite:false,side:THREE.DoubleSide}));SC.add(TORCH);TORCH.visible=false;
// hinged fridge door + lit inside for the HOME set (fridge at HOME x+5.35, z -3.3)
const FRDOOR=new THREE.Group();FRDOOR.position.set(4.8,0,-2.88);HOME.add(FRDOOR);box(1.1,2.3,.09,0xf4f6f8,.55,1.15,0,FRDOOR);box(.05,1.0,.07,0x9aa3ad,1.0,1.4,.06,FRDOOR,false);
const FRIN=new THREE.Group();HOME.add(FRIN);box(1.0,2.1,.02,MB(0xeef9ff),5.35,1.15,-2.89,FRIN,false);[.6,1.2,1.75].forEach(y=>box(1.0,.03,.06,MB(0xc8dde8),5.35,y,-2.86,FRIN,false));
[[5.05,.75,0xf1c40f],[5.35,.72,0xe74c3c],[5.65,.78,0x27ae60],[5.1,1.33,0xffffff],[5.5,1.36,0x8e44ad],[5.3,1.9,0xe67e22]].forEach(([x,y,c])=>box(.2,.26,.05,MB(c),x,y,-2.84,FRIN,false));
function fridge(open){FRDOOR.rotation.y=-open*1.9;FRIN.visible=open>.05}
// cast: HUSB (the man who remembered: navy blazer, red tie, greying side hair, stubble) + WIFE (long dark hair, green cardigan, brown skin)
function addLong(c,col){box(.58,.14,.52,col,0,.66,0,c.hd);box(.6,.62,.1,col,0,.3,-.26,c.hd);box(.08,.62,.42,col,-.29,.32,-.04,c.hd);box(.08,.62,.42,col,.29,.32,-.04,c.hd);box(.5,.1,.14,col,.06,.58,.2,c.hd).rotation.z=-.15}
const HUSB=mkChar({shirt:0x2c3e66,pants:0x3b3f48,tie:0xc0392b,hair:0x6b5a4a,style:'side',stubble:1,skin:0xe0ac7e,shoes:0x5a3d24});
const WIFE=mkChar({shirt:0x2e8b6e,pants:0x4a3a5a,skin:0x9a6440,shoes:0xc0392b});addLong(WIFE,0x1a1210);
const _b3dp=begin3d;begin3d=function(s,o){[FLOWERS,MEGA,EVBAG,TORCH].forEach(p=>p.visible=false);fridge(0);return _b3dp(s,o)};
