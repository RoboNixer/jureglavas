const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0);const DX=1300,HO=500;
function sweat(x,y,t,a=1){X.save();X.globalAlpha=a;const yy=y+((t*60)%30);X.fillStyle='#8fd3ff';X.strokeStyle='#2b6c99';X.lineWidth=4;X.beginPath();X.moveTo(x,yy-26);X.quadraticCurveTo(x+16,yy,x,yy+8);X.quadraticCurveTo(x-16,yy,x,yy-26);X.fill();X.stroke();X.restore()}
function pill2(text,y,col,bg,p){if(p<=0)return;X.save();X.translate(540,y);const k=eo(C(p));X.scale(k,k);let fs=48;X.font="900 "+fs+"px Inter,'Noto Color Emoji'";while(X.measureText(text).width>620&&fs>30){fs-=2;X.font="900 "+fs+"px Inter,'Noto Color Emoji'"}const w=Math.min(X.measureText(text).width+70,720);X.fillStyle=bg;X.beginPath();X.roundRect(-w/2,-42,w,84,42);X.fill();X.fillStyle=col;X.textAlign='center';X.textBaseline='middle';X.fillText(text,0,3);X.restore()}
const DARK='rgba(14,18,34,.88)';
function clinic(t,o={}){begin3d('dent',{bg:0xbfe3d6});dentMood(t,o)}
function dentPhone(t,r,on){P(DENTI,{t,x:DX+1.0,z:-.15,ry:-.6,face:on?'wide:o':'wide:smile',hold:on?'phone':null,aR:on?-2.5:-.3,zR:on?.35:.06,talk:on&&r>2.3,hy:on?.2:0})}
// A: HOOK. patient grinning in the chair, 5 min early; the dentist stares, then dials 911. dolly push-in
sh(0,(t,r)=>{clinic(t,{lamp:0});
 patSit(t,{face:'happy:grin',aR:r<1.6?-2.6+Math.sin(t*8)*.25:-.3,zR:r<1.6?.3:.06});
 dentPhone(t,r,r>1.7);
 const k=eio(C(r/3.7));cam3(t,mix3([DX+.6,2.4,6.2],[DX+.45,2.0,4.3],k),mix3([DX+.45,1.3,.1],[DX+.6,1.55,.2],k),46,.4);
 UI();if(r<1.75)pill2('APPOINTMENT 09:00 · NOW 08:55 🦷',345,'#ffffff',DARK,C(sp(r-.2,10,.5)));else pill2('📞 911',345,'#ffe14d','rgba(150,10,10,.9)',C(sp(r-1.8,12,.5)))});
// B: orbit: six years of missed check-ups flash by, today early
sh(T('s1'),(t,r)=>{clinic(t,{lamp:0});
 patSit(t,{face:'happy:smile',hy:Math.sin(t*1.5)*.2});dentPhone(t,r+3,1);
 const a=lerp(-.55,.25,eio(C(r/3.1)));cam3(t,[DX+.4+Math.sin(a)*4.2,1.95,.3+Math.cos(a)*4.2],[DX+.4,1.4,.1],48,.4);
 UI();const yrs=['2019 ❌','2020 ❌','2021 ❌','2022 ❌','2023 ❌','2024 ❌'];if(r<2.0){const n=Math.min(6,1+Math.floor(r/.3));pill2('MISSED: '+yrs.slice(Math.max(0,n-3),n).join(' '),345,'#ff8a80',DARK,1)}else pill2('TODAY: 5 MIN EARLY ✅',345,'#7CFC9A',DARK,C(sp(r-2.0,12,.5)))});
// C: crane down: the chief storms in through the door with a megaphone, rookie + cop follow, washes flash
sh(T('s2'),(t,r)=>{clinic(t,{cops:1,lamp:0});
 const a=C(r/1.9);P(CHIEF,{t,x:DX+lerp(5.6,1.25,eo(a)),z:lerp(-3.2,.9,eo(a)),ry:lerp(-.6,-1.2,a),walk:a<1?t:null,face:r>1.7?'angry:shout':'angry:flat',talk:r>1.7,aR:-1.5,zR:.3,hy:r>1.7?.25:0});pinTo(MEGA,CHIEF,'R',-.8,.3);MEGA.rotation.set(0,lerp(-.6,-1.2,a),0);
 const b=C((r-.6)/1.8);P(ROOK3,{t,x:DX+lerp(5.8,2.9,eo(b)),z:lerp(-3.2,-.6,eo(b)),ry:-1.0,walk:b>0&&b<1?t:null,face:'wide:o'});
 const c2=C((r-1.0)/1.8);P(COP2,{t,x:DX+lerp(6.0,3.4,eo(c2)),z:lerp(-3.0,1.2,eo(c2)),ry:-1.3,walk:c2>0&&c2<1?t:null,face:'angry:flat'});
 const up=r>2.2;patSit(t,{face:up?'wide:o':'happy:smile',aL:up?-2.9:-.2,aR:up?-2.9:-.3,zL:up?.2:0,zR:up?-.2:.06});
 P(DENTI,{t,x:DX-1.2,z:.9,ry:.6,face:'wide:o',aL:-.9,aR:-.9});
 const k=eio(C(r/3.4));cam3(t,mix3([DX+1.0,4.3,7.4],[DX+.6,2.1,5.2],k),mix3([DX+1.5,.6,-1],[DX+.6,1.4,.1],k),lerp(56,50,k),.4);
 UI();if(r>3.9)pill2('🚨 CLINIC SEALED',345,'#ffe14d','rgba(150,10,10,.9)',C(sp(r-3.9,12,.5)))});
// D: the X-ray light box: dolly across as the chief + rookie read it, twice: SAME TEETH
sh(T('s3'),(t,r)=>{const ok=r>1.7;clinic(t,{cops:1,xr:ok,lamp:0});
 P(CHIEF,{t,x:DX+1.3,z:-2.3,ry:PI+.15,face:ok?'angry:flat':'sleepy:flat',hx:-.15,aL:-.2});pinTo(MEGA,CHIEF,'R',-.8,.3);MEGA.rotation.set(0,PI,0);
 P(ROOK3,{t,x:DX+3.5,z:-2.4,ry:PI-.35,face:ok?'wide:o':'sleepy:flat',aR:-1.4,zR:.2,hx:-.15});
 patSit(t,{face:'happy:grin'});
 const k=eio(C(r/3));cam3(t,mix3([DX+.4,2.3,3.8],[DX+2.3,2.5,2.6],k),mix3([DX+.6,1.6,-1],[DX+2.4,2.5,-3.8],k),46,.3);
 UI();if(!ok)pill2('X-RAY #'+(r<.85?1:2),345,'#9ad7ff',DARK,C(sp(r-.1,10,.5)));else pill2('STILL HIS TEETH ✅',345,'#7CFC9A',DARK,C(sp(r-1.75,12,.5)))});
// E: interrogation: the chief aims the dental lamp at him and shouts. low push-in, lamp swings
sh(T('s4'),(t,r)=>{clinic(t,{cops:1,lamp:1,swing:.25,aim:.1});
 patSit(t,{face:'wide:o',hx:-.15});
 P(CHIEF,{t,x:DX+1.0,z:-.45,ry:-1.15,face:'angry:shout',talk:1,aL:-2.2,zL:-.3,lean:.15});pinTo(MEGA,CHIEF,'R',-.8,.3);MEGA.rotation.set(0,-1.15,0);
 P(ROOK3,{t,x:DX-2.3,z:-1.4,ry:.7,face:'wide:o'});
 const k=eio(C(r/2.2));SHK=r<.35?6:0;cam3(t,mix3([DX-1.5,1.7,5.0],[DX-1.1,1.75,4.0],k),[DX+.5,1.6,0],50,.4);SHK=0;
 UI();pill2('💡 INTERROGATION',345,'#ffe14d',DARK,C(sp(r-.2,12,.5)))});
// F: he lifts his phone -> the chat from last week
sh(T('s5'),(t,r)=>{if(r<1.3){clinic(t,{cops:1,lamp:1,aim:.1});
  patSit(t,{face:'happy:smile',hold:'phone',aR:lerp(-.3,-1.7,eo(C(r/.6))),zR:.2});P(CHIEF,{t,x:DX+1.0,z:-.45,ry:-1.15,face:'wide:o',lean:.2,hx:.2});
  const k=eio(C(r/1.3));cam3(t,mix3([DX-1.2,2.0,4.2],[DX-.8,1.8,3.3],k),[DX+.3,1.5,.2],44,.3);return}
 NOFX=0;UI();burst("#0f4a44","#1f9e8a",t*.25);const q=r-1.3;
 phoneUI(540,lerp(990,950,eo(q/4)),lerp(1.0,1.08,eo(q/4)),q,{list:[{a:0,date:'WED 2 DEC · 21:14'},
  {a:.3,me:1,text:'Remind me Wednesday at 8: dentist at 9 🦷',time:'21:14'},
  {a:1.7,me:0,text:'✅ Got it! Wed 9 Dec · 08:00 🦷',time:'21:14'}]})});
// G: this morning at home: 08:00 ping, 'snooze', 08:10 ping again, he grabs his coat and goes
sh(T('s6'),(t,r)=>{begin3d('home');homeMood('gold',t);HOMERAIN.visible=false;JUNG.visible=false;
 const go=r>3.9,gx=go?lerp(0,1.6,eo(C((r-3.9)/1.1))):0;
 P(PATI,{t,x:HO+gx,z:1.6,ry:go?.9:.1,walk:go?t:null,face:go?'happy:grin':(r>1.3&&r<2.6?'sleepy:flat':'wide:smile'),hold:'phone',aR:go?-.4:-1.5,zR:.2,holdL:go?null:'mug',lean:r>1.3&&r<2.6?-.08:0});
 const k=eio(C(r/5));cam3(t,[HO-.5+gx*.7,1.9,lerp(5.0,4.2,k)],[HO+gx*.8,1.5,1.6],48,.4);
 UI();const n1=C((r-.15)/.3)*C((1.5-r)/.25),n2=C((r-2.6)/.3)*C((3.95-r)/.25);
 if(n1>0)notif(338,n1,'Memopai ⏰ Wed 08:00','Dentist at 9 🦷');
 if(r>1.4&&r<2.6)pill2('He replies: snooze 💤',345,'#ffffff',DARK,C(sp(r-1.45,12,.5)));
 if(n2>0)notif(338,n2,'Memopai ⏰ 08:10 · again','Dentist at 9 🦷');
 if(r>4.0)pill2('08:12 · OFF HE GOES ✅',345,'#7CFC9A',DARK,C(sp(r-4.0,12,.5)))});
// H: the dentist hands the rookie the chief's card; push-in on the chief: last visit 2017
sh(T('s7'),(t,r)=>{clinic(t,{cops:1,lamp:0});
 P(ROOK3,{t,x:DX+1.7,z:.9,ry:-.9,face:'wide:o',talk:r<2.6,aR:-1.6,zR:.15});pinTo(PCARD,ROOK3,'R',-.84,.22);PCARD.rotation.set(0,-.4,0);
 P(DENTI,{t,x:DX+2.0,z:-1.0,ry:-1.2,face:'happy:smile',aL:-1.2});
 P(CHIEF,{t,x:DX+.35,z:1.0,ry:.7,face:r>2.4?'wide:o':'angry:flat',aR:-.3,aL:-.3,hx:r>2.4?-.1:0});MEGA.visible=false;
 patSit(t,{face:'happy:smile'});
 const k=eio(C(r/4));cam3(t,mix3([DX+1.0,2.1,5.8],[DX+.9,2.0,4.0],k),[DX+1.05,1.7,.6],46,.4);
 UI();if(r>2.4){pill2('CHIEF · LAST CHECK-UP: 2017 😬',345,'#ff8a80',DARK,C(sp(r-2.4,12,.5)));const h=scr3(DX+.35,2.5,1.0);sweat(h[0]+70,h[1],t,C((r-2.6)/.3))}});
// I: the chief in the chair with a bib, lamp on him, dentist with the drill; the patient waves from the door
sh(T('s8'),(t,r)=>{clinic(t,{cops:0,lamp:1,aim:0});
 P(CHIEF,{t,x:DX,y:-.08,z:-.05,ry:0,lean:-.3,face:'wide:o',aL:-.2,aR:-.2,shake:.01});sitPose(CHIEF);BIB.visible=true;BIB.rotation.set(-.3,0,0);{const v=new THREE.Vector3(0,1.25,.22);CHIEF.body.updateMatrixWorld(true);CHIEF.body.localToWorld(v);BIB.position.copy(v)}
 const d=eo(C(r/1.6));P(DENTI,{t,x:DX+lerp(1.3,.72,d),z:.85,ry:-1.1,face:'happy:smile',aR:-1.5,zR:.1});pinTo(DRILL3,DENTI,'R',-.84,.2);DRILL3.rotation.set(PI/2,0,0);
 P(PATI,{t,x:DX+4.6,z:-2.6,ry:-.8,face:'happy:grin',aR:-2.6+Math.sin(t*9)*.3,zR:.3});P(ROOK3,{t,x:DX+3.6,z:-2.2,ry:-.6,face:'happy:smile'});
 const k=eio(C(r/3.3));cam3(t,mix3([DX-2.1,2.2,4.7],[DX-1.5,2.0,3.7],k),[DX+.6,1.4,-.2],50,.4);
 UI();pill2('NEXT PATIENT: THE CHIEF 🦷',345,'#ffe14d',DARK,C(sp(r-.3,12,.5)));if(r>1.5){const h=scr3(DX,2.35,0);sweat(h[0]+60,h[1],t,1)}});
sh(T('cta'),(t,r)=>{endcard(t,r)});
// cover: patient grinning in the chair, dentist on the phone (911), the chief storming in with the megaphone, cop washes
sh(1000,(t,r)=>{clinic(1.3,{cops:1,lamp:0});
 patSit(t,{face:'happy:grin',aR:-2.6,zR:.3});
 P(DENTI,{t,x:DX-1.0,z:.7,ry:.7,face:'wide:o',hold:'phone',aR:-2.5,zR:.35});
 P(CHIEF,{t,x:DX+1.1,z:.9,ry:-1.0,face:'angry:shout',aR:-1.5,zR:.3});pinTo(MEGA,CHIEF,'R',-.8,.3);MEGA.rotation.set(0,-1.0,0);
 cam3(t,[DX+.3,2.2,6.4],[DX+.25,1.4,0],52,0)});
