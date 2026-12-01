// 2026-12-01 19:00 HOW TO START MEMOPAI #1: 'Mum! Grandad set up Memopai before the kettle boiled!'
// NEW kit: KETTLE3 (3D electric kettle, kettleSet(boil 0..1, t, click) = steam column + blue LED + click jump), GRANDAD + MIA cast,
// 2D sitePhone3(t,screen,o) = our own mock of the memopai.com sign-up flow on a phone (screens: home, plans, number, pay, done, chat),
// stepStrip3(n,label,kettle) = top strip with 4 numbered dots + kettle boil-meter.
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),HX=500;
function C3(v,a,b){return Math.max(a,Math.min(b,v))}
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
// ---------- KETTLE3 ----------
const KETTLE=new THREE.Group();SC.add(KETTLE);const KST=[];let KLED,KLID;
(function(){const G=KETTLE;cyl(.26,.06,0x2c2f36,0,.03,0,G,16);
 cyl(.21,.42,0xf4efe6,0,.27,0,G,16);cyl(.215,.05,0xb8c2cc,0,.08,0,G,16);cyl(.17,.04,0xb8c2cc,0,.5,0,G,16);
 KLID=cyl(.08,.05,0x2c2f36,0,.54,0,G,10);box(.06,.34,.1,0x2c2f36,-.25,.3,0,G);box(.18,.06,.1,0x2c2f36,-.17,.46,0,G);box(.18,.06,.1,0x2c2f36,-.17,.14,0,G);
 const sp=box(.16,.08,.1,0xf4efe6,.24,.42,0,G);sp.rotation.z=.6;
 KLED=box(.06,.04,.02,MB(0x3fa9ff),0,.08,.215,G,false);
 const win=box(.05,.22,.02,MB(0x9fd3ff),.0,.28,.212,G,false);
 for(let i=0;i<14;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(.09,8,6),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:0}));m.position.set(.3,.5,0);G.add(m);KST.push(m)}
 G.position.set(HX+2.0,.99,-3.4);G.rotation.y=-.5;G.visible=false})();
function kettleSet(boil,t,click=0){KETTLE.visible=true;const on=boil>0&&click<=0;KLED.material.color.set(on?0x3fa9ff:0x444444);
 KETTLE.children[1].position.x=boil>.6&&on?Math.sin(t*60)*.004*(boil-.6)*10:0;
 const burst=click>0?Math.max(0,1-click):0;
 KST.forEach((m,i)=>{const ph=((t*.55+i/KST.length)%1);const amt=C3(boil*1.2-.15,0,1)*(click>0?burst:1)+burst*.6;
  m.position.set(.3+ph*.25+Math.sin(t*3+i)*.05,.5+ph*1.3,Math.cos(t*2.3+i)*.06);const s=.4+ph*1.6*(1+burst);m.scale.set(s,s,s);m.material.opacity=C3(amt,0,1)*(1-ph)*.55});
 KLID.position.y=.54+(click>0&&click<.3?Math.sin(click/.3*PI)*.05:0)}
const _b3k=begin3d;begin3d=function(s,o){KETTLE.visible=false;return _b3k(s,o)};
// ---------- cast ----------
const GRANDAD=mkChar({shirt:0x5b7a5a,pants:0x6b5b4b,hair:0xd9d9d9,style:'side',glasses:1,skin:0x8d5a3b,shoes:0x5a3d24});addBeard(GRANDAD,0xeeeeee);
box(.04,.5,.02,0xd8c59a,-.1,1.25,.18,GRANDAD.body,false);box(.04,.5,.02,0xd8c59a,.1,1.25,.18,GRANDAD.body,false);// cardigan edges
[1.36,1.22,1.08].forEach(y=>box(.04,.04,.03,0xd4af37,.1,y,.19,GRANDAD.body,false));
const MIA=mkChar({shirt:0xe84393,pants:0x34495e,hair:0x1a1210,style:'pony',tiec:0xffd23f,skin:0x8d5a3b,shoes:0xffffff});
// ---------- 2D overlays ----------
function chip(text,y,a,bg='#ffffff',fg='#1b1b1f'){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font="900 44px 'Inter Display',Inter,'Noto Color Emoji'";const w=Math.min(740,X.measureText(text).width+76);X.shadowColor='rgba(0,0,0,.3)';X.shadowBlur=18;rr(540-w/2,y-40,w,80,40,bg,0);X.shadowColor='transparent';txt(text,540,y+2,44,fg,0,'900 ');X.restore()}
function stepStrip3(n,label,kettle,a=1){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=20;rr(170,300,740,96,48,'#ffffff',0);X.shadowColor='transparent';
 for(let i=1;i<=4;i++){const x=180+i*58,on=i<=n;circ(x,348,24,on?'#25d366':'#e5e7eb',0);txt(String(i),x,350,28,on?'#ffffff':'#9ca3af',0,'900 ')}
 txt(label,500,350,36,'#1b1b1f',0,'900 ','left');
 // kettle boil meter
 const kx=826,ky=348;X.strokeStyle='#e5e7eb';X.lineWidth=9;X.beginPath();X.arc(kx,ky,30,0,7);X.stroke();X.strokeStyle='#ff8a3d';X.beginPath();X.arc(kx,ky,30,-PI/2,-PI/2+2*PI*C(kettle));X.stroke();txt('☕',kx,ky+2,30,'#000',0,'400 ');X.restore()}
function tapAt(x,y,p){if(p<=0||p>=1)return;UI();X.save();X.globalAlpha=1-p;X.strokeStyle='rgba(37,211,102,.9)';X.lineWidth=8;X.beginPath();X.arc(x,y,24+p*70,0,7);X.stroke();X.globalAlpha=1;circ(x,y,22*(1-p*.5),'rgba(255,255,255,.75)',0);X.restore()}
// sitePhone3: our own mock of the sign-up flow (not a screenshot), labelled memopai.com. o:{x,y,s,tap:[x,y,p],type:0..1,sel,typed}
function sitePhone3(t,scr,o={}){UI();const cx=o.x||540,cy=o.y||905,s=o.s||1;X.save();X.translate(cx,cy);X.scale(s,s);X.translate(-250,-485);
 X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=50;rr(-14,-14,528,998,70,'#111317',0);X.shadowColor='transparent';rr(0,0,500,970,58,'#ffffff',0);
 X.save();X.beginPath();X.roundRect(0,0,500,970,58);X.clip();
 const G='#25d366',D='#1b1b1f',M='#6b7280';
 if(scr!='chat'){ // browser chrome
  X.fillStyle='#f3f4f6';X.fillRect(0,0,500,130);rr(30,62,440,52,26,'#ffffff',0);txt('🔒 memopai.com',250,89,26,D,0,'700 ');
 }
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
  B(200,'hi 👋',1,o.hi||0,140);
  if((o.vn||0)>0){X.save();X.globalAlpha=C(o.vn);rr(170,290,300,90,22,'#dcf8c6',0);circ(212,335,22,'#075e54',0);txt('▶',214,337,22,'#fff',0,'900 ');for(let i=0;i<14;i++){const h=8+Math.abs(Math.sin(i*1.7+(o.vnPlay?t*9:0)))*26;rr(246+i*13,335-h/2,7,h,3,'#5b7a5a',0)}txt('0:04',440,362,20,M,0,'700 ','right');X.restore()}
  if((o.rep||0)>0)B(410,'✅ Got it! Every Sat · 10:00 · Call Mia 📞',0,o.rep,400)}
 X.restore();
 // notch + home bar
 rr(190,14,120,30,15,'#111317',0);rr(180,948,140,8,4,'#d1d5db',0);
 X.restore();
 if(o.tap)tapAt(cx+(o.tap[0]-250)*s,cy+(o.tap[1]-485)*s,o.tap[2])}
function wrapT2(s,w,f){return wrapT(s,w,f)}
// background for the phone shots: the kitchen, kettle heating up, slow orbit, dimmed
function kitchenBg(t,r,boil,ang){begin3d('home');homeMood('gold',t);kettleSet(boil,t);
 P(GRANDAD,{t,x:HX+2.7,z:-2.2,ry:-.4,hold:'phone',aR:-1.35,zR:.15,face:'happy:smile',hx:.3});
 P(MIA,{t,x:HX+3.05,z:-1.6,s:.72,ry:-.6,face:'wide:o',hx:.2});
 const a=ang+r*.04;cam3(t,[HX+2.4+Math.sin(a)*4.2,1.9,-3.0+Math.cos(a)*4.2],[HX+2.4,1.3,-3.0],44,.3);
 UI();X.fillStyle='rgba(10,14,28,.58)';X.fillRect(0,0,1080,1920)}
const K0=T('s2'),K1=T('p1'); // kettle meter runs from step 1 to the click
const kb=(tt)=>C3(.08+.9*(tt-K0)/(K1-K0),0,1);

// A: HOOK. Mia runs into the kitchen pointing; Grandad holds his phone up like a trophy; the kettle just switched on
sh(0,(t,r)=>{begin3d('home');homeMood('gold',t);kettleSet(.12,t);const mv=eio(C(r/1.6));
 P(GRANDAD,{t,x:HX+2.7,z:-2.3,ry:-.3,hold:'phone',aR:-2.75,zR:.25,aL:-.3,face:'happy:grin',hop:Math.abs(Math.sin(r*5))*.04,hx:-.1});
 P(MIA,{t,x:lerp(HX+5.0,HX+3.1,mv),z:-1.5,s:.72,ry:mv<1?-PI/2:-.5,walk:mv<1?t:null,wsp:14,face:'wide:open',talk:r<2.6,aL:mv>=1?-1.6:null,hx:-.15});
 const k=eio(C(r/3.3));cam3(t,mix3([HX+1.4,1.8,5.0],[HX+2.3,1.75,2.6],k),mix3([HX+2.5,1.35,-2.2],[HX+2.6,1.5,-2.4],k),46,.5);
 chip('Grandad vs the kettle ☕',360,C((r-.3)/.3))});

// B: what it is. over-the-shoulder push to his phone; the phone flies to full screen
sh(T('s1'),(t,r)=>{const fly=eio(C((r-1.7)/.7));
 begin3d('home');homeMood('gold',t);kettleSet(.12,t);
 P(GRANDAD,{t,x:HX+2.7,z:-2.3,ry:-.3,hold:'phone',aR:-1.35,zR:.15,face:'happy:smile',hx:.35});P(MIA,{t,x:HX+3.05,z:-1.6,s:.72,ry:-.6,face:'happy:smile',hx:.3});
 const k=eio(C(r/2.6));cam3(t,mix3([HX+1.7,2.0,2.6],[HX+2.2,2.1,1.3],k),mix3([HX+2.5,1.5,-2.3],[HX+2.7,1.45,-2.4],k),44,.3);
 if(fly>0){UI();X.fillStyle=`rgba(10,14,28,${.58*fly})`;X.fillRect(0,0,1080,1920);sitePhone3(t,'home',{x:lerp(620,540,fly),y:lerp(1150,905,fly),s:lerp(.35,.92,fly)})}
 chip('Memopai = your reminder in WhatsApp 💬',360,C((r-.2)/.3)*(1-C((r-1.6)/.2)))});

// C: STEP 1 memopai.com -> Start now (tap)
sh(T('s2'),(t,r)=>{kitchenBg(t,r,kb(t),.2);const tp=C((r-1.9)/.5);
 sitePhone3(t,'home',{s:1.0+r*.006,press:tp>0&&tp<.6?1:0,tap:[250,880,tp]});stepStrip3(1,'memopai.com',kb(t),C(r/.25))});
// D: STEP 2 plans: Monthly / Yearly, Monthly tapped
sh(T('s3'),(t,r)=>{kitchenBg(t,r,kb(t),.5);const tp=C((r-.9)/.5);const sl=eo(C(r/.35));
 sitePhone3(t,'plans',{x:lerp(900,540,sl),s:1.0,sel:r>1.05?0:-1,tap:[250,410,tp]});stepStrip3(2,'Pick a plan',kb(t))});
// E: STEP 3 number typed -> Continue to payment -> Pay
sh(T('s4'),(t,r)=>{kitchenBg(t,r,kb(t),.8);const sw=r>1.3;const sl=eo(C((r-1.3)/.3));
 if(!sw)sitePhone3(t,'number',{s:1.0,type:C(r/.8),press:r>.95&&r<1.15?1:0,tap:[250,610,C((r-.9)/.45)]});
 else sitePhone3(t,'pay',{x:lerp(900,540,sl),s:1.0,press:r>1.95&&r<2.15?1:0,tap:[250,650,C((r-1.9)/.45)]});
 stepStrip3(3,sw?'Pay · cancel anytime':'Your number',kb(t))});
// F: STEP 4 You're all set -> Open WhatsApp -> chat 'hi 👋'
sh(T('s5'),(t,r)=>{kitchenBg(t,r,kb(t),1.1);const ch=r>1.25;
 if(!ch)sitePhone3(t,'done',{s:1.0,pop:C(r/.5),press:r>.95&&r<1.15?1:0,tap:[250,730,C((r-.9)/.45)]});
 else sitePhone3(t,'chat',{x:lerp(900,540,eo(C((r-1.25)/.3))),s:1.0,hi:C((r-1.8)/.25),vn:C((r-2.9)/.3)});
 stepStrip3(4,ch?'Say hi + tell it':"You're all set",kb(t))});
// G: Grandad records the voice note (3D close), the reply lands in the strip card
sh(T('s6'),(t,r)=>{begin3d('home');homeMood('gold',t);kettleSet(kb(t),t);
 P(GRANDAD,{t,x:HX+2.7,z:-2.3,ry:-.35,hold:'phone',aR:-2.05,zR:.35,face:r<2.4?'happy:smile':'happy:grin',talk:r<2.6,hx:.15});
 P(MIA,{t,x:HX+3.05,z:-1.7,s:.72,ry:-.7,face:'happy:smile',hx:-.25});
 const k=eio(C(r/3.0));cam3(t,mix3([HX+1.9,1.8,2.8],[HX+2.2,1.85,2.1],k),[HX+2.65,1.55,-2.3],44,.3);
 chip('🎤 Voice note',360,C(r/.25)*(1-C((r-2.3)/.2)));
 if(r>2.45){UI();X.save();const a=eo(C((r-2.45)/.3));X.globalAlpha=a;X.shadowColor='rgba(0,0,0,.3)';X.shadowBlur=20;rr(190,300,700,150,36,'#ffffff',0);X.shadowColor='transparent';avatar(262,375,42,4);
  txt('✅ Got it! Every Sat · 10:00',320,350,34,'#1b1b1f',0,'900 ','left');txt('Call Mia 📞',320,402,34,'#1b1b1f',0,'900 ','left');X.restore()}});
// H: PAYOFF. click! steam burst, Grandad pours tea, Mia hugs him; orbit
sh(T('p1'),(t,r)=>{begin3d('home');homeMood('gold',t);const cl=C((r-.15)/1.2);kettleSet(1,t,cl>0?cl+.001:0);
 P(GRANDAD,{t,x:HX+2.85,z:-2.4,ry:-.2,hold:'mug',aR:-1.1,zR:.1,face:'happy:grin',hx:-.05});
 const hg=eio(C((r-.9)/.8));P(MIA,{t,x:lerp(HX+3.8,HX+3.1,hg),z:-2.1,s:.72,ry:-.9,walk:hg>0&&hg<1?t:null,face:'happy:grin',aL:hg>0?-1.3:null,aR:hg>0?-1.3:null,zL:hg>0?.6:null,hx:-.3});
 const a=lerp(-.3,.2,eio(C(r/2.6)));cam3(t,[HX+2.5+Math.sin(a)*4.0,1.8,-2.6+Math.cos(a)*4.0],[HX+2.3,1.35,-2.8],46,.3);
 if(r>.15&&r<1.1){const[x,y]=proj(HX+2.0,1.9,-3.4);UI();X.save();X.globalAlpha=1-C((r-.7)/.4);txt('CLICK!',C(x,240,840),C(y,420,1200),70,'#ffd23f',12,'900 ');X.restore()}
 chip('☕ Kettle: done · Grandad: done ✅',360,C((r-1.0)/.3))});
// I: Saturday 10:00 on the sofa: the ping, Grandad calls Mia
sh(T('s7'),(t,r)=>{begin3d('home');homeMood('gold',t);HOMECLK.gold.visible=false;
 P(GRANDAD,{t,x:HX-2.5,z:-2.35,ry:0,hold:'phone',aR:r<1.3?-1.25:-2.25,zR:r<1.3?.15:.45,face:r<1.0?'sleepy:flat':'happy:grin',hx:r<1.3?.3:-.05,hz:r>1.3?-.12:0});sitPose(GRANDAD);GRANDAD.g.position.y=-.05;
 const k=eio(C(r/2.8));cam3(t,mix3([HX-1.7,1.75,3.4],[HX-2.2,1.65,2.1],k),[HX-2.5,1.25,-2.4],46,.3);
 notif(338,C(r/.25)*(1-C((r-1.6)/.25)),'Memopai · Sat 10:00','⏰ Call Mia 📞');
 if(r>1.5){const[x,y]=proj(HX-2.2,1.95,-2.2);UI();X.save();const q=C((r-1.5)/.3);X.globalAlpha=q;txt('Ring ring 📞',C(x+40,300,780),C(y-120,420,1100),56,'#ffffff',12,'900 ');X.restore()}});
sh(T('cta'),(t,r)=>{USE3D=false;endcard(t,r)});
// cover: Grandad, phone high, kettle steaming behind; Mia pointing
sh(1000,(t,r)=>{begin3d('home');homeMood('gold',t);kettleSet(.55,t);
 P(GRANDAD,{t,x:HX+2.7,z:-2.3,ry:-.3,hold:'phone',aR:-2.75,zR:.25,aL:-.3,face:'happy:grin',hx:-.1});
 P(MIA,{t,x:HX+3.05,z:-1.5,s:.72,ry:-.5,face:'wide:open',aL:-1.6,hx:-.15});
 cam3(t,[HX+2.3,1.75,2.7],[HX+2.6,1.5,-2.4],46,0)});
// ---- label-free stills for the grid post (t>=2000) ----
sh(2000,(t,r)=>{begin3d('home');homeMood('gold',t);kettleSet(.7,t);
 P(GRANDAD,{t,x:HX+2.7,z:-2.3,ry:-.3,hold:'phone',aR:-2.75,zR:.25,aL:-.3,face:'happy:grin',hx:-.1});
 P(MIA,{t,x:HX+3.05,z:-1.5,s:.72,ry:-.5,face:'wide:open',aL:-1.6,hx:-.15});cam3(t,[HX+2.2,1.7,3.1],[HX+2.5,1.45,-2.4],46,0)});
function bgOnly(t){begin3d('home');homeMood('gold',t);kettleSet(.5,t);P(GRANDAD,{t,x:HX+2.7,z:-2.2,ry:-.4,hold:'phone',aR:-1.35,zR:.15,face:'happy:smile',hx:.3});P(MIA,{t,x:HX+3.3,z:-1.7,s:.72,ry:-.6,face:'wide:o',hx:.2});cam3(t,[HX+2.4+Math.sin(.6)*4.2,1.9,-3.0+Math.cos(.6)*4.2],[HX+2.4,1.3,-3.0],44,0);UI();X.fillStyle='rgba(10,14,28,.45)';X.fillRect(0,0,1080,1920)}
sh(2001,(t,r)=>{bgOnly(t);sitePhone3(t,'home',{y:1090,s:.95})});
sh(2002,(t,r)=>{bgOnly(t);sitePhone3(t,'plans',{y:1090,s:.95,sel:0})});
sh(2003,(t,r)=>{bgOnly(t);sitePhone3(t,'pay',{y:1090,s:.95})});
sh(2004,(t,r)=>{begin3d('home');homeMood('gold',t);kettleSet(1,t);P(GRANDAD,{t,x:HX+2.7,z:-2.3,ry:-.35,hold:'phone',aR:-2.05,zR:.35,face:'happy:smile',hx:.15});P(MIA,{t,x:HX+3.05,z:-1.7,s:.72,ry:-.7,face:'happy:smile'});cam3(t,[HX+2.1,1.8,2.6],[HX+2.55,1.5,-2.3],44,0)});
sh(2005,(t,r)=>{begin3d('home');homeMood('gold',t);kettleSet(1,t,.2);P(GRANDAD,{t,x:HX+2.7,z:-2.4,ry:-.2,hold:'mug',aR:-1.1,zR:.1,face:'happy:grin',hx:-.05});P(MIA,{t,x:HX+3.1,z:-2.1,s:.72,ry:-.9,face:'happy:grin',aL:-1.3,aR:-1.3,zL:.6,hx:-.3});cam3(t,[HX+2.4,1.75,1.6],[HX+2.4,1.45,-2.6],46,0)});
