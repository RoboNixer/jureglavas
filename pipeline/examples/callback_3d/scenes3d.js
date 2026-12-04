const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0);const OX=600,HO=500;
function sweat(x,y,t,a=1){X.save();X.globalAlpha=a;const yy=y+((t*60)%30);X.fillStyle='#8fd3ff';X.strokeStyle='#2b6c99';X.lineWidth=4;X.beginPath();X.moveTo(x,yy-26);X.quadraticCurveTo(x+16,yy,x,yy+8);X.quadraticCurveTo(x-16,yy,x,yy-26);X.fill();X.stroke();X.restore()}
function pill2(text,y,col,bg,p){if(p<=0)return;X.save();X.translate(540,y);const k=eo(C(p));X.scale(k,k);let fs=48;X.font="900 "+fs+"px Inter,'Noto Color Emoji'";while(X.measureText(text).width>620&&fs>30){fs-=2;X.font="900 "+fs+"px Inter,'Noto Color Emoji'"}const w=Math.min(X.measureText(text).width+70,720);X.fillStyle=bg;X.beginPath();X.roundRect(-w/2,-42,w,84,42);X.fill();X.fillStyle=col;X.textAlign='center';X.textBaseline='middle';X.fillText(text,0,3);X.restore()}
// outgoing WhatsApp bubble (green, right tail) with a sender line
function outBubble(name,text,p,y=440){if(p<=0)return;X.save();X.translate(540,y);const k=eo(C(p));X.scale(k,k);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=24;X.fillStyle='#d9fdd3';X.beginPath();X.roundRect(-340,-95,680,190,36);X.fill();X.shadowColor='transparent';
 X.textAlign='left';X.textBaseline='middle';X.fillStyle='#128c7e';X.font="900 34px Inter,'Noto Color Emoji'";X.fillText(name,-300,-48);X.fillStyle='#1b1b1f';X.font="700 38px Inter,'Noto Color Emoji'";X.fillText(text,-300,8);X.fillStyle='#5a8a6a';X.font="600 26px Inter";X.textAlign='right';X.fillText('now ✓✓',310,60);X.restore()}
const DUSK=t=>{houseNight(t,{dusk:1});SC.background=new THREE.Color(0x4a3466)};
// A: HOOK. Mum's sunny kitchen: her phone rings, 'SON calling · first since 2019'; push-in while she freezes
sh(0,(t,r)=>{begin3d('home');homeMood('gold',t);
 const fr=r>3.3;P(MUM,{t,x:HO+2.6,z:-2.3,ry:lerp(.5,0,eo(C(r/1.2))),face:fr?'wide:o':'sleepy:smile',hold:'phone',aR:-1.35,zR:.32,aL:fr?-.6:-.2,hx:fr?.08:0,lean:fr?-.06:0});
 dog3(HO+3.55,-1.9,-.6,t);
 const k=eio(C(r/4.6));cam3(t,mix3([HO+.6,2.0,4.6],[HO+2.2,1.85,1.5],k),mix3([HO+2.7,1.25,-2.3],[HO+2.6,1.55,-2.3],k),lerp(44,38,k),.6);
 UI();const ph=scr3(handPos(MUM,'R').x,handPos(MUM,'R').y+.05,handPos(MUM,'R').z+.15);if(r<4.6)ringWaves(ph[0],ph[1],t,.9);
 pill2('📞 SON calling · first since 2019',345,'#ffe14d','rgba(14,18,34,.88)',C(sp(r-.25,10,.5)))});
// B: orbit around her: she stares, hangs up, dials 911
sh(T('s1'),(t,r)=>{begin3d('home');homeMood('gold',t);
 const ear=r>1.0;P(MUM,{t,x:HO+2.6,z:-2.3,ry:-.15,face:ear?'angry:open':'wide:o',talk:ear&&r>1.4,hold:'phone',aR:ear?-1.6:-1.35,zR:ear?.2:.32,aL:ear?-1.2:-.3,zL:ear?-.25:0,hx:ear?.15:0});dog3(HO+3.55,-1.9,-.9,t);
 const k=eio(C(r/2.6));cam3(t,mix3([HO+1.2,1.8,1.3],[HO+3.9,1.85,1.2],k),mix3([HO+2.6,1.5,-2.3],[HO+2.5,1.55,-2.3],k),40,.5);
 UI();pill2('📞 911 · calling...',345,'#ff8a80','rgba(14,18,34,.88)',C(sp(r-1.1,12,.5)))});
// C: DRONE descent at dusk: police cars slide in front of HIS house, he's on the doorstep still on the phone, chief on the megaphone
sh(T('s2'),(t,r)=>{begin3d('house');DUSK(t);houseNight(t,{dusk:1,door:1,cops:1,tape:r>1.6});SC.background=new THREE.Color(0x4a3466);
 const s1=eo(C(r/1.3)),s2=eo(C((r-.3)/1.3));placeCops([lerp(-26,-4.3,s1),7.2,.12],[lerp(26,4.4,s2),7.6,PI-.1],OX);
 const out=C((r-1.2)/.6);P(CHIEF,{t,x:OX-.4,z:lerp(4.9,2.6,eo(out)),ry:.12,walk:out>0&&out<1?t:null,face:r>1.9?'angry:shout':'angry:flat',talk:r>1.9,aR:-1.45,zR:.05,aL:-.3});pinTo(MEGA,CHIEF,'R',-.85,.3);MEGA.rotation.set(0,.12,0);
 P(ROOK3,{t,x:OX+1.6,z:lerp(5.5,3.9,eo(C((r-1.6)/.6))),ry:-.3,walk:r>1.6&&r<2.2?t:null,face:'wide:o'});
 P(SON,{t,x:OX+.1,z:-2.4,ry:0,face:r>1.2?'wide:o':'happy:smile',hold:'phone',aR:-2.7,zR:-.75,talk:r<1.2});
 const k=eio(C(r/2.4));cam3(t,mix3([OX+.5,11,17],[OX+.7,1.75,7.6],k),mix3([OX,0,2],[OX-.35,1.75,2.4],k),lerp(48,40,k),.4);
 UI();if(r>2.0){const s=scr3(OX-.15,1.8,3.2);X.save();X.strokeStyle='rgba(255,255,255,.85)';X.lineWidth=8;for(let i=0;i<3;i++){const q=((t*2+i/3)%1);X.globalAlpha=1-q;X.beginPath();X.arc(s[0],s[1],30+q*120,-.6,.6);X.stroke()}X.restore()}
 pill2('SUSPECT: CALLED HIS MUM BACK 🚨',345,'#ffe14d','rgba(14,18,34,.88)',C(sp(r-2.6,12,.5)))});
// D: interrogation under a swinging lamp: he sits, the chief leans over the table, the rookie takes notes; the dog wags
sh(T('s3'),(t,r)=>{begin3d('home');homeMood('grey',t);interLamp(1,t);SC.background=new THREE.Color(0x10141f);HEMI.intensity=.32;SUN.intensity=.12;
 P(SON,{t,x:HO+2.3,y:-.3,z:-1.62,ry:0,face:r>2.2?'happy:smile':'sleepy:flat',talk:r>1.9&&r<3.9,aR:-1.3,aL:-1.3,zR:.1,zL:-.1});sitPose(SON);
 P(CHIEF,{t,x:HO+4.05,z:-.55,ry:-PI/2-.35,face:r>3.6?'wide:o':'angry:flat',lean:lerp(.15,.45,eo(C(r/1.5))),aR:-1.1,aL:-1.1,zR:.2,zL:-.2,talk:r<1.6});
 P(ROOK3,{t,x:HO+.95,z:-.45,ry:1.0,face:'sleepy:flat',hold:'phone',aR:-1.2,zR:.2});
 dog3(HO+1.75,-1.2,.9,t);
 const k=eio(r/4.4);cam3(t,mix3([HO+2.0,2.0,3.6],[HO+2.5,1.75,2.7],k),mix3([HO+2.5,1.15,-1.1],[HO+2.55,1.25,-1.2],k),48,.5);
 UI();const L=r<2.0?'INTERROGATION · HOUR 6 ⏱':(r<3.2?"Mum's birthday? ✓":"The dog's name? ✓ 🐶");pill2(L,345,r<2?'#ffe14d':'#7CFC9A','rgba(14,18,34,.88)',r<2?C(sp(r-.2,10,.5)):C(sp((r<3.2?r-2.0:r-3.2),12,.5)))});
// E: the rookie holds up the suspect's phone to the chief (two-shot on the lawn, lights flashing)
sh(T('s4'),(t,r)=>{begin3d('house');houseNight(t,{dusk:1,door:1,cops:1,tape:1});SC.background=new THREE.Color(0x4a3466);placeCops([-4.3,7.2,.12],[4.4,7.6,PI-.1],OX);
 P(ROOK3,{t,x:OX+.6,z:1.6,ry:-.55,face:'wide:open',talk:1,aR:-1.2,zR:.35});pinTo(EPH,ROOK3,'R',-.82,.12);EPH.rotation.set(0,-.55+PI*.15,0);EPH.visible=true;EPH.cuff.visible=false;EPH.scr.material.color.setHex(0x25d366);
 P(CHIEF,{t,x:OX-.65,z:1.4,ry:.75,face:'angry:flat',lean:lerp(0,.15,eo(C(r/1.5))),aR:-.3});
 P(SON,{t,x:OX+.2,z:-1.6,ry:.1,face:'sleepy:flat',aR:-.2});
 const k=eio(r/2.1);cam3(t,mix3([OX+.5,1.8,6.6],[OX+.4,1.85,5.6],k),mix3([OX+.3,1.6,1.5],[OX+.35,1.7,1.5],k),40,.5)});
// F: the WhatsApp chat (screen): one message, a weekly reminder
sh(T('s5'),(t,r)=>{NOFX=0;UI();burst('#3a2a55','#5a3f7a',t*.25);
 phoneUI(540,lerp(990,950,eo(r/5)),lerp(1.0,1.08,eo(r/5)),r,{list:[{a:0,date:'SUN 2 NOV · 20:10'},
  {a:.3,me:1,text:'Remind me every Sunday at 6pm: call Mum ❤️',time:'20:10'},
  {a:2.4,me:0,text:'✅ Got it! Every Sunday · 18:00 🔁',time:'20:10'}]})});
// G: Sunday 18:00, tracking shot along the pavement at dusk: the reminder lands, he calls her himself
sh(T('s5b'),(t,r)=>{begin3d('house');houseNight(t,{dusk:1});SC.background=new THREE.Color(0x4a3466);
 const w=C(r/3.0),hx=OX+lerp(-5.5,-.8,w),call=r>1.5;P(SON,{t,x:hx,z:5.2,ry:PI/2-(call?.5:0),walk:w<1?t:null,face:call?'happy:smile':'wide:smile',hold:'phone',aR:call?-2.7:-1.3,zR:call?-.75:.3,talk:call&&r>1.9});
 cam3(t,[hx+1.4,1.6,11.6],[hx+.3,1.55,5.2],40,.5);
 UI();notif(338,r<1.5?C((r-.05)/.35):C((1.9-r)/.3),'Memopai ⏰ Sunday 18:00','Call Mum ❤️');if(r>1.95)pill2('HE CALLS HER HIMSELF 📞',345,'#7CFC9A','rgba(14,18,34,.88)',C(sp(r-2.0,12,.5)))});
// H: 'Arrest the phone!' the chief points, the rookie cuffs the phone, SON shrugs; ARRESTED stamp
sh(T('s6'),(t,r)=>{begin3d('house');houseNight(t,{dusk:1,door:1,cops:1,tape:1});SC.background=new THREE.Color(0x4a3466);placeCops([-4.3,7.2,.12],[4.4,7.6,PI-.1],OX);
 P(CHIEF,{t,x:OX-.5,z:.6,ry:.55,face:r>2.4?'smug:smile':'angry:open',talk:r<2.3,aR:r>1.6?-1.55:-.4,zR:r>1.6?.25:.06,aL:-.3});
 P(ROOK3,{t,x:OX+.75,z:.9,ry:-.6,face:'sleepy:flat',aR:-1.25,zR:.3});pinTo(EPH,ROOK3,'R',-.82,.12);EPH.rotation.set(0,-.4,0);EPH.visible=true;EPH.cuff.visible=r>2.1;EPH.scr.material.color.setHex(0x25d366);
 P(SON,{t,x:OX+.1,z:-1.5,ry:.05,face:r>2.4?'sleepy:flat':'wide:o',aR:r>2.4?-.9:-.2,aL:r>2.4?-.9:-.2,zR:r>2.4?.8:.06,zL:r>2.4?-.8:-.06});
 const k=eio(r/4.0);cam3(t,mix3([OX+1.9,1.8,6.4],[OX+.6,1.7,4.6],k),mix3([OX+.1,1.55,.4],[OX+.35,1.6,.6],k),40,.5);
 UI();if(r>2.3)stampBig('ARRESTED','#e53935',-.14,C((r-2.3)/.22),1240)});
// I: TWIST. Close on the chief alone by his car: he types, sweats; his message to Memopai pops up
sh(T('s7'),(t,r)=>{begin3d('house');houseNight(t,{dusk:1,door:1,cops:1,tape:1});SC.background=new THREE.Color(0x4a3466);placeCops([-4.3,7.2,.12],[4.4,7.6,PI-.1],OX);
 P(CHIEF,{t,x:OX-3.4,z:5.6,ry:.35,face:r>1.0?'sleepy:flat':'wide:o',hold:'phone',aR:-1.75,zR:.15,hx:.18,shake:r>1.0?.006:0,hy:Math.sin(t*2)*.05});CHIEF.phone.children[1].material.color.setHex(0x25d366);
 P(ROOK3,{t,x:OX-1.6,z:4.4,ry:-.9,face:r>2.3?'smug:smile':'sleepy:flat',walk:null});
 const k=eio(r/4.0);cam3(t,mix3([OX-2.2,2.0,10.0],[OX-2.7,2.05,8.4],k),mix3([OX-3.3,1.95,5.6],[OX-3.35,2.05,5.6],k),40,.4);
 UI();outBubble('Chief → Memopai','Every Sunday at 7: call MY mum 😅',C((r-.6)/.35),440);if(r>1.2){const h=scr3(OX-3.15,2.55,5.7);sweat(h[0],h[1],t,C((r-1.2)/.3))}});
sh(T('cta'),(t,r)=>{endcard(t,r)});
// cover: the consequence first: him on the doorstep on the phone, police lights, tape, chief with the megaphone
sh(1000,(t,r)=>{begin3d('house');houseNight(1.2,{dusk:1,door:1,cops:1,tape:1});SC.background=new THREE.Color(0x4a3466);placeCops([-4.3,7.2,.12],[4.4,7.6,PI-.1],OX);
 P(SON,{t,x:OX+.2,z:-1.6,ry:.15,face:'happy:smile',hold:'phone',aR:-2.7,zR:-.75,talk:0});
 P(CHIEF,{t,x:OX-.35,z:3.4,ry:.3,face:'angry:shout',aR:-1.45,zR:.05});pinTo(MEGA,CHIEF,'R',-.85,.3);MEGA.rotation.set(0,.25,0);
 cam3(t,[OX+.9,2.0,7.8],[OX-.4,2.3,0],40,0)});
