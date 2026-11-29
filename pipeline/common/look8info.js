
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
