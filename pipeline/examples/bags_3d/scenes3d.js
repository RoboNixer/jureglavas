// 2026-12-12 19:00 LIFE WITH vs WITHOUT: every week you forget your shopping bags, so you buy new ones -> the under-sink cupboard bursts.
// Take two: Sunday one text to Memopai 'Every Saturday at 9:50, remind me: take the shopping bags' -> Sat 9:50 ping at the door -> same two bags every week.
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),HO=500,HX=802.3,HZ=-10;
const m3=(a,b,k)=>[lerp(a[0],b[0],k),lerp(a[1],b[1],k),lerp(a[2],b[2],k)];
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3bagS=begin3d;begin3d=function(s,o){capMid(1450);return _b3bagS(s,o)};
function chatPanel2(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.5)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,520,740,720,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,520,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,590,740,50);avatar(250,580,40,4);txt('Memopai',312,566,40,'#ffffff',0,'900 ','left');txt('online',312,608,26,'#d0f0e8',0,'600 ','left');X.restore()}
function chip(s,y,p,col='#ffffff'){if(p<=0)return;UI();X.save();X.translate(540,y);const k=spring(p);X.scale(k,k);X.font="800 34px Inter,'Noto Color Emoji'";const w=Math.min(740,X.measureText(s).width+80);rr(-w/2,-38,w,76,38,'rgba(14,18,34,.9)',0);txt(s,0,2,34,col,0,'800 ');X.restore()}
function dayPill(s,x,y,p,col='#7CFC9A'){X.save();X.translate(x,y);const k=spring(p);X.scale(k,k);rr(-95,-36,190,72,36,'rgba(14,18,34,.88)',0);txt(s,0,2,30,col,0,'900 ');X.restore()}
const LBL=['You text Memopai 💬','It pings on time ⏰','Same 2 bags ✅'];
function hroom(t,mode){begin3d('home');homeMood(mode||'gold',t);sinkDoor(0)}
const AVB={x:HO+4.35,z:-2.95,cx:HO+3.6,cz:-1.2,rx:2.3,rz:1.5,h:1.0};
// A: Saturday kitchen: the under-sink cupboard bursts, a bag avalanche floods the floor, bags float; Dad knee-deep, Rosa points + shouts. Pull-back dolly then push to Dad.
function shotA(t,r,still){hroom(t,'gold');const op=still?1:eo(C((r-.15)/.35));sinkDoor(op);bagAvalanche(still?1:C((r-.2)/3.2),Object.assign({t},AVB));flyBags(t,{cx:HO+3.4,cy:2.3,cz:-.6,n:4});
 const kid=still?1:C((r-3.3)/.3);
 P(DAD47,{t,x:HO+3.3,z:-.7,y:-.35,ry:.35,face:r<3.4&&!still?'wide:o':'sleepy:flat',aL:-.6-Math.sin(t*5)*.1,zL:-.9,aR:-.6,zR:.9,hz:Math.sin(t*2)*.06,shake:!still&&r>.3&&r<1.2?.03:0});
 P(ROSA47,{t,x:HO+1.75,z:.9,ry:.55,s:.7,face:'wide:open',talk:!still&&r>3.4&&r<5.6?t:0,aR:-1.5-kid*.2,zR:.15,aL:-.3,hy:-.2,y:still?0:Math.abs(Math.sin(t*7))*.04*kid});
 const k=eio(C((still?1.5:r)/3.2)),k2=eio(C((r-3.6)/2.4));cam3(t,m3(m3([HO+3.0,1.5,3.0],[HO+2.1,1.9,6.2],k),[HO+2.6,1.75,4.6],still?0:k2),m3([HO+3.9,.8,-2.2],[HO+3.2,1.0,-.9],k),lerp(52,50,k),still?0:.4)}
sh(0,(t,r)=>{shotA(t,r,0);UI();const n=Math.round(lerp(60,97,C((r-.3)/3.0)));label3('You · bags bought this year: '+n+' 🛍️',C((r-.2)/.25))});
// B: the week on a snowy street: Dad walks home from the shop with a NEW bag each time (tracking), +1 pills; "Next week I'll remember."
sh(T('w1'),(t,r)=>{begin3d('town');townLight(t,'morning',HZ);snowGround(1);const D=T('r1')-T('w1'),L=D/3,i=Math.min(2,Math.floor(r/L)),q=(r-i*L)/L;
 const z=lerp(HZ-1.6,HZ+2.4,C(q/1.0));P(DAD47,{t,x:HX-.2,z,ry:0,walk:t,face:i==2&&q>.5?'happy:smile':'sleepy:flat',aR:0,zR:.12,aL:.3});
 const bb=[[HBAG[2]],[BAGS[3]],[BAGS[6],BAGS[8]]][i];DAD47.g.updateMatrixWorld(true);bb.forEach((g,j)=>{pinTo(g,DAD47,j?'L':'R',-.84,.05);g.rotation.set(Math.sin(t*9+j)*.15,0,0);g.scale.setScalar(.95)});
 cam3(t,[HX-2.0+Math.sin(r*.3)*.3,1.7,z+4.4],[HX-.1,1.25,z],46,.3);townLife(t,{snow:1,motes:0,birds:1,cars:0});townFX(t,'morning');grade('morning',.45);
 UI();label3(['MON','WED','SAT'][i]+' · forgot the bags 🛍️',C((q-.02)/.12));dayPill(['+1','+1','+2'][i]+' 🛍️',540,1240,C((q-.25)/.2),'#ffd23f');
 if(i==2)popTxt([540,560],'"Next week I\'ll remember."',(q-.35)/.6,'#ffffff',54)});
// C: rewind
sh(T('r1'),(t,r)=>{const tt=Math.max(.05,4.0-r*2.2);shotA(tt,tt,0);UI();
 X.save();X.globalAlpha=.18;for(let y=0;y<1920;y+=6){X.fillStyle=y%12?'#000':'#fff';X.fillRect(0,y,1080,2)}X.restore();
 const jy=(t*900)%1920;X.fillStyle='rgba(255,255,255,.25)';X.fillRect(0,jy,1080,26);
 txt('◀◀ REWIND',540,470,70,'#ffffff',12,'900 ');txt('SUNDAY',540,560,48,'#ffd23f',10,'900 ')});
// D: Sunday evening, tidy kitchen, Dad on the sofa arm types ONE message to Memopai
sh(T('s1'),(t,r)=>{hroom(t,'gold');
 P(DAD47,{t,x:HO+2.9,z:-1.2,ry:-.25,face:r>2.6?'happy:smile':'happy:o',hold:'phone',aR:-1.35,zR:-.2,aL:-.5,hx:.25});
 P(ROSA47,{t,x:HO+1.6,z:-.2,ry:.6,s:.7,face:'happy:smile',walk:t,aR:.2,aL:-.2});ROSA47.g.position.x=HO+1.0+((t*.4)%1)*.2;
 const k=eio(C(r/3.4));cam3(t,m3([HO+1.6,1.8,3.2],[HO+2.4,1.85,2.0],k),[HO+2.9,1.6,-1.2],46,.3);
 if(r>.6){chatPanel2(C((r-.6)/.3));
  if(r>.9)waBubble(870,700,620,'“Every Saturday at 9:50, remind me: take the shopping bags 🛍️”',1,C((r-.9)/.3),'19:02');
  if(r>2.1)waBubble(210,960,640,'✅ Got it! Every Saturday · 9:50 🔁',0,C((r-2.1)/.3),'19:02')}
 steps3(1,C((r-.2)/.35),{labels:LBL})});
// E: Saturday 9:50: Dad in the kitchen heads for the hall (walks left), ping, spins back, opens the cupboard, grabs 2 bags
sh(T('s2'),(t,r)=>{hroom(t,'gold');const back=C((r-1.0)/.45);const op=eo(C((r-1.6)/.35))*(1-eo(C((r-2.5)/.3)));sinkDoor(op);
 const x=r<1.0?lerp(HO+3.6,HO+2.4,eo(C(r/1.0))):lerp(HO+2.4,HO+3.9,eo(C((r-1.1)/.6)));
 P(DAD47,{t,x,z:-2.2,ry:back>0?lerp(-PI/2,.2,eo(back)):-PI/2,walk:r<1.0||(r>1.1&&r<1.7)?t:null,hold:'phone',aR:r>.4?-1.45:-.3,zR:-.2,face:r>.45?'wide:o':'happy:flat',hx:r>.4?.2:0,aL:r>2.0?-.2:0});
 if(r>2.0)handBag(0,DAD47,'L'),handBag(1,DAD47,'L',.12);
 const k=eio(C(r/2.8));cam3(t,m3([HO+1.4,1.9,4.0],[HO+2.0,1.8,3.2],k),[HO+3.1,1.55,-2.2],52,.3);
 notif(338,C((r-.35)/.25),'Memopai · 9:50','🛍️ Take the shopping bags!');steps3(2,C(r/.3),{y:620,labels:LBL})});
// F: snowy street, same 2 bags (green + blue) every week, tracking toward the shop; Week 1/2/3 pills
sh(T('s3'),(t,r)=>{begin3d('town');townLight(t,'day',HZ);snowGround(1);const z=lerp(HZ-1.6,HZ+2.0,C(r/3.4));
 P(DAD47,{t,x:HX-.2,z,ry:0,walk:t,face:'happy:grin',aR:0,aL:0});handBag(0,DAD47,'R');handBag(1,DAD47,'L');HBAG[0].rotation.x=Math.sin(t*9)*.15;HBAG[1].rotation.x=-Math.sin(t*9)*.15;
 const zz=z;cam3(t,[HX+1.6,1.8,zz+4.6],[HX-.2,1.3,zz],46,.3);townLife(t,{snow:1,motes:0,birds:1,cars:0});townFX(t,'day');grade('day',.4);
 UI();['WEEK 1','WEEK 2','WEEK 3'].forEach((s,i)=>{const p=C((r-.5-i*.6)/.3);if(p>0)dayPill(s+' ✅',330+i*210,1190,p)});steps3(3,C(r/.3),{labels:LBL})});
// G: sunny kitchen, the 2 bags on the table, Rosa unpacks; the cupboard door creaks open and one bag slides out, Dad nudges it shut
sh(T('p1'),(t,r)=>{hroom(t,'gold');const cr=C((r-1.4)/.5)*(1-C((r-2.8)/.3));sinkDoor(cr*.35,{t,bulge:r>.8&&r<1.4?1:0});
 const sl=C((r-1.6)/.6);const g=BAGS[5];g.visible=r>1.6&&r<2.9;g.position.set(HO+4.35+sl*.1,.2,-2.9+sl*.7);g.rotation.set(-1.3,0,.2);
 HBAG[0].visible=true;HBAG[0].position.set(HO+2.15,1.25,-1.35);HBAG[0].rotation.set(0,.3,0);HBAG[1].visible=true;HBAG[1].position.set(HO+2.6,1.25,-1.25);HBAG[1].rotation.set(0,-.2,0);
 P(ROSA47,{t,x:HO+1.8,z:-.6,ry:.4,s:.7,face:r>2.0?'happy:grin':'happy:smile',aR:-1.3+Math.sin(t*5)*.2,aL:-1.1});
 const nud=C((r-2.4)/.4);P(DAD47,{t,x:HO+3.3,z:-1.7,ry:r>1.5?.9:-.3,face:r>1.5&&r<2.5?'wide:o':'happy:smile',aR:-.4,aL:-.4,hy:r>1.5?.3:0});DAD47.LR.rotation.x=-nud*.6*(1-C((r-2.9)/.3));
 const k=eio(C(r/3.4));cam3(t,m3([HO+1.0,2.0,4.4],[HO+1.7,1.85,3.6],k),m3([HO+2.6,1.25,-1.4],[HO+3.5,1.05,-2.0],eio(C((r-1.2)/1.2))),48,.3);
 UI();if(r>2.4)chip('🛍️ Enough until 2031',1300,C((r-2.4)/.3),'#ffd23f')});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: frame-1 framing, still (avalanche settled)
sh(1000,(t,r)=>{shotA(2.0,6,1);cam3(2,[HO+2.2,1.8,5.6],[HO+3.6,.95,-1.2],54,0)});
// label-free stills for the grid post (2000+)
sh(2000,(t,r)=>{const q=r;
 if(q<1){shotA(2.0,6,1);cam3(2,[HO+2.0,1.7,6.0],[HO+3.6,.9,-1.2],56,0);return}
 if(q<2){hroom(2,'gold');P(DAD47,{t:2,x:HO+2.9,z:-1.2,ry:-.25,face:'happy:smile',hold:'phone',aR:-1.35,zR:-.2,aL:-.5,hx:.25});cam3(2,[HO+1.9,1.9,2.6],[HO+2.9,1.6,-1.2],46,0);return}
 if(q<3){begin3d('town');townLight(2,'day',HZ);snowGround(1);P(DAD47,{t:2,x:HX-.2,z:HZ,ry:.25,face:'happy:grin',aR:0,aL:0});handBag(0,DAD47,'R');handBag(1,DAD47,'L');cam3(2,[HX+.6,1.8,HZ+5.0],[HX-.2,1.2,HZ],44,0);townFX(2,'day');grade('day',.4);return}
 hroom(2,'gold');HBAG[0].visible=true;HBAG[0].position.set(HO+2.15,1.25,-1.35);HBAG[1].visible=true;HBAG[1].position.set(HO+2.6,1.25,-1.25);P(ROSA47,{t:2,x:HO+1.8,z:-.6,ry:.4,s:.7,face:'happy:grin',aR:-1.3,aL:-1.1});P(DAD47,{t:2,x:HO+3.3,z:-1.7,ry:-.3,face:'happy:smile',aR:-.4,aL:-.4});cam3(2,[HO+1.5,1.95,4.2],[HO+2.7,1.25,-1.4],48,0)});
