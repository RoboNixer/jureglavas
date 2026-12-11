const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800;let MODE='morning';
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1450);return _b3t(s,o)};
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,600,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
function acceptCard(a,tap){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.35)';X.fillRect(0,0,1080,1920);const y=520+(1-eo(a))*80;
 X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=34;rr(200,y,680,560,54,'#ffffff',0);X.shadowColor='transparent';avatar(540,y+105,56,4);
 txt('Memopai',540,y+205,40,'#128c7e',0,'900 ');txt('Your family wants me to remind you:',540,y+262,30,'#333',0,'600 ');txt('🎅 Friday · 17:00',540,y+318,38,'#111',0,'800 ');txt('Pick up the Santa suits',540,y+364,34,'#555',0,'600 ');
 const done=tap>.5,bx=540,by=y+460;rr(bx-200,by-46,400,92,46,done?'#e7f7ee':'#25d366',0);txt(done?'✓ Accepted':'Accept',bx,by+12,40,done?'#128c7e':'#ffffff',0,'900 ');
 if(tap>0&&tap<1){X.globalAlpha=a*(1-tap);X.strokeStyle='#25d366';X.lineWidth=8;X.beginPath();X.arc(bx+40,by,30+tap*90,0,7);X.stroke()}
 X.globalAlpha=a;rr(380,y-70,320,64,32,'#ffd23f',0);txt("👨 Dad's phone",540,y-27,32,'#1d1d2b',0,'900 ');X.restore()}
const LBL=['You text Memopai 💬','Fri 17:00: ping! ⏰','Dad is a Santa ✅'];
function base(t,fz,mode){MODE=mode||'morning';window._ft=t;begin3d('town');townLight(t,MODE,fz);snowGround(1);
 [BOOKDROP,POSTBOX,DANCESIGN,TREESTAND].forEach(o=>{if(typeof o!=='undefined'&&o)o.visible=false})}
function finish3(t,o={}){townLife(t,Object.assign({snow:1,motes:0,birds:1,smoke:1,cars:0},o));townFX(t,MODE);grade(MODE,.5)}
TOWN.children.forEach(ch=>{const p=ch.position;if((Math.abs(p.x-5.2)<.01&&Math.abs(p.z-5)<.01)||(Math.abs(p.x-2.2)<.01&&Math.abs(p.z-2)<.01))ch.visible=false});
const gw=(c,t,o={})=>P(c,Object.assign({t,ry:0,walk:t,wsp:15,aL:Math.sin(t*15)*.9-.3,aR:-Math.sin(t*15)*.9-.3},o));
// ===== 22:00 'one orange' (half-time snacks) =====
SANTAS.forEach(c=>c.g.visible=false);[ARCH41,TENT41].forEach(o=>o.visible=false);
const LBL4=['You send a voice note 🎤','Sat 08:00: ping! ⏰','Every kid gets one ✅'];
const MX=PX-7.4,MZ=PZ+.4;
function pbase(t,mode,fz){base(t,fz??PZ,mode||'day');[ARCH41,TENT41].forEach(o=>o.visible=false);PITCH.children.forEach(ch=>{if(ch.userData.flag)ch.rotation.y=Math.sin(t*4+ch.position.z)*.35})}
function pfin(t,o={}){townLife(t,Object.assign({snow:1,motes:0,birds:1,smoke:1,cars:0},o));townFX(t,MODE);grade(MODE,.45)}
function voiceBubble(edge,y,p,t,sec){if(p<=0)return;UI();X.save();X.globalAlpha=C(p*1.6);const w=560,h=118,bx=edge-w;rr(bx,y,w,h,30,'#d9fdd3',4);
 X.fillStyle='#4a5a55';X.beginPath();X.moveTo(bx+48,y+36);X.lineTo(bx+48,y+82);X.lineTo(bx+86,y+59);X.closePath();X.fill();
 for(let i=0;i<26;i++){const hh=10+Math.abs(Math.sin(i*1.7+(p<1?t*6:0)))*34*(.5+.5*Math.sin(i*.6));X.fillStyle=i<26*C(p)?'#25a35a':'#9fb5ae';X.fillRect(bx+110+i*14,y+59-hh/2,8,hh)}
 avatar(bx+w-52,y+59,34,4);X.font="500 24px Inter";X.fillStyle='#667781';X.textAlign='left';X.fillText(sec,bx+110,y+108);X.restore()}
function mumCrowd(t,r,o={}){teamAt(t,Object.assign({cx:MX,cz:MZ,r:1.55,a0:.35,a1:2.75,reach:1},o))}
// A: HOOK. last Saturday, half-time: the whole team crowds round Mum, she holds up ONE orange; No. 7 shouts. dolly push-in + drift
function shotA(t,r,still){pbase(t,'day');bagAt(MUM44,0);if(window._ko)window._ko.visible=false;orange1At(MUM44,1);P(MUM44,{t,x:MX,z:MZ,ry:PI/2,aR:-2.75+Math.sin(t*2)*.05,aL:-.3,face:'wide:smile',hy:Math.sin(t*1.5)*.2});
 mumCrowd(t,r,{hide:i=>i==2});P(KID44,{t,x:MX+1.25,z:MZ+.95,s:.7,ry:-2.2,face:'angry:shout',talk:r<4?t:0,aR:-1.2,zR:.4,aL:-.4});
 P(COACH44,{t,x:MX+3.4,z:MZ-1.6,ry:-1.9,face:'sleepy:flat',aR:-.6,aL:-.6});slices(0);
 if(still)return;const q=eio(C(r/4.3));cam3(t,mix3([MX+8.6,3.6,MZ+3.0],[MX+6.6,3.1,MZ+1.8],q),[MX+.2,1.05,MZ+.1],46,.4);pfin(t);
 townTitle(C((r-.05)/4.2),{l1:'LAST SATURDAY...',l2:'half-time snacks 🍊',y:560})}
sh(0,(t,r)=>shotA(t,r,0));
// B: orbit round Mum, kids' hands reach for the one orange; 11 KIDS · 1 ORANGE
sh(T('s1'),(t,r)=>{pbase(t,'day');orange1At(MUM44,1);P(MUM44,{t,x:MX,z:MZ,ry:PI/2,aR:-2.9,aL:-.2,face:r>1.6?'sad:o':'wide:smile',lean:-.08});
 mumCrowd(t,r,{r:1.25,hide:i=>i==2});P(KID44,{t,x:MX+1.0,z:MZ+.75,s:.7,ry:-2.2,face:'angry:flat',aR:-.5,aL:-.5});
 const a=lerp(1.2,2.3,eio(C(r/3.4)));cam3(t,[MX+Math.sin(a)*6.6,3.4,MZ+Math.cos(a)*6.6],[MX+.2,1.1,MZ],46,.3);pfin(t);
 popTxt([540,1180],'11 KIDS · 1 ORANGE 🍊',(r-.3)/3.0,'#ffd23f',60)});
// C: crane over the pitch to the clubhouse; tomorrow's match + snacks: you
sh(T('h1'),(t,r)=>{pbase(t,'day');orange1At(MUM44,0);bagAt(MUM44,0);P(COACH44,{t,x:PX+lerp(-1,1.5,C(r/3.5)),z:PZ-3,ry:PI/2,walk:t,face:'happy:smile'});teamAt(t,{cx:PX,cz:PZ-1,r:2.6,a0:-2.6,a1:2.6,walk:1,face:()=> 'happy:grin',ry:PI});
 const c=eio(C(r/3.4));cam3(t,mix3([PX-6.5,1.6,PZ+9.5],[PX-3,5.6,PZ+11.5],c),mix3([PX-1,1.2,PZ+2],[PX+1.5,1.6,PZ-14],c),50,.2);pfin(t);
 popTxt([540,1150],'MATCH: TOMORROW 10:00 ⚽',(r-.1)/1.7,'#ffffff',58);popTxt([540,1150],'SNACKS: YOU 🍊',(r-1.75)/1.7,'#ffd23f',64)});
// D: Friday night doorstep: muddy kit bag in one hand, voice note to Memopai
sh(T('s2'),(t,r)=>{pbase(t,'night',1);orange1At(MUM44,0);bagAt(MUM44,0);if(window._ko)window._ko.visible=false;slices(0);const HX=OX-4.4,HZ=4.2;P(MUM44,{t,x:HX,z:HZ,ry:.6,hold:'phone',aR:-1.75,face:r>4.6?'happy:grin':'happy:smile'});packAt(MUM44,0);
 if(!window._mud){window._mud=box(.5,.36,.3,0x5a4632,0,0,0,null);MUM44.AL.add(window._mud);window._mud.position.set(0,-.8,.1)}window._mud.visible=true;
 P(KID44,{t,x:HX+1.0,z:HZ+.8,s:.7,ry:-.5,face:'sleepy:smile',hop:Math.abs(Math.sin(t*2.5))*.02});
 cam3(t,mix3([HX+4.6,2.3,HZ+6.6],[HX+3.8,2.1,HZ+5.6],eio(C(r/3))),[HX+.5,1.75,HZ+.2],46,.3);pfin(t,{birds:0});
 if(r>.7){chatPanel(C((r-.7)/.3));voiceBubble(870,720,C((r-1.0)/1.6),t,'0:04  ·  21:47');
  if(r>1.6)waBubble(870,860,640,"🎤 “Tomorrow at 8, remind me: take the oranges for the team 🍊”",1,C((r-1.6)/.4),'');
  if(r>3.8)waBubble(210,1030,640,"✅ Got it! Sat · 08:00 · Take the oranges for the team 🍊",0,C((r-3.8)/.35),'21:47')}
 steps3(1,C((r-.7)/.35),{labels:LBL4})});
// E: Saturday 08:00 morning doorstep: ping, she grabs the big bag of oranges by the door and goes
sh(T('s3'),(t,r)=>{pbase(t,'morning',1);orange1At(MUM44,0);slices(0);if(window._mud)window._mud.visible=false;const HX=OX-4.4,HZ=lerp(4.0,3.0,eio(C((r-1.3)/1.5)));
 P(MUM44,{t,x:HX,z:HZ,ry:r<1.3?.5:2.6,walk:r>1.3?t:null,hold:r<1.2?'phone':null,aR:r<1.2?-1.6:-.7,face:r>.35?'wide:open':'happy:smile'});bagAt(MUM44,r>1.0);
 cam3(t,mix3([HX+4.6,2.2,HZ+6.4],[HX+3.6,2.2,HZ+5.2],eio(C(r/2.6))),[HX+.2,1.8,HZ],46,.3);pfin(t,{birds:1});
 notif(720,C((r-.05)/.2)*(1-C((r-1.5)/.2)),'Memopai · Sat 08:00','🍊 Take the oranges for the team!');
 popTxt([540,1150],'PING!',(r-.2)/1.1,'#25d366',76);steps3(2,C((r-.1)/.3),{labels:LBL4})});
// F: half-time: every kid holds an orange, cheering round Mum; slices on the table; crane up
sh(T('s4'),(t,r)=>{pbase(t,'day');orange1At(MUM44,0);if(window._mud)window._mud.visible=false;bagAt(MUM44,1);slices(1);P(MUM44,{t,x:MX,z:MZ,ry:PI/2,aR:-.8,aL:-2.6,face:'happy:grin'});
 teamAt(t,{cx:MX,cz:MZ,r:1.55,a0:.35,a1:2.75,hold:1,hop:.12,face:()=> 'happy:grin',hide:i=>i==2});P(KID44,{t,x:MX+1.2,z:MZ+.9,s:.7,ry:-2.2,face:'happy:grin',aR:-2.8,hop:Math.abs(Math.sin(t*7))*.1});
 if(!window._ko){window._ko=mkOrange(KID44.AR,1.1);window._ko.position.set(0,-.86,.1)}window._ko.visible=true;
 const c=eio(C(r/3));cam3(t,mix3([MX+6.8,3.0,MZ+2.0],[MX+8.4,5.6,MZ+3.8],c),[MX+.2,1.0,MZ],46,.3);pfin(t);
 popTxt([540,1150],'11 KIDS · 11 ORANGES ✅',(r-.4)/2.6,'#ffd23f',58);steps3(3,C((r-.1)/.3),{labels:LBL4})});
// G: payoff: same framing as frame 1, now No. 7 hugs Mum, the team hops with oranges
sh(T('p1'),(t,r)=>{pbase(t,'day');bagAt(MUM44,1);slices(1);if(window._ko)window._ko.visible=true;P(MUM44,{t,x:MX,z:MZ,ry:PI/2,aR:-1.0,aL:-1.3,face:'happy:grin'});
 teamAt(t,{cx:MX,cz:MZ,r:1.75,a0:.35,a1:2.75,hold:1,hop:.16,face:()=> 'happy:grin',hide:i=>i==2});P(KID44,{t,x:MX+.55,z:MZ+.15,s:.7,ry:-1.6,face:'happy:grin',aR:-1.5,aL:-1.5,hop:Math.abs(Math.sin(t*5))*.05});
 const q=eio(C(r/3.6));cam3(t,mix3([MX+7.2,3.3,MZ+2.2],[MX+5.6,2.7,MZ+1.4],q),[MX+.2,1.1,MZ+.1],46,.3);pfin(t);
 popTxt([540,1150],'HALF-TIME HERO 🧡',(r-1.2)/2.4,'#ffb347',64)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: frame-1 framing, still, no title
sh(1000,(t,r)=>{shotA(3.0,3.0,1);townLife(3,{snow:1,birds:0,cars:0});cam3(3,[MX+6.6,2.5,MZ+2.0],[MX+.1,2.15,MZ+.1],48,0);townFX(3,MODE);grade(MODE,.4)});
// stills for posts (label-free): 2000 one orange, 2001 half-time all oranges
sh(2000,(t,r)=>{shotA(3.0,3.0,1);cam3(3,[MX+8.2,3.6,MZ+2.6],[MX+.2,1.0,MZ+.1],48,0);townFX(3,MODE);grade(MODE,.4)});
