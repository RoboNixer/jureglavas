const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800,GBX=794.0,GBZ=-11.45;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1290);return _b3t(s,o)};
function fol(t,list){list.forEach(([c,x,z0,dir,s,sp])=>{const z=z0+dir*(sp||1)*t;P(c,{t,x,z,ry:dir>0?0:PI,walk:t,s:s||1,face:'happy:smile'})})}
function headTop(c){const v=new THREE.Vector3();c.hd.getWorldPosition(v);return[v.x,v.y+.76*c.g.scale.x,v.z]}
// WhatsApp chat panel (screen space)
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,540,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
const HO=500,SX=793.12,SZ=-20,PX=795.6,KX=HO+1.7,KZ=-1.0,TBX=HO+2.85;
const B0=E('b1')+.45,C0=T('c1')-.75;
// A: HOOK 08:05 sunny kitchen: Maya sips coffee, PING (notif), she grabs the PE bag without looking up, hands it to Leo as he walks past, keeps sipping
function shotA(t,r){begin3d('home');homeMood('gold',t);const ping=2.75,hand=C((r-3.5)/.5);
 P(MAYA,{t,x:KX,z:KZ,ry:r<3.2?.25:-.9,holdL:r<4.1&&r>3.2?'bag':(r<3.2||r>4.4?'mug':''),aL:r>3.2&&r<4.1?-1.3:(r<3.2||r>4.4?-1.25-Math.max(0,Math.sin(t*1.3))*.3:undefined),zL:r<3.2||r>4.4?-.25:undefined,face:'happy:smile',hx:r>ping&&r<3.3?.25:0});
 const lx=r<3.5?lerp(HO-2.2,KX-1.05,C((r-1.0)/2.5)):r<4.3?KX-1.05:lerp(KX-1.05,HO+5,C((r-4.3)/1.6));
 P(LEO,{t,x:lx,z:KZ+.35,ry:r>3.5&&r<4.3?PI/2:PI/2,s:.66,walk:(r<3.5||r>4.3)?t:null,holdL:r>3.9?'bag':'',face:r>3.9?'happy:grin':'sleepy:flat',talk:r>T('b1')&&r<E('b1')?t:0});
 const k=eio(C(r/5.5));cam3(t,mix3([KX-.6,1.9,KZ+7.0],[KX-.3,1.7,KZ+5.6],k),mix3([KX-.5,1.15,KZ],[KX-.3,1.25,KZ],k),44,.5);
 notif(338,C((r-ping)/.25)*(1-C((r-4.6)/.3)),'Memopai · 08:05','🎒 Leo\'s PE bag. Today!')}
sh(0,(t,r)=>shotA(t,r));
// B: 12:30 street, silent: she walks toward us eating an apple-less lunch stroll; PING; phone to ear without breaking stride; '📞 Hi Grandma!'
function shotB(t,r){begin3d('town');townLight(t,'day',-11);const ping=.55,up=C((r-1.2)/.35),z=lerp(-14,-8.6,C(r/3.6));
 P(MAYA,{t,x:PX,z,ry:0,walk:t,hold:up>0?'phone':'',aR:up>0?-2.75*up:undefined,zR:up>0?.2:undefined,face:up>0?'happy:open':'happy:smile',talk:up>.9?t:0});
 fol(r,[[T2,OX+4.4,-22,1,1,.9],[T4,OX+4.6,2,-1,1,.7],[BAKER,OX-3.6,-24,1,1,.6]]);
 cam3(t,[PX+2.0,1.7,z+5.6],[PX-.1,1.3,z],48,.35);
 notif(338,C((r-ping)/.25)*(1-C((r-2.6)/.3)),'Memopai · 12:30','📞 Call Grandma back');popTxt(proj(PX,2.5,z),'“Hi Grandma!” 📞',(r-1.6)/1.9,'#ffffff',50)}
sh(B0,(t,r)=>shotB(t,r));
// C: 17:30 golden light at the SHOP: she strolls past, PING, turns into the door... 2 min later walks out with flowers
function shotC(t,r){begin3d('town');townLight(t,'gold',SZ);const ping=.35,out=r>2.3;
 if(!out){const turn=C((r-1.1)/.3),z=lerp(SZ-3.2,SZ+.6,C(r/1.2)),x=lerp(PX,SX+.3,C((r-1.4)/.8));P(MAYA,{t,x,z,ry:turn>0?-PI/2:0,walk:t,face:'happy:smile'})}
 else{const z=lerp(SZ+.9,SZ+3.2,C((r-2.3)/1.6)),x=lerp(SX+.5,PX,C((r-2.3)/.6));P(MAYA,{t,x,z,ry:x<PX-.1?PI/2:0,walk:t,face:'happy:grin',aR:-1.1});pinTo(FLOWERS,MAYA,'R')}
 fol(r,[[T1,OX+4.4,-30,1,1,.8]]);
 const k=eio(C(r/3.4));cam3(t,mix3([PX+4.2,1.5,SZ+5.8],[PX+3.4,1.45,SZ+5.0],k),mix3([PX-1.2,1.6,SZ],[PX-.6,1.4,SZ+1.4],k),48,.35);
 notif(338,C((r-ping)/.25)*(1-C((r-2.2)/.3)),'Memopai · 17:30','💐 Flowers for Grandma\'s birthday');popTxt(proj(SX+.6,3.4,SZ+.9),'2 minutes later…',(r-2.3)/1.3,'#ffd23f',48)}
sh(C0,(t,r)=>shotC(t,r));
// D: 20:00 home: flowers in the middle of the table, Leo stares at her: 'how do you remember everything?' she just shrugs, smiles
sh(T('d1')-.3,(t,r)=>{begin3d('home');homeMood('gold',t);
 FLOWERS.visible=true;FLOWERS.position.set(TBX-.35,1.0,-.75);FLOWERS.scale.set(1.3,1.3,1.3);
 P(LEO,{t,x:TBX+.6,z:-1.45,ry:-.7,s:.66,face:'wide:o',talk:r<2.6?t:0,aR:-1.5,zR:-.2});
 P(MAYA,{t,x:TBX-.9,z:-.6,ry:.6,face:r>2.0?'happy:grin':'happy:smile',aL:r>2.0?-.9:undefined,aR:r>2.0?-.9:undefined,zL:r>2?-.6:undefined,zR:r>2?.6:undefined,hz:r>2?Math.sin(t*3)*.05:0});
 const k=eio(C(r/2.9));cam3(t,mix3([TBX+.3,2.0,4.6],[TBX+.1,1.8,3.8],k),mix3([TBX-.1,1.05,-1],[TBX-.2,1.1,-1],k),44,.4)});
// E: REVEAL 'Wait... what were those pings? That was Memopai.' rewind feel: push in to her phone face, three ghost notifs stack, then the mascot pops
sh(T('r1'),(t,r)=>{begin3d('home');homeMood('gold',t);
 P(MAYA,{t,x:TBX-.9,z:-.6,ry:.35,hold:'phone',aR:-1.55,zR:.2,face:'happy:smile',hx:.15});
 const k=eio(C(r/3.4));cam3(t,mix3([TBX-.3,1.8,3.4],[TBX-.6,1.8,2.3],k),[TBX-.85,1.45,-.6],42,.3);
 const rv=1.75;X.setTransform(1,0,0,1,0,0);
 [['08:05','🎒 Leo\'s PE bag. Today!'],['12:30','📞 Call Grandma back'],['17:30','💐 Flowers for Grandma\'s birthday']].forEach(([tm,b],i)=>{const p=C((r-.15-i*.35)/.25)*(1-C((r-rv)/.25));if(p>0){X.save();X.translate(0,i*170);notif(338,p,'Memopai · '+tm,b);X.restore()}});
 mascotPop((r-rv)/1.4,800)});
// F: 'Your reminder friend in WhatsApp. On Sunday, she texted it three things.' tall chat panel: 3 messages pop in, one ✅ reply
sh(T('r2'),(t,r)=>{begin3d('home');homeMood('gold',t);P(MAYA,{t,x:HO-2.2,z:-2.3,ry:.2,hold:'phone',aR:-1.5,face:'happy:smile'});cam3(t,[HO-2.0,1.8,3.0],[HO-2.2,1.3,-2.3],44,.3);
 chatPanel2(C(r/.3),520,720);const s0=1.5;
 ['Mon 8:05, remind me: Leo\'s PE bag 🎒','Mon 12:30: call Grandma back 📞','Mon 17:30: flowers for Grandma\'s birthday 💐'].forEach((m,i)=>{if(r>s0+i*.45)waBubble(890,740+i*125,600,m,1,C((r-s0-i*.45)/.25),'Sun')});
 if(r>s0+1.6)waBubble(190,1125,620,'✅ Got it! 3 reminders for Monday',0,C((r-s0-1.6)/.25),'Sun');
 steps3(1,C(r/.3),{labels:['She texts Memopai once 💬','It pings on time ⏰','She just does it ✅']})});
// G: 'Then it pinged her at the right time. She just did them.' replay: the three ping moments flash by again (REPLAY tag), steps 2 -> 3
sh(T('r3'),(t,r)=>{const L=(T('cta')-T('r3'))/3,i=Math.min(2,Math.floor(r/L)),q=r-i*L;
 if(i==0)shotA(t,3.0+q*.9);else if(i==1)shotB(t,1.1+q*.9);else shotC(t,2.6+q*.9);
 X.setTransform(1,0,0,1,0,0);X.save();X.globalAlpha=.9;rr(170,1180,190,58,29,'#e74c3c',0);txt('● REPLAY',265,1220,30,'#ffffff',0,'900 ');X.restore();
 steps3(i==0?2:3,1,{labels:['She texts Memopai once 💬','It pings on time ⏰','She just does it ✅'],y:600})});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: clean frame of A at the ping (notif on screen)
sh(1000,(t,r)=>{shotA(t,2.0);cam3(t,[KX-.5,1.5,KZ+6.6],[KX-.3,2.35,KZ],44,0)});
