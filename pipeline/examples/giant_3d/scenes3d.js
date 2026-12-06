const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1450);return _b3t(s,o)};
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,540,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
// voice-note bubble (screen space): play icon + waveform + 0:05, then the transcript under it
function voiceBubble(y,p,t){if(p<=0)return;UI();X.save();X.globalAlpha=C(p*2);const x0=245,w=650;rr(x0,y,w,205,30,'#dcf8c6',0);
 X.fillStyle='#34b7f1';X.beginPath();X.arc(x0+56,y+52,30,0,7);X.fill();X.fillStyle='#fff';X.beginPath();X.moveTo(x0+46,y+36);X.lineTo(x0+70,y+52);X.lineTo(x0+46,y+68);X.fill();
 for(let i=0;i<24;i++){const h=8+Math.abs(Math.sin(i*1.9))*30;X.fillStyle=i/24<p*1.3?'#128c7e':'#9fb8a8';X.fillRect(x0+104+i*15,y+52-h/2,8,h)}
 txt('0:05 🎤',x0+w-60,y+52,24,'#556',0,'700 ');txt('"Thursday at 4, remind me:',x0+28,y+122,38,'#333',0,'italic 600 ','left');txt("bake Ivo's cookies for the fair!\"",x0+28,y+166,38,'#333',0,'italic 600 ','left');X.restore()}
// 2026-12-06 20:00 'IN THIS TOWN' #13: forget something = a GIANT one floats over your head until you do it. Gran forgot Ivo's fair cookies every year -> voice note, days ahead.
const LBL=['Gran talks to Memopai 🎤','Thu 16:00: ping! ⏰','Cookies baked ✅'];
function base(t,fz,m){begin3d('town');townLight(t,m||'dusk',fz)}
function finish3(t,o={},m='dusk'){townLife(t,Object.assign({snow:1,birds:1,smoke:1},o));townFX(t,m);grade(m,m=='dusk'?.4:.42)}
const GX=OX+5.8,GZ=2.4;
// hide the lamp post + parked red car in front of Gran's gate (they blocked every gate shot)
TOWN.children.forEach(ch=>{const p=ch.position;if((Math.abs(p.x-5.2)<.01&&Math.abs(p.z-5)<.01)||(Math.abs(p.x-2.2)<.01&&Math.abs(p.z-2)<.01))ch.visible=false});
// walkers with giant forgotten things: [char, giant, x, z0, dir, popTime, opts]
const WK=[[T1,'milk',OX-3.9,2,-1,.35,{h:1.9,base:7}],[T3,'bin',OX+3.9,-4,1,.75,{h:2.1,base:2.2,tilt:.1}],[T4,'gift',OX-3.9,7.5,-1,1.15,{h:2.1,base:1}]];
function walkers(t,r,mode){WK.forEach(([c,g,x,z0,dir,ft,o],i)=>{const z=z0+dir*((1.0*t)%9);P(c,{t,x,z,ry:dir>0?0:PI,walk:t,face:mode=='clear'?'happy:grin':'sad:o',hx:-.25});
 let p=mode=='pop'?(r-ft)/.8:1;if(mode=='clear'){const ct=.5+i*.6;p=r<ct?1:0;const hv=new THREE.Vector3();c.hd.getWorldPosition(hv);ghostPuff(i,hv.x,hv.y+2,hv.z,(r-ct)/.7)}
 giantOver(GIANT[g],c,t,p,Object.assign({ph:i,s:mode=='pop'?2.0-C((r-3.2)/1)*1.0:1},o))})}
function granHome(t,o={}){P(GRAN13,Object.assign({t,x:GX,z:GZ,ry:-PI/2,face:'sad:o',hx:-.3},o))}
function ivo(t,o={}){P(IVO,Object.assign({t,x:GX-1.1,z:GZ-1.1,s:.72,ry:-.6,face:'wide:open'},o))}
function cookieOver(t,p,o={}){giantOver(GIANT.cookie,GRAN13,t,p,Object.assign({h:1.9,base:1.15,tilt:.45,spin:.4},o))}
// A: OPENER. top-down drone over the snowy dusk town: giant milk / bin / present pop up over walkers; lands on Gran + Ivo at her gate, giant cookie over Gran
function shotA(t,r,still){base(t,0);walkers(t,r,still?'all':'pop');granHome(t,{face:'sad:o'});ivo(t,{aR:-2.6,zR:-.3,face:'wide:o'});cookieOver(t,still?1:(r-1.6)/.8);
 if(still)return;
 droneOpen(t,r,{dur:4.3,h:30,end:[OX-1.8,2.4,GZ+2.6],look:[GX-.5,2.7,GZ-.6]});finish3(t,{cars:1});
 townTitle(C((r-.15)/3.6),{l1:'IN THIS TOWN...',l2:'forget something = a GIANT one 🍪',y:560})}
sh(0,(t,r)=>shotA(t,r,0));
// B: kid line. low dolly in, Ivo hops + points up; Gran looks up at the giant cookie
sh(T('h0'),(t,r)=>{base(t,0);const k=eio(C(r/4.2));
 ivo(t,{aR:-2.8,zR:-.4,face:r<3.4?'wide:open':'sad:o',talk:r<3.6?t:0,hop:r<3.2?Math.abs(Math.sin(t*6))*.05:0});
 granHome(t,{ry:-PI/2+Math.sin(t*1.5)*.15,face:r>2.2?'sad:flat':'wide:o',hx:-.45,aR:-.4,aL:-.4});cookieOver(t,1);
 cam3(t,mix3([OX-1.8,2.4,GZ+2.6],[OX-1.1,2.2,GZ+2.2],k),mix3([GX-.5,2.7,GZ-.6],[GX-.5,2.8,GZ-.5],k),52,.3);finish3(t,{cars:0});
 const v=new THREE.Vector3();GIANT.cookie.getWorldPosition(v);popTxt(proj(v.x,v.y+1.4,v.z),"GRAN'S 🍪",(r-.8)/2.8,'#ffd23f',52)});
// C: three fair days: tracking along the left pavement, Gran + Ivo walk with an EMPTY plate, the giant cookie pops each year
sh(T('s1'),(t,r)=>{base(t,-8);const L=(T('s2')-T('s1'))/3,i=Math.min(2,Math.floor(r/L)),q=r-i*L;const z=-2-q*1.3;
 P(GRAN13,{t,x:OX-3.6,z,ry:PI,walk:t,face:q>L*.45?'wide:o':'happy:smile',hx:q>L*.5?-.4:0});P(IVO,{t,x:OX-4.4,z:z-.3,s:.72,ry:PI,walk:t*1.2,face:q>L*.45?'sad:flat':'happy:grin',aR:-1.4});
 giantOver(GIANT.cookie,GRAN13,t,(q-L*.45)/.6,{h:1.9,base:1.0,tilt:.45});
 cam3(t,[OX-.6+Math.sin(r*.4)*.6,2.3,z-6.2+i*.4],[OX-3.8,2.4,z],50,.3);finish3(t,{cars:0});
 popTxt([540,620],'FAIR DAY · NO COOKIES 🍪',(q-L*.05)/(L*.9),'#ffd23f',50)});
// D: Monday: Gran at her door, phone to her mouth, voice note -> chat panel
sh(T('s2'),(t,r)=>{base(t,GZ);granHome(t,{ry:-1.9,hold:'phone',aR:-2.2,zR:.25,face:r<1.8?'happy:o':'happy:smile',talk:r<1.6?t:0});
 cam3(t,mix3([OX+.6,2.0,GZ+1.6],[OX+1.8,1.85,GZ+1.0],eio(C(r/3.4))),[GX,1.8,GZ],46,.3);finish3(t,{cars:0});
 if(r>.35){chatPanel(C((r-.35)/.3));voiceBubble(720,C((r-.55)/1.2),t);if(r>2.0)waBubble(210,960,620,"✅ Got it! Thu 10 Dec · 16:00 🍪",0,C((r-2.0)/.3),'10:02')}
 steps3(1,C((r-.35)/.35),{labels:LBL})});
// E: Thursday 16:00, Gran gossiping with the neighbour on the pavement -> ping -> she hurries home
sh(T('s3'),(t,r)=>{base(t,0);const k=eio(C(r/3.2)),go=C((r-1.9)/1.2);
 P(GRAN13,{t,x:OX+3.8,z:-.4+go*2.2,ry:r>1.9?0:PI,walk:r>1.9?t*1.5:null,wsp:12,hold:r<1.9?'phone':null,aR:r>.9&&r<1.9?-1.6:-.3,face:r>.95?'wide:open':'happy:grin',talk:r<.9?t:0});
 P(NEIGH,{t,x:OX+4.9,z:-1.9,ry:0,face:'happy:grin',talk:r<.9||r>2?t:0,aR:-1.2+Math.sin(t*5)*.3});
 cam3(t,mix3([OX+1.8,1.9,-6.0],[OX+2.1,1.8,-5.2],k),[OX+4.0,1.5,-.8+go*1.5],50,.3);finish3(t,{cars:0});
 notif(338,C((r-.9)/.25)*(1-C((r-2.6)/.25)),'Memopai · Thu 16:00',"🍪 Bake Ivo's cookies for the fair!");
 steps3(2,C((r-.95)/.3),{y:560,labels:LBL})});
// F: Friday: Gran comes out of her door with a golden tray, Ivo grabs one and hops; crane up to the empty sky above her
sh(T('s4'),(t,r)=>{base(t,GZ,'day');const xx=GX-C(r/1.6)*.9;
 P(GRAN13,{t,x:xx,z:GZ-.1,ry:-PI/2,walk:r<1.6?t:null,aL:-1.3,aR:-1.3,face:'happy:grin'});trayAt(GRAN13,t);
 ivo(t,{x:GX-1.9,z:GZ-1.2,ry:-.2,face:'happy:grin',aR:r>1.6?-1.9:-.3,hop:r>1.8?Math.abs(Math.sin(t*7))*.08:0});
 const k=eio(C(r/3.4));cam3(t,mix3([OX-.8,1.9,GZ+1.6],[OX-1.6,2.5,GZ+2.4],k),mix3([GX-1.0,1.5,GZ-.5],[GX-1.0,2.4,GZ-.5],k),50,.3);finish3(t,{cars:0,snow:0},'day');
 steps3(3,C((r-.2)/.3)*(1-C((r-2.2)/.3)),{y:600,labels:LBL});popTxt([540,700],'GOLDEN ✅',(r-2.2)/1.4,'#ffffff',58)});
// G: drone pull-up: the giants over the townsfolk poof away one by one
sh(T('s5'),(t,r)=>{base(t,-6);walkers(t,r,'clear');granHome(t,{face:'happy:grin',hx:0});ivo(t,{face:'happy:grin',ry:-PI/2});
 const k=eio(C(r/2.9));cam3(t,mix3([OX+6,3.4,4],[OX+3,21,3],k),mix3([OX,1.2,-5],[OX,0,-6],k),58,.2);finish3(t,{cars:1});
 popTxt([540,640],"THE SKY'S CLEAR ✨",(r-1.5)/1.5,'#ffd23f',54)});
// H: callback: push in on the bakery: one giant croissant still floats over its roof... the baker waves: it's his new sign
sh(T('p1'),(t,r)=>{base(t,-13);const k=eio(C(r/3.4));croisAt(OX-9.2,6.6,-13,t,1.35);
 P(BAKER,{t,x:OX-5.5,z:-12.6,ry:PI/2,aR:-2.6+Math.sin(t*6)*.3,face:'happy:grin'});
 P(GRAN13,{t,x:OX-3.9,z:-9.5-r*.5,ry:PI,walk:t,face:'happy:smile'});P(IVO,{t,x:OX-4.6,z:-9.8-r*.5,s:.72,ry:PI,walk:t*1.2,face:'happy:grin'});
 cam3(t,mix3([OX+1.6,1.6,-5.6],[OX+.6,2.0,-7.4],k),mix3([OX-6.4,3.4,-12.6],[OX-6.8,4.0,-13],k),52,.25);finish3(t,{cars:0});
 popTxt([540,620],'JUST A SIGN 🥐',(r-1.9)/1.5,'#ffffff',54)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: three-quarter high view: Gran + giant cookie at her gate, walkers with giant milk/bin/present behind
sh(1000,(t,r)=>{shotA(2.0,3.4,1);townLife(2.0,{snow:1,birds:1,cars:0});cam3(2.0,[OX-2.2,3.3,GZ+3.4],[GX-.4,3.25,GZ-.4],54,0);CAM.up.set(0,1,0);townFX(2.0,'dusk');grade('dusk',.38)});
