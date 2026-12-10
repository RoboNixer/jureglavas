const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800,MODE='morning';
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1450);return _b3t(s,o)};
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,560,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
function acceptCard(a,tap,who){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.35)';X.fillRect(0,0,1080,1920);const y=520+(1-eo(a))*80;
 X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=34;rr(200,y,680,560,54,'#ffffff',0);X.shadowColor='transparent';avatar(540,y+105,56,4);
 txt('Memopai',540,y+205,40,'#128c7e',0,'900 ');txt('Mum wants me to remind you:',540,y+262,32,'#333',0,'600 ');txt('📮 Tomorrow · 8:00',540,y+318,38,'#111',0,'800 ');txt('Post the Christmas cards',540,y+364,34,'#555',0,'600 ');
 const done=tap>.5,bx=540,by=y+460;rr(bx-200,by-46,400,92,46,done?'#e7f7ee':'#25d366',0);txt(done?'✓ Accepted':'Accept',bx,by+12,40,done?'#128c7e':'#ffffff',0,'900 ');
 if(tap>0&&tap<1){X.globalAlpha=a*(1-tap);X.strokeStyle='#25d366';X.lineWidth=8;X.beginPath();X.arc(bx+40,by,30+tap*90,0,7);X.stroke()}
 X.globalAlpha=a;rr(380,y-70,320,64,32,'#ffd23f',0);txt(who,540,y-27,34,'#1d1d2b',0,'900 ');X.restore()}
// 2026-12-10 12:00 'IN THIS TOWN' #20: forget something = you walk BACKWARDS, beeping. Dad + Gran forgot the Christmas cards -> ONE message reminds both (each taps Accept) -> 8:00 two pings -> cards posted -> forwards again. Callback: the dance school's moonwalk class is empty.
const LBL=['Mum texts Memopai 💬','8:00: ping! Ping! ⏰','Cards posted ✅'];
function base(t,fz){window._ft=t;begin3d('town');townLight(t,MODE,fz);snowGround(1);BOOKDROP.visible=false}
function finish3(t,o={}){townLife(t,Object.assign({snow:1,motes:0,birds:1,smoke:1},o));townFX(t,MODE);grade(MODE,.5)}
TOWN.children.forEach(ch=>{const p=ch.position;if((Math.abs(p.x-5.2)<.01&&Math.abs(p.z-5)<.01)||(Math.abs(p.x-2.2)<.01&&Math.abs(p.z-2)<.01))ch.visible=false});
const PBX=OX-3.6,PBZ=4.2;            // post box (world)
const DX=OX-2.9;                     // Dad's reversing line (left pavement edge)
// townsfolk reversing: [char, x, z0, facing ry, moves dz sign]; k (0..1) = they stop beeping one by one and turn to walk forwards
const WK=[[T1,OX+1.5,-6,0,-1],[T3,OX+4.0,2,PI,1],[T4,OX-4.0,-12,PI,1],[NEIGH,OX+2.6,-16,0,-1]];
function walkers(t,k){WK.forEach(([c,x,z0,ry,s],i)=>{const kk=k!=null?C((k-i*.2)/.25):0;const z=z0+s*((.5*t)%8);
 if(kk<.5)backP(c,{t,x,z,ry,dir:[0,0],walk:t+i,wsp:7});else{P(c,{t,x,z,ry:ry+PI,walk:t+i,wsp:7,face:'happy:smile'});beacon(c,0)}})}
function dadRev(t,z,o={}){return backP(DAD36,Object.assign({t,x:DX,z,ry:0,dir:[0,0],walk:t,wsp:8,aL:-1.15,aR:-1.15},o))}
// A: OPENER top-down drone over the snowy morning town: everyone reversing with flashing beacons; lands low beside Dad reversing past the post box, cards in hand
function shotA(t,r,still){base(t,0);walkers(t);
 const z=PBZ+2.6-((t*.55)%6);dadRev(t,z);cardsIn(DAD36);
 backP(GRAN36,{t,x:OX+3.4,z:-2+((t*.4)%5),ry:PI,dir:[0,0],walk:t+.5,wsp:7,aL:-1.1,aR:-1.1});
 if(still)return;
 droneOpen(t,r,{dur:4.6,h:30,end:[DX+5.6,1.5,PBZ+5.6],look:[DX-.2,1.1,PBZ+.4]});finish3(t,{cars:0});
 beepTxt([DX,2.6,z],t,0);beepTxt([OX+3.4,2.6,-2+((t*.4)%5)],t,.5);
 townTitle(C((r-.15)/4.0),{l1:'IN THIS TOWN...',l2:'forget = walk backwards ⏪',y:560})}
sh(0,(t,r)=>shotA(t,r,0));
// B: kid line. Side tracking shot: Dad reverses along the pavement right past the post box (cards in hand); Ella runs in from the right shouting, pointing at him
sh(T('h0'),(t,r)=>{base(t,PBZ);walkers(t);const z=lerp(PBZ+3.2,PBZ-2.6,r/5.0);
 dadRev(t,z,{face:r>3?'sleepy:flat':'wide:o',hy:Math.sin(t*1.2)*.3});cardsIn(DAD36);
 const run=C(r/1.5);P(ELLA,{t,x:DX-.7,z:z+lerp(3.2,1.3,eo(run)),s:.72,ry:lerp(PI,PI*.72,run),walk:run<1?t:null,wsp:10,face:'wide:open',talk:r<4.6?t:0,aR:r>1.2?-1.6:null,zR:-.6});
 cam3(t,[DX+4.9,1.6,z+.8],[DX-.1,1.2,z+.3],54,.3);finish3(t,{cars:0});
 beepTxt([DX,2.5,z],t,0);popTxt([540,1180],'FORGOT THE CARDS 💌',(r-2.4)/2.6,'#ffd23f',58)});
// C: 40 cards still in his coat (orbit close-up as he reverses) -> Gran reversing out of the bakery corner with her cards, bumps into a lamp post
sh(T('s1'),(t,r)=>{base(t,PBZ);const L=(T('s2')-T('s1'))/2,i=r<L?0:1,q=r-i*L;
 if(i==0){const z=PBZ-1.0-q*.4;dadRev(t,z,{face:'sleepy:flat'});cardsIn(DAD36,{s:1.25});const a=.5+q*.25;cam3(t,[DX+Math.sin(a)*3.6,1.75,z+Math.cos(a)*3.6],[DX,1.45,z],44,.25);finish3(t,{cars:0});popTxt([540,1180],'40 CARDS 💌',(q-.1)/(L*.95),'#ffd23f',62)}
 else{const gx=OX+3.6,z=lerp(-3.4,-1.6,C(q/1.0)),bump=C((q-1.0)/.25)*(1-C((q-1.35)/.3));backP(GRAN36,{t,x:gx,z,ry:PI,dir:[0,0],walk:q<1.0?t:null,wsp:7,face:bump>0?'wide:open':'wide:o',shake:bump*.04});
  CARDS.visible=true;GRAN36.g.updateMatrixWorld(true);const v=new THREE.Vector3(0,1.05,.38);GRAN36.g.localToWorld(v);CARDS.position.copy(v);CARDS.rotation.set(0,PI,0);CARDS.scale.setScalar(1);
  cam3(t,mix3([gx-4.0,1.7,z-5.0],[gx-3.3,1.6,z-4.2],eio(C(q/1.5))),[gx,1.4,z],46,.3+bump);finish3(t,{cars:0});beepTxt([gx,2.5,z],t,.3);popTxt([540,1180],'GRAN TOO 👵',(q-.1)/(L*.95),'#ff9a9a',62)}});
// D: Mum on her doorstep texts Memopai ONE message for both of them (Ella next to her)
sh(T('s2'),(t,r)=>{base(t,1);const MX=OX-4.8,MZ=1.2;P(MUM36,{t,x:MX,z:MZ,ry:.6,hold:'phone',aR:-1.5,face:r>4.2?'happy:grin':'happy:smile'});
 P(ELLA,{t,x:MX+1.3,z:MZ+.9,s:.72,ry:-.5,face:'happy:smile',hop:Math.abs(Math.sin(t*3))*.03});
 cam3(t,mix3([MX+3.0,1.8,MZ+4.6],[MX+2.4,1.7,MZ+3.6],eio(C(r/3))),[MX+.5,1.4,MZ+.2],46,.3);finish3(t,{cars:0});
 if(r>.9){chatPanel(C((r-.9)/.3));
  if(r>1.2)waBubble(870,720,620,'Tomorrow at 8:00, remind Dad + Gran: post the Christmas cards 📮',1,C((r-1.2)/.4),'Thu 18:40');
  if(r>3.9)waBubble(210,950,620,"✅ Got it! Tomorrow · 8:00 · Dad + Gran 👥",0,C((r-3.9)/.35),'18:40')}
 steps3(1,C((r-.9)/.35),{labels:LBL})});
// E: both get the invite: Dad and Gran side by side on the pavement (still reversing), each taps Accept
sh(T('s2b'),(t,r)=>{base(t,0);const z=1.0;dadRev(t,z,{hold:'phone',aR:-1.5,aL:-.3,walk:null});backP(GRAN36,{t,x:DX+1.4,z:z+.3,ry:-.2,dir:[0,0],hold:'phone',aR:-1.5,aL:-.3,face:'happy:smile'});
 cam3(t,mix3([DX+1.8,1.7,z+6.2],[DX+1.1,1.6,z+5.4],eio(C(r/1.4))),[DX+.7,1.45,z],46,.3);finish3(t,{cars:0});
 const two=r>.68;acceptCard(C(r/.25),two?C((r-1.0)/.3):C((r-.3)/.3),two?'👵 Gran':'👨 Dad')});
// F: next morning, 8:00: ping! ping! Both phones light up; they read them (beacons still flashing)
sh(T('s3'),(t,r)=>{base(t,PBZ-1);const z=PBZ-1.2;dadRev(t,z,{hold:'phone',aR:-1.5,aL:-.3,walk:null,face:r>.5?'wide:open':'sleepy:flat'});backP(GRAN36,{t,x:DX+1.5,z:z-.2,ry:-.3,dir:[0,0],hold:'phone',aR:-1.5,aL:-.3,face:r>.9?'wide:open':'sleepy:flat'});
 cam3(t,mix3([DX+3.2,1.6,z+6.2],[DX+2.0,1.7,z+5.0],eio(C(r/1.6))),[DX+.7,1.5,z],46,.3);finish3(t,{cars:0});
 notif(338,C((r-.05)/.2)*(1-C((r-1.5)/.2)),'Memopai · 8:00','📮 Post the Christmas cards!');
 popTxt([380,1000],'PING!',(r-.3)/1.2,'#25d366',64);popTxt([700,1000],'PING!',(r-.75)/1.0,'#25d366',64);steps3(2,C((r-.1)/.3),{labels:LBL})});
// G: the post box: both stacks fly into the slot -> beacons POOF off -> they turn round and walk FORWARDS toward camera, smiling
sh(T('s4'),(t,r)=>{base(t,PBZ);const fl=C((r-.2)/.8),off=r>1.05,tw=C((r-1.3)/.5),wf=C((r-1.6)/1.3);
 const dz=PBZ+.9+wf*1.8;
 if(!off)backP(DAD36,{t,x:PBX+.9,z:PBZ+.5,ry:-PI/2,dir:[0,0],aR:-1.3,aL:-.3,face:'happy:smile'});else{P(DAD36,{t,x:PBX+.9,z:lerp(PBZ+.5,dz,wf),ry:lerp(-PI/2,0,eo(tw)),walk:wf>0?t:null,face:'happy:grin'});beacon(DAD36,0)}
 if(!off)backP(GRAN36,{t,x:PBX+.2,z:PBZ+1.2,ry:PI,dir:[0,0],aR:-1.3,aL:-.3,face:'happy:smile'});else{P(GRAN36,{t,x:lerp(PBX+.2,PBX-.4,wf),z:lerp(PBZ+1.2,dz+.2,wf),ry:lerp(PI,0,eo(tw)),walk:wf>0?t:null,wsp:7,face:'happy:grin'});beacon(GRAN36,0)}
 cardsTo(fl,[PBX+.7,1.25,PBZ+.6],[PBX,1.18,PBZ+.32]);
 poof(0,PBX+.9,2.6,PBZ+.5,(r-1.0)/.8);poof(1,PBX+.2,2.5,PBZ+1.2,(r-1.05)/.8);
 cam3(t,mix3([PBX+4.4,1.8,PBZ+6.0],[PBX+3.4,1.6,PBZ+7.0],eio(C(r/2.8))),[PBX+.4,1.35,PBZ+.9],46,.3);finish3(t,{cars:0});
 popTxt([540,1180],'FORWARDS AGAIN ✅',(r-1.4)/1.4,'#ffd23f',58);steps3(3,C((r-.15)/.3),{labels:LBL})});
// H: drone pull-up over the street: the townsfolk's beacons pop off one by one, they turn round and walk forwards
sh(T('s5'),(t,r)=>{base(t,-6);const k=r/2.4;walkers(t,k);P(DAD36,{t,x:OX-1.2,z:2,ry:PI*.85,walk:t,face:'happy:smile'});
 const c=eio(C(r/3.0));cam3(t,mix3([OX+5,3.0,6],[OX+2.6,10,4],c),mix3([OX,1.4,-6],[OX,0,-8],c),58,.2);finish3(t,{cars:1});
 WK.forEach(([ch,x,z0,ry,s],i)=>{const z=z0+s*((.5*t)%8);poof(2+i,x,2.4,z,(k-i*.2-.1)/.3)})});
// I: callback: the dance school: the teacher alone by the 'MOONWALK CLASS TODAY!' board, moonwalking sadly back and forth to nobody
sh(T('p1'),(t,r)=>{base(t,-3);const TX=OX-5.2,TZ=-1.6,sw=Math.sin(t*1.4);
 backP(TEACH36,{t,x:TX,z:TZ+sw*.7,ry:0,dir:[0,0],walk:t,wsp:6,beacon:0,face:r>2.2?'angry:flat':'sleepy:flat',aL:-.3,aR:-.3,zL:-.5,zR:.5});
 cam3(t,mix3([TX+5.6,1.6,TZ+4.4],[TX+4.6,1.5,TZ+3.6],eio(C(r/4))),[TX-.4,1.4,TZ-.6],48,.25);finish3(t,{cars:0});
 popTxt([540,1180],'STUDENTS: 0 😤',(r-1.6)/2.6,'#ff9a9a',60)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: high three-quarter over the street: reversing beacon people + Dad with his cards past the post box
sh(1000,(t,r)=>{shotA(3.1,3.5,1);townLife(3.1,{snow:1,birds:1,cars:0});cam3(3.1,[DX+6.5,4.2,PBZ+8.5],[DX+.6,1.0,PBZ-1.0],52,0);CAM.up.set(0,1,0);townFX(3.1,MODE);grade(MODE,.4)});
