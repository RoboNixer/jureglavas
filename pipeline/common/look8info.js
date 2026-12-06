
// ================= LOOK 8: DATA INFOGRAPHIC (FUN FACT 2 history/business stories) — 2026-11-29 18:00 knight_info =================
// infoBg(t,{x0,x1,y0,y1,hue,sky}) blueprint world: navy gradient, minor/major grid, scrolling ticker tape, blinking skyline, drifting data dots
// infoRack(x,y,s,{t,n,st:'idle'|'upd'|'ok'|'old'|'bad',p}) server rack with blinking LEDs + status pill; infoTicker(x,y,v,{label,col,p}) screen-space money counter
// infoOrders(x,y,t,p,{n,spread}) BUY/SELL tags spraying out; infoTick(x,y,s,ok,p) check/cross badge; infoChip = docChip
// look3 props: router3(x,y,s,{t,on,mood}) home Wi-Fi router with a face; billCard3(x,y,s,{t,title,icon,paid,p,col}); loadWheel3(x,y,r,t)
const INFO_BG='#0d1b33',INFO_LN='rgba(120,190,255,.10)',INFO_LN2='rgba(120,190,255,.22)',INFO_G='#3ee08a',INFO_R='#ff4d5e',INFO_Y='#ffd23f',INFO_C='#7cd4ff';
function infoRnd(i){const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)}
function infoMoney(v){return '$'+Math.round(v).toString().replace(/\B(?=(\d{3})+(?!\d))/g,',')}
function infoBg(t,o={}){const x0=o.x0==null?-600:o.x0,x1=o.x1==null?1680:o.x1,y0=o.y0==null?-400:o.y0,y1=o.y1==null?2400:o.y1;
 const g=X.createLinearGradient(0,y0,0,y1);g.addColorStop(0,o.top||'#0a1428');g.addColorStop(.55,o.mid||INFO_BG);g.addColorStop(1,o.bot||'#13284a');X.fillStyle=g;X.fillRect(x0,y0,x1-x0,y1-y0);
 // far skyline (depth layer 1) with blinking windows
 X.save();X.globalAlpha=.55;for(let i=0;i<16;i++){const bw=90+infoRnd(i)*90,bh=260+infoRnd(i+9)*520,bx=x0+i*((x1-x0)/16),by=(o.sky||1500)-bh;X.fillStyle='#16305a';X.fillRect(bx,by,bw,bh+900);
  for(let wy=by+30;wy<by+bh;wy+=44)for(let wx=bx+14;wx<bx+bw-18;wx+=30){const on=infoRnd(i*97+wx*.3+wy*.7+Math.floor(t*.8+infoRnd(wx+wy)*5))>.62;if(on){X.fillStyle='rgba(255,214,120,.55)';X.fillRect(wx,wy,14,20)}}}X.restore();
 // grid (depth layer 2)
 X.lineWidth=2;X.strokeStyle=INFO_LN;X.beginPath();for(let x=Math.floor(x0/60)*60;x<x1;x+=60){X.moveTo(x,y0);X.lineTo(x,y1)}for(let y=Math.floor(y0/60)*60;y<y1;y+=60){X.moveTo(x0,y);X.lineTo(x1,y)}X.stroke();
 X.lineWidth=3;X.strokeStyle=INFO_LN2;X.beginPath();for(let x=Math.floor(x0/240)*240;x<x1;x+=240){X.moveTo(x,y0);X.lineTo(x,y1)}for(let y=Math.floor(y0/240)*240;y<y1;y+=240){X.moveTo(x0,y);X.lineTo(x1,y)}X.stroke();
 // drifting data dots
 for(let i=0;i<40;i++){const dx=x0+((infoRnd(i)*(x1-x0)+t*(20+infoRnd(i+3)*40))%(x1-x0)),dy=y0+infoRnd(i+7)*(y1-y0);X.globalAlpha=.25+.25*Math.sin(t*2+i);circ(dx,dy,3+infoRnd(i+1)*4,INFO_C,0)}X.globalAlpha=1;
 // ticker tape band (background life), drawn behind content
 if(o.tape!==0){const ty=o.tapeY||250;X.fillStyle='rgba(5,12,26,.75)';X.fillRect(x0,ty-34,x1-x0,68);X.font="800 34px Inter,monospace";X.textBaseline='middle';
  const items=['KCG ▼','SPY ▲','NYSE','VOL ▲','BID','ASK','09:31','ORDERS ▲'];let px=x0-((t*160)%600);for(let k=0;k<20;k++){const s=items[k%items.length];X.fillStyle=s.includes('▼')?INFO_R:(s.includes('▲')?INFO_G:'#9fb6d6');X.fillText(s,px,ty);px+=X.measureText(s).width+60}}
 // vignette
 const v=X.createRadialGradient(540,960,400,540,960,1400);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.45)');X.fillStyle=v;X.fillRect(x0,y0,x1-x0,y1-y0)}
function infoPill(x,y,text,col,p=1,fs=30){if(p<=0)return;X.save();X.translate(x,y);const k=eo(C(p));X.scale(k,k);X.font=`900 ${fs}px Inter,'Noto Color Emoji'`;const w=X.measureText(text).width+40;rr(-w/2,-fs*.85,w,fs*1.7,fs*.85,col,0);X.fillStyle=col==INFO_Y||col=='#fff'?'#151515':'#fff';X.textAlign='center';X.textBaseline='middle';X.fillText(text,0,2);X.restore()}
function infoRack(x,y,s=1,o={}){const t=o.t||0,st=o.st||'idle',p=o.p==null?1:o.p,bad=st=='bad';X.save();X.translate(x+(bad?Math.sin(t*60)*4:0),y);X.scale(s,s);
 X.globalAlpha=.35;X.fillStyle='#000';X.beginPath();X.ellipse(0,8,110,18,0,0,7);X.fill();X.globalAlpha=1;
 if(bad){X.save();X.globalAlpha=.35+.25*Math.sin(t*14);glow(0,-160,220,'255,70,90',.6);X.restore()}
 if(st=='ok')glow(0,-160,170,'62,224,138',.18);
 rr(-90,-330,180,330,14,'#1c2536',6);rr(-78,-318,156,306,8,'#2a3550',0);
 for(let u=0;u<6;u++){const uy=-305+u*49;rr(-70,uy,140,40,6,'#141b29',0);
  for(let l=0;l<4;l++){const blink=infoRnd(u*13+l*7+Math.floor(t*(bad?14:4+infoRnd(u+l)*6)))>.4;const c=bad?(blink?INFO_R:'#5a1520'):(st=='old'?(blink?'#ffb02e':'#4a3510'):(blink?(l%2?INFO_C:INFO_G):'#1d3a2c'));circ(-52+l*18,uy+20,5,c,0)}
  rr(20,uy+12,40,16,3,'#3a4560',0)}
 X.restore();
 const lab=o.n!=null?('#'+o.n):'';if(lab){X.save();X.font="800 30px Inter";X.fillStyle='#9fb6d6';X.textAlign='center';X.fillText(lab,x,y+46*s);X.restore()}
 const py=y-380*s;
 if(st=='upd'){rr(x-80*s,py-14,160*s,28,14,'#1c2536',0);rr(x-80*s,py-14,160*s*C(p),28,14,INFO_C,0)}
 else if(st=='ok')infoPill(x,py,'UPDATED ✓',INFO_G,p,26);
 else if(st=='old')infoPill(x,py,'OLD CODE',INFO_R,p,26);
 else if(st=='bad')infoPill(x,py,'⚠ OLD CODE',INFO_R,1,26)}
function infoOrders(x,y,t,p,o={}){if(p<=0)return;const n=o.n||26,sp=o.spread||520;for(let i=0;i<n;i++){const ph=((t*1.3+infoRnd(i))%1),a=-Math.PI/2+(infoRnd(i+5)-.5)*2.2,d=ph*sp*(.6+infoRnd(i+2)*.6);
  const ox=x+Math.cos(a)*d,oy=y+Math.sin(a)*d+ph*ph*260;X.save();X.globalAlpha=C(p)*(1-ph*.8);X.translate(ox,oy);X.rotate((infoRnd(i+8)-.5)*.8+ph*2);const buy=i%2==0;
  rr(-46,-20,92,40,10,buy?INFO_G:INFO_R,0);X.font="900 24px Inter";X.fillStyle='#fff';X.textAlign='center';X.textBaseline='middle';X.fillText(buy?'BUY':'SELL',0,1);X.restore()}}
function infoTicker(x,y,v,o={}){const p=o.p==null?1:o.p;if(p<=0)return;X.save();X.setTransform(1,0,0,1,0,0);X.translate(x,y);const k=eo(C(p));X.scale(k,k);
 rr(-330,-110,660,220,30,'rgba(8,14,28,.92)',0);X.strokeStyle=o.col||INFO_R;X.lineWidth=6;X.beginPath();X.roundRect(-330,-110,660,220,30);X.stroke();
 X.font="800 34px Inter";X.fillStyle='#9fb6d6';X.textAlign='center';X.textBaseline='middle';X.fillText(o.label||'LOSS',0,-62);
 let s=infoMoney(v)+(o.plus?'+':''),fs=92;X.font=`900 ${fs}px Inter`;while(X.measureText(s).width>600&&fs>40){fs-=4;X.font=`900 ${fs}px Inter`}X.fillStyle=o.col||INFO_R;X.fillText(s,0,26);X.restore()}
function infoTick(x,y,s,ok,p=1){if(p<=0)return;X.save();X.translate(x,y);const k=sp?sp(p*1.3,12,.45):eo(C(p));X.scale(s*k,s*k);circ(0,0,40,ok?INFO_G:INFO_R,0);X.strokeStyle='#fff';X.lineWidth=11;X.lineCap='round';X.beginPath();
 if(ok){X.moveTo(-18,2);X.lineTo(-5,16);X.lineTo(20,-14)}else{X.moveTo(-15,-15);X.lineTo(15,15);X.moveTo(15,-15);X.lineTo(-15,15)}X.stroke();X.restore()}
function infoChip(text,p){docChip(text,p)}
// ---- look3 home props ----
function loadWheel3(x,y,r,t){for(let i=0;i<10;i++){const a=i/10*Math.PI*2+t*6;X.globalAlpha=(i+1)/10;circ(x+Math.cos(a)*r,y+Math.sin(a)*r,r*.18,'#fff',0)}X.globalAlpha=1}
function router3(x,y,s=1,o={}){const t=o.t||0,on=!!o.on;X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.2;X.fillStyle='#000';X.beginPath();X.ellipse(0,6,130,16,0,0,7);X.fill();X.globalAlpha=1;
 // antennas (droop when dead)
 const dr=on?0:.35+Math.sin(t*2)*.04;[[-80,-1],[80,1]].forEach(([ax,sg])=>{X.save();X.translate(ax,-70);X.rotate(sg*(.18+dr));rr(-9,-130,18,130,9,'#2b2b33',5);circ(0,-132,12,'#2b2b33',5);X.restore()});
 rr(-130,-80,260,80,22,'#f7f7f4',6);rr(-130,-26,260,26,10,'#e3e3de',0);
 for(let i=0;i<4;i++){const c=on?(infoRnd(i+Math.floor(t*6))>.3?INFO_G:'#1d6a3f'):(i==0?(Math.sin(t*6)>0?INFO_R:'#6a1d27'):'#c9c9c4');circ(-70+i*30,-12,7,c,0)}
 // face
 const ey=-52;if(on){X.lineWidth=6;X.strokeStyle='#151515';X.lineCap='round';X.beginPath();X.arc(-34,ey+4,10,Math.PI*1.1,Math.PI*1.9);X.stroke();X.beginPath();X.arc(34,ey+4,10,Math.PI*1.1,Math.PI*1.9);X.stroke();X.beginPath();X.arc(0,ey+2,20,.2,Math.PI-.2);X.stroke()}
 else{circ(-34,ey,7,'#151515',0);circ(34,ey,7,'#151515',0);X.lineWidth=6;X.strokeStyle='#151515';X.lineCap='round';X.beginPath();X.arc(0,ey+22,16,Math.PI*1.15,Math.PI*1.85);X.stroke();X.beginPath();X.moveTo(-48,ey-18);X.lineTo(-22,ey-12);X.moveTo(48,ey-18);X.lineTo(22,ey-12);X.stroke();
  X.fillStyle='#7cc8ff';X.beginPath();X.ellipse(46,ey+10+((t*40)%30),5,8,0,0,7);X.fill()}
 X.restore();
 // wifi arcs above
 X.save();X.translate(x,y-150*s);X.lineCap='round';for(let k=0;k<3;k++){X.lineWidth=12*s;X.strokeStyle=on?`rgba(62,224,138,${.4+.6*((Math.sin(t*5-k)+1)/2)})`:'rgba(160,160,160,.45)';X.beginPath();X.arc(0,40*s,(26+k*26)*s,Math.PI*1.25,Math.PI*1.75);X.stroke()}
 if(!on){X.strokeStyle=INFO_R;X.lineWidth=12*s;X.beginPath();X.moveTo(-40*s,-50*s);X.lineTo(40*s,30*s);X.moveTo(40*s,-50*s);X.lineTo(-40*s,30*s);X.stroke()}
 X.restore()}
function billCard3(x,y,s=1,o={}){const p=o.p==null?1:o.p;if(p<=0)return;X.save();X.translate(x,y);const k=eo(C(p));X.scale(s*k,s*k);X.rotate(o.rot||0);
 X.globalAlpha=.25;rr(-96,-62,200,136,12,'#000',0);X.globalAlpha=1;rr(-100,-70,200,136,12,'#fffdf6',5);
 X.strokeStyle='#d8cfb8';X.lineWidth=4;X.beginPath();X.moveTo(-100,-70);X.lineTo(0,-10);X.lineTo(100,-70);X.stroke();
 X.font="44px 'Noto Color Emoji'";X.textAlign='center';X.textBaseline='middle';X.fillText(o.icon||'🧾',-50,22);
 X.font="900 26px Inter";X.fillStyle='#2a2a33';X.textAlign='left';X.fillText(o.title||'BILL',-18,24);
 X.restore();
 const sp2=o.stamp==null?1:o.stamp;if(sp2>0){X.save();X.translate(x+40*s,y-30*s);X.rotate(-.2);const kk=1+1.2*(1-eo(C(sp2)));X.scale(s*kk,s*kk);X.globalAlpha=C(sp2*2);
  const paid=o.paid!==false,col=paid?'#1f9d5a':INFO_R;X.strokeStyle=col;X.lineWidth=6;X.beginPath();X.roundRect(-70,-26,140,52,10);X.stroke();X.font="900 30px Inter";X.fillStyle=col;X.textAlign='center';X.textBaseline='middle';X.fillText(paid?'PAID':'UNPAID',0,2);X.restore()}}
// ---- v2 MAP INFOGRAPHIC kit (2026-11-30 18:00 FUN FACT 2, example pipeline/examples/cabbie_map/) ----
// infoMap(t,{p,route,ring,pins,cx,cy,w,h,label}): self-drawing blueprint city map (river, parks, ~90 streets drawn in order by p 0..1),
// a yellow route traced by `route` 0..1 with a black cab on its tip, a radius ring around the centre pin (ring 0..1, label).
// infoCab(x,y,s,rot): little black cab (top view). infoBrain(x,y,s,{t,p,grow,scan}): side-view brain, hippocampus glows + grows (grow 0..1).
// infoCount(x,y,v,label,p): big counter number with a caption under it (screen space).
const INFO_MAPS={};
function infoMapData(seed,w,h){const k=seed+'|'+w+'|'+h;if(INFO_MAPS[k])return INFO_MAPS[k];const S=[],R=(i)=>infoRnd(i*13.7+seed);
 const nx=9,ny=11,gx=w/nx,gy=h/ny,P=[];for(let j=0;j<=ny;j++){P[j]=[];for(let i=0;i<=nx;i++){P[j][i]=[-w/2+i*gx+(R(i*31+j)-.5)*gx*.5,-h/2+j*gy+(R(i+j*17)-.5)*gy*.5]}}
 for(let j=0;j<=ny;j++)for(let i=0;i<nx;i++)if(R(i*7+j*3)>.18)S.push([P[j][i],P[j][i+1],R(i+j*5)>.8?2:1]);
 for(let i=0;i<=nx;i++)for(let j=0;j<ny;j++)if(R(i*5+j*11)>.22)S.push([P[j][i],P[j+1][i],R(i*3+j)>.82?2:1]);
 for(let q=0;q<10;q++){const i=Math.floor(R(q*9)*nx),j=Math.floor(R(q*9+1)*ny);S.push([P[j][i],P[Math.min(ny,j+1)][Math.min(nx,i+1)],1])}
 S.sort((a,b)=>Math.hypot(a[0][0],a[0][1])-Math.hypot(b[0][0],b[0][1]));
 const route=[P[2][1],P[2][3],P[4][3],P[4][5],P[6][5],P[6][7],P[8][7],P[9][8]];
 return INFO_MAPS[k]={S,route,P}}
function infoCab(x,y,s=1,rot=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.globalAlpha=.35;rr(-34,-17,74,40,14,'#000',0);X.globalAlpha=1;
 rr(-38,-21,76,42,14,'#16161a',4);rr(-8,-17,22,34,6,'#5f7a99',0);rr(-30,-16,14,32,5,'#4a6280',0);rr(-6,-8,16,16,4,'#ffd23f',0);
 circ(34,-13,4,'#fff6c0',0);circ(34,13,4,'#fff6c0',0);circ(-36,-13,3,'#ff4d5e',0);circ(-36,13,3,'#ff4d5e',0);X.restore()}
function infoMap(t,o={}){const cx=o.cx||540,cy=o.cy||1000,w=o.w||800,h=o.h||900,p=o.p==null?1:o.p,D=infoMapData(o.seed||3,w,h);X.save();X.translate(cx,cy);
 rr(-w/2-30,-h/2-30,w+60,h+60,28,'#0f2342',6);X.save();X.beginPath();X.rect(-w/2-24,-h/2-24,w+48,h+48);X.clip();
 // parks + river (drawn first, fade in)
 X.globalAlpha=C(p*3)*.9;[[-.28,-.3,90,60],[.25,.2,110,70],[-.1,.36,70,50]].forEach(([a,b,rx,ry])=>{X.fillStyle='#1f4a3a';X.beginPath();X.ellipse(a*w,b*h,rx,ry,.3,0,7);X.fill()});
 X.strokeStyle='#2a6fb0';X.lineWidth=46;X.lineCap='round';X.beginPath();for(let i=0;i<=40;i++){const u=i/40,xx=-w/2-40+u*(w+80),yy=Math.sin(u*5.2+.6)*h*.12+h*.02;i?X.lineTo(xx,yy):X.moveTo(xx,yy)}X.stroke();
 X.strokeStyle='rgba(160,210,255,.35)';X.lineWidth=4;X.setLineDash([18,22]);X.lineDashOffset=-t*30;X.stroke();X.setLineDash([]);X.globalAlpha=1;
 // streets drawn in order
 const n=D.S.length,m=p*n;X.lineCap='round';for(let i=0;i<n&&i<m;i++){const [a,b,wd]=D.S[i],f=C(m-i);X.strokeStyle=wd>1?'#cfe3ff':'#7fa6d6';X.lineWidth=wd>1?9:5;X.beginPath();X.moveTo(a[0],a[1]);X.lineTo(lerp(a[0],b[0],f),lerp(a[1],b[1],f));X.stroke();
  if(f<1){glow(lerp(a[0],b[0],f),lerp(a[1],b[1],f),26,'190,230,255',.8)}}
 // ring around the centre
 if(o.ring>0){const rg=Math.min(w,h)*.42;X.strokeStyle='#ffd23f';X.lineWidth=7;X.setLineDash([22,16]);X.lineDashOffset=-t*40;X.beginPath();X.arc(0,0,rg,-Math.PI/2,-Math.PI/2+Math.PI*2*eo(C(o.ring)));X.stroke();X.setLineDash([]);
  X.globalAlpha=.10*C(o.ring);circ(0,0,rg,'#ffd23f',0);X.globalAlpha=1}
 // landmark pins pop in
 if(o.pins){for(let q=0;q<o.pins;q++){const pp=D.P[1+Math.floor(infoRnd(q*5)*9)][1+Math.floor(infoRnd(q*5+2)*7)];const k=C((p*1.2-q*.04));if(k>0){X.save();X.translate(pp[0],pp[1]);X.scale(k,k);circ(0,-14,10,q%3?'#ff8a3d':'#3ee08a',0);X.restore()}}}
 // route + cab
 if(o.route>0){const R=D.route,L=[];let tot=0;for(let i=1;i<R.length;i++){const d=Math.hypot(R[i][0]-R[i-1][0],R[i][1]-R[i-1][1]);L.push(d);tot+=d}
  let rem=tot*C(o.route),px=R[0][0],py=R[0][1],ang=0;X.strokeStyle='#ffd23f';X.lineWidth=12;X.beginPath();X.moveTo(px,py);
  for(let i=1;i<R.length&&rem>0;i++){const f=Math.min(1,rem/L[i-1]);px=lerp(R[i-1][0],R[i][0],f);py=lerp(R[i-1][1],R[i][1],f);ang=Math.atan2(R[i][1]-R[i-1][1],R[i][0]-R[i-1][0]);X.lineTo(px,py);rem-=L[i-1]}X.stroke();
  circ(R[0][0],R[0][1],14,'#3ee08a',0);infoCab(px,py,1.05,ang)}
 X.restore();
 // centre pin
 if(o.center!==0){X.save();const k=eo(C(p*2));X.scale(k,k);circ(0,-26,22,'#ff4d5e',0);circ(0,-26,8,'#fff',0);X.fillStyle='#ff4d5e';X.beginPath();X.moveTo(-14,-14);X.lineTo(14,-14);X.lineTo(0,10);X.fill();X.restore();
  if(o.label&&o.ring>.6)infoPill(0,64,o.label,'#ffd23f',C((o.ring-.6)/.3),30)}
 X.restore()}
function infoCount(x,y,v,label,p=1,col){if(p<=0)return;X.save();X.setTransform(1,0,0,1,0,0);X.translate(x,y);const k=eo(C(p));X.scale(k,k);
 const s=typeof v=='string'?v:Math.round(v).toString().replace(/\B(?=(\d{3})+(?!\d))/g,',');rr(-300,-92,600,184,36,'rgba(6,14,30,.88)',0);X.strokeStyle=col||INFO_Y;X.lineWidth=5;X.beginPath();X.roundRect(-300,-92,600,184,36);X.stroke();
 txt(s,0,-12,104,col||INFO_Y,0,'900 ');txt(label,0,62,36,'#cfe3ff',0,'800 ');X.restore()}
function infoBrain(x,y,s=1,o={}){const t=o.t||0,p=o.p==null?1:o.p,g=o.grow||0;if(p<=0)return;X.save();X.translate(x,y);X.scale(s*eo(C(p)),s*eo(C(p)));
 // scan rings behind
 for(let i=0;i<3;i++){const ph=((t*.6+i/3)%1);X.globalAlpha=(1-ph)*.35;X.strokeStyle=INFO_C;X.lineWidth=4;X.beginPath();X.arc(0,0,260+ph*160,0,7);X.stroke()}X.globalAlpha=1;
 // brainstem + cerebellum
 rr(30,90,60,180,30,'#e7a3b5',6);X.fillStyle='#e48fa6';X.strokeStyle='#1b1b1f';X.lineWidth=6;X.beginPath();X.ellipse(120,120,110,70,-.2,0,7);X.fill();X.stroke();
 X.strokeStyle='rgba(120,40,70,.45)';X.lineWidth=4;for(let i=0;i<4;i++){X.beginPath();X.ellipse(120,120,90-i*18,52-i*10,-.2,.3,2.8);X.stroke()}
 // cerebrum
 X.fillStyle='#f5b8c8';X.strokeStyle='#1b1b1f';X.lineWidth=7;X.beginPath();X.moveTo(-250,40);X.bezierCurveTo(-300,-120,-160,-250,0,-240);X.bezierCurveTo(170,-250,290,-140,260,20);X.bezierCurveTo(250,90,160,110,60,90);X.bezierCurveTo(-60,120,-210,130,-250,40);X.closePath();X.fill();X.stroke();
 // gyri
 X.save();X.clip();X.strokeStyle='rgba(150,60,90,.5)';X.lineWidth=5;for(let i=0;i<14;i++){const a=-230+i*36;X.beginPath();X.moveTo(a,-240);for(let k=0;k<8;k++)X.quadraticCurveTo(a+(k%2?30:-30),-200+k*45,a+(infoRnd(i*3+k)-.5)*30,-180+k*45);X.stroke()}
 const v=X.createRadialGradient(-60,-120,20,0,0,300);v.addColorStop(0,'rgba(255,255,255,.35)');v.addColorStop(1,'rgba(120,40,80,.25)');X.fillStyle=v;X.fillRect(-320,-280,640,420);X.restore();
 // hippocampus (seahorse curl), glows + grows
 const hs=1+g*.55;X.save();X.translate(20,20);X.scale(hs,hs);glow(0,0,110*(.6+g),'62,224,138',.35+.4*g+.08*Math.sin(t*5));
 X.strokeStyle=g>0?INFO_G:'#c06080';X.lineWidth=20;X.lineCap='round';X.beginPath();X.moveTo(-70,10);X.bezierCurveTo(-40,40,30,40,55,5);X.bezierCurveTo(70,-20,40,-40,25,-18);X.stroke();X.restore();
 X.restore()}

// 2026-12-06 18:00 FUN FACT 2 v3 (pipeline/examples/cardpen_info/)
// infoCert(x,y,s,{title,valid,day,p,expired:0..1,t}) a digital certificate document with a seal, a flip calendar ticking towards the expiry day, and an EXPIRED stamp
function infoCert(x,y,s=1,o={}){const p=o.p==null?1:o.p;if(p<=0)return;const t=o.t||0;X.save();X.translate(x,y);const k=eo(C(p));X.scale(s*k,s*k);
 X.globalAlpha=.35;rr(-300,-372,620,760,26,'#000',0);X.globalAlpha=1;rr(-310,-380,620,760,26,'#f7f3e8',6);
 X.strokeStyle='#c9b98a';X.lineWidth=4;rr(-286,-356,572,712,18,null,0);X.stroke();
 txt('🔒',0,-290,60,'#000',0,'');txt(o.title||'NETWORK CERTIFICATE',0,-210,34,'#1d2a40',0,'900 ');
 for(let i=0;i<4;i++){rr(-220,-150+i*40,440-(i%2)*80,14,7,'#d8d0bc',0)}
 txt('VALID UNTIL',0,60,28,'#6a6a6a',0,'800 ');
 // flip calendar
 const day=o.day||6;rr(-110,90,220,200,18,'#fff',5);rr(-110,90,220,60,18,'#e0453a',0);X.fillStyle='#e0453a';X.fillRect(-110,130,220,20);txt('DEC 2018',0,130,30,'#fff',0,'900 ');
 txt(String(day).padStart(2,'0'),0,248,110,'#151515',0,'900 ');
 // seal
 X.save();X.translate(220,250);X.rotate(t*.6);for(let i=0;i<16;i++){X.rotate(Math.PI/8);rr(-10,-62,20,24,4,'#e8b23a',0)}X.restore();circ(220,250,46,'#e8b23a',4);txt('✓',220,268,48,'#fff',0,'900 ');
 const e=C(o.expired||0);if(e>0){X.save();X.translate(0,-30);X.rotate(-.2);X.scale(lerp(2,1,eo(e)),lerp(2,1,eo(e)));X.globalAlpha=C(e*3);X.strokeStyle='#e0453a';X.lineWidth=12;rr(-250,-70,500,140,16,null,0);X.stroke();txt('EXPIRED',0,26,104,'#e0453a',0,'900 ');X.restore()}
 X.restore()}
// infoPhones(x,y,{cols,rows,gap,s,dead:0..1 wave,t}) a grid of phones whose signal bars die in a wave (left->right, top->bottom), red cross when dead
// infoPhones(x,y,{cols,rows,gap,s,dead:0..1 wave,t}) a grid of phones whose signal bars die in a wave (left->right, top->bottom), red cross when dead
function infoPhones(x,y,o={}){const c=o.cols||6,rw=o.rows||5,g=o.gap||120,s=o.s||1,t=o.t||0,d=o.dead||0;
 for(let j=0;j<rw;j++)for(let i=0;i<c;i++){const px=x+(i-(c-1)/2)*g,py=y+(j-(rw-1)/2)*g*1.45,idx=(i+j*1.3)/(c+rw*1.3),dead=d>idx;
  X.save();X.translate(px,py+Math.sin(t*2+i+j)*3);X.scale(s,s);rr(-34,-62,68,124,12,'#1b1b1f',4);rr(-27,-52,54,100,7,dead?'#2a2f3a':'#3a7fd0',0);
  if(!dead){for(let b=0;b<4;b++)rr(-18+b*10,-8-b*8,7,10+b*8,2,'#fff',0);txt('4G',0,30,18,'#fff',0,'900 ')}
  else{X.strokeStyle='#ff4d5e';X.lineWidth=7;X.lineCap='round';X.beginPath();X.moveTo(-14,-14);X.lineTo(14,14);X.moveTo(14,-14);X.lineTo(-14,14);X.stroke();txt('NO DATA',0,34,11,'#ff8a96',0,'900 ')}
  X.restore()}}
