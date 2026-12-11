const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0);const AR=1400,HO=500;
function C3(v,a,b){return Math.max(a,Math.min(b,v))}
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
function chip(text,y,a,bg='#ffffff',fg='#1b1b1f'){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);let fs=44;X.font="900 44px 'Inter Display',Inter,'Noto Color Emoji'";const mw=X.measureText(text).width;if(mw>640)fs=Math.floor(44*640/mw);X.font=`900 ${fs}px 'Inter Display',Inter,'Noto Color Emoji'`;const w=Math.min(740,X.measureText(text).width+76);X.shadowColor='rgba(0,0,0,.3)';X.shadowBlur=18;rr(540-w/2,y-40,w,80,40,bg,0);X.shadowColor='transparent';txt(text,540,y+2,fs,fg,0,'900 ');X.restore()}
function pill2(text,y,col,bg,p){if(p<=0)return;UI();X.save();X.translate(540,y);const k=eo(C(p));X.scale(k,k);let fs=48;X.font="900 "+fs+"px Inter,'Noto Color Emoji'";while(X.measureText(text).width>620&&fs>30){fs-=2;X.font="900 "+fs+"px Inter,'Noto Color Emoji'"}const w=Math.min(X.measureText(text).width+70,720);X.fillStyle=bg;X.beginPath();X.roundRect(-w/2,-42,w,84,42);X.fill();X.fillStyle=col;X.textAlign='center';X.textBaseline='middle';X.fillText(text,0,3);X.restore()}
const DARK='rgba(14,18,34,.88)';
function popTxt(xy,text,p,col='#ffffff',sz=60){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C3(x,260,820),C3(y,420,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
function dim(a){if(a<=0)return;UI();X.fillStyle=`rgba(10,14,28,${.6*a})`;X.fillRect(0,0,1080,1920)}
function wrapT(s,mw){const ws=s.split(' ');const out=[];let cur='';ws.forEach(w=>{const tt=cur?cur+' '+w:w;if(X.measureText(tt).width>mw&&cur){out.push(cur);cur=w}else cur=tt});out.push(cur);return out}
function bubbleR(text,y,a){if(a<=0)return;X.save();X.globalAlpha=C(a);X.font="800 48px Inter,'Noto Color Emoji'";const lines=wrapT(text,560);const h=lines.length*60+44,w=Math.min(620,Math.max(...lines.map(l=>X.measureText(l).width))+56);rr(870-w,y,w,h,30,'#d9fdd3',0);lines.forEach((l,i)=>txt(l,870-w+28,y+52+i*60,48,'#1b1b1f',0,'800 ','left'));X.restore();return h}
function bubbleL(text,y,a){if(a<=0)return;X.save();X.globalAlpha=C(a);X.font="800 48px Inter,'Noto Color Emoji'";const lines=wrapT(text,520);const h=lines.length*60+44,w=Math.min(580,Math.max(...lines.map(l=>X.measureText(l).width))+56);rr(285,y,w,h,30,'#ffffff',0);lines.forEach((l,i)=>txt(l,313,y+52+i*60,48,'#1b1b1f',0,'800 ','left'));avatar(240,y+h-36,34,4);X.restore();return h}
function chatCard3(a,msgs,o_h=760){if(a<=0)return;UI();X.save();const k=eo(C(a));X.globalAlpha=C(a*1.5);X.translate(0,(1-k)*80);
 X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=40;rr(160,520,760,o_h,44,'#efe7dd',0);X.shadowColor='transparent';rr(160,520,760,120,44,'#075e54',0);X.fillStyle='#075e54';X.fillRect(160,590,760,50);
 avatar(232,580,36,4);txt('Memopai',290,572,40,'#ffffff',0,'900 ','left');txt('online',290,612,28,'#cde8e2',0,'700 ','left');
 let y=680;msgs.forEach(m=>{if(m.a<=0)return;const h=(m.me?bubbleR:bubbleL)(m.t,y,m.a);y+=(h||0)+26});X.restore()}
// NEW: invite card that lands in the OTHER person's WhatsApp (who asked, when, what) + Accept tap
function inviteCard3(a,tap,o={}){if(a<=0)return;UI();X.save();X.globalAlpha=a;const y=560+(1-eo(a))*80;
 X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=34;rr(200,y,680,600,54,'#ffffff',0);X.shadowColor='transparent';rr(200,y,680,70,54,'#075e54',0);X.fillStyle='#075e54';X.fillRect(200,y+40,680,30);txt('WhatsApp · Ivan’s phone',540,y+48,28,'#ffffff',0,'800 ');
 avatar(540,y+150,52,4);txt('Memopai',540,y+245,40,'#128c7e',0,'900 ');txt(o.who||'Ana wants me to remind you:',540,y+300,32,'#333',0,'600 ');txt(o.when||'✈️ Fri · 15:00',540,y+358,40,'#111',0,'900 ');txt(o.what||'Pick up Gran at the airport',540,y+406,32,'#555',0,'700 ');
 const done=tap>.5,bx=540,by=y+510;rr(bx-200,by-46,400,92,46,done?'#e7f7ee':'#25d366',0);txt(done?'✓ Accepted':'Accept',bx,by+12,40,done?'#128c7e':'#ffffff',0,'900 ');
 if(tap>0&&tap<1){X.globalAlpha=a*(1-tap);X.strokeStyle='#25d366';X.lineWidth=8;X.beginPath();X.arc(bx+40,by,30+tap*90,0,7);X.stroke()}X.restore()}
function grade(mode='day',a=1){UI();X.save();const warm={day:'255,214,150',morning:'255,170,130',dusk:'255,140,110',night:'120,150,255'}[mode]||'255,214,150';
 X.globalCompositeOperation='soft-light';let g=X.createLinearGradient(0,0,1080,1920);g.addColorStop(0,`rgba(${warm},${.45*a})`);g.addColorStop(1,`rgba(40,60,120,${.35*a})`);X.fillStyle=g;X.fillRect(0,0,1080,1920);
 X.globalCompositeOperation='source-over';g=X.createRadialGradient(540,960,520,540,960,1250);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,`rgba(8,6,20,${.42*a})`);X.fillStyle=g;X.fillRect(0,0,1080,1920);X.restore()}
function hallA(t,o={}){begin3d('arr',{bg:0xbfdcf2});arrMood(t,o);belt(t,.55,o.skip!=null?o.skip:-1)}
function home(t){begin3d('home');homeMood('gold',t);HOMERAIN.visible=false;if(typeof JUNG!='undefined')JUNG.visible=false}
const S0=0.4; // gran's start arc position
function gS(t){return S0+t*.55}
// A: HOOK. crane down from high over the carousel onto Gran riding her suitcase, waving; lap counter flips 38 -> 40
function shotA(t,r,still){hallA(t);const s=gS(t);
 granRide(GRAN40,s,t,{p:{face:'happy:grin',aR:still?-2.6:-2.3+Math.sin(t*9)*.5,zR:.25,hy:.25}});
 const[gx,gz]=beltPos(s),k=still?1:eio(C(r/3.6));
 cam3(t,mix3([AR+gx*.5+.6,5.2,gz+7.6],[AR+gx+.9,2.3,gz+5.6],k),mix3([AR+gx*.6,.6,gz-.6],[AR+gx,1.15,gz],k),lerp(50,44,k),.3);grade('dusk',.18)}
sh(0,(t,r)=>{shotA(t,r,0);const n=Math.min(40,38+Math.floor(r/1.3));pill2('🧳 BAGGAGE 3 · LAP '+n,345,'#ffe14d',DARK,C(sp(r-.2,10,.5)))});
// B: low tracking shot along the belt: Gran yawns past a waiting stranger; then YOU on the sofa picks up the phone
sh(T('s1'),(t,r)=>{const sw=r>2.0;
 if(!sw){hallA(t);const s=gS(t);granRide(GRAN40,s,t,{p:{face:r>.9?'sleepy:o':'happy:smile',aL:r>.9?-2.4:-.2,zL:-.3}});const[gx,gz]=beltPos(s);
  cam3(t,[AR+gx-3.0,1.7,gz+5.2],[AR+gx,1.3,gz],44,.3);grade('dusk',.18);pill2('🧳 LAP 40 · STILL WAITING',345,'#ffe14d',DARK,1);return}
 home(t);const q=r-2.0;P(MUM40,{t,x:HO-2.5,y:.38,z:-2.55,ry:0,face:'happy:smile',hold:'phone',aR:lerp(-.3,-1.45,eo(C(q/.5))),zR:.15});sitPose(MUM40);
 cam3(t,[HO-2.2,1.9,lerp(3.4,2.4,eio(C(q/2.4)))],[HO-2.5,1.35,-2.6],44,.3);grade('day',.22);
 chip('Memopai = your reminder in WhatsApp 💬',380,C((q-.4)/.3))});
// C: the exact message + Memopai's reply
sh(T('s2'),(t,r)=>{home(t);P(MUM40,{t,x:HO-2.5,y:.38,z:-2.55,ry:0,face:'happy:smile',hold:'phone',aR:-1.45,zR:.15});sitPose(MUM40);
 cam3(t,[HO-2.3,1.8,2.2-r*.1],[HO-2.5,1.35,-2.6],44,.3);dim(C(r/.3));
 chatCard3(C(r/.35),[{me:1,t:'Remind Ivan Friday at 3 PM to pick up my mum at the airport ✈️',a:1},{t:'✅ Got it! I’ll remind Ivan · Fri 15:00',a:C((r-1.5)/.3)}],640)});
// D: the question: Dad in the kitchen with a mug, phone buzzing
function dadKitchen(t,r,o={}){home(t);P(IVAN,{t,x:HO+2.6,z:-2.35,ry:-.35+Math.sin(t*.8)*.1,face:o.face||'wide:o',hold:'phone',aR:-1.4,zR:.15,holdL:'mug',aL:-.9,hx:.12})}
sh(T('q1'),(t,r)=>{dadKitchen(t,r,{face:'sleepy:o'});const k=eio(C(r/1.8));cam3(t,mix3([HO+1.2,2.0,2.6],[HO+1.9,1.95,1.3],k),[HO+2.6,1.7,-2.4],44,.3);grade('day',.2);
 chip('Does Dad need Memopai too? 🤔',380,C((r-.1)/.25))});
// E: it lands in HIS WhatsApp: invite card -> Accept
sh(T('s3'),(t,r)=>{dadKitchen(t,r,{face:r>2.1?'happy:smile':'wide:o'});cam3(t,[HO+1.9,1.95,1.2-r*.08],[HO+2.6,1.7,-2.4],44,.3);
 inviteCard3(C((r-.15)/.35),C((r-2.0)/.5))});
// F: Friday 15:00: ping on the sofa, he jumps up -> arrivals: doors open, Gran walks out to Dad with his sign
sh(T('s4'),(t,r)=>{const sw=r>1.7;
 if(!sw){home(t);const up=r>.9;P(IVAN,{t,x:HO-2.5,y:up?lerp(.38,0,eo(C((r-.9)/.3))):.38,z:up?-2.2:-2.55,ry:0,face:up?'wide:grin':'sleepy:flat',hold:'phone',aR:-1.4,zR:.15,hop:up?Math.max(0,Math.sin((r-.9)*6))*.25:0});if(!up)sitPose(IVAN);
  cam3(t,[HO-2.3,1.9,2.8-r*.3],[HO-2.5,1.3,-2.5],44,.3);grade('day',.22);notif(338,C((r-.1)/.3),'Memopai ⏰ Fri · 15:00','Pick up Gran at the airport ✈️');return}
 const q=r-1.7;hallA(t,{door:C(q/.5),extras:1,skip:4});
 P(IVAN,{t,x:AR+2.5,z:-1.9,ry:.55,face:'happy:grin',aR:-.75,zR:.25,aL:-.75,zL:-.25});signAt(IVAN);
 const w=C((q-.3)/1.0);P(GRAN40,{t,x:AR+4.2-w*.6,z:lerp(-5.3,-3.6,eo(w)),ry:-.25,walk:w<1?t:null,face:'happy:grin',aL:-.5});GSTAND.visible=true;GSTAND.position.set(AR+4.6-w*.6,.02,lerp(-5.2,-3.5,eo(w)));GSTAND.rotation.set(-PI/2+.3,0,PI/2);
 const k=eio(C(q/1.4));cam3(t,mix3([AR+3.3,2.2,4.6],[AR+3.0,2.0,3.4],k),[AR+3.05,1.35,-2.8],46,.3);grade('dusk',.15);
 pill2('FRIDAY 15:00 · ON TIME ✅',345,'#7CFC9A',DARK,C(sp(q-.2,12,.5)))});
// G: hug in front of the carousel, orbit; empty belt behind; LAPS: 0 -> You, zero nagging
function shotG(t,r,still){hallA(t,{door:1,skip:4});
 P(IVAN,{t,x:AR+1.0,z:2.95,ry:PI/2+.2,face:'happy:closed',aL:-1.6,aR:-1.6,zL:.5,zR:-.5});P(GRAN40,{t,x:AR+1.62,z:3.05,ry:-PI/2+.2,face:'happy:grin',aL:-1.8,aR:-1.8,zL:.5,zR:-.5,hop:still?0:Math.abs(Math.sin(t*5))*.06});
 GSTAND.visible=true;GSTAND.position.set(AR+2.25,.02,3.5);GSTAND.rotation.set(-PI/2,0,.3);
 const a=still?.2:lerp(-.35,.35,eio(C(r/2.6)));cam3(t,[AR+1.3+Math.sin(a)*5.6,2.4,3.0+Math.cos(a)*5.6],[AR+1.3,1.45,2.9],46,.3);grade('dusk',.15)}
sh(T('p1'),(t,r)=>{shotG(t,r,0);if(r<1.3){const[x,y]=proj(AR+1.3,2.7,3.0);popTxt([x,y-40],'♥',C(r/1.2),'#ff4d6d',90)}
 if(r<1.3)pill2('🧳 LAPS TODAY: 0 ✅',345,'#7CFC9A',DARK,C(sp(r-.1,12,.5)));else chip('You: zero nagging 😌',380,C((r-1.3)/.25))});
sh(T('cta'),(t,r)=>{USE3D=false;endcard(t,r)});
// cover + label-free stills for the grid post
sh(1000,(t,r)=>{shotA(3.6,3.6,1);const[gx,gz]=beltPos(gS(3.6));cam3(3.6,[AR+gx+1.1,2.7,gz+6.6],[AR+gx+.1,2.35,gz],48,0);grade('dusk',.18);NOFX=0});
sh(2000,(t,r)=>{shotA(3.6,3.6,1)});
sh(2001,(t,r)=>{home(t);P(MUM40,{t,x:HO-2.5,y:.38,z:-2.55,ry:0,face:'happy:smile',hold:'phone',aR:-1.45,zR:.15});sitPose(MUM40);cam3(t,[HO-2.2,1.9,2.6],[HO-2.5,1.25,-2.6],44,0);grade('day',.22)});
sh(2002,(t,r)=>{dadKitchen(t,0,{face:'happy:smile'});cam3(t,[HO+1.6,1.95,1.6],[HO+2.6,1.6,-2.4],44,0);grade('day',.2)});
sh(2003,(t,r)=>{shotG(t,.6,1)});
