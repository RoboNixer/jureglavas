const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0);const AX=1100,HO=500;
function sweat(x,y,t,a=1){X.save();X.globalAlpha=a;const yy=y+((t*60)%30);X.fillStyle='#8fd3ff';X.strokeStyle='#2b6c99';X.lineWidth=4;X.beginPath();X.moveTo(x,yy-26);X.quadraticCurveTo(x+16,yy,x,yy+8);X.quadraticCurveTo(x-16,yy,x,yy-26);X.fill();X.stroke();X.restore()}
function pill2(text,y,col,bg,p){if(p<=0)return;X.save();X.translate(540,y);const k=eo(C(p));X.scale(k,k);let fs=48;X.font="900 "+fs+"px Inter,'Noto Color Emoji'";while(X.measureText(text).width>620&&fs>30){fs-=2;X.font="900 "+fs+"px Inter,'Noto Color Emoji'"}const w=Math.min(X.measureText(text).width+70,720);X.fillStyle=bg;X.beginPath();X.roundRect(-w/2,-42,w,84,42);X.fill();X.fillStyle=col;X.textAlign='center';X.textBaseline='middle';X.fillText(text,0,3);X.restore()}
const DARK='rgba(14,18,34,.88)';
function hall(t,o={}){begin3d('air',{bg:0x9fd0f0});airMood(t,o);paxWalk(t,o.pax!==0)}
function suitAt(x,z){SUIT2.visible=true;SUIT2.position.set(x,0,z);SUIT2.rotation.y=0}
// A0: HOOK quote. close-up push-in on the check-in agent holding his passport, eyes wide
sh(0,(t,r)=>{hall(t);
 P(AGENT,{t,x:AX,z:-3.2,ry:0,face:r>.9?'wide:o':'sleepy:flat',talk:r<2.3,aR:-1.3,zR:.15,aL:-1.1,hx:.15,lean:r>.9?-.08:0});pinTo(PASS3,AGENT,'R',-.82,.2);
 P(TRAV,{t,x:AX-.15,z:-1.45,ry:PI,face:'happy:smile',aL:-.2});suitAt(AX-.75,-1.1);
 const k=eio(C(r/2.5));cam3(t,mix3([AX+.9,1.95,-.2],[AX+.55,2.0,-1.1],k),[AX,1.75,-3.1],46,.4);
 UI();pill2('CHECK-IN 12 · 07:40 ✈️',345,'#ffffff',DARK,C(sp(r-.3,10,.5)))});
// A: pull back + crane up over the hall: every year EXPIRED, this year VALID
sh(T('h1'),(t,r)=>{hall(t);
 P(AGENT,{t,x:AX,z:-3.2,ry:0,face:'wide:o',aR:-1.3,zR:.15,aL:-1.1,hx:.15});pinTo(PASS3,AGENT,'R',-.82,.2);
 P(TRAV,{t,x:AX-.15,z:-1.45,ry:PI+Math.sin(t*1.3)*.15,face:'happy:smile',aL:-.2,hy:Math.sin(t)*.2});suitAt(AX-.75,-1.1);
 const k=eio(C(r/5));cam3(t,mix3([AX+.6,1.9,1.2],[AX+2.4,4.2,6.4],k),mix3([AX-.1,1.55,-2.4],[AX,1.2,-2.2],k),lerp(50,56,k),.4);
 UI();if(r<3.0)pill2('EXPIRED: 2023 · 2024 · 2025 ❌',345,'#ff8a80',DARK,C(sp(r-.3,10,.5)));else pill2('THIS YEAR: VALID ✅',345,'#7CFC9A',DARK,C(sp(r-3.05,12,.5)))});
// B: orbit around the agent: she checks it twice, frowns, slams the red button -> alarm beacon
sh(T('s1'),(t,r)=>{const al=r>2.2;hall(t,{alarm:al});
 P(AGENT,{t,x:AX,z:-3.2,ry:0,face:al?'wide:o':(r>1.1?'angry:flat':'sleepy:flat'),aR:al?-.6:-1.3,zR:al?.5:.15,aL:-1.1,hx:al?0:.25,hy:r<1.1?.15:-.15,lean:al?.15:0});if(!al)pinTo(PASS3,AGENT,'R',-.82,.2);else{PASS3.visible=true;PASS3.position.set(AX-.3,1.15,-2.5);PASS3.rotation.set(-PI/2,0,0)}
 P(TRAV,{t,x:AX-.15,z:-1.45,ry:PI,face:'happy:smile',aL:-.2});suitAt(AX-.75,-1.1);
 const a=lerp(.95,.35,eio(C(r/3.1)));cam3(t,[AX+Math.sin(a)*3.3,1.85,-2.6+Math.cos(a)*3.3],[AX,1.55,-2.8],48,.4);
 UI();if(al)pill2('🚨 VALID PASSPORT DETECTED',345,'#ffe14d','rgba(150,10,10,.9)',C(sp(r-2.25,12,.5)))});
// C: crane down: the chief storms in with a megaphone, cops behind him, departures flip to CLOSED
sh(T('s2'),(t,r)=>{hall(t,{alarm:1,cops:1,closed:r>3.4,pax:0});
 const a=C(r/1.8),cz=lerp(6.2,1.6,eo(a));P(CHIEF,{t,x:AX+.4,z:cz,ry:PI+.15,walk:a<1?t:null,face:r>1.6?'angry:shout':'angry:flat',talk:r>1.6,aR:-1.5,zR:.3,hy:r>1.6?.25:0});pinTo(MEGA,CHIEF,'R',-.8,.3);MEGA.rotation.set(0,PI+.15,0);
 const b=C((r-.5)/1.7);P(ROOK3,{t,x:AX+1.6,z:lerp(7,2.4,eo(b)),ry:PI,walk:b>0&&b<1?t:null,face:'wide:o'});
 const c2=C((r-.9)/1.6);P(COP2,{t,x:AX-1.3,z:lerp(7,2.2,eo(c2)),ry:PI-.2,walk:c2>0&&c2<1?t:null,face:'angry:flat'});
 const up=r>1.0;P(TRAV,{t,x:AX-.15,z:-1.45,ry:up?.3:PI,face:'wide:o',aL:up?-2.9:-.2,aR:up?-2.9:-.2,zL:up?.2:0,zR:up?-.2:0});pinTo(PASS3,TRAV,'R',-.82,.2);suitAt(AX-.75,-1.1);
 P(AGENT,{t,x:AX+.2,z:-3.2,ry:0,face:'wide:o',aL:-.9,aR:-.9});
 const k=eio(C(r/3.2));cam3(t,mix3([AX+1.8,5.6,10],[AX+1.1,2.2,6.0],k),mix3([AX,.8,-1],[AX,1.6,-1.2],k),lerp(58,52,k),.4);
 UI();if(r>3.5)pill2('✈️ AIRPORT CLOSED',345,'#ff8a80',DARK,C(sp(r-3.5,12,.5)))});
// D: X-ray x3 (counter), then the sniffer dog sniffs and lies down
sh(T('s3'),(t,r)=>{hall(t,{alarm:1,cops:1,closed:1,pax:0,xr:r<3.2&&(r%1.05)>.62});
 const q=(r%1.05)/1.05,n=Math.min(3,1+Math.floor(r/1.05));
 XBAG.visible=r<3.2;XBAG.position.set(AX+lerp(3.95,7.2,q),.9,1.8);PASS3.visible=r<3.2;PASS3.position.set(AX+lerp(3.95,7.2,q),.97,1.8);PASS3.rotation.set(-PI/2,0,0);
 P(ROOK3,{t,x:AX+6.4,z:.6,ry:-.3,face:r<3.2?'wide:o':'sleepy:flat',aR:-.9,aL:-.4,hy:-.4});P(CHIEF,{t,x:AX+4.6,z:.5,ry:.2,face:'angry:flat',aL:-.2,hy:-.3});pinTo(MEGA,CHIEF,'R',-.8,.3);MEGA.rotation.set(0,.2,0);PASS3.scale.set(2,2,2);
 const dg=r>3.0;DOG3.scale.set(1,r>3.7?.55:1,1);if(dg){dog3(AX+lerp(3.6,4.7,eo(C((r-3)/.6))),3.1,0,r>3.7?0:t);DOG3.position.y=0}else DOG3.visible=false;
 const k=eio(C(r/3.0)),d=eio(C((r-3)/1.2));
 cam3(t,mix3(mix3([AX+3.4,2.9,9.6],[AX+6.4,2.7,9.0],k),[AX+4.0,1.5,6.6],d),mix3(mix3([AX+5.0,1.1,1.8],[AX+5.6,1.1,1.8],k),[AX+4.4,.4,3.1],d),40,.3);
 UI();if(r>3.7){const dz=scr3(DOG3.position.x+.4,1.0,3.1);X.save();X.font="900 64px Inter,'Noto Color Emoji'";X.globalAlpha=C((r-3.7)/.3);X.fillText('💤',dz[0],dz[1]-((t*30)%20));X.restore()}if(r<3.15)pill2('X-RAY #'+n+': STILL VALID ✅',345,'#7CFC9A',DARK,C(sp(r-.55,10,.5)));else pill2('🐕 SNIFFER DOG: NAP 💤',345,'#ffe14d',DARK,C(sp(r-3.7,12,.5)))});
// E: interrogation under the departures board: over-the-shoulder push-in on the shouting chief
sh(T('s4'),(t,r)=>{hall(t,{alarm:1,cops:1,closed:1,pax:0});
 P(TRAV,{t,x:AX-.75,z:.7,ry:PI/2-.2,face:'wide:o',aL:-.3,aR:-.3});P(CHIEF,{t,x:AX+.55,z:.5,ry:-PI/2+.25,face:'angry:shout',talk:1,aR:-1.5,zR:.3,lean:.1});pinTo(MEGA,CHIEF,'R',-.8,.3);MEGA.rotation.set(0,-PI/2+.25,0);
 P(ROOK3,{t,x:AX+1.4,z:-1.0,ry:-.6,face:'wide:o'});P(COP2,{t,x:AX-1.9,z:-.9,ry:.6,face:'angry:flat'});
 const k=eio(C(r/2.4));SHK=r<.4?6:0;cam3(t,mix3([AX-2.6,2.1,2.2],[AX-1.75,2.0,1.45],k),[AX+.5,1.9,.5],46,.4);SHK=0});
// F: he lifts his phone to the chief's face -> the chat (Sun 15 Mar): one message, Memopai confirms
sh(T("s5"),(t,r)=>{if(r<0){hall(t,{alarm:0,cops:1,closed:1,pax:0});
  P(TRAV,{t,x:AX-.6,z:.7,ry:PI/2-.15,face:'happy:smile',hold:'phone',aR:lerp(-.3,-1.6,eo(C(r/.6))),zR:.2});P(CHIEF,{t,x:AX+.55,z:.5,ry:-PI/2+.25,face:'wide:o',lean:.15,hx:.2});
  const k=eio(C(r/1.7));cam3(t,mix3([AX+.2,2.3,4.6],[AX+.1,2.05,3.2],k),[AX,1.8,.6],44,.3);return}
 NOFX=0;UI();burst("#173a5e","#2a6fd6",t*.25);const q=r-.2;
 phoneUI(540,lerp(990,950,eo(q/4)),lerp(1.0,1.08,eo(q/4)),q,{list:[{a:0,date:'SUN 15 MAR · 20:14'},
  {a:.25,me:1,text:'Remind me 1 June at 9: renew my passport ✈️',time:'20:14'},
  {a:1.8,me:0,text:'✅ Got it! Mon 1 Jun · 09:00 🛂',time:'20:14'}]})});
// G: June 1, 09:00, his sunny kitchen: the ping lands, he grabs his coat -> renewed
sh(T('s6'),(t,r)=>{begin3d('home');homeMood('gold',t);HOMERAIN.visible=false;JUNG.visible=false;
 const go=r>1.9;P(TRAV,{t,x:HO+(go?lerp(0,1.4,eo(C((r-1.9)/1.6))):0),z:1.6,ry:go?.9:.15,walk:go?t:null,face:go?'happy:grin':'wide:smile',hold:'phone',aR:go?-.4:-1.5,zR:.2,holdL:r<1.9?'mug':null});
 const k=eio(C(r/4)),tx=go?lerp(0,1.4,eo(C((r-1.9)/1.6))):0;cam3(t,[HO-.4+tx*.8,1.9,lerp(5.0,4.4,k)],[HO+tx*.9,1.5,1.6],48,.4);
 UI();notif(338,C((r-.2)/.35)*(r<1.8?1:C((2.2-r)/.3)),'Memopai ⏰ Mon 1 Jun · 09:00','Renew my passport ✈️');if(r>2.1)pill2('1 JUNE · RENEWED ✅',345,'#7CFC9A',DARK,C(sp(r-2.1,12,.5)))});
// H: the rookie holds up the CHIEF's passport: expired 2019. push-in, sweat
sh(T('s7'),(t,r)=>{hall(t,{alarm:0,cops:1,closed:1,pax:0});
 P(ROOK3,{t,x:AX+.9,z:.9,ry:-.7,face:'wide:o',talk:r<1.6,aR:-1.6,zR:.15});pinTo(PASSC,ROOK3,'R',-.84,.22);PASSC.rotation.set(0,-.7,0);
 P(CHIEF,{t,x:AX-.1,z:.6,ry:.45,face:r>.9?'wide:o':'angry:flat',aR:-.3,aL:-.3,hx:r>.9?-.1:0});pinTo(MEGA,CHIEF,'R',-.8,.3);
 P(TRAV,{t,x:AX-1.4,z:.1,ry:.6,face:'happy:smile',hold:'phone',aR:-.9});
 const k=eio(C(r/2.6));cam3(t,mix3([AX+.3,2.0,5.4],[AX+.05,2.05,3.4],k),[AX+.15,1.85,.6],46,.4);
 UI();if(r>.9){pill2('CHIEF’S PASSPORT: EXPIRED 2019 ❌',345,'#ff8a80',DARK,C(sp(r-.9,12,.5)));const h=scr3(AX-.15,2.45,.7);sweat(h[0]+70,h[1],t,C((r-1.1)/.3))}});
// I: the chief alone at the glass, hands on the window, as flight 12 takes off on time
sh(T('s8'),(t,r)=>{hall(t,{alarm:0,cops:0,closed:0,pax:1});planeGo(r/3.6);
 P(CHIEF,{t,x:AX-.3,z:-6.45,ry:PI,face:'sad:sad',aL:-1.7,aR:-1.7,zL:.25,zR:-.25,hx:-.1});
 P(ROOK3,{t,x:AX+2.4,z:-3.4,ry:PI-.4,face:'sleepy:flat'});
 const k=eio(C(r/3.6));cam3(t,mix3([AX+1.1,1.9,-2.0],[AX+.4,2.2,-3.2],k),mix3([AX-1.5,2.4,-14],[AX-5,4.5,-17],k),56,.3);
 UI();pill2('FLIGHT 12: ON TIME ✈️',345,'#7CFC9A',DARK,C(sp(r-.3,10,.5)))});
sh(T('cta'),(t,r)=>{endcard(t,r)});
// cover: alarm, chief with megaphone shouting at the traveller (hands up, passport), agent gasping, cop washes
sh(1000,(t,r)=>{hall(1.3,{alarm:1,cops:1,closed:1,pax:0});
 P(TRAV,{t,x:AX-.55,z:-1.2,ry:.35,face:'wide:o',aL:-2.9,aR:-2.9,zL:.2,zR:-.2});pinTo(PASS3,TRAV,'R',-.82,.2);suitAt(AX-1.15,-.9);
 P(CHIEF,{t,x:AX+.75,z:.1,ry:-.7,face:'angry:shout',aR:-1.5,zR:.3});pinTo(MEGA,CHIEF,'R',-.8,.3);MEGA.rotation.set(0,-.7,0);
 P(AGENT,{t,x:AX+.1,z:-3.2,ry:0,face:'wide:o',aL:-.9,aR:-.9});
 cam3(t,[AX+.2,2.1,5.0],[AX,1.75,-1.4],50,0)});
