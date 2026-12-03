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
// ===== kit v17 DEMO (2026-12-03 22:30): the new IN THIS TOWN opener = 'In this town...' line FIRST over a top-down drone descent, then the kid line =====
const MODE='dusk';
// A: OPENER. drone starts straight above the dusk roofs, spirals down, swoops into the street and lands on Baka's driveway shot.
//    Townsfolk below flip upside down one by one as the camera descends (the rule happens IN the opener). Title 'IN THIS TOWN...' + rule chip.
sh(0,(t,r)=>{begin3d('town');townLight(t,MODE,HZ);
 binAt(0,HX-.9,HZ-1.2,0,0);binAt(1,HX-.9,HZ-.3,0,0);
 const fl=(i)=>C((r-1.0-i*.45)/.5);
 flip(BAKA,{t,x:PX+.3,z:HZ+.4-C(r/6)*.6,ry:1.25,hw:t,face:'wide:open'});
 flip(T1,{t,x:OX-4.0,z:-12+r*.3,ry:0,k:fl(0),hw:fl(0)>.9?t:null,ph:1,face:'wide:o'});
 flip(NEIGH,{t,x:OX+3.8,z:-16,ry:-.8,k:fl(1),ph:2,face:'sad:o'});
 flip(BAKER,{t,x:OX-3.6,z:-26-r*.3,ry:PI,k:fl(2),hw:fl(2)>.9?t:null,ph:4,face:'wide:open'});
 P(TOMA,{t,x:PX+1.4,z:HZ+2.4,ry:1.05,s:.72,aR:-2.9,zR:.15,aL:-.4,hx:.1,face:'wide:open'});
 fol(r,[[T2,OX+4.3,-34,1,1,.8],[T4,OX-4.6,-2,-1,1,.6],[HUSB,OX+4.4,-10,-1,1,.7]]);
 townLife(t,{birdZ:-16,motesZ:HZ});
 const k=droneOpen(t,r,{dur:4.4,h:44,end:[PX+7.6,1.15,HZ+8.2],look:[PX+.6,.95,HZ+.5]});townFX(t,MODE);
 grade(MODE,.55);
 townTitle(C((r-.15)/3.2),{l1:'IN THIS TOWN...',l2:'forget something = you flip 🙃',y:560});});
// B: the kid line, same street, now alive (traffic behind, smoke, birds), low dolly arc
sh(T('h0'),(t,r)=>{begin3d('town');townLight(t,MODE,HZ);const k=eio(C(r/4.6));
 binAt(0,HX-.9,HZ-1.2,0,0);binAt(1,HX-.9,HZ-.3,0,0);
 flip(BAKA,{t,x:PX+.3,z:HZ+lerp(-.2,-.8,C(r/4.6)),ry:1.25,hw:t,face:'wide:open'});
 P(TOMA,{t,x:PX+1.4,z:HZ+2.4,ry:1.05,s:.72,aR:-2.9,zR:.15,aL:-.4,hx:.1,face:'wide:open',talk:r<4.2?t:0,hop:r<4.2?Math.abs(Math.sin(t*6))*.04:0});
 fol(r,[[T2,OX+4.3,-30,1,1,.8],[T4,OX-4.3,-8,-1,1,.6]]);
 townLife(t,{birdZ:-14,motesZ:HZ,cars:0});townFX(t,MODE);
 cam3(t,mix3([PX+7.6,1.15,HZ+8.2],[PX+6.4,1.05,HZ+5.6],k),mix3([PX+.6,.95,HZ+.5],[PX+.5,1.0,HZ+.2],k),46,.35);grade(MODE,.55)});
sh(1000,(t,r)=>{begin3d('town');townLight(2,MODE,HZ);binAt(0,HX-.9,HZ-1.2,0,0);binAt(1,HX-.9,HZ-.3,0,0);flip(BAKA,{t:2,x:PX+.3,z:HZ,ry:1.25,face:'wide:open'});townLife(2,{});townFX(2,MODE);cam3(2,[PX+8.6,1.1,HZ+7.0],[PX+.6,.95,HZ+.5],46,0);grade(MODE,.55)});
