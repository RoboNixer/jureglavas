// ===== 2026-12-11 19:00 HOW TO START #6 'Your Christmas list just rolled across the whole living room.' =====
// KIT v43 (xmaslist3d): inside the HOME set (x=500):
//  XTREE Christmas tree with blinking bulbs + star (xtree(t,{on})), LIST3 paper to-do list that UNROLLS from a character's hands across the floor
//  (listRoll(c,u,o): hanging strip + floor strip + tumbling roll end, u 0..1 of LMAX metres, dir [dx,dz]), GIFTS under the tree (giftsSet(wrapped)),
//  GIFT1 table present that gets wrapped (giftWrap(k)), SCROLL3 small rolled-up list; cast YOU43 (woman, long dark-red hair, green Christmas jumper).
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),HO=500;
function C3(v,a,b){return Math.max(a,Math.min(b,v))}
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
function handAt(c,side='R'){const v=new THREE.Vector3(0,-.75,0);(side=='R'?c.AR:c.AL).localToWorld(v);return v}
// --- Christmas tree ---
const XTREE=new THREE.Group();XTREE.position.set(-.55,0,-2.75);HOME.add(XTREE);const XBULBS=[];
(function(g){cyl(.12,.35,0x6b3f1f,0,.17,0,g,8);box(.6,.3,.6,0xc0392b,0,.15,0,g);
 [[1.05,.9,.55],[.85,.8,1.15],[.62,.7,1.7],[.38,.55,2.15]].forEach(([r,h,y],i)=>{const m=new THREE.Mesh(new THREE.ConeGeometry(r,h,8),new THREE.MeshLambertMaterial({color:i%2?0x1f7a44:0x23874c,flatShading:true}));m.position.y=y;m.castShadow=true;g.add(m)});
 const st=new THREE.Mesh(new THREE.OctahedronGeometry(.16,0),new THREE.MeshBasicMaterial({color:0xffd23f}));st.position.y=2.55;g.add(st);g.star=st;
 const cols=[0xff4d4d,0xffd23f,0x4dd2ff,0xff8ad8,0x7dff7a];for(let i=0;i<34;i++){const y=.45+rnd(i)*1.9,rr_=(1-(y-.3)/2.3)*1.0+.04,a=i*2.399;const b=box(.075,.075,.075,MB(cols[i%5]),Math.cos(a)*rr_,y,Math.sin(a)*rr_,g,false);b.base=cols[i%5];XBULBS.push(b)}
 for(let i=0;i<3;i++){const tz=new THREE.Mesh(new THREE.TorusGeometry(.7-i*.18,.02,4,24),MB(0xffe08a));tz.rotation.x=PI/2;tz.position.y=.75+i*.55;g.add(tz)}})(XTREE);
function xtree(t,o={}){XTREE.visible=true;XBULBS.forEach((b,i)=>{const on=o.on===0?0:(Math.sin(t*3+i*1.7)>-.2?1:.25);b.material.color.setHex(b.base);b.material.color.multiplyScalar(on)});XTREE.star.rotation.y=t*1.2;const s=1+Math.sin(t*4)*.06;XTREE.star.scale.set(s,s,s)}
// --- gifts under the tree ---
function giftMesh(col,rib,w=.36,h=.28,d=.32){const g=new THREE.Group();box(w,h,d,col,0,h/2,0,g);box(w+.01,h+.01,.06,rib,0,h/2,0,g,false);box(.06,h+.01,d+.01,rib,0,h/2,0,g,false);box(.14,.07,.14,rib,0,h+.04,0,g,false);return g}
const GIFTS=[];[[-1.1,-2.2,0xd62828,0xffd23f],[-.15,-2.05,0x2f6fae,0xffffff],[.45,-2.6,0x8e44ad,0xffd23f],[-.6,-1.95,0x27ae60,0xd62828]].forEach(([x,z,c,r],i)=>{const w=giftMesh(c,r,.36+i%2*.1,.26+i%3*.06),u=giftMesh(0xb98a5a,0xb98a5a,.36+i%2*.1,.26+i%3*.06);[w,u].forEach(m=>{m.position.set(x,0,z);m.rotation.y=i*.5;HOME.add(m)});GIFTS.push([w,u])});
function giftsSet(wr){GIFTS.forEach(([w,u],i)=>{const on=wr>i/GIFTS.length;w.visible=on;u.visible=!on})}
const GIFT1W=giftMesh(0xd62828,0xffd23f,.5,.32,.4),GIFT1U=giftMesh(0xb98a5a,0x9c7046,.5,.32,.4);[GIFT1W,GIFT1U].forEach(m=>{m.position.set(2.75,.8,-.75);HOME.add(m);m.visible=false});
function giftWrap(k,t){GIFT1W.visible=k>=.5;GIFT1U.visible=k<.5;const sq=k>.4&&k<.75?1+Math.sin((k-.4)/.35*PI)*.25:1;[GIFT1W,GIFT1U].forEach(m=>{m.scale.set(1/Math.sqrt(sq),sq,1/Math.sqrt(sq));m.rotation.y=k*PI*.5})}
// --- paper list ---
const LTEX=ctex(256,512,(c)=>{c.fillStyle='#fffaf0';c.fillRect(0,0,256,512);c.strokeStyle='#b9d1ee';c.lineWidth=2;for(let y=20;y<512;y+=32){c.beginPath();c.moveTo(14,y);c.lineTo(242,y);c.stroke()}
 c.strokeStyle='#e8a0a0';c.beginPath();c.moveTo(36,0);c.lineTo(36,512);c.stroke();c.fillStyle='#24427a';c.font="700 22px 'Comic Relief','Comic Sans MS',Inter";
 ['☐ gifts: mum','☐ wrap presents','☐ call Gran','☐ cards x 20','☐ book the oven','☐ tree lights','☐ school play','☐ teacher gift','☐ order turkey','☐ post office','☐ wine for Ivo','☐ advent choc','☐ elf on shelf','☐ grandma train','☐ jumper day','☐ batteries!!'].forEach((s,i)=>c.fillText(s,44,14+i*32))},[1,1]);
LTEX.wrapS=LTEX.wrapT=THREE.RepeatWrapping;
const LISTG=new THREE.Group();SC.add(LISTG);const LMAT=new THREE.MeshLambertMaterial({map:LTEX,side:THREE.DoubleSide});
const LFLOOR=new THREE.Mesh(new THREE.PlaneGeometry(1,1),LMAT);LFLOOR.rotation.x=-PI/2;LFLOOR.receiveShadow=true;LISTG.add(LFLOOR);
const LHANG=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshLambertMaterial({map:LTEX.clone(),side:THREE.DoubleSide}));LHANG.material.map.wrapS=LHANG.material.map.wrapT=THREE.RepeatWrapping;LISTG.add(LHANG);
const LROLL=new THREE.Mesh(new THREE.CylinderGeometry(.11,.11,.46,14),new THREE.MeshLambertMaterial({color:0xfff6e6}));LROLL.castShadow=true;LISTG.add(LROLL);
const LMAX=6.0,LW=.55;let LIST_END=[0,0,0];
function listRoll(c,u,o={}){c.g.updateMatrixWorld(true);const a=handAt(c,'R'),b=handAt(c,'L');const hx=(a.x+b.x)/2,hy=(a.y+b.y)/2,hz=(a.z+b.z)/2+.08;
 const d=o.dir||[.8,.6],ang=Math.atan2(d[0],d[1]);LISTG.visible=true;LISTG.position.set(hx,0,hz);LISTG.rotation.y=ang;
 const L=Math.max(.02,u*LMAX);LFLOOR.position.set(0,.012,L/2);LFLOOR.scale.set(LW,L,1);LMAT.map.repeat.set(1,L/1.3);LMAT.map.offset.y=-L/1.3;
 LHANG.position.set(0,hy/2,0);LHANG.scale.set(LW,hy,1);LHANG.material.map.repeat.set(1,hy/1.3);
 const rr_=.11*(1-u*.55);LROLL.scale.set(rr_/.11,1,rr_/.11);LROLL.rotation.set(L/.11,0,PI/2);LROLL.position.set(0,rr_,L+rr_*.6);LROLL.visible=o.roll!==0;
 const v=new THREE.Vector3(0,0,L);LISTG.localToWorld(v);LIST_END=[v.x,v.y,v.z]}
const SCROLL3=new THREE.Group();(function(g){const m=new THREE.Mesh(new THREE.CylinderGeometry(.07,.07,.42,12),new THREE.MeshLambertMaterial({color:0xfff6e6}));m.rotation.z=PI/2;m.position.y=.07;g.add(m);box(.05,.15,.15,0xd62828,0,.07,0,g,false)})(SCROLL3);SCROLL3.position.set(2.3,.8,-.6);SCROLL3.rotation.y=.5;HOME.add(SCROLL3);
const _b3dx=begin3d;begin3d=function(s,o){[LISTG,GIFT1W,GIFT1U,SCROLL3].forEach(p=>p.visible=false);XTREE.visible=s=='home';return _b3dx(s,o)};
const YOU43=mkChar({shirt:0x1f8a5b,pants:0x34405a,hair:0x7a2318,skin:0xc68642,shoes:0xe84393});addLong(YOU43,0x7a2318);
[[0,1.3],[-.18,1.05],[.18,1.05],[0,.9]].forEach(([x,y])=>box(.07,.07,.02,0xffffff,x,y,.18,YOU43.body,false));box(.64,.07,.36,0xd62828,0,1.38,0,YOU43.body,false);
function hroom(t){begin3d('home');homeMood('gold',t);xtree(t)}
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
  B(200,'hi 👋',1,o.hi||0,140);if((o.vn||0)>0){X.save();X.globalAlpha=C(o.vn);rr(170,290,300,90,22,'#dcf8c6',0);circ(212,335,22,'#075e54',0);txt('▶',214,337,22,'#fff',0,'900 ');for(let i=0;i<14;i++){const h=8+Math.abs(Math.sin(i*1.7+t*9))*26;rr(246+i*13,335-h/2,7,h,3,'#5b7a5a',0)}txt('0:04',440,362,20,M,0,'700 ','right');X.restore()}(o.msgs||[]).forEach(m=>B(m[0],m[1],m[2],m[3],m[4]||330));}
 X.restore();rr(190,14,120,30,15,'#111317',0);rr(180,948,140,8,4,'#d1d5db',0);X.restore();
 if(o.tap)tapAt(cx+(o.tap[0]-250)*s,cy+(o.tap[1]-485)*s,o.tap[2])}
function popTxt(xy,text,p,col='#ffffff',sz=60){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C3(x,260,820),C3(y,420,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
// ---------- SHOTS ----------
const YX=HO-3.3,YZ=-1.15;
function youList(t,r,u,o={}){P(YOU43,Object.assign({t,x:YX,z:YZ,ry:.62,aR:-1.15,aL:-1.15,zR:.18,zL:-.18,face:'wide:o'},o));listRoll(YOU43,u,{dir:[.78,.62]})}
// A: HOOK. the list unrolls across the room toward the camera, Rex chases the tumbling end, camera pulls back + cranes up
function shotA(t,r,still){hroom(t);const u=still?.9:eio(C((r+.5)/3.3));
 youList(t,r,u,{face:r<1.2&&!still?'happy:smile':'wide:o',hx:-.1-u*.15,tilt:Math.sin(r*3)*.04});
 const e=LIST_END;rex(e[0]+.62*.7-.78*.25,e[2]-.78*.7-.62*.25,.9,t,{walk:still?null:t,hop:still?0:Math.abs(Math.sin(r*9))*.08,bark:still?.3:.4});giftsSet(0);
 const k=eio(C(r/3.3));cam3(t,mix3([HO-1.0,2.0,3.9],[HO+.9,2.8,6.6],k),mix3([HO-3.0,1.05,-.9],[HO-1.3,.6,.2],k),50,.35);grade('dusk',.25)}
const listM=(u)=>(4.2*u).toFixed(1);
sh(0,(t,r)=>{shotA(t,r,0);const u=eio(C((r+.5)/3.3));chip('13 days to Christmas 🎄',380,C((r-.1)/.25));chip('📜 In your head: '+listM(u)+' m',478,C((r-.4)/.25),'#fff6d6')});
// B: she drops the list, takes her phone; phone flies full-screen
sh(T('s1'),(t,r)=>{hroom(t);const ph=r>.9;giftsSet(0);
 P(YOU43,{t,x:YX,z:YZ,ry:.4,aR:ph?-1.35:-1.0,zR:ph?.15:.2,aL:-.25,face:ph?'happy:smile':'sleepy:flat',hold:ph?'phone':null,hx:ph?.25:0});
 LISTG.visible=true;listRoll(YOU43,1,{dir:[.78,.62]});LHANG.visible=false;
 const e=LIST_END;rex(e[0]-.2,e[2]-.3,-2.4,t,{sit:1,wag:1});
 const k=eio(C(r/2.4));cam3(t,mix3([HO-1.6,1.9,2.6],[HO-2.3,1.75,1.0],k),mix3([HO-3.3,1.6,-1.3],[HO-3.3,1.65,-1.2],k),44,.3);grade('dusk',.25);
 const fly=eio(C((r-2.0)/.7));if(fly>0){UI();X.fillStyle=`rgba(10,14,28,${.58*fly})`;X.fillRect(0,0,1080,1920);sitePhone3(t,'home',{x:lerp(620,540,fly),y:lerp(1150,905,fly),s:lerp(.35,.92,fly)})}
 chip('Memopai = your reminder in WhatsApp 💬',380,C((r-.2)/.3)*(1-C((r-1.9)/.2)))});
const P0=T('s2'),P1=T('s6');const pg=(tt)=>C3((tt-P0)/(P1-P0),0,1);
function roomBg(t,r,ang){hroom(t);giftsSet(0);P(YOU43,{t,x:YX+.3,z:YZ,ry:.3,hold:'phone',aR:-1.35,zR:.15,face:'happy:smile',hx:.3});
 listRoll(YOU43,1,{dir:[.78,.62]});LHANG.visible=false;const e=LIST_END;rex(e[0]-.2,e[2]-.3,-2.4,t,{sit:1});
 const a=ang+r*.05;cam3(t,[HO-1.8+Math.sin(a)*5.5,2.6,.6+Math.cos(a)*5.5],[HO-1.6,.9,-.4],48,.3);
 UI();X.fillStyle='rgba(10,14,28,.58)';X.fillRect(0,0,1080,1920)}
const cnt=(a)=>chip('📜 In your head: 4.2 m',478,a,'#fff6d6');const PS={s:.88,y:975};
sh(T('s2'),(t,r)=>{roomBg(t,r,-.5);const tp=C((r-1.9)/.5);sitePhone3(t,'home',{s:.88+r*.004,y:975,press:tp>0&&tp<.6?1:0,tap:[250,880,tp]});stepStrip3(1,'memopai.com',pg(t),C(r/.25));cnt(1)});
sh(T('s3'),(t,r)=>{roomBg(t,r,-.25);const tp=C((r-.7)/.5);const sl=eo(C(r/.35));sitePhone3(t,'plans',{x:lerp(900,540,sl),s:.88,y:975,sel:r>.85?0:-1,tap:[250,410,tp]});stepStrip3(2,'Pick a plan',pg(t));cnt(1)});
sh(T('s4'),(t,r)=>{roomBg(t,r,0);const sw=r>1.0;const sl=eo(C((r-1.0)/.3));
 if(!sw)sitePhone3(t,'number',{s:.88,y:975,type:C(r/.6),press:r>.75&&r<.95?1:0,tap:[250,610,C((r-.7)/.4)]});
 else sitePhone3(t,'pay',{x:lerp(900,540,sl),s:.88,y:975,press:r>1.6&&r<1.8?1:0,tap:[250,650,C((r-1.55)/.4)]});
 stepStrip3(3,sw?'Pay':'Your number',pg(t));cnt(1)});
sh(T('s5'),(t,r)=>{roomBg(t,r,.25);const ch=r>1.0;
 if(!ch)sitePhone3(t,'done',{s:.88,y:975,pop:C(r/.5),press:r>.7&&r<.9?1:0,tap:[250,730,C((r-.65)/.4)]});
 else sitePhone3(t,'chat',{x:lerp(900,540,eo(C((r-1.0)/.3))),s:.88,y:975,hi:C((r-1.5)/.25)});
 stepStrip3(4,ch?'Say hi + list':"You're all set",pg(t));cnt(1)});
// G: the list goes into the chat; the 'in your head' counter drains
sh(T('s6'),(t,r)=>{roomBg(t,r,.45);const D=T('s7')-T('s6');
 const m=[[200,'hi 👋',1,1,140],[290,'Fri 6 PM: wrap the presents 🎁',1,C((r-.1)/.25)],[410,'✅ Got it! Fri · 18:00 · Wrap the presents',0,C((r-.9)/.25),360],[560,'Sun 11 AM: call Gran 📞',1,C((r-1.6)/.25)],[680,'✅ Got it! Sun · 11:00 · Call Gran',0,C((r-2.3)/.25),360],[820,'+ the other 14 lines ✅',1,C((r-2.8)/.25),300]];
 sitePhone3(t,'chat',{s:.92,y:990,msgs:m});
 for(let i=0;i<3;i++){const p=C((r-.3-i*.9)/.8);if(p>0&&p<1){UI();X.save();X.globalAlpha=1-p;X.translate(lerp(300+i*120,540,p),lerp(1480,900,eio(p)));X.rotate(p*3);rr(-60,-18,120,36,6,'#fffaf0',0);X.restore()}}
 const left=4.2*(1-C((r-.2)/(D-.6)));chip('📜 In your head: '+left.toFixed(1)+' m'+(left<.05?' ✅':''),478,1,'#fff6d6')});
// H: Friday 18:00 ping -> she wraps the present at the dining table
sh(T('s7'),(t,r)=>{hroom(t);giftsSet(.5);const k=C((r-1.2)/1.2);
 P(YOU43,{t,x:HO+2.75,z:-1.55,ry:0,aR:r<1.1?-1.3:-1.05+Math.sin(r*9)*.15,aL:r<1.1?-.2:-1.05-Math.sin(r*9)*.15,zR:.1,zL:-.1,hold:r<1.1?'phone':null,face:r<1.1?'wide:o':'happy:grin',hx:.35});
 GIFT1W.visible=GIFT1U.visible=false;giftWrap(k,t);SCROLL3.visible=true;rex(HO+1.7,-.4,.6,t,{sit:1,wag:1});
 const c=eio(C(r/2.8));cam3(t,mix3([HO+1.3,2.1,3.0],[HO+2.2,1.85,1.6],c),[HO+2.75,1.1,-.9],46,.3);grade('dusk',.25);
 notif(338,C(r/.2)*(1-C((r-1.4)/.25)),'Memopai · Fri 18:00','🎁 Wrap the presents');
 if(r>1.65&&r<2.6){const[x,y]=proj(HO+2.75,1.3,-.75);popTxt([x,y-60],'✨ wrapped!',C((r-1.65)/.9),'#ffd23f',58)}});
// I: PAYOFF. frame 1's framing: no list on the floor, scroll on the table, presents wrapped, she sits on the sofa with tea, Rex asleep on the rug
function shotI(t,r,still){hroom(t);giftsSet(1);SCROLL3.visible=true;GIFT1W.visible=true;GIFT1W.scale.set(1,1,1);
 P(YOU43,{t,x:HO-2.6,z:-2.32,y:-.06,ry:.15,aL:-1.2,zL:-.1,aR:-.3,holdL:'mug',hold:'mug',face:'happy:smile',hx:-.05,tilt:Math.sin(t*.8)*.02});sitPose(YOU43);
 rex(HO-1.25,-1.1,-.3,t,{sit:1,wag:.3});REX.hd.rotation.x=.35;
 const k=eio(C(r/3.0));cam3(t,mix3([HO+.9,2.7,6.4],[HO+.2,2.0,5.0],k),mix3([HO-1.3,.6,.2],[HO-1.8,.9,-1.2],k),50,.35);grade('dusk',.25)}
sh(T('p1'),(t,r)=>{shotI(t,r,0);chip('Friday night 😌',380,C((r-.2)/.3));chip('📜 In your head: 0 m ✅',478,C((r-.6)/.3),'#e8ffe9')});
sh(T('cta'),(t,r)=>{USE3D=false;endcard(t,r)});
// cover + label-free stills for the grid post
sh(1000,(t,r)=>{shotA(t,2.1,1);cam3(t,[HO+.2,2.3,5.6],[HO-1.9,1.75,-.4],50,0);grade("dusk",.25)});
sh(2000,(t,r)=>{shotA(t,2.6,1)});
sh(2001,(t,r)=>{hroom(t);giftsSet(0);youList(t,1,.9,{face:'wide:o'});rex(HO+.2,1.2,-.6,t,{sit:1,bark:.3});cam3(t,[HO-1.6,2.0,2.9],[HO-3.0,1.0,-.9],50,.2);grade('dusk',.25)});
sh(2002,(t,r)=>{hroom(t);giftsSet(.5);P(YOU43,{t,x:HO+2.75,z:-1.55,ry:0,aR:-1.05,aL:-1.05,zR:.1,zL:-.1,face:'happy:grin',hx:.35});giftWrap(1,t);SCROLL3.visible=true;cam3(t,[HO+2.0,1.9,1.9],[HO+2.75,1.1,-.9],46,.2);grade('dusk',.25)});
sh(2003,(t,r)=>{shotI(t,2.4,1)});
