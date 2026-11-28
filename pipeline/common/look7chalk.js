// ===== look7chalk.js — CHALKBOARD LECTURE kit (2026-11-28 18:00 FUN FACT 2, example pipeline/examples/notecat_chalk/) =====
// A slate board world for science/history explainers: chalkBoard() set, chalk strokes that DRAW THEMSELVES (p 0..1), chalk text, chalk stick
// figures, file/save icons, bars, arrows, circles, stamps; with wobble so it feels hand-made. All in world coords (use cam() to pan the board).
const CH_W='rgba(246,244,232,.94)',CH_Y='#ffe27a',CH_O='#ff9a4a',CH_B='#9fd8ff',CH_P='#ff9ec4';
function chRnd(i){return (Math.sin(i*127.1+311.7)*43758.5453)%1}
// chalkBoard(t,{x0,x1,y0,y1,dust}): green-black slate with smudges + eraser ghosts, wooden frame + tray with chalk sticks and a felt eraser,
// classroom wall around it (cream wall, clock, poster, window light), floor; t animates dust motes.
function chalkBoard(t,o={}){const x0=o.x0??-400,x1=o.x1??1480,y0=o.y0??260,y1=o.y1??1500;
 const wg=X.createLinearGradient(0,-600,0,2200);wg.addColorStop(0,'#e9dcc0');wg.addColorStop(1,'#cdb994');X.fillStyle=wg;X.fillRect(-3000,-3000,8000,8000);
 X.fillStyle='rgba(120,90,60,.08)';for(let k=-30;k<40;k++)X.fillRect(k*90,-3000,4,8000);
 X.fillStyle='#8a6a48';X.fillRect(-3000,y1+260,8000,2000);X.fillStyle='rgba(0,0,0,.12)';X.fillRect(-3000,y1+260,8000,30);
 // window light beam on the wall
 X.save();X.globalAlpha=.16;X.fillStyle='#fff6d0';X.beginPath();X.moveTo(x1+120,-600);X.lineTo(x1+520,-600);X.lineTo(x1-200,2200);X.lineTo(x1-700,2200);X.fill();X.restore();
 // frame
 rr(x0-46,y0-46,x1-x0+92,y1-y0+92,18,'#9a6b3c',6);rr(x0-30,y0-30,x1-x0+60,y1-y0+60,10,'#b9844c',0);
 const g=X.createLinearGradient(x0,y0,x1,y1);g.addColorStop(0,'#2f4a3d');g.addColorStop(.5,'#26402f');g.addColorStop(1,'#1f362a');X.fillStyle=g;X.fillRect(x0,y0,x1-x0,y1-y0);
 X.save();X.beginPath();X.rect(x0,y0,x1-x0,y1-y0);X.clip();
 for(let i=0;i<14;i++){const cx=x0+(x1-x0)*Math.abs(chRnd(i)),cy=y0+(y1-y0)*Math.abs(chRnd(i+40)),rx=120+Math.abs(chRnd(i+9))*260;X.globalAlpha=.05+Math.abs(chRnd(i+3))*.05;X.fillStyle='#e8f0e0';X.beginPath();X.ellipse(cx,cy,rx,rx*.35,chRnd(i+5),0,7);X.fill()}
 X.globalAlpha=.035;for(let i=0;i<500;i++){X.fillStyle='#fff';X.fillRect(x0+(x1-x0)*Math.abs(chRnd(i+100)),y0+(y1-y0)*Math.abs(chRnd(i+700)),3,3)}
 X.restore();X.globalAlpha=1;
 // tray + chalk + eraser
 rr(x0-60,y1+30,x1-x0+120,34,8,'#8a5e34',5);
 [[x0+180,CH_W],[x0+260,CH_Y],[x0+330,CH_P],[x1-420,CH_B]].forEach(([cx,c],i)=>{X.save();X.translate(cx,y1+22);X.rotate(.08*(i-1.5));rr(-36,-9,72,18,9,c,3);X.restore()});
 rr(x1-300,y1-6,170,44,10,'#3b3b46',5);rr(x1-300,y1+18,170,20,6,'#d9d2c0',0);
 // dust motes in the light
 for(let k=0;k<22;k++){const dx=(x1-500)+((k*97+t*14)%600),dy=((k*211)+t*30)%1700;X.globalAlpha=.25;circ(dx,dy,2+(k%3),'#fff8e0',0)}X.globalAlpha=1}
// chalk polyline that draws itself: pts world coords, p 0..1 reveal, w width, col
function chLine(pts,p,w=9,col=CH_W,seed=1){if(p<=0)return;let L=0;const seg=[];for(let i=1;i<pts.length;i++){const d=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);seg.push(d);L+=d}
 let left=L*C(p);X.save();X.lineCap='round';X.lineJoin='round';
 for(let pass=0;pass<2;pass++){X.strokeStyle=col;X.globalAlpha=pass?.35:.9;X.lineWidth=pass?w*1.7:w;X.beginPath();X.moveTo(pts[0][0]+chRnd(seed)*2,pts[0][1]);let rem=left;
  for(let i=1;i<pts.length&&rem>0;i++){const f=Math.min(1,rem/seg[i-1]);const jx=chRnd(seed+i)*3,jy=chRnd(seed+i*7)*3;X.lineTo(lerp(pts[i-1][0],pts[i][0],f)+jx,lerp(pts[i-1][1],pts[i][1],f)+jy);rem-=seg[i-1]}X.stroke()}
 X.restore()}
// chalk circle / ring (p = reveal)
function chCircle(x,y,r,p,w=8,col=CH_W,seed=3){const pts=[];const n=40;for(let i=0;i<=n;i++){const a=-1.6+i/n*Math.PI*2.1;pts.push([x+Math.cos(a)*r*(1+chRnd(seed+i)*.03),y+Math.sin(a)*r*(1+chRnd(seed+i*3)*.03)])}chLine(pts,p,w,col,seed)}
// chalk arrow from a to b
function chArrow(ax,ay,bx,by,p,col=CH_W,w=9){const mx=(ax+bx)/2,my=(ay+by)/2-60;const pts=[];for(let i=0;i<=16;i++){const u=i/16;pts.push([(1-u)*(1-u)*ax+2*u*(1-u)*mx+u*u*bx,(1-u)*(1-u)*ay+2*u*(1-u)*my+u*u*by])}chLine(pts,p,w,col,9);
 if(p>.95){const a=Math.atan2(by-pts[14][1],bx-pts[14][0]);chLine([[bx-40*Math.cos(a-.5),by-40*Math.sin(a-.5)],[bx,by],[bx-40*Math.cos(a+.5),by-40*Math.sin(a+.5)]],C((p-.95)/.05),w,col,11)}}
// chalk text that writes itself letter by letter (p 0..1), with a soft chalk halo
function chText(s,x,y,size,p,col=CH_W,align='center',font='700 '){if(p<=0)return;const n=Math.ceil(s.length*C(p));const ss=s.slice(0,n);X.save();X.font=font+size+"px 'Patrick Hand','Comic Neue','Inter',sans-serif";while(X.measureText(s).width>740&&size>20){size-=2;X.font=font+size+"px Inter,sans-serif"};X.textAlign=align;X.textBaseline='middle';
 X.globalAlpha=.3;X.fillStyle=col;X.fillText(ss,x+2,y+2);X.globalAlpha=.92;X.fillText(ss,x,y);X.restore()}
// chalk stick figure (outline head + body), o: {walk:t, arm:deg (right arm), sit, col, hair}
function chFigure(x,y,s,p,o={}){if(p<=0)return;const col=o.col||CH_W,t=o.walk||0,sw=o.walk!=null?Math.sin(t*9)*22:0;X.save();X.translate(x,y);X.scale(s,s);
 chCircle(0,-300,44,p,8,col,x|0);
 if(o.hair)chLine([[-40,-320],[-20,-352],[0,-332],[20,-356],[40,-322]],C(p*1.2),7,col,5);
 chLine([[0,-256],[0,-120]],C(p*1.3-.1),8,col,7);
 const ar=(o.arm??30)*Math.PI/180;chLine([[0,-225],[Math.sin(ar)*90,-225+Math.cos(ar)*90]],C(p*1.4-.2),8,col,13);chLine([[0,-225],[-60,-150+sw*.4]],C(p*1.4-.2),8,col,17);
 if(o.sit){chLine([[0,-120],[70,-120],[70,-30]],C(p*1.5-.3),8,col,19);chLine([[0,-120],[60,-110],[80,-30]],C(p*1.5-.3),8,col,21)}
 else{chLine([[0,-120],[-34+sw,0]],C(p*1.5-.3),8,col,19);chLine([[0,-120],[34-sw,0]],C(p*1.5-.3),8,col,21)}
 X.restore()}
// chalk desk (simple)
function chDesk(x,y,s,p){X.save();X.translate(x,y);X.scale(s,s);chLine([[-120,-110],[120,-110]],p,9,CH_W,31);chLine([[-100,-110],[-100,0]],C(p*1.2-.2),8,CH_W,33);chLine([[100,-110],[100,0]],C(p*1.2-.2),8,CH_W,35);X.restore()}
// chalk file icon with dog-ear + word lines + label
function chFile(x,y,s,p,label,col=CH_W){X.save();X.translate(x,y);X.scale(s,s);chLine([[-80,-100],[40,-100],[80,-60],[80,100],[-80,100],[-80,-100]],p,8,col,41);chLine([[40,-100],[40,-60],[80,-60]],C(p*1.3-.3),7,col,43);
 for(let i=0;i<4;i++)chLine([[-55,-40+i*34],[50-(i%2)*30,-40+i*34]],C(p*1.6-.5-i*.1),6,col,45+i);X.restore();if(label)chText(label,x,y+100*s+50,46*s/1,C(p*1.5-.5),col)}
// chalk floppy-disk SAVE icon (pops with a tick)
function chSave(x,y,s,p,col=CH_Y){X.save();X.translate(x,y);X.scale(s,s);chLine([[-60,-60],[40,-60],[60,-40],[60,60],[-60,60],[-60,-60]],p,8,col,51);chLine([[-34,-60],[-34,-20],[26,-20],[26,-60]],C(p*1.3-.3),7,col,53);chLine([[-36,60],[-36,20],[36,20],[36,60]],C(p*1.4-.4),7,col,55);X.restore()}
// chalk bar (grows up) with a value label, y = baseline
function chBar(x,y,w,h,p,col=CH_W,label=''){if(p<=0)return;const hh=h*eo(C(p));X.save();X.globalAlpha=.85;X.strokeStyle=col;X.lineWidth=8;X.lineJoin='round';X.strokeRect(x-w/2,y-hh,w,hh);
 X.globalAlpha=.28;X.fillStyle=col;for(let k=0;k<hh;k+=18){X.fillRect(x-w/2+6,y-k-10,w-12,6)}X.restore();if(label&&p>.6)chText(label,x,y-hh-46,52,C((p-.6)/.3),col)}
// chalk stamp (rotated boxed word that slams in), screen-space-free (world coords)
function chStamp(s,x,y,size,p,col=CH_O,rot=-.12){if(p<=0)return;const k=sp(p,14,.45);X.save();X.translate(x,y);X.rotate(rot);X.scale(Math.max(.01,k),Math.max(.01,k));X.font="800 "+size+"px 'Patrick Hand',Inter,sans-serif";const w=X.measureText(s).width+60;
 X.globalAlpha=.9;X.strokeStyle=col;X.lineWidth=9;X.strokeRect(-w/2,-size*.75,w,size*1.5);X.fillStyle=col;X.textAlign='center';X.textBaseline='middle';X.fillText(s,0,4);X.restore()}
// eraser wipe transition over the board: p 0..1 sweeps a felt eraser across, leaving a smudge
function chWipe(x0,x1,y,p){if(p<=0||p>=1)return;const ex=lerp(x0,x1,eio(p));X.save();X.globalAlpha=.55;X.fillStyle='#2b4537';X.fillRect(x0,y-300,ex-x0,600);X.restore();rr(ex-90,y-50,180,100,14,'#3b3b46',6);rr(ex-90,y+20,180,30,8,'#d9d2c0',0)}
