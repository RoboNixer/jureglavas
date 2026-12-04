const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0);const OX=600,HO=500;
function sweat(x,y,t,a=1){X.save();X.globalAlpha=a;const yy=y+((t*60)%30);X.fillStyle='#8fd3ff';X.strokeStyle='#2b6c99';X.lineWidth=4;X.beginPath();X.moveTo(x,yy-26);X.quadraticCurveTo(x+16,yy,x,yy+8);X.quadraticCurveTo(x-16,yy,x,yy-26);X.fill();X.stroke();X.restore()}
function pill2(text,y,col,bg,p){if(p<=0)return;X.save();X.translate(540,y);const k=eo(C(p));X.scale(k,k);let fs=48;X.font="900 "+fs+"px Inter,'Noto Color Emoji'";while(X.measureText(text).width>620&&fs>30){fs-=2;X.font="900 "+fs+"px Inter,'Noto Color Emoji'"}const w=Math.min(X.measureText(text).width+70,720);X.fillStyle=bg;X.beginPath();X.roundRect(-w/2,-42,w,84,42);X.fill();X.fillStyle=col;X.textAlign='center';X.textBaseline='middle';X.fillText(text,0,3);X.restore()}
function holdFlowers(c,side='R',dy=-.9,dz=.2){pinTo(FLOWERS,c,side,dy,dz);FLOWERS.rotation.set(0,c.g.rotation.y,0)}
// 2D WhatsApp-style message bubble (the chief's wife)
function waBubble(name,text,p,y=430){if(p<=0)return;X.save();X.translate(540,y);const k=eo(C(p));X.scale(k,k);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=24;X.fillStyle='#ffffff';X.beginPath();X.roundRect(-330,-90,660,180,36);X.fill();X.shadowColor='transparent';
 X.fillStyle='#25d366';X.beginPath();X.arc(-250,0,46,0,7);X.fill();X.font="900 50px Inter,'Noto Color Emoji'";X.textAlign='center';X.textBaseline='middle';X.fillText('❤️',-250,4);
 X.textAlign='left';X.fillStyle='#128c7e';X.font="900 36px Inter,'Noto Color Emoji'";X.fillText(name,-180,-40);X.fillStyle='#1b1b1f';X.font="700 38px Inter,'Noto Color Emoji'";X.fillText(text,-180,14);X.fillStyle='#8a8a8a';X.font="600 26px Inter";X.fillText('now',220,58);X.restore()}
// A: HOOK. Tracking shot up the garden path at night: he walks home with flowers, the door opens, she freezes
sh(0,(t,r)=>{begin3d('house');const w=C(r/3.4),hz=lerp(5.2,-2.0,eo(w)),op=C((r-3.5)/.6);houseNight(t,{door:op});
 P(HUSB,{t,x:OX+.05,z:hz,ry:PI,walk:w<1?t:null,face:r>4?'happy:smile':'happy:smile',aR:-.9,zR:.15});holdFlowers(HUSB);
 P(WIFE,{t,x:OX,z:-3.55,ry:0,face:r>4.2?'wide:o':'sleepy:flat',aL:r>4.3?-1.0:null,aR:r>4.3?-1.0:null,zL:.3,zR:-.3,lean:r>4.3?-.1:0});WIFE.g.visible=op>.3;
 const c=eio(C(r/3.6)),c2=eio(C((r-3.6)/1.6));
 let pos=mix3([OX-3.4,1.4,10.0],[OX-3.0,1.6,hz+1.4],c),lk=mix3([OX,1.3,hz],[OX,1.35,hz-.6],c);pos=mix3(pos,[OX-1.9,1.85,1.2],c2);lk=mix3(lk,[OX+.15,1.55,-3.2],c2);
 cam3(t,pos,lk,42,.6);UI();pill2('ANNIVERSARY #14 💐',345,'#ffe14d','rgba(14,18,34,.88)',C(sp(r-.3,10,.5))*(r<4.4?1:C((4.9-r)/.3)))});
// B: she backs into the doorway, phone to her ear; reverse angle over her shoulder onto him holding out the flowers
sh(T('s1'),(t,r)=>{begin3d('house');houseNight(t,{door:1});
 P(HUSB,{t,x:OX+.1,z:-2.0,ry:PI,face:r>1.4?'wide:o':'happy:smile',aR:-1.25,zR:.1,hx:-.05});holdFlowers(HUSB,'R',-.9,.22);
 const ph=r>.9;P(WIFE,{t,x:OX-.05,z:lerp(-3.0,-3.45,eo(C(r/1))),ry:0,face:ph?'angry:open':'wide:o',talk:ph,hold:ph?'phone':null,aR:ph?-2.7:-.9,zR:ph?-.75:-.2,aL:-.4,hy:ph?-.2:0});
 const k=eio(r/2.7);cam3(t,mix3([OX-2.3,1.75,1.3],[OX-1.8,1.8,.6],k),mix3([OX+.2,1.4,-3.0],[OX+.25,1.5,-3.1],k),40,.5);
 UI();pill2('📞 911 · calling...',345,'#ff8a80','rgba(14,18,34,.88)',C(sp(r-1.0,12,.5)))});
// C: DRONE descends as two police cars slide in, tape goes up, the chief shouts through a megaphone on the lawn
sh(T('s2'),(t,r)=>{begin3d('house');houseNight(t,{door:1,cops:1,tape:r>1.6});
 const s1=eo(C(r/1.3)),s2=eo(C((r-.3)/1.3));placeCops([lerp(-26,-4.3,s1),7.2,.12],[lerp(26,4.4,s2),7.6,PI-.1],OX);
 const out=C((r-1.2)/.6);P(CHIEF,{t,x:OX-.4,z:lerp(4.9,2.6,eo(out)),ry:.12,walk:out>0&&out<1?t:null,face:r>2?'angry:shout':'angry:flat',talk:r>2,aR:-1.45,zR:.05,aL:-.3});pinTo(MEGA,CHIEF,'R',-.85,.3);MEGA.rotation.set(0,.12,0);
 P(ROOK3,{t,x:OX+1.6,z:lerp(5.5,3.9,eo(C((r-1.6)/.6))),ry:-.3,walk:r>1.6&&r<2.2?t:null,face:'wide:o'});
 P(HUSB,{t,x:OX+.3,z:-2.3,ry:.2,face:'wide:o',aR:-1.0,zR:.1});holdFlowers(HUSB);P(WIFE,{t,x:OX-.4,z:-3.3,ry:.2,face:'angry:flat',hold:'phone',aR:-2.7,zR:-.75});
 const k=eio(C(r/2.4));cam3(t,mix3([OX+.5,11,17],[OX+.7,1.75,7.6],k),mix3([OX,0,2],[OX-.35,1.75,2.4],k),lerp(48,40,k),.4);
 UI();if(r>2.1){const s=scr3(OX-.15,1.8,3.2);X.save();X.strokeStyle='rgba(255,255,255,.85)';X.lineWidth=8;for(let i=0;i<3;i++){const q=((t*2+i/3)%1);X.globalAlpha=1-q;X.beginPath();X.arc(s[0],s[1],30+q*120,-.6,.6);X.stroke()}X.restore()}});
// D: inside the house: the squad searches for 'the real husband'; an officer opens the fridge with a torch, the chief checks under the sofa cushions
sh(T('s3'),(t,r)=>{begin3d('home');homeMood('grey',t);const fl=Math.floor(t*6)%2;HEMI.color.set(fl?0xc8b0ff:0x9fb6ff);SC.background=new THREE.Color(0x1a2240);
 const op=eo(C((r-1.3)/.6));fridge(op);
 P(COP2,{t,x:HO+5.95,z:-1.9,ry:PI-.35+(r>2.6?.9:0),face:r>2.6?'sleepy:flat':'angry:flat',aR:-1.5,zR:.05});const hp=handPos(COP2,'R');TORCH.visible=true;TORCH.position.set(hp.x+.05,hp.y+.05,hp.z-1.1);TORCH.scale.set(.6,.8,.6);TORCH.rotation.set(-PI/2+.15,0,0);
 P(CHIEF,{t,x:HO-2.4,z:-1.6,ry:PI-.3,face:'angry:flat',lean:.5,aR:-1.2,aL:-1.2,zR:.2+Math.sin(t*9)*.1,zL:-.2});
 P(ROOK3,{t,x:HO+2.4,z:-.4,ry:-PI/2,walk:t,face:'sleepy:flat',aR:-1.3});
 const k=eio(r/4.2);cam3(t,mix3([HO+2.4,2.1,2.8],[HO+3.3,1.9,1.7],k),mix3([HO+5.1,1.15,-2.5],[HO+5.6,1.2,-2.8],k),42,.6);
 UI();pill2('SEARCHING: THE REAL HUSBAND 🔦',345,'#ffe14d','rgba(14,18,34,.88)',C(sp(r-.2,10,.5)));if(op>.6&&r>2.6)pill2('FRIDGE: NO HUSBAND ✗',1240,'#ff8a80','rgba(14,18,34,.88)',C(sp(r-2.7,12,.5)))});
// E: the rookie holds up the husband's phone to the chief (two-shot on the lawn, lights flashing)
sh(T('s4'),(t,r)=>{begin3d('house');houseNight(t,{door:1,cops:1,tape:1});placeCops([-4.3,7.2,.12],[4.4,7.6,PI-.1],OX);
 P(ROOK3,{t,x:OX+.6,z:1.6,ry:-.55,face:'wide:open',talk:1,aR:-1.2,zR:.35});pinTo(EPH,ROOK3,'R',-.82,.12);EPH.rotation.set(0,-.55+PI*.15,0);EPH.visible=true;EPH.cuff.visible=false;EPH.scr.material.color.setHex(0x25d366);
 P(CHIEF,{t,x:OX-.65,z:1.4,ry:.75,face:'angry:flat',lean:lerp(0,.15,eo(C(r/1.5))),aR:-.3});
 P(HUSB,{t,x:OX+.2,z:-1.6,ry:.1,face:'sleepy:flat',aR:-1.0});holdFlowers(HUSB);
 const k=eio(r/2.1);cam3(t,mix3([OX+.5,1.8,6.6],[OX+.4,1.85,5.6],k),mix3([OX+.3,1.6,1.5],[OX+.35,1.7,1.5],k),40,.5)});
// F: the WhatsApp chat (screen) — three weeks ago: the reminder is set
sh(T('s5'),(t,r)=>{NOFX=0;UI();burst('#1d2a55','#2a3f7a',t*.25);
 phoneUI(540,lerp(990,950,eo(r/5)),lerp(1.0,1.08,eo(r/5)),r,{list:[{a:0,date:'SUN 8 NOV · 21:40'},
  {a:.3,me:1,text:'Remind me on the 29th at 5pm: our anniversary! Buy flowers 💐',time:'21:40'},
  {a:1.9,me:0,text:'✅ Got it! Sun 29 Nov · 17:00 💐',time:'21:40'}]})});
// G: TODAY 17:00 at dusk: the reminder lands, he walks home with the flowers he bought himself
sh(T('s5b'),(t,r)=>{begin3d('house');houseNight(t,{dusk:1});SC.background=new THREE.Color(0x3a2a55);
 const w=C(r/3.2);P(HUSB,{t,x:OX+lerp(-5.5,-.6,w),z:5.2,ry:PI/2,walk:t,face:'happy:smile',aR:r>1.4?-.9:null,zR:.1,hold:r<1.4?'phone':null});if(r>1.4){holdFlowers(HUSB)}
 const hx=OX+lerp(-5.5,-.6,w);cam3(t,[hx+1.4,1.6,11.6],[hx+.3,1.55,5.2],40,.5);
 UI();notif(338,r<1.5?C((r-.05)/.35):C((1.9-r)/.3),'Memopai ⏰ 17:00','Your anniversary! Buy flowers 💐');if(r>1.9)pill2('BOUGHT THEM HIMSELF 💐',345,'#7CFC9A','rgba(14,18,34,.88)',C(sp(r-1.95,12,.5)))});
// H: 'Bag the flowers. They're evidence.' The chief bags the bouquet; behind him she hugs him anyway
sh(T('s6'),(t,r)=>{begin3d('house');houseNight(t,{door:1,cops:1,tape:1});placeCops([-4.3,7.2,.12],[4.4,7.6,PI-.1],OX);
 const g=C((r-1.0)/.5);P(CHIEF,{t,x:OX+.7,z:.4,ry:-.35,face:r>2?'smug:smile':'angry:open',talk:r<1.6,aR:-1.1,zR:-.35,aL:-.3,zL:-.15});
 const hug=r>1.6;P(HUSB,{t,x:OX-.15,z:-1.4,ry:hug?.35:.6,face:hug?'happy:smile':'wide:o',aR:hug?-1.6:-1.0,zR:hug?-.9:.1,aL:hug?-1.6:-.1,zL:hug?.9:-.06});
 P(WIFE,{t,x:OX-.65,z:-1.25,ry:hug?.9:.3,face:hug?'happy:smile':'sleepy:flat',aR:hug?-1.6:-.2,zR:hug?-.9:.06,aL:hug?-1.6:-.1,zL:hug?.9:-.06});
 const hp=handPos(HUSB,'R'),cp=handPos(CHIEF,'R');FLOWERS.visible=true;FLOWERS.position.set(lerp(hp.x,cp.x,eo(g)),lerp(hp.y,cp.y+.15,eo(g)),lerp(hp.z,cp.z+.05,eo(g)));FLOWERS.rotation.set(0,0,0);
 if(r>1.6){EVBAG.visible=true;EVBAG.position.set(cp.x+.12,cp.y+.05,cp.z+.18);EVBAG.rotation.set(0,-.35,0);EVBAG.scale.setScalar(.75*eo(C((r-1.6)/.3)))}
 const k=eio(r/3.8);cam3(t,mix3([OX+2.0,1.8,6.6],[OX+1.6,1.85,5.7],k),mix3([OX+.15,1.6,-.4],[OX+.2,1.65,-.4],k),40,.5);
 UI();if(r>2.15)stampBig('SEIZED','#e53935',-.14,C((r-2.15)/.22),1240)});
// I: TWIST. Close on the chief: his phone buzzes, his wife asks what day it is; he sweats; the rookie slides in with the Memopai phone
sh(T('s7'),(t,r)=>{begin3d('house');houseNight(t,{door:1,cops:1,tape:1});placeCops([-4.3,7.2,.12],[4.4,7.6,PI-.1],OX);
 P(CHIEF,{t,x:OX,z:1.5,ry:-.15,face:r>1.0?'wide:o':'smug:smile',hold:'phone',aR:-1.75,zR:.15,hx:.12,shake:r>1.2?.008:0});CHIEF.phone.children[1].material.color.setHex(0x25d366);
 const rk=C((r-2.1)/.5);P(ROOK3,{t,x:OX+lerp(2.6,1.1,eo(rk)),z:1.9,ry:-.7,face:'smug:smile',aR:-1.6,zR:.2,walk:rk>0&&rk<1?t:null});pinTo(EPH,ROOK3,'R',-.85,.18);EPH.rotation.set(0,-.4,0);EPH.visible=true;EPH.cuff.visible=false;
 const k=eio(r/3.3);cam3(t,mix3([OX+.6,2.0,6.4],[OX+.4,2.05,5.0],k),mix3([OX+.3,2.05,1.5],[OX+.35,2.1,1.5],k),40,.4);
 UI();waBubble('Wife','Do you know what day it is? 🙂',C((r-.5)/.35),440);if(r>1.4){const h=scr3(OX+.25,2.5,1.6);sweat(h[0],h[1],t,C((r-1.4)/.3))}});
sh(T('cta'),(t,r)=>{endcard(t,r)});
// cover: the consequence first — him with flowers at the door, police lights, tape, chief with the megaphone
sh(1000,(t,r)=>{begin3d('house');houseNight(1.2,{door:1,cops:1,tape:1});placeCops([-4.3,7.2,.12],[4.4,7.6,PI-.1],OX);
 P(HUSB,{t,x:OX+.2,z:-1.6,ry:.15,face:'wide:o',aR:-1.25,zR:.1});holdFlowers(HUSB,'R',-.9,.22);P(WIFE,{t,x:OX-.5,z:-3.2,ry:.2,face:'angry:flat',hold:'phone',aR:-2.7,zR:-.75});
 P(CHIEF,{t,x:OX-.35,z:3.4,ry:.3,face:'angry:shout',aR:-1.45,zR:.05});pinTo(MEGA,CHIEF,'R',-.85,.3);MEGA.rotation.set(0,.25,0);
 cam3(t,[OX+.9,2.0,7.8],[OX-.4,2.3,0],40,0)});
