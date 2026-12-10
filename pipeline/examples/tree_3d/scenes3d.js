const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800,MODE='dusk';
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1450);return _b3t(s,o)};
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,560,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
// voice-note bubble (green, right) with play button, animated waveform, duration + typed transcript card under it
function voiceNote(a,play,t){if(a<=0)return;UI();X.save();X.globalAlpha=a;const x=290,y=710,w=580,h=120;rr(x,y,w,h,30,'#dcf8c6',0);
 X.fillStyle='#128c7e';X.beginPath();X.arc(x+62,y+60,36,0,7);X.fill();X.fillStyle='#fff';X.beginPath();X.moveTo(x+52,y+42);X.lineTo(x+52,y+78);X.lineTo(x+80,y+60);X.closePath();X.fill();
 for(let i=0;i<24;i++){const on=i/24<play,k=on?1+.18*Math.sin(t*14+i):1,hh=(10+Math.abs(Math.sin(i*1.7)*30+Math.sin(i*.6)*10))*k;rr(x+118+i*16,y+60-hh/2,8,hh,4,on?'#128c7e':'#9bbfa5',0)}
 txt('0:05 🎙️',x+w-70,y+110,22,'#5b7a63',0,'700 ');
 if(play>.15){X.globalAlpha=a*C((play-.15)/.3);rr(230,y+150,640,150,26,'#ffffff',0);txt('“Saturday 10:00, remind Dad:',550,y+212,32,'#333',0,'italic 700 ');txt('buy the Christmas tree 🎄”',550,y+262,32,'#333',0,'italic 700 ')}
 X.restore()}
function acceptCard(a,tap){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.35)';X.fillRect(0,0,1080,1920);const y=520+(1-eo(a))*80;
 X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=34;rr(200,y,680,560,54,'#ffffff',0);X.shadowColor='transparent';avatar(540,y+105,56,4);
 txt('Memopai',540,y+205,40,'#128c7e',0,'900 ');txt('Mum wants me to remind you:',540,y+262,32,'#333',0,'600 ');txt('🎄 Saturday · 10:00',540,y+318,38,'#111',0,'800 ');txt('Buy the Christmas tree',540,y+364,34,'#555',0,'600 ');
 const done=tap>.5,bx=540,by=y+460;rr(bx-200,by-46,400,92,46,done?'#e7f7ee':'#25d366',0);txt(done?'✓ Accepted':'Accept',bx,by+12,40,done?'#128c7e':'#ffffff',0,'900 ');
 if(tap>0&&tap<1){X.globalAlpha=a*(1-tap);X.strokeStyle='#25d366';X.lineWidth=8;X.beginPath();X.arc(bx+40,by,30+tap*90,0,7);X.stroke()}
 X.globalAlpha=a;rr(380,y-70,320,64,32,'#ffd23f',0);txt("👨 Dad's phone",540,y-27,32,'#1d1d2b',0,'900 ');X.restore()}
const LBL=['Voice note to Memopai 💬','Sat 10:00: ping! ⏰','Tree bought ✅'];
function base(t,fz){window._ft=t;begin3d('town');townLight(t,MODE,fz);snowGround(1);BOOKDROP.visible=false;standLights(t)}
function finish3(t,o={}){townLife(t,Object.assign({snow:1,motes:0,birds:0,smoke:1},o));townFX(t,MODE);grade(MODE,.5)}
TOWN.children.forEach(ch=>{const p=ch.position;if((Math.abs(p.x-5.2)<.01&&Math.abs(p.z-5)<.01)||(Math.abs(p.x-2.2)<.01&&Math.abs(p.z-2)<.01))ch.visible=false});
POSTBOX.visible=false;DANCESIGN.visible=false;
const SX=OX+4.4,SZ=3.4;              // tree lot (world)
const DX=OX-2.9;                     // Dad's shuffle line (left pavement)
const WK=[[T1,OX+1.5,-6,PI,1],[T3,OX+2.4,2,0,-1],[T4,OX-4.0,-12,PI,1],[NEIGH,OX-1.6,-16,PI,1]];
function walkers(t,k){WK.forEach(([c,x,z0,ry,s],i)=>{const kk=k!=null?C((k-i*.2)/.25):0;const z=z0+s*((.45*t)%8);
 if(kk<.5){P(c,{t,x,z,ry,walk:t+i,wsp:12,face:'sleepy:flat'});treeify(c,1,t+i)}else{P(c,{t,x,z,ry,walk:t+i,wsp:7,face:'happy:smile'});treeify(c,0)}})}
function dadTree(t,z,o={}){P(DAD40,Object.assign({t,x:DX,z,ry:0,walk:t,wsp:13,face:'sleepy:flat'},o));treeify(DAD40,o.k??1,t,{dim:o.dim||0})}
// A: OPENER top-down drone over the snowy dusk town full of walking Christmas trees; lands low beside Dad-tree shuffling along
function shotA(t,r,still){base(t,0);walkers(t);const z=2.2-((t*.45)%6);dadTree(t,z);
 P(SELL40,{t,x:SX-.2,z:SZ-1.6,ry:-.6,face:'happy:smile'});
 if(still)return;
 droneOpen(t,r,{dur:4.8,h:30,end:[DX+5.4,1.6,z+5.4],look:[DX-.2,1.2,z+.2]});finish3(t,{cars:0});
 townTitle(C((r-.15)/4.2),{l1:'IN THIS TOWN...',l2:'forget = become a tree 🎄',y:560})}
sh(0,(t,r)=>shotA(t,r,0));
// B: kid line: side tracking shot, Dad-tree shuffles along the pavement, the boy runs in pointing
sh(T('h0'),(t,r)=>{base(t,1);walkers(t);const z=lerp(3.2,-1.6,r/5.0);
 dadTree(t,z,{face:r>2.6?'sleepy:flat':'wide:o',hy:Math.sin(t*1.2)*.3});
 const run=C(r/1.5);P(KID40,{t,x:DX+.9,z:z+lerp(3.4,1.3,eo(run)),s:.72,ry:lerp(PI,PI*1.25,run),walk:run<1?t:null,wsp:10,face:'wide:open',talk:r<3.4?t:0,aR:r>1.2?-1.6:null,zR:.6});
 cam3(t,[DX+5.0,1.7,z+1.0],[DX+.1,1.3,z+.4],54,.3);finish3(t,{cars:0});
 popTxt([540,1180],'FORGOT THE TREE 🎄',(r-1.6)/2.4,'#ffd23f',58)});
// C: two weeks, no tree: orbit close-up on Dad-tree blinking; the boy reaches up to hang a bauble on him
sh(T('s1'),(t,r)=>{base(t,1);const z=.6;dadTree(t,z,{walk:null,face:r>1.6?'sleepy:frown':'sleepy:flat',ry:.25});
 P(KID40,{t,x:DX+1.0,z:z+.7,s:.72,ry:-1.2,aR:-2.4,face:'happy:smile'});
 const a=.75-r*.16;cam3(t,[DX+Math.sin(a)*5.4,1.9,z+Math.cos(a)*5.4],[DX-.35,1.35,z],44,.25);finish3(t,{cars:0});
 popTxt([540,1180],'2 WEEKS. JUST DAD 🎄',(r-.6)/2.6,'#ffd23f',58)});
// D: Mum on the doorstep records a voice note to Memopai (boy next to her, Dad-tree blinking behind)
sh(T('s2'),(t,r)=>{base(t,1);const MX=OX-4.6,MZ=1.4;P(MUM40,{t,x:MX,z:MZ,ry:.6,hold:'phone',aR:-1.7,face:r>4.6?'happy:grin':'happy:smile',talk:r>1&&r<3.2?t:0});
 P(KID40,{t,x:MX+1.2,z:MZ+.9,s:.72,ry:-.5,face:'happy:smile',hop:Math.abs(Math.sin(t*3))*.03});dadTree(t,MZ-1.4,{walk:null,ry:.4});
 cam3(t,mix3([MX+3.0,1.8,MZ+4.6],[MX+2.4,1.7,MZ+3.6],eio(C(r/3))),[MX+.5,1.4,MZ+.2],46,.3);finish3(t,{cars:0});
 if(r>.9){chatPanel(C((r-.9)/.3));voiceNote(C((r-1.1)/.3),C((r-1.4)/2.0),t);
  if(r>4.3)waBubble(210,1060,620,"✅ Got it! Sat · 10:00 · I'll remind Dad 🎄",0,C((r-4.3)/.35),'19:40')}
 steps3(1,C((r-.9)/.35),{labels:LBL})});
// E: Dad-tree gets the invite on his phone, taps Accept
sh(T('s2b'),(t,r)=>{base(t,0);const z=1.0;dadTree(t,z,{walk:null,hold:'phone',aR:-1.5,face:r>1.0?'happy:smile':'wide:o'});
 cam3(t,mix3([DX+1.6,1.8,z+5.6],[DX+1.0,1.7,z+4.6],eio(C(r/1.4))),[DX+.2,1.5,z],46,.3);finish3(t,{cars:0});
 acceptCard(C(r/.25),C((r-.55)/.35))});
// F: Saturday 10:00: Dad-tree's phone pings near the glowing tree lot
sh(T('s3'),(t,r)=>{base(t,SZ);const z=SZ+.4,x=SX-2.3;P(DAD40,{t,x,z,ry:-.4,hold:'phone',aR:-1.5,face:r>.5?'wide:open':'sleepy:flat'});treeify(DAD40,1,t);P(SELL40,{t,x:SX+.6,z:SZ+1.9,ry:-1.2,face:'happy:smile'});
 cam3(t,mix3([x-1.8,1.6,z+5.8],[x-1.2,1.8,z+4.6],eio(C(r/1.6))),[x+.6,1.5,z-.4],48,.3);finish3(t,{cars:0});
 notif(600,C((r-.05)/.2)*(1-C((r-1.9)/.2)),'Memopai · Sat 10:00','🎄 Buy the Christmas tree!');
 popTxt([540,1100],'PING!',(r-.3)/1.2,'#25d366',70);steps3(2,C((r-.1)/.3),{labels:LBL})});
// G: the tree lot: seller hands him a netted tree -> POOF, tree costume gone -> Dad walks off carrying a real tree
sh(T('s4'),(t,r)=>{base(t,SZ);const x0=SX-1.9,z0=SZ+1.9,off=r>1.0,wf=C((r-1.3)/1.6);
 const x=lerp(x0,x0+.6,wf),z=lerp(z0,z0+2.0,wf);
 P(DAD40,{t,x,z,ry:off?lerp(1.2,.3,C((r-1.1)/.4)):1.2,walk:wf>0?t:null,face:off?'happy:grin':'happy:smile',aR:off?-2.6:-1.0});
 treeify(DAD40,off?0:1,t);P(SELL40,{t,x:x0+1.3,z:z0-.2,ry:-1.6,aR:r<1?-1.2:null,face:'happy:smile'});
 if(!off){XTREE40.visible=true;XTREE40.position.set(lerp(x0+1.0,x0+.55,C(r/.8)),0,z0-.1);XTREE40.rotation.set(0,0,0);XTREE40.scale.setScalar(.95)}else xtreeCarry(DAD40,C((r-1.0)/.5));
 poof(0,x0,1.1,z0,(r-.95)/.8);
 cam3(t,mix3([x0+3.8,1.9,z0+6.4],[x0+2.2,1.8,z0+7.6],eio(C(r/2.8))),[x0-.6,1.35,z0+.4],46,.3);finish3(t,{cars:0});
 popTxt([540,1180],'DAD AGAIN ✅',(r-1.3)/1.5,'#ffd23f',62);steps3(3,C((r-.15)/.3),{labels:LBL})});
// H: drone pull-up over the street: townsfolk-trees pop back into people one by one
sh(T('s5'),(t,r)=>{base(t,-6);const k=r/2.4;walkers(t,k);P(DAD40,{t,x:OX-1.2,z:2,ry:PI*.85,walk:t,face:'happy:smile'});xtreeCarry(DAD40,1);
 const c=eio(C(r/3.0));cam3(t,mix3([OX+1.5,3.0,7.5],[OX+1.2,10,4],c),mix3([OX,1.4,-6],[OX,0,-8],c),58,.2);finish3(t,{cars:1});
 WK.forEach(([ch,x,z0,ry,s],i)=>{const z=z0+s*((.45*t)%8);poof(1+i,x,1.2,z,(k-i*.2-.1)/.3)})});
// I: callback: the tree seller at his lot; one of his 'trees' gets up and shuffles off (feet + smirking face), seller shouts
sh(T('p1'),(t,r)=>{base(t,SZ);P(SELL40,{t,x:SX-1.25,z:SZ+2.6,ry:.5+(r>2.4?.4:0),face:r>2.4?'angry:shout':'sleepy:flat',aR:r>2.4?-2.2:null,shake:r>2.4&&r<3.2?.03:0});
 const go=C((r-1.0)/3.0);P(T3,{t,x:SX+.1+go*.2,z:SZ+.6+go*2.0,ry:.1,walk:go>0?t:null,wsp:13,face:r>1.2?'happy:smirk':'sleepy:flat'});treeify(T3,1,t);
 cam3(t,mix3([SX-.5,2.0,SZ+10.5],[SX-.8,1.9,SZ+9.3],eio(C(r/4))),[SX-.15,1.3,SZ+1.8],48,.25);finish3(t,{cars:0});
 popTxt([540,1180],'NOT PAID FOR 😤',(r-2.4)/2.2,'#ff9a9a',60)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: high three-quarter over the dusk street: walking blinking trees + Dad-tree in front
sh(1000,(t,r)=>{shotA(3.1,3.5,1);dadTree(3.1,1.4);townLife(3.1,{snow:1,birds:0,cars:0});cam3(3.1,[DX+3.0,2.5,1.4+4.6],[DX+.1,1.3,0.6],52,0);CAM.up.set(0,1,0);townFX(3.1,MODE);grade(MODE,.4)});
