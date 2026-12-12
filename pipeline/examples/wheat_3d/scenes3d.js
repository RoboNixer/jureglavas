// ===== 2026-12-12 22:00 REMINDER FOR TOMORROW 'Last Christmas, Gran's wheat was knee-high. And yours was a bowl of mud.' =====
// Uses kit v49 wheat3d.js (Christmas-wheat bowls, seed bag, falling grains, XTREE2, table runner) in the HOME set.
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),HO=500;
function C3(v,a,b){return Math.max(a,Math.min(b,v))}
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
const GB=mkWheat(SC,HO+2.42,.81,-.82,{ribbon:1,candle:1}),YB=mkWheat(SC,HO+3.18,.81,-.82,{ribbon:1,col:0xfbe3d3,band:0xd62828});
const _b3dw=begin3d;begin3d=function(s,o){[GB,YB,SEEDBAG,XTREE2,XRUN,KSTOOL].forEach(p=>p.visible=false);GRAINS.forEach(g=>g.visible=false);return _b3dw(s,o)};
// cast: GRAN52 (grey bun, glasses, lilac cardigan), MUM52 (= YOU: black pony + gold tie, red Christmas jumper with snowflakes), KID52 (curly, green jumper)
const GRAN52=mkChar({shirt:0xa98fd6,pants:0x5d4e6d,hair:0xdedede,style:'bun',glasses:1,skin:0xf2d2b6,shoes:0x6b4a2e});
const MUM52=mkChar({shirt:0xc0392b,pants:0x2f3640,hair:0x161010,style:'pony',tiec:0xf2c94c,skin:0x8d5a3b,shoes:0xf2f2f2});
[[0,1.32],[-.2,1.08],[.2,1.08],[0,.92]].forEach(([x,y])=>box(.07,.07,.02,0xffffff,x,y,.18,MUM52.body,false));box(.64,.06,.36,0xffffff,0,1.4,0,MUM52.body,false);
const KID52=mkChar({shirt:0x27ae60,pants:0x34405a,skin:0x8d5a3b,shoes:0xe74c3c});addCurly(KID52,0x3a2414);box(.64,.07,.36,0xd62828,0,1.0,0,KID52.body,false);
function room(t,mood='gold',o={}){begin3d('home');homeMood(mood,t);xtree2(t);XRUN.visible=o.run!==0;if(o.eve){HEMI.intensity*=.62;SUN.intensity*=.5;HEMI.color.set(0xffd9b0);SC.background=new THREE.Color(0x2a2140)}}
const GX=HO+2.3,GZ=-1.62;
function gran(t,o={}){P(GRAN52,Object.assign({t,x:GX,z:GZ,y:-.06,ry:.1,aL:-1.1,aR:-1.1,zL:-.1,zR:.1,face:'happy:smile',hx:.1},o));sitPose(GRAN52)}
function mum(t,o={}){P(MUM52,Object.assign({t,x:HO+3.55,z:-2.1,ry:-.15,face:'sleepy:flat',hx:.25},o))}
const KSTOOL=new THREE.Group();SC.add(KSTOOL);box(.42,.48,.42,0x8a5a30,0,.24,0,KSTOOL);box(.46,.05,.46,0xd62828,0,.49,0,KSTOOL,false);
function kid(t,o={}){KSTOOL.visible=o.x==null;KSTOOL.position.set(HO+2.8,0,-1.5);P(KID52,Object.assign({t,x:HO+2.8,z:-1.5,y:.5,ry:0,s:.66,face:'wide:o',hx:.2},o))}
function tag2(x,y,text,a,bg='#ffffff',fg='#1b1b1f',sz=40){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font=`900 ${sz}px 'Inter Display',Inter,'Noto Color Emoji'`;const w=X.measureText(text).width+56;const cx=C3(x,150+w/2,900-w/2),cy=C3(y,330,1380);
 X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=16;rr(cx-w/2,cy-34,w,68,34,bg,0);X.shadowColor='transparent';txt(text,cx,cy+2,sz,fg,0,'900 ');X.restore()}
function chip(text,y,a,bg='#ffffff',fg='#1b1b1f'){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font="900 44px 'Inter Display',Inter,'Noto Color Emoji'";const w=Math.min(740,X.measureText(text).width+76);X.shadowColor='rgba(0,0,0,.3)';X.shadowBlur=18;rr(540-w/2,y-40,w,80,40,bg,0);X.shadowColor='transparent';txt(text,540,y+2,44,fg,0,'900 ');X.restore()}
function popTxt(xy,text,p,col='#ffffff',sz=60){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C3(x,260,820),C3(y,420,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
// big tear-off calendar page (2D) for 'tomorrow'
function calPage(t,p,o={}){if(p<=0)return;UI();X.save();const k=spring(C(p*1.4));X.translate(540,o.y||720);X.rotate((1-k)*-.25+Math.sin(t*2)*.012);X.scale(.6+.4*k,.6+.4*k);X.globalAlpha=C(p*2);
 X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=40;rr(-250,-260,500,520,36,'#fffdf7',0);X.shadowColor='transparent';X.save();X.beginPath();X.roundRect(-250,-260,500,520,36);X.clip();X.fillStyle='#d62828';X.fillRect(-250,-260,500,120);X.restore();
 for(let i=0;i<6;i++)circ(-190+i*76,-262,12,'#555',0);txt(o.top||'SUNDAY',0,-198,58,'#ffffff',0,'900 ');txt(o.num||'13',0,-20,200,'#1b1b1f',0,'900 ');txt(o.mon||'DECEMBER',0,110,48,'#d62828',0,'900 ');txt(o.sub||"St Lucy's Day 🌾",0,190,42,'#3d6b2a',0,'800 ');X.restore()}
// WhatsApp chat (from listhow_3d sitePhone3, chat screen only)
function chatPhone(t,o={}){UI();const cx=o.x||540,cy=o.y||1010,s=o.s||.98;X.save();X.translate(cx,cy);X.scale(s,s);X.translate(-250,-485);
 X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=50;rr(-14,-14,528,998,70,'#111317',0);X.shadowColor='transparent';X.save();X.beginPath();X.roundRect(0,0,500,970,58);X.clip();
 X.fillStyle='#ece5dd';X.fillRect(0,0,500,970);X.fillStyle='#075e54';X.fillRect(0,0,500,150);avatar(80,100,34,4);txt('Memopai',130,86,34,'#fff',0,'800 ','left');txt(o.typing?'typing…':'online',130,122,24,'#cfe9e4',0,'600 ','left');
 const D='#1b1b1f';const B=(y,str,me,a,w=330)=>{if(a<=0)return;X.save();X.globalAlpha=C(a);X.font="700 36px Inter,'Noto Color Emoji'";const lines=wrapT(str,w-40,X.font);const h=lines.length*46+36;const bx=me?470-w:30;rr(bx,y+(1-C(a))*30,w,h,22,me?'#dcf8c6':'#ffffff',0);lines.forEach((l,i)=>txt(l,bx+20,y+(1-C(a))*30+40+i*46,36,D,0,'700 ','left'));X.restore()};
 (o.msgs||[]).forEach(m=>B(m[0],m[1],m[2],m[3],m[4]||360));X.restore();rr(190,14,120,30,15,'#111317',0);X.restore()}
const LBL=['You text Memopai 💬','Sun 10:00: ping! ⏰','Planted on time ✅'];
// ---------- A: HOOK. Christmas Eve, Gran's knee-high wheat vs your bowl of mud; the one sprout flops over ----------
function shotA(t,r,o={}){room(t,'gold',{eve:1});const flop=o.still?0:C((r-(T('k1')-T('h1'))-.6)/.7);
 wheatGrow(GB,1,t);wheatGrow(YB,0,t,{droop:flop,ribbon:0});
 gran(t,{face:r>1.2?'happy:smile':'happy:smile',hy:Math.sin(r*1.3)*.15,aR:-1.25+Math.sin(t*2)*.05,tilt:Math.sin(t*1.5)*.02});
 mum(t,{face:flop>.3?'sad:flat':'sleepy:flat',hy:-.1,aR:-.4,zR:.25});
 const kk=T('k1')-T('h1');kid(t,{face:r>kk?'sad:o':'wide:o',talk:r>kk&&r<kk+1.6,aR:r>kk+.2&&r<kk+1.4?-1.4:-.1,zR:.1,hop:o.still?0:Math.abs(Math.sin(r*5))*.03});
 const k=eio(C(r/(o.dur||6.5)));cam3(t,mix3([HO+2.8,3.0,5.0],[HO+2.95,2.05,3.0],k),mix3([HO+2.8,1.2,-1.1],[HO+2.85,1.38,-1.0],k),46,.3);grade('night',.25)}
sh(0,(t,r)=>{shotA(t,r);chip('Last Christmas Eve 🎄',400,C((r-.1)/.3)*(1-C((r-2.2)/.3)));
 const g=proj(HO+2.42,1.45,-.82),y=proj(HO+3.18,1.05,-.82);tag2(g[0],g[1]-30,'Gran 🌾',C((r-2.1)/.3));tag2(y[0],y[1]-60,'You 🟫',C((r-2.9)/.3),'#3b2a20','#ffffff');
 const kk=T('k1')-T('h1');if(r>kk+1.15&&r<kk+2.1){popTxt([y[0],y[1]-160],'flop.',(r-kk-1.15)/.95,'#ffd23f',62)}});
// ---------- B: tonight (Saturday): the empty bowl + seed bag, the calendar page drops in: SUNDAY 13 DECEMBER ----------
sh(T('s1'),(t,r)=>{room(t,'gold',{eve:1});wheatGrow(YB,0,t,{ribbon:0});YB.position.set(HO+2.8,.81,-.75);SEEDBAG.visible=true;SEEDBAG.position.set(HO+3.25,.81,-.95);SEEDBAG.rotation.y=-.4;
 mum(t,{x:HO+2.8,z:-1.7,ry:0,face:r>2.6?'wide:o':'sleepy:flat',hold:'phone',aR:-1.0,zR:.15,hx:.35,hy:Math.sin(r*.8)*.1});
 const k=eio(C(r/4.8));cam3(t,mix3([HO+1.0,2.6,3.0],[HO+2.6,2.0,2.6],k),mix3([HO+2.4,1.3,-1.3],[HO+2.8,1.45,-1.2],k),44,.3);grade('night',.32);
 chip('Tonight · Saturday 🌙',400,C((r-.1)/.3)*(1-C((r-1.6)/.3)));calPage(t,C((r-1.9)/.6),{y:760})});
YB.position.set(HO+3.18,.81,-.82);
// ---------- C: the message to Memopai (s2 + s3) ----------
function chatBg(t,r,a0){room(t,'gold',{eve:1});wheatGrow(YB,0,t,{ribbon:0});YB.position.set(HO+2.8,.81,-.75);SEEDBAG.visible=true;SEEDBAG.position.set(HO+3.25,.81,-.95);SEEDBAG.rotation.y=-.4;
 mum(t,{x:HO+2.8,z:-1.7,ry:0,face:'happy:smile',hold:'phone',aR:-1.25,zR:.15,hx:.35});
 const a=a0+r*.06;cam3(t,[HO+2.8+Math.sin(a)*3.6,2.2,-1.0+Math.cos(a)*3.6],[HO+2.8,1.1,-1.0],46,.3);grade('night',.3);UI();X.fillStyle='rgba(8,12,26,.55)';X.fillRect(0,0,1080,1920)}
sh(T('s2'),(t,r)=>{chatBg(t,r,-.35);const fl=eo(C((r-.3)/.5));chatPhone(t,{y:lerp(1500,1010,fl),s:lerp(.5,.98,fl),msgs:[]});
 chip('Memopai = reminder friend 💬',400,C((r-.2)/.3))});
sh(T('s3'),(t,r)=>{chatBg(t,r,-.15);const D=T('s4')-T('s3');
 chatPhone(t,{typing:r>1.2&&r<1.7,msgs:[[190,'Tomorrow at 10, remind me: plant the Christmas wheat 🌾',1,C((r-.05)/.3),440],[440,'✅ Got it! Sun · 10:00 · Plant the Christmas wheat 🌾',0,C((r-1.75)/.3),440]]});
 steps3(1,C(r/.3),{labels:LBL})});
// ---------- D: Sunday 10:00, ping -> she pours the seeds, the kid watches ----------
sh(T('s4'),(t,r)=>{room(t,'gold');grade('morning',.25);YB.position.set(HO+2.8,.81,-.75);wheatGrow(YB,0,t,{ribbon:0});
 const pour=C((r-1.0)/1.6);SEEDBAG.visible=true;SEEDBAG.position.set(HO+2.95,1.25+.1*Math.sin(r*3),-.9);SEEDBAG.rotation.set(0,-.3,1.1*eo(C((r-.8)/.3)));
 mum(t,{x:HO+2.85,z:-1.6,ry:-.05,face:r<.9?'wide:o':'happy:smile',hold:r<.9?'phone':null,aR:r<.9?-1.25:-1.55,aL:r<.9?-.2:-1.3,zR:.15,zL:-.25,hx:.45});
 kid(t,{x:HO+2.05,z:-1.35,y:0,ry:.45,face:'happy:grin',hop:Math.abs(Math.sin(r*6))*.05*(r>1.2?1:0),aL:r>1.2?-2.6:-.1,aR:r>1.2?-2.6:-.1});
 seedFall([HO+2.95,1.2,-.85],[HO+2.8,.96,-.75],pour,t);
 const k=eio(C(r/2.8));cam3(t,mix3([HO+1.7,2.4,2.6],[HO+2.3,2.2,2.4],k),[HO+2.7,1.5,-1.05],48,.3);
 notif(338,C(r/.2)*(1-C((r-1.3)/.25)),'Memopai · Sun 10:00','🌾 Plant the Christmas wheat');steps3(2,C((r-1.35)/.3),{labels:LBL});
 if(r>1.1&&r<2.4){const p=proj(HO+2.8,1.15,-.75);popTxt([p[0],p[1]-120],'PING!',(r-1.1)/1.3,'#25d366',72)}});
// ---------- E: 12-day time-lapse: orbit round the bowl, the wheat grows, days flip, light flickers day/night ----------
sh(T('s5'),(t,r)=>{const D=T('p1')-T('s5');const g=eio(C((r-.15)/(D-.35)));room(t,'gold');YB.position.set(HO+2.8,.81,-.75);wheatGrow(YB,g,t,{ribbon:0,wind:.6});
 const day=Math.min(12,1+Math.floor(g*11.99));const a=-.9+r*.9;cam3(t,[HO+2.8+Math.sin(a)*1.6,1.35+g*.25,-.75+Math.cos(a)*1.6],[HO+2.8,.95+g*.18,-.75],44,.2);
 const nt=Math.sin(r*14)>0?1:0;UI();X.fillStyle=`rgba(10,20,60,${.32*nt})`;X.fillRect(0,0,1080,1920);grade('morning',.2);
 chip('Day '+day+' of 12 🌱',400,C(r/.25),'#e8ffe9');steps3(3,C((r-.9)/.3),{labels:LBL,y:470})});
// ---------- F: PAYOFF in frame-1 framing: Christmas Eve, two knee-high bowls; Gran checks twice, then asks who reminded you ----------
function shotF(t,r,o={}){room(t,'gold',{eve:1});YB.position.set(HO+3.18,.81,-.82);wheatGrow(GB,1,t);wheatGrow(YB,1,t,{candle:0});
 const look=o.still?0:Math.sin(C((r-.3)/1.6)*PI*2);const ph=!o.still&&r>2.0;
 gran(t,{face:ph?'happy:grin':'wide:o',hy:-look*.45,lean:o.still?0:.12,hx:.25,hold:ph?'phone':null,aR:ph?-1.3:-1.1});
 mum(t,{face:'happy:grin',hx:.2,hy:-.15,aR:-.4,zR:.25});
 kid(t,{face:'happy:grin',hop:o.still?0:Math.abs(Math.sin(r*6))*.06,aL:-2.5,aR:-2.5});
 const k=eio(C(r/3.0));cam3(t,mix3([HO+2.95,2.05,3.0],[HO+2.85,2.3,3.8],k),[HO+2.85,1.38,-1.0],46,.3);grade('night',.25)}
sh(T('p1'),(t,r)=>{shotF(t,r);chip('This Christmas Eve 😌',400,C((r-.2)/.3)*(1-C((r-1.9)/.2)));
 if(r>2.1)tag2(540,400,'“Who reminded you?” 👀',C((r-2.1)/.3),'#fff6d6')});
sh(T('cta'),(t,r)=>{USE3D=false;endcard(t,r)});
// cover + label-free stills (grid / Stories)
sh(1000,(t,r)=>{shotA(t,1,{still:1});cam3(t,[HO+2.95,2.05,3.0],[HO+2.85,1.38,-1.0],46,0);grade('night',.25)});
sh(2000,(t,r)=>{shotA(t,1,{still:1});cam3(t,[HO+3.0,1.75,1.75],[HO+2.82,1.0,-.9],46,0);grade('night',.22)});
sh(2001,(t,r)=>{shotF(t,1,{still:1})});
