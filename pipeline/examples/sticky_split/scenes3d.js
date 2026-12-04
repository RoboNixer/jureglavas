// 2026-12-04 14:00 HALF-HALF #8: STICKY NOTES vs MEMOPAI (3D LEFT/RIGHT split). Same mum, same week: left writes the dentist on a sticky note
// and it drowns under 80 others (it was on her back all along); right texts Memopai, the 15:30 ping, Mia comes home with a brave sticker.
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),HX=497.5,HZ=-2.55,KX=504.55,KZ=-2.0;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:84px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.8)/.2);txt(text,0,0,sz,col,12,'900 ');X.restore()}
function chip(text,y,a,bg='#1e2a44',fg='#fff',cx=540){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font="900 42px 'Inter Display',Inter,'Noto Color Emoji'";const w=Math.min(720,X.measureText(text).width+64);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=18;rr(cx-w/2,y-38,w,76,38,bg,0);X.shadowColor='transparent';txt(text,cx,y+2,42,fg,0,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capLow();HOMECLK.grey.visible=HOMECLK.gold.visible=false;SUITC.visible=false;const r=_b3t(s,o);if(s=='home')[HOMECLK.grey,HOMECLK.gold].forEach(c=>c.visible=false);return r};
// Memopai's WhatsApp notification sized for one half
function memoNote(cx,y,a){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.translate(cx,y+(1-eo(C(a)))*-30);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=24;rr(-175,-110,350,230,36,'#ffffff',0);X.shadowColor='transparent';
 avatar(-118,-52,34,4);txt('Memopai',-70,-66,30,'#111',0,'900 ','left');txt('WhatsApp · 15:30',-70,-30,22,'#6b7280',0,'600 ','left');
 txt("🦷 Mia's dentist",-150,24,32,'#111',0,'800 ','left');txt('at 16:00',-150,70,32,'#111',0,'800 ','left');X.restore()}
// a big handwritten sticky note card (2D) sized for one half
function stickyCard(cx,y,a,p){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.translate(cx,y);X.rotate(-.05);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=20;rr(-150,-130,300,260,8,'#ffe066',0);X.shadowColor='transparent';
 X.fillStyle='rgba(0,0,0,.07)';X.fillRect(-150,-130,300,40);const w=C(p);X.beginPath();X.rect(-150,-90,300*w,220);X.clip();
 txt('DENTIST',0,-20,52,'#1d2b5a',0,"900 ");txt('THU 4PM',0,52,52,'#1d2b5a',0,"900 ");X.restore()}
function kitCam(t,r,d0,d1,dur,sx=0,ly=1.85){const d=lerp(d0,d1,eio(C(r/dur)))*1.28;cam3(t,[KX+sx+.3,2.35,KZ+d],[KX+sx,ly+.1,KZ],46,.3)}
function phoneEar(c,o){P(c,Object.assign({hold:'phone',aR:-2.75,zR:.35},o))}
const LBL={ll:'Sticky notes 😩',lr:'Memopai 😌',grey:0};

// A: HOOK. THU 17:00. LEFT: yellow-plastered kitchen, mum on the phone in shock, Mia pointing. RIGHT: clean kitchen, Mia hops with her brave sticker
function shotA(t,r,still){const R=still?1.2:r;split3LRd(t,tt=>{begin3d('home');homeMood('grey',tt);notesOn(1,tt);
  phoneEar(MUM8,{t:tt,x:KX,z:KZ,ry:-.15,face:'wide:open',hx:-.08,hy:Math.sin(tt*2)*.12});P(MIA8,{t:tt,x:KX-.32,z:KZ+.95,ry:.35,s:.72,face:'wide:shout',talk:still?0:tt,aR:-1.6});kitCam(tt,R,6.6,5.9,4)},
 tt=>{begin3d('home');homeMood('gold',tt);const hp=Math.abs(Math.sin(tt*5))*.22;
  P(MUM8,{t:tt,x:KX+.15,z:KZ,ry:-.3,face:'happy:grin',aL:-.5,aR:-.4});P(MIA8,{t:tt,x:KX-.5,z:KZ+.45,ry:.35,s:.72,hop:hp,face:'happy:grin',aL:-2.7,aR:-.3});kitCam(tt,R,6.6,5.9,4)},LBL);
 if(still)return;chip('THU 17:00',440,1,'#1e2a44');popTxt([300,620],'📞 Dentist',(r-.3)/2.4,'#ffffff',52);popTxt([760,640],'⭐ BRAVE!',(r-.6)/2.6,'#ffd23f',58)}
sh(0,(t,r)=>shotA(t,r,0));

// B: 'Same mum, same Thursday...' both cameras crane back; LEFT she scans the note wall (walks along the counter), RIGHT high five
sh(T('h1'),(t,r)=>{const dur=T('s1')-T('h1');split3LRd(t,tt=>{begin3d('home');homeMood('grey',tt);notesOn(1,tt);const k=Math.sin(r*1.6)*.6;
  P(MUM8,{t:tt,x:KX-.25+k*.35,z:KZ+.15,ry:PI*.82+Math.sin(tt*2.4)*.35,walk:tt*.8,face:'wide:flat',aL:-1.2,aR:-.3,hy:Math.sin(tt*3)*.4});kitCam(tt,r,5.0,6.4,dur,0,1.9)},
 tt=>{begin3d('home');homeMood('gold',tt);const hf=C((r-1.2)/.4);P(MUM8,{t:tt,x:KX+.25,z:KZ,ry:-.6,face:'happy:grin',aR:-2.9*hf,aL:-.3});
  P(MIA8,{t:tt,x:KX-.45,z:KZ+.4,ry:.7,s:.72,hop:hf>0&&hf<1?.2:0,face:'happy:grin',aL:-2.9*hf});kitCam(tt,r,5.0,6.4,dur,0,1.9)},LBL);
 popTxt([300,1180],'Where is it?! 👀',(r-.9)/2,'#ffffff',44)});

// C: 'On Monday, the dentist said: Thursday, four o'clock.' full screen, rainy Monday, phone call on the sofa, camera orbits in
sh(T('s1'),(t,r)=>{begin3d('home');homeMood('grey',t);sitOn(MUM8,{t,x:HX,z:HZ,y:-.08,hold:'phone',aR:-2.75,zR:.35,face:r>1.6?'happy:smile':'happy:open',talk:r<1.6?t:0,hx:.15});
 const a=lerp(-.4,.25,eio(C(r/4)));cam3(t,[HX+Math.sin(a)*6.4,2.1,HZ+Math.cos(a)*6.4],[HX,1.85,HZ],46,.3);
 chip('MONDAY · 3 days earlier',440,C(r/.3),'#1e2a44');popTxt([540,690],'Dentist: Thu 16:00 🦷',(r-1.0)/2.8,'#ffffff',56)});

// D: 'Left Mum wrote a sticky note. Right Mum texted Memopai...' LEFT: the note is written (2D card) then flies onto the fridge among the others. RIGHT: the WhatsApp message + ✅
sh(T('s2'),(t,r)=>{const dur=T('s3')-T('s2');
 split3LRd(t,tt=>{begin3d('home');homeMood('grey',tt);notesOn(1,tt);const fl=C((r-2.2)/.9);
  P(MUM8,{t:tt,x:KX-.15,z:KZ+.1,ry:fl>0?.9:0,face:'happy:smile',aR:fl>0?-1.6:-1.0,aL:-.6});
  if(fl>0){const e=eio(fl);fnoteAt(lerp(KX+.1,505.2,e),lerp(1.6,1.5,e)+Math.sin(e*PI)*.4,lerp(KZ+.4,-2.86,e),0,lerp(0,.25,e)+Math.sin(e*PI*3)*.3)}
  kitCam(tt,r,5.6,5.0,dur,.25)},
  tt=>{begin3d('home');homeMood('grey',tt);P(MUM8,{t:tt,x:KX,z:KZ+.1,ry:0,hold:'phone',aR:-1.55,zR:.2,face:r>2.6?'happy:grin':'happy:smile',hx:.15});kitCam(tt,r,5.6,5.0,dur)},LBL);
 stickyCard(300,720,C(r/.3)*(1-C((r-2.1)/.25)),C((r-.3)/1.4));
 UI();const rv=1.0;if(r>rv)waBubble(955,600,380,"Thursday at 3:30, remind me: Mia's dentist at 4 🦷",1,C((r-rv)/.3),'09:12');
 if(r>rv+1.7)waBubble(560,880,330,'✅ Got it! Thu 15:30 🦷',0,C((r-rv-1.7)/.3),'09:12');
 steps3(1,C((r-rv+.3)/.35),{y:400})});

// E: 'Thursday, half three...' LEFT: she walks past the note wall, the dentist note slides off the fridge and lands on her back. RIGHT: ping, keys, out the door with Mia
sh(T('s3'),(t,r)=>{const dur=T('s4')-T('s3');
 split3LRd(t,tt=>{begin3d('home');homeMood('gold',tt);notesOn(1,tt);const k=eio(C(r/dur));const mx=lerp(KX-.3,KX+.7,k);
  P(MUM8,{t:tt,x:mx,z:KZ-.35,ry:PI/2,walk:tt*.9,face:'sleepy:flat',hold:'mug',aR:-.2});const fp=C((r-1.6)/1.4);
  if(fp<1)fnoteAt(505.2+Math.sin(fp*9)*.15*fp,lerp(1.5,1.35,fp),lerp(-2.86,KZ-.5,fp),fp*.8,.25+fp*2.2);backNote(MUM8,fp>=1);
  kitCam(tt,r,5.2,5.6,dur,k*1.0-.3)},
  tt=>{begin3d('home');homeMood('gold',tt);const k=eio(C((r-1.6)/2.6));P(MUM8,{t:tt,x:KX-k*2.2,z:KZ+k*1.6,ry:lerp(0,-1.2,k),walk:k>0?tt*1.3:null,wsp:12,face:k>0?'happy:grin':'wide:open',hold:k>0?'':'phone',aR:k>0?-.4:-1.55,zR:.2,aL:k>0?-2.3:-.3});
   P(MIA8,{t:tt,x:KX-.7-k*2.2,z:KZ+.5+k*1.6,ry:lerp(.4,-1.2,k),s:.72,walk:k>0?tt*1.5:null,wsp:13,face:'happy:grin'});kitCam(tt,r,5.6,6.2,dur,-k*1.4)},LBL);
 chip('THU 15:30',440,1-C((r-1.0)/.3),'#1e2a44');popTxt([300,640],'80 notes 🤯',(r-.6)/2.2,'#ffffff',50);
 memoNote(740,680,C((r-.4)/.3)*(1-C((r-3.4)/.3)));steps3(2,C((r-1.1)/.35),{y:400})});

// F: 'Five o'clock...' LEFT: the dentist calls (you missed it), she slumps. RIGHT: Mia bursts in showing her sticker, mum laughing
sh(T('s4'),(t,r)=>{const dur=T('p1')-T('s4');
 split3LRd(t,tt=>{begin3d('home');homeMood('grey',tt);notesOn(1,tt);phoneEar(MUM8,{t:tt,x:KX,z:KZ,ry:-.1,face:r>1.4?'sad:sad':'wide:open',hx:r>1.4?.3:0});backNote(MUM8,1);kitCam(tt,r,6.2,5.2,dur)},
  tt=>{begin3d('home');homeMood('gold',tt);const k=eio(C(r/1.4));P(MIA8,{t:tt,x:lerp(KX+2.4,KX-.5,k),z:KZ+.5,ry:lerp(-1.3,.3,k),s:.72,walk:k<1?tt*1.5:null,wsp:13,hop:k>=1?Math.abs(Math.sin(tt*5))*.2:0,face:'happy:grin',aL:k>=1?-2.8:-.3});
   P(MUM8,{t:tt,x:KX+.25,z:KZ,ry:-.4,face:'happy:grin',aL:-.6,aR:-.6});kitCam(tt,r,6.2,5.2,dur)},LBL);
 chip('THU 17:00',440,C(r/.3)*(1-C((r-2.2)/.3)),'#1e2a44');popTxt([300,640],'"You missed it." 📞',(r-.9)/2.4,'#ffffff',42);popTxt([760,640],'⭐ BRAVE!',(r-1.3)/2.4,'#ffd23f',60);
 steps3(3,C((r-2.4)/.35),{y:400,labels:['You text Memopai 💬','It pings on time ⏰','Mia went ✅']})});

// G: 'And that note? It was on your back the whole time.' LEFT: she turns, the camera pushes in on the note on her back; then the warm half slides over: mum + Mia on the sofa
sh(T('p1'),(t,r)=>{const dx=lerp(540,0,eio(C((r-1.9)/.9)));
 split3LRd(t,tt=>{begin3d('home');homeMood('grey',tt);notesOn(1,tt);const tr=eio(C(r/.8));P(MUM8,{t:tt,x:KX,z:KZ,ry:-.1+tr*(PI+.1),face:'sad:flat',aL:-.2,aR:-.2});backNote(MUM8,1);
   const d=lerp(5.4,2.4,eio(C((r-.5)/1.3)));cam3(tt,[KX+.15,1.75,KZ+d],[KX,1.4,KZ],46,.3)},
  tt=>{begin3d('home');homeMood('gold',tt);sitOn(MUM8,{t:tt,x:HX-.5,z:HZ,y:-.08,face:'happy:grin',aL:-.5,aR:-1.2});sitOn(MIA8,{t:tt,x:HX+.45,z:HZ,y:-.02,s:.72,face:'happy:grin',aL:-2.6*Math.abs(Math.sin(tt*2)),aR:-.4});
   const a=lerp(.3,-.1,eio(C(r/3)));cam3(tt,[HX+Math.sin(a)*5.8,2.0,HZ+Math.cos(a)*5.8],[HX,1.55,HZ],46,.3)},Object.assign({dx},LBL));
 chip('Dentist: done 😌',460,C((r-2.4)/.35),'#1faa59')});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: clean copy of A
sh(1000,(t,r)=>shotA(t,1.2,1));
