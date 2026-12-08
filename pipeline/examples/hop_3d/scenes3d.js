const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1450);return _b3t(s,o)};
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,560,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
// voice-note bubble (WhatsApp style): play button, waveform that fills as it plays, mic dot, 0:04
function waVoice(edge,y,w,p,play,t){if(p<=0)return;UI();X.save();X.globalAlpha=C(p*1.6);const sc=lerp(.7,1,eo(C(p)));X.translate(edge,y);X.scale(sc,sc);X.translate(-edge,-y);
 const bx=edge-w;rr(bx,y,w,110,26,'#d9fdd3',4);X.fillStyle='#128c7e';X.beginPath();X.moveTo(bx+40,y+34);X.lineTo(bx+40,y+76);X.lineTo(bx+74,y+55);X.closePath();X.fill();
 for(let i=0;i<28;i++){const h=10+Math.abs(Math.sin(i*1.7)+Math.sin(i*.6))*16,xx=bx+100+i*12;X.fillStyle=i/28<play?'#128c7e':'#9bb7ad';X.fillRect(xx,y+55-h/2,6,h)}
 X.fillStyle='#34b7f1';X.beginPath();X.arc(bx+100+play*330,y+55,9,0,7);X.fill();txt('0:04',bx+w-60,y+92,24,'#5a6b65',0,'600 ');txt('🎙️',bx+w-50,y+42,34,'#111',0,'');X.restore()}
// 2026-12-08 12:00 'IN THIS TOWN' #16: forget something = you can't stop HOPPING until you do it. Mum forgets Grandma's cake -> voice note to Memopai.
const LBL=['Mum sends a voice note 🎙️','Sat 10:00: ping! ⏰','Cake in hand ✅'];
function base(t,fz){begin3d('town');townLight(t,'day',fz)}
function finish3(t,o={}){townLife(t,Object.assign({snow:0,birds:1,smoke:1},o));townFX(t,'day');grade('day',.4)}
TOWN.children.forEach(ch=>{const p=ch.position;if((Math.abs(p.x-5.2)<.01&&Math.abs(p.z-5)<.01)||(Math.abs(p.x-2.2)<.01&&Math.abs(p.z-2)<.01))ch.visible=false});
const GX=OX-4.6,GZ=1.0,MX=OX-1.2;
// hopping townsfolk: [char, x, z0, dir, phase]; land = 0..1 lands them one by one
const WK=[[T1,OX+4.2,-14,1,0],[T3,OX+4.4,-2,-1,.3],[T4,OX-4.2,-6,-1,.6]];
function walkers(t,land){WK.forEach(([c,x,z0,dir,ph],i)=>{const k=land?C((land-i*.22)/.25):0;const z=z0+dir*((.8*(t-k*0))%9)*(1-k*.0);
 hopP(c,{t,x,z,ry:dir>0?0:PI,face:k>.5?'happy:grin':'wide:o',hx:-.15,hop3:{f:2.1,h:.6,ph,k}});if(k>0&&k<1)land3(c,k)})}
function mumHop(t,o={}){hopP(MUM16,Object.assign({t,x:MX,z:GZ,ry:0,face:'wide:open',hop3:{f:2.3,h:.7}},o))}
// A: OPENER top-down drone over the sunny town: everyone hops; lands behind Dad + Roko watching Mum hop down the road
function shotA(t,r,still){base(t,0);walkers(t);const z=lerp(-7,GZ+.6,C(r/6));mumHop(t,{z});
 P(ROKO,{t,x:OX+1.2,z:GZ+3.2,s:.72,ry:-1.9,face:'wide:open',aR:-2.4});P(DAD16,{t,x:OX+.4,z:GZ+4.3,ry:-1.9,face:'wide:o'});
 if(still)return;
 droneOpen(t,r,{dur:4.5,h:30,end:[OX+6.2,2.8,GZ+3.4],look:[MX+.4,1.1,GZ+.6]});finish3(t,{cars:0});
 townTitle(C((r-.15)/3.8),{l1:'IN THIS TOWN...',l2:'forget = you hop 🐇',y:560})}
sh(0,(t,r)=>shotA(t,r,0));
// B: kid line. low dolly past Roko + Dad; Mum hops past right in front of them; chip LAST YEAR
sh(T('h0'),(t,r)=>{base(t,1);const k=eio(C(r/4.2));walkers(t);mumHop(t,{z:lerp(GZ-2.5,GZ+2.2,C(r/4.4)),x:MX+.6});
 P(ROKO,{t,x:OX+1.2,z:GZ+3.2,s:.72,ry:-1.5,face:r<3.4?'wide:open':'sad:o',talk:r<3.6?t:0,aR:-1.7,zR:.4,hop:r<3.2?Math.abs(Math.sin(t*6))*.05:0});
 P(DAD16,{t,x:OX+.3,z:GZ+4.4,ry:-1.6+Math.sin(t*1.2)*.1,face:r>2.2?'sad:flat':'wide:o',aR:r>2.0?-2.9:-.3,zR:r>2.0?-.5:.06});
 cam3(t,mix3([OX+5.0,1.6,GZ+5.4],[OX+4.2,1.5,GZ+5.0],k),[OX-.1,1.1,GZ+1.5],56,.3);finish3(t,{cars:0});
 popTxt([540,640],"LAST YEAR 🎂",(r-.3)/3.6,'#ffd23f',58)});
// C: ORDERED / FORGOT / HOPPED 3 DAYS: tracking backwards ahead of Mum hopping along the pavement, more tired each third
sh(T('s1'),(t,r)=>{base(t,-8);const L=(T('s2')-T('s1'))/3,i=Math.min(2,Math.floor(r/L)),q=r-i*L;const z=-4-r*.9;
 if(i==0)P(MUM16,{t,x:OX-4.2,z,ry:PI,walk:t,wsp:7,hold:'phone',aR:-1.4,face:'happy:smile'});
 else mumHop(t,{x:OX-4.2,z,ry:PI,face:i==1?'wide:open':'sleepy:flat',hop3:{f:i==1?2.4:1.6,h:i==1?.7:.4}});
 cam3(t,[OX-2.8+Math.sin(r*.5)*.4,2.6,z-6.5],[OX-4.0,1.0,z+1.4],52,.3);finish3(t,{cars:0});
 popTxt([540,620],["GRANDMA'S CAKE 🎂",'FORGOT ❌','HOPPED 3 DAYS 🐇'][i],(q-L*.05)/(L*.9),i==1?'#ff6b6b':'#ffd23f',58)});
// D: this year, Mum at her gate with shopping in one hand, holds the phone to her mouth: voice note -> transcript -> Memopai's reply
sh(T('s2'),(t,r)=>{base(t,GZ);P(MUM16,{t,x:GX,z:GZ,ry:.5,hold:'phone',aR:r<2.6?-2.4:-1.4,holdL:'bag',face:r<2.6?'happy:open':'happy:smile',talk:r>.6&&r<2.6?t:0});
 P(ROKO,{t,x:GX+1.0,z:GZ+1.4,s:.72,ry:-.4,face:'happy:o',hop:Math.abs(Math.sin(t*4))*.03});
 cam3(t,mix3([GX+1.6,1.8,GZ+4.8],[GX+1.1,1.75,GZ+3.8],eio(C(r/3))),[GX+.2,1.5,GZ],46,.3);finish3(t,{cars:0});
 if(r>.5){chatPanel(C((r-.5)/.3));waVoice(870,710,520,C((r-.7)/.35),C((r-1.0)/2.2),t);
  if(r>2.0)waBubble(870,840,620,'“Saturday at 10, remind me: Grandma\'s cake 🎂”',1,C((r-2.0)/.4),'Tue 19:02');
  if(r>3.6)waBubble(210,980,640,'✅ Got it! Sat 12 Dec · 10:00 🎂',0,C((r-3.6)/.35),'19:02')}
 steps3(1,C((r-.5)/.35),{labels:LBL})});
// E: Saturday 10:00 ping: Mum reads it, grins, turns and WALKS off (feet on the ground)
sh(T('s3'),(t,r)=>{base(t,-2);const go=C((r-1.7)/1.2);
 P(MUM16,{t,x:GX+.4+go*.5,z:GZ-go*1.6,ry:lerp(.6,PI*.85,eio(C((r-1.6)/.5))),hold:r<1.7?'phone':null,aR:r<1.7?-1.5:null,walk:go>0?t:null,wsp:7,face:r>.9?'happy:grin':'wide:o'});
 cam3(t,mix3([GX+3.8,2.2,GZ+5.4],[GX+3.3,2.0,GZ+4.5],eio(C(r/2.8))),[GX+.4,1.3,GZ-.6],50,.3);finish3(t,{cars:0});
 notif(338,C((r-.3)/.25)*(1-C((r-1.75)/.2)),'Memopai · Sat 10:00','🎂 Pick up Grandma\'s cake!');
 steps3(2,C((r-1.95)/.3),{labels:LBL})});
// F: bakery door (corner shop at z=-20): the baker hands over the cake box, Mum walks to Grandma waiting on the pavement, Grandma claps
sh(T('s4'),(t,r)=>{base(t,-19);const sx=OX-6.3,dz=-19.1;
 P(BAKR16,{t,x:sx,z:dz,ry:PI/2,face:'happy:grin',aR:r<1.0?-1.4:-.2,aL:r<1.0?-1.4:-.2});
 const w=C((r-1.1)/2.0);P(MUM16,{t,x:lerp(sx+.95,sx+1.25,eio(w)),z:lerp(dz,dz+2.0,eio(w)),ry:r<1.1?-PI/2:lerp(-PI/2,1.0,C((r-1.1)/.6)),walk:w>0&&w<1?t:null,wsp:7,aL:-1.3,aR:-1.3,face:'happy:grin'});
 if(r>.5)cakeBox(MUM16,{});else{CAKEBOX.visible=true;CAKEBOX.position.set(sx+.5,.95,dz);CAKEBOX.rotation.set(0,PI/2,0);CAKEBOX.scale.setScalar(1)}
 P(GRAN16,{t,x:sx+2.6,z:dz+2.5,ry:-1.95,face:r>2.4?'happy:open':'wide:o',aL:r>2.4?-1.6+Math.abs(Math.sin(t*9))*.4:-.1,aR:r>2.4?-1.6+Math.abs(Math.sin(t*9))*.4:-.1,zL:r>2.4?.6:-.06,zR:r>2.4?-.6:.06,hop:r>2.6?Math.abs(Math.sin(t*5))*.06:0});
 const k=eio(C(r/3.4));cam3(t,mix3([sx+4.9,3.9,dz+6.6],[sx+4.3,3.5,dz+5.9],k),[sx+1.7,.9,dz+1.6],56,.3);finish3(t,{cars:0});
 popTxt([540,1200],'FEET ON THE GROUND 👟',(r-.6)/1.8,'#ffd23f',54);steps3(3,C((r-2.4)/.3),{labels:LBL})});
// G: drone pull-up over the street: the hoppers land one by one (THUD)
sh(T('s5'),(t,r)=>{base(t,-4);walkers(t,r/2.4);
 const k=eio(C(r/3.4));cam3(t,mix3([OX+5,3.0,6],[OX+2.6,9,4],k),mix3([OX,1.0,-4],[OX,0,-5],k),58,.2);finish3(t,{cars:1});
 ['THUD','THUD','THUD'].forEach((s,i)=>popTxt([380+i*160,560+i*70],s,(r/2.4-i*.22-.18)/.3,'#ffffff',60))});
// H: callback: Coach Marko in a red tracksuit hops past happily, whistle in mouth; the neighbours freeze and stare
sh(T('p1'),(t,r)=>{base(t,-2);const z=-4.2+r*.9;
 hopP(COACH,{t,x:OX+4.2,z,ry:0,face:'happy:grin',hop3:{f:2.6,h:.65}});
 P(T1,{t,x:OX+5.5,z:-4.6,ry:-PI*.75+r*.15,face:'wide:o',hx:-.1});P(T3,{t,x:OX+2.9,z:-5.2,ry:-PI*.7,face:'wide:o'});
 P(ROKO,{t,x:OX+2.4,z:-3.6,s:.72,ry:.3,face:r>2.4?'happy:grin':'wide:o',hop:r>2.4?Math.abs(Math.sin(t*8))*.06:0,aR:r>2.4?-2.6:-.3});
 const k=eio(C(r/3.6));cam3(t,mix3([OX+1.6,2.3,z+5.6],[OX+2.0,2.1,z+4.6],k),[OX+3.9,1.0,z-.2],54,.25);finish3(t,{cars:0});
 popTxt([540,620],"HE JUST LOVES CARDIO 🏃",(r-2.0)/1.7,'#ffffff',54)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: high three-quarter over the street mid-hop, Mum in the air, hoppers behind
sh(1000,(t,r)=>{shotA(3.1,3.5,1);townLife(3.1,{snow:0,birds:1,cars:0});cam3(3.1,[OX+2.6,3.0,1.6],[MX,2.6,-2.0],62,0);CAM.up.set(0,1,0);townFX(3.1,'day');grade('day',.36)});
