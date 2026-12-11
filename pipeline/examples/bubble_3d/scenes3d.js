const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800,MODE='day';
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1450);return _b3t(s,o)};
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,600,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
// time-jump chip: '12:00 → 12:40' (the relative reminder shown as a clock jump)
function timeJump(p,a='12:00',b='12:40'){if(p<=0||p>=1)return;UI();X.save();const k=spring(C(p*2));X.globalAlpha=1-C((p-.85)/.15);X.translate(540,1250);X.scale(.6+.4*k,.6+.4*k);
 rr(-250,-58,500,116,58,'#ffffff',0);txt(a,-130,20,52,'#9aa3ad',0,'900 ');txt('→',0,20,52,'#25d366',0,'900 ');txt(b,135,20,52,'#111',0,'900 ');X.restore()}
const LBL=['He texts Memopai 💬','40 min later: ping! ⏰','Washing out ✅'];
function base(t,fz){window._ft=t;begin3d('town');townLight(t,MODE,fz);snowGround(0);BOOKDROP.visible=false;TREESTAND.visible=false;laundSpin(t);hideBubbles()}
function pre(t,p,l,f,w,k=1){p=[l[0]+(p[0]-l[0])*k,l[1]+(p[1]-l[1])*k+(k-1)*.6,l[2]+(p[2]-l[2])*k];window._pc=[t,p,l,f,w];CAM.position.set(p[0],p[1],p[2])}
function finish3(t,o={}){if(window._pc){cam3(...window._pc);window._pc=null}townLife(t,Object.assign({snow:0,motes:1,birds:1,smoke:1},o));townFX(t,MODE);grade(MODE,.45)}
TOWN.children.forEach(ch=>{const p=ch.position;if((Math.abs(p.x-5.2)<.01&&Math.abs(p.z-5)<.01)||(Math.abs(p.x-2.2)<.01&&Math.abs(p.z-2)<.01))ch.visible=false});
POSTBOX.visible=false;DANCESIGN.visible=false;
const LX=OX+4.55,LZ=3.1;            // laundrette front (world x of the facade, window centre z)
const BL=OX-2.6;                     // Marko's rolling line (left side of the road)
// townsfolk rolling in bubbles along the road
const WK=[[T1,OX+1.4,-4,PI,1],[T3,OX+2.2,3,0,-1],[T4,OX-1.0,-12,PI,1],[NEIGH,OX-1.9,-18,PI,1],[T2,OX+.6,-24,0,-1]];
function rollers(t,k){WK.forEach(([c,x,z0,ry,s],i)=>{const kk=k!=null?C((k-i*.18)/.2):0;const d=(1.1*t+i*2.3)%10,z=z0-s*d;
 if(kk<.5){P(c,{t,x:x+Math.sin(t*1.3+i)*.3,z,ry,walk:t+i,wsp:15,face:i%2?'wide:o':'sleepy:frown'});bubble(c,1,t+i,{roll:d})}
 else{P(c,{t,x,z,ry,walk:t+i,wsp:7,face:'happy:smile'})}})}
function markoBub(t,x,z,o={}){P(BRO49,Object.assign({t,x,z,ry:0,walk:t,wsp:15,face:'wide:o'},o));bubble(BRO49,o.k??1,t,{roll:o.roll||0,bonk:o.bonk,bx:o.bx})}
// A: OPENER top-down drone over a sunny town full of people rolling in soap bubbles; lands low beside Marko's bubble rolling toward camera
function shotA(t,r,still){base(t,0);const z=4.2-((t*1.1)%7);
 rollers(t);markoBub(t,BL,z,{roll:t*1.1});
 P(KID3,{t,x:OX+3.6,z:-1.5,ry:-1.2,face:'happy:grin',aR:-2.4});
 if(still)return;droneOpen(t,r,{dur:5.0,h:30,end:[BL+4.6,1.7,z+5.6],look:[BL-.1,1.2,z+.2]});finish3(t,{cars:0});
 townTitle(C((r-.15)/4.6),{l1:'IN THIS TOWN...',l2:'forget = soap bubble',y:560})}
sh(0,(t,r)=>shotA(t,r,0));
// B: kid line: Marko's bubble rolls past the laundrette; his niece runs out of the door pointing; tracking side shot
sh(T('h0'),(t,r)=>{base(t,1);const z=lerp(5.2,.2,r/4.4),x=OX+2.5;
 pre(t,[OX-3.6,1.8,z+.6],[x+.6,1.3,z-.4],50,.3,1.3);
 rollers(t);markoBub(t,x,z,{ry:PI,roll:r*1.2,face:r>2.4?'sleepy:frown':'wide:o',hy:Math.sin(t*2)*.3});
 const run=C(r/1.5);P(KID49,{t,x:LX-.5-run*.5,z:lerp(4.7,z+1.6,eo(run)),s:.72,ry:lerp(-PI/2,-PI*.85,run),walk:run<1?t:null,wsp:10,face:'wide:open',talk:r<3.4?t:0,aR:r>1.2?-1.6:null});
 finish3(t,{cars:0});popTxt([540,1180],'FORGOT HIS WASHING',(r-1.6)/2.6,'#ffd23f',58)});
// C: three days: the bubble rolls into a lamp post, BONK, bounces back, rolls in again
sh(T('s1'),(t,r)=>{base(t,1);const PZ=1,hit=[.9,2.6];let x;
 const u=r<hit[0]?r/hit[0]:r<hit[1]?(r-hit[0])/(hit[1]-hit[0]):(r-hit[1])/1.4;
 if(r<hit[0])x=lerp(OX-2.4,OX-3.93,eio(u));else if(r<hit[1])x=OX-3.93+Math.sin(u*PI)*1.1;else x=OX-3.93+Math.sin(C(u)*PI)*.6;
 const bk=r>=hit[0]&&r<hit[0]+.5?(r-hit[0])/.5:r>=hit[1]&&r<hit[1]+.5?(r-hit[1])/.5:0;
 pre(t,mix3([OX-2.2,1.9,PZ+7.6],[OX-2.8,1.7,PZ+6.6],eio(C(r/3.8))),[OX-4.0,1.3,PZ],46,.3,1.55);SHK=bk>0&&bk<.4?6:0;
 markoBub(t,x,PZ,{ry:-PI/2,roll:x-OX,bonk:bk,bx:'x',face:bk>0?'dizzy:o':'wide:o'});
 P(T3,{t,x:OX-1.2,z:PZ-6+r*.8,ry:PI,walk:t,wsp:15,face:'sleepy:frown'});bubble(T3,1,t,{roll:r});
 finish3(t,{cars:0});
 popTxt([470,1000],'BONK!',bk>0?bk:0,'#ffffff',76);popTxt([540,1180],'3 DAYS 🧺',(r-1.6)/2.2,'#ffd23f',60)});
// D: next wash day: Marko outside the laundrette types to Memopai; his sister (narrator) beside him
sh(T('s2'),(t,r)=>{base(t,LZ);SHK=0;const MX=LX-1.2,MZ=LZ-.2;
 pre(t,mix3([MX-4.8,1.8,MZ+2.4],[MX-3.8,1.7,MZ+1.6],eio(C(r/3))),[MX+.3,1.2,MZ+.1],46,.3,1.6);
 P(BRO49,{t,x:MX,z:MZ,ry:-PI/2-.5,hold:'phone',aR:-1.6,face:r>5.8?'happy:grin':'happy:smile'});
 P(MUM49,{t,x:MX-.3,z:MZ+1.1,ry:-PI/2-.9,aR:r<1.4?-1.4:null,face:'happy:smile',talk:r<1.6?t:0});
 P(KID49,{t,x:MX-.6,z:MZ-1.0,s:.72,ry:-PI/2+.4,face:'happy:smile',hop:Math.abs(Math.sin(t*3))*.04});
 finish3(t,{cars:0});
 if(r>1.4){chatPanel(C((r-1.4)/.3));waBubble(870,760,640,'In 40 minutes, remind me: washing out 🧺',1,C((r-2.0)/.4),'12:00');
  if(r>4.6)waBubble(210,940,620,"✅ Got it! 12:40 · washing out 🧺",0,C((r-4.6)/.35),'12:00')}
 steps3(1,C((r-1.4)/.35),{labels:LBL})});
// E: 40 minutes later: Marko on the bench, phone pings
sh(T('s3'),(t,r)=>{base(t,LZ);const x=LX-.95,z=LZ-.1;
 pre(t,mix3([x-4.6,1.5,z+1.4],[x-3.6,1.6,z+1.0],eio(C(r/1.4))),[x+.2,1.15,z],46,.3,1.35);
 P(BRO49,{t,x,z,y:-.32,ry:-PI/2,hold:'phone',aR:-1.5,aL:-1.4,face:r>.3?'wide:open':'sleepy:flat'});BRO49.LL.rotation.x=-1.4;BRO49.LR.rotation.x=-1.4;
 finish3(t,{cars:0});
 notif(600,C((r-.05)/.2),'Memopai · 12:40','🧺 Washing out!');timeJump(r/1.45);steps3(2,C((r-.05)/.3),{labels:LBL})});
// F: washing out: Marko walks out of the laundrette with a basket, no bubble; a tiny bubble drifts past his nose and pops
sh(T('s4'),(t,r)=>{base(t,LZ);const wf=C(r/2.4),x=lerp(LX-.4,LX-2.0,wf),z=lerp(LZ+1.6,LZ+.2,wf);
 pre(t,mix3([OX+.2,1.7,LZ+3.4],[OX+.8,1.6,LZ+2.6],eio(C(r/2.6))),[x+.2,1.75,z],48,.3,1.6);
 P(BRO49,{t,x,z,ry:-PI/2-.6,walk:wf<1?t:null,wsp:8,face:r>1.7?'happy:grin':'happy:smile',aL:-1.2,aR:-1.2,hx:r>1.4?-.15:0});basketAt(BRO49);
 FBUB(0,x-.25,1.6,z+.45,(r-.2)/1.9,t);
 finish3(t,{cars:0});popTxt([520,980],'pop.',(r-2.0)/.8,'#ffffff',50);steps3(3,C((r-.1)/.3),{labels:LBL})});
// G: drone pull-up over the street: the townsfolk's bubbles pop one by one
sh(T('s5'),(t,r)=>{base(t,-6);const k=r/2.6;const c=eio(C(r/3.0));
 pre(t,mix3([OX+1.5,3.0,8.5],[OX+1.2,11,5],c),mix3([OX,1.4,-6],[OX,0,-9],c),58,.2);
 rollers(t,k);P(BRO49,{t,x:OX-1.6,z:2,ry:PI*.85,walk:t,face:'happy:smile'});basketAt(BRO49);
 finish3(t,{cars:1});
 WK.forEach(([ch,x,z0,ry,s],i)=>{const d=(1.1*t+i*2.3)%10,z=z0-s*d;poof(i,x,1.2,z,(k-i*.18-.08)/.3)})});
// H: callback: kids roll happily in bubbles outside the laundrette (forgetting on purpose); Marko shakes his head with his basket
sh(T('p1'),(t,r)=>{base(t,LZ);
 pre(t,mix3([OX+.6,4.4,LZ+9.4],[OX+.9,3.6,LZ+8.0],eio(C(r/3.6))),[OX+2.2,.9,LZ+.6],50,.25);
 [[KID49,OX+1.5,0],[KID3,OX+2.9,2.1],[T1,OX+.5,4.2]].forEach(([c,x,ph],i)=>{const zz=LZ+1.2*Math.sin(t*1.1+ph)+(i-1)*.6;P(c,{t,x:x+Math.cos(t*1.1+ph)*.8,z:zz,s:.72,ry:t*1.1+ph,walk:t+i,wsp:14,face:'happy:grin'});bubble(c,1,t+i,{roll:t*1.4+i})});
 P(BRO49,{t,x:OX+3.0,z:LZ+1.4,ry:.5,face:r>1.4?'sleepy:flat':'happy:smile',hy:r>1.4?Math.sin(t*6)*.25:0});basketAt(BRO49);
 finish3(t,{cars:0});popTxt([540,1180],'ON PURPOSE 😄',(r-1.2)/2.2,'#ffd23f',60)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: high three-quarter over the sunny street full of bubbles, Marko's bubble in front
sh(1000,(t,r)=>{base(3.1,0);const z=1.6;pre(3.1,[BL+3.6,2.8,z+5.4],[BL+.3,1.2,z-.6],52,0);CAM.up.set(0,1,0);rollers(3.1);markoBub(3.1,BL,z,{roll:3.4});cam3(...window._pc);window._pc=null;townLife(3.1,{snow:0,birds:1,cars:0});townFX(3.1,MODE);grade(MODE,.4)});
