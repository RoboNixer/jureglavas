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
// shop front: x=793.12 faces +x, door z -19.1; left pavement centre x=795.8
const SX=793.12,SZ=-20,PX=795.6;
// 2026-12-03 20:00 'IN THIS TOWN' #7: when you forget something, you turn UPSIDE DOWN for an hour. Baka forgets bin night; she texts Memopai in CROATIAN.
SHOP3.visible=false;
const HZ=-20,HX=794.6; // Baka's front path (left house), pavement x≈795.6
function trans(text,y,a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.font="600 30px Inter,'Noto Color Emoji'";const w=Math.min(700,X.measureText(text).width+60);rr(540-w/2,y-34,w,62,31,'rgba(255,255,255,.92)',0);txt(text,540,y+10,30,'#3b2a55',0,'700 ');X.restore()}
// A: HOOK. dusk: Baka hand-walks upside down past her two bins (still by the house), Toma on the pavement points; low dolly arc
function shotA(t,r,still){begin3d('town');townLight(t,'dusk',HZ);const k=still?0:eio(C(r/4.6));
 binAt(0,HX-.9,HZ-1.2,0,0);binAt(1,HX-.9,HZ-.3,0,0);
 flip(BAKA,{t,x:PX+.3,z:HZ+lerp(.4,-.4,still?0:C(r/4.6)),ry:1.25,hw:still?null:t,face:'wide:open'});
 P(TOMA,{t,x:PX+1.4,z:HZ+2.4,ry:1.05,s:.72,aR:-2.9,zR:.15,aL:-.4,hx:.1,face:'wide:open',talk:still?0:(r<4.6?t:0),hop:still?0:(r<4.2?Math.abs(Math.sin(t*6))*.04:0)});
 fol(r,[[T2,OX+4.3,-30,1,1,.8],[T4,OX-4.3,-8,-1,1,.6]]);
 cam3(t,mix3([PX+8.6,1.1,HZ+7.0],[PX+7.2,1.0,HZ+5.4],k),mix3([PX+.6,.95,HZ+.5],[PX+.5,1.0,HZ+.3],k),46,still?0:.35)}
sh(0,(t,r)=>shotA(t,r,0));
// B: 'In this town, when you forget something, you turn upside down. For an hour.' crane down the dusk main street: forgetters hand-walk, others stroll
sh(T('h1'),(t,r)=>{begin3d('town');townLight(t,'dusk',-8);
 flip(T1,{t,x:OX-4.0,z:-3+r*.3,ry:0,hw:t,ph:1,face:'wide:o'});flip(NEIGH,{t,x:OX+3.8,z:-6,ry:-.8,ph:2,face:'sad:o'});
 flip(T3,{t,x:OX+4.2,z:1.5,ry:-PI/2,ph:3,face:'sleepy:flat',calm:1});flip(BAKER,{t,x:OX-3.6,z:-12-r*.3,ry:PI,hw:t,ph:4,face:'wide:open'});
 fol(r,[[T2,OX+4.6,-14,1,1,.9],[T4,OX-4.6,6,-1,1,.8],[HUSB,OX-3.6,-20,1,1,.7],[BARB,OX+4.4,8,-1,1,.9]]);
 const k=eio(C(r/3.4));cam3(t,mix3([OX+1.5,13,12],[OX-.6,2.0,5.2],k),mix3([OX,0,-8],[OX-1.2,1.4,-4],k),48,.35);
 popTxt(proj(OX-4,3.3,-3+r*.3),'FORGOT 🔑',(r-1.7)/1.5,'#ffffff',48)});
// C: 'Baka forgets bin night every week. Week one, week two, week three... flip.' 3 loops: she strolls past the bins, FLIP; orbiting camera
sh(T('s1'),(t,r)=>{begin3d('town');townLight(t,'dusk',HZ);const L=(T('s2')-T('s1'))/3.1,i=Math.min(2,Math.floor(r/L)),q=r-i*L;
 binAt(0,HX-.9,HZ-1.2,0,0);binAt(1,HX-.9,HZ-.3,0,0);
 const z=lerp(HZ+3.2,HZ-.6,C(q/(L*.7))),k=C((q-L*.5)/(L*.3));
 flip(BAKA,{t,x:PX,z,ry:k>.05?1.2:PI,walk:k<.05?t:null,k:eio(k),ph:i,face:k>.05?'wide:open':'happy:smile'});
 const a=lerp(.75,1.25,eio(C(r/4.4))),R=7.6;cam3(t,[PX+Math.cos(a)*R,1.4,z+Math.sin(a)*R],[PX-.3,1.05,z],48,.3);
 popTxt(proj(PX-.9,2.2,HZ-.7),['WEEK 1 🗑️❌','WEEK 2 🗑️❌','WEEK 3 🗑️❌'][i],(q-L*.25)/(L*.7),'#ffd23f',58)});
// D: 'So she texted Memopai... in Croatian.' Baka on her bench, phone up; WhatsApp: her Croatian message + translation chip -> ✅
sh(T('s2'),(t,r)=>{begin3d('town');townLight(t,'dusk',GBZ);
 sitOn(BAKA,{t,x:GBX+.02,z:GBZ,ry:PI/2,hold:'phone',aR:-1.7,zR:.2,face:r>2.6?'happy:smile':'sleepy:smile',hx:.08});
 P(TOMA,{t,x:GBX+.9,z:GBZ+1.1,ry:-.6+PI/2,s:.72,face:'happy:grin',aL:-.3});
 fol(r,[[T2,OX+4.6,-30,1,1,.8]]);
 cam3(t,mix3([GBX+4.4,1.6,GBZ+3.8],[GBX+3.4,1.4,GBZ+2.8],eio(C(r/4.8))),[GBX+.2,1.0,GBZ],44,.3);
 if(r>.5){chatPanel(C((r-.5)/.3));if(r>.8)waBubble(870,720,620,'Podsjeti me svaki četvrtak u 20:00 da iznesem kante za smeće 🗑️',1,C((r-.8)/.3),'18:40');
  trans('🇬🇧 “Remind me every Thursday at 8 pm to take the bins out”',1135,C((r-1.6)/.3));
  if(r>3.0)waBubble(210,900,620,'✅ Svaki četvrtak · 20:00 🗑️',0,C((r-3.0)/.3),'18:40')}
 steps3(1,C((r-.5)/.35),{labels:['She texts Memopai 💬','It pings on time ⏰','Done ✅']})});
// E: 'Memopai understood. Thursday, eight o'clock: ping.' Thursday 20:00, Baka knitting on the bench, ping, she looks at the bins
sh(T('s3'),(t,r)=>{begin3d('town');townLight(t,'dusk',GBZ);const up=C((r-1.4)/.3);
 sitOn(BAKA,{t,x:GBX+.02,z:GBZ,ry:PI/2,hold:up>0?'phone':'',aR:up>0?-1.6:-.9+Math.sin(t*9)*.08,aL:-.9-Math.sin(t*9)*.08,zL:.25,zR:-.25,face:up>0?'wide:open':'sleepy:smile',hop:up>0&&up<1?.05:0});
 const k=eio(C(r/3));cam3(t,mix3([GBX+5.6,1.9,GBZ-3.4],[GBX+4.4,1.6,GBZ-2.4],k),[GBX+.2,1.55,GBZ],46,.3);
 notif(338,C((r-1.3)/.25),'Memopai · Thursday 20:00','🗑️ Kante za smeće! (the bins)');
 steps3(2,C(r/.3),{y:620,labels:['She texts Memopai 💬','Thu 20:00: ping ⏰','Done ✅']})});
// F: 'She rolled the bins out, and stayed the right way up.' tracking shot: Baka wheels the green bin to the kerb, Toma brings the blue one, high five
sh(T('s4'),(t,r)=>{begin3d('town');townLight(t,'dusk',HZ);const m=eio(C(r/1.8)),hf=C((r-1.9)/.3);
 const bx=lerp(HX-.6,PX+1.7,m);binAt(0,bx+.55,HZ+.2,PI/2,0,-.25*(1-hf));binAt(1,lerp(HX-.6,PX+1.7,eio(C((r-.3)/1.8)))+.45,HZ+1.4,PI/2,0,-.22*(1-hf));
 P(BAKA,{t,x:bx,z:HZ+.2,ry:PI/2,walk:m<1?t:null,aR:-1.2,aL:hf>0?-2.6:-1.2,face:'happy:grin'});
 P(TOMA,{t,x:lerp(HX-.6,PX+1.7,eio(C((r-.3)/1.8))),z:HZ+1.4,ry:PI/2,s:.72,walk:r<2.1?t*1.3:null,aR:hf>0?-2.6:-1.2,aL:-1.2,face:'happy:grin',hop:hf>0?Math.abs(Math.sin(t*8))*.06:0});
 cam3(t,mix3([PX+6.4,1.3,HZ+6.8],[PX+7.2,1.6,HZ+4.6],eio(C(r/2.4))),[bx+.4,1.45,HZ+.7],46,.3);
 steps3(3,C(r/.3),{labels:['She texts Memopai 💬','It pings on time ⏰','Bins out ✅']});popTxt([540,640],'RIGHT WAY UP ✅',(r-.4)/1.8,'#ffd23f',50)});
// G: 'Now the whole street texts Memopai. Nobody flips.' town square: upside-down people flip back onto their feet one by one, MEMOPAI banner rises
sh(T('s5'),(t,r)=>{begin3d('town');townLight(t,'dusk',-42);bannerOn(t,C((r-.3)/1.4));
 const F=[[HUSB,-3.2,-38.5],[COWK,3.0,-38.8],[T1,-1.5,-37.2],[T3,1.6,-37.0],[NEIGH,-4.4,-40.3],[T4,4.3,-40.4],[T2,-.4,-36.5]];
 F.forEach(([c,x,z],i)=>{const g=C((r-.4-i*.24)/.45);flip(c,{t,x:OX+x,z,ry:(x>0?-.35:.35),k:1-eio(g),ph:i,face:g>=1?'happy:grin':'wide:o',hop:g>=1?Math.abs(Math.sin(t*6+i))*.06:0,aL:g>=1?-2.6:undefined,aR:g>=1&&i%2?-2.6:undefined})});
 const k=eio(C(r/3));cam3(t,mix3([OX,2.4,-30.5],[OX,4.5,-28.4],k),mix3([OX,2.4,-39],[OX,3.2,-46],k),50,.4);
 popTxt(proj(OX-1.5,3.0,-37.2),'FEET DOWN 👣',(r-1.2)/.9,'#ffd23f',58)});
// H: 'Well... except the yoga class. They do it on purpose.' lawn by the square: a calm upside-down yoga class on mats, teacher upright, push in
sh(T('p1'),(t,r)=>{begin3d('town');townLight(t,'dusk',-1);
 const Y=[[T1,-2.6,-1],[BAKER,-1,-1.4],[NEIGH,.6,-1]];Y.forEach(([c,x,z],i)=>{matAt(i,OX+x,z+.1,0);flip(c,{t,x:OX+x,z,ry:0,calm:1,ph:i,face:'sleepy:smile'})});
 matAt(3,OX-1,-3.3,0);P(T4,{t,x:OX-1,z:-3.4,ry:0,aL:-2.9+Math.sin(t*1.2)*.1,aR:-2.9-Math.sin(t*1.2)*.1,zL:-.3,zR:.3,face:'sleepy:smile'});
 const k=eio(C(r/3.5));cam3(t,mix3([OX-3.6,2.2,6.0],[OX-2.4,1.5,4.4],k),mix3([OX-1,.75,-1.8],[OX-1,.65,-1.8],k),46,.25);
 popTxt([540,560],'Yoga: on purpose 🧘',(r-2.0)/1.5,'#ffffff',50)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: clean copy of A (no captions)
sh(1000,(t,r)=>{shotA(t,0,1);cam3(t,[PX+8.2,1.0,HZ+6.6],[PX+.5,1.45,HZ+.4],46,0)});
