const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1450);return _b3t(s,o)};
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,540,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
// 2026-12-07 20:00 'IN THIS TOWN 2' #15: forget something = your HAIR grows (Grandpa: his BEARD) until you do it. Grandpa forgets Monday choir -> weekly recurring Memopai reminder.
const LBL=['Grandpa texts Memopai 💬','Mon 17:30: ping! ⏰','At choir ✅'];
function base(t,fz){begin3d('town');townLight(t,'night',fz)}
function finish3(t,o={}){townLife(t,Object.assign({snow:1,birds:0,smoke:1},o));townFX(t,'night');grade('night',.4)}
TOWN.children.forEach(ch=>{const p=ch.position;if((Math.abs(p.x-5.2)<.01&&Math.abs(p.z-5)<.01)||(Math.abs(p.x-2.2)<.01&&Math.abs(p.z-2)<.01))ch.visible=false});
// cast (new): GPA15 white beard + glasses + brown cardigan, kid NIKO, MUM15 curly, long-haired neighbour HORVAT, 3 carol singers
const GPA15=mkChar({shirt:0x7b4a32,pants:0x2f3640,hair:0xeeeeee,style:'bald',glasses:1,skin:0xe8b996,shoes:0x3a2814});addBeard(GPA15,0xf2f2f2);
const NIKO=mkChar({shirt:0x2e86c1,pants:0x34495e,hood:1,hair:0x5a3d24,style:'spiky',skin:0xc68e5e,shoes:0xffffff});
const MUM15=mkChar({shirt:0xc0392b,pants:0x2c3e50,skin:0x7a4a2e,shoes:0x222222});addCurly(MUM15,0x1a1a1a);
const HORV15=mkChar({shirt:0x222222,pants:0x1d2b4f,skin:0xf0c8a8,shoes:0x111111,mus:'#6b4a2e'});addLong(HORV15,0x6b4a2e);
const SING=[0x9b1b30,0x1e5f3a,0x9b1b30].map((c,i)=>mkChar({shirt:c,pants:c,skin:[0xf0c8a8,0x8d5a3b,0xe8b996][i],hair:[0xd4a017,0x111111,0x777777][i],style:['bun','side','pony'][i],shoes:0x222222}));
const SCARF=new THREE.Group();box(.62,.14,.42,0xd62839,0,0,0,SCARF);box(.14,.42,.06,0xd62839,.14,-.24,.2,SCARF);GPA15.body.add(SCARF);SCARF.position.set(0,1.52,0);SCARF.visible=false;
// ropes
const GB=mkRope(HAIRCOL.white,.72,.1,100),R1=mkRope(HAIRCOL.red,.3,.07),R3=mkRope(HAIRCOL.grey,.3,.07),R4=mkRope(HAIRCOL.black,.3,.07),RH=mkRope(HAIRCOL.brown,.36,.07,40);
const GX=OX-4.6,GZ=1.0;// Grandpa's gate (left pavement)
// beard laid ACROSS the road: chin -> ground -> along +x to the far kerb with a curl at the end
function beardAcross(t,len){const c=GPA15,a=new THREE.Vector3(0,.08,.25);c.hd.localToWorld(a);const pts=[[a.x,a.y,a.z],[a.x+.1,a.y*.5,a.z+.05],[a.x+.25,.04,a.z]];
 for(let i=1;i<=24;i++){const x=a.x+.25+i*.42;pts.push([x,.04,a.z+Math.sin(i*.7+t*1.5)*.18])}const e=pts[pts.length-1];for(let i=1;i<=8;i++){const an=i/8*PI*1.6;pts.push([e[0]+Math.sin(an)*.7,.04,e[2]+.7-Math.cos(an)*.7])}
 return ropeAlong(GB,pts,len,{t,sway:0})}
function gpaGate(t,o={}){P(GPA15,Object.assign({t,x:GX,z:GZ,ry:1.3,face:'sad:flat',hx:.15},o))}
// townsfolk dragging long hair: [char, rope, x, z0, dir, len]
const WK=[[T1,R1,OX+4.2,-14,1,6],[T3,R3,OX+4.4,-2,-1,7.5],[T4,R4,OX-4.2,-6,-1,5.5]];
function walkers(t,shr){WK.forEach(([c,R,x,z0,dir,L],i)=>{const z=z0+dir*((.8*t)%9);const k=shr?C((shr-i*.18)/.3):0;
 P(c,{t,x,z,ry:dir>0?0:PI,walk:t,face:k>.5?'happy:grin':'sad:o',hx:-.2,aR:k>.5?-2.5:null});hairTrail(c,R,lerp(L,-1,eio(k)),{t:t+i,anchor:'back'})})}
// A: OPENER. top-down drone over the snowy night town: walkers drag metres of hair; Grandpa's white beard lies across the whole road; lands on Grandpa
function shotA(t,r,still){base(t,0);walkers(t);gpaGate(t,{hy:Math.sin(t*1.3)*.2});beardAcross(t,14);
 P(NIKO,{t,x:OX+1.2,z:GZ+3.2,s:.72,ry:-1.9,face:'wide:open',aR:-2.4});P(MUM15,{t,x:OX+.4,z:GZ+4.3,ry:-1.9,face:'wide:o'});
 if(still)return;
 droneOpen(t,r,{dur:4.5,h:30,end:[OX+6.6,3.0,GZ+2.4],look:[GX+1.0,.6,GZ+1.0]});finish3(t,{cars:0});
 townTitle(C((r-.15)/3.8),{l1:'IN THIS TOWN...',l2:'forget = your hair grows 💇',y:560})}
sh(0,(t,r)=>shotA(t,r,0));
// B: kid line. low dolly past Niko + Mum on the far pavement; Niko shouts, points across; Grandpa + the beard over the road behind
sh(T('h0'),(t,r)=>{base(t,1);const k=eio(C(r/4.2));gpaGate(t,{face:r>2.6?'sad:o':'sleepy:flat'});beardAcross(t,14);walkers(t);
 P(NIKO,{t,x:OX+1.2,z:GZ+3.2,s:.72,ry:1.45,face:r<3.4?'wide:open':'sad:o',talk:r<3.6?t:0,aR:-1.7,zR:.4,hop:r<3.2?Math.abs(Math.sin(t*6))*.05:0});
 P(MUM15,{t,x:OX+.3,z:GZ+4.4,ry:1.3+Math.sin(t*1.2)*.1,face:r>2.2?'sad:flat':'wide:o',aR:r>2.0?-2.9:-.3,zR:r>2.0?-.5:.06});
 cam3(t,mix3([OX+5.4,1.7,GZ+3.7],[OX+4.7,1.6,GZ+3.5],k),[OX-3.6,1.0,GZ+1.6],54,.3);finish3(t,{cars:0});
 popTxt([540,640],"GRANDPA'S BEARD 🧔",(r-1.0)/2.8,'#ffd23f',54)});
// C: three Mondays: tracking backwards ahead of Grandpa shuffling home; the beard gets longer each week, he trips on Monday 3
sh(T('s1'),(t,r)=>{base(t,-8);const L=(T('s2')-T('s1'))/3,i=Math.min(2,Math.floor(r/L)),q=r-i*L;const z=-4-q*1.1;
 const trip=i==2?C((q-L*.45)/(L*.25))*(1-C((q-L*.8)/(L*.2))):0;
 P(GPA15,{t,x:OX-4.2,z,ry:PI,walk:trip>0?null:t,wsp:6,face:trip>.2?'wide:open':['sad:flat','sleepy:flat','sad:o'][i],lean:trip*.5,aL:trip?-1.6:null,aR:trip?-1.6:null,hx:.2});
 hairTrail(GPA15,GB,[2.5,6,11][i]+q*.4,{t,anchor:'chin',sway:.35});
 cam3(t,[OX-2.8+Math.sin(r*.5)*.4,3.0,z-7.0+i*.3],[OX-4.0,.8,z+1.8],52,.3);finish3(t,{cars:0});
 popTxt([540,620],['MONDAY 1 🧔','MONDAY 2 🧔','MONDAY 3 🧔'][i],(q-L*.05)/(L*.9),'#ffd23f',58)});
// D: Grandpa at his gate, phone out, texts Memopai -> chat panel: weekly recurring reminder + Memopai's reply
sh(T('s2'),(t,r)=>{base(t,GZ);gpaGate(t,{ry:.5,hold:'phone',aR:-1.4,face:r<1.0?'sad:flat':'happy:smile',hx:.25});beardAcross(t,14);
 P(NIKO,{t,x:GX+1.0,z:GZ+1.4,s:.72,ry:-.4,face:'happy:o',hop:Math.abs(Math.sin(t*4))*.03});
 cam3(t,mix3([GX+1.6,1.8,GZ+4.8],[GX+1.1,1.75,GZ+3.8],eio(C(r/3))),[GX+.2,1.5,GZ],46,.3);finish3(t,{cars:0});
 if(r>.6){chatPanel(C((r-.6)/.3));waBubble(870,710,620,'Every Monday at 17:30, remind me: choir 🎶',1,C((r-.85)/.4),'Sun 20:14');
  if(r>2.6)waBubble(210,900,640,'✅ Got it! Every Monday · 17:30 🔁',0,C((r-2.6)/.35),'20:14')}
 steps3(1,C((r-.6)/.35),{labels:LBL})});
// E: Monday 17:30: ping -> Grandpa's face lights up, scarf on, he turns and heads off (beard still long behind him)
sh(T('s3'),(t,r)=>{base(t,-2);const go=C((r-1.7)/1.2);
 P(GPA15,{t,x:GX+.4+go*.5,z:GZ-go*1.6,ry:lerp(.6,PI*.85,eio(C((r-1.6)/.5))),hold:r<1.7?'phone':null,aR:r<1.7?-1.5:null,walk:go>0?t:null,wsp:7,face:r>.9?'happy:grin':'wide:o',hop:r>.9&&r<1.7?Math.abs(Math.sin(t*8))*.05:0});
 SCARF.visible=r>1.4;hairTrail(GPA15,GB,11,{t,anchor:'chin'});
 cam3(t,mix3([GX+2.8,1.9,GZ+4.2],[GX+2.4,1.85,GZ+3.0],eio(C(r/2.8))),[GX+.4,1.4,GZ-.6],50,.3);finish3(t,{cars:0});
 notif(338,C((r-.3)/.25)*(1-C((r-1.75)/.2)),'Memopai · Mon 17:30','🎶 Choir at 18:00! (every Monday)');
 steps3(2,C((r-1.95)/.3),{labels:LBL})});
// F: the carol singers by the big town tree; Grandpa joins, starts singing -> the beard ZIPS back to a normal beard (BOING)
const TREEX=OX+5.6,TREEZ=-9;
sh(T('s4'),(t,r)=>{base(t,TREEZ);XTREE.visible=true;XTREE.position.set(TREEX+.6,0,TREEZ-1.6);XTREE.rotation.set(0,t*.1,0);XTREE.scale.setScalar(2.6);
 SING.forEach((c,i)=>P(c,{t,x:TREEX-1.6+i*1.1,z:TREEZ+.2-Math.abs(i-1)*.3,ry:-.15,face:'happy:open',talk:t+i,hx:-.12+Math.sin(t*2+i)*.06}));
 const arr=C(r/1.2),zip=eio(C((r-1.35)/.45));SCARF.visible=true;
 P(GPA15,{t,x:lerp(TREEX-6.2,TREEX-2.7,eio(arr)),z:TREEZ+.5,ry:arr<1?PI/2:.25,walk:arr<1?t:null,wsp:7,face:r>1.3?'happy:open':'happy:smile',talk:r>1.3?t:0,hop:zip>0&&zip<1?.12*Math.sin(zip*PI):0});
 hairTrail(GPA15,GB,lerp(9,-1.6,zip),{t,anchor:'chin',sway:.25});
 const k=eio(C(r/3.2));cam3(t,mix3([TREEX-2.4,2.3,TREEZ+7.8],[TREEX-1.9,2.1,TREEZ+6.4],k),[TREEX-1.5,1.2,TREEZ],50,.3);finish3(t,{cars:0});
 popTxt([540,560],'BOING!',(r-1.4)/.55,'#ffd23f',84);steps3(3,C((r-1.9)/.3),{labels:LBL})});
// G: drone pull-up over the night street: everyone's long hair zips back one by one, people cheer
sh(T('s5'),(t,r)=>{base(t,-4);walkers(t,r/2.2);gpaGate(t,{face:'happy:grin',aR:-2.4});SCARF.visible=true;GB.visible=false;
 const k=eio(C(r/3.1));cam3(t,mix3([OX+5,3.2,7],[OX+2.4,15,4],k),mix3([OX-1,1.2,-4],[OX,0,-5],k),58,.2);finish3(t,{cars:1});
 popTxt([540,640],'SHORT HAIR ✂️ EVERY STREET',(r-1.6)/1.4,'#ffd23f',50)});
// H: callback: Mr Horvat struts past with his long hair trailing; the short-haired neighbours freeze and stare; he flips his hair, proud
sh(T('p1'),(t,r)=>{base(t,-2);SCARF.visible=false;const z=-4.2+r*.85;
 P(HORV15,{t,x:OX+4.2,z,ry:0,walk:t,wsp:8,face:'happy:smile',hy:r>2.2?Math.sin((r-2.2)*9)*.35*(1-C((r-2.9)/.4)):0,aR:r>2.2&&r<3.2?-2.8:null,hop:Math.abs(Math.sin(t*8))*.03});hairTrail(HORV15,RH,3.2,{t,anchor:'back',sway:.45});
 P(T1,{t,x:OX+5.5,z:-4.6,ry:-PI*.75+r*.15,face:'wide:o',hx:-.1});P(T3,{t,x:OX+2.9,z:-5.2,ry:-PI*.7,face:'wide:o'});
 P(NIKO,{t,x:OX+2.4,z:-3.6,s:.72,ry:.3,face:r>2.4?'happy:grin':'wide:o',hop:r>2.4?Math.abs(Math.sin(t*8))*.06:0,aR:r>2.4?-2.6:-.3});
 const k=eio(C(r/3.6));cam3(t,mix3([OX+1.6,2.3,z+5.6],[OX+2.0,2.1,z+4.6],k),[OX+3.9,.9,z-.2],54,.25);finish3(t,{cars:0});
 popTxt([540,620],"THAT'S JUST HIS HAIR 🎸",(r-2.0)/1.7,'#ffffff',54)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: high three-quarter view: Grandpa at his gate, white beard across the whole snowy road, walkers dragging hair
sh(1000,(t,r)=>{shotA(3.0,3.5,1);townLife(3.0,{snow:1,birds:0,cars:0});cam3(3.0,[OX+3.0,2.9,GZ+2.6],[GX+.9,1.75,GZ+1.0],66,0);CAM.up.set(0,1,0);townFX(3.0,'night');grade('night',.36)});
