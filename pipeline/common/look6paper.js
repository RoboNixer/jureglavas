
// ===== LOOK 6 "PAPER CUT-OUT" kit (2026-11-27 18:00 FUN FACT 2, craft ladder). Auto-loaded by build.sh.
// Stop-motion paper world: flat coloured card stock with grain, every layer a cut-out with a hard drop shadow,
// characters/props animate on 12 fps steps (pq), camera stays smooth. Example: pipeline/examples/fleming_paper/
// pq(r[,fps]) quantise time to stop-motion steps; pjit(r,k) tiny per-step wobble (rad) for 'hand-moved' feel.
// cutout(fn,{d,a,blur}) draws fn() with a paper drop shadow. paperBg(col1,col2) card backdrop. paperGrain() screen-space grain (call last).
// paperStrip(y,col,{seed,amp,step}) torn-edge ground/hill strip. paperBlob(x,y,r,col,seed) irregular cut circle. paperCloud(x,y,s).
// paperTag(text,x,y,p,{rot,col,bg,size}) masking-taped note label. paperDots(t) floating paper confetti.
// petri(x,y,s,{mould,halo,t}) petri dish with growing mould + clear ring killing bacteria dots.
// labBench(t) 1928 lab set (window with London chimneys + smoke, shelves of flasks, bench, microscope).
// suitcase(x,y,s,col). fridgeP(x,y,s,{open,bad,clean,t,milk}) paper fridge, milk carton bulges/fuzzes with o.bad 0..1.
// medalP(x,y,s,p) Nobel-style gold medal on ribbon (generic, no logo). kitchenP(t,{night}) modern kitchen paper set.
function pq(r,fps=12){return Math.floor(r*fps)/fps}
function pjit(r,k=1){const s=Math.floor(r*12);return (rnd(s*7.31+k)-.5)*.035}
function cutout(fn,o={}){X.save();X.shadowColor=`rgba(45,28,12,${o.a||.34})`;X.shadowOffsetX=(o.d||9)*.6;X.shadowOffsetY=o.d||9;X.shadowBlur=o.blur==null?3:o.blur;fn();X.restore()}
let _PGR=null;function paperGrain(a=.16){if(!_PGR){_PGR=document.createElement('canvas');_PGR.width=360;_PGR.height=640;const g=_PGR.getContext('2d');const im=g.createImageData(360,640);
 for(let i=0;i<im.data.length;i+=4){const v=200+Math.random()*55;im.data[i]=v;im.data[i+1]=v*.97;im.data[i+2]=v*.9;im.data[i+3]=255}g.putImageData(im,0,0);
 g.globalAlpha=.18;g.strokeStyle='#8a7a60';for(let k=0;k<160;k++){g.beginPath();const x=Math.random()*360,y=Math.random()*640;g.moveTo(x,y);g.lineTo(x+Math.random()*14-7,y+Math.random()*14-7);g.stroke()}}
 X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='multiply';X.globalAlpha=a;X.drawImage(_PGR,0,0,1080,1920);X.restore();
 X.save();X.setTransform(1,0,0,1,0,0);const v=X.createRadialGradient(540,900,500,540,960,1250);v.addColorStop(0,'rgba(60,35,10,0)');v.addColorStop(1,'rgba(60,35,10,.32)');X.fillStyle=v;X.fillRect(0,0,1080,1920);X.restore()}
function paperBg(c1,c2){X.save();X.setTransform(1,0,0,1,0,0);const g=X.createLinearGradient(0,0,0,1920);g.addColorStop(0,c1);g.addColorStop(1,c2||c1);X.fillStyle=g;X.fillRect(0,0,1080,1920);X.restore()}
function paperStrip(y,col,o={}){const amp=o.amp||40,step=o.step||70,seed=o.seed||1;cutout(()=>{X.fillStyle=col;X.beginPath();X.moveTo(-1600,4000);X.lineTo(-1600,y);
 for(let x=-1600;x<=2800;x+=step){X.lineTo(x,y+Math.sin(x*.004+seed)*amp+(rnd(x*.13+seed)-.5)*amp*.35)}X.lineTo(2800,4000);X.closePath();X.fill()},{d:o.d||8})}
function paperBlob(x,y,r,col,seed=1,n=14){X.fillStyle=col;X.beginPath();for(let i=0;i<=n;i++){const a=i/n*Math.PI*2,rr=r*(.86+rnd(i*3.7+seed)*.24);X.lineTo(x+Math.cos(a)*rr,y+Math.sin(a)*rr)}X.closePath();X.fill()}
function paperCloud(x,y,s=1){cutout(()=>{X.fillStyle='#fffaf0';[[-60,10,50],[0,-14,66],[64,8,52],[20,24,50],[-28,26,44]].forEach(c=>paperBlob(x+c[0]*s,y+c[1]*s,c[2]*s,'#fffaf0',c[0]))},{d:6})}
function paperTag(text,x,y,p=1,o={}){if(p<=0)return;X.save();X.setTransform(1,0,0,1,0,0);const k=sp(C(p)*1.4,12,.45);X.translate(x,y);X.rotate(o.rot==null?-.03:o.rot);X.scale(Math.max(0,k),Math.max(0,k));
 const size=o.size||64;X.font=`900 ${size}px Inter,'Noto Color Emoji'`;let w=X.measureText(text).width;const maxW=o.maxW||700;if(w>maxW){X.font=`900 ${size*maxW/w}px Inter,'Noto Color Emoji'`;w=maxW}
 const h=size*1.55;cutout(()=>{X.fillStyle=o.bg||'#fff6e2';X.beginPath();for(let i=0;i<=10;i++)X.lineTo(-w/2-34+i*(w+68)/10,-h/2+(rnd(i+3)-.5)*8);for(let i=10;i>=0;i--)X.lineTo(-w/2-34+i*(w+68)/10,h/2+(rnd(i+9)-.5)*8);X.closePath();X.fill()},{d:7});
 X.fillStyle='rgba(235,215,150,.85)';X.save();X.translate(-w/2-14,-h/2+4);X.rotate(-.5);X.fillRect(-36,-14,72,28);X.restore();X.save();X.translate(w/2+14,-h/2+4);X.rotate(.5);X.fillRect(-36,-14,72,28);X.restore();
 X.fillStyle=o.col||'#2a1d14';X.textAlign='center';X.textBaseline='middle';X.fillText(text,0,4);X.restore()}
function paperDots(t,n=18,cols=['#f2b134','#e85d3f','#3f9e8f','#fff6e2']){X.save();X.setTransform(1,0,0,1,0,0);const tq=pq(t);for(let k=0;k<n;k++){const x=((rnd(k*3+1)*1200+tq*40*(1+rnd(k)))%1200)-60,y=((rnd(k*5+2)*2000+tq*90*(.5+rnd(k+4)))%2000)-40;
 X.fillStyle=cols[k%cols.length];X.save();X.translate(x,y);X.rotate(tq*2+k);X.fillRect(-9,-5,18,10);X.restore()}X.restore()}
function petri(x,y,s=1,o={}){const m=C(o.mould||0),h=C(o.halo||0),t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 cutout(()=>{X.fillStyle='#e9f1f2';X.beginPath();X.ellipse(0,0,230,150,0,0,7);X.fill()},{d:10});
 X.fillStyle='#f0d27a';X.beginPath();X.ellipse(0,0,205,130,0,0,7);X.fill();X.strokeStyle='rgba(255,255,255,.8)';X.lineWidth=6;X.beginPath();X.ellipse(-30,-40,150,70,-.2,3.4,4.6);X.stroke();
 for(let i=0;i<46;i++){const a=rnd(i*2.1)*7,rr=40+rnd(i*1.7)*150;const bx=Math.cos(a)*rr,by=Math.sin(a)*rr*.62;const d=Math.hypot(bx-50,(by+10)/.62);const dead=h>0&&d<60+h*120;
  X.globalAlpha=dead?Math.max(0,1-h*1.6):1;X.fillStyle='#e8a33a';X.beginPath();X.arc(bx,by,9+rnd(i)*5,0,7);X.fill();X.fillStyle='#c97f22';X.beginPath();X.arc(bx-2,by-2,4,0,7);X.fill()}
 X.globalAlpha=1;if(h>0){X.strokeStyle=`rgba(255,255,255,${.55*h})`;X.lineWidth=5;X.setLineDash([10,10]);X.beginPath();X.ellipse(50,-10,(60+h*120),(60+h*120)*.62,0,0,7);X.stroke();X.setLineDash([])}
 if(m>0){const r=12+m*62;for(let k=0;k<3;k++){paperBlob(50,-10,r*(1-k*.25),['#5f8f4e','#86b56a','#e9f2d6'][k],k+Math.floor(t*6)%3,16)}
  X.fillStyle='#3e6a33';for(let k=0;k<10;k++){const a=k/10*7;X.beginPath();X.arc(50+Math.cos(a)*r*.9,-10+Math.sin(a)*r*.9,4,0,7);X.fill()}}
 X.restore()}
function labBench(t){paperBg('#d9c7a3','#c7ae86');
 cutout(()=>{X.fillStyle='#8a5a3b';X.fillRect(110,330,560,600);X.fillStyle='#9fc3d9';X.fillRect(140,360,500,540);},{d:10});
 X.fillStyle='#b9d6e6';X.fillRect(140,700,500,200);X.fillStyle='#7a6a82';[[150,640,90,260],[250,600,70,300],[330,660,110,240],[450,610,80,290],[540,650,100,250]].forEach(b=>X.fillRect(b[0],b[1],b[2],b[3]));
 X.fillStyle='#5e5068';[[180,590],[275,555],[470,565]].forEach(c=>X.fillRect(c[0],c[1],22,50));
 const tq=pq(t,8);X.fillStyle='rgba(240,236,228,.75)';[[191,560],[286,525],[481,535]].forEach((c,i)=>{for(let k=0;k<4;k++){const yy=c[1]-((tq*40+k*45+i*20)%180);paperBlob(c[0]+Math.sin(yy*.05+i)*12,yy,14+k*4,'rgba(240,236,228,.6)',k+i)}});
 X.fillStyle='#8a5a3b';X.fillRect(380,360,14,540);X.fillRect(140,620,500,14);
 cutout(()=>{X.fillStyle='#6d4a33';X.fillRect(720,420,320,22);X.fillRect(720,600,320,22)},{d:6});
 const fl=[['#e85d3f',760],['#3f9e8f',840],['#f2b134',920],['#7b5ea7',990]];fl.forEach((f,i)=>cutout(()=>{X.fillStyle='rgba(235,245,248,.95)';X.beginPath();X.moveTo(f[1]-14,330);X.lineTo(f[1]+14,330);X.lineTo(f[1]+14,360);X.lineTo(f[1]+34,420);X.lineTo(f[1]-34,420);X.lineTo(f[1]-14,360);X.fill();X.fillStyle=f[0];X.beginPath();X.moveTo(f[1]-24,390);X.lineTo(f[1]+24,390);X.lineTo(f[1]+34,420);X.lineTo(f[1]-34,420);X.fill()},{d:5}));
 [['#3f9e8f',770],['#e85d3f',860],['#f2b134',960]].forEach(f=>cutout(()=>{X.fillStyle='rgba(235,245,248,.95)';X.fillRect(f[1]-22,520,44,80);X.fillStyle=f[0];X.fillRect(f[1]-22,560,44,40)},{d:5}));
 cutout(()=>{X.fillStyle='#6d4a33';X.fillRect(-200,1180,1500,60);X.fillStyle='#7d563c';X.fillRect(-200,1240,1500,700);X.fillStyle='#5f3f2b';for(let i=0;i<6;i++)X.fillRect(-100+i*260,1260,18,700)},{d:10});
 cutout(()=>{X.fillStyle='#2f3b46';X.fillRect(150,1150,120,30);X.fillRect(195,960,30,200);X.save();X.translate(230,980);X.rotate(-.5);X.fillRect(-20,-110,40,150);X.restore();X.fillStyle='#4a5a68';X.beginPath();X.arc(205,1090,40,0,7);X.fill()},{d:7});
 cutout(()=>{X.fillStyle='#fff6e2';X.save();X.translate(880,1000);X.rotate(.05);X.fillRect(-90,-120,180,230);X.fillStyle='#e85d3f';X.fillRect(-90,-120,180,50);X.fillStyle='#2a1d14';X.font="900 40px Inter";X.textAlign='center';X.fillText('AUG',0,-82);X.font="900 100px Inter";X.fillText('1928'.slice(2),0,40);X.font="700 30px Inter";X.fillText('1928',0,90);X.restore()},{d:6})}
function suitcase(x,y,s=1,col='#b5562f'){cutout(()=>{X.save();X.translate(x,y);X.scale(s,s);X.fillStyle='#3a2a1e';X.fillRect(-30,-150,60,16);X.fillRect(-30,-150,12,40);X.fillRect(18,-150,12,40);X.fillStyle=col;X.beginPath();X.roundRect(-110,-115,220,150,14);X.fill();
 X.fillStyle='rgba(0,0,0,.18)';X.fillRect(-60,-115,14,150);X.fillRect(46,-115,14,150);X.fillStyle='#f2b134';X.fillRect(-92,-95,40,28);X.fillStyle='#fff6e2';X.beginPath();X.arc(60,-10,20,0,7);X.fill();X.restore()},{d:6})}
function medalP(x,y,s=1,p=1){if(p<=0)return;X.save();X.translate(x,y);X.scale(s*sp(C(p),12,.4),s*sp(C(p),12,.4));cutout(()=>{X.fillStyle='#2f5fa7';X.beginPath();X.moveTo(-50,-160);X.lineTo(-10,-10);X.lineTo(10,-10);X.lineTo(50,-160);X.lineTo(20,-160);X.lineTo(0,-60);X.lineTo(-20,-160);X.fill();
 X.fillStyle='#d9a521';X.beginPath();X.arc(0,40,62,0,7);X.fill();X.fillStyle='#f4c94a';X.beginPath();X.arc(0,40,48,0,7);X.fill();X.fillStyle='#b8861a';X.font="900 44px Inter";X.textAlign='center';X.textBaseline='middle';X.fillText('★',0,42)},{d:6});X.restore()}
function kitchenP(t,o={}){const n=o.night;paperBg(n?'#2c3557':'#f2d9b3',n?'#1f2742':'#e9c48f');
 cutout(()=>{X.fillStyle=n?'#3b4670':'#7fb7d6';X.fillRect(620,380,320,380);X.fillStyle=n?'#1a2040':'#bfe0f0';X.fillRect(640,400,280,340);if(n){X.fillStyle='#f6e7a8';X.beginPath();X.arc(840,480,34,0,7);X.fill()}else{paperCloud(740,500,.6)}X.fillStyle=n?'#3b4670':'#7fb7d6';X.fillRect(772,400,16,340)},{d:8});
 cutout(()=>{X.fillStyle=n?'#4a557f':'#d96b4a';X.fillRect(140,420,380,160);X.fillStyle=n?'#3a4468':'#b9553a';X.fillRect(140,560,380,20);[[190,470,'#3f9e8f'],[280,460,'#f2b134'],[370,475,'#fff6e2'],[450,465,'#7b5ea7']].forEach(j=>{X.fillStyle=j[2];X.beginPath();X.roundRect(j[0]-26,j[1]-40,52,80,10);X.fill()})},{d:7});
 cutout(()=>{X.fillStyle=n?'#55608c':'#3f9e8f';X.fillRect(-100,1080,1300,40);X.fillStyle=n?'#3d4770':'#2f7d70';X.fillRect(-100,1120,1300,320);X.fillStyle=n?'#2c3557':'#25665c';for(let i=0;i<5;i++)X.fillRect(40+i*250,1160,200,240)},{d:9});
 X.fillStyle=n?'#252c4a':'#d9b07a';X.fillRect(-200,1440,1500,700);X.fillStyle=n?'#2d355a':'#cfa16a';for(let i=0;i<8;i++)X.fillRect(-200+i*200,1440,8,700);
 cutout(()=>{X.fillStyle='#fff6e2';X.beginPath();X.ellipse(330,1060,40,20,0,0,7);X.fill();X.fillStyle=n?'#e85d3f':'#e85d3f';X.beginPath();X.roundRect(300,980,60,80,8);X.fill();X.fillStyle='#fff';X.font='700 26px Inter';X.textAlign='center';X.fillText('☕',330,1030)},{d:5});
 if(o.plant!==0)cutout(()=>{X.fillStyle='#b5562f';X.fillRect(560,990,80,90);X.fillStyle='#4f8a45';for(let k=0;k<5;k++){X.save();X.translate(600,990);X.rotate(-1+k*.5+Math.sin(pq(t)*2+k)*.05);X.beginPath();X.ellipse(0,-60,18,60,0,0,7);X.fill();X.restore()}},{d:5})}
function fridgeP(x,y,s=1,o={}){const op=C(o.open||0),bad=C(o.bad||0),t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 cutout(()=>{X.fillStyle='#e9eef2';X.beginPath();X.roundRect(-190,-760,380,760,26);X.fill();X.fillStyle='#d3dbe1';X.fillRect(-190,-500,380,10)},{d:10});
 if(op>0){X.fillStyle=o.clean?'#f7fbff':(bad>0?'#cfe3b8':'#eef6ff');X.fillRect(-170,-740,340,720);
  if(bad>0){X.fillStyle=`rgba(120,190,70,${.35*bad})`;X.fillRect(-170,-740,340,720)}else{X.fillStyle='rgba(255,250,210,.6)';X.fillRect(-170,-740,340,60)}
  X.fillStyle='#c9d6df';[-520,-330,-150].forEach(yy=>X.fillRect(-170,yy,340,10));
  if(o.milk!==0){const bulge=bad*.35+Math.sin(t*6)*.02*bad;X.save();X.translate(-60,-150);X.scale(1+bulge,1+bulge*.5);cutout(()=>{X.fillStyle='#ffffff';X.beginPath();X.moveTo(-45,0);X.lineTo(-45,-150);X.lineTo(0,-190);X.lineTo(45,-150);X.lineTo(45,0);X.closePath();X.fill();
    X.fillStyle='#3f7fd9';X.fillRect(-45,-110,90,46);X.fillStyle='#fff';X.font='900 26px Inter';X.textAlign='center';X.textBaseline='middle';X.fillText('MILK',0,-87)},{d:5});
   if(bad>0){for(let k=0;k<7;k++){paperBlob(-30+rnd(k)*60,-30-rnd(k+3)*120,8+bad*14*rnd(k+5),'#7fae5a',k)}}X.restore()}
  if(!o.clean){cutout(()=>{X.fillStyle='#f2b134';X.beginPath();X.roundRect(30,-420,110,80,10);X.fill();X.fillStyle='#e85d3f';X.beginPath();X.arc(80,-250,46,0,7);X.fill();X.fillStyle='#4f8a45';X.fillRect(74,-306,12,22)},{d:4});
   if(bad>0){X.fillStyle='#86b56a';paperBlob(80,-430,30*bad,'#86b56a',2);paperBlob(70,-262,26*bad,'#9cc47e',5)}}
  else{cutout(()=>{X.fillStyle='#3f9e8f';X.beginPath();X.roundRect(-120,-430,90,80,10);X.fill();X.fillStyle='#f2b134';X.beginPath();X.roundRect(20,-260,110,90,12);X.fill()},{d:4})}
  if(bad>0){X.strokeStyle=`rgba(110,170,60,${bad})`;X.lineWidth=10;X.lineCap='round';for(let k=0;k<3;k++){X.beginPath();for(let j=0;j<12;j++){const yy=-300-j*30-(pq(t)*80%60);X.lineTo(-60+k*60+Math.sin(j*.8+pq(t)*4+k)*20,yy)}X.stroke()}}
  X.save();X.translate(190,0);X.scale(1-op*.85,1);cutout(()=>{X.fillStyle='#e1e7ec';X.beginPath();X.roundRect(-380,-760,380,760,26);X.fill();X.fillStyle='#9aa7b1';X.fillRect(-350,-560,18,140)},{d:8});X.restore();
  X.save();X.translate(190,0);cutout(()=>{X.fillStyle='#dfe6ec';X.beginPath();X.roundRect(0,-760,90*op,760,14);X.fill()},{d:6});X.restore()}
 else{X.fillStyle='#9aa7b1';X.fillRect(140,-460,18,140);X.fillRect(140,-700,18,120);
  cutout(()=>{X.fillStyle='#f2b134';X.save();X.translate(-60,-620);X.rotate(-.08);X.fillRect(-50,-40,100,80);X.restore();X.fillStyle='#e85d3f';X.beginPath();X.arc(60,-640,20,0,7);X.fill()},{d:4})}
 X.restore()}
// ===== PAPER KIT v2 (2026-12-01 18:00 FUN FACT 2 'spider in your running shoes', example pipeline/examples/spider_paper/) =====
// trainersP(x,y,s,{web:0..1,spider:0..1,t,col,dust}) pair of brand-new running shoes on the floor (y = sole), web strung between the laces, spider dangling.
// spiderP(x,y,s,{t,walk,bag}) cute paper spider (bag = carries a tiny suitcase). hallP(t,{dusk,open,outside:fn}) paper hallway: front door (open 0..1 shows outside fn or a park street),
// coat hooks, shoe rack, mat, framed picture, radiator. calP(x,y,s,month 0..11,flip 0..1) wall calendar whose page tears off. barP(x,base,w,h,p,col,label,val) paper bar that grows.
// parkStreetP(t,{dusk,runner:x|null}) outside view: path, trees, lamp post, houses, a jogger.
function spiderP(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 X.strokeStyle='#2a1d14';X.lineWidth=7;X.lineCap='round';for(let i=0;i<4;i++){const ph=o.walk?Math.sin(pq(t)*14+i*1.6)*.35:0;
  [-1,1].forEach(sd=>{X.beginPath();X.moveTo(sd*10,-6+i*6);X.lineTo(sd*(38+i*4),-30+i*10+ph*20*sd);X.lineTo(sd*(52+i*6),8+i*6+ph*14);X.stroke()})}
 cutout(()=>{X.fillStyle='#2a1d14';X.beginPath();X.ellipse(0,0,30,26,0,0,7);X.fill();X.beginPath();X.arc(0,-28,18,0,7);X.fill()},{d:4});
 X.fillStyle='#fff';X.beginPath();X.arc(-7,-32,7,0,7);X.arc(8,-32,7,0,7);X.fill();X.fillStyle='#000';X.beginPath();X.arc(-6,-31,3.5,0,7);X.arc(9,-31,3.5,0,7);X.fill();
 if(o.bag){X.save();X.translate(46,-6);X.scale(.32,.32);suitcase(0,40,1,'#e85d3f');X.restore()}
 X.restore()}
function trainersP(x,y,s=1,o={}){const t=o.t||0,col=o.col||'#ff6b4a',web=C(o.web==null?1:o.web);X.save();X.translate(x,y);X.scale(s,s);
 const shoe=(dx,fl)=>cutout(()=>{X.save();X.translate(dx,0);X.scale(fl,1);
  X.fillStyle='#fff6e2';X.beginPath();X.roundRect(-130,-30,270,30,14);X.fill();X.fillStyle='#3f9e8f';X.fillRect(-130,-14,270,8);
  X.fillStyle=col;X.beginPath();X.moveTo(-125,-30);X.quadraticCurveTo(-130,-120,-60,-130);X.lineTo(-10,-118);X.quadraticCurveTo(40,-60,135,-52);X.quadraticCurveTo(150,-40,138,-30);X.closePath();X.fill();
  X.fillStyle='#fff6e2';X.beginPath();X.moveTo(-70,-128);X.lineTo(-20,-116);X.lineTo(-30,-104);X.lineTo(-78,-112);X.fill();
  X.strokeStyle='#fff6e2';X.lineWidth=6;for(let k=0;k<4;k++){X.beginPath();X.moveTo(-40+k*22,-108+k*14);X.lineTo(-18+k*22,-96+k*14);X.stroke()}
  X.strokeStyle='rgba(255,255,255,.85)';X.lineWidth=9;X.beginPath();X.moveTo(-90,-60);X.quadraticCurveTo(-20,-40,60,-58);X.stroke();X.restore()},{d:6});
 shoe(-150,1);shoe(150,1);
 if(web>0){X.save();X.globalAlpha=.85*web;X.strokeStyle='#ffffff';X.lineWidth=2.6;const cx=0,cy=-120,R=150*web;
  for(let i=0;i<10;i++){const a=i/10*Math.PI*2;X.beginPath();X.moveTo(cx,cy);X.lineTo(cx+Math.cos(a)*R*1.1,cy+Math.sin(a)*R*.75);X.stroke()}
  for(let r=20;r<R;r+=18){X.beginPath();for(let i=0;i<=10;i++){const a=i/10*Math.PI*2;X.lineTo(cx+Math.cos(a)*r*1.1,cy+Math.sin(a)*r*.75+Math.sin(i*1.3)*2)}X.stroke()}X.restore()}
 if(o.dust){X.fillStyle='rgba(120,100,80,.35)';for(let k=0;k<26;k++)X.fillRect(-260+rnd(k)*520,-140+rnd(k+4)*110,5,5)}
 if(o.spider>0){const sy=-120+Math.sin(t*2.2)*10;X.strokeStyle='rgba(255,255,255,.9)';X.lineWidth=2;X.beginPath();X.moveTo(0,-230);X.lineTo(0,sy-30);X.stroke();spiderP(0,sy,.9*C(o.spider),{t})}
 X.restore()}
function calP(x,y,s=1,m=0,flip=0){const M=['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC'];X.save();X.translate(x,y);X.scale(s,s);
 const page=(mm,rot,dy,a)=>{X.save();X.translate(0,dy);X.rotate(rot);X.globalAlpha=a;cutout(()=>{X.fillStyle='#fff6e2';X.fillRect(-150,-10,300,330);X.fillStyle='#e85d3f';X.fillRect(-150,-10,300,90)},{d:6});
  X.fillStyle='#fff';X.font='900 64px Inter';X.textAlign='center';X.textBaseline='middle';X.fillText(M[mm%12],0,36);X.fillStyle='#2a1d14';
  for(let r=0;r<4;r++)for(let c=0;c<6;c++){X.fillStyle=(r*6+c)%7==1?'#3f9e8f':'rgba(42,29,20,.35)';X.fillRect(-126+c*44,110+r*50,30,30)}
  X.restore()};
 page(m+1,0,0,1);if(flip<1)page(m,flip*.9,flip*900,1-flip*.3);
 cutout(()=>{X.fillStyle='#6d4a33';X.fillRect(-160,-30,320,26);X.fillStyle='#2a1d14';X.beginPath();X.arc(0,-50,10,0,7);X.fill()},{d:4});X.restore()}
function barP(x,base,w,h,p,col,label,val){const hh=h*eo(C(p));cutout(()=>{X.fillStyle=col;X.beginPath();for(let i=0;i<=6;i++)X.lineTo(x-w/2+i*w/6,base-hh+(rnd(i+x)-.5)*6);X.lineTo(x+w/2,base);X.lineTo(x-w/2,base);X.closePath();X.fill()},{d:8});
 if(p>.3){X.fillStyle='#2a1d14';X.font='900 76px Inter';X.textAlign='center';X.textBaseline='alphabetic';X.fillText(val,x,base-hh-24)}
 X.fillStyle='#2a1d14';X.font="800 34px Inter,'Noto Color Emoji'";X.textAlign='center';label.split('\n').forEach((l,i)=>X.fillText(l,x,base+54+i*40))}
function parkStreetP(t,o={}){const d=o.dusk;{const g=X.createLinearGradient(0,0,0,1920);g.addColorStop(0,d?'#f2a36b':'#9fd0e8');g.addColorStop(1,d?'#f7d29a':'#d8eef6');X.fillStyle=g;X.fillRect(-300,-300,1700,2500)}if(d){X.fillStyle='#ffd38a';paperBlob(760,520,70,'#ffe3a0',3)}
 paperCloud(300+((pq(t)*20)%400),420,.8);
 cutout(()=>{[[80,'#c96b54'],[300,'#7b5ea7'],[520,'#3f9e8f'],[760,'#d9a521'],[980,'#c96b54']].forEach((h,i)=>{X.fillStyle=h[1];X.fillRect(h[0]-90,700,180,360);X.fillStyle='#5a3a2a';X.beginPath();X.moveTo(h[0]-110,700);X.lineTo(h[0],600);X.lineTo(h[0]+110,700);X.fill();X.fillStyle=d?'#ffe08a':'#e9f4fa';X.fillRect(h[0]-60,780,44,60);X.fillRect(h[0]+16,780,44,60)})},{d:7});
 paperStrip(1040,'#6fae5a',{seed:2,amp:18});
 [[160,1050],[640,1060],[1000,1040]].forEach((tr,i)=>cutout(()=>{X.fillStyle='#6d4a33';X.fillRect(tr[0]-14,tr[1]-160,28,170);paperBlob(tr[0],tr[1]-230,110,i%2?'#4f8a45':'#5f9e4e',i+3)},{d:7}));
 cutout(()=>{X.fillStyle='#e9d6b0';X.beginPath();X.moveTo(-200,1260);X.quadraticCurveTo(540,1180,1300,1250);X.lineTo(1300,1400);X.quadraticCurveTo(540,1320,-200,1420);X.fill()},{d:5});
 cutout(()=>{X.fillStyle='#2f3b46';X.fillRect(860,880,16,380);X.fillRect(830,870,76,20)},{d:5});if(d)glow(868,900,120,'255,220,140',.5);
 if(o.runner!=null)cutout(()=>sm(o.runner,1330,.62,Object.assign({t:pq(t),walk:pq(t)*1.8,eyes:'happy',brow:'up',mouth:'grin',look:[.6,0]},o.who||{})),{d:6})}
function hallP(t,o={}){const d=o.dusk,op=C(o.open||0);paperBg(d?'#e9b98c':'#f3dcc0',d?'#d9a273':'#ead0ad');
 // wallpaper stripes
 X.fillStyle=d?'rgba(140,80,40,.12)':'rgba(160,110,60,.10)';for(let i=0;i<12;i++)X.fillRect(-200+i*130,0,40,1500);
 // door frame + door (x 620..900)
 cutout(()=>{X.fillStyle='#fff6e2';X.fillRect(600,560,320,900)},{d:8});
 X.save();X.beginPath();X.rect(630,590,260,870);X.clip();if(o.outside){X.save();X.translate(630,590);X.scale(260/1080,870/1460);X.translate(0,-200);o.outside();X.restore()}else{X.fillStyle='#9fd0e8';X.fillRect(630,590,260,870)}X.restore();
 X.save();X.translate(630,590);X.scale(1-op*.82,1);cutout(()=>{X.fillStyle='#3f9e8f';X.fillRect(0,0,260,870);X.fillStyle='#2f7d70';X.fillRect(30,40,200,300);X.fillRect(30,420,200,380);X.fillStyle='#f2b134';X.beginPath();X.arc(225,470,14,0,7);X.fill();X.fillStyle='#e9f4fa';X.fillRect(70,80,120,200)},{d:6});X.restore();
 // coat hooks with coats
 cutout(()=>{X.fillStyle='#6d4a33';X.fillRect(150,640,330,22);[[200,'#c96b54'],[300,'#7b5ea7'],[410,'#d9a521']].forEach(c=>{X.fillStyle=c[1];X.beginPath();X.moveTo(c[0]-40,670);X.lineTo(c[0]+40,670);X.lineTo(c[0]+60,960);X.lineTo(c[0]-60,960);X.fill()})},{d:7});
 // framed picture swinging slightly
 cutout(()=>{X.save();X.translate(300,470);X.rotate(Math.sin(pq(t)*1.5)*.02);X.fillStyle='#6d4a33';X.fillRect(-90,-70,180,140);X.fillStyle='#9fd0e8';X.fillRect(-70,-50,140,100);paperBlob(-20,30,40,'#5f9e4e',2);X.fillStyle='#f2b134';X.beginPath();X.arc(40,-20,16,0,7);X.fill();X.restore()},{d:5});
 // floor
 X.fillStyle=d?'#a97a52':'#c99a68';X.fillRect(-200,1460,1500,700);X.fillStyle='rgba(80,50,25,.18)';for(let i=0;i<9;i++)X.fillRect(-200+i*180,1460,6,700);
 cutout(()=>{X.fillStyle='#6d4a33';X.fillRect(-200,1440,1500,26)},{d:4});
 // radiator + shoe rack (left), mat (in front of door)
 cutout(()=>{X.fillStyle='#e9eef2';X.beginPath();X.roundRect(120,1150,260,200,14);X.fill();X.fillStyle='#cfd8de';for(let k=0;k<6;k++)X.fillRect(145+k*40,1170,14,160)},{d:6});
 cutout(()=>{X.fillStyle='#b88a5c';X.beginPath();X.ellipse(760,1560,230,46,0,0,7);X.fill();X.fillStyle='#a67a4e';X.beginPath();X.ellipse(760,1560,180,32,0,0,7);X.fill()},{d:3});
 if(d)glow(760,650,260,'255,210,150',.25)}
// ---- kit v2026-12-12 (18:00 FF2 '335-year war', pipeline/examples/scilly_paper/): paper SEA set + island, sailing ship, cannon with a bird's nest, scroll, gull
// seaP(t,{dusk,hz}) layered paper sky + sun/moon + 4 bobbing wave strips (horizon y≈hz). Draw islands/ships BETWEEN layers with o.mid(t) (after the far strip).
function seaP(t,o={}){const d=o.dusk,hz=o.hz||980;paperBg(d?'#f2a76b':'#9fd3e6',d?'#f6d29a':'#dff0ec');
 cutout(()=>{X.fillStyle=d?'#ffe3a1':'#fff3c4';X.beginPath();X.arc(820,hz-260,86,0,7);X.fill()},{d:5});
 paperCloud(260+Math.sin(t*.2)*30,hz-520,.9);paperCloud(760+Math.sin(t*.17+2)*40,hz-640,.7);
 const lay=[[hz,'#3f8fb0',18,.6],[hz+120,'#327fa1',26,.9],[hz+300,'#28708f',34,1.2],[hz+520,'#1f5f7c',42,1.6]];
 lay.forEach((l,i)=>{if(i==1&&o.mid)o.mid(t);if(i==2&&o.mid2)o.mid2(t);paperStrip(l[0]+Math.sin(t*1.2+i)*8,l[1],{amp:l[2],seed:i*3+Math.floor(t*6)%2*.4,d:6+i*2})});
 if(o.front)o.front(t)}
// islandP(x,y,s,{t,light,lx}) lx = lighthouse x offset (default 120) a tiny rocky island with grass, a lighthouse (blinking lamp) and a palm-free scrubby tree; y = waterline
function islandP(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);const LX=o.lx==null?0:o.lx-120;
 cutout(()=>{paperBlob(0,10,260,'#8c7a63',7,18);paperBlob(-30,-40,210,'#5fa35a',3,16);X.fillStyle='#8c7a63';X.fillRect(-300,10,600,200)},{d:8});
 cutout(()=>{X.save();X.translate(LX,0);X.fillStyle='#fff6e2';X.beginPath();X.moveTo(90,-120);X.lineTo(150,-120);X.lineTo(140,-340);X.lineTo(100,-340);X.closePath();X.fill();
  X.fillStyle='#d9473a';X.fillRect(94,-200,52,30);X.fillRect(98,-280,44,26);X.fillStyle='#3a3a3a';X.fillRect(92,-370,56,34);X.fillStyle='#d9473a';X.beginPath();X.moveTo(86,-370);X.lineTo(120,-405);X.lineTo(154,-370);X.fill();X.restore()},{d:6});
 if(o.light!==0){const b=.5+.5*Math.sin(t*4);X.save();X.globalAlpha=.25+.5*b;glow(120+LX,-352,90,'255,240,170',.8);X.restore()}
 cutout(()=>{X.fillStyle='#6b4a30';X.fillRect(-150,-150,14,70);paperBlob(-143,-170,48,'#3f8a4a',2,12)},{d:5});X.restore()}
// shipP(x,y,s,{t,flag,flip,sail}) cut-out sailing ship bobbing on the waterline y; flag = 'nl' (red-white-blue) or '#col'
function shipP(x,y,s=1,o={}){const t=o.t||0,b=Math.sin(t*1.6)*6;X.save();X.translate(x,y+b);X.rotate(Math.sin(t*1.3)*.04);X.scale((o.flip?-1:1)*s,s);
 cutout(()=>{X.fillStyle='#7a4b2a';X.beginPath();X.moveTo(-200,-40);X.lineTo(200,-40);X.lineTo(150,40);X.lineTo(-160,40);X.closePath();X.fill();X.fillStyle='#5e381e';X.fillRect(-190,-40,380,14);
  for(let i=0;i<5;i++){X.fillStyle='#2a1a10';X.beginPath();X.arc(-120+i*60,0,9,0,7);X.fill()}},{d:7});
 cutout(()=>{X.fillStyle='#4a2e1a';X.fillRect(-8,-360,14,330);X.fillStyle='#fff6e2';const w=o.sail==null?1:o.sail,sw=Math.sin(t*2)*10;
  X.beginPath();X.moveTo(-120,-330);X.quadraticCurveTo(-30+sw,-260,-120,-90);X.lineTo(110,-90);X.quadraticCurveTo(190+sw,-220,110,-330);X.closePath();X.fill()},{d:6});
 const fl=o.flag||'nl';X.save();X.translate(6,-360);const wv=Math.sin(t*6)*6;const cols=fl=='nl'?['#ae1c28','#fff','#21468b']:[fl,fl,fl];
 cols.forEach((c,i)=>{X.fillStyle=c;X.beginPath();X.moveTo(0,i*16);X.lineTo(80,i*16+wv);X.lineTo(80,i*16+16+wv);X.lineTo(0,i*16+16);X.fill()});X.restore();X.restore()}
// cannonP(x,y,s,{nest,t,flowers}) old cut-out cannon on wheels; nest = a bird's nest in the barrel with a bobbing chick (= 'no shot fired')
function cannonP(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 cutout(()=>{X.save();X.rotate(-.22);X.fillStyle='#3d4148';X.beginPath();X.roundRect(-150,-50,270,90,40);X.fill();X.fillStyle='#2a2d33';X.beginPath();X.ellipse(120,-5,22,48,0,0,7);X.fill();X.restore();
  X.fillStyle='#7a4b2a';X.beginPath();X.arc(-50,40,58,0,7);X.fill();X.fillStyle='#5e381e';X.beginPath();X.arc(-50,40,16,0,7);X.fill()},{d:8});
 if(o.nest){X.save();X.rotate(-.22);X.translate(126,-6);cutout(()=>{X.fillStyle='#a87a45';X.beginPath();X.ellipse(10,-26,52,24,0,0,7);X.fill();X.strokeStyle='#7a5530';X.lineWidth=4;for(let i=0;i<6;i++){X.beginPath();X.arc(10,-26,30+i*4,3.3+i*.2,5.9-i*.1);X.stroke()}},{d:4});
  const hp=Math.abs(Math.sin(t*3))*10;X.fillStyle='#f5d56b';X.beginPath();X.arc(10,-58-hp,20,0,7);X.fill();X.fillStyle='#f08a24';X.beginPath();X.moveTo(26,-60-hp);X.lineTo(44,-55-hp);X.lineTo(26,-50-hp);X.fill();X.fillStyle='#151515';X.beginPath();X.arc(16,-64-hp,4,0,7);X.fill();X.restore()}
 X.restore()}
// scrollP(x,y,s,{text,signed:0..1,dust,rot}) parchment treaty; signed draws a signature line in ink
function scrollP(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 cutout(()=>{X.fillStyle='#f3e2b3';X.fillRect(-150,-190,300,380);X.fillStyle='#d9c08a';X.beginPath();X.roundRect(-170,-210,340,34,16);X.fill();X.beginPath();X.roundRect(-170,176,340,34,16);X.fill()},{d:7});
 txt(o.text||'PEACE',0,-110,46,'#5a3a1a',0,'900 ');X.strokeStyle='rgba(90,58,26,.35)';X.lineWidth=5;for(let i=0;i<5;i++){X.beginPath();X.moveTo(-110,-50+i*36);X.lineTo(110-(i%2)*40,-50+i*36);X.stroke()}
 const sg=C(o.signed||0);if(sg>0){X.strokeStyle='#1d2a6b';X.lineWidth=6;X.lineCap='round';X.beginPath();for(let i=0;i<=40*sg;i++){const u=i/40;X.lineTo(-100+u*200,140+Math.sin(u*18)*14*(1-u*.4))}X.stroke()}
 if(o.dust){X.globalAlpha=o.dust*.8;X.strokeStyle='#fff';X.lineWidth=2;for(let i=0;i<6;i++){X.beginPath();X.moveTo(150,-190);X.lineTo(150-i*26,-190+i*30);X.stroke()}X.globalAlpha=1}
 X.restore()}
// gullP(x,y,s,t) a flapping paper seagull
function gullP(x,y,s=1,t=0){const f=Math.sin(t*8)*.6;X.save();X.translate(x,y);X.scale(s,s);cutout(()=>{X.fillStyle='#fff';X.beginPath();X.ellipse(0,0,26,12,0,0,7);X.fill();
 X.save();X.rotate(-f);X.beginPath();X.moveTo(-4,-4);X.quadraticCurveTo(-30,-40,-62,-20);X.lineTo(-6,4);X.fill();X.restore();X.save();X.rotate(f);X.beginPath();X.moveTo(4,-4);X.quadraticCurveTo(30,-40,62,-20);X.lineTo(6,4);X.fill();X.restore();
 X.fillStyle='#f0a020';X.beginPath();X.moveTo(24,-2);X.lineTo(38,2);X.lineTo(24,5);X.fill()},{d:4});X.restore()}
