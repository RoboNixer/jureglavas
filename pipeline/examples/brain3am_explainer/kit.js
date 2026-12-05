
// craft ladder 2026-12-05 13:00 (3 AM brain): nightRoom3(t,{dawn:0..1,moonX,clock,lamp}) moonlit bedroom that warms to morning (navy wall + star window + city skyline
//   with blinking lit windows + swaying curtains + wall frames + shelf with plant + rug; dawn 1 = peach wall, sunrise, birds), alarmClock3(x,y,s,{time,col,blink,t}) glowing LED clock,
//   cymbals3(x,y,s,{rot,clash}) brass cymbal for holdL/holdR, clang3(x,y,p) 'CLANG!' burst, nightcap3(hx,hy,s,{col,t}) droopy striped cap with pompom (hx,hy = head centre).
function hexmix3(a,b,k){const pa=parseInt(a.slice(1),16),pb=parseInt(b.slice(1),16);const m=(sh)=>Math.round(lerp((pa>>sh)&255,(pb>>sh)&255,k));return '#'+((1<<24)|(m(16)<<16)|(m(8)<<8)|m(0)).toString(16).slice(1)}
function alarmClock3(x,y,s=1,o={}){const t=o.t||0,col=o.col||'#ff4d4d',on=o.blink?(Math.sin(t*6)>-.2):1;X.save();X.translate(x,y);X.scale(s,s);
 gshadow(0,70,150,.25);rr(-150,-70,300,140,30,'#2a2d3a',7);rr(-128,-50,256,100,16,'#0b0c12',4);
 if(o.glow!==0)glow(0,0,260,'255,80,80',.22);
 X.font="900 78px 'Inter Display',Inter";X.textAlign='center';X.textBaseline='middle';X.fillStyle=col;X.shadowColor=col;X.shadowBlur=18;
 const tm=o.time||'03:12';X.fillText(on?tm:tm.replace(':',' '),0,4);X.shadowBlur=0;
 circ(-110,74,14,'#2a2d3a',5);circ(110,74,14,'#2a2d3a',5);X.restore()}
function cymbals3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 const g=X.createRadialGradient(-20,-10,10,0,0,120);g.addColorStop(0,'#fff3b0');g.addColorStop(.5,'#e8b84a');g.addColorStop(1,'#b07d22');
 X.fillStyle=g;X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.ellipse(0,0,110,34,0,0,7);X.fill();X.stroke();
 X.strokeStyle='rgba(120,80,20,.45)';X.lineWidth=3;for(const r of[80,55,30]){X.beginPath();X.ellipse(0,0,r,r*.31,0,0,7);X.stroke()}
 circ(0,-6,16,'#c99a3a',5);X.restore()}
function clang3(x,y,p,txt0){if(p<=0||p>=1)return;X.save();const k=eo(p);X.globalAlpha=1-C((p-.6)/.4);
 X.strokeStyle='#ffe14d';X.lineWidth=10;X.lineCap='round';for(let i=0;i<10;i++){const a=i/10*Math.PI*2+.2,r0=60+k*60,r1=r0+70*k;X.beginPath();X.moveTo(x+Math.cos(a)*r0,y+Math.sin(a)*r0);X.lineTo(x+Math.cos(a)*r1,y+Math.sin(a)*r1);X.stroke()}
 X.translate(x,y-150*k);X.rotate(-.12);X.scale(lerp(.5,1.1,k),lerp(.5,1.1,k));txt(txt0||'CLANG!',0,0,96,'#ffe14d',16);X.restore()}
function nightcap3(hx,hy,s=1,o={}){const t=o.t||0,col=o.col||'#5b6cff';X.save();X.translate(hx,hy);X.scale(s,s);
 const sw=Math.sin(t*2)*10;X.fillStyle=col;X.strokeStyle='#151515';X.lineWidth=8;X.beginPath();X.moveTo(-190,-80);X.quadraticCurveTo(-60,-330,120,-300);X.quadraticCurveTo(230+sw,-270,250+sw,-150);X.quadraticCurveTo(120,-220,190,-80);X.quadraticCurveTo(0,-130,-190,-80);X.closePath();X.fill();X.stroke();
 X.save();X.clip();X.strokeStyle='rgba(255,255,255,.55)';X.lineWidth=26;for(let k=-3;k<4;k++){X.beginPath();X.moveTo(k*90-60,-60);X.lineTo(k*90+90,-330);X.stroke()}X.restore();
 rr(-205,-110,410,56,28,'#ffffff',8);circ(256+sw,-140,34,'#ffffff',7);X.restore()}
function nightRoom3(t,o={}){const d=C(o.dawn||0);
 const w1=hexmix3('#141c44','#ffd7b0',d),w2=hexmix3('#202a5e','#f6b996',d);
 const g=X.createLinearGradient(0,0,0,1450);g.addColorStop(0,w1);g.addColorStop(1,w2);X.fillStyle=g;X.fillRect(-1500,-1500,4200,2960);
 // wallpaper dots
 X.fillStyle=`rgba(255,255,255,${lerp(.05,.12,d)})`;for(let i=0;i<120;i++){const xx=-200+(i%15)*100+((i/15|0)%2)*50,yy=120+(i/15|0)*160;X.beginPath();X.arc(xx,yy,6,0,7);X.fill()}
 // window (x 620..960, y 360..900)
 const WX=620,WY=360,WW=340,WH=540;
 const sg=X.createLinearGradient(0,WY,0,WY+WH);sg.addColorStop(0,hexmix3('#0b1030','#7fc4ff',d));sg.addColorStop(1,hexmix3('#28306a','#ffd08a',d));
 X.save();X.beginPath();X.roundRect(WX,WY,WW,WH,18);X.clip();X.fillStyle=sg;X.fillRect(WX,WY,WW,WH);
 if(d<1){X.globalAlpha=1-d;for(let i=0;i<26;i++){const sx=WX+rnd(i+3)*WW,sy=WY+rnd(i+9)*WH*.6,tw=.5+.5*Math.sin(t*3+i*1.7);circ(sx,sy,2+tw*2.5,'#fff8d0',0)}
  glow(WX+250,WY+120,170,'255,250,210',.5);circ(WX+250,WY+120,46,'#fff6d6',0);circ(WX+268,WY+108,40,hexmix3('#0b1030','#7fc4ff',d),0);X.globalAlpha=1}
 if(d>0){X.globalAlpha=d;glow(WX+90,WY+WH-150,260,'255,200,120',.7);circ(WX+90,WY+WH-130,60,'#ffe28a',0);
  for(let b=0;b<3;b++){const bx=WX+((t*60+b*120)%(WW+80))-40,by=WY+150+b*40+Math.sin(t*4+b)*8;X.strokeStyle='#2a2a2a';X.lineWidth=4;X.beginPath();X.moveTo(bx-14,by);X.quadraticCurveTo(bx-6,by-10,bx,by);X.quadraticCurveTo(bx+6,by-10,bx+14,by);X.stroke()}X.globalAlpha=1}
 // skyline
 const bc=hexmix3('#121633','#9a7fa6',d);for(let i=0;i<8;i++){const bx=WX-10+i*46,bh=120+rnd(i+20)*190,by=WY+WH-bh;X.fillStyle=bc;X.fillRect(bx,by,44,bh);
  for(let r=0;r<6;r++)for(let c=0;c<2;c++){const lit=rnd(i*13+r*3+c)>.55&&(Math.sin(t*.7+i+r)>-.6);if(lit&&by+20+r*30<WY+WH){X.fillStyle=`rgba(255,214,120,${lerp(.9,.25,d)})`;X.fillRect(bx+8+c*18,by+16+r*30,10,14)}}}
 X.restore();
 rr(WX,WY,WW,WH,18,null,10);line([[WX+WW/2,WY],[WX+WW/2,WY+WH]],9,'#e9e2d6');line([[WX,WY+WH*.48],[WX+WW,WY+WH*.48]],9,'#e9e2d6');rr(WX-24,WY+WH-6,WW+48,30,10,'#e9e2d6',7);
 // curtains
 const cc=hexmix3('#3d4aa0','#e8735a',d);for(const side of[-1,1]){const cx=side<0?WX-40:WX+WW+40,sw=Math.sin(t*1.3+side)*14;X.fillStyle=cc;X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(cx-60*side*-1,WY-60);X.lineTo(cx+60*side*-1,WY-60);X.quadraticCurveTo(cx+30*side*-1+sw,WY+300,cx+70*side*-1+sw*1.5,WY+WH+70);X.lineTo(cx-50*side*-1+sw,WY+WH+70);X.quadraticCurveTo(cx-40*side*-1,WY+260,cx-60*side*-1,WY-60);X.closePath();X.fill();X.stroke()}
 line([[WX-130,WY-60],[WX+WW+130,WY-60]],12,'#8a6a4a');
 // frames + shelf with plant (left wall)
 rr(150,430,170,210,10,'#f2e6d0',7);X.fillStyle=hexmix3('#3b6f8f','#8fd0e6',d);X.fillRect(170,450,130,170);path(()=>{X.moveTo(170,620);X.lineTo(225,520);X.lineTo(260,580);X.lineTo(300,500);X.lineTo(300,620);X.closePath()},hexmix3('#2d5a3c','#5aa86a',d),0);
 rr(360,470,110,140,10,'#f2e6d0',7);circ(415,530,28,hexmix3('#c06070','#ff9aa8',d),0);
 rr(140,770,420,26,8,'#9a6a40',6);alarmClock3(420,700,.62,{t,time:o.clock||'03:12',blink:o.blink,glow:d<.5?1:0,col:d>.5?'#ff8a5a':'#ff4d4d'});
 rr(205,690,70,80,14,'#d96a4a',6);for(let k=0;k<5;k++){const a=-1.9+k*.45+Math.sin(t*1.5+k)*.05;ell(240+Math.cos(a)*45,670+Math.sin(a)*45,30,14,'#4caf6a',5,a)}
 // floor + rug
 const fg=X.createLinearGradient(0,1450,0,1950);fg.addColorStop(0,hexmix3('#2a2140','#c08a62',d));fg.addColorStop(1,hexmix3('#1a1530','#a06e4c',d));X.fillStyle=fg;X.fillRect(-1500,1450,4200,1500);
 line([[-1500,1452],[2700,1452]],8,'#151515');ell(560,1720,470,90,hexmix3('#5a4a8a','#e7b25a',d),7);ell(560,1720,380,66,null,4);
 // moonlight / sunlight patch from the window
 X.save();X.globalCompositeOperation='screen';X.globalAlpha=lerp(.10,.22,d);X.fillStyle=d>.5?'#ffd28a':'#9ab6ff';X.beginPath();X.moveTo(WX,WY+WH);X.lineTo(WX+WW,WY+WH);X.lineTo(WX+WW-120,1900);X.lineTo(WX-360,1900);X.closePath();X.fill();X.restore()}
