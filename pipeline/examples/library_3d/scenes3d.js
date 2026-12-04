const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0);const LX=700;
function sweat(x,y,t,a=1){X.save();X.globalAlpha=a;const yy=y+((t*60)%30);X.fillStyle='#8fd3ff';X.strokeStyle='#2b6c99';X.lineWidth=4;X.beginPath();X.moveTo(x,yy-26);X.quadraticCurveTo(x+16,yy,x,yy+8);X.quadraticCurveTo(x-16,yy,x,yy-26);X.fill();X.stroke();X.restore()}
function pill2(text,y,col,bg,p){if(p<=0)return;X.save();X.translate(540,y);const k=eo(C(p));X.scale(k,k);let fs=48;X.font="900 "+fs+"px Inter,'Noto Color Emoji'";while(X.measureText(text).width>620&&fs>30){fs-=2;X.font="900 "+fs+"px Inter,'Noto Color Emoji'"}const w=Math.min(X.measureText(text).width+70,720);X.fillStyle=bg;X.beginPath();X.roundRect(-w/2,-42,w,84,42);X.fill();X.fillStyle=col;X.textAlign='center';X.textBaseline='middle';X.fillText(text,0,3);X.restore()}
function outBubble(name,text,p,y=440){if(p<=0)return;X.save();X.translate(540,y);const k=eo(C(p));X.scale(k,k);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=24;X.fillStyle='#d9fdd3';X.beginPath();X.roundRect(-340,-95,680,190,36);X.fill();X.shadowColor='transparent';
 X.textAlign='left';X.textBaseline='middle';X.fillStyle='#128c7e';X.font="900 34px Inter,'Noto Color Emoji'";X.fillText(name,-300,-48);let fs=36;X.font="700 "+fs+"px Inter,'Noto Color Emoji'";while(X.measureText(text).width>600&&fs>24){fs-=2;X.font="700 "+fs+"px Inter,'Noto Color Emoji'"}X.fillStyle='#1b1b1f';X.fillText(text,-300,8);X.fillStyle='#5a8a6a';X.font="600 26px Inter";X.textAlign='right';X.fillText('now ✓✓',310,60);X.restore()}
const DARK='rgba(14,18,34,.88)';
// librarian behind the desk
function librAt(t,o={}){P(LIBR,Object.assign({t,x:LX,z:-3.3,ry:0,face:'sleepy:smile',aR:-.2,aL:-.2},o))}
// A: HOOK. tracking shot: HE walks across the rug to the RETURNS desk and puts the book down; she looks up and freezes
sh(0,(t,r)=>{begin3d('lib');libMood(t);
 const w=C(r/2.4),hx=LX+lerp(-3.6,-.6,eo(w)),hz=lerp(1.4,-1.55,eo(w)),put=r>2.5;
 P(READER,{t,x:hx,z:hz,ry:lerp(2.3,PI-.25,eo(w)),walk:w<1?t:null,face:'happy:smile',aR:put?-1.2:-.55,zR:.1});
 if(!put){pinTo(BOOK3,READER,'R',-.8,.16);BOOK3.rotation.set(.2,0,PI/2)}else{BOOK3.visible=true;BOOK3.position.set(LX-.4,1.07,-2.35);BOOK3.rotation.set(0,.2,0)}
 librAt(t,{face:r>3.0?'wide:o':'sleepy:smile',hx:r>3.0?-.08:.12,aL:r>3.0?-.7:-.2});
 const k=eio(C(r/3.9));cam3(t,mix3([LX-2.6,1.75,5.2],[LX+1.3,1.85,2.3],k),mix3([hx,1.35,hz],[LX-.05,1.5,-2.5],eio(C((r-2.2)/1.6))),lerp(50,42,k),.5);
 UI();pill2('DUE: FRIDAY · RETURNED: WEDNESDAY 📚',345,'#ffe14d',DARK,C(sp(r-2.7,10,.5)))});
// B: orbit on her: checks the date card twice, double take, lifts the red desk phone
sh(T('s1'),(t,r)=>{begin3d('lib');libMood(t);
 const call=r>1.9;librAt(t,{ry:.1,face:call?'angry:open':(r>1.1?'wide:o':'sleepy:flat'),talk:call&&r>2.2,aL:call?-.4:-1.25,zL:-.1,aR:call?-2.6:-.3,zR:call?-.55:.06,hx:r<1.1?.15:(call?0:-.06),hy:r>.6&&r<1.1?.25:0});
 if(!call){pinTo(BOOK3,LIBR,'L',-.82,.2);BOOK3.rotation.set(1.2,0,0)}else{BOOK3.visible=true;BOOK3.position.set(LX-.15,1.07,-2.35);BOOK3.rotation.set(0,.2,0);pinTo(HANDSET,LIBR,'R',-.8,.12);HANDSET.rotation.set(0,0,.3);DESKPH.h.visible=false}
 P(READER,{t,x:LX-1.0,z:-1.5,ry:PI-.35,face:'happy:smile'});
 const k=eio(C(r/3.0));cam3(t,mix3([LX+1.7,1.95,-.3],[LX+.5,1.85,-.7],k),[LX+.05,1.65,-3.2],42,.4);
 UI();pill2('📞 911 · calling...',345,'#ff8a80',DARK,C(sp(r-2.0,12,.5)))});
// C: crane down from the ceiling: the doors swing, the chief storms in with a megaphone, cop lights through the windows
sh(T('s2'),(t,r)=>{begin3d('lib');libMood(t,{cops:1});
 const a=C(r/1.6),cx=LX+lerp(-6.4,-2.6,eo(a)),cz=lerp(1.2,.5,eo(a));
 P(CHIEF,{t,x:cx,z:cz,ry:PI/2-.35,walk:a<1?t:null,face:r>1.6?'angry:shout':'angry:flat',talk:r>1.6,aR:-1.45,zR:.05,aL:-.3});pinTo(MEGA,CHIEF,'R',-.85,.3);MEGA.rotation.set(0,PI/2-.35,0);
 const b=C((r-.5)/1.7);P(ROOK3,{t,x:LX+lerp(-6.6,-3.6,eo(b)),z:lerp(1.6,1.7,b),ry:PI/2,walk:b>0&&b<1?t:null,face:'wide:o'});
 const c2=C((r-.9)/1.7);P(COP2,{t,x:LX+lerp(-6.6,-4.1,eo(c2)),z:lerp(.8,-.2,c2),ry:PI/2-.3,walk:c2>0&&c2<1?t:null,face:'angry:flat'});
 P(READER,{t,x:LX-.25,z:-1.55,ry:PI-lerp(.3,1.6,eo(C((r-1)/.6))),face:r>1.4?'wide:o':'happy:smile'});
 librAt(t,{face:'wide:o',aR:-2.6,zR:-.55});pinTo(HANDSET,LIBR,'R',-.8,.12);HANDSET.rotation.set(0,0,.3);DESKPH.h.visible=false;
 BOOK3.visible=true;BOOK3.position.set(LX-.15,1.07,-2.35);
 const k=eio(C(r/2.6));cam3(t,mix3([LX+1.4,6.4,7.6],[LX+.2,1.9,5.6],k),mix3([LX-2.2,.8,-.2],[LX-2.3,1.55,.2],k),lerp(56,50,k),.4);
 UI();if(r>1.7){const s=scr3(cx+.35,1.85,cz+.2);X.save();X.strokeStyle='rgba(255,255,255,.85)';X.lineWidth=8;for(let i=0;i<3;i++){const q=((t*2+i/3)%1);X.globalAlpha=1-q;X.beginPath();X.arc(s[0],s[1],30+q*120,-.6,.6);X.stroke()}X.restore()}
 pill2('🚨 LIBRARY SEALED 🚨',345,'#ffe14d',DARK,C(sp(r-3.3,12,.5)))});
// D: forensics: the rookie with a magnifier, the second cop dusting, pages flipping; counter runs to 400
sh(T('s3'),(t,r)=>{begin3d('lib');libMood(t,{cops:1});
 openBook(LX-.1,1.06,-2.45,t,1);
 P(ROOK3,{t,x:LX-1.15,z:-1.8,ry:PI-.9,lean:.35,face:'sleepy:flat',aR:-1.35,zR:.25});pinTo(MAG3,ROOK3,'R',-.8,.2);MAG3.rotation.set(-.6,0,0);
 P(COP2,{t,x:LX+1.1,z:-1.85,ry:PI+.8,lean:.3,face:'angry:flat',aR:-1.25+Math.sin(t*14)*.12,zR:-.2});pinTo(BRUSH3,COP2,'R',-.8,.2);BRUSH3.rotation.set(1.1,0,0);
 librAt(t,{face:'wide:flat',hx:.15});
 const k=eio(C(r/3.8));cam3(t,mix3([LX-.1,3.9,-.4],[LX-.1,3.1,-1.3],k),[LX-.1,1.05,-2.45],lerp(52,46,k),.3);
 UI();const n=Math.max(1,Math.floor(lerp(1,400,eio(C((r-.3)/3.2)))));pill2('🔍 PRINTS · PAGE '+n+' / 400',345,'#ffe14d',DARK,C(sp(r-.2,10,.5)))});
// E: the rookie holds up HIS phone to the chief (two-shot by the reading table, cop lights)
sh(T('s4'),(t,r)=>{begin3d('lib');libMood(t,{cops:1});
 P(ROOK3,{t,x:LX+1.25,z:.6,ry:-.85,face:'wide:open',talk:1,aR:-1.25,zR:.35});pinTo(EPH,ROOK3,'R',-.82,.12);EPH.rotation.set(0,-.85+PI*.12,0);EPH.visible=true;EPH.cuff.visible=false;EPH.scr.material.color.setHex(0x25d366);
 P(CHIEF,{t,x:LX-.1,z:.45,ry:.85,face:'angry:flat',lean:lerp(0,.15,eo(C(r/1.2))),aR:-.3});
 P(READER,{t,x:LX+.4,z:-1.4,ry:.2,face:'sleepy:flat'});librAt(t,{face:'wide:flat'});BOOK3.visible=true;BOOK3.position.set(LX-.15,1.07,-2.35);
 const k=eio(r/1.9);cam3(t,mix3([LX+.7,1.8,5.6],[LX+.6,1.85,4.8],k),mix3([LX+.55,1.55,.3],[LX+.55,1.65,.3],k),48,.5)});
// F: the WhatsApp chat (screen): one message, a one-off reminder
sh(T('s5'),(t,r)=>{NOFX=0;UI();burst('#2f4a3a','#4f6f4a',t*.25);
 phoneUI(540,lerp(990,950,eo(r/6)),lerp(1.0,1.08,eo(r/6)),r,{list:[{a:0,date:'MON 1 DEC · 19:40'},
  {a:.3,me:1,text:'Wednesday at 10, remind me: return the library book 📚',time:'19:40'},
  {a:2.6,me:0,text:'✅ Got it! Wed · 10:00 📚',time:'19:40'}]})});
// G: Wednesday 10:00, tracking shot: the ping lands, he walks in through the doors with the book (no police yet, snow outside)
sh(T('s5b'),(t,r)=>{begin3d('lib');libMood(t);
 const w=C(r/2.8),hx=LX+lerp(-6.3,-2.4,eo(w)),hz=lerp(1.2,.2,w);
 P(READER,{t,x:hx,z:hz,ry:PI/2-.25,walk:w<1?t:null,face:r>1.3?'happy:smile':'wide:smile',aR:-.55,zR:.1});pinTo(BOOK3,READER,'R',-.8,.16);BOOK3.rotation.set(.2,0,PI/2);
 librAt(t,{face:'sleepy:smile'});
 cam3(t,[hx+1.2,1.65,hz+4.6],[hx+.15,1.45,hz-.2],46,.5);
 UI();notif(338,r<1.6?C((r-.05)/.35):C((2.0-r)/.3),'Memopai ⏰ Wed 10:00','Return the library book 📚');if(r>2.05)pill2('2 DAYS EARLY ✅',345,'#7CFC9A',DARK,C(sp(r-2.1,12,.5)))});
// H: 'Arrest the phone!' the chief points, the rookie cuffs the phone, he shrugs; ARRESTED stamp
sh(T('s6'),(t,r)=>{begin3d('lib');libMood(t,{cops:1});
 P(CHIEF,{t,x:LX-.6,z:.5,ry:.55,face:r>2.9?'smug:smile':'angry:open',talk:r<2.8,aR:r>2.0?-1.55:-.4,zR:r>2.0?.25:.06,aL:-.3});
 P(ROOK3,{t,x:LX+.8,z:.75,ry:-.6,face:'sleepy:flat',aR:-1.25,zR:.3});pinTo(EPH,ROOK3,'R',-.82,.12);EPH.rotation.set(0,-.4,0);EPH.visible=true;EPH.cuff.visible=r>2.5;EPH.scr.material.color.setHex(0x25d366);
 P(READER,{t,x:LX+.1,z:-1.45,ry:.05,face:r>2.8?'sleepy:flat':'wide:o',aR:r>2.8?-.9:-.2,aL:r>2.8?-.9:-.2,zR:r>2.8?.8:.06,zL:r>2.8?-.8:-.06});
 librAt(t,{face:'wide:flat'});BOOK3.visible=true;BOOK3.position.set(LX-.15,1.07,-2.35);
 const k=eio(r/4.3);cam3(t,mix3([LX+1.6,1.8,5.8],[LX+.4,1.75,4.7],k),mix3([LX+.1,1.5,-.2],[LX+.15,1.55,-.1],k),48,.5);
 UI();if(r>2.7)stampBig('ARRESTED','#e53935',-.14,C((r-2.7)/.22),1240)});
// I: TWIST. she turns the monitor to the chief: his card, due 2003; push-in, he sweats
sh(T('s7'),(t,r)=>{begin3d('lib');libMood(t,{cops:1,mon:r>1.4});
 LIBMON.rotation.y=lerp(-.5,.25,eo(C((r-.6)/.8)));
 librAt(t,{x:LX+.5,ry:.5,face:r>1.4?'smug:smile':'sleepy:flat',aR:r<1.5?-1.1:-.3,zR:.2});
 P(CHIEF,{t,x:LX+1.75,z:-1.6,ry:-.35,face:r>2.0?'wide:o':'angry:flat',shake:r>2.4?.008:0,lean:r>2.0?-.08:0});
 const k=eio(C(r/4.4));cam3(t,mix3([LX+1.0,2.0,2.4],[LX+1.25,1.95,1.2],k),mix3([LX+1.3,1.55,-2.2],[LX+1.5,1.8,-2.0],k),44,.4);
 UI();pill2('CHIEF · BOOK DUE: 2003 📕',345,'#ff8a80',DARK,C(sp(r-2.0,12,.5)));if(r>2.6){const h=scr3(LX+2.0,2.45,-1.4);sweat(h[0],h[1],t,C((r-2.6)/.3))}});
// J: the rookie texts Memopai FOR the chief; the invite pops on the chief's phone; he taps Accept
sh(T('s8'),(t,r)=>{begin3d('lib');libMood(t,{cops:1});
 const inv=r>1.75;
 P(ROOK3,{t,x:LX+.95,z:.6,ry:-.7,face:inv?'smug:smile':'sleepy:smile',hold:'phone',aR:-1.3,zR:.25,hx:.12});
 P(CHIEF,{t,x:LX-.35,z:.4,ry:.55,face:r>2.6?'sleepy:smile':'wide:o',hold:inv?'phone':null,aR:inv?-1.35:-.3,zR:.2,hx:inv?.12:0});
 const k=eio(r/3.5);cam3(t,mix3([LX+.4,2.1,5.4],[LX+.35,2.05,4.6],k),mix3([LX+.3,2.15,.4],[LX+.3,2.1,.4],k),46,.4);
 UI();if(!inv)outBubble('Rookie → Memopai','Remind the Chief tomorrow at 9: return his book 📕',C((r-.15)/.35),440);
 else acceptCard(C((r-1.75)/.3),r>2.45?C((r-2.45)/.5)+.001:0,560)});
sh(T('cta'),(t,r)=>{endcard(t,r)});
// cover: the consequence first: proud reader holding up the book at the desk, librarian on the red phone, chief with megaphone, cop lights
sh(1000,(t,r)=>{begin3d('lib');libMood(1.3,{cops:1});
 P(READER,{t,x:LX+.45,z:-1.5,ry:-.1,face:'happy:smile',aR:-1.5,zR:.15});pinTo(BOOK3,READER,'R',-.8,.18);BOOK3.rotation.set(1.3,.2,0);
 librAt(t,{x:LX-.45,face:'wide:o',aR:-2.6,zR:-.55});pinTo(HANDSET,LIBR,'R',-.8,.12);HANDSET.rotation.set(0,0,.3);DESKPH.h.visible=false;
 P(CHIEF,{t,x:LX-1.35,z:.2,ry:.12,face:'angry:shout',aR:-1.45,zR:.05});pinTo(MEGA,CHIEF,'R',-.85,.3);MEGA.rotation.set(0,.12,0);
 
 cam3(t,[LX-.1,2.0,6.4],[LX-.55,1.9,-1.0],48,0)});
