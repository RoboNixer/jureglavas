const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800,MODE='morning';
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1450);return _b3t(s,o)};
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,600,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
function clockChip(p,time,col='#111',sub=''){if(p<=0||p>=1)return;UI();X.save();const k=spring(C(p*2));X.globalAlpha=1-C((p-.85)/.15);X.translate(540,1180);X.scale(.6+.4*k,.6+.4*k);
 rr(-200,-62,400,124,62,'#ffffff',0);txt('🕗 '+time,0,22,60,col,0,'900 ');if(sub)txt(sub,0,-100,46,'#ffd23f',12,'900 ');X.restore()}
function acceptCard(a,tap){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.4)';X.fillRect(0,0,1080,1920);const y=560+(1-eo(a))*80;
 X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=34;rr(200,y,680,560,54,'#ffffff',0);X.shadowColor='transparent';avatar(540,y+105,56,4);
 txt('Memopai',540,y+205,40,'#128c7e',0,'900 ');txt('Your wife wants me to remind you:',540,y+262,30,'#333',0,'600 ');txt('🥪 Mon–Fri · 07:45',540,y+318,38,'#111',0,'800 ');txt('Lunch boxes',540,y+364,34,'#555',0,'600 ');
 const done=tap>.5,bx=540,by=y+460;rr(bx-200,by-46,400,92,46,done?'#e7f7ee':'#25d366',0);txt(done?'✓ Accepted':'Accept',bx,by+12,40,done?'#128c7e':'#ffffff',0,'900 ');
 if(tap>0&&tap<1){X.globalAlpha=a*(1-tap);X.strokeStyle='#25d366';X.lineWidth=8;X.beginPath();X.arc(bx+40,by,30+tap*90,0,7);X.stroke()}X.restore()}
const LBL=['Mum texts Memopai 💬','07:45: ping! ⏰','Lunch boxes in ✅'];
function base(t,fz){window._ft=t;begin3d('town');townLight(t,MODE,fz);snowGround(1);BOOKDROP.visible=false;TREESTAND.visible=false;LAUNDRETTE.visible=false;RINK52.visible=false;hideBubbles();hideSpins();hidePengs();schoolBell(t,0)}
function pre(t,p,l,f,w,k=1){p=[l[0]+(p[0]-l[0])*k,l[1]+(p[1]-l[1])*k+(k-1)*.6,l[2]+(p[2]-l[2])*k];window._pc=[t,p,l,f,w];CAM.position.set(p[0],p[1],p[2])}
function finish3(t,o={}){if(window._pc){cam3(...window._pc);window._pc=null}townLife(t,Object.assign({snow:1,motes:0,birds:1,smoke:1,cars:0},o));townFX(t,MODE);grade(MODE,.45)}
TOWN.children.forEach(ch=>{const p=ch.position;if((Math.abs(p.x-5.2)<.01&&Math.abs(p.z-5)<.01)||(Math.abs(p.x-2.2)<.01&&Math.abs(p.z-2)<.01))ch.visible=false});
POSTBOX.visible=false;DANCESIGN.visible=false;
const GX=OX+1.6,GZ=-8.9;
const PCOL={DAD:0x2e7d5b,GPA:0x6b4f3a};
// townsfolk penguins waddling/belly-sliding along the street
const WK=[[T1,OX-1.6,6,1,0xe67e22],[T3,OX+2.0,-1,-1,0xf1c40f],[T4,OX-.6,2,1,0xd35400],[NEIGH,OX-2.2,-4,1,0x5f8f5a],[T2,OX+.9,4,-1,0x16a085]];
function pengs(t,k){WK.forEach(([c,x,z0,s,col],i)=>{const kk=k!=null?C((k-i*.18)/.2):0;const sl=i%2==1&&kk<.5;const d=((sl?2.2:.7)*t+i*2.3)%9,z=z0-s*d;
 P(c,{t,x,z,ry:s>0?PI:0,walk:kk<.5?null:t+i,wsp:7,face:'happy:smile'});if(kk<.5)penguin(c,1,t+i,{waddle:sl?null:t+i,slide:sl?1:0,col})})}
function dadPeng(t,x,z,ry,o={}){P(DAD53,{t,x,z,ry});penguin(DAD53,1,t,Object.assign({waddle:t,col:PCOL.DAD,glasses:1},o))}
function kids(t,o={}){P(KID53,Object.assign({t,x:GX-.15,z:GZ-.6,ry:0,s:.72,face:'wide:open'},o.a||{}));P(KID53B,Object.assign({t,x:GX+.6,z:GZ-.75,ry:-.3,s:.68,face:'sad:frown'},o.b||{}))}
// A: OPENER top-down drone over the snowy pink-morning town: penguins waddle and belly-slide down the street; one woman poofs into a penguin under the rule line; lands on Dad-penguin waddling to the school gate
function shotA(t,r,still){base(t,-4);const z=lerp(-1.2,-6.2,C(r/4.4));
 pengs(t);dadPeng(t,GX-.4,z,PI);kids(t,{a:{aR:-2.6}});
 // the rule happening below the camera: a passer-by turns into a penguin at ~2.1 s
 const pz=-3.0;P(MUM5x(),{t,x:OX-.9,z:pz+r*.3,ry:PI,walk:t,wsp:7,face:'wide:o'});if(r>2.1)penguin(MUM5x(),1,t,{waddle:t,col:0x9b59b6});poof(0,OX-.9,1.0,pz+r*.3,(r-2.0)/.5);
 if(still)return;droneOpen(t,r,{dur:4.3,h:22,end:[GX-2.0,2.0,z+6.8],look:[GX-.3,.9,z-1.6]});finish3(t);
 townTitle(C((r-.05)/4.6),{l1:'IN THIS TOWN...',l2:"forget = you're a penguin 🐧",y:560})}
let _m5=null;function MUM5x(){if(!_m5)_m5=mkChar({shirt:0x9b59b6,pants:0x2c3e50,hair:0x3a2a1a,style:'bun',skin:0xf2c9a0,shoes:0x222222});return _m5}
sh(0,(t,r)=>shotA(t,r,0));
// B: kid line at the school gate: Dad-penguin waddles up, flaps, no lunch boxes; the bell rings
sh(T('h0'),(t,r)=>{base(t,GZ);schoolBell(t,r<1.6);const u=C(r/2.6),x=lerp(OX-.6,GX-1.05,eo(u)),z=lerp(-4.0,GZ+1.0,eo(u));
 pre(t,mix3([OX-.6,1.5,-4.6],[OX-.1,1.5,-5.4],eio(C(r/4))),[GX-.2,.9,GZ+.2],46,.3,1.8);
 dadPeng(t,x,z,u<1?PI+.25:lerp(PI+.25,.35,eo(C((r-2.6)/.5))),{waddle:u<1?t:null,flap:u>=1&&r<3.8?t:null});
 kids(t,{a:{ry:.1,talk:r<3.0?t:0,aL:-1.9,hop:r<.8?0:Math.abs(Math.sin(t*5))*.04}});
 finish3(t);popTxt([540,1150],'NO LUNCH BOXES 🥪',(r-1.4)/2.6,'#ffd23f',58)});
// C: every school day: Dad-penguin belly-slides back down the snowy street, tracking camera; red clock 08:55
sh(T('s1'),(t,r)=>{base(t,0);const z=lerp(-2.0,6.0,r/5.0),x=OX-2.4;
 pre(t,[OX+1.4,1.3,z-3.6],[x+.1,.5,z+.6],48,.35,1.7);
 const sl=r>1.1;P(DAD53,{t,x:x+Math.sin(t*1.5)*.2,z,ry:0});penguin(DAD53,1,t,{waddle:sl?null:t,slide:C((r-1.0)/.3),col:PCOL.DAD,glasses:1});
 if(r>1.1)lunchAt(DAD53,2);
 P(T4,{t,x:OX+1.4,z:z+4-r*.5,ry:PI,walk:t,wsp:7,face:'wide:o'});
 finish3(t);clockChip((r-1.2)/3.6,'08:55','#e74c3c','EVERY SCHOOL DAY 😬')});
// D: Mum on the front path, typing; behind her Dad-penguin waddles out of the door
sh(T('s2'),(t,r)=>{base(t,1);const MX=OX-3.0,MZ=1.0;
 pre(t,mix3([MX+3.6,1.7,MZ+3.0],[MX+2.8,1.6,MZ+2.2],eio(C(r/3))),[MX+.1,1.1,MZ],46,.3,1.6);
 P(MUM53,{t,x:MX,z:MZ,ry:.7,hold:'phone',aR:-1.6,face:r>6.0?'happy:grin':'happy:smile'});
 const wz=MZ-1.2+((t*.5)%2.4);dadPeng(t,MX+1.2,wz,0);
 finish3(t);
 if(r>1.4){chatPanel(C((r-1.4)/.3));waBubble(870,760,640,'Every weekday at 7:45, remind Marin: lunch boxes 🥪',1,C((r-2.0)/.4),'08:58');
  if(r>4.6)waBubble(210,960,620,"✅ Got it! I'll ask Marin to tap Accept. Mon–Fri · 07:45 🥪",0,C((r-4.6)/.35),'08:58')}
 steps3(1,C((r-1.4)/.35),{labels:LBL})});
// E: Marin (human) at the front door: Accept card, then the 07:45 ping; he grabs the two lunch boxes off the hall bench
sh(T('s3'),(t,r)=>{base(t,4);const x=OX-2.4,z=4.6;
 pre(t,mix3([x+3.0,1.5,z+2.4],[x+2.4,1.6,z+1.7],eio(C(r/2.2))),[x,1.45,z],46,.3,1.75);
 P(DAD53,{t,x,z,ry:.6,hold:'phone',aR:-1.5,face:r>2.7?'wide:open':'happy:smile'});if(r>3.1)lunchAt(DAD53,2);
 finish3(t);
 if(r<2.5)acceptCard(C(r/.25)*(1-C((r-2.25)/.25)),C((r-.9)/.5));
 notif(600,C((r-2.6)/.2),'Memopai · 07:45','🥪 Lunch boxes! (from your wife)');steps3(2,C((r-2.6)/.3),{labels:LBL})});
// F: at the school gate, human Dad walks up with both lunch boxes, kids grab them, high five
sh(T('s4'),(t,r)=>{base(t,GZ);schoolBell(t,r>2.6);const wf=C(r/2.2),dx=lerp(OX-.8,GX-.45,eo(wf)),dz=lerp(-4.2,GZ+.9,eo(wf));
 pre(t,mix3([OX-2.6,1.8,GZ+3.8],[OX-2.0,1.7,GZ+3.0],eio(C(r/3.4))),[GX-.1,1.0,GZ+.2],46,.3,1.8);
 const hi=r>2.4&&r<3.3;
 P(DAD53,{t,x:dx,z:dz,ry:PI+.3,walk:wf<1?t:null,wsp:8,face:r>2.2?'happy:grin':'happy:smile',aL:hi?-2.7:null});if(r<2.4)lunchAt(DAD53,2);
 kids(t,{a:{ry:.2,face:'happy:grin',aR:hi?-2.7:null},b:{ry:-.1,face:r>2.3?'happy:grin':'happy:smile'}});
 if(r>=2.4)lunchAt(KID53,2);
 finish3(t);clockChip((r-.6)/2.0,'07:58','#1e9e50','');popTxt([540,900],'NOT ONE FEATHER ✅',r>2.8?(r-2.8)/1.6:0,'#ffffff',58);steps3(3,C((r-.1)/.3),{labels:LBL})});
// G: drone pull-up: the penguins poof back into people one by one and walk on
sh(T('s5'),(t,r)=>{base(t,-4);const k=r/2.6;const c=eio(C(r/3.0));
 pre(t,mix3([OX+1.5,3.0,9.0],[OX+1.2,12,5.5],c),mix3([OX,1.2,-2],[OX,0,-7],c),58,.2);
 pengs(t,k);WK.forEach(([c])=>{if(c.g.position.z>3.2){c.g.visible=false;const g=PENGS.get(c);if(g)g.visible=false}});P(DAD53,{t,x:GX-.4,z:GZ+1.1,ry:PI*.8,face:'happy:smile'});kids(t,{a:{face:'happy:smile'}});
 finish3(t);
 WK.forEach(([ch,x,z0,s],i)=>{const sl=i%2==1;const d=((sl?2.2:.7)*t+i*2.3)%9,z=z0-s*d;poof(i,x,1.0,z,(k-i*.18-.08)/.3)})});
// H: callback: Grandpa-penguin in a flat cap and red bow tie belly-slides down the snowy pavement, stops, straightens his bow tie
sh(T('p1'),(t,r)=>{base(t,2);const x=OX+2.1,z=lerp(-2.4,3.0,eo(C(r/1.8)));
 pre(t,mix3([OX-.4,1.4,5.6],[OX-.1,1.25,5.0],eio(C(r/3.6))),[x,.75,z],48,.25,1.35);
 P(GPA53,{t,x,z,ry:r<1.8?0:-.5});penguin(GPA53,1,t,{slide:1-C((r-1.6)/.4),waddle:r>2.0?t*.5:null,flap:r>2.4&&r<3.2?t:null,col:0x6b4f3a,cap:0x7a5a3a,bow:1});
 P(T4,{t,x:OX+3.0,z:-1.6,ry:-.6,face:'wide:open'});
 finish3(t);popTxt([540,420],'🐧 GRANDPA: BY CHOICE',(r-1.9)/2.2,'#ffd23f',56)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: three-quarter over the morning street of penguins, Dad-penguin in front, the school behind
sh(1000,(t,r)=>{const tt=2.6;base(tt,-4);const z=-4.6;pre(tt,[GX+2.4,2.6,z+5.6],[GX-.6,.9,z-2.8],52,0);CAM.up.set(0,1,0);pengs(tt);dadPeng(tt,GX-.5,z,.5,{flap:tt});
 kids(tt,{a:{aR:-2.6}});cam3(...window._pc);window._pc=null;townLife(tt,{snow:1,birds:1,cars:0});townFX(tt,MODE);grade(MODE,.4)});
// clean label-free stills for future posts
sh(2000,(t,r)=>{const tt=3.0;base(tt,GZ);pre(tt,[OX-.6,1.5,-4.6],[GX-.2,.9,GZ+.2],46,0,1.8);dadPeng(tt,GX-1.05,GZ+1.0,.35,{flap:tt});kids(tt);cam3(...window._pc);window._pc=null;townLife(tt,{snow:1,cars:0});townFX(tt,MODE);grade(MODE,.4)});
