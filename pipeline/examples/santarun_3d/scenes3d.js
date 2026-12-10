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
// A: OPENER last year: a whole street of jogging Santas under the SANTA RUN arch, Dad leads the pack in a pink dressing gown; camera tracks backwards in front of him
function shotA(t,r,still){base(t,0);const z0=santaRun(t,{z0:-7.5});const zD=z0+1.0;
 gw(DADG,t,{x:OX+.25,z:zD,face:'wide:o',lean:.12});
 gw(KID41,t+.3,{x:OX+1.3,z:zD+1.9,s:.72,ry:-.35,face:'wide:open',talk:r<4?t:0,aR:-1.7,zR:.5});
 if(still)return zD;
 cam3(t,[OX+1.0+Math.sin(r*.6)*.4,1.55+r*.06,zD+lerp(6.2,7.2,C(r/4.5))],[OX+.2,1.25,zD-.6],54,.4);finish3(t);
 townTitle(C((r-.05)/4.3),{l1:'LAST YEAR...',l2:'the Santa run 🎅',y:560});return zD}
sh(0,(t,r)=>shotA(t,r,0));
// B: orbit around Dad in the gown as the Santas overtake him; FORGOT THE SUIT
sh(T('s1'),(t,r)=>{base(t,0);const zz=-6+t*1.6,zD=zz-2.2+r*.5;santaRun(t,{z0:-6,hide:i=>Math.abs(PK41[i].x+.4)<1.0&&Math.abs(zz+PK41[i].z-zD)<1.6});
 gw(DADG,t,{x:OX-.4,z:zD,face:r>2?'sleepy:frown':'wide:o',hy:Math.sin(t*2)*.25,lean:.15});
 const a=lerp(.7,-.4,eio(C(r/4.6)));cam3(t,[OX-.4+Math.sin(a)*5.8,2.9,zD+Math.cos(a)*5.8],[OX-.4,1.2,zD],50,.3);finish3(t);
 popTxt([540,1180],'FORGOT THE SUIT 😬',(r-1.4)/3.0,'#ffd23f',58)});
// C: this year: crane up past the SUIT PICK-UP tent to the arch, date chips
sh(T('h1'),(t,r)=>{base(t,2,'day');P(T3,{t,x:OX+1.6,z:-3+r*.6,ry:0,walk:t,face:'happy:smile'});
 const c=eio(C(r/3.6));cam3(t,mix3([OX-1.9,1.5,7.6],[OX+.6,3.6,10.4],c),mix3([OX-4.4,1.5,2.6],[OX-1.0,2.6,-6],c),48,.2);finish3(t);
 popTxt([540,1150],'RUN: SATURDAY 🎅',(r-.2)/1.9,'#ffffff',60);popTxt([540,1150],'PACKS: TOMORROW (FRI)',(r-2.0)/1.8,'#ffd23f',58)});
// D: tonight: you (Mum) on the doorstep text Memopai, kid next to her
sh(T('s2'),(t,r)=>{base(t,1,'night');const MX=OX-4.4,MZ=4.2;P(MUM41,{t,x:MX,z:MZ,ry:.6,hold:'phone',aR:-1.7,face:r>5.6?'happy:grin':'happy:smile'});
 P(KID41,{t,x:MX+1.1,z:MZ+.8,s:.72,ry:-.4,face:'happy:smile',hop:Math.abs(Math.sin(t*3))*.03});
 cam3(t,mix3([MX+3.0,1.8,MZ+4.6],[MX+2.2,1.7,MZ+3.4],eio(C(r/3))),[MX+.5,1.4,MZ+.2],46,.3);finish3(t,{birds:0});
 if(r>.8){chatPanel(C((r-.8)/.3));waBubble(870,720,640,"Tomorrow at 5, remind Dad: pick up the Santa suits 🎅",1,C((r-1.2)/.4),'21:58');
  if(r>4.6)waBubble(210,930,640,"✅ Got it! Friday · 17:00 · I'll remind Dad 🎅",0,C((r-4.6)/.35),'21:58')}
 steps3(1,C((r-.8)/.35),{labels:LBL})});
// E: Dad gets the invite, taps Accept
sh(T('s2b'),(t,r)=>{base(t,1,'night');const z=4.4,x=OX-2.6;P(DADN,{t,x,z,ry:.3,hold:'phone',aR:-1.5,face:r>.8?'happy:smile':'wide:o'});
 cam3(t,mix3([x+1.6,1.8,z+5.4],[x+1.0,1.7,z+4.4],eio(C(r/1.3))),[x+.2,1.5,z],46,.3);finish3(t,{birds:0});
 acceptCard(C(r/.25),C((r-.55)/.35))});
// F: Friday 17:00 dusk: ping on Dad's phone by the SUIT PICK-UP tent, he grabs a red pack
sh(T('s3'),(t,r)=>{base(t,2.6,'dusk');const x=OX-2.6,z=lerp(3.0,3.5,eio(C(r/1.0)));P(DADN,{t,x,z,ry:r<1.1?.4:-1.1,walk:r<1?t:null,hold:r<1.3?'phone':null,aR:r<1.3?-1.5:-.9,face:r>.4?'wide:open':'happy:smile'});packAt(DADN,r>1.3);
 cam3(t,mix3([x+3.6,1.6,z+4.4],[x+2.6,1.7,z+3.4],eio(C(r/2))),[x-.9,1.4,z-.6],48,.3);finish3(t,{birds:0});
 notif(720,C((r-.05)/.2)*(1-C((r-1.6)/.2)),'Memopai · Fri 17:00','🎅 Pick up the Santa suits!');
 popTxt([540,1150],'PING!',(r-.25)/1.1,'#25d366',72);steps3(2,C((r-.1)/.3),{labels:LBL})});
// G: Saturday: the pack runs again, Dad is a Santa now; Mum + kid cheer on the pavement; crane up
sh(T('s4'),(t,r)=>{base(t,0);packAt(DADN,0);const z0=santaRun(t,{z0:-6});const zD=z0+1.7;gw(DADS,t,{x:OX+.25,z:zD,face:'happy:grin',aR:-2.8});
 P(MUM41,{t,x:OX+3.6,z:zD+1.5,ry:-1.2,aR:-2.8,aL:-2.8,face:'happy:grin',hop:Math.abs(Math.sin(t*6))*.08});P(KID41,{t,x:OX+3.4,z:zD+2.6,s:.72,ry:-1.0,aR:-2.9,face:'happy:grin',hop:Math.abs(Math.sin(t*7))*.1});
 const c=eio(C(r/3.4));cam3(t,mix3([OX+.9,1.5,zD+4.4],[OX+1.4,4.4,zD+8.6],c),[OX+.3,1.2,zD-1],52,.3);finish3(t);
 popTxt([540,1150],'SANTA No. 501 ✅',(r-1.0)/2.4,'#ffd23f',62);steps3(3,C((r-.1)/.3),{labels:LBL})});
// H: callback: the dog trots in front of the pack in Dad's pink dressing gown
sh(T('p1'),(t,r)=>{base(t,0);const z0=santaRun(t,{z0:-6.5});const zD=z0+.4;gw(DADS,t,{x:OX+.6,z:zD,face:'happy:smile'});
 RGOWN.visible=true;rex(OX-.3,zD+1.4,0,t,{walk:t,s:1.3});
 cam3(t,mix3([OX+1.3,1.5,zD+5.2],[OX+.9,1.3,zD+4.5],eio(C(r/3))),[OX-.35,.85,zD+1.2],48,.3);finish3(t);
 popTxt([540,1150],'GOWN: TAKEN 🐶',(r-1.4)/2.0,'#ff9ac4',62)});
sh(T('cta'),(t,r)=>{USE3D=false;RGOWN.visible=false;capLow();endcard(t,r)});
// cover: front of the pack, Dad in the gown, arch behind
sh(1000,(t,r)=>{const zD=shotA(3.2,3.2,1);townLife(3.2,{snow:1,birds:0,cars:0});cam3(3.2,[OX+.8,2.1,zD+8.6],[OX+.3,1.15,zD-.4],54,0);townFX(3.2,MODE);grade(MODE,.4)});
