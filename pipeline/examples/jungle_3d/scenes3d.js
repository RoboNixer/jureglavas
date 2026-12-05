const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0);const HO=500,OX=600;
function sweat(x,y,t,a=1){X.save();X.globalAlpha=a;const yy=y+((t*60)%30);X.fillStyle='#8fd3ff';X.strokeStyle='#2b6c99';X.lineWidth=4;X.beginPath();X.moveTo(x,yy-26);X.quadraticCurveTo(x+16,yy,x,yy+8);X.quadraticCurveTo(x-16,yy,x,yy-26);X.fill();X.stroke();X.restore()}
function pill2(text,y,col,bg,p){if(p<=0)return;X.save();X.translate(540,y);const k=eo(C(p));X.scale(k,k);let fs=48;X.font="900 "+fs+"px Inter,'Noto Color Emoji'";while(X.measureText(text).width>620&&fs>30){fs-=2;X.font="900 "+fs+"px Inter,'Noto Color Emoji'"}const w=Math.min(X.measureText(text).width+70,720);X.fillStyle=bg;X.beginPath();X.roundRect(-w/2,-42,w,84,42);X.fill();X.fillStyle=col;X.textAlign='center';X.textBaseline='middle';X.fillText(text,0,3);X.restore()}
const DARK='rgba(14,18,34,.88)';
function room(t,o={}){begin3d('home');homeMood('gold',t);HOMERAIN.visible=false;jungle(t,Object.assign({night:1},o))}
function suits(xa,za,xb,zb){SUIT1.visible=true;SUIT1.position.set(xa,0,za);SUIT1.rotation.y=.1;SUIT2.visible=true;SUIT2.position.set(xb,0,zb);SUIT2.rotation.y=-.15}
// A: HOOK. crane over the couple's shoulders as they walk in with ski suitcases: the living room is a JUNGLE
sh(0,(t,r)=>{room(t);
 const w=C(r/2.2),hz=lerp(5.4,3.4,eo(w)),st=r>2.3;
 P(HMRS,{t,x:HO-.55,z:hz,ry:PI+(st?.15:0),walk:w<1?t:null,aR:-.15,aL:st?-1.2:null,hx:st?-.25:0});P(HORV,{t,x:HO+.55,z:hz+.1,ry:PI-(st?.2:0),walk:w<1?t:null,aL:-.15,aR:st?-1.1:null,hx:st?-.3:0});
 suits(HO-1.0,hz+.15,HO+1.0,hz+.2);
 const k=eio(C(r/3.8));cam3(t,mix3([HO+.2,1.9,10.6],[HO-.2,3.1,8.4],k),mix3([HO,1.6,2.0],[HO-.7,2.4,-1.4],k),lerp(52,58,k),.4);
 UI();pill2('BACK FROM SKIING ⛷️ · 2 WEEKS',345,'#ffe14d',DARK,C(sp(r-1.6,10,.5)))});
// B: reverse angle from inside the jungle: jaws drop, he dials 911
sh(T('s1'),(t,r)=>{room(t);
 const ph=r>2.4;P(HMRS,{t,x:HO-.5,z:2.2,ry:PI+.15,face:r>.6?'wide:o':'sleepy:flat',aL:-.9,aR:-.9,zL:.35,zR:-.35,lean:-.06});
 P(HORV,{t,x:HO+.5,z:2.3,ry:PI-.2,face:ph?'angry:open':'wide:o',talk:ph&&r>2.8,hold:ph?'phone':null,aR:ph?-2.6:-.3,zR:ph?-.55:.06,hy:ph?-.15:0});
 suits(HO-1.05,2.45,HO+1.05,2.5);
 const k=eio(C(r/4.5));cam3(t,mix3([HO+.55,1.75,-1.1],[HO+.3,1.8,-.7],k),[HO,1.6,2.3],68,.4);
 UI();pill2(ph?'📞 911 · calling...':'🌿 2 WEEKS LATER',345,ph?'#ff8a80':'#7CFC9A',DARK,ph?C(sp(r-2.5,12,.5)):C(sp(r-.3,10,.5)))});
// C: crane down: the chief pushes through the leaves, cops follow, tape goes round the ficus, lights through the window
sh(T('s2'),(t,r)=>{room(t,{cops:1,tape:r>2.2});
 const a=C(r/1.6),cz=lerp(4.8,1.4,eo(a));P(CHIEF,{t,x:HO+.2,z:cz,ry:PI+.3,walk:a<1?t:null,face:r>1.4?'angry:shout':'angry:flat',talk:r>1.4,aR:r>1.6?-1.5:null,zR:.3,hy:r>1.6?.5:0});
 const b=C((r-.5)/1.6);P(ROOK3,{t,x:HO+1.3,z:lerp(5.4,2.4,eo(b)),ry:PI,walk:b>0&&b<1?t:null,face:'wide:o'});
 const c2=C((r-.9)/1.5);P(COP2,{t,x:HO-1.2,z:lerp(5.4,2.6,eo(c2)),ry:PI-.3,walk:c2>0&&c2<1?t:null,face:'angry:flat'});
 P(HMRS,{t,x:HO-2.2,z:2.0,ry:.6,face:'wide:o'});P(HORV,{t,x:HO-1.6,z:2.6,ry:.8,face:'wide:flat',hold:'phone',aR:-.9});
 const k=eio(C(r/3.0));cam3(t,mix3([HO+2.2,5.8,9.4],[HO+1.4,2.4,7.0],k),mix3([HO-.4,1.0,-1.0],[HO-.3,1.9,0],k),lerp(56,50,k),.4);
 UI();pill2('🚨 CRIME SCENE: TOO GREEN 🌿',345,'#ffe14d',DARK,C(sp(r-2.6,12,.5)))});
// D: forensics: tilt up the ficus as the rookie's tape measure climbs; then the soil test
sh(T('s3'),(t,r)=>{room(t,{cops:1,tape:1});
 P(ROOK3,{t,x:HO-.1,z:-.5,ry:-.6,face:r<2.4?'wide:o':'sleepy:flat',aR:-2.4,zR:.15,hx:-.35});pinTo(TMEAS,ROOK3,'R',-.86,.1);TMEAS.rotation.set(0,-.6,0);TMEAS.tape.scale.y=lerp(.1,4.6,eio(C((r-.2)/2.0)));
 const pk=r>2.5;P(COP2,{t,x:HO-1.9,z:-.6,ry:.7,lean:pk?.45:0,face:'angry:flat',aR:pk?-.6+Math.sin(t*12)*.1:-.2});
 const up=eio(C(r/2.3)),dn=eio(C((r-2.5)/1.2));
 cam3(t,mix3(mix3([HO+.4,1.0,2.6],[HO+.6,2.6,3.6],up),[HO+.9,2.5,3.6],dn),mix3(mix3([HO-.8,1.0,-1.3],[HO-.8,4.6,-1.4],up),[HO-1.3,.9,-1.0],dn),50,.3);
 UI();if(r<2.5)pill2('📏 FICUS: +'+(Math.max(0,eio(C((r-.2)/2.0))*2)).toFixed(1)+' m',345,'#ffe14d',DARK,C(sp(r-.2,10,.5)));else pill2('💧 SOIL: STILL DAMP',345,'#8fd3ff',DARK,C(sp(r-2.6,12,.5)))});
// E: RAID next door: night street, cop cars, the door swings open: Luka with a watering can and his phone
sh(T('s4'),(t,r)=>{begin3d('house');houseNight(t,{door:C((r-1.1)/.6),cops:1});placeCops([-4.3,6.4,.12],[4.4,6.8,PI-.1],OX);
 P(CHIEF,{t,x:OX-.75,z:lerp(-.6,-2.5,eo(C(r/1.2))),ry:PI,walk:r<1.2?t:null,aR:r>.9&&r<1.3?-1.6:-.2});P(ROOK3,{t,x:OX+.8,z:lerp(.2,-2.2,eo(C(r/1.3))),ry:PI-.2,walk:r<1.3?t:null});
 const op=r>1.5;P(LUKA,{t,x:OX,z:-3.45,ry:0,face:op?'wide:o':'happy:smile',hold:'phone',aR:-1.1,zR:.15,aL:-.7});LUKA.g.visible=r>1.2;pinTo(CAN3,LUKA,'L',-.82,.24);CAN3.rotation.set(0,0,0);CAN3.visible=r>1.2;
 const k=eio(C(r/4.2));cam3(t,mix3([OX+1.6,2.6,6.0],[OX+.5,1.85,1.4],k),mix3([OX,1.4,-2.6],[OX,1.6,-3.3],k),46,.4);
 UI();pill2('🚔 RAID · NEXT DOOR',345,'#ffe14d',DARK,C(sp(r-.3,10,.5)))});
// F: close orbit on Luka: the Memopai ping on his phone (Mon 18:00)
sh(T('s5'),(t,r)=>{begin3d('house');houseNight(t,{door:1,cops:1});placeCops([-4.3,6.4,.12],[4.4,6.8,PI-.1],OX);
 P(LUKA,{t,x:OX,z:-3.45,ry:0,face:r>1.2?'happy:smile':'wide:smile',hold:'phone',aR:-1.45,zR:.2,aL:-.7,hx:.15});pinTo(CAN3,LUKA,'L',-.82,.24);CAN3.rotation.set(0,0,0);CAN3.visible=true;
 P(CHIEF,{t,x:OX-.8,z:-2.3,ry:PI+.3,face:'angry:flat'});P(ROOK3,{t,x:OX+.75,z:-2.2,ry:PI-.35,face:'wide:o',lean:.1});
 const k=eio(C(r/5));cam3(t,mix3([OX-.2,2.0,.9],[OX+.9,2.0,.5],k),[OX,1.65,-3.3],44,.4);
 UI();notif(338,C((r-.2)/.35),'Memopai ⏰ Mon 18:00','Water the Horvats’ plants 🪴')});
// G: the chat: who set it up (Mr Horvat, before the trip) + Luka accepted once
sh(T('s6'),(t,r)=>{NOFX=0;UI();burst('#1f4a2e','#3f7a4a',t*.25);
 phoneUI(540,lerp(990,950,eo(r/6)),lerp(1.0,1.08,eo(r/6)),r,{list:[{a:0,date:'SAT 21 NOV · 08:10 · MR HORVAT'},
  {a:.3,me:1,text:'Every Mon & Thu at 18:00, remind Luka: water our plants 🪴',time:'08:10'},
  {a:2.4,me:0,text:'✅ Invite sent to Luka 👋',time:'08:10'},
  {a:4.0,me:0,text:'✓ Luka accepted · Mon & Thu 18:00 🔁',time:'08:14'}]})});
// H: back in the jungle: everyone turns to Mr Horvat; push-in, he sweats, she glares
sh(T('s7'),(t,r)=>{room(t,{cops:1,tape:1});
 P(HORV,{t,x:HO+.15,z:1.2,ry:.1,face:r>.4?'wide:flat':'wide:o',talk:r>.3&&r<1.4,aR:-.5,aL:-.5,zR:.3,zL:-.3,hy:-.1});
 P(HMRS,{t,x:HO-.65,z:1.0,ry:lerp(.2,.9,eo(C(r/.6))),face:'angry:flat',aL:-.4,aR:-.4,zL:.5,zR:-.5});
 P(CHIEF,{t,x:HO+1.2,z:1.0,ry:-.8,face:'angry:flat'});P(ROOK3,{t,x:HO+1.0,z:-.2,ry:-.5,face:'wide:o'});
 const k=eio(C(r/1.8));cam3(t,mix3([HO+.1,2.0,6.4],[HO+.15,2.15,4.5],k),[HO+.05,1.85,1.0],44,.4);
 UI();const h=scr3(HO+.5,2.55,1.4);if(r>.6)sweat(h[0],h[1],t,C((r-.6)/.3))});
// I: 'Arrest the ficus!' orbit around the ficus, the rookie snaps giant cuffs on the trunk, ARRESTED
sh(T('s8'),(t,r)=>{room(t,{cops:1,tape:1,cuffs:r>1.5});
 P(CHIEF,{t,x:HO+.9,z:.5,ry:-.75,face:r>1.7?'smug:smile':'angry:shout',talk:r<1.6,aR:-1.5,zR:.25});
 P(ROOK3,{t,x:HO-.2,z:-1.15,ry:-1.5,face:'sleepy:flat',aR:r<1.5?-1.2:-.6,aL:r<1.5?-1.2:-.6});
 P(HORV,{t,x:HO+1.6,z:1.4,ry:-.5,face:'sleepy:flat'});P(HMRS,{t,x:HO+2.2,z:1.1,ry:-.6,face:'angry:flat'});
 const a=lerp(-.45,-.15,eio(C(r/2.8)));cam3(t,[HO-1.0+Math.sin(a)*5.0,2.0,-1.5+Math.cos(a)*5.0],[HO-.6,1.75,-1.2],52,.4);
 UI();if(r>1.6)stampBig('ARRESTED','#e53935',-.14,C((r-1.6)/.22),600)});
sh(T('cta'),(t,r)=>{endcard(t,r)});
// cover: the jungle behind police tape, couple with suitcases staring, chief pointing at the ficus, cop lights
sh(1000,(t,r)=>{room(1.3,{cops:1,tape:1});
 P(HMRS,{t,x:HO-.35,z:1.6,ry:.15,face:'wide:o',aL:-.9,aR:-.9,zL:.35,zR:-.35});P(HORV,{t,x:HO+.55,z:1.7,ry:-.1,face:'wide:o',hold:'phone',aR:-2.6,zR:-.55});
 suits(HO-.9,1.8,HO+1.1,1.9);P(CHIEF,{t,x:HO+1.6,z:.4,ry:-.9,face:'angry:shout',aR:-1.5,zR:.25});
 cam3(t,[HO+.1,2.4,6.3],[HO-.2,2.9,-.5],52,0)});
