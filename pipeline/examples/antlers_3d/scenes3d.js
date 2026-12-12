const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1450);return _b3t(s,o)};
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,600,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
function clockChip(p,time,col='#111',sub=''){if(p<=0||p>=1)return;UI();X.save();const k=spring(C(p*2));X.globalAlpha=1-C((p-.85)/.15);X.translate(540,1180);X.scale(.6+.4*k,.6+.4*k);
 rr(-200,-62,400,124,62,'#ffffff',0);txt('🕗 '+time,0,22,60,col,0,'900 ');if(sub)txt(sub,0,-100,46,'#ffd23f',12,'900 ');X.restore()}
function pre(t,p,l,f,w,k=1){p=[l[0]+(p[0]-l[0])*k,l[1]+(p[1]-l[1])*k+(k-1)*.6,l[2]+(p[2]-l[2])*k];window._pc=[t,p,l,f,w];CAM.position.set(p[0],p[1],p[2])}
function finish3(t,o={}){if(window._pc){cam3(...window._pc);window._pc=null}townLife(t,Object.assign({snow:1,motes:0,birds:1,smoke:1,cars:0},o));townFX(t,MODE);grade(MODE,.45)}
TOWN.children.forEach(ch=>{const p=ch.position;if((Math.abs(p.x-5.2)<.01&&Math.abs(p.z-5)<.01)||(Math.abs(p.x-2.2)<.01&&Math.abs(p.z-2)<.01))ch.visible=false});
POSTBOX.visible=false;DANCESIGN.visible=false;
const MODE='dusk';
const LBL=['Luka texts Memopai 💬','18:00: ping! ⏰','Cat fed ✅'];
function base(t,fz){window._ft=t;begin3d('town');townLight(t,MODE,fz);snowGround(1);BOOKDROP.visible=false;TREESTAND.visible=false;LAUNDRETTE.visible=false;RINK52.visible=false;SCHOOL53.visible=false;hideBubbles();hideSpins();hidePengs();schoolBell(t,0)}
const NX=OX-2.4,NZ=4.6;          // Mrs Novak's front path (cat + bowl)
const LX=OX-3.0,LZ=1.0;          // Luka's own front path
// townsfolk with antlers of every size (odd ones with a glowing red nose, some with fairy lights)
const WK=[[T1,OX+1.7,5,1,1.3],[T3,OX+2.0,-1,-1,1.9],[T4,OX-.6,2,1,.9],[NEIGH,OX-2.2,-4,1,1.5],[T2,OX+.9,3,1,2.2]];
function folk(t,k){WK.forEach(([c,x,z0,s,sz],i)=>{const kk=k!=null?C((k-i*.18)/.2):0;const d=(.7*t+i*2.3)%9,z=z0-s*d;
 if(z>NZ+1.0)return;P(c,{t,x,z,ry:s>0?PI:0,walk:t+i,wsp:7,face:kk<.5?(i%2?'sad:o':'wide:o'):'happy:smile'});if(kk<.5)antlers(c,sz,t+i,{nose:i%2,lights:i==4})})}
function luka(t,x,z,ry,sz,o={}){P(LUKA48,Object.assign({t,x,z,ry,face:'sad:o'},o.p||{}));antlers(LUKA48,sz,t,Object.assign({nose:1},o.a||{}))}
function cat(t,o={}){catP(t,Object.assign({x:NX+.55,z:NZ+.35,ry:.9,s:.62,sit:1,sad:1},o))}
let _m5=null;function MUM5x(){if(!_m5)_m5=mkChar({shirt:0x9b59b6,pants:0x2c3e50,hair:0x3a2a1a,style:'bun',skin:0xf2c9a0,shoes:0x222222});return _m5}
// A: OPENER top-down drone over the dusk town: everyone walks around with antlers; a passer-by sprouts a pair (boing) under the rule line; lands on Luka with HUGE antlers next to the cat + empty bowl
function shotA(t,r,still){base(t,2);folk(t);
 const pz=-1.2;P(MUM5x(),{t,x:OX+.2,z:pz+r*.35,ry:0,walk:t,wsp:7,face:r>2.1?'wide:o':'happy:smile'});antlers(MUM5x(),1.4,t,{grow:(r-2.1)/.6});poof(0,OX+.2,2.2,pz+r*.35,(r-2.0)/.5);
 luka(t,NX,NZ,.7,2.2,{p:{hx:-.1}});cat(t);bowlAt(NX+.95,NZ+.9,0);
 if(still)return;droneOpen(t,r,{dur:4.3,h:22,end:[NX+5.4,2.7,NZ+5.0],look:[NX+.3,2.0,NZ]});finish3(t);
 townTitle(C((r-.05)/4.6),{l1:'IN THIS TOWN...',l2:'forget = you grow antlers 🦌',y:560})}
sh(0,(t,r)=>shotA(t,r,0));
// B: kid line: little sister runs up the path pointing; Luka turns, his antlers wobble; the cat stares at the empty bowl
sh(T('h0'),(t,r)=>{base(t,NZ);const u=C(r/1.6);
 pre(t,mix3([NX+3.8,1.5,NZ+3.0],[NX+3.0,1.4,NZ+2.3],eio(C(r/4.5))),[NX+.35,2.0,NZ+.25],46,.3,2.05);
 luka(t,NX,NZ,lerp(-.4,.75,eo(C((r-1.2)/.6))),2.2,{p:{hx:r>1.8?-.1:0,face:r>1.8?'wide:open':'sad:o',aR:r>2.2&&r<3.6?-2.6:null},a:{wob:r>1.2&&r<2.2?3:1}});
 P(SIS48,{t,x:lerp(NX+2.6,NX+1.35,eo(u)),z:lerp(NZ+2.6,NZ+1.4,eo(u)),ry:-2.3,s:.7,walk:u<1?t*1.3:null,wsp:10,talk:t,aR:-2.0,face:'wide:open'});
 cat(t,{look:[0,.25]});bowlAt(NX+.95,NZ+.9,0);
 finish3(t);popTxt([540,1120],'EMPTY BOWL 🐱',(r-2.4)/2.2,'#ffd23f',58)});
// C: every evening he forgot: tracking Luka walking down the street while his antlers grow a size each day (boing)
sh(T('s1'),(t,r)=>{base(t,0);const z=lerp(-2.6,3.6,r/4.2),x=OX-1.9;const d=Math.min(3,Math.floor(r/1.0));
 pre(t,[OX+1.2,1.6,z-3.4],[x+.1,2.2,z+.5],48,.35,2.3);
 luka(t,x,z,0,1.0+d*.5,{p:{walk:t,wsp:7,face:'sad:frown',hx:.12},a:{grow:d==0?1:.35+C((r-d)/.5)*.65}});
 P(T4,{t,x:OX+.6,z:z+4.2-r*.6,ry:PI,walk:t,wsp:7,face:'wide:o'});
 finish3(t);clockChip((r-.3)/3.8,'18:00','#e74c3c',['MONDAY','TUESDAY','WEDNESDAY','THURSDAY'][d]+' 😬')});
// D: Luka on his own front path texts Memopai (the cat watches from the wall behind)
sh(T('s2'),(t,r)=>{base(t,LZ);
 pre(t,mix3([LX+3.6,1.7,LZ+3.0],[LX+2.8,1.6,LZ+2.2],eio(C(r/3))),[LX+.1,2.0,LZ],46,.3,2.2);
 luka(t,LX,LZ,.7,2.4,{p:{hold:'phone',aR:-1.6,face:r>4.6?'happy:grin':'sad:o'}});
 catP(t,{x:LX-1.0,z:LZ-1.2,ry:.8,s:.55,sit:1,sad:1,look:[.4,0]});
 finish3(t);
 if(r>1.4){chatPanel(C((r-1.4)/.3));waBubble(870,760,640,"Every day at 6, remind me: feed Mrs Novak's cat 🐱",1,C((r-2.0)/.4),'17:12');
  if(r>4.3)waBubble(210,960,620,'✅ Got it! Every day · 18:00 🐱',0,C((r-4.3)/.35),'17:12')}
 steps3(1,C((r-1.4)/.35),{labels:LBL})});
// E: next evening, Luka kicking a snowball on his path: 18:00 ping arrives
sh(T('s3'),(t,r)=>{base(t,LZ);
 pre(t,mix3([LX+3.0,1.5,LZ+2.6],[LX+2.3,1.6,LZ+1.8],eio(C(r/2.6))),[LX,1.5,LZ],46,.3,1.95);
 luka(t,LX,LZ,.6,0,{p:{hold:'phone',aR:r>1.2?-1.5:-.3,face:r>1.3?'wide:open':'happy:smile',walk:r<1.1?t:null}});
 finish3(t);
 notif(600,C((r-1.2)/.2),'Memopai · 18:00',"🐱 Feed Mrs Novak's cat");steps3(2,C((r-1.2)/.3),{labels:LBL})});
// F: at Mrs Novak's path: biscuits pour into the bowl, the cat trots over and eats; Luka's antlers poof away
sh(T('s4'),(t,r)=>{base(t,NZ);
 pre(t,mix3([NX+3.2,1.5,NZ+2.9],[NX+2.6,1.35,NZ+2.2],eio(C(r/3.2))),[NX+.45,1.5,NZ+.4],46,.3,2.0);
 const pour=r>.2&&r<1.4;luka(t,NX+.1,NZ+.1,.8,1.4*(1-C((r-1.6)/.35)),{p:{aR:pour?-1.2:null,face:r>1.9?'happy:grin':'happy:smile',lean:pour?.15:0}});
 poof(0,NX+.1,2.4,NZ+.1,(r-1.55)/.5);
 bowlAt(NX+.95,NZ+.9,C((r-.2)/1.1),{pour:pour?t:null});
 const cw=C((r-.6)/.8);catP(t,{x:lerp(NX+1.9,NX+1.3,eo(cw)),z:lerp(NZ+1.9,NZ+1.2,eo(cw)),ry:-2.4,s:.62,walk:cw<1?t:null,look:[0,cw>=1?.5:0]});
 finish3(t);clockChip((r-.1)/1.5,'18:02','#1e9e50','');popTxt([540,1100],'ANTLERS: GONE ✅',r>1.9?(r-1.9)/1.4:0,'#ffffff',58);steps3(3,C((r-.1)/.3),{labels:LBL})});
// G: drone pull-up: everybody's antlers poof away one by one
sh(T('s5'),(t,r)=>{base(t,-2);const k=r/2.6;const c=eio(C(r/3.0));
 pre(t,mix3([OX+1.5,3.0,9.0],[OX+1.2,12,5.5],c),mix3([OX,1.2,-1],[OX,0,-6],c),58,.2);
 folk(t,k);WK.forEach(([ch])=>{if(ch.g.position.z>3.2)ch.g.visible=false});
 luka(t,NX,NZ,.7,0,{p:{face:'happy:smile'}});cat(t,{sad:0,sit:0,look:[0,.5],ry:-2.4,x:NX+1.2,z:NZ+1.1});bowlAt(NX+.95,NZ+.9,.7);
 finish3(t);
 WK.forEach(([ch,x,z0,s],i)=>{const d=(.7*t+i*2.3)%9,z=z0-s*d;if(z<=3.2)poof(i,x,2.3,z,(k-i*.18-.08)/.3)})});
// H: callback: the cat sits on Luka's doormat at 17:59, staring; Luka opens up and laughs
sh(T('p1'),(t,r)=>{base(t,LZ);
 pre(t,mix3([LX+2.6,.9,LZ+2.6],[LX+2.1,1.0,LZ+2.0],eio(C(r/3.6))),[LX+.3,.95,LZ+.2],46,.25,1.6);
 catP(t,{x:LX+.65,z:LZ+.65,ry:.75,s:.7,sit:1,look:[0,r>2?-.1:0]});
 if(r>1.8)luka(t,lerp(LX-.9,LX-.5,eo(C((r-1.8)/.6))),LZ-.1,.6,0,{p:{face:'happy:grin',aR:r>2.6?-1.0:null}});
 finish3(t);clockChip((r-.1)/1.8,'17:59','#e67e22','EVERY DAY 🐱');popTxt([540,1050],'MEOW? 🐱',r>2.0?(r-2.0)/1.5:0,'#ffd23f',60)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: three-quarter over the dusk street of antlered townsfolk, Luka in front with HUGE antlers + red nose + fairy lights, the cat
sh(1000,(t,r)=>{const tt=2.6;base(tt,NZ);pre(tt,[NX+5.0,2.6,NZ+4.8],[NX+.2,2.1,NZ-.6],52,0);CAM.up.set(0,1,0);folk(tt);
 luka(tt,NX,NZ,.7,2.4,{p:{face:'wide:o'},a:{lights:1}});cat(tt);bowlAt(NX+.95,NZ+.9,0);cam3(...window._pc);window._pc=null;townLife(tt,{snow:1,birds:1,cars:0});townFX(tt,MODE);grade(MODE,.4)});
// clean label-free stills for future posts
sh(2000,(t,r)=>{const tt=3.0;base(tt,NZ);pre(tt,[NX+3.0,1.4,NZ+2.3],[NX+.35,2.0,NZ+.25],46,0,2.05);luka(tt,NX,NZ,.75,2.2,{a:{lights:1}});cat(tt);bowlAt(NX+.95,NZ+.9,0);cam3(...window._pc);window._pc=null;townLife(tt,{snow:1,cars:0});townFX(tt,MODE);grade(MODE,.4)});
sh(2100,(t,r)=>{const tt=3.0;base(tt,NZ);pre(tt,[NX+2.6,1.35,NZ+2.2],[NX+.45,1.4,NZ+.4],46,0,2.0);luka(tt,NX+.1,NZ+.1,.8,0,{p:{face:'happy:grin'}});bowlAt(NX+.95,NZ+.9,1);catP(tt,{x:NX+1.3,z:NZ+1.2,ry:-2.4,s:.62,look:[0,.5]});cam3(...window._pc);window._pc=null;townLife(tt,{snow:1,cars:0});townFX(tt,MODE);grade(MODE,.4)});
