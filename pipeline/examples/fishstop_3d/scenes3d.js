// ===== 2026-12-10 13:00 WHAT IS #14 'Mum! Dad forgot the neighbours' fish again... it's begging at the glass!' =====
// Base = salt3d snowy house-front kit (houseSnow etc.), copied below. NEW kit v37 (fish3d) after it:
//  FISHB goldfish bowl on the window sill (fishSet(t,{beg,happy,eat})) = begging fish pressed to the glass, mouth gaping, fins flapping;
//  FOODTUB 'FISH FOOD' tub in a hand + flakes(); SUIT3 suitcases (suitAt); chatCard3() 2D WhatsApp card; dayFlip3() MON..SUN chip;
//  cast DAD37 (green dressing gown, glasses, black beard), KID37, NEIM + NEIW (neighbours back from holiday).
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),HX=600;
function C3(v,a,b){return Math.max(a,Math.min(b,v))}
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
const SNOWC=0xf3f7fc;
const SNOWKIT=new THREE.Group();HOUSE.add(SNOWKIT);let HSKYM=null,HSKYN=null,HSKYD=null;
(function(){const caps=[];HOUSE.traverse(m=>{if(!m.isMesh)return;const p=m.geometry.parameters||{};
  if(m.geometry.type=='PlaneGeometry'&&p.width==80&&p.height==30){m.material=new THREE.MeshLambertMaterial({map:ctex(128,128,(c)=>{c.fillStyle='#f1f5fa';c.fillRect(0,0,128,128);for(let i=0;i<160;i++){c.fillStyle=rnd(i)>.5?'#e3ebf4':'#ffffff';c.fillRect(rnd(i+1)*128,rnd(i+2)*128,3,2)}},[20,10])})}
  if(m.geometry.type=='PlaneGeometry'&&p.width==140){HSKYM=m;HSKYN=m.material.map}
  if(m.geometry.type=='CylinderGeometry'&&p.radialSegments==3)caps.push(m)});
 caps.forEach(m=>{const c=m.clone();c.material=new THREE.MeshLambertMaterial({color:SNOWC});c.scale.set(1.04,1.02,1.04);c.position.y+=.07;m.parent.add(c)});
 HSKYD=ctex(1024,400,(c)=>{const g=c.createLinearGradient(0,0,0,400);g.addColorStop(0,'#8fb8e0');g.addColorStop(.75,'#d9e8f5');g.addColorStop(1,'#f6e9dc');c.fillStyle=g;c.fillRect(0,0,1024,400);
  c.fillStyle='rgba(255,247,225,.9)';c.beginPath();c.arc(780,120,34,0,7);c.fill();c.fillStyle='rgba(255,240,200,.25)';c.beginPath();c.arc(780,120,80,0,7);c.fill();
  c.fillStyle='#b8c8da';for(let i=0;i<40;i++){const w=20+rnd(i)*40,h=20+rnd(i+3)*60;c.fillRect(i*27,400-h,w,h)}c.fillStyle='#ffffff';for(let i=0;i<40;i++){const w=20+rnd(i)*40,h=20+rnd(i+3)*60;c.fillRect(i*27,400-h,w,5)}});
 const W=(w,h,d,x,y,z)=>box(w,h,d,SNOWC,x,y,z,SNOWKIT);
 [[-2.6,-3.3],[2.6,-3.3]].forEach(([x,z])=>{W(2.3,.1,.75,x,.84,z);W(1.7,.12,.65,x+.2,1.26,z)});
 [[-7,-1.5],[7.5,-2],[-17,2]].forEach(([x,z])=>{W(2.0,.14,2.0,x,3.25,z);W(1.4,.16,1.4,x+.15,3.92,z+.1)});
 W(.8,.12,.8,2.6,7.45,-7.5);W(2.3,.1,1.4,0,2.86,-3.4);
 [[-3,1.5],[3,1.5]].forEach(([x,y])=>W(1.5,.08,.32,x,y-.55,-3.8));
 for(const d of[-1,1])W(13,.06,.1,d*7.6,.72,3.92);
 for(let i=-6;i<=6;i++){if(i==0)continue;W(2.6,.25+rnd(i+40)*.2,.6,i*2.8,.12,4.6)}
 const sm=new THREE.Group();sm.position.set(-6.3,0,1.2);SNOWKIT.add(sm);[[.55,.5],[.4,1.25],[.28,1.82]].forEach(([r,y])=>{const b=new THREE.Mesh(new THREE.IcosahedronGeometry(r,1),new THREE.MeshLambertMaterial({color:SNOWC,flatShading:true}));b.position.y=y;b.castShadow=true;sm.add(b)});
 box(.08,.08,.3,0xff8c00,0,1.82,.32,sm,false);box(.06,.06,.03,0x111111,-.1,1.9,.26,sm,false);box(.06,.06,.03,0x111111,.1,1.9,.26,sm,false);box(.5,.1,.5,0x222222,0,2.1,0,sm);box(.34,.3,.34,0x222222,0,2.3,0,sm);box(.7,.1,.14,0xd62828,0,1.55,.1,sm);
})();
const ICE=new THREE.Mesh(new THREE.BoxGeometry(1.3,.05,7.6),new THREE.MeshPhongMaterial({color:0xcdeeff,shininess:140,specular:0xffffff,transparent:true,opacity:.92}));ICE.position.set(0,.05,-.25);HOUSE.add(ICE);
const SALTP=new THREE.Mesh(new THREE.BoxGeometry(1.25,.05,7.6),new THREE.MeshLambertMaterial({map:ctex(128,512,(c)=>{c.fillStyle='#9d968b';c.fillRect(0,0,128,512);for(let i=0;i<900;i++){c.fillStyle=rnd(i)>.4?'#f4f2ec':'#c9c3b8';c.fillRect(rnd(i+3)*128,rnd(i+5)*512,3,3)}})}));SALTP.position.set(0,.048,-.25);HOUSE.add(SALTP);
const FLK=(function(){const n=500,g=new THREE.BufferGeometry(),a=new Float32Array(n*3);for(let i=0;i<n;i++){a[i*3]=(rnd(i)-.5)*26;a[i*3+1]=rnd(i+9)*10;a[i*3+2]=-9+rnd(i+17)*20}
 g.setAttribute('position',new THREE.BufferAttribute(a,3));const p=new THREE.Points(g,new THREE.PointsMaterial({color:0xffffff,size:.07,transparent:true,opacity:.9}));HOUSE.add(p);p.base=a.slice();return p})();
function snowFall(t,on=1){FLK.visible=!!on;const a=FLK.geometry.attributes.position.array,b=FLK.base;for(let i=0;i<a.length/3;i++){a[i*3+1]=((b[i*3+1]-t*(.55+rnd(i)*.3))%10+10)%10;a[i*3]=b[i*3]+Math.sin(t*.8+i)*.25}FLK.geometry.attributes.position.needsUpdate=true}
function houseSnow(t,mode='day',o={}){begin3d('house');const n=mode=='night';houseNight(t,{door:o.door||0});
 if(n){HSKYM.material.map=HSKYN}else{SC.background=new THREE.Color(0xcfe2f4);HEMI.color.set(0xffffff);HEMI.groundColor.set(0xc8d6e6);HEMI.intensity=.95;SUN.color.set(0xfff0d6);SUN.intensity=.85;HSKYM.material.map=HSKYD;HSWIN.forEach(w=>w.material.color.setHex(0xffe6b0))}
 HSKYM.material.needsUpdate=true;SUN.position.set(HX+6,13,9);SUN.target.position.set(HX,0,-1);SUN.target.updateMatrixWorld();
 ICE.visible=!o.salted;SALTP.visible=!!o.salted;snowFall(t,1);townFX(t,n?'night':'day')}
const CAKE3=new THREE.Group();SC.add(CAKE3);(function(g){cyl(.3,.03,0xffffff,0,0,0,g,16);cyl(.22,.2,0xf7b6c8,0,.12,0,g,16);cyl(.225,.05,0xffffff,0,.235,0,g,16);[[0,.08],[.1,-.06],[-.1,-.05]].forEach(([x,z])=>box(.06,.06,.06,0xd62828,x,.29,z,g,false));g.visible=false;PHONES.push(g)})(CAKE3);
function handAt(c,side='R'){const v=new THREE.Vector3(0,-.75,0);(side=='R'?c.AR:c.AL).localToWorld(v);return v}
function cakeAt(c,side='R',tilt=0){c.g.updateMatrixWorld(true);const v=handAt(c,side);CAKE3.visible=true;CAKE3.position.set(v.x,v.y+.03,v.z);CAKE3.rotation.set(tilt,0,tilt*.6)}
const SALTBAG=new THREE.Group();SC.add(SALTBAG);box(.3,.42,.16,label('SALT',128,180,'#ffffff','#1f5fa8',46,1),0,0,0,SALTBAG);box(.3,.06,.16,0x1f5fa8,0,.2,0,SALTBAG,false);SALTBAG.visible=false;PHONES.push(SALTBAG);
const GRAINS=[];for(let i=0;i<40;i++){const m=box(.035,.035,.035,MB(0xffffff),0,0,0,SC,false);m.visible=false;GRAINS.push(m);PHONES.push(m)}
function saltPour(c,t,on){c.g.updateMatrixWorld(true);const v=handAt(c,'L');SALTBAG.visible=true;SALTBAG.position.set(v.x,v.y+.12,v.z+.05);SALTBAG.rotation.set(on?.9:0,0,on?-.4:0);
 GRAINS.forEach((g,i)=>{if(!on){g.visible=false;return}const ph=((t*1.6+i/40)%1);g.visible=true;g.position.set(v.x+Math.sin(i*7)*.12+ph*.15,v.y-ph*v.y,v.z+.2+Math.cos(i*5)*.12)})}
function rexSlide(x,z,ry,t,o={}){rex(x,z,ry,t,o);if(o.slide){REX.position.y=-.13;REX.lg.forEach((l,k)=>l.rotation.x=k<2?-1.35:1.35);REX.hd.rotation.x=-.25}}
const GRAN34=mkChar({shirt:0x7b3f8f,pants:0x4a4a5a,hair:0xdedede,style:'bun',glasses:1,skin:0xf0c8a0,shoes:0x6b3a2a});box(.5,.12,.4,0xd62828,0,1.52,0,GRAN34.body,false);box(.12,.34,.06,0xd62828,.12,1.32,.19,GRAN34.body,false);
const DAD34=mkChar({shirt:0x2f6fae,pants:0xd7d9e6,hair:0xb5541e,style:'spiky',skin:0xe8b48e,shoes:0x8b2f2f,belt:1});addBeard(DAD34,0xb5541e);box(.66,.5,.36,0x2f6fae,0,.62,0,DAD34.g);
const KID34=mkChar({shirt:0x2fae6a,pants:0x34495e,hair:0x6b3a1f,style:'pony',tiec:0xffd23f,skin:0x8d5a3b,shoes:0x8e44ad});box(.6,.24,.54,0xd62828,0,.74,0,KID34.hd);box(.18,.18,.18,0xffffff,0,.92,0,KID34.hd,false);box(.62,.08,.56,0xffffff,0,.62,0,KID34.hd,false);
// ---------- 2D overlays (from start_3d, adapted) ----------
function chip(text,y,a,bg='#ffffff',fg='#1b1b1f'){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);let fs=44;X.font="900 44px 'Inter Display',Inter,'Noto Color Emoji'";const mw=X.measureText(text).width;if(mw>640)fs=Math.floor(44*640/mw);X.font=`900 ${fs}px 'Inter Display',Inter,'Noto Color Emoji'`;const w=Math.min(740,X.measureText(text).width+76);X.shadowColor='rgba(0,0,0,.3)';X.shadowBlur=18;rr(540-w/2,y-40,w,80,40,bg,0);X.shadowColor='transparent';txt(text,540,y+2,fs,fg,0,'900 ');X.restore()}
function stepStrip3(n,label,prog,a=1){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=20;rr(170,300,740,96,48,'#ffffff',0);X.shadowColor='transparent';
 for(let i=1;i<=4;i++){const x=180+i*58,on=i<=n;circ(x,348,24,on?'#25d366':'#e5e7eb',0);txt(String(i),x,350,28,on?'#ffffff':'#9ca3af',0,'900 ')}
 txt(label,500,350,36,'#1b1b1f',0,'900 ','left');
 const kx=826,ky=348;X.strokeStyle='#e5e7eb';X.lineWidth=9;X.beginPath();X.arc(kx,ky,30,0,7);X.stroke();X.strokeStyle='#25d366';X.beginPath();X.arc(kx,ky,30,-PI/2,-PI/2+2*PI*C(prog));X.stroke();txt('✓',kx,ky+2,30,'#25d366',0,'900 ');X.restore()}
function tapAt(x,y,p){if(p<=0||p>=1)return;UI();X.save();X.globalAlpha=1-p;X.strokeStyle='rgba(37,211,102,.9)';X.lineWidth=8;X.beginPath();X.arc(x,y,24+p*70,0,7);X.stroke();X.globalAlpha=1;circ(x,y,22*(1-p*.5),'rgba(255,255,255,.75)',0);X.restore()}
function sitePhone3(t,scr,o={}){UI();const cx=o.x||540,cy=o.y||905,s=o.s||1;X.save();X.translate(cx,cy);X.scale(s,s);X.translate(-250,-485);
 X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=50;rr(-14,-14,528,998,70,'#111317',0);X.shadowColor='transparent';rr(0,0,500,970,58,'#ffffff',0);
 X.save();X.beginPath();X.roundRect(0,0,500,970,58);X.clip();
 const G='#25d366',D='#1b1b1f',M='#6b7280';
 if(scr!='chat'){X.fillStyle='#f3f4f6';X.fillRect(0,0,500,130);rr(30,62,440,52,26,'#ffffff',0);txt('🔒 memopai.com',250,89,26,D,0,'700 ')}
 if(scr=='home'){const g=X.createLinearGradient(0,130,0,970);g.addColorStop(0,'#f0fdf4');g.addColorStop(1,'#ffffff');X.fillStyle=g;X.fillRect(0,130,500,840);
  avatar(250,300,92,6);txt('Memopai',250,440,52,D,0,'900 ');txt('Your reminder friend',250,505,32,M,0,'700 ');txt('in WhatsApp 💬',250,548,32,M,0,'700 ');
  [['🗣️ Text or voice note',640],['🔁 Repeats if you want',700],['👵 Reminds others too',760]].forEach(([s_,y])=>txt(s_,250,y,28,D,0,'700 '));
  const pr=o.press||0;rr(70,830-pr*4,360,96,48,G,0);txt('Start now',250,880-pr*4,40,'#fff',0,'900 ')}
 if(scr=='plans'){X.fillStyle='#fff';X.fillRect(0,130,500,840);txt('Choose your plan',250,210,40,D,0,'900 ');
  [['Monthly','€3.99','/ month',300],['Yearly','€32','/ year',560]].forEach(([n,p,u,y],i)=>{const sel=o.sel===i;X.lineWidth=6;rr(40,y,420,220,32,sel?'#ecfdf3':'#f9fafb',0);X.strokeStyle=sel?G:'#e5e7eb';X.beginPath();X.roundRect(40,y,420,220,32);X.stroke();
   txt(n,80,y+56,34,M,0,'800 ','left');txt(p,80,y+128,70,D,0,'900 ','left');txt(u,80+X.measureText(p).width+16,y+138,30,M,0,'700 ','left');if(sel){circ(410,y+56,22,G,0);txt('✓',410,y+58,28,'#fff',0,'900 ')}});
  txt('Cancel anytime',250,850,28,M,0,'700 ')}
 if(scr=='number'){X.fillStyle='#fff';X.fillRect(0,130,500,840);txt('Your WhatsApp number',250,240,36,D,0,'900 ');
  rr(40,300,420,100,24,'#f9fafb',0);X.strokeStyle=G;X.lineWidth=5;X.beginPath();X.roundRect(40,300,420,100,24);X.stroke();
  const full='+385 91 ••• ••••',n=Math.floor(full.length*C(o.type||0));txt(full.slice(0,n)+(Math.sin(t*8)>0?'|':''),70,352,40,D,0,'800 ','left');
  txt('Monthly · €3.99 / month',250,470,28,M,0,'700 ');const pr=o.press||0;rr(50,560-pr*4,400,96,48,G,0);txt('Continue to payment',250,610-pr*4,34,'#fff',0,'900 ')}
 if(scr=='pay'){X.fillStyle='#f9fafb';X.fillRect(0,130,500,840);txt('Secure payment',250,220,38,D,0,'900 ');
  rr(40,280,420,260,28,'#ffffff',0);txt('💳  Card',70,330,32,D,0,'800 ','left');rr(70,370,360,64,14,'#f3f4f6',0);txt('••••  ••••  ••••  4242',250,403,28,M,0,'700 ');rr(70,450,170,64,14,'#f3f4f6',0);txt('12 / 29',155,483,28,M,0,'700 ');rr(260,450,170,64,14,'#f3f4f6',0);txt('•••',345,483,28,M,0,'700 ');
  const pr=o.press||0;rr(50,600-pr*4,400,96,48,'#1b1b1f',0);txt('Pay €3.99',250,650-pr*4,38,'#fff',0,'900 ');txt('Cancel anytime',250,750,28,M,0,'700 ')}
 if(scr=='done'){X.fillStyle='#fff';X.fillRect(0,130,500,840);const k=spring(C(o.pop||1));X.save();X.translate(250,330);X.scale(k,k);circ(0,0,90,G,0);txt('✓',0,6,100,'#fff',0,'900 ');X.restore();
  txt("You're all set!",250,500,46,D,0,'900 ');txt('Now say hi in WhatsApp',250,560,30,M,0,'700 ');const pr=o.press||0;rr(70,680-pr*4,360,96,48,G,0);txt('Open WhatsApp',250,730-pr*4,38,'#fff',0,'900 ')}
 if(scr=='chat'){X.fillStyle='#ece5dd';X.fillRect(0,0,500,970);X.fillStyle='#075e54';X.fillRect(0,0,500,150);avatar(80,100,34,4);txt('Memopai',130,86,34,'#fff',0,'800 ','left');txt('online',130,122,24,'#cfe9e4',0,'600 ','left');
  const B=(y,str,me,a,w=330)=>{if(a<=0)return;X.save();X.globalAlpha=C(a);X.font="600 30px Inter,'Noto Color Emoji'";const lines=wrapT(str,w-40,X.font);const h=lines.length*40+34;const bx=me?470-w:30;rr(bx,y,w,h,22,me?'#dcf8c6':'#ffffff',0);lines.forEach((l,i)=>txt(l,bx+20,y+36+i*40,30,D,0,'600 ','left'));X.restore();return h};
  B(200,'hi 👋',1,o.hi||0,140);if((o.vn||0)>0){X.save();X.globalAlpha=C(o.vn);rr(170,290,300,90,22,'#dcf8c6',0);circ(212,335,22,'#075e54',0);txt('▶',214,337,22,'#fff',0,'900 ');for(let i=0;i<14;i++){const h=8+Math.abs(Math.sin(i*1.7+t*9))*26;rr(246+i*13,335-h/2,7,h,3,'#5b7a5a',0)}txt('0:04',440,362,20,M,0,'700 ','right');X.restore()}}
 X.restore();rr(190,14,120,30,15,'#111317',0);rr(180,948,140,8,4,'#d1d5db',0);X.restore();
 if(o.tap)tapAt(cx+(o.tap[0]-250)*s,cy+(o.tap[1]-485)*s,o.tap[2])}
function glints(t,a=1){for(let i=0;i<6;i++){const z=-3.4+i*1.25,ph=(t*1.3+i*.37)%1;if(ph>.35)continue;const[x,y]=proj(HX+Math.sin(i*3.1)*.4,.09,z);if(x<120||x>960||y<300||y>1600)continue;UI();X.save();X.globalAlpha=a*(1-ph/.35);X.translate(x,y);X.rotate(.4);X.fillStyle='#ffffff';const k=14+ph*40;X.fillRect(-k,-2,2*k,4);X.fillRect(-2,-k,4,2*k);X.restore()}}
function popTxt(xy,text,p,col='#ffffff',sz=60){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C3(x,260,820),C3(y,420,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}

// A: HOOK. Gran glides down the iced path toward the camera with the cake, Rex belly-slides across, kid points, Dad in the doorway
// ---------- fish3d kit ----------
const FBX=HX-2.95,FBY=1.33,FBZ=-3.42;
const FISHB=new THREE.Group();SC.add(FISHB);PHONES.push(FISHB);
const FISH=new THREE.Group();
(function(g){
 const glass=new THREE.Mesh(new THREE.SphereGeometry(.46,24,18),new THREE.MeshPhongMaterial({color:0xcff0ff,transparent:true,opacity:.14,shininess:150,specular:0xffffff,depthWrite:false}));g.add(glass);
 const water=new THREE.Mesh(new THREE.SphereGeometry(.43,24,18,0,PI*2,PI*.28,PI*.72),new THREE.MeshPhongMaterial({color:0x5fc4ff,transparent:true,opacity:.16,depthWrite:false}));g.add(water);
 cyl(.26,.06,0xf2d49b,0,-.38,0,g,16);[[.1,.05],[-.12,-.06],[.02,-.14]].forEach(([x,z],i)=>box(.07,.05,.06,[0xe85d75,0x6c5ce7,0x2ecc71][i],x,-.33,z,g,false));
 const weed=box(.04,.28,.04,0x2e8b57,-.18,-.2,-.1,g,false);g.weed=weed;
 const lip=new THREE.Mesh(new THREE.TorusGeometry(.3,.03,8,24),new THREE.MeshPhongMaterial({color:0xe8f8ff,transparent:true,opacity:.6}));lip.rotation.x=PI/2;lip.position.y=.33;g.add(lip);
 const f=FISH;g.add(f);const OR=0xff8a1e;
 const body=new THREE.Mesh(new THREE.SphereGeometry(.16,16,12),new THREE.MeshLambertMaterial({color:OR,emissive:0x7a3300}));body.scale.set(1,.9,1.05);f.add(body);
 const tail=new THREE.Group();f.add(tail);tail.position.z=-.15;const tf=box(.03,.2,.16,0xffa94d,0,0,-.07,tail,false);tf.rotation.x=.2;f.tail=tail;
 const finL=box(.12,.03,.07,0xffa94d,-.17,-.03,0,f,false),finR=box(.12,.03,.07,0xffa94d,.17,-.03,0,f,false);f.finL=finL;f.finR=finR;box(.03,.09,.12,0xffa94d,0,.17,-.02,f,false);
 [-1,1].forEach(s=>{box(.075,.075,.03,0xffffff,s*.065,.05,.15,f,false);const p=box(.038,.038,.02,0x111111,s*.065,.05,.167,f,false);(s<0?f.pl=p:f.pr=p)});
 const mouth=box(.07,.05,.02,0x6b1d1d,0,-.05,.165,f,false);f.mouth=mouth;
 g.position.set(FBX,FBY,FBZ)})(FISHB);
function fishSet(t,o={}){FISHB.visible=true;FISHB.position.set(o.x||FBX,o.y||FBY,o.z||FBZ);const f=FISH;
 FISHB.weed.rotation.z=Math.sin(t*1.6)*.25;
 if(o.beg){f.position.set(Math.sin(t*9)*.02,.02+Math.sin(t*6)*.015,.2);f.rotation.set(-.08,0,Math.sin(t*7)*.08);
  const fl=Math.sin(t*22)*.6;f.finL.rotation.z=fl;f.finR.rotation.z=-fl;f.tail.rotation.y=Math.sin(t*18)*.5;f.mouth.scale.y=1.2+Math.sin(t*12)*.9}
 else{const a=t*1.6;f.position.set(Math.sin(a)*.14,Math.sin(t*2.3)*.04,Math.cos(a)*.1);f.rotation.set(0,a+PI/2+(o.face?-a-PI/2:0),0);
  f.finL.rotation.z=Math.sin(t*6)*.3;f.finR.rotation.z=-Math.sin(t*6)*.3;f.tail.rotation.y=Math.sin(t*8)*.4;f.mouth.scale.y=o.eat?1+Math.sin(t*14)*.6:.6}
 const sc=o.s||1.35;FISHB.scale.set(sc,sc,sc)}
const FOODTUB=new THREE.Group();SC.add(FOODTUB);PHONES.push(FOODTUB);cyl(.11,.24,label('FISH FOOD',256,96,'#ffd23f','#1b1b1f',30,1),0,0,0,FOODTUB,16);cyl(.115,.05,0xd62828,0,.14,0,FOODTUB,16);
function tubAt(c,side='R',tilt=0){c.g.updateMatrixWorld(true);const v=handAt(c,side);FOODTUB.visible=true;FOODTUB.position.set(v.x,v.y+.1,v.z+.05);FOODTUB.rotation.set(tilt,0,-tilt*.5)}
const FLAKES=[];for(let i=0;i<26;i++){const m=box(.03,.008,.03,MB([0xff6b4a,0xffd23f,0x8bc34a][i%3]),0,0,0,SC,false);m.visible=false;FLAKES.push(m);PHONES.push(m)}
function flakes(t,on,x=FBX,y=FBY+.62,z=FBZ){FLAKES.forEach((m,i)=>{if(!on){m.visible=false;return}const ph=(t*.9+i/26)%1;m.visible=true;m.position.set(x+Math.sin(i*5.3)*.12,y-ph*.55,z+Math.cos(i*3.1)*.1);m.rotation.y=t*3+i})}
const SUIT3=[0,1].map(i=>{const g=new THREE.Group();SC.add(g);PHONES.push(g);box(.42,.55,.22,i?0x2a9d8f:0xe76f51,0,0,0,g);box(.44,.06,.24,0x333333,0,.12,0,g,false);box(.14,.06,.04,0x222222,0,.3,0,g,false);return g});
function suitAt(i,c,side='R'){c.g.updateMatrixWorld(true);const v=handAt(c,side);const g=SUIT3[i];g.visible=true;g.position.set(v.x,v.y-.3,v.z)}
const DAD37=mkChar({shirt:0x2e8b57,pants:0xe9e1d0,hair:0x1b1b1b,style:'slick',skin:0x8d5a3b,shoes:0x6b3a2a,glasses:1,belt:1});addBeard(DAD37,0x1b1b1b);box(.66,.5,.36,0x2e8b57,0,.62,0,DAD37.g);
const KID37=mkChar({shirt:0xff7f50,pants:0x34495e,hair:0xd9a441,style:'pony',tiec:0x6c5ce7,skin:0xf2c9a0,shoes:0x2e86de});box(.6,.24,.54,0x6c5ce7,0,.74,0,KID37.hd);box(.62,.08,.56,0xffffff,0,.62,0,KID37.hd,false);
const NEIM=mkChar({shirt:0xc0392b,pants:0x2c3e50,hair:0x9a9a9a,style:'bald',skin:0xf0c8a0,shoes:0x3d2b1f});addBeard(NEIM,0xcfcfcf);
const NEIW=mkChar({shirt:0xf1c40f,pants:0x34495e,hair:0x6b3a1f,style:'bun',skin:0xc68642,shoes:0x8e44ad});box(.5,.12,.4,0x2a9d8f,0,1.52,0,NEIW.body,false);
// ---------- 2D ----------
function dim(a){if(a<=0)return;UI();X.fillStyle=`rgba(10,14,28,${.6*a})`;X.fillRect(0,0,1080,1920)}
function bubbleR(text,y,a){if(a<=0)return;X.save();X.globalAlpha=C(a);X.font="800 48px Inter,'Noto Color Emoji'";const lines=wrapT(text,560);const h=lines.length*60+44,w=Math.min(620,Math.max(...lines.map(l=>X.measureText(l).width))+56);rr(870-w,y,w,h,30,'#d9fdd3',0);lines.forEach((l,i)=>txt(l,870-w+28,y+52+i*60,48,'#1b1b1f',0,'800 ','left'));X.restore();return h}
function bubbleL(text,y,a){if(a<=0)return;X.save();X.globalAlpha=C(a);X.font="800 48px Inter,'Noto Color Emoji'";const lines=wrapT(text,520);const h=lines.length*60+44,w=Math.min(580,Math.max(...lines.map(l=>X.measureText(l).width))+56);rr(285,y,w,h,30,'#ffffff',0);lines.forEach((l,i)=>txt(l,313,y+52+i*60,48,'#1b1b1f',0,'800 ','left'));avatar(240,y+h-36,34,4);X.restore();return h}
function wrapT(s,mw){const ws=s.split(' ');const out=[];let cur='';ws.forEach(w=>{const tt=cur?cur+' '+w:w;if(X.measureText(tt).width>mw&&cur){out.push(cur);cur=w}else cur=tt});out.push(cur);return out}
function chatCard3(a,msgs,o_h=760){if(a<=0)return;UI();X.save();const k=eo(C(a));X.globalAlpha=C(a*1.5);X.translate(0,(1-k)*80);
 X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=40;rr(160,520,760,o_h,44,'#efe7dd',0);X.shadowColor='transparent';rr(160,520,760,120,44,'#075e54',0);X.fillStyle='#075e54';X.fillRect(160,590,760,50);
 avatar(232,580,36,4);txt('Memopai',290,572,40,'#ffffff',0,'900 ','left');txt('online',290,612,28,'#cde8e2',0,'700 ','left');
 let y=680;msgs.forEach(m=>{if(m.a<=0)return;const h=(m.me?bubbleR:bubbleL)(m.t,y,m.a);y+=(h||0)+26});X.restore()}
function dayFlip3(r,days,y=380){const i=Math.min(days.length-1,Math.floor(r));const ph=r-Math.floor(r);UI();X.save();const s=1+Math.max(0,.18-ph)*1.2;X.translate(540,y);X.scale(s,s);
 X.shadowColor='rgba(0,0,0,.3)';X.shadowBlur=18;rr(-300,-46,600,92,46,'#ffffff',0);X.shadowColor='transparent';
 days.forEach((d,j)=>{const x=-250+j*84;circ(x,0,30,j<=i?'#25d366':'#e5e7eb',0);txt(j<=i?'✓':d,x,2,j<=i?32:22,j<=i?'#fff':'#9ca3af',0,'900 ')});X.restore()}
// ---------- SHOTS ----------
function shotA(t,r,still){houseSnow(t,'night',{door:.85});fishSet(t,{beg:1});
 const g=still?.78:eio(C((r-.3)/3.4));P(DAD37,{t,x:lerp(HX+3.2,HX-1.85,g),z:lerp(2.2,-2.7,g),ry:lerp(-.9,-.6,g)+(g>.95?-.3:0),walk:g<1?t:null,wsp:12,aR:-1.2,aL:-1.9,zL:-.6,face:'wide:o',lean:.15});tubAt(DAD37,'R',0);
 P(KID37,{t,x:HX-.2,z:2.4,s:.72,ry:-.4,aR:-2.6,zR:-.3,face:'wide:open',talk:!still&&r<4});
 const k=still?1:eio(C(r/3.8));cam3(t,mix3([FBX+.5,1.55,-1.0],[HX-.7,2.3,7.8],k),mix3([FBX,1.4,FBZ],[HX-1.1,1.15,-1.4],k),still?46:lerp(40,46,k),.3);grade('night',.22)}
sh(0,(t,r)=>{shotA(t,r,0);chip('Neighbours away 🧳 · 18:40',380,C((r-.2)/.25)*(1-C((r-2.6)/.2)));
 if(r<2.6){popTxt([540,560],'FEED ME!',C((r-.05)/1.6),'#ffd23f',70)}});
sh(T('s1'),(t,r)=>{houseSnow(t,'night',{door:.85});fishSet(t,{beg:r<2});const ph=r>1.1;
 P(DAD37,{t,x:HX-2.15,z:-2.55,ry:-.5,hold:ph?'phone':null,aR:ph?-1.35:-1.2,zR:.15,face:ph?'happy:smile':'sleepy:flat',hx:.3});if(!ph)tubAt(DAD37,'R',0);
 const k=eio(C(r/4.2));cam3(t,mix3([HX-.2,2.1,4.6],[HX-1.2,1.95,3.2],k),mix3([HX-2.4,1.25,-2.9],[HX-2.4,1.35,-2.9],k),44,.3);grade('night',.22);
 chip('Memopai = your reminder in WhatsApp 💬',380,C((r-.4)/.3))});
function bgDad(t,r,ang){houseSnow(t,'night',{door:.85});fishSet(t,{});P(DAD37,{t,x:HX-2.15,z:-2.55,ry:-.5,hold:'phone',aR:-1.35,zR:.15,face:'happy:smile',hx:.3});
 const a=ang+r*.06;cam3(t,[HX-2.2+Math.sin(a)*7,2.0,-2.6+Math.cos(a)*7],[HX-2.3,1.2,-2.9],46,.3);grade('night',.22)}
sh(T('s2'),(t,r)=>{bgDad(t,r,-.3);dim(C(r/.3));chatCard3(C(r/.35),[{me:1,t:'Every day at 6 PM, remind me to feed their fish 🐟',a:C((r-.3)/.3)},{t:'✅ Got it! Every day · 18:00',a:C((r-2.2)/.3)}],560)});
sh(T('s3'),(t,r)=>{houseSnow(t,'night',{door:.85});const feed=(r%1)>.25;fishSet(t,{eat:feed});
 P(DAD37,{t,x:FBX+.75,z:-2.85,ry:-.7,aR:-2.2,zR:.2,aL:-.3,face:'happy:grin'});tubAt(DAD37,'R',feed?2.4:.6);flakes(t,feed);
 const a=-.75+r*.2;cam3(t,[FBX+.3+Math.sin(a)*4.6,1.95,FBZ+.2+Math.cos(a)*4.6],[FBX+.45,1.3,FBZ+.1],44,.3);grade('night',.22);
 dayFlip3(r*6/3.1,['MON','TUE','WED','THU','FRI','SAT']);const nb=(r*6/3.1)%1;notif(338,C(nb/.1)*(1-C((nb-.75)/.2)),'Memopai · 18:00','⏰ Feed the neighbours\' fish 🐟')});
sh(T('q1'),(t,r)=>{houseSnow(t,'day',{door:.85});fishSet(t,{});const g=eio(C(r/2.2));
 P(NEIM,{t,x:HX+.35,z:lerp(3.4,.4,g),ry:PI,walk:g<1?t:null,wsp:7,aR:-.3,face:'happy:grin'});suitAt(0,NEIM,'R');
 P(NEIW,{t,x:HX-.45,z:lerp(3.9,.9,g),ry:PI,walk:g<1?t:null,wsp:7,aR:-.3,aL:-2.4,face:'happy:smile'});suitAt(1,NEIW,'R');
 P(DAD37,{t,x:HX-2.2,z:-2.3,ry:.5,aL:-2.5,zL:-.4,face:'happy:smile'});
 const k=eio(C(r/2.4));cam3(t,mix3([HX+6.0,2.1,8.8],[HX+5.2,2.0,7.6],k),[HX-.4,1.2,.4],46,.3);grade('morning',.3);
 qBubble3('How do I stop a reminder? 🛑',C((r-.15)/.35))});
sh(T('s4'),(t,r)=>{houseSnow(t,'day',{door:.85});fishSet(t,{});P(DAD37,{t,x:HX-2.2,z:-2.3,ry:.4,hold:'phone',aR:-1.35,zR:.15,face:'happy:smile',hx:.3});
 P(NEIM,{t,x:HX+.35,z:.4,ry:PI-.3,face:'happy:smile'});P(NEIW,{t,x:HX-.45,z:.9,ry:PI-.4,face:'happy:smile'});
 cam3(t,[HX-1.6+r*.15,2.0,5.4],[HX-1.6,1.2,-1.2],44,.3);grade('morning',.3);dim(C(r/.3));
 chatCard3(C(r/.35),[{me:1,t:'Every day at 6 PM, remind me to feed their fish 🐟',a:.55},{t:'✅ Got it! Every day · 18:00',a:.55},{me:1,t:'Stop the fish reminder',a:C((r-.35)/.3)},{t:'✅ Stopped',a:C((r-1.5)/.3)}],900)});
function shotG(t,r,still){const sw=still?0:C((r-1.3)/.25);
 if(sw<1){houseSnow(t,'day',{door:.85});fishSet(t,{x:HX-.05,y:1.2,z:-2.45,happy:1});
  P(NEIM,{t,x:HX+.45,z:-2.95,ry:-.2,aL:-1.7,zL:.5,face:'happy:grin'});P(NEIW,{t,x:HX-.55,z:-2.95,ry:.2,aR:-1.7,zR:-.5,face:'happy:grin'});
  cam3(t,[HX+.1,1.75,3.9-r*.4],[HX,1.5,-2.9],44,.3);grade('morning',.3)}
 else{begin3d('home');homeMood('gold',t);P(DAD37,{t,x:497.6,y:.38,z:-2.55,ry:0,aR:-.2,aL:-.2,face:'happy:closed'});sitPose(DAD37);
  cam3(t,[498.4,1.9,3.8-(r-1.3)*.4],[497.6,1.25,-2.6],44,.3);grade('day',.25)}}
sh(T('p1'),(t,r)=>{shotG(t,r,0);if(r<1.3){const[x,y]=proj(HX-.05,1.9,-2.85);popTxt([x,y-40],'♥',C(r/1.2),'#ff4d6d',90)}
 chip(r<1.3?'Sunday: fish fed all week ✅':'Dad, sorted 😌',380,C((r-.1)/.25))});
sh(T('cta'),(t,r)=>{USE3D=false;endcard(t,r)});
// cover + label-free stills
sh(1000,(t,r)=>{shotA(t,1.9,1);NOFX=0});
sh(2000,(t,r)=>{shotA(t,1.9,1)});
sh(2001,(t,r)=>{houseSnow(t,'night',{door:.85});fishSet(t+.4,{eat:1});P(DAD37,{t,x:FBX+.75,z:-2.85,ry:-.7,aR:-2.2,zR:.2,aL:-.3,face:'happy:grin'});tubAt(DAD37,'R',2.4);flakes(t,1);cam3(t,[FBX+1.6,1.95,FBZ+4.4],[FBX+.1,1.25,FBZ],44,0);grade('night',.22)});
sh(2002,(t,r)=>{shotG(t,.6,1)});
sh(2003,(t,r)=>{begin3d('home');homeMood('gold',t);P(DAD37,{t,x:497.6,y:.38,z:-2.55,ry:0,aR:-.2,aL:-.2,face:'happy:closed'});sitPose(DAD37);cam3(t,[498.4,1.9,3.6],[497.6,.95,-2.6],44,0)});
