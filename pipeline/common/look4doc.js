
// ===== LOOK 4 "DOCUMENTARY" flat-vector kit (FUN FACT series, RUNBOOK 0h.2). Started 2026-11-27 (nutcracker reel). Grow it every FUN FACT run.
// Cinematic gradient worlds + ONE flat-vector hero animal + context chip + ALL-CAPS kinetic words (orange keyword) + data widgets.
// docBg(top,mid,bot)            screen-space gradient sky (call BEFORE cam)
// docSun(x,y,r,col)             soft sun disc + glow (world coords)
// docRidge(y,col,o)             jagged mountain/hill silhouette across the world; o={amp,seed,step,snow,pines,pc,par,t}
// docPine(x,y,h,col,snow)       flat pine tree (snow:0..1 adds snow on the tiers)
// docSnow(t,n,o)                screen-space snowfall; o={size,speed,wind,a,seed}
// docLeaves(t,n,o)              screen-space falling autumn leaves (orange/yellow)
// docChip(text,p,o)             small top-left context chip ("Clark's nutcracker · Rocky Mountains"), inside the safe box
// docPill(text,x,y,size,p,o)    rounded data pill ("UP TO 9 MONTHS LATER"), o={bg,col,icon}
// (docWord, docPill, docCounter, docChip draw in SCREEN space, safe to call after cam())
// docWord(s,x,y,size,r,o)       ALL-CAPS kinetic word; o.key=true paints it orange; uses kinWord springs
// docCounter(x,y,val,r,o)       big counting number in a glass panel with a label; o={label,dur,col}
// docBars(x,y,rows,r)           stat bars [{label,v(0..1),txt,col}]
// docPin(x,y,p,col)             map pin that springs up; docSeed(x,y,s,rot); docMound(x,y,s,snow)
// nutcracker(x,y,s,o)           Clark's nutcracker hero bird, feet at (x,y). o={t,flip,fly(0/1),peck(0..1),pouch(0..1),seed,wink,dig(0..1),look}
const DOC_OR='#ff8a1f';
function docBg(top,mid,bot){X.save();X.setTransform(1,0,0,1,0,0);const g=X.createLinearGradient(0,0,0,1920);g.addColorStop(0,top);g.addColorStop(.55,mid);g.addColorStop(1,bot);X.fillStyle=g;X.fillRect(0,0,1080,1920);X.restore()}
function docSun(x,y,r,col='255,214,140'){const g=X.createRadialGradient(x,y,0,x,y,r*5);g.addColorStop(0,`rgba(${col},.75)`);g.addColorStop(.25,`rgba(${col},.25)`);g.addColorStop(1,`rgba(${col},0)`);X.fillStyle=g;X.fillRect(x-r*5,y-r*5,r*10,r*10);X.fillStyle=`rgba(${col},1)`;X.beginPath();X.arc(x,y,r,0,7);X.fill();X.fillStyle='rgba(255,255,255,.55)';X.beginPath();X.arc(x,y,r*.7,0,7);X.fill()}
function docRidge(y,col,o={}){const amp=o.amp||120,seed=o.seed||0,step=o.step||140,x0=-1600,x1=2700;const pts=[];
 for(let x=x0,i=0;x<=x1;x+=step,i++){const h=Math.sin(i*.9+seed)*.5+Math.sin(i*.37+seed*2)*.35+rnd(i+seed*31)*.5;pts.push([x,y-h*amp])}
 X.fillStyle=col;X.beginPath();X.moveTo(x0,4000);pts.forEach(p=>X.lineTo(p[0],p[1]));X.lineTo(x1,4000);X.closePath();X.fill();
 if(o.snow){X.fillStyle='rgba(255,255,255,'+(o.snowA||.85)+')';for(let i=1;i<pts.length-1;i++){const p=pts[i];if(p[1]<pts[i-1][1]&&p[1]<pts[i+1][1]){X.beginPath();X.moveTo(p[0],p[1]);X.lineTo(p[0]-step*.32,p[1]+amp*.28);X.lineTo(p[0]-step*.12,p[1]+amp*.22);X.lineTo(p[0],p[1]+amp*.3);X.lineTo(p[0]+step*.1,p[1]+amp*.2);X.lineTo(p[0]+step*.3,p[1]+amp*.26);X.closePath();X.fill()}}}
 if(o.pines){for(let i=0;i<pts.length-1;i++){const n=o.pines;for(let k=0;k<n;k++){const f=(k+rnd(i*7+k+seed))/n,px=lerp(pts[i][0],pts[i+1][0],f),py=lerp(pts[i][1],pts[i+1][1],f);docPine(px,py+6,(o.ph||70)*(.7+rnd(i*3+k)*.6),o.pc||col,o.psnow||0)}}}}
function docPine(x,y,h,col,snow=0){X.fillStyle=col;X.fillRect(x-h*.04,y-h*.2,h*.08,h*.22);for(let k=0;k<3;k++){const w=h*(.42-k*.1),ty=y-h*.15-k*h*.26;X.beginPath();X.moveTo(x-w,ty);X.lineTo(x,ty-h*.42);X.lineTo(x+w,ty);X.closePath();X.fill();
 if(snow>0){X.fillStyle=`rgba(255,255,255,${.9*snow})`;X.beginPath();X.moveTo(x-w*.55,ty-h*.16);X.lineTo(x,ty-h*.42);X.lineTo(x+w*.55,ty-h*.16);X.quadraticCurveTo(x,ty-h*.08,x-w*.55,ty-h*.16);X.fill();X.fillStyle=col}}}
function docSnow(t,n=80,o={}){X.save();X.setTransform(1,0,0,1,0,0);const sz=o.size||6,sp=o.speed||140,wd=o.wind||40;X.fillStyle=`rgba(255,255,255,${o.a||.85})`;
 for(let k=0;k<n;k++){const d=.5+rnd(k+(o.seed||0))*.9,x=((rnd(k*3+1)*1300+t*wd*d+Math.sin(t*1.3+k)*25)%1300+1300)%1300-110,y=((rnd(k*5+2)*2100+t*sp*d)%2100)-90;X.beginPath();X.arc(x,y,sz*d,0,7);X.fill()}X.restore()}
function docLeaves(t,n=14,o={}){X.save();X.setTransform(1,0,0,1,0,0);const cols=['#ff8a1f','#ffb43a','#d95a1b','#f4c64a'];for(let k=0;k<n;k++){const d=.6+rnd(k+40)*.8,x=((rnd(k*3+7)*1300+t*60*d+Math.sin(t*1.7+k)*60)%1300+1300)%1300-110,y=((rnd(k*5+9)*2100+t*120*d)%2100)-90;
 X.save();X.translate(x,y);X.rotate(t*2*d+k);X.scale(1,Math.abs(Math.sin(t*3*d+k))*.8+.2);X.fillStyle=cols[k%4];X.globalAlpha=o.a||.9;X.beginPath();X.ellipse(0,0,16*d,8*d,0,0,7);X.fill();X.restore()}X.restore()}
function docChip(text,p=1,o={}){if(p<=0)return;X.save();X.setTransform(1,0,0,1,0,0);const k=C(p);X.globalAlpha=k;X.font="800 34px Inter,'Noto Color Emoji'";const w=Math.min(X.measureText(text).width,620),x=o.x||160,y=o.y||318;
 X.translate(lerp(-40,0,eo(k)),0);X.fillStyle='rgba(8,12,20,.62)';X.beginPath();X.roundRect(x,y,w+86,62,31);X.fill();X.strokeStyle='rgba(255,255,255,.22)';X.lineWidth=2;X.stroke();
 X.fillStyle=DOC_OR;X.beginPath();X.arc(x+34,y+31,9,0,7);X.fill();X.fillStyle='rgba(255,138,31,.35)';X.beginPath();X.arc(x+34,y+31,9+6*(.5+.5*Math.sin(performance.now?0:0)),0,7);X.fill();
 X.fillStyle='#fff';X.textAlign='left';X.textBaseline='middle';X.fillText(text,x+58,y+33,620);X.restore()}
function docPill(text,x,y,size,p=1,o={}){if(p<=0)return;const k=sp(p*1.6,12,.45);X.save();X.setTransform(1,0,0,1,0,0);X.translate(x,y);X.scale(Math.max(0,k),Math.max(0,k));X.font=`900 ${size}px Inter,'Noto Color Emoji'`;const w=X.measureText(text).width;
 X.fillStyle='rgba(0,0,0,.3)';X.beginPath();X.roundRect(-w/2-34+8,-size*.75+10,w+68,size*1.5,size*.75);X.fill();X.fillStyle=o.bg||'#ffffff';X.beginPath();X.roundRect(-w/2-34,-size*.75,w+68,size*1.5,size*.75);X.fill();
 X.fillStyle=o.col||'#141821';X.textAlign='center';X.textBaseline='middle';X.fillText(text,0,size*.05);X.restore()}
function docWord(s,x,y,size,r,o={}){X.save();X.setTransform(1,0,0,1,0,0);kinWord(s,x,y,size,r,Object.assign({col:o.key?DOC_OR:'#ffffff'},o));X.restore()}
function docCounter(x,y,val,r,o={}){if(r<=0)return;const k=sp(r,12,.45),dur=o.dur||1.4,v=Math.round(val*eo(C(r/dur)));X.save();X.setTransform(1,0,0,1,0,0);X.translate(x,y);X.scale(Math.max(0,k),Math.max(0,k));
 X.fillStyle='rgba(8,12,20,.55)';X.beginPath();X.roundRect(-330,-150,660,290,44);X.fill();X.strokeStyle='rgba(255,255,255,.25)';X.lineWidth=3;X.stroke();
 txt(v.toLocaleString('en-US'),0,-30,170,o.col||DOC_OR,0);X.font="800 38px Inter";X.fillStyle='#e9eef7';X.textAlign='center';X.textBaseline='middle';X.fillText(o.label||'',0,85);X.restore()}
function docBars(x,y,rows,r){rows.forEach((b,i)=>{const p=C((r-i*.25)/.8);if(p<=0)return;X.save();X.globalAlpha=C(p*3);X.font="800 34px Inter,'Noto Color Emoji'";X.fillStyle='#fff';X.textAlign='left';X.textBaseline='middle';X.fillText(b.label,x-300,y+i*120-34);
 X.fillStyle='rgba(255,255,255,.18)';X.beginPath();X.roundRect(x-300,y+i*120,600,40,20);X.fill();X.fillStyle=b.col||DOC_OR;X.beginPath();X.roundRect(x-300,y+i*120,Math.max(40,600*b.v*eo(p)),40,20);X.fill();
 if(b.txt){X.textAlign='right';X.fillStyle='#fff';X.fillText(b.txt,x+300,y+i*120-34)}X.restore()})}
function docPin(x,y,p,col=DOC_OR){if(p<=0)return;const k=sp(p,14,.4);X.save();X.translate(x,y);X.scale(Math.max(0,k),Math.max(0,k));X.fillStyle='rgba(0,0,0,.25)';X.beginPath();X.ellipse(0,4,14,5,0,0,7);X.fill();
 X.fillStyle=col;X.beginPath();X.moveTo(0,0);X.bezierCurveTo(-26,-30,-24,-62,0,-62);X.bezierCurveTo(24,-62,26,-30,0,0);X.fill();X.fillStyle='#fff';X.beginPath();X.arc(0,-40,9,0,7);X.fill();X.restore()}
function docSeed(x,y,s=1,rot=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.fillStyle='#7a4a24';X.beginPath();X.ellipse(0,0,10,15,0,0,7);X.fill();X.fillStyle='#a8703f';X.beginPath();X.ellipse(-3,-4,4,7,0,0,7);X.fill();X.restore()}
function docMound(x,y,s=1,snow=0){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle=snow?'#e8eef7':'#6b4a2e';X.beginPath();X.ellipse(0,0,46,14,0,Math.PI,0);X.fill();X.fillStyle=snow?'#ffffff':'#83603e';X.beginPath();X.ellipse(-8,-4,26,7,0,Math.PI,0);X.fill();X.restore()}
function nutcracker(x,y,s,o={}){const t=o.t||0,fly=o.fly?1:0,pk=o.peck||0,dig=o.dig||0;X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);
 if(!fly&&!o.noshadow){X.fillStyle='rgba(0,0,0,.2)';X.beginPath();X.ellipse(0,4,95,15,0,0,7);X.fill()}
 X.translate(0,-60);X.rotate(pk*.55+(dig?Math.sin(t*28)*.08*dig:0));X.translate(0,60);
 const flap=fly?Math.sin(t*22):0;
 if(!fly){X.strokeStyle='#26262b';X.lineWidth=8;X.lineCap='round';X.beginPath();X.moveTo(-14,-62);X.lineTo(-22,-2);X.lineTo(-40,0);X.moveTo(-22,-2);X.lineTo(-6,2);X.moveTo(16,-62);X.lineTo(12,-2);X.lineTo(-4,1);X.moveTo(12,-2);X.lineTo(30,2);X.stroke()}
 else{X.strokeStyle='#26262b';X.lineWidth=7;X.lineCap='round';X.beginPath();X.moveTo(-10,-70);X.lineTo(-40,-50);X.moveTo(8,-70);X.lineTo(-22,-48);X.stroke()}
 // tail: black centre, white outer feathers
 X.save();X.translate(-70,-100);X.rotate(fly?.15:.55);X.fillStyle='#f6f6f3';X.beginPath();X.moveTo(0,-24);X.lineTo(-120,-30);X.lineTo(-128,0);X.lineTo(-120,30);X.lineTo(0,24);X.closePath();X.fill();
 X.fillStyle='#17181c';X.beginPath();X.moveTo(0,-14);X.lineTo(-124,-12);X.lineTo(-128,0);X.lineTo(-124,12);X.lineTo(0,14);X.closePath();X.fill();X.restore();
 // body
 let g=X.createLinearGradient(0,-190,0,-50);g.addColorStop(0,'#d3d6da');g.addColorStop(1,'#8d939b');X.fillStyle=g;X.beginPath();X.ellipse(0,-118,86,64,-.22,0,7);X.fill();
 X.fillStyle='rgba(255,255,255,.18)';X.beginPath();X.ellipse(18,-140,52,26,-.3,0,7);X.fill();
 // wing (black with white secondary patch)
 X.save();X.translate(-6,-130);X.rotate(fly?-.2-flap*.9:.12);X.fillStyle='#17181c';X.beginPath();X.moveTo(40,-10);X.quadraticCurveTo(-30,-40,-110,-8);X.quadraticCurveTo(-60,30,40,22);X.closePath();X.fill();
 X.fillStyle='#f4f4f1';X.beginPath();X.moveTo(-40,4);X.quadraticCurveTo(-70,2,-98,-4);X.quadraticCurveTo(-70,16,-40,18);X.closePath();X.fill();X.fillStyle='rgba(255,255,255,.12)';X.beginPath();X.ellipse(0,-6,30,8,-.2,0,7);X.fill();X.restore();
 // head
 const hx=62,hy=-188;X.save();X.translate(hx,hy);if(o.look)X.rotate(o.look*.25);
 // pouch (sublingual seed pouch bulge under the bill)
 if(o.pouch){X.fillStyle='#c5c9ce';X.beginPath();X.ellipse(30,30,30*o.pouch+6,22*o.pouch+4,.3,0,7);X.fill()}
 g=X.createLinearGradient(0,-50,0,40);g.addColorStop(0,'#e3e5e8');g.addColorStop(1,'#a9aeb5');X.fillStyle=g;X.beginPath();X.arc(0,0,50,0,7);X.fill();
 X.fillStyle='#f7f7f5';X.beginPath();X.ellipse(30,8,22,18,.3,0,7);X.fill();
 // bill
 X.fillStyle='#141418';X.beginPath();X.moveTo(36,-12);X.lineTo(128,6);X.lineTo(36,14);X.closePath();X.fill();X.fillStyle='rgba(255,255,255,.18)';X.beginPath();X.moveTo(40,-8);X.lineTo(110,3);X.lineTo(40,-2);X.closePath();X.fill();
 if(o.seed)docSeed(128,10,.9,1.2);
 // eye
 if(o.wink){X.strokeStyle='#141418';X.lineWidth=6;X.lineCap='round';X.beginPath();X.moveTo(6,-12);X.quadraticCurveTo(16,-20,26,-12);X.stroke()}
 else{X.fillStyle='#141418';X.beginPath();X.arc(16,-12,11,0,7);X.fill();X.fillStyle='#fff';X.beginPath();X.arc(20,-16,4,0,7);X.fill()}
 X.restore();X.restore()}
// ---- v2 (2026-11-28 bee reel): meadow world, honeybee hero, flowers, feeder dish, analogue clock widget, parking ticket prop
// docMeadow(t,o)                 morning flower meadow: sky, blurred hills, hedgerow, grass with flowers; o={sun,warm}
// docFlower(x,y,s,col,t)         flat daisy/cosmos on a stem that sways
// honeybee(x,y,s,o)              honeybee hero (centre of body at x,y). o={t,fly(0/1),flip,look,wink,num(paint dot colour)}
// docFeeder(x,y,s,full)          lab feeder: glass dish on a stand, sugar water level 0..1
// docClock(x,y,r,h,m,o)          SCREEN-space analogue clock widget with digital label; o={label,p,col}
// parkingTicket(x,y,s,o)         yellow parking ticket in a plastic sleeve, o={rot,flap,t}
function docFlower(x,y,s=1,col='#ffffff',t=0){X.save();X.translate(x,y);X.scale(s,s);const sw=Math.sin(t*1.6+x*.01)*.06;X.rotate(sw);
 X.strokeStyle='#3f7a3a';X.lineWidth=6;X.beginPath();X.moveTo(0,0);X.quadraticCurveTo(8,-60,0,-120);X.stroke();X.fillStyle='#4c8f45';X.beginPath();X.ellipse(10,-50,20,7,-.6,0,7);X.fill();
 X.translate(0,-120);X.fillStyle=col;for(let k=0;k<8;k++){X.save();X.rotate(k*Math.PI/4);X.beginPath();X.ellipse(0,-22,10,20,0,0,7);X.fill();X.restore()}
 X.fillStyle='#f6b51e';X.beginPath();X.arc(0,0,13,0,7);X.fill();X.fillStyle='rgba(255,255,255,.4)';X.beginPath();X.arc(-4,-4,5,0,7);X.fill();X.restore()}
function docMeadow(t,o={}){docBg(o.top||'#5fb3e8','#bfe4f3',o.bot||'#fff1cf');X.save();
 docSun(820,700,70,'255,236,170');rays(820,700,t,'255,240,190',.13,9,2200);
 X.save();X.filter='blur(3px)';docRidge(1080,'#9cc7a6',{amp:180,seed:4,step:240});X.restore();
 docRidge(1190,'#79ad74',{amp:110,seed:7,step:170,pines:1,ph:110,pc:'#4f8a52'});
 X.fillStyle='#5e9e4f';X.beginPath();X.moveTo(-1600,1330);X.quadraticCurveTo(540,1250,2700,1320);X.lineTo(2700,4000);X.lineTo(-1600,4000);X.fill();
 const g=X.createLinearGradient(0,1300,0,1920);g.addColorStop(0,'#78b85b');g.addColorStop(1,'#4d8a3f');X.fillStyle=g;X.fillRect(-1600,1420,4300,2600);
 X.strokeStyle='#3e7a36';X.lineWidth=4;for(let i=0;i<160;i++){const gx=-1200+i*24+rnd(i)*20,gy=1420+rnd(i+3)*480,sw=Math.sin(t*2+i)*6;X.beginPath();X.moveTo(gx,gy);X.quadraticCurveTo(gx+sw,gy-20,gx+sw*2,gy-40);X.stroke()}
 const cols=['#ffffff','#ffd84a','#f28dbb','#b99cf0','#ffffff'];for(let i=0;i<46;i++){const fx=-1100+i*78+rnd(i+11)*50,fy=1380+rnd(i+21)*480;docFlower(fx,fy,.5+((fy-1380)/480)*.7,cols[i%5],t)}
 X.restore()}
function honeybee(x,y,s=1,o={}){const t=o.t||0,fly=o.fly?1:0;X.save();X.translate(x,y+(fly?Math.sin(t*7)*8:0));X.scale(s*(o.flip?-1:1),s);if(o.look)X.rotate(o.look*.3);
 if(!fly&&!o.noshadow){X.fillStyle='rgba(0,0,0,.18)';X.beginPath();X.ellipse(0,62,60,10,0,0,7);X.fill()}
 // legs
 X.strokeStyle='#1b1712';X.lineWidth=5;X.lineCap='round';for(let k=0;k<3;k++){X.beginPath();X.moveTo(-14+k*16,30);X.lineTo(-22+k*18,fly?48:58);X.stroke()}
 // stinger + abdomen with stripes
 X.fillStyle='#1b1712';X.beginPath();X.moveTo(-78,6);X.lineTo(-100,10);X.lineTo(-78,16);X.fill();
 X.save();X.beginPath();X.ellipse(-36,8,48,36,.08,0,7);X.clip();X.fillStyle='#f5b81c';X.fillRect(-90,-40,110,90);X.fillStyle='#1b1712';for(let k=0;k<3;k++)X.fillRect(-72+k*24,-40,11,90);
 X.fillStyle='rgba(255,255,255,.22)';X.beginPath();X.ellipse(-36,-12,34,10,0,0,7);X.fill();X.restore();
 // thorax (fuzzy)
 X.fillStyle='#c98a1a';X.beginPath();X.arc(10,0,30,0,7);X.fill();X.fillStyle='#e1a52c';for(let k=0;k<10;k++){const a=k*.63;X.beginPath();X.arc(10+Math.cos(a)*26,Math.sin(a)*26,6,0,7);X.fill()}
 if(o.num){X.fillStyle=o.num;X.beginPath();X.arc(12,-14,9,0,7);X.fill();X.strokeStyle='#fff';X.lineWidth=2;X.stroke()}
 // wings (blurred flap)
 const fl=fly?Math.sin(t*60):0;X.fillStyle='rgba(225,240,255,.72)';X.strokeStyle='rgba(120,150,190,.7)';X.lineWidth=3;
 X.save();X.translate(4,-22);X.rotate(-.5+fl*.5);X.beginPath();X.ellipse(-10,-34,22,42,-.4,0,7);X.fill();X.stroke();X.restore();
 X.save();X.translate(14,-20);X.rotate(-.1+fl*.4);X.beginPath();X.ellipse(4,-30,16,32,.2,0,7);X.fill();X.stroke();X.restore();
 // head
 X.fillStyle='#2a221a';X.beginPath();X.arc(46,4,22,0,7);X.fill();
 X.strokeStyle='#2a221a';X.lineWidth=4;X.beginPath();X.moveTo(54,-14);X.quadraticCurveTo(64,-40,80,-44);X.moveTo(46,-16);X.quadraticCurveTo(50,-44,64,-52);X.stroke();X.fillStyle='#2a221a';X.beginPath();X.arc(80,-44,5,0,7);X.arc(64,-52,5,0,7);X.fill();
 if(o.wink){X.strokeStyle='#fff';X.lineWidth=4;X.beginPath();X.moveTo(48,-2);X.quadraticCurveTo(55,-8,62,-2);X.stroke()}
 else{X.fillStyle='#fff';X.beginPath();X.ellipse(56,-2,9,11,0,0,7);X.fill();X.fillStyle='#111';X.beginPath();X.arc(58,-1,5,0,7);X.fill();X.fillStyle='#fff';X.beginPath();X.arc(60,-4,2,0,7);X.fill()}
 X.restore()}
function docFeeder(x,y,s=1,full=1){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle='rgba(0,0,0,.2)';X.beginPath();X.ellipse(0,6,90,14,0,0,7);X.fill();
 X.fillStyle='#8a6a4a';X.fillRect(-12,-260,24,262);X.fillStyle='#6d5238';X.fillRect(-60,-270,120,18);
 X.fillStyle='rgba(210,235,250,.55)';X.beginPath();X.ellipse(0,-290,120,30,0,0,7);X.fill();X.strokeStyle='rgba(255,255,255,.9)';X.lineWidth=4;X.stroke();
 if(full>0){X.fillStyle=`rgba(255,196,60,${.85*full})`;X.beginPath();X.ellipse(0,-292,100*Math.sqrt(full),22*Math.sqrt(full),0,0,7);X.fill();X.fillStyle=`rgba(255,255,255,${.5*full})`;X.beginPath();X.ellipse(-30,-298,30*full,6*full,0,0,7);X.fill()}
 X.restore()}
function docClock(x,y,r,h,m,o={}){const p=o.p==null?1:o.p;if(p<=0)return;const k=sp(p*1.4,12,.45);X.save();X.setTransform(1,0,0,1,0,0);X.translate(x,y);X.scale(Math.max(0,k),Math.max(0,k));
 X.fillStyle='rgba(0,0,0,.28)';X.beginPath();X.arc(8,12,r+18,0,7);X.fill();X.fillStyle='#fffaf0';X.beginPath();X.arc(0,0,r+18,0,7);X.fill();X.strokeStyle=o.col||DOC_OR;X.lineWidth=10;X.stroke();
 X.strokeStyle='#2a2a33';for(let i=0;i<12;i++){const a=i*Math.PI/6;X.lineWidth=i%3?3:7;X.beginPath();X.moveTo(Math.cos(a)*r*.82,Math.sin(a)*r*.82);X.lineTo(Math.cos(a)*r*.95,Math.sin(a)*r*.95);X.stroke()}
 const ha=((h%12)+m/60)*Math.PI/6-Math.PI/2,ma=m*Math.PI/30-Math.PI/2;X.lineCap='round';X.lineWidth=12;X.beginPath();X.moveTo(0,0);X.lineTo(Math.cos(ha)*r*.5,Math.sin(ha)*r*.5);X.stroke();
 X.lineWidth=7;X.strokeStyle=o.col||DOC_OR;X.beginPath();X.moveTo(0,0);X.lineTo(Math.cos(ma)*r*.78,Math.sin(ma)*r*.78);X.stroke();X.fillStyle='#2a2a33';X.beginPath();X.arc(0,0,10,0,7);X.fill();
 if(o.label!==false){const hh=Math.floor(h)%24,lab=o.label||(String(hh).padStart(2,'0')+':'+String(Math.floor(m)).padStart(2,'0'));X.font="900 46px Inter";const w=X.measureText(lab).width;X.fillStyle='#14182a';X.beginPath();X.roundRect(-w/2-22,r+30,w+44,66,33);X.fill();X.fillStyle='#fff';X.textAlign='center';X.textBaseline='middle';X.fillText(lab,0,r+64)}
 X.restore()}
function parkingTicket(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);X.rotate((o.rot||0)+(o.flap?Math.sin(t*14)*.08*o.flap:0));
 X.fillStyle='rgba(0,0,0,.2)';X.fillRect(-56,-76,120,160);X.fillStyle='#ffd23f';X.fillRect(-62,-82,124,164);X.fillStyle='rgba(255,255,255,.35)';X.fillRect(-62,-82,124,30);
 X.fillStyle='#c0262d';X.fillRect(-50,-72,100,24);X.fillStyle='#fff';X.font='900 18px Inter';X.textAlign='center';X.textBaseline='middle';X.fillText('PENALTY',0,-60);
 X.fillStyle='#3a3020';for(let i=0;i<6;i++)X.fillRect(-46,-30+i*18,i%2?70:92,7);X.fillStyle='#111';for(let i=0;i<14;i++)X.fillRect(-46+i*7,64,i%3?3:5,12);X.restore()}

// ===== v3 (2026-11-29 10:00, chimp_doc): research LAB world + chimp hero + touchscreen memory test widget
// docLab(t,o)                 night primate-research lab: panelled wall, observation window with a pacing researcher silhouette, shelves, blinking rack LEDs, ceiling spot over the booth, tiled floor. o={bx (booth x, default 540), spot:0..1}
// chimp(x,y,s,o)              flat-vector chimpanzee, feet at (x,y), ~640*s tall. o={t,flip,walk(t),reach(0..1 right hand to a screen at ~(+250,-440)),look:[x,y],grin,wow,blink}
// memTest(x,y,w,h,o)          the touchscreen task: black panel with numbers at fixed spots; o.state(i) -> 'num'|'sq'|'ok'|'hot'|'off'; o.cells=[[digit,fx,fy]] (fx,fy -1..1); o.frame=1 draws a monitor bezel
const MT_CELLS=[[1,-.62,-.5],[2,.55,-.62],[3,-.12,.55],[4,.7,.35],[5,.05,-.1]];
function docLab(t,o={}){const bx=o.bx==null?540:o.bx;
 X.fillStyle='#152238';X.fillRect(-1600,-1600,4800,3100);for(let k=-8;k<16;k++){X.fillStyle=k%2?'#192a45':'#16253e';X.fillRect(k*170,-1600,170,3100);X.fillStyle='rgba(255,255,255,.04)';X.fillRect(k*170,-1600,4,3100)}
 X.fillStyle='#0f1a2c';X.fillRect(-1600,1380,4800,24);
 // observation window (left) with researcher silhouette pacing
 X.save();rr(-520,560,600,430,20,'#0b1322',10);X.beginPath();X.rect(-505,575,570,400);X.clip();const g=X.createLinearGradient(0,575,0,975);g.addColorStop(0,'#2d5a86');g.addColorStop(1,'#1b3550');X.fillStyle=g;X.fillRect(-505,575,570,400);
 const rx=-420+((Math.sin(t*.5)+1)/2)*380;X.fillStyle='rgba(8,14,24,.85)';X.beginPath();X.arc(rx,720,46,0,7);X.fill();rr(rx-60,770,120,220,40,'rgba(8,14,24,.85)',0);X.fillStyle='rgba(230,240,255,.5)';X.fillRect(rx+30,800,44,58);
 X.fillStyle='rgba(255,255,255,.08)';X.beginPath();X.moveTo(-505,575);X.lineTo(-380,575);X.lineTo(-505,760);X.fill();X.restore();
 // shelves (right) with boxes, a plant, a monitor with a live graph
 for(let i=0;i<3;i++){const sy=640+i*190;X.fillStyle='#2a3a55';X.fillRect(900,sy,520,18);for(let k=0;k<4;k++){const c=['#e0a040','#4f8fd0','#d8dde6','#6fb36a'][(i+k)%4];rr(920+k*120,sy-60-((i+k)%2)*24,90,60+((i+k)%2)*24,8,c,0)}}
 X.fillStyle='#3a6a3a';for(let k=0;k<5;k++){X.beginPath();X.ellipse(1340+Math.cos(k)*30,560-k*14,22,50,k-.5+Math.sin(t+k)*.05,0,7);X.fill()}rr(1310,560,60,60,8,'#c96a3a',0);
 rr(-560,1080,300,200,14,'#0b1322',8);X.strokeStyle='#5bd38a';X.lineWidth=5;X.beginPath();for(let k=0;k<=28;k++){const xx=-545+k*10,yy=1190+Math.sin(k*.7+t*4)*30*Math.sin(k*.3);k?X.lineTo(xx,yy):X.moveTo(xx,yy)}X.stroke();
 // rack LEDs
 rr(1180,1060,180,300,12,'#0d1626',6);for(let k=0;k<18;k++){const on=rnd(k*13+Math.floor(t*3+k))>.45;X.fillStyle=on?(k%3?'#4cff8a':'#ffb43a'):'#22324a';X.beginPath();X.arc(1215+(k%3)*55,1100+Math.floor(k/3)*42,8,0,7);X.fill()}
 // floor
 X.fillStyle='#0d1626';X.fillRect(-1600,1404,4800,1600);X.strokeStyle='rgba(255,255,255,.05)';X.lineWidth=3;for(let k=-14;k<20;k++){X.beginPath();X.moveTo(540+k*90,1404);X.lineTo(540+k*260,2400);X.stroke()}for(let k=0;k<8;k++){const yy=1404+k*k*14;X.beginPath();X.moveTo(-1600,yy);X.lineTo(3200,yy);X.stroke()}
 // ceiling spot over the booth
 const sp_=o.spot==null?1:o.spot;if(sp_>0){const gg=X.createLinearGradient(0,0,0,1600);gg.addColorStop(0,`rgba(255,230,170,${.32*sp_})`);gg.addColorStop(1,'rgba(255,230,170,0)');X.fillStyle=gg;X.beginPath();X.moveTo(bx-70,0);X.lineTo(bx+70,0);X.lineTo(bx+420,1600);X.lineTo(bx-420,1600);X.closePath();X.fill();
  X.fillStyle=`rgba(255,230,170,${.18*sp_})`;X.beginPath();X.ellipse(bx,1560,380,60,0,0,7);X.fill()}
 // floating dust in the beam
 X.fillStyle='rgba(255,240,200,.5)';for(let k=0;k<26;k++){const d=rnd(k*7),xx=bx-260+rnd(k*3)*520+Math.sin(t*.6+k)*20,yy=200+((rnd(k*5)*1300+t*20*d)%1300);X.beginPath();X.arc(xx,yy,2+d*3,0,7);X.fill()}}
function memTest(x,y,w,h,o={}){X.save();X.translate(x,y);if(o.frame){rr(-w/2-26,-h/2-26,w+52,h+52,30,'#2a2f3a',8);X.fillStyle='#444';X.beginPath();X.arc(0,h/2+13,6,0,7);X.fill()}
 rr(-w/2,-h/2,w,h,18,'#05080e',0);const cells=o.cells||MT_CELLS,sz=o.sz||Math.min(w,h)*.2;
 cells.forEach((c,i)=>{const cx=c[1]*w/2*.78,cy=c[2]*h/2*.72,st=o.state?o.state(i):'num';if(st==='off')return;
  if(st==='num'||st==='ok'){X.fillStyle=st==='ok'?'#7dff9a':'#ffffff';X.font=`900 ${sz}px Inter`;X.textAlign='center';X.textBaseline='middle';X.fillText(String(c[0]),cx,cy+sz*.04);if(st==='ok'){X.strokeStyle='#7dff9a';X.lineWidth=5;X.beginPath();X.arc(cx,cy,sz*.62,0,7);X.stroke()}}
  else{const q=sz*.42;X.fillStyle=st==='hot'?DOC_OR:'#f2f2f2';X.beginPath();X.roundRect?X.roundRect(cx-q,cy-q,q*2,q*2,8):X.rect(cx-q,cy-q,q*2,q*2);X.fill()}});
 const g=X.createLinearGradient(-w/2,-h/2,w/2,h/2);g.addColorStop(0,'rgba(255,255,255,.10)');g.addColorStop(.45,'rgba(255,255,255,0)');X.fillStyle=g;X.fillRect(-w/2,-h/2,w,h);X.restore()}
function chimp(x,y,s=1,o={}){const t=o.t||0,fl=o.flip?-1:1,br=Math.sin(t*2)*4,w=o.walk!=null?Math.sin(o.walk*8):0,bob=o.walk!=null?Math.abs(Math.cos(o.walk*8))*10:0;
 const F='#3b2b23',F2='#281c16',SK='#dcae86',SK2='#c08a62',rc=C(o.reach||0);X.save();X.translate(x,y);X.scale(s*fl,s);
 X.save();X.globalAlpha=.25;X.fillStyle='#000';X.beginPath();X.ellipse(0,4,180,26,0,0,7);X.fill();X.restore();X.translate(0,-bob);X.lineCap='round';X.lineJoin='round';
 const limb=(pts,lw,c)=>{X.strokeStyle=c;X.lineWidth=lw;X.beginPath();X.moveTo(...pts[0]);for(let i=1;i<pts.length;i++)X.lineTo(...pts[i]);X.stroke()};
 // back arm (left), hanging / knuckle
 limb([[-90,-410+br],[-150,-260],[-140-w*20,-70]],48,F2);X.fillStyle=SK2;X.beginPath();X.arc(-140-w*20,-60,30,0,7);X.fill();
 // legs + feet
 limb([[-50,-190],[-80,-110],[-78-w*26,-24]],58,F2);limb([[50,-190],[85,-110],[78+w*26,-24]],58,F2);X.fillStyle=SK2;X.beginPath();X.ellipse(-92-w*26,-10,50,20,0,0,7);X.ellipse(92+w*26,-10,50,20,0,0,7);X.fill();
 // body
 X.fillStyle=F;X.beginPath();X.ellipse(0,-310+br*.5,135,175,0,0,7);X.fill();X.fillStyle='#4b372c';X.beginPath();X.ellipse(10,-275+br*.5,80,115,0,0,7);X.fill();
 X.fillStyle='rgba(255,255,255,.07)';X.beginPath();X.ellipse(-50,-380,40,70,-.4,0,7);X.fill();
 // front arm (right): hang -> reach to a screen
 const hx=lerp(150+w*20,255,eo(rc)),hy=lerp(-70,-440+Math.sin(t*14)*rc*6,eo(rc)),ex=lerp(160,200,rc),ey=lerp(-250,-330,rc);limb([[90,-410+br],[ex,ey],[hx,hy]],50,F);
 X.fillStyle=SK2;X.beginPath();X.arc(hx,hy,31,0,7);X.fill();if(rc>.6){X.strokeStyle=SK2;X.lineWidth=16;X.beginPath();X.moveTo(hx,hy);X.lineTo(hx+34,hy-6);X.stroke()}
 // head
 const HY=-540+br,lk=o.look||[0,0];X.fillStyle=SK;for(const sd of[-1,1]){X.beginPath();X.arc(sd*112,HY+8,36,0,7);X.fill()}X.fillStyle=SK2;for(const sd of[-1,1]){X.beginPath();X.arc(sd*114,HY+8,18,0,7);X.fill()}
 X.fillStyle=F;X.beginPath();X.arc(0,HY,112,0,7);X.fill();X.fillStyle='rgba(255,255,255,.08)';X.beginPath();X.arc(-36,HY-50,40,0,7);X.fill();
 X.fillStyle=SK;X.beginPath();X.ellipse(-36,HY-6,46,50,0,0,7);X.ellipse(36,HY-6,46,50,0,0,7);X.ellipse(0,HY+48,76,56,0,0,7);X.fill();
 X.fillStyle=F2;X.beginPath();X.ellipse(0,HY-46,88,16,0,0,7);X.fill();
 const blink=(o.blink!==0)&&((t+.7)%3.3)<.12;for(const sd of[-1,1]){const exx=sd*36,eyy=HY-14;if(blink){X.strokeStyle=F2;X.lineWidth=6;X.beginPath();X.moveTo(exx-14,eyy);X.lineTo(exx+14,eyy);X.stroke()}else{const r_=o.wow?17:14;X.fillStyle='#fff';X.beginPath();X.ellipse(exx,eyy,r_,r_*1.05,0,0,7);X.fill();X.fillStyle='#2a160c';X.beginPath();X.arc(exx+lk[0]*5,eyy+lk[1]*5,r_*.68,0,7);X.fill();X.fillStyle='#fff';X.beginPath();X.arc(exx+lk[0]*5-3,eyy+lk[1]*5-4,3.5,0,7);X.fill()}}
 X.fillStyle=F2;X.beginPath();X.arc(-13,HY+34,6,0,7);X.arc(13,HY+34,6,0,7);X.fill();
 X.strokeStyle=F2;X.lineWidth=6;X.beginPath();if(o.grin){X.fillStyle='#fff';X.moveTo(-44,HY+62);X.quadraticCurveTo(0,HY+98,44,HY+62);X.closePath();X.fill();X.stroke()}else if(o.wow){X.fillStyle=F2;X.ellipse(0,HY+70,14,18,0,0,7);X.fill()}else{X.moveTo(-34,HY+68);X.quadraticCurveTo(0,HY+80,34,HY+68);X.stroke()}
 X.restore()}

// ---------- v4 (2026-11-30 10:00 dolphin reel, pipeline/examples/dolphin_doc/): UNDERWATER world + dolphin + whistle widget ----------
// docOcean(t,o)                 call AFTER docBg('#0b6a96','#06395e','#021426') and cam(): god rays, surface shimmer, seabed ridges, swaying kelp,
//                               rocks, a drifting fish school, rising bubbles, plankton. o={spk:[x,y] research speaker on a pole, playing:0/1, murk}
// dolphin(x,y,s,o)              bottlenose dolphin, body centre at (x,y), faces right (o.flip faces left). o={t,swim(0/1 tail beat),tilt(rad),happy,whistle(0..1 arcs),look}
// whistleWave(x,y,w,h,p,o)      SCREEN-space glass panel with a self-drawing whistle contour (frequency over time) + label; o={label,col,seed}
function docOcean(t,o={}){X.save();
 const sh=X.createLinearGradient(0,-400,0,420);sh.addColorStop(0,'rgba(170,235,255,.55)');sh.addColorStop(1,'rgba(170,235,255,0)');X.fillStyle=sh;X.fillRect(-1600,-400,4300,820);
 X.strokeStyle='rgba(220,250,255,.35)';X.lineWidth=5;for(let k=0;k<3;k++){X.beginPath();for(let x=-1600;x<2700;x+=40){const y=-60+k*38+Math.sin(x*.012+t*1.6+k)*10;x==-1600?X.moveTo(x,y):X.lineTo(x,y)}X.stroke()}
 X.globalCompositeOperation='lighter';for(let i=0;i<7;i++){const x=-200+i*240+Math.sin(t*.4+i)*40,w=70+(i%3)*40;const g=X.createLinearGradient(0,-100,0,1500);g.addColorStop(0,'rgba(150,230,255,.16)');g.addColorStop(1,'rgba(150,230,255,0)');X.fillStyle=g;X.beginPath();X.moveTo(x,-100);X.lineTo(x+w,-100);X.lineTo(x+w*2.6+260,1500);X.lineTo(x+200,1500);X.closePath();X.fill()}X.globalCompositeOperation='source-over';
 docRidge(1380,'#0a3a55',{amp:90,seed:3,step:160});docRidge(1520,'#072b40',{amp:70,seed:7,step:120});
 for(let i=0;i<14;i++){const x=-500+i*190+(i%2)*60,h=260+(i*73)%220,base=1720-(i%3)*60;X.strokeStyle=i%2?'#1f6b4a':'#2b7f52';X.lineWidth=16-(i%3)*3;X.lineCap='round';X.beginPath();X.moveTo(x,base);
  for(let j=1;j<=6;j++){const yy=base-h*j/6,sw=Math.sin(t*1.3+i+j*.6)*14*j/3;X.lineTo(x+sw,yy)}X.stroke();X.fillStyle=X.strokeStyle;for(let j=2;j<=6;j++){const yy=base-h*j/6,sw=Math.sin(t*1.3+i+j*.6)*14*j/3;X.beginPath();X.ellipse(x+sw+14,yy+10,22,8,.6,0,7);X.fill()}}
 for(const [x,y,r] of [[-200,1760,170],[260,1800,140],[980,1770,190],[1400,1790,150]]){ell(x,y,r,r*.55,'#163a4d',0);X.fillStyle='rgba(120,200,230,.12)';X.beginPath();X.ellipse(x-r*.2,y-r*.25,r*.5,r*.18,0,0,7);X.fill()}
 const fx=((t*60)%2400)-900;for(let i=0;i<16;i++){const x=fx+(i%5)*46+Math.sin(i*2.1)*20,y=520+Math.floor(i/5)*36+Math.sin(t*3+i)*6;X.fillStyle='rgba(190,230,245,.55)';X.beginPath();X.moveTo(x+18,y);X.lineTo(x-10,y-8);X.lineTo(x-10,y+8);X.closePath();X.fill();X.beginPath();X.moveTo(x-10,y);X.lineTo(x-20,y-7);X.lineTo(x-20,y+7);X.fill()}
 if(o.spk){const [sx,sy]=o.spk;X.fillStyle='#5b6b75';X.fillRect(sx-8,sy,16,1800-sy);rr(sx-56,sy-70,112,90,20,'#e8eef2',7);circ(sx,sy-25,30,'#2b3a44',6);circ(sx,sy-25,12,'#94a7b3',0);
  if(o.playing){X.strokeStyle='rgba(255,210,120,.85)';X.lineWidth=7;for(let k=0;k<3;k++){const ph=((t*1.4+k/3)%1);X.globalAlpha=1-ph;X.beginPath();X.arc(sx,sy-25,50+ph*220,-.9,.9);X.stroke()}X.globalAlpha=1}
  X.font="800 26px Inter";X.fillStyle='#2b3a44';X.textAlign='center';X.fillText('▶ REC',sx,sy+44)}
 X.restore();
 X.save();X.setTransform(1,0,0,1,0,0);for(let i=0;i<26;i++){const x=(i*157+Math.sin(i)*90)%1080,y=1920-((t*(60+(i%5)*25)+i*211)%2100),r=3+(i%4)*3;X.strokeStyle='rgba(220,250,255,.55)';X.lineWidth=2.5;X.beginPath();X.arc(x+Math.sin(t*2+i)*8,y,r,0,7);X.stroke()}
 for(let i=0;i<50;i++){const x=(i*97+t*8*(i%3))%1080,y=(i*263+t*12)%1920;X.fillStyle='rgba(200,240,255,'+(.15+(i%4)*.06)+')';X.fillRect(x,y,3,3)}
 if(o.murk){X.fillStyle='rgba(2,20,38,'+o.murk+')';X.fillRect(0,0,1080,1920)}X.restore()}
function dolphin(x,y,s=1,o={}){const t=o.t||0,fl=o.flip?-1:1,tb=o.swim?Math.sin(t*7):Math.sin(t*2)*.3;X.save();X.translate(x,y);X.rotate(o.tilt||0);X.scale(s*fl,s);
 X.lineJoin='round';X.lineCap='round';
 // flukes (beat)
 X.save();X.translate(-300,10);X.rotate(tb*.35);path(()=>{X.moveTo(0,0);X.quadraticCurveTo(-40,-20,-100,-70);X.quadraticCurveTo(-70,0,-100,70);X.quadraticCurveTo(-40,20,0,0)},'#5f7f99',7);X.restore();
 // body
 const g=X.createLinearGradient(0,-120,0,110);g.addColorStop(0,'#5d7d97');g.addColorStop(.55,'#86a5bd');g.addColorStop(.62,'#d9e6ee');g.addColorStop(1,'#eef4f7');
 path(()=>{X.moveTo(-305,10+tb*10);X.bezierCurveTo(-220,-60,-60,-120,90,-100);X.bezierCurveTo(200,-88,250,-40,268,-6);X.lineTo(370,10);X.bezierCurveTo(380,20,370,34,350,34);X.lineTo(262,36);X.bezierCurveTo(200,96,40,110,-80,80);X.bezierCurveTo(-200,60,-270,40,-305,10+tb*10)},g,7);
 // dorsal + pectoral fins
 path(()=>{X.moveTo(-40,-108);X.quadraticCurveTo(-10,-200,-100,-230);X.quadraticCurveTo(-60,-160,-120,-100)},'#557590',7);
 X.save();X.translate(60,60);X.rotate(.5+Math.sin(t*3)*.12);path(()=>{X.moveTo(0,0);X.quadraticCurveTo(-30,70,-90,100);X.quadraticCurveTo(-30,40,30,10)},'#6b8ba5',6);X.restore();
 // melon highlight, eye, smile
 X.fillStyle='rgba(255,255,255,.35)';X.beginPath();X.ellipse(170,-62,60,18,-.2,0,7);X.fill();
 if(o.happy){X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.arc(205,-18,15,Math.PI*1.1,Math.PI*1.9);X.stroke()}else{circ(205,-18,15,'#fff',5);circ(208+(o.look?o.look[0]*5:0),-18,8,'#151515',0);circ(211,-21,3,'#fff',0)}
 X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.moveTo(268,18);X.quadraticCurveTo(320,26,350,22);X.stroke();X.beginPath();X.moveTo(262,18);X.quadraticCurveTo(250,30,236,22);X.stroke();
 if(o.whistle>0){X.strokeStyle='rgba(255,210,120,.9)';X.lineWidth=8;for(let k=0;k<3;k++){const ph=((t*1.6+k/3)%1);X.globalAlpha=C(o.whistle)*(1-ph);X.beginPath();X.arc(260,-70,40+ph*160,-1.2,.2);X.stroke()}X.globalAlpha=1}
 X.restore()}
function whistleWave(x,y,w,h,p,o={}){if(p<=0)return;const k=sp(p*1.4,12,.45);X.save();X.setTransform(1,0,0,1,0,0);X.translate(x,y);X.scale(Math.max(.01,k),Math.max(.01,k));
 rr(-w/2,-h/2,w,h,28,'rgba(8,30,52,.82)',5);X.strokeStyle='rgba(255,255,255,.12)';X.lineWidth=2;for(let i=1;i<4;i++){X.beginPath();X.moveTo(-w/2+20,-h/2+i*h/4);X.lineTo(w/2-20,-h/2+i*h/4);X.stroke()}
 const sd=o.seed||1,n=60,dr=C(p/1.2);X.strokeStyle=o.col||'#ffd23f';X.lineWidth=9;X.lineCap='round';X.beginPath();for(let i=0;i<=n*dr;i++){const u=i/n,xx=-w/2+40+u*(w-80),yy=h*.18-Math.sin(u*Math.PI*(2+sd*.5))*h*.22-u*h*.12+Math.sin(u*20+sd)*6;i==0?X.moveTo(xx,yy):X.lineTo(xx,yy)}X.stroke();
 X.font="900 34px Inter";X.fillStyle='#fff';X.textAlign='center';X.textBaseline='middle';X.fillText(o.label||'SIGNATURE WHISTLE',0,-h/2+36);X.restore()}

// ---------- look4doc v5 (2026-12-01 10:00 elephant reel, pipeline/examples/elephant_doc/) ----------
// docAcacia(x,y,s,col) flat-top acacia silhouette; docSavanna(t,{drought,hole:[x,y,w],dusk}) African savanna at dawn
// (sun on the horizon, 3 ridge layers, acacias, swaying grass, dust motes, flying birds; drought = cracked earth + heat shimmer;
// hole = waterhole with ripples + sky reflection); elephant(x,y,s,{t,walk,flip,trunk:-1..1,ear,calf,happy,dusty}) flat-vector
// African elephant (feet at y, faces right; flip faces left), docDrop(x,y,s) water drop icon.
function docAcacia(x,y,s=1,col='#3a2a2a'){X.save();X.translate(x,y);X.scale(s,s);X.strokeStyle=col;X.lineCap='round';X.lineWidth=16;X.beginPath();X.moveTo(0,0);X.quadraticCurveTo(-8,-90,-4,-170);X.stroke();
 X.lineWidth=9;[[-4,-150,-90,-220],[-4,-160,80,-230],[-4,-120,-50,-200]].forEach(b=>{X.beginPath();X.moveTo(b[0],b[1]);X.quadraticCurveTo((b[0]+b[2])/2,b[3]+20,b[2],b[3]);X.stroke()});
 X.fillStyle=col;[[-10,-232,170,34],[-95,-222,80,24],[85,-236,90,26],[0,-252,110,24]].forEach(c=>{X.beginPath();X.ellipse(c[0],c[1],c[2],c[3],0,0,7);X.fill()});X.restore()}
function docSavanna(t,o={}){const dr=o.drought||0;
 docBg(dr?'#f2a65a':'#ff9a76',dr?'#f7c46c':'#ffc98b',dr?'#e6b066':'#ffe3b0');
 X.save();
 docSun(o.sunX||640,o.sunY||1020,dr?70:95,dr?'255,236,170':'255,200,120');
 // high thin clouds
 X.fillStyle='rgba(255,240,220,.35)';for(let k=0;k<4;k++){const cx=((k*420+t*12)%1700)-300;X.beginPath();X.ellipse(cx,380+k*110,230,20,0,0,7);X.fill()}
 // birds
 X.strokeStyle='rgba(60,30,40,.7)';X.lineWidth=5;for(let k=0;k<5;k++){const bx=((t*70+k*130)%1600)-250,by=560+k*34+Math.sin(t*2+k)*14,f=Math.sin(t*10+k)*9;X.beginPath();X.moveTo(bx-16,by-f);X.quadraticCurveTo(bx-6,by-8,bx,by);X.quadraticCurveTo(bx+6,by-8,bx+16,by-f);X.stroke()}
 docRidge(1060,dr?'rgba(190,120,90,.55)':'rgba(170,90,120,.5)',{amp:90,seed:3,step:180});
 docRidge(1120,dr?'rgba(160,95,70,.75)':'rgba(130,70,95,.7)',{amp:60,seed:7,step:150});
 for(let k=0;k<6;k++)docAcacia(-300+k*360+rnd(k)*80,1140+rnd(k+5)*20,.55+rnd(k+9)*.25,dr?'#7a4a38':'#5a3346');
 // ground
 const g=X.createLinearGradient(0,1150,0,2100);g.addColorStop(0,dr?'#d9a35e':'#c7a254');g.addColorStop(1,dr?'#a8703c':'#8a6a2c');X.fillStyle=g;X.fillRect(-2000,1150,5000,2000);
 if(dr){X.strokeStyle='rgba(110,60,30,.45)';X.lineWidth=4;for(let k=0;k<70;k++){const cx=rnd(k*3)*2600-800,cy=1220+rnd(k*7)*800,L=40+rnd(k)*70;X.beginPath();X.moveTo(cx,cy);X.lineTo(cx+L*.6,cy+L*.2);X.lineTo(cx+L,cy-L*.15);X.moveTo(cx+L*.6,cy+L*.2);X.lineTo(cx+L*.5,cy+L*.55);X.stroke()}}
 if(o.hole){const[hx,hy,hw]=o.hole;X.fillStyle='#7a5a34';X.beginPath();X.ellipse(hx,hy,hw*.56,hw*.13,0,0,7);X.fill();const wg=X.createLinearGradient(0,hy-hw*.1,0,hy+hw*.1);wg.addColorStop(0,'#ffd7a0');wg.addColorStop(1,'#5aa7c9');X.fillStyle=wg;X.beginPath();X.ellipse(hx,hy,hw*.5,hw*.105,0,0,7);X.fill();
  X.strokeStyle='rgba(255,255,255,.55)';X.lineWidth=3;for(let k=0;k<3;k++){const rp=((t*.6+k/3)%1);X.globalAlpha=1-rp;X.beginPath();X.ellipse(hx+(k-1)*hw*.18,hy,hw*.06+rp*hw*.12,hw*.015+rp*hw*.03,0,0,7);X.stroke()}X.globalAlpha=1}
 // grass tufts (sway)
 for(let k=0;k<46;k++){const gx=rnd(k*11)*2400-700,gy=1180+rnd(k*13)*760,h=(30+rnd(k)*50)*(gy/1400),sw=Math.sin(t*1.8+k)*8;X.strokeStyle=dr?'rgba(150,100,40,.9)':(k%2?'#a88a2c':'#7f8a2a');X.lineWidth=5;for(let j=-2;j<=2;j++){X.beginPath();X.moveTo(gx+j*6,gy);X.quadraticCurveTo(gx+j*9,gy-h*.6,gx+j*14+sw,gy-h);X.stroke()}}
 // dust motes
 X.fillStyle='rgba(255,236,200,.5)';for(let k=0;k<30;k++){const mx=((rnd(k*5)*1300+t*(14+k%5*6))%1300)-110,my=600+rnd(k*9)*1000+Math.sin(t+k)*20;X.beginPath();X.arc(mx,my,2+k%3*1.5,0,7);X.fill()}
 if(dr){X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=.08;X.fillStyle='#fff';for(let k=0;k<6;k++){X.fillRect(0,1050+k*40+Math.sin(t*6+k)*6,1080,6)}X.restore()}
 X.restore()}
function elephant(x,y,s=1,o={}){const t=o.t||0,w=o.walk?Math.sin(t*5.5):0,bob=o.walk?Math.abs(Math.cos(t*5.5))*6:0;
 const body=o.dusty?'#b49a88':'#8e8a92',dark=o.dusty?'#94796a':'#6f6a75',light=o.dusty?'#cdb6a4':'#a9a5ad';
 X.save();X.translate(x,y);X.scale(o.flip?-s:s,s);
 X.globalAlpha=.22;ell(0,6,220,26,'#000',0);X.globalAlpha=1;
 const leg=(lx,ph,col)=>{const sw=o.walk?Math.sin(t*5.5+ph)*14:0;X.fillStyle=col;X.beginPath();X.roundRect(lx-26+sw*.3,-190,52,190,[18,18,10,10]);X.fill();X.fillStyle='rgba(255,255,255,.35)';for(let k=0;k<3;k++){X.beginPath();X.arc(lx-16+k*16+sw*.3,-6,5,0,7);X.fill()}};
 leg(-120,Math.PI,dark);leg(70,0,dark);
 X.translate(0,-bob);
 // tail
 X.strokeStyle=dark;X.lineWidth=7;X.beginPath();X.moveTo(-200,-300);X.quadraticCurveTo(-232,-240+Math.sin(t*3)*10,-222+Math.sin(t*3)*14,-190);X.stroke();X.fillStyle='#3a3438';X.beginPath();X.ellipse(-222+Math.sin(t*3)*14,-184,7,14,0,0,7);X.fill();
 // body
 const bg=X.createLinearGradient(0,-430,0,-150);bg.addColorStop(0,light);bg.addColorStop(1,body);X.fillStyle=bg;X.beginPath();X.ellipse(-20,-290,200,140,0,0,7);X.fill();
 X.strokeStyle='rgba(60,50,60,.18)';X.lineWidth=4;for(let k=0;k<4;k++){X.beginPath();X.arc(-60+k*40,-230,90,1.9,2.4);X.stroke()}
 leg(-150,0,body);leg(40,Math.PI,body);
 // head
 X.save();X.translate(165,-330);X.rotate(o.happy?-.1:0);
 X.fillStyle=body;X.beginPath();X.ellipse(0,0,95,105,0,0,7);X.fill();
 // trunk
 const tr=o.trunk||0,sway=Math.sin(t*1.7)*.12;X.strokeStyle=body;X.lineCap='round';X.lineWidth=46;X.beginPath();X.moveTo(60,40);
 if(tr>0.3){X.bezierCurveTo(130,40,150,-60+40*(1-tr),130,-150*tr);}else{X.bezierCurveTo(110,90,95+sway*120,190,80+sway*160,250);}X.stroke();
 X.strokeStyle='rgba(60,50,60,.25)';X.lineWidth=3;for(let k=0;k<6;k++){const u=k/6;X.beginPath();if(tr>0.3)X.arc(lerp(70,130,u),lerp(40,-150*tr,u),20,-.5,.9);else X.arc(lerp(75,80+sway*160,u),lerp(60,240,u),20,2.3,3.9);X.stroke()}
 // tusk
 X.fillStyle='#fff6e2';X.beginPath();X.moveTo(40,55);X.quadraticCurveTo(95,95,120,70);X.quadraticCurveTo(90,80,52,40);X.fill();
 // ear (flaps)
 const ef=o.ear==null?Math.sin(t*2.2)*.12:o.ear;X.save();X.translate(-30,-10);X.rotate(ef);X.fillStyle=dark;X.beginPath();X.moveTo(0,-90);X.bezierCurveTo(-130,-120,-150,40,-90,120);X.bezierCurveTo(-60,150,-10,110,0,60);X.closePath();X.fill();
 X.fillStyle='rgba(255,170,170,.25)';X.beginPath();X.moveTo(-10,-60);X.bezierCurveTo(-100,-80,-115,30,-75,90);X.bezierCurveTo(-50,110,-20,80,-10,40);X.closePath();X.fill();X.restore();
 // eye
 X.fillStyle='#fff';X.beginPath();X.ellipse(42,-18,13,o.happy?6:12,0,0,7);X.fill();X.fillStyle='#1d1820';X.beginPath();X.arc(45,-18,o.happy?4:7,0,7);X.fill();
 X.strokeStyle='#3a3438';X.lineWidth=4;X.beginPath();X.arc(42,-22,17,3.6,5.6);X.stroke();
 if(o.wise){X.strokeStyle='rgba(255,255,255,.6)';X.lineWidth=3;for(let k=0;k<3;k++){X.beginPath();X.arc(20,-40-k*10,30,3.8,5.2);X.stroke()}}
 X.restore();X.restore()}
function docDrop(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle='#4fb6e8';X.beginPath();X.moveTo(0,-40);X.bezierCurveTo(30,-5,34,20,0,34);X.bezierCurveTo(-34,20,-30,-5,0,-40);X.fill();X.fillStyle='rgba(255,255,255,.6)';X.beginPath();X.ellipse(-9,8,6,11,-.4,0,7);X.fill();X.restore()}

// ---------- look4doc v6 (2026-12-02 squirrel reel): docPark() autumn campus woods, squirrel(), nutIcon(), docSoil() cache cross-section ----------
// docPark(t,{sunY,ground:1500}) golden autumn campus: sky, sun + rays, distant blurred oaks, a campus clock-tower silhouette, big oak trunk, path, lamp, bench, leaf litter, falling leaves
function docPark(t,o={}){const gy=o.ground||1500;docBg('#f3a65a','#ffd59a','#ffe9c2');docSun(780,o.sunY||760,70);
 pblur(4,()=>{X.fillStyle='rgba(140,90,60,.55)';X.fillRect(140,560,50,520);X.beginPath();X.moveTo(130,560);X.lineTo(165,470);X.lineTo(200,560);X.fill();X.fillRect(120,700,90,14);
  const tc=['#d9672a','#e8952e','#b84a22','#f0b23a','#c25a2a'];for(let k=0;k<12;k++){X.fillStyle=tc[k%5];X.globalAlpha=.75;X.beginPath();X.arc(-100+k*120,1080-(k%3)*40,110+(k%2)*40,0,7);X.fill()}X.globalAlpha=1});
 docRidge(1220,'#c9783a',{amp:30,seed:2});
 // path
 X.fillStyle='#e9cfa0';X.beginPath();X.moveTo(380,gy);X.quadraticCurveTo(560,1300,620,1180);X.lineTo(700,1180);X.quadraticCurveTo(760,1320,1000,gy+420);X.lineTo(200,gy+420);X.fill();
 // ground
 const gg=X.createLinearGradient(0,1160,0,2000);gg.addColorStop(0,'#c78a3a');gg.addColorStop(1,'#8a5a2a');X.fillStyle=gg;X.beginPath();X.moveTo(-1000,1200);X.lineTo(560,1180);X.quadraticCurveTo(470,1350,330,gy+420);X.lineTo(-1000,2400);X.fill();
 X.beginPath();X.moveTo(2000,1200);X.lineTo(720,1180);X.quadraticCurveTo(820,1350,1060,gy+420);X.lineTo(2000,2400);X.fill();
 // leaf litter
 const lc=['#e0642a','#f0a02e','#b8401e','#ffc34a'];for(let k=0;k<70;k++){const lx=((k*97)%1400)-160,ly=1230+((k*53)%700);X.fillStyle=lc[k%4];X.save();X.translate(lx,ly);X.rotate(k);X.beginPath();X.ellipse(0,0,12,6,0,0,7);X.fill();X.restore()}
 // lamp + bench
 X.fillStyle='#2a2a2a';X.fillRect(846,820,12,420);rr(826,790,52,44,8,'#2a2a2a',0);X.fillStyle='rgba(255,230,160,.9)';X.fillRect(834,800,36,26);
 rr(700,1150,180,16,4,'#6a4022',4);rr(700,1120,180,14,4,'#6a4022',4);X.fillStyle='#2a2a2a';X.fillRect(712,1166,10,40);X.fillRect(858,1166,10,40);
 // big oak trunk (left, midground)
 X.fillStyle='#5a3a24';X.beginPath();X.moveTo(40,1560);X.quadraticCurveTo(110,1100,90,300);X.lineTo(250,300);X.quadraticCurveTo(220,1100,300,1560);X.fill();X.strokeStyle='rgba(30,15,5,.35)';X.lineWidth=6;for(let k=0;k<5;k++){X.beginPath();X.moveTo(120+k*28,1500);X.quadraticCurveTo(130+k*25,1000,130+k*22,400);X.stroke()}
 X.fillStyle='#d9672a';for(let k=0;k<9;k++){X.globalAlpha=.95;X.beginPath();X.arc(60+k*70,250+(k%3)*60,120,0,7);X.fill()}X.globalAlpha=1;
 docLeaves(t,16);}
// squirrel(x,y,s,{t,run,dig,hold:0|1 (sits up holding a nut),nib,flip,tail:'sway'}) flat-vector FOX SQUIRREL (rusty orange back, pale tan belly, huge bushy S-tail)
function squirrel(x,y,s=1,o={}){const t=o.t||0,fl=o.flip?-1:1,run=o.run?1:0,ph=run?Math.sin(t*14):0,dig=o.dig?Math.sin(t*22):0,hold=o.hold?1:0;
 X.save();X.translate(x,y-(run?Math.abs(ph)*26*s:0));X.scale(s*fl,s);X.lineJoin='round';X.lineCap='round';
 X.save();X.globalAlpha=.25;X.fillStyle='#2a1508';X.beginPath();X.ellipse(0,4+(run?Math.abs(ph)*26:0),110,16,0,0,7);X.fill();X.restore();
 const OR='#c8642a',OR2='#a84c1e',BE='#f2c88a',OL='#2a1508';
 // tail
 const sw=Math.sin(t*3)*.12+(run?ph*.1:0);X.save();X.translate(-60,-50);X.rotate(sw);X.fillStyle=OR;X.strokeStyle=OL;X.lineWidth=6;X.beginPath();X.moveTo(0,0);X.bezierCurveTo(-120,-10,-140,-170,-60,-230);X.bezierCurveTo(-10,-270,60,-240,40,-190);X.bezierCurveTo(10,-210,-40,-200,-50,-150);X.bezierCurveTo(-60,-90,-10,-40,40,-20);X.closePath();X.fill();X.stroke();
 X.fillStyle='rgba(255,210,150,.45)';X.beginPath();X.moveTo(-20,-20);X.bezierCurveTo(-100,-40,-110,-160,-60,-205);X.bezierCurveTo(-90,-150,-80,-70,-20,-20);X.fill();X.restore();
 if(hold){ // sitting upright
  ell(0,-70,56,72,OR,6);ell(12,-62,30,50,BE,0);ell(-28,-8,40,22,OR2,6);
  X.save();X.translate(10,-150);X.rotate(o.nib?Math.sin(t*20)*.05:0);ell(0,0,46,40,OR,6);ell(30,10,24,18,BE,0);
  for(const d of[-1,1]){X.fillStyle=OR;X.strokeStyle=OL;X.lineWidth=5;X.beginPath();X.moveTo(-8+d*16,-30);X.lineTo(-2+d*24,-66);X.lineTo(8+d*22,-28);X.closePath();X.fill();X.stroke()}
  ell(18,-6,10,11,'#151515',0);X.fillStyle='#fff';X.beginPath();X.arc(21,-10,4,0,7);X.fill();ell(46,8,6,5,'#3a1a10',0);X.restore();
  // paws + nut
  nutIcon('walnut',44,-96+(o.nib?Math.sin(t*20)*3:0),.9);ell(34,-88,10,8,OR2,4);ell(54,-90,10,8,OR2,4);
 }else{ // on all fours (run/dig/stand)
  const dip=o.dig?18:0;ell(0,-56,80,46,OR,6);ell(10,-34,54,20,BE,0);
  // legs
  X.strokeStyle=OL;X.lineWidth=16;X.beginPath();X.moveTo(-40,-30);X.lineTo(-50-ph*30,0);X.moveTo(50,-30);X.lineTo(64+ph*30+(o.dig?dig*14:0),0);X.stroke();X.strokeStyle=OR2;X.lineWidth=10;X.stroke();
  X.save();X.translate(78,-84+dip);ell(0,0,44,36,OR,6);ell(26,12,22,16,BE,0);
  for(const d of[-1,1]){X.fillStyle=OR;X.strokeStyle=OL;X.lineWidth=5;X.beginPath();X.moveTo(-14+d*12,-26);X.lineTo(-10+d*18,-58);X.lineTo(2+d*16,-24);X.closePath();X.fill();X.stroke()}
  ell(14,-4,9,10,'#151515',0);X.fillStyle='#fff';X.beginPath();X.arc(17,-8,3.5,0,7);X.fill();ell(42,10,6,5,'#3a1a10',0);
  if(o.nut)nutIcon(o.nut,50,22,.6);X.restore();
  if(o.dig){X.fillStyle='#6b4a2e';for(let k=0;k<5;k++){const u=((t*3+k/5)%1);X.globalAlpha=1-u;X.beginPath();X.arc(110+u*40,-10-Math.sin(u*Math.PI)*70,6,0,7);X.fill()}X.globalAlpha=1}
 }
 X.restore()}
// nutIcon(type,x,y,s) walnut | almond | hazelnut | pecan (flat vector, outlined)
function nutIcon(type,x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);X.strokeStyle='#2a1508';X.lineWidth=4;
 if(type==='walnut'){ell(0,0,26,22,'#b8834a',4);X.beginPath();X.moveTo(0,-22);X.lineTo(0,22);X.stroke();X.lineWidth=2.5;for(const d of[-1,1]){X.beginPath();X.moveTo(d*8,-14);X.quadraticCurveTo(d*20,-4,d*8,4);X.quadraticCurveTo(d*20,12,d*8,16);X.stroke()}}
 else if(type==='almond'){X.fillStyle='#c98a52';X.beginPath();X.moveTo(0,-28);X.bezierCurveTo(22,-14,20,18,0,26);X.bezierCurveTo(-20,18,-22,-14,0,-28);X.fill();X.stroke();X.lineWidth=2;X.beginPath();X.moveTo(-4,-14);X.lineTo(-6,10);X.moveTo(5,-10);X.lineTo(4,12);X.stroke()}
 else if(type==='hazelnut'){ell(0,4,22,22,'#a8642a',4);X.fillStyle='#e8c89a';X.beginPath();X.ellipse(0,-14,16,8,0,0,7);X.fill();X.stroke()}
 else{X.fillStyle='#8a4a22';X.beginPath();X.ellipse(0,0,14,28,0,0,7);X.fill();X.stroke();X.strokeStyle='rgba(20,10,5,.6)';X.lineWidth=2;X.beginPath();X.moveTo(0,-26);X.lineTo(0,26);X.stroke()}
 X.restore()}
// docSoil(t,{surf:700,groups:[{type,x,y,n,label,p}],dig:[x,y]}) ground CROSS-SECTION: leafy surface strip + soil layers, roots, pebbles; each group = a cluster of buried nuts in pockets that pop in by p (0..1) with a small label pill
function docSoil(t,o={}){const sy=o.surf||700;docBg('#ffcf8a','#ffe2b0','#ffe2b0');
 pblur(3,()=>{const tc=['#d9672a','#e8952e','#b84a22','#f0b23a'];for(let k=0;k<9;k++){X.fillStyle=tc[k%4];X.globalAlpha=.7;X.beginPath();X.arc(-60+k*150,sy-120-(k%3)*40,100,0,7);X.fill()}X.globalAlpha=1});
 const layers=[['#8a5a32',sy],['#74482a',sy+330],['#5e3a22',sy+700],['#4a2c1a',sy+1050]];layers.forEach(([c,y])=>{X.fillStyle=c;X.beginPath();X.moveTo(-1000,y);for(let x=-1000;x<=2200;x+=80)X.lineTo(x,y+Math.sin(x*.01+y)*14);X.lineTo(2200,3000);X.lineTo(-1000,3000);X.fill()});
 X.fillStyle='#c78a3a';X.fillRect(-1000,sy-30,3200,44);const lc=['#e0642a','#f0a02e','#b8401e','#ffc34a'];for(let k=0;k<40;k++){X.fillStyle=lc[k%4];X.save();X.translate(((k*97)%1300)-100,sy-26+(k%3)*6);X.rotate(k);X.beginPath();X.ellipse(0,0,14,6,0,0,7);X.fill();X.restore()}
 X.strokeStyle='rgba(40,20,8,.55)';X.lineWidth=7;for(let k=0;k<5;k++){X.beginPath();X.moveTo(100+k*230,sy);X.bezierCurveTo(80+k*230,sy+200,160+k*230,sy+300,120+k*230+Math.sin(k)*60,sy+520);X.stroke()}
 X.fillStyle='rgba(200,170,130,.35)';for(let k=0;k<50;k++){X.beginPath();X.arc((k*131)%1200-60,sy+80+(k*71)%1100,4+(k%4)*3,0,7);X.fill()}
 (o.groups||[]).forEach(g=>{const p=C(g.p||0);if(p<=0)return;for(let i=0;i<(g.n||5);i++){const q=C(p*(g.n||5)-i);if(q<=0)continue;const a=i*2.4,rr_=i?26+i*8:0,nx=g.x+Math.cos(a)*rr_*1.4,ny=g.y+Math.sin(a)*rr_*.8;
   X.fillStyle='rgba(30,15,5,.45)';X.beginPath();X.ellipse(nx,ny,34*q,28*q,0,0,7);X.fill();nutIcon(g.type,nx,ny,sp(q,14,.4)*.95)}
  if(g.label&&p>.6){docPill(g.label,g.x,g.y+118,30,(p-.6)*2.5,{bg:g.col||'#fff',col:g.tc||'#2a1508'})}});}

// ---- v7 (2026-12-03 octopus reel, pipeline/examples/octopus_doc/) ----
// docAquaLab(t,{inside:fn(t),x0,x1,y0,y1,sign}) dark aquarium research room: tiled wall, pipes, gauges, a huge lit tank window (inside = draw
// the tank life in world coords, clipped), rock den, kelp, bubbles, keeper walkway with a rail. Keepers stand on the walkway (feet y≈1780).
function docAquaLab(t,o={}){docBg('#04121f','#082a40','#0d3d57');const x0=o.x0??60,x1=o.x1??1020,y0=o.y0??430,y1=o.y1??1330;
 X.save();for(let x=-600;x<1700;x+=120)for(let y=-200;y<1500;y+=120)rr(x,y,112,112,6,'rgba(30,110,150,.18)',0);
 rr(-600,330,2400,24,12,'#5d7380',5);rr(-600,378,2400,14,7,'#46606e',4);for(const px of [-200,1240]){rr(px,330,26,1100,12,'#5d7380',5)}
 for(const [gx,gy] of [[-120,520],[1180,560]]){circ(gx,gy,40,'#e8eef2',6);X.strokeStyle='#d33';X.lineWidth=5;X.beginPath();X.moveTo(gx,gy);X.lineTo(gx+Math.cos(t*.8)*26,gy+Math.sin(t*.8)*26);X.stroke()}
 X.beginPath();X.roundRect(x0,y0,x1-x0,y1-y0,34);X.save();X.clip();
 const g=X.createLinearGradient(0,y0,0,y1);g.addColorStop(0,'#2a9cc4');g.addColorStop(1,'#07304a');X.fillStyle=g;X.fillRect(x0,y0,x1-x0,y1-y0);
 X.globalCompositeOperation='lighter';for(let i=0;i<6;i++){const rx=x0+40+i*170+Math.sin(t*.5+i)*30;const gg=X.createLinearGradient(0,y0,0,y1);gg.addColorStop(0,'rgba(170,240,255,.2)');gg.addColorStop(1,'rgba(170,240,255,0)');X.fillStyle=gg;X.beginPath();X.moveTo(rx,y0);X.lineTo(rx+60,y0);X.lineTo(rx+200,y1);X.lineTo(rx+80,y1);X.fill()}X.globalCompositeOperation='source-over';
 for(let i=0;i<9;i++){const kx=x0+30+i*115,h=220+(i*71)%200;X.strokeStyle=i%2?'#1f6b4a':'#2b8a58';X.lineWidth=14;X.lineCap='round';X.beginPath();X.moveTo(kx,y1);for(let j=1;j<=6;j++)X.lineTo(kx+Math.sin(t*1.2+i+j*.6)*12*j/3,y1-h*j/6);X.stroke()}
 for(const [rx,ry,r] of [[x0+120,y1-10,150],[x1-150,y1,170],[540,y1+40,200]]){ell(rx,ry,r,r*.6,'#24414f',6);ell(rx-r*.25,ry-r*.3,r*.45,r*.15,'rgba(150,210,235,.18)',0)}
 for(let i=0;i<10;i++){const by=y1-((t*80+i*97)%(y1-y0));circ(x0+90+(i*89)%(x1-x0-160)+Math.sin(t*2+i)*8,by,5+(i%3)*3,'rgba(220,250,255,.5)',2)}
 if(o.inside)o.inside(t);
 X.restore();rr(x0,y0,x1-x0,y1-y0,34,null,16);X.fillStyle='rgba(255,255,255,.12)';X.fillRect(x0+40,y0+40,16,y1-y0-80);
 X.fillStyle='#091722';X.fillRect(-600,y1+12,2400,900);rr(-600,y1+12,2400,20,8,'#6f8796',5);for(let x=-560;x<1700;x+=180)rr(x,y1+32,10,90,4,'#4a5d68',0);rr(-600,y1+118,2400,14,6,'#6f8796',4);
 if(o.sign!==0){rr(x0+30,y0-80,330,62,14,'#0f3346',5);X.font="800 28px Inter,'Noto Color Emoji'";X.fillStyle='#bfe9ff';X.textAlign='center';X.textBaseline='middle';X.fillText('🐙 RESEARCH TANK 3',x0+195,y0-48)}
 X.restore()}
// octopus(x,y,s,{t,col,look:[x,y],bar:0..1 (dark eye bar = annoyed),happy,reach:-1..1 (arms toward left/right),jet:0..1,jetTo:[dx,dy] local,blink})
function octopus(x,y,s=1,o={}){const t=o.t||0,col=o.col||'#e0604f',dk='#9e3236',bar=C(o.bar||0),re=o.reach||0;X.save();X.translate(x,y);X.scale(s,s);X.lineCap='round';X.lineJoin='round';
 const arms=[];for(let i=0;i<8;i++){const a0=Math.PI-(i+.5)/8*Math.PI;const pts=[[-63+i*18,-10]];let a=a0,px=pts[0][0],py=pts[0][1];
  for(let j=1;j<=11;j++){a+=Math.sin(t*1.8+i*1.3+j*.5)*.08+(j>7?(i<4?-.22:.22):0)+re*.05*(i<4?(re<0?-1:1):(re>0?-1:1))*(j<6?1:0);const L=24*(1+Math.abs(re)*.25*((re<0)==(i<4)?1:0));px+=Math.cos(a)*L;py+=Math.sin(a)*L*.85;pts.push([px,py])}arms.push(pts)}
 for(const pass of [0,1])for(const pts of arms){for(let j=1;j<pts.length;j++){const w=30*(1-j/pts.length)+5;X.strokeStyle=pass?col:O;X.lineWidth=pass?w:w+12;X.beginPath();X.moveTo(pts[j-1][0],pts[j-1][1]);X.lineTo(pts[j][0],pts[j][1]);X.stroke()}}
 for(const pts of arms)for(let j=3;j<pts.length-1;j+=2)circ(pts[j][0],pts[j][1]+6,6*(1-j/12)+2,'#ffd0c4',0);
 const wob=Math.sin(t*1.6)*6;X.save();X.translate(0,-70);X.rotate(Math.sin(t*1.1)*.05);
 ell(0,-70+wob*.3,118,150+wob,col,8);ell(-40,-130,34,22,'rgba(255,220,210,.35)',0,-.5);for(let k=0;k<7;k++)circ(-60+k*22,-30+(k%2)*24,6,dk,0);
 const lk=o.look||[0,0],bl=o.blink&&((t*.7)%3<.12);for(const ex of [-46,46]){circ(ex,40,30,'#fff6e8',7);if(bl)path(()=>{X.moveTo(ex-22,40);X.lineTo(ex+22,40)},null,6);else{rr(ex-16+lk[0]*9,34+lk[1]*7,32,13,6,'#111',0)}
  if(bar>0){X.globalAlpha=bar;rr(ex-38,4,76,22,10,'#3a0f14',0);X.globalAlpha=1}}
 if(o.happy)path(()=>X.arc(0,92,20,.25,Math.PI-.25),null,7);
 // funnel (siphon) on the right side
 ell(104,78,26,18,dk,6,-.4);X.restore();
 if(o.jet>0){const p=C(o.jet),to=o.jetTo||[700,-200],fx0=104,fy0=8;X.save();for(let k=0;k<26;k++){const q=k/25*p;const bx=fx0+to[0]*q,by=fy0+to[1]*q-Math.sin(q*Math.PI)*90;circ(bx+Math.sin(t*20+k)*4,by,14+9*Math.sin(q*Math.PI),'rgba(200,240,255,.8)',0)}
  if(p>.95)for(let k=0;k<10;k++){const a=k/10*7+t*3;circ(fx0+to[0]+Math.cos(a)*(30+(k%3)*18),fy0+to[1]+Math.sin(a)*(30+(k%3)*18),7,'rgba(220,250,255,.85)',0)}X.restore()}
 X.restore()}
// keeperStick3(x,y,s) a bristly scrub stick (hold in holdR); keeperFish3(x,y,s) a herring held by the tail
function keeperStick3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);rr(-6,-10,12,200,6,'#8a5a34',5);X.translate(0,190);rr(-30,0,60,26,6,'#5a3a22',5);X.strokeStyle='#2a2a2a';X.lineWidth=4;for(let k=-5;k<=5;k++){X.beginPath();X.moveTo(k*5,26);X.lineTo(k*6,58);X.stroke()}X.restore()}
function keeperFish3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate((o.rot||0)+Math.sin((o.t||0)*6)*.15);X.scale(s,s);path(()=>{X.moveTo(0,0);X.lineTo(-18,-20);X.lineTo(18,-20);X.closePath()},'#9fb4c4',5);ell(0,60,22,62,'#b9cbd8',6);circ(-6,100,5,'#111',0);X.restore()}

// ---- look4doc v8 (2026-12-04 10:00 parrot reel): docJungle() rainforest at dawn (canopy layers, god rays, swaying vines, mist, big foreground leaves, a perch branch), docSound() sound-wave arcs ----
// docJungle(t,{branchY,dawn}) : world set; the perch branch runs from x -200 to 1300 at about y=branchY (default 1250), draw birds after it with feet at ~branchY-6
function docJungle(t,o={}){const by=o.branchY||1250;docBg('#1d3b2a','#3f6b3a','#b7a24a');
 X.save();X.setTransform(1,0,0,1,0,0);const sg=X.createRadialGradient(700,520,0,700,520,900);sg.addColorStop(0,'rgba(255,220,140,.55)');sg.addColorStop(1,'rgba(255,220,140,0)');X.fillStyle=sg;X.fillRect(0,0,1080,1920);X.restore();
 // distant canopy layers
 docRidge(820,'#4f7a45',{amp:140,seed:3,step:90});docRidge(980,'#3b6436',{amp:160,seed:7,step:110});
 // god rays
 X.save();X.globalCompositeOperation='screen';for(let k=0;k<5;k++){const x0=500+k*120+Math.sin(t*.3+k)*20;const g=X.createLinearGradient(x0,0,x0-300,1700);g.addColorStop(0,'rgba(255,230,160,.22)');g.addColorStop(1,'rgba(255,230,160,0)');X.fillStyle=g;X.beginPath();X.moveTo(x0-30,-200);X.lineTo(x0+30,-200);X.lineTo(x0-260,1800);X.lineTo(x0-420,1800);X.closePath();X.fill()}X.restore();
 // trunks
 for(const[tx,w,c]of[[-120,90,'#2a3d24'],[230,60,'#33492b'],[880,110,'#2a3d24'],[1180,70,'#33492b']]){X.fillStyle=c;X.fillRect(tx-w/2,-400,w,2600);X.fillStyle='rgba(255,255,255,.05)';X.fillRect(tx-w/2+8,-400,8,2600)}
 docRidge(1120,'#2d4f2a',{amp:90,seed:11,step:70});
 // mist band
 X.save();for(let k=0;k<3;k++){const my=1050+k*90;const g=X.createLinearGradient(0,my-60,0,my+60);g.addColorStop(0,'rgba(230,240,220,0)');g.addColorStop(.5,`rgba(230,240,220,${.16-k*.03})`);g.addColorStop(1,'rgba(230,240,220,0)');X.fillStyle=g;X.fillRect(-1600,my-60,4800,120)}X.restore();
 // hanging vines
 for(let k=0;k<9;k++){const vx=-100+k*160+rnd(k)*60,len=500+rnd(k+4)*600,sw=Math.sin(t*1.1+k)*18;X.strokeStyle=k%2?'#1f3a1c':'#2b4a25';X.lineWidth=7;X.beginPath();X.moveTo(vx,-300);X.quadraticCurveTo(vx+sw,-300+len*.5,vx+sw*1.6,-300+len);X.stroke();
  for(let j=0;j<6;j++){const ly=-300+len*(j+1)/7,lx=vx+sw*1.6*(j+1)/7;X.fillStyle='#3d6b32';X.beginPath();X.ellipse(lx+(j%2?14:-14),ly,16,8,j%2?.6:-.6,0,7);X.fill()}}
 // the perch branch
 path(()=>{X.moveTo(-300,by+30);X.bezierCurveTo(200,by-20,700,by+40,1400,by-10);X.lineTo(1400,by+40);X.bezierCurveTo(700,by+90,200,by+30,-300,by+80);X.closePath()},'#5a3d24',6);
 X.strokeStyle='rgba(255,255,255,.12)';X.lineWidth=5;X.beginPath();X.moveTo(-300,by+40);X.bezierCurveTo(200,by-6,700,by+52,1400,by);X.stroke();
 for(const[mx,my]of[[60,by+10],[480,by+22],[980,by+8]]){X.fillStyle='#4f8a3a';X.beginPath();X.ellipse(mx,my,40,14,0,0,7);X.fill()}
 // motes
 X.fillStyle='rgba(255,240,190,.6)';for(let k=0;k<30;k++){const d=rnd(k*7),xx=-100+rnd(k*3)*1300+Math.sin(t*.5+k)*30,yy=300+((rnd(k*5)*1300-t*25*d)%1300+1300)%1300;X.beginPath();X.arc(xx,yy,2+d*3,0,7);X.fill()}
 // big foreground leaves (edges)
 for(const[lx,ly,r,rot]of[[-40,1500,260,.5],[1120,1420,240,-.6],[-60,500,200,-.4],[1140,640,220,.7]]){X.save();X.translate(lx,ly);X.rotate(rot+Math.sin(t*.9+lx)*.04);X.fillStyle='#16301a';X.beginPath();X.ellipse(0,0,r*.45,r,0,0,7);X.fill();X.strokeStyle='#244a27';X.lineWidth=6;X.beginPath();X.moveTo(0,-r);X.lineTo(0,r);X.stroke();X.restore()}}
// docSound(x,y,p,{n,col,dir}) : expanding sound-wave arcs from a beak at (x,y), dir 1 = right, -1 = left
function docSound(x,y,p=1,o={}){if(p<=0)return;const n=o.n||3,dir=o.dir||1;X.save();X.strokeStyle=o.col||'#fff';X.lineCap='round';for(let i=0;i<n;i++){const ph=((o.t||0)*1.6+i/n)%1,r=30+ph*90;X.globalAlpha=C(p)*(1-ph);X.lineWidth=8;X.beginPath();X.arc(x,y,r,dir>0?-.7:Math.PI-.7,dir>0?.7:Math.PI+.7);X.stroke()}X.restore();}

// ===== look4doc v9 (2026-12-05 10:00 FUN FACT, example pipeline/examples/jay_doc/) =====
// scrubJay(x,y,s,{t,flip,hop,flap,peck,look,carry:'nut'|0,fly,mood:'happy'|'proud'|0,blink}): western scrub-jay hero (blue head/wings/long tail, grey-brown back, white throat + blue necklace); x,y = feet
function scrubJay(x,y,s=1,o={}){const t=o.t||0,OUT='#151515',B='#3d6fd6',BD='#2a4fa8',BK='#9c8f86',W='#f4f6f8',G='#c9ccd1';
 const hop=o.hop?Math.abs(Math.sin(o.hop*7))*40:0,fl=o.flip?-1:1;X.save();X.translate(x,y-hop);X.scale(s*fl,s);X.lineJoin='round';X.lineCap='round';
 if(!o.fly){line([[-12,0],[-8,-36]],6,'#2b2b2b');line([[14,0],[10,-36]],6,'#2b2b2b');line([[-26,0],[-2,0]],5,'#2b2b2b');line([[2,0],[28,0]],5,'#2b2b2b')}
 const pk=o.peck?Math.max(0,Math.sin(o.peck*12))*.55:0;X.save();X.rotate(pk*.45);
 // long tail
 const tw=Math.sin(t*3)*.05;X.save();X.translate(-40,-70);X.rotate(.28+tw);path(()=>{X.moveTo(0,-14);X.lineTo(-150,-4);X.quadraticCurveTo(-162,10,-150,24);X.lineTo(0,16);X.closePath()},B,6);line([[-20,4],[-140,10]],3,BD);X.restore();
 // body + belly + back patch
 ell(0,-84,64,56,G,7);X.save();X.beginPath();X.ellipse(0,-84,64,56,0,0,7);X.clip();ell(-18,-112,46,26,BK,0);ell(18,-60,46,34,'#e2e4e8',0);X.restore();X.lineWidth=7;X.strokeStyle=OUT;X.beginPath();X.ellipse(0,-84,64,56,0,0,7);X.stroke();
 // wing
 const fw=o.flap!=null?Math.sin(o.flap*30)*.9:(o.fly?Math.sin(t*22)*.9:0);X.save();X.translate(-10,-96);X.rotate(-.2-fw);ell(-8,14,46,24,B,6,-.25);line([[-40,20],[10,18]],3,BD);X.restore();
 // head
 const hx=18,hy=-150;circ(hx,hy,44,B,7);
 X.save();X.beginPath();X.arc(hx,hy,44,0,7);X.clip();X.fillStyle=W;X.beginPath();X.ellipse(hx+24,hy+34,26,22,0,0,7);X.fill();X.fillStyle='#2a3550';X.beginPath();X.ellipse(hx+6,hy-6,30,12,-.15,0,7);X.fill();X.restore();
 X.lineWidth=7;X.strokeStyle=OUT;X.beginPath();X.arc(hx,hy,44,0,7);X.stroke();
 line([[hx+12,hy+50],[hx+44,hy+30]],8,B);// blue necklace
 // eyebrow stripe
 line([[hx-14,hy-26],[hx+30,hy-30]],5,W);
 // beak (+ nut)
 path(()=>{X.moveTo(hx+38,hy-6);X.lineTo(hx+78,hy+4);X.lineTo(hx+38,hy+14);X.closePath()},'#1d1d1d',4);
 if(o.carry){X.save();X.translate(hx+80,hy+8);X.rotate(.3);ell(0,0,16,12,'#c99a5a',4);line([[-8,-2],[8,2]],2,'#8a6233');X.restore()}
 // eyes
 const lk=o.look||[0,0],bl=o.blink||(Math.sin(t*1.3+x)>.985?1:0);for(const ex of[hx-4,hx+24]){X.fillStyle='#fff';X.beginPath();X.arc(ex,hy-8,14,0,7);X.fill();X.strokeStyle=OUT;X.lineWidth=4;X.stroke();
  if(bl||o.mood=='happy'){X.lineWidth=5;X.beginPath();X.arc(ex,hy-4,9,Math.PI*1.1,Math.PI*1.9);X.stroke()}else{X.fillStyle=OUT;X.beginPath();X.arc(ex+lk[0]*6,hy-8+lk[1]*6,6.5,0,7);X.fill();X.fillStyle='#fff';X.beginPath();X.arc(ex+lk[0]*6+2,hy-10+lk[1]*6,2,0,7);X.fill()}}
 if(o.mood=='proud'){line([[hx-18,hy-30],[hx+6,hy-38]],6,OUT);line([[hx+14,hy-38],[hx+38,hy-30]],6,OUT)}
 if(o.mood=='happy'){X.fillStyle='rgba(255,120,140,.45)';X.beginPath();X.ellipse(hx+34,hy+16,10,6,0,0,7);X.fill()}
 X.restore();X.restore();}
// docAviary(t,{night:0..1,bowlA:0..1 food,bowlB,cacheA:n,cacheB:n,signs:1,sun}): research aviary with two rooms side by side: ROOM A (x 140..520, breakfast) and ROOM B (x 560..940, no breakfast); floor y 1430, perches at y 1180, sand trays at y 1410
const AV={ax:330,bx:750,floor:1430,perch:1180,tray:1405};
function docAviary(t,o={}){const n=C(o.night||0);
 // lab wall behind
 const g=X.createLinearGradient(0,-400,0,1900);g.addColorStop(0,hexmix('#dfe8ee','#0f1a2e',n));g.addColorStop(1,hexmix('#b9c9d3','#08101e',n));X.fillStyle=g;X.fillRect(-2000,-2000,5000,5000);
 X.fillStyle=hexmix('#c7d3db','#132036',n);for(let k=-10;k<20;k++)X.fillRect(k*160,-2000,6,5000);
 // window high on the wall: day sky or moon
 rr(380,330,320,190,18,hexmix('#ffffff','#1b2a44',n),8);X.save();X.beginPath();X.rect(392,342,296,166);X.clip();const sg=X.createLinearGradient(0,342,0,508);sg.addColorStop(0,hexmix('#9fcdf0','#0b1530',n));sg.addColorStop(1,hexmix('#fde6b8','#1a2850',n));X.fillStyle=sg;X.fillRect(392,342,296,166);
 if(n>.4){X.globalAlpha=(n-.4)/.6;circ(600,400,30,'#f6f1d8',0);for(let k=0;k<12;k++){X.fillStyle='#fff';X.fillRect(400+rnd(k)*280,350+rnd(k+9)*140,3,3)}X.globalAlpha=1}else{X.globalAlpha=1-n*2;circ(470,440,34,'#ffd36a',0);X.globalAlpha=1}
 X.restore();line([[540,330],[540,520]],8,'#151515');
 // the two rooms
 for(const [cx,lab,food,cache,warm] of[[AV.ax,'A',o.bowlA??1,o.cacheA||0,1],[AV.bx,'B',o.bowlB??0,o.cacheB||0,0]]){const x0=cx-190,x1=cx+190,y0=620,y1=AV.floor+20;
  X.save();X.beginPath();X.rect(x0,y0,x1-x0,y1-y0);X.clip();
  const rg=X.createLinearGradient(0,y0,0,y1);rg.addColorStop(0,hexmix(warm?'#fff1cf':'#e3e9ef',warm?'#2a3550':'#1a2338',n));rg.addColorStop(1,hexmix(warm?'#f3d39b':'#c9d2dc',warm?'#1d2740':'#121a2c',n));X.fillStyle=rg;X.fillRect(x0,y0,x1-x0,y1-y0);
  if(warm&&n<.6){X.globalAlpha=(1-n)*.35;X.fillStyle='#fff6d0';X.beginPath();X.moveTo(x0+40,y0);X.lineTo(x0+150,y0);X.lineTo(x1,y1);X.lineTo(x1-120,y1);X.fill();X.globalAlpha=1}
  // perch + little tree branch
  line([[x0+30,AV.perch],[x1-30,AV.perch]],14,'#7a5233');line([[x0+30,AV.perch],[x0+30,y1]],10,'#6a4628');line([[x1-30,AV.perch],[x1-30,y1]],10,'#6a4628');
  X.strokeStyle='#5a3e26';X.lineWidth=9;X.beginPath();X.moveTo(x1-40,900);X.quadraticCurveTo(cx,880,x0+60,940);X.stroke();X.fillStyle=hexmix('#5fa65a','#24402a',n);for(let k=0;k<6;k++){X.beginPath();X.ellipse(x0+80+k*48,905+Math.sin(k*2)*14,20,11,k,0,7);X.fill()}
  // floor
  X.fillStyle=hexmix('#d8c29a','#3a3324',n);X.fillRect(x0,AV.floor,x1-x0,40);
  // food bowl
  rr(cx-120,AV.floor-34,90,34,14,'#e9edf2',5);if(food>0){for(let k=0;k<Math.round(9*food);k++)ell(cx-110+k*8+rnd(k)*10,AV.floor-36-rnd(k+2)*10,9,6,'#c99a5a',2)}
  // sand tray (cache)
  rr(cx+10,AV.floor-28,140,28,6,'#c9b07a',5);for(let k=0;k<cache;k++){const px=cx+26+(k%6)*21,py=AV.floor-20-Math.floor(k/6)*9;ell(px,py,8,5,'#8a6233',2)}
  X.restore();
  // mesh front
  X.save();X.globalAlpha=.22;X.strokeStyle=hexmix('#ffffff','#8fa6c8',n);X.lineWidth=2;for(let k=x0;k<=x1;k+=26){X.beginPath();X.moveTo(k,y0);X.lineTo(k,y1);X.stroke()}for(let k=y0;k<=y1;k+=26){X.beginPath();X.moveTo(x0,k);X.lineTo(x1,k);X.stroke()}X.restore();
  X.lineWidth=12;X.strokeStyle='#2b3342';X.strokeRect(x0,y0,x1-x0,y1-y0);
  if(o.signs!==0){rr(cx-150,560,300,80,20,warm?'#ffb43a':'#5b6b82',6);txt('ROOM '+lab,cx,600,40,'#fff',0)}}
 // floor of the lab
 X.fillStyle=hexmix('#8a96a3','#0b1220',n);X.fillRect(-2000,AV.floor+30,5000,2000);X.fillStyle='rgba(0,0,0,.15)';X.fillRect(-2000,AV.floor+30,5000,24);
 if(n>.3){X.save();X.globalAlpha=(n-.3)*.5;X.fillStyle='#0a1430';X.fillRect(-2000,-2000,5000,5000);X.restore()}
 if(o.sun!==0&&n<.5)glow(470,440,300,'255,220,140',.25*(1-n*2));}

// ===== v10 (2026-12-06 sea-lion reel, pipeline/examples/sealion_doc/) =====
// seaLion(x,y,s,o): upright California sea lion sitting on a deck, (x,y) = where the belly meets the floor, faces right (flip:1 = left).
// o: t, nod (0..1 strength of a head bob), look [x,y] pupil, tilt (rad, whole body), happy (open mouth), bark (0..1 mouth + head up), wet (sheen)
function seaLion(x,y,s=1,o={}){const t=o.t||0,fl=o.flip?-1:1,B=o.col||'#7a5638',D='#4b331f',L='#a27a55',OUT='#151515';
 X.save();X.translate(x,y);X.scale(s*fl,s);X.globalAlpha=.25;ell(-10,6,190,22,'#000',0);X.globalAlpha=1;X.rotate(o.tilt||0);
 const br=Math.sin(t*2.2)*4; // breathing
 ell(-150,-8,80,20,D,6,.15);ell(-110,-4,70,18,D,6,-.1); // rear flippers
 ell(-30,-110-br*.3,105,135,B,7,-.28); // body
 X.save();X.globalAlpha=.35;ell(10,-120,45,95,L,0,-.25);X.restore(); // belly light
 ell(45,-235-br,62,95,B,7,-.18); // chest/neck
 // front flipper planted
 X.save();X.translate(60,-150);X.rotate(-.35+Math.sin(t*1.7)*.03);ell(25,70,24,88,D,6,-.25);X.restore();
 // head (bobs)
 const nod=(o.nod||0)*Math.sin(t*9)*.18,up=(o.bark||0)*-.35;X.save();X.translate(55,-318-br);X.rotate(nod+up);
 ell(20,-12,58,46,B,7);ell(72,4,38,25,L,6);circ(104,-2,8,OUT,0); // head, snout, nose
 if(o.happy||o.bark){X.fillStyle='#5a1e22';X.beginPath();X.ellipse(76,20,22,9+((o.bark||0)*8),0,0,Math.PI);X.fill();}
 else{X.strokeStyle=OUT;X.lineWidth=4;X.beginPath();X.moveTo(58,18);X.quadraticCurveTo(76,26,96,16);X.stroke();}
 const lk=o.look||[1,0];circ(32,-26,12,'#fff',4);circ(32+lk[0]*4,-26+lk[1]*4,7,OUT,0);circ(30+lk[0]*4,-29+lk[1]*4,2.5,'#fff',0);
 ell(-12,-44,7,10,D,4); // tiny ear
 X.strokeStyle='rgba(255,255,255,.75)';X.lineWidth=2.5;for(let k=-1;k<=1;k++){X.beginPath();X.moveTo(82,6+k*6);X.lineTo(128,k*12+4);X.stroke()}
 X.restore();
 if(o.wet){X.save();X.globalAlpha=.25+.1*Math.sin(t*3);ell(-60,-170,14,40,'#fff',0,-.3);ell(30,-280,10,26,'#fff',0,-.2);X.restore()}
 X.restore()}
// symbol card for memory/matching tests: sym 'circle'|'tri'|'star'|'square'|'moon'|'crab'; o: hi (glow 0..1), ok (green tick 0..1), rot
function symCard(x,y,s,sym,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 if(o.hi){X.save();X.globalAlpha=C(o.hi)*.8;X.shadowColor='#ffd23f';X.shadowBlur=50;rr(-75,-95,150,190,22,'#ffd23f',0);X.restore()}
 rr(-70,-90,140,180,20,'#fbf7ee',6);X.fillStyle='#151515';X.strokeStyle='#151515';X.lineWidth=7;
 const c={circle:'#2f7de1',tri:'#e8483b',star:'#f2b51c',square:'#2bb673',moon:'#7b5cd6',crab:'#ff6b3d'}[sym]||'#333';X.fillStyle=c;X.beginPath();
 if(sym==='circle')X.arc(0,0,44,0,7);else if(sym==='tri'){X.moveTo(0,-48);X.lineTo(46,36);X.lineTo(-46,36);X.closePath()}
 else if(sym==='square')X.rect(-40,-40,80,80);else if(sym==='moon'){X.arc(0,0,46,.6,5.7);X.arc(18,-4,36,5.2,1.1,true);X.closePath()}
 else{for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,r=i%2?22:50;X.lineTo(Math.cos(a)*r,Math.sin(a)*r)}X.closePath()}
 X.fill();X.stroke();
 if(o.ok>0){const k=sp(C(o.ok)*1.6,12,.45);X.save();X.translate(52,-70);X.scale(k,k);circ(0,0,30,'#2bb673',5);X.strokeStyle='#fff';X.lineWidth=9;X.lineCap='round';X.beginPath();X.moveTo(-13,1);X.lineTo(-3,12);X.lineTo(15,-11);X.stroke();X.restore()}
 X.restore()}
// testBoard: wooden research stand with a sample card on top and two choice cards below. o: sample, choices:[a,b], pick (index or -1), ok (0..1), hi
function testBoard(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.25;ell(0,8,240,24,'#000',0);X.globalAlpha=1;
 rr(-16,-520,32,520,8,'#6b4426',6);rr(-250,-560,500,30,10,'#8a5a32',6);rr(-250,-330,500,26,10,'#8a5a32',6);
 symCard(0,-680,.9,o.sample||'circle',{});const ch=o.choices||['tri','circle'];
 ch.forEach((c,i)=>symCard(i?140:-140,-430,.9,c,{hi:o.pick===i?(o.hi??1):0,ok:o.pick===i?(o.ok||0):0}));
 X.restore()}
// docPool(t,o): outdoor marine-lab pool deck at sunset (sky, low sun, ocean horizon with shimmer, cliff, gulls, fence, MARINE LAB sign, pool with ripples, wet deck).
// Deck/floor line y≈1380 (sea lion + board stand there); pool front-left x -300..420, y 1440..1760. o: dusk 0..1 (deeper purple), sign text
function docPool(t,o={}){const d=C(o.dusk||0);X.save();
 const g=X.createLinearGradient(0,-400,0,960);g.addColorStop(0,hexmix('#5a4fa8','#2a2160',d));g.addColorStop(.6,hexmix('#ff8f6b','#c4527a',d));g.addColorStop(1,hexmix('#ffd08a','#ff9a6b',d));X.fillStyle=g;X.fillRect(-1600,-1600,4300,2560);
 X.save();X.globalCompositeOperation='lighter';const sg=X.createRadialGradient(700,860,10,700,860,420);sg.addColorStop(0,'rgba(255,230,160,.9)');sg.addColorStop(.25,'rgba(255,190,120,.45)');sg.addColorStop(1,'rgba(255,150,100,0)');X.fillStyle=sg;X.fillRect(200,400,1000,900);X.restore();
 circ(700,880,70,'#fff1c4',0);
 for(let i=0;i<5;i++){const cx=-300+i*420+Math.sin(t*.1+i)*30+(t*12)%200,cy=300+(i%3)*90;X.fillStyle='rgba(255,220,200,.35)';X.beginPath();X.ellipse(cx,cy,170,26,0,0,7);X.ellipse(cx+80,cy-18,110,24,0,0,7);X.fill()}
 // cliff left
 X.fillStyle=hexmix('#6b4a6e','#3a2647',d);X.beginPath();X.moveTo(-1600,960);X.lineTo(-200,960);X.lineTo(-60,780);X.lineTo(80,830);X.lineTo(160,960);X.lineTo(-1600,960);X.fill();
 // ocean
 const og=X.createLinearGradient(0,940,0,1400);og.addColorStop(0,hexmix('#e88a7a','#a34d73',d));og.addColorStop(1,hexmix('#3a5f9a','#24325f',d));X.fillStyle=og;X.fillRect(-1600,950,4300,500);
 X.fillStyle='rgba(255,230,170,.55)';for(let k=0;k<26;k++){const yy=980+k*14,w=180-k*5;X.fillRect(700-w/2+Math.sin(t*2+k)*14,yy,w,4)}
 X.strokeStyle='rgba(255,255,255,.25)';X.lineWidth=3;for(let k=0;k<5;k++){X.beginPath();for(let x=-1600;x<2700;x+=60){const yy=1040+k*70+Math.sin(x*.01+t*1.5+k)*6;x==-1600?X.moveTo(x,yy):X.lineTo(x,yy)}X.stroke()}
 // gulls
 for(let i=0;i<3;i++){const gx=((t*70+i*380)%1800)-400,gy=520+i*70+Math.sin(t*2+i)*20,f=Math.sin(t*8+i)*14;X.strokeStyle='#2a1d3a';X.lineWidth=5;X.lineCap='round';X.beginPath();X.moveTo(gx-28,gy-f);X.quadraticCurveTo(gx-12,gy-10,gx,gy);X.quadraticCurveTo(gx+12,gy-10,gx+28,gy-f);X.stroke()}
 // fence along the deck edge
 X.fillStyle=hexmix('#e9e2da','#9f93a8',d);X.fillRect(-1600,1200,4300,14);X.fillRect(-1600,1290,4300,10);for(let k=-20;k<40;k++)X.fillRect(k*70,1200,10,180);
 // sign
 rr(820,1050,230,90,14,'#1f4e79',6);X.font="900 34px Inter";X.fillStyle='#fff';X.textAlign='center';X.textBaseline='middle';X.fillText(o.sign||'MARINE LAB',935,1096);X.fillStyle='#6b6b6b';X.fillRect(925,1140,20,240);
 // deck
 const dg=X.createLinearGradient(0,1380,0,2000);dg.addColorStop(0,hexmix('#d9cfc6','#8e7f8f',d));dg.addColorStop(1,hexmix('#b8aaa0','#5f5264',d));X.fillStyle=dg;X.fillRect(-1600,1380,4300,900);
 X.strokeStyle='rgba(0,0,0,.08)';X.lineWidth=3;for(let k=-20;k<40;k++){X.beginPath();X.moveTo(540+(k*90-540)*.6,1380);X.lineTo(540+(k*90-540)*1.6,2000);X.stroke()}
 // pool
 X.save();X.beginPath();X.roundRect(-400,1470,820,330,30);X.clip();const pg=X.createLinearGradient(0,1470,0,1800);pg.addColorStop(0,'#3fb6c9');pg.addColorStop(1,'#16708a');X.fillStyle=pg;X.fillRect(-400,1470,820,330);
 X.strokeStyle='rgba(255,255,255,.45)';X.lineWidth=4;for(let k=0;k<7;k++){X.beginPath();for(let x=-400;x<430;x+=30){const yy=1500+k*45+Math.sin(x*.03+t*3+k*1.7)*7;x==-400?X.moveTo(x,yy):X.lineTo(x,yy)}X.stroke()}
 for(let k=0;k<3;k++){const ph=(t*.7+k/3)%1;X.strokeStyle=`rgba(255,255,255,${.5*(1-ph)})`;X.beginPath();X.ellipse(260,1600,40+ph*160,12+ph*48,0,0,7);X.stroke()}
 X.restore();rr(-400,1470,820,330,30,null,10);X.strokeStyle='#e9e2da';X.lineWidth=14;X.beginPath();X.roundRect(-408,1462,836,346,34);X.stroke();
 // bucket of fish on the deck
 X.save();X.translate(860,1470);rr(-50,-90,100,90,14,'#4a90c8',6);X.fillStyle='#c8d6e0';for(let k=0;k<3;k++){X.beginPath();X.ellipse(-24+k*24,-96,10,26,-.4+k*.4,0,7);X.fill()}X.restore();
 X.restore()}

// look4doc v11 (2026-12-07 collie reel): docToyRoom(t,{spot,count}) cinematic dark study room with a MOUNTAIN of plush toys (procedural, ~150, each with eyes), shelves of toy bins, a warm spotlight cone on the floor (spot = x), drifting dust; plushToy(x,y,s,i) one toy of 6 kinds (bear, duck, ball, moose, octo, bone) from an index.
function plushToy(x,y,s,i,o={}){const k=Math.floor(rnd(i*3.1)*6),c=['#e8483b','#ffd23f','#4a8fe0','#2bb673','#ff7aa8','#9b6bd6','#ff9a3c','#7fd0d8'][Math.floor(rnd(i*7.7)*8)],OUT='#151515';
 X.save();X.translate(x,y);X.scale(s,s);X.rotate((rnd(i*5.3)-.5)*.8);
 if(k===0){circ(-28,-58,16,c,5);circ(28,-58,16,c,5);ell(0,-30,42,38,c,6);ell(0,10,46,40,c,6)}
 else if(k===1){ell(0,0,50,36,c,6);circ(30,-34,24,c,6);path(()=>{X.moveTo(50,-34);X.lineTo(74,-28);X.lineTo(52,-22);X.closePath()},'#ff9a3c',4)}
 else if(k===2){circ(0,0,40,c,6);path(()=>{X.moveTo(-40,0);X.quadraticCurveTo(0,20,40,0)},null,5,'#fff')}
 else if(k===3){ell(0,0,46,34,c,6);circ(36,-30,22,c,6);path(()=>{X.moveTo(26,-50);X.lineTo(10,-80);X.moveTo(18,-66);X.lineTo(0,-70);X.moveTo(46,-50);X.lineTo(60,-82);X.moveTo(54,-66);X.lineTo(72,-72)},null,7,'#8a5a32')}
 else if(k===4){circ(0,-14,36,c,6);for(let l=0;l<4;l++){path(()=>{X.moveTo(-24+l*16,10);X.quadraticCurveTo(-30+l*20,40,-20+l*16,52)},null,9,c)}}
 else{rr(-46,-12,92,24,12,'#f4ead8',5);circ(-46,-10,13,'#f4ead8',5);circ(-46,10,13,'#f4ead8',5);circ(46,-10,13,'#f4ead8',5);circ(46,10,13,'#f4ead8',5)}
 if(k<5){const ex=k===1||k===3?30:0,ey=k===1||k===3?-36:(k===4?-20:-30);circ(ex-10,ey,5,OUT,0);circ(ex+10,ey,5,OUT,0)}
 X.restore()}
function docToyRoom(t,o={}){docBg('#120d1e','#2a1b33','#3d2633');
 // back wall shelves with toy bins (blurred = depth)
 pblur(3,()=>{for(let r=0;r<3;r++){rr(40,560+r*230,1000,22,6,'#5a3a2a',0);for(let b=0;b<6;b++){const bx=70+b*165;rr(bx,470+r*230,130,90,10,['#3a5a8a','#8a3a4a','#3a7a5a','#8a6a2a'][(b+r)%4],0);for(let q=0;q<3;q++)circ(bx+30+q*36,468+r*230,16,['#e8483b','#ffd23f','#4a8fe0','#ff7aa8'][(b+q+r)%4],0)}}});
 // window with night sky + moon (left)
 rr(-40,300,170,240,10,'#0d1430',6);circ(60,360,22,'#fdf3c8',0);
 // floor
 const g=X.createLinearGradient(0,1300,0,1920);g.addColorStop(0,'#4a3028');g.addColorStop(1,'#24161a');X.fillStyle=g;X.fillRect(-500,1300,2100,900);
 // spotlight cone
 const sx=o.spot??540;X.save();X.globalCompositeOperation='lighter';const sg=X.createRadialGradient(sx,1560,20,sx,1560,420);sg.addColorStop(0,'rgba(255,214,140,.32)');sg.addColorStop(1,'rgba(255,214,140,0)');X.fillStyle=sg;X.beginPath();X.ellipse(sx,1560,440,130,0,0,7);X.fill();
 const cg=X.createLinearGradient(sx,0,sx,1560);cg.addColorStop(0,'rgba(255,220,150,.0)');cg.addColorStop(1,'rgba(255,220,150,.14)');X.fillStyle=cg;X.beginPath();X.moveTo(sx-60,-200);X.lineTo(sx+60,-200);X.lineTo(sx+400,1560);X.lineTo(sx-400,1560);X.closePath();X.fill();X.restore();
 // toy mountain (back to front)
 const n=o.n||150;for(let i=0;i<n;i++){const a=rnd(i*1.7),row=rnd(i*2.9);const px=-80+a*1240,h=Math.max(0,1-Math.pow(Math.abs(a-.62)*2.1,1.6));const py=1380-h*row*560+row*60;plushToy(px,py,.75+rnd(i*4.4)*.5,i)}
 // dust motes
 for(let k=0;k<26;k++){const q=(t*.04+rnd(k))%1;X.save();X.globalAlpha=.35*Math.sin(q*Math.PI);circ(sx-300+rnd(k+3)*600,1500-q*1100,3,'#ffe6b0',0);X.restore()}}

// ---- v12 (2026-12-08 chickadee reel, pipeline/examples/chickadee_doc/) ----
// cacheTrunk(x,y,s,{t,n:9,seeds:[i..],drop:0..1,cover:0..1,reveal:0..1,pick:[i..],q}) a birch trunk with a 3x3 grid of bark holes = the VIEWER memory test.
// drop = seeds fall into the `seeds` holes one by one; cover = snow plugs every hole (all look the same); reveal = the right holes pop open with a ✓; q = '?' badges on every hole.
function cacheTrunk(x,y,s=1,o={}){const t=o.t||0,seeds=o.seeds||[1,5,6];X.save();X.translate(x,y);X.scale(s,s);
 const g=X.createLinearGradient(-300,0,300,0);g.addColorStop(0,'#cfc9bd');g.addColorStop(.5,'#f4f1ea');g.addColorStop(1,'#bdb6a8');X.fillStyle=g;X.strokeStyle='#151515';X.lineWidth=8;X.beginPath();X.roundRect(-300,-560,600,1120,40);X.fill();X.stroke();
 X.fillStyle='#2a2a2a';for(let k=0;k<14;k++){const yy=-520+rnd(k)*1040,xx=-270+rnd(k+9)*480;X.beginPath();X.ellipse(xx,yy,30+rnd(k+3)*40,5,0,0,7);X.fill()}
 for(let i=0;i<9;i++){const hx=-170+(i%3)*170,hy=-300+Math.floor(i/3)*240;X.fillStyle='#3a2a1e';X.beginPath();X.ellipse(hx,hy,52,40,0,0,7);X.fill();X.strokeStyle='#151515';X.lineWidth=6;X.stroke();
  const si=seeds.indexOf(i);if(si>=0){const d=C((o.drop||0)*seeds.length-si);if(d>0&&(o.cover||0)<1){if(d>=1){X.save();X.globalAlpha=1-C(o.cover||0);X.strokeStyle='#ffd23f';X.lineWidth=12;X.beginPath();X.ellipse(hx,hy,66,54,0,0,7);X.stroke();glow(hx,hy,120,'255,214,90',.55);X.restore()}docSeed(hx,lerp(hy-260,hy,eo(d)),2.0,.4);}}
  const cv=C(o.cover||0);if(cv>0){X.save();X.globalAlpha=cv;X.fillStyle='#ffffff';X.beginPath();X.ellipse(hx,hy-4,50,38,0,0,7);X.fill();X.fillStyle='#dbe6f2';X.beginPath();X.ellipse(hx,hy+10,44,20,0,0,7);X.fill();X.restore()}
  if(o.q&&cv>=1&&!(o.reveal>0)){const k=.5+.5*Math.sin(t*5+i);txt('?',hx,hy+4,lerp(40,52,k),'#2f5fb0',0,'900 ')}
  const rv=C((o.reveal||0)*seeds.length-si);if(si>=0&&rv>0){const k=sp(rv*1.5,12,.45);X.save();X.translate(hx,hy);X.scale(k,k);X.fillStyle='#3a2a1e';X.beginPath();X.ellipse(0,0,50,38,0,0,7);X.fill();docSeed(0,0,1.6,.4);circ(44,-40,26,'#2bb673',4);txt('✓',44,-38,30,'#fff',0,'900 ');X.restore()}
  if(o.hl===i)glow(hx,hy,110,'255,214,90',.6)}
 X.restore()}
// docForest(t,{dawn}) snowy winter forest at dawn for small-bird facts: layered pine ridges, birch trunks, falling snow, low sun.
function docForest(t,o={}){docBg(o.dawn===0?'#0e1a33':'#22305a','#5d6fa0','#f2c6a2');docSun(780,1040,140,'255,200,150');
 docRidge(1120,'#3d4f7a',{amp:60,seed:2});X.save();X.globalAlpha=.85;for(let k=0;k<9;k++)docPine(60+k*130,1180,260+rnd(k)*90,'#2c3d63',1);X.restore();
 docRidge(1300,'#24345a',{amp:40,seed:5});for(let k=0;k<6;k++)docPine(-40+k*230,1380,380+rnd(k+4)*120,'#1b2a49',1);
 X.fillStyle='#eef3fa';X.fillRect(-2000,1500,5000,1500);X.fillStyle='rgba(180,200,230,.5)';for(let k=0;k<8;k++){X.beginPath();X.ellipse(-200+k*200,1560+rnd(k)*200,90,12,0,0,7);X.fill()}}

// ---------- look4doc v14 (2026-12-10 10:00 salmon reel, pipeline/examples/salmon_doc/) ----------
// docRiver(t,{trail:0..1,fall:x,dusk}) side-view mountain RIVER at golden hour: gradient sky + sun, 2 ridge layers, pine forest
// silhouettes (swaying), a rock step with a WATERFALL at x=fall (lip y 1080, pool y 1290), river band below with moving ripples,
// foam, rocks; trail = a glowing 'smell trail' ribbon that draws from bottom-left up the falls (the salmon's way home).
// salmon(x,y,s,{t,flip,tilt,leap,happy,col}) flat-vector spawning salmon (red body, green head, hooked jaw), faces right; swims with a tail beat.
function docPine(x,y,h,col){X.fillStyle=col;X.beginPath();X.moveTo(x,y-h);X.lineTo(x-h*.28,y);X.lineTo(x+h*.28,y);X.closePath();X.fill();X.fillRect(x-6,y-4,12,22)}
function docRiver(t,o={}){X.save();const fx=o.fall||620;
 const g=X.createLinearGradient(0,-600,0,1300);g.addColorStop(0,o.dusk?'#3b3a78':'#4f8fd0');g.addColorStop(.6,o.dusk?'#e98a5c':'#f6c58a');g.addColorStop(1,'#ffe3b0');X.fillStyle=g;X.fillRect(-1600,-700,4300,2100);
 glow(250,620,520,'255,230,160',.55);circ(250,620,70,'#fff4cf',0);
 docRidge(980,'#6c7aa8',{amp:160,seed:4,step:200});docRidge(1090,'#3f5a7a',{amp:110,seed:9,step:150});
 for(let i=0;i<22;i++){const px=-400+i*95+(i%3)*20,h=180+(i*37)%120,sw=Math.sin(t*.9+i)*3;X.save();X.translate(sw,0);docPine(px,1150+(i%2)*20,h,i%2?'#1f3b34':'#25473c');X.restore()}
 // rock step + waterfall
 X.fillStyle='#4a4038';X.beginPath();X.moveTo(-1600,1120);X.lineTo(fx-30,1090);X.lineTo(fx+10,1110);X.lineTo(fx+40,1300);X.lineTo(-1600,1300);X.fill();
 X.fillStyle='#5e5248';X.beginPath();X.moveTo(fx-30,1090);X.lineTo(fx+10,1110);X.lineTo(fx+40,1300);X.lineTo(fx-10,1300);X.fill();
 // upper river (left, above the step)
 const ug=X.createLinearGradient(0,1060,0,1110);ug.addColorStop(0,'#7fc6e0');ug.addColorStop(1,'#3a86a8');X.fillStyle=ug;X.beginPath();X.moveTo(-1600,1070);X.lineTo(fx-10,1060);X.lineTo(fx+5,1095);X.lineTo(-1600,1100);X.fill();
 // falling water sheet with moving streaks
 const wg=X.createLinearGradient(fx,1060,fx+90,1300);wg.addColorStop(0,'rgba(200,240,255,.95)');wg.addColorStop(1,'rgba(150,215,240,.85)');X.fillStyle=wg;X.beginPath();X.moveTo(fx-8,1060);X.quadraticCurveTo(fx+60,1080,fx+70,1300);X.lineTo(fx+150,1300);X.quadraticCurveTo(fx+110,1090,fx+10,1058);X.fill();
 X.strokeStyle='rgba(255,255,255,.8)';X.lineWidth=4;for(let k=0;k<10;k++){const u=((t*1.4+k/10)%1),xx=fx+20+k*11;X.beginPath();X.moveTo(xx+u*30,1070+u*200);X.lineTo(xx+u*36,1100+u*200);X.stroke()}
 // river band
 const rg=X.createLinearGradient(0,1290,0,1950);rg.addColorStop(0,'#5fb4d4');rg.addColorStop(1,'#1d5a7a');X.fillStyle=rg;X.fillRect(-1600,1290,4300,700);
 X.strokeStyle='rgba(255,255,255,.35)';X.lineWidth=4;for(let k=0;k<9;k++){const yy=1330+k*60;X.beginPath();for(let x=-600;x<1800;x+=30){const y=yy+Math.sin(x*.02-t*3+k)*6;x==-600?X.moveTo(x,y):X.lineTo(x,y)}X.stroke()}
 for(let k=0;k<14;k++){const a=k/14*6.28+t;X.globalAlpha=.7;circ(fx+110+Math.cos(a)*90,1300+Math.abs(Math.sin(a))*25,14+(k%3)*6,'#f4fbff',0)}X.globalAlpha=1;
 for(const [x,y,r] of [[60,1400,60],[960,1460,75],[300,1720,55],[820,1800,70]]){ell(x,y,r,r*.5,'#3d4a52',5);X.fillStyle='rgba(255,255,255,.25)';X.beginPath();X.ellipse(x-r*.3,y-r*.2,r*.4,r*.12,0,0,7);X.fill()}
 if(o.trail>0){const n=40,k=C(o.trail);X.save();X.globalCompositeOperation='lighter';X.lineCap='round';
  for(let pass=0;pass<2;pass++){X.strokeStyle=pass?'rgba(255,255,210,.95)':'rgba(255,215,90,.35)';X.lineWidth=pass?7:26;X.setLineDash(pass?[2,22]:[]);X.beginPath();
   for(let i=0;i<=n*k;i++){const u=i/n,x=lerp(980,fx-140,u)+Math.sin(u*9+t*2)*40,y=lerp(1820,1040,u*u*(3-2*u));i==0?X.moveTo(x,y):X.lineTo(x,y)}X.stroke()}
  X.setLineDash([]);X.restore()}
 X.restore()}
function salmon(x,y,s=1,o={}){const t=o.t||0,fl=o.flip?-1:1,tb=Math.sin(t*(o.leap?14:9))*(o.leap?.5:.3);X.save();X.translate(x,y);X.rotate(o.tilt||0);X.scale(s*fl,s);X.lineJoin='round';X.lineCap='round';
 X.save();X.translate(-200,0);X.rotate(tb);path(()=>{X.moveTo(0,0);X.lineTo(-90,-70);X.quadraticCurveTo(-60,0,-90,70);X.closePath()},'#b8323a',7);X.restore();
 const g=X.createLinearGradient(0,-90,0,80);g.addColorStop(0,'#7a1e2a');g.addColorStop(.5,o.col||'#d8403f');g.addColorStop(.85,'#f08a6a');g.addColorStop(1,'#f6d7c4');
 path(()=>{X.moveTo(-205,tb*12);X.bezierCurveTo(-120,-80,40,-105,150,-70);X.bezierCurveTo(210,-50,250,-20,262,4);X.bezierCurveTo(250,40,200,62,150,62);X.bezierCurveTo(40,80,-120,60,-205,tb*12);X.closePath()},g,7);
 path(()=>{X.moveTo(120,-74);X.bezierCurveTo(190,-56,250,-22,262,4);X.bezierCurveTo(250,40,200,62,140,60);X.quadraticCurveTo(105,0,120,-74)},'#3f7a52',0);
 path(()=>{X.moveTo(-30,-90);X.quadraticCurveTo(0,-150,60,-98)},'#8a2a30',6);path(()=>{X.moveTo(-150,-48);X.quadraticCurveTo(-150,-80,-120,-62)},'#8a2a30',5);
 X.save();X.translate(40,40);X.rotate(.5+Math.sin(t*5)*.2);path(()=>{X.moveTo(0,0);X.quadraticCurveTo(-30,40,-70,50);X.quadraticCurveTo(-20,10,20,4)},'#b8323a',5);X.restore();
 X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.moveTo(262,4);X.quadraticCurveTo(235,26,205,24);X.stroke();X.beginPath();X.moveTo(262,4);X.quadraticCurveTo(272,-14,256,-20);X.stroke();
 X.fillStyle='rgba(30,10,10,.45)';for(let k=0;k<8;k++){X.beginPath();X.arc(-120+k*30,-40+Math.sin(k*1.7)*14,5,0,7);X.fill()}
 if(o.happy){X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.arc(195,-22,12,Math.PI*1.1,Math.PI*1.9);X.stroke()}else{circ(195,-22,13,'#ffe9a8',5);circ(198,-22,7,'#151515',0)}
 X.restore()}
// cuttlefish(x,y,s,{t,flip,look,pulse,happy,strike,col}) flat-vector cuttlefish swimming to the RIGHT (flip = left): oval mantle with a rippling fin skirt,
//   W-shaped pupil, 8 short arms (strike 0..1 shoots out the two feeding tentacles), 'pulse' = travelling colour bands (its famous skin show)
function cuttlefish(x,y,s=1,o={}){const t=o.t||0,col=o.col||'#c9875a',pu=o.pulse==null?1:o.pulse,st=C(o.strike||0);X.save();X.translate(x,y+Math.sin(t*1.8)*8);X.scale(o.flip?-s:s,s);X.lineJoin='round';X.lineCap='round';
 // fin skirt (rippling)
 X.fillStyle='rgba(240,220,190,.75)';X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();for(let i=0;i<=40;i++){const u=i/40,a=Math.PI+u*Math.PI*2,rx=230+Math.sin(u*28-t*9)*10,ry=92+Math.sin(u*28-t*9)*10;const px=-30+Math.cos(a)*rx,py=Math.sin(a)*ry;i?X.lineTo(px,py):X.moveTo(px,py)}X.closePath();X.fill();X.stroke();
 // arms (behind the head, to the right)
 for(let k=0;k<8;k++){const ay=-34+k*10,w=Math.sin(t*4+k)*10;X.strokeStyle='#151515';X.lineWidth=20;X.beginPath();X.moveTo(160,ay*.6);X.quadraticCurveTo(220,ay+w,262+ (k%3)*8,ay*1.4+w);X.stroke();X.strokeStyle=k%2?'#d99a6a':col;X.lineWidth=12;X.stroke()}
 if(st>0){X.strokeStyle='#151515';X.lineWidth=12;for(const d of[-6,6]){X.beginPath();X.moveTo(180,d);X.lineTo(260+st*210,d*2);X.stroke()}X.strokeStyle='#f0c09a';X.lineWidth=6;for(const d of[-6,6]){X.beginPath();X.moveTo(180,d);X.lineTo(260+st*210,d*2);X.stroke()}circ(262+st*210,0,16,'#f0c09a',5)}
 // mantle
 const g=X.createLinearGradient(0,-90,0,90);g.addColorStop(0,col);g.addColorStop(1,'#f3d9bd');X.fillStyle=g;X.beginPath();X.ellipse(-20,0,215,80,0,0,7);X.fill();X.lineWidth=6;X.strokeStyle='#151515';X.stroke();
 // travelling colour bands (zebra pulse)
 X.save();X.beginPath();X.ellipse(-20,0,212,77,0,0,7);X.clip();X.globalAlpha=.45*pu;X.fillStyle='#6a3a24';for(let k=-6;k<8;k++){const bx=k*60+((t*120)%60);X.beginPath();X.moveTo(bx,-90);X.quadraticCurveTo(bx+24,0,bx,90);X.lineTo(bx+22,90);X.quadraticCurveTo(bx+46,0,bx+22,-90);X.closePath();X.fill()}
 X.globalAlpha=.25;X.fillStyle='#fff';X.beginPath();X.ellipse(-60,-36,130,18,-.05,0,7);X.fill();X.restore();
 // head + eye with W pupil
 ell(150,0,52,56,'#e8b48a',5);const lk=o.look||[1,0];circ(150,-14,30,'#fff3c8',5);X.save();X.translate(150+lk[0]*6,-14+lk[1]*6);X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-16,-6);X.lineTo(-8,8);X.lineTo(0,-2);X.lineTo(8,8);X.lineTo(16,-6);X.stroke();X.restore();
 if(o.happy){X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.arc(150,-14,34,-2.6,-.5);X.stroke()}
 X.restore()}
// docShrimp(x,y,s,{t,flip,glow}) little flat-vector shrimp (curled, pink-orange, antennae swaying), glow = gold ring 'it's back'
function docShrimp(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y+Math.sin(t*3)*6);X.scale(o.flip?-s:s,s);X.lineCap='round';
 if(o.glow){X.save();X.globalAlpha=.35*C(o.glow);circ(0,0,90+Math.sin(t*5)*6,'#ffd23f',0);X.restore()}
 X.strokeStyle='#151515';X.lineWidth=34;X.beginPath();X.arc(0,0,42,-2.6,1.4);X.stroke();X.strokeStyle='#ff8a66';X.lineWidth=24;X.stroke();
 X.strokeStyle='#e0603f';X.lineWidth=4;for(let k=0;k<5;k++){const a=-2.4+k*.75;X.beginPath();X.moveTo(Math.cos(a)*30,Math.sin(a)*30);X.lineTo(Math.cos(a)*54,Math.sin(a)*54);X.stroke()}
 X.strokeStyle='#151515';X.lineWidth=3;for(const d of[0,8]){X.beginPath();X.moveTo(-34,-30);X.quadraticCurveTo(-80,-80+Math.sin(t*4+d)*10,-120-d,-60+Math.sin(t*3+d)*14);X.stroke()}
 circ(-30,-34,6,'#151515',0);X.fillStyle='#ff8a66';X.strokeStyle='#151515';X.lineWidth=4;X.beginPath();X.moveTo(8,44);X.lineTo(34,64);X.lineTo(0,62);X.closePath();X.fill();X.stroke();X.restore()}
