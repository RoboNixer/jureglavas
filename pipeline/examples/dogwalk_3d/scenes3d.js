// 2026-12-10 19:00 LIFE WITH vs WITHOUT: 'Your dog waited for his walk all week. So now he walks himself.'
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),HO=500,HX=802.3,HZ=-10;
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3dog=begin3d;begin3d=function(s,o){capMid(1450);PAWS.forEach(p=>p.visible=false);DHAT.visible=false;return _b3dog(s,o)};
function chatPanel2(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.5)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,520,740,760,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,520,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,590,740,50);avatar(250,580,40,4);txt('Memopai',312,566,40,'#ffffff',0,'900 ','left');txt('online',312,608,26,'#d0f0e8',0,'600 ','left');X.restore()}
function chip(s,y,p,col='#ffffff'){if(p<=0)return;UI();X.save();X.translate(540,y);const k=spring(p);X.scale(k,k);X.font="800 32px Inter,'Noto Color Emoji'";const w=Math.min(740,X.measureText(s).width+80);rr(-w/2,-36,w,72,36,'rgba(14,18,34,.9)',0);txt(s,0,2,32,col,0,'800 ');X.restore()}
function dayPill(s,x,y,p){X.save();X.translate(x,y);const k=spring(p);X.scale(k,k);rr(-70,-34,140,68,34,'rgba(14,18,34,.88)',0);txt(s,0,2,28,'#7CFC9A',0,'900 ');X.restore()}
const LBL=['You text Memopai 💬','It pings at 5 ⏰','Walked ✅'];
function street(t,mode){begin3d('town');townLight(t,mode||'dusk',HZ);snowGround(1)}
function fx(t,mode){townFX(t,mode||'dusk');grade(mode||'dusk',.5)}
// A: dusk street, Biscuit trots toward the camera ALONE with his lead in his mouth, paw prints behind; NEI40 at his gate turns his head; camera tracks backwards.
function shotA(t,r,still){street(t,'dusk');const z=lerp(HZ-2.5,HZ+2.4,C(r/3.8)),x=HX+.1+Math.sin(r*1.3)*.08;
 rex(x,z,0,t,{walk:still?null:t*1.2,wag:1,s:1.35});leadMouth(t);trailBehind(x,z,0,10);
 const look=C((r-.6)/.6);P(NEI40,{t,x:HX+1.15,z:HZ+.2,ry:lerp(-PI/2,-.5,look)+(still?0:0)-(r>2?.6*C((r-2)/1):0),face:look>.3?'wide:o':'happy:smile',aR:-.3-look*1.6,zR:.2,hold:null});
 P(GPA9,{t,x:HX-1.6,z:HZ-3.2,ry:PI*.6,face:'wide:o',aL:-2.4,zL:-.3});
 cam3(t,[HX-1.1,1.55,z+5.3],[HX+.35,.75,z-.6],48,still?0:.4);townLife(t,{snow:1,motes:0,birds:1,cars:0});fx(t)}
sh(0,(t,r)=>{shotA(t,r,0);UI();label3('MON–FRI · "Later, buddy." 🐶',C((r-.2)/.25))});
// B: the week: MON / WED / FRI 17:00, grey room: YOU at the table with her phone, Biscuit trots in with the lead, sits, she waves him off; he slumps.
function hroom(t,mode){begin3d('home');homeMood(mode||'gold',t)}
sh(T('h1'),(t,r)=>{hroom(t,'grey');const D=T('r1')-T('h1'),L=D/3,i=Math.min(2,Math.floor(r/L)),q=(r-i*L)/L;
 sitOn(YOU40,{t,x:HO+2.3,z:-1.75,y:-.06,ry:.8,face:q>.55?'sleepy:smile':'sleepy:flat',hold:'phone',aR:q>.5&&q<.8?-1.9+Math.sin(t*14)*.3:-1.35,zR:-.2,aL:-1.2,zL:.1});
 const dx=lerp(HO+5.2,HO+3.45,eo(C(q/.45))),arr=q>.45;rex(dx,-.35,arr?-2.0:-PI/2,t,{walk:arr?null:t*1.2,sit:arr,sad:q>.7||i==2,wag:q>.7?.1:1,s:1.05});leadMouth(t,{len:.6});
 const k=eio(C(r/D));cam3(t,mix3([HO+2.3,2.2,4.3],[HO+2.8,2.0,3.5],k),[HO+3.0,.9,-1.0],50,.3);
 UI();label3(['MON','WED','FRI'][i]+' · 17:00 · lead by the chair 🐶',C((q-.02)/.12));popTxt([380,560],'"Later, buddy."',(q-.48)/.5,'#ffd23f',62)});
// C: rewind (shot A backwards + VHS lines)
sh(T('r1'),(t,r)=>{const tt=Math.max(.05,3.4-r*2);shotA(tt,tt,0);UI();
 X.save();X.globalAlpha=.18;for(let y=0;y<1920;y+=6){X.fillStyle=y%12?'#000':'#fff';X.fillRect(0,y,1080,2)}X.restore();
 const jy=(t*900)%1920;X.fillStyle='rgba(255,255,255,.25)';X.fillRect(0,jy,1080,26);
 txt('◀◀ REWIND',540,470,70,'#ffffff',12,'900 ');txt('SUNDAY',540,560,48,'#ffd23f',10,'900 ')});
// D: Sunday evening, gold room: YOU texts Memopai while Biscuit watches from the floor
sh(T('s1'),(t,r)=>{hroom(t,'gold');sitOn(YOU40,{t,x:HO+2.3,z:-1.75,y:-.06,ry:.3,face:r>2.6?'happy:smile':'happy:o',hold:'phone',aR:-1.9+Math.sin(t*16)*.08,zR:-.2,aL:-1.2,zL:.1});
 rex(HO+3.4,-.35,-2.0,t,{sit:1,wag:.6,s:1.05});
 const k=eio(C(r/3.4));cam3(t,mix3([HO+3.4,2.1,3.8],[HO+3.0,1.95,2.8],k),[HO+2.7,1.1,-1.3],46,.3);
 if(r>.5){chatPanel2(C((r-.5)/.3));waBubble(870,690,620,'“Every day at 5 PM, remind me: walk Biscuit 🐶”',1,C((r-.8)/.3),'18:30');
  if(r>2.0)waBubble(210,900,640,'✅ Got it! Every day · 17:00 🔁',0,C((r-2.0)/.3),'18:30')}
 steps3(1,C((r-.2)/.35),{labels:LBL})});
// E: Monday 17:00: ping -> she replies 'snooze' -> 17:10 ping again; Biscuit has already fetched the lead and sits right beside her; she laughs and stands.
sh(T('s2'),(t,r)=>{hroom(t,'gold');const up=C((r-3.9)/.6);
 if(up<=0)sitOn(YOU40,{t,x:HO+2.3,z:-1.75,y:-.06,ry:.8,face:r>3.1?'happy:grin':r>1.2?'sleepy:smile':'wide:o',hold:'phone',aR:-1.6,zR:-.2,aL:-1.2,zL:.1});
 else P(YOU40,{t,x:HO+2.3+up*.5,z:-1.6+up*.6,ry:.8,face:'happy:grin',hold:'phone',aR:-1.4,zR:-.2,aL:-.8-up,zL:.3});
 const fetch=C((r-1.6)/1.3),bx=lerp(HO+5.2,HO+3.35,eo(fetch));rex(bx,-.35,fetch<1?-PI/2:-2.0,t,{walk:fetch>0&&fetch<1?t*1.3:null,sit:fetch>=1,hop:r>3.4?Math.abs(Math.sin(t*9))*.06:0,wag:1,s:1.05});if(fetch>0)leadMouth(t,{len:.6});
 const k=eio(C(r/4.6));cam3(t,mix3([HO+2.4,2.1,4.2],[HO+3.0,1.9,3.3],k),[HO+3.0,1.55,-1.0],50,.3);
 notif(338,C((r-.3)/.25)*(r<1.6?1:0),'Memopai · 17:00','🐶 Walk Biscuit');
 if(r>.9&&r<3.0){waBubble(880,840,360,'Snooze 😴',1,C((r-.9)/.25),'17:00')}
 notif(338,C((r-3.1)/.25),'Memopai · 17:10','🐶 Walk Biscuit (again!)');
 steps3(2,C(r/.3),{y:990,labels:LBL})});
// F: dusk street, YOU and Biscuit walk together on the lead (tracking), MON..FRI pills tick
sh(T('s3'),(t,r)=>{street(t,'dusk');const z=lerp(HZ-1.8,HZ+2.4,C(r/3.2));
 P(YOU40,{t,x:HX-.35,z,ry:0,walk:t,face:'happy:grin',aR:-.5,zR:.25,aL:.2});rex(HX+.5,z+.35,0,t,{walk:t*1.2,wag:1,s:1.3});leash(YOU40);trailBehind(HX+.5,z+.35,0,9);
 cam3(t,[HX-2.2,1.9,z+5.4],[HX+.2,1.0,z],46,.3);townLife(t,{snow:1,motes:0,birds:1,cars:0});fx(t);
 UI();['MON','TUE','WED','THU','FRI'].forEach((s,i)=>{const p=C((r-.4-i*.35)/.3);if(p>0)dayPill(s+' ✅',230+i*155,1190,p)});steps3(3,C(r/.3),{labels:LBL})});
// G: Saturday 16:59: Biscuit already sits waiting with the lead in his mouth, tail going; YOU walks in from the right, laughing, puts her hood up
sh(T('p1'),(t,r)=>{hroom(t,'gold');rex(HO+4.2,-.2,-.9,t,{sit:1,wag:1,hop:Math.abs(Math.sin(t*5))*.03,s:1.1});leadMouth(t,{len:.6});
 
 const k=eio(C(r/3.6));cam3(t,mix3([HO+2.6,1.7,4.2],[HO+3.0,1.5,3.2],k),[HO+3.9,.75,-.3],48,.3);
 UI();chip('🕓 Saturday · 16:59',1300,C((r-.3)/.3),'#ffd23f')});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: frame-1 framing, still
sh(1000,(t,r)=>{shotA(2.4,2.4,1);cam3(2,[HX-.75,1.2,HZ+2.4+3.4],[HX+.3,1.25,HZ+1.9],48,0)});
// label-free stills for the grid post (2000+)
sh(2000,(t,r)=>{const q=r;
 if(q<1){shotA(2.4,2.4,1);cam3(2,[HX-.8,1.2,HZ+2.4+3.8],[HX+.25,.85,HZ+2.2],50,0);return}
 if(q<2){hroom(2,'grey');sitOn(YOU40,{t:2,x:HO+2.3,z:-1.75,y:-.06,ry:.8,face:'sleepy:smile',hold:'phone',aR:-1.9,zR:-.2,aL:-1.2,zL:.1});rex(HO+3.45,-.35,-2.0,2,{sit:1,sad:1,wag:.1,s:1.05});leadMouth(2,{len:.6});cam3(2,[HO+2.7,2.0,3.6],[HO+3.0,1.0,-1.0],50,0);return}
 if(q<3){street(2,'dusk');const z=HZ+.5;P(YOU40,{t:2,x:HX-.35,z,ry:0,face:'happy:grin',aR:-.5,zR:.25,aL:.2});rex(HX+.5,z+.35,0,2,{wag:1,s:1.3});leash(YOU40);cam3(2,[HX-2.0,1.8,z+5],[HX+.1,1.2,z],46,0);fx(2);return}
 hroom(2,'gold');rex(HO+4.2,-.2,-.9,2,{sit:1,wag:1,s:1.1});leadMouth(2,{len:.6});cam3(2,[HO+2.9,1.6,3.4],[HO+3.9,.8,-.3],48,0)});
