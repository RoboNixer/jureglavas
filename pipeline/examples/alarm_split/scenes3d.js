// 2026-12-02 14:00 HALF-HALF #6: PHONE ALARM vs MEMOPAI (first 3D LEFT/RIGHT split). Same dad, same week: the alarm just says 'Alarm', Memopai says why. Grandma's Friday 17:00 train.
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),HX=497.5,HZ=-2.55,PX=1100;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:84px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
function chip(text,y,a,bg='#1e2a44',fg='#fff',cx=540){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font="900 42px 'Inter Display',Inter,'Noto Color Emoji'";const w=Math.min(720,X.measureText(text).width+64);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=18;rr(cx-w/2,y-38,w,76,38,bg,0);X.shadowColor='transparent';txt(text,cx,y+2,42,fg,0,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capLow();HOMECLK.grey.visible=HOMECLK.gold.visible=false;SUITC.visible=false;const r=_b3t(s,o);if(s=='home')[HOMECLK.grey,HOMECLK.gold].forEach(c=>c.visible=false);return r};
// ---- 2D phone cards (kit v9) ----
// the plain phone ALARM: big time, label 'Alarm' (nothing else), Snooze / Stop; ring = shake
function alarmCard(cx,y,a,o={}){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);const sh=o.ring?Math.sin((o.t||0)*48)*6:0;X.translate(cx+sh,y);X.rotate(o.ring?Math.sin((o.t||0)*48)*.02:0);
 X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=26;rr(-175,-120,350,250,40,'#15161c',0);X.shadowColor='transparent';
 txt('⏰ Alarm',0,-78,30,'#9aa0ad',0,'700 ');txt('16:30',0,-12,92,'#ffffff',0,'800 ');
 rr(-150,52,140,58,29,'#f39c12',0);txt('Snooze',-80,82,28,'#111',0,'800 ');rr(10,52,140,58,29,o.tap?'#e74c3c':'#3a3d48',0);txt('Stop',80,82,28,'#fff',0,'800 ');X.restore()}
// setting the alarm on Monday: 16:30, Label 'Alarm' left as it is, Save tapped
function alarmSet(cx,y,a,p){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.translate(cx,y);X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=26;rr(-175,-150,350,320,40,'#15161c',0);X.shadowColor='transparent';
 txt('New alarm',0,-112,28,'#9aa0ad',0,'700 ');txt('16:30',0,-48,84,'#ffffff',0,'800 ');txt('Fri',0,6,28,'#9aa0ad',0,'700 ');
 rr(-150,32,300,54,16,'#262833',0);txt('Label',-130,60,28,'#ffffff',0,'700 ','left');txt('Alarm ›',130,60,28,'#8a8f9c',0,'600 ','right');
 const tp=C((p-.55)/.2);rr(-90,102,180,52,26,tp>0?'#ff9f1a':'#f39c12',0);txt('Save',0,129,28,'#111',0,'900 ');
 if(tp>0&&tp<1){X.globalAlpha=1-tp;X.strokeStyle='#fff';X.lineWidth=5;X.beginPath();X.arc(0,128,20+tp*60,0,7);X.stroke()}X.restore()}
// Memopai's WhatsApp notification, sized for one half (same text every time it appears)
function memoNote(cx,y,a){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.translate(cx,y+(1-eo(C(a)))*-30);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=24;rr(-175,-110,350,230,36,'#ffffff',0);X.shadowColor='transparent';
 avatar(-118,-52,34,4);txt('Memopai',-70,-66,30,'#111',0,'900 ','left');txt('WhatsApp · 16:30',-70,-30,22,'#6b7280',0,'600 ','left');
 txt("🚉 Grandma's",-150,24,34,'#111',0,'800 ','left');txt('train, 17:00',-150,70,34,'#111',0,'800 ','left');X.restore()}
// ---- character helpers ----
function dadSofa(t,o={}){sitOn(DAD2,Object.assign({t,x:HX,z:HZ,y:-.08,ry:0,face:'happy:smile'},o))}
function homeCam(t,r,d0,d1,dur,ly=1.5,sx=0,sz=0){const d=lerp(d0,d1,eio(C(r/dur)))*1.55;cam3(t,[HX+sx+.25,2.0,HZ+sz+d],[HX+sx,2.5,HZ+sz],46,.3)}
const LBL={ll:'Phone alarm 😩',lr:'Memopai 😌'};

// A: HOOK. Friday 16:30, both phones go off. LEFT: 'Wait... what was this alarm for?' RIGHT: Memopai says why, he springs up
function shotA(t,r,still){split3LRd(t,tt=>{begin3d('home');homeMood('gold',tt);
  dadSofa(tt,{hold:'phone',aR:-1.55,zR:.2,aL:-.4,face:'wide:flat',hx:still?-.12:-.12+Math.sin(tt*2)*.08});homeCam(tt,still?0:r,4.4,3.9,4,1.5)},
 tt=>{begin3d('home');homeMood('gold',tt);const up=still?0:C((r-1.3)/.4);
  if(up<=0)dadSofa(tt,{hold:'phone',aR:-1.55,zR:.2,face:'wide:open'});else P(DAD2,{t:tt,x:HX+up*.3,z:HZ+.3,ry:0,hop:Math.sin(up*PI)*.25,face:'happy:open',hold:'phone',aR:-1.4,aL:-2.6*up});
  homeCam(tt,still?0:r,4.4,3.9,4,1.5)},LBL);
 if(still)return;chip('FRI 16:30',440,1,'#1e2a44');alarmCard(320,700,1,{ring:1,t});memoNote(728,700,1)}
sh(0,(t,r)=>shotA(t,r,0));

// B: 'Same dad, same Friday. Left: a phone alarm. Right: Memopai.' camera pulls back; left stares at the TV, right runs off with the keys
sh(T('h1'),(t,r)=>{split3LRd(t,tt=>{begin3d('home');homeMood('gold',tt);dadSofa(tt,{face:'sleepy:flat',aR:-.6,aL:-.4,hold:r<1.2?'phone':'',hx:.3,hy:-.4});homeCam(tt,r,4.2,5.0,3.6,1.45)},
 tt=>{begin3d('home');homeMood('gold',tt);const k=eio(C(r/2.6));P(DAD2,{t:tt,x:HX+.3+k*2.4,z:HZ+.3+k*2.2,ry:lerp(0,1.0,k),walk:tt*1.3,wsp:12,face:'happy:grin',aL:-2.4,aR:-.6});
  homeCam(tt,r,4.2,5.0,3.6,1.45,k*2.4,k*2.2)},LBL);
 const[x,y]=[730,820];popTxt([x,y],'🔑 Keys!',(r-.6)/1.4,'#ffd23f',56)});

// C: 'On Monday, Grandma said: my train gets in Friday at five.' full screen, rainy Monday, phone call on the sofa; orbit in
sh(T('s1'),(t,r)=>{begin3d('home');homeMood('grey',t);dadSofa(t,{hold:'phone',aR:-2.75,zR:.35,face:r>1.6?'happy:smile':'happy:open',talk:r<1.6?t:0,hx:.15});
 const a=lerp(-.35,.25,eio(C(r/4)));cam3(t,[HX+Math.sin(a)*6.4,2.1,HZ+Math.cos(a)*6.4],[HX,1.85,HZ],46,.3);
 chip('MONDAY · 4 days earlier',440,C(r/.3),'#1e2a44');popTxt([540,690],'Train: Fri 17:00 🚉',(r-1.2)/2.6,'#ffffff',58)});

// D: 'Left Dad set an alarm. Right Dad texted Memopai, a reminder friend in WhatsApp.' LEFT: New alarm, label left as 'Alarm', Save. RIGHT: the message + ✅
sh(T('s2'),(t,r)=>{const dur=T('s3')-T('s2');
 split3LRd(t,tt=>{begin3d('home');homeMood('grey',tt);dadSofa(tt,{hold:'phone',aR:-1.55,zR:.2,face:'happy:smile',hx:-.1});homeCam(tt,r,3.8,3.4,dur,1.45)},
  tt=>{begin3d('home');homeMood('grey',tt);dadSofa(tt,{hold:'phone',aR:-1.55,zR:.2,face:r>2.6?'happy:grin':'happy:smile',hx:-.1});homeCam(tt,r,3.8,3.4,dur,1.45)},LBL);
 alarmSet(320,750,C(r/.3),C(r/2.6));
 UI();const rv=1.5;if(r>rv)waBubble(895,640,330,"Friday at 4:30, remind me: Grandma's train at 5 🚉",1,C((r-rv)/.3),'09:12');
 if(r>rv+1.6)waBubble(568,900,330,'✅ Got it! Fri 16:30 🚉',0,C((r-rv-1.6)/.3),'09:12');
 steps3(1,C((r-rv+.3)/.35),{y:400})});

// E: 'Friday, half past four. One phone just says Alarm. The other says why.' LEFT: rings, Stop, puzzled, back to the TV. RIGHT: Memopai, keys, out the door
sh(T('s3'),(t,r)=>{const stop=r>2.3;
 split3LRd(t,tt=>{begin3d('home');homeMood('gold',tt);dadSofa(tt,{hold:'phone',aR:stop?-1.0:-1.55,zR:.2,face:stop?'sad:flat':'wide:flat',hx:stop?.35:-.1,hy:stop?-.5*C((r-2.6)/.5):0});homeCam(tt,r,3.9,4.4,4,1.45)},
  tt=>{begin3d('home');homeMood('gold',tt);const k=eio(C((r-1.8)/2.2));if(k<=0)dadSofa(tt,{hold:'phone',aR:-1.55,zR:.2,face:'wide:open'});
   else P(DAD2,{t:tt,x:HX+k*2.6,z:HZ+.3+k*1.6,ry:lerp(0,1.3,k),walk:tt*1.3,wsp:12,face:'happy:grin',aL:-2.4,aR:-.5});homeCam(tt,r,3.9,4.4,4,1.45,k*2.6,k*1.6)},LBL);
 chip('FRI 16:30',440,1-C((r-1.0)/.3),'#1e2a44');alarmCard(320,700,1-C((r-2.5)/.3),{ring:!stop,t,tap:r>2.1});popTxt([320,640],'...for what? 🤷',(r-2.7)/1.6,'#ffffff',46);
 memoNote(728,700,C((r-.3)/.3)*(1-C((r-3.4)/.3)));steps3(2,C((r-1.0)/.35),{y:400})});

// F: 'Five o'clock. Left, Grandma waits alone. Right, she gets a hug.' platform, the train pulls in, doors open, Grandma steps out
function plat(tt,r,side){begin3d('plat',{bg:0xf5b08a});const AX=PX+2.5,tx=lerp(40,.3,eo(C(r/1.5)));trainAt(tx,C((r-1.45)/.35));
 const gz=lerp(-3.4,-.9,eio(C((r-1.6)/.8)));if(r>1.55){P(GMA,{t:tt,x:AX,z:gz,ry:side<0&&r>2.6?Math.sin(tt*1.6)*.9:0,walk:r<2.4?tt:null,face:side<0?(r>2.6?'sad:sad':'happy:smile'):(r>2.4?'happy:grin':'happy:smile'),aL:-.2});suitAt(AX+.55,gz+.1,0)}
 pig(0,AX-1.2,.14,1.0,{t:tt,ry:1.2,peck:1});pig(1,AX+1.6,.14,1.6,{t:tt,ry:-2,peck:1});
 if(side>0){const k=eio(C((r-1.2)/1.3)),hug=C((r-2.5)/.4);P(DAD2,{t:tt,x:AX+lerp(3.2,.75,k),z:-.6,ry:-PI/2,walk:hug<1?tt*1.3:null,wsp:12,face:'happy:grin',aL:hug>0?-1.4:-.3,aR:hug>0?-1.4:-.3});
  if(hug>0)P(GMA,{t:tt,x:AX,z:-.9,ry:PI/2*hug,face:'happy:grin',aL:-1.4*hug,aR:-1.4*hug})}
 const k=eio(C(r/3.6)),sx=side>0?.38*eio(C((r-1.8)/.9)):0;cam3(tt,[AX+.4+sx,lerp(2.2,1.6,k),lerp(6.5,5.4,k)],[AX+.1+sx,1.25,-1.4],46,.3)}
sh(T('s4'),(t,r)=>{split3LRd(t,tt=>plat(tt,r,-1),tt=>plat(tt,r,1),LBL);chip('FRI 17:00',440,C(r/.3)*(1-C((r-2.2)/.3)),'#1e2a44');
 steps3(3,C((r-2.4)/.35),{y:400,labels:['You text Memopai 💬','It pings on time ⏰','Grandma picked up ✅']});popTxt([300,1190],'Hello...? 👀',(r-2.8)/1.4,'#ffffff',46)});

// G: 'An alarm tells you when. Memopai tells you what.' the warm half slides over the grey one: they walk down the platform, the train leaves
sh(T('p1'),(t,r)=>{const dx=lerp(540,0,eio(C((r-.2)/.9)));
 split3LRd(t,tt=>{begin3d('plat',{bg:0xf5b08a});trainAt(.3-r*2);sitOn(GMA,{t:tt,x:PX-4,z:3.4,ry:PI,face:'sad:flat'});suitAt(PX-2.9,3.2,0);cam3(tt,[PX-3.7,1.9,-1.4],[PX-4,1.3,3.4],46,.3)},
  tt=>{begin3d('plat',{bg:0xf5b08a});trainAt(.3-eo(C(r/3))*30,0);const z=lerp(-.5,2.6,C(r/3.5));
   P(DAD2,{t:tt,x:PX+2.95,z,ry:0,walk:tt,face:'happy:grin',aR:-.3});P(GMA,{t:tt,x:PX+2.05,z,ry:0,walk:tt+.3,face:'happy:grin',aR:-.8,zR:-.4});suitAt(PX+3.5,z,0);
   cam3(tt,[PX+2.7,2.0,z+6.8],[PX+2.5,1.9,z],46,.3)},Object.assign({dx},LBL));
 chip('Grandma: picked up 😌',460,C((r-1.2)/.35),'#1faa59')});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: clean copy of A (both phones going off)
sh(1000,(t,r)=>shotA(t,1.2,1));
