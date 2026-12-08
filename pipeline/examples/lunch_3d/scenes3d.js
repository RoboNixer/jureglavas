// 2026-12-08 19:00 LIFE WITH vs WITHOUT: the lunch boxes walk out of the fridge. Without: Leo leaves his packed lunch in the fridge every school day, Mum: 'he'll take it tomorrow'.
// Take two: Sunday Mum sends Memopai ONE voice note -> Mon-Fri 7:40 Leo's phone pings at the door -> he grabs it -> Saturday the fridge is clean (except one October yoghurt).
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),HO=500,HX=802.3,HZ=-10,FX=HO+5.35,FZ=-2.72;
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3lunch=begin3d;begin3d=function(s,o){capMid(1450);return _b3lunch(s,o)};
function chatPanel2(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.5)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,520,740,760,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,520,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,590,740,50);avatar(250,580,40,4);txt('Memopai',312,566,40,'#ffffff',0,'900 ','left');txt('online',312,608,26,'#d0f0e8',0,'600 ','left');X.restore()}
function waVoice(edge,y,w,p,play,t){if(p<=0)return;UI();X.save();X.globalAlpha=C(p*1.6);const sc=lerp(.7,1,eo(C(p)));X.translate(edge,y);X.scale(sc,sc);X.translate(-edge,-y);
 const bx=edge-w;rr(bx,y,w,110,26,'#d9fdd3',4);X.fillStyle='#128c7e';X.beginPath();X.moveTo(bx+40,y+34);X.lineTo(bx+40,y+76);X.lineTo(bx+74,y+55);X.closePath();X.fill();
 for(let i=0;i<28;i++){const h=10+Math.abs(Math.sin(i*1.7)+Math.sin(i*.6))*16,xx=bx+100+i*12;X.fillStyle=i/28<play?'#128c7e':'#9bb7ad';X.fillRect(xx,y+55-h/2,6,h)}
 X.fillStyle='#34b7f1';X.beginPath();X.arc(bx+100+play*330,y+55,9,0,7);X.fill();txt('0:05',bx+w-60,y+92,24,'#5a6b65',0,'600 ');txt('🎙️',bx+w-50,y+42,34,'#111',0,'');X.restore()}
function chip(s,y,p,col='#ffffff'){if(p<=0)return;UI();X.save();X.translate(540,y);const k=spring(p);X.scale(k,k);X.font="800 32px Inter,'Noto Color Emoji'";const w=Math.min(740,X.measureText(s).width+80);rr(-w/2,-36,w,72,36,'rgba(14,18,34,.9)',0);txt(s,0,2,32,col,0,'800 ');X.restore()}
const LBL=['You send a voice note 🎙️',"Leo's phone pings ⏰",'Lunch in his bag ✅'];
function hroom(t,mode){begin3d('home');if(mode=='night')homeNight(t);else homeMood(mode||'gold',t)}
// the parade: 5 lunch creatures leave the fridge (shelf y .62 / 1.22) one by one and hop toward the camera
const PAR=[[.62,HO+3.0,1.6],[1.22,HO+3.9,2.2],[.62,HO+4.7,1.4],[1.22,HO+2.4,.6],[.62,HO+4.2,.4]];
function parade(t,r,d=.3){PAR.forEach(([y0,x1,z1],i)=>{const s=r-d-i*.32;const dx=(i%2?.18:-.18);
 if(s<0){lunchSet(i,{x:FX+dx,y:y0,z:FZ,ry:0,mould:1,eyes:1,t});return}lunchHop(i,{x0:FX+dx,z0:FZ,y0,x1,z1,p:s/3.2,t,n:6})})}
// A: Saturday: the fridge door swings open, the mouldy lunch boxes hop out across the kitchen; Leo points + shouts, Mum freezes with her coffee. Low dolly push.
function shotA(t,r,still){hroom(t,'gold');fridge(eo(C((r+.6)/.6)));parade(t,r,0);
 P(LEO19,{t,x:HO+2.75,z:1.0,ry:.3,s:.92,face:'wide:open',talk:!still&&r<3?t:0,aR:-2.6+(still?0:Math.sin(t*12)*.25),zR:.35,aL:-2.6-(still?0:Math.sin(t*12)*.25),zL:-.35,hy:-.3,y:still?0:Math.abs(Math.sin(t*6))*.05});
 MUM19.g.visible=false;
 const k=eio(C((still?2.2:r)/3.3));cam3(t,mix3([HO+1.8,1.6,6.0],[HO+2.0,1.4,5.2],k),mix3([HO+3.8,.95,-1.2],[HO+3.9,.85,-1.0],k),lerp(58,52,k),still?0:.4)}
sh(0,(t,r)=>{shotA(t,r,0);UI();label3('SAT · 5 lunches, never taken 🍝',C((r-.2)/.25))});
// B: the week: MON / WED / FRI mornings. Leo walks past the fridge (headphones, phone) and out; the fridge shows more boxes, mouldier; Mum shrugs 'Tomorrow.'
sh(T('h1'),(t,r)=>{hroom(t,'grey');const D=T('r1')-T('h1'),L=D/3,i=Math.min(2,Math.floor(r/L)),q=(r-i*L)/L;fridge(1);
 const n=[1,3,5][i];for(let j=0;j<n;j++){const age=(n-1-j)/4;lunchSet(j,{x:FX-.3+(j%2)*.5,y:[.64,.64,1.24,1.24,1.8][j],z:FZ-.05,ry:0,mould:C(age*1.1+(i==2?.2:0)),eyes:age>.6&&i==2?1:0,t})}
 const wx=lerp(HO+5.8,HO+2.6,C(q/.7));P(LEO19,{t,x:wx,z:.5,ry:-PI/2,s:.92,walk:q<.8?t:null,hold:'phone',aR:-1.35,zR:-.2,face:'sleepy:flat',hx:.25});
 const sh_=C((q-.45)/.2);P(MUM19,{t,x:HO+3.75,z:-2.45,ry:.15,face:sh_>0?'sleepy:smile':'sleepy:flat',aL:-.4-sh_*.5,aR:-.4-sh_*.5,zL:-.4-sh_*.5,zR:.4+sh_*.5,hz:sh_*.12});
 const k=eio(C(r/D));cam3(t,mix3([HO+4.2,1.9,4.2],[HO+4.6,1.75,3.4],k),[HO+4.6,1.1,-2.2],50,.3);
 UI();label3(['MON','WED','FRI'][i]+' · lunch left in the fridge 🍱',C((q-.02)/.12));popTxt([430,500],'"Tomorrow."',(q-.5)/.48,'#ffd23f',62)});
// C: rewind (shot A backwards + VHS lines)
sh(T('r1'),(t,r)=>{const tt=Math.max(.05,2.6-r*1.6);shotA(tt,tt,0);UI();
 X.save();X.globalAlpha=.18;for(let y=0;y<1920;y+=6){X.fillStyle=y%12?'#000':'#fff';X.fillRect(0,y,1080,2)}X.restore();
 const jy=(t*900)%1920;X.fillStyle='rgba(255,255,255,.25)';X.fillRect(0,jy,1080,26);
 txt('◀◀ REWIND',540,470,70,'#ffffff',12,'900 ');txt('SUNDAY',540,560,48,'#ffd23f',10,'900 ')});
// D: Sunday evening: Mum, hands full (lunch box + phone), sends Memopai ONE voice note
sh(T('s1'),(t,r)=>{hroom(t,'gold');fridge(eo(C(r/.5))*.9);
 P(MUM19,{t,x:HO+4.3,z:-1.7,ry:-.35,face:r>2.9?'happy:smile':'happy:o',talk:r>.6&&r<2.6?t:0,hold:'phone',aR:-2.35,zR:-.35,aL:-1.0,zL:.1});pinTo(LBOX,MUM19,'L',-.82,.2);LBOX.rotation.y=-.35;
 const k=eio(C(r/4.2));cam3(t,mix3([HO+2.4,1.9,3.0],[HO+3.4,1.85,1.6],k),[HO+4.4,1.6,-1.8],46,.3);
 if(r>.7){chatPanel2(C((r-.7)/.3));waVoice(870,670,520,C((r-.9)/.3),C((r-1.0)/1.4),t);
  if(r>1.5)waBubble(870,800,620,'“Every school day at 7:40, remind Leo: take your lunch from the fridge 🍱”',1,C((r-1.5)/.3),'18:05');
  if(r>2.7)waBubble(210,1040,640,"✅ Got it! I'll remind Leo Mon–Fri · 7:40 🔁",0,C((r-2.7)/.3),'18:05')}
 steps3(1,C((r-.3)/.35),{labels:LBL})});
// E: Monday 7:40: Leo heads for the door (backpack, no lunch) -> ping in his WhatsApp -> he spins back to the fridge
sh(T('s2'),(t,r)=>{hroom(t,'gold');const back=C((r-1.1)/.5);fridge(eo(C((r-1.7)/.4)));
 const x=r<1.1?lerp(HO+4.7,HO+3.7,eo(C(r/1.1))):lerp(HO+3.7,HO+4.5,eo(C((r-1.2)/1.0)));
 P(LEO19,{t,x,z:-.4,ry:back>0?lerp(-PI/2,PI/2,eo(back)):-PI/2,s:.92,walk:r<1.0||(r>1.3&&r<2.2)?t:null,hold:'phone',aR:r>.4?-1.45:-.6,zR:-.2,face:r>.5?'wide:o':'sleepy:flat',hx:r>.4?.2:0});
 if(r>2.2){pinTo(LBOX,LEO19,'L',-.82,.2)}
 const k=eio(C(r/2.8));cam3(t,mix3([HO+.9,1.8,4.6],[HO+1.5,1.7,3.9],k),[HO+3.9,1.15,-.6],50,.3);
 notif(338,C((r-.35)/.25),'Memopai · 7:40','🍱 Your lunch is in the fridge, Leo!');chip('In his WhatsApp · Accept tapped once',1220,C((r-.9)/.3));steps3(2,C(r/.3),{y:620,labels:LBL})});
// F: snowy morning street: Leo walks to school, lunch box held up like a trophy; MON..FRI tick (tracking camera)
sh(T('s3'),(t,r)=>{begin3d('town');townLight(t,'morning',HZ);snowGround(1);const z=lerp(HZ-1.5,HZ+3.2,C(r/3.4));
 P(LEO19,{t,x:HX-.2,z,ry:0,s:.92,walk:t,face:'happy:grin',aL:-2.7,zL:-.15,aR:.3});pinTo(LBOX,LEO19,'L',-.84,.05);LBOX.rotation.set(0,0,0);
 cam3(t,[HX-2.2,1.7,z+4.6],[HX-.1,1.4,z],46,.3);townLife(t,{snow:1,motes:0,birds:1,cars:0});townFX(t,'morning');grade('morning',.45);
 UI();['MON','TUE','WED','THU','FRI'].forEach((s,i)=>{const p=C((r-.4-i*.4)/.3);if(p>0)dayPill(s+' ✅',230+i*155,1190,p)});steps3(3,C(r/.3),{labels:LBL})});
function dayPill(s,x,y,p){X.save();X.translate(x,y);const k=spring(p);X.scale(k,k);rr(-70,-34,140,68,34,'rgba(14,18,34,.88)',0);txt(s,0,2,28,'#7CFC9A',0,'900 ');X.restore()}
// G: Saturday, sunny: Leo eats his lunch at the table; Mum opens a clean fridge... one October yoghurt waves from the back
sh(T('p1'),(t,r)=>{hroom(t,'gold');const op=eo(C((r-.3)/.7));fridge(op);
 sitOn(LEO19,{t,x:HO+2.3,z:-1.75,y:-.06,ry:0,s:.92,face:'happy:smile',aR:-1.1+Math.sin(t*6)*.15,zR:.1});LBOX.visible=true;LBOX.position.set(HO+2.45,.83,-1.15);
 const wv=r>2.6;P(MUM19,{t,x:HO+3.6,z:-2.0,ry:2.0,face:wv?'wide:o':'happy:smile',aR:-1.6,zR:.2,aL:-.3});
 yogSet({x:FX+.25,y:1.25,z:FZ-.05,wave:wv,t,s:1.2});
 const k=eio(C(r/2.6)),k2=eio(C((r-2.5)/1.2));cam3(t,mix3(mix3([HO+2.6,1.9,2.9],[HO+3.7,1.8,1.0],k),[HO+4.9,1.55,-.5],k2),mix3([HO+4.4,1.2,-2],[FX+.2,1.3,FZ],k2),lerp(50,40,k2),.3);
 UI();if(r>3.0)chip('🥄 Since October',1300,C((r-3.0)/.3),'#ffd23f')});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: frame-1 framing, still
sh(1000,(t,r)=>{shotA(2.2,2.2,1);cam3(2,[HO+1.9,2.3,6.6],[HO+3.6,1.75,-1.1],58,0)});
// label-free stills for the grid post (2000+), pushed down for 4:5
sh(2000,(t,r)=>{const q=r;
 if(q<1){shotA(2.2,2.2,1);cam3(2,[HO+1.9,1.8,6.0],[HO+3.8,1.25,-1.1],58,0);return}
 if(q<2){hroom(2,'gold');fridge(.9);P(MUM19,{t:2,x:HO+4.3,z:-1.7,ry:-.35,face:'happy:o',hold:'phone',aR:-2.35,zR:-.35,aL:-1.0,zL:.1});pinTo(LBOX,MUM19,'L',-.82,.2);LBOX.rotation.y=-.35;cam3(2,[HO+3.0,2.0,1.9],[HO+4.4,1.8,-1.8],48,0);return}
 if(q<3){begin3d('town');townLight(2,'morning',HZ);snowGround(1);P(LEO19,{t:2,x:HX-.2,z:HZ+1,ry:0,s:.92,face:'happy:grin',aL:-2.7,zL:-.15,aR:.3});LEO19.g.updateMatrixWorld(true);pinTo(LBOX,LEO19,'L',-.84,.05);cam3(2,[HX-2.2,1.9,HZ+5.6],[HX-.1,1.6,HZ+1],46,0);townFX(2,'morning');grade('morning',.45);return}
 hroom(2,'gold');fridge(1);sitOn(LEO19,{t:2,x:HO+2.3,z:-1.75,y:-.06,ry:0,s:.92,face:'happy:smile',aR:-1.1,zR:.1});LBOX.visible=true;LBOX.position.set(HO+2.45,.83,-1.15);P(MUM19,{t:2,x:HO+3.6,z:-2.0,ry:2.0,face:'wide:o',aR:-1.6,zR:.2,aL:-.3});yogSet({x:FX+.25,y:1.25,z:FZ-.05,wave:1,t:2.1,s:1.2});cam3(2,[HO+3.4,2.0,1.6],[HO+4.4,1.5,-2],48,0)});
