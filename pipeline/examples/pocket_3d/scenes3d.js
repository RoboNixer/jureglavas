const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0);
const HO=500,SOFX=HO-2.5,TBX=HO+2.85;
function seatDad(t,o){P(DAD,Object.assign({t,x:SOFX,y:-.12,z:-2.45,ry:0},o));sitPose(DAD)}
function invAtHands(c,ry,up=.06){const a=handPos(c,'R'),b=handPos(c,'L');INVOICE.position.set((a.x+b.x)/2,(a.y+b.y)/2+up,(a.z+b.z)/2);INVOICE.rotation.set(0,ry,0);INVOICE.visible=true}
function sweat(x,y,t,a=1){X.save();X.globalAlpha=a;const yy=y+((t*60)%30);X.fillStyle='#8fd3ff';X.strokeStyle='#2b6c99';X.lineWidth=4;X.beginPath();X.moveTo(x,yy-26);X.quadraticCurveTo(x+16,yy,x,yy+8);X.quadraticCurveTo(x-16,yy,x,yy-26);X.fill();X.stroke();X.restore()}
function pill2(text,y,col,bg,p){if(p<=0)return;X.save();X.translate(540,y);const k=eo(C(p));X.scale(k,k);X.font="900 50px Inter,'Noto Color Emoji'";const w=Math.min(X.measureText(text).width+70,740);X.fillStyle=bg;X.beginPath();X.roundRect(-w/2,-42,w,84,42);X.fill();X.fillStyle=col;X.textAlign='center';X.textBaseline='middle';X.fillText(text,0,3);X.restore()}
// 2D invoice card (kid's handwriting) for the 'interest' shot
function invCard(cx,cy,p,rot,t){if(p<=0)return;X.save();X.translate(cx,lerp(cy+700,cy,eo(p)));X.rotate(rot);const w=520,h=500;X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=30;X.shadowOffsetY=12;X.fillStyle='#fffdf5';X.fillRect(-w/2,-h/2,w,h);X.shadowColor='transparent';
 X.strokeStyle='#bcd3ee';X.lineWidth=3;for(let y=-h/2+110;y<h/2;y+=58){X.beginPath();X.moveTo(-w/2+20,y);X.lineTo(w/2-20,y);X.stroke()}X.strokeStyle='#f3a3a3';X.beginPath();X.moveTo(-w/2+70,-h/2);X.lineTo(-w/2+70,h/2);X.stroke();
 X.textAlign='center';X.fillStyle='#c0392b';X.font="900 64px 'Comic Sans MS',Inter";X.fillText('INVOICE #6',0,-h/2+78);X.textAlign='left';X.fillStyle='#1d3c7a';X.font="800 44px 'Comic Sans MS',Inter,'Noto Color Emoji'";
 const L=['6 × €2 = €12','+ interest  €1'];L.forEach((l,i)=>{if(p>.5+i*.12)X.fillText(l,-w/2+90,-h/2+160+i*58)});
 if(p>.8){X.fillStyle='#c0392b';X.font="900 56px 'Comic Sans MS',Inter";X.fillText('TOTAL €13',-w/2+90,-h/2+300)}
 X.fillStyle='#1d3c7a';X.font="700 34px 'Comic Sans MS',Inter";X.fillText('Pay by: NOW',-w/2+90,-h/2+372);X.fillText('— Leo, age 9',-w/2+200,-h/2+440);X.restore()}
// A: HOOK. POV over Dad's shoulder: Leo holds up his handwritten INVOICE; orbit round to Dad's guilty face (grey rainy morning)
function shotA(t,r,lab){const ox=begin3d('home');homeMood('grey',t);
 const g=r>1.4;seatDad(t,{face:g?'wide:o':'sleepy:flat',hold:'phone',aR:-1.0,zR:-.25,hx:g?.12:.25,lean:g?-.08:0});DAD.phone.children[1].material.color.setHex(0x25d366);
 P(LEO,{t,x:SOFX+.15,z:-1.05,ry:PI+(g?.25:0),s:.66,face:'angry:flat',talk:r<2.8,aR:-1.4+Math.sin(t*5)*.05,aL:-1.4+Math.sin(t*5)*.05,zR:-.32,zL:.32,hx:-.1});invAtHands(LEO,PI+(g?.25:0));
 const k=C((r-.45)/1.9),kx=eo(k),kz=eio(k);
 const pos=[lerp(SOFX+.6,SOFX+2.5,kx),lerp(1.25,2.05,kz),lerp(-2.2,2.3,kz)],look=mix3([SOFX+.15,1.02,-.9],[SOFX+.25,1.15,-1.8],kz);
 cam3(t,pos,look,lerp(50,42,kz),.6);
 UI();if(g){const h=scr3(SOFX+.35,1.95,-2.35);sweat(h[0],h[1],t,C((r-1.6)/.3))}
 if(lab)label3('You, Saturday 😬',C((r-1.7)/.35))}
sh(0,(t,r)=>shotA(t,r,1));
// B: 'every Saturday, you say: later' — week counter 1→6, Leo walks up again and again, Dad waves 'later' without looking up
sh(T('s1'),(t,r)=>{const ox=begin3d('home');homeMood('grey',t);const cyc=1.38,q=(r%cyc)/cyc;
 const there=q>.32&&q<.68;seatDad(t,{face:there?'happy:smile':'sleepy:flat',hold:'phone',aR:-1.5,zR:-.25,hx:.25,aL:there?-1.7:-.15,zL:there?.25+Math.sin(t*16)*.25:-.06});
 let lx,ry,wk=null;if(q<.32){lx=lerp(SOFX+2.6,SOFX+.4,eo(q/.32));ry=-PI/2;wk=t}else if(q<.68){lx=SOFX+.4;ry=PI+.2}else{lx=lerp(SOFX+.4,SOFX+2.6,eio((q-.68)/.32));ry=PI/2;wk=t}
 P(LEO,{t,x:lx,z:-1.15,ry,s:.66,walk:wk,face:there?'wide:open':q>.68?'sad:sad':'sleepy:flat',aR:there?-1.3:null,zR:there?-.15:null,talk:there});
 const k=eio(r/4.2);cam3(t,mix3([SOFX+4.3,2.6,3.7],[SOFX+3.0,2.3,3.1],k),mix3([SOFX+.9,1.0,-1.7],[SOFX+.6,1.05,-1.8],k),40,.7);
 UI();const n=Math.min(6,1+Math.floor(r/.66));pill2(`WEEK ${n} · "later" 👋`,345,n>=6?'#ff8a80':'#ffe14d','rgba(20,24,32,.88)',C(sp(r-.05,14,.5)))});
// C: 'By week six, he's charging interest.' Leo at the kitchen table with a calculator; the invoice slides up, OVERDUE stamp
sh(T('s2'),(t,r)=>{const ox=begin3d('home');homeMood('grey',t);CALC.position.set(TBX-.05,.8,-1.05);CALC.visible=true;
 P(LEO,{t,x:TBX,z:-1.5,ry:0,s:.66,face:r>1.0?'angry:smile':'sleepy:flat',aR:-1.05+Math.abs(Math.sin(t*18))*.12,aL:-1.0,zR:-.2,zL:.2,hx:.15});
 P(DAD,{t,x:HO+5.3,z:-2.0,ry:-PI*.7,face:'wide:o',walk:null});
 const k=eio(r/2.2);cam3(t,mix3([TBX+.7,1.75,2.7],[TBX+.2,1.45,1.6],k),mix3([TBX,1.0,-1.3],[TBX,.95,-1.35],k),40,.6);
 UI();invCard(540,1110,C((r-.25)/.7),-.05,t);if(r>1.25)stampBig('OVERDUE','#e53935',-.18,C((r-1.25)/.22),1130)});
// D: you voice-note Memopai on the sofa; Memo hops in; Leo still at his calculator behind
sh(T('s3'),(t,r)=>{const ox=begin3d('home');homeMood('grey',t);CALC.position.set(TBX-.05,.8,-1.05);CALC.visible=true;
 seatDad(t,{face:'happy:open',talk:1,hold:'phone',aR:-1.85,zR:-.18,hx:.05});
 P(LEO,{t,x:TBX,z:-1.5,ry:-.5,s:.66,face:'sleepy:flat',aR:-1.05+Math.abs(Math.sin(t*18))*.1,aL:-1.0,zR:-.2,zL:.2});
 const a=lerp(-.55,-.25,eio(r/2.2));cam3(t,[SOFX+.3+Math.sin(a)*4.4,1.95,-2.3+Math.cos(a)*4.4],[SOFX+.15,1.2,-2.3],40,.6);
 UI();const ph=handPos(DAD,'R');const s=scr3(ph.x,ph.y+.2,ph.z);for(let i=0;i<3;i++){const q=((t*1.6+i/3)%1);X.save();X.globalAlpha=(1-q)*.8;X.strokeStyle='#25d366';X.lineWidth=7;X.beginPath();X.arc(s[0],s[1],30+q*90,-1.2,-.2);X.stroke();X.restore()}
 memo(lerp(1250,760,eo(C((r-.3)/.5))),1330,.6,{t,hop:C((r-.75)/.5),wave:r>1.2});label3('Memopai 😎 · in your WhatsApp',C((r-.8)/.35))});
// E: the WhatsApp chat — voice note → transcript → ✅ weekly
sh(T('s3')+2.25,(t,r)=>{NOFX=0;UI();burst('#22545a','#2f6f73',t*.25);
 phoneUI(540,lerp(990,955,eo(r/3.6)),lerp(1.0,1.08,eo(r/3.6)),r,{list:[{a:0,date:'SATURDAY · 21:10'},
  {a:.1,me:1,voice:1,pl:C((r-.25)/1.0),dur:'0:04',time:'21:10'},{a:1.0,me:1,text:'Every Saturday at 9, remind me: Leo\'s pocket money 💶',time:'21:10'},
  {a:1.9,me:0,text:'✅ Got it! Every Saturday · 09:00 🔁 Leo\'s pocket money',time:'21:10'}]})});
// F: next Saturday 09:00, golden light. Crane down from the clock, Dad walks in (tracking), pays before Leo asks: coin → piggy
sh(T('s4'),(t,r)=>{const ox=begin3d('home');homeMood('gold',t);PIGGY.position.set(TBX-.35,.8,-1.05);PIGGY.rotation.y=-.4;PIGGY.visible=true;
 const hp=C((r-2.45)/.3);PIGGY.position.y=.8+Math.sin(hp*PI)*.12;PIGGY.scale.setScalar(1+Math.sin(hp*PI)*.15);
 const wk=C(r/1.7),dx=lerp(HO-.6,TBX-1.15,eo(wk)),dz=lerp(-.3,-1.0,eo(wk));
 P(DAD,{t,x:dx,z:dz,ry:PI/2-.15,walk:wk<1?t:null,face:'happy:smile',aR:r>1.75?-1.35:null,zR:r>1.75?.1:null,holdL:'mug'});
 const up=r>2.55;P(LEO,{t,x:TBX,z:-1.5,ry:-.35,s:.66,face:up?'happy:grin':r>1.8?'wide:o':'sleepy:flat',aR:up?-2.5:-1.0,aL:up?-2.5:-1.0,zR:up?-1.0:-.2,zL:up?1.0:.2,hop:up?Math.abs(Math.sin((r-2.55)*9))*.05:0});
 const hpos=handPos(DAD,'R'),cq=C((r-1.95)/.5);if(r>1.75&&cq<1){COIN3.visible=true;COIN3.position.set(lerp(hpos.x,TBX-.35,cq),lerp(hpos.y,.9,cq)+Math.sin(cq*PI)*.35,lerp(hpos.z,-1.05,cq));COIN3.rotation.set(t*12,0,PI/2*(1-cq))}
 const c=eio(C(r/1.6)),c2=eio(C((r-1.6)/1.4));
 const pos=mix3(mix3([HO+.5,2.4,1.9],[dx+1.0,2.1,3.9],c),[TBX+.1,2.2,3.9],c2),lk=mix3(mix3([HO+.4,2.6,-3.5],[dx+.4,1.1,-.8],c),[TBX-.5,1.0,-1.1],c2);
 cam3(t,pos,lk,40,.6);
 UI();notif(338,r<1.75?C((r-.1)/.4):C((2.15-r)/.35),'Memopai ⏰ 09:00','Leo\'s pocket money 💶');
 if(r>2.5){pill2('SAT 09:00 · PAID ✅',345,'#7CFC9A','rgba(20,24,32,.88)',C(sp(r-2.5,14,.5)));const pp=scr3(TBX-.35,1.0,-1.05);sparkles(pp[0],pp[1],C((r-2.45)/.8),10,140)}});
// G: PAYOFF — A's framing in gold: Leo tears up the invoice, fat piggy on the sofa arm, Dad relaxed with coffee
sh(T('p1'),(t,r)=>{const ox=begin3d('home');homeMood('gold',t);PIGGY.position.set(SOFX+.85,.7,-2.55);PIGGY.rotation.y=-.5;PIGGY.scale.setScalar(1.5);PIGGY.visible=true;
 seatDad(t,{face:'happy:smile',holdL:'mug',aL:-1.2+Math.max(0,Math.sin(t*2))*-.4,zL:.15,aR:-.2,hx:.05});
 const tear=C((r-.55)/.35),lry=-.45;P(LEO,{t,x:SOFX+1.2,z:-1.5,ry:lry,s:.66,face:tear>0?'happy:grin':'sleepy:smile',aR:-1.4+tear*.5,aL:-1.4+tear*.5,zR:-.32+tear*-.6,zL:.32+tear*.6});
 if(tear<=0)invAtHands(LEO,lry);else{const a=handPos(LEO,'R'),b=handPos(LEO,'L'),f=C((r-.9)/1.4);[[INV_L,b,-1],[INV_R,a,1]].forEach(([m,h,d])=>{m.visible=true;m.position.set(h.x+d*f*.25,h.y+.06-f*f*.9,h.z);m.rotation.set(f*2*d,lry,d*(tear*.4+f*2))})}
 const k=eio(r/3.4);cam3(t,mix3([SOFX+3.3,2.05,1.9],[SOFX+2.6,1.85,1.2],k),mix3([SOFX+.85,1.15,-1.9],[SOFX+.85,1.15,-1.9],k),40,.5);
 UI();label3('You, sorted 😌',C((r-1.0)/.35));if(tear>0){const s=scr3(SOFX+1.2,1.0,-1.5);sparkles(s[0],s[1],C((r-.6)/1),12,200)}});
// H: end card + CTA
sh(T('cta'),(t,r)=>{endcard(t,r)});
// cover: clean copy of A (no label)
sh(1000,(t,r)=>{const ox=begin3d('home');homeMood('grey',t);seatDad(t,{face:'wide:o',hold:'phone',aR:-1.0,zR:-.25,hx:.1,lean:-.08});
 P(LEO,{t,x:SOFX+.45,z:-1.0,ry:.6,s:.66,face:'angry:flat',aR:-1.45,aL:-1.45,zR:-.32,zL:.32,hx:-.05});invAtHands(LEO,.6,-.07);
 cam3(t,[SOFX+1.9,1.75,2.0],[SOFX+.25,1.75,-1.6],40,0);UI();const h=scr3(SOFX+.35,1.95,-2.35);sweat(h[0],h[1],t,1)});
