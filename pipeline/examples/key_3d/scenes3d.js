// ===== 2026-12-09 19:00 HOW TO START #5 'Dad! Grandma's skating down our path...' =====
// KIT v34 (salt3d): the night HOUSE set (police3d, x=600) turned into a SNOWY MORNING house front:
//  houseSnow(t,mode,o) day/night switch (day sky texture, snowy lawn, snow caps on roofs/hedges/trees, snow banks, snowman, falling snow points),
//  ICE path (shiny, glints()) vs SALTP salted path (speckled), SALTBAG + saltPour() grain stream, CAKE3 on a plate (cakeAt),
//  rexSlide() belly-sliding dog, cast GRAN34 (grey bun, purple coat, red scarf), DAD34 (blue dressing gown, ginger beard), KID34 (beanie).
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
function chip(text,y,a,bg='#ffffff',fg='#1b1b1f'){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font="900 44px 'Inter Display',Inter,'Noto Color Emoji'";const w=Math.min(740,X.measureText(text).width+76);X.shadowColor='rgba(0,0,0,.3)';X.shadowBlur=18;rr(540-w/2,y-40,w,80,40,bg,0);X.shadowColor='transparent';txt(text,540,y+2,44,fg,0,'900 ');X.restore()}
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

function bubbleR(text,y,a){if(a<=0)return;X.save();X.globalAlpha=C(a);X.font="800 48px Inter,'Noto Color Emoji'";const lines=wrapT(text,560);const h=lines.length*60+44,w=Math.min(620,Math.max(...lines.map(l=>X.measureText(l).width))+56);rr(870-w,y,w,h,30,'#d9fdd3',0);lines.forEach((l,i)=>txt(l,870-w+28,y+52+i*60,48,'#1b1b1f',0,'800 ','left'));X.restore();return h}
function bubbleL(text,y,a){if(a<=0)return;X.save();X.globalAlpha=C(a);X.font="800 48px Inter,'Noto Color Emoji'";const lines=wrapT(text,520);const h=lines.length*60+44,w=Math.min(580,Math.max(...lines.map(l=>X.measureText(l).width))+56);rr(285,y,w,h,30,'#ffffff',0);lines.forEach((l,i)=>txt(l,313,y+52+i*60,48,'#1b1b1f',0,'800 ','left'));avatar(240,y+h-36,34,4);X.restore();return h}
// ===== 2026-12-10 18:00 FUN FACT 2 'Dad! We've dug up the whole garden... where did you hide the spare key?' =====
// KIT v39 (key3d): HOLES (17 dug holes with dirt mounds in the snowy lawn, holesOn(n,{smooth})), FROG3 stone garden frog (frogAt lift) + KEY3,
//  SHOVELS (spade in a hand, shovelAt(c,i,dig)), terracotta POTS knocked over, dirtSpray(), cast ELLA (purple coat, braids-pony), MIA39, NOAH (friends), DAD39 (navy coat).
const KG=new THREE.Group();HOUSE.add(KG);KG.position.x=-HX;const HOLES=new THREE.Group();KG.add(HOLES);const HPOS=[];
(function(){const pts=[[-1.6,1.9],[1.7,2.4],[-2.6,.4],[2.5,.9],[-1.3,-.9],[1.4,-1.4],[-3.6,2.6],[3.6,2.9],[-2.2,3.3],[2.3,-.3],[-3.9,-1.2],[3.9,-1.6],[-1.1,3.0],[1.9,1.0],[-4.6,1.0],[4.6,1.3],[-2.9,-2.3]];
 pts.forEach(([x,z],i)=>{const g=new THREE.Group();g.position.set(x,0,z);HOLES.add(g);
  const h=new THREE.Mesh(new THREE.CylinderGeometry(.42,.36,.03,10),new THREE.MeshLambertMaterial({color:0x2e1f14}));h.position.y=.035;g.add(h);
  const rim=new THREE.Mesh(new THREE.TorusGeometry(.44,.07,4,10),new THREE.MeshLambertMaterial({color:0x6b4a2e,flatShading:true}));rim.rotation.x=-PI/2;rim.position.y=.05;g.add(rim);
  const m=new THREE.Mesh(new THREE.IcosahedronGeometry(.32,0),new THREE.MeshLambertMaterial({color:0x5a3d24,flatShading:true}));m.scale.set(1,.45,1);m.position.set(.55,.1,.15);m.castShadow=true;g.add(m);
  g.userData.ph=rnd(i+70);HPOS.push([HX+x,z])})})();
HOLES.position.x=0;HOLES.children.forEach(g=>g.position.x+=HX);
function holesOn(n,o={}){HOLES.children.forEach((g,i)=>{const k=C(n-i);g.visible=k>0;g.scale.setScalar(k>0?(o.pop?spring(Math.min(1,k*1.0)):1):1)})}
const POTS=new THREE.Group();KG.add(POTS);[[-.9,-2.6,1.4],[.95,-2.7,-1.2],[-1.0,2.1,.3]].forEach(([x,z,r])=>{const p=new THREE.Group();p.position.set(HX+x,.18,z);p.rotation.set(0,r,PI/2.2);POTS.add(p);
 const c=new THREE.Mesh(new THREE.CylinderGeometry(.22,.15,.36,10),new THREE.MeshLambertMaterial({color:0xc4622d}));c.castShadow=true;p.add(c);const s=new THREE.Mesh(new THREE.IcosahedronGeometry(.2,0),new THREE.MeshLambertMaterial({color:0x4a3424,flatShading:true}));s.position.set(.05,.25,0);p.add(s)});
const FROG3=new THREE.Group();KG.add(FROG3);(function(g){const G=0x6f9a52,mat=new THREE.MeshLambertMaterial({color:G,flatShading:true});
 const b=new THREE.Mesh(new THREE.IcosahedronGeometry(.3,1),mat);b.scale.set(1.15,.7,1);b.position.y=.2;b.castShadow=true;g.add(b);
 const h=new THREE.Mesh(new THREE.IcosahedronGeometry(.2,1),mat);h.scale.set(1.2,.8,1);h.position.set(0,.4,.16);g.add(h);
 [-1,1].forEach(d=>{const e=new THREE.Mesh(new THREE.IcosahedronGeometry(.075,1),new THREE.MeshLambertMaterial({color:0xffffff}));e.position.set(d*.11,.52,.24);g.add(e);box(.05,.05,.03,0x111111,d*.11,.53,.31,g,false);
  const l=new THREE.Mesh(new THREE.IcosahedronGeometry(.11,0),mat);l.scale.set(1,.5,1.6);l.position.set(d*.27,.07,.14);g.add(l)});
 box(.18,.02,.02,0x3a5a2a,0,.36,.34,g,false);g.position.set(HX+1.05,0,1.6)})(FROG3);
const KEY3=new THREE.Group();KG.add(KEY3);box(.07,.02,.24,0xf2c230,0,0,0,KEY3,false);(function(){const r=new THREE.Mesh(new THREE.TorusGeometry(.07,.025,6,12),new THREE.MeshPhongMaterial({color:0xf2c230,shininess:90}));r.rotation.x=-PI/2;r.position.z=-.17;KEY3.add(r)})();KEY3.position.set(HX+1.05,.03,1.6);
function frogAt(lift=0,o={}){FROG3.visible=true;FROG3.position.set(HX+1.05+(o.dx||0)*lift,lift*.9,1.6+(o.dz||0)*lift);FROG3.rotation.set(-lift*.4,lift*.8,lift*.3);KEY3.visible=o.key!==0}
const SHOVELS=[];for(let i=0;i<3;i++){const s=new THREE.Group();SC.add(s);box(.05,.9,.05,0x8b5a2b,0,.25,0,s);box(.22,.05,.05,0x222222,0,.7,0,s,false);box(.26,.3,.04,0x9aa4ad,0,-.32,0,s);s.visible=false;PHONES.push(s);SHOVELS.push(s)}
function shovelAt(c,i,dig){c.g.updateMatrixWorld(true);const v=handAt(c,'R');const s=SHOVELS[i];s.visible=true;s.position.set(v.x,v.y-.2,v.z+.1);s.rotation.set(.5+dig*.7,c.g.rotation.y,0)}
const DIRT=[];for(let i=0;i<24;i++){const m=box(.08,.08,.08,MB(0x5a3d24),0,0,0,SC,false);m.visible=false;DIRT.push(m);PHONES.push(m)}
function dirtSpray(t,src){let k=0;src.forEach(([x,z,ph])=>{for(let j=0;j<8;j++){const m=DIRT[k++];if(!m)return;const u=((t*1.3+ph+j/8)%1);m.visible=true;const a=j*.8+ph*6;m.position.set(x+Math.cos(a)*u*1.1,.15+Math.sin(u*PI)*1.1,z+Math.sin(a)*u*.6);m.rotation.set(u*5,u*3,0)}})}
const ELLA=mkChar({shirt:0x7d3c98,pants:0x2c3e50,hair:0x2b1a10,style:'pony',tiec:0xffd23f,skin:0x8d5a3b,shoes:0xf1c40f});box(.6,.22,.54,0xffd23f,0,.74,0,ELLA.hd);box(.18,.16,.18,0xffffff,0,.9,0,ELLA.hd,false);box(.66,.12,.38,0xffd23f,0,1.42,0,ELLA.body,false);
const MIA39=mkChar({shirt:0x1abc9c,pants:0x34495e,hair:0xe0b04a,style:'bun',skin:0xf2c9a0,shoes:0xe74c3c});box(.62,.1,.38,0xe74c3c,0,1.42,0,MIA39.body,false);
const NOAH=mkChar({shirt:0xe67e22,pants:0x2c3e50,hair:0x1b1b1b,style:'spiky',skin:0xc68642,shoes:0x2980b9});box(.6,.22,.54,0x2980b9,0,.72,0,NOAH.hd);
const DAD39=mkChar({shirt:0x22346b,pants:0x6b5a4a,hair:0x3b2a1a,style:'side',skin:0xc68642,shoes:0x3a2a1a,belt:1});addBeard(DAD39,0x3b2a1a);box(.68,.6,.38,0x22346b,0,.95,0,DAD39.g);
function acceptKey(a,tap){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.42)';X.fillRect(0,0,1080,1920);const y=560+(1-eo(a))*80;
 X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=34;rr(200,y,680,560,54,'#ffffff',0);X.shadowColor='transparent';avatar(540,y+105,56,4);
 txt('Memopai',540,y+205,40,'#128c7e',0,'900 ');txt('Dad wants me to remind you:',540,y+262,32,'#333',0,'600 ');txt('🔑 Tomorrow · 15:20',540,y+318,38,'#111',0,'800 ');txt('Key: under the frog 🐸',540,y+366,34,'#555',0,'700 ');
 const done=tap>.5,bx=540,by=y+460;rr(bx-200,by-46,400,92,46,done?'#e7f7ee':'#25d366',0);txt(done?'✓ Accepted':'Accept',bx,by+12,40,done?'#128c7e':'#ffffff',0,'900 ');
 if(tap>0&&tap<1){X.globalAlpha=a*(1-tap);X.strokeStyle='#25d366';X.lineWidth=8;X.beginPath();X.arc(bx+40,by,30+tap*90,0,7);X.stroke()}X.restore()}
function chatKey(a,msgs){if(a<=0)return;UI();X.save();const k=eo(C(a));X.globalAlpha=C(a*1.5);X.fillStyle=`rgba(8,12,30,${.45*C(a)})`;X.fillRect(0,0,1080,1920);X.translate(0,(1-k)*80);
 X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=40;rr(160,560,760,640,44,'#efe7dd',0);X.shadowColor='transparent';rr(160,560,760,120,44,'#075e54',0);X.fillStyle='#075e54';X.fillRect(160,630,760,50);
 avatar(232,620,36,4);txt('Memopai',290,612,40,'#ffffff',0,'900 ','left');txt('online',290,652,28,'#cde8e2',0,'700 ','left');
 let y=720;msgs.forEach(m=>{if(m.a<=0)return;const h=(m.me?bubbleR:bubbleL)(m.t,y,m.a);y+=(h||0)+26});X.restore()}
function stamp(text,a,y=980,col='#e63946'){if(a<=0)return;UI();X.save();X.globalAlpha=C(a*2);X.translate(540,y);X.rotate(-.12);const s=1+Math.max(0,1-a*3)*1.2;X.scale(s,s);
 X.font="900 100px 'Inter Display',Inter";const w=X.measureText(text).width+70;X.strokeStyle=col;X.lineWidth=14;X.beginPath();X.roundRect(-w/2,-75,w,150,24);X.stroke();txt(text,0,36,100,col,0,'900 ');X.restore()}
const KL=['Dad texts Memopai 💬','15:20: Ella gets a ping ⏰',"She's in ✅"];
// ---------- A: HOOK. three kids dig up the snowy garden, holes everywhere, pots knocked over, Rex digs; Ella on the phone to Dad
function shotA(t,r,still){houseSnow(t,'day',{door:0,salted:1});SALTP.visible=false;holesOn(11);frogAt(0,{key:0});POTS.visible=true;
 const d=k=>Math.sin(t*6+k);
 P(MIA39,{t,x:HX-2.3,z:1.5,s:.74,ry:.5,aR:-1.0+d(0)*.6,aL:-1.0+d(0)*.6,lean:.25+d(0)*.1,face:'wide:o'});shovelAt(MIA39,0,d(0));
 P(NOAH,{t,x:HX+2.4,z:.7,s:.76,ry:-.6,aR:-1.0+d(2)*.6,aL:-1.0+d(2)*.6,lean:.25+d(2)*.1,face:'sleepy:flat'});shovelAt(NOAH,1,d(2));
 P(ELLA,{t,x:HX-.1,z:2.2,s:.78,ry:.1,hold:'phone',aR:-2.75,zR:.62,aL:-.3,zL:-.6,face:still?'wide:open':'wide:open',talk:!still&&r<4.0,hx:-.08});
 rex(HX+1.3,2.3,-1.2+Math.sin(t*3)*.2,t,{s:1.1,hop:Math.abs(Math.sin(t*12))*.05});
 dirtSpray(t,[[HX-2.0,1.8,0],[HX+2.1,1.0,.4],[HX+1.0,2.5,.7]]);
 const k=eio(C(r/5.6));cam3(t,mix3([HX+.4,4.8,9.6],[HX+.3,1.75,7.4],k),mix3([HX,.4,.6],[HX,1.15,1.0],k),48,.3);grade('morning',.3)}
sh(0,(t,r)=>{shotA(t,r,0);chip('15:40 · locked out 🔑',380,C((r-.1)/.25));
 if(r>4.1){const a=eo(C((r-4.1)/.25));UI();X.save();X.globalAlpha=a;X.shadowColor='rgba(0,0,0,.3)';X.shadowBlur=18;rr(230,500,620,120,40,'#ffffff',0);X.shadowColor='transparent';txt('📞 Dad: "Er... somewhere safe?" 😅',540,573,36,'#1b1b1f',0,'900 ');X.restore()}});
// ---------- B: FACT. drone rises straight above the garden, holes pop in to 17, counter, FOUND: 0
sh(T('f1'),(t,r)=>{houseSnow(t,'day',{door:0,salted:1});SALTP.visible=false;frogAt(0,{key:0});const T2=T('f2')-T('f1');
 const n=r<T2?11:11+C((r-T2-.8)/2.6)*6;holesOn(n,{pop:1});
 P(MIA39,{t,x:HX-2.3,z:1.5,s:.74,ry:.5+t,aR:-2.6,face:'wide:o'});P(NOAH,{t,x:HX+2.4,z:.7,s:.76,ry:-.6,aR:-1.0,face:'sleepy:flat'});P(ELLA,{t,x:HX-.1,z:2.2,s:.78,ry:t*.8,aR:-2.6,aL:-2.6,zL:-.3,zR:.3,face:'wide:open'});
 rex(HX+1.3,2.3,t*2,t,{s:1.1});
 const k=eio(C(r/3.2)),a=r*.12;cam3(t,mix3([HX+.3,4.8,9.0],[HX+Math.sin(a)*1.2,15.5,.9+Math.cos(a)*1.2],k),[HX,0,.4],46,.2);grade('morning',.3);
 chip('Real: a town in California 🇺🇸',380,C((r-T2)/.3));
 const cnt=Math.round(C((r-T2-.3)/1.4)*17);if(cnt>0){UI();X.save();X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=20;rr(300,470,480,130,40,'#1b1b1f',0);X.shadowColor='transparent';txt(`📦 ${cnt} time capsules`,540,555,48,'#ffd23f',0,'900 ');X.restore()}
 stamp('FOUND: 0',C((r-T2-3.9)/.6))});
// ---------- C: NEXT TIME. dusk, Dad crouches at the frog, slides the key under, then texts (camera dolly round)
sh(T('s1'),(t,r)=>{houseSnow(t,'night',{door:0,salted:1});SALTP.visible=false;holesOn(0);POTS.visible=false;
 const put=C((r-.4)/1.2),lift=Math.sin(PI*put)*.45;frogAt(lift,{dx:.25,dz:.1,key:put>.5?1:0});
 const ph=r>2.0;P(DAD39,{t,x:HX+1.6,z:1.85,ry:-1.35,aR:ph?-1.35:-1.1+lift,zR:ph?.15:0,aL:ph?-.2:-1.0,face:'happy:smile',hold:ph?'phone':null,lean:ph?0:.45,y:ph?0:-.12,hx:ph?.3:.1});
 rex(HX+.2,1.0,.9,t,{s:1.1,sit:1});
 const k=eio(C(r/4.5));cam3(t,mix3([HX-2.0,2.7,6.6],[HX-1.3,2.4,5.8],k),[HX+1.2,.7,1.7],46,.3);grade('night',.25);
 chip('Next time 🌙',380,C(r/.25)*(1-C((r-2.4)/.2)));chip('Memopai = WhatsApp reminders',380,C((r-2.6)/.3))});
// ---------- D: CHAT over the dusk garden
sh(T('s2'),(t,r)=>{houseSnow(t,'night',{door:0,salted:1});SALTP.visible=false;holesOn(0);POTS.visible=false;frogAt(0);
 P(DAD39,{t,x:HX+1.6,z:1.85,ry:-1.0,aR:-1.35,zR:.15,face:'happy:smile',hold:'phone',hx:.3});rex(HX+.2,1.0,.9,t,{s:1.1,sit:1});
 cam3(t,[HX-1.3+r*.05,2.4,5.8-r*.1],[HX+1.2,.9,1.7],46,.3);grade('night',.25);
 chatKey(C(r/.3),[{me:1,t:"Tomorrow at 15:20, remind Ella: the spare key is under the frog 🐸",a:C(r/.4)},{me:0,t:"✅ Got it! I'll remind Ella · Fri 11 Dec · 15:20 🔑",a:C((r-1.9)/.3)}]);
 steps3(1,C(r/.3),{labels:KL})});
// ---------- E: ACCEPT on Ella's phone (Ella in the warm window at night)
sh(T('s3'),(t,r)=>{houseSnow(t,'night',{door:0,salted:1});SALTP.visible=false;holesOn(0);POTS.visible=false;frogAt(0);
 P(ELLA,{t,x:HX-.2,z:-3.2,s:.78,ry:0,hold:'phone',aR:-1.4,zR:.12,face:'happy:smile',hx:.3});
 cam3(t,[HX+.4,1.5,1.4-r*.3],[HX-.1,1.2,-3.4],44,.3);grade('night',.25);acceptKey(C(r/.2),C((r-.6)/.6))});
// ---------- F: NEXT DAY 15:20. Ella walks in at the gate, ping, lifts the frog, takes the key, door opens (camera tracks)
sh(T('s4'),(t,r)=>{houseSnow(t,'day',{door:C((r-2.2)/.5)*.85,salted:1});SALTP.visible=false;holesOn(0);POTS.visible=false;
 const w1=C(r/.8),lift=C((r-1.0)/.4)*(1-C((r-1.9)/.3)),walk2=C((r-1.9)/.9);
 frogAt(lift,{dx:.2,dz:.1,key:r<1.5?1:0});
 const x=lerp(HX+.3,HX+.75,w1),z=r<1.9?lerp(3.4,1.75,w1):lerp(1.75,-2.6,walk2);
 P(ELLA,{t,x:r<1.9?x:lerp(HX+.75,HX,walk2),z,s:.78,ry:r<1.9?PI+.3:PI,walk:(r<.8||(r>1.9&&r<2.8))?t:null,wsp:7,hold:r<1.0?'phone':null,aR:r<1.0?-1.35:(lift>0?-1.2+lift*.4:-.2),aL:-.2,lean:lift>0?.35:0,face:'happy:grin',hx:r<1.0?.3:0});
 const zf=r<1.9?1.75:z;cam3(t,[HX-1.5,2.3,zf+5.4],[HX+.6,.7,zf-.6],46,.3);grade('morning',.3);
 if(r>1.5&&r<1.9){const[px,py]=proj(HX+.75,1.1,1.75);popTxt([px,py-80],'🔑',C((r-1.5)/.5),'#ffd23f',90)}
 notif(338,C(r/.2)*(1-C((r-1.4)/.25)),'Memopai · 15:20','🔑 Key: under the frog 🐸');
 steps3(r<1.6?2:3,C((r-1.45)/.2)>0?1:0,{labels:KL});chip('Fri 15:20 ✅',380,C((r-1.6)/.25)*0)});
// ---------- G: PAYOFF. frame 1's framing: smooth snow, Ella at the open door with cocoa, friends wave, Rex digs ONE hole
function shotG(t,r,still){houseSnow(t,'day',{door:.85,salted:1});SALTP.visible=false;holesOn(0);POTS.visible=false;frogAt(0,{key:0});
 HOLES.children[13].visible=r>1.4||still;
 P(ELLA,{t,x:HX+.05,z:-3.3,s:.78,ry:0,hold:'mug',aR:-2.6+Math.sin(t*8)*.3,zR:-.4,face:'happy:grin'});
 P(MIA39,{t,x:HX-1.8,z:.4,s:.74,ry:.6,walk:t,wsp:6,aR:-2.4,face:'happy:grin'});P(NOAH,{t,x:HX+2.2,z:.2,s:.76,ry:-.5,aR:-2.6,zR:-.3,face:'happy:smile'});
 rex(HX+1.6,.8,-2.0+Math.sin(t*3)*.15,t,{s:1.1,hop:Math.abs(Math.sin(t*12))*.05});if(!still)dirtSpray(t,[[HX+1.2,.6,.3]]);
 const k=eio(C(r/3.0));cam3(t,mix3([HX+.3,1.75,7.4],[HX+.4,2.6,8.6],k),mix3([HX,1.15,1.0],[HX,.9,-.6],k),48,.3);grade('morning',.3)}
sh(T('p1'),(t,r)=>{shotG(t,r,0);chip('Holes today: 0 ✅',380,C((r-.2)/.3)*(1-C((r-1.9)/.2)));chip('🐶 Rex: 1 (for fun)',380,C((r-2.0)/.3))});
sh(T('cta'),(t,r)=>{USE3D=false;endcard(t,r)});
// cover + label-free stills
sh(1000,(t,r)=>{shotA(t,5.6,1)});
sh(2000,(t,r)=>{shotA(t,5.6,1)});
sh(2001,(t,r)=>{shotG(t,2.5,1)});
