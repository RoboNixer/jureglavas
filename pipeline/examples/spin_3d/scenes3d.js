const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800,MODE='night';
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1450);return _b3t(s,o)};
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,600,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
// clock chip: a big time pill (late vs on time)
function clockChip(p,time,col='#111',sub=''){if(p<=0||p>=1)return;UI();X.save();const k=spring(C(p*2));X.globalAlpha=1-C((p-.85)/.15);X.translate(540,1180);X.scale(.6+.4*k,.6+.4*k);
 rr(-200,-62,400,124,62,'#ffffff',0);txt('🕖 '+time,0,22,60,col,0,'900 ');if(sub)txt(sub,0,-100,46,'#ffd23f',12,'900 ');X.restore()}
const LBL=['Dad texts Memopai 💬','Thu 18:45: ping! ⏰','At the gate ✅'];
function base(t,fz){window._ft=t;begin3d('town');townLight(t,MODE,fz);snowGround(1);BOOKDROP.visible=false;TREESTAND.visible=false;LAUNDRETTE.visible=false;hideBubbles();hideSpins();rinkLights(t)}
function pre(t,p,l,f,w,k=1){p=[l[0]+(p[0]-l[0])*k,l[1]+(p[1]-l[1])*k+(k-1)*.6,l[2]+(p[2]-l[2])*k];window._pc=[t,p,l,f,w];CAM.position.set(p[0],p[1],p[2])}
function finish3(t,o={}){if(window._pc){cam3(...window._pc);window._pc=null}townLife(t,Object.assign({snow:1,motes:0,birds:0,smoke:1,cars:0},o));townFX(t,MODE);grade(MODE,.45)}
TOWN.children.forEach(ch=>{const p=ch.position;if((Math.abs(p.x-5.2)<.01&&Math.abs(p.z-5)<.01)||(Math.abs(p.x-2.2)<.01&&Math.abs(p.z-2)<.01))ch.visible=false});
POSTBOX.visible=false;DANCESIGN.visible=false;
const GX=OX+1.6,GZ=-8.75;            // rink gate (world)
// townsfolk spinning like tops along the street
const WK=[[T1,OX-1.6,6,1],[T3,OX+2.0,-1,-1],[T4,OX-.6,2,1],[NEIGH,OX-2.2,-4,1],[T2,OX+.9,4,-1]];
function spinner(c,x,z,t,i,o={}){P(c,Object.assign({t,x,z,ry:t*13+i,zL:-1.25,zR:1.25,face:i%2?'dizzy:o':'wide:o',hop:Math.abs(Math.sin(t*6+i))*.05},o));spinFX(c,o.k??1,t+i)}
function spinners(t,k){WK.forEach(([c,x,z0,s],i)=>{const kk=k!=null?C((k-i*.18)/.2):0;const d=(.9*t+i*2.3)%9,z=z0-s*d;
 if(kk<.5)spinner(c,x+Math.sin(t*1.7+i)*.25,z,t,i);else P(c,{t,x,z,ry:s>0?PI:0,walk:t+i,wsp:7,face:'happy:smile'})})}
function dadSpin(t,x,z,o={}){spinner(DAD52,x,z,t,1,Object.assign({face:'dizzy:o'},o))}
// A: OPENER top-down drone over the snowy night town: people spinning down the street, the ice rink glowing in the square; lands on Dad spinning toward Mia at the gate
function shotA(t,r,still){base(t,-4);const z=lerp(-1.5,-6.6,C(r/4.4));
 spinners(t);dadSpin(t,GX-.5,z);
 P(KID52,{t,x:GX,z:GZ+.65,ry:0,s:.72,face:'wide:open',aR:-2.6});skatesAt(KID52);
 {const a=t*.9;P(KID3,{t,x:OX-1.2+Math.cos(a)*1.0,z:-11.4+Math.sin(a)*.7,ry:-a,s:.72,zL:-.9,zR:.9,face:'happy:smile',lean:.15})}
 if(still)return;droneOpen(t,r,{dur:4.3,h:30,end:[GX-2.0,2.1,z+7.6],look:[GX-.3,1.0,z-1.6]});finish3(t);
 townTitle(C((r-.15)/4.6),{l1:'IN THIS TOWN...',l2:'forget = you spin',y:560})}
sh(0,(t,r)=>shotA(t,r,0));
// B: kid line at the rink gate: Mia (skates in hand) shouts, Dad spins in from the left and wobbles to a stop
sh(T('h0'),(t,r)=>{base(t,GZ);const u=C(r/3.0),x=lerp(OX-1.4,GX-.7,eo(u)),z=lerp(-3.6,GZ+1.5,eo(u));
 pre(t,mix3([OX+.2,1.7,-2.0],[OX+.6,1.6,-3.0],eio(C(r/4))),[GX-.2,1.1,GZ+.4],46,.3,1.75);
 dadSpin(t,x,z,{k:1-C((r-3.0)/.6),ry:u<1?t*13:PI*.15+Math.sin(t*9)*.25*(1-C((r-3)/1)),face:u<1?'dizzy:o':'dizzy:frown'});
 P(KID52,{t,x:GX,z:GZ+.65,ry:-.35,s:.72,face:'wide:open',talk:r<3.4?t:0,aL:-1.9,hop:r<1?0:Math.abs(Math.sin(t*5))*.04});skatesAt(KID52);
 P(KID3,{t,x:OX-.4+Math.cos(t)*1.3,z:-11+Math.sin(t)*.9,ry:-t,s:.72,zL:-.9,zR:.9,face:'happy:smile',lean:.15});
 finish3(t);popTxt([540,1150],'FORGOT TO PICK HER UP',(r-1.5)/2.6,'#ffd23f',56)});
// C: every Thursday: Dad spinning down the snowy pavement past the houses, tracking camera; clock 19:40
sh(T('s1'),(t,r)=>{base(t,0);const z=lerp(5.5,-1.5,r/5.2),x=OX-2.6;
 pre(t,[OX+1.8,1.6,z+3.4],[x-.2,1.05,z-.4],48,.35,1.85);
 dadSpin(t,x+Math.sin(t*2.1)*.35,z);
 spinner(T4,OX+1.4,z-5+r*.4,t,3);
 finish3(t);clockChip((r-1.0)/3.6,'19:40','#e74c3c','EVERY THURSDAY 😬')});
// D: Dad and Mum on the pavement: Mum shows him Memopai, he types
sh(T('s2'),(t,r)=>{base(t,1);const MX=OX-3.0,MZ=1.0;
 pre(t,mix3([MX+3.6,1.7,MZ+3.0],[MX+2.8,1.6,MZ+2.2],eio(C(r/3))),[MX+.1,1.1,MZ],46,.3,1.6);
 P(DAD52,{t,x:MX,z:MZ,ry:.7,hold:'phone',aR:-1.6,face:r>6.0?'happy:grin':'happy:smile'});
 P(MUM52,{t,x:MX+.85,z:MZ+.5,ry:.2,aR:r<1.5?-1.4:null,face:'happy:smile',talk:r<1.6?t:0});
 finish3(t);
 if(r>1.4){chatPanel(C((r-1.4)/.3));waBubble(870,760,640,'Every Thursday at 6:45, remind me: pick up Mia from skating ⛸️',1,C((r-2.0)/.4),'19:52');
  if(r>5.0)waBubble(210,1000,620,"✅ Got it! Every Thursday · 18:45 ⛸️",0,C((r-5.0)/.35),'19:52')}
 steps3(1,C((r-1.4)/.35),{labels:LBL})});
// E: next Thursday 18:45: Dad walking home with a bag... phone pings, he stops and turns toward the rink
sh(T('s3'),(t,r)=>{base(t,4);const wf=C(r/.6),x=OX-2.4,z=lerp(4.4,5.0,wf);
 pre(t,mix3([x+3.2,1.5,z+2.2],[x+2.5,1.6,z+1.6],eio(C(r/1.6))),[x,1.55,z],46,.3,1.75);
 P(DAD52,{t,x,z,ry:r<.8?.6:.6+C((r-.8)/.6)*.5,walk:r<.6?t:null,hold:'phone',aR:-1.5,face:r>.3?'wide:open':'sleepy:flat',holdL:'bag'});
 finish3(t);
 notif(600,C((r-.05)/.2),'Memopai · 18:45','⛸️ Pick up Mia from skating');steps3(2,C((r-.05)/.3),{labels:LBL})});
// F: at the gate on time: Dad walks up, Mia glides off the ice to the gate, high five
sh(T('s4'),(t,r)=>{base(t,GZ);const wf=C(r/2.2),dx=lerp(OX-1.6,OX+.2,eo(wf)),dz=lerp(-5.4,GZ+.7,eo(wf));
 const gf=C((r-.6)/2.0),kx=lerp(OX-.6,OX+.2,eo(gf)),kz=lerp(-11.6,GZ-.45,eo(gf));
 pre(t,mix3([OX-3.4,1.8,GZ+2.8],[OX-2.8,1.7,GZ+2.2],eio(C(r/3.4))),[OX+.2,1.15,GZ+.1],46,.3,1.85);
 const hi=r>2.7&&r<3.5;
 P(DAD52,{t,x:dx,z:dz,ry:2.4+C((r-2.2)/.4)*1.2,walk:wf<1?t:null,wsp:8,face:r>2.4?'happy:grin':'happy:smile',aR:hi?-2.7:null});
 P(KID52,{t,x:kx,z:kz,ry:gf<1?.27:0,s:.72,zL:gf<1?-.7:null,zR:gf<1?.7:null,lean:gf<1?.15:0,face:'happy:grin',aL:hi?-2.7:null});
 finish3(t);clockChip((r-1.2)/2.4,'18:58','#1e9e50','');popTxt([540,900],'HIGH FIVE!',hi?(r-2.7)/.8:0,'#ffffff',60);steps3(3,C((r-.1)/.3),{labels:LBL})});
// G: drone pull-up over the street: the spinners stop one by one (poof) and walk on
sh(T('s5'),(t,r)=>{base(t,-4);const k=r/2.6;const c=eio(C(r/3.0));
 pre(t,mix3([OX+1.5,3.0,9.0],[OX+1.2,12,5.5],c),mix3([OX,1.4,-2],[OX,0,-7],c),58,.2);
 spinners(t,k);P(DAD52,{t,x:GX-.4,z:GZ+1.1,ry:PI*.8,face:'happy:smile'});P(KID52,{t,x:GX+.2,z:GZ+1.0,ry:PI*.9,s:.72,face:'happy:smile'});skatesAt(KID52);
 finish3(t);
 WK.forEach(([ch,x,z0,s],i)=>{const d=(.9*t+i*2.3)%9,z=z0-s*d;poof(i,x,1.2,z,(k-i*.18-.08)/.3)})});
// H: callback: on the ice, three skaters spin beautifully (on purpose), Dad and Mia clap at the boards
sh(T('p1'),(t,r)=>{base(t,-11);
 pre(t,mix3([OX-6.0,4.0,-4.0],[OX-5.4,3.1,-4.8],eio(C(r/3.6))),[OX-1.7,.9,-10.2],50,.25);
 [[T1,OX-1.3,-11.6],[KID3,OX+.2,-10.6],[T3,OX+1.5,-11.8]].forEach(([c,x,z],i)=>{const a=t*.6+i*2.1;P(c,{t,x:x+Math.cos(a)*.3,z:z+Math.sin(a)*.25,ry:t*12+i,s:i==1?.72:.9,aL:-2.9,aR:-2.9,zL:-.2,zR:.2,face:'happy:grin'});spinFX(c,.8,t+i,{a:.7})});
 const cl=Math.sin(t*14)>0;
 P(DAD52,{t,x:OX-3.45,z:-9.4,ry:PI/2,hy:-.8,aL:-1.3,aR:-1.3,zL:cl?.35:-.1,zR:cl?-.35:.1,face:r>1.2?'happy:grin':'happy:smile'});
 P(KID52,{t,x:OX-3.3,z:-8.5,ry:PI/2+.3,hy:-.8,s:.72,aL:-1.3,aR:-1.3,zL:cl?.35:-.1,zR:cl?-.35:.1,face:'happy:grin'});
 finish3(t);popTxt([540,1290],'ON PURPOSE ⛸️',(r-1.2)/2.2,'#ffd23f',60)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: high three-quarter over the night street of spinners with Dad in front and the glowing rink behind
sh(1000,(t,r)=>{const tt=2.3;base(tt,-4);const z=-4.2;pre(tt,[GX+2.6,3.0,z+5.8],[GX-.8,1.1,z-2.6],52,0);CAM.up.set(0,1,0);spinners(tt);dadSpin(tt,GX-.6,z);
 P(KID52,{t:tt,x:GX,z:GZ+.65,ry:0,s:.72,face:'wide:open',aR:-2.6});skatesAt(KID52);cam3(...window._pc);window._pc=null;townLife(tt,{snow:1,birds:0,cars:0});townFX(tt,MODE);grade(MODE,.4)});
