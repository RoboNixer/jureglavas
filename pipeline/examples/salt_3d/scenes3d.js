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

// A: HOOK. Gran glides down the iced path toward the camera with the cake, Rex belly-slides across, kid points, Dad in the doorway
function shotA(t,r,still){houseSnow(t,'day',{door:.85});const g=eio(C(r/3.6));const gz=lerp(-2.6,2.4,g);
 const wob=Math.sin(r*6.5);P(GRAN34,{t,x:HX+Math.sin(r*2.2)*.12,z:gz,ry:Math.sin(r*3)*.25,aR:-1.5+wob*.15,zR:.2,aL:-.4,zL:-1.3-wob*.4,face:'wide:o',tilt:wob*.12,lean:-.08});
 cakeAt(GRAN34,'R',wob*.12);
 rexSlide(HX+lerp(1.8,-1.6,C(r/3.4)),lerp(-.6,1.0,C(r/3.2)),r*5.5,t,{slide:1,bark:.5});
 P(KID34,{t,x:HX-2.3,z:1.4,s:.72,ry:.55,aR:-2.6,zR:.25,face:'wide:open',talk:!still&&r<4.2,hop:Math.abs(Math.sin(r*7))*.06});
 P(DAD34,{t,x:HX+.05,z:-3.75,ry:0,aL:-2.9,aR:-2.9,zL:.35,zR:-.35,face:'wide:o'});
 const k=eio(C(r/4.4));cam3(t,mix3([HX+.9,1.55,7.0],[HX+.5,1.7,8.6],k),mix3([HX,1.2,-1.2],[HX,1.25,-.4],k),46,.4);
 glints(t);grade('morning',.35)}
sh(0,(t,r)=>{shotA(t,r,0);chip('SAT 9:00 · path not salted',380,C((r-.1)/.25));
 popTxt([700,640],'WHEEE!',C((r-1.2)/1.3),'#ffd23f')});
// B: Dad in the doorway, facepalm -> takes his phone; phone flies to full screen
sh(T('s1'),(t,r)=>{houseSnow(t,'day',{door:.85});const ph=r>1.0;
 P(DAD34,{t,x:HX+.05,z:-3.6,ry:0,aR:ph?-1.35:-2.6,zR:ph?.15:-.5,aL:-.2,face:ph?'happy:smile':'sleepy:flat',hold:ph?'phone':null,hx:ph?.3:.25});
 P(GRAN34,{t,x:HX+1.5,z:-1.6,ry:-.6,aR:-1.1,face:'happy:smile'});cakeAt(GRAN34,'R');rexSlide(HX-1.4,-1.0,.8,t,{wag:1});
 const k=eio(C(r/2.6));cam3(t,mix3([HX+.4,1.8,2.2],[HX+.2,1.75,.4],k),mix3([HX,1.6,-3.4],[HX,1.65,-3.6],k),44,.3);
 const fly=eio(C((r-1.9)/.7));if(fly>0){UI();X.fillStyle=`rgba(10,14,28,${.58*fly})`;X.fillRect(0,0,1080,1920);sitePhone3(t,'home',{x:lerp(620,540,fly),y:lerp(1150,905,fly),s:lerp(.35,.92,fly)})}
 chip('Memopai = your reminder in WhatsApp 💬',380,C((r-.2)/.3)*(1-C((r-1.8)/.2)))});
const P0=T('s2'),P1=T('s6');const pg=(tt)=>C3((tt-P0)/(P1-P0),0,1);
function houseBg(t,r,ang){houseSnow(t,'day',{door:.85});P(DAD34,{t,x:HX+.6,z:-1.2,ry:-.3,hold:'phone',aR:-1.35,zR:.15,face:'happy:smile',hx:.3});
 P(GRAN34,{t,x:HX-.9,z:-1.9,ry:.4,aR:-1.1,face:'happy:smile'});cakeAt(GRAN34,'R');rexSlide(HX+1.6,-.4,-.9,t,{sit:1});
 const a=ang+r*.05;cam3(t,[HX+Math.sin(a)*6.5,2.2,-1+Math.cos(a)*6.5],[HX,1.2,-1.4],46,.3);
 UI();X.fillStyle='rgba(10,14,28,.58)';X.fillRect(0,0,1080,1920)}
sh(T('s2'),(t,r)=>{houseBg(t,r,-.5);const tp=C((r-1.9)/.5);sitePhone3(t,'home',{s:1.0+r*.006,press:tp>0&&tp<.6?1:0,tap:[250,880,tp]});stepStrip3(1,'memopai.com',pg(t),C(r/.25))});
sh(T('s3'),(t,r)=>{houseBg(t,r,-.25);const tp=C((r-.7)/.5);const sl=eo(C(r/.35));sitePhone3(t,'plans',{x:lerp(900,540,sl),s:1.0,sel:r>.85?0:-1,tap:[250,410,tp]});stepStrip3(2,'Pick a plan',pg(t))});
sh(T('s4'),(t,r)=>{houseBg(t,r,0);const sw=r>1.15;const sl=eo(C((r-1.15)/.3));
 if(!sw)sitePhone3(t,'number',{s:1.0,type:C(r/.7),press:r>.85&&r<1.05?1:0,tap:[250,610,C((r-.8)/.4)]});
 else sitePhone3(t,'pay',{x:lerp(900,540,sl),s:1.0,press:r>1.8&&r<2.0?1:0,tap:[250,650,C((r-1.75)/.4)]});
 stepStrip3(3,sw?'Pay · cancel anytime':'Your number',pg(t))});
sh(T('s5'),(t,r)=>{houseBg(t,r,.25);const ch=r>1.1;
 if(!ch)sitePhone3(t,'done',{s:1.0,pop:C(r/.5),press:r>.8&&r<1.0?1:0,tap:[250,730,C((r-.75)/.4)]});
 else sitePhone3(t,'chat',{x:lerp(900,540,eo(C((r-1.1)/.3))),s:1.0,hi:C((r-1.6)/.25),vn:C((r-2.3)/.3)});
 stepStrip3(4,ch?'Say hi + tell it':"You're all set",pg(t))});
// G: NIGHT. Dad on the porch under the porch light records the voice note; the ✅ card lands
sh(T('s6'),(t,r)=>{houseSnow(t,'night',{door:.6});
 P(DAD34,{t,x:HX+.3,z:-2.85,ry:-.2,hold:'phone',aR:-2.1,zR:.35,face:r<2.8?'happy:smile':'happy:grin',talk:r<3.9,hx:.12});
 P(KID34,{t,x:HX-.55,z:-3.55,s:.72,ry:.35,face:'happy:smile',aR:-.4});
 const k=eio(C(r/4.0));cam3(t,mix3([HX+1.4,1.7,3.4],[HX+.9,1.75,2.2],k),[HX+.15,1.35,-3.0],44,.3);
 chip('🎤 Voice note',380,C(r/.25)*(1-C((r-3.0)/.2)));
 if(r>3.15){UI();X.save();const a=eo(C((r-3.15)/.3));X.globalAlpha=a;X.shadowColor='rgba(0,0,0,.3)';X.shadowBlur=20;rr(190,320,700,150,36,'#ffffff',0);X.shadowColor='transparent';avatar(262,395,42,4);
  txt('✅ Got it! Tonight · 21:00',320,372,34,'#1b1b1f',0,'900 ','left');txt('Salt the front path',320,424,34,'#1b1b1f',0,'900 ','left');X.restore()}});
// H: 21:00 ping: Dad walks down the path pouring salt, camera tracks with him
sh(T('s7'),(t,r)=>{const w=C((r-.6)/1.6);houseSnow(t,'night',{door:.3});
 const z=lerp(-2.6,.8,w);P(DAD34,{t,x:HX+.15,z,ry:0,walk:w>0&&w<1?t:null,wsp:7,hold:r<.9?'phone':null,aR:r<.9?-1.3:-.2,aL:-.9,zL:-.2,face:'happy:smile'});
 saltPour(DAD34,t,r>.9);
 const k=eio(C(r/2.2));cam3(t,[HX-1.7,1.8,z+5.4],[HX+.1,1.0,z-.3],46,.3);
 notif(338,C(r/.2)*(1-C((r-1.3)/.25)),'Memopai · 21:00','⏰ Salt the front path')});
// I: PAYOFF. next morning, frame 1's framing: Gran walks up the SALTED path with the cake, Dad opens his arms; Rex sits, disappointed
function shotI(t,r,still){houseSnow(t,'day',{door:.85,salted:1});const g=eio(C(r/3.0));
 P(GRAN34,{t,x:HX,z:lerp(2.6,-1.4,g),ry:PI,walk:g<1?t:null,wsp:6,aR:-1.3,aL:-.1,face:'happy:grin'});cakeAt(GRAN34,'R');
 P(DAD34,{t,x:HX+.05,z:-3.4,ry:0,aL:-1.6,aR:-1.6,zL:-.7,zR:.7,face:'happy:grin'});
 const sad=still||r>1.6;rexSlide(HX+1.15,.4,-.7,t,{sit:1,sad,wag:sad?0:1});
 P(KID34,{t,x:HX-2.0,z:1.0,s:.72,ry:.6,face:'happy:grin',aR:-1.2});
 const k=eio(C(r/3.4));cam3(t,mix3([HX+.5,1.7,8.6],[HX+.8,1.55,7.0],k),mix3([HX,1.25,-.4],[HX+.2,1.2,-1.2],k),46,.4);grade('morning',.35)}
sh(T('p1'),(t,r)=>{shotI(t,r,0);chip('Next morning: Grandma walked ✅',380,C((r-.2)/.3));if(r>2.0){const[x,y]=proj(HX+1.15,1.4,.4);popTxt([x,y-40],'...hmph.',C((r-2.0)/1.4),'#ffffff',50)}});
sh(T('cta'),(t,r)=>{USE3D=false;endcard(t,r)});
// cover (clean copy of the hook frame) + label-free stills for the grid post
sh(1000,(t,r)=>{shotA(t,1.9,1);cam3(t,[HX+.75,1.75,7.6],[HX,2.35,-1.0],46,0);glints(t);grade('morning',.35)});
sh(2000,(t,r)=>{shotA(t,1.9,1)});
sh(2001,(t,r)=>{houseSnow(t,'day',{door:.85});P(DAD34,{t,x:HX+.05,z:-3.6,ry:0,aR:-2.6,zR:-.5,face:'sleepy:flat',hx:.25});P(GRAN34,{t,x:HX+.3,z:1.0,ry:.4,aR:-1.5,zL:-1.4,face:'wide:o',tilt:.1});cakeAt(GRAN34,'R',.1);cam3(t,[HX+.6,1.7,6.5],[HX,1.2,-1.4],46,.2);glints(t)});
sh(2002,(t,r)=>{houseSnow(t,'night',{door:.3});P(DAD34,{t,x:HX+.15,z:-.6,ry:0,aR:-.2,aL:-.9,zL:-.2,face:'happy:smile'});saltPour(DAD34,t+.3,1);cam3(t,[HX-1.7,1.8,4.8],[HX+.1,1.0,-.9],46,.2)});
sh(2003,(t,r)=>{shotI(t,1.5,1)});
