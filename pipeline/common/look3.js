// ================= LOOK v3 "ILLUSTRATED" (owner 2026-11-13: clean storybook-cartoon look like the top stickman-allegory channels) =================
// Loaded after toonlib.js + look2.js. Big round-head stickmen with huge expressive eyes, thin long limbs, mitten hands,
// soft painted backgrounds with depth blur, and a white top LABEL card that names what the scene is about.
// NEVER copy another channel's characters: our cast = YOU (white head, one hair curl), HER (white head, bun + lashes), MEMO (the Memopai mascot), plus props.

// ---------- character ----------
// craft ladder 2026-11-19 18:00: kneeL/kneeR (deg) bend the knees; side-view SIT = {legL:82,kneeL:82,legR:-82,kneeR:-82} (hip at y-340*s, put y = seat top + 340*s; flip mirrors)
// sm(x,y,s,o): feet at (x,y). Height ~1000*s px. o: col (head/body fill, default white head + black limbs), limb (limb colour), out (outline),
//  armL/armR (deg from straight down; 90 = sideways, 160 = up), bendL/bendR (elbow deg), legL/legR (deg), walk (time -> walk cycle), crawl:1 (on all fours),
//  look:[lx,ly] (-1..1 pupils), lid (0..1 upper eyelid, .45 = smug/tired), brow:'worried'|'angry'|'up'|'smug'|'flat'|'sad', mouth:'smile'|'smirk'|'frown'|'o'|'open'|'tongue'|'grin'|'wavy'|'flat',
//  eyes:'wide'|'closed'|'happy'|'wink'|'dizzy', sweat, blush, tear, hair:'curl'|'bun'|'spike', hairc, lashes, flip, tilt (deg head tilt), lean (deg body), holdR/holdL(fn(hx,hy) in WORLD coords, drawn on top), talk (time -> mouth flaps)
function sm(x,y,s,o={}){const t=o.t||0,OUT=o.out||'#151515',col=o.col||'#ffffff',limb=o.limb||(o.col?o.col:(o.pj?(o.pj===1?'#9fc0ec':o.pj):OUT)),fl=o.flip?-1:1;
 const w=o.walk;const ph=w!=null?Math.sin(w*9):0;const bob=w!=null?Math.abs(Math.cos(w*9))*14:0;const br=Math.sin(t*2.2)*4;
 const P=(lx,ly)=>[x+lx*s*fl,y+ly*s];const hands={};
 X.save();X.lineCap='round';X.lineJoin='round';
 // shadow
 if(!o.noshadow){X.save();X.globalAlpha=.22;X.fillStyle='#1a1020';X.beginPath();X.ellipse(x,y+6*s,170*s,26*s,0,0,7);X.fill();X.restore();}
 const LW=(o.pj?24:17)*s,limbStroke=(pts)=>{if(o.col||o.pj){X.strokeStyle=OUT;X.lineWidth=LW+9*s;poly(pts);}X.strokeStyle=limb;X.lineWidth=LW;poly(pts)};
 const poly=(pts)=>{X.beginPath();X.moveTo(...P(...pts[0]));for(let i=1;i<pts.length;i++)X.lineTo(...P(...pts[i]));X.stroke()};
 const lean=(o.lean||0)*Math.PI/180;
 let hipY=-340-bob*.3,neckY=-650-bob+br*.3;const nx=Math.sin(lean)*310;
 if(o.crawl){hipY=-280;neckY=-390;}
 const hip=o.crawl?[-140,hipY]:[0,hipY],neck=o.crawl?[170,neckY]:[nx,neckY];
 // legs
 const leg=(d,a,bend)=>{const A=(a)*Math.PI/180;const kx=hip[0]+d*14+Math.sin(A)*d*170,ky=hip[1]+Math.cos(A)*170;const B=(a-(bend||0))*Math.PI/180;const fx=kx+Math.sin(B)*d*170,fy=Math.min(-4,ky+Math.cos(B)*170);
  limbStroke([[hip[0]+d*12,hip[1]],[kx,ky],[fx,fy]]);const[sx,sy]=P(fx+d*20,fy+6);X.save();X.translate(sx,sy);X.rotate(fl*d*.08);X.fillStyle=o.col?OUT:OUT;X.beginPath();X.ellipse(0,0,46*s,21*s,0,0,7);X.fill();if(o.col){X.fillStyle=limb;X.beginPath();X.ellipse(0,-2*s,38*s,14*s,0,0,7);X.fill()}X.restore()};
 if(o.crawl){const cw=Math.sin(t*6)*14;limbStroke([[-140,-280],[-30+cw,-30],[-330+cw,-24]]);limbStroke([[-140,-280],[-90-cw,-30],[-400-cw,-24]]);X.fillStyle=OUT;for(const fx of[-350+cw,-420-cw]){const[a,b]=P(fx,-20);X.beginPath();X.ellipse(a,b,40*s,18*s,0,0,7);X.fill()}}
 else{leg(-1,(o.legL!=null?o.legL:6)+ph*26,o.kneeL!=null?o.kneeL:(w!=null?Math.max(0,ph)*30:0));leg(1,(o.legR!=null?o.legR:6)-ph*26,o.kneeR!=null?o.kneeR:(w!=null?Math.max(0,-ph)*30:0))}
 // body
 limbStroke([hip,o.crawl?[10,-350]:[nx*.5,(hipY+neckY)/2],neck]);
 // craft ladder 2026-12-01 10:00: o.sheep = school-play sheep costume on the torso: 1 = HOMEMADE (white bath mat + glued cotton balls, crooked), 2 = proper fluffy fleece
 if(o.sheep&&!o.crawl){X.save();const[cx,cy]=P(nx*.4,(hipY+neckY)/2+20);X.translate(cx,cy);X.scale(s,s);
  if(o.sheep===1){X.rotate(-.08);X.scale(1.25,1.15);rr(-120,-170,240,330,22,'#f4f1ea',8);X.strokeStyle='rgba(150,140,120,.45)';X.lineWidth=3;for(let i=-100;i<110;i+=14){X.beginPath();X.moveTo(i,-160);X.lineTo(i+4,150);X.stroke()}
   rr(-120,128,240,30,8,'#7fb0d9',0);X.fillStyle='#fff';X.strokeStyle='#cfc7b8';X.lineWidth=3;const n=o.balls==null?24:o.balls;for(let k=0;k<n;k++){const bx=-95+rnd(k*7+1)*190,by=-140+rnd(k*5+2)*260;X.beginPath();X.arc(bx,by,15+rnd(k)*7,0,7);X.fill();X.stroke()}
   X.fillStyle='#e8f0ff';X.font="900 30px Inter";X.textAlign='center';X.fillStyle='#5c7fa8';X.fillText('BATH',0,150);}
  else{X.fillStyle='#fffaf0';X.strokeStyle='#d9cfbf';X.lineWidth=5;for(let k=0;k<22;k++){const a=k/22*Math.PI*2,rx=Math.cos(a)*110,ry=Math.sin(a)*165;X.beginPath();X.arc(rx,ry,48,0,7);X.fill();X.stroke()}X.beginPath();X.ellipse(0,0,120,170,0,0,7);X.fill();
   X.globalAlpha=.4;for(let k=0;k<10;k++){X.beginPath();X.arc(-70+rnd(k*3)*140,-120+rnd(k*9)*240,22,0,7);X.stroke()}X.globalAlpha=1}
  X.restore()}
 // craft ladder 2026-11-17: o.dress (colour) = A-line dress over the body; o.bow (colour) = bow tie at the neck
 if(o.dress&&!o.crawl){const d1=P(neck[0]-46,neck[1]+40),d2=P(neck[0]+46,neck[1]+40),d3=P(hip[0]+150,hip[1]+190),d4=P(hip[0]-150,hip[1]+190);X.fillStyle=o.dress;X.strokeStyle=OUT;X.lineWidth=8*s;X.beginPath();X.moveTo(...d1);X.lineTo(...d2);X.quadraticCurveTo(...P(hip[0]+70,hip[1]-40),...d3);X.quadraticCurveTo(...P(hip[0],hip[1]+215),...d4);X.quadraticCurveTo(...P(hip[0]-70,hip[1]-40),...d1);X.fill();X.stroke();X.fillStyle='rgba(0,0,0,.06)';X.beginPath();X.moveTo(...P(hip[0]+20,hip[1]-60));X.lineTo(...d3);X.quadraticCurveTo(...P(hip[0]+60,hip[1]+205),...P(hip[0]+40,hip[1]+200));X.fill()}
// craft ladder 2026-12-04 22:00: o.tutu (colour) = layered ballet tutu at the hips (3 frilly tulle layers + waistband), wear over o.tee
 if(o.tutu&&!o.crawl){const tc=o.tutu===1?'#ff8fc8':o.tutu;X.save();const[hx,hy]=P(hip[0],hip[1]+10);X.translate(hx,hy);X.scale(s,s);X.lineJoin='round';
  for(let L=0;L<3;L++){const w=250-L*40,yy=L*-14,dy=54-L*9;X.fillStyle=L%2?'#ffd1ea':tc;X.strokeStyle=OUT;X.lineWidth=6;X.beginPath();X.moveTo(-w*.45,yy-20);
   for(let k=0;k<=12;k++){const a=k/12,px=lerp(-w,w,a),py=yy+dy+(k%2?14:-6)+Math.sin(t*6+k)*3;X.lineTo(px,py)}X.lineTo(w*.45,yy-20);X.closePath();X.fill();X.stroke()}
  rr(-92,-40,184,30,14,'#ff5c9e',6);X.fillStyle='rgba(255,255,255,.7)';for(let k=0;k<6;k++){X.beginPath();X.arc(-140+k*56,30+(k%2)*10,4,0,7);X.fill()}X.restore()}
// craft ladder 2026-11-19: o.pj (true or colour) = striped pyjama top (neck to below the hip, pocket, collar) + thick pale sleeves/legs
 if(o.pj&&!o.crawl){const pc=o.pj===1?'#9fc0ec':o.pj;const a=P(neck[0]-70,neck[1]+20),b=P(neck[0]+70,neck[1]+20),c=P(hip[0]+95,hip[1]+70),d=P(hip[0]-95,hip[1]+70);X.save();X.fillStyle=pc;X.strokeStyle=OUT;X.lineWidth=8*s;X.beginPath();X.moveTo(...a);X.lineTo(...b);X.lineTo(...c);X.lineTo(...d);X.closePath();X.fill();X.save();X.clip();X.strokeStyle='rgba(255,255,255,.8)';X.lineWidth=12*s;for(let k=-4;k<=4;k++){X.beginPath();X.moveTo(...P(neck[0]+k*30,neck[1]));X.lineTo(...P(hip[0]+k*40,hip[1]+90));X.stroke()}X.restore();X.beginPath();X.moveTo(...a);X.lineTo(...b);X.lineTo(...c);X.lineTo(...d);X.closePath();X.stroke();
  X.fillStyle='#ffffff';X.beginPath();X.moveTo(...P(neck[0]-46,neck[1]+16));X.lineTo(...P(neck[0],neck[1]+70));X.lineTo(...P(neck[0]+46,neck[1]+16));X.closePath();X.fill();X.stroke();
  for(let k=0;k<3;k++){const[bx,by]=P(neck[0]+(hip[0]-neck[0])*(.3+k*.25),neck[1]+(hip[1]-neck[1])*(.3+k*.25)+40);X.beginPath();X.arc(bx,by,7*s,0,7);X.fillStyle='#fff';X.fill();X.stroke()}X.restore()}
// craft ladder 2026-11-19 22:00: o.num with o.tee = football shirt (big shirt number instead of star + TOUR)
// craft ladder 2026-11-19 16:00: o.tee (colour) = band/tour T-shirt (crew neck, short sleeves, big star print, 'TOUR' text)
 // craft ladder 2026-11-19 18:00: o.overalls (colour) = work overalls (bib + straps + pocket), e.g. the school janitor
 if(o.overalls&&!o.crawl){const oc=o.overalls===1?'#3f6fb0':o.overalls;X.save();X.fillStyle=oc;X.strokeStyle=OUT;X.lineWidth=8*s;const q=(a,b)=>P(a,b);
  X.beginPath();X.moveTo(...q(neck[0]-62,neck[1]+120));X.lineTo(...q(neck[0]+62,neck[1]+120));X.lineTo(...q(hip[0]+86,hip[1]+60));X.lineTo(...q(hip[0]-86,hip[1]+60));X.closePath();X.fill();X.stroke();
  X.lineWidth=14*s;X.beginPath();X.moveTo(...q(neck[0]-52,neck[1]+125));X.lineTo(...q(neck[0]-70,neck[1]+20));X.moveTo(...q(neck[0]+52,neck[1]+125));X.lineTo(...q(neck[0]+70,neck[1]+20));X.strokeStyle=oc;X.stroke();
  X.lineWidth=6*s;X.strokeStyle=OUT;const[px,py]=q((neck[0]+hip[0])/2,(neck[1]+hip[1])/2+40);X.beginPath();X.rect(px-34*s,py-26*s,68*s,52*s);X.stroke();
  X.fillStyle='#ffd23f';for(const d of[-1,1]){const[bx,by]=q(neck[0]+d*52,neck[1]+128);X.beginPath();X.arc(bx,by,10*s,0,7);X.fill();X.stroke()}X.restore()}
 if(o.tee&&!o.crawl){const tc=o.tee===1?'#7a3fd0':o.tee;const a=P(neck[0]-78,neck[1]+18),b=P(neck[0]+78,neck[1]+18),c=P(hip[0]+88,hip[1]+40),d=P(hip[0]-88,hip[1]+40);X.save();X.fillStyle=tc;X.strokeStyle=OUT;X.lineWidth=8*s;
  X.beginPath();X.moveTo(...a);X.lineTo(...P(neck[0]-128,neck[1]+70));X.lineTo(...P(neck[0]-100,neck[1]+110));X.lineTo(...P(neck[0]-74,neck[1]+92));X.lineTo(...d);X.lineTo(...c);X.lineTo(...P(neck[0]+74,neck[1]+92));X.lineTo(...P(neck[0]+100,neck[1]+110));X.lineTo(...P(neck[0]+128,neck[1]+70));X.lineTo(...b);X.closePath();X.fill();X.stroke();
  X.beginPath();X.arc(...P(neck[0],neck[1]+14),30*s,0.1*Math.PI,0.9*Math.PI);X.stroke();
  const[cx,cy]=P((neck[0]+hip[0])/2,(neck[1]+hip[1])/2+20);
  if(o.num!=null){X.font=`900 ${92*s}px Inter`;X.textAlign='center';X.textBaseline='middle';X.lineWidth=10*s;X.strokeStyle=OUT;X.strokeText(String(o.num),cx,cy+10*s);X.fillStyle='#fff';X.fillText(String(o.num),cx,cy+10*s);X.restore()}
  else{X.fillStyle='#ffd23f';X.beginPath();for(let k=0;k<10;k++){const ang=-Math.PI/2+k*Math.PI/5,rad=(k%2?20:46)*s;X.lineTo(cx+Math.cos(ang)*rad,cy+Math.sin(ang)*rad)}X.closePath();X.fill();X.lineWidth=5*s;X.stroke();
  X.font=`900 ${26*s}px Inter`;X.fillStyle='#fff';X.textAlign='center';X.textBaseline='middle';X.fillText('TOUR',cx,cy+66*s);X.restore()}}
// craft ladder 2026-11-18: o.towel (colour) = bath towel wrapped round the waist (with stripe + tucked corner)
 if(o.towel&&!o.crawl){const tc=o.towel===1?'#5aa9e6':o.towel;const a=P(hip[0]-78,hip[1]-70),b=P(hip[0]+78,hip[1]-70),c=P(hip[0]+92,hip[1]+120),d=P(hip[0]-92,hip[1]+120);X.fillStyle=tc;X.strokeStyle=OUT;X.lineWidth=8*s;X.beginPath();X.moveTo(...a);X.lineTo(...b);X.lineTo(...c);X.lineTo(...d);X.closePath();X.fill();X.stroke();X.strokeStyle='rgba(255,255,255,.75)';X.lineWidth=10*s;X.beginPath();X.moveTo(...P(hip[0]-86,hip[1]+88));X.lineTo(...P(hip[0]+86,hip[1]+88));X.stroke();X.strokeStyle=OUT;X.lineWidth=6*s;X.beginPath();X.moveTo(...P(hip[0]+40,hip[1]-70));X.lineTo(...P(hip[0]+55,hip[1]+40));X.stroke()}
 if(o.bow&&!o.crawl){const[bx,by]=P(neck[0],neck[1]+18);X.save();X.translate(bx,by);X.scale(s,s);X.fillStyle=o.bow;X.strokeStyle=OUT;X.lineWidth=6;for(const d of[-1,1]){X.beginPath();X.moveTo(0,0);X.lineTo(d*46,-24);X.lineTo(d*46,24);X.closePath();X.fill();X.stroke()}X.beginPath();X.arc(0,0,11,0,7);X.fill();X.stroke();X.restore()}
// craft ladder 2026-11-23: o.jumper (colour) = school jumper (V-neck with white shirt collar, ribbed hem + cuffs, thick sleeves over the arms)
 if(o.jumper&&!o.crawl){const jc=o.jumper===1?'#2f4f8a':o.jumper;X.save();X.fillStyle=jc;X.strokeStyle=OUT;X.lineWidth=8*s;const a=P(neck[0]-84,neck[1]+22),b=P(neck[0]+84,neck[1]+22),c=P(hip[0]+92,hip[1]+60),d=P(hip[0]-92,hip[1]+60);
  X.beginPath();X.moveTo(...a);X.lineTo(...b);X.lineTo(...c);X.lineTo(...d);X.closePath();X.fill();X.stroke();
  X.fillStyle='rgba(0,0,0,.18)';X.beginPath();X.moveTo(...P(hip[0]-92,hip[1]+22));X.lineTo(...P(hip[0]+92,hip[1]+22));X.lineTo(...c);X.lineTo(...d);X.closePath();X.fill();
  X.strokeStyle='rgba(0,0,0,.25)';X.lineWidth=4*s;for(let k=-4;k<=4;k++){X.beginPath();X.moveTo(...P(hip[0]+k*20,hip[1]+24));X.lineTo(...P(hip[0]+k*20,hip[1]+58));X.stroke()}
  if(o.xmas){xmasKnit3(P,neck,hip,s,t,o,OUT);X.restore()}else{
  X.strokeStyle=OUT;X.lineWidth=7*s;X.fillStyle='#ffffff';X.beginPath();X.moveTo(...P(neck[0]-50,neck[1]+20));X.lineTo(...P(neck[0],neck[1]+110));X.lineTo(...P(neck[0]+50,neck[1]+20));X.closePath();X.fill();X.stroke();
  X.fillStyle=o.tie||'#c8323c';X.beginPath();X.moveTo(...P(neck[0]-10,neck[1]+40));X.lineTo(...P(neck[0]+10,neck[1]+40));X.lineTo(...P(neck[0]+6,neck[1]+100));X.lineTo(...P(neck[0]-6,neck[1]+100));X.closePath();X.fill();X.restore()}}
 // craft ladder 2026-12-05 18:00 (latefee_vhs): o.santasuit=1 with o.jumper (red) = Santa suit: white fur hem + fur strip down the front + black belt with gold buckle
 if(o.santasuit&&o.jumper&&!o.crawl){X.save();X.strokeStyle=OUT;X.lineWidth=6*s;const fur='#fbfbf6';
  X.fillStyle=fur;X.beginPath();X.moveTo(...P(hip[0]-96,hip[1]+30));X.lineTo(...P(hip[0]+96,hip[1]+30));X.lineTo(...P(hip[0]+98,hip[1]+66));X.lineTo(...P(hip[0]-98,hip[1]+66));X.closePath();X.fill();X.stroke();
  X.beginPath();X.moveTo(...P(neck[0]-14,neck[1]+60));X.lineTo(...P(neck[0]+14,neck[1]+60));X.lineTo(...P(hip[0]+14,hip[1]+30));X.lineTo(...P(hip[0]-14,hip[1]+30));X.closePath();X.fill();X.stroke();
  X.fillStyle='#1b1b1f';X.beginPath();X.moveTo(...P(hip[0]-92,hip[1]-26));X.lineTo(...P(hip[0]+92,hip[1]-26));X.lineTo(...P(hip[0]+92,hip[1]+2));X.lineTo(...P(hip[0]-92,hip[1]+2));X.closePath();X.fill();X.stroke();
  const[bx,by]=P(hip[0],hip[1]-12);X.fillStyle='#ffc93a';X.lineWidth=5*s;X.beginPath();X.rect(bx-26*s,by-20*s,52*s,40*s);X.fill();X.stroke();X.fillStyle='#1b1b1f';X.fillRect(bx-12*s,by-8*s,24*s,16*s);X.restore()}
 // craft ladder 2026-12-01 14:00 (suit_split): o.suit=1 with o.jumper (jacket colour) + o.tie = suit jacket (lapels + 2 buttons); o.suit='tight' = an outgrown suit: jacket stops at the belly, white shirt bulges out, strain lines, the button pops when o.pop>0 (hide it; draw the flying button yourself)
 if(o.suit&&o.jumper&&!o.crawl){X.save();X.strokeStyle=OUT;X.lineWidth=7*s;const sh0='rgba(0,0,0,.22)';for(const d of[-1,1]){X.fillStyle=sh0;X.beginPath();X.moveTo(...P(neck[0]+d*50,neck[1]+20));X.lineTo(...P(neck[0]+d*86,neck[1]+40));X.lineTo(...P(neck[0]+d*40,neck[1]+170));X.lineTo(...P(neck[0]+d*8,neck[1]+118));X.closePath();X.fill();X.stroke()}
  if(o.suit==='tight'){const g1=P(hip[0]-74,hip[1]-40),g2=P(hip[0]+74,hip[1]-40),g3=P(hip[0]+96,hip[1]+62),g4=P(hip[0]-96,hip[1]+62);X.fillStyle='#ffffff';X.beginPath();X.moveTo(...P(neck[0]-30,neck[1]+150));X.lineTo(...P(neck[0]+30,neck[1]+150));X.quadraticCurveTo(...P(hip[0]+140,hip[1]+10),...g3);X.quadraticCurveTo(...P(hip[0],hip[1]+92),...g4);X.quadraticCurveTo(...P(hip[0]-140,hip[1]+10),...P(neck[0]-30,neck[1]+150));X.closePath();X.fill();X.stroke();
   X.strokeStyle='rgba(0,0,0,.35)';X.lineWidth=4*s;for(const d of[-1,1])for(let k=0;k<3;k++){X.beginPath();X.moveTo(...P(hip[0]+d*14,hip[1]-62+k*14));X.lineTo(...P(hip[0]+d*(46+k*10),hip[1]-76+k*16));X.stroke()}
   if(!(o.pop>0)){X.fillStyle='#3a2a1a';X.strokeStyle=OUT;X.lineWidth=5*s;X.beginPath();X.arc(...P(hip[0],hip[1]-66),13*s,0,7);X.fill();X.stroke()}
   X.fillStyle='#c98a6b';X.beginPath();X.arc(...P(hip[0]+6,hip[1]+30),7*s,0,7);X.fill()}
  else{X.fillStyle='#1b1b22';for(let k=0;k<2;k++){X.beginPath();X.arc(...P(neck[0]+(hip[0]-neck[0])*.62,neck[1]+150+k*60),9*s,0,7);X.fill()}}X.restore()}
 // craft ladder 2026-11-28 08:00: o.puffer (colour) = quilted puffer coat; o.tight=1 -> outgrown (ends at the belly, zip gapes open over a striped tee); o.sleeve 0..1 = sleeve length along the arm (.45 = stops above the elbow = too small, .9 = to the wrist)
 if(o.puffer&&!o.crawl){const pc=o.puffer===1?'#e53935':o.puffer,tg=o.tight?1:0;const yb=tg?hip[1]-30:hip[1]+95,wT=tg?62:96,wB=tg?70:104;
  const a=P(neck[0]-wT,neck[1]+18),b=P(neck[0]+wT,neck[1]+18),c=P(hip[0]+wB,yb),d=P(hip[0]-wB,yb);
  if(tg){const t1=P(hip[0]-60,yb-10),t2=P(hip[0]+60,yb-10),t3=P(hip[0]+66,hip[1]+40),t4=P(hip[0]-66,hip[1]+40);X.save();X.fillStyle='#ffffff';X.strokeStyle=OUT;X.lineWidth=7*s;X.beginPath();X.moveTo(...t1);X.lineTo(...t2);X.lineTo(...t3);X.lineTo(...t4);X.closePath();X.fill();X.clip();X.strokeStyle='#4f8fe0';X.lineWidth=12*s;for(let k=0;k<6;k++){const yy=yb-10+k*26;X.beginPath();X.moveTo(...P(hip[0]-90,yy));X.lineTo(...P(hip[0]+90,yy));X.stroke()}X.restore();X.save();X.strokeStyle=OUT;X.lineWidth=7*s;X.beginPath();X.moveTo(...t1);X.lineTo(...t2);X.lineTo(...t3);X.lineTo(...t4);X.closePath();X.stroke();ell(...P(hip[0],hip[1]-10),9*s,7*s,'#c98a6b',0);X.restore()}
  X.save();X.fillStyle=pc;X.strokeStyle=OUT;X.lineWidth=9*s;const pth=()=>{X.beginPath();X.moveTo(...a);X.lineTo(...b);X.quadraticCurveTo(...P(neck[0]+wT+30,(neck[1]+yb)/2),...c);X.quadraticCurveTo(...P(hip[0],yb+26),...d);X.quadraticCurveTo(...P(neck[0]-wT-30,(neck[1]+yb)/2),...a);X.closePath()};
  if(tg){X.save();X.beginPath();X.rect(...P(-400,-2000),2000*s,4000);X.restore()}
  pth();X.fill();X.save();X.clip();X.strokeStyle='rgba(0,0,0,.22)';X.lineWidth=6*s;for(let yy=neck[1]+80;yy<yb;yy+=62){X.beginPath();X.moveTo(...P(neck[0]-200,yy));X.quadraticCurveTo(...P(neck[0],yy+16),...P(neck[0]+200,yy));X.stroke()}
  const hl=X.createLinearGradient(...P(neck[0]-wT,0),...P(neck[0]+wT,0));hl.addColorStop(0,'rgba(255,255,255,.28)');hl.addColorStop(.5,'rgba(255,255,255,0)');hl.addColorStop(1,'rgba(0,0,0,.18)');X.fillStyle=hl;X.fillRect(-4000,-4000,9000,9000);
  if(tg){X.fillStyle='#ffffff';X.beginPath();X.moveTo(...P(neck[0]-6,neck[1]+120));X.lineTo(...P(neck[0]+6,neck[1]+120));X.lineTo(...P(hip[0]+30,yb+30));X.lineTo(...P(hip[0]-30,yb+30));X.closePath();X.fill();}
  X.restore();pth();X.stroke();
  X.strokeStyle=OUT;X.lineWidth=5*s;X.beginPath();if(tg){X.moveTo(...P(neck[0]-6,neck[1]+40));X.lineTo(...P(neck[0]-6,neck[1]+120));X.lineTo(...P(hip[0]-44,yb+20));X.moveTo(...P(neck[0]+6,neck[1]+120));X.lineTo(...P(hip[0]+44,yb+20))}else{X.moveTo(...P(neck[0],neck[1]+40));X.lineTo(...P(hip[0],yb+20))}X.stroke();
  // collar
  X.fillStyle=pc;X.lineWidth=8*s;X.beginPath();X.ellipse(...P(neck[0],neck[1]+22),wT*.8*s,26*s,0,0,7);X.fill();X.stroke();X.restore()}
// arms
 const arm=(d,a,bend)=>{const sh=[neck[0]+d*6,neck[1]+40];const A=(a!=null?a:14+(w!=null?(d>0?-ph:ph)*28:0))*Math.PI/180;const ex=sh[0]+Math.sin(A)*d*150,ey=sh[1]+Math.cos(A)*150;const B=(((a!=null?a:14)+(bend||0)))*Math.PI/180;const hx=ex+Math.sin(B)*d*140,hy=ey+Math.cos(B)*140;
  limbStroke([sh,[ex,ey],[hx,hy]]);if(o.puffer&&!o.crawl){const pc=o.puffer===1?'#e53935':o.puffer,f=o.sleeve!=null?o.sleeve:.9;const L=(p,q,u)=>[p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u];const pts=f<=.5?[sh,L(sh,[ex,ey],f/.5)]:[sh,[ex,ey],L([ex,ey],[hx,hy],(f-.5)/.5)];X.save();X.lineCap='round';X.lineJoin='round';X.strokeStyle=OUT;X.lineWidth=66*s;poly(pts);X.strokeStyle=pc;X.lineWidth=52*s;poly(pts);const ce=P(...pts[pts.length-1]);X.fillStyle='rgba(0,0,0,.25)';X.beginPath();X.arc(ce[0],ce[1],20*s,0,7);X.fill();X.restore()}if(o.jumper&&!o.crawl){const jc=o.jumper===1?'#2f4f8a':o.jumper,cx=ex+(hx-ex)*.82,cy=ey+(hy-ey)*.82;X.save();X.lineCap='round';X.lineJoin='round';X.strokeStyle=OUT;X.lineWidth=46*s;poly([sh,[ex,ey],[cx,cy]]);X.strokeStyle=jc;X.lineWidth=34*s;poly([sh,[ex,ey],[cx,cy]]);X.restore()}const[wx,wy]=P(hx,hy);X.save();X.translate(wx,wy);X.fillStyle=o.col?OUT:OUT;X.beginPath();X.ellipse(0,0,31*s,27*s,0,0,7);X.fill();X.beginPath();X.ellipse(-fl*d*-20*s,-16*s,12*s,16*s,-.5,0,7);X.fill();
  if(o.col){X.fillStyle=limb;X.beginPath();X.ellipse(0,0,24*s,20*s,0,0,7);X.fill()}X.restore();if((o.gloves||o.sockHands)&&!o.crawl){const[qx,qy]=P(ex,ey);handWear3(wx,wy,Math.atan2(wy-qy,wx-qx),s,o.sockHands?'sock':'mitt',o.sockHands||o.gloves,t,d*fl)}hands[d>0?'R':'L']=[wx,wy]};
 if(o.crawl){const cw=Math.sin(t*6+1.5)*14;limbStroke([[170,-350],[220+cw,-180],[240+cw,-14]]);limbStroke([[170,-350],[140-cw,-180],[150-cw,-14]]);X.fillStyle=OUT;for(const hx of[255+cw,165-cw]){const[a,b]=P(hx,-14);X.beginPath();X.ellipse(a,b,32*s,22*s,0,0,7);X.fill()}}
 else{arm(-1,o.armL,o.bendL);arm(1,o.armR,o.bendR)}
 // head
 const R=125,hc=o.crawl?[300,-470]:[neck[0]+Math.sin(lean)*60,neck[1]-R+8];const[HX,HY]=P(hc[0],hc[1]);
 X.save();X.translate(HX,HY);X.rotate(((o.tilt||0)+(o.crawl?8:0))*Math.PI/180*fl);X.scale(s,s);
 // craft ladder 2026-11-17: o.veil = translucent bridal veil behind the head (+ tiny flower crown)
 if(o.veil){X.save();X.globalAlpha=.78;const vg=X.createLinearGradient(0,-R,0,R*3.2);vg.addColorStop(0,'#ffffff');vg.addColorStop(1,'rgba(240,244,255,.55)');X.fillStyle=vg;X.strokeStyle='rgba(150,160,190,.7)';X.lineWidth=5;X.beginPath();X.moveTo(-R*.7,-R*.9);X.quadraticCurveTo(-R*1.7,R*.6,-R*1.55,R*3.1);X.quadraticCurveTo(0,R*3.4,R*1.55,R*3.1);X.quadraticCurveTo(R*1.7,R*.6,R*.7,-R*.9);X.quadraticCurveTo(0,-R*1.35,-R*.7,-R*.9);X.fill();X.stroke();X.restore()}
 if(o.hair=='bun'){X.fillStyle=o.hairc||'#e2508a';X.strokeStyle=OUT;X.lineWidth=9;X.beginPath();X.arc(0,-R-34,52,0,7);X.fill();X.stroke()}
 // craft ladder 2026-11-28 20:00: hair 'puffs' = two round afro puffs on top (bounce with t), front hairline like 'bun'
 // craft ladder 2026-11-29 14:00: o.hair='bald' = bald crown with a head shine + side tufts above the ears (hairc)
 // craft ladder 2026-11-30 08:00 (cyber_kinetic): o.hair='pixie' = short cropped pixie cut with a side-swept fringe (hairc)
 if(o.hair=='pixie'){X.save();X.fillStyle=o.hairc||'#3b2416';X.strokeStyle=OUT;X.lineWidth=8;X.beginPath();X.moveTo(-R*1.0,-R*.05);X.quadraticCurveTo(-R*1.08,-R*1.05,-R*.1,-R*1.12);X.quadraticCurveTo(R*.9,-R*1.12,R*1.02,-R*.2);X.quadraticCurveTo(R*.8,-R*.62,R*.35,-R*.6);X.quadraticCurveTo(-R*.2,-R*.42,-R*.62,-R*.75);X.quadraticCurveTo(-R*.82,-R*.4,-R*1.0,-R*.05);X.closePath();X.fill();X.stroke();X.strokeStyle='rgba(255,255,255,.28)';X.lineWidth=6;X.beginPath();X.moveTo(-R*.45,-R*.92);X.quadraticCurveTo(R*.05,-R*1.02,R*.5,-R*.86);X.stroke();X.restore()}
 // craft ladder 2026-12-03 18:00 (frozen_silent): o.hair='quiff' = short sides + a tall swept-up front quiff (hairc)
 if(o.hair=='quiff'){X.save();X.fillStyle=o.hairc||'#6b3d1f';X.strokeStyle=OUT;X.lineWidth=8;X.beginPath();X.moveTo(-R*.98,-R*.12);X.quadraticCurveTo(-R*1.06,-R*.98,-R*.25,-R*1.06);X.quadraticCurveTo(R*.05,-R*1.62,R*.78,-R*1.3);X.quadraticCurveTo(R*1.12,-R*.92,R*.98,-R*.12);X.quadraticCurveTo(R*.82,-R*.56,R*.25,-R*.64);X.quadraticCurveTo(-R*.62,-R*.62,-R*.98,-R*.12);X.closePath();X.fill();X.stroke();X.globalAlpha=.35;X.strokeStyle='#fff';X.lineWidth=9;X.beginPath();X.moveTo(-R*.1,-R*1.12);X.quadraticCurveTo(R*.25,-R*1.42,R*.62,-R*1.25);X.stroke();X.restore()}
 if(o.hair=='bald'){const hb=o.hairc||'#6a5040';X.save();X.fillStyle=hb;X.strokeStyle=OUT;X.lineWidth=6;for(const d of[-1,1]){X.beginPath();X.ellipse(d*R*.9,-R*.18,R*.2,R*.36,d*.25,0,7);X.fill();X.stroke()}X.restore();X.save();X.globalAlpha=.55;X.strokeStyle='#fff';X.lineWidth=10;X.beginPath();X.arc(-R*.2,-R*.35,R*.55,-2.6,-1.9);X.stroke();X.restore()}
 if(o.hair=='puffs'){const hp=o.hairc||'#1e1714';for(const d of[-1,1]){const by=-R*.86+Math.sin(t*6+d)*4;X.save();X.fillStyle=hp;X.strokeStyle=OUT;X.lineWidth=8;X.beginPath();for(let k=0;k<=16;k++){const a=k/16*Math.PI*2,rr0=58*(1+.07*Math.sin(k*2.3));X.lineTo(d*R*.66+Math.cos(a)*rr0,by+Math.sin(a)*rr0)}X.closePath();X.fill();X.stroke();X.fillStyle=o.tiec||'#e2353a';X.beginPath();X.ellipse(d*R*.5,by+40,20,12,d*.6,0,7);X.fill();X.stroke();X.restore()}}
 // craft ladder 2026-11-28 14:00: o.hair='braids' = two plaits hanging past the shoulders (hairc), bead ties (o.beadc), fringe cap drawn in front
 // craft ladder 2026-12-01 10:00 (elephant_doc): o.elears = big grey elephant ears behind the head ('you are the grandma elephant'); o.sheep 2 = woolly sheep hood ring + ears
 if(o.elears){const ek=o.elears===true?1:o.elears,ef=Math.sin(t*2.4)*.1;for(const sd of[-1,1]){X.save();X.translate(sd*R*.85,-R*.05);X.rotate(sd*ef);X.scale(sd*ek,ek);X.fillStyle='#8e8a92';X.strokeStyle=OUT;X.lineWidth=9;X.beginPath();X.moveTo(0,-R*.6);X.bezierCurveTo(R*1.3,-R*1.1,R*1.5,R*.7,R*.55,R*1.05);X.bezierCurveTo(R*.2,R*1.1,R*.05,R*.6,0,R*.3);X.closePath();X.fill();X.stroke();X.fillStyle='rgba(255,170,170,.35)';X.beginPath();X.moveTo(R*.12,-R*.4);X.bezierCurveTo(R*1.05,-R*.8,R*1.15,R*.5,R*.5,R*.8);X.bezierCurveTo(R*.25,R*.8,R*.15,R*.5,R*.12,R*.2);X.closePath();X.fill();X.restore()}}
 if(o.sheep===2){X.save();X.fillStyle='#fffaf0';X.strokeStyle='#d9cfbf';X.lineWidth=5;for(let k=0;k<16;k++){const a=-Math.PI*1.1+k/15*Math.PI*1.2,rx=Math.cos(a)*R*1.12,ry=Math.sin(a)*R*1.12;X.beginPath();X.arc(rx,ry,R*.3,0,7);X.fill();X.stroke()}
  for(const sd of[-1,1]){X.save();X.translate(sd*R*1.15,-R*.35);X.rotate(sd*(.9+Math.sin(t*3)*.12));X.fillStyle='#3a3030';X.beginPath();X.ellipse(0,0,R*.18,R*.42,0,0,7);X.fill();X.fillStyle='#f2a6a6';X.beginPath();X.ellipse(0,R*.04,R*.08,R*.26,0,0,7);X.fill();X.restore()}X.restore()}
 if(o.hair=='braids'){const hcB=o.hairc||'#2a1a14';for(const sd of [-1,1]){const sw=Math.sin(t*2.4+sd)*6;X.save();X.strokeStyle=OUT;X.lineWidth=7;for(let k=0;k<6;k++){const bx=sd*(R*.92+k*3)+sw*k/5,by=-R*.1+k*36;X.fillStyle=hcB;X.beginPath();X.ellipse(bx,by,22-k*1.2,24,sd*.3*(k%2?1:-1),0,7);X.fill();X.stroke()}
  const ex=sd*(R*.92+18)+sw,ey=-R*.1+6*36;X.fillStyle=o.beadc||'#ffd23f';X.beginPath();X.arc(ex,ey-6,13,0,7);X.fill();X.stroke();X.strokeStyle=hcB;X.lineWidth=8;line([[ex-6,ey+6],[ex-10,ey+34]],8,hcB);line([[ex+6,ey+6],[ex+8,ey+32]],8,hcB);X.restore()}}
 // craft ladder 2026-11-29 12:00: o.hair='bob' = chin-length bob with a blunt fringe (hairc); back mass here, fringe after the head
 // craft ladder 2026-11-29 13:00 (snooze_screenrec): o.hair='long' = long straight hair falling past the shoulders (sways with t) + bob-style fringe in front
 if(o.hair=='long'){const sw=Math.sin(t*2)*6;X.save();X.fillStyle=o.hairc||'#3a2418';X.strokeStyle=OUT;X.lineWidth=9;X.beginPath();X.moveTo(-R*1.05,R*2.05+sw);X.quadraticCurveTo(-R*1.4,R*.2,-R*.95,-R*.8);X.quadraticCurveTo(0,-R*1.42,R*.95,-R*.8);X.quadraticCurveTo(R*1.4,R*.2,R*1.05+sw,R*2.05);X.quadraticCurveTo(R*.5,R*2.2,R*.62,R*1.1);X.lineTo(-R*.62,R*1.1);X.quadraticCurveTo(-R*.5,R*2.2,-R*1.05,R*2.05+sw);X.closePath();X.fill();X.stroke();X.restore()}
 if(o.hair=='bob'){X.save();X.fillStyle=o.hairc||'#7a3b1e';X.strokeStyle=OUT;X.lineWidth=9;X.beginPath();X.moveTo(-R*1.12,R*.55);X.quadraticCurveTo(-R*1.32,-R*.6,-R*.55,-R*1.12);X.quadraticCurveTo(0,-R*1.32,R*.55,-R*1.12);X.quadraticCurveTo(R*1.32,-R*.6,R*1.12,R*.55);X.quadraticCurveTo(R*.95,R*.72,R*.7,R*.6);X.lineTo(-R*.7,R*.6);X.quadraticCurveTo(-R*.95,R*.72,-R*1.12,R*.55);X.closePath();X.fill();X.stroke();X.restore()}
 // craft ladder 2026-11-30 20:00 (grandma_station): o.hair='perm' = tight curly perm (a cloud of small curls round the top of the head, hairc default silver-white)
 if(o.hair=='perm'){X.save();X.fillStyle=o.hairc||'#e9e6ef';X.strokeStyle=OUT;X.lineWidth=7;for(let k=0;k<=14;k++){const a=Math.PI*(1.0+k/14*1.0),rr0=R*1.0;X.beginPath();X.arc(Math.cos(a)*rr0,Math.sin(a)*rr0*1.02-R*.05,R*.27,0,7);X.fill();X.stroke()}X.restore()}
 X.fillStyle=col;X.strokeStyle=OUT;X.lineWidth=10;X.beginPath();X.arc(0,0,R,0,7);X.fill();
 const g=X.createRadialGradient(-R*.35,-R*.45,R*.1,0,0,R*1.05);g.addColorStop(0,'rgba(255,255,255,.35)');g.addColorStop(.7,'rgba(255,255,255,0)');g.addColorStop(1,o.col?'rgba(0,0,0,.18)':'rgba(120,120,160,.22)');X.fillStyle=g;X.fill();X.stroke();
 if(o.hair=='braids'){X.save();X.fillStyle=o.hairc||'#2a1a14';X.strokeStyle=OUT;X.lineWidth=9;X.beginPath();X.moveTo(-R*.97,-R*.2);X.quadraticCurveTo(-R*.7,-R*1.2,0,-R*1.03);X.quadraticCurveTo(R*.7,-R*1.2,R*.97,-R*.2);X.quadraticCurveTo(R*.6,-R*.62,R*.08,-R*.6);X.lineTo(0,-R*.82);X.lineTo(-R*.08,-R*.6);X.quadraticCurveTo(-R*.6,-R*.62,-R*.97,-R*.2);X.closePath();X.fill();X.stroke();X.strokeStyle='rgba(255,255,255,.18)';X.lineWidth=5;X.beginPath();X.moveTo(-R*.5,-R*.8);X.quadraticCurveTo(-R*.3,-R*.95,-R*.1,-R*.9);X.stroke();X.restore()}
 if(o.hair=='puffs'){X.fillStyle=o.hairc||'#1e1714';X.beginPath();X.moveTo(-R*.95,-R*.3);X.quadraticCurveTo(-R*.6,-R*1.2,0,-R*1.02);X.quadraticCurveTo(R*.6,-R*1.2,R*.95,-R*.3);X.quadraticCurveTo(R*.5,-R*.75,0,-R*.7);X.quadraticCurveTo(-R*.5,-R*.75,-R*.95,-R*.3);X.fill();X.stroke()}
 if(o.hair=='bun'){X.fillStyle=o.hairc||'#e2508a';X.beginPath();X.moveTo(-R*.95,-R*.3);X.quadraticCurveTo(-R*.6,-R*1.2,0,-R*1.02);X.quadraticCurveTo(R*.6,-R*1.2,R*.95,-R*.3);X.quadraticCurveTo(R*.5,-R*.75,0,-R*.7);X.quadraticCurveTo(-R*.5,-R*.75,-R*.95,-R*.3);X.fill();X.stroke()}
 if(o.veil){for(let k=-3;k<=3;k++){const a=-Math.PI/2+k*.28;X.fillStyle=k%2?'#ffd1dc':'#fff6c8';X.strokeStyle=OUT;X.lineWidth=4;X.beginPath();X.arc(Math.cos(a)*R*1.0,Math.sin(a)*R*1.0,15,0,7);X.fill();X.stroke()}}
 // craft ladder 2026-11-28 12:00: o.hair='afro' = big round afro behind/over the head (hairc colour)
 if(o.hair=='afro'){X.save();X.fillStyle=o.hairc||'#1e1714';X.strokeStyle=OUT;X.lineWidth=8;X.beginPath();for(let k=0;k<=18;k++){const a=Math.PI*(1.02+k/18*.96),rr0=R*(1.22+.07*Math.sin(k*2.7));X.lineTo(Math.cos(a)*rr0,Math.sin(a)*rr0*1.02-R*.18)}X.lineTo(R*.95,-R*.2);X.quadraticCurveTo(R*.7,-R*.72,0,-R*.66);X.quadraticCurveTo(-R*.7,-R*.72,-R*.95,-R*.2);X.closePath();X.fill();X.stroke();X.fillStyle='rgba(255,255,255,.12)';X.beginPath();X.ellipse(-R*.45,-R*1.0,R*.3,R*.12,-.4,0,7);X.fill();X.restore()}
 // craft ladder 2026-11-29: o.hair='pigtails' = side-parted cap + two bunches with bobbles (hairc, tiec)
 if(o.hair=='pigtails'){X.save();X.fillStyle=o.hairc||'#c8602a';X.strokeStyle=OUT;X.lineWidth=8;for(const sd of[-1,1]){X.beginPath();X.ellipse(sd*R*1.12,-R*.1,R*.32,R*.5,sd*.5,0,7);X.fill();X.stroke();X.fillStyle=o.tiec||'#ff4f8b';X.beginPath();X.arc(sd*R*.92,-R*.42,R*.13,0,7);X.fill();X.stroke();X.fillStyle=o.hairc||'#c8602a'}
  X.beginPath();X.moveTo(-R*.97,-R*.25);X.quadraticCurveTo(-R*.7,-R*1.2,0,-R*1.03);X.quadraticCurveTo(R*.7,-R*1.2,R*.97,-R*.25);X.quadraticCurveTo(R*.5,-R*.7,R*.1,-R*.55);X.quadraticCurveTo(-R*.2,-R*.8,-R*.97,-R*.25);X.closePath();X.fill();X.stroke();X.restore()}
 // craft ladder 2026-11-30 14:00 (fringe_split): o.chop=1 on 'bob'/'long' = a wonky self-cut fringe (short, jagged, crooked) instead of the blunt one
 if(o.chop&&(o.hair=='bob'||o.hair=='long')){X.save();X.fillStyle=o.hairc||'#7a3b1e';X.strokeStyle=OUT;X.lineWidth=8;X.beginPath();X.moveTo(-R*.98,R*.1);X.quadraticCurveTo(-R*1.0,-R*1.08,0,-R*1.06);X.quadraticCurveTo(R*1.0,-R*1.08,R*.98,R*.1);const J=[[.86,-.7],[.72,-.92],[.58,-.84],[.44,-.98],[.3,-.72],[.16,-.9],[.02,-.5],[-.1,-.78],[-.24,-.3],[-.38,-.62],[-.52,-.22],[-.66,-.5],[-.82,-.05]];for(const[a,b]of J)X.lineTo(R*a,R*b);X.closePath();X.fill();X.stroke();X.strokeStyle='rgba(255,255,255,.2)';X.lineWidth=5;X.beginPath();X.moveTo(-R*.5,-R*.95);X.quadraticCurveTo(-R*.1,-R*1.02,R*.35,-R*.95);X.stroke();X.restore()}
 else if(o.hair=='bob'||o.hair=='long'){X.save();X.fillStyle=o.hairc||(o.hair=='long'?'#3a2418':'#7a3b1e');X.strokeStyle=OUT;X.lineWidth=8;X.beginPath();X.moveTo(-R*.98,R*.1);X.quadraticCurveTo(-R*1.0,-R*1.08,0,-R*1.06);X.quadraticCurveTo(R*1.0,-R*1.08,R*.98,R*.1);X.quadraticCurveTo(R*.86,-R*.3,R*.78,-R*.42);X.lineTo(-R*.78,-R*.42);X.quadraticCurveTo(-R*.86,-R*.3,-R*.98,R*.1);X.closePath();X.fill();X.stroke();X.strokeStyle='rgba(255,255,255,.25)';X.lineWidth=6;X.beginPath();X.moveTo(-R*.5,-R*.85);X.quadraticCurveTo(-R*.1,-R*.98,R*.35,-R*.88);X.stroke();X.restore()}
 if(o.hair=='perm'){X.save();X.fillStyle=o.hairc||'#e9e6ef';X.strokeStyle=OUT;X.lineWidth=6;for(let k=0;k<7;k++){const a=Math.PI*(1.12+k/6*.76);X.beginPath();X.arc(Math.cos(a)*R*.86,Math.sin(a)*R*.86,R*.22,0,7);X.fill();X.stroke()}X.globalAlpha=.35;X.strokeStyle='#9a96a8';X.lineWidth=3;for(let k=0;k<7;k++){const a=Math.PI*(1.12+k/6*.76);X.beginPath();X.arc(Math.cos(a)*R*.86,Math.sin(a)*R*.86,R*.1,.5,4);X.stroke()}X.restore()}
 if(o.hair=='curl'){X.lineWidth=9;X.beginPath();X.moveTo(-14,-R+4);X.bezierCurveTo(-30,-R-50,30,-R-60,18,-R-24);X.stroke()}
 // craft ladder 2026-11-27 20:00: o.hair='mop' = shaggy messy mop with a jagged fringe + one bed-head tuft (hairc colour)
 if(o.hair=='mop'){X.save();X.fillStyle=o.hairc||'#d8662a';X.strokeStyle=OUT;X.lineWidth=8;X.lineJoin='round';X.beginPath();X.moveTo(-R*1.04,-R*.05);
  const tf=[[-1.0,-.62],[-.86,-.98],[-.62,-1.12],[-.34,-1.22],[-.05,-1.26],[.24,-1.22],[.52,-1.12],[.78,-.95],[.98,-.62]];
  for(let k=0;k<tf.length;k++){const[a,b]=tf[k];X.lineTo(R*(a-.06),R*(b+.1));X.lineTo(R*a,R*(b-.12))}
  X.lineTo(R*1.04,-R*.05);X.lineTo(R*.86,-R*.32);X.lineTo(R*.66,-R*.44);X.lineTo(R*.5,-R*.3);X.lineTo(R*.3,-R*.5);X.lineTo(R*.1,-R*.36);X.lineTo(-R*.12,-R*.54);X.lineTo(-R*.32,-R*.38);X.lineTo(-R*.52,-R*.52);X.lineTo(-R*.7,-R*.34);X.lineTo(-R*.88,-R*.4);X.closePath();X.fill();X.stroke();
  X.strokeStyle='rgba(0,0,0,.22)';X.lineWidth=5;for(const a of[-.5,-.1,.3,.62]){X.beginPath();X.moveTo(R*a,-R*1.0);X.quadraticCurveTo(R*(a+.08),-R*.8,R*(a+.02),-R*.6);X.stroke()}
  X.strokeStyle=o.hairc||'#d8662a';X.lineWidth=12;X.lineCap='round';X.beginPath();X.moveTo(R*.1,-R*1.2);X.quadraticCurveTo(R*.35,-R*1.6,R*.05,-R*1.62);X.stroke();X.restore()}
 // craft ladder 2026-11-29 22:00 (armlist_kinetic): o.hair='manbun' = swept-back cap + a top-knot bun with a hair tie (hairc, o.tiec)
 if(o.hair=='manbun'){X.save();const hm=o.hairc||'#2a1c14';X.fillStyle=hm;X.strokeStyle=OUT;X.lineWidth=8;const bb=Math.sin(t*3)*3;X.beginPath();X.ellipse(R*.08,-R*1.18+bb,R*.36,R*.3,.15,0,7);X.fill();X.stroke();rr(R*.08-R*.2,-R*.98+bb,R*.4,R*.12,8,o.tiec||'#e2353a',5);
  X.fillStyle=hm;X.beginPath();X.moveTo(-R*.98,-R*.12);X.quadraticCurveTo(-R*.92,-R*1.08,0,-R*1.04);X.quadraticCurveTo(R*.92,-R*1.08,R*.98,-R*.12);X.quadraticCurveTo(R*.78,-R*.62,R*.3,-R*.72);X.quadraticCurveTo(0,-R*.78,-R*.3,-R*.72);X.quadraticCurveTo(-R*.78,-R*.62,-R*.98,-R*.12);X.closePath();X.fill();X.stroke();
  X.strokeStyle='rgba(255,255,255,.18)';X.lineWidth=5;for(const a of[-.5,-.15,.2,.55]){X.beginPath();X.moveTo(R*a,-R*.78);X.quadraticCurveTo(R*(a*.6),-R*.98,R*.05,-R*1.0);X.stroke()}X.restore()}
 if(o.hair=='spike'){X.fillStyle=o.hairc||'#151515';for(let k=-2;k<=2;k++){X.beginPath();X.moveTo(k*34-18,-R+12);X.lineTo(k*40,-R-46+Math.abs(k)*10);X.lineTo(k*34+18,-R+12);X.fill()}}
 // craft ladder 2026-11-27: o.beard = short stubble beard along the jaw + chin (tired new dad), o.bags = tired eye bags
 if(o.beard){X.save();X.fillStyle=o.beardc||'rgba(70,52,40,.9)';X.beginPath();X.moveTo(-R*.93,R*.05);X.quadraticCurveTo(-R*.8,R*1.02,0,R*1.03);X.quadraticCurveTo(R*.8,R*1.02,R*.93,R*.05);X.quadraticCurveTo(R*.62,R*.5,R*.36,R*.42);X.quadraticCurveTo(0,R*.3,-R*.36,R*.42);X.quadraticCurveTo(-R*.62,R*.5,-R*.93,R*.05);X.fill();X.restore()}
 if(o.bags){X.save();X.strokeStyle='rgba(120,100,150,.55)';X.lineWidth=6;for(const d of[-1,1]){X.beginPath();X.arc(d*40,8,26,.25*Math.PI,.75*Math.PI);X.stroke()}X.restore()}
// craft ladder 2026-11-18: o.foam = shampoo foam piled on the head (bubbles wobble with t)
 if(o.foam){X.save();for(let k=0;k<11;k++){const a=-Math.PI+k/10*Math.PI,rr0=R*(.92+.08*Math.sin(k*2.3)),bx=Math.cos(a)*rr0*.95,by=Math.sin(a)*rr0*.85-R*.12,br0=(30+18*Math.abs(Math.sin(k*1.7)))*(1+.04*Math.sin(t*4+k));X.fillStyle='#ffffff';X.strokeStyle='#b9c6d6';X.lineWidth=5;X.beginPath();X.arc(bx,by,br0,0,7);X.fill();X.stroke()}for(let k=0;k<5;k++){X.fillStyle='#fff';X.strokeStyle='#b9c6d6';X.lineWidth=5;X.beginPath();X.arc(-60+k*30,-R-20-12*Math.sin(k*1.3),26+6*Math.sin(k),0,7);X.fill();X.stroke()}X.globalAlpha=.7;for(let k=0;k<6;k++){const q=(t*.7+k/6)%1;X.fillStyle='#fff';X.strokeStyle='#b9c6d6';X.lineWidth=3;X.beginPath();X.arc(-90+k*36+Math.sin(t+k)*10,-R-60-q*160,8+k%3*4,0,7);X.fill();X.stroke()}X.restore()}
 // craft ladder 2026-11-29 13:00: o.headset (1 or LED colour) = gaming headset: band over the head, big ear cups with glowing LED ring, mic boom to the mouth
 if(o.headset){const lc=o.headset===1?'#3ef0ff':o.headset;X.save();X.lineCap='round';X.strokeStyle=OUT;X.lineWidth=30;X.beginPath();X.arc(0,-R*.05,R*1.08,Math.PI*1.1,Math.PI*1.9);X.stroke();X.strokeStyle='#2b2f3a';X.lineWidth=18;X.stroke();
  for(const d of[-1,1]){rr(d*R*1.02-30,-R*.38,60,R*.78,26,'#2b2f3a',8);X.save();X.shadowColor=lc;X.shadowBlur=24;X.strokeStyle=lc;X.lineWidth=7;X.beginPath();X.ellipse(d*R*1.02,0,18,R*.27,0,0,7);X.stroke();X.restore()}
  X.strokeStyle=OUT;X.lineWidth=12;X.beginPath();X.moveTo(-R*1.0,R*.2);X.quadraticCurveTo(-R*.95,R*.75,-R*.32,R*.72);X.stroke();X.strokeStyle='#2b2f3a';X.lineWidth=6;X.stroke();circ(-R*.3,R*.72,13,'#151515',0);circ(-R*.3,R*.72,5,lc,0);X.restore()}
 if(o.party){const pc=o.party===1?'#ff5a7a':o.party;X.save();X.rotate(-.18);X.fillStyle=pc;X.strokeStyle=OUT;X.lineWidth=8;X.beginPath();X.moveTo(-58,-R+18);X.lineTo(0,-R-150);X.lineTo(58,-R+18);X.closePath();X.fill();X.stroke();X.fillStyle='#ffd23f';for(let k=0;k<3;k++){X.beginPath();X.arc(-20+k*20,-R-20-k*38,9,0,7);X.fill()}X.fillStyle='#fff';X.beginPath();X.arc(0,-R-156,20,0,7);X.fill();X.stroke();X.restore()}
 // craft ladder 2026-11-17 22:00: o.santa = floppy red Santa hat with white fur band + pompom (true or a colour)
 // craft ladder 2026-11-23 20:00: o.hardhat (colour or 1) = yellow construction hard hat with a full brim + centre ridge ('brain under construction')
 if(o.hardhat){const hc=o.hardhat===1?'#ffc928':o.hardhat;X.save();X.fillStyle=hc;X.strokeStyle=OUT;X.lineWidth=8;
  X.beginPath();X.moveTo(-R*.9,-R*.42);X.bezierCurveTo(-R*.95,-R*1.38,R*.95,-R*1.38,R*.9,-R*.42);X.closePath();X.fill();X.stroke();
  X.beginPath();X.ellipse(0,-R*.42,R*1.22,R*.17,0,0,7);X.fill();X.stroke();
  X.fillStyle='rgba(255,255,255,.45)';X.beginPath();X.ellipse(-R*.38,-R*.95,R*.13,R*.26,-.5,0,7);X.fill();
  X.strokeStyle='rgba(0,0,0,.28)';X.lineWidth=12;X.beginPath();X.moveTo(0,-R*1.12);X.lineTo(0,-R*.55);X.stroke();
  X.fillStyle='#ff7a1a';X.strokeStyle=OUT;X.lineWidth=5;rr(-R*.3,-R*.78,R*.6,R*.2,8,'#ff7a1a',5);X.restore()}
 // craft ladder 2026-11-19 18:00: o.cap (colour) = baseball/work cap with a peak towards the facing side
 if(o.cap){const cc=o.cap===1?'#2f5d8a':o.cap;X.save();X.fillStyle=cc;X.strokeStyle=OUT;X.lineWidth=8;X.beginPath();X.moveTo(-R*.98,-R*.25);X.quadraticCurveTo(-R*.95,-R*1.12,0,-R*1.08);X.quadraticCurveTo(R*.95,-R*1.12,R*.98,-R*.25);X.quadraticCurveTo(0,-R*.5,-R*.98,-R*.25);X.closePath();X.fill();X.stroke();
  X.beginPath();X.moveTo(R*.3*fl,-R*.42);X.quadraticCurveTo(R*1.25*fl,-R*.5,R*1.45*fl,-R*.22);X.quadraticCurveTo(R*.9*fl,-R*.18,R*.3*fl,-R*.28);X.closePath();X.fill();X.stroke();X.beginPath();X.arc(0,-R*1.07,10,0,7);X.fill();X.stroke();X.restore()}
 // craft ladder 2026-11-27 13:00: o.beanie (colour or 1) = knit beanie with fold + pom-pom (drawn by beanie() in look5ex.js)
 if(o.swimcap){const cc=o.swimcap===1?'#ff4f7b':o.swimcap;X.save();X.fillStyle=cc;X.strokeStyle=OUT;X.lineWidth=8;X.beginPath();X.arc(0,0,R*1.05,Math.PI*1.08,Math.PI*1.92);X.quadraticCurveTo(0,-R*.52,-R*1.0,-R*.27);X.closePath();X.fill();X.stroke();X.fillStyle='rgba(255,255,255,.38)';X.beginPath();X.ellipse(-R*.38,-R*.78,R*.24,R*.08,-.45,0,7);X.fill();X.restore()}
 if(o.beanie&&typeof beanie==='function')beanie(0,0,1,o.beanie===1?'#ff7a3d':o.beanie);
 if(o.santa){const sc=o.santa===1||o.santa===true?'#e2353a':o.santa;X.save();X.rotate(.12);X.fillStyle=sc;X.strokeStyle=OUT;X.lineWidth=8;X.beginPath();X.moveTo(-R*.92,-R*.55);X.quadraticCurveTo(-R*.5,-R*1.55,R*.35,-R*1.45);X.quadraticCurveTo(R*1.15,-R*1.35,R*1.2,-R*.6);X.quadraticCurveTo(R*.9,-R*1.05,R*.6,-R*.9);X.lineTo(R*.92,-R*.55);X.closePath();X.fill();X.stroke();
  X.fillStyle='#fff';X.beginPath();X.roundRect?X.roundRect(-R*1.0,-R*.78,R*2.0,R*.36,R*.18):X.rect(-R,-R*.78,R*2,R*.36);X.fill();X.stroke();X.beginPath();X.arc(R*1.2,-R*.55,R*.2,0,7);X.fill();X.stroke();X.restore()}
 // craft ladder 2026-11-30 12:00: o.mask (1 or colour) = green clay face mask (ragged edge, speckles; eyes + mouth stay visible on top); o.towel (1 or colour) = towel turban wrapped on the head with a twisted knot; o.cuke = cucumber slice over the RIGHT eye (drawn after the eyes)
 if(o.mask){const mc=o.mask===1?'#8fcf7a':o.mask;X.save();X.beginPath();X.arc(0,0,R-5,0,7);X.clip();X.fillStyle=mc;X.beginPath();for(let k=0;k<=24;k++){const a=Math.PI+k/24*Math.PI,rr0=R*.86+Math.sin(k*2.7)*7;X.lineTo(Math.cos(a)*rr0*1.02,Math.sin(a)*rr0*.78-R*.02)}X.lineTo(R*1.2,R*1.3);X.lineTo(-R*1.2,R*1.3);X.closePath();X.fill();
  X.fillStyle='rgba(255,255,255,.22)';X.beginPath();X.ellipse(-R*.45,-R*.45,R*.22,R*.1,-.5,0,7);X.fill();X.fillStyle='rgba(40,90,40,.25)';for(let k=0;k<16;k++){X.beginPath();X.arc(((k*53)%200)-100,((k*37)%160)-60,3.5,0,7);X.fill()}X.restore()}
 if(o.towel){const tc=o.towel===1?'#ff9db8':o.towel;X.save();X.fillStyle=tc;X.strokeStyle=OUT;X.lineWidth=8;X.beginPath();X.moveTo(-R*1.06,-R*.28);X.bezierCurveTo(-R*1.25,-R*1.35,-R*.2,-R*1.75,R*.35,-R*1.6);X.bezierCurveTo(R*1.1,-R*1.42,R*1.28,-R*.8,R*1.06,-R*.28);X.quadraticCurveTo(0,-R*.62,-R*1.06,-R*.28);X.closePath();X.fill();X.stroke();
  X.strokeStyle='rgba(0,0,0,.18)';X.lineWidth=7;for(let k=0;k<3;k++){X.beginPath();X.moveTo(-R*.95+k*R*.25,-R*.45-k*R*.05);X.quadraticCurveTo(-R*.1+k*R*.2,-R*(1.2+k*.12),R*.85,-R*(.9+k*.18));X.stroke()}
  X.fillStyle=tc;X.strokeStyle=OUT;X.lineWidth=8;X.beginPath();X.ellipse(R*.3,-R*1.62,R*.34,R*.22,-.35,0,7);X.fill();X.stroke();X.strokeStyle='rgba(0,0,0,.2)';X.lineWidth=6;X.beginPath();X.arc(R*.3,-R*1.62,R*.15,0,4);X.stroke();
  X.fillStyle='rgba(255,255,255,.3)';X.beginPath();X.ellipse(-R*.55,-R*.95,R*.18,R*.08,-.7,0,7);X.fill();X.restore()}
 // craft ladder 2026-12-05 18:00 (latefee_vhs): o.sbeard = big fluffy white Santa beard pulled DOWN under the chin (mouth stays visible: the costume is 'off duty'); o.sbeard='up' = worn over the jaw
 if(o.sbeard){X.save();const up=o.sbeard==='up',y0=up?R*.42:R*.95;X.fillStyle='#fbfbf6';X.strokeStyle=OUT;X.lineWidth=7;X.beginPath();for(let k=0;k<=16;k++){const a=Math.PI*(k/16),rx=R*1.02,ry=R*(up?1.0:.78);const w=1+.08*Math.sin(k*2.1+t*2);X.lineTo(Math.cos(a)*rx*w,y0+Math.sin(a)*ry*w)}X.lineTo(-R*1.02,y0);X.quadraticCurveTo(0,y0-R*.22,R*1.02,y0);X.closePath();X.fill();X.stroke();
  X.strokeStyle='rgba(0,0,0,.12)';X.lineWidth=5;for(let k=-3;k<=3;k++){X.beginPath();X.moveTo(k*R*.22,y0+R*.12);X.quadraticCurveTo(k*R*.26,y0+R*.45,k*R*.18,y0+R*.62);X.stroke()}
  X.strokeStyle='rgba(255,255,255,.9)';X.lineWidth=3;X.beginPath();X.moveTo(-R*.95,y0-2);X.lineTo(-R*1.25,-R*.25);X.moveTo(R*.95,y0-2);X.lineTo(R*1.25,-R*.25);X.stroke();X.restore()}
 if(o.blush){X.fillStyle='rgba(255,110,140,.35)';X.beginPath();X.ellipse(-78,38,24,14,0,0,7);X.ellipse(78,38,24,14,0,0,7);X.fill()}
 // eyes
 const E=o.eyes||'wide',lk=o.look||[0,0],lid=C(o.lid||0);const blink=(o.blink!==0)&&((t*1.0+(o.seed||0))%3.7)<.12;
 const eye=(ex,rx,ry,side)=>{if(E=='closed'||E=='happy'||blink||(E=='wink'&&side>0)){X.lineWidth=9;X.beginPath();if(E=='happy'||(E=='wink'&&side>0)){X.moveTo(ex-rx*.8,-8);X.quadraticCurveTo(ex,-ry*.9,ex+rx*.8,-8)}else{X.moveTo(ex-rx*.8,-6);X.quadraticCurveTo(ex,8,ex+rx*.8,-6)}X.stroke();return}
  X.fillStyle='#fff';X.lineWidth=7;X.beginPath();X.ellipse(ex,-14,rx,ry,0,0,7);X.fill();X.stroke();
  if(E=='dizzy'){X.lineWidth=5;X.beginPath();for(let a=0;a<12;a+=.3)X.lineTo(ex+Math.cos(a+t*8)*a*2.2,-14+Math.sin(a+t*8)*a*2.2);X.stroke()}
  else{const px=ex+lk[0]*rx*.42,py=-14+lk[1]*ry*.4+lid*ry*.3;X.fillStyle='#151515';X.beginPath();X.ellipse(px,py,rx*.42,ry*.45,0,0,7);X.fill();X.fillStyle='#fff';X.beginPath();X.arc(px-rx*.14,py-ry*.16,rx*.14,0,7);X.fill()}
  if(lid>0){X.save();X.beginPath();X.ellipse(ex,-14,rx,ry,0,0,7);X.clip();X.fillStyle=col;X.fillRect(ex-rx-4,-14-ry-4,2*rx+8,(2*ry+8)*lid);X.restore();X.lineWidth=7;X.beginPath();X.moveTo(ex-rx,-14-ry+2*ry*lid);X.lineTo(ex+rx,-14-ry+2*ry*lid);X.stroke();X.beginPath();X.ellipse(ex,-14,rx,ry,0,0,7);X.stroke()}
  if(o.lashes){X.lineWidth=5;for(let k=0;k<3;k++){const a=-2.4+k*.35*side;X.beginPath();X.moveTo(ex+side*rx*.6+Math.cos(a)*0,-14-ry*.8);X.lineTo(ex+side*(rx*.75+k*7),-14-ry-12+k*6);X.stroke()}}};
 eye(-44,36,46,-1);eye(44,36,46,1);
 if(o.cuke){X.save();X.translate(44,-14);X.rotate(.2);X.fillStyle='#3f8a3a';X.strokeStyle=OUT;X.lineWidth=6;X.beginPath();X.arc(0,0,44,0,7);X.fill();X.stroke();X.fillStyle='#d9f2b8';X.beginPath();X.arc(0,0,35,0,7);X.fill();X.fillStyle='#b7dd8a';for(let k=0;k<7;k++){const a=k/7*6.28;X.beginPath();X.ellipse(Math.cos(a)*17,Math.sin(a)*17,5,8,a,0,7);X.fill()}X.restore()}
// craft ladder 2026-11-29 10:00: o.goggles (1 or colour) = swimming goggles over the eyes (tinted lenses, strap); o.swimcap (1 or colour) = rubber swim cap dome
 if(o.goggles){const gc=o.goggles===1?'#2fb6e0':o.goggles;X.save();X.strokeStyle=OUT;X.lineWidth=12;X.beginPath();X.moveTo(-R*.99,-22);X.lineTo(R*.99,-22);X.stroke();X.strokeStyle=gc;X.lineWidth=6;X.stroke();for(const ex of[-46,46]){X.fillStyle='rgba(110,200,255,.30)';X.strokeStyle=OUT;X.lineWidth=9;X.beginPath();X.ellipse(ex,-14,45,53,0,0,7);X.fill();X.stroke();X.strokeStyle=gc;X.lineWidth=7;X.beginPath();X.ellipse(ex,-14,40,48,0,0,7);X.stroke();X.fillStyle='rgba(255,255,255,.6)';X.beginPath();X.ellipse(ex-17,-40,8,14,-.5,0,7);X.fill()}X.restore()}
 // craft ladder 2026-12-07 13:00 (skigoggles): o.ski (1 or strap colour) = big wraparound SKI goggles (mirrored orange-purple visor + strap) over the eyes
 if(o.ski){const sc=o.ski===1?'#e5397a':o.ski;X.save();X.strokeStyle=OUT;X.lineWidth=16;X.beginPath();X.moveTo(-R*1.0,-24);X.lineTo(R*1.0,-24);X.stroke();X.strokeStyle=sc;X.lineWidth=9;X.stroke();
  const vg=X.createLinearGradient(0,-80,0,40);vg.addColorStop(0,'#ffd23f');vg.addColorStop(.5,'#ff7a3d');vg.addColorStop(1,'#7a3dd6');X.fillStyle='#f4f4f4';X.strokeStyle=OUT;X.lineWidth=9;X.beginPath();X.roundRect(-112,-86,224,124,52);X.fill();X.stroke();
  X.fillStyle=vg;X.beginPath();X.roundRect(-100,-75,200,102,44);X.fill();X.fillStyle='rgba(255,255,255,.55)';X.beginPath();X.ellipse(-52,-52,34,10,-.25,0,7);X.fill();X.beginPath();X.ellipse(40,-46,14,5,-.25,0,7);X.fill();
  X.fillStyle='#f4f4f4';X.strokeStyle=OUT;X.lineWidth=6;X.beginPath();X.moveTo(-20,27);X.quadraticCurveTo(0,4,20,27);X.closePath();X.fill();X.stroke();X.restore()}
 // brows
 const bw=o.brow||'flat';X.lineWidth=10;const brow=(d)=>{X.beginPath();let y1=-74,y2=-74;if(bw=='worried'){y1=-80+(d<0?0:0);X.moveTo(d*16,-86);X.quadraticCurveTo(d*44,-80,d*76,-66)}else if(bw=='angry'){X.moveTo(d*14,-60);X.lineTo(d*76,-84)}else if(bw=='up'){X.moveTo(d*16,-88);X.quadraticCurveTo(d*46,-104,d*76,-90)}else if(bw=='smug'){if(d>0){X.moveTo(16,-92);X.quadraticCurveTo(46,-106,76,-94)}else{X.moveTo(-16,-72);X.lineTo(-76,-74)}}else if(bw=='sad'){X.moveTo(d*16,-84);X.lineTo(d*76,-70)}else{X.moveTo(d*18,-78);X.lineTo(d*74,-80)}X.stroke()};if(bw!='none'){brow(-1);brow(1)}
 // mouth
 let M=o.mouth||'smile';if(o.talk!=null)M=(Math.sin(o.talk*22)>0)?'o':(M=='o'?'smile':M);X.lineWidth=8;X.beginPath();
 if(M=='smile'){X.moveTo(-34,52);X.quadraticCurveTo(0,76,34,52);X.stroke()}
 else if(M=='smirk'){X.moveTo(-30,60);X.quadraticCurveTo(10,66,40,46);X.stroke()}
 else if(M=='frown'){X.moveTo(-28,68);X.quadraticCurveTo(0,52,28,68);X.stroke()}
 else if(M=='flat'){X.moveTo(-26,62);X.lineTo(26,62);X.stroke()}
 else if(M=='flat'){X.moveTo(-22,62);X.lineTo(22,62);X.stroke()}
 else if(M=='wavy'){X.moveTo(-34,62);X.quadraticCurveTo(-17,50,0,62);X.quadraticCurveTo(17,74,34,62);X.stroke()}
 else if(M=='o'){X.fillStyle='#5a1414';X.ellipse(0,62,16,20,0,0,7);X.fill();X.stroke()}
 else if(M=='open'||M=='tongue'){X.fillStyle='#6a1818';X.moveTo(-40,44);X.quadraticCurveTo(0,40,40,44);X.quadraticCurveTo(30,100,0,100);X.quadraticCurveTo(-30,100,-40,44);X.fill();X.stroke();if(M=='tongue'){X.fillStyle='#ff8fa3';X.beginPath();X.ellipse(8,94,16,22,.2,0,7);X.fill();X.stroke()}}
 else if(M=='grin'){X.fillStyle='#fff';X.moveTo(-48,42);X.quadraticCurveTo(0,52,48,42);X.quadraticCurveTo(36,96,0,96);X.quadraticCurveTo(-36,96,-48,42);X.fill();X.stroke();X.lineWidth=4;X.beginPath();X.moveTo(-44,58);X.quadraticCurveTo(0,66,44,58);X.stroke()}
 if(o.sweat){X.fillStyle='#bfe8ff';X.lineWidth=5;for(const[sx,sy,k]of[[96,-70,1],[-104,-40,.7]]){X.save();X.translate(sx,sy+((t*60*k)%30));X.scale(k,k);X.beginPath();X.moveTo(0,-20);X.quadraticCurveTo(14,4,0,10);X.quadraticCurveTo(-14,4,0,-20);X.fill();X.stroke();X.restore()}}
 if(o.tear){X.fillStyle='#8fd3ff';X.beginPath();X.ellipse(-50,40+((t*80)%40),9,13,0,0,7);X.fill()}
 X.restore();X.restore();
 if(o.holdR&&hands.R)o.holdR(hands.R[0],hands.R[1]);if(o.holdL&&hands.L)o.holdL(hands.L[0],hands.L[1]);return hands}

// MEMO: the Memopai mascot as an on-set character (image) with stick legs + arms. o: t, hop (0..1), wave, look, flip, glow
function memo(x,y,s,o={}){const t=o.t||0,h=Math.max(0,Math.sin(C(o.hop||0)*Math.PI))*120;const b=Math.sin(t*3)*8;X.save();X.lineCap='round';
 X.globalAlpha=.22;X.fillStyle='#1a1020';X.beginPath();X.ellipse(x,y+6*s,110*s*(1-h/300),18*s,0,0,7);X.fill();X.globalAlpha=1;
 const by=y-h*s-b*s;X.strokeStyle='#151515';X.lineWidth=14*s;for(const d of[-1,1]){X.beginPath();X.moveTo(x+d*40*s,by-150*s);X.lineTo(x+d*48*s,by-8*s);X.stroke();X.fillStyle='#151515';X.beginPath();X.ellipse(x+d*62*s,by-6*s,34*s,15*s,0,0,7);X.fill()}
 if(o.glow)glow(x,by-300*s,360*s,'150,140,255',.4*o.glow);
 if(MAS.complete&&MAS.naturalWidth){const W=330*s,H=W*MAS.height/MAS.width;X.save();X.translate(x,by-150*s);X.scale(o.flip?-1:1,1);X.drawImage(MAS,-W/2,-H+30*s,W,H);X.restore()}
 X.strokeStyle='#151515';X.fillStyle='#151515';X.lineWidth=14*s;for(const d of[-1,1]){const up=d>0&&o.wave;const a0=up?-.9+Math.sin(t*12)*.35:.35;const sx=x+d*120*s,sy=by-190*s;const ex=sx+d*Math.cos(a0)*130*s,ey=sy+Math.sin(a0)*130*s;X.beginPath();X.moveTo(sx,sy);X.lineTo(ex,ey);X.stroke();X.beginPath();X.arc(ex,ey,24*s,0,7);X.fill()}X.restore()}

// ---------- top label card (the scene's subject, e.g. "Your memory 🙃") ----------
// SAFE ZONE 2026-11-19 (owner: "nothing near the screen edges"): the card is at most 780 px wide (x 150..930), its top never above y 300,
// and the font shrinks to fit instead of the card growing. Drawn in SCREEN space.
function label3(text,p=1,y=372){if(p<=0)return;y=Math.max(y,372);X.save();X.setTransform(1,0,0,1,0,0);X.translate(540,y);const k=eo(C(p));X.scale(lerp(.6,1,k),lerp(.6,1,k));X.globalAlpha=C(p*2);
 let fs=86;X.font=`900 ${fs}px 'Inter Display',Inter,'Noto Color Emoji'`;while(X.measureText(text).width>700&&fs>46){fs-=2;X.font=`900 ${fs}px 'Inter Display',Inter,'Noto Color Emoji'`}
 const w=X.measureText(text).width+80,h=fs*1.62;X.shadowColor='rgba(0,0,0,.25)';X.shadowBlur=24;X.shadowOffsetY=8;X.fillStyle='#fff';X.beginPath();X.roundRect(-w/2,-h/2,w,h,28);X.fill();X.shadowColor='transparent';
 X.fillStyle='#111';X.textAlign='center';X.textBaseline='middle';X.fillText(text,0,fs*.05);X.restore()}

// ---------- painted backgrounds (soft gradients, depth blur, light) ----------
function pblur(px,fn){X.save();X.filter=`blur(${px}px)`;fn();X.restore()}
function psky(top,mid,bot,hz=1100){const g=X.createLinearGradient(0,-400,0,hz);g.addColorStop(0,top);g.addColorStop(.6,mid);g.addColorStop(1,bot);X.fillStyle=g;X.fillRect(-3000,-3000,8000,4200)}
function pcloud(x,y,s,c1,c2){X.save();X.translate(x,y);X.scale(s,s);const pts=[[-160,20,90],[-70,-30,110],[40,-50,120],[150,-10,100],[230,30,80],[-230,40,70],[60,30,110]];for(const[a,b,r]of pts){const g=X.createRadialGradient(a-r*.3,b-r*.5,r*.2,a,b,r);g.addColorStop(0,c1);g.addColorStop(1,c2);X.fillStyle=g;X.beginPath();X.arc(a,b,r,0,7);X.fill()}X.restore()}
function pclouds(t,y,c1='#fbfbff',c2='#d9e2f0',n=5,blur=3){pblur(blur,()=>{for(let i=0;i<n;i++){const x=((i*430+t*14)%2200)-500;pcloud(x,y+(i%3)*80+rnd(i)*40,.9+rnd(i+3)*.7,c1,c2)}})}
function prain(t,a=.5,n=90){X.save();X.strokeStyle=`rgba(220,235,255,${a})`;X.lineWidth=3;X.lineCap='round';for(let k=0;k<n;k++){const x=(rnd(k)*1300-100+t*60)%1300-100,y=((rnd(k+9)*2100+t*1700)%2300)-300;X.beginPath();X.moveTo(x,y);X.lineTo(x-10,y+70);X.stroke()}X.restore()}
function psun(x,y,r,t){glow(x,y,r*5,'255,240,170',.75);X.fillStyle='#fffbe0';X.beginPath();X.arc(x,y,r,0,7);X.fill();rays(x,y,t,'255,245,190',.22,12,2600)}
// outdoor ground plane with perspective road; o: hz horizon y, grass, road, wet (puddles), dry (cracked earth), bushes
function proad(t,o={}){const hz=o.hz||1060;X.fillStyle=o.grass||'#8fbf6a';X.fillRect(-3000,hz,8000,3000);
 if(!o.dry)pblur(2,()=>{for(let k=0;k<14;k++){const x=-200+k*110+rnd(k)*40;const r=40+rnd(k+5)*50;const g=X.createRadialGradient(x-r*.3,hz-r*.6,4,x,hz-r*.3,r);g.addColorStop(0,'#9ccc74');g.addColorStop(1,'#5f8f4a');X.fillStyle=g;X.beginPath();X.arc(x,hz-r*.25,r,Math.PI,0);X.fill()}});
 if(o.road!==0){X.fillStyle=o.roadc||'#8d969e';X.beginPath();X.moveTo(470,hz);X.lineTo(610,hz);X.lineTo(1500,2000);X.lineTo(-420,2000);X.closePath();X.fill();
  X.fillStyle='rgba(255,255,255,.85)';for(let k=0;k<8;k++){const a=(k+((t*0)%1))/8,b=(k+.45)/8;const ya=hz+Math.pow(a,2.2)*960,yb=hz+Math.pow(b,2.2)*960;const wa=2+a*20,wb=2+b*20;X.beginPath();X.moveTo(540-wa,ya);X.lineTo(540+wa,ya);X.lineTo(540+wb,yb);X.lineTo(540-wb,yb);X.fill()}
  X.fillStyle='#a9b0b6';X.beginPath();X.moveTo(440,hz);X.lineTo(470,hz);X.lineTo(-420,2000);X.lineTo(-700,2000);X.fill();X.beginPath();X.moveTo(610,hz);X.lineTo(640,hz);X.lineTo(1780,2000);X.lineTo(1500,2000);X.fill()}
 if(o.wet){X.save();X.globalAlpha=.35;for(let k=0;k<7;k++){const x=rnd(k)*1000+40,y=hz+200+rnd(k+3)*700;X.fillStyle='#c8d8e8';X.beginPath();X.ellipse(x,y,90+rnd(k)*80,18+rnd(k+1)*10,0,0,7);X.fill();X.strokeStyle='#fff';X.lineWidth=2;const q=(t*1.2+rnd(k))%1;X.globalAlpha=.35*(1-q);X.beginPath();X.ellipse(x,y,q*60,q*12,0,0,7);X.stroke();X.globalAlpha=.35}X.restore()}
 if(o.dry){const sg=X.createLinearGradient(0,hz,0,2000);sg.addColorStop(0,'#f0d3a2');sg.addColorStop(1,'#dca86c');X.fillStyle=sg;X.fillRect(-3000,hz-2,8000,3000);
  pblur(3,()=>{for(let k=0;k<4;k++){X.fillStyle=k%2?'#efcf98':'#e6c088';X.beginPath();X.ellipse(-200+k*420,hz+8,380,70+rnd(k)*40,0,Math.PI,0);X.fill()}});X.fillStyle=sg;X.fillRect(-3000,hz+6,8000,3000);
  const NU=16,NV=22,PJ=(u,v)=>{const f=Math.pow(v/NV,1.9);return[540+(u/NU-.5)*(900+f*4200),hz+8+f*1050]};const V=[];for(let i=0;i<=NV;i++){V[i]=[];for(let j=0;j<=NU;j++){const ju=(rnd(i*41+j*7)-.5)*.75,jv=(i>0&&i<NV)?(rnd(i*13+j*29)-.5)*.7:0;V[i][j]=PJ(j+ju+(i%2)*.5,i+jv)}}
  for(let i=0;i<NV;i++)for(let j=0;j<NU;j++){const q=[V[i][j],V[i][j+1],V[i+1][j+1],V[i+1][j]];X.beginPath();X.moveTo(...q[0]);for(const z of q.slice(1))X.lineTo(...z);X.closePath();if(rnd(i*7+j*3)>.6){X.fillStyle='rgba(255,240,210,.18)';X.fill()}X.strokeStyle='rgba(120,72,30,.75)';X.lineWidth=1+Math.pow(i/NV,1.5)*7;X.stroke();
   if(rnd(i*5+j)>.55){X.lineWidth=1+i/NV*3;X.beginPath();const c=[(q[0][0]+q[2][0])/2,(q[0][1]+q[2][1])/2];X.moveTo(...q[0]);X.lineTo(c[0]+(rnd(i+j)-.5)*20,c[1]);X.stroke()}}
  X.fillStyle='rgba(255,236,190,.35)';X.fillRect(-3000,hz,8000,120)}
 haze(hz-60,hz+160,o.hazec||'230,240,255',.45)}
// interior room; o: wall, wall2, floor, floor2, win (window x), night, frame (heart picture), lamp, plant, sofa
function proom(t,o={}){const hz=o.hz||1240;const g=X.createLinearGradient(0,-200,0,hz);g.addColorStop(0,o.wall||'#f3dcc4');g.addColorStop(1,o.wall2||'#e6c3a3');X.fillStyle=g;X.fillRect(-3000,-3000,8000,4300);
 for(let k=-12;k<30;k++){X.fillStyle='rgba(255,255,255,.05)';X.fillRect(k*120,-3000,8,4300)}
 X.fillStyle='rgba(0,0,0,.06)';X.fillRect(-3000,hz-60,8000,60);X.fillStyle='#fff8ef';X.fillRect(-3000,hz-28,8000,28);
 const fg=X.createLinearGradient(0,hz,0,2000);fg.addColorStop(0,o.floor||'#c58f62');fg.addColorStop(1,o.floor2||'#9c6a44');X.fillStyle=fg;X.fillRect(-3000,hz,8000,3000);
 X.strokeStyle='rgba(60,30,10,.18)';X.lineWidth=3;for(let k=-8;k<=8;k++){X.beginPath();X.moveTo(540+k*40,hz);X.lineTo(540+k*260,2000);X.stroke()}
 if(o.win!=null){const wx=o.win;X.fillStyle='#fffaf2';X.beginPath();X.roundRect(wx-210,260,420,560,16);X.fill();const sg=X.createLinearGradient(0,280,0,800);if(o.night){sg.addColorStop(0,'#1c2452');sg.addColorStop(1,'#3d4790')}else{sg.addColorStop(0,'#8fd0ff');sg.addColorStop(1,'#e4f5ff')}X.fillStyle=sg;X.fillRect(wx-190,280,380,520);
  X.save();X.beginPath();X.rect(wx-190,280,380,520);X.clip();if(o.night){X.fillStyle='#fff6d8';X.beginPath();X.arc(wx+80,380,40,0,7);X.fill();glow(wx+80,380,160,'255,250,220',.4)}else{pclouds(t,360,'#fff','#e3eefa',3,1);X.fillStyle='#9fd08a';X.beginPath();X.ellipse(wx,820,320,90,0,0,7);X.fill()}if(o.rain)prain(t,.6,30);X.restore();
  X.fillStyle='#fffaf2';X.fillRect(wx-8,280,16,520);X.fillRect(wx-190,530,380,14);
  for(const d of[-1,1]){const cg=X.createLinearGradient(wx+d*200,0,wx+d*260,0);cg.addColorStop(0,o.curtain||'#d9577a');cg.addColorStop(1,o.curtain2||'#b8405f');X.fillStyle=cg;X.beginPath();X.moveTo(wx+d*170,230);X.quadraticCurveTo(wx+d*215,560,wx+d*190,880);X.lineTo(wx+d*290,880);X.lineTo(wx+d*280,230);X.fill()}
  if(!o.night){X.save();X.globalCompositeOperation='screen';X.globalAlpha=.18;X.fillStyle='#fff3c0';X.beginPath();X.moveTo(wx-190,800);X.lineTo(wx+190,800);X.lineTo(wx+500,hz+500);X.lineTo(wx-300,hz+500);X.fill();X.restore()}}
 if(o.frame){const[fx,fy]=o.frame;X.fillStyle='#c99a52';X.beginPath();X.roundRect(fx-110,fy-90,220,180,10);X.fill();X.fillStyle='#fde3ea';X.fillRect(fx-90,fy-70,180,140);X.fillStyle='#ff5a7a';X.beginPath();X.moveTo(fx,fy+40);X.bezierCurveTo(fx-60,fy,fx-40,fy-50,fx,fy-20);X.bezierCurveTo(fx+40,fy-50,fx+60,fy,fx,fy+40);X.fill()}
 if(o.lamp){const lx=o.lamp;X.strokeStyle='#4a3a32';X.lineWidth=10;X.beginPath();X.moveTo(lx,hz+40);X.lineTo(lx,820);X.stroke();X.fillStyle='#ffe6b0';X.beginPath();X.moveTo(lx-80,820);X.lineTo(lx+80,820);X.lineTo(lx+55,710);X.lineTo(lx-55,710);X.fill();glow(lx,800,o.night?560:360,'255,214,150',o.night?.6:.35)}
 if(o.plant){const px=o.plant;X.fillStyle='#d8774a';X.beginPath();X.moveTo(px-60,hz+40);X.lineTo(px+60,hz+40);X.lineTo(px+48,hz-60);X.lineTo(px-48,hz-60);X.fill();for(let k=0;k<7;k++){X.save();X.translate(px,hz-60);X.rotate(-1.2+k*.4);X.fillStyle=k%2?'#4f9a50':'#62b062';X.beginPath();X.ellipse(0,-90,26,90,0,0,7);X.fill();X.restore()}}
 if(o.night){X.save();X.globalCompositeOperation='multiply';X.fillStyle='rgba(90,90,160,.35)';X.fillRect(-3000,-3000,8000,8000);X.restore()}}
function psofa(x,y,s=1,c='#5a7fb5',c2='#4a6a9a'){X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.2;X.fillStyle='#000';X.beginPath();X.ellipse(0,10,420,40,0,0,7);X.fill();X.globalAlpha=1;
 const g=X.createLinearGradient(0,-330,0,0);g.addColorStop(0,c);g.addColorStop(1,c2);X.fillStyle=g;X.beginPath();X.roundRect(-360,-330,720,220,50);X.fill();X.beginPath();X.roundRect(-400,-160,800,150,40);X.fill();X.fillStyle=c2;X.beginPath();X.roundRect(-430,-250,100,250,40);X.fill();X.beginPath();X.roundRect(330,-250,100,250,40);X.fill();X.restore()}

// ---------- craft ladder 2026-11-13 18:00: laundry kit ----------
// washer(x,floorY,s,{door:0..1 open, t, spin:1, glow}) front-loader washing machine standing on the floor
function washer(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.22;X.fillStyle='#000';X.beginPath();X.ellipse(0,6,230,26,0,0,7);X.fill();X.globalAlpha=1;
 rr(-200,-470,400,470,34,'#f4f6f8',9);rr(-200,-470,400,110,34,'#e3e8ee',0);line([[-196,-360],[196,-360]],6,'#c5ced8');
 circ(130,-415,26,'#d7dde4',6);circ(130,-415,8,O,0);rr(-170,-436,150,40,10,'#9fd8ff',5);
 if(o.on){X.fillStyle='#2ecc71';X.beginPath();X.arc(60,-415,9,0,7);X.fill()}
 circ(0,-185,140,'#dfe5ea',8);X.save();X.beginPath();X.arc(0,-185,104,0,7);X.clip();X.fillStyle='#4a5a6e';X.fillRect(-110,-295,220,220);
 const sp=o.spin?t*6:0;for(let k=0;k<5;k++){const a=sp+k*1.26;ell(Math.cos(a)*48,-185+Math.sin(a)*48,42,30,['#e86a5a','#5a8fe8','#f2c94c','#7bc86c','#c77ddb'][k],4,a)}
 if(o.spin){X.fillStyle='rgba(140,200,255,.35)';X.fillRect(-110,-185+Math.sin(t*4)*10,220,120)}X.restore();
 X.globalAlpha=.5;path(()=>{X.arc(0,-185,88,3.6,4.4)},null,10,'#fff');X.globalAlpha=1;
 const d=C(o.door||0);if(d>0){X.save();X.translate(-140,-185);X.scale(Math.cos(d*1.35),1);circ(140,0,118,'rgba(200,230,255,.55)',9);X.restore()}else circ(0,-185,104,null,9);
 X.restore()}
// stink(x,y,t,a,s) rising green stink cloud with wavy lines
function stink(x,y,t,a=1,s=1){if(a<=0)return;X.save();X.globalAlpha=C(a)*.85;for(let k=0;k<7;k++){const ph=((t*.6+k/7)%1),px=x+Math.sin(k*2.1+t*1.5)*70*s+(k-3)*26*s,py=y-ph*360*s,r=(40+ph*70)*s;X.globalAlpha=C(a)*.55*(1-ph);circ(px,py,r,'#9bd36a',0)}
 X.globalAlpha=C(a)*.9;for(let k=0;k<3;k++){const bx=x+(k-1)*70*s;path(()=>{X.moveTo(bx,y-40*s);for(let j=1;j<=6;j++)X.lineTo(bx+Math.sin(t*5+j+k)*18*s,y-40*s-j*40*s)},null,9*s,'#5fa83a')}X.restore()}
// rack(x,floorY,s,t) drying rack with laundry that sways in a breeze
function rack(x,y,s=1,t=0){X.save();X.translate(x,y);X.scale(s,s);line([[-230,0],[-150,-430]],10,'#8a9099');line([[230,0],[150,-430]],10,'#8a9099');line([[-170,-330],[170,-330]],8,'#8a9099');line([[-190,-220],[190,-220]],8,'#8a9099');
 const it=[[-120,-330,'#e86a5a'],[10,-330,'#5a8fe8'],[120,-330,'#f2c94c'],[-70,-220,'#7bc86c'],[80,-220,'#c77ddb']];it.forEach(([ix,iy,c],k)=>{X.save();X.translate(ix,iy);X.rotate(Math.sin(t*2+k)*.06);rr(-46,0,92,110,12,c,6);line([[-30,24],[30,24]],4,'rgba(255,255,255,.5)');X.restore()});X.restore()}
// hoodie(x,y,s,c) a hoodie held by the hood (draw in a holdR callback)
function hoodie(x,y,s=1,c='#e86a5a'){X.save();X.translate(x,y);X.scale(s,s);ell(0,10,60,46,c,7);path(()=>{X.moveTo(-90,40);X.lineTo(90,40);X.lineTo(120,150);X.lineTo(80,160);X.lineTo(70,290);X.lineTo(-70,290);X.lineTo(-80,160);X.lineTo(-120,150);X.closePath()},c,7);rr(-50,190,100,50,14,'rgba(0,0,0,.12)',0);line([[-12,50],[-16,110]],4);line([[12,50],[16,110]],4);X.restore()}

// gift(x,y,s,o): wrapped present box with ribbon + bow; o.col box colour, o.rib ribbon colour, o.shake (deg wobble)
function gift(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate((o.shake||0)*Math.PI/180);X.scale(s,s);const c=o.col||'#4a8fe0',rb=o.rib||'#ffd23f';
 X.shadowColor='rgba(0,0,0,.25)';X.shadowBlur=16;rr(-90,-150,180,150,14,c,7);X.shadowColor='transparent';rr(-100,-176,200,40,10,c,7);
 X.fillStyle=rb;X.fillRect(-14,-176,28,176);X.fillRect(-100,-160,200,16);X.strokeStyle='#151515';X.lineWidth=6;
 for(const d of[-1,1]){X.fillStyle=rb;X.beginPath();X.ellipse(d*34,-196,40,22,d*.5,0,7);X.fill();X.stroke()}circ(0,-190,16,rb,6);
 X.fillStyle='rgba(255,255,255,.25)';X.fillRect(-80,-140,30,130);X.restore()}
// balloon(x,y,s,t,col): floating balloon on a string; (x,y)=string end (hand)
function balloon(x,y,s=1,t=0,col='#ff5a7a'){const bx=x+Math.sin(t*1.7)*14*s,by=y-330*s;X.save();X.strokeStyle='#444';X.lineWidth=3;X.beginPath();X.moveTo(x,y);X.quadraticCurveTo(x+30*s,y-160*s,bx,by+80*s);X.stroke();
 X.fillStyle=col;X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.ellipse(bx,by,62*s,76*s,0,0,7);X.fill();X.stroke();X.fillStyle='rgba(255,255,255,.45)';X.beginPath();X.ellipse(bx-22*s,by-28*s,14*s,22*s,-.4,0,7);X.fill();
 X.fillStyle=col;X.beginPath();X.moveTo(bx-10*s,by+86*s);X.lineTo(bx+10*s,by+86*s);X.lineTo(bx,by+74*s);X.fill();X.restore()}

// --- added 2026-11-16 22:00 (screenshot video): parcel-locker object character with a face, shoebox, camera-roll phone, drifting screenshot cards
function shotCard(x,y,s,rot,a,k){if(s<=0||a<=0)return;X.save();X.globalAlpha=a;X.translate(x,y);X.rotate(rot);X.scale(s,s);
 const cs=['#7cc4f0','#ffd23f','#f28a8a','#9be0a8','#c9a6f0','#f2b36a'];rr(-40,-70,80,140,12,'#fff',5);rr(-30,-58,60,24,5,cs[k%6],0);
 for(let i=0;i<4;i++)rr(-30,-24+i*20,i%2?40:60,10,4,'#c9ced6',0);X.restore()}
function camroll(x,y,s,t,r,n){X.save();X.translate(x,y);X.scale(s,s);
 rr(-320,-660,640,1320,92,'#1b1b1f',10);rr(-298,-638,596,1276,74,'#fafafa',0);
 X.save();X.beginPath();X.roundRect(-298,-638,596,1276,74);X.clip();
 const off=(1-eo(C(r/1.4)))*-2600;const cs=['#7cc4f0','#ffd23f','#f28a8a','#9be0a8','#c9a6f0','#f2b36a','#8fd6d0','#e8e8e8'];
 for(let row=-2;row<40;row++)for(let c=0;c<4;c++){const yy=-470+row*196+off;if(yy<-700||yy>700)continue;const xx=-292+c*147,k=row*4+c;
  X.fillStyle='#fff';X.fillRect(xx,yy,143,192);X.fillStyle=cs[(k*7)%8];X.fillRect(xx+10,yy+10,123,40);X.fillStyle='#d6dae0';for(let i=0;i<5;i++)X.fillRect(xx+10,yy+62+i*24,i%2?80:118,12);
  X.fillStyle='rgba(0,0,0,.08)';X.fillRect(xx,yy+190,143,2)}
 X.fillStyle='rgba(250,250,250,.97)';X.fillRect(-300,-640,600,170);X.font="800 46px Inter";X.fillStyle='#111';X.textAlign='left';X.textBaseline='middle';X.fillText('Screenshots',-250,-520);
 X.font="600 30px Inter";X.fillStyle='#0a84ff';X.textAlign='right';X.fillText('Select',250,-520);
 X.restore();
 if(n){const p=C((r-.5)/.35);if(p>0){X.save();X.translate(0,-360);X.scale(lerp(.5,1,eo(p)),lerp(.5,1,eo(p)));X.globalAlpha=C(p*2);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=30;rr(-290,-70,580,140,70,'#e0533d',0);X.shadowColor='transparent';txt(n,0,4,54,'#fff',0);X.restore()}}
 X.restore()}
function locker(x,y,s,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.25;X.fillStyle='#000';X.beginPath();X.ellipse(0,8,300,34,0,0,7);X.fill();X.globalAlpha=1;
 rr(-260,-1000,520,1000,26,'#f2c230',9);rr(-245,-985,490,60,16,'#e0a91c',0);txt('📦 PARCELS',0,-955,40,'#5a3f00',0,'900 ');
 for(let c=0;c<2;c++)for(let rI=0;rI<5;rI++){const bx=c?40:-230,by=-905+rI*175;if(c===1&&rI===1){continue}
  const open=o.open&&c===1&&rI===3;rr(bx,by,190,160,10,open?'#3a2e1a':'#ffd75a',6);if(!open){rr(bx+150,by+66,18,30,6,'#9a7a1a',0)}
  else{const k=C(o.open);X.save();X.translate(bx,by);X.transform(1,0,-.0,1,0,0);rr(190,0,lerp(190,46,k),160,10,'#ffd75a',6);X.restore();if(o.box)shoebox(bx+95,by+150,.8)}}
 // screen with a face
 const sx=40,sy=-730;rr(sx,sy,190,160,14,'#1f2a38',6);X.save();X.beginPath();X.roundRect(sx+10,sy+10,170,140,10);X.clip();X.fillStyle=o.mood==='happy'?'#2a7d4f':'#2b4a7a';X.fillRect(sx,sy,190,160);
 const cx=sx+95,cy=sy+70,bl=(t%3.1)<.12;
 if(o.mood==='happy'){X.strokeStyle='#bfffd8';X.lineWidth=8;X.lineCap='round';X.beginPath();X.arc(cx-40,cy-5,16,Math.PI*1.1,Math.PI*1.9);X.stroke();X.beginPath();X.arc(cx+40,cy-5,16,Math.PI*1.1,Math.PI*1.9);X.stroke()}
 else{X.fillStyle='#bfe3ff';if(bl){X.fillRect(cx-55,cy-8,30,6);X.fillRect(cx+25,cy-8,30,6)}else{X.beginPath();X.ellipse(cx-40,cy-8,14,18,0,0,7);X.fill();X.beginPath();X.ellipse(cx+40,cy-8,14,18,0,0,7);X.fill()}
  X.strokeStyle='#bfe3ff';X.lineWidth=6;X.beginPath();X.moveTo(cx-60,cy-40);X.lineTo(cx-25,cy-32);X.moveTo(cx+60,cy-40);X.lineTo(cx+25,cy-32);X.stroke()}
 const mo=o.talk?Math.abs(Math.sin(o.talk*14))*16:0;X.fillStyle=o.mood==='happy'?'#bfffd8':'#bfe3ff';X.beginPath();
 if(o.mood==='happy'){X.arc(cx,cy+30,26+mo*.3,0,Math.PI);X.fill()}else{X.ellipse(cx,cy+38,22,4+mo,0,0,7);X.fill()}
 X.restore();
 // little arms (shrug or cheer)
 const up=o.cheer?1:0,sh=o.shrug?C(o.shrug):0;X.lineCap='round';X.strokeStyle='#151515';X.lineWidth=12;
 const arm=(sd)=>{const bx=sd*262,by=-560;const ex=bx+sd*(up?90:lerp(60,110,sh)),ey=by+(up?-170:lerp(80,-40,sh));X.beginPath();X.moveTo(bx,by);X.lineTo(ex,ey);X.stroke();X.fillStyle='#151515';X.beginPath();X.ellipse(ex,ey,22,20,0,0,7);X.fill()};arm(-1);arm(1);
 X.restore()}
function shoebox(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);rr(-80,-80,160,80,8,'#e8743c',5);rr(-88,-96,176,26,6,'#f28a50',5);rr(-20,-96,40,26,0,'#fff',0);X.restore()}
// ---- craft ladder 2026-11-17 09:00: seasonal kit ----
// xtree(x,y,s,t): small Christmas tree standing at (x,y) with twinkling lights + star
function xtree(x,y,s=1,t=0){X.save();X.translate(x,y);X.scale(s,s);gshadow(0,4,150,.25);rr(-30,-70,60,70,8,'#7a4a2a',5);rr(-70,-40,140,40,10,'#c4523f',5);
 const tiers=[[-70,210,150],[-200,170,140],[-320,125,130]];
 for(const[ty,w,h]of tiers){X.fillStyle='#2f8a4e';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-w,ty);X.lineTo(w,ty);X.lineTo(0,ty-h);X.closePath();X.fill();X.stroke();X.fillStyle='rgba(255,255,255,.12)';X.beginPath();X.moveTo(-w*.2,ty-h*.1);X.lineTo(0,ty-h);X.lineTo(-w*.55,ty-h*.1);X.fill()}
 const cols=['#ffd23f','#ff5a7a','#7cd0ff','#7cf0a0'];for(let k=0;k<14;k++){const a=k*2.39,rr2=(k%5)/5,lx=Math.sin(a)*(40+rr2*120),ly=-90-k*22;const on=.5+.5*Math.sin(t*4+k*1.7);X.globalAlpha=.4+.6*on;circ(lx*(1-(-ly-90)/400),ly,9,cols[k%4],0);X.globalAlpha=1}
 X.fillStyle='#ffd23f';X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();for(let k=0;k<10;k++){const rad=k%2?18:40,a=-Math.PI/2+k*Math.PI/5;X.lineTo(Math.cos(a)*rad,-455+Math.sin(a)*rad)}X.closePath();X.fill();X.stroke();glow(0,-455,90,'255,220,90',.45);X.restore()}
// psnow(t,a,n): soft falling snow over the whole frame (world coords)
function psnow(t,a=.8,n=110){X.save();for(let k=0;k<n;k++){const sx=(k*137.5)%1500-200,sp=60+(k%7)*18,yy=((k*311)%2100+t*sp)%2100-100,xx=sx+Math.sin(t*1.2+k)*24,rad=4+(k%4)*2.5;X.globalAlpha=a*(.45+(k%3)*.2);X.fillStyle='#fff';X.beginPath();X.arc(xx,yy,rad,0,7);X.fill()}X.restore()}
// tap(): chrome wall tap over a sink/pot; o.drip=1 animates a water drop forming, falling and rippling every o.per s (offset o.off),
// o.fall = drop distance (px, unscaled), o.fixed = 0..1 shows a green ✅ sparkle (no drip). Sync drip SFX to the same per/off.
function tap(x,y,s=1,o={}){const t=o.t||0,per=o.per||.85,off=o.off||0,fall=o.fall||300;X.save();X.translate(x,y);X.scale(s,s);
 rr(-150,-40,60,80,14,'#b9c2cc',6);rr(-100,-28,170,56,26,'#d6dde5',6);path(()=>{X.moveTo(40,-28);X.quadraticCurveTo(130,-30,130,40);X.lineTo(130,70);X.lineTo(90,70);X.lineTo(90,40);X.quadraticCurveTo(90,22,40,26);X.closePath()},'#d6dde5',6);
 ell(110,72,26,10,'#9aa6b2',4);rr(-60,-100,90,60,16,'#e5484d',5);rr(-30,-60,30,36,6,'#b9c2cc',5);X.fillStyle='rgba(255,255,255,.7)';X.fillRect(-90,-20,120,8);
 if(o.drip){const ph=(((t-off)/per)%1+1)%1;const dx=110;
  if(ph<.55){const k=ph/.55;X.save();X.fillStyle='#7cc4ff';X.strokeStyle='#151515';X.lineWidth=4;X.beginPath();const r=8+k*14;X.ellipse(dx,82+r,r*.8,r,0,0,7);X.fill();X.stroke();X.restore()}
  else if(ph<.75){const k=(ph-.55)/.2,yy=100+k*k*fall;X.save();X.fillStyle='#7cc4ff';X.strokeStyle='#151515';X.lineWidth=4;X.beginPath();X.moveTo(dx,yy-36);X.quadraticCurveTo(dx+22,yy,dx,yy+18);X.quadraticCurveTo(dx-22,yy,dx,yy-36);X.fill();X.stroke();X.restore()}
  else{const k=(ph-.75)/.25;X.save();X.globalAlpha=1-k;X.strokeStyle='#bfe3ff';X.lineWidth=6;for(let j=0;j<2;j++){X.beginPath();X.ellipse(dx,100+fall+10,30+k*90+j*30,8+k*20+j*6,0,0,7);X.stroke()}
   for(let j=0;j<4;j++){circ(dx+(j-1.5)*26*(1+k),100+fall-k*70*Math.sin((j+1)*.8),7,'#7cc4ff',0)}X.restore()}}
 if(o.fixed>0){sparkles(110,180,C(o.fixed),10,160,'#7cf0a0')}
 X.restore()}

// ---------- craft ladder 2026-11-17: wedding kit ----------
// string lights hanging in catenaries across the top of a room
function strlights(t,y=200,n=4,sag=90){for(let k=0;k<n;k++){const x0=-80+k*310,x1=x0+330;X.strokeStyle='rgba(60,40,30,.55)';X.lineWidth=3;X.beginPath();X.moveTo(x0,y);X.quadraticCurveTo((x0+x1)/2,y+sag*2,x1,y);X.stroke();
 for(let j=1;j<8;j++){const u=j/8,bx=x0+(x1-x0)*u,by=(1-u)*(1-u)*y+2*u*(1-u)*(y+sag*2)+u*u*y;const tw=.65+.35*Math.sin(t*3+j*1.7+k);glow(bx,by+10,46,'255,214,140',.5*tw);circ(bx,by+10,9,'#fff3c4',0)}}}
// flower arch (behind the couple's table)
function farch(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);X.strokeStyle='#f6efe6';X.lineWidth=26;X.beginPath();X.moveTo(-300,0);X.lineTo(-300,-420);X.arc(0,-420,300,Math.PI,0);X.lineTo(300,0);X.stroke();
 for(let k=0;k<26;k++){const a=Math.PI+k/25*Math.PI,r=300,fx=Math.cos(a)*r,fy=-420+Math.sin(a)*r;circ(fx,fy,22+(k%3)*6,['#ffb3c6','#fff','#ffd6a5','#f28bb0'][k%4],3);if(k%2)ell(fx+18,fy+14,16,9,'#7cbf7c',0)}
 for(const d of[-1,1])for(let k=0;k<5;k++)circ(d*300+(k%2?14:-12),-60-k*70,20,['#ffb3c6','#fff','#f28bb0'][k%3],3);X.restore()}
// round guest table with white cloth (o.num = name card, o.flowers, o.glass)
function rtable(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.2;ell(0,10,300,34,'#000',0);X.globalAlpha=1;
 const g=X.createLinearGradient(0,-170,0,0);g.addColorStop(0,'#ffffff');g.addColorStop(1,'#e6e8f0');X.fillStyle=g;X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-280,-150);X.quadraticCurveTo(-300,-60,-260,0);X.quadraticCurveTo(0,30,260,0);X.quadraticCurveTo(300,-60,280,-150);X.closePath();X.fill();X.stroke();
 ell(0,-150,280,46,'#fbfbff',7);if(o.flowers!==0){for(let k=0;k<5;k++)circ(-30+k*15,-196-(k%2)*16,18,['#ffb3c6','#fff','#f28bb0'][k%3],3);rr(-18,-180,36,30,6,'#cfe8ff',4)}
 if(o.num){rr(80,-200,90,64,8,'#fff',5);txt(o.num,125,-168,44,'#151515',0)}if(o.glass)champ(-150,-150,1);X.restore()}
function champ(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);X.strokeStyle='#151515';X.lineWidth=5;X.fillStyle='rgba(255,226,140,.9)';X.beginPath();X.moveTo(-22,-110);X.lineTo(22,-110);X.lineTo(14,-50);X.quadraticCurveTo(0,-38,-14,-50);X.closePath();X.fill();X.stroke();X.beginPath();X.moveTo(0,-42);X.lineTo(0,-6);X.moveTo(-20,-4);X.lineTo(20,-4);X.stroke();for(let k=0;k<3;k++)circ(-6+k*6,-90+k*12,3,'#fff',0);X.restore()}
// tiny kids' table with a crayon drawing (front edge at y)
function kidtable(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.22;ell(0,180,330,30,'#000',0);X.globalAlpha=1;
 for(const d of[-1,1])rr(d*260-14,0,28,180,8,'#f2a65a',5);rr(-330,-46,660,56,12,'#ffd23f',7);rr(-330,6,660,22,6,'#e8b92c',0);
 X.save();X.rotate(-.06);rr(-120,-70,200,30,4,'#fff',4);X.restore();line([[-90,-58],[-40,-62],[0,-54]],4,'#e0533d');
 const cs=['#e0533d','#4a8fe0','#7cc47c','#b07ae0'];for(let k=0;k<4;k++){X.save();X.translate(120+k*34,-56);X.rotate(.3+k*.2);rr(-6,-26,12,52,4,cs[k],3);X.restore()}X.restore()}
function crayon(x,y,s=1,col='#4a8fe0'){X.save();X.translate(x,y);X.scale(s,s);X.rotate(-.5);rr(-9,-44,18,80,5,col,4);path(()=>{X.moveTo(-9,-44);X.lineTo(0,-64);X.lineTo(9,-44)},col,4);X.restore()}
function hallW(t,o={}){proom(t,{win:null,frame:null,plant:0,lamp:0,wall:o.sun?'#fbe9df':'#f1d7cc',wall2:o.sun?'#f3d2c2':'#ddb8a8',floor:'#d9b38c',floor2:'#b48a62'});
 strlights(t,170,4,80);pblur(5,()=>{farch(540,1240,1.1);rtable(170,1300,.7,{flowers:1});rtable(910,1300,.7,{flowers:1})});
 glow(540,700,600,'255,226,170',o.sun?.5:.32)}

// craft ladder 2026-11-17 18:00: hallway() front-door set (promoted from dino_look3), wclock(), tupper() food container with MOM tape + stack() wobbling tower
function wclock(x,y,s,h,m){X.save();X.translate(x,y);X.scale(s,s);circ(0,0,90,'#fff',8);for(let k=0;k<12;k++){const a=k/12*Math.PI*2;line([[Math.sin(a)*70,-Math.cos(a)*70],[Math.sin(a)*80,-Math.cos(a)*80]],5,'#333')}
 const ha=((h%12)+m/60)/12*Math.PI*2,ma=m/60*Math.PI*2;line([[0,0],[Math.sin(ha)*45,-Math.cos(ha)*45]],10,'#151515');line([[0,0],[Math.sin(ma)*66,-Math.cos(ma)*66]],7,'#151515');circ(0,0,8,'#e0533d',0);X.restore()}
function hallway(t,o={}){proom(t,Object.assign({win:null,frame:null,plant:180,lamp:0,wall:'#f4e3c9',wall2:'#e8cda8',floor:'#b98a5e',floor2:'#94673f'},o));
 const dx=o.dx||760;X.save();rr(dx-200,420,400,830,14,'#fff8ef',0);rr(dx-170,450,340,800,10,o.doorc||'#3f7f9e',8);
 rr(dx-120,500,240,250,12,o.night?'#2a3466':(o.rainy?'#9fb2c7':'#cfeeff'),6);if(o.rainy){X.save();X.beginPath();X.rect(dx-120,500,240,250);X.clip();prain(t,.7,25);X.restore()}else if(!o.night)glow(dx,620,260,'255,250,220',.4);
 circ(dx+120,880,22,'#e8c15a',6);rr(dx-110,800,220,30,8,'rgba(0,0,0,.15)',0);
 X.restore();
 // hooks + coats on the left wall
 line([[90,640],[330,640]],12,'#7a5a3a');for(const[cx,c]of[[150,'#e86a5a'],[270,'#7bb36a']]){line([[cx,640],[cx,670]],8,'#555');path(()=>{X.moveTo(cx-55,670);X.lineTo(cx+55,670);X.lineTo(cx+70,900);X.lineTo(cx-70,900);X.closePath()},c,6)}
 if(o.clock)wclock(545,560,.6,7,52)}
// ---- craft ladder: food container ("Mom's Tupperware") + wobbling stack, marker tape "MOM" on the front ----
const LIDS=['#e0533d','#4a8fe0','#f2b33d','#7bb36a','#b07ae0','#e86aa0','#3dbfb0'];
function tupper(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);const w=o.w||150,h=o.h||70,lid=o.lid||'#4a8fe0';
 // body (translucent) with optional soup inside
 path(()=>{X.moveTo(-w/2,-h);X.lineTo(w/2,-h);X.lineTo(w/2-10,0);X.lineTo(-w/2+10,0);X.closePath()},'rgba(235,245,250,.92)',5);
 if(o.full)path(()=>{X.moveTo(-w/2+6,-h+16);X.lineTo(w/2-6,-h+16);X.lineTo(w/2-13,-5);X.lineTo(-w/2+13,-5);X.closePath()},o.full,0);
 X.fillStyle='rgba(255,255,255,.55)';X.fillRect(-w/2+14,-h+8,10,h-18);
 rr(-w/2-8,-h-18,w+16,22,9,lid,5);
 if(o.tag!==0){X.save();X.rotate(-.04);rr(-36,-h+14,72,30,4,'#fffbe6',3);X.font="800 22px 'Comic Sans MS',Inter";X.fillStyle='#222';X.textAlign='center';X.textBaseline='middle';X.fillText('MOM',0,-h+30);X.restore()}
 X.restore()}
function stack(x,y,s,n,t=0,o={}){const wob=o.wob||0;let yy=0;for(let i=0;i<n;i++){const k=i/(Math.max(1,n-1));const sway=Math.sin(t*7+i*.6)*wob*k*28;const w=150-((i*37)%40);const h=58+((i*23)%26);
  tupper(x+sway*s+(((i*53)%30)-15)*s,y+yy*s,s,{w,h,lid:LIDS[(i+(o.off||0))%LIDS.length],rot:sway*.004,full:o.full,tag:(i%2==0||o.full)?1:0});yy-=h+22}}

// ---- craft ladder 2026-11-17 20:00: car kit ----
// engIcon(x,y,s,on,t): the orange check-engine warning symbol (glows + pulses when on)
function engIcon(x,y,s=1,on=1,t=0){X.save();X.translate(x,y);X.scale(s,s);const c=on?'#ffa21a':'#4a4f5a';
 if(on)glow(0,0,150,'255,160,30',.55+.15*Math.sin(t*6));
 X.fillStyle=c;X.strokeStyle=c;X.lineWidth=10;X.lineJoin='round';
 X.fillRect(-46,-26,84,56);X.fillRect(-20,-44,34,18);X.fillRect(-62,-12,16,30);X.fillRect(38,-14,14,12);X.fillRect(38,8,14,12);X.fillRect(52,-20,10,46);
 X.restore()}
// pcar(x,groundY,s,o): side-view hatchback, front = +x. o: col, t, spin (wheel speed), steam (0..1), flip, driver:{eyes,mouth,brow,sweat}, light (dash icon in window), bounce
function pcar(x,y,s=1,o={}){const t=o.t||0,col=o.col||'#e2533d',col2=o.col2||'#b93a28';X.save();X.translate(x,y-(o.bounce?Math.abs(Math.sin(t*9))*6:0));X.scale(s*(o.flip?-1:1),s);
 X.save();X.globalAlpha=.22;X.fillStyle='#000';X.beginPath();X.ellipse(0,8,470,26,0,0,7);X.fill();X.restore();
 path(()=>{X.moveTo(-300,-250);X.lineTo(-210,-460);X.quadraticCurveTo(-200,-480,-170,-480);X.lineTo(150,-480);X.quadraticCurveTo(180,-480,200,-455);X.lineTo(330,-260);X.closePath()},col,8);
 rr(-450,-270,900,190,60,col,8);rr(-430,-160,860,40,18,col2,0);
 path(()=>{X.moveTo(-270,-265);X.lineTo(-195,-440);X.lineTo(-20,-440);X.lineTo(-20,-265);X.closePath()},'#bfe1f2',6);
 path(()=>{X.moveTo(10,-265);X.lineTo(10,-440);X.lineTo(150,-440);X.lineTo(285,-265);X.closePath()},'#bfe1f2',6);
 X.save();X.globalAlpha=.45;line([[-150,-420],[-210,-290]],14,'#fff');line([[90,-420],[40,-300]],14,'#fff');X.restore();
 if(o.driver){const d=o.driver;X.save();path(()=>{X.moveTo(10,-265);X.lineTo(10,-440);X.lineTo(150,-440);X.lineTo(285,-265);X.closePath()},null,0);X.clip();
  X.scale(o.flip?-1:1,1);const hx=(o.flip?-1:1)*120;circ(hx,-330,78,'#fff',7);ell(hx+18,-345,15,20,'#151515',0);ell(hx+52,-345,13,18,'#151515',0);circ(hx+22,-352,5,'#fff',0);circ(hx+55,-352,5,'#fff',0);
  path(()=>{X.arc(hx+34,-305,20,0.15,Math.PI-.15)},null,6);path(()=>{X.moveTo(hx-20,-405);X.quadraticCurveTo(hx+10,-450,hx+30,-400)},null,8);X.restore()}
 line([[-60,-230],[-20,-230]],10,'#333');line([[150,-230],[190,-230]],10,'#333');
 rr(400,-230,52,44,14,'#ffe9a0',5);rr(-452,-235,36,50,10,'#ff5a4a',5);
 for(const wx of[-270,270]){circ(wx,-80,98,'#222',8);circ(wx,-80,52,'#c8ccd2',6);const a=t*(o.spin||0);for(let k=0;k<5;k++){const b=a+k*Math.PI*2/5;line([[wx,-80],[wx+Math.cos(b)*44,-80+Math.sin(b)*44]],7,'#8a9099')}circ(wx,-80,12,'#555',0)}
 X.restore();
 if(o.steam>0){for(let k=0;k<7;k++){const ph=(t*.5+k/7)%1;X.save();X.globalAlpha=o.steam*.55*Math.sin(ph*Math.PI);X.fillStyle='#eef1f5';X.beginPath();X.arc(x+(o.flip?-1:1)*(320*s)+Math.sin(k*2+t)*30,y-300*s-ph*420,(40+ph*70)*s,0,7);X.fill();X.restore()}}}
// towtruck(x,groundY,s,o): yellow tow truck, front = +x; o.flip, o.t, o.spin, o.beacon (blink)
function towtruck(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);
 X.save();X.globalAlpha=.22;X.fillStyle='#000';X.beginPath();X.ellipse(-80,8,560,26,0,0,7);X.fill();X.restore();
 rr(-620,-250,700,90,20,'#5b6270',8);line([[-600,-250],[-450,-420],[-380,-420]],18,'#3b4250');circ(-380,-410,16,'#3b4250',0);line([[-380,-410],[-380,-300]],6,'#222');
 rr(60,-480,330,400,46,'#f2b632',8);path(()=>{X.moveTo(110,-450);X.lineTo(300,-450);X.lineTo(360,-320);X.lineTo(110,-320);X.closePath()},'#bfe1f2',6);
 rr(380,-200,40,60,12,'#ffe9a0',5);rr(-640,-190,640,80,20,'#f2b632',8);txt('TOW',-300,-148,52,'#3b4250',0);
 const on=Math.sin(t*14)>0;rr(170,-530,90,50,18,on?'#ff8a00':'#a85a10',6);if(on)glow(215,-505,160,'255,150,30',.6);
 for(const wx of[-470,-200,250]){circ(wx,-80,90,'#222',8);circ(wx,-80,44,'#c8ccd2',6);const a=t*(o.spin||0);line([[wx,-80],[wx+Math.cos(a)*36,-80+Math.sin(a)*36]],7,'#8a9099')}
 X.restore()}

// ---- craft ladder 2026-11-17 22:00: Secret Santa kit ----
// fresh(x,y,s,o): little pine-tree car air freshener on a string (top of string at x,y). o: t (swing), price ('€2.49' sticker), string (len px, default 70)
function fresh(x,y,s=1,o={}){const t=o.t||0,L=o.string==null?70:o.string;X.save();X.translate(x,y);X.rotate(Math.sin(t*2.2)*.12*(o.swing==null?1:o.swing));X.scale(s,s);
 X.strokeStyle='#d8c08a';X.lineWidth=4;X.beginPath();X.moveTo(0,0);X.lineTo(0,L);X.stroke();X.translate(0,L);
 X.fillStyle='#2fa34a';X.strokeStyle='#151515';X.lineWidth=6;X.lineJoin='round';X.beginPath();X.moveTo(0,0);X.lineTo(34,40);X.lineTo(18,40);X.lineTo(48,82);X.lineTo(26,82);X.lineTo(60,128);X.lineTo(10,128);X.lineTo(10,150);X.lineTo(-10,150);X.lineTo(-10,128);X.lineTo(-60,128);X.lineTo(-26,82);X.lineTo(-48,82);X.lineTo(-18,40);X.lineTo(-34,40);X.closePath();X.fill();X.stroke();
 X.fillStyle='rgba(255,255,255,.25)';X.beginPath();X.moveTo(0,8);X.lineTo(-24,40);X.lineTo(-8,40);X.closePath();X.fill();
 if(o.price){X.save();X.translate(30,96);X.rotate(-.22);rr(-34,-17,68,34,8,'#ffd23f',4);txt(o.price,0,2,20,'#111',0,'800 ');X.restore()}
 X.restore()}
// teabox(x,y,s,o): a fancy tea gift box with a bow (bottom-centre at x,y). o: col
function teabox(x,y,s=1,o={}){const c=o.col||'#2f6d5a';X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.2;ell(0,4,120,16,'#000',0);X.globalAlpha=1;
 rr(-110,-150,220,150,16,c,6);rr(-118,-170,236,40,12,'#3f8a72',6);rr(-14,-170,28,170,4,'#ffd23f',0);X.strokeStyle='#151515';X.lineWidth=5;X.strokeRect(-14,-170,28,170);
 X.fillStyle='#ffd23f';X.strokeStyle='#151515';X.lineWidth=5;for(const d of[-1,1]){X.beginPath();X.ellipse(d*32,-186,34,18,d*.4,0,7);X.fill();X.stroke()}circ(0,-182,14,'#ffd23f',5);
 rr(-80,-110,160,64,12,'#f6efe1',4);txt('TEA 🍵',0,-76,30,'#2f4a3f',0,"800 ");X.restore()}
// santabowl(x,y,s): Santa hat turned upside down as the name-draw bowl, paper slips sticking out
function santabowl(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);for(let k=0;k<4;k++){X.save();X.rotate(-.5+k*.32);rr(-14,-120,28,70,4,'#fff',4);X.restore()}
 X.fillStyle='#e2353a';X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.moveTo(-90,-60);X.quadraticCurveTo(-80,40,0,46);X.quadraticCurveTo(80,40,90,-60);X.closePath();X.fill();X.stroke();rr(-100,-78,200,36,18,'#fff',6);X.restore()}

// ---------- craft ladder 2026-11-18: bathroom / shower kit ----------
// bathroom(t,{water,steam,dim}): tiled wall, chrome shower head at top-left, glass screen edge, optional falling water + steam
function bathroom(t,o={}){const g=X.createLinearGradient(0,-200,0,1500);g.addColorStop(0,'#cfe6ee');g.addColorStop(1,'#a9cbd8');X.fillStyle=g;X.fillRect(-3000,-3000,8000,6000);
 X.strokeStyle='rgba(255,255,255,.55)';X.lineWidth=5;for(let y=-200;y<1500;y+=130){X.beginPath();X.moveTo(-3000,y);X.lineTo(5000,y);X.stroke()}for(let x=-1000;x<2200;x+=130)for(let y=-200;y<1500;y+=260){X.beginPath();X.moveTo(x,y);X.lineTo(x,y+130);X.stroke();X.beginPath();X.moveTo(x+65,y+130);X.lineTo(x+65,y+260);X.stroke()}
 X.fillStyle='#e9eef2';X.fillRect(-3000,1500,8000,1500);X.fillStyle='rgba(0,0,0,.08)';X.fillRect(-3000,1500,8000,24);
 if(o.shower!==0){const sx=o.sx||300;X.save();X.translate(0,o.sy||0);X.lineCap='round';X.strokeStyle='#9aa7b4';X.lineWidth=18;X.beginPath();X.moveTo(-40,330);X.lineTo(sx-40,330);X.lineTo(sx,390);X.stroke();X.fillStyle='#c8d2dc';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.ellipse(sx+20,410,110,34,.12,0,7);X.fill();X.stroke();
  if(o.water){X.globalAlpha=.55*o.water;for(let k=0;k<26;k++){const xx=sx-70+k*7.5+Math.sin(k)*6,q=(t*2.6+rnd(k))%1;X.strokeStyle=k%2?'#4aa3d8':'#7fc4e8';X.lineWidth=5;X.beginPath();X.moveTo(xx+q*(k-13)*14,450+q*900);X.lineTo(xx+(q+.06)*(k-13)*14,450+(q+.06)*900);X.stroke()}X.globalAlpha=1}X.restore()}
 if(o.glass){X.save();X.globalAlpha=.18;X.fillStyle='#e8f6ff';X.fillRect(o.glass,200,1200,1300);X.globalAlpha=.6;X.strokeStyle='#d4dde6';X.lineWidth=14;X.beginPath();X.moveTo(o.glass,200);X.lineTo(o.glass,1500);X.stroke();X.restore()}
 if(o.steam){X.save();for(let k=0;k<9;k++){const q=(t*.15+rnd(k+4))%1;X.globalAlpha=.22*o.steam*Math.sin(q*Math.PI);X.fillStyle='#ffffff';X.beginPath();X.ellipse(rnd(k)*1100,1300-q*1200,220,120,0,0,7);X.fill()}X.restore()}
 if(o.dim){X.save();X.globalCompositeOperation='multiply';X.fillStyle=`rgba(120,130,170,${.4*o.dim})`;X.fillRect(-3000,-3000,8000,8000);X.restore()}}
// sink(x,y,s): small wall basin with a tap and a mirror edge (a perch for memo())
function sink(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);rr(-170,-10,340,70,30,'#ffffff',7);X.fillStyle='#dfe7ee';X.beginPath();X.ellipse(0,10,130,26,0,0,7);X.fill();rr(-28,60,56,260,10,'#f4f6f8',6);rr(-16,-70,32,64,8,'#b8c4cf',5);rr(-16,-70,70,22,8,'#b8c4cf',5);X.restore()}
// drops(x,y,t,a): water drips falling off a wet character (x,y = top of the area)
function drops(x,y,t,a=1,w=240){X.save();X.globalAlpha=.8*a;for(let k=0;k<8;k++){const q=(t*1.4+rnd(k+9))%1;const xx=x-w/2+rnd(k)*w,yy=y+q*520;X.fillStyle='#7fc4e8';X.beginPath();X.moveTo(xx,yy-16);X.quadraticCurveTo(xx+9,yy,xx,yy+6);X.quadraticCurveTo(xx-9,yy,xx,yy-16);X.fill()}X.restore()}
// ffplate(x,y,s,n): plate of fish fingers (n left) with a dollop of ketchup
function ffplate(x,y,s=1,n=5){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle='rgba(0,0,0,.18)';X.beginPath();X.ellipse(0,18,170,34,0,0,7);X.fill();X.fillStyle='#ffffff';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.ellipse(0,0,165,42,0,0,7);X.fill();X.stroke();X.strokeStyle='#d6dde4';X.lineWidth=4;X.beginPath();X.ellipse(0,0,120,28,0,0,7);X.stroke();
 for(let k=0;k<n;k++){X.save();X.translate(-80+k*38,-14+(k%2)*8);X.rotate(-.25+k*.12);rr(-46,-13,92,26,10,'#e8a33a',5);X.fillStyle='rgba(255,255,255,.25)';X.fillRect(-36,-8,60,5);X.restore()}X.fillStyle='#d8322c';X.beginPath();X.arc(110,-6,22,0,7);X.fill();X.restore()}
// ffinger(x,y,s,rot): one fish finger (for holdR/holdL)
function ffinger(x,y,s=1,rot=-.4){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);rr(-55,-15,110,30,11,'#e8a33a',6);X.fillStyle='rgba(255,255,255,.3)';X.fillRect(-42,-9,70,6);X.restore()}

// ---------- craft ladder 2026-11-18 12:00: arrivals hall + cardboard sign ----------
// arrivals(t,{night,warm}) airport arrivals hall: big window (night sky + plane lights), ARRIVALS board, sliding doors, glossy floor
function arrivals(t,o={}){const n=o.night;const g=X.createLinearGradient(0,-200,0,1250);g.addColorStop(0,n?'#aeb6c6':'#e6ebf1');g.addColorStop(1,n?'#8f99ab':'#cdd5df');X.fillStyle=g;X.fillRect(-3000,-3000,8000,4300);
 X.save();X.beginPath();X.rect(-200,380,1480,560);X.clip();const sk=X.createLinearGradient(0,380,0,940);if(n){sk.addColorStop(0,'#141c3a');sk.addColorStop(1,'#3a4772')}else{sk.addColorStop(0,'#ff9e6b');sk.addColorStop(1,'#ffd9a0')}X.fillStyle=sk;X.fillRect(-200,380,1480,560);
 if(n){for(let i=0;i<30;i++){X.globalAlpha=.4+.6*Math.abs(Math.sin(t*2+i));circ(-150+rnd(i)*1400,400+rnd(i+5)*300,2+rnd(i+2)*2,'#fff',0)}X.globalAlpha=1;const px=(t*90)%1700-300;circ(px,520,7,(t%1<.5)?'#ff4a4a':'#fff',0);glow(px,520,40,'255,120,120',.5)}else psun(820,700,90,t);
 X.fillStyle=n?'#232b45':'#a38b8a';X.fillRect(-200,860,1480,80);X.restore();
 X.fillStyle=n?'#d7dce4':'#f1f3f6';for(let k=0;k<6;k++)X.fillRect(-200+k*300,380,18,560);X.fillRect(-200,370,1480,20);X.fillRect(-200,930,1480,24);
 // board
 rr(640,130,330,90,14,'#1b1f2a',5);txt('ARRIVALS',770,176,46,'#ffd23f',0);txt('✈',915,176,46,'#ffd23f',0,'400 ');
 // sliding doors
 rr(330,960,420,300,8,n?'#6f7c93':'#b9c6d6',6);rr(340,970,195,290,4,'rgba(200,230,255,.45)',0);rr(545,970,195,290,4,'rgba(200,230,255,.45)',0);
 const fg=X.createLinearGradient(0,1240,0,2000);fg.addColorStop(0,n?'#b9c0cb':'#e2e5ea');fg.addColorStop(1,n?'#98a1ae':'#c4cad3');X.fillStyle=fg;X.fillRect(-3000,1240,8000,3000);X.strokeStyle='rgba(0,0,0,.07)';X.lineWidth=3;for(let k=-8;k<=8;k++){X.beginPath();X.moveTo(540+k*50,1240);X.lineTo(540+k*300,2000);X.stroke()}
 X.save();X.globalAlpha=.12;rr(330,1250,420,120,10,'#fff',0);X.restore();
 if(o.warm)glow(540,700,800,'255,220,160',.35)}
// csign(x,y,s,text,{rev:0..1 marker reveal, rot, heart}) cardboard sign (taped box flap) with marker writing
function csign(x,y,s=1,text='WELCOME HOME',o={}){const rev=o.rev==null?1:o.rev;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);X.shadowColor='rgba(0,0,0,.25)';X.shadowBlur=14;
 path(()=>{X.moveTo(-210,-120);X.lineTo(205,-128);X.lineTo(214,118);X.lineTo(-206,124);X.closePath()},'#d6a76a',6);X.shadowColor='transparent';
 X.strokeStyle='rgba(120,80,30,.35)';X.lineWidth=4;X.beginPath();X.moveTo(-200,-60);X.lineTo(205,-64);X.stroke();
 rr(-60,-140,120,34,4,'rgba(240,235,200,.85)',0);
 X.save();X.beginPath();X.rect(-200,-120,400*rev,250);X.clip();const ws=text.split(' ');
 X.font="900 66px 'Comic Sans MS','Inter Display',Inter";X.fillStyle='#1a1a1a';X.textAlign='center';X.textBaseline='middle';X.save();X.rotate(-.04);X.fillText(ws[0]||'',-10,-30);X.fillText(ws.slice(1).join(' '),-30,40);X.restore();
 if(o.heart!==0){X.save();X.translate(150,50);X.rotate(.2);X.fillStyle='#e8463c';X.beginPath();X.moveTo(0,22);X.bezierCurveTo(-40,-6,-26,-38,0,-18);X.bezierCurveTo(30,-42,40,-4,0,22);X.fill();X.restore()}
 X.restore();X.restore()}

// ---------- craft ladder 2026-11-18 14:00 (Dad's 60th): dad (glasses + moustache), cake(), muffin(), bunting(), bakery(), cakebox() ----------
function specs(hx,hy,s){X.save();X.translate(hx,hy);X.scale(s,s);X.strokeStyle='#3a2a20';X.lineWidth=7;X.fillStyle='rgba(190,225,255,.16)';
 for(const d of[-1,1]){X.beginPath();X.roundRect(d*50-50,-56,100,78,22);X.fill();X.stroke()}X.beginPath();X.moveTo(-8,-22);X.quadraticCurveTo(0,-30,8,-22);X.stroke();X.restore()}
function stache(hx,hy,s,c='#9aa0aa'){X.save();X.translate(hx,hy);X.scale(s,s);X.fillStyle=c;X.strokeStyle='#151515';X.lineWidth=4;X.beginPath();
 X.moveTo(0,-6);X.bezierCurveTo(-30,-22,-62,-12,-70,10);X.bezierCurveTo(-48,4,-22,8,0,4);X.bezierCurveTo(22,8,48,4,70,10);X.bezierCurveTo(62,-12,30,-22,0,-6);X.closePath();X.fill();X.stroke();X.restore()}
// dad(x,y,s,o) = sm() with grey spiky hair + glasses + moustache (pass any sm options)
function dad(x,y,s,o={}){sm(x,y,s,Object.assign({hair:'spike',hairc:'#b8bdc6'},o));const fl=o.flip?-1:1,lk=o.look||[0,0];const hx=x+(lk[0]||0)*14*s*fl,hy=y-845*s;
 specs(hx+(lk[0]||0)*6*s*fl,hy+82*s+(lk[1]||0)*10*s,s*1.0);stache(hx,hy+(o.mouth==='open'||o.mouth==='o'||o.mouth==='grin'?100:112)*s,s*.85)}
// cake(x,y,s,{tiers,num,lit,t}) two-tier birthday cake on a stand, number candles
function cake(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.2;ell(0,10,230,26,'#000',0);X.globalAlpha=1;rr(-40,-40,80,40,8,'#e9eef5',5);ell(0,-40,230,30,'#ffffff',6);
 rr(-200,-230,400,190,26,'#ffd9e6',7);for(let k=-4;k<=4;k++)ell(k*46,-226,26,22,'#fff',5);
 line([[-196,-140],[-150,-120],[-100,-145],[-50,-118],[0,-142],[50,-118],[100,-145],[150,-120],[196,-140]],8,'#ff7aa8');
 rr(-130,-380,260,160,24,'#fff3d6',7);for(let k=-2;k<=2;k++)ell(k*50,-376,24,20,'#fff',5);
 for(let k=0;k<7;k++)circ(-110+k*37,-300+(k%2)*24,9,['#ff5a7a','#4a8fe0','#7cc47c','#ffd23f'][k%4],0);
 if(o.num){X.font="900 120px 'Inter Display',Inter";X.textAlign='center';X.textBaseline='alphabetic';const ds=String(o.num).split('');ds.forEach((d,i)=>{const dx=(i-(ds.length-1)/2)*80;X.lineWidth=10;X.strokeStyle='#151515';X.strokeText(d,dx,-390);X.fillStyle=['#4a8fe0','#ff5a7a'][i%2];X.fillText(d,dx,-390);
  if(o.lit!==0){const fy=-500+Math.sin(t*14+i)*3;glow(dx,fy,70,'255,200,90',.6);path(()=>{X.moveTo(dx,fy-30);X.quadraticCurveTo(dx+16,fy,dx,fy+12);X.quadraticCurveTo(dx-16,fy,dx,fy-30)},'#ffb02e',3)}})}
 X.restore()}
// muffin(x,y,s,{t,candle,lit}) a sad little supermarket muffin with one candle
function muffin(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 path(()=>{X.moveTo(-46,0);X.lineTo(46,0);X.lineTo(58,-62);X.lineTo(-58,-62);X.closePath()},'#7fb7e8',5);for(let k=-2;k<=2;k++)line([[k*20,-4],[k*24,-60]],3,'rgba(0,0,0,.2)');
 X.fillStyle='#8a5a34';X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.moveTo(-66,-58);X.bezierCurveTo(-70,-120,70,-120,66,-58);X.closePath();X.fill();X.stroke();
 for(let k=0;k<5;k++)circ(-36+k*18,-82-(k%2)*10,5,'#3a2010',0);
 if(o.candle!==0){rr(-6,-160,12,64,4,'#ffffff',4);for(let k=0;k<3;k++)line([[-6,-150+k*18],[6,-142+k*18]],3,'#ff5a7a');if(o.lit!==0){const fy=-176+Math.sin(t*12)*2;glow(0,fy,50,'255,200,90',.5);path(()=>{X.moveTo(0,fy-24);X.quadraticCurveTo(12,fy,0,fy+8);X.quadraticCurveTo(-12,fy,0,fy-24)},'#ffb02e',3)}}
 X.restore()}
function plate(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);ell(0,0,110,24,'#ffffff',5);ell(0,-3,76,14,'#eef1f6',0);X.restore()}
// bunting(t,y,n) colourful party flags across the top of a room
function bunting(t,y=420,sag=60){const cs=['#ff5a7a','#ffd23f','#4a8fe0','#7cc47c','#b07ae0'];for(let r=0;r<2;r++){const x0=-120+r*600,x1=x0+720;X.strokeStyle='rgba(60,40,30,.6)';X.lineWidth=4;X.beginPath();X.moveTo(x0,y);X.quadraticCurveTo((x0+x1)/2,y+sag*2,x1,y);X.stroke();
 for(let k=1;k<10;k++){const q=k/10,bx=lerp(x0,x1,q),by=y+sag*4*q*(1-q)+Math.sin(t*2+k)*3;path(()=>{X.moveTo(bx-26,by);X.lineTo(bx+26,by);X.lineTo(bx,by+60)},cs[(k+r)%5],3)}}}
function numBalloon(x,y,s,t,txt60='60',col='#ffd23f'){const bx=x+Math.sin(t*1.4)*10*s,by=y+Math.sin(t*1.9)*8*s;X.save();X.strokeStyle='#666';X.lineWidth=3;X.beginPath();X.moveTo(bx,by+80*s);X.quadraticCurveTo(bx+20*s,by+250*s,x,y+420*s);X.stroke();
 X.font=`900 ${230*s}px 'Inter Display',Inter`;X.textAlign='center';X.textBaseline='middle';X.lineWidth=14*s;X.strokeStyle='#151515';X.strokeText(txt60,bx,by);X.fillStyle=col;X.fillText(txt60,bx,by);X.globalAlpha=.4;X.fillStyle='#fff';X.fillText(txt60,bx-8*s,by-10*s);X.restore()}
function partyRoom(t,o={}){proom(t,{win:o.win==null?820:o.win,night:0,frame:[260,560],plant:o.plant==null?0:o.plant,lamp:0,wall:o.sun?'#ffe9d2':'#efd7c2',wall2:o.sun?'#f7d3b0':'#d8b89c',curtain:'#7cc47c',curtain2:'#5aa45a'});
 bunting(t,330,55);if(o.sun)glow(820,560,700,'255,236,180',.5)}
// bakery(t,{case}) shop interior: tiled wall, chalkboard, shelves of bread, glass counter display
function bakery(t,o={}){const g=X.createLinearGradient(0,-200,0,1250);g.addColorStop(0,'#fdf0dc');g.addColorStop(1,'#f2d9b4');X.fillStyle=g;X.fillRect(-3000,-3000,8000,4300);
 X.strokeStyle='rgba(160,110,60,.14)';X.lineWidth=3;for(let yy=560;yy<1240;yy+=70){X.beginPath();X.moveTo(-3000,yy);X.lineTo(5000,yy);X.stroke()}
 rr(80,150,400,250,16,'#2f3a33',10);txt('CAKES',280,230,62,'#fff',0);txt('to order 🎂',280,320,46,'#ffd23f',0,'700 ');
 for(const sy of[480,700]){rr(600,sy,460,22,6,'#a8723e',4);for(let k=0;k<4;k++){ell(650+k*110,sy-30,48,30,'#d99a50',5);line([[630+k*110,sy-40],[670+k*110,sy-22]],4,'rgba(255,255,255,.5)')}}
 X.fillStyle='#b88a5c';X.fillRect(-3000,1240,8000,3000)}
function counter(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);rr(-600,-330,1200,330,16,'#e8c79c',7);rr(-560,-300,1120,200,12,'rgba(210,235,255,.55)',5);line([[-560,-200],[560,-200]],5,'rgba(255,255,255,.7)');rr(-620,-360,1240,40,10,'#c0905e',6);X.restore()}
// cakebox(x,y,s) white bakery box with a ribbon and a little window
function cakebox(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.2;ell(0,6,150,18,'#000',0);X.globalAlpha=1;rr(-140,-200,280,200,14,'#ffffff',6);rr(-150,-226,300,40,10,'#f6f6f6',6);rr(-60,-150,120,80,10,'rgba(255,200,220,.9)',4);rr(-12,-226,24,226,4,'#ff5a7a',0);
 X.save();X.translate(0,-232);path(()=>{X.moveTo(0,0);X.bezierCurveTo(-60,-40,-60,20,0,0);X.bezierCurveTo(60,-40,60,20,0,0)},'#ff5a7a',4);X.restore();X.restore()}


// craft ladder 2026-11-18 18:00 (leave_look3)
// printer(x,y,s,t): office printer sitting on a surface at y (bottom centre), blinking light, paper tray
function printer(x,y,s=1,t=0){X.save();X.translate(x,y);X.scale(s,s);rr(-150,-170,300,170,22,'#e9ecef',7);rr(-150,-170,300,46,18,'#cfd5db',6);rr(-110,-60,220,30,8,'#9aa3ad',5);
 rr(-90,-230,180,70,6,'#fff',5);circ(110,-100,12,Math.sin(t*5)>0?'#25d366':'#1b6b3a',3);rr(60,-112,30,24,5,'#3b4250',0);X.restore()}
// oooCard(x,y,s): little folded desk card '🌴 Out of office' standing on a surface at y
function oooCard(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);path(()=>{X.moveTo(-110,0);X.lineTo(-90,-120);X.lineTo(90,-120);X.lineTo(110,0);X.closePath()},'#fff',6);
 txt('🌴',0,-84,40,'#111',0,'400 ');txt('Out of office',0,-34,22,'#151515',0,'800 ');X.restore()}

// ---------- craft ladder 2026-11-19 09:00: cat kit ----------
// cat3(x,floorY,s,{t,look:[x,y],lid:0..1 (judging),eyes:'open'|'happy'|'closed'|'wide',mouth:'w'|'meow'|'smile'|'flat',brow:'angry'|null,col,stripe,curl:1 (loaf pose, side view),purr:1,flip})
function cat3(x,y,s=1,o={}){const t=o.t||0,col=o.col||'#f2a24e',st=o.stripe||'#d9782a',OUT='#151515',fl=o.flip?-1:1;X.save();X.translate(x,y);X.scale(s*fl,s);X.lineJoin='round';X.lineCap='round';
 X.globalAlpha=.2;ell(0,6,o.curl?230:150,22,'#000',0);X.globalAlpha=1;
 const sw=Math.sin(t*(o.purr?1.4:3.2))*(o.purr?.15:.35);
 if(o.curl){// loaf: body oval, head on the right, tail wrapped around front
  X.save();X.translate(-150,-60);X.rotate(sw*.3);X.strokeStyle=OUT;X.lineWidth=46;X.beginPath();X.moveTo(0,0);X.quadraticCurveTo(-60,40,40,70);X.quadraticCurveTo(150,90,230,60);X.stroke();X.strokeStyle=col;X.lineWidth=32;X.stroke();X.restore();
  ell(0,-90,210,95,col,7);for(let k=0;k<4;k++){X.strokeStyle=st;X.lineWidth=12;X.beginPath();X.moveTo(-120+k*60,-175);X.quadraticCurveTo(-110+k*60,-130,-125+k*60,-100);X.stroke()}
  X.save();X.translate(170,-140);catHead(t,o,col,st,OUT,.85);X.restore();
  if(o.purr){X.save();X.globalAlpha=.8;for(let k=0;k<3;k++){const q=(t*.6+k/3)%1;X.globalAlpha=(1-q)*.9;txt(k%2?'♥':'z',260+q*60+k*20,-330-q*160,46-q*10,k%2?'#ff5a7a':'#6a7aa8',0)}X.restore()}
  X.restore();return}
 // tail
 X.save();X.translate(90,-40);X.rotate(sw);X.strokeStyle=OUT;X.lineWidth=40;X.beginPath();X.moveTo(0,0);X.bezierCurveTo(110,-10,150,-120,90,-210);X.stroke();X.strokeStyle=col;X.lineWidth=26;X.stroke();X.restore();
 // body (sitting pear)
 path(()=>{X.moveTo(-120,0);X.bezierCurveTo(-150,-120,-100,-260,0,-270);X.bezierCurveTo(100,-260,150,-120,120,0);X.closePath()},col,7);
 path(()=>{X.moveTo(-55,-10);X.bezierCurveTo(-70,-120,-40,-210,0,-215);X.bezierCurveTo(40,-210,70,-120,55,-10);X.closePath()},'#fff3e2',0);
 for(let k=0;k<3;k++){X.strokeStyle=st;X.lineWidth=12;X.beginPath();X.moveTo(-128+k*6,-60-k*55);X.lineTo(-90+k*6,-70-k*55);X.stroke();X.beginPath();X.moveTo(128-k*6,-60-k*55);X.lineTo(90-k*6,-70-k*55);X.stroke()}
 // paws
 ell(-45,-8,40,24,col,6);ell(45,-8,40,24,col,6);
 X.save();X.translate(0,-300);catHead(t,o,col,st,OUT,1);X.restore();X.restore()}
function catHead(t,o,col,st,OUT,k){X.scale(k,k);
 for(const d of[-1,1]){path(()=>{X.moveTo(d*60,-110);X.lineTo(d*120,-215);X.lineTo(d*140,-70);X.closePath()},col,7);path(()=>{X.moveTo(d*80,-115);X.lineTo(d*118,-180);X.lineTo(d*126,-95);X.closePath()},'#ffb3c0',0)}
 ell(0,0,150,125,col,7);
 const hg=X.createRadialGradient(-50,-60,10,0,0,170);hg.addColorStop(0,'rgba(255,255,255,.25)');hg.addColorStop(1,'rgba(0,0,0,.10)');X.fillStyle=hg;X.beginPath();X.ellipse(0,0,146,121,0,0,7);X.fill();
 for(let k=-1;k<=1;k++){X.strokeStyle=st;X.lineWidth=11;X.beginPath();X.moveTo(k*34,-122);X.lineTo(k*28,-80);X.stroke()}
 ell(0,52,70,46,'#fff3e2',0);
 const lk=o.look||[0,0],E=o.eyes||'open',lid=o.lid||0;
 for(const d of[-1,1]){const ex=d*58,ey=-10;
  if(E==='happy'||E==='closed'){X.strokeStyle=OUT;X.lineWidth=8;X.beginPath();if(E==='happy')X.arc(ex,ey+12,26,Math.PI*1.15,Math.PI*1.85);else{X.moveTo(ex-26,ey);X.quadraticCurveTo(ex,ey+16,ex+26,ey)}X.stroke();continue}
  const R=E==='wide'?50:44;ell(ex,ey,R*.92,R,'#d8f07a',6);
  const px=ex+lk[0]*14,py=ey+lk[1]*14;X.fillStyle=OUT;X.beginPath();X.ellipse(px,py,E==='wide'?20:12,R*.78,0,0,7);X.fill();circ(px-8,py-16,7,'#fff',0);
  if(lid>0){X.fillStyle=col;X.beginPath();X.moveTo(ex-R-4,ey-R-6);X.lineTo(ex+R+4,ey-R-6);X.lineTo(ex+R+4,ey-R+lid*R*1.25+(o.brow==='angry'?-d*10:0));X.lineTo(ex-R-4,ey-R+lid*R*1.25+(o.brow==='angry'?d*10:0));X.closePath();X.fill();X.strokeStyle=OUT;X.lineWidth=7;X.beginPath();X.moveTo(ex-R+2,ey-R+lid*R*1.25+(o.brow==='angry'?d*10:0));X.lineTo(ex+R-2,ey-R+lid*R*1.25+(o.brow==='angry'?-d*10:0));X.stroke()}}
 path(()=>{X.moveTo(-14,30);X.lineTo(14,30);X.lineTo(0,46);X.closePath()},'#ff8fa3',4);
 const M=o.mouth||'w';X.strokeStyle=OUT;X.lineWidth=6;
 if(M==='meow'){const op=.6+.4*Math.abs(Math.sin(t*5));path(()=>{X.ellipse(0,74,26,30*op,0,0,7)},'#7a1f2e',6);ell(0,88,14,8*op,'#ff7a90',0)}
 else if(M==='flat'){X.beginPath();X.moveTo(-22,66);X.lineTo(22,66);X.stroke()}
 else{X.beginPath();X.moveTo(0,46);X.lineTo(0,56);X.moveTo(-30,56);X.quadraticCurveTo(-15,72,0,56);X.quadraticCurveTo(15,72,30,56);X.stroke()}
 X.strokeStyle='rgba(20,20,20,.7)';X.lineWidth=4;for(const d of[-1,1])for(let k=0;k<3;k++){X.beginPath();X.moveTo(d*60,40+k*14);X.lineTo(d*170,22+k*26);X.stroke()}}
// catbowl(x,floorY,s,fill 0..1)
function catbowl(x,y,s=1,fill=0){X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.2;ell(0,4,130,16,'#000',0);X.globalAlpha=1;
 if(fill>0){for(let k=0;k<14;k++){const a=-80+(k*29)%160,b=-62-((k*17)%3)*10*fill;ell(a,b,18,13,'#a0603a',3)}}
 path(()=>{X.moveTo(-120,-60);X.lineTo(120,-60);X.lineTo(95,0);X.lineTo(-95,0);X.closePath()},'#4a8fe0',7);ell(0,-60,120,20,fill>0?'#a0603a':'#2f63a8',6);
 if(fill>0)for(let k=0;k<9;k++)ell(-80+k*20,-64-(k%3)*6,14,10,'#b8744a',3);
 txt('🐟',0,-26,34,'#fff',0,'400 ');X.restore()}
// pouch(x,y,s,rot,{open,empty}) cat-food foil pouch
function pouch(x,y,s=1,rot=0,o={}){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);
 path(()=>{X.moveTo(-60,-90);X.lineTo(60,-90);X.lineTo(66,90);X.quadraticCurveTo(0,104,-66,90);X.closePath()},'#7b5cd6',6);
 if(!o.open){rr(-62,-104,124,22,4,'#9a80ea',5)}else{path(()=>{X.moveTo(-60,-90);X.lineTo(-40,-112);X.lineTo(-20,-90);X.lineTo(0,-108);X.lineTo(20,-90);X.lineTo(40,-112);X.lineTo(60,-90)},null,5)}
 circ(0,-10,40,'#fff',0);txt('🐟',0,2,46,'#fff',0,'400 ');txt('CAT',0,62,26,'#fff',0);X.restore()}
// catbag(x,y,s) big bag of cat food
function catbag(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);path(()=>{X.moveTo(-80,-140);X.lineTo(80,-140);X.lineTo(95,100);X.lineTo(-95,100);X.closePath()},'#2fb37a',6);rr(-85,-160,170,30,6,'#25935f',5);circ(0,-30,52,'#fff',0);txt('🐟',0,-16,56,'#fff',0,'400 ');txt('CAT FOOD',0,62,26,'#fff',0);X.restore()}
// ---- craft ladder 2026-11-19 14:00 (eggs): grocery kit ----
// eggbox(x,y,s,o) egg carton (o.open shows 6 eggs), pineapple(x,y,s,t), gbag(x,y,s,o) paper grocery bag with stuff poking out,
// mixbowl(x,y,s,t,o) mixing bowl + whisk (o.batter), shopfront(t,o) street shop with glass sliding door, shopIn(t,o) shop aisle with shelves + glass door behind
function eggbox(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.2;ell(0,8,130,16,'#000',0);X.globalAlpha=1;
 if(o.open){rr(-130,-150,260,60,12,'#d8c3a0',6);for(let k=0;k<3;k++)for(let j=0;j<2;j++){ell(-80+k*80,-70-j*0,34,44,'#fff6e8',5);ell(-90+k*80,-82,8,12,'rgba(255,255,255,.9)',0)}}
 rr(-130,-90,260,90,14,'#e8d4b0',6);for(let k=0;k<3;k++){X.globalAlpha=.25;ell(-80+k*80,-20,30,30,'#8a6a40',0);X.globalAlpha=1}
 if(!o.open){rr(-136,-120,272,40,12,'#f2e2c4',6);txt('EGGS',0,-48,40,'#c0502a',0,'900 ');}X.restore()}
function pineapple(x,y,s=1,t=0){X.save();X.translate(x,y);X.scale(s,s);X.rotate(Math.sin(t*2)*.04);
 for(const[a,l]of[[-.6,110],[-.3,140],[0,160],[.3,140],[.6,110]]){X.save();X.translate(0,-150);X.rotate(a);path(()=>{X.moveTo(-14,0);X.quadraticCurveTo(0,-l*1.1,14,0);X.closePath()},'#3f9a45',5);X.restore()}
 ell(0,-75,62,85,'#f2b632',6);X.save();X.beginPath();X.ellipse(0,-75,58,81,0,0,7);X.clip();X.strokeStyle='rgba(150,90,20,.55)';X.lineWidth=4;
 for(let k=-6;k<7;k++){X.beginPath();X.moveTo(-80,-160+k*28);X.lineTo(80,-80+k*28);X.stroke();X.beginPath();X.moveTo(80,-160+k*28);X.lineTo(-80,-80+k*28);X.stroke()}X.restore();
 ell(-22,-100,10,22,'rgba(255,255,255,.35)',0);X.restore()}
function gbag(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.2;ell(0,6,120,14,'#000',0);X.globalAlpha=1;
 if(o.baguette){X.save();X.rotate(-.25);rr(-30,-300,46,220,23,'#d99a50',5);X.restore()}
 if(o.leaf){for(const a of[-.4,0,.4]){X.save();X.translate(40,-200);X.rotate(a);path(()=>{X.moveTo(-10,0);X.quadraticCurveTo(0,-90,10,0);X.closePath()},'#4fae55',4);X.restore()}}
 if(o.bottle){rr(-70,-270,40,110,10,'#5fa8d8',5);rr(-62,-300,24,36,6,'#e0533d',4)}
 path(()=>{X.moveTo(-105,-200);X.lineTo(105,-200);X.lineTo(115,0);X.lineTo(-115,0);X.closePath()},o.col||'#c9925a',6);
 path(()=>{X.moveTo(-105,-200);X.lineTo(-90,-225);X.lineTo(90,-225);X.lineTo(105,-200);X.closePath()},'#b07d48',5);
 X.globalAlpha=.18;rr(-60,-150,120,90,10,'#fff',0);X.globalAlpha=1;X.restore()}
function mixbowl(x,y,s=1,t=0,o={}){X.save();X.translate(x,y);X.scale(s,s);
 X.save();X.translate(30,-90);X.rotate(.5+Math.sin(t*(o.whisk?14:0))*.12);line([[0,0],[0,-170]],12,'#7a7f88');for(let k=-1;k<=1;k++)ell(k*8,30,16+Math.abs(k)*6,46,null,4);X.restore();
 path(()=>{X.moveTo(-130,-80);X.quadraticCurveTo(-120,40,0,40);X.quadraticCurveTo(120,40,130,-80);X.closePath()},o.col||'#7fc1e6',6);
 ell(0,-80,130,26,o.batter?'#f6dc8a':'#e9f4fb',6);if(o.batter){ell(-30,-84,30,8,'rgba(255,255,255,.6)',0)}else{X.globalAlpha=.5;ell(0,-80,60,10,'#f3efe6',0);X.globalAlpha=1}
 ell(-80,-30,10,26,'rgba(255,255,255,.4)',0);X.restore()}
function shopfront(t,o={}){psky('#8fc9ff','#cfe8ff','#fff1d8',1150);pclouds(t,260);
 pblur(3,()=>{rr(-200,500,500,700,0,'#d9b8a0',0);rr(820,450,500,750,0,'#bfc9d8',0)});
 const g=X.createLinearGradient(0,1150,0,1920);g.addColorStop(0,'#c9c3b8');g.addColorStop(1,'#a8a196');X.fillStyle=g;X.fillRect(-3000,1150,8000,1200);
 rr(120,360,840,800,10,'#f4efe6',8);rr(100,330,880,140,14,'#2e8b57',8);txt('MINI MARKET',540,402,70,'#fff',0,'900 ');
 for(let k=0;k<8;k++){path(()=>{X.moveTo(100+k*110,470);X.lineTo(210+k*110,470);X.lineTo(155+k*110,540);X.closePath()},k%2?'#fff':'#e0533d',4)}
 const op=o.open||0,dx=360,dw=360;rr(dx-10,600,dw+20,560,8,'#5d6670',8);
 X.save();X.beginPath();X.rect(dx,610,dw,550);X.clip();X.fillStyle='#fdf6e2';X.fillRect(dx,610,dw,550);for(let k=0;k<4;k++){rr(dx+20,650+k*120,dw-40,16,4,'#c49a6a',0);for(let j=0;j<6;j++)rr(dx+30+j*52,610+k*120,38,40,6,['#e0533d','#ffd23f','#5fa8d8','#4fae55'][(j+k)%4],0)}X.restore();
 for(const sd of[-1,1]){const px=dx+dw/2+sd*(dw/4+op*dw/2)-dw/4;X.save();X.globalAlpha=.55;rr(px,610,dw/2,550,4,'#bfe3f5',4);X.globalAlpha=1;line([[px+30,640],[px+90,760]],6,'rgba(255,255,255,.8)');X.restore()}
 rr(180,640,140,200,10,'#bfe3f5',6);rr(760,640,140,200,10,'#bfe3f5',6);glow(540,700,500,'255,245,210',.25)}
function shopIn(t,o={}){const g=X.createLinearGradient(0,-200,0,1250);g.addColorStop(0,'#f3f6f2');g.addColorStop(1,'#dfe7df');X.fillStyle=g;X.fillRect(-3000,-3000,8000,4300);
 for(let k=0;k<3;k++){rr(-100+k*420,180,300,30,10,'#ffffff',0);glow(50+k*420,195,200,'255,255,240',.35)}
 rr(30,330,330,880,10,'#5d6670',8);X.save();X.beginPath();X.rect(40,340,310,860);X.clip();const sg=X.createLinearGradient(0,340,0,1200);sg.addColorStop(0,'#ffb877');sg.addColorStop(1,'#ffe1b0');X.fillStyle=sg;X.fillRect(40,340,310,860);X.globalAlpha=.5;rr(40,340,155,860,0,'#d7f0ff',0);X.globalAlpha=1;X.restore();txt('IN ➜',195,300,40,'#2e8b57',0,'900 ');
 for(let r=0;r<4;r++){const sy=430+r*200;rr(470,sy+120,640,24,6,'#b9c3cc',5);
  for(let j=0;j<5;j++){const ix=500+j*120;if(r==2){eggbox(ix+50,sy+120,.42,{})}else{rr(ix,sy+20,90,100,10,['#e0533d','#ffd23f','#5fa8d8','#4fae55','#b07ae0'][(j+r)%5],5);rr(ix+15,sy+45,60,26,6,'rgba(255,255,255,.7)',0)}}}
 const fg=X.createLinearGradient(0,1240,0,1920);fg.addColorStop(0,'#cfd6d0');fg.addColorStop(1,'#aab3ac');X.fillStyle=fg;X.fillRect(-3000,1240,8000,1000);
 X.globalAlpha=.25;for(let k=-4;k<12;k++)line([[k*140,1240],[k*220-400,1920]],3,'#fff');X.globalAlpha=1}

// ---------- craft ladder 2026-11-19 16:00: ticket-drop kit ----------
// laptop3(x,y,s,{mode:'queue'|'sold'|'ok', n:'48,213', p:0..1 reveal, t}) front-facing laptop on a table, ticket-site screen with queue number / SOLD OUT / 2 tickets ✓
function laptop3(x,y,s=1,o={}){const m=o.mode||'queue',p=o.p==null?1:o.p,t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);gshadow(0,24,300,.3);
 path(()=>{X.moveTo(-300,0);X.lineTo(300,0);X.lineTo(340,30);X.lineTo(-340,30);X.closePath()},'#aab3bd',7);rr(-280,-380,560,372,22,'#2e3440',8);
 const bg=m=='sold'?'#2a1420':m=='ok'?'#0f2a1d':'#14182a';rr(-256,-356,512,324,10,bg,0);rr(-256,-356,512,52,10,'#1f6fe5',0);txt('🎟️ tickets',-150,-330,28,'#fff',0,'800 ');circ(200,-330,8,'#ff5f57',0);circ(225,-330,8,'#ffbd2e',0);
 X.save();X.globalAlpha=C(p*2);
 if(m=='queue'){txt('You are number',0,-262,30,'#b9c3e0',0,'700 ');txt('#'+(o.n||'48,213'),0,-188,92,'#ffd23f',0,'900 ');txt('in line',0,-122,30,'#b9c3e0',0,'700 ');rr(-200,-88,400,22,11,'#2a3150',0);rr(-200,-88,400*(.03+.02*Math.sin(t*2)),22,11,'#ffd23f',0)}
 else if(m=='sold'){X.save();X.translate(0,-190);X.rotate(-.12);X.scale(lerp(1.8,1,eo(C(p))),lerp(1.8,1,eo(C(p))));X.strokeStyle='#ff3b4e';X.lineWidth=12;X.strokeRect(-200,-62,400,124);txt('SOLD OUT',0,4,78,'#ff3b4e',0,'900 ');X.restore()}
 else{circ(0,-226,54,'#25d366',0);txt('✓',0,-222,66,'#fff',0,'900 ');txt('2 tickets',0,-138,56,'#fff',0,'900 ');txt('Row 12 🎉',0,-82,34,'#9be8b6',0,'800 ')}
 X.restore();X.restore()}
// lightstick(x,y,s,t,col) glowing concert light stick (held: pass world coords from holdR/holdL)
function lightstick(x,y,s=1,t=0,col='255,120,230'){X.save();X.translate(x,y);X.rotate(-.35+Math.sin(t*6)*.25);X.scale(s,s);glow(0,-150,120,col,.55);rr(-14,-60,28,90,10,'#2b2b33',5);rr(-30,-210,60,160,30,`rgb(${col})`,6);X.globalAlpha=.6;rr(-14,-196,14,120,7,'#fff',0);X.restore()}
// concert(t,o) arena: dark stage with moving coloured beams, screen glow, crowd silhouettes with raised arms + phone lights, haze
function concert(t,o={}){const g=X.createLinearGradient(0,-300,0,1500);g.addColorStop(0,'#0c0820');g.addColorStop(1,'#2a1550');X.fillStyle=g;X.fillRect(-3000,-3000,8000,4600);
 rr(140,330,800,420,16,'#1a1238',6);const sg=X.createLinearGradient(0,330,0,750);sg.addColorStop(0,'#ff5ab4');sg.addColorStop(1,'#6a4cff');X.save();X.globalAlpha=.55+.15*Math.sin(t*3);rr(160,350,760,380,10,sg,0);X.restore();txt('★',540,540,180,'#ffd23f',0,'900 ');
 X.save();X.globalCompositeOperation='lighter';const cols=['255,80,200','90,140,255','255,220,90','120,255,200'];for(let k=0;k<4;k++){const sx=120+k*280,ang=Math.sin(t*1.3+k*1.7)*.5;X.save();X.translate(sx,240);X.rotate(ang);const bg=X.createLinearGradient(0,0,0,1400);bg.addColorStop(0,`rgba(${cols[k]},.45)`);bg.addColorStop(1,`rgba(${cols[k]},0)`);X.fillStyle=bg;X.beginPath();X.moveTo(-18,0);X.lineTo(18,0);X.lineTo(200,1400);X.lineTo(-200,1400);X.closePath();X.fill();X.restore()}X.restore();
 rr(-200,800,1480,60,0,'#120c26',0);
 pblur(2,()=>{for(let r=0;r<2;r++)for(let k=0;k<11;k++){const x=-40+k*110+(r?55:0),y=1010+r*90+Math.sin(t*5+k*1.3)*8;X.fillStyle=r?'#1c1235':'#150d2a';circ(x,y-70,34,X.fillStyle,0);rr(x-40,y-40,80,200,30,X.fillStyle,0);if((k+r)%3==0){line([[x+30,y-30],[x+60,y-130]],12,X.fillStyle);circ(x+62,y-140,7,'#fff8d0',0);glow(x+62,y-140,30,'255,248,200',.6)}}});
 X.fillStyle='rgba(30,18,60,.9)';X.fillRect(-3000,1250,8000,3000);bokeh(t,'255,140,220',10,250,900)}

// ---- craft ladder 2026-11-19 18:00: school-pickup kit ----
// school(t,o): sunny school front: painted sky, brick facade, windows with kids' drawings, big double door, 'SCHOOL' sign, wall clock, 3 wide steps (top step y≈1560), pavement. o.h,o.m clock time; o.warm = late-afternoon light
function school(t,o={}){psky(o.warm?'#8fb8e8':'#7fc0f0',o.warm?'#f6d2a8':'#cfe9ff',o.warm?'#ffe2b8':'#eaf6ff',900);pclouds(t,260,'#fbfbff','#d9e2f0',4,3);
 const g=X.createLinearGradient(0,380,0,1480);g.addColorStop(0,'#d77b5a');g.addColorStop(1,'#b9603f');X.fillStyle=g;X.fillRect(-200,380,1480,1100);
 X.save();X.globalAlpha=.18;X.strokeStyle='#5a2a1a';X.lineWidth=3;for(let y=400;y<1480;y+=46){X.beginPath();X.moveTo(-200,y);X.lineTo(1280,y);X.stroke();for(let x=-200+((y/46)%2)*55;x<1280;x+=110){X.beginPath();X.moveTo(x,y);X.lineTo(x,y+46);X.stroke()}}X.restore();
 rr(-220,350,1520,60,8,'#8a4630',7);
 for(const wx of[-60,820]){rr(wx,560,260,300,12,'#f5efe2',8);rr(wx+16,576,228,268,6,'#9fd0f0',0);X.save();X.globalAlpha=.9;txt(wx<0?'🌈':'🌻',wx+80,660,70,'#111',0,'400 ');txt(wx<0?'☀️':'🐟',wx+180,770,60,'#111',0,'400 ');X.restore();line([[wx+130,576],[wx+130,844]],8,'#f5efe2');line([[wx+16,710],[wx+244,710]],8,'#f5efe2')}
 rr(300,470,480,96,20,'#2f5d8a',8);txt('SCHOOL',540,520,62,'#ffffff',0,'900 ');
 rr(330,600,420,620,24,'#6b4a35',9);rr(350,620,182,580,14,'#2e8b6e',6);rr(548,620,182,580,14,'#2e8b6e',6);circ(512,930,12,'#ffd23f',5);circ(568,930,12,'#ffd23f',5);
 rr(370,650,140,180,10,'#bfe3f5',5);rr(570,650,140,180,10,'#bfe3f5',5);
 if(o.h!=null)wclock(950,470,.62,o.h,o.m||0);
 X.fillStyle='#cfc8bd';X.fillRect(-200,1470,1480,600);
 for(let k=0;k<3;k++){const y=1220+k*84,w=560+k*180;rr(540-w/2,y,w,90,10,k%2?'#d9d2c6':'#e6dfd3',7)}
 X.save();X.globalAlpha=.25;X.fillStyle='#000';X.fillRect(-200,1470,1480,14);X.restore();
 if(o.warm)glow(900,300,900,'255,200,140',.3);else glow(880,260,800,'255,245,210',.3)}
// sandwich(x,y,s,o): half sandwich (triangle), o.bite = bite mark, o.rot
function sandwich(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 path(()=>{X.moveTo(-70,40);X.lineTo(70,40);X.lineTo(0,-70);X.closePath()},'#f3d9a4',7);
 path(()=>{X.moveTo(-58,30);X.lineTo(58,30);X.lineTo(0,-56);X.closePath()},'#fff3d6',0);
 line([[-62,36],[62,36]],10,'#7fc35a');line([[-56,24],[56,24]],7,'#e85a4a');
 if(o.bite){X.save();X.globalCompositeOperation='destination-out';circ(0,-62,24,'#000',0);circ(22,-48,18,'#000',0);X.restore()}X.restore()}
// broom(x,y,s,rot): long-handled broom, (x,y) = where the hand holds it
function broom(x,y,s=1,rot=.15){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);line([[0,-320],[0,330]],14,'#9a6a3a');rr(-70,320,140,40,10,'#c0392b',6);
 path(()=>{X.moveTo(-80,358);X.lineTo(80,358);X.lineTo(100,470);X.lineTo(-100,470);X.closePath()},'#e8c25a',6);for(let k=-3;k<=3;k++)line([[k*24,372],[k*30,462]],4,'#b8902a');X.restore()}
// kidbag(x,y,s,col): kid's backpack seen from the side/back, drawn BEFORE the kid so it sits behind the body; (x,y) = kid's feet
function kidbag(x,y,s=1,col='#ffb02e',fl=1){X.save();X.translate(x-fl*70*s,y-560*s);X.scale(s,s);rr(-80,-110,160,220,40,col,8);rr(-60,0,120,80,20,'rgba(0,0,0,.12)',5);circ(0,-60,12,'#151515',0);X.restore()}

// ---- craft ladder 2026-11-19 20:00: front-door exterior + keys + umbrella + loading bar ----
// keys3(x,y,s,o): key ring with two keys + a tag (o.rot, o.glow); hangs from (x,y)
function keys3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);if(o.glow)glow(0,60,140,'255,220,90',.55*o.glow);
 X.lineWidth=7;X.strokeStyle='#151515';X.beginPath();X.arc(0,24,22,0,7);X.stroke();X.strokeStyle='#c9ced6';X.lineWidth=4;X.beginPath();X.arc(0,24,22,0,7);X.stroke();
 const key=(a,c)=>{X.save();X.translate(0,40);X.rotate(a);circ(0,16,17,c,6);circ(0,16,6,'#151515',0);rr(-6,28,12,60,3,c,5);rr(6,62,12,8,2,c,4);rr(6,76,10,8,2,c,4);X.restore()};
 key(.35,'#f2c14e');key(-.3,'#c9ced6');X.save();X.translate(0,40);X.rotate(.05);rr(-18,22,36,46,8,'#e0533d',5);X.restore();X.restore()}
// umbrella3(hx,hy,s,o): open umbrella held at the handle (hx,hy) in WORLD coords; o.col, o.rot
function umbrella3(hx,hy,s=1,o={}){X.save();X.translate(hx,hy);X.rotate(o.rot||0);X.scale(s,s);const c=o.col||'#4a8fe0';
 line([[0,0],[0,-330]],9,'#151515');path(()=>{X.arc(-22,0,22,0,Math.PI)},null,8,'#151515');
 path(()=>{X.moveTo(-260,-300);X.quadraticCurveTo(0,-560,260,-300);for(let k=3;k>=-3;k--){X.quadraticCurveTo(k*86+43,-330,k*86-43+0.001,-300)}X.closePath()},c,8);
 X.save();X.globalAlpha=.25;path(()=>{X.moveTo(-90,-300);X.quadraticCurveTo(0,-520,90,-300);X.closePath()},'#fff',0);X.restore();circ(0,-440,10,'#151515',0);X.restore()}
// loadbar(x,y,s,p,t): a "brain still loading" progress bar with stripes + percent, blinking
function loadbar(x,y,s=1,p=.72,t=0){X.save();X.translate(x,y);X.scale(s,s);X.shadowColor='rgba(0,0,0,.25)';X.shadowBlur=16;rr(-230,-50,460,100,50,'#fff',7);X.shadowColor='transparent';
 X.save();X.beginPath();X.roundRect(-210,-30,420*p,60,30);X.clip();X.fillStyle='#ffb02e';X.fillRect(-210,-30,420,60);X.fillStyle='rgba(255,255,255,.35)';const off=(t*60)%60;for(let k=-2;k<10;k++){X.beginPath();X.moveTo(-210+k*60+off,30);X.lineTo(-180+k*60+off,-30);X.lineTo(-150+k*60+off,-30);X.lineTo(-180+k*60+off,30);X.fill()}X.restore();
 rr(-210,-30,420,60,30,null,5);if(Math.sin(t*5)>-.3)txt(Math.round(p*100)+'%',0,2,40,'#151515',0,'900 ');X.restore()}
// housefront(t,o): street view of a front door with steps + a window showing the hallway hook (o.keys: keys hang inside, o.rain, o.sun, o.door 0..1 open, o.glowKeys)
// door spans x 500..800, door bottom/top-step surface y=1300, lower step surface y=1390, pavement from 1480
function housefront(t,o={}){if(o.rain){psky('#5d6b80','#8592a6','#a7b1c0',900)}else{psky('#7fc0f0','#cfe9ff','#fff1d6',900);psun(900,240,80,t)}
 pclouds(t,220,o.rain?'#9aa5b5':'#fbfbff',o.rain?'#7c879a':'#d9e2f0',4,3);
 const g=X.createLinearGradient(0,330,0,1480);g.addColorStop(0,o.rain?'#cfc3ae':'#f3e3c4');g.addColorStop(1,o.rain?'#a99c86':'#ddc79f');X.fillStyle=g;X.fillRect(-200,330,1480,1150);
 X.save();X.globalAlpha=.16;X.strokeStyle='#5a4630';X.lineWidth=3;for(let y=360;y<1480;y+=52){X.beginPath();X.moveTo(-200,y);X.lineTo(1280,y);X.stroke()}X.restore();
 path(()=>{X.moveTo(-220,360);X.lineTo(540,120);X.lineTo(1300,360);X.closePath()},o.rain?'#6e4a3e':'#9a5a44',8);
 // window (left) with the hallway behind it
 const wx=250,wy=700;rr(wx-170,wy-190,340,380,14,'#fffaf2',8);X.save();X.beginPath();X.rect(wx-150,wy-170,300,340);X.clip();
 const ig=X.createLinearGradient(0,wy-170,0,wy+170);ig.addColorStop(0,'#f4e3c9');ig.addColorStop(1,'#e2c49c');X.fillStyle=ig;X.fillRect(wx-150,wy-170,300,340);glow(wx,wy-40,220,'255,226,170',.5);
 line([[wx-110,wy-60],[wx+110,wy-60]],10,'#7a5a3a');for(const hx of[wx-60,wx+60])line([[hx,wy-60],[hx,wy-38]],7,'#555');
 rr(wx-110,wy+70,220,100,8,'#b98a5e',5);
 if(o.keys)keys3(wx+30,wy-50,1.3,{rot:Math.sin(t*2)*.08,glow:o.glowKeys||0});
 X.restore();if(o.rain){X.save();X.globalAlpha=.25;X.fillStyle='#b8c8da';X.fillRect(wx-150,wy-170,300,340);X.restore()}
 line([[wx,wy-170],[wx,wy+170]],12,'#fffaf2');line([[wx-150,wy],[wx+150,wy]],12,'#fffaf2');rr(wx-190,wy+180,380,30,8,'#fffaf2',7);
 // door
 rr(480,520,340,800,14,'#fff8ef',8);const op=C(o.door||0);rr(500,540,300,760,8,'#1d1d24',0);
 X.save();X.translate(500,0);X.scale(1-op*.75,1);rr(0,540,300,760,8,o.doorc||'#2f6d5e',8);rr(40,600,220,260,10,'rgba(0,0,0,.12)',5);rr(40,920,220,300,10,'rgba(0,0,0,.12)',5);circ(255,930,16,'#e8c15a',6);X.restore();
 rr(590,470,120,40,10,'#fff8ef',6);txt('12',650,491,30,'#333',0,'900 ');
 // steps
 rr(400,1300,500,90,8,'#b9b2a6',7);rr(360,1390,580,90,8,'#a49d91',7);
 // pavement + plants
 const pg=X.createLinearGradient(0,1480,0,1920);pg.addColorStop(0,o.rain?'#8a8f98':'#c9c3b6');pg.addColorStop(1,o.rain?'#5f646d':'#a7a094');X.fillStyle=pg;X.fillRect(-200,1480,1480,500);
 X.save();X.globalAlpha=.25;X.strokeStyle='#333';X.lineWidth=3;for(let x=-100;x<1200;x+=240){X.beginPath();X.moveTo(x,1480);X.lineTo(x-120,1920);X.stroke()}X.restore();
 for(const bx of[60,1010]){X.fillStyle='#d8774a';X.beginPath();X.moveTo(bx-60,1480);X.lineTo(bx+60,1480);X.lineTo(bx+48,1390);X.lineTo(bx-48,1390);X.fill();for(let k=0;k<6;k++){X.save();X.translate(bx,1390);X.rotate(-1.1+k*.44);X.fillStyle=k%2?'#4f9a50':'#62b062';X.beginPath();X.ellipse(0,-70,26,80,0,0,7);X.fill();X.restore()}}
 if(o.rain){X.save();X.globalAlpha=.35;for(const[px,pw]of[[300,160],[800,120]]){X.fillStyle='#c7d3e0';X.beginPath();X.ellipse(px,1700,pw,22,0,0,7);X.fill();X.strokeStyle='#fff';X.lineWidth=3;const rr2=(t*60)%40;X.beginPath();X.ellipse(px,1700,rr2*2,rr2*.4,0,0,7);X.stroke()}X.restore()}}

// craft ladder 2026-11-19 22:00 (football night): dog(x,y,s,{t,wag,eyes,look,scratch}) sitting dog (from vet example), ball3(x,y,s,rot) football,
// flood(x,y,t) floodlight pole + beam, goal3(x,y,s) goal with net, bench3(x,y,s) wooden sideline bench, pitch(t,{rain,goal:0,bench:[x,y,s],cx,cy,z}) floodlit five-a-side pitch at night (sets cam)
function dog(x,y,s,o={}){const t=o.t||0,fl=o.flip?-1:1,col=o.col||'#e9b873',ear=o.ear||'#9a6234',OUT='#151515';
 X.save();X.translate(x,y);X.scale(s*fl,s);X.lineCap='round';X.lineJoin='round';
 X.save();X.globalAlpha=.22;X.fillStyle='#1a1020';X.beginPath();X.ellipse(-10,6,190,24,0,0,7);X.fill();X.restore();
 // tail
 const wa=o.wag?Math.sin(t*16)*.55:Math.sin(t*2)*.12;X.save();X.translate(-150,-70);X.rotate(-.6+wa);X.strokeStyle=OUT;X.lineWidth=40;X.beginPath();X.moveTo(0,0);X.quadraticCurveTo(-60,-60,-40,-150);X.stroke();X.strokeStyle=col;X.lineWidth=26;X.stroke();X.restore();
 // haunch + hind paw
 ell(-70,-95,115,98,col,9);
 const sc=o.scratch?Math.sin(t*34):0;
 if(!o.scratch)ell(-10,-12,52,22,col,8);
 // chest/body
 ell(25,-175,88,140,col,9,-.22);ell(55,-200,42,70,'#fff3dc',0,-.22);
 // front legs (stick, like the cast) + paws
 for(const lx of[35,85]){line([[lx,-130],[lx+8,-10]],18,OUT);X.fillStyle=OUT;X.beginPath();X.ellipse(lx+22,-8,34,16,0,0,7);X.fill()}
 // scratching hind leg (in front of the body, kicking at the ear)
 if(o.scratch){const kx=-10+sc*10,ky=-150,px=40+sc*28,py=-300+sc*16;X.strokeStyle=OUT;X.lineWidth=46;X.beginPath();X.moveTo(-60,-80);X.quadraticCurveTo(kx,ky,px,py);X.stroke();X.strokeStyle=col;X.lineWidth=32;X.stroke();X.fillStyle=OUT;X.beginPath();X.ellipse(px+8,py-6,28,22,0,0,7);X.fill()}
 // head
 const hx=70,hy=-345,R=100;X.save();X.translate(hx,hy);X.rotate((o.tilt||0)*Math.PI/180+(o.scratch?sc*.06:0));
 const eA=o.scratch?Math.sin(t*34)*.15:0;
 for(const d of[-1,1]){X.save();X.translate(d*86,-46);X.rotate(d*(.35+eA));path(()=>{X.moveTo(-26,-10);X.quadraticCurveTo(d*30,-30,d*36,30);X.quadraticCurveTo(d*40,120,d*4,128);X.quadraticCurveTo(-d*34,118,-d*30,40);X.closePath()},ear,8);X.restore()}
 X.fillStyle=col;X.strokeStyle=OUT;X.lineWidth=10;X.beginPath();X.arc(0,0,R,0,7);X.fill();
 const g=X.createRadialGradient(-R*.35,-R*.45,R*.1,0,0,R*1.05);g.addColorStop(0,'rgba(255,255,255,.35)');g.addColorStop(.7,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(0,0,0,.18)');X.fillStyle=g;X.fill();X.stroke();
 ell(0,46,62,44,'#fff3dc',7);
 // eyes
 const E=o.eyes||'wide',lk=o.look||[0,0],blink=((t*1.1+.7)%3.3)<.1;
 for(const d of[-1,1]){const ex=d*40,ey=-18;
  if(E=='happy'||E=='closed'||blink){X.lineWidth=8;X.strokeStyle=OUT;X.beginPath();if(E=='happy'){X.moveTo(ex-22,ey+4);X.quadraticCurveTo(ex,ey-22,ex+22,ey+4)}else{X.moveTo(ex-22,ey);X.quadraticCurveTo(ex,ey+12,ex+22,ey)}X.stroke();continue}
  const big=E=='puppy'?1.18:1;const rx=29*big,ry=35*big;X.fillStyle='#fff';X.lineWidth=7;X.strokeStyle=OUT;X.beginPath();X.ellipse(ex,ey,rx,ry,0,0,7);X.fill();X.stroke();
  const pr=E=='puppy'?.62:.46;const px=ex+lk[0]*rx*.35,py=ey+lk[1]*ry*.35;X.fillStyle='#2a1a10';X.beginPath();X.ellipse(px,py,rx*pr,ry*pr,0,0,7);X.fill();
  X.fillStyle='#fff';X.beginPath();X.arc(px-rx*.2,py-ry*.22,rx*.2,0,7);X.fill();if(E=='puppy'){X.beginPath();X.arc(px+rx*.18,py+ry*.18,rx*.09,0,7);X.fill();X.lineWidth=7;X.beginPath();X.moveTo(ex-d*4,ey-ry-10);X.lineTo(ex+d*26,ey-ry-2);X.stroke()}}
 // nose + mouth
 ell(0,28,20,14,OUT,0);
 const M=o.mouth||'smile';X.lineWidth=6;X.strokeStyle=OUT;
 if(M=='open'||o.tongue||o.lick){X.fillStyle='#6a1818';X.beginPath();X.moveTo(-26,52);X.quadraticCurveTo(0,58,26,52);X.quadraticCurveTo(18,86,0,86);X.quadraticCurveTo(-18,86,-26,52);X.fill();X.stroke();
  const L=C(o.lick||0);if(o.tongue||L>0){X.fillStyle='#ff8fa3';X.beginPath();X.ellipse(4+L*30,84+lerp(18,-10,L)-L*40,17,26+L*30,-.2-L*.9,0,7);X.fill();X.stroke()}}
 else if(M=='o'){X.fillStyle='#5a1414';X.beginPath();X.ellipse(0,64,10,13,0,0,7);X.fill();X.stroke()}
 else{X.beginPath();X.moveTo(0,40);X.lineTo(0,52);X.moveTo(-22,52);X.quadraticCurveTo(-10,62,0,52);X.quadraticCurveTo(10,62,22,52);X.stroke()}
 X.restore();
 // itch marks
 if(o.scratch){X.strokeStyle='rgba(30,30,30,.8)';X.lineWidth=6;for(let k=0;k<3;k++){const a=-1.2+k*.5+Math.sin(t*20+k)*.1;X.beginPath();X.moveTo(hx+Math.cos(a)*140,hy+Math.sin(a)*140);X.lineTo(hx+Math.cos(a)*175,hy+Math.sin(a)*175);X.stroke()}}
 X.restore()}
function treat(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);rr(-34,-12,68,24,12,'#c98a4b',5);for(const d of[-1,1])for(const e of[-1,1])circ(d*36,e*11,13,'#c98a4b',5);circ(6,0,7,'#fff',3);X.restore()}

function ball3(x,y,s=1,rot=0){X.save();X.translate(x,y);X.scale(s,s);X.rotate(rot);circ(0,0,34,'#fff',6);
 X.fillStyle='#151515';X.beginPath();for(let k=0;k<5;k++){const a=k*1.2566-1.57;X.lineTo(Math.cos(a)*12,Math.sin(a)*12)}X.closePath();X.fill();
 for(let k=0;k<5;k++){const a=k*1.2566-1.57;line([[Math.cos(a)*12,Math.sin(a)*12],[Math.cos(a)*30,Math.sin(a)*30]],4,'#151515')}X.restore()}
function flood(x,y,t,on=1){line([[x,y],[x,y+900]],14,'#3a4150');rr(x-60,y-40,120,50,10,'#2a303c',5);for(let k=0;k<3;k++)circ(x-36+k*36,y-15,13,on?'#fffbe0':'#888',3);if(on){glow(x,y-15,260,'255,250,215',.55);X.save();X.globalAlpha=.07;X.fillStyle='#fffbe0';X.beginPath();X.moveTo(x-40,y);X.lineTo(x+(x<540?700:-700),1900);X.lineTo(x+(x<540?200:-200),1900);X.closePath();X.fill();X.restore()}}
function goal3(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);X.save();X.globalAlpha=.35;X.strokeStyle='#fff';X.lineWidth=2;for(let i=-250;i<=250;i+=28){X.beginPath();X.moveTo(i,-300);X.lineTo(i*.86,-20);X.stroke()}for(let j=-300;j<=-20;j+=28){X.beginPath();X.moveTo(-250,j);X.lineTo(250,j);X.stroke()}X.restore();
 line([[-260,0],[-260,-320],[260,-320],[260,0]],22,'#151515');line([[-260,0],[-260,-320],[260,-320],[260,0]],12,'#ffffff');X.restore()}
function bench3(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);for(const lx of[-300,300]){rr(lx-14,-10,28,110,6,'#5a3c25',5)}rr(-360,-40,720,44,10,'#b07a4a',6);rr(-360,-150,720,40,10,'#9c6a3e',6);for(const lx of[-300,300])rr(lx-10,-150,20,120,5,'#5a3c25',4);X.restore()}
function pitch(t,o={}){X.setTransform(1,0,0,1,0,0);
 const g=X.createLinearGradient(0,0,0,1100);g.addColorStop(0,'#0b1430');g.addColorStop(1,o.rain?'#26304a':'#2b3a66');X.fillStyle=g;X.fillRect(0,0,1080,1100);
 bokeh(t,'255,220,160',10,700,960);
 pblur(4,()=>{X.fillStyle='#1a2140';for(let i=0;i<9;i++){const bw=90+rnd(i)*90,bh=120+rnd(i+3)*200;X.fillRect(i*130-20,960-bh,bw,bh);X.fillStyle='rgba(255,220,140,.5)';for(let k=0;k<4;k++)X.fillRect(i*130+10+(k%2)*30,980-bh+20+Math.floor(k/2)*40,14,18);X.fillStyle='#1a2140'}});
 cam(o.cx||540,o.cy||1000,o.z||1,t,o.amp||.12);
 const tg=X.createLinearGradient(0,940,0,2100);tg.addColorStop(0,'#2f8a4a');tg.addColorStop(1,'#46b45c');X.fillStyle=tg;X.fillRect(-300,940,1700,1300);
 for(let i=0;i<7;i++){const y0=940+Math.pow(i/7,1.6)*1200,y1=940+Math.pow((i+.5)/7,1.6)*1200;X.fillStyle='rgba(255,255,255,.05)';X.fillRect(-300,y0,1700,y1-y0)}
 X.save();X.strokeStyle='rgba(255,255,255,.75)';X.lineWidth=8;X.beginPath();X.moveTo(-300,1010);X.lineTo(1400,1010);X.stroke();X.beginPath();X.moveTo(150,1010);X.lineTo(60,1240);X.lineTo(1020,1240);X.lineTo(930,1010);X.stroke();X.restore();
 // fence
 X.save();X.strokeStyle='rgba(200,215,235,.35)';X.lineWidth=3;for(let i=-20;i<40;i++){X.beginPath();X.moveTo(i*40,620);X.lineTo(i*40+300,1000);X.stroke();X.beginPath();X.moveTo(i*40+300,620);X.lineTo(i*40,1000);X.stroke()}X.restore();line([[-300,620],[1400,620]],8,'#6a7488');
 flood(110,330,t);flood(970,330,t);
 if(o.goal!==0)goal3(540,1010,1.0);
 if(o.bench)bench3(o.bench[0],o.bench[1],o.bench[2]||.6);
}
// ---- craft ladder 2026-11-20: parcel3(x,floorY,s,{items,t,ring,squash}) cardboard parcel with tape, shipping label, barcode and 'this side up' arrows;
// items:1 turns it into 'furniture' (mug, TV remote, little plant on top); mugDrop:0..1 animates the mug landing. ctable(x,floorY,s) small round coffee table.
function pmug(x,y,s=1,col='#ffd23f'){X.save();X.translate(x,y);X.scale(s,s);rr(-30,-70,60,70,10,col,5);X.lineWidth=7;X.strokeStyle='#151515';X.beginPath();X.arc(34,-36,17,-1.3,1.3);X.stroke();X.globalAlpha=.5;for(let k=0;k<2;k++){X.beginPath();X.moveTo(-10+k*18,-84);X.quadraticCurveTo(-22+k*18,-110,-6+k*18,-132);X.strokeStyle='#ffffff';X.lineWidth=5;X.stroke()}X.restore()}
function parcel3(x,y,s=1,o={}){const t=o.t||0,W=380,H=250,sq=o.squash||0;X.save();X.translate(x,y);X.scale(s*(1+sq*.04),s*(1-sq*.04));
 X.globalAlpha=.22;ell(0,6,W*.62,22,'#000',0);X.globalAlpha=1;
 path(()=>{X.moveTo(-W/2,-H);X.lineTo(-W/2+60,-H-60);X.lineTo(W/2+60,-H-60);X.lineTo(W/2,-H);X.closePath()},'#d9a86a',6);
 path(()=>{X.moveTo(W/2,-H);X.lineTo(W/2+60,-H-60);X.lineTo(W/2+60,-60);X.lineTo(W/2,0);X.closePath()},'#b98450',6);
 rr(-W/2,-H,W,H,4,'#c9945a',6);
 X.fillStyle='rgba(230,200,140,.85)';X.fillRect(-28,-H,56,H);X.beginPath();X.moveTo(-28+30,-H-60);X.lineTo(28+30,-H-60);X.lineTo(28,-H);X.lineTo(-28,-H);X.fill();
 rr(-W/2+30,-H+60,130,90,6,'#ffffff',3);for(let k=0;k<9;k++)X.fillRect(-W/2+44+k*11,-H+110,k%3?4:7,28);X.fillStyle='#333';X.fillRect(-W/2+44,-H+76,90,6);X.fillRect(-W/2+44,-H+90,60,6);
 X.strokeStyle='#5a3a1a';X.lineWidth=5;for(const ax of[90,140]){X.beginPath();X.moveTo(ax,-60);X.lineTo(ax,-110);X.moveTo(ax-14,-94);X.lineTo(ax,-110);X.lineTo(ax+14,-94);X.stroke()}
 if(o.ring){X.globalAlpha=.35;X.strokeStyle='#7a4a20';X.lineWidth=5;X.beginPath();X.ellipse(-90,-H-26,40,12,0,0,7);X.stroke();X.beginPath();X.ellipse(130,-H-34,36,11,0,0,7);X.stroke();X.globalAlpha=1}
 if(o.items){rr(70,-H-46,110,30,10,'#2a2d34',4);for(let k=0;k<3;k++)circ(95+k*28,-H-31,6,k?'#8a8f99':'#e0533d',0);
  const px=-30,py=-H-30;rr(px-34,py-50,68,52,8,'#d8774a',4);for(let k=0;k<5;k++){X.save();X.translate(px,py-50);X.rotate(-.9+k*.45+Math.sin(t*1.5+k)*.04);X.fillStyle=k%2?'#4f9a50':'#62b062';X.beginPath();X.ellipse(0,-40,14,42,0,0,7);X.fill();X.restore()}}
 if(o.items||o.mugDrop!=null){const md=o.mugDrop==null?1:C(o.mugDrop);if(md>0){const my=lerp(-H-520,-H-26,eo(md));pmug(-120,my,1)}}
 X.restore()}
function ctable(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.22;ell(0,6,230,22,'#000',0);X.globalAlpha=1;for(const lx of[-150,150])line([[lx,-130],[lx*1.1,0]],16,'#6a4428');ell(0,-140,230,46,'#a8724a',7);ell(0,-150,215,38,'#c48a5a',0);X.restore()}

// craft ladder 2026-11-20 14:00 (trip_look3): hotelbed(x,floorY,s,{front:1 = duvet front panel drawn OVER legs, hb,hb2 headboard cols}), nightstand3(x,y,s,{warm,lamp:0}), suitcase3(x,y,s,{open,col}), headLoop(cx,cy,t,[emoji],alpha,radius) worry icons orbiting a head
function hotelbed(x,y,s=1,o={}){// y = floor line under the bed front
 X.save();X.translate(x,y);X.scale(s,s);
 if(!o.front){gshadow(0,6,560,.3);
  // headboard
  const hg=X.createLinearGradient(0,-900,0,-420);hg.addColorStop(0,o.hb||'#7d8fb0');hg.addColorStop(1,o.hb2||'#62739a');X.fillStyle=hg;X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.roundRect(-560,-900,1120,520,40);X.fill();X.stroke();
  X.strokeStyle='rgba(0,0,0,.18)';X.lineWidth=4;for(let k=-3;k<=3;k++){X.beginPath();X.moveTo(k*150,-880);X.lineTo(k*150,-400);X.stroke()}
  for(let k=-3;k<=3;k++)circ(k*150-75,-650,6,'rgba(0,0,0,.25)',0);
  // pillows
  for(const px of[-260,260]){X.save();X.translate(px,-470);X.rotate(px<0?-.04:.04);rr(-200,-90,400,170,70,'#fbfbff',7);X.strokeStyle='rgba(120,130,170,.25)';X.lineWidth=4;X.beginPath();X.moveTo(-150,0);X.quadraticCurveTo(0,30,150,0);X.stroke();X.restore()}
  // mattress top / duvet back part
  const dg=X.createLinearGradient(0,-430,0,-250);dg.addColorStop(0,'#ffffff');dg.addColorStop(1,'#e3e8f3');X.fillStyle=dg;X.lineWidth=7;X.strokeStyle='#151515';X.beginPath();X.roundRect(-600,-420,1200,200,40);X.fill();X.stroke();
 }else{
  // front of the bed: duvet front panel + runner, drawn OVER the sitter's legs
  const fg=X.createLinearGradient(0,-260,0,0);fg.addColorStop(0,'#f4f6fb');fg.addColorStop(1,'#d8deeb');X.fillStyle=fg;X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.roundRect(-620,-260,1240,210,36);X.fill();X.stroke();
  X.fillStyle=o.run||'#c0504d';X.fillRect(-620,-205,1240,58);X.strokeStyle='rgba(0,0,0,.25)';X.lineWidth=4;X.strokeRect(-620,-205,1240,58);
  rr(-600,-55,1200,55,10,'#5b4636',6);
 }
 X.restore()}
function nightstand3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);gshadow(0,4,150,.3);rr(-120,-260,240,260,14,'#a7724a',6);rr(-100,-200,200,70,10,'#946240',4);circ(0,-165,9,'#e8c15a',3);
 if(o.lamp!==0){glow(0,-470,o.warm?320:180,'255,214,150',o.warm?.55:.25);line([[0,-262],[0,-380]],10,'#4a3a32');path(()=>{X.moveTo(-70,-380);X.lineTo(70,-380);X.lineTo(50,-480);X.lineTo(-50,-480);X.closePath()},'#ffe6b0',6)}
 X.restore()}
function suitcase3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);gshadow(0,4,170,.3);const c=o.col||'#e0533d';
 if(o.open){rr(-170,-120,340,120,18,c,7);rr(-150,-108,300,96,12,'#f6e7d6',0);rr(-120,-100,110,50,10,'#7fb2e0',4);rr(10,-96,120,40,10,'#ffd23f',4);rr(-170,-330,340,210,18,c,7);rr(-150,-312,300,170,12,'rgba(0,0,0,.12)',0)}
 else{line([[-50,-470],[-50,-360]],12,'#333');line([[50,-470],[50,-360]],12,'#333');line([[-56,-470],[56,-470]],14,'#333');rr(-150,-360,300,350,30,c,7);for(const k of[-75,0,75])line([[k,-340],[k,-30]],5,'rgba(0,0,0,.18)');circ(-110,0,16,'#222',0);circ(110,0,16,'#222',0)}
 X.restore()}
// worry icons circling the head
function headLoop(cx,cy,t,icons,a=1,rad=300){for(let i=0;i<icons.length;i++){const ang=t*1.3+i/icons.length*Math.PI*2;(typeof emo=='function'?emo:function(x,y,e,s,a){if(a<=0)return;X.save();X.globalAlpha=C(a);X.translate(x,y);X.scale(s,s);circ(0,0,62,'#fff',6);X.font="64px 'Noto Color Emoji'";X.textAlign='center';X.textBaseline='middle';X.fillText(e,0,4);X.restore()})(cx+Math.cos(ang)*rad,cy+Math.sin(ang)*rad*.42-40,icons[i],.85,a)}}

// ---- craft ladder 2026-11-21 (toothbrush video) ----
// toothbrush(x,y,s,rot,o): (x,y) = grip point (where a hand holds it); the head points up (local -y), bristles face +x.
// o.wear 0..1 splays the tufts into a 'palm tree' fan; o.col handle colour; o.fresh>0 adds a sparkle glint.
function toothbrush(x,y,s=1,rot=0,o={}){const w=o.wear||0,col=o.col||'#3fa9f5';X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.lineCap='round';
 for(let i=0;i<7;i++){const yy=-322+i*14,c=(i-3)/3,a=c*w*1.05+(rnd(i+3)-.5)*w*.35,L=46+w*(26+rnd(i+11)*16);X.save();X.translate(14,yy);X.rotate(a);
  rr(-4,-6,L+4,12,6,i%2?'#ffffff':'#bfe6ff',3);if(o.paste&&!w)rr(L-14,-12,26,24,10,'#f3f8ff',0);X.restore()}
 rr(-16,-336,32,108,15,col,5);rr(-9,-236,18,206,9,col,5);rr(-15,-40,30,176,15,col,5);rr(-6,-10,12,110,6,'rgba(255,255,255,.35)',0);
 if(o.fresh){X.save();X.globalAlpha=C(o.fresh)*(.6+.4*Math.sin((o.t||0)*6));txt('✨',70,-360,54,'#fff',0,'400 ');X.restore()}
 X.restore()}
// mirror3(x,y,w,h): wall mirror with a soft frame and diagonal reflection streaks; (x,y) = top-left.
function mirror3(x,y,w,h){X.save();X.shadowColor='rgba(0,0,0,.18)';X.shadowBlur=18;rr(x-18,y-18,w+36,h+36,30,'#f7f4ee',6);X.shadowColor='transparent';
 const g=X.createLinearGradient(x,y,x+w,y+h);g.addColorStop(0,'#e6f3f8');g.addColorStop(1,'#bcd6e2');X.fillStyle=g;X.beginPath();X.roundRect(x,y,w,h,20);X.fill();
 X.save();X.beginPath();X.roundRect(x,y,w,h,20);X.clip();X.globalAlpha=.5;X.fillStyle='#ffffff';for(const [a,b] of[[.15,.08],[.38,.04]]){X.beginPath();X.moveTo(x+w*a,y+h);X.lineTo(x+w*(a+.25),y);X.lineTo(x+w*(a+.25+b),y);X.lineTo(x+w*(a+b),y+h);X.closePath();X.fill()}X.restore();X.restore()}
// tcup(x,y,s,brushes): toothbrush cup on a sink edge; (x,y)=cup bottom centre; brushes=[{col,wear}]
function tcup(x,y,s=1,brushes=[]){X.save();X.translate(x,y);X.scale(s,s);brushes.forEach((b,i)=>toothbrush(-14+i*30,-80,.62,(i-(brushes.length-1)/2)*.28,b));
 rr(-60,-150,120,150,22,'#7fd1c3',6);rr(-44,-136,18,110,9,'rgba(255,255,255,.35)',0);X.restore()}

// ---------- craft ladder 2026-11-21 12:00 (grey tick): WhatsApp delivery ticks, a WhatsApp chat with ticks + a contact avatar, phone-on-charger prop, wall key hook ----------
// watick(x,y,s,kind): kind 1 = single grey tick (sent, NOT delivered), 2 = double grey (delivered), 3 = double blue (read). (x,y) = right end.
function watick(x,y,s=1,kind=1){X.save();X.translate(x,y);X.scale(s,s);X.lineCap='round';X.lineJoin='round';X.lineWidth=4.5;X.strokeStyle=kind==3?'#34b7f1':'#8696a0';
 const one=(dx)=>{X.beginPath();X.moveTo(dx-20,-2);X.lineTo(dx-12,7);X.lineTo(dx+2,-11);X.stroke()};if(kind==1)one(0);else{one(-9);X.beginPath();X.moveTo(-6,5);X.lineTo(-4,7);X.lineTo(10,-11);X.stroke()}X.restore()}
// waBubble: one chat bubble with time + ticks (me) ; returns height
function waBubble(edge,y,maxW,str,me,p,time,kind=1,o={}){if(p<=0)return 0;const F="500 36px Inter,'Noto Color Emoji'";const lines=wrapT(str,maxW-64,F);X.font=F;const lw=Math.max(...lines.map(l=>X.measureText(l).width))+64+(time?110:0);const w=Math.min(maxW,lw);const h=lines.length*48+42+(time?26:0);const bx=me?edge-w:edge;
 X.save();X.globalAlpha=C(p*1.6);const sc=lerp(.7,1,eo(p));X.translate(edge,y);X.scale(sc,sc);X.translate(-edge,-y);
 rr(bx,y,w,h,26,o.bg||(me?'#d9fdd3':'#ffffff'),4);X.font=F;X.fillStyle='#111';X.textAlign='left';X.textBaseline='top';lines.forEach((l,i)=>X.fillText(l,bx+30,y+22+i*48));
 if(time){X.font="500 24px Inter";X.fillStyle='#667781';X.textAlign='right';X.fillText(time,bx+w-(me?62:22),y+h-36);if(me)watick(bx+w-22,y+h-26,1.1,kind)}
 if(o.ring){X.save();X.globalAlpha=C(o.ring);X.strokeStyle='#ff3b30';X.lineWidth=7;X.beginPath();X.arc(bx+w-36,y+h-26,34+Math.sin(o.t*8)*4,0,7);X.stroke();X.restore()}
 X.restore();return h}
// waDots(edge,y,me,t,p): WhatsApp 'typing…' bubble with three bouncing dots (craft ladder 2026-11-24 16:00). In waChat pass o.typing (0..1 fade) and o.typingMe for your side; header shows 'typing…' for the contact.
function waDots(edge,y,me,t,p=1){if(p<=0)return;const w=150,h=78,bx=me?edge-w:edge;X.save();X.globalAlpha=C(p*1.5);rr(bx,y,w,h,26,me?'#d9fdd3':'#ffffff',4);for(let k=0;k<3;k++){const b=Math.max(0,Math.sin(t*9-k*.9))*10;circ(bx+45+k*30,y+h/2-b,9,'#8696a0',0)}X.restore()}
// waChat(x,y,s,r,o): WhatsApp chat screen with any contact. o.name, o.sub (e.g. 'last seen yesterday at 16:02'), o.av(x,y,r) avatar painter, o.clock, o.list=[{a,me,text,time,kind,ring}|{a,date}]
function waChat(x,y,s,r,o){X.save();X.translate(x,y);X.scale(s,s);
 rr(-320,-660,640,1320,92,'#1b1b1f',10);rr(-298,-638,596,1276,74,'#efe7dc',0);X.save();X.beginPath();X.roundRect(-298,-638,596,1276,74);X.clip();
 for(let i=0;i<40;i++){X.globalAlpha=.5;circ(-280+rnd(i)*560,-600+rnd(i+7)*1220,6+rnd(i+3)*10,'#e0d3c2',0)}X.globalAlpha=1;
 X.fillStyle='#008069';X.fillRect(-300,-640,600,210);rr(-70,-618,140,40,20,'#000',0);
 X.font="600 26px Inter";X.fillStyle='#fff';X.textAlign='left';X.textBaseline='middle';X.fillText(o.clock||'9:41',-240,-598);
 X.font="400 40px Inter";X.fillText('‹',-270,-488);if(o.av)o.av(-180,-488,44);else avatar(-180,-488,44,0);
 X.font="800 40px Inter,'Noto Color Emoji'";X.fillStyle='#fff';X.textAlign='left';X.fillText(o.name||'Mom',-118,-506);X.font="400 25px Inter";X.fillText(o.typing&&!o.typingMe?'typing…':(o.sub||'online'),-118,-466);
 let yy=-380;(o.list||[]).forEach(m=>{if(r<m.a)return;const p=C((r-m.a)/.22);if(m.date){X.save();X.globalAlpha=C(p*2);X.font="700 26px Inter,'Noto Color Emoji'";const dw=X.measureText(m.date).width+44;rr(-dw/2,yy,dw,46,14,'#e1f2fb',0);X.fillStyle='#54656f';X.textAlign='center';X.textBaseline='middle';X.fillText(m.date,0,yy+24);X.restore();yy+=66;return}
  yy+=waBubble(m.me?270:-270,yy,470,m.text,m.me,p,m.time,m.kind||1,{ring:m.ring,t:r,bg:m.bg})+22});
 if(o.typing)waDots(o.typingMe?270:-270,yy,!!o.typingMe,r,o.typing);
 X.fillStyle='#f0f0f0';X.fillRect(-300,520,600,140);rr(-270,545,450,74,37,'#fff',0);X.font="400 30px Inter";X.fillStyle='#8696a0';X.textAlign='left';X.fillText('Message',-230,582);circ(235,582,38,'#00a884',0);
 X.restore();X.restore()}
// keyhook(x,y,s,hasKeys): small wooden key rack on the wall, keys hanging (or empty)
function keyhook(x,y,s=1,has=1){X.save();X.translate(x,y);X.scale(s,s);rr(-80,-24,160,48,12,'#a7724a',5);for(const dx of[-44,0,44]){circ(dx,14,7,'#d9d9d9',4)}if(has)keys3(0,10,.8);X.restore()}
// chargeStand(x,y,s,o): phone lying on a little side table, cable to a wall socket; o.on (screen lit), o.plug (0..1 cable plugged), o.buzz (time -> shake), o.lvl (0..1 battery shown on screen)
function chargeStand(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);gshadow(0,4,200,.3);
 rr(-150,-250,300,36,14,'#a7724a',6);line([[-115,-214],[-125,0]],13,'#7a5030');line([[115,-214],[125,0]],13,'#7a5030');
 rr(150,-470,70,96,12,'#f4efe6',5);circ(172,-430,6,'#333',0);circ(198,-430,6,'#333',0);
 const pl=C(o.plug||0);X.strokeStyle='#f4f4f4';X.lineWidth=9;X.lineCap='round';X.beginPath();X.moveTo(40,-262);X.bezierCurveTo(120,-262,lerp(260,150,pl),lerp(-300,-380,pl),lerp(230,185,pl),lerp(-330,-430,pl));X.stroke();X.strokeStyle='#151515';X.lineWidth=3;X.stroke();
 const j=o.buzz!=null?Math.sin(o.buzz*60)*4:0;X.save();X.translate(j,0);if(o.on)glow(-10,-270,150,'130,240,160',.5);rr(-80,-282,150,30,10,'#1b1b1f',5);rr(-72,-278,134,20,6,o.on?'#25d366':'#3a4a66',0);X.restore();
 X.restore()}

// ---- craft ladder 2026-11-21 14:00: toilet-roll kit ----
// troll(x,y,s,{empty,kitchen,rot,tail}) a roll seen from the front, (x,y)=centre. empty = bare cardboard tube; kitchen = tall kitchen roll with a blue print
function troll(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);X.lineJoin='round';
 const K=o.kitchen,E=o.empty,w=E?50:(K?100:80),h=E?110:(K?250:120);
 const g=X.createLinearGradient(-w,0,w,0);if(E){g.addColorStop(0,'#a8743f');g.addColorStop(.5,'#d9a46a');g.addColorStop(1,'#9a6838')}else{g.addColorStop(0,'#dfe4ea');g.addColorStop(.45,'#ffffff');g.addColorStop(1,'#cfd6de')}
 X.fillStyle=g;X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-w,-h/2);X.lineTo(-w,h/2);X.ellipse(0,h/2,w,w*.32,0,Math.PI,0,true);X.lineTo(w,-h/2);X.closePath();X.fill();X.stroke();
 if(K){X.save();X.beginPath();X.rect(-w,-h/2,2*w,h);X.clip();X.fillStyle='#6fa8e8';for(let r=0;r<5;r++)for(let c=-2;c<=2;c++){const xx=c*40+(r%2)*20,yy=-h/2+40+r*48;X.beginPath();X.moveTo(xx,yy-12);X.quadraticCurveTo(xx+12,yy,xx,yy+12);X.quadraticCurveTo(xx-12,yy,xx,yy-12);X.fill()}X.restore()}
 X.fillStyle=E?'#c58f55':'#f4f6f8';X.beginPath();X.ellipse(0,-h/2,w,w*.32,0,0,7);X.fill();X.stroke();
 const cw=E?w*.78:w*.34;X.fillStyle='#b9824a';X.beginPath();X.ellipse(0,-h/2,cw,cw*.32,0,0,7);X.fill();X.stroke();X.fillStyle='#5a3a1e';X.beginPath();X.ellipse(0,-h/2,cw*.7,cw*.22,0,0,7);X.fill();
 if(o.tail){X.fillStyle='#fff';X.beginPath();X.moveTo(w-4,-h/2+10);X.lineTo(w+6,h/2+o.tail);X.lineTo(w-60,h/2+o.tail+8);X.lineTo(w-62,h/2);X.closePath();X.fill();X.stroke()}
 X.restore()}
// rolltower(x,floorY,s,{rows,t,wob}) a pyramid of toilet rolls standing on the floor
function rolltower(x,y,s=1,o={}){const rows=o.rows||5,t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.2;X.fillStyle='#000';X.beginPath();X.ellipse(0,8,rows*85,24,0,0,7);X.fill();X.globalAlpha=1;
 for(let r=0;r<rows;r++){const n=rows-r;for(let k=0;k<n;k++){const xx=(k-(n-1)/2)*164+Math.sin(t*3+r)*(o.wob||0)*r*2;troll(xx,-60-r*122,1,{})}}X.restore()}
// rollpack(x,y,s,{txt}) a plastic-wrapped jumbo pack (2x3 rolls) with a label, (x,y)=centre
function rollpack(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);for(let r=0;r<2;r++)for(let c=-1;c<=1;c++)troll(c*120,-62+r*124,.74,{});
 X.fillStyle='rgba(200,230,255,.28)';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.roundRect(-190,-160,380,330,40);X.fill();X.stroke();
 X.fillStyle='rgba(255,255,255,.5)';X.beginPath();X.roundRect(-170,-145,40,280,20);X.fill();
 rr(-110,-20,220,74,16,'#3d8fe0',6);X.font="900 44px Inter";X.fillStyle='#fff';X.textAlign='center';X.textBaseline='middle';X.fillText(o.txt||'XXL 24',0,18);X.restore()}
// bathdoor(t,{open,dx,warm,inside}) hallway wall with a bathroom door hinged on the left, pushed open (0..1) into a bright tiled bathroom; inside() draws behind the door slab
function bathdoor(t,o={}){proom(t,{win:null,frame:null,plant:o.plant||0,lamp:o.lamp||0,night:o.night?1:0,wall:'#efd9bf',wall2:'#dcc0a0',floor:'#b98a5e',floor2:'#94673f'});
 const dx=o.dx||600,dw=360,y0=380,y1=1300,op=o.open||0;
 rr(dx-dw/2-30,y0-30,dw+60,y1-y0+40,10,'#fff8ef',8);
 X.save();X.beginPath();X.rect(dx-dw/2,y0,dw,y1-y0);X.clip();X.fillStyle='#cfe6ee';X.fillRect(dx-dw/2,y0,dw,y1-y0);X.strokeStyle='rgba(255,255,255,.7)';X.lineWidth=4;for(let y=y0;y<y1;y+=90){X.beginPath();X.moveTo(dx-dw/2,y);X.lineTo(dx+dw/2,y);X.stroke()}
 X.fillStyle='#e9eef2';X.fillRect(dx-dw/2,y1-120,dw,120);glow(dx,y0+200,420,'255,248,220',.6);if(o.inside)o.inside();X.restore();
 const sw=dw*(1-op*.82);path(()=>{X.moveTo(dx-dw/2,y0);X.lineTo(dx-dw/2+sw,y0+40*op);X.lineTo(dx-dw/2+sw,y1-30*op);X.lineTo(dx-dw/2,y1)},'#f6efe4',8);
 path(()=>{X.moveTo(dx-dw/2+sw*.15,y0+120);X.lineTo(dx-dw/2+sw*.85,y0+120+28*op);X.lineTo(dx-dw/2+sw*.85,y0+420);X.lineTo(dx-dw/2+sw*.15,y0+420)},null,5,'rgba(0,0,0,.18)');
 circ(dx-dw/2+sw*.86,(y0+y1)/2+30,13,'#c9b06a',5);
 if(op<.15){X.save();X.globalCompositeOperation='screen';const g=X.createLinearGradient(0,y1-10,0,y1+70);g.addColorStop(0,'rgba(255,240,190,.8)');g.addColorStop(1,'rgba(255,240,190,0)');X.fillStyle=g;X.fillRect(dx-dw/2,y1-6,dw,80);X.restore()}}
// reachArm(x0,y0,x1,y1,s) a thin arm with a mitten hand poking out of a gap (x0,y0 = where it leaves the gap)
function reachArm(x0,y0,x1,y1,s=1){X.save();X.lineCap='round';X.strokeStyle='#151515';X.lineWidth=17*s;X.beginPath();X.moveTo(x0,y0);X.quadraticCurveTo((x0+x1)/2,y0-30*s,x1,y1);X.stroke();X.fillStyle='#151515';X.beginPath();X.ellipse(x1,y1,26*s,22*s,0,0,7);X.fill();X.beginPath();X.ellipse(x1+6*s,y1-24*s,9*s,16*s,-.3,0,7);X.fill();X.restore()}

// ---------- craft ladder 2026-11-21 16:00: restaurant kit + stopwatch ----------
// bistro(t,{night,day,win}) cosy restaurant: dark green wainscot, warm wall, big window with blurred city lights, string lights, wall lamps
function bistro(t,o={}){const night=o.night!==0;const g=X.createLinearGradient(0,-200,0,1300);g.addColorStop(0,night?'#5a3b34':'#d9a77f');g.addColorStop(1,night?'#7a5040':'#e8c39c');X.fillStyle=g;X.fillRect(-3000,-3000,8000,4400);
 const wx=o.win==null?540:o.win;X.save();X.beginPath();X.roundRect(wx-300,330,600,640,30);X.clip();const wg=X.createLinearGradient(0,330,0,970);wg.addColorStop(0,night?'#1b2546':'#9fd0f0');wg.addColorStop(1,night?'#3b3a66':'#e6f2ff');X.fillStyle=wg;X.fillRect(wx-300,330,600,640);
 if(night)pblur(6,()=>{for(let k=0;k<16;k++){const bx=wx-280+rnd(k+3)*560,by=420+rnd(k+9)*520;X.fillStyle=['rgba(255,210,120,.8)','rgba(255,150,120,.7)','rgba(180,210,255,.7)'][k%3];X.beginPath();X.arc(bx,by,18+rnd(k)*26,0,7);X.fill()}});
 X.restore();rr(wx-300,330,600,640,30,null,14);line([[wx,330],[wx,970]],12,'#3a241c');line([[wx-300,650],[wx+300,650]],12,'#3a241c');
 X.fillStyle=night?'#23443a':'#3f7a64';X.fillRect(-3000,1000,8000,500);X.strokeStyle='rgba(0,0,0,.18)';X.lineWidth=6;for(let x=-1000;x<2200;x+=140){X.beginPath();X.moveTo(x,1010);X.lineTo(x,1490);X.stroke()}
 X.fillStyle='#e8d2a8';X.fillRect(-3000,990,8000,22);
 for(const lx of[150,930]){rr(lx-14,560,28,90,8,'#3a241c',5);ell(lx,540,46,34,'#ffd98a',6);glow(lx,560,240,'255,200,120',night?.55:.25)}
 const fg=X.createLinearGradient(0,1500,0,2000);fg.addColorStop(0,'#6b3f2a');fg.addColorStop(1,'#4a2a1c');X.fillStyle=fg;X.fillRect(-3000,1500,8000,1500);
 strlights(t,240,4,70);if(night)X.save(),X.globalCompositeOperation='multiply',X.fillStyle='rgba(120,90,150,.18)',X.fillRect(-3000,-3000,8000,8000),X.restore()}
// chair3(x,y,s,{col}) bentwood bistro chair seen from the front (back + top rail), y = floor
function chair3(x,y,s=1,o={}){const c=o.col||'#5a3424';X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.2;ell(0,6,130,18,'#000',0);X.globalAlpha=1;
 for(const lx of[-95,95])line([[lx,-560],[lx*1.05,0]],20,'#151515'),line([[lx,-560],[lx*1.05,0]],12,c);
 rr(-120,-640,240,90,40,c,8);rr(-95,-470,190,30,14,c,7);rr(-130,-300,260,46,18,c,8);X.restore()}
// bread3(x,y,s,full) wicker bread basket on a table (full=1 rolls, 0 = crumbs only)
function bread3(x,y,s=1,full=1){X.save();X.translate(x,y);X.scale(s,s);
 if(full)for(let k=0;k<3;k++){ell(-50+k*50,-60-(k%2)*16,48,34,'#e0a45a',6,(k-1)*.3);line([[-70+k*50,-70-(k%2)*16],[-34+k*50,-58-(k%2)*16]],5,'#b5733a')}
 else{for(let k=0;k<6;k++)circ(-60+k*24,-34+(k%2)*6,5,'#e0a45a',0)}
 X.fillStyle='#c48a4a';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-110,-50);X.lineTo(110,-50);X.lineTo(80,10);X.lineTo(-80,10);X.closePath();X.fill();X.stroke();
 X.strokeStyle='rgba(90,50,20,.5)';X.lineWidth=4;for(let k=-3;k<=3;k++){X.beginPath();X.moveTo(k*30,-48);X.lineTo(k*24,8);X.stroke()}X.restore()}
// stopwatch3(x,y,s,{sec,label,t}) big chrome stopwatch: sweep hand at `sec` (0..90), digital readout; turns red past 60
function stopwatch3(x,y,s=1,o={}){const sec=o.sec||0,over=sec>60;X.save();X.translate(x,y);X.scale(s,s);rr(-40,-250,80,50,14,'#b8c4cf',7);circ(0,-260,26,'#e0533d',7);
 circ(0,0,210,'#dfe6ec',10);circ(0,0,180,'#ffffff',6);for(let k=0;k<60;k++){const a=k/60*Math.PI*2,r0=k%5?165:150;line([[Math.sin(a)*r0,-Math.cos(a)*r0],[Math.sin(a)*172,-Math.cos(a)*172]],k%5?3:6,'#333')}
 if(over){X.fillStyle='rgba(224,83,61,.22)';X.beginPath();X.moveTo(0,0);X.arc(0,0,172,-Math.PI/2,-Math.PI/2+(sec-60)/60*Math.PI*2);X.closePath();X.fill()}
 const a=sec/60*Math.PI*2;line([[0,0],[Math.sin(a)*150,-Math.cos(a)*150]],9,over?'#e0533d':'#151515');circ(0,0,14,over?'#e0533d':'#151515',0);
 rr(-80,40,160,74,16,'#151515',0);txt(Math.floor(sec)+' s',0,79,52,over?'#ff8a70':'#7cf0a0',0);X.restore()}

// ---------- craft ladder 2026-11-21 18:00: teen bedroom door + retainer kit ----------
// teenDoor(t,{dx,open,night,warm,inside}) hallway with a teen's bedroom door: lightning sticker, purple LED glow leaking under/through the gap
function teenDoor(t,o={}){proom(t,{win:null,frame:null,plant:o.plant||0,lamp:o.lamp||0,night:o.night?1:0,wall:o.night?'#d9c6b4':'#efd9bf',wall2:o.night?'#b9a08c':'#dcc0a0',floor:'#b98a5e',floor2:'#94673f'});
 const dx=o.dx||640,dw=360,y0=380,y1=1300,op=o.open||0,led=o.led==null?1:o.led,pl=.75+.25*Math.sin(t*3);
 rr(dx-dw/2-30,y0-30,dw+60,y1-y0+40,10,'#fff8ef',8);
 X.save();X.beginPath();X.rect(dx-dw/2,y0,dw,y1-y0);X.clip();const g=X.createLinearGradient(dx-dw/2,0,dx+dw/2,0);g.addColorStop(0,'#3a2a6e');g.addColorStop(1,'#1d2a5a');X.fillStyle=g;X.fillRect(dx-dw/2,y0,dw,y1-y0);
 glow(dx+60,y0+300,420,'170,90,255',.55*led*pl);if(o.inside)o.inside();X.restore();
 const sw=dw*(1-op*.82);path(()=>{X.moveTo(dx-dw/2,y0);X.lineTo(dx-dw/2+sw,y0+40*op);X.lineTo(dx-dw/2+sw,y1-30*op);X.lineTo(dx-dw/2,y1)},'#e9e2d6',8);
 path(()=>{X.moveTo(dx-dw/2+sw*.15,y0+120);X.lineTo(dx-dw/2+sw*.85,y0+120+28*op);X.lineTo(dx-dw/2+sw*.85,y0+420);X.lineTo(dx-dw/2+sw*.15,y0+420)},null,5,'rgba(0,0,0,.16)');
 if(op<.5){X.save();X.translate(dx-dw/2+sw*.5,y0+250);X.scale(1-op*.8,1);path(()=>{X.moveTo(10,-70);X.lineTo(-30,8);X.lineTo(2,8);X.lineTo(-12,70);X.lineTo(34,-14);X.lineTo(2,-14);X.closePath()},'#ffd23f',6);X.restore()}
 circ(dx-dw/2+sw*.86,(y0+y1)/2+30,13,'#c9b06a',5);
 X.save();X.globalCompositeOperation='screen';const g2=X.createLinearGradient(0,y1-10,0,y1+90);g2.addColorStop(0,`rgba(180,110,255,${.85*led*pl})`);g2.addColorStop(1,'rgba(180,110,255,0)');X.fillStyle=g2;X.fillRect(dx-dw/2-20,y1-6,dw+40,100);X.restore()}
// retainer3(x,y,s,{rot}) clear plastic retainer seen from above: U-shaped tray with white teeth
function retainer3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 X.lineCap='round';X.strokeStyle='rgba(200,235,255,.75)';X.lineWidth=64;X.beginPath();X.arc(0,0,110,Math.PI*.05,Math.PI*.95,true);X.stroke();
 X.strokeStyle='rgba(60,120,160,.55)';X.lineWidth=5;X.beginPath();X.arc(0,0,142,Math.PI*.05,Math.PI*.95,true);X.stroke();X.beginPath();X.arc(0,0,78,Math.PI*.05,Math.PI*.95,true);X.stroke();
 for(let k=0;k<12;k++){const a=Math.PI*(.1+k*.8/11),r=110;X.save();X.translate(Math.cos(a)*r,-Math.sin(a)*r);X.rotate(-a+Math.PI/2);rr(-13,-22,26,44,10,'#ffffff',3);X.restore()}
 X.restore()}
// retCase(x,y,s,{open,col}) the plastic retainer case (lid hinged at the back)
function retCase(x,y,s=1,o={}){const c=o.col||'#3fa7e0',op=o.open==null?1:o.open;X.save();X.translate(x,y);X.scale(s,s);gshadow(0,40,190,.3);
 if(op>0){X.save();X.scale(1,op);rr(-170,-230,340,190,70,c,7);rr(-140,-205,280,140,50,'rgba(255,255,255,.18)',0);X.restore()}
 rr(-170,-60,340,120,60,c,7);rr(-150,-46,300,80,40,'#e9f6ff',4);rr(-30,-70,60,22,8,'#2b7fb4',4);X.restore()}
// junkDrawer(x,y,s,t,{dust}) an open desk drawer from above: cables, a sock, crumpled paper, an old charger, cobweb + dust motes
function junkDrawer(x,y,s=1,t=0,o={}){X.save();X.translate(x,y);X.scale(s,s);
 rr(-430,-330,860,660,20,'#8a5a36',8);rr(-395,-295,790,590,12,'#5e3b22',0);
 X.save();X.beginPath();X.rect(-395,-295,790,590);X.clip();
 line([[-380,-200],[-200,-260],[-60,-140],[120,-250],[380,-170]],12,'#151515');line([[-380,40],[-260,-60],[-120,60],[0,-20]],10,'#f0f0f0');
 rr(250,-260,110,70,10,'#f0f0f0',5);line([[300,-190],[300,-120],[200,-60]],8,'#f0f0f0');
 path(()=>{X.moveTo(-360,160);X.quadraticCurveTo(-300,90,-230,130);X.lineTo(-150,250);X.quadraticCurveTo(-170,300,-230,290);X.lineTo(-300,210);X.quadraticCurveTo(-360,220,-360,160)},'#e86a5a',6);for(let k=0;k<3;k++)line([[-330+k*14,150+k*20],[-260+k*14,120+k*20]],6,'#ffffff');
 X.save();X.translate(250,170);X.rotate(.3);circ(0,0,70,'#fdfbf5',6);line([[-40,-20],[10,10],[40,-30]],4,'#c9c2b0');line([[-30,30],[20,20]],4,'#c9c2b0');X.restore();
 if(o.inner)o.inner();
 if(o.dust){X.save();X.globalAlpha=.25*o.dust;X.fillStyle='#d8d0c0';X.fillRect(-395,-295,790,590);X.restore();X.save();X.globalAlpha=.6*o.dust;X.strokeStyle='#ffffff';X.lineWidth=3;for(let k=0;k<5;k++){X.beginPath();X.moveTo(395,-295+k*30);X.quadraticCurveTo(395-k*30-20,-295+k*18,395-k*32,-295);X.stroke()}line([[395,-295],[260,-160]],3,'#ffffff');X.restore()}
 X.restore();
 if(o.dust)for(let k=0;k<14;k++){const px=-380+rnd(k)*760,py=-280+((rnd(k+9)*560+t*30*(.5+rnd(k+3)))%560);X.save();X.globalAlpha=.55;circ(px,py,3+rnd(k+5)*4,'#fff5dc',0);X.restore()}
 X.restore()}

// craft ladder 2026-11-21 20:00 (catsit_look3): pbeach(t,{hz,gold}) sea + sand + palm, lounger3(x,floorY,s,{col}) striped sun lounger (seat top at floorY-150*s),
// beachTowel(x,y,s), headCloud(x,y,s,t,a) tiny rain cloud over one head (mood = trouble in paradise), catcam(x,y,s,t,o) phone with a live pet-cam screen
// o: {fill:0..1 bowl food, eat:0|1, glare:0|1, day:'Day 3'}
function pbeach(t,o={}){const hz=o.hz||1000,gold=o.gold;
 psky(gold?'#ffb27a':'#6fc3f0',gold?'#ffd59a':'#a8dcf5',gold?'#ffe6b8':'#dff3fb',hz);
 psun(gold?760:820,gold?760:330,gold?110:80,t);
 pclouds(t,gold?420:300,gold?'#fff1e0':'#ffffff',gold?'#ffc9a0':'#d6ecf8',4,3);
 const g=X.createLinearGradient(0,hz,0,hz+260);g.addColorStop(0,gold?'#e78a6a':'#2a9fd6');g.addColorStop(1,gold?'#f4b07a':'#5cc8e8');X.fillStyle=g;X.fillRect(-3000,hz,8000,300);
 X.save();X.globalAlpha=.55;X.strokeStyle='#fff';X.lineWidth=5;X.lineCap='round';for(let k=0;k<16;k++){const y=hz+30+(k%5)*45,x=((k*260+t*30*(1+(k%3)*.3))%1700)-300;X.beginPath();X.moveTo(x,y);X.quadraticCurveTo(x+40,y-10,x+90,y);X.stroke()}X.restore();
 const sy=hz+250;X.fillStyle='rgba(255,255,255,.75)';X.beginPath();X.moveTo(-3000,sy);for(let x=-200;x<=1300;x+=40)X.lineTo(x,sy+Math.sin(x*.02+t*1.6)*10);X.lineTo(3000,sy);X.lineTo(3000,sy+30);X.lineTo(-3000,sy+30);X.fill();
 const s2=X.createLinearGradient(0,sy,0,2000);s2.addColorStop(0,gold?'#f7d39a':'#f6e2b3');s2.addColorStop(1,gold?'#e9b77a':'#e8c88e');X.fillStyle=s2;X.fillRect(-3000,sy+18,8000,3000);
 X.save();X.globalAlpha=.18;for(let k=0;k<60;k++)circ(rnd(k)*1100-10,sy+60+rnd(k+4)*900,3+rnd(k+2)*4,'#a07a4a',0);X.restore();
 if(o.palm!==0)pblur(1.5,()=>{X.save();X.translate(o.px||110,sy+40);const sw=Math.sin(t*.9)*.04;line([[0,0],[20,-260],[50,-520],[90,-720]],34,'#8a6038');
  for(let k=0;k<6;k++){X.save();X.translate(90,-720);X.rotate(-2.6+k*.95+sw);path(()=>{X.moveTo(0,0);X.quadraticCurveTo(120,-60,260,20);X.quadraticCurveTo(130,-10,0,0)},'#3f9b52',0);X.restore()}X.restore()})}
function lounger3(x,y,s=1,o={}){const c=o.col||'#ff7a5a',c2=o.col2||'#ffffff';X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.2;ell(0,6,330,26,'#000',0);X.globalAlpha=1;
 for(const lx of[-260,260])line([[lx,0],[lx,-110]],14,'#7a5a3a');
 rr(-310,-160,620,56,20,'#c9a06a',7);
 X.save();X.beginPath();X.roundRect(-300,-196,600,50,22);X.clip();for(let k=0;k<12;k++){X.fillStyle=k%2?c:c2;X.fillRect(-300+k*50,-200,50,60)}X.restore();rr(-300,-196,600,50,22,null,6);
 X.save();X.translate(-290,-170);X.rotate(-1.15);X.beginPath();X.roundRect(0,-25,300,50,22);X.save();X.clip();for(let k=0;k<7;k++){X.fillStyle=k%2?c:c2;X.fillRect(k*50,-30,50,60)}X.restore();X.lineWidth=6;X.strokeStyle='#151515';X.stroke();X.restore();
 X.restore()}
function beachTowel(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);path(()=>{X.moveTo(-200,-20);X.lineTo(190,-30);X.lineTo(210,30);X.lineTo(-210,40);X.closePath()},'#4ab0e8',6);for(let k=0;k<3;k++)line([[-150+k*120,-22],[-160+k*120,36]],14,'#ffd23f');X.restore()}
function headCloud(x,y,s,t,a=1){if(a<=0)return;X.save();X.globalAlpha=C(a);X.translate(x,y+Math.sin(t*2)*6);X.scale(s,s);
 X.strokeStyle='rgba(120,170,230,.9)';X.lineWidth=6;X.lineCap='round';for(let k=0;k<9;k++){const xx=-130+k*32,yy=40+((t*600+k*53)%160);X.beginPath();X.moveTo(xx,yy);X.lineTo(xx-6,yy+30);X.stroke()}
 pcloud(0,0,.62,'#9aa3b5','#5f6a80');X.restore()}
function catcam(x,y,s,t,o={}){const fill=o.fill||0;X.save();X.translate(x,y);X.scale(s,s);
 X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=30;rr(-250,-470,500,940,70,'#1b1b1f',8);X.shadowColor='transparent';
 X.save();X.beginPath();X.roundRect(-228,-420,456,840,50);X.clip();
 const g=X.createLinearGradient(0,-420,0,420);g.addColorStop(0,'#cfd8c8');g.addColorStop(1,'#b4bfae');X.fillStyle=g;X.fillRect(-240,-430,480,860);
 X.fillStyle='#a8916e';X.fillRect(-240,120,480,320);X.fillStyle='rgba(0,0,0,.08)';for(let k=0;k<6;k++)X.fillRect(-240+k*90,120,6,320);
 rr(-200,-300,170,190,8,'#e9eef2',6);line([[-115,-300],[-115,-110]],5,'#9aa');line([[-200,-205],[-30,-205]],5,'#9aa');
 catbowl(-70,330,.95,fill);
 cat3(120,330,1.05,{t,eyes:o.eat?'happy':'open',lid:o.glare?.5:0,brow:o.glare?'angry':null,mouth:o.eat?'smile':'flat',look:o.eat?[-.6,.4]:[0,0],purr:o.eat});
 X.fillStyle='rgba(0,0,0,.45)';X.fillRect(-240,-430,480,95);circ(-170,-375,12,(Math.sin(t*5)>0)?'#ff3b30':'#7a1a16',0);
 txt('LIVE · Cat cam',-30,-375,30,'#fff',0,'800 ');txt(o.day||'Day 3',160,-375,26,'#ffd23f',0,'800 ');
 X.globalAlpha=.08;for(let k=0;k<30;k++){X.fillStyle='#fff';X.fillRect(-240,-420+k*28+((t*80)%28),480,2)}X.globalAlpha=1;
 X.restore();rr(-60,-452,120,16,8,'#333',0);X.restore()}

// ---- craft ladder 2026-11-21 22:00 (lunch_look3) ----
// lunchbox3(x,y,s,o): kid's lunchbox, (x,y) = bottom centre. o.open 0..1 lifts + tilts the lid back;
// o.mould = fuzzy green sandwich inside, o.faces = tiny bacteria faces in the fuzz (o.hats = party hats), o.clean = empty + shine, o.col body colour, o.t time
function lunchbox3(x,y,s=1,o={}){const t=o.t||0,w=260,h=120,col=o.col||'#4fc3c8',op=C(o.open||0);X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 X.globalAlpha=.18;ell(0,6,w*.62,16,'#000',0);X.globalAlpha=1;
 if(op>0){rr(-w/2+8,-h-26,w-16,40,12,'#2e3b40',5);
  if(o.mould){X.save();X.beginPath();X.rect(-w/2,-h-260,w,260);X.clip();sandwich(-10,-h+6,1.15,{rot:-.08});
   for(let k=0;k<26;k++){const a=rnd(k+3)*6.28,rr2=rnd(k+11)*95,bx=-10+Math.cos(a)*rr2,by=-h-30+Math.sin(a)*rr2*.45-rnd(k+5)*30,br=14+rnd(k+7)*18+Math.sin(t*3+k)*2;circ(bx,by,br,k%3?'#8bc34a':'#c5e1a5',0)}
   if(o.faces){for(let k=0;k<5;k++){const bx=-90+k*45,by=-h-40-((k%2)*34)+Math.sin(t*6+k)*6;circ(bx,by,20,'#9ccc65',4);circ(bx-6,by-3,4,'#151515',0);circ(bx+6,by-3,4,'#151515',0);
     X.beginPath();X.arc(bx,by+4,7,0,Math.PI);X.strokeStyle='#151515';X.lineWidth=3;X.stroke();
     if(o.hats)path(()=>{X.moveTo(bx-13,by-14);X.lineTo(bx+13,by-14);X.lineTo(bx+2,by-48)},['#ff5a7a','#ffd23f','#5ab0ff','#b06aff','#4cd27a'][k],3)}}
   X.restore()}
  if(o.clean){X.save();X.globalAlpha=.7;line([[-w/2+30,-h-14],[-w/2+70,-h-2]],6,'#ffffff');X.restore()}}
 rr(-w/2,-h,w,h,26,col,7);rr(-w/2+18,-h+18,w-36,26,12,'rgba(255,255,255,.35)',0);rr(-40,-h-12,80,22,10,'#ff8a65',5);
 X.save();X.translate(-w/2+4,-h-4);X.rotate(-op*1.15);X.translate(0,-op*8);rr(-4,-34,w,36,16,col,7);rr(w/2-44,-50,80,20,10,'#2e3b40',5);X.restore();
 if(o.clean){X.save();X.globalAlpha=.8;line([[-w/2+28,-h+70],[-w/2+60,-h+30]],7,'#fff');X.restore()}
 X.restore()}
// schoolbag3(x,y,s,o): kid's school backpack, (x,y) = bottom centre; o.open 0..1 folds the top flap back;
// o.inner(fn) draws content inside the opening (local coords, opening top at y=-300); o.col
function schoolbag3(x,y,s=1,o={}){const col=o.col||'#7e57c2',op=C(o.open||0);X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.2;ell(0,8,170,20,'#000',0);X.globalAlpha=1;
 rr(-170,-320,340,320,60,col,8);rr(-120,-150,240,120,30,'rgba(0,0,0,.14)',6);rr(-60,-120,120,16,8,'#ffd23f',0);
 const flap=()=>{X.save();X.translate(0,-320);X.scale(1,1-op*1.6);rr(-176,-10,352,150,60,col,8);circ(0,110,14,'#151515',0);X.restore()};
 if(op>0){flap();rr(-140,-330,280,56,24,'#3a2a5a',6);
  const bk=['#ef5350','#42a5f5','#66bb6a'];for(let k=0;k<3;k++)rr(-120+k*70,-372+k*6,58,70,6,bk[k],5);
  if(o.inner){X.save();X.beginPath();X.rect(-200,-900,400,600);X.clip();o.inner();X.restore()}}
 if(op<=0)flap();
 X.restore()}
// craft ladder 2026-11-22 09:00: volcano3(x,y,s,o) school-project volcano, (x,y) = bottom centre on a table.
// o.sad=1: the 21:30 emergency build (cereal box, ketchup bottle taped upside down in it, toilet-roll crater, tape strips, one red drip; o.t animates the drip)
// default: the proper painted papier-mache cone on a green board with red lava streaks; o.erupt 0..1 bubbles foam out of the crater; o.t animates.
// tape3(x,y,s,rot): a roll of sticky tape (prop for hands). glueStick(x,y,s,rot).
function tape3(x,y,s=1,rot=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);circ(0,0,46,'#cfd8e3',7);circ(0,0,24,'#f4e6cc',6);X.globalAlpha=.6;rr(30,-10,70,20,4,'#e8eef5',0);X.globalAlpha=1;X.restore()}
function glueStick(x,y,s=1,rot=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);rr(-22,-110,44,110,10,'#7e57c2',6);rr(-22,-150,44,46,10,'#ffd23f',6);rr(-14,-40,28,12,4,'#fff',0);X.restore()}
function volcano3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);X.lineJoin='round';
 X.globalAlpha=.22;ell(0,6,o.sad?170:260,24,'#000',0);X.globalAlpha=1;
 if(o.sad){
  // ketchup bottle, upside down, sticking out of the box top
  X.save();X.rotate(.18);rr(-34,-430,68,170,22,'#e23b2e',7);rr(-20,-262,40,40,8,'#f4f4f4',6);rr(-26,-380,52,60,8,'#fff',0);X.fillStyle='#e23b2e';X.font="900 30px Inter";X.textAlign='center';X.fillText('K',0,-338);X.restore();
  // cereal box
  rr(-120,-300,240,300,10,'#f4c430',7);rr(-120,-210,240,64,0,'#e2503b',0);line([[-120,-210],[120,-210]],5,'#151515');line([[-120,-146],[120,-146]],5,'#151515');
  for(const [cx,cy] of [[-60,-80],[0,-60],[55,-95],[-25,-110],[40,-40]])circ(cx,cy,16,'#ffb347',5);
  // toilet roll crater on top
  X.save();X.translate(-60,-300);X.rotate(-.12);rr(-34,-90,68,90,6,'#d9a46a',6);ell(0,-90,34,11,'#8a5a2e',5);X.restore();
  // tape strips
  X.globalAlpha=.7;X.save();X.rotate(-.5);rr(-150,-200,150,26,4,'#e8eef5',4);X.restore();X.save();X.rotate(.45);rr(-20,-330,140,26,4,'#e8eef5',4);X.restore();X.globalAlpha=1;
  // one red drip down the box
  const d=(t*.35)%1;line([[30,-300],[30,-300+60*Math.min(1,d*1.6)]],12,'#e23b2e');if(d>.6)circ(30,-300+60+ (d-.6)*300,10,'#e23b2e',0);
 }else{
  rr(-250,-24,500,30,10,'#5fae4a',6);
  X.fillStyle='#8a5a3a';X.strokeStyle='#151515';X.lineWidth=8;X.beginPath();X.moveTo(-220,-20);X.quadraticCurveTo(-120,-140,-60,-330);X.lineTo(60,-330);X.quadraticCurveTo(120,-140,220,-20);X.closePath();X.fill();X.stroke();
  X.fillStyle='#a8754e';X.beginPath();X.moveTo(-150,-30);X.quadraticCurveTo(-80,-150,-40,-320);X.lineTo(-10,-320);X.quadraticCurveTo(-40,-150,-60,-30);X.closePath();X.fill();
  // lava streaks
  for(const [lx,len,w] of [[-30,180,26],[20,240,22],[45,120,18]]){X.fillStyle='#ff4a2e';X.beginPath();X.moveTo(lx-w/2,-330);X.quadraticCurveTo(lx-w/2+lx*.4,-330+len*.6,lx+lx*.5,-330+len);X.quadraticCurveTo(lx+w/2+lx*.5,-330+len*.5,lx+w/2,-330);X.closePath();X.fill();X.lineWidth=4;X.stroke()}
  ell(0,-332,62,16,'#3a2416',6);
  const e=C(o.erupt||0);if(e>0){for(let k=0;k<9;k++){const a=k/9*Math.PI*2+t*2,rr2=26+12*Math.sin(t*5+k);circ(Math.cos(a)*40*e,-350-30*e-Math.abs(Math.sin(a))*40*e+4*Math.sin(t*6+k),rr2*e,k%3?'#ffffff':'#ff7a5a',4)}}
  // little flag
  line([[150,-24],[150,-150]],6,'#151515');X.fillStyle='#ffd23f';X.beginPath();X.moveTo(150,-150);X.lineTo(220,-128);X.lineTo(150,-106);X.closePath();X.fill();X.lineWidth=5;X.stroke();
 }
 X.restore()}
// ---- craft ladder 2026-11-22 12:00 (hamster): pet-hamster kit ----
// hamster3(x,floorY,s,{t,cheeks 0..1,munch,eyes:'open'|'closed'|'wide',lid,look:[x,y],fat,seed}) chubby sitting hamster
function hamster3(x,y,s=1,o={}){const t=o.t||0,OUT='#151515',col=o.col||'#e9a557',fat=1+(o.fat||0)*.18,ch=C(o.cheeks||0),mu=o.munch?Math.abs(Math.sin(t*9))*.12:0;
 X.save();X.translate(x,y);X.scale(s,s);X.lineJoin='round';X.lineCap='round';
 X.globalAlpha=.22;ell(0,4,120*fat,16,'#000',0);X.globalAlpha=1;
 // feet
 ell(-48,-6,26,13,'#ffc2b8',5);ell(48,-6,26,13,'#ffc2b8',5);
 // body (pear) + belly
 ell(0,-95,105*fat,100,col,7);ell(0,-72,66*fat,68,'#fff4e2',0);
 const hg=X.createRadialGradient(-40,-150,10,0,-95,150);hg.addColorStop(0,'rgba(255,255,255,.28)');hg.addColorStop(1,'rgba(0,0,0,.10)');X.fillStyle=hg;X.beginPath();X.ellipse(0,-95,101*fat,96,0,0,7);X.fill();
 // head
 const hy=-205;
 for(const d of[-1,1]){ell(d*62,hy-70,30,30,col,6);ell(d*62,hy-68,17,17,'#ffb3c0',0)}
 ell(0,hy,98,82,col,7);
 // cheeks pouches (puff)
 const cr=26+ch*44+mu*40;for(const d of[-1,1]){ell(d*(70+ch*26),hy+30,cr,cr*.86,col,7);ell(d*(70+ch*26),hy+36,cr*.7,cr*.55,'#fff4e2',0)}
 ell(0,hy+30,50,36,'#fff4e2',0);
 // eyes
 const E=o.eyes||'open',lk=o.look||[0,0];
 for(const d of[-1,1]){const ex=d*38,ey=hy-12;
  if(E==='closed'){X.strokeStyle=OUT;X.lineWidth=7;X.beginPath();X.moveTo(ex-15,ey);X.quadraticCurveTo(ex,ey+11,ex+15,ey);X.stroke();continue}
  const R=E==='wide'?24:19;circ(ex,ey,R,OUT,0);circ(ex-6+lk[0]*5,ey-7+lk[1]*5,R*.36,'#fff',0);circ(ex+6,ey+6,R*.15,'#fff',0);
  if(o.lid){X.fillStyle=col;X.fillRect(ex-R-3,ey-R-3,2*R+6,(2*R+6)*o.lid);X.strokeStyle=OUT;X.lineWidth=5;X.beginPath();X.moveTo(ex-R,ey-R-3+(2*R+6)*o.lid);X.lineTo(ex+R,ey-R-3+(2*R+6)*o.lid);X.stroke()}}
 // nose + mouth + whiskers
 ell(0,hy+16,10,7,'#ff8fa3',3);X.strokeStyle=OUT;X.lineWidth=4;X.beginPath();X.moveTo(0,hy+23);X.lineTo(0,hy+31);X.moveTo(-12,hy+34);X.quadraticCurveTo(-6,hy+40,0,hy+31);X.quadraticCurveTo(6,hy+40,12,hy+34);X.stroke();
 X.strokeStyle='rgba(20,20,20,.55)';X.lineWidth=3;for(const d of[-1,1])for(let k=0;k<2;k++){X.beginPath();X.moveTo(d*40,hy+22+k*10);X.lineTo(d*(118+ch*30),hy+10+k*20);X.stroke()}
 // paws (holding a seed when munching)
 const py=hy+78-mu*30;ell(-22,py,16,13,'#ffc2b8',4);ell(22,py,16,13,'#ffc2b8',4);
 if(o.seed){X.save();X.translate(0,py-14);X.rotate(.3);ell(0,0,10,18,'#6b4a2a',4);X.strokeStyle='#f3e6c8';X.lineWidth=3;X.beginPath();X.moveTo(0,-12);X.lineTo(0,12);X.stroke();X.restore()}
 if(E==='closed'&&o.zz){X.save();for(let k=0;k<3;k++){const q=(t*.5+k/3)%1;X.globalAlpha=(1-q)*.9;txt('z',100+q*60+k*14,hy-80-q*140,52-q*14,'#6a7aa8',0)}X.restore()}
 X.restore()}
// cage3(x,floorY,s,{t,inner:fn,fill 0..1 bowl,wheel spin}) wire hamster cage with tray, bedding, wheel, bottle, bowl
function cage3(x,y,s=1,o={}){const t=o.t||0,W=300,H=330;X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.22;ell(0,8,W+30,24,'#000',0);X.globalAlpha=1;
 // back bars
 X.strokeStyle='rgba(120,130,150,.55)';X.lineWidth=5;for(let k=-W+20;k<W;k+=34){X.beginPath();X.moveTo(k,-70);X.lineTo(k,-H-60);X.stroke()}
 // wheel
 X.save();X.translate(170,-200);circ(0,0,92,null,0);X.strokeStyle='#5aa0e0';X.lineWidth=12;X.beginPath();X.arc(0,0,92,0,7);X.stroke();X.rotate((o.spin||0)*t*4);X.lineWidth=5;for(let k=0;k<8;k++){X.rotate(Math.PI/4);X.beginPath();X.moveTo(0,0);X.lineTo(92,0);X.stroke()}circ(0,0,14,'#3d7fc0',4);X.restore();X.strokeStyle='#3d7fc0';X.lineWidth=10;X.beginPath();X.moveTo(170,-200);X.lineTo(170,-80);X.stroke();
 // water bottle
 rr(-W+30,-H-20,46,150,18,'rgba(190,230,255,.75)',5);rr(-W+30,-H+50,46,80,18,'rgba(110,190,250,.8)',0);X.strokeStyle='#888';X.lineWidth=6;X.beginPath();X.moveTo(-W+53,-H+130);X.lineTo(-W+53,-H+170);X.stroke();
 // tray + bedding
 path(()=>{X.moveTo(-W,-90);X.lineTo(W,-90);X.lineTo(W-14,0);X.lineTo(-W+14,0);X.closePath()},'#4fc3c8',7);
 X.fillStyle='#f3dca0';X.beginPath();X.moveTo(-W+10,-88);for(let k=0;k<=24;k++)X.lineTo(-W+10+k*(2*W-20)/24,-96-((k*37)%11));X.lineTo(W-10,-88);X.fill();
 // bowl
 X.save();X.translate(-130,-92);path(()=>{X.moveTo(-60,-34);X.lineTo(60,-34);X.lineTo(46,0);X.lineTo(-46,0);X.closePath()},'#ffb02e',6);ell(0,-34,60,12,o.fill>0?'#a0703a':'#d98a12',5);
 if(o.fill>0)for(let k=0;k<10;k++)ell(-44+k*10,-38-((k*7)%3)*5*o.fill,8,6,k%2?'#6b4a2a':'#e0b060',2);X.restore();
 if(o.inner&&!o.front)o.inner();
 // front bars + roof
 X.strokeStyle='#8a94a8';X.lineWidth=6;for(let k=-W+4;k<=W;k+=42){X.beginPath();X.moveTo(k,-90);X.lineTo(k,-H-40);X.stroke()}
 X.beginPath();X.moveTo(-W,-H-40);X.quadraticCurveTo(0,-H-130,W,-H-40);X.lineWidth=10;X.stroke();X.lineWidth=6;X.beginPath();X.moveTo(-W,-180);X.lineTo(W,-180);X.stroke();
 X.beginPath();X.moveTo(-40,-H-115);X.quadraticCurveTo(0,-H-170,40,-H-115);X.lineWidth=8;X.stroke();
 if(o.inner&&o.front)o.inner();
 X.restore()}
// hfood(x,y,s,rot,{pour}) bag of hamster food
function hfood(x,y,s=1,rot=0,o={}){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);
 path(()=>{X.moveTo(-58,-90);X.lineTo(58,-90);X.lineTo(68,90);X.lineTo(-68,90);X.closePath()},'#ffd23f',6);rr(-62,-106,124,22,4,'#f0b41a',5);
 circ(0,-10,42,'#fff',0);txt('🐹',0,2,48,'#fff',0,'400 ');txt('FOOD',0,62,24,'#6b4a2a',0);X.restore()}

// craft ladder 2026-11-22 14:00 (mugs_look3)
// mug3(x,y,s,o): one mug standing on a surface at y (bottom centre); o.col body colour, o.stain tea ring, o.fuzz 0..1 green mould poking out, o.face (mould gets eyes), o.t
function mug3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);const c=o.col||'#ffffff';
 X.globalAlpha=.2;ell(0,4,52,10,'#000',0);X.globalAlpha=1;
 X.lineWidth=8;X.strokeStyle='#151515';X.beginPath();X.arc(46,-52,22,-1.25,1.25);X.stroke();X.lineWidth=4;X.strokeStyle=c;X.beginPath();X.arc(46,-52,22,-1.25,1.25);X.stroke();
 rr(-44,-100,88,100,14,c,6);ell(0,-100,44,11,'#3a2a1c',5);
 if(o.stain){X.globalAlpha=.45;line([[-36,-74],[36,-74]],6,'#8a5a2a');X.globalAlpha=1}
 if(o.stripe)rr(-44,-64,88,16,0,o.stripe,0);
 const f=C(o.fuzz||0);if(f>0){for(let k=0;k<9;k++){const a=k/8*Math.PI,rx=Math.cos(a)*38,bob=Math.sin(t*3+k)*4;circ(rx*.9,-104-Math.sin(a)*28*f-bob,(16+8*(k%3))*f,k%2?'#8fcf5a':'#6db03f',4)}
  circ(0,-130*f-6,26*f,'#9bd86a',4);
  if(o.face&&f>.6){circ(-12,-136,7,'#fff',3);circ(12,-136,7,'#fff',3);circ(-11,-135,3,'#151515',0);circ(13,-135,3,'#151515',0);X.lineWidth=4;X.strokeStyle='#151515';X.beginPath();X.arc(0,-124,8,.2,Math.PI-.2);X.stroke()}}
 X.restore()}
// mugpile3(x,y,s,o): a wobbling tower/pile of dirty mugs on a desk at y; o.t, o.mould (index of the mouldy mug, -1 none), o.wob wobble amount
function mugpile3(x,y,s=1,o={}){const t=o.t||0,wb=(o.wob==null?1:o.wob)*Math.sin(t*3.2)*.025;X.save();X.translate(x,y);X.scale(s,s);
 const cols=['#ffffff','#ffd23f','#5a8fe8','#ff7a6a','#7bc86c','#c77ddb','#f2a24c','#ffffff','#4fc3c9'];
 const pos=[[-150,0],[-50,0],[50,0],[150,0],[-100,-104],[0,-104],[100,-104],[-50,-208],[50,-208]];
 pos.forEach(([px,py],k)=>{X.save();X.rotate(wb*(1-py/300));mug3(px,py,1,{col:cols[k],stain:1,stripe:k%3==1?'rgba(0,0,0,.12)':null,fuzz:k===o.mould?1:0,face:k===o.mould&&o.face,t,rot:(k%2?-.04:.05)});X.restore()});
 X.restore()}
// cupboard3(x,y,s,o): wall cupboard, top at y; o.open 0..1 door swing, o.full mugs on the shelves
function cupboard3(x,y,s=1,o={}){const op=C(o.open==null?1:o.open);X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.18;rr(-210,14,440,440,14,'#000',0);X.globalAlpha=1;
 rr(-220,0,440,440,14,'#f3ecdf',7);rr(-196,24,392,392,8,'#d9c7a8',4);line([[-196,220],[196,220]],8,'#b89a72');
 if(o.full){const cl=['#ffd23f','#5a8fe8','#ff7a6a','#7bc86c','#c77ddb','#4fc3c9','#f2a24c','#ffffff'];for(let r=0;r<2;r++)for(let k=0;k<4;k++)mug3(-138+k*92,212+r*196,.62,{col:cl[r*4+k]})}
 else{X.globalAlpha=.35;for(let k=0;k<3;k++){ell(-120+k*120,214,30,6,'#8a7050',0);ell(-120+k*120,410,30,6,'#8a7050',0)}X.globalAlpha=1}
 // door: hinged on the right edge, swings open toward the viewer
 const dw=440*(1-op*.86);path(()=>{X.moveTo(220,0);X.lineTo(220-dw,-op*30);X.lineTo(220-dw,440+op*30);X.lineTo(220,440)},'#efe3cc',7);
 if(op<.95)circ(220-dw*.88,230,10,'#b89a72',4);
 X.restore()}

// ---- craft ladder 2026-11-22 16:00: gym kit ----
// sock3(x,y,s,{t,stand,clean,rot}) tube sock, (x,y)=floor point under the heel. stand = stiff and upright, wobbling on its own (+ flies)
function sock3(x,y,s=1,o={}){const t=o.t||0,cl=o.clean;X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.2;ell(10,4,90,12,'#000',0);X.globalAlpha=1;
 X.rotate((o.rot||0)+(o.stand?Math.sin(t*3.1)*.06:0));X.lineJoin='round';
 const body=cl?'#ffffff':'#e6dcc2',str=cl?'#4a8fe0':'#a99a74';
 path(()=>{X.moveTo(-40,-260);X.lineTo(40,-260);X.lineTo(44,-60);X.quadraticCurveTo(50,-30,90,-28);X.quadraticCurveTo(140,-24,140,0);X.lineTo(-30,0);X.quadraticCurveTo(-46,0,-46,-30);X.closePath()},body,7);
 rr(-48,-275,96,36,12,body,7);line([[-42,-225],[42,-225]],9,str);line([[-42,-200],[42,-200]],9,str);
 if(!cl){X.globalAlpha=.35;ell(70,-12,40,12,'#7a6a3a',0);ell(-10,-120,20,30,'#9a8a5a',0);X.globalAlpha=1;
  if(o.stand)for(let k=0;k<3;k++){const a=t*4+k*2.1;const fx=Math.cos(a)*90,fy=-300+Math.sin(a*1.3)*40;circ(fx,fy,7,'#151515',0);X.globalAlpha=.6;ell(fx-6,fy-8,7,4,'#cfe6ff',0);ell(fx+6,fy-8,7,4,'#cfe6ff',0);X.globalAlpha=1}}
 X.restore()}
// gymbag3(x,y,s,{open,stink,clean,t}) duffel gym bag, (x,y)=floor point under its centre
function gymbag3(x,y,s=1,o={}){const t=o.t||0,op=C(o.open||0),cl=o.clean;X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.22;ell(0,6,250,24,'#000',0);X.globalAlpha=1;X.lineJoin='round';
 const c=cl?'#2fa8a0':'#2b7f78',c2=cl?'#23877f':'#1f625c';
 // handles
 X.strokeStyle='#151515';X.lineWidth=20;X.lineCap='round';X.beginPath();X.moveTo(-90,-200);X.quadraticCurveTo(0,-330,90,-200);X.stroke();X.strokeStyle='#333c48';X.lineWidth=12;X.stroke();
 rr(-230,-215,460,215,100,c,8);
 X.fillStyle=c2;X.beginPath();X.roundRect(-230,-80,460,80,[0,0,100,100]);X.fill();
 ell(-205,-108,40,90,c2,7);ell(205,-108,40,90,c2,7);
 // white stripe + logo dot
 line([[-150,-60],[150,-60]],10,'rgba(255,255,255,.75)');circ(0,-130,22,'#fff',5);
 if(op>0){X.fillStyle='#1a1a1a';X.beginPath();X.ellipse(0,-212,160*op,34*op+4,0,0,7);X.fill();X.lineWidth=7;X.strokeStyle='#151515';X.stroke();
  // a sock + a shirt poking out
  X.save();X.translate(-50,-215);X.rotate(-.5-op*.3+Math.sin(t*3)*.05);rr(-20,-110*op,40,110*op,14,'#e6dcc2',6);X.restore();
  X.save();X.translate(60,-218);X.rotate(.4);rr(-40,-70*op,80,70*op,18,'#e86a5a',6);X.restore()}
 else{X.setLineDash([10,8]);line([[-160,-212],[160,-212]],5,'#e8c15a');X.setLineDash([])}
 if(cl){X.globalAlpha=.6;ell(-120,-160,40,14,'#ffffff',0);X.globalAlpha=1}
 X.restore()}
// craft ladder 2026-11-22 (Black Friday): headphones3(x,y,s,o) over-ear headphones, centred on a head (cups at ±160*s: worn = pass head centre + 0.95*char scale) or as a product; o.col/col2, o.rot
function headphones3(x,y,s=1,o={}){const col=o.col||'#ff5a7a',c2=o.col2||'#c23a5a';X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);X.lineCap='round';
 X.strokeStyle='#151515';X.lineWidth=40;X.beginPath();X.arc(0,0,150,Math.PI*1.08,Math.PI*1.92);X.stroke();X.strokeStyle='#2b2f3a';X.lineWidth=26;X.stroke();
 X.strokeStyle=col;X.lineWidth=12;X.beginPath();X.arc(0,0,150,Math.PI*1.28,Math.PI*1.72);X.stroke();
 for(const d of[-1,1]){rr(d*146-26,-46,52,80,20,'#2b2f3a',7);ell(d*162,22,50,76,col,8);ell(d*154,22,26,48,c2,0);X.globalAlpha=.5;ell(d*172,0,10,26,'#fff',0);X.globalAlpha=1}
 X.restore()}
// cobweb in a corner: cx,cy corner, r size, a0..a1 angle range
function cobweb(cx,cy,r,a0,a1,a=1){X.save();X.globalAlpha=.75*a;X.strokeStyle='#f4f6fa';X.lineWidth=3.5;X.lineCap='round';const n=6;
 for(let i=0;i<=n;i++){const an=a0+(a1-a0)*i/n;X.beginPath();X.moveTo(cx,cy);X.lineTo(cx+Math.cos(an)*r,cy+Math.sin(an)*r);X.stroke()}
 for(let k=1;k<=4;k++){const rk=r*k/4.4;X.beginPath();for(let i=0;i<=n;i++){const an=a0+(a1-a0)*i/n,pr=rk*(i%2?.86:1);const px=cx+Math.cos(an)*pr,py=cy+Math.sin(an)*pr;i?X.quadraticCurveTo(cx+Math.cos(an-(a1-a0)/n/2)*pr*.8,cy+Math.sin(an-(a1-a0)/n/2)*pr*.8,px,py):X.moveTo(px,py)}X.stroke()}X.restore()}
// cart3(x,y,s,o): wire shopping cart as a concept character. o.face ('smug'|'happy'), o.look [x,y], o.web (0..1 cobwebs + dangling spider), o.item() draws contents (local coords, basket interior y -460..-130), o.tag {p:0..1 flip progress, from, to, sub1, sub2}
function cart3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);X.lineJoin='round';X.lineCap='round';
 X.globalAlpha=.22;ell(0,8,300,26,'#000',0);X.globalAlpha=1;
 line([[-240,-90],[230,-90]],18,'#151515');line([[-236,-90],[-200,-40]],14,'#151515');line([[226,-90],[190,-40]],14,'#151515');
 for(const wx of[-200,190]){circ(wx,-34,36,'#2b2f3a',8);circ(wx,-34,12,'#9aa3ad',0)}
 const bk=()=>{X.moveTo(-300,-470);X.lineTo(300,-470);X.lineTo(240,-120);X.lineTo(-240,-120);X.closePath()};
 X.save();X.beginPath();bk();X.clip();X.fillStyle='rgba(60,70,90,.25)';X.fillRect(-320,-480,640,380);X.restore();
 if(o.item)o.item();
 X.save();X.beginPath();bk();X.clip();X.strokeStyle='#9aa6b4';X.lineWidth=7;for(let i=-6;i<=6;i++){X.beginPath();X.moveTo(i*50,-480);X.lineTo(i*40,-110);X.stroke()}for(let j=0;j<6;j++){const yy=-415+j*58;X.beginPath();X.moveTo(-320,yy);X.lineTo(320,yy);X.stroke()}X.restore();
 path(bk,null,12);rr(-316,-494,632,32,14,'#c8d0da',8);
 line([[296,-478],[372,-566]],18,'#151515');rr(344,-610,46,96,18,'#e8503a',7);
 if(o.face){const lk=o.look||[0,0],sm_=o.face=='smug';for(const d of[-1,1]){const ex=d*95,ey=-268;ell(ex,ey,62,70,'#fff',7);circ(ex+lk[0]*18,ey+lk[1]*16+8,26,'#151515',0);circ(ex+lk[0]*18-8,ey+lk[1]*16,8,'#fff',0);
   if(sm_){X.save();X.beginPath();X.ellipse(ex,ey,62,70,0,0,7);X.clip();X.fillStyle='#c8d0da';X.fillRect(ex-70,ey-80,140,62);X.restore();path(()=>X.ellipse(ex,ey,62,70,0,0,7),null,7);line([[ex-50,ey-20],[ex+50,ey-20]],8,'#151515')}
   {const by=ey-100-(sm_&&d>0?26:0);line([[ex-48,by+(sm_&&d>0?10:0)],[ex+48,by-(sm_&&d>0?0:0)]],16,'#151515')}}
  X.lineWidth=12;X.strokeStyle='#151515';X.beginPath();if(sm_){X.moveTo(-60,-170);X.quadraticCurveTo(20,-148,80,-188)}else{X.moveTo(-70,-182);X.quadraticCurveTo(0,-132,70,-182)}X.stroke()}
 if(o.web>0){const a=C(o.web);cobweb(-300,-470,170,0,Math.PI/2*.95,a);cobweb(300,-470,140,Math.PI/2*1.05,Math.PI,a);cobweb(240,-120,110,Math.PI,Math.PI*1.45,a);
  const sw=Math.sin(t*1.6)*.12,L=200+Math.sin(t*1.1)*20;X.save();X.translate(228,-490);X.rotate(sw);X.globalAlpha=a;line([[0,0],[0,L]],3,'#f4f6fa');circ(0,L+16,16,'#151515',0);for(const d of[-1,1])for(let k=0;k<3;k++)line([[0,L+14],[d*24,L+4+k*12],[d*30,L+14+k*14]],3.5,'#151515');circ(-5,L+12,3.5,'#fff',0);circ(5,L+12,3.5,'#fff',0);X.restore()}
 if(o.tag){const g=o.tag,p=C(g.p||0),sx=Math.abs(Math.cos(p*Math.PI)),back=p>.5,sw=Math.sin(t*2.2)*.06;X.save();X.translate(-250,-470);line([[0,0],[-30,110]],4,'#151515');X.translate(-30,110);X.rotate(-.12+sw);X.scale(Math.max(.02,sx),1);
  path(()=>{X.moveTo(-90,0);X.lineTo(90,0);X.lineTo(90,170);X.lineTo(-90,170);X.closePath()},back?'#ff3b4e':'#ffd23f',7);circ(0,24,9,'#fff',4);
  txt(back?g.to:g.from,0,90,58,back?'#fff':'#151515',0,'900 ');txt(back?(g.sub2||''):(g.sub1||''),0,140,22,back?'#ffe2e5':'#151515',0,'800 ');X.restore()}
 X.restore()}
// craft ladder 2026-11-22 20:00: checkin(t,{dawn}) airport check-in hall (big windows with dawn/morning sky + a plane, DEPARTURES board, queue posts);
// checkdesk(x,y,s,{n}) check-in counter (draw AFTER the agent, BEFORE the passenger); passport3(x,y,s,{open,rot,ring}) burgundy passport, open = data page with expiry line (ring = red circle on the date);
// bpass(x,y,s,{rot}) boarding pass
function checkin(t,o={}){const d=o.dawn;const g=X.createLinearGradient(0,-200,0,1250);g.addColorStop(0,d?'#c3c9d6':'#eef1f5');g.addColorStop(1,d?'#a5aec0':'#d6dce4');X.fillStyle=g;X.fillRect(-3000,-3000,8000,4300);
 X.save();X.beginPath();X.rect(-200,330,1480,640);X.clip();const sk=X.createLinearGradient(0,330,0,970);if(d){sk.addColorStop(0,'#1d2448');sk.addColorStop(.7,'#5b4f7a');sk.addColorStop(1,'#f0956b')}else{sk.addColorStop(0,'#7cc3f0');sk.addColorStop(1,'#d8f0ff')}X.fillStyle=sk;X.fillRect(-200,330,1480,640);
 if(d){for(let i=0;i<24;i++){X.globalAlpha=.3+.5*Math.abs(Math.sin(t*1.5+i));circ(-150+rnd(i)*1400,350+rnd(i+7)*250,2+rnd(i+3)*2,'#fff',0)}X.globalAlpha=1}else{psun(860,520,80,t);pclouds(t,560,'#ffffff','#e3eef8',3,2)}
 // parked plane silhouette
 X.save();X.translate(lerp(380,420,(t*.02)%1),860);X.fillStyle=d?'#2c3350':'#f7f9fc';X.strokeStyle=d?'#1a1f36':'#9aa7b8';X.lineWidth=5;X.beginPath();X.ellipse(0,0,330,46,0,0,7);X.fill();X.stroke();
 X.beginPath();X.moveTo(-60,10);X.lineTo(-170,110);X.lineTo(-110,110);X.lineTo(40,10);X.closePath();X.fill();X.stroke();X.beginPath();X.moveTo(-270,-20);X.lineTo(-330,-130);X.lineTo(-280,-130);X.lineTo(-210,-30);X.closePath();X.fill();X.stroke();
 for(let k=-4;k<=5;k++)circ(k*44,-8,8,d?'#ffd27a':'#7ea6d8',0);X.restore();
 X.fillStyle=d?'#232a44':'#9aa3ae';X.fillRect(-200,905,1480,70);X.restore();
 X.fillStyle=d?'#cfd5df':'#f4f6f9';for(let k=0;k<6;k++)X.fillRect(-200+k*300,330,18,640);X.fillRect(-200,320,1480,20);X.fillRect(-200,962,1480,24);
 const fg=X.createLinearGradient(0,980,0,2000);fg.addColorStop(0,d?'#aab2bf':'#e4e7ec');fg.addColorStop(1,d?'#8c95a3':'#c6ccd5');X.fillStyle=fg;X.fillRect(-3000,980,8000,3000);X.strokeStyle='rgba(0,0,0,.06)';X.lineWidth=3;for(let k=-8;k<=8;k++){X.beginPath();X.moveTo(540+k*50,980);X.lineTo(540+k*300,2000);X.stroke()}
 if(o.warm)glow(540,640,800,'255,220,160',.35);if(d)glow(540,900,700,'255,160,120',.18)}
function checkdesk(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);gshadow(0,6,360,.3);
 rr(-340,-400,680,400,18,'#f2f4f7',7);rr(-340,-400,680,70,18,'#1f6fe5',0);rr(-340,-400,680,400,18,'transparent',7);
 txt('✈ CHECK-IN '+(o.n||'12'),0,-364,40,'#fff',0,'900 ');rr(-300,-300,600,250,12,'rgba(31,111,229,.08)',0);
 rr(-370,-430,740,40,12,'#c9d1dc',6);// lip
 if(o.screen!==0){X.save();X.translate(150,-430);X.rotate(-.08);rr(-70,-110,140,100,10,'#2e3440',5);rr(-60,-100,120,80,6,o.ok?'#25d366':o.no?'#ff5a64':'#7ea6d8',0);X.restore()}
 X.restore()}
function passport3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);X.shadowColor='rgba(0,0,0,.28)';X.shadowBlur=18;X.shadowOffsetY=8;
 if(!o.open){rr(-120,-170,240,340,18,'#7a1f2b',7);X.shadowColor='transparent';circ(0,-30,52,'transparent',0);X.strokeStyle='#e8c66a';X.lineWidth=6;X.beginPath();X.arc(0,-30,50,0,7);X.stroke();txt('★',0,-30,54,'#e8c66a',0,'400 ');txt('PASSPORT',0,90,34,'#e8c66a',0,'900 ');rr(-40,120,80,24,6,'#e8c66a',0)}
 else{rr(-330,-230,660,460,22,'#7a1f2b',7);X.shadowColor='transparent';rr(-312,-212,300,424,12,'#f3e6ef',0);rr(12,-212,300,424,12,'#eef2ff',0);
  rr(-282,-170,130,160,10,'#d9dde6',4);circ(-217,-110,34,'#fff',5);path(()=>{X.moveTo(-262,-14);X.quadraticCurveTo(-217,-80,-172,-14)},'#fff',5);
  for(let k=0;k<4;k++)rr(-130,-170+k*44,100,16,6,'rgba(60,60,90,.25)',0);
  txt('PASSPORT',162,-170,30,'#7a1f2b',0,'900 ');txt('EXPIRES',162,-60,30,'#5b6070',0,'800 ');txt(o.date||'14 MAR 2027',162,-8,40,o.ring?'#d62d3a':'#1b1f2a',0,'900 ');
  for(let k=0;k<3;k++)rr(40,70+k*36,240,14,6,'rgba(60,60,90,.18)',0);
  if(o.ring){const p=C(o.ring);X.strokeStyle='#ff3b4a';X.lineWidth=9;X.beginPath();X.ellipse(162,-12,150,52,-.05,-1.6,-1.6+p*6.5);X.stroke()}}
 X.restore()}
function bpass(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);X.shadowColor='rgba(0,0,0,.25)';X.shadowBlur=14;rr(-150,-70,300,140,14,'#ffffff',5);X.shadowColor='transparent';rr(-150,-70,300,40,14,'#1f6fe5',0);txt('BOARDING ✈',0,-50,24,'#fff',0,'900 ');
 for(let k=0;k<12;k++)X.fillRect(40+k*8,-8,k%3?3:6,60);X.fillStyle='#333';rr(-130,-10,140,16,6,'rgba(0,0,0,.25)',0);rr(-130,20,100,16,6,'rgba(0,0,0,.18)',0);X.restore()}

// ---- craft ladder 2026-11-22 22:00 (week_look3): monday3() = 'Monday' as a concept character ----
// monday3(x,floorY,s,o): grey-violet sm() wearing a tear-off calendar page on its head (red band 'MON', big date).
// o passes through to sm (eyes, brow, mouth, arms...); o.day text (default 'MON'), o.num (default '23'), o.tiny:1 softens it (rounder smile, pastel).
function monday3(x,y,s=1,o={}){const tiny=o.tiny;const base=Object.assign({col:tiny?'#c9c3e6':'#8f8aa8',limb:'#3a3550',out:'#2a2540',lid:tiny?0:.35,brow:tiny?'up':'smug',mouth:tiny?'smile':'smirk'},o);
 sm(x,y,s,base);const hy=y-767*s;X.save();X.translate(x,hy-150*s);X.rotate(Math.sin((o.t||0)*2)*.05);X.scale(s,s);
 X.shadowColor='rgba(0,0,0,.25)';X.shadowBlur=12;rr(-78,-120,156,140,16,'#fffdf8',6);X.shadowColor='transparent';
 X.save();X.beginPath();X.roundRect(-78,-120,156,140,16);X.clip();X.fillStyle='#e0453a';X.fillRect(-80,-122,160,44);X.restore();
 X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.roundRect(-78,-120,156,140,16);X.stroke();
 for(const k of[-40,0,40])circ(k,-122,7,'#555',0);
 txt(o.day||'MON',0,-98,30,'#fff',0,'900 ');txt(o.num||'23',0,-28,62,'#222',0,'900 ');X.restore()}
// craft ladder 2026-11-23 09:00: libbook3(x,y,s,o) a library book seen from the front, (x,y) = centre; o.rot, o.chew=1 bites out of the top-right corner
// (scalloped edge + tooth dents + paper showing), o.col cover colour, o.drool=1 two drool drops, o.t. Library sticker with barcode + spine label.
// dogbed3(x,y,s,o) round plush dog bed, (x,y) = floor contact centre; o.col rim colour, o.front=1 draws only the front rim (call after the dog to tuck it in).
function libbook3(x,y,s=1,o={}){const col=o.col||'#e0533d',OUT='#151515',W=200,H=260,ch=o.chew?1:0;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);X.lineJoin='round';
 // pages block (behind, offset)
 rr(-W/2+14,-H/2+10,W,H,10,'#fbf6ea',7);for(let k=1;k<4;k++)line([[W/2+14-2,-H/2+18+k*6],[W/2+10,H/2+4-k*6]],2,'#d8cdb4');
 // cover with optional bitten corner
 X.beginPath();X.moveTo(-W/2,-H/2+12);X.quadraticCurveTo(-W/2,-H/2,-W/2+12,-H/2);
 if(ch){X.lineTo(W/2-78,-H/2);X.arc(W/2-58,-H/2,20,Math.PI,0,true);X.arc(W/2-22,-H/2+8,18,Math.PI*1.1,Math.PI*.45,true);X.arc(W/2,-H/2+46,20,Math.PI*1.3,Math.PI*.5,true);X.lineTo(W/2,H/2-12)}
 else{X.lineTo(W/2-12,-H/2);X.quadraticCurveTo(W/2,-H/2,W/2,-H/2+12);X.lineTo(W/2,H/2-12)}
 X.quadraticCurveTo(W/2,H/2,W/2-12,H/2);X.lineTo(-W/2+12,H/2);X.quadraticCurveTo(-W/2,H/2,-W/2,H/2-12);X.closePath();
 X.fillStyle=col;X.fill();X.strokeStyle=OUT;X.lineWidth=7;X.stroke();
 X.save();X.clip();X.fillStyle='rgba(0,0,0,.16)';X.fillRect(-W/2,-H/2,26,H);const g=X.createLinearGradient(-W/2,-H/2,W/2,H/2);g.addColorStop(0,'rgba(255,255,255,.28)');g.addColorStop(.6,'rgba(255,255,255,0)');X.fillStyle=g;X.fillRect(-W/2,-H/2,W,H);X.restore();
 // title lines + a little star
 rr(-60,-86,130,16,8,'#fff3c4',0);rr(-50,-58,110,12,6,'rgba(255,243,196,.75)',0);
 X.save();X.translate(6,-6);X.fillStyle='#ffd23f';X.strokeStyle=OUT;X.lineWidth=4;X.beginPath();for(let k=0;k<10;k++){const a=k/10*Math.PI*2-Math.PI/2,rad=k%2?14:32;X.lineTo(Math.cos(a)*rad,Math.sin(a)*rad)}X.closePath();X.fill();X.stroke();X.restore();
 // library sticker with barcode
 rr(-62,52,124,64,8,'#fff',5);X.fillStyle='#151515';for(let k=0;k<16;k++)X.fillRect(-50+k*6.3,62,k%3?3:5,34);
 rr(-W/2+2,H/2-58,24,40,4,'#ffffff',3);
 if(ch){for(const [dx,dy] of[[W/2-62,-H/2+22],[W/2-30,-H/2+30],[W/2-14,-H/2+60]])ell(dx,dy,5,7,'rgba(0,0,0,.35)',0)}
 if(o.drool){const t=o.t||0;for(let k=0;k<2;k++){const ph=(t*.9+k*.5)%1;X.globalAlpha=1-ph;ell(W/2-40+k*26,-H/2+8+ph*70,7,11,'#9fdcff',3);X.globalAlpha=1}}
 X.restore()}
function dogbed3(x,y,s=1,o={}){const col=o.col||'#7e57c2',OUT='#151515';X.save();X.translate(x,y);X.scale(s,s);
 if(!o.front){X.save();X.globalAlpha=.22;ell(0,10,300,40,'#000',0);X.restore();
  ell(0,-60,290,95,col,8);ell(0,-70,230,62,'#efe3cf',6);for(let k=-2;k<=2;k++)line([[k*70-20,-92],[k*70+20,-92]],4,'rgba(0,0,0,.08)')}
 else{X.beginPath();X.ellipse(0,-60,290,95,0,0.08,Math.PI-.08);X.lineTo(-230,-50);X.ellipse(0,-50,232,40,0,Math.PI,0,true);X.closePath();X.fillStyle=col;X.fill();X.strokeStyle=OUT;X.lineWidth=8;X.stroke();
  X.globalAlpha=.25;X.fillStyle='#fff';X.beginPath();X.ellipse(-120,-30,60,12,-.15,0,7);X.fill();X.globalAlpha=1}
 X.restore()}

// craft ladder 2026-11-23: jumper3(x,y,s,o) = a loose school jumper prop (x,y = neckline centre), o.col, o.rot, o.tag (white name tag), o.drape (sleeves hang down 0..1)
function jumper3(x,y,s=1,o={}){const c=o.col||'#2f4f8a',d=o.drape==null?.4:o.drape;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);X.lineJoin='round';X.lineCap='round';
 const sl=(f)=>{X.save();X.scale(f,1);X.strokeStyle='#151515';X.lineWidth=58;X.beginPath();X.moveTo(70,30);X.quadraticCurveTo(170,40+d*40,180+(-d*40),110+d*150);X.stroke();X.strokeStyle=c;X.lineWidth=46;X.stroke();X.fillStyle='rgba(0,0,0,.25)';X.beginPath();X.arc(180-d*40,110+d*150,23,0,7);X.fill();X.restore()};sl(1);sl(-1);
 path(()=>{X.moveTo(-95,0);X.lineTo(95,0);X.lineTo(105,230);X.lineTo(-105,230);X.closePath()},c,7);
 rr(-105,200,210,32,6,'rgba(0,0,0,.2)',0);for(let k=-4;k<=4;k++)line([[k*22,204],[k*22,228]],3,'rgba(0,0,0,.25)');
 path(()=>{X.moveTo(-48,-2);X.lineTo(0,80);X.lineTo(48,-2)},'#ffffff',6);
 if(o.tag){rr(-36,20,72,36,6,'#ffffff',4);line([[-22,34],[22,34]],4,'#e2508a');line([[-22,44],[10,44]],3,'#9aa0aa')}
 X.restore()}
// lostbox3(x,y,s,o) = school lost-property crate overflowing with navy jumpers; (x,y) = bottom centre; o.n = jumpers on the pile (grows the heap), o.t
function lostbox3(x,y,s=1,o={}){const n=o.n==null?8:o.n,t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.22;ell(0,8,330,30,'#000',0);X.globalAlpha=1;
 rr(-300,-300,600,300,26,'#3f8fd9',8);
 const cols=['#2f4f8a','#26406f','#34558f','#2b4a80','#3a5d99','#2f4f8a','#22396a','#33528c'];
 X.save();X.beginPath();X.rect(-420,-900,840,620);X.clip();
 // the heap: older jumpers lower, newer on top
 const spots=[[-180,-300,.7,-.3],[150,-300,.7,.35],[0,-320,.75,.05],[-120,-380,.7,.5],[120,-390,.72,-.45],[-30,-440,.74,.2],[90,-500,.68,-.15],[-110,-520,.7,.35],[20,-580,.72,-.05],[-60,-640,.66,.4]];
 for(let i=0;i<Math.min(n,spots.length);i++){const[sx,sy,ss,rot]=spots[i];jumper3(sx,sy-120,ss,{col:cols[i%cols.length],rot,tag:i%3===0,drape:.7})}
 // odd ones out: a trainer + a water bottle
 X.restore();
 X.save();X.translate(230,-330);X.rotate(.4);rr(-26,-110,52,120,14,'#ff7a5a',5);rr(-18,-130,36,26,8,'#2e3b40',4);X.restore();
 X.save();X.translate(-250,-310);X.rotate(-.2);ell(0,0,70,30,'#f5f5f5',6);rr(-70,-8,140,20,8,'#e86a5a',0);X.restore();
 rr(-300,-300,600,300,26,'#3f8fd9',8);rr(-300,-300,600,46,18,'#5aa6ea',6);
 for(const hx of[-170,170])rr(hx-60,-200,120,40,20,'#2b6fb0',5);
 X.restore()}

// ---------- craft ladder 2026-11-23 14:00: city bus stop kit ----------
// street3(t,{dusk}) side-view city street: painted sky, blurred skyline, road band, kerb, pavement. busstop3(x,y,s,{eta,dusk}) glass shelter with a roof, LED board and bench.
// bus3(x,y,s,{door,t}) side-view city bus (y = road line), doors open with door 0..1. drybag3(x,y,s) dry-cleaning bag on a hanger.
function street3(t,o={}){const d=o.dusk?1:0;
 if(d){psky('#3b3f7a','#d9779a','#ffc58a',1000);psun(800,880,120,t)}else{psky('#8fd0ff','#cfeaff','#fff3dc',1000);psun(880,260,85,t)}
 pclouds(t,300,d?'#ffd6c8':'#fbfbff',d?'#e6a3b5':'#d9e2f0');
 pblur(3,()=>{const cols=d?['#6d5f8f','#7d6a96','#5d5480','#8a6f92']:['#c9d6e6','#b5c5da','#d9cdbd','#c3b8cf'];
  for(let k=0;k<8;k++){const x=-120+k*170,h=380+rnd(k+3)*360;rr(x,1000-h,150,h+20,6,cols[k%4],0);
   for(let r=0;r<h/90-1;r++)for(let c=0;c<2;c++)rr(x+28+c*60,1000-h+40+r*90,36,46,4,d?(rnd(k*9+r*3+c)>.45?'#ffd98a':'#4a4470'):'rgba(255,255,255,.55)',0)}});
 X.fillStyle=d?'#4f4a63':'#7d858d';X.fillRect(-3000,1000,8000,330);
 X.fillStyle='rgba(255,255,255,.75)';for(let k=0;k<7;k++)X.fillRect(-60+k*190,1150,110,14);
 X.fillStyle=d?'#8a8296':'#c9c4ba';X.fillRect(-3000,1330,8000,40);
 const g=X.createLinearGradient(0,1370,0,1920);g.addColorStop(0,d?'#a89aa6':'#ddd6ca');g.addColorStop(1,d?'#7d7186':'#bdb3a4');X.fillStyle=g;X.fillRect(-3000,1370,8000,700);
 X.strokeStyle='rgba(0,0,0,.08)';X.lineWidth=3;for(let k=0;k<9;k++){X.beginPath();X.moveTo(-100+k*160,1370);X.lineTo(-260+k*200,1920);X.stroke()}
 if(d)glow(800,900,900,'255,170,120',.35);else glow(880,300,700,'255,240,200',.3)}
function busstop3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);
 rr(-20,-900,26,900,6,'#3d4650',5);rr(400,-900,26,900,6,'#3d4650',5);
 X.globalAlpha=.32;rr(10,-860,390,640,8,'#bfe3f5',4);X.globalAlpha=1;line([[60,-820],[150,-640]],8,'rgba(255,255,255,.7)');
 rr(-60,-960,540,70,18,'#2e8b57',7);circ(-60+40,-925,22,'#fff',0);txt('🚌',-20,-922,30,'#000',0);
 rr(-4,-470,30,470,0,'rgba(0,0,0,0)',0);
 if(o.eta){rr(60,-830,300,110,16,'#151515',6);txt(o.eta,210,-772,56,'#ffb02e',0,'800 ')}
 rr(40,-330,350,36,10,'#b07a4a',6);rr(70,-294,18,120,4,'#5a3c25',4);rr(340,-294,18,120,4,'#5a3c25',4);
 X.restore()}
function bus3(x,y,s=1,o={}){const op=o.door||0;X.save();X.translate(x,y);X.scale(s,s);
 X.fillStyle='rgba(0,0,0,.22)';X.beginPath();X.ellipse(0,10,900,40,0,0,7);X.fill();
 rr(-880,-720,1760,640,70,'#e0533d',9);rr(-880,-260,1760,90,0,'#c2412e',0);rr(-880,-720,1760,80,60,'#f47a5d',0);
 for(let k=0;k<6;k++){const wx=-780+k*250;if(k==2)continue;rr(wx,-620,200,230,22,'#bfe3f5',6);line([[wx+30,-590],[wx+80,-440]],10,'rgba(255,255,255,.75)')}
 const dx=-280,dw=220;rr(dx-8,-628,dw+16,560,14,'#3a3a44',6);X.fillStyle='#2b2b33';X.fillRect(dx,-620,dw,545);
 for(const sd of[0,1]){const w=dw/2*(1-op*.82),px=sd?dx+dw-w:dx;X.save();X.globalAlpha=.85;rr(px,-620,w,545,8,'#bfe3f5',5);X.restore()}
 rr(780,-620,90,250,30,'#bfe3f5',6);circ(840,-170,30,'#ffd23f',5);
 rr(-200,-345,560,60,14,'#fff',0);txt('12 · CITY CENTRE',80,-312,36,'#e0533d',0,'800 ');
 for(const wx of[-560,560]){circ(wx,-70,95,'#1b1b1f',0);circ(wx,-70,45,'#9aa0aa',6)}
 X.restore()}
function drybag3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);X.rotate(o.rot||0);
 line([[0,-30],[0,-70]],7,'#555');X.strokeStyle='#555';X.lineWidth=7;X.beginPath();X.arc(0,-85,16,Math.PI*.1,Math.PI*1.2,true);X.stroke();
 line([[-110,0],[0,-30],[110,0]],9,'#666');
 X.globalAlpha=.9;path(()=>{X.moveTo(-120,0);X.lineTo(120,0);X.lineTo(135,380);X.lineTo(-135,380);X.closePath()},'#2c3e66',6);
 X.globalAlpha=.45;path(()=>{X.moveTo(-125,-6);X.lineTo(125,-6);X.lineTo(140,390);X.lineTo(-140,390);X.closePath()},'#e8f4ff',4);X.globalAlpha=1;
 line([[-40,20],[-20,300]],6,'rgba(255,255,255,.6)');rr(-60,120,120,40,10,'#fff',3);txt('CLEAN',0,141,22,'#2c3e66',0,'800 ');X.restore()}
// craft ladder 2026-11-23 16:00: piano3(x,y,s,o) upright piano, feet at (x,y), ~520*s wide, ~600*s tall; keyboard top at y-330*s.
//  o.web (0..1 cobweb across the keys + dangling spider), o.t, o.lid (0..1 open fallboard? default open), o.press (key index pressed -1 none), o.music (sheet on the stand)
function piano3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 X.fillStyle='rgba(0,0,0,.18)';X.beginPath();X.ellipse(0,6,300,26,0,0,7);X.fill();
 rr(-250,-600,500,280,22,'#5b3524',7);rr(-232,-582,464,244,16,'#6e4130',0);
 rr(-200,-560,400,180,12,'#7c4a37',4);
 if(o.music){X.save();X.translate(0,-470);X.rotate(-.04);rr(-80,-60,160,110,6,'#fbf7ee',4);for(let i=0;i<4;i++){line([[-64,-36+i*24],[64,-36+i*24]],2,'#9a9a9a');circ(-40+i*28,-40+i*24+((i*7)%10),6,'#222',0)}X.restore()}
 rr(-270,-345,540,40,10,'#4a2a1c',6);
 rr(-250,-330,500,70,6,'#fbfbf7',5);
 for(let i=1;i<20;i++){const kx=-250+i*25;line([[kx,-330],[kx,-262]],2,'#9a9a9a')}
 if(o.press!=null&&o.press>=0){const kx=-250+o.press*25;X.fillStyle='rgba(255,200,60,.55)';X.fillRect(kx+1,-328,23,66)}
 for(let i=0;i<20;i++){if([0,1,3,4,5].includes(i%7)){const kx=-250+(i+1)*25-8;rr(kx,-330,16,40,3,'#151515',0)}}
 rr(-250,-262,500,250,10,'#5b3524',7);rr(-220,-240,440,200,12,'#6a3e2d',4);
 rr(-262,-20,30,20,4,'#3a2014',4);rr(232,-20,30,20,4,'#3a2014',4);
 circ(-40,-30,9,'#d4af37',3);circ(0,-30,9,'#d4af37',3);circ(40,-30,9,'#d4af37',3);
 const w=o.web||0;if(w>0){cobweb(-190,-345,150,0,Math.PI/2,w);cobweb(200,-345,140,Math.PI/2,Math.PI,w);
  X.save();X.globalAlpha=w;const sy=-250+Math.sin(t*1.6)*16;X.strokeStyle='#f4f6fa';X.lineWidth=2;X.beginPath();X.moveTo(-30,-345);X.lineTo(-30,sy);X.stroke();
  circ(-30,sy+14,15,'#151515',0);for(let k=0;k<4;k++){line([[-30,sy+14],[-52,sy+4+k*8]],3,'#151515');line([[-30,sy+14],[-8,sy+4+k*8]],3,'#151515')}
  circ(-35,sy+10,4,'#fff',0);circ(-25,sy+10,4,'#fff',0);X.restore()}
 X.restore()}
// note3(x,y,s,o): a flying music note. o.bad (red, wobbly, with a little ✗ face) or golden; o.a alpha, o.rot
function note3(x,y,s=1,o={}){if((o.a==null?1:o.a)<=0)return;X.save();X.globalAlpha=C(o.a==null?1:o.a);X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 const c=o.bad?'#e2483d':'#ffc531';if(!o.bad)glow(0,0,90,'255,210,80',.35);
 X.lineCap='round';line([[22,-10],[22,-110]],12,'#151515');X.beginPath();X.moveTo(22,-110);X.quadraticCurveTo(60,-90,52,-50);X.lineWidth=12;X.strokeStyle='#151515';X.stroke();
 X.save();X.rotate(-.35);X.beginPath();X.ellipse(0,0,32,23,0,0,7);X.fillStyle=c;X.fill();X.lineWidth=6;X.strokeStyle='#151515';X.stroke();X.restore();
 if(o.bad){line([[-12,-8],[-4,0]],4,'#151515');line([[-4,-8],[-12,0]],4,'#151515');line([[4,-8],[12,0]],4,'#151515');line([[12,-8],[4,0]],4,'#151515')}
 X.restore()}

// ---------- craft ladder 2026-11-23 18:00: desert-dry gag + running tap + toothpaste foam ----------
// tumbleweed3(x,y,s,t): a rolling tumbleweed (scribbly brown ball) with dust puffs behind it; (x,y)=ground contact
function tumbleweed3(x,y,s=1,t=0){X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.25;X.fillStyle='#000';X.beginPath();X.ellipse(0,4,70,12,0,0,7);X.fill();X.globalAlpha=1;
 for(let k=0;k<5;k++){const q=(t*1.6+k/5)%1;X.save();X.globalAlpha=.45*(1-q);X.fillStyle='#d8c39a';X.beginPath();X.arc(-60-q*140,-10-q*30,10+q*22,0,7);X.fill();X.restore()}
 X.translate(0,-72);X.rotate(t*5);X.lineCap='round';X.strokeStyle='#8a6a3a';X.lineWidth=6;
 for(let k=0;k<14;k++){const a=rnd(k+1)*7,r1=20+rnd(k+3)*50;X.beginPath();X.arc(Math.cos(a)*10,Math.sin(a)*10,r1,a,a+2.2+rnd(k+5)*1.6);X.stroke()}
 X.strokeStyle='#5e4422';X.lineWidth=4;for(let k=0;k<8;k++){const a=rnd(k+20)*7;X.beginPath();X.arc(0,0,40+rnd(k+30)*28,a,a+1.4);X.stroke()}X.restore()}
// tapwater(x,y,len,t,a): a running stream from a tap spout at (x,y) down len px, with splash drops at the bottom
function tapwater(x,y,len=120,t=0,a=1){if(a<=0)return;X.save();X.globalAlpha=.85*a;const g=X.createLinearGradient(x-10,0,x+10,0);g.addColorStop(0,'#8fd3f5');g.addColorStop(.5,'#e8f8ff');g.addColorStop(1,'#7cc3e8');X.fillStyle=g;
 X.beginPath();X.moveTo(x-13,y);X.lineTo(x+13,y);X.lineTo(x+10+Math.sin(t*30)*2,y+len);X.lineTo(x-10+Math.sin(t*30)*2,y+len);X.closePath();X.fill();
 X.strokeStyle='rgba(255,255,255,.9)';X.lineWidth=3;X.beginPath();X.moveTo(x-2,y+6);X.lineTo(x-1,y+len-8);X.stroke();
 for(let k=0;k<7;k++){const q=(t*2.4+rnd(k+4))%1,d=k%2?1:-1;X.fillStyle='#9fdcf7';X.beginPath();X.arc(x+d*(10+q*60*rnd(k+8)),y+len-Math.sin(q*Math.PI)*40,5*(1-q)+2,0,7);X.fill()}X.restore()}
// foam3(x,y,s,t): toothpaste foam around a mouth (x,y = mouth centre), little bubbles drifting off
function foam3(x,y,s=1,t=0){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle='#ffffff';X.strokeStyle='#cfe3ee';X.lineWidth=3;
 for(let k=0;k<9;k++){const a=k/9*Math.PI*2,r=26+rnd(k)*8;X.beginPath();X.arc(Math.cos(a)*34,Math.sin(a)*14+4,r*.6+Math.sin(t*6+k)*2,0,7);X.fill();X.stroke()}
 for(let k=0;k<5;k++){const q=(t*.8+k/5)%1;X.globalAlpha=1-q;X.beginPath();X.arc(-50+k*25+Math.sin(t*3+k)*10,-20-q*120,6+rnd(k+2)*8,0,7);X.fill();X.stroke()}X.restore()}
// ---- 2026-11-23 22:00 craft ladder: dishwasher3() kitchen dishwasher (closed with a glowing CLEAN light, or open with a rack of clean plates), dishtower3() leaning tower of dirty dishes in a kitchen sink ----
// dishwasher3(x,y,s,{clean:0..1 light, open:0..1, t}) x = centre, y = top of the front panel
function dishwasher3(x,y,s=1,o={}){const t=o.t||0,op=C(o.open||0);X.save();X.translate(x,y);X.scale(s,s);
 rr(-190,0,380,430,14,'#cfd6de',7);rr(-190,0,380,62,12,'#2b2f36',6);
 // control strip: clean light
 const cl=C(o.clean||0);circ(-130,31,9,cl>0?'#56f08a':'#3d4450',0);
 if(cl>0){glow(-20,31,150,'90,240,140',.5*cl);X.save();X.globalAlpha=cl;txt('CLEAN ✓',30,33,34,'#7dffa8',0);X.restore()}
 circ(150,31,12,'#555b66',4);
 if(op<=0){rr(-150,96,300,20,10,'#9aa3ad',5);line([[-170,200],[170,200]],4,'rgba(255,255,255,.5)')}
 else{// open: dark cavity + pulled-out rack of clean plates
  rr(-170,80,340,330,10,'#3a4049',5);
  for(let k=0;k<7;k++){const px=-130+k*43,py=300-Math.sin(k*1.3)*6;ell(px,py,14,78,'#ffffff',4);ell(px,py,7,52,'#eef4fb',0)}
  rr(-175,370,350,26,8,'#9aa3ad',5);for(let k=0;k<8;k++)line([[-160+k*45,300],[-160+k*45,380]],4,'#8a939d');
  sparkles(0,250,.6+.4*Math.sin(t*3),7,170,'#ffffff');
  // door folded down toward the viewer
  path(()=>{X.moveTo(-190,430);X.lineTo(190,430);X.lineTo(205,430+90*op);X.lineTo(-205,430+90*op)},'#bfc7d0',6)}
 X.restore()}
// dishtower3(x,y,s,{t,n,wob,stink}) x,y = base of the pile at the sink rim; plates lean, food smears, a mug and a pan on top
function dishtower3(x,y,s=1,o={}){const t=o.t||0,n=o.n||13,wb=(o.wob==null?1:o.wob);X.save();X.translate(x,y);X.scale(s,s);
 // sink basin + tap
 rr(-200,-24,400,40,12,'#b7c0ca',6);rr(-170,-14,340,22,8,'#6f7a86',0);
 line([[170,-24],[170,-170],[110,-170],[110,-140]],16,'#9aa3ad');line([[170,-24],[170,-170],[110,-170],[110,-140]],6,'#d9e0e6');
 if(o.bare){X.restore();return}
 X.rotate(Math.sin(t*2.6)*.03*wb);
 const smear=['#d9822b','#8a5a2b','#c94a3a','#e3b23c','#6e8b3d'];
 let yy=-20,dx=0;for(let k=0;k<n;k++){dx=Math.sin(k*.9)*14+k*2.2;const w=k%4==3?78:100,col=k%3==0?'#ffffff':(k%3==1?'#e9f1fb':'#fff6e6');
  ell(dx,yy,w,20,col,5);ell(dx,yy-3,w*.66,11,'#f4f7fb',0);
  X.save();X.globalAlpha=.85;ell(dx+(k%2?-30:26),yy-4,16+k%3*5,6,smear[k%5],0);X.restore();
  yy-=k%4==3?34:26}
 // bowl, mug, pan handle, fork on top
 path(()=>{X.moveTo(dx-80,yy+4);X.quadraticCurveTo(dx,yy+80,dx+80,yy+4)},'#ffd23f',6);ell(dx,yy+4,80,14,'#ffe680',5);
 mug3(dx+10,yy-6,.8,{col:'#5a8fe8',stain:1});
 line([[dx-70,yy+20],[dx-150,yy-110]],10,'#2b2b2b');line([[dx+60,yy-10],[dx+120,yy-120]],7,'#b7c0ca');
 X.restore();
 if(o.stink)stink(x+20*s,y-(n*28+120)*s,t,o.stink,.8*s)}

// ---- 2026-11-24 09:00 craft ladder: stairs3() staircase with banister, clothespile3() teen 'floordrobe' mountain, lbasket3() wicker laundry basket ----
// stairs3(x,y,{n,w,h,col,warm}) staircase rising to the RIGHT: (x,y) = floor point at the foot of the first step; returns {tx,ty} = top landing point
function stairs3(x,y,o={}){const n=o.n||7,w=o.w||62,h=o.h||70,tr=o.col||'#b9814f',ri=o.riser||'#fff8ef';X.save();X.lineJoin='round';
 // side stringer (the wall-side mass under the steps)
 path(()=>{X.moveTo(x,y);for(let k=0;k<n;k++){X.lineTo(x+k*w,y-(k+1)*h);X.lineTo(x+(k+1)*w,y-(k+1)*h)}X.lineTo(x+n*w+400,y-n*h);X.lineTo(x+n*w+400,y);X.closePath()},o.side||'#e9d3b4',7);
 for(let k=0;k<n;k++){const sx=x+k*w,sy=y-(k+1)*h;rr(sx-6,sy,w+12,h,4,ri,5);rr(sx-10,sy-14,w+20,20,6,tr,5)}
 const lx=x+n*w,ly=y-n*h;rr(lx-10,ly-14,420,22,6,tr,5);
 // banister: posts + rail
 const rail=(k)=>[x+k*w+w*.5,y-(k+1)*h-190];
 for(let k=0;k<n;k++){const[px,py]=rail(k);line([[px,py],[px,y-(k+1)*h-14]],7,'#3a2a20')}
 rr(x-24,y-h-250,30,250,8,tr,6);circ(x-9,y-h-262,20,tr,6);
 line([[x-9,y-h-235],[x+n*w,ly-205]],18,'#151515');line([[x-9,y-h-235],[x+n*w,ly-205]],10,tr);
 X.restore();return{tx:lx+120,ty:ly-14}}
// clothespile3(x,y,s,{t,stink,n}) a heaped mountain of clothes, (x,y) = floor point under its centre; jumpers, jeans, tees, socks, one sock on top waving
function clothespile3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);X.lineJoin='round';X.globalAlpha=.22;ell(0,8,330,34,'#000',0);X.globalAlpha=1;
 const cols=['#2f4f8a','#e86a5a','#4caf7a','#ffb02e','#7a5ac8','#3a3a48','#5fb4ff','#d9577a','#8a6a4a','#f1f1f1'];
 // body of the mound
 path(()=>{X.moveTo(-320,0);X.quadraticCurveTo(-300,-170,-170,-260);X.quadraticCurveTo(-60,-390,40,-380);X.quadraticCurveTo(170,-360,240,-230);X.quadraticCurveTo(330,-120,320,0);X.closePath()},'#4a5a8a',8);
 // garments: jumpers, tees and hoodies tumbling over the mound
 jumper3(-190,-150,.62,{col:'#e86a5a',rot:-.5,drape:.7});jumper3(150,-170,.6,{col:'#ffb02e',rot:.45,drape:.6});
 hoodie(-30,-330,.62,'#4caf7a');jumper3(-60,-120,.66,{col:'#2f4f8a',rot:.1,drape:.5});
 jumper3(230,-80,.5,{col:'#7a5ac8',rot:.9,drape:.8});jumper3(-260,-60,.46,{col:'#f1f1f1',rot:-1.0,drape:.8});
 jumper3(60,-260,.5,{col:'#d9577a',rot:-.25,drape:.6});
 // sleeves / trouser legs flopping out
 const leg=(x0,y0,x1,y1,c,wd)=>{X.lineCap='round';X.strokeStyle='#151515';X.lineWidth=wd+12;X.beginPath();X.moveTo(x0,y0);X.quadraticCurveTo((x0+x1)/2,y0-30,x1,y1);X.stroke();X.strokeStyle=c;X.lineWidth=wd;X.stroke()};
 leg(-280,-60,-380,-6,'#2f4f8a',46);leg(250,-60,370,-10,'#3a3a48',52);leg(120,-250,250,-300,'#e86a5a',36);leg(-160,-250,-260,-310,'#4caf7a',34);
 // socks scattered + one on the summit
 sock3(-120,-6,.32,{rot:1.4});sock3(300,-4,.28,{rot:-1.3});
 X.save();X.translate(10,-370);X.rotate(Math.sin(t*2.4)*.12);sock3(0,0,.42,{t});X.restore();
 if(o.stink)stink(0,-300,t,o.stink,1.1);
 X.restore()}
// lbasket3(x,y,s,{full,web,t}) wicker laundry basket, (x,y) = floor point under its centre; full = clothes poking out, web = cobweb inside (empty basket gag)
function lbasket3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);X.lineJoin='round';X.globalAlpha=.22;ell(0,6,130,16,'#000',0);X.globalAlpha=1;
 const f=C(o.full||0);
 if(f>0){X.save();X.translate(0,(1-f)*120);ell(-40,-250,70,40,'#e86a5a',6,.3);ell(40,-260,80,44,'#2f4f8a',6,-.2);ell(0,-290,60,34,'#4caf7a',6);sock3(70,-290,.3,{rot:-.6,clean:0});X.restore()}
 path(()=>{X.moveTo(-120,-250);X.lineTo(120,-250);X.lineTo(100,0);X.lineTo(-100,0);X.closePath()},'#d8b27a',7);
 X.save();X.beginPath();X.moveTo(-120,-250);X.lineTo(120,-250);X.lineTo(100,0);X.lineTo(-100,0);X.closePath();X.clip();
 X.strokeStyle='rgba(120,80,30,.45)';X.lineWidth=5;for(let k=-6;k<=6;k++){X.beginPath();X.moveTo(k*22,-250);X.lineTo(k*18,0);X.stroke()}
 for(let j=1;j<6;j++){X.beginPath();X.moveTo(-130,-250+j*42);X.lineTo(130,-250+j*42);X.stroke()}X.restore();
 rr(-132,-266,264,28,12,'#c79a5e',7);rr(-60,-215,120,34,16,'rgba(0,0,0,.25)',0);
 if(o.web)cobweb(-112,-240,110,0,Math.PI/2,o.web);
 X.restore()}
// ---- craft ladder 2026-11-24 12:00: Christmas-elf kit ----
// elf3(x,y,s,{t,web,sit,look,wink,tilt}) a generic felt toy Christmas elf (original design, no brand): red pointy hat with white bobble + fur band, peach face, rosy cheeks, green felt suit with red/white collar points.
// (x,y) = the seat point (bottom of the body). sit:1 legs dangle forward over a shelf edge; web 0..1 = cobweb from the hat tip (hasn't moved); look [-1..1,-1..1] pupils; wink:1.
function elf3(x,y,s=1,o={}){const t=o.t||0,OUT='#151515';X.save();X.translate(x,y);X.scale(s,s);X.rotate((o.tilt||0)*Math.PI/180);X.lineJoin='round';X.lineCap='round';
 // legs: striped red/white, dangling (sit) or straight down
 const sw=Math.sin(t*2.2)*(o.swing?6:0);
 for(const sx of[-22,22]){X.save();X.translate(sx,-6);X.rotate((sx<0?1:-1)*.06+sw*.01);
  if(o.sit){line([[0,0],[sx*.2,60]],22,OUT);line([[0,0],[sx*.2,60]],14,'#ffffff');for(let k=0;k<3;k++){line([[sx*.2*(k*20+8)/60,k*20+6],[sx*.2*(k*20+14)/60,k*20+14]],14,'#e2353a')}
   ell(sx*.2+(sx<0?-8:8),70,20,12,'#2f8a4e',5)}
  else{line([[0,0],[0,40]],22,OUT);line([[0,0],[0,40]],14,'#e2353a');ell(0,48,20,11,'#2f8a4e',5)}
  X.restore()}
 // body: green felt bell
 path(()=>{X.moveTo(-46,0);X.quadraticCurveTo(-50,-60,-28,-96);X.lineTo(28,-96);X.quadraticCurveTo(50,-60,46,0);X.closePath()},'#2f9a55',6);
 rr(-48,-14,96,16,8,'#1f6e3c',5);circ(0,-50,7,'#ffd23f',4);
 // arms: little felt arms resting on knees, mitten hands
 for(const sx of[-1,1]){line([[sx*30,-82],[sx*52,-34]],18,OUT);line([[sx*30,-82],[sx*52,-34]],11,'#2f9a55');circ(sx*54,-28,11,'#f3c9a8',4)}
 // collar points red/white
 for(let k=-3;k<=3;k++){const cx=k*15;path(()=>{X.moveTo(cx-9,-100);X.lineTo(cx+9,-100);X.lineTo(cx,-78);X.closePath()},k%2?'#ffffff':'#e2353a',4)}
 // head
 const hy=-142;circ(0,hy,46,'#f6d2b4',6);
 X.globalAlpha=.55;circ(-26,hy+12,10,'#ff8a8a',0);circ(26,hy+12,10,'#ff8a8a',0);X.globalAlpha=1;
 const lk=o.look||[0,0];
 if(o.wink){line([[-22,hy-4],[-10,hy-4]],5,OUT)}else{circ(-16,hy-4,8,'#fff',3);circ(-16+lk[0]*3,hy-4+lk[1]*3,4.5,OUT,0)}
 circ(16,hy-4,8,'#fff',3);circ(16+lk[0]*3,hy-4+lk[1]*3,4.5,OUT,0);
 path(()=>{X.arc(0,hy+14,12,.15*Math.PI,.85*Math.PI)},null,4);
 // pointy ears
 for(const sx of[-1,1])path(()=>{X.moveTo(sx*42,hy-6);X.lineTo(sx*66,hy-22);X.lineTo(sx*44,hy+10);X.closePath()},'#f6d2b4',5);
 // hat: fur band + floppy red cone + bobble
 const fl=Math.sin(t*1.8)*.05;
 X.save();X.translate(0,hy-34);
 path(()=>{X.moveTo(-44,0);X.quadraticCurveTo(-30,-90,22+fl*200,-120);X.quadraticCurveTo(10,-60,44,0);X.closePath()},'#e2353a',6);
 X.fillStyle='rgba(255,255,255,.14)';X.beginPath();X.moveTo(-30,-6);X.quadraticCurveTo(-20,-70,16,-108);X.quadraticCurveTo(-8,-60,-14,-6);X.fill();
 rr(-52,-14,104,28,14,'#ffffff',5);circ(22+fl*200,-122,15,'#ffffff',5);
 if(o.web)cobweb(22+fl*200,-122,120,-Math.PI*.95,-Math.PI*.35,o.web);
 X.restore();
 X.restore()}
// wshelf3(x,y,w,{t}) floating wooden wall shelf, (x,y) = centre of the TOP surface; w = width; two black brackets underneath, a little candle + book at the ends
function wshelf3(x,y,w=320,o={}){X.save();X.translate(x,y);X.lineJoin='round';
 X.globalAlpha=.18;rr(-w/2+10,14,w,30,10,'#000',0);X.globalAlpha=1;
 for(const sx of[-w*.32,w*.32]){path(()=>{X.moveTo(sx-8,20);X.lineTo(sx-8,80);X.lineTo(sx+8,80);X.lineTo(sx+8,34);X.lineTo(sx+44,34);X.lineTo(sx+44,20);X.closePath()},'#2a2a30',4)}
 rr(-w/2,0,w,26,6,'#b07a4c',6);rr(-w/2+6,3,w-12,7,4,'rgba(255,255,255,.22)',0);
 if(o.deco!==0){rr(w/2-62,-56,26,56,5,'#e9e4d8',4);X.save();X.globalAlpha=.8+.2*Math.sin((o.t||0)*9);ell(w/2-49,-70,7,12,'#ffb02e',0);X.restore();
  rr(-w/2+18,-70,22,70,4,'#5a8fe8',4);rr(-w/2+42,-62,20,62,4,'#e86a5a',4)}
 X.restore()}
// fbowl3(x,y,s,{elf,t}) wide ceramic fruit bowl on a surface, (x,y) = bottom centre; apples, orange, banana; elf:1 = the toy elf sits IN the bowl, grinning (morning surprise gag)
function fbowl3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);X.lineJoin='round';X.globalAlpha=.22;ell(0,4,170,18,'#000',0);X.globalAlpha=1;
 // fruit behind
 circ(-90,-118,42,'#e2353a',6);circ(80,-120,44,'#ff9a2e',6);
 if(o.elf){X.save();elf3(-6,-70,.78,{t,look:[.2,.3],wink:o.wink,tilt:-6});X.restore()}
 else{circ(0,-140,46,'#4caf7a',6)}
 // banana arcing over the rim
 X.save();X.translate(60,-96);X.rotate(-.3);path(()=>{X.moveTo(-70,0);X.quadraticCurveTo(0,-60,80,-6);X.quadraticCurveTo(0,-30,-70,0);X.closePath()},'#ffd23f',6);X.restore();
 circ(-120,-80,34,'#c4383d',6);
 // bowl
 path(()=>{X.moveTo(-170,-100);X.quadraticCurveTo(-160,0,-60,0);X.lineTo(60,0);X.quadraticCurveTo(160,0,170,-100);X.closePath()},'#5fb4ff',7);
 X.fillStyle='rgba(255,255,255,.25)';X.beginPath();X.moveTo(-150,-90);X.quadraticCurveTo(-140,-30,-90,-18);X.quadraticCurveTo(-130,-50,-130,-90);X.fill();
 rr(-178,-110,356,20,10,'#7cc3ff',6);
 X.restore()}
// wallcal3(x,y,s,o): hanging wall calendar (nail + string at x,y top). o.month ('OCTOBER'), o.pic (emoji for the picture page, e.g. '🎃'), o.cob (0..1 cobweb in the top corner),
//   o.ring (0..1 red circle on day o.day), o.day (1..31), o.first (0=Mon..6 weekday of the 1st), o.sway (time -> gentle swing), o.col (month bar colour). 2026-11-24 craft ladder (Remind Mom).
function wallcal3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);if(o.sway!=null)X.rotate(Math.sin(o.sway*2.2)*.025);
 circ(0,0,9,'#7a5a3a',4);line([[0,0],[-70,70]],4,'#5a4a3a');line([[0,0],[70,70]],4,'#5a4a3a');
 X.shadowColor='rgba(0,0,0,.25)';X.shadowBlur=18;X.shadowOffsetY=8;rr(-160,64,320,440,14,'#fffdf7',6);X.shadowColor='transparent';X.shadowOffsetY=0;
 for(let k=-5;k<=5;k++)circ(k*28,72,5,'#9aa0a8',0);
 rr(-140,92,280,170,10,o.bg||'#f6b04a',0);X.save();X.globalAlpha=.25;circ(-80,130,60,'#fff',0);X.restore();
 txt(o.pic||'🎃',0,182,110,'#111',0,'400 ');
 rr(-140,272,280,56,8,o.col||'#e0533d',0);txt(o.month||'OCTOBER',0,301,40,'#fff',0,'900 ');
 const f=o.first||0;for(let d=1;d<=30;d++){const i=d-1+f,cx=-120+(i%7)*40,cy=354+Math.floor(i/7)*30;X.fillStyle='#4a4f57';X.font="700 19px Inter";X.textAlign='center';X.textBaseline='middle';X.fillText(d,cx,cy);
  if(o.ring&&d===o.day){X.save();X.globalAlpha=C(o.ring);X.strokeStyle='#ff3b30';X.lineWidth=5;X.beginPath();X.ellipse(cx,cy,24,18,0,0,7*C(o.ring));X.stroke();X.restore()}}
 if(o.cob){cobweb(160,70,120,-Math.PI/2,0,o.cob);cobweb(-160,70,90,Math.PI,Math.PI*1.5,o.cob)}
 X.restore()}
// pad3(x,y,s,rot): game controller (promoted from examples/leash_look3 on 2026-11-24 so every scene can use it)
function pad3(x,y,s=1,rot=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);path(()=>{X.moveTo(-70,-26);X.quadraticCurveTo(0,-40,70,-26);X.quadraticCurveTo(100,30,70,40);X.quadraticCurveTo(40,46,24,18);X.lineTo(-24,18);X.quadraticCurveTo(-40,46,-70,40);X.quadraticCurveTo(-100,30,-70,-26);X.closePath()},'#2a2f3a',6);
 circ(40,-6,8,'#e0533d',0);circ(56,6,8,'#7bb36a',0);rr(-56,-10,30,10,3,'#c9ced6',0);rr(-46,-20,10,30,3,'#c9ced6',0);X.restore()}

// craft ladder 2026-11-24 18:00 (homework_look3): worksheet3(x,y,s,{rot,crumple:0..1,stamp:'DUE TOMORROW',written:0..1}) school worksheet centred on (x,y);
// banana3(x,y,s,{t,fossil:1}) forgotten banana lying on a surface (x,y = bottom centre), fossil = brown with spots + a buzzing fly
function worksheet3(x,y,s=1,o={}){const cr=C(o.crumple||0),w=300,h=400;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 X.globalAlpha=.18;rr(-w/2+10,-h/2+14,w,h,10,'#000',0);X.globalAlpha=1;
 path(()=>{const j=cr*14;X.moveTo(-w/2,-h/2+j);X.lineTo(-w/6,-h/2-j);X.lineTo(w/6,-h/2+j*.6);X.lineTo(w/2,-h/2-j*.4);X.lineTo(w/2+j*.5,0);X.lineTo(w/2,h/2-j);X.lineTo(w/6,h/2+j*.7);X.lineTo(-w/6,h/2-j*.5);X.lineTo(-w/2,h/2+j);X.lineTo(-w/2-j*.6,0);X.closePath()},'#fffdf4',6);
 rr(-w/2+24,-h/2+26,150,18,6,'#3a3a46',0);
 for(let k=0;k<7;k++){const yy=-h/2+80+k*42;line([[-w/2+24,yy],[w/2-24,yy]],3,'#b9c6dc');if(o.written&&k<Math.ceil(C(o.written)*7))line([[-w/2+30,yy-10],[-w/2+30+(160+((k*53)%80))*C(o.written*7-k),yy-12]],4,'#2a4fa0')}
 if(cr>0){X.globalAlpha=.55*cr;line([[-w/2+20,-60],[0,-20],[w/2-30,-80]],3,'#c8c2ae');line([[-w/2+40,90],[20,50],[w/2-20,120]],3,'#c8c2ae');line([[-30,-h/2+10],[10,0],[-20,h/2-10]],3,'#c8c2ae');X.globalAlpha=1}
 if(o.stamp){X.save();X.translate(0,40);X.rotate(-.2);rr(-150,-36,300,72,10,'rgba(255,255,255,.8)',0);X.strokeStyle='#e0332d';X.lineWidth=7;X.strokeRect(-150,-36,300,72);txt(o.stamp,0,2,33,'#e0332d',0);X.restore()}
 X.restore()}
function banana3(x,y,s=1,o={}){const t=o.t||0,f=o.fossil;X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.2;ell(0,4,120,12,'#000',0);X.globalAlpha=1;
 path(()=>{X.moveTo(-120,-40);X.quadraticCurveTo(0,44,120,-50);X.quadraticCurveTo(0,-14,-120,-40);X.closePath()},f?'#c9922e':'#ffd84a',6);
 path(()=>{X.moveTo(-110,-30);X.quadraticCurveTo(0,20,110,-46)},null,3,f?'#4a3018':'#d9a820');
 if(f){for(const [a,b,r] of [[-60,-14,8],[-10,-8,10],[40,-14,7],[80,-28,6]])circ(a,b,r,'#3a2414',0)}
 rr(112,-60,22,16,5,'#3a2a14',4);
 if(f){const fx=Math.sin(t*3.1)*70,fy=-110+Math.cos(t*4.3)*30;circ(fx,fy,9,'#151515',0);X.globalAlpha=.6;ell(fx-8,fy-10,9,5,'#dfe8ff',2,-.5);ell(fx+8,fy-10,9,5,'#dfe8ff',2,.5);X.globalAlpha=1;
  X.globalAlpha=.5;for(let k=0;k<3;k++){const p=((t*.8+k/3)%1);path(()=>{X.moveTo(-30+k*30,-30-p*90);X.quadraticCurveTo(-10+k*30,-50-p*90,-30+k*30,-70-p*90)},null,4,'#7fb34a')}X.globalAlpha=1}
 X.restore()}

// ---- 2026-11-24 20:00 craft ladder (cake-sale reel): stove3() cooker with pot + rising steam, crackers3() plain cracker packet, cupcakes3() tray of frosted cupcakes
function stove3(x,y,s=1,t=0,o={}){X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.22;ell(0,6,300,26,'#000',0);X.globalAlpha=1;
 rr(-280,-420,560,420,18,'#f2f4f7',7);rr(-240,-330,480,250,14,'#2b2f38',6);rr(-220,-310,440,210,10,o.oven?'#ffb45a':'#3c424e',0);if(o.oven)glow(0,-205,260,'255,170,80',.55);
 line([[-170,-360],[170,-360]],10,'#9aa0aa');for(let k=-1;k<=1;k++)circ(k*120,-385,14,'#cfd3da',4);
 rr(-300,-460,600,46,12,'#3a3f4a',6);
 if(o.pot!==0){const px=-40;path(()=>{X.moveTo(px-150,-460);X.lineTo(px-135,-600);X.lineTo(px+135,-600);X.lineTo(px+150,-460);X.closePath()},'#c9ced6',6);ell(px,-600,138,24,'#e8ebef',6);ell(px,-600,118,16,o.food||'#f2b84b',0);
  line([[px+138,-580],[px+250,-600]],12,'#3a3f4a');
  for(let k=0;k<4;k++){const ph=(t*.6+k/4)%1,sx=px-80+k*55+Math.sin(t*2+k)*18,sy=-620-ph*360;X.globalAlpha=.55*(1-ph)*(o.steam??1);circ(sx,sy,30+ph*40,'#ffffff',0);X.globalAlpha=1}}
 X.restore()}
function crackers3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 rr(-90,-150,180,300,20,'#e9d9b0',6);rr(-90,-150,180,70,20,'#c9a76a',0);rr(-90,-150,180,300,20,null,6);
 X.font="900 34px Inter";X.fillStyle='#6a4a20';X.textAlign='center';X.textBaseline='middle';X.fillText('PLAIN',0,-115);X.font="800 26px Inter";X.fillText('CRACKERS',0,-20);
 for(let i=0;i<2;i++)for(let j=0;j<2;j++){const cx=-38+i*76,cy=50+j*60;rr(cx-32,cy-24,64,48,6,'#f6e2a8',4);for(let k=0;k<3;k++)circ(cx-16+k*16,cy,3,'#c9a76a',0)}
 X.restore()}
function cupcakes3(x,y,s=1,o={}){const t=o.t||0,n=o.n??12;X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.22;ell(0,10,330,26,'#000',0);X.globalAlpha=1;rr(-320,-30,640,40,12,'#b9c2cc',6);
 const cols=['#ff8fb1','#ffd23f','#9be0b0','#c8a2ff'];
 for(let row=0;row<2;row++)for(let k=0;k<6;k++){const i=row*6+k;if(i>=n)continue;const cx=-250+k*100+(row?50:0)-25,cy=row?-40:-20,sc=row?.82:.9;
  X.save();X.translate(cx,cy);X.scale(sc,sc);path(()=>{X.moveTo(-40,0);X.lineTo(40,0);X.lineTo(50,-56);X.lineTo(-50,-56);X.closePath()},'#7fb7e8',5);
  const c=cols[i%4];X.fillStyle=c;X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.moveTo(-56,-54);X.bezierCurveTo(-70,-120,-10,-130,0,-150);X.bezierCurveTo(10,-130,70,-120,56,-54);X.closePath();X.fill();X.stroke();
  for(let q=0;q<5;q++)rr(-30+q*14,-100+((q*37)%3)*14,10,4,2,['#ff5a7a','#4a8fe0','#fff','#ffb02e'][q%4],0);X.restore()}
 if(o.shine)sparkles(0,-120,(t*.7)%1,10,260,'#fff7b0');X.restore()}

// ---- craft ladder 2026-11-24 22:00 (hidden present video) ----
// thought3(x,y,r,a,tx,ty,fn): white cartoon thought cloud centred (x,y), radius ~r, with 3 trailing bubbles toward the
// thinker's head at (tx,ty); fn(x,y) draws the content clipped inside the cloud. a = 0..1 pop-in (scale + alpha).
function thought3(x,y,r,a,tx,ty,fn){if(a<=0)return;const s=.6+.4*eo(C(a));X.save();X.globalAlpha=C(a*1.4);
 for(let k=0;k<3;k++){const f=.25+k*.22,bx=lerp(tx,x,f),by=lerp(ty,y+r*.7,f),br=(14+k*10)*s;circ(bx,by,br,'#fff',5)}
 X.translate(x,y);X.scale(s,s);X.shadowColor='rgba(0,0,0,.22)';X.shadowBlur=24;
 const bl=[[0,0,r*.78],[-r*.62,r*.12,r*.5],[r*.62,r*.1,r*.52],[-r*.32,-r*.42,r*.5],[r*.34,-r*.44,r*.5],[0,r*.42,r*.52]];
 X.fillStyle='#fff';X.beginPath();for(const b of bl){X.moveTo(b[0]+b[2],b[1]);X.arc(b[0],b[1],b[2],0,7)}X.fill();X.shadowColor='transparent';
 X.strokeStyle='#151515';X.lineWidth=6;for(const b of bl){X.beginPath();X.arc(b[0],b[1],b[2],0,7);X.stroke()}
 X.fillStyle='#fff';X.beginPath();for(const b of bl){X.moveTo(b[0]+b[2]-5,b[1]);X.arc(b[0],b[1],b[2]-5,0,7)}X.fill();
 if(fn){X.save();X.beginPath();X.arc(0,0,r*.95,0,7);X.clip();fn(0,0);X.restore()}X.restore()}
// redcase3(x,y,s,o): small hard-shell red suitcase lying flat on a shelf, (x,y)=bottom centre; o.open 0..1 lid up, o.gift shows a wrapped present inside
function redcase3(x,y,s=1,o={}){const op=C(o.open||0);X.save();X.translate(x,y);X.scale(s,s);gshadow(0,2,150,.25);
 rr(-150,-90,300,90,16,'#e0533d',6);for(const k of[-60,0,60])line([[k,-80],[k,-10]],4,'rgba(0,0,0,.18)');
 if(o.gift&&op>.2){X.save();X.beginPath();X.rect(-140,-260,280,180);X.clip();gift(0,-70,.55,{col:'#4a8fe0',rib:'#ffd23f'});X.restore()}
 X.save();X.translate(150,-90);X.rotate(op*1.05);rr(-300,-36,300,36,14,'#c9432f',6);rr(-180,-52,60,18,8,'#333',0);X.restore();
 if(op<.2){rr(-30,-142,60,18,8,'#333',0)}X.restore()}

// ---- 2026-11-25 09:00 craft ladder: tooth3()/toothBadge() cartoon molar (🦷 emoji is missing from the render font), brainGuy3() pink talking brain character, foamHat3() shampoo foam on a head, towel3() towel dropped over a head. Example: pipeline/examples/shower_look3
// tooth3: a cartoon molar (x,y centre); toothBadge: white round badge with the tooth (emoji 🦷 is missing from the render font)
function tooth3(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle='#ffffff';X.strokeStyle='#151515';X.lineWidth=6;X.lineJoin='round';
 X.beginPath();X.moveTo(-38,-30);X.bezierCurveTo(-46,-62,-14,-66,0,-50);X.bezierCurveTo(14,-66,46,-62,38,-30);X.bezierCurveTo(34,0,30,20,24,52);X.bezierCurveTo(20,66,8,62,6,46);X.lineTo(0,18);X.lineTo(-6,46);X.bezierCurveTo(-8,62,-20,66,-24,52);X.bezierCurveTo(-30,20,-34,0,-38,-30);X.closePath();X.fill();X.stroke();
 X.strokeStyle='rgba(120,170,220,.7)';X.lineWidth=5;X.beginPath();X.arc(-14,-30,10,3.6,5.2);X.stroke();X.restore()}
function toothBadge(x,y,s=1,a=1){if(a<=0||s<=0)return;X.save();X.globalAlpha=C(a);X.translate(x,y);X.scale(s,s);X.shadowColor='rgba(0,0,0,.25)';X.shadowBlur=14;circ(0,0,62,'#fff',6);X.shadowColor='transparent';tooth3(0,4,.82);X.restore()}
// pink brain character: sm() with a pink head + brain folds; x,y = feet
function brainGuy3(x,y,s,o={}){sm(x,y,s,Object.assign({col:'#f7a8c8',limb:'#151515'},o));
 const hy=y-767*s;X.save();X.strokeStyle='rgba(190,60,110,.55)';X.lineWidth=9*s;X.lineCap='round';
 for(const [dx,dy,r,a0,a1] of [[-70,-120,55,3.4,5.6],[40,-140,60,3.6,6.0],[-10,-60,45,3.3,5.9],[100,-60,40,4.2,6.4],[-110,-40,38,3.2,5.0]]){X.beginPath();X.arc(x+dx*s,hy+dy*s,r*s,a0,a1);X.stroke()}
 X.beginPath();X.moveTo(x,hy-190*s);X.quadraticCurveTo(x+18*s,hy-120*s,x,hy-70*s);X.stroke();X.restore()}
// shampoo foam on top of a head (hx,hy = head centre)
function foamHat3(hx,hy,s,t){X.save();X.fillStyle='#ffffff';X.strokeStyle='#bcd6e6';X.lineWidth=4*s;
 for(let k=0;k<11;k++){const a=Math.PI*(1.05+k/10*.9),rr0=170*s,bx=hx+Math.cos(a)*rr0*.95,by=hy+Math.sin(a)*rr0*.85-30*s,r=(46+rnd(k)*26)*s+Math.sin(t*5+k)*2*s;X.beginPath();X.arc(bx,by,r,0,7);X.fill();X.stroke()}
 for(let k=0;k<6;k++){const q=(t*.7+k/6)%1;X.globalAlpha=1-q;X.beginPath();X.arc(hx-120*s+k*48*s+Math.sin(t*3+k)*12*s,hy-200*s-q*220*s,(8+rnd(k+3)*10)*s,0,7);X.fill();X.stroke()}X.restore()}
// towel dropped over a head; p 0..1 = falling in
function towel3(hx,hy,s,p,col='#5fb3a8'){if(p<=0)return;const y=lerp(hy-900*s,hy-120*s,eo(C(p)));X.save();X.translate(hx,y);X.scale(s,s);
 X.fillStyle=col;X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-200,40);X.quadraticCurveTo(-210,-140,0,-150);X.quadraticCurveTo(210,-140,200,40);X.lineTo(230,260);X.lineTo(150,250);X.lineTo(140,60);X.quadraticCurveTo(0,0,-140,60);X.lineTo(-150,250);X.lineTo(-230,260);X.closePath();X.fill();X.stroke();
 X.strokeStyle='rgba(255,255,255,.55)';X.lineWidth=10;X.beginPath();X.moveTo(-215,200);X.lineTo(-160,205);X.moveTo(160,205);X.lineTo(215,200);X.stroke();X.restore()}

// 2026-11-25 craft ladder: sticky notes + bouquet
// sticky3(x,y,s,o): square sticky note with an emoji icon; o.icon, o.col (paper), o.rot, o.a (alpha). Curled bottom-right corner + soft drop shadow.
function sticky3(x,y,s=1,o={}){const a=o.a==null?1:o.a;if(a<=0||s<=0)return;X.save();X.globalAlpha=C(a);X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 X.shadowColor='rgba(0,0,0,.28)';X.shadowBlur=14;X.shadowOffsetY=6;
 path(()=>{X.moveTo(-58,-58);X.lineTo(58,-58);X.lineTo(58,34);X.quadraticCurveTo(50,52,30,58);X.lineTo(-58,58);X.closePath()},o.col||'#ffe066',5);
 X.shadowColor='transparent';X.fillStyle='rgba(0,0,0,.08)';X.fillRect(-58,-58,116,18);
 path(()=>{X.moveTo(58,34);X.quadraticCurveTo(40,38,30,58);X.quadraticCurveTo(46,48,58,34);X.closePath()},'rgba(0,0,0,.18)',3);
 if(o.icon){X.fillStyle='#000';X.font="60px 'Noto Color Emoji'";X.textAlign='center';X.textBaseline='middle';X.fillText(o.icon,0,6)}
 X.restore()}
// stickyCoat3(x,y,s,notes,t,flap): a cloud of sticky notes stuck on a character standing at feet (x,y) scale s; notes=[[dx,dy,icon,col,rot],...] (dx,dy in character units); flap=1 makes them flutter
function stickyCoat3(x,y,s,notes,t=0,flap=0){notes.forEach((n,k)=>{const w=flap?Math.sin(t*7+k*1.7)*.06:0;sticky3(x+n[0]*s,y+n[1]*s,.9*s,{icon:n[2],col:n[3],rot:n[4]+w})})}
// bouquet3(x,y,s,o): flower bouquet held at (x,y) (the wrap's bottom tip); o.t sways the heads
function bouquet3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);X.rotate(Math.sin(t*2)*.04);
 for(let k=-3;k<=3;k++){line([[0,0],[k*22,-150]],6,'#3f8f3a')}
 const fl=[[-60,-170,'#ff5a7a'],[0,-200,'#ffd23f'],[60,-172,'#ff8fb1'],[-30,-230,'#ffffff'],[34,-232,'#ff5a7a'],[-80,-215,'#ffd23f'],[82,-214,'#ffffff']];
 for(const[fx,fy,c]of fl){for(let p=0;p<5;p++){const a=p/5*Math.PI*2+t*.3;circ(fx+Math.cos(a)*20,fy+Math.sin(a)*20,16,c,4)}circ(fx,fy,12,'#f2a33a',4)}
 for(const[lx,ly,r]of[[-95,-150,-.6],[95,-150,.6]]){X.save();X.translate(lx,ly);X.rotate(r);ell(0,0,16,34,'#4fae4a',4);X.restore()}
 path(()=>{X.moveTo(-110,-150);X.lineTo(110,-150);X.lineTo(14,20);X.lineTo(-14,20);X.closePath()},'#f4e7d0',6);
 path(()=>{X.moveTo(-40,-60);X.lineTo(40,-60);X.lineTo(26,-30);X.lineTo(-26,-30);X.closePath()},'#e2483d',4);
 X.restore()}
// splitPanel3(i,draw,t,o): split-screen before/after. i=0 top half, i=1 bottom half. draw(t) paints in WORLD coords (1080x1920);
// o.cx,o.cy = world point shown at the panel centre, o.k = zoom. Adds a soft vignette and a white divider. Use with NOFX=1.
function splitPanel3(i,draw,t,o={}){const k=o.k||.78,h=960,y0=i*h;X.save();X.setTransform(1,0,0,1,0,0);X.beginPath();X.rect(0,y0,1080,h);X.clip();
 const dx=Math.sin(t*1.2+i)*4,dy=Math.cos(t*1.0+i)*3;X.setTransform(k,0,0,k,540-(o.cx||540)*k+dx,y0+h/2-(o.cy||1300)*k+dy);draw(t);
 X.setTransform(1,0,0,1,0,0);const g=X.createLinearGradient(0,y0,0,y0+h);g.addColorStop(0,'rgba(0,0,0,.18)');g.addColorStop(.25,'rgba(0,0,0,0)');g.addColorStop(.75,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.18)');X.fillStyle=g;X.fillRect(0,y0,1080,h);X.restore();
 if(i==1){X.save();X.setTransform(1,0,0,1,0,0);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=18;X.fillStyle='#fff';X.fillRect(0,y0-6,1080,12);X.restore()}}

// ---- craft ladder 2026-11-25 18:00: kitchen fridge + lunchbox character + office desk ----
// lunch3(x,y,s,o): lunchbox (lasagna inside) with a little face. o.mood 'sad'|'happy'|'calm', o.lid 0..1 (1 = lid on), o.t
function lunch3(x,y,s=1,o={}){const m=o.mood||'calm',t=o.t||0;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 const w=190,h=96;
 path(()=>{X.moveTo(-w/2,-h);X.lineTo(w/2,-h);X.lineTo(w/2-12,0);X.lineTo(-w/2+12,0);X.closePath()},'rgba(236,246,252,.95)',6);
 // lasagna layers
 const ly=[['#e0603a',-h+18],['#f6e0a0',-h+36],['#d9502e',-h+52],['#f6e0a0',-h+68],['#c9472a',-h+82]];
 for(const [c,yy] of ly){X.fillStyle=c;X.fillRect(-w/2+14,yy,w-28,16)}
 X.fillStyle='rgba(255,255,255,.5)';X.fillRect(-w/2+14,-h+8,10,h-18);
 const lid=o.lid==null?1:o.lid;if(lid>0){X.save();X.globalAlpha=lid;rr(-w/2-10,-h-22,w+20,26,10,'#4a8fe0',6);X.restore()}
 // face on the front
 const ey=-h*.45,bl=(Math.sin(t*1.7)>.97)?.15:1;
 for(const dx of[-34,34]){X.fillStyle='#fff';X.beginPath();X.ellipse(dx,ey,17,19*bl,0,0,7);X.fill();X.strokeStyle='#151515';X.lineWidth=4;X.stroke();
  if(bl>.5){circ(dx+(m==='sad'?-3:3),ey+(m==='sad'?5:0),8,'#151515',0);circ(dx+(m==='sad'?-6:0),ey-4,3,'#fff',0)}}
 X.strokeStyle='#151515';X.lineWidth=5;X.lineCap='round';X.beginPath();
 if(m==='sad'){X.arc(0,ey+46,18,3.6,5.8)}else{X.arc(0,ey+22,18,.3,2.84)}X.stroke();
 if(m==='sad'){X.strokeStyle='#151515';X.lineWidth=4;X.beginPath();X.moveTo(-50,ey-30);X.lineTo(-22,ey-24);X.moveTo(50,ey-30);X.lineTo(22,ey-24);X.stroke();
  const q=(t*.6)%1;X.globalAlpha=1-q;X.fillStyle='#7cc4ff';X.beginPath();X.ellipse(-40,ey+24+q*30,5,8,0,0,7);X.fill();X.globalAlpha=1}
 if(m==='happy'){X.globalAlpha=.5;circ(-56,ey+20,10,'#ff8aa0',0);circ(56,ey+20,10,'#ff8aa0',0);X.globalAlpha=1}
 X.restore()}
// fridge3(x,y,s,o): tall fridge, (x,y) = bottom centre on the floor. o.open 0..1 main door swing (hinge on the right), o.inside(fx,fy) draws items on the middle shelf, o.dark (interior lit at night)
function fridge3(x,y,s=1,o={}){const op=C(o.open||0),W=320,H=700;X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.22;ell(0,6,200,22,'#000',0);X.globalAlpha=1;
 rr(-W/2,-H,W,H,30,'#eef2f5',7);
 const g=X.createLinearGradient(-W/2,0,W/2,0);g.addColorStop(0,'rgba(255,255,255,.6)');g.addColorStop(.5,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(120,140,160,.18)');X.fillStyle=g;X.beginPath();X.roundRect(-W/2+6,-H+6,W-12,H-12,26);X.fill();
 line([[-W/2+4,-H+210],[W/2-4,-H+210]],6,'#151515');
 line([[-W/2+40,-H+60],[-W/2+40,-H+160]],12,'#9aa7b2');
 // interior (visible when open)
 if(op>0){X.save();rr(-W/2+14,-H+224,W-28,H-238,18,o.dark?'#fff6d6':'#f4fbff',5);glow(0,-H+430,260,'255,245,200',.55*op);
  for(const sy of[-H+330,-H+500])line([[-W/2+20,sy],[W/2-20,sy]],5,'rgba(140,170,190,.8)');
  pmugLike(-80,-H+500);X.fillStyle='#ffd23f';X.beginPath();X.ellipse(70,-H+485,34,14,0,0,7);X.fill();X.strokeStyle='#151515';X.lineWidth=4;X.stroke();
  if(o.inside)o.inside(0,-H+330);X.restore()}
 // main door: closed = full front; opening = panel shrinking towards the right hinge + swinging edge
 const dw=(W-8)*Math.cos(op*Math.PI*.5);
 if(op<1){X.save();rr(W/2-4-dw,-H+214,dw,H-218,22,'#e8edf1',7);if(dw>60)line([[W/2-4-dw+34,-H+260],[W/2-4-dw+34,-H+420]],12,'#9aa7b2');X.restore()}
 if(op>0){const ow=(W*.9)*Math.sin(op*Math.PI*.5);path(()=>{X.moveTo(W/2-4,-H+214);X.lineTo(W/2-4+ow,-H+190);X.lineTo(W/2-4+ow,-30);X.lineTo(W/2-4,-8);X.closePath()},'#dfe5ea',7);
  for(const k of[0,1,2])line([[W/2+ow*.15,-H+330+k*130],[W/2-4+ow*.9,-H+322+k*130]],6,'rgba(120,150,170,.8)')}
 X.restore()}
function pmugLike(x,y){rr(x-40,y-80,80,80,10,'#ffffff',5);rr(x-40,y-80,80,22,8,'#7bb36a',5)}
// desk3(x,y,s,o): office desk with a monitor; (x,y) = desk top centre. o.lit monitor glow
function desk3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);
 line([[-380,20],[-400,420]],18,'#5a4030');line([[380,20],[400,420]],18,'#5a4030');
 rr(-440,-10,880,46,12,'#c99a6a',7);
 const mx=o.mx==null?-250:o.mx;rr(mx-150,-330,300,200,16,'#2a2f3a',7);rr(mx-132,-312,264,164,8,o.lit?'#7fb8e8':'#3c4a62',0);
 if(o.lit){X.fillStyle='rgba(255,255,255,.75)';for(let k=0;k<4;k++)X.fillRect(mx-110,-290+k*34,170-k*30,14)}
 line([[mx,-130],[mx,-14]],14,'#2a2f3a');rr(mx-70,-22,140,18,8,'#2a2f3a',0);
 X.restore()}

// 2026-11-25 20:00 craft ladder: pizza3() whole pizza on a board (o.gone = slices eaten 0..8, o.steam), slice3() a hand-held slice, frame3() a framed photo of two friends (o.web = cobweb, o.fade)
function pizza3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);const gone=o.gone||0,t=o.t||0;
 X.globalAlpha=.22;ell(0,18,200,30,'#000',0);X.globalAlpha=1;ell(0,6,196,58,'#b07a45',5);ell(0,0,188,54,'#c98d52',0);
 for(let k=0;k<8;k++){if(k<gone)continue;const a0=k/8*Math.PI*2,a1=(k+1)/8*Math.PI*2;
  X.beginPath();X.moveTo(0,-6);X.ellipse(0,-6,170,48,0,a0,a1);X.closePath();X.fillStyle='#e8a54e';X.fill();X.lineWidth=5;X.strokeStyle='#151515';X.stroke();
  X.beginPath();X.moveTo(0,-6);X.ellipse(0,-6,148,40,0,a0+.04,a1-.04);X.closePath();X.fillStyle='#d9452f';X.fill();
  X.beginPath();X.moveTo(0,-6);X.ellipse(0,-6,140,37,0,a0+.08,a1-.08);X.closePath();X.fillStyle='#ffd77a';X.fill();
  const am=(a0+a1)/2;for(const rr2 of[.45,.78]){const px=Math.cos(am+(rr2>.6?.12:-.1))*140*rr2,py=-6+Math.sin(am+(rr2>.6?.12:-.1))*37*rr2;ell(px,py,16,6.5,'#b8262a',3)}
  ell(Math.cos(am)*95,-6+Math.sin(am)*26,6,3,'#3d8a3a',0)}
 if(o.steam)for(let k=0;k<3;k++){const z=((t*.5+k/3)%1);X.save();X.globalAlpha=(1-z)*.55;line([[-60+k*60,-30-z*200],[-50+k*60+Math.sin(z*8+k)*14,-70-z*200]],8,'#ffffff');X.restore()}
 X.restore()}
function slice3(x,y,s=1,rot=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);
 X.beginPath();X.moveTo(0,40);X.lineTo(-44,-60);X.quadraticCurveTo(0,-82,44,-60);X.closePath();X.fillStyle='#ffd77a';X.fill();X.lineWidth=5;X.strokeStyle='#151515';X.stroke();
 X.beginPath();X.moveTo(-46,-58);X.quadraticCurveTo(0,-84,46,-58);X.lineWidth=16;X.strokeStyle='#d9964e';X.stroke();X.lineWidth=4;X.strokeStyle='#151515';X.stroke();
 ell(-10,-30,10,8,'#b8262a',3);ell(14,-10,9,7,'#b8262a',3);ell(-2,12,7,6,'#b8262a',3);X.restore()}
function frame3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);rr(-110,-85,220,170,10,'#7a5236',6);rr(-92,-68,184,136,6,o.fade?'#c9cdd6':'#bfe4f7',0);
 X.save();X.globalAlpha=o.fade?.55:1;rr(-92,10,184,58,0,o.fade?'#b9bcc4':'#8fd18a',0);
 for(const [hx,c] of [[-40,'#fff'],[40,'#fff']]){line([[hx,10],[hx,50]],6,'#151515');circ(hx,-14,26,c,5)}
 X.fillStyle='#e2508a';circ(40,-40,12,'#e2508a',4);arc0(-40,-12);arc0(40,-12);X.restore();
 if(o.web)cobweb(-92,-68,90,0,Math.PI/2,.9);X.restore()
 function arc0(cx,cy){X.beginPath();X.arc(cx,cy,12,.2,Math.PI-.2);X.lineWidth=4;X.strokeStyle='#151515';X.stroke()}}

// ---- 2026-11-25 22:00 craft ladder: teenBed3() single bed, wetTowel3() soggy towel heap with a wet patch + drips, dripTowel3() towel held by a corner (dripping), towelHook3() wall hook with a hanging towel. Example: pipeline/examples/towel_look3
function teenBed3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);gshadow(0,6,440,.28);
 rr(-430,-560,70,560,16,o.wood||'#8a5a3a',7);rr(370,-330,50,330,14,o.wood||'#8a5a3a',7);
 rr(-370,-330,760,150,18,o.wood2||'#a8734a',7);rr(-350,-180,40,180,6,'#6e4528',5);rr(320,-180,40,180,6,'#6e4528',5);
 const dg=X.createLinearGradient(0,-430,0,-300);dg.addColorStop(0,o.duvet||'#6f8fd6');dg.addColorStop(1,o.duvet2||'#5674bd');X.fillStyle=dg;X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-360,-330);X.lineTo(-360,-400);X.quadraticCurveTo(-200,-440,40,-430);X.quadraticCurveTo(300,-425,400,-400);X.lineTo(410,-300);X.quadraticCurveTo(0,-280,-360,-330);X.closePath();X.fill();X.stroke();
 X.strokeStyle='rgba(255,255,255,.35)';X.lineWidth=6;for(let k=0;k<4;k++){X.beginPath();X.moveTo(-200+k*150,-420);X.lineTo(-180+k*150,-310);X.stroke()}
 X.save();X.translate(-250,-450);X.rotate(-.06);rr(-110,-55,220,100,40,'#fbfbff',7);X.restore();
 if(o.neat){X.fillStyle='rgba(255,255,255,.9)';X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.roundRect(-120,-445,200,40,14);X.fill();X.stroke()}
 X.restore()}
function wetTowel3(x,y,s=1,o={}){const t=o.t||0,col=o.col||'#e8a33d';X.save();X.translate(x,y);X.scale(s,s);
 if(o.wet!==0){X.fillStyle='rgba(40,60,110,.38)';X.beginPath();X.ellipse(10,18,250,46,0,0,7);X.fill()}
 X.fillStyle=col;X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-210,10);
 const pts=[[-200,-60],[-140,-110],[-60,-90],[0,-140],[80,-100],[150,-120],[210,-50],[220,10]];
 let px=-210,py=10;for(const [qx,qy] of pts){X.quadraticCurveTo((px+qx)/2,Math.min(py,qy)-30,qx,qy);px=qx;py=qy}X.quadraticCurveTo(0,30,-210,10);X.closePath();X.fill();X.stroke();
 X.fillStyle='rgba(0,0,0,.16)';X.beginPath();X.ellipse(-20,-30,150,40,0,0,7);X.fill();
 X.strokeStyle='rgba(0,0,0,.35)';X.lineWidth=5;for(const [a,b,c,d] of[[-150,-70,-90,-20],[-20,-100,20,-30],[100,-90,150,-20]]){X.beginPath();X.moveTo(a,b);X.quadraticCurveTo((a+c)/2+20,(b+d)/2,c,d);X.stroke()}
 X.strokeStyle='rgba(255,255,255,.75)';X.lineWidth=11;X.beginPath();X.moveTo(-190,-20);X.quadraticCurveTo(-120,-50,-60,-40);X.stroke();
 if(o.drip!==0)for(let k=0;k<3;k++){const q=(t*1.3+k/3)%1;X.globalAlpha=1-q*.7;X.fillStyle='#7ec8ff';X.strokeStyle='#1d4a7a';X.lineWidth=3;X.beginPath();const dx=-140+k*130,dy=20+q*140;X.moveTo(dx,dy-16);X.quadraticCurveTo(dx+11,dy,dx,dy+9);X.quadraticCurveTo(dx-11,dy,dx,dy-16);X.fill();X.stroke()}
 X.restore()}
function dripTowel3(hx,hy,s=1,t=0,col='#e8a33d'){X.save();X.translate(hx,hy);X.scale(s,s);const sw=Math.sin(t*3)*8;
 X.fillStyle=col;X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-20,-10);X.lineTo(30,-10);X.quadraticCurveTo(90+sw,160,110+sw,330);
 for(let k=0;k<5;k++){X.quadraticCurveTo(80+sw-k*45,360-(k%2)*30,60+sw-k*45,335)}X.quadraticCurveTo(-120+sw,180,-20,-10);X.closePath();X.fill();X.stroke();
 X.fillStyle='rgba(40,60,110,.25)';X.beginPath();X.ellipse(0+sw,260,90,50,0,0,7);X.fill();
 X.strokeStyle='rgba(255,255,255,.7)';X.lineWidth=10;X.beginPath();X.moveTo(-80+sw,270);X.lineTo(90+sw,280);X.stroke();
 X.strokeStyle='rgba(0,0,0,.3)';X.lineWidth=5;X.beginPath();X.moveTo(0,20);X.quadraticCurveTo(10+sw,150,-10+sw,300);X.stroke();
 for(let k=0;k<3;k++){const q=(t*1.6+k/3)%1;X.globalAlpha=1-q*.6;X.fillStyle='#7ec8ff';X.strokeStyle='#1d4a7a';X.lineWidth=3;const dx=-60+k*60+sw,dy=360+q*240;X.beginPath();X.moveTo(dx,dy-18);X.quadraticCurveTo(dx+12,dy,dx,dy+10);X.quadraticCurveTo(dx-12,dy,dx,dy-18);X.fill();X.stroke()}
 X.restore()}
function towelHook3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);rr(-40,-60,80,40,10,'#c9ced8',5);line([[0,-30],[0,10],[22,24]],9,'#7a808c');
 if(o.towel){const p=o.p===undefined?1:C(o.p);X.globalAlpha=p;X.fillStyle=o.col||'#e8a33d';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-70,10);X.quadraticCurveTo(0,-10,70,10);X.lineTo(95,330);X.quadraticCurveTo(0,350,-95,330);X.closePath();X.fill();X.stroke();
  X.strokeStyle='rgba(255,255,255,.75)';X.lineWidth=11;X.beginPath();X.moveTo(-88,270);X.quadraticCurveTo(0,288,88,270);X.stroke();X.strokeStyle='rgba(0,0,0,.25)';X.lineWidth=5;X.beginPath();X.moveTo(-20,30);X.lineTo(-30,320);X.moveTo(30,30);X.lineTo(36,320);X.stroke()}
 X.restore()}

// ---- craft ladder 2026-11-26 09:00: street-cleaning kit ----
// parkSign3(x,groundY,s,o): street-cleaning no-parking sign on a pole. o.l1/o.l2 text lines (default 'TUE 7–9', '🧹 STREET CLEANING'), o.cob (cobweb 0..1), o.rust
function parkSign3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);gshadow(0,4,60,.3);
 rr(-12,-760,24,760,8,'#8b939c',5);
 rr(-150,-760,300,300,26,'#ffffff',8);X.save();X.beginPath();X.arc(0,-660,78,0,7);X.fillStyle='#2f6fd6';X.fill();X.lineWidth=18;X.strokeStyle='#e23b3b';X.stroke();X.beginPath();X.moveTo(-55,-715);X.lineTo(55,-605);X.stroke();X.restore();
 txt(o.l1||'TUE 7–9',0,-515,52,'#151515',0,'900 ');
 rr(-150,-445,300,110,22,'#ffffff',7);txt(o.l2||'🧹 CLEANING',0,-390,36,'#151515',0,'800 ');
 if(o.rust){X.save();X.globalAlpha=.35*o.rust;for(let k=0;k<9;k++)circ(-120+rnd(k+40)*240,-750+rnd(k+3)*420,6+rnd(k+9)*12,'#a0602a',0);X.restore()}
 if(o.cob)cobweb(150,-760,110,Math.PI*.5,Math.PI,o.cob);
 X.restore()}
// sweeper3(x,groundY,s,o): street-sweeper truck, front = +x; o.t, o.spin wheel speed, o.brush (spinning brush + dust), o.flip, o.beacon
function sweeper3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);
 X.save();X.globalAlpha=.22;X.fillStyle='#000';X.beginPath();X.ellipse(0,8,430,24,0,0,7);X.fill();X.restore();
 rr(-400,-430,470,320,40,'#f4f6f8',8);rr(-380,-230,430,40,10,'#2fae66',0);txt('CLEAN',-165,-330,58,'#2fae66',0,'900 ');
 rr(70,-470,280,360,50,'#2fae66',8);path(()=>{X.moveTo(110,-440);X.lineTo(270,-440);X.lineTo(325,-310);X.lineTo(110,-310);X.closePath()},'#bfe1f2',6);
 rr(330,-210,34,50,10,'#ffe9a0',5);
 const on=Math.sin(t*12)>0;rr(150,-520,80,44,16,on?'#ff9a1a':'#a85a10',6);if(on)glow(190,-498,140,'255,160,40',.55);
 for(const wx of[-280,230]){circ(wx,-80,82,'#222',8);circ(wx,-80,40,'#c8ccd2',6);const a=t*(o.spin||0);line([[wx,-80],[wx+Math.cos(a)*32,-80+Math.sin(a)*32]],7,'#8a9099')}
 if(o.brush!==0){X.save();X.translate(40,-36);X.rotate(t*10);for(let k=0;k<14;k++){const a=k/14*Math.PI*2;line([[0,0],[Math.cos(a)*60,Math.sin(a)*60]],6,k%2?'#d9a441':'#b9862e')}X.restore();circ(40,-36,16,'#555',5);
  X.save();for(let k=0;k<6;k++){const ph=(t*1.3+k/6)%1;X.globalAlpha=.4*(1-ph);circ(-60-ph*260,-30-ph*90+Math.sin(k*3)*20,18+ph*40,'#d8d2c4',0)}X.restore()}
 X.restore()}

// ---- craft ladder 2026-11-26 12:00: iceChicken3() frozen-solid bag of chicken drumsticks (ice block with frost + crystals), chickenDish3() oven dish of roast drumsticks with steam ----
// iceChicken3(x,y,s,o): (x,y) = centre. o.t, o.rot, o.frost 0..1 (white frost + sparkle), o.thaw 0..1 (frost fades, drops drip)
function iceChicken3(x,y,s=1,o={}){const t=o.t||0,fr=o.frost==null?1:o.frost,th=C(o.thaw||0);X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 X.globalAlpha=.2;ell(0,128,170,20,'#000',0);X.globalAlpha=1;
 // drumsticks inside (drawn first, seen through the ice)
 for(const [dx,dy,a] of [[-70,-10,-.5],[10,20,.3],[70,-25,1.1],[-20,-45,2.2]]){X.save();X.translate(dx,dy);X.rotate(a);
  line([[0,0],[0,62]],16,'#f1e4cf');circ(-9,70,12,'#f1e4cf',4);circ(9,70,12,'#f1e4cf',4);
  X.beginPath();X.ellipse(0,-20,42,54,0,0,7);X.fillStyle='#f0b98a';X.fill();X.strokeStyle='#151515';X.lineWidth=5;X.stroke();X.restore()}
 // plastic bag + ice block
 X.save();X.beginPath();X.roundRect(-170,-120,340,240,46);const g=X.createLinearGradient(-170,-120,170,120);g.addColorStop(0,`rgba(215,240,255,${.62-th*.3})`);g.addColorStop(1,`rgba(150,200,240,${.55-th*.3})`);X.fillStyle=g;X.fill();X.strokeStyle='#151515';X.lineWidth=7;X.stroke();
 X.clip();X.globalAlpha=fr*(1-th);for(let k=0;k<24;k++){circ(-170+rnd(k+5)*340,-120+rnd(k+9)*240,6+rnd(k+1)*14,"rgba(255,255,255,.55)",0)}
 X.globalAlpha=1;X.fillStyle='rgba(255,255,255,.55)';X.beginPath();X.moveTo(-150,-100);X.lineTo(-60,-100);X.lineTo(-140,40);X.closePath();X.fill();X.restore();
 // bag twist on top
 path(()=>{X.moveTo(-26,-118);X.lineTo(26,-118);X.lineTo(14,-150);X.lineTo(-14,-150);X.closePath()},'rgba(210,235,255,.8)',5);
 // label sticker
 rr(40,40,110,58,10,'#ffffff',4);txt('❄️',95,72,36,'#151515',0,'');
 // icicle edge + crystals
 if(fr*(1-th)>0){X.globalAlpha=fr*(1-th);for(let k=0;k<5;k++){const ix=-120+k*60;path(()=>{X.moveTo(ix-12,118);X.lineTo(ix+12,118);X.lineTo(ix,150+rnd(k+3)*30);X.closePath()},'rgba(225,245,255,.95)',4)}
  for(let k=0;k<4;k++){const ph=(t*.7+k/4)%1;const sx=-150+rnd(k+21)*300,sy=-130+rnd(k+31)*200;X.globalAlpha=fr*(1-th)*Math.sin(ph*Math.PI);X.save();X.translate(sx,sy);X.rotate(ph);for(let a=0;a<3;a++){X.rotate(Math.PI/3);line([[-16,0],[16,0]],4,'#ffffff')}X.restore()}X.globalAlpha=1}
 if(th>0){for(let k=0;k<3;k++){const q=(t*.8+k/3)%1;X.globalAlpha=th*(1-q);X.fillStyle='#7cc4ff';X.beginPath();X.ellipse(-80+k*80,125+q*60,7,11,0,0,7);X.fill()}X.globalAlpha=1}
 X.restore()}
// chickenDish3(x,y,s,o): oval oven dish of golden drumsticks + veg, (x,y) = dish centre. o.t, o.steam
function chickenDish3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.22;ell(0,40,250,30,'#000',0);X.globalAlpha=1;
 ell(0,10,240,72,'#ffffff',7);ell(0,0,205,52,'#e9eef4',0);
 for(const [dx,dy,a] of [[-110,-6,-.9],[-40,-14,-.3],[40,-12,.3],[115,-4,.9],[0,6,0]]){X.save();X.translate(dx,dy);X.rotate(a);
  line([[0,0],[0,-58]],14,'#f6ead6');circ(-8,-64,10,'#f6ead6',4);circ(8,-64,10,'#f6ead6',4);
  X.beginPath();X.ellipse(0,10,38,30,0,0,7);const g=X.createLinearGradient(0,-20,0,40);g.addColorStop(0,'#f2b24e');g.addColorStop(1,'#b8641f');X.fillStyle=g;X.fill();X.strokeStyle='#151515';X.lineWidth=5;X.stroke();
  X.fillStyle='rgba(255,255,255,.45)';X.beginPath();X.ellipse(-12,0,10,6,-.4,0,7);X.fill();X.restore()}
 for(const [dx,dy,c] of [[-160,18,'#ff8a3d'],[150,20,'#7bc75a'],[-70,30,'#7bc75a'],[80,32,'#ff8a3d']])circ(dx,dy,12,c,3);
 rr(-280,-6,40,26,10,'#d9d0c4',5);rr(240,-6,40,26,10,'#d9d0c4',5);
 if(o.steam){for(let k=0;k<4;k++){const ph=(t*.6+k/4)%1;X.globalAlpha=.55*(1-ph);circ(-90+k*60+Math.sin(t*2+k)*10,-90-ph*170,18+ph*26,'#ffffff',0)}X.globalAlpha=1}
 X.restore()}

// ---------- craft ladder 2026-11-26 14:00 (filter jug): jug3() water-filter jug, cartridge3() filter cartridge (clean -> slimy green, marker label), fbox3() plain filter box, wglass3() glass of water (murky tint) ----------
function _mixc(a,b,k){const p=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16));const A=p(a),B=p(b);return'rgb('+A.map((v,i)=>Math.round(v+(B[i]-v)*k)).join(',')+')'}
// cartridge3(x,y,s,{dirty:0..1, label:'JUNE', t, stink}) centred at x,y (about 150 x 260 px at s=1)
function cartridge3(x,y,s=1,o={}){const d=o.dirty||0;X.save();X.translate(x,y);X.scale(s,s);
 rr(-62,-130,124,40,14,'#f4f6f8',7);rr(-44,-150,88,26,10,'#e8ecef',6);
 rr(-70,-96,140,210,30,_mixc('#eef3f6','#4f6b2c',d),8);
 X.save();X.beginPath();X.roundRect(-70,-96,140,210,30);X.clip();
 for(let k=0;k<6;k++)line([[-70,-70+k*34],[70,-60+k*34]],6,`rgba(255,255,255,${.35-d*.25})`);
 if(d>.3){X.globalAlpha=C((d-.3)/.5);for(let k=0;k<9;k++){const px=-50+rnd(k+11)*100,py=-80+rnd(k+21)*180;ell(px,py,10+rnd(k+3)*16,8+rnd(k+5)*10,'#2f4a18',0)}
  for(let k=0;k<4;k++){const px=-55+k*36;X.strokeStyle='#3d6b22';X.lineWidth=7;X.beginPath();X.moveTo(px,114);X.quadraticCurveTo(px+14+Math.sin((o.t||0)*2+k)*6,60,px+4,20+rnd(k)*20);X.stroke()}X.globalAlpha=1}
 X.restore();
 if(o.label){X.save();X.rotate(-.08);rr(-62,-34,124,58,8,'#fffbe8',5);txt(o.label,0,-4,40,'#1b2a8f',0,'900 ');X.restore()}
 rr(-30,112,60,22,8,'#f4f6f8',6);
 if(o.stink)stink(0,-120,o.t||0,o.stink,.6);
 X.restore()}
// jug3(x,y,s,{dirty,label,murk,water:0..1,lid:0..1 open,t}) clear filter jug standing at y (about 300 x 430 px at s=1)
function jug3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.22;ell(0,6,150,18,'#000',0);X.globalAlpha=1;
 X.strokeStyle=O;X.lineWidth=26;X.beginPath();X.moveTo(120,-330);X.bezierCurveTo(230,-320,230,-90,120,-80);X.stroke();X.strokeStyle='#cfe3ee';X.lineWidth=14;X.stroke();
 const w=o.water==null?.55:o.water,wt=-20-w*300;
 X.save();X.beginPath();X.moveTo(-130,-360);X.lineTo(130,-360);X.lineTo(120,-10);X.quadraticCurveTo(0,4,-120,-10);X.closePath();X.fillStyle='rgba(225,242,252,.55)';X.fill();X.clip();
 const wg=X.createLinearGradient(0,wt,0,0);const m=o.murk||0;wg.addColorStop(0,m?`rgba(${Math.round(150-40*m)},${Math.round(200-30*m)},${Math.round(230-150*m)},.8)`:'rgba(140,200,240,.75)');wg.addColorStop(1,m?`rgba(${Math.round(110-30*m)},${Math.round(160-20*m)},${Math.round(200-140*m)},.9)`:'rgba(90,160,225,.85)');X.fillStyle=wg;X.fillRect(-140,wt,280,400);
 line([[-140,wt],[140,wt]],5,'rgba(255,255,255,.8)');X.restore();
 X.lineWidth=8;X.strokeStyle=O;X.beginPath();X.moveTo(-130,-360);X.lineTo(-120,-10);X.quadraticCurveTo(0,4,120,-10);X.lineTo(130,-360);X.stroke();
 line([[-95,-320],[-88,-60]],10,'rgba(255,255,255,.75)');
 cartridge3(0,-240,.62,{dirty:o.dirty||0,label:null,t:o.t});
 const L=o.lid||0;X.save();X.translate(-140,-360);X.rotate(-L*1.1);rr(0,-40,290,44,18,'#f2f5f7',8);rr(200,-30,70,22,8,'#5ec26a',4);X.restore();
 X.restore()}
// fbox3(x,y,s) plain blue filter-cartridge box (no brand), standing at y (about 200 x 260 px at s=1)
function fbox3(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);rr(-100,-260,200,260,14,'#2f7fd6',8);rr(-100,-260,200,60,14,'#1f62b0',0);rr(-100,-260,200,260,14,null,8);
 X.save();X.translate(0,-125);X.beginPath();X.moveTo(0,-55);X.bezierCurveTo(40,-5,40,40,0,40);X.bezierCurveTo(-40,40,-40,-5,0,-55);X.fillStyle='#bfe6ff';X.fill();X.lineWidth=6;X.strokeStyle=O;X.stroke();X.restore();
 txt('FILTER',0,-40,34,'#fff',0,'900 ');txt('×1',0,-228,30,'#fff',0,'900 ');X.restore()}
// wglass3(x,y,s,{murk:0..1, full}) drinking glass standing at y
function wglass3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);const m=o.murk||0,f=o.full==null?.7:o.full;
 X.beginPath();X.moveTo(-46,-150);X.lineTo(46,-150);X.lineTo(38,0);X.lineTo(-38,0);X.closePath();X.fillStyle='rgba(230,245,252,.6)';X.fill();X.save();X.clip();
 X.fillStyle=m?`rgba(${Math.round(150-50*m)},${Math.round(200-20*m)},${Math.round(230-160*m)},.85)`:'rgba(140,200,240,.75)';X.fillRect(-50,-150*f,100,160);
 if(m>.4){X.globalAlpha=m;for(let k=0;k<5;k++)circ(-24+rnd(k+7)*48,-20-rnd(k+9)*80,5+rnd(k)*5,'#4f6b2c',0);X.globalAlpha=1}X.restore();
 X.lineWidth=7;X.strokeStyle=O;X.beginPath();X.moveTo(-46,-150);X.lineTo(-38,0);X.lineTo(38,0);X.lineTo(46,-150);X.stroke();line([[-30,-130],[-26,-20]],7,'rgba(255,255,255,.8)');X.restore()}

// ---- craft ladder 2026-11-26 16:00: schoolPhoto3() school-portrait card + envelope3() email envelope ----
// schoolPhoto3(x,y,s,{good, frame:0..1 gold frame snaps on, t}) : centred at x,y; card 300x380 * s. bad = band tee + ketchup + bed hair + mid-blink; good = school jumper, neat, smile
function schoolPhoto3(x,y,s=1,o={}){const w=300*s,h=380*s;X.save();
 if(o.frame>0){const f=o.frame,b=34*s*f;rr(x-w/2-b-14*s,y-h/2-b-14*s,w+2*b+28*s,h+2*b+28*s,10*s,'#d9a520',6*s);rr(x-w/2-b,y-h/2-b,w+2*b,h+2*b,6*s,'#f2c94c',4*s)}
 X.save();X.translate(x,y);X.rotate(o.rot||0);
 rr(-w/2-14*s,-h/2-14*s,w+28*s,h+28*s,8*s,'#ffffff',5*s);
 X.save();X.beginPath();X.rect(-w/2,-h/2,w,h);X.clip();
 const g=X.createRadialGradient(-w*.15,-h*.2,10,0,0,h*.8);g.addColorStop(0,'#a9c8ec');g.addColorStop(.6,'#5d86bb');g.addColorStop(1,'#34507e');X.fillStyle=g;X.fillRect(-w/2,-h/2,w,h);
 for(let i=0;i<18;i++){X.globalAlpha=.12;circ(-w/2+rnd(i+40)*w,-h/2+rnd(i+90)*h,(20+rnd(i+5)*40)*s,'#ffffff',0)}X.globalAlpha=1;
 const ks=.66*s,fy=-30*s+767*ks;
 if(o.good)sm(0,fy,ks,{t:o.t||0,hair:'spike',hairc:'#5a3a22',jumper:'#2f4f8a',eyes:'open',brow:'up',mouth:'smile',blush:1,look:[0,0],armL:5,bendL:0,armR:5,bendR:0,noshadow:1});
 else{sm(0,fy,ks,{t:o.t||0,hair:'spike',hairc:'#5a3a22',tee:'#f4f4f4',eyes:'open',lid:.55,brow:'up',mouth:'grin',look:[.4,-.3],armL:5,bendL:0,armR:5,bendR:0,noshadow:1,tilt:6});
  const hy=fy-767*ks;X.strokeStyle='#5a3a22';X.lineCap='round';
  for(let i=0;i<9;i++){const a=-Math.PI/2+(i-4)*.33+(rnd(i+3)-.5)*.3,r0=150*ks,r1=(240+rnd(i+11)*90)*ks;X.lineWidth=(16+rnd(i)*8)*ks;X.beginPath();X.moveTo(Math.cos(a)*r0,hy-60*ks+Math.sin(a)*r0);X.quadraticCurveTo(Math.cos(a+.3)*r1*.8,hy-60*ks+Math.sin(a+.3)*r1*.8,Math.cos(a)*r1,hy-60*ks+Math.sin(a)*r1);X.stroke()}
  for(const [dx,dy,rr0] of [[-50,250,30],[40,290,24],[-10,340,36],[60,230,16]]){X.fillStyle='#d4231b';X.beginPath();X.ellipse(dx*ks,hy+dy*ks,rr0*ks*1.3,rr0*ks,.4,0,Math.PI*2);X.fill();circ(dx*ks+rr0*ks*1.5,hy+dy*ks+rr0*ks*.7,rr0*ks*.35,'#d4231b',0)}}
 X.restore();X.lineWidth=3*s;X.strokeStyle='rgba(0,0,0,.25)';X.strokeRect(-w/2,-h/2,w,h);X.restore();X.restore()}
// envelope3(x,y,s,rot,{tag,a}) : white email envelope 200x130*s with flap lines; optional red tag pill above it
function envelope3(x,y,s=1,rot=0,o={}){X.save();X.globalAlpha=o.a==null?1:o.a;X.translate(x,y);X.rotate(rot);X.scale(s,s);
 rr(-100,-65,200,130,12,o.tag?'#fff6f0':'#ffffff',6);X.beginPath();X.moveTo(-94,-58);X.lineTo(0,10);X.lineTo(94,-58);X.strokeStyle='#151515';X.lineWidth=6;X.lineJoin='round';X.stroke();
 line([[-94,58],[-30,5]],4,'#c8ccd6');line([[94,58],[30,5]],4,'#c8ccd6');
 if(o.tag){X.font="900 34px Inter, 'Noto Color Emoji'";const tw=X.measureText(o.tag).width+44;rr(-tw/2,-140,tw,58,29,'#e8453c',5);X.fillStyle='#fff';X.textAlign='center';X.textBaseline='middle';X.fillText(o.tag,0,-110)}
 X.restore()}

// craft ladder 2026-11-26 18:00: muddyKit3(x,floorY,s,o) a football kit (shirt + shorts) so stiff with mud it STANDS UP on its own; o.t, o.num, o.clean (bright, no mud), o.wob (0..1 wobble), o.col shirt colour. flies3(x,y,t,a,s,n) buzzing flies orbiting a point.
function muddyKit3(x,y,s=1,o={}){const t=o.t||0,cl=o.clean,col=o.col||(cl?'#2f7de0':'#4f6f7c'),mud='#6b4a2b',mud2='#8a6238';X.save();X.translate(x,y);X.rotate(Math.sin(t*7)*.05*(o.wob==null?1:o.wob));X.scale(s,s);X.lineJoin='round';
 X.globalAlpha=.22;ell(0,6,150,18,'#000',0);X.globalAlpha=1;
 // shorts
 path(()=>{X.moveTo(-110,-190);X.lineTo(110,-190);X.lineTo(125,-20);X.lineTo(15,-20);X.lineTo(0,-90);X.lineTo(-15,-20);X.lineTo(-125,-20);X.closePath()},cl?'#ffffff':'#d9d2c2',8);
 // shirt
 path(()=>{X.moveTo(-60,-470);X.quadraticCurveTo(0,-440,60,-470);X.lineTo(150,-430);X.lineTo(205,-330);X.lineTo(145,-300);X.lineTo(120,-335);X.lineTo(118,-180);X.lineTo(-118,-180);X.lineTo(-120,-335);X.lineTo(-145,-300);X.lineTo(-205,-330);X.lineTo(-150,-430);X.closePath()},col,8);
 path(()=>{X.moveTo(-60,-470);X.quadraticCurveTo(0,-420,60,-470)},null,8,'#151515');
 X.fillStyle='#fff';X.font="900 120px Inter";X.textAlign='center';X.textBaseline='middle';X.lineWidth=10;X.strokeStyle='#151515';X.strokeText(String(o.num||7),0,-300);X.fillText(String(o.num||7),0,-300);
 if(!cl){const sp=[[-70,-400,48,30,.3],[60,-250,70,40,-.4],[-40,-215,60,26,.1],[150,-370,34,22,.6],[-160,-360,30,20,-.5],[-70,-90,58,34,.2],[80,-60,46,30,-.3],[10,-150,40,18,0],[-95,-300,28,20,0]];
  sp.forEach(([a,b,w,h,r],k)=>{ell(a,b,w,h,k%2?mud:mud2,0,r);ell(a+w*.7,b+h*.6,w*.25,h*.3,mud,0)});
  X.globalAlpha=.55;for(let k=0;k<5;k++){const dx=-90+k*45;line([[dx,-180],[dx+4,-150-(k%3)*12]],9,mud)}X.globalAlpha=1;
  // stiff crease lines
  X.globalAlpha=.35;line([[-100,-420],[-60,-200]],5,'#151515');line([[100,-420],[70,-210]],5,'#151515');X.globalAlpha=1}
 else{X.globalAlpha=.5;ell(-70,-400,30,10,'#ffffff',0);X.globalAlpha=1;line([[-118,-200],[118,-200]],10,'#ffffff')}
 X.restore()}
function flies3(x,y,t,a=1,s=1,n=4){if(a<=0)return;X.save();X.globalAlpha=C(a);for(let k=0;k<n;k++){const ph=t*(3+k*.7)+k*1.7,fx=x+Math.cos(ph)*(110+k*30)*s,fy=y+Math.sin(ph*1.3)*(70+k*15)*s;
 X.globalAlpha=C(a)*.7;ell(fx-8*s,fy-10*s,10*s,6*s,'#ffffff',3,Math.sin(t*60+k)*.6-.5);ell(fx+8*s,fy-10*s,10*s,6*s,'#ffffff',3,-Math.sin(t*60+k)*.6+.5);X.globalAlpha=C(a);circ(fx,fy,8*s,'#151515',0)}X.restore()}

// ---------- craft ladder 2026-11-26 20:00: skates3 (white figure skates, single or a pair hanging from laces), fairyLights3 (twinkling bulb string), iceRink3 (outdoor winter rink at dusk) ----------
// skates3(x,y,s,o): x,y = blade bottom centre. o: rot, col (boot), flip, tiny (draws toes-over-the-edge gag: a big foot sticking out), a
function skates3(x,y,s=1,o={}){const col=o.col||'#ffffff',OUT='#151515';X.save();X.globalAlpha=o.a==null?1:C(o.a);X.translate(x,y);X.rotate(o.rot||0);X.scale(s*(o.flip?-1:1),s);X.lineJoin='round';X.lineCap='round';
 // blade
 X.strokeStyle='#9aa4b2';X.lineWidth=10;X.beginPath();X.moveTo(-95,0);X.lineTo(80,0);X.quadraticCurveTo(110,-2,108,-22);X.stroke();X.strokeStyle=OUT;X.lineWidth=4;X.beginPath();X.moveTo(-95,-6);X.lineTo(82,-6);X.stroke();
 X.fillStyle='#c4ccd6';[-60,40].forEach(px=>{X.beginPath();X.moveTo(px-14,-6);X.lineTo(px+14,-6);X.lineTo(px+8,-30);X.lineTo(px-8,-30);X.closePath();X.fill();X.stroke()});
 // boot
 X.fillStyle=col;X.strokeStyle=OUT;X.lineWidth=6;X.beginPath();X.moveTo(-88,-30);X.lineTo(90,-30);X.quadraticCurveTo(100,-70,40,-78);X.lineTo(-10,-90);X.lineTo(-20,-200);X.lineTo(-92,-200);X.quadraticCurveTo(-100,-110,-88,-30);X.closePath();X.fill();X.stroke();
 X.fillStyle='rgba(0,0,0,.08)';X.fillRect(-88,-60,178,26);
 X.strokeStyle='#e2508a';X.lineWidth=4;for(let k=0;k<5;k++){const yy=-180+k*26;X.beginPath();X.moveTo(-70,yy);X.lineTo(-30,yy+14);X.moveTo(-30,yy);X.lineTo(-70,yy+14);X.stroke()}
 X.fillStyle='#f6d6e2';X.beginPath();X.ellipse(-56,-200,40,10,0,0,7);X.fill();X.strokeStyle=OUT;X.lineWidth=4;X.stroke();
 if(o.tiny){X.fillStyle='#151515';X.beginPath();X.ellipse(70,-90,42,26,-.3,0,7);X.fill()}
 X.restore()}
// skatePair3(hx,hy,s,t): a pair hanging from the hand by their laces (hand at hx,hy)
function skatePair3(hx,hy,s=1,t=0){const sw=Math.sin(t*3)*.08;X.save();X.translate(hx,hy);X.rotate(sw);X.strokeStyle='#e2508a';X.lineWidth=5*s;X.beginPath();X.moveTo(0,0);X.lineTo(-40*s,120*s);X.moveTo(0,0);X.lineTo(45*s,110*s);X.stroke();
 skates3(-40*s,330*s,s*.95,{rot:.12});skates3(45*s,320*s,s*.95,{rot:-.1,flip:1});X.restore()}
// fairyLights3(x0,y0,x1,y1,sag,t,n): a drooping string of warm bulbs that twinkle
function fairyLights3(x0,y0,x1,y1,sag,t,n=14){X.save();X.strokeStyle='#2b2b33';X.lineWidth=3;X.beginPath();const P=k=>{const u=k/n;return[lerp(x0,x1,u),lerp(y0,y1,u)+Math.sin(u*Math.PI)*sag]};X.moveTo(x0,y0);for(let k=1;k<=n*3;k++){const u=k/(n*3);X.lineTo(lerp(x0,x1,u),lerp(y0,y1,u)+Math.sin(u*Math.PI)*sag)}X.stroke();
 const cols=['255,214,120','255,140,120','160,220,255','190,255,170'];for(let k=0;k<=n;k++){const[px,py]=P(k),c=cols[k%4],tw=.55+.45*Math.sin(t*4+k*1.9);glow(px,py+12,46,c,.55*tw);X.fillStyle=`rgb(${c})`;X.beginPath();X.ellipse(px,py+12,8,12,0,0,7);X.fill()}X.restore()}
// iceRink3(t,o): dusk sky, blurred town + tree silhouettes, fairy-light strings, glossy ice with skate scratches and a rink wall. o.hz horizon
function iceRink3(t,o={}){const hz=o.hz||1180;psky('#2a2f6b','#7a62a8','#f3a98a',hz);
 pblur(4,()=>{for(let i=0;i<9;i++){const bx=-120+i*160,bh=180+rnd(i+7)*220;X.fillStyle=i%2?'#3a3566':'#433d73';X.fillRect(bx,hz-bh,140,bh+20);X.fillStyle='rgba(255,220,150,.75)';for(let w=0;w<6;w++)if(rnd(i*9+w)>.4)X.fillRect(bx+20+(w%2)*60,hz-bh+30+Math.floor(w/2)*55,26,30)}
  for(let i=0;i<7;i++){const tx=-60+i*200+rnd(i)*60,th=260+rnd(i+2)*120;X.fillStyle='#24315a';X.beginPath();X.moveTo(tx,hz-th);X.lineTo(tx+90,hz+10);X.lineTo(tx-90,hz+10);X.fill()}});
 bokeh(t,'255,210,150',12,500,1100);
 fairyLights3(-80,560,560,600,120,t,12);fairyLights3(520,600,1160,540,110,t+1,12);
 // rink wall
 X.fillStyle='#e9eef6';X.fillRect(-3000,hz-70,8000,80);X.fillStyle='#d1495b';X.fillRect(-3000,hz-70,8000,18);X.strokeStyle='rgba(0,0,0,.15)';X.lineWidth=3;for(let k=-10;k<20;k++){X.beginPath();X.moveTo(k*140,hz-52);X.lineTo(k*140,hz+10);X.stroke()}
 // ice
 const g=X.createLinearGradient(0,hz,0,2000);g.addColorStop(0,'#cfe6f7');g.addColorStop(.5,'#eaf5ff');g.addColorStop(1,'#bcd8ef');X.fillStyle=g;X.fillRect(-3000,hz+10,8000,3000);
 X.save();X.globalCompositeOperation='screen';X.globalAlpha=.35;const rg=X.createRadialGradient(540,hz+200,20,540,hz+200,700);rg.addColorStop(0,'rgba(255,200,170,.9)');rg.addColorStop(1,'rgba(255,200,170,0)');X.fillStyle=rg;X.fillRect(-500,hz,2100,1200);X.restore();
 X.strokeStyle='rgba(120,150,190,.35)';X.lineWidth=3;for(let k=0;k<14;k++){const sx=rnd(k+30)*1300-100,sy=hz+80+rnd(k+60)*700;X.beginPath();X.ellipse(sx,sy,180+rnd(k)*160,30+rnd(k+4)*30,rnd(k+9)*.4-.2,0,3.2);X.stroke()}
 if(o.snow!==0)psnow(t,.55,70)}

// ---------- craft ladder 2026-11-26 22:00: bigTree3 (real Christmas tree that can dry out), needleRain3 (falling needles) ----------
// bigTree3(x,groundY,s,o): ~880 px tall real tree in a red stand. o.dry 0..1 (droops, browns, goes sparse, star tilts, needle pile grows),
// o.t (light twinkle), o.lights (1 = on), o.sway (rad, branch wobble), o.water 0..1 (water visible in the stand's window), o.deco (baubles, default 1)
function _hx(c){return[parseInt(c.slice(1,3),16),parseInt(c.slice(3,5),16),parseInt(c.slice(5,7),16)]}
function _mx(a,b,k){const A=_hx(a),B=_hx(b);return'rgb('+A.map((v,i)=>Math.round(v+(B[i]-v)*k)).join(',')+')'}
function bigTree3(x,y,s=1,o={}){const d=o.dry||0,t=o.t||0,sw=o.sway||0;X.save();X.translate(x,y);X.scale(s,s);
 gshadow(0,6,230,.28);
 if(d>0){// needle pile
  X.fillStyle=_mx('#9a8a40','#b9853e',d);X.beginPath();X.ellipse(0,-6,150+d*130,22+d*16,0,0,7);X.fill();
  X.strokeStyle='#8a5a28';X.lineWidth=4;for(let k=0;k<Math.round(70*d);k++){const a=(k*2.399)%6.28,rr2=((k*53)%100)/100;const px=Math.cos(a)*(60+rr2*(110+d*120)),py=-6+Math.sin(a)*(10+rr2*(16+d*12));X.beginPath();X.moveTo(px-9,py);X.lineTo(px+9,py+(k%3-1)*3);X.stroke()}}
 rr(-28,-150,56,120,8,'#6e4426',5);// trunk
 // stand with water window
 X.fillStyle='#c4523f';X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.moveTo(-95,-95);X.lineTo(95,-95);X.lineTo(80,0);X.lineTo(-80,0);X.closePath();X.fill();X.stroke();
 rr(-40,-72,80,48,8,'#1d2a3a',4);const wl=o.water==null?.6:o.water;if(wl>0){X.fillStyle='#57b6ff';X.fillRect(-36,-28-40*wl,72,40*wl)}else{X.fillStyle='#8a6a48';X.fillRect(-36,-32,72,6)}
 X.fillStyle='rgba(255,255,255,.25)';X.fillRect(-90,-90,180,10);
 const col=_mx('#2f8a4e','#b0803a',d),col2=_mx('#3fa45e','#b7a058',d),dark=_mx('#1f6a3a','#7a5428',d);
 const tiers=[[-140,350,240],[-310,295,220],[-470,235,200],[-620,170,180],[-750,105,150]];
 tiers.forEach(([ty,w,h],i)=>{X.save();X.translate(0,ty);X.rotate(Math.sin(t*9+i)*sw*(1+i*.3));
  const droop=d*55*(1-i*.12),n=7;
  X.fillStyle=col;X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(0,-h);
  for(let k=0;k<=n;k++){const u=k/n,px=-w+u*2*w;const tip=k%2===0;const yy=tip?droop+12:-14-d*10;X.lineTo(px,yy)}
  X.closePath();X.fill();X.stroke();
  X.fillStyle=col2;X.globalAlpha=.55;X.beginPath();X.moveTo(-6,-h+20);X.lineTo(-w*.55,-10);X.lineTo(-w*.25,-14);X.closePath();X.fill();X.globalAlpha=1;
  if(d>.25){// bare patches showing twigs
   X.fillStyle='#5a3a1e';for(let k=0;k<3;k++){const hx=(-.55+k*.5)*w,hy=-h*.35+(k%2)*20;X.globalAlpha=Math.min(.45,(d-.25)*.8);X.beginPath();X.ellipse(hx,hy,w*.17,h*.16,0,0,7);X.fill();X.globalAlpha=Math.min(1,(d-.25)*1.6);
    X.strokeStyle='#3e2612';X.lineWidth=5;X.beginPath();X.moveTo(hx-w*.15,hy+8);X.lineTo(hx+w*.15,hy-8);X.moveTo(hx-w*.03,hy);X.lineTo(hx+w*.02,hy+18);X.moveTo(hx+w*.06,hy-3);X.lineTo(hx+w*.1,hy-20);X.stroke()}X.globalAlpha=1}
  X.strokeStyle=dark;X.lineWidth=4;for(let k=1;k<n;k+=2){const px=-w+k/n*2*w;X.beginPath();X.moveTo(px*.4,-h*.4);X.lineTo(px*.9,-12);X.stroke()}
  if(o.deco!==0){const bc=['#e23b3b','#ffd23f','#4a8fe0','#e2508a'];for(let k=0;k<3;k++){if(d>.5&&k==1)continue;const bx=(-.6+k*.6)*w*.8,by=-h*.25+((i+k)%2)*24+droop*.5;X.strokeStyle='#151515';X.lineWidth=3;X.beginPath();X.moveTo(bx,by-30);X.lineTo(bx,by-14);X.stroke();X.fillStyle=bc[(i+k)%4];X.beginPath();X.arc(bx,by,15,0,7);X.fill();X.stroke();X.fillStyle='rgba(255,255,255,.6)';X.beginPath();X.arc(bx-5,by-5,4,0,7);X.fill()}}
  if(o.lights){for(let k=0;k<5;k++){const u=(k+.5)/5,lx=-w*.85+u*w*1.7,ly=-h*.12-Math.sin(u*Math.PI)*h*.18+droop*.4;const on=.6+.4*Math.sin(t*4+k*1.7+i);X.fillStyle=['#ffe08a','#ff8a8a','#8ad0ff','#a8ff9a'][(k+i)%4];X.globalAlpha=on;X.beginPath();X.arc(lx,ly,8,0,7);X.fill();glow(lx,ly,34,'255,230,150',.35*on);X.globalAlpha=1}}
  X.restore()});
 // star
 X.save();X.translate(0,-900+d*20);X.rotate(d*.6);X.fillStyle='#ffd23f';X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();for(let k=0;k<10;k++){const a=-Math.PI/2+k*Math.PI/5,rad=k%2?20:46;X.lineTo(Math.cos(a)*rad,Math.sin(a)*rad)}X.closePath();X.fill();X.stroke();if(o.lights&&d<.5)glow(0,0,110,'255,220,120',.5);X.restore();
 X.restore()}
// needleRain3(x,y0,w,p,t,s): a shower of brown needles falling from y0 over width w; p 0..1 progress, density fades out at the end
function needleRain3(x,y0,w,p,t,s=1){if(p<=0||p>=1.4)return;X.save();X.lineWidth=6*s;for(let k=0;k<200;k++){X.strokeStyle=k%3?'#5a3414':'#7a8a2a';const st=(k%17)/17*.5,q=(p-st)/.9;if(q<0||q>1)continue;const px=x+((k*71)%100/100-.5)*w*(.5+((k*37)%420)/420*.8)+Math.sin(t*6+k)*14,py=y0+((k*37)%420)+q*q*640*s,a=t*5+k;X.globalAlpha=1-q*.6;X.beginPath();X.moveTo(px-Math.cos(a)*10*s,py-Math.sin(a)*4*s);X.lineTo(px+Math.cos(a)*10*s,py+Math.sin(a)*4*s);X.stroke()}X.restore()}

// ===== craft ladder 2026-11-27 (12:00 STORY 'last nappy'): new-parent kit =====
// baby3(x,y,s,o): o.cry, o.sleep, o.happy, o.nappy:'nappy'|'towel', o.wrap 0..1 (towel wrap progress), o.tape 0..2, o.kick (t), o.rot (rad, lying down = -PI/2)
function baby3(x,y,s=1,o={}){const t=o.t||0,k=o.kick!=null?Math.sin(o.kick*9):0;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);X.lineCap='round';X.lineJoin='round';
 const O='#151515';const leg=(d,ph)=>{X.strokeStyle=O;X.lineWidth=13;X.beginPath();X.moveTo(d*22,40);X.quadraticCurveTo(d*44,75+ph*10,d*34,108+ph*14);X.stroke();X.fillStyle=O;X.beginPath();X.ellipse(d*36,112+ph*14,16,11,0,0,7);X.fill()};
 leg(-1,k);leg(1,-k);
 for(const d of[-1,1]){X.strokeStyle=O;X.lineWidth=12;X.beginPath();X.moveTo(d*36,-28);X.quadraticCurveTo(d*70,-10+(o.cry?-30:0)*(d>0?1:.8)+k*6*d,d*62,o.cry?-58:18);X.stroke();X.fillStyle=O;X.beginPath();X.arc(d*62,o.cry?-60:20,12,0,7);X.fill()}
 X.fillStyle=o.suit||'#fff3b0';X.strokeStyle=O;X.lineWidth=7;X.beginPath();X.ellipse(0,10,48,58,0,0,7);X.fill();X.stroke();
 X.fillStyle='rgba(255,255,255,.5)';X.beginPath();X.ellipse(-14,-12,14,22,-.3,0,7);X.fill();
 if(o.nappy=='nappy'){X.fillStyle='#ffffff';X.beginPath();X.moveTo(-46,22);X.quadraticCurveTo(0,40,46,22);X.quadraticCurveTo(40,78,0,80);X.quadraticCurveTo(-40,78,-46,22);X.fill();X.stroke();X.fillStyle='#7cc6f2';X.fillRect(-30,28,14,8);X.fillRect(16,28,14,8)}
 if(o.nappy=='towel'){const w=C(o.wrap==null?1:o.wrap);if(w>0){X.save();X.beginPath();X.moveTo(-50,18);X.quadraticCurveTo(0,30,50,18);X.quadraticCurveTo(48,86,0,88);X.quadraticCurveTo(-48,86,-50,18);X.clip();X.translate(lerp(160,0,eo(w)),0);X.fillStyle='#ffffff';X.fillRect(-60,10,120,90);X.fillStyle='rgba(225,60,60,.85)';for(let i=-3;i<4;i++){X.fillRect(i*20-6,10,10,90);X.fillRect(-60,16+i*12+36,120,6)}X.restore();X.strokeStyle=O;X.lineWidth=7;X.beginPath();X.moveTo(-50,18);X.quadraticCurveTo(0,30,50,18);X.quadraticCurveTo(48,86,0,88);X.quadraticCurveTo(-48,86,-50,18);X.stroke();
  X.fillStyle='rgba(255,255,255,.9)';X.beginPath();X.moveTo(40,70);X.lineTo(70,98);X.lineTo(52,104);X.closePath();X.fill();X.stroke()}
  const tp=o.tape||0;for(let q=0;q<2;q++){const a=C(tp-q);if(a>0){X.save();X.translate(q?32:-32,34);X.rotate(q?.5:-.5);X.globalAlpha=a;X.fillStyle='rgba(200,200,190,.92)';X.fillRect(-26,-9,52,18);X.strokeStyle='rgba(90,90,80,.6)';X.lineWidth=3;X.strokeRect(-26,-9,52,18);X.restore()}}}
 X.fillStyle='#ffffff';X.strokeStyle=O;X.lineWidth=7;X.beginPath();X.arc(0,-92,62,0,7);X.fill();X.stroke();
 X.fillStyle='rgba(0,0,0,.06)';X.beginPath();X.arc(10,-84,54,0,7);X.fill();
 X.lineWidth=6;X.beginPath();X.moveTo(-6,-152);X.bezierCurveTo(-16,-178,18,-182,10,-160);X.stroke();
 X.fillStyle='rgba(255,140,160,.45)';X.beginPath();X.ellipse(-38,-74,13,8,0,0,7);X.ellipse(38,-74,13,8,0,0,7);X.fill();
 X.fillStyle=O;X.strokeStyle=O;
 if(o.sleep||o.happy){X.lineWidth=6;for(const d of[-1,1]){X.beginPath();X.arc(d*22,-96,11,o.happy?1.1*Math.PI:.1*Math.PI,o.happy?1.9*Math.PI:.9*Math.PI);X.stroke()}}
 else if(o.cry){X.lineWidth=6;for(const d of[-1,1]){X.beginPath();X.moveTo(d*12,-100);X.lineTo(d*32,-92);X.stroke()}X.fillStyle='#7cc6f2';const tq=(t*1.6)%1;for(const d of[-1,1]){X.beginPath();X.ellipse(d*32,-84+tq*40,6,9,0,0,7);X.fill()}}
 else{for(const d of[-1,1]){X.beginPath();X.arc(d*22,-98,10,0,7);X.fill()}X.fillStyle='#fff';for(const d of[-1,1]){X.beginPath();X.arc(d*22+3,-101,3.5,0,7);X.fill()}}
 X.fillStyle=O;if(o.cry){const m=10+Math.abs(Math.sin(t*14))*6;X.fillStyle='#5a1f2a';X.beginPath();X.ellipse(0,-58,16,m,0,0,7);X.fill();X.strokeStyle=O;X.lineWidth=5;X.stroke();for(let q=0;q<3;q++){X.globalAlpha=.6;X.strokeStyle='#ffffff';X.lineWidth=5;const rr2=60+((t*2+q*.33)%1)*70;X.beginPath();X.arc(0,-70,rr2,-.9,-.4);X.stroke();X.beginPath();X.arc(0,-70,rr2,Math.PI+.4,Math.PI+.9);X.stroke()}X.globalAlpha=1}
 else if(o.sleep){X.lineWidth=5;X.beginPath();X.arc(0,-66,7,0,Math.PI);X.stroke();X.globalAlpha=.8;for(let q=0;q<3;q++){const z=(t*.6+q/3)%1;X.font=`900 ${26+z*22}px Inter`;X.fillStyle='#ffffff';X.fillText('z',58+z*50,-150-z*80)}X.globalAlpha=1}
 else{X.lineWidth=6;X.beginPath();X.arc(0,-70,14,.15*Math.PI,.85*Math.PI);X.stroke()}
 X.restore()}
// nappyPack3(x,y,s,o): o.empty (crumpled, flat), o.rot, o.n = how many packs stacked (1), label 'NAPPIES'
function nappyPack3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);const e=o.empty?1:0,W=220,H=e?250:280;X.lineJoin='round';
 const g=X.createLinearGradient(-W/2,0,W/2,0);g.addColorStop(0,'#3d8ee0');g.addColorStop(.5,'#6ab4f5');g.addColorStop(1,'#2f74c0');X.fillStyle=g;X.strokeStyle='#151515';X.lineWidth=7;
 X.beginPath();if(e){X.moveTo(-W/2+10,-H/2);X.lineTo(-W/2+30,-H/2+40);X.lineTo(-W/2+4,H/2-60);X.lineTo(-W/2+24,H/2);X.lineTo(W/2-18,H/2-8);X.lineTo(W/2-2,H/2-90);X.lineTo(W/2-26,-H/2+50);X.lineTo(W/2-8,-H/2);X.closePath()}else X.roundRect(-W/2,-H/2,W,H,22);X.fill();X.stroke();
 X.fillStyle='#ffffff';X.beginPath();X.arc(0,-28,46,0,7);X.fill();X.lineWidth=5;X.stroke();X.fillStyle='#151515';X.beginPath();X.arc(-15,-34,6,0,7);X.arc(15,-34,6,0,7);X.fill();X.lineWidth=5;X.beginPath();X.arc(0,-20,13,.15*Math.PI,.85*Math.PI);X.stroke();
 X.font="900 36px Inter";X.textAlign='center';X.textBaseline='middle';X.fillStyle='#ffffff';X.fillText('NAPPIES',0,50);X.font="800 22px Inter";X.fillStyle='#ffe14d';X.fillText(e?'0 LEFT':'SIZE 2 · 64',0,88);
 if(e){X.strokeStyle='rgba(255,255,255,.5)';X.lineWidth=4;X.beginPath();X.moveTo(-60,-H/2+60);X.lineTo(-30,H/2-40);X.moveTo(50,-H/2+30);X.lineTo(70,H/2-70);X.stroke()}else{X.fillStyle='rgba(255,255,255,.25)';X.fillRect(-W/2+16,-H/2+14,26,H-28)}
 X.restore()}
// cot3(x,y,s,o): wooden cot (feet at y) with bars + a hanging mobile (moon + stars) that spins with t
function cot3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);const W=420,H=380;
 X.fillStyle='#e9d2b0';X.strokeStyle='#151515';X.lineWidth=7;rr(-W/2,-H,26,H,8,'#d8b98e',7);rr(W/2-26,-H,26,H,8,'#d8b98e',7);rr(-W/2,-H+20,W,26,10,'#e9d2b0',7);rr(-W/2,-110,W,30,10,'#e9d2b0',7);
 X.fillStyle='#f6f0ff';X.fillRect(-W/2+26,-150,W-52,40);for(let k=1;k<9;k++)line([[-W/2+k*W/9,-H+46],[-W/2+k*W/9,-110]],8,'#d8b98e');
 X.strokeStyle='#8a6a4a';X.lineWidth=8;X.beginPath();X.moveTo(W/2-13,-H);X.lineTo(W/2-13,-H-240);X.lineTo(W/2-150,-H-240);X.stroke();
 const mx=W/2-150,my=-H-240;X.save();X.translate(mx,my);for(let k=0;k<5;k++){const a=t*.8+k/5*Math.PI*2,px=Math.cos(a)*95,py=40+Math.sin(a)*14,d=(Math.sin(a)+1)/2;X.strokeStyle='rgba(60,50,40,.6)';X.lineWidth=3;X.beginPath();X.moveTo(0,0);X.lineTo(px,py+60);X.stroke();X.save();X.translate(px,py+70);X.scale(.75+d*.35,.75+d*.35);
  if(k==0){X.fillStyle='#ffe28a';X.beginPath();X.arc(0,0,24,.6,5.7);X.arc(10,-4,18,5.3,1,true);X.fill();X.strokeStyle='#151515';X.lineWidth=4;X.stroke()}else{X.fillStyle=['#ffd23f','#ff9ab0','#9fd8ff','#b9f0a8'][k%4];X.beginPath();for(let i=0;i<10;i++){const r=i%2?9:20,b=i/10*Math.PI*2-Math.PI/2;X.lineTo(Math.cos(b)*r,Math.sin(b)*r)}X.closePath();X.fill();X.strokeStyle='#151515';X.lineWidth=4;X.stroke()}X.restore()}X.restore();
 X.restore()}
// nursery3(t,o): night/warm nursery: pale wall with star wallpaper, moon window, shelf with toys + photo, rug, nightlight; o.night, o.warm, o.win (x)
function nursery3(t,o={}){const n=o.night;proom(t,{win:o.win==null?820:o.win,night:n,lamp:0,plant:0,frame:null,curtain:'#8fb4d8',curtain2:'#6f94bb',wall:n?'#b9c6e0':'#dfe8f6',wall2:n?'#9aaacb':'#c8d6ec',floor:n?'#8a7a8e':'#c4a27e',floor2:n?'#6a5a70':'#9c7b5a'});
 X.save();X.globalAlpha=n?.35:.5;for(let i=0;i<60;i++){const sx=-200+(i%10)*150+((i/10|0)%2)*75,sy=120+(i/10|0)*170;if(sx>(o.win==null?820:o.win)-230&&sx<(o.win==null?820:o.win)+300&&sy<900)continue;X.fillStyle=i%3?'#ffffff':'#ffe28a';X.beginPath();for(let k=0;k<10;k++){const r=k%2?6:14,b=k/10*Math.PI*2-Math.PI/2;X.lineTo(sx+Math.cos(b)*r,sy+Math.sin(b)*r)}X.closePath();X.fill()}X.restore();
 const sx=o.shelf==null?330:o.shelf;rr(sx-170,600,340,22,6,'#c99a6a',6);
 X.fillStyle='#e8a06a';ell(sx-110,560,36,40,'#d9935e',6);circ(sx-138,520,14,'#d9935e',5);circ(sx-82,520,14,'#d9935e',5);circ(sx-110,560,10,'#151515',0);
 rr(sx-40,500,70,100,8,'#ff7a7a',6);txt('A',sx-5,550,44,'#fff',0);rr(sx+50,520,90,80,8,'#7ac0ff',6);txt('B',sx+95,560,40,'#fff',0);
 rr(sx-60,330,150,120,8,'#c99a52',6);X.fillStyle='#fde3ea';X.fillRect(sx-46,344,122,92);X.fillStyle='#ffffff';X.beginPath();X.arc(sx+15,385,20,0,7);X.fill();
 ell(560,1500,420,70,n?'rgba(150,170,220,.45)':'rgba(255,200,170,.5)',0);
 if(n){X.save();X.globalCompositeOperation='multiply';X.fillStyle='rgba(60,70,140,.32)';X.fillRect(-3000,-3000,8000,6000);X.restore()}
 const nl=o.nl==null?120:o.nl;rr(nl-30,1180,60,70,14,'#ffe9a8',5);glow(nl,1200,n?420:220,'255,210,130',n?.7:.35);
 if(o.warm)glow(540,900,900,'255,200,140',o.warm)}
// changeTable3(x,y,s): dresser with drawers + changing mat on top (top surface at y-360*s)
function changeTable3(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);rr(-260,-360,520,360,14,'#f1e3cf',7);for(let k=0;k<3;k++){rr(-230,-330+k*108,460,90,10,'#e7d3b6',5);circ(0,-285+k*108,10,'#b08a5a',4)}
 rr(-250,-400,500,48,24,'#9fd8c8',7);X.fillStyle='rgba(255,255,255,.35)';X.fillRect(-220,-392,440,10);X.restore()}

// ---------- craft ladder 2026-11-27 14:00: HALF-HALF split-screen kit + winter street ----------
// splitPanel3(t,topFn,botFn,o): v4 HALF-HALF split screen. topFn(t)/botFn(t) each draw a FULL scene with their own cam() moves;
//  each is shown in its own half, scaled by o.k (default .6) around that half's centre. o.div = divider y (960; animate it to 0
//  so the bottom half takes over the screen, its scale grows to 1). o.grey 0..1 desaturates + cools the top half.
//  o.lt / o.lb = panel tags ('Without Memopai 😩' / 'With Memopai 😌'), o.ovT(t) / o.ovB(t, y0, y1) = screen-space overlays per half.
//  Call capMid() in a shot to move the captions onto the divider (capLow() puts them back); use with every split shot.
function capMid(y=1060){const c=document.getElementById('cap');if(c)c.style.bottom=(1920-y)+'px'}
function capLow(){const c=document.getElementById('cap');if(c)c.style.bottom='310px'}
function splitTag(text,x,y,bg,fg='#fff',a=1){if(a<=0)return;X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=C(a);X.font="900 44px 'Inter Display',Inter,'Noto Color Emoji'";const w=Math.min(700,X.measureText(text).width+64);
 X.shadowColor='rgba(0,0,0,.3)';X.shadowBlur=16;rr(x,y-37,w,74,37,bg,5);X.shadowColor='transparent';txt(text,x+w/2,y+2,44,fg,0,'900 ');X.restore()}
function splitPanel3(t,topFn,botFn,o={}){const div=o.div==null?960:o.div,k=o.k||.6,tk=C(1-div/960);const camO=cam;
 const half=(y0,y1,fn,kk,grey,ov)=>{if(y1-y0<2)return;const cy=y0===0?(Math.min(400,y1*.42)+y1)/2:(y0+y1)/2;X.save();X.setTransform(1,0,0,1,0,0);X.beginPath();X.rect(0,y0,1080,y1-y0);X.clip();
  X.fillStyle='#000';X.fillRect(0,y0,1080,y1-y0);
  cam=function(cx,cyy,z,tt,amp,rot){camO(cx,cyy,z,tt,amp,rot);const m=X.getTransform();X.setTransform(new DOMMatrix().translate(540,cy).scale(kk).translate(-540,-960).multiply(m))};
  X.save();try{fn(t)}finally{cam=camO}X.restore();
  X.setTransform(1,0,0,1,0,0);
  if(grey>0){X.save();X.globalCompositeOperation='saturation';X.fillStyle=`rgba(128,128,128,${.75*grey})`;X.fillRect(0,y0,1080,y1-y0);X.globalCompositeOperation='multiply';X.fillStyle=`rgba(170,185,215,${.55*grey})`;X.fillRect(0,y0,1080,y1-y0);X.restore()}
  if(ov)ov(t,y0,y1);X.restore()};
 half(0,div,topFn,k,o.grey==null?1:o.grey,o.ovT);
 half(div,1920,botFn,lerp(k,1,eo(tk)),0,o.ovB);
 X.setTransform(1,0,0,1,0,0);
 if(div>4&&div<1916){X.fillStyle='#fff';X.fillRect(0,div-6,1080,12);X.fillStyle='rgba(0,0,0,.25)';X.fillRect(0,div+6,1080,6)}
 const ta=(o.tagA==null?1:o.tagA)*(1-tk*3);
 if(o.lt&&div>380)splitTag(o.lt,150,Math.min(340,div-60),'#5b6472','#fff',ta);
 if(o.lb&&div<1500)splitTag(o.lb,150,o.lbY?lerp(o.lbY,div+120,tk):div+120,'#1faa59','#fff',ta)}
// tyreMarks(x,y,s,o): draws tyres over pcar() wheels (same x,y,s,flip): o.kind 'summer' (bald slick + ☀️ badge) | 'winter' (chunky tread + ❄️); o.t, o.spin
function tyreMarks(x,y,s,o={}){const fl=o.flip?-1:1,a=(o.t||0)*(o.spin||0);for(const wx of[-270,270]){const cx=x+wx*s*fl,cy=y-80*s;X.save();X.translate(cx,cy);X.scale(s,s);
 if(o.kind==='winter'){circ(0,0,104,'#1d1d22',8);X.save();X.rotate(a);for(let k=0;k<16;k++){X.save();X.rotate(k*Math.PI/8);rr(-12,-104,24,26,5,'#3a3a44',0);X.restore()}X.restore();circ(0,0,54,'#d6dae0',6);txt('❄️',0,4,48,'#fff',0,'400 ')}
 else{circ(0,0,98,'#3a3a40',8);X.globalAlpha=.35;X.strokeStyle='#8a8a92';X.lineWidth=5;X.beginPath();X.arc(0,0,80,a,a+2.2);X.stroke();X.globalAlpha=1;circ(0,0,52,'#e8e2c8',6);txt('☀️',0,4,48,'#fff',0,'400 ')}
 X.restore()}}
// kidInCar(x,y,s,o): a kid's head peeking from pcar()'s rear window (same x,y,s,flip); o.eyes/o.mouth like sm()
function kidInCar(x,y,s,o={}){const fl=o.flip?-1:1;X.save();X.translate(x,y);X.scale(s*fl,s);X.save();path(()=>{X.moveTo(-270,-265);X.lineTo(-195,-440);X.lineTo(-20,-440);X.lineTo(-20,-265);X.closePath()},null,0);X.clip();
 X.scale(fl,1);const hx=fl*-130;circ(hx,-320,70,'#fff',7);const w=o.wide?1.25:1;ell(hx-22,-335,13*w,17*w,'#151515',0);ell(hx+22,-335,13*w,17*w,'#151515',0);circ(hx-18,-342,4,'#fff',0);circ(hx+26,-342,4,'#fff',0);
 if(o.mouth==='o')circ(hx,-292,12,'#7a2a2a',5);else path(()=>{X.arc(hx,-300,18,0.2,Math.PI-.2)},null,6);
 ell(hx,-385,62,26,o.hairc||'#7a4a2a',6);X.restore();X.restore()}
// snowStreet3(t,o): winter residential street: sky (o.grey overcast / clear cold blue), parallax snowy roofs with lit windows +
//  chimney smoke, snow-laden pines, white pavement, ploughed road with tyre tracks, falling snow, a robin on the fence.
//  o.slope (radians, e.g. -.16) tilts the ground into a hill; ground line ~y 1330.
function snowRoof(x,y,w,h,col,t,k){rr(x,y-h,w,h+40,4,col,0);path(()=>{X.moveTo(x-30,y-h+6);X.lineTo(x+w/2,y-h-120);X.lineTo(x+w+30,y-h+6);X.closePath()},'#7a5a50',0);
 path(()=>{X.moveTo(x-34,y-h+10);X.lineTo(x+w/2,y-h-124);X.lineTo(x+w+34,y-h+10);X.quadraticCurveTo(x+w/2,y-h-40,x-34,y-h+10)},'#f7fbff',0);
 for(let r=0;r<2;r++)for(let c=0;c<2;c++){const lit=rnd(k*7+r*3+c)>.35;rr(x+w*.18+c*w*.42,y-h+50+r*110,w*.22,70,6,lit?'#ffd98a':'#56607a',0);if(lit)glow(x+w*.29+c*w*.42,y-h+85+r*110,90,'255,210,120',.25)}
 const cx=x+w*.72;rr(cx,y-h-110,34,70,3,'#7a5a50',0);for(let s=0;s<5;s++){const ph=(t*.35+s/5+k*.13)%1;X.save();X.globalAlpha=.35*(1-ph);circ(cx+17+Math.sin(ph*6+k)*30,y-h-120-ph*260,18+ph*40,'#e8edf3',0);X.restore()}}
function snowPine(x,y,s){X.save();X.translate(x,y);X.scale(s,s);rr(-14,-40,28,60,4,'#5a3c25',0);for(let i=0;i<3;i++){const w=150-i*38,yy=-40-i*90;path(()=>{X.moveTo(-w,yy);X.lineTo(0,yy-150);X.lineTo(w,yy);X.closePath()},'#2f6a4f',0);path(()=>{X.moveTo(-w*.7,yy-30);X.lineTo(0,yy-150);X.lineTo(w*.7,yy-30);X.quadraticCurveTo(0,yy-70,-w*.7,yy-30)},'#f4f8ff',0)}X.restore()}
function snowStreet3(t,o={}){const g=o.grey;if(g)psky('#8e98a8','#b4bcc8','#d3d8df',1100);else{psky('#6fb2ee','#bfe0fb','#fff2e0',1100);psun(860,330,70,t)}
 pblur(4,()=>{for(let k=0;k<7;k++)snowRoof(-260+k*230,1030,180,200+rnd(k+4)*120,['#c98f7a','#9fb0c8','#d8c3a0','#a8b89a'][k%4],t,k)});
 pblur(1.5,()=>{for(let k=0;k<5;k++)snowPine(-200+k*360+rnd(k)*80,1090,.9+rnd(k+2)*.4)});
 X.save();if(o.slope){X.translate(540,1330);X.rotate(o.slope);X.translate(-540,-1330)}
 X.fillStyle='#eef3f9';X.fillRect(-3000,1060,8000,140);X.fillStyle='#d9e1ea';X.fillRect(-3000,1190,8000,12);
 // fence + robin
 for(let k=-8;k<20;k++){rr(k*70,1080,14,90,3,'#8a6a50',0);rr(k*70-4,1074,22,12,4,'#f7fbff',0)}rr(-3000,1110,8000,10,0,'#8a6a50',0);
 const bx=780+Math.sin(t*.8)*4,hop=Math.abs(Math.sin(t*4))*(Math.sin(t*.9)>.6?14:0);circ(bx,1066-hop,20,'#6a4a3a',4);circ(bx+14,1062-hop,12,'#e2533d',0);circ(bx+20,1052-hop,3,'#151515',0);path(()=>{X.moveTo(bx+30,1056-hop);X.lineTo(bx+44,1060-hop);X.lineTo(bx+30,1064-hop)},'#e8a33a',0);
 const rg=X.createLinearGradient(0,1200,0,1900);rg.addColorStop(0,'#c9d0d9');rg.addColorStop(1,'#aab3bf');X.fillStyle=rg;X.fillRect(-3000,1200,8000,1500);
 X.strokeStyle='rgba(120,130,145,.5)';X.lineWidth=26;for(const ty of[1380,1520]){X.beginPath();X.moveTo(-3000,ty);X.lineTo(5000,ty+10);X.stroke()}
 X.fillStyle='rgba(255,255,255,.85)';for(let k=0;k<40;k++)ell(-600+k*90+rnd(k)*40,1210+rnd(k+5)*30,50+rnd(k+1)*40,14,'#ffffff',0);
 X.restore();if(o.snow!==0)psnow(t,o.grey?.85:.6,o.grey?130:70)}
// tyreShop3(t,o): tyre-change garage on a snowy street: brick front, big 'TYRES' sign with tyre logo, open bay with a lifted car,
//  stacked tyres, an orange board 'FULLY BOOKED · NEXT FREE: <o.next>' that swings in (o.board 0..1)
function tyreStack(x,y,s,n=4){X.save();X.translate(x,y);X.scale(s,s);for(let i=0;i<n;i++){ell(0,-30-i*58,90,32,'#25252b',6);ell(0,-34-i*58,40,13,'#55555e',0)}X.restore()}
function tyreShop3(t,o={}){snowStreet3(t,{grey:o.grey,snow:0});
 rr(60,560,960,520,6,'#a5533f',7);for(let r=0;r<10;r++)for(let c=0;c<12;c++)rr(60+c*80+(r%2)*40,566+r*52,74,46,2,'rgba(0,0,0,.08)',0);
 path(()=>{X.moveTo(40,570);X.lineTo(540,470);X.lineTo(1040,570);X.quadraticCurveTo(540,520,40,570)},'#f7fbff',0);
 rr(200,600,680,120,20,'#151820',7);txt('🛞 TYRES',540,662,84,'#ffd23f',0,'900 ');
 rr(120,760,500,320,10,'#2a2f3a',7);for(let k=0;k<5;k++)rr(130,770+k*30,480,14,4,'#3a4150',0);
 pcar(370,1000,.42,{t,col:'#4a8fe0',col2:'#3570b8'});line([[260,1004],[260,1080]],14,'#e0a020');line([[480,1004],[480,1080]],14,'#e0a020');
 tyreStack(720,1080,.8,5);tyreStack(880,1080,.8,4);
 const b=o.board||0;if(b>0){X.save();X.translate(740,800);X.rotate(Math.sin(t*3)*.03*(1-b)+(1-eo(b))*.6);X.scale(eo(b)*1.3,eo(b)*1.3);line([[0,-60],[0,-150]],8,'#444');
  rr(-230,-60,460,230,18,'#ff8a1f',7);txt('FULLY BOOKED',0,0,50,'#fff',0,'900 ');txt('NEXT FREE:',0,64,34,'#151515',0,'800 ');txt(o.next||'11 DEC',0,118,52,'#151515',0,'900 ');X.restore()}}

// craft ladder 2026-11-27 19:00 (LIFE WITH vs WITHOUT 'boiler first frost'): HOME HEATING + REWIND kit
// radiator3(x,yFloor,s,{ice,warm,t}) wall radiator with icicles (ice 0..1) or glowing heat waves (warm 0..1)
function radiator3(x,y,s=1,o={}){const t=o.t||0,ice=o.ice||0,wm=o.warm||0;X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.18;ell(0,4,200,18,'#000',0);X.globalAlpha=1;
 rr(-170,-20,14,30,4,'#cfd6dd',4);rr(156,-20,14,30,4,'#cfd6dd',4);
 const body=wm>0?`rgb(${lerp(236,255,wm)|0},${lerp(240,226,wm)|0},${lerp(245,205,wm)|0})`:'#eef2f6';
 rr(-190,-250,380,240,18,body,7);
 for(let k=-4;k<=4;k++){X.fillStyle='rgba(0,0,0,.08)';X.fillRect(k*40-4,-236,8,212);X.fillStyle='rgba(255,255,255,.7)';X.fillRect(k*40+6,-236,5,212)}
 circ(178,-40,14,'#c9a24a',4);
 if(wm>0){glow(0,-130,330*wm+60,'255,170,90',.55*wm);X.save();X.strokeStyle=`rgba(255,200,150,${.55*wm})`;X.lineWidth=6;X.lineCap='round';for(let k=-2;k<=2;k++){X.beginPath();for(let i=0;i<=20;i++){const yy=-270-i*14,xx=k*70+Math.sin(i*.6-t*5+k)*12;i?X.lineTo(xx,yy):X.moveTo(xx,yy)}X.stroke()}X.restore()}
 if(ice>0){X.save();for(let k=0;k<9;k++){const ix=-160+k*40+(k%2)*6,L=(40+rnd(k+3)*70)*ice;X.fillStyle='rgba(205,235,255,.95)';X.strokeStyle='#6fa6d6';X.lineWidth=4;X.beginPath();X.moveTo(ix-11,-12);X.lineTo(ix+11,-12);X.lineTo(ix+1,-12+L);X.closePath();X.fill();X.stroke();
  const dp=((t*.7+rnd(k))%1);if(k%3==0){X.fillStyle='rgba(170,215,255,.9)';X.beginPath();X.ellipse(ix+1,-12+L+dp*40,4,6,0,0,7);X.fill()}}
  X.fillStyle='rgba(225,245,255,.9)';X.beginPath();X.roundRect(-195,-262,390,22,10);X.fill();X.restore()}
 X.restore()}
// boiler3(x,yCentre,s,{err,on,t}) wall boiler: blinking red error code or green temp + live flame
function boiler3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 for(const px of[-60,-20,20,60]){rr(px-9,150,18,170,6,px%40?'#c98a4a':'#b8bec6',5)}
 X.globalAlpha=.25;rr(-128,-162,268,330,26,'#000',0);X.globalAlpha=1;
 rr(-140,-175,280,330,26,'#f7f8fa',7);rr(-140,95,280,60,0,'#e3e6ea',0);X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.roundRect(-140,-175,280,330,26);X.stroke();
 rr(-90,-120,180,90,14,'#20262e',6);
 if(o.err){const bl=Math.sin(t*9)>0;if(bl){glow(0,-75,170,'255,60,60',.5);txt('E119',0,-75,54,'#ff4d4d',0,'900 ')}X.fillStyle=bl?'#ff4d4d':'#5a1e1e';X.beginPath();X.arc(95,-140,10,0,7);X.fill()}
 else{txt('60°',0,-75,54,'#7cf0a0',0,'900 ');X.fillStyle='#7cf0a0';X.beginPath();X.arc(95,-140,10,0,7);X.fill()}
 rr(-55,0,110,70,12,'#151a20',5);
 if(o.on){X.save();X.beginPath();X.rect(-50,5,100,60);X.clip();for(let k=-2;k<=2;k++){const h=34+Math.sin(t*14+k*2)*10;X.fillStyle=k%2?'#4aa8ff':'#ff9a3c';X.beginPath();X.moveTo(k*18-8,62);X.quadraticCurveTo(k*18,62-h*1.3,k*18+8,62);X.fill()}X.restore();glow(0,40,140,'255,160,80',.5)}
 for(const bx of[-60,0,60]){circ(bx,120,11,'#9aa3ad',4)}
 X.restore()}
// breath3(x,y,t,a): little frosty breath puffs drifting up-left from a mouth
function breath3(x,y,t,a=1,dir=-1){if(a<=0)return;X.save();for(let k=0;k<3;k++){const p=((t*.9+k/3)%1);X.globalAlpha=a*(1-p)*.75;X.fillStyle='#eef6ff';X.beginPath();X.ellipse(x+dir*(20+p*110),y-p*70,18+p*46,12+p*28,0,0,7);X.fill()}X.restore()}
// duvet3(x,yFeet,s,{t,shiver,col}) a quilted duvet wrapped around a SEATED sm() (draw after the character)
function duvet3(x,y,s=1,o={}){const t=o.t||0,sh=o.shiver?Math.sin(t*38)*4:0,c=o.col||'#9cc3e6';X.save();X.translate(x+sh,y);X.scale(s,s);
 X.fillStyle=c;X.strokeStyle='#151515';X.lineWidth=8;X.beginPath();X.moveTo(-150,-585);X.quadraticCurveTo(0,-625,150,-585);X.quadraticCurveTo(260,-400,240,-150);X.quadraticCurveTo(120,-90,0,-110);X.quadraticCurveTo(-140,-90,-250,-150);X.quadraticCurveTo(-270,-400,-150,-585);X.closePath();X.fill();X.stroke();
 X.save();X.clip();X.strokeStyle='rgba(40,70,110,.25)';X.lineWidth=5;for(let k=-3;k<=3;k++){X.beginPath();X.moveTo(k*80,-700);X.lineTo(k*80+30,-80);X.stroke()}for(let k=0;k<6;k++){X.beginPath();X.moveTo(-300,-600+k*90);X.lineTo(300,-590+k*90);X.stroke()}
 X.fillStyle='rgba(255,255,255,.18)';X.beginPath();X.ellipse(-90,-480,60,140,-.2,0,7);X.fill();X.restore();
 X.restore()}
// winFX(t,wx,{snow,frost,leaves}) weather INSIDE a proom() window (wx = o.win): snowfall, frosted corners or falling autumn leaves
function winFX(t,wx,o={}){X.save();X.beginPath();X.rect(wx-190,280,380,520);X.clip();
 if(o.snow){for(let k=0;k<40;k++){const xx=wx-190+((k*97)%380)+Math.sin(t*1.3+k)*10,yy=280+((k*173+t*(50+(k%5)*14))%540);X.globalAlpha=.85;X.fillStyle='#ffffff';X.beginPath();X.arc(xx,yy,3+(k%3)*2,0,7);X.fill()}X.globalAlpha=1;X.fillStyle='#eef4ff';X.beginPath();X.ellipse(wx,815,260,60,0,0,7);X.fill()}
 if(o.leaves){const cs=['#e8792f','#d9532b','#f2b134','#b5651d'];for(let k=0;k<12;k++){const xx=wx-190+((k*61)%380)+Math.sin(t*1.5+k)*30,yy=280+((k*131+t*(60+(k%4)*12))%540);X.save();X.translate(xx,yy);X.rotate(t*2+k);X.fillStyle=cs[k%4];X.beginPath();X.ellipse(0,0,14,7,0,0,7);X.fill();X.restore()}}
 if(o.frost){const f=o.frost;for(const[cx,cy]of[[wx-190,280],[wx+190,280],[wx-190,800],[wx+190,800]]){const g=X.createRadialGradient(cx,cy,0,cx,cy,170);g.addColorStop(0,`rgba(240,248,255,${.9*f})`);g.addColorStop(1,'rgba(240,248,255,0)');X.fillStyle=g;X.fillRect(cx-180,cy-180,360,360)}
  X.strokeStyle=`rgba(255,255,255,${.6*f})`;X.lineWidth=2;for(let k=0;k<14;k++){const a=rnd(k)*6.28,cx=wx+(k%2?-170:170),cy=k<7?300:780;X.beginPath();X.moveTo(cx,cy);X.lineTo(cx+Math.cos(a)*60,cy+Math.sin(a)*60);X.stroke()}}
 X.restore()}
// calPage3(x,y,s,{m,d,rot}) tear-off calendar page (red band = month, giant day number)
function calPage3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);X.globalAlpha=.25;rr(-112,-132,236,276,18,'#000',0);X.globalAlpha=1;rr(-120,-140,240,280,18,'#ffffff',7);
 X.save();X.beginPath();X.roundRect(-120,-140,240,280,18);X.clip();X.fillStyle='#e63b3b';X.fillRect(-120,-140,240,80);X.restore();X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.roundRect(-120,-140,240,280,18);X.stroke();
 txt(o.m||'JAN',0,-100,52,'#ffffff',0,'900 ');txt(o.d||'9',0,40,150,'#151515',0,'900 ');for(const hx of[-60,60])circ(hx,-140,10,'#9aa3ad',4);X.restore()}
// vhsRewind3(t,p,word) full-screen VHS rewind overlay: scanlines, colour split band, ◀◀ chip, big month word
function vhsRewind3(t,p,word){X.save();X.setTransform(1,0,0,1,0,0);
 X.fillStyle='rgba(20,10,60,.22)';X.fillRect(0,0,1080,1920);
 X.fillStyle='rgba(255,255,255,.07)';for(let y=(t*900)%8;y<1920;y+=8)X.fillRect(0,y,1080,3);
 const by=((t*1400)%2300)-200;X.globalCompositeOperation='screen';X.fillStyle='rgba(255,40,120,.25)';X.fillRect(0,by,1080,60);X.fillStyle='rgba(40,220,255,.25)';X.fillRect(0,by+40,1080,40);X.globalCompositeOperation='source-over';
 for(let k=0;k<160;k++){X.fillStyle=`rgba(255,255,255,${rnd(k+Math.floor(t*30))*.35})`;X.fillRect(rnd(k*3+Math.floor(t*30))*1080,rnd(k*7+Math.floor(t*30))*1920,3,2)}
 const a=C(p*4);X.globalAlpha=a;txt('◀◀ REWIND',360,560,58,'#ffffff',12,'900 ');
 if(word){const k=eo(C((p-.25)*2.5));X.translate(540,960);X.scale(lerp(1.6,1,k),lerp(1.6,1,k));X.globalAlpha=k;txt(word,0,0,150,'#ffd23f',22,'900 ')}
 X.restore()}

// ===== craft ladder 2026-11-27 20:00 (STORY 2 'sheets'): studio3() sunny studio-flat set, bed3() messy/fresh bed, sheetFling3(), fly3(), poster3()
// poster3(x,y,w,h,kind,rot) taped wall poster: 'wave' (sunset waves), 'planet', 'band' (generic gig poster, invented name)
function poster3(x,y,w,h,kind='wave',rot=0){X.save();X.translate(x,y);X.rotate(rot);X.globalAlpha=.25;X.fillStyle='#000';X.fillRect(-w/2+8,-h/2+10,w,h);X.globalAlpha=1;
 const g=X.createLinearGradient(0,-h/2,0,h/2);
 if(kind=='wave'){g.addColorStop(0,'#ff9a5a');g.addColorStop(.55,'#ffd27a');g.addColorStop(.56,'#3f8fc4');g.addColorStop(1,'#1f5a8a')}else if(kind=='planet'){g.addColorStop(0,'#1d1f4a');g.addColorStop(1,'#46307a')}else{g.addColorStop(0,'#e84a5f');g.addColorStop(1,'#a8324a')}
 X.fillStyle=g;X.fillRect(-w/2,-h/2,w,h);X.save();X.beginPath();X.rect(-w/2,-h/2,w,h);X.clip();
 if(kind=='wave'){X.fillStyle='#fff3c8';X.beginPath();X.arc(0,h*.02,w*.2,Math.PI,0);X.fill();X.strokeStyle='rgba(255,255,255,.6)';X.lineWidth=5;for(let k=0;k<4;k++){X.beginPath();for(let i=0;i<=10;i++){const xx=-w/2+i*w/10,yy=h*.14+k*h*.09+Math.sin(i*1.3+k)*6;i?X.lineTo(xx,yy):X.moveTo(xx,yy)}X.stroke()}}
 else if(kind=='planet'){for(let k=0;k<14;k++){X.fillStyle='#fff';X.globalAlpha=.7;X.fillRect(-w/2+((k*53)%w),-h/2+((k*97)%h),4,4)}X.globalAlpha=1;X.fillStyle='#ffb84a';X.beginPath();X.arc(0,0,w*.24,0,7);X.fill();X.strokeStyle='#ffe2a0';X.lineWidth=7;X.beginPath();X.ellipse(0,0,w*.4,w*.1,-.3,0,7);X.stroke()}
 else{X.fillStyle='#ffe14d';X.font=`900 ${w*.2}px Nunito, sans-serif`;X.textAlign='center';X.fillText('LIVE',0,-h*.18);X.fillStyle='#fff';X.beginPath();X.arc(0,h*.12,w*.18,0,7);X.fill();X.fillStyle='#151515';X.fillRect(-w*.03,h*.0,w*.06,h*.22)}
 X.restore();X.strokeStyle='#151515';X.lineWidth=5;X.strokeRect(-w/2,-h/2,w,h);X.fillStyle='rgba(255,255,255,.75)';for(const[a,b]of[[-1,-1],[1,-1]]){X.save();X.translate(a*w/2,b*h/2);X.rotate(a*.6);X.fillRect(-22,-9,44,18);X.restore()}X.restore()}
// fly3(x,y,t,a) tiny fly doing loops around (x,y)
function fly3(x,y,t,a=1){if(a<=0)return;const fx=x+Math.sin(t*4.1)*70+Math.sin(t*9.3)*18,fy=y+Math.cos(t*3.3)*45+Math.sin(t*11)*10;X.save();X.globalAlpha=C(a);
 X.strokeStyle='rgba(30,30,30,.35)';X.lineWidth=2;X.setLineDash([4,6]);X.beginPath();for(let k=0;k<12;k++){const tt=t-k*.03;const px=x+Math.sin(tt*4.1)*70+Math.sin(tt*9.3)*18,py=y+Math.cos(tt*3.3)*45+Math.sin(tt*11)*10;k?X.lineTo(px,py):X.moveTo(px,py)}X.stroke();X.setLineDash([]);
 const fl=Math.sin(t*90)*.5;X.fillStyle='rgba(220,235,255,.8)';X.strokeStyle='#151515';X.lineWidth=2;X.beginPath();X.ellipse(fx-6,fy-9,9,5,-.6+fl,0,7);X.fill();X.stroke();X.beginPath();X.ellipse(fx+6,fy-9,9,5,.6-fl,0,7);X.fill();X.stroke();circ(fx,fy,7,'#222',0);X.restore()}
// studio3(t,o) sunny student/studio flat: day window with curtains + light shaft, posters, shelf with books + headphones + cactus, string lights,
//   desk with laptop + mug pile at the left, clothes chair, wall clock, floating dust in the sun, a bird crossing the window. o.win (x), o.sunday (brighter), o.clock [h,m]
function studio3(t,o={}){const wx=o.win==null?800:o.win;
 proom(t,{win:wx,plant:o.plant==null?960:o.plant,frame:null,lamp:0,wall:'#cfe6e0',wall2:'#b6d4cc',floor:'#d8a874',floor2:'#b07e50',curtain:'#f2b544',curtain2:'#d8932a'});
 // bird crossing the window
 const bp=((t*.18)%1);if(bp<.5){const bx=wx-200+bp*2*400,by=420+Math.sin(bp*20)*14;X.save();X.beginPath();X.rect(wx-190,280,380,520);X.clip();X.strokeStyle='#2a2a3a';X.lineWidth=5;X.beginPath();const w=Math.sin(t*14)*10;X.moveTo(bx-18,by-w);X.quadraticCurveTo(bx-8,by-6,bx,by);X.quadraticCurveTo(bx+8,by-6,bx+18,by-w);X.stroke();X.restore()}
 strlights(t,190,4,70);
 poster3(260,520,190,260,'wave',-.05);poster3(470,470,150,200,'planet',.04);
 // shelf
 X.save();rr(90,720,420,22,6,'#8a5a34',5);const bk=['#e8584a','#4a8fe0','#ffd23f','#5bb36a','#a066d0','#ff8a3d'];for(let k=0;k<6;k++)rr(110+k*34,720-90-(k%3)*14,28,90+(k%3)*14,4,bk[k],4);
 X.save();X.translate(370,680);X.strokeStyle='#151515';X.lineWidth=12;X.beginPath();X.arc(0,0,34,Math.PI,0);X.stroke();rr(-46,-6,22,40,8,'#333',4);rr(24,-6,22,40,8,'#333',4);X.restore();
 rr(440,670,50,50,8,'#d8774a',4);ell(465,650,16,30,'#4f9a50',4);X.restore();
 if(o.clock)wclock(640,560,.62,o.clock[0],o.clock[1]);
 // desk at the left
 X.save();rr(-140,1060,520,26,6,'#a7724a',6);rr(-120,1086,26,170,4,'#7c5232',5);rr(330,1086,26,170,4,'#7c5232',5);
 laptop3(150,1060,.42,{mode:'off',t});mugpile3(320,1060,.32,{t,wob:0});X.restore();
 // dust in the sun shaft
 X.save();for(let k=0;k<22;k++){const ph=(t*.05+k*.137)%1,dx=wx-150+((k*71)%300)+ph*240,dy=820+((k*113)%520)-ph*60;X.globalAlpha=.55*Math.sin(ph*Math.PI);circ(dx,dy,3+(k%3),'#fff8d8',0)}X.restore();
 rays(wx,280,t,'255,244,214',o.sunday?.09:.06,7,1700)}
// bed3(x,y,s,o) side-on single bed (headboard left). y = floor line. o.fresh = crisp white + blue stripe; messy = crumpled beige duvet with stains,
//   crumbs, drool spot, a striped mystery sock poking out (o.sock 0..1 pops it), o.t for sock wiggle; o.lift 0..1 folds the duvet corner at the foot up (the hand draws the flap)
function bed3(x,y,s=1,o={}){const t=o.t||0,fr=o.fresh;X.save();X.translate(x,y);X.scale(s,s);gshadow(0,0,520,.3);const UNDER=o.under;
 rr(-450,-70,30,70,6,'#6e4528',5);rr(420,-70,30,70,6,'#6e4528',5);
 const hg=X.createLinearGradient(0,-640,0,-60);hg.addColorStop(0,'#c08a58');hg.addColorStop(1,'#9a6a40');X.fillStyle=hg;X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.roundRect(-500,-640,70,580,22);X.fill();X.stroke();
 rr(-470,-210,930,150,18,'#b07a4a',7);
 rr(-440,-300,890,100,22,fr?'#ffffff':'#ece4d4',7);
 // pillow
 X.save();X.translate(-330,-330);X.rotate(fr?0:-.08);rr(-110,-60,220,110,46,fr?'#ffffff':'#f1ead8',7);if(!fr){X.globalAlpha=.35;ell(30,10,26,16,'#c2a46a',0);X.globalAlpha=1}X.restore();
 if(UNDER)UNDER();
 // duvet
 const top=fr?-318:-340;X.fillStyle=fr?'#f8fbff':'#c9bca4';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-230,-200);
 if(fr){X.lineTo(-230,top);X.lineTo(460,top);X.lineTo(470,-150);X.lineTo(-230,-150)}else{X.lineTo(-240,top+20);const bumps=[[-150,top-30],[-40,top+5],[60,top-40],[170,top-5],[280,top-35],[380,top+8],[455,top-12]];let px=-240;for(const[bx,by]of bumps){X.quadraticCurveTo((px+bx)/2,by-28,bx,by);px=bx}X.quadraticCurveTo(480,-250,470,-140);X.quadraticCurveTo(300,-120,120,-150);X.quadraticCurveTo(-60,-125,-240,-150)}
 X.closePath();X.fill();X.stroke();
 if(fr){X.fillStyle='#7fb2e0';X.fillRect(-226,-250,692,26);X.strokeStyle='rgba(0,0,0,.2)';X.lineWidth=3;X.strokeRect(-226,-250,692,26);rr(-232,top-6,120,40,12,'#ffffff',5)}
 else{X.strokeStyle='rgba(80,60,40,.35)';X.lineWidth=5;for(const[a,b,c,d]of[[-180,-300,-90,-210],[0,-310,60,-200],[200,-300,150,-190],[340,-305,400,-210]]){X.beginPath();X.moveTo(a,b);X.quadraticCurveTo((a+c)/2+30,(b+d)/2,c,d);X.stroke()}
  X.globalAlpha=.4;ell(-60,-250,44,22,'#8a6a3a',0);ell(250,-230,30,16,'#8a6a3a',0);X.globalAlpha=1;
  for(let k=0;k<14;k++)circ(-180+((k*67)%600),-330+((k*31)%40)+(k%2)*6,4+(k%3),'#d9a24a',0);
  const sp=o.sock==null?1:C(o.sock);if(sp>0){X.save();X.translate(150,-160+(1-eo(sp))*20);X.rotate(.5+Math.sin(t*5)*.06*sp);X.globalAlpha=sp;sock3(0,0,1.15,{t,clean:1});X.restore()}}
 X.restore()}
// sheetFling3(x,y,s,p,t) fresh white sheet thrown up and floating down onto a bed (p 0..1); x,y = bed centre at mattress top
function sheetFling3(x,y,s,p,t){if(p<=0||p>=1)return;X.save();X.translate(x,y);X.scale(s,s);const up=Math.sin(p*Math.PI),h=-80-up*420,amp=(1-p)*70,w=470+up*40;
 X.fillStyle='rgba(255,255,255,.96)';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-w,h+60);
 for(let i=0;i<=12;i++){const xx=-w+i*(2*w/12),yy=h+Math.sin(i*.9+t*9)*amp-Math.sin(i/12*Math.PI)*up*60;X.lineTo(xx,yy)}
 X.lineTo(w,h+120+up*80);for(let i=12;i>=0;i--){const xx=-w+i*(2*w/12),yy=h+140+up*100+Math.sin(i*.8+t*7)*amp*.6;X.lineTo(xx,yy)}X.closePath();X.fill();X.stroke();
 X.strokeStyle='rgba(120,150,200,.35)';X.lineWidth=5;for(let k=-2;k<=2;k++){X.beginPath();X.moveTo(k*160,h+20);X.quadraticCurveTo(k*160+30,h+80,k*160,h+130+up*60);X.stroke()}X.restore()}

// craft ladder 2026-11-28 08:00 (coat shrunk): porch3(t,{frost,snow,night}) frosty front doorstep set: brick house wall, red front door with wreath-free brass knocker + number, frosted sash window with warm light, porch lamp, boot rack + doormat 'HELLO', potted bay tree with frost, snowy hedge + parallax street with parked car + passer-by; heightMarks3(x,y,s,marks,grow) pencil height marks on a white door frame; coatRack3(x,y,s) shop rail of hanging puffer coats
function porch3(t,o={}){const hz=1500;const g=X.createLinearGradient(0,-600,0,hz);g.addColorStop(0,'#9db8d6');g.addColorStop(1,'#dfe9f3');X.fillStyle=g;X.fillRect(-3000,-3000,8000,6000);
 // far street layer (blurred): houses across the road
 pblur(3,()=>{for(let k=-3;k<6;k++){const hx=k*330-200,hh=420+(k%3)*60;X.fillStyle=['#b9c6d6','#c8b8a8','#aab9c9'][((k%3)+3)%3];X.fillRect(hx,520-hh+400,300,hh);X.fillStyle='#e8eef5';X.beginPath();X.moveTo(hx-14,920-hh);X.lineTo(hx+150,820-hh);X.lineTo(hx+314,920-hh);X.fill();for(let w=0;w<2;w++){X.fillStyle=(k+w)%2?'#ffd98a':'#7d8fa6';X.fillRect(hx+50+w*130,960-hh+60,70,90)}}});
 // parked car + passer-by (background life)
 X.save();X.globalAlpha=.9;const cx2=-120+((t*40)%60);rr(cx2,1080,360,120,40,'#6d8fb3',6);rr(cx2+60,1020,220,90,40,'#86a6c6',6);circ(cx2+80,1200,40,'#222',0);circ(cx2+290,1200,40,'#222',0);X.fillStyle='#fff';X.fillRect(cx2+70,1018,200,10);X.restore();
 const px=((t*90)%1800)-300;X.save();X.globalAlpha=.75;sm(px,1260,.32,{walk:t,noshadow:1,hair:'spike',puffer:'#3a6ea5'});X.restore();
 // pavement + snow
 X.fillStyle='#c9d2dc';X.fillRect(-3000,1240,8000,600);X.fillStyle='#f4f8fc';X.beginPath();X.moveTo(-3000,1260);for(let k=-30;k<60;k++)X.quadraticCurveTo(k*100+50,1240+Math.sin(k)*10,k*100+100,1262);X.lineTo(5000,1300);X.lineTo(-3000,1300);X.fill();
 // house wall (brick) right side + door
 X.fillStyle='#b5523b';X.fillRect(520,-1200,2600,2900);X.strokeStyle='rgba(60,20,10,.28)';X.lineWidth=3;for(let yy=-1200;yy<1700;yy+=46){X.beginPath();X.moveTo(520,yy);X.lineTo(3200,yy);X.stroke();for(let xx=520+((yy/46)%2?0:50);xx<3200;xx+=100){X.beginPath();X.moveTo(xx,yy);X.lineTo(xx,yy+46);X.stroke()}}
 // door frame + door
 rr(600,280,420,1420,8,'#f2efe9',8);rr(640,320,340,1380,6,'#c62828',7);for(const[yy,hh]of[[380,360],[800,360],[1220,380]]){X.strokeStyle='rgba(0,0,0,.25)';X.lineWidth=6;X.strokeRect(680,yy,260,hh)}
 circ(930,1030,18,'#e0b94a',5);rr(760,640,100,26,8,'#e0b94a',4);X.fillStyle='#3a2a10';X.font='bold 40px Arial';X.textAlign='center';X.fillText('12',810,610);
 // porch lamp (warm glow)
 X.save();const lg=X.createRadialGradient(1100,520,10,1100,520,260);lg.addColorStop(0,'rgba(255,214,140,.75)');lg.addColorStop(1,'rgba(255,214,140,0)');X.fillStyle=lg;X.fillRect(800,200,600,700);X.restore();rr(1080,470,44,90,12,'#2a2a2a',4);circ(1102,530,16,'#ffe2a0',0);
 // frosted window left of door (on wall start)
 // steps + doormat
 rr(560,1690,520,50,6,'#9aa3ad',6);rr(520,1736,600,60,6,'#8a939d',6);rr(660,1650,300,44,10,'#7a5a3a',5);X.fillStyle='#f3e2c0';X.font='bold 26px Arial';X.textAlign='center';X.fillText('HELLO',810,1682);
 // potted bay tree with frost
 rr(420,1560,150,170,14,'#5a6b7a',6);circ(495,1380,110,'#3f7a4a',7);circ(455,1300,70,'#4f8a5a',6);X.save();X.globalAlpha=.7;X.fillStyle='#fff';for(let k=0;k<14;k++)circ(420+rnd(k)*160,1270+rnd(k+4)*200,7,'#ffffff',0);X.restore();
 // snowy hedge left foreground
 X.fillStyle='#2f5e3c';X.beginPath();X.ellipse(-60,1600,360,260,0,0,7);X.fill();X.fillStyle='#f7fbff';X.beginPath();X.ellipse(-60,1400,330,70,0,0,7);X.fill();
 // falling snow
 X.save();X.fillStyle='#fff';for(let k=0;k<70;k++){const sx=(rnd(k)*1600-200+Math.sin(t+k)*30),sy=((t*(60+rnd(k+2)*80)+rnd(k+7)*2200)%2200)-200;X.globalAlpha=.5+rnd(k+1)*.5;X.beginPath();X.arc(sx,sy,3+rnd(k+3)*5,0,7);X.fill()}X.restore()}
function heightMarks3(x,y,s,marks,grow){X.save();X.translate(x,y);X.scale(s,s);rr(-70,-1500,140,1600,6,'#f6f3ee',6);X.fillStyle='#333';X.font='bold 30px Arial';X.textAlign='left';
 for(const m of marks){X.strokeStyle='#444';X.lineWidth=5;X.beginPath();X.moveTo(-60,-m.h);X.lineTo(40,-m.h);X.stroke();X.fillText(m.l,50,-m.h+10)}X.restore()}
function coatRack3(x,y,s,cols){X.save();X.translate(x,y);X.scale(s,s);line([[-300,-520],[300,-520]],14,'#6b6b6b');line([[-280,-520],[-300,0]],12,'#6b6b6b');line([[280,-520],[300,0]],12,'#6b6b6b');
 (cols||['#2e7d32','#1565c0','#f9a825','#6a1b9a','#e53935']).forEach((c,k)=>{const cx=-220+k*110;line([[cx,-520],[cx,-490]],5,'#333');X.fillStyle=c;X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.moveTo(cx-60,-480);X.lineTo(cx+60,-480);X.quadraticCurveTo(cx+80,-330,cx+66,-200);X.lineTo(cx-66,-200);X.quadraticCurveTo(cx-80,-330,cx-60,-480);X.fill();X.stroke();for(let yy=-430;yy>-480+300;yy-=0)break;X.strokeStyle='rgba(0,0,0,.2)';X.lineWidth=4;for(let yy=-420;yy<-210;yy+=55){X.beginPath();X.moveTo(cx-62,yy);X.lineTo(cx+62,yy);X.stroke()}});X.restore()}
// craft ladder 2026-11-28 12:00 (parcel reel): videoCall3() laptop video call with a live scene inside + self-view + call bar; catNap3() curled sleeping cat (breathing, zzz); postFront3() post-office shop front; postCounter3() post-office counter set; hallTable3() hall console + coat hooks; boxOpen3() open empty parcel box; scarf3() knitted scarf at a character's neck; sm o.hair='afro'
function videoCall3(x,y,s,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);gshadow(0,24,330,.3);
 path(()=>{X.moveTo(-320,0);X.lineTo(320,0);X.lineTo(360,32);X.lineTo(-360,32);X.closePath()},'#aab3bd',7);rr(-300,-420,600,412,22,'#2e3440',8);
 X.save();X.beginPath();X.roundRect(-276,-396,552,364,10);X.clip();
 if(o.fn){X.save();X.translate(0,-214);o.fn(t);X.restore()}
 X.fillStyle='rgba(0,0,0,.45)';X.fillRect(-276,-396,552,46);txt('🎄 '+(o.name||'Grandpa')+' · '+(o.time||'19:04'),-110,-373,24,'#fff',0,'800 ');
 circ(236,-373,10,'#ff3b4e',0);
 rr(150,-150,110,104,10,'#3b4f6b',4);circ(205,-104,24,o.selfc||'#c08457',0);rr(185,-80,40,30,10,'#3f9a6a',0);
 circ(-40,-70,24,'#ff3b4e',0);txt('📞',-40,-70,22,'#fff',0,'800 ');circ(20,-70,24,'rgba(255,255,255,.3)',0);txt('🎤',20,-70,20,'#fff',0,'800 ');
 X.restore();circ(0,-408,5,'#111',0);X.restore()}
function catNap3(x,y,s=1,o={}){const t=o.t||0,c=o.col||'#f2a24e',st=o.stripe||'#d9782a',br=1+Math.sin(t*2.2)*.03;X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);
 X.globalAlpha=.2;ell(0,6,150,18,'#000',0);X.globalAlpha=1;
 X.lineCap='round';X.strokeStyle='#151515';X.lineWidth=30;X.beginPath();X.moveTo(110,-20);X.quadraticCurveTo(170,-10,120,30);X.stroke();X.strokeStyle=c;X.lineWidth=20;X.stroke();
 X.save();X.scale(1,br);ell(0,-50,135,62,c,7);X.restore();
 X.save();X.beginPath();X.ellipse(0,-50,135,62,0,0,7);X.clip();X.strokeStyle=st;X.lineWidth=12;for(const dx of[-40,0,40,80]){X.beginPath();X.moveTo(dx,-115);X.quadraticCurveTo(dx+12,-60,dx,-5);X.stroke()}X.restore();
 const hx=-105,hy=-58;path(()=>{X.moveTo(hx-48,hy-20);X.lineTo(hx-40,hy-72);X.lineTo(hx-10,hy-40);X.closePath()},c,6);path(()=>{X.moveTo(hx+10,hy-42);X.lineTo(hx+38,hy-74);X.lineTo(hx+46,hy-22);X.closePath()},c,6);
 circ(hx,hy,52,c,7);X.strokeStyle='#151515';X.lineWidth=5;for(const d of[-1,1]){X.beginPath();X.arc(hx+d*20,hy-4,11,.15*Math.PI,.85*Math.PI);X.stroke()}
 circ(hx,hy+12,6,'#e2508a',0);X.beginPath();X.moveTo(hx-60,hy+14);X.lineTo(hx-24,hy+10);X.moveTo(hx+60,hy+14);X.lineTo(hx+24,hy+10);X.lineWidth=3;X.stroke();
 if(o.mad){X.lineWidth=6;X.beginPath();X.moveTo(hx-34,hy-30);X.lineTo(hx-8,hy-22);X.moveTo(hx+34,hy-30);X.lineTo(hx+8,hy-22);X.stroke()}
 if(o.zzz!==0){for(let k=0;k<3;k++){const u=((t*.6+k/3)%1);X.globalAlpha=Math.sin(u*Math.PI);txt('z',hx-30+u*70,hy-80-u*120,30+k*6,'#5b6b8c',0,'900 ')}X.globalAlpha=1}
 X.restore()}
function boxOpen3(x,y,s=1){X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.22;ell(0,6,230,22,'#000',0);X.globalAlpha=1;
 path(()=>{X.moveTo(-190,-170);X.lineTo(-250,-250);X.lineTo(-120,-240);X.lineTo(-80,-170);X.closePath()},'#d9a86a',6);
 path(()=>{X.moveTo(190,-170);X.lineTo(260,-240);X.lineTo(130,-250);X.lineTo(80,-170);X.closePath()},'#d9a86a',6);
 rr(-190,-170,380,170,4,'#c9945a',6);rr(-160,-130,120,70,6,'#fff',3);txt('To: Grandpa',-100,-95,18,'#333',0,'800 ');X.restore()}
function hallTable3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);
 rr(-210,-26,420,26,6,'#8a5a3a',6);rr(-190,0,20,190,4,'#6e4a2e',5);rr(170,0,20,190,4,'#6e4a2e',5);rr(-170,110,340,14,4,'#6e4a2e',4);
 if(o.keys!==0)keyhook(0,-470,.9,1);
 rr(-160,-560,120,26,10,'#a7724a',4);X.fillStyle='#3f6fb5';X.beginPath();X.moveTo(-150,-540);X.quadraticCurveTo(-190,-380,-150,-300);X.lineTo(-60,-300);X.quadraticCurveTo(-40,-420,-80,-540);X.closePath();X.fill();X.strokeStyle='#151515';X.lineWidth=6;X.stroke();
 X.fillStyle='#c8553d';X.beginPath();X.moveTo(-90,-540);X.quadraticCurveTo(-60,-420,-80,-330);X.lineTo(10,-330);X.quadraticCurveTo(10,-430,-20,-540);X.closePath();X.fill();X.stroke();
 X.restore()}
function scarf3(x,y,s,col='#e2353a'){const ny=y-640*s;X.save();X.translate(x,ny);X.scale(s,s);X.lineJoin='round';
 rr(-70,-26,140,52,24,col,7);X.strokeStyle='rgba(255,255,255,.55)';X.lineWidth=6;for(const dx of[-40,0,40]){X.beginPath();X.moveTo(dx,-20);X.lineTo(dx,20);X.stroke()}
 X.save();X.rotate(.12);rr(20,10,46,150,14,col,7);X.fillStyle='#fff';for(let k=0;k<4;k++)X.fillRect(24+k*11,160,6,22);X.restore();X.restore()}
function postFront3(x,y,s=1,o={}){const t=o.t||0,nt=o.night||0;X.save();X.translate(x,y);X.scale(s,s);
 rr(-330,-620,660,620,8,'#f4d35e',8);rr(-350,-660,700,70,10,'#c8323c',7);txt('📮 POST OFFICE',0,-625,46,'#fff',0,'900 ');
 rr(-280,-520,320,330,8,nt?'#ffe6a8':'#bfe3ff',6);X.fillStyle=nt?'rgba(255,200,90,.35)':'rgba(255,255,255,.35)';X.fillRect(-270,-510,140,310);
 for(let k=0;k<3;k++){rr(-250+k*95,-300,70,60,4,'#c9945a',4)}
 rr(90,-460,180,460,8,'#3a5a8a',7);circ(240,-230,9,'#ffd23f',4);rr(100,-440,160,170,6,nt?'#ffe6a8':'#bfe3ff',4);
 rr(-280,-170,180,60,8,nt?'#3a3a48':'#fff',4);txt(nt?'CLOSED':'OPEN',-190,-140,28,nt?'#ff6b6b':'#2a9a4a',0,'900 ');
 rr(-430,-150,70,150,10,'#c8323c',6);rr(-440,-170,90,30,10,'#a32a30',5);rr(-420,-110,50,10,4,'#151515',0);
 if(nt)glow(-120,-360,300,'255,210,120',.35);X.restore()}
function postCounter3(t,o={}){proom(t,{hz:1240,wall:'#fdf1d6',wall2:'#f4dfb4',floor:'#c9b79c',floor2:'#a8977e'});
 rr(-200,520,1480,70,0,'#c8323c',0);txt('📮 POST',540,555,46,'#fff',0,'900 ');
 for(let r=0;r<3;r++)for(let k=0;k<7;k++){rr(-60+k*170,700+r*150,150,22,4,'#8a6a4a',4);rr(-40+k*170,620+r*150,60+((k+r)%3)*20,80,4,['#c9945a','#d9a86a','#b98450'][(k+r)%3],4)}
 rr(700,640,240,90,10,'#151515',5);txt('NOW 042',820,686,36,'#ff4d4d',0,'900 ');
 for(const px of[90,330]){rr(px-8,1240,16,260,6,'#b8bdc6',4);circ(px,1236,16,'#d9d9d9',4)}X.strokeStyle='#c8323c';X.lineWidth=12;X.beginPath();X.moveTo(90,1290);X.quadraticCurveTo(210,1340,330,1290);X.stroke()}
// craft ladder 2026-11-28 13:00 (voice-note explainer): qBubble3() Q&A question header (screen space, purple 'Q' badge, replaces label3 in Q&A explainers);
// keysTeeth3() keyring clamped in a character's teeth (swinging, o.drop 0..1 falls); formPaper3() school consent form with a signature that writes itself (o.sign 0..1);
// voiceRec3() WhatsApp hold-to-record bar with pulsing mic + live waveform + timer (world coords, on a phone screen); langBubbles3() 4 language chat bubbles popping around a point
function qBubble3(text,p=1,o={}){if(p<=0)return;X.save();X.setTransform(1,0,0,1,0,0);const y=o.y||400,k=eo(C(p));X.translate(540,y-lerp(80,0,k));X.globalAlpha=C(p*2);
 X.font="900 58px Inter";let w=Math.min(700,X.measureText(text).width+190);let fs=58;while(X.measureText(text).width+190>700&&fs>36){fs-=2;X.font=`900 ${fs}px Inter`}w=Math.min(700,X.measureText(text).width+190);
 X.fillStyle='rgba(0,0,0,.18)';rr(-w/2+8,-58+12,w,124,40,'rgba(0,0,0,.18)',0);rr(-w/2,-58,w,124,40,'#ffffff',6);
 path(()=>{X.moveTo(-w/2+90,60);X.lineTo(-w/2+70,110);X.lineTo(-w/2+140,60);X.closePath()},'#ffffff',0);X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.moveTo(-w/2+90,63);X.lineTo(-w/2+70,110);X.lineTo(-w/2+140,63);X.stroke();
 circ(-w/2+62,4,40,o.badge||'#7b4dff',5);txt('Q',-w/2+62,6,46,'#fff',0,'900 ');txt(text,51,6,fs,'#151515',0,'900 ');X.restore()}
function keysTeeth3(hx,hy,s=1,t=0,o={}){const d=C(o.drop||0);X.save();X.translate(hx,hy+d*d*900);X.rotate(Math.sin(t*5)*.18+d*2.5);X.scale(s,s);
 X.strokeStyle='#c9a227';X.lineWidth=8;X.beginPath();X.arc(0,22,22,0,7);X.stroke();
 const K=[['#d7d7dc',-.35],['#e6c45a',0],['#b8c4cc',.4]];for(const[c,a]of K){X.save();X.translate(0,40);X.rotate(a);rr(-9,0,18,64,4,c,4);rr(-9,40,26,10,3,c,3);rr(-9,56,20,10,3,c,3);X.restore()}
 rr(-20,-8,40,16,7,'#9aa0a8',4);X.restore()}
function formPaper3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);gshadow(0,10,190,.2);
 rr(-170,-230,340,460,8,'#fffef8',6);rr(-170,-230,340,70,8,'#4a7fd4',0);txt('SCHOOL TRIP',0,-205,30,'#fff',0,'900 ');txt('CONSENT FORM',0,-172,24,'#fff',0,'800 ');
 X.fillStyle='#c9ccd6';for(let k=0;k<6;k++)X.fillRect(-130,-130+k*36,k%2?200:260,10);
 rr(-140,96,24,24,4,'#fff',4);if(o.tick){X.strokeStyle='#2ea44f';X.lineWidth=7;X.beginPath();X.moveTo(-136,108);X.lineTo(-128,118);X.lineTo(-110,92);X.stroke()}
 txt('I agree',-50,110,24,'#555',0,'700 ');line([[-130,190],[140,190]],4,'#333');txt('Parent signature',5,212,18,'#777',0,'700 ');
 const sg=C(o.sign||0);if(sg>0){X.strokeStyle='#1d3fa8';X.lineWidth=6;X.lineCap='round';X.beginPath();const N=40;for(let i=0;i<=N*sg;i++){const u=i/N,xx=-110+u*230,yy=170-Math.sin(u*Math.PI*5)*18*(1-u*.4)-u*10;i?X.lineTo(xx,yy):X.moveTo(xx,yy)}X.stroke()}
 X.restore()}
function voiceRec3(x,y,s,t,o={}){const sec=o.sec||0;X.save();X.translate(x,y);X.scale(s,s);rr(-250,-60,500,120,60,'#ffffff',5);
 circ(-200,0,14,'#e5383b',0);txt('0:0'+Math.min(9,Math.floor(sec)),-140,2,32,'#151515',0,'800 ');
 for(let k=0;k<16;k++){const h=8+Math.abs(Math.sin(t*12+k*1.7))*34*(o.live?1:.15);rr(-90+k*14,-h/2,8,h,4,'#25d366',0)}
 for(let k=0;k<3;k++){const ph=((t*1.6+k/3)%1);X.save();X.globalAlpha=(1-ph)*.6*(o.live?1:0);circ(330,0,70+ph*80,'#25d366',0);X.restore()}
 circ(330,0,72,'#25d366',6);X.fillStyle='#fff';rr(318,-36,24,46,12,'#fff',0);X.strokeStyle='#fff';X.lineWidth=6;X.beginPath();X.arc(330,0,22,0.15,Math.PI-.15);X.stroke();line([[330,22],[330,36]],6,'#fff');X.restore()}
function langBubbles3(cx,cy,t,r,o={}){const L=o.list||[['EN','"Remind me…"'],['HR','"Podsjeti me…"'],['BS','"Podsjeti me…"'],['SR','"Podseti me…"']];
 const pos=[[-175,-300],[175,-190],[-175,-80],[175,30]];L.forEach((l,i)=>{const p=C((r-(o.a||0)-i*.45)/.3);if(p<=0)return;const k=eo(p),[dx,dy]=pos[i];X.save();X.translate(cx+dx,cy+dy+Math.sin(t*2+i)*8);X.scale(lerp(.3,1,k)*(1+.08*Math.sin(p*Math.PI)),lerp(.3,1,k));
  rr(-170,-50,340,100,30,i%2?'#dcf8c6':'#ffffff',5);circ(-122,0,32,['#7b4dff','#e5383b','#f59f00','#1c7ed6'][i],4);txt(l[0],-122,2,28,'#fff',0,'900 ');txt(l[1],38,2,30,'#151515',0,'800 ');X.restore()})}

// ---- craft ladder 2026-11-28 14:00 (exam split, pipeline/examples/exam_split): teen study kit ----
// revChart3(x,y,s,{ticks}) wall revision chart (Mon-Fri x 3 weeks grid, green ticks fill in order, ticks = count 0..15); (x,y) = centre
function revChart3(x,y,s=1,o={}){const n=o.ticks||0;X.save();X.translate(x,y);X.rotate(o.rot||.03);X.scale(s,s);X.shadowColor='rgba(0,0,0,.25)';X.shadowBlur=12;rr(-150,-130,300,260,10,'#fffdf4',6);X.shadowColor='transparent';
 rr(-150,-130,300,52,10,'#7a5af0',6);txt('REVISION 📚',0,-102,30,'#fff',0,'900 ');const d=['M','T','W','T','F'];for(let c=0;c<5;c++)txt(d[c],-104+c*52,-56,22,'#555',0,'800 ');
 for(let r=0;r<3;r++)for(let c=0;c<5;c++){const i=r*5+c,cx=-104+c*52,cy=-14+r*48;X.strokeStyle='#c9c2b0';X.lineWidth=3;X.strokeRect(cx-20,cy-18,40,36);
  if(i<n){const k=C(n-i);X.strokeStyle='#1faa59';X.lineWidth=7;X.lineCap='round';X.beginPath();X.moveTo(cx-12,cy);X.lineTo(cx-12+8*Math.min(1,k*2),cy+10*Math.min(1,k*2));if(k>.5){X.lineTo(cx-4+16*(k-.5)*2,cy+10-24*(k-.5)*2)}X.stroke()}}
 X.restore()}
// canPile3(x,y,s,n,{t,grey}) energy-drink cans on a surface, (x,y) = surface centre, n cans (some tipped over)
function canPile3(x,y,s=1,n=4,o={}){X.save();X.translate(x,y);X.scale(s,s);const cs=['#2fd0e0','#ff4fa0','#b4f03a','#ff8a2a'];
 for(let k=0;k<n;k++){const tip=k%3==2;X.save();X.translate(-n*30+k*62,0);if(tip){X.translate(0,-22);X.rotate(Math.PI/2.1)}
  rr(-22,-86,44,86,9,cs[k%4],5);rr(-22,-86,44,14,6,'#d0d4dc',4);X.fillStyle='rgba(255,255,255,.35)';X.fillRect(-14,-70,7,58);txt('⚡',2,-38,26,'#fff',0,'900 ');X.restore()}X.restore()}
// notesPage3(x,y,s,{rot,scrawl,hold}) lined notes page; scrawl=1 messy unreadable zigzags (+ coffee ring), 0 = neat headings + highlighter
function notesPage3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);X.shadowColor='rgba(0,0,0,.25)';X.shadowBlur=10;rr(-110,-145,220,290,6,'#fffef8',5);X.shadowColor='transparent';
 X.strokeStyle='rgba(90,140,220,.35)';X.lineWidth=2;for(let k=0;k<9;k++){X.beginPath();X.moveTo(-96,-110+k*28);X.lineTo(96,-110+k*28);X.stroke()}X.strokeStyle='rgba(230,80,80,.5)';X.beginPath();X.moveTo(-74,-140);X.lineTo(-74,140);X.stroke();
 if(o.scrawl){X.strokeStyle='#2a3a8a';X.lineWidth=4;for(let k=0;k<8;k++){X.beginPath();let px=-66,py=-118+k*28;X.moveTo(px,py);for(let j=0;j<12;j++){px+=13;X.lineTo(px,py+((j*7+k*3)%5-2)*5)}X.stroke()}X.strokeStyle='rgba(140,90,40,.45)';X.lineWidth=8;X.beginPath();X.arc(50,90,34,0,5.6);X.stroke();txt('???',30,-20,40,'#e2353a',0,'900 ')}
 else{X.fillStyle='rgba(255,230,60,.6)';X.fillRect(-66,-124,120,22);X.fillStyle='#2a3a8a';X.font="800 18px Inter";X.textAlign='left';for(let k=0;k<7;k++)X.fillRect(-64,-90+k*28,k%3==0?90:150-k*8,5);X.textAlign='center'}
 X.restore()}
// deskLamp3(x,y,s,{on,col}) angle-poise desk lamp, (x,y) = base on desk; on = warm cone of light
function deskLamp3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);if(o.on!==0){X.save();X.globalAlpha=.5;const g=X.createRadialGradient(150,-150,10,150,-20,330);g.addColorStop(0,'rgba(255,230,150,.9)');g.addColorStop(1,'rgba(255,230,150,0)');X.fillStyle=g;X.beginPath();X.moveTo(110,-200);X.lineTo(440,40);X.lineTo(-140,40);X.closePath();X.fill();X.restore()}
 ell(0,-8,60,14,o.col||'#e2533d',5);line([[0,-14],[-40,-170]],12,o.col||'#e2533d');line([[-40,-170],[90,-230]],12,o.col||'#e2533d');circ(-40,-170,12,'#333',0);
 X.save();X.translate(110,-215);X.rotate(.65);rr(-50,-30,100,60,22,o.col||'#e2533d',6);X.restore();if(o.on!==0)glow(130,-180,90,'255,230,150',.8);X.restore()}
// studyDesk3(x,y,s,{t,on,cans,mess,neat}) front-view study desk (draw AFTER the seated character; covers the legs); (x,y) = desk-top centre
function studyDesk3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);rr(-380,0,40,400,6,'#6e4a30',5);rr(340,0,40,400,6,'#6e4a30',5);rr(-330,30,660,150,10,'#9a6a44',6);rr(-60,70,120,24,8,'#d9b07a',4);
 rr(-420,-24,840,40,10,'#c99a6a',7);
 if(o.mess){for(let k=0;k<3;k++){X.save();X.translate(-300+k*30,-24-k*34);X.rotate((k-1)*.05);rr(-70,-34,140,34,6,['#4a8fe0','#e8584a','#ffd23f'][k],5);X.restore()}notesPage3(110,-50,.55,{rot:.3,scrawl:1});notesPage3(-80,-40,.5,{rot:-.25,scrawl:1})}
 if(o.cans)canPile3(250,-24,.8,o.cans);if(o.neat){rr(-320,-80,150,56,6,'#4a8fe0',5);rr(-310,-120,130,40,6,'#5bb36a',5)}
 X.restore()}
// teenRoom3(t,{night,clock:[h,m],ticks,lights}) teen bedroom wall: window (night = moon + stars + city lights / day = sky + tree), posters, fairy lights, shelf with books + trophy, wall clock, revision chart
function teenRoom3(t,o={}){const n=o.night;proom(t,{win:null,frame:null,plant:0,lamp:0,wall:n?'#5a5f8a':'#bfe0f2',wall2:n?'#3e4370':'#9ec8e2',floor:n?'#6a4a3a':'#c99a6a',floor2:n?'#4a3228':'#a8784c'});
 // window
 X.save();rr(640,380,300,380,14,'#fff',8);X.beginPath();X.rect(650,390,280,360);X.clip();const g=X.createLinearGradient(0,390,0,750);if(n){g.addColorStop(0,'#141a3c');g.addColorStop(1,'#3a3f78')}else{g.addColorStop(0,'#7cc0ef');g.addColorStop(1,'#e8f4ff')}X.fillStyle=g;X.fillRect(650,390,280,360);
 if(n){circ(860,470,34,'#fff6d8',0);circ(872,462,30,'#3a3f78',0);for(let k=0;k<14;k++){const tw=.5+.5*Math.sin(t*3+k*1.7);X.globalAlpha=tw;circ(660+(k*67)%270,400+(k*41)%180,3,'#fff',0)}X.globalAlpha=1;
  for(let k=0;k<6;k++){rr(650+k*48,620-(k*37)%90,44,200,2,'#22264a',0);for(let j=0;j<4;j++)if((k+j+Math.floor(t*.5))%3)rr(660+k*48,640-(k*37)%90+j*28,8,10,1,'#ffd27a',0)}}
 else{circ(700,450,60,'rgba(255,255,255,.9)',0);circ(750,440,50,'rgba(255,255,255,.9)',0);rr(840,560,22,200,4,'#6a4428',0);circ(850,560,80,'#5bb36a',0);circ(800,600,60,'#4f9a5a',0);
  const bp=(t*.2)%1;if(bp<.6){const bx=650+bp/.6*300,by=470+Math.sin(bp*18)*10,w=Math.sin(t*14)*8;X.strokeStyle='#2a2a3a';X.lineWidth=4;X.beginPath();X.moveTo(bx-14,by-w);X.quadraticCurveTo(bx-6,by-5,bx,by);X.quadraticCurveTo(bx+6,by-5,bx+14,by-w);X.stroke()}}
 X.restore();line([[790,390],[790,750]],8,'#fff');line([[650,570],[930,570]],8,'#fff');rr(620,750,340,22,6,'#f2efe8',5);
 // curtains
 for(const cx of [612,968]){X.fillStyle=n?'#7a4a8a':'#ff9a5a';X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.moveTo(cx-34,360);X.quadraticCurveTo(cx+Math.sin(t*1.3)*6,560,cx-30,790);X.lineTo(cx+34,790);X.quadraticCurveTo(cx+20,560,cx+34,360);X.closePath();X.fill();X.stroke()}
 // posters + fairy lights
 poster3(180,470,170,230,'wave',-.06);poster3(420,440,140,190,'planet',.05);fairyLights3(120,330,960,330,60,t,16);
 // shelf + books + trophy
 rr(110,700,380,20,6,'#8a5a34',5);const bk=['#e8584a','#4a8fe0','#ffd23f','#5bb36a','#a066d0','#ff8a3d','#2fc0c0'];for(let k=0;k<7;k++)rr(130+k*30,700-80-(k%3)*12,26,80+(k%3)*12,4,bk[k],4);
 X.save();X.translate(420,700);rr(-20,-20,40,20,3,'#c9a227',3);path(()=>{X.moveTo(-30,-80);X.lineTo(30,-80);X.lineTo(14,-28);X.lineTo(-14,-28);X.closePath()},'#ffd23f',4);X.restore();
 // clock + chart
 if(o.clock)wclock(560,330+0,.5,o.clock[0],o.clock[1]);if(o.ticks!=null)revChart3(o.chartX||300,960,o.chartS||.9,{ticks:o.ticks});
 // rug
 X.save();X.globalAlpha=.9;ell(540,1560,420,70,n?'#5a3a6a':'#ff9ab0',6);ell(540,1560,320,48,'rgba(255,255,255,.25)',0);X.restore();
 if(n){X.save();X.globalAlpha=.28;X.fillStyle='#0a0c26';X.fillRect(-3000,-3000,8000,8000);X.restore()}}
// examHall3(t,{grey}) school exam hall: tall windows with morning light shafts, big wall clock, 'EXAM IN PROGRESS · SILENCE' sign, rows of desks receding with seated students seen from behind
function examHall3(t,o={}){proom(t,{win:null,frame:null,plant:0,lamp:0,wall:'#e9e2cc',wall2:'#d6cdb0',floor:'#b9925c',floor2:'#93703f',hz:1100});
 for(let k=0;k<3;k++){const wx=150+k*320;rr(wx,330,200,460,10,'#fff',7);const g=X.createLinearGradient(0,340,0,780);g.addColorStop(0,'#a8d4f2');g.addColorStop(1,'#fdf2d4');X.fillStyle=g;X.fillRect(wx+10,340,180,440);line([[wx+100,340],[wx+100,780]],6,'#fff');line([[wx+10,560],[wx+190,560]],6,'#fff');
  X.save();X.globalAlpha=.16+.04*Math.sin(t+k);X.fillStyle='#fff6c8';X.beginPath();X.moveTo(wx+10,780);X.lineTo(wx+190,780);X.lineTo(wx+300,1700);X.lineTo(wx-60,1700);X.closePath();X.fill();X.restore()}
 rr(330,210,420,70,14,'#2a2f3a',5);txt('EXAM IN PROGRESS 🤫',540,247,34,'#ffd23f',0,'900 ');wclock(970,560,.55,o.h||9,o.m||0);
 // dust in light
 for(let k=0;k<16;k++){const ph=(t*.05+k/16)%1;X.save();X.globalAlpha=.5*Math.sin(ph*Math.PI);circ(180+(k*61)%760,1500-ph*700,3,'#fff',0);X.restore()}
 // back rows (smaller) of desks + students from behind
 for(let row=0;row<2;row++){const sc=row?.42:.55,yy=row?1150:1240;for(let k=0;k<4;k++){const dx=(row?150:90)+k*(row?260:300);
  X.save();X.translate(dx,yy);X.scale(sc,sc);const hc=['#2a1a14','#e8b04a','#7a3a2a','#1e1714'][(k+row)%4];circ(0,-260,95,'#fff',8);X.fillStyle=hc;X.beginPath();X.arc(0,-280,90,Math.PI*1.05,Math.PI*1.95);X.fill();rr(-110,-170,220,170,40,['#4a8fe0','#5bb36a','#a066d0','#e8584a'][(k*3+row)%4],7);rr(-180,-10,360,30,6,'#c99a6a',6);line([[-160,20],[-160,200]],12,'#5a4030');line([[160,20],[160,200]],12,'#5a4030');X.restore()}}
 if(o.grey){X.save();X.globalAlpha=.12;X.fillStyle='#223';X.fillRect(-3000,-3000,8000,8000);X.restore()}}
// timer3(x,y,s,p,{t}) round 30-minute study timer ring (p = progress 0..1), screen-space friendly
function timer3(x,y,s,p,o={}){X.save();X.translate(x,y);X.scale(s,s);circ(0,0,92,'#fff',7);X.strokeStyle='#e8e2d6';X.lineWidth=16;X.beginPath();X.arc(0,0,66,0,7);X.stroke();X.strokeStyle=p>=1?'#1faa59':'#ff8a3d';X.lineCap='round';X.beginPath();X.arc(0,0,66,-Math.PI/2,-Math.PI/2+Math.PI*2*C(p));X.stroke();
 const m=Math.max(0,Math.ceil(30*(1-C(p))));txt(p>=1?'✓':m+':00',0,4,p>=1?60:36,p>=1?'#1faa59':'#151515',0,'900 ');X.restore()}
// ---- sticky-note kit (2026-11-28 18:00, example pipeline/examples/notecat_chalk/) ----
// stickyNote3(x,y,s,rot,col,label,{curl,a}): square post-it with a curled corner, scribble lines and a short handwritten label (+emoji)
function stickyNote3(x,y,s=1,rot=0,col='#ffe45c',label='',o={}){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.globalAlpha=o.a??1;
 X.fillStyle='rgba(0,0,0,.18)';X.fillRect(-56,-50,118,118);
 X.fillStyle=col;X.beginPath();X.moveTo(-60,-60);X.lineTo(60,-60);X.lineTo(60,40);X.quadraticCurveTo(52,58,34,60);X.lineTo(-60,60);X.closePath();X.fill();X.strokeStyle='#151515';X.lineWidth=4;X.stroke();
 X.fillStyle='rgba(0,0,0,.12)';X.beginPath();X.moveTo(60,40);X.quadraticCurveTo(44,44,34,60);X.quadraticCurveTo(52,58,60,40);X.fill();
 X.fillStyle='rgba(0,0,0,.07)';X.fillRect(-60,-60,120,18);
 if(label){X.fillStyle='#2a2a36';X.font="800 "+(label.length>6?22:28)+"px Inter,'Noto Color Emoji'";X.textAlign='center';X.textBaseline='middle';X.fillText(label,0,-6)}
 X.strokeStyle='rgba(40,40,60,.45)';X.lineWidth=3;X.beginPath();X.moveTo(-40,26);X.quadraticCurveTo(-10,18,10,28);X.quadraticCurveTo(25,34,40,24);X.stroke();X.restore()}
const NOTE_SET=[[-60,-150,.25,'#ffe45c','BINS'],[55,-90,-.2,'#ff9ec4','GRAN 🎂'],[-10,-40,.1,'#9fe0ff','DENTIST'],[-95,-380,-.3,'#b8f28a','PAY 💡'],[90,-420,.35,'#ffe45c','VET?'],[0,-470,-.08,'#ffb86b','MILK'],[-120,-260,.4,'#ff9ec4','CALL MUM'],[110,-230,-.35,'#9fe0ff','PARCEL']];
// noteCat3(x,y,s,o): cat3 sitting, wearing your to-do list. o.fly 0..1 = notes peel off and fly to (o.tx,o.ty) world coords one by one; o.n = how many notes (default 8)
function noteCat3(x,y,s=1,o={}){cat3(x,y,s,o);const n=o.n??NOTE_SET.length,fly=o.fly||0,t=o.t||0;
 for(let i=0;i<n;i++){const [nx,ny,r,c,l]=NOTE_SET[i];const k=C((fly-i*.07)/.4);const wx=x+nx*s,wy=y+ny*s+Math.sin(t*3+i)*2;
  if(k>=1)continue;const ex=o.tx??x,ey=o.ty??y-900;const bx=lerp(wx,ex,eio(k)),by=lerp(wy,ey,eio(k))-Math.sin(k*Math.PI)*260;
  stickyNote3(bx,by,s*.62*(1-k*.6),r+k*6,c,l,{a:1-C((k-.8)/.2)})}}

// craft ladder 2026-11-28 20:00 (Christmas jumper day): sm option o.xmas = knitted CHRISTMAS JUMPER on top of o.jumper (colour) instead of the school V-neck:
//   crew neck rib, white zigzag knit band, snowflakes, reindeer face with a red nose; o.lights=1 adds a blinking fairy-light string across the chest.
//   playground3(t,{warm,frost}) winter school playground set; kidCrowd3(t,{warm,kids}) background kids in jumpers; bookbagDive3(p) dive-into-the-bag transition;
//   schoolLetter3(x,y,s,{rot,crumple,title}) school letter; radiator3(x,y,s,{jumper}) radiator with a jumper warming on it.
function xmasKnit3(P,neck,hip,s,t,o,OUT){
 const q=(x,y)=>P(x,y),cy=(neck[1]+hip[1])/2;X.save();
 X.strokeStyle='rgba(255,255,255,.9)';X.lineWidth=7*s;X.beginPath();for(let k=0;k<=12;k++){const xx=neck[0]-88+k*14.6,yy=cy-40+(k%2?-14:14);X.lineTo(...q(xx,yy))}X.stroke();
 X.beginPath();for(let k=0;k<=12;k++){const xx=hip[0]-90+k*15,yy=hip[1]+4+(k%2?-12:12);X.lineTo(...q(xx,yy))}X.stroke();
 X.fillStyle='#fff';for(const [dx,dy] of [[-58,-120],[58,-120],[-62,-6],[62,-6]]){const[a,b]=q(neck[0]+dx,cy+dy+40);X.save();X.translate(a,b);for(let k=0;k<3;k++){X.rotate(Math.PI/3);X.fillRect(-12*s,-2.5*s,24*s,5*s)}X.restore()}
 const[rx,ry]=q((neck[0]+hip[0])/2,cy+18);X.save();X.translate(rx,ry);X.scale(s,s);
 X.strokeStyle='#6b3f22';X.lineWidth=6;X.beginPath();X.moveTo(-16,-24);X.lineTo(-30,-50);X.lineTo(-40,-46);X.moveTo(-30,-50);X.lineTo(-26,-62);X.moveTo(16,-24);X.lineTo(30,-50);X.lineTo(40,-46);X.moveTo(30,-50);X.lineTo(26,-62);X.stroke();
 X.fillStyle='#9a6a3a';X.strokeStyle=OUT;X.lineWidth=4;X.beginPath();X.ellipse(0,0,26,32,0,0,7);X.fill();X.stroke();
 X.fillStyle='#151515';X.beginPath();X.arc(-9,-8,4,0,7);X.arc(9,-8,4,0,7);X.fill();
 const np=o.lights?(.6+.4*Math.sin(t*8)):1;X.fillStyle='#ff2a2a';X.shadowColor='rgba(255,60,60,'+np+')';X.shadowBlur=o.lights?24:0;X.beginPath();X.arc(0,16,11,0,7);X.fill();X.shadowBlur=0;X.restore();
 const[c1x,c1y]=q(neck[0],neck[1]+22);X.fillStyle='rgba(255,255,255,.95)';X.strokeStyle=OUT;X.lineWidth=5*s;X.beginPath();X.ellipse(c1x,c1y,48*s,16*s,0,0,7);X.fill();X.stroke();
 if(o.lights){const cols=['#ff4d4d','#ffd23f','#4dd2ff','#7cf07c','#ff7ae0'];X.strokeStyle='#1d5a2a';X.lineWidth=4*s;X.beginPath();const pts=[];for(let k=0;k<=8;k++){const xx=neck[0]-84+k*21,yy=neck[1]+70+Math.sin(k/8*Math.PI)*46;pts.push(q(xx,yy));X.lineTo(...q(xx,yy))}X.stroke();
  pts.forEach((pp,k)=>{const on=Math.sin(t*7+k*1.7)>-.2,c=cols[k%5];X.save();if(on){X.shadowColor=c;X.shadowBlur=26*s}X.fillStyle=on?c:'#555';X.beginPath();X.ellipse(pp[0],pp[1]+8*s,7*s,10*s,0,0,7);X.fill();X.restore()})}
 X.restore()}
function playground3(t,o={}){const w=o.warm;
 psky(w?'#ffb27a':'#8ec5f2',w?'#ffd9a8':'#d7ecff',w?'#fff0d6':'#f4fbff',980);
 pblur(3,()=>{pclouds(t,230,w?'#fff3e0':'#fbfbff',w?'#f6d0b0':'#d9e2f0',4,0);});
 // distant rooftops
 for(let k=0;k<7;k++){const hx=-300+k*260;rr(hx,840-(k%3)*40,220,300,4,w?'#c89a8a':'#a9b8cc',0);path(()=>{X.moveTo(hx-10,850-(k%3)*40);X.lineTo(hx+110,760-(k%3)*40);X.lineTo(hx+230,850-(k%3)*40);X.closePath()},w?'#9a6a5a':'#7c8aa0',0)}
 // school building
 const g=X.createLinearGradient(0,560,0,1300);g.addColorStop(0,w?'#e08a5e':'#c9734f');g.addColorStop(1,w?'#c0643f':'#a5583a');X.fillStyle=g;X.fillRect(-500,600,2100,700);
 X.save();X.globalAlpha=.16;X.strokeStyle='#4a1f12';X.lineWidth=3;for(let y=620;y<1300;y+=40){X.beginPath();X.moveTo(-500,y);X.lineTo(1600,y);X.stroke()}X.restore();
 rr(-520,570,2160,50,6,'#7a3a26',6);
 for(let k=0;k<6;k++){const wx=-380+k*360;if(Math.abs(wx+110-540)<200)continue;rr(wx,700,220,240,10,'#f5efe2',7);rr(wx+14,714,192,212,5,w?'#ffe3a0':'#bfe0f5',0);
  if(w)glow(wx+110,820,160,'255,220,140',.35);
  X.fillStyle='#fff';for(let j=0;j<3;j++){const sx=wx+50+j*60,sy=760+Math.sin(t*1.5+j+k)*6;X.save();X.translate(sx,sy);X.rotate(t*.3+j);for(let m=0;m<3;m++){X.rotate(Math.PI/3);X.fillRect(-16,-3,32,6)}X.restore()}
  line([[wx+110,714],[wx+110,926]],7,'#f5efe2')}
 rr(380,640,320,80,18,'#1f5a3a',7);txt('SCHOOL',540,682,52,'#fff',0,'900 ');
 rr(420,740,240,420,18,'#5a3a26',8);rr(436,756,100,396,10,'#c8323c',5);rr(544,756,100,396,10,'#c8323c',5);
 // wreath on the door
 X.save();X.strokeStyle='#2f7a3a';X.lineWidth=22;X.beginPath();X.arc(540,850,46,0,7);X.stroke();X.fillStyle='#e2353a';X.beginPath();X.arc(540,896,12,0,7);X.fill();X.restore();
 bunting(t,600,40);
 // xmas tree by the door
 xtree(220,1320,.9,t);
 // fence + playground
 X.fillStyle=w?'#d8b89a':'#c4cdd8';X.fillRect(-500,1300,2100,800);
 X.save();X.globalAlpha=.5;X.strokeStyle='#fff';X.lineWidth=12;X.beginPath();X.ellipse(540,1640,420,110,0,0,7);X.stroke();X.restore();
 for(let k=0;k<4;k++){const hx=180+k*240;X.save();X.globalAlpha=.55;X.strokeStyle=['#ffd23f','#4dd2ff','#ff7ae0','#7cf07c'][k];X.lineWidth=8;X.strokeRect(hx-50,1440,100,70);X.restore()}
 if(o.frost){X.save();X.globalAlpha=.35;X.fillStyle='#fff';for(let k=0;k<60;k++){const x=(k*137)%1500-200,y=1300+(k*71)%600;X.beginPath();X.ellipse(x,y,26,6,0,0,7);X.fill()}X.restore()}
 // railing
 X.strokeStyle=w?'#3a5a3a':'#2f4a5a';X.lineWidth=9;X.beginPath();X.moveTo(-500,1240);X.lineTo(1600,1240);X.moveTo(-500,1300);X.lineTo(1600,1300);X.stroke();for(let x=-480;x<1600;x+=60){X.beginPath();X.moveTo(x,1230);X.lineTo(x,1310);X.stroke()}
 // a robin on the railing
 const bx=880+Math.sin(t*.7)*10,hop=Math.abs(Math.sin(t*5))*(Math.sin(t*.9)>.6?10:0);X.save();X.translate(bx,1222-hop);ell(0,0,24,18,'#7a5a3a',4);ell(10,4,13,10,'#e2533a',0);circ(16,-10,11,'#7a5a3a',4);circ(19,-12,2.5,'#111',0);path(()=>{X.moveTo(27,-10);X.lineTo(36,-7);X.lineTo(27,-5);X.closePath()},'#e8a83a',0);X.restore();
 if(w)glow(900,320,900,'255,190,120',.35);else{glow(860,280,800,'255,250,225',.3);psnow(t,.35,40)}}
// kidCrowd3(t,o): 5 background kids in Christmas jumpers milling about (smaller, behind the hero); o.kids = scale, o.gasp=1 -> they all turn and stare (for the payoff)
function kidCrowd3(t,o={}){const s=o.kids||.62,cols=['#c8323c','#2f7a3a','#e0a43a','#3a6ac8','#9a3ac8'],hairs=['bun','spike','mop','curl','braids'],hc=['#e2508a','#151515','#d8662a',null,'#2a1a14'],sk=['#ffffff','#f2c9a0','#8d5a3b','#ffffff','#c08457'];
 const xs=[150,330,760,930,560];
 for(let k=0;k<5;k++){const x=xs[k]+Math.sin(t*.8+k*2)*40,y=1440-(k==4?40:0);
  sm(x,y,s*(k==4?.9:1),{t:t+k,walk:o.gasp?null:t+k*.4,hair:hairs[k],hairc:hc[k],col:sk[k],jumper:cols[k],xmas:1,eyes:o.gasp?'wide':'happy',mouth:o.gasp?'o':(k%2?'grin':'smile'),brow:o.gasp?'up':'flat',look:o.gasp?[(540-x)/400,.1]:[Math.sin(t+k)*.5,0],armR:o.gasp&&k%2?140:20+Math.sin(t*3+k)*10,bendR:o.gasp&&k%2?-60:-20,armL:20,noshadow:0,lashes:k==0||k==4?1:0})}}
// schoolLetter3(x,y,s,o): crumpled school letter 'CHRISTMAS JUMPER DAY · THURSDAY'
function schoolLetter3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);X.globalAlpha=.2;ell(8,180,170,16,'#000',0);X.globalAlpha=1;
 rr(-150,-200,300,390,8,'#fffdf5',7);if(o.crumple){X.save();X.globalAlpha=.25;X.strokeStyle='#8a7a6a';X.lineWidth=3;for(const l of[[[-150,-60],[-20,-110],[150,-40]],[[-150,80],[40,30],[150,110]],[[-60,-200],[-20,0],[-80,190]]]){X.beginPath();l.forEach((p,i)=>i?X.lineTo(...p):X.moveTo(...p));X.stroke()}X.restore()}
 rr(-120,-170,240,40,6,'#1f5a3a',0);txt('SCHOOL NEWS',0,-150,24,'#fff',0,'900 ');
 txt('🎄',0,-80,70,'#111',0,'400 ');txt(o.title||'CHRISTMAS',0,0,36,'#c8323c',0,'900 ');txt('JUMPER DAY',0,40,36,'#c8323c',0,'900 ');
 rr(-90,76,180,40,20,'#ffd23f',4);txt('THURSDAY',0,96,24,'#151515',0,'900 ');
 X.fillStyle='rgba(0,0,0,.25)';for(let k=0;k<3;k++)X.fillRect(-110,138+k*16,220-k*50,6);X.restore()}
// radiator3(x,y,s,o): white radiator under a window, o.jumper (colour) = a Christmas jumper draped on it warming, o.t for heat shimmer
function radiator3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);rr(-200,-180,400,200,14,'#f4f4f2',7);for(let k=-3;k<=3;k++){rr(k*54-20,-170,40,180,14,'#ffffff',4)}
 rr(-200,10,30,40,4,'#d9d9d6',5);rr(170,10,30,40,4,'#d9d9d6',5);
 if(o.jumper){X.fillStyle=o.jumper;X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-150,-196);X.lineTo(150,-196);X.lineTo(170,-60);X.lineTo(-170,-60);X.closePath();X.fill();X.stroke();
  X.strokeStyle='#fff';X.lineWidth=6;X.beginPath();for(let k=0;k<=12;k++)X.lineTo(-150+k*25,-130+(k%2?-12:12));X.stroke();circ(0,-160,14,'#ff2a2a',4)}
 if(o.t!=null){X.save();X.globalAlpha=.35;X.strokeStyle='#fff';X.lineWidth=4;for(let k=0;k<3;k++){X.beginPath();for(let j=0;j<12;j++)X.lineTo(-80+k*80+Math.sin(o.t*4+j+k)*10,-220-j*12);X.stroke()}X.restore()}X.restore()}
// bookbagDive3(p): screen-space dive into a dark bag opening (p 0..1): navy zip-mouth closes in, black at 1
function bookbagDive3(p){if(p<=0)return;X.save();X.setTransform(1,0,0,1,0,0);const r=lerp(1400,0,eo(C(p)));X.fillStyle='#0d0f1c';X.beginPath();X.rect(0,0,1080,1920);X.ellipse(540,960,Math.max(1,r*.75),Math.max(1,r),0,0,Math.PI*2,true);X.fill('evenodd');
 X.strokeStyle='#5b3fa8';X.lineWidth=40;X.beginPath();X.ellipse(540,960,Math.max(1,r*.75),Math.max(1,r),0,0,Math.PI*2);X.stroke();X.strokeStyle='#ffd23f';X.setLineDash([18,14]);X.lineWidth=8;X.stroke();X.restore()}
// craft ladder 2026-11-28 22:00 (Advent kit): adventWreath3(x,y,s,{t,h:[4 burn heights 0..1],lit:[4 bools],tags:[4 bools],num:p,cols}) pine wreath with 4 candles,
// per-candle height (stub = burnt down, with wax drips), flickering flames + glow, swinging price tags on unused candles, number badges 1-4 popping in with p (0..4).
// (x,y) = centre of the wreath ring on a table top. matchStrike3(x,y,s,{t,lit}) = a match (draw it in holdR), flame + tiny smoke.
function _advFlame(x,y,t,k,s=1){const f=Math.sin(t*13+k*2)*2.5+Math.sin(t*7.3+k)*1.5;glow(x,y-16*s,95*s,'255,190,90',.55);X.save();X.translate(x,y);X.scale(s,s);
 path(()=>{X.moveTo(f*.6,-46);X.quadraticCurveTo(16,-14,0,6);X.quadraticCurveTo(-16,-14,f*.6,-46)},'#ffb02e',3);path(()=>{X.moveTo(f*.3,-26);X.quadraticCurveTo(7,-8,0,3);X.quadraticCurveTo(-7,-8,f*.3,-26)},'#fff3b0',0);X.restore()}
function adventWreath3(x,y,s=1,o={}){const t=o.t||0,H=o.h||[1,1,1,1],L=o.lit||[0,0,0,0],TG=o.tags||[0,0,0,0],cols=o.cols||['#7b2d8e','#7b2d8e','#e86aa6','#7b2d8e'];
 X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.22;ell(0,26,250,60,'#000',0);X.globalAlpha=1;
 const ring=(front)=>{for(let k=0;k<44;k++){const a=k/44*Math.PI*2,sn=Math.sin(a);if(front?sn<-.05:sn>=-.05)continue;const px=Math.cos(a)*190,py=sn*-52;
   const c=['#1f5f3a','#2b7a48','#17492c','#3a8f55'][k%4];X.save();X.translate(px,py);X.rotate(a*1.7);ell(0,0,34,15,c,3);X.strokeStyle='rgba(255,255,255,.16)';X.lineWidth=3;X.beginPath();X.moveTo(-30,0);X.lineTo(30,0);X.stroke();X.restore();
   if(k%6==2){circ(px+10,py-8,10,'#d62839',3);circ(px+24,py,8,'#e63946',3)}if(k%11==5){X.save();X.translate(px-8,py+6);ell(0,0,16,24,'#7a4a2a',4);for(let j=-1;j<=1;j++)line([[-12,j*8],[12,j*8+4]],2,'#4a2a14');X.restore()}}};
 ring(false);
 const pos=[[-165,14],[-62,-38],[62,-38],[165,14]];const order=[1,2,0,3];
 for(const i of order){const[px,py]=pos[i],hh=lerp(34,210,C(H[i])),w=56;X.save();X.translate(px,py);
  const g=X.createLinearGradient(-w/2,0,w/2,0);g.addColorStop(0,cols[i]);g.addColorStop(.35,'#ffffff55');g.addColorStop(.36,cols[i]);g.addColorStop(1,'rgba(0,0,0,.25)');
  rr(-w/2,-hh,w,hh,10,cols[i],6);X.fillStyle=g;X.globalAlpha=.55;X.fillRect(-w/2+6,-hh+6,w-12,hh-12);X.globalAlpha=1;
  if(H[i]<.9){for(let d=0;d<3;d++){const dx=-18+d*17,dl=14+((d*37+i*11)%22);rr(dx-5,-hh,10,dl,5,'#f6e7ff',3)}ell(0,-hh,w/2-2,9,'#f3dcff',4)}
  line([[0,-hh],[0,-hh-16]],4,'#222');
  if(L[i])_advFlame(0,-hh-16,t,i,1);
  if(TG[i]){const sw=Math.sin(t*2.6+i*1.3)*.22;X.save();X.translate(w/2-4,-hh*.62);X.rotate(sw);line([[0,0],[26,30]],2.5,'#333');X.translate(26,30);X.rotate(-.25);rr(-4,0,124,60,10,'#ffffff',4);circ(10,14,5,'#333',0);txt('€2.99',62,32,34,'#d62839',0);X.restore()}
  if(o.num!=null){const pk=C((o.num-i)*2.2);if(pk>0){const sc=eo(pk)*(1+.25*Math.sin(C(pk)*Math.PI));X.save();X.translate(0,-hh-72);X.scale(sc,sc);circ(0,0,38,L[i]?'#ffd23f':'#ffffff',5);txt(String(i+1),0,2,44,'#151515',0);X.restore()}}
  X.restore()}
 ring(true);
 // ribbon bow at the front
 X.save();X.translate(0,52);path(()=>{X.moveTo(0,0);X.quadraticCurveTo(-60,-46,-74,-6);X.quadraticCurveTo(-60,30,0,0)},'#c1121f',5);path(()=>{X.moveTo(0,0);X.quadraticCurveTo(60,-46,74,-6);X.quadraticCurveTo(60,30,0,0)},'#c1121f',5);
 path(()=>{X.moveTo(-8,4);X.lineTo(-34,62);X.lineTo(-14,56);X.lineTo(0,8)},'#a10e1a',4);path(()=>{X.moveTo(8,4);X.lineTo(34,62);X.lineTo(14,56);X.lineTo(0,8)},'#a10e1a',4);circ(0,0,14,'#e63946',4);X.restore();
 X.restore()}
function matchStrike3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);X.rotate(-.5);rr(-5,-90,10,100,4,'#f2d29b',3);circ(0,-92,10,'#c1121f',3);
 if(o.lit){_advFlame(0,-96,t,7,.9);X.globalAlpha=.35;for(let k=0;k<3;k++){const u=(t*.8+k/3)%1;circ(Math.sin(u*6+k)*10,-150-u*90,8+u*14,'#bbbbbb',0)}X.globalAlpha=1}X.restore()}

// ---- craft ladder 2026-11-29 08:00 (birds reel, pipeline/examples/birds_kinetic/) ----
// robin3(x,y,s,{t,sp:'robin'|'tit'|'sparrow',mood:'mad'|'sad'|'happy',lid,look:[x,y],back,hop,flap,peck,flip,tap})  garden bird character, feet at (x,y), ~200 px tall at s=1
// feeder3(x,y,s,{t,fill:0..1,swing,pour})  hanging tube bird feeder (string goes up from y-260), seed level, perches, tray
// gardenOut3(t,{inside:fn,day,warm})      EXTERIOR: snowy garden + house wall with a big lit window (x 230..850, y 520..1080); inside(fn) draws the room seen through the glass; sill at y 1080
// kitchenIn3(t,{outside:fn,warm,clock:[h,m]})  INTERIOR kitchen: big window (x 250..830, y 380..980) onto the snowy garden; outside(fn) draws feeder/birds behind the glass; table top at y 1500
// sm o.hair='pigtails' = two bunches with bobbles (hairc, tiec)
function robin3(x,y,s,o={}){const t=o.t||0,sp=o.sp||'robin',OUT='#151515';
 const C3={robin:['#8a6648','#e8622a','#6d4f37'],tit:['#8bb04a','#f2d23c','#3f7fd0'],sparrow:['#a07a50','#d9c3a0','#7d6a5a'],chick:['#9aa0a8','#f3e2c6','#5d636c']}[sp];
 const hop=o.hop!=null?Math.abs(Math.sin(o.hop*7))*38:0,fl=o.flip?-1:1;
 X.save();X.translate(x,y-hop);X.scale(s*fl,s);X.lineJoin='round';X.lineCap='round';
 line([[-14,0],[-10,-34]],6,'#d08a3a');line([[14,0],[10,-34]],6,'#d08a3a');line([[-24,0],[-4,0]],5,'#d08a3a');line([[4,0],[24,0]],5,'#d08a3a');
 const pk=o.peck?Math.max(0,Math.sin(o.peck*12))*.5:0;
 X.save();X.rotate(pk*.4);
 // tail
 path(()=>{X.moveTo(-40,-60);X.lineTo(-104,-30);X.lineTo(-96,-8);X.lineTo(-30,-40);X.closePath()},C3[2],6);
 // body
 ell(0,-82,62,58,C3[0],7);
 if(!o.back){X.save();X.beginPath();X.ellipse(0,-82,62,58,0,0,7);X.clip();ell(26,-70,44,46,C3[1],0);X.restore();X.lineWidth=7;X.strokeStyle=OUT;X.beginPath();X.ellipse(0,-82,62,58,0,0,7);X.stroke()}
 // wing
 const fw=o.flap!=null?Math.sin(o.flap*30)*.9:0;X.save();X.translate(-12,-92);X.rotate(-.25-fw);ell(-6,14,40,24,C3[2],6,-.3);X.restore();
 // head
 const hy=-150,hx=o.back?0:14;circ(hx,hy,42,o.back?(sp=='chick'?'#151515':C3[0]):((sp=='tit'||sp=='chick')?'#ffffff':C3[0]),7);
 if(sp=='chick'&&!o.back){X.save();X.beginPath();X.arc(hx,hy,42,0,7);X.clip();X.fillStyle='#151515';X.fillRect(hx-50,hy-60,100,42);X.beginPath();X.ellipse(hx+24,hy+40,30,22,0,0,7);X.fill();X.restore();X.lineWidth=7;X.strokeStyle=OUT;X.beginPath();X.arc(hx,hy,42,0,7);X.stroke()}
 if(sp=='tit'&&!o.back){X.save();X.beginPath();X.arc(hx,hy,42,0,7);X.clip();X.fillStyle=C3[2];X.fillRect(hx-50,hy-60,100,38);X.fillStyle='#1d2433';X.fillRect(hx-6,hy+8,60,10);X.restore();X.lineWidth=7;X.strokeStyle=OUT;X.beginPath();X.arc(hx,hy,42,0,7);X.stroke()}
 if(sp=='robin'&&!o.back){X.save();X.beginPath();X.arc(hx,hy,42,0,7);X.clip();X.fillStyle=C3[1];X.beginPath();X.ellipse(hx+22,hy+26,34,30,0,0,7);X.fill();X.restore();X.lineWidth=7;X.strokeStyle=OUT;X.beginPath();X.arc(hx,hy,42,0,7);X.stroke()}
 if(o.back){ if(o.peek){X.fillStyle='#fff';X.beginPath();X.arc(hx+30,hy-6,11,0,7);X.fill();X.strokeStyle=OUT;X.lineWidth=4;X.stroke();X.fillStyle=OUT;X.beginPath();X.arc(hx+33,hy-6,5,0,7);X.fill()} }
 else{
  // beak
  path(()=>{X.moveTo(hx+36,hy-2);X.lineTo(hx+66,hy+8);X.lineTo(hx+36,hy+16);X.closePath()},'#f2a33a',5);
  // eyes
  const lk=o.look||[0,0];for(const ex of[hx-6,hx+22]){X.fillStyle='#fff';X.beginPath();X.arc(ex,hy-10,14,0,7);X.fill();X.strokeStyle=OUT;X.lineWidth=4;X.stroke();X.fillStyle=OUT;X.beginPath();X.arc(ex+lk[0]*6,hy-10+lk[1]*6,6.5,0,7);X.fill();
   const lid=o.lid!=null?o.lid:(o.mood=='sad'?.45:o.mood=='mad'?.35:0);if(lid>0){X.fillStyle=C3[0];if(sp=='tit'||sp=='chick')X.fillStyle='#ffffff';X.beginPath();X.arc(ex,hy-10,15,Math.PI,0);X.lineTo(ex+15,hy-10-15+lid*30);X.lineTo(ex-15,hy-10-15+lid*30);X.closePath();X.fill();line([[ex-15,hy-25+lid*30],[ex+15,hy-25+lid*30]],4,OUT)}}
  if(o.mood=='mad'){line([[hx-22,hy-36],[hx+4,hy-26]],7,OUT);line([[hx+10,hy-26],[hx+36,hy-36]],7,OUT)}
  if(o.mood=='sad'){line([[hx-20,hy-26],[hx+2,hy-34]],6,OUT);line([[hx+14,hy-34],[hx+36,hy-26]],6,OUT)}
  if(o.mood=='happy'){X.strokeStyle='rgba(240,90,90,.5)';X.lineWidth=0;X.fillStyle='rgba(255,120,140,.45)';X.beginPath();X.ellipse(hx+30,hy+14,10,6,0,0,7);X.fill()}
 }
 X.restore();
 if(o.tap){const k=Math.max(0,Math.sin(o.tap*18));X.save();X.globalAlpha=k;X.font="900 30px Inter";X.fillStyle='#fff';X.strokeStyle=OUT;X.lineWidth=6;X.textAlign='center';X.strokeText('tap',80,-200);X.fillText('tap',80,-200);X.restore()}
 X.restore();}
function feeder3(x,y,s,o={}){const t=o.t||0,sw=o.swing!=null?o.swing:Math.sin(t*1.6)*.05;X.save();X.translate(x,y-260*s);X.rotate(sw);X.scale(s,s);X.lineJoin='round';
 line([[0,-900],[0,0]],4,'#4a3a2a');
 path(()=>{X.moveTo(-70,40);X.lineTo(0,0);X.lineTo(70,40);X.closePath()},'#d64545',6);
 // tube
 const f=o.fill!=null?o.fill:0;X.fillStyle='rgba(220,240,255,.45)';X.fillRect(-44,40,88,170);
 if(f>0){const top=210-170*f;X.save();X.beginPath();X.rect(-44,top,88,210-top);X.clip();X.fillStyle='#c79a52';X.fillRect(-44,top,88,210-top);for(let k=0;k<60;k++){X.fillStyle=k%3?'#8a5a2a':'#f1d9a0';X.beginPath();X.ellipse(-40+rnd(k)*80,top+rnd(k+7)*(210-top),5,3,rnd(k+3)*3,0,7);X.fill()}X.restore()}
 else{X.fillStyle='rgba(120,90,60,.35)';for(let k=0;k<4;k++){X.beginPath();X.ellipse(-30+k*20,204,4,2.5,0,0,7);X.fill()}}
 X.strokeStyle='#151515';X.lineWidth=6;X.strokeRect(-44,40,88,170);X.strokeStyle='rgba(255,255,255,.6)';X.lineWidth=5;X.beginPath();X.moveTo(-28,56);X.lineTo(-28,190);X.stroke();
 // ports + perches
 for(const py of[90,170]){circ(-44,py,9,'#3a2a1a',4);circ(44,py,9,'#3a2a1a',4);line([[-84,py+14],[84,py+14]],6,'#6b4a2a')}
 rr(-74,206,148,26,10,'#d64545',6);
 if(o.pour>0&&o.pour<1){for(let k=0;k<26;k++){const u=(k/26+t*2.2)%1;X.fillStyle=k%3?'#8a5a2a':'#f1d9a0';X.beginPath();X.ellipse(-6+Math.sin(k)*10,-120+u*170,5,3,k,0,7);X.fill()}}
 X.restore();}
function snowGround3(t,hz){const g=X.createLinearGradient(0,hz,0,hz+900);g.addColorStop(0,'#eef4fb');g.addColorStop(1,'#cfdcec');X.fillStyle=g;X.fillRect(-3000,hz,8000,3000);
 X.fillStyle='rgba(150,175,205,.35)';for(let k=0;k<14;k++){X.beginPath();X.ellipse(-400+k*170+rnd(k)*60,hz+60+rnd(k+4)*600,60+rnd(k)*50,10,0,0,7);X.fill()}}
function gardenOut3(t,o={}){const hz=1380;
 const g=X.createLinearGradient(0,-800,0,hz);g.addColorStop(0,o.day?'#8fc3ea':'#a9bcd8');g.addColorStop(1,o.day?'#f6e7d2':'#f3dcd2');X.fillStyle=g;X.fillRect(-3000,-3000,8000,6000);
 // far layer: hedge + roofs (blurred)
 pblur(3,()=>{for(let k=-4;k<8;k++){X.fillStyle='#c3cfdf';X.fillRect(k*300-150,260+(k%2)*40,260,400);X.fillStyle='#eef3f9';X.beginPath();X.moveTo(k*300-170,270+(k%2)*40);X.lineTo(k*300-20,160+(k%2)*40);X.lineTo(k*300+130,270+(k%2)*40);X.fill()}});
 // house wall (fills most of the frame)
 X.fillStyle='#e9d6bd';X.fillRect(-300,120,1680,hz-120);X.fillStyle='rgba(120,80,40,.06)';for(let r=0;r<30;r++)for(let c=0;c<16;c++)if((r+c)%3==0)X.fillRect(-300+c*110+(r%2)*55,140+r*42,100,36);
 // gutter + icicles
 X.fillStyle='#5b6470';X.fillRect(-300,120,1680,30);X.fillStyle='#ffffff';X.fillRect(-300,104,1680,22);
 for(let k=0;k<26;k++){const ix=-260+k*64,il=30+rnd(k)*70+Math.sin(t+k)*2;X.fillStyle='rgba(225,240,255,.95)';X.beginPath();X.moveTo(ix-10,150);X.lineTo(ix+10,150);X.lineTo(ix,150+il);X.closePath();X.fill()}
 // window opening: interior
 const wx0=230,wx1=850,wy0=520,wy1=1080;X.save();X.beginPath();X.rect(wx0,wy0,wx1-wx0,wy1-wy0);X.clip();
 const ig=X.createLinearGradient(0,wy0,0,wy1);ig.addColorStop(0,'#ffd99a');ig.addColorStop(1,'#f2b56a');X.fillStyle=ig;X.fillRect(wx0,wy0,wx1-wx0,wy1-wy0);
 if(o.inside)o.inside(t);
 X.fillStyle='rgba(180,210,240,.16)';X.fillRect(wx0,wy0,wx1-wx0,wy1-wy0);
 X.globalAlpha=.25;X.fillStyle='#fff';X.beginPath();X.moveTo(wx0+60,wy0);X.lineTo(wx0+150,wy0);X.lineTo(wx0+20,wy1);X.lineTo(wx0-70,wy1);X.fill();X.beginPath();X.moveTo(wx0+260,wy0);X.lineTo(wx0+300,wy0);X.lineTo(wx0+170,wy1);X.lineTo(wx0+130,wy1);X.fill();X.restore();
 glow(540,800,420,'255,200,120',.22);
 // frame + mullion + snowy sill
 X.lineWidth=26;X.strokeStyle='#ffffff';X.strokeRect(wx0,wy0,wx1-wx0,wy1-wy0);X.lineWidth=14;X.beginPath();X.moveTo(540,wy0);X.lineTo(540,wy1);X.stroke();
 X.lineWidth=6;X.strokeStyle='#151515';X.strokeRect(wx0-13,wy0-13,wx1-wx0+26,wy1-wy0+26);
 rr(wx0-60,wy1+6,wx1-wx0+120,40,8,'#f4f4f4',6);X.fillStyle='#fff';X.beginPath();X.ellipse(540,wy1+8,360,18,0,Math.PI,0);X.fill();
 // garden: snowy ground, holly bush, flowerpot, footprints
 snowGround3(t,hz);
 X.fillStyle='#2f6b3a';for(let k=0;k<9;k++){X.beginPath();X.arc(-60+k*40,hz-20-Math.abs(4-k)*-8-60,58,0,7);X.fill()}
 for(let k=0;k<9;k++){X.fillStyle='#d62e2e';X.beginPath();X.arc(-50+rnd(k)*300,hz-110+rnd(k+2)*90,9,0,7);X.fill()}
 X.fillStyle='#fff';X.beginPath();X.ellipse(80,hz-150,170,30,0,0,7);X.fill();
 rr(900,hz-120,120,130,14,'#b8643a',6);X.fillStyle='#fff';X.beginPath();X.ellipse(960,hz-122,70,16,0,0,7);X.fill();
 X.fillStyle='rgba(120,140,170,.3)';for(let k=0;k<6;k++){X.beginPath();X.ellipse(600+k*70,hz+120+k*60,14,24,.3,0,7);X.fill()}
 psnow(t,.55,70);}
function kitchenIn3(t,o={}){const hz=1500;
 const g=X.createLinearGradient(0,-400,0,hz);g.addColorStop(0,o.warm?'#f6d7a8':'#cfe0dc');g.addColorStop(1,o.warm?'#e8b77c':'#a9c7c0');X.fillStyle=g;X.fillRect(-3000,-3000,8000,6000);
 // tiles band
 X.fillStyle='rgba(255,255,255,.35)';for(let r=0;r<4;r++)for(let c=-6;c<16;c++)X.fillRect(c*90+(r%2)*45,1040+r*46,84,40);
 // window onto the garden
 const wx0=250,wx1=830,wy0=380,wy1=980;X.save();X.beginPath();X.rect(wx0,wy0,wx1-wx0,wy1-wy0);X.clip();
 const sg=X.createLinearGradient(0,wy0,0,wy1);sg.addColorStop(0,'#bcd3ea');sg.addColorStop(1,'#eef3f8');X.fillStyle=sg;X.fillRect(wx0,wy0,wx1-wx0,wy1-wy0);
 pblur(2,()=>{X.fillStyle='#c9d3df';for(let k=0;k<5;k++)X.fillRect(wx0-40+k*140,640+(k%2)*30,110,200);X.fillStyle='#7d8a74';for(let k=0;k<8;k++){X.beginPath();X.arc(wx0+k*85,850,60,0,7);X.fill()}});
 X.fillStyle='#f4f8fc';X.fillRect(wx0,880,wx1-wx0,200);
 // bare tree branch
 X.strokeStyle='#5a4636';X.lineWidth=16;X.beginPath();X.moveTo(wx1+20,430);X.quadraticCurveTo(620,470,330,440);X.stroke();X.lineWidth=7;X.beginPath();X.moveTo(520,455);X.lineTo(470,400);X.moveTo(420,448);X.lineTo(380,500);X.stroke();X.fillStyle='#fff';X.fillRect(330,428,450,8);
 if(o.outside)o.outside(t);
 psnow(t,.5,40);
 X.globalAlpha=.18;X.fillStyle='#fff';X.beginPath();X.moveTo(wx0+70,wy0);X.lineTo(wx0+160,wy0);X.lineTo(wx0+40,wy1);X.lineTo(wx0-50,wy1);X.fill();X.restore();
 X.lineWidth=24;X.strokeStyle='#ffffff';X.strokeRect(wx0,wy0,wx1-wx0,wy1-wy0);X.lineWidth=12;X.beginPath();X.moveTo(540,wy0);X.lineTo(540,wy1);X.moveTo(wx0,680);X.lineTo(wx1,680);X.stroke();X.lineWidth=6;X.strokeStyle='#151515';X.strokeRect(wx0-12,wy0-12,wx1-wx0+24,wy1-wy0+24);
 // curtains
 for(const s of[-1,1]){const cx=s<0?wx0-70:wx1+70;X.fillStyle='#e25d4a';X.beginPath();X.moveTo(cx-60,330);X.quadraticCurveTo(cx+s*-30,700,cx-50*s,1020);X.lineTo(cx+60*s,1020);X.lineTo(cx+60,330);X.closePath();X.fill();X.strokeStyle='rgba(0,0,0,.15)';X.lineWidth=5;for(let k=-1;k<=1;k++){X.beginPath();X.moveTo(cx+k*24,340);X.lineTo(cx+k*24+s*10,1010);X.stroke()}}
 X.fillStyle='#8a5a34';X.fillRect(wx0-150,318,wx1-wx0+300,16);
 // sill with plant
 rr(wx0-40,wy1+8,wx1-wx0+80,34,8,'#fafafa',6);rr(700,wy1-70,70,78,10,'#d97b4a',5);X.fillStyle='#3f8a4a';for(let k=0;k<5;k++){X.beginPath();X.ellipse(735+(k-2)*16,wy1-95-Math.abs(k-2)*-6,12,34,(k-2)*.4,0,7);X.fill()}
 // shelf + jars left, fridge right edge, wall clock
 X.fillStyle='#8a5a34';X.fillRect(-120,560,300,14);for(let k=0;k<3;k++){rr(-90+k*80,480,60,80,10,['#f2c14e','#9ed0c8','#e8907a'][k],5)}
 rr(900,300,300,1220,24,'#f5f7f9',7);line([[930,620],[930,760]],10,'#999');
 if(o.clock)wclock(130,800,.75,o.clock[0],o.clock[1]);
 // counter + kettle with steam
 X.fillStyle='#7a4f30';X.fillRect(-300,1180,1500,24);X.fillStyle='#b98a5e';X.fillRect(-300,1204,1500,300);
 rr(-60,1060,120,120,30,'#e9edf2',6);X.save();X.globalAlpha=.4;for(let k=0;k<3;k++){const u=(t*.7+k/3)%1;X.fillStyle='#fff';X.beginPath();X.arc(0+Math.sin(u*6+k)*16,1040-u*180,16+u*24,0,7);X.fill()}X.restore();
 // table (foreground) or floor
 if(o.notable){const fg=X.createLinearGradient(0,1504,0,2000);fg.addColorStop(0,'#c9a27a');fg.addColorStop(1,'#9c7652');X.fillStyle=fg;X.fillRect(-300,1504,1700,700);X.strokeStyle='rgba(60,30,10,.15)';X.lineWidth=3;for(let k=-8;k<=8;k++){X.beginPath();X.moveTo(540+k*60,1504);X.lineTo(540+k*240,2000);X.stroke()}}
 else{X.fillStyle='#6d4426';X.fillRect(-300,hz,1700,40);X.fillStyle='rgba(0,0,0,.25)';X.fillRect(-300,hz+40,1700,600);}}

// craft ladder 2026-11-29 10:00 (chimp_doc): tablet3(x,y,s,{fn(w,h) draws the screen content in local coords centred, rot, glow}) landscape tablet prop
function tablet3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);const w=300,h=200;
 X.save();X.globalAlpha=.25;X.fillStyle='#000';rr(-w/2+10,-h/2+14,w+8,h+8,26,'#000',0);X.restore();
 rr(-w/2-14,-h/2-14,w+28,h+28,26,'#1d1f26',6);X.save();X.beginPath();X.rect(-w/2,-h/2,w,h);X.clip();X.fillStyle='#0b0f17';X.fillRect(-w/2,-h/2,w,h);if(o.fn)o.fn(w,h);
 const g=X.createLinearGradient(-w/2,-h/2,w/2,h/2);g.addColorStop(0,'rgba(255,255,255,.14)');g.addColorStop(.5,'rgba(255,255,255,0)');X.fillStyle=g;X.fillRect(-w/2,-h/2,w,h);X.restore();
 X.fillStyle='#444';X.beginPath();X.arc(w/2+7,0,4,0,7);X.fill();X.restore()}

// ===== craft ladder 2026-11-29 12:00 (empty-party kit, example pipeline/examples/party_look3/) =====
// partyHat3(x,y,s,rot,col,stripe): striped cone party hat with a pompom, base centre at x,y (on a head: y = head top)
function partyHat3(x,y,s=1,rot=-.12,col='#ff5a7a',stripe='#ffd23f'){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);
 X.save();X.beginPath();X.moveTo(-95,0);X.lineTo(0,-230);X.lineTo(95,0);X.closePath();X.fillStyle=col;X.fill();X.clip();
 X.strokeStyle=stripe;X.lineWidth=26;for(let k=-3;k<4;k++){X.beginPath();X.moveTo(-160,k*70+40);X.lineTo(160,k*70-60);X.stroke()}X.restore();
 X.beginPath();X.moveTo(-95,0);X.lineTo(0,-230);X.lineTo(95,0);X.closePath();X.strokeStyle='#151515';X.lineWidth=7;X.stroke();
 for(let k=0;k<7;k++){const a=k/7*Math.PI*2;line([[0,-236],[Math.cos(a)*34,-236+Math.sin(a)*34]],8,k%2?'#ffffff':'#7cf0a0')}circ(0,-236,14,'#ffffff',4);X.restore()}
// crown3(x,y,s,o): gold paper birthday crown (x,y = centre of the band, put it on the head top), o.num = number on the front, o.tilt
function crown3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.tilt||0);X.scale(s,s);
 X.fillStyle='#ffc93c';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-120,40);X.lineTo(-120,-40);X.lineTo(-80,-10);X.lineTo(-40,-70);X.lineTo(0,-20);X.lineTo(40,-70);X.lineTo(80,-10);X.lineTo(120,-40);X.lineTo(120,40);X.closePath();X.fill();X.stroke();
 X.fillStyle='rgba(255,255,255,.35)';X.fillRect(-112,8,224,10);
 for(const[gx,gc]of[[-80,'#ff5a7a'],[80,'#4a8fe0']])circ(gx,18,11,gc,4);
 if(o.num!=null)txt(String(o.num),0,26,52,'#c8323c',0,'900 ');X.restore()}
// partyTable3(x,y,s,o): long party table with a spotty cloth, o.n plates + cups (12), o.cake (draws cake() in the middle), y = table-top
function partyTable3(x,y,s=1,o={}){const t=o.t||0,n=o.n||12;X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.2;ell(0,330,640,40,'#000',0);X.globalAlpha=1;
 for(const lx of[-560,560])rr(lx-14,40,28,290,6,'#8a5a36',5);
 rr(-620,-30,1240,90,16,'#ffffff',7);
 X.fillStyle='#ffffff';X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.moveTo(-620,-30);X.lineTo(620,-30);X.lineTo(620,150);for(let k=0;k<=24;k++)X.lineTo(620-k*1240/24,150+(k%2?18:0));X.closePath();X.fill();X.stroke();
 for(let k=0;k<26;k++)circ(-590+(k*97)%1180,20+((k*53)%110),11,['#ff5a7a','#4a8fe0','#ffd23f','#7cc47c'][k%4],0);
 const cs=['#ff5a7a','#4a8fe0','#ffd23f','#7cc47c','#b07ae0','#ff9a3c'];
 for(let k=0;k<n;k++){const px=-560+k*(1120/(n-1));if(Math.abs(px)<150)continue;ell(px,-36,44,10,'#ffffff',4);ell(px,-38,30,6,cs[k%6],0);
  rr(px+26,-100,24,56,5,cs[(k+2)%6],4);}
 if(o.cake)cake(0,-40,.5,{t});
 X.restore()}
// inviteFan3(x,y,s,p,o): a stack of sealed party invitations; p 0..1 lifts and fans them out like cards (o.n=12, heart seals, top one 'PARTY!')
function inviteFan3(x,y,s=1,p=1,o={}){const n=o.n||12,q=eo(C(p));X.save();X.translate(x,y);X.scale(s,s);
 for(let k=0;k<n;k++){const a=(k-(n-1)/2)*.12*q;X.save();X.translate(0,-k*3*(1-q));X.rotate(a);X.translate(0,-140*q);
  const col=['#fff6e0','#ffe0ec','#e2f0ff'][k%3];rr(-110,-150,220,150,10,col,6);X.strokeStyle='rgba(0,0,0,.35)';X.lineWidth=4;X.beginPath();X.moveTo(-104,-144);X.lineTo(0,-70);X.lineTo(104,-144);X.stroke();
  X.save();X.translate(0,-72);X.fillStyle='#e8344a';X.beginPath();X.moveTo(0,12);X.bezierCurveTo(-30,-10,-16,-34,0,-18);X.bezierCurveTo(16,-34,30,-10,0,12);X.fill();X.restore();
  if(k==n-1)txt('PARTY!',0,-28,28,'#c8323c',0,'900 ');X.restore()}
 X.restore()}

// ---------- craft ladder 2026-11-29 13:00 (snooze_screenrec): gaming den kit + screen-record overlay ----------
// tvBoss3(x,y,w,h,t,{hp:0..1,lives:1..3,win:0..1,hit}) wall/cabinet TV centred on (x,y) playing an ORIGINAL boss fight (horned purple slime vs tiny knight): boss HP bar, hearts, VICTORY! on win
function tvBoss3(x,y,w,h,t,o={}){const hp=o.hp==null?1:o.hp,win=o.win||0;X.save();X.translate(x,y);
 X.save();X.shadowColor='rgba(150,80,255,.8)';X.shadowBlur=60;rr(-w/2-16,-h/2-16,w+32,h+32,14,'#111318',0);X.restore();rr(-w/2-16,-h/2-16,w+32,h+32,14,'#111318',5);
 X.save();X.beginPath();X.rect(-w/2,-h/2,w,h);X.clip();
 const g=X.createLinearGradient(0,-h/2,0,h/2);g.addColorStop(0,win?'#ffcf5a':'#3a1460');g.addColorStop(1,win?'#ff7a3d':'#c0305a');X.fillStyle=g;X.fillRect(-w/2,-h/2,w,h);
 for(let k=0;k<6;k++){X.fillStyle='rgba(255,255,255,.08)';X.fillRect(-w/2+k*w/6+((t*40)%(w/6)),-h/2,4,h)}
 X.fillStyle=win?'#c9572a':'#24103a';X.fillRect(-w/2,h*.28,w,h*.3);
 // boss: horned slime (wobbles, flashes when hit, melts on win)
 const melt=win,bw=w*.26*(1+.04*Math.sin(t*6)),bh=h*.42*(1-melt*.85),bx=w*.18,by=h*.28;
 if(melt<1){X.save();X.globalAlpha=1-melt*.6;const hit=o.hit&&Math.sin(t*40)>0;X.fillStyle=hit?'#fff':'#7b3dff';X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.moveTo(bx-bw,by);X.quadraticCurveTo(bx-bw,by-bh*1.2,bx,by-bh);X.quadraticCurveTo(bx+bw,by-bh*1.2,bx+bw,by);X.closePath();X.fill();X.stroke();
  for(const d of[-1,1]){X.fillStyle='#f2e6c8';X.beginPath();X.moveTo(bx+d*bw*.4,by-bh*.95);X.lineTo(bx+d*bw*.7,by-bh*1.45);X.lineTo(bx+d*bw*.15,by-bh*1.0);X.fill();X.stroke();circ(bx+d*bw*.32,by-bh*.6,bw*.13,'#ffe14d',4);circ(bx+d*bw*.32,by-bh*.58,bw*.05,'#151515',0)}
  X.restore()}
 // knight
 const kx=-w*.25+Math.sin(t*5)*6,ky=h*.28;rr(kx-12,ky-46,24,40,6,'#c9d2e0',4);circ(kx,ky-56,14,'#c9d2e0',4);line([[kx+12,ky-30],[kx+40,ky-60]],6,'#ffe14d');
 if(!win&&Math.sin(t*3)>.6){X.fillStyle='rgba(255,240,120,.9)';X.beginPath();X.arc(bx-bw*.6,by-bh*.5,10+Math.sin(t*30)*4,0,7);X.fill()}
 // HUD
 rr(-w/2+w*.08,-h/2+h*.08,w*.84,h*.11,6,'rgba(0,0,0,.55)',0);rr(-w/2+w*.08+4,-h/2+h*.08+4,(w*.84-8)*hp,h*.11-8,4,'#ff3b4f',0);
 txt('BOSS',-w/2+w*.08+30,-h/2+h*.08+h*.055+2,Math.round(h*.07),'#fff',0,'900 ');
 const lv=o.lives||3;for(let k=0;k<3;k++)txt(k<lv?'♥':'♡',-w/2+w*.1+k*w*.07,h/2-h*.12,Math.round(h*.11),k<lv?'#ff4f6a':'rgba(255,255,255,.5)',0,'900 ');
 if(win>0){X.save();X.globalAlpha=C(win*2);const sc=1+.08*Math.sin(t*8);X.translate(0,-h*.08);X.scale(sc,sc);txt('VICTORY!',0,0,Math.round(h*.2),'#fff8d0',0,'900 ');X.restore();for(let k=0;k<14;k++){const a=k/14*7+t,rd=(t*120+k*30)%(w*.6);circ(Math.cos(a)*rd,Math.sin(a)*rd*.5,4,['#fff','#ffe14d','#5ad1ff'][k%3],0)}}
 X.restore();
 X.globalAlpha=.12;X.fillStyle='#fff';X.beginPath();X.moveTo(-w/2,-h/2);X.lineTo(-w/2+w*.35,-h/2);X.lineTo(-w/2,h*.1);X.fill();X.globalAlpha=1;
 X.restore()}
// gameDen3(t,{tv:[x,y,w,h], hp, lives, win (VICTORY 0..1), hit, door:x, wnd:window x, shelf:x}) night gaming living room: purple walls, pulsing magenta/teal LED strip, rainy city window, posters, shelf with figures + plant, rug, TV on a cabinet with console, kitchen doorway with warm light
function gameDen3(t,o={}){const hz=1240;proom(t,{win:o.wnd==null?640:o.wnd,night:1,wall:'#3a2f6a',wall2:'#241d48',floor:'#3b2c4f',floor2:'#22192f',curtain:'#2a8a8f',curtain2:'#1d6a70'});
 const wx=o.wnd==null?640:o.wnd;X.save();X.beginPath();X.rect(wx-190,280,380,520);X.clip();for(let k=0;k<9;k++){const bx=wx-200+k*48,bh=120+((k*73)%5)*40;X.fillStyle='#141a3a';X.fillRect(bx,800-bh,44,bh);for(let j=0;j<5;j++)if((k*7+j*3)%4){X.fillStyle=(Math.sin(t*.7+k+j)>.8)?'rgba(255,230,140,.4)':'rgba(255,220,120,.85)';X.fillRect(bx+8,800-bh+14+j*24,8,10);X.fillRect(bx+26,800-bh+14+j*24,8,10)}}
  X.strokeStyle='rgba(180,200,255,.5)';X.lineWidth=2;for(let k=0;k<26;k++){const rx=wx-190+((k*61)%380),ry=280+((k*97+t*700)%520);X.beginPath();X.moveTo(rx,ry);X.lineTo(rx-6,ry+26);X.stroke()}X.restore();
 const lp=.5+.5*Math.sin(t*1.3),lc=`${Math.round(lerp(255,62,lp))},${Math.round(lerp(60,240,lp))},${Math.round(lerp(200,255,lp))}`;
 X.fillStyle=`rgb(${lc})`;X.fillRect(-3000,196,8000,8);glow(-200,200,500,lc,.35);glow(540,200,520,lc,.35);glow(1300,200,500,lc,.35);
 // posters
 for(const[px,py,c1,c2,rt]of[[-150,560,'#ff5a7a','#ffe14d',-.04],[1180,600,'#5ad1ff','#7b4dff',.05]]){X.save();X.translate(px,py);X.rotate(rt);rr(-110,-150,220,300,8,'#151515',0);const pg=X.createLinearGradient(0,-140,0,140);pg.addColorStop(0,c1);pg.addColorStop(1,c2);rr(-100,-140,200,280,4,pg,0);circ(0,-30,50,'rgba(255,255,255,.5)',0);rr(-70,60,140,16,4,'rgba(0,0,0,.4)',0);X.restore()}
 // shelf with figures + plant
 const sx=o.shelf==null?960:o.shelf;rr(sx-150,900,300,16,4,'#1a1430',0);for(let k=0;k<4;k++){const fx=sx-110+k*70;rr(fx-14,850,28,50,10,['#ff5a7a','#5ad1ff','#ffe14d','#8ff07a'][k],4);circ(fx,840,16,['#ff5a7a','#5ad1ff','#ffe14d','#8ff07a'][k],4)}
 X.fillStyle='#d8774a';X.beginPath();X.moveTo(sx+100,900);X.lineTo(sx+150,900);X.lineTo(sx+142,860);X.lineTo(sx+108,860);X.fill();for(let k=0;k<5;k++){X.save();X.translate(sx+125,860);X.rotate(-1+k*.5+Math.sin(t+k)*.05);ell(0,-40,12,40,'#4f9a50',0);X.restore()}
 // doorway with warm kitchen light
 if(o.door!=null){const dx=o.door;X.fillStyle='#ffd9a0';X.fillRect(dx-120,640,240,hz-640+10);const dg=X.createLinearGradient(0,640,0,hz);dg.addColorStop(0,'#ffe6b8');dg.addColorStop(1,'#f2b874');X.fillStyle=dg;X.fillRect(dx-110,650,220,hz-650);X.fillStyle='#c9a37a';X.fillRect(dx-60,800,120,8);for(let k=0;k<3;k++)circ(dx-40+k*40,790,12,['#e5383b','#2ea44f','#f59f00'][k],0);X.strokeStyle='#1a1430';X.lineWidth=14;X.strokeRect(dx-120,640,240,hz-640);glow(dx,1000,300,'255,200,120',.25)}
 // rug + TV cabinet + TV
 ell(560,1560,520,90,'rgba(255,90,170,.18)',0);ell(560,1560,420,66,'rgba(62,240,255,.12)',0);
 if(o.tv){const[tx,ty,tw,th]=o.tv;rr(tx-tw*.6,ty+th/2+60,tw*1.2,90,10,'#1a1430',0);rr(tx-60,ty+th/2+80,120,30,8,'#2b2f3a',0);circ(tx+40,ty+th/2+95,4,'#3ef0ff',0);
  tvBoss3(tx,ty,tw,th,t,o);glow(tx,ty,tw*1.1,o.win?'255,200,90':'150,80,255',.3)}
 X.save();X.globalCompositeOperation='screen';X.globalAlpha=.10;X.fillStyle=`rgb(${lc})`;X.fillRect(-3000,-3000,8000,8000);X.restore()}
// screenRec3(t,r,{y}) screen-space 'screen recording' overlay: red REC dot + timer pill and white corner brackets inside the safe box
function screenRec3(t,r,o={}){X.save();X.setTransform(1,0,0,1,0,0);const y=o.y||330;rr(540-120,y-34,240,68,34,'rgba(20,20,28,.82)',0);if(Math.sin(t*6)>-.2){circ(540-74,y,13,'#ff3b4f',0);glow(540-74,y,40,'255,60,80',.5)}
 const s=Math.floor(r);txt('REC 00:'+String(7+s).padStart(2,'0'),540+18,y+2,32,'#fff',0,'800 ');
 X.strokeStyle='rgba(255,255,255,.85)';X.lineWidth=7;X.lineCap='round';const b=[[150,300,1],[930,300,-1],[150,1610,1],[930,1610,-1]];for(const[bx,by,d]of b){const v=by<900?1:-1;X.beginPath();X.moveTo(bx,by+v*60);X.lineTo(bx,by);X.lineTo(bx+d*60,by);X.stroke()}X.restore()}
// tapRipple3(x,y,p) screen-space finger tap: grey dot + expanding ring (p 0..1)
function tapRipple3(x,y,p){if(p<=0||p>=1)return;X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=1-p;circ(x,y,34,'rgba(255,255,255,.55)',0);X.strokeStyle='#fff';X.lineWidth=6;X.beginPath();X.arc(x,y,34+p*70,0,7);X.stroke();X.restore()}

// ===== craft ladder 2026-11-29 14:00 (HALF-HALF 'ladder since August') =====
// ladder3(x,y,s,{rot,ivy:0..1,nest,t,leaves}) wooden step ladder (x,y = foot centre; rot = lean). ivy grows up the rails, nest = robin nest on rung 4
function ladder3(x,y,s=1,o={}){const t=o.t||0,iv=o.ivy||0;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);X.lineCap='round';
 X.save();X.globalAlpha=.18;ell(0,6,150,18,'#000',0);X.restore();
 for(let k=0;k<7;k++){const yy=-60-k*120;rr(-92+k*2,yy-11,184-k*4,22,6,'#c9955a',6)}
 for(const d of[-1,1]){X.save();X.strokeStyle='#151515';X.lineWidth=36;X.beginPath();X.moveTo(d*105,0);X.lineTo(d*92,-860);X.stroke();X.strokeStyle='#d8a466';X.lineWidth=24;X.beginPath();X.moveTo(d*105,0);X.lineTo(d*92,-860);X.stroke();X.restore()}
 if(iv>0){for(const d of[-1,1])for(let k=0;k<22*iv;k++){const yy=-k*36,xx=d*(100-k*.6)+Math.sin(k*1.7+d)*16,sw=Math.sin(t*2+k)*.15;X.save();X.translate(xx,yy);X.rotate(sw+(k%2?.7:-.7));X.fillStyle=k%3?'#3f8a3a':'#5aa64a';X.strokeStyle='#151515';X.lineWidth=3;X.beginPath();X.moveTo(0,0);X.quadraticCurveTo(22,-14,34,0);X.quadraticCurveTo(22,14,0,0);X.fill();X.stroke();X.restore()}}
 if(o.web){X.save();X.globalAlpha=.6;X.strokeStyle='#eef';X.lineWidth=2;const cx=-60,cy=-300;for(let a=0;a<6;a++){X.beginPath();X.moveTo(cx,cy);X.lineTo(cx+Math.cos(a)*70,cy+Math.sin(a)*70);X.stroke()}for(let r=20;r<70;r+=16){X.beginPath();X.arc(cx,cy,r,0,7);X.stroke()}X.restore()}
 if(o.nest){const ny=-60-4*120;X.save();X.translate(10,ny-6);ell(0,0,70,26,'#8a6038',6);X.strokeStyle='#5a3a20';X.lineWidth=4;for(let k=0;k<7;k++){X.beginPath();X.moveTo(-64+k*4,-6+k%3*6);X.quadraticCurveTo(0,10+k%2*8,64-k*3,-4-k%3*5);X.stroke()}
  robin3(0,-20,.55,{t,mood:o.mood||'happy',hop:o.hop});X.restore()}
 X.restore()}
// litHouse3(x,y,w,h,col,t,{lit,dark,wreath}) suburban house front (x = left, y = ground). lit = fairy lights on roof edge + windows + garden tree; dark = windows off
function litHouse3(x,y,w,h,col,t,o={}){const rh=h*.55;rr(x,y-h,w,h,6,col,6);
 path(()=>{X.moveTo(x-30,y-h+8);X.lineTo(x+w/2,y-h-rh);X.lineTo(x+w+30,y-h+8);X.closePath()},o.roof||'#5a4048',6);
 const win=(wx,wy,ww,wh)=>{rr(wx,wy,ww,wh,6,o.dark?'#2c3448':'#ffd98a',5);if(!o.dark){glow(wx+ww/2,wy+wh/2,ww*1.2,'255,200,110',.35)}X.strokeStyle='#151515';X.lineWidth=4;X.beginPath();X.moveTo(wx+ww/2,wy);X.lineTo(wx+ww/2,wy+wh);X.moveTo(wx,wy+wh/2);X.lineTo(wx+ww,wy+wh/2);X.stroke()};
 win(x+w*.12,y-h*.82,w*.26,h*.26);win(x+w*.62,y-h*.82,w*.26,h*.26);win(x+w*.1,y-h*.42,w*.3,h*.24);
 rr(x+w*.58,y-h*.44,w*.26,h*.44,6,o.door||'#2e5a4a',5);circ(x+w*.8,y-h*.22,5,'#ffd23f',0);
 if(o.wreath||o.lit){X.save();X.strokeStyle='#2f7a3a';X.lineWidth=12;X.beginPath();X.arc(x+w*.71,y-h*.33,w*.06,0,7);X.stroke();circ(x+w*.71,y-h*.33+w*.06,8,'#e2353a',0);X.restore()}
 if(o.lit){fairyLights3(x-24,y-h+6,x+w/2,y-h-rh+4,-6,t,7);fairyLights3(x+w/2,y-h-rh+4,x+w+24,y-h+6,-6,t+1,7);fairyLights3(x,y-h*.48,x+w,y-h*.48,24,t+2,9)}}
// xmasStreet3(t,{grey,lit:[l0,l1,l2],dusk,hz,leaves}) suburban street at dusk: sky with first stars, blurred far roofs (some lit), 3 house fronts (index 1 = the neighbour's, x 660..1180), fences, hedge, lawn, street lamp, passer-by with a dog
function xmasStreet3(t,o={}){const hz=o.hz||1480,lit=o.lit||[1,0,1];
 if(o.day)psky('#8fc6ee','#cfe8fb','#fff1d6',hz);else psky(o.grey?'#3a4258':'#232a5a',o.grey?'#6a7088':'#6a4f8e',o.grey?'#9aa0b0':'#f2a07a',hz);
 if(!o.day)for(let k=0;k<26;k++){const sx=-400+rnd(k)*1900,sy=-200+rnd(k+9)*700;X.save();X.globalAlpha=.5+.5*Math.sin(t*3+k);circ(sx,sy,3+rnd(k+3)*3,'#fff',0);X.restore()}
 pblur(3,()=>{for(let k=-3;k<8;k++){const hx=k*260-200,hh=300+rnd(k+20)*120;X.fillStyle=o.day?'#c3cfdf':'#4a4870';X.fillRect(hx,hz-430-hh+300,220,hh+200);X.fillStyle=o.day?'#9aa8bf':'#35345a';X.beginPath();X.moveTo(hx-14,hz-430-hh+300);X.lineTo(hx+110,hz-560-hh+300);X.lineTo(hx+234,hz-430-hh+300);X.fill();
  if(!o.day&&rnd(k+5)>.4)for(let q=0;q<6;q++){const c=['255,214,120','255,140,120','160,220,255'][q%3];glow(hx+20+q*36,hz-430-hh+306,30,c,.5*(.6+.4*Math.sin(t*4+q+k)))}}});
 const H=[[-560,560,'#c98f7a'],[ 80,520,'#8fa6c8'],[680,560,'#d8c3a0'],[1300,520,'#a8b89a']];
 H.forEach((h,i)=>litHouse3(h[0],hz,h[1],h[1]*1.1,h[2],t+i,{lit:!o.day&&lit[i],dark:!o.day&&!lit[i]&&!o.dimOK,roof:['#6a4a48','#4a5470','#7a5a50','#566a4a'][i]}));
 // lamp post
 const lx=o.lampX==null?620:o.lampX;rr(lx-10,hz-820,20,830,6,'#2a2f3a',0);rr(lx-40,hz-860,80,50,12,'#2a2f3a',0);if(!o.day){glow(lx,hz-800,240,'255,214,140',.45);X.save();X.globalAlpha=.12;X.fillStyle='#ffe0a0';X.beginPath();X.moveTo(lx-30,hz-810);X.lineTo(lx-260,hz+40);X.lineTo(lx+260,hz+40);X.lineTo(lx+30,hz-810);X.fill();X.restore()}
 // pavement + lawn + fence
 X.fillStyle=o.day?'#c9c3b8':'#5a5868';X.fillRect(-3000,hz,8000,90);X.fillStyle=o.day?'#7fb26a':'#3c5a4a';X.fillRect(-3000,hz+90,8000,3000);
 X.save();X.globalAlpha=.25;for(let k=0;k<80;k++){const gx=-600+rnd(k)*2300,gy=hz+110+rnd(k+1)*600;X.strokeStyle='#1e3a2a';X.lineWidth=3;X.beginPath();X.moveTo(gx,gy);X.lineTo(gx+6,gy-18);X.stroke()}X.restore();
 for(let k=-8;k<20;k++){const fx=k*90-200;rr(fx,hz+30,26,150,6,o.day?'#f4efe6':'#c9c3d6',5)}rr(-1000,hz+60,3000,18,4,o.day?'#f4efe6':'#c9c3d6',4);rr(-1000,hz+130,3000,18,4,o.day?'#f4efe6':'#c9c3d6',4);
 // passer-by with a dog (background life), walking along the pavement
 if(o.walker!==0){const px=((t*90)%2400)-700;X.save();X.globalAlpha=.9;sm(px,hz+40,.32,{t,walk:t,col:'#f2d0b0',jumper:'#7a4a9a',flip:1,eyes:'happy',mouth:'smile',noshadow:1});X.fillStyle='#8a5a30';X.beginPath();X.ellipse(px+90,hz+20,34,18,0,0,7);X.fill();circ(px+122,hz+6,14,'#8a5a30',0);X.restore()}}

// ---------- craft ladder 2026-11-29 19:00: houseplant kit (LIFE 'Steve the plant') ----------
// hexmix(a,b,k) blend two #rrggbb colours
function hexmix(a,b,k){const p=s=>[1,3,5].map(i=>parseInt(s.substr(i,2),16)),A=p(a),B=p(b);return'#'+A.map((v,i)=>Math.round(v+(B[i]-v)*C(k)).toString(16).padStart(2,'0')).join('')}
// leaf3(x,y,len,ang,col,o) one big glossy leaf from its stem base at (x,y), angle in rad (0 = up), o.curl droops the tip, o.split = monstera slits
function leaf3(x,y,len,ang,col,o={}){X.save();X.translate(x,y);X.rotate(ang);const w=len*.42,cu=o.curl||0;
 X.beginPath();X.moveTo(0,0);X.bezierCurveTo(-w,-len*.25,-w*.9,-len*.8,cu*len*.5,-len);X.bezierCurveTo(w*.9,-len*.8,w,-len*.25,0,0);
 X.fillStyle=col;X.fill();X.lineWidth=Math.max(2,len*.035);X.strokeStyle='#1d2a16';X.stroke();
 X.globalAlpha=.25;X.fillStyle='#fff';X.beginPath();X.ellipse(-w*.3,-len*.55,w*.18,len*.22,-.2,0,7);X.fill();X.globalAlpha=1;
 X.strokeStyle='rgba(20,40,10,.45)';X.lineWidth=Math.max(1.5,len*.02);X.beginPath();X.moveTo(0,0);X.quadraticCurveTo(cu*len*.2,-len*.5,cu*len*.5,-len*.97);X.stroke();
 if(o.split){X.strokeStyle=o.bg||'rgba(255,250,240,.9)';X.lineWidth=Math.max(2,len*.03);for(const sd of[-1,1])for(let k=1;k<=3;k++){const yy=-len*(.25+k*.17);X.beginPath();X.moveTo(sd*w*.85,yy+len*.03);X.lineTo(sd*w*.35,yy);X.stroke()}}
 X.restore()}
// houseplant3(x,potBottomY,s,{t,life:0 crispy..1 lush,grow:1..4 size,name,pot,fall:0..1 falling leaf,perk:0..1 bounce})
function houseplant3(x,y,s=1,o={}){const t=o.t||0,L=C(o.life==null?1:o.life),g=o.grow||1,sw=Math.sin(t*1.6)*.04*(.3+L);X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.2;ell(0,4,90,14,'#000',0);X.globalAlpha=1;
 const pc=o.pot||'#d8774a';X.beginPath();X.moveTo(-70,-130);X.lineTo(70,-130);X.lineTo(54,0);X.lineTo(-54,0);X.closePath();X.fillStyle=pc;X.fill();X.lineWidth=6;X.strokeStyle='#151515';X.stroke();
 rr(-80,-150,160,30,8,hexmix(pc,'#ffffff',.15),6);if(o.name){X.fillStyle='#fff8ec';X.beginPath();X.roundRect(-52,-100,104,44,8);X.fill();txt(o.name,0,-78,30,'#3a2a1a',0,'900 ')}
 X.fillStyle='#4a3020';X.beginPath();X.ellipse(0,-148,66,10,0,0,7);X.fill();
 const n=Math.round(4+g*3),dark=hexmix('#8a6a3a','#3f8a44',L),lite=hexmix('#b08a50','#5fb25c',L),droop=(1-L)*1.1,pk=Math.sin(C(o.perk||0)*Math.PI)*.15;
 for(let k=0;k<n;k++){const side=k%2?1:-1,f=(k+1)/n,a=side*(.25+f*.9)*(1+droop*.6)+sw*(1+f)-side*pk,len=(90+60*f)*(.75+g*.28)*(.55+.45*L),stem=(80+120*(1-f*.6))*(.6+g*.35)*(.6+.4*L);
  const sx=Math.sin(a)*stem,sy=-150-Math.cos(a)*stem*(1-droop*.35);X.strokeStyle=hexmix('#7a5a30','#3c7a3a',L);X.lineWidth=7;X.beginPath();X.moveTo(0,-150);X.quadraticCurveTo(sx*.3,sy+40,sx,sy);X.stroke();
  leaf3(sx,sy,len,a+side*droop*.9,k%2?dark:lite,{curl:side*(droop*.8),split:L>.8&&g>1.6&&k%3==0})}
 if(o.fall>0&&o.fall<1){const f=o.fall;leaf3(60+Math.sin(f*9)*40,-260+f*280,50,Math.sin(f*7)*1.4,'#a8844c',{curl:.4})}
 X.restore()}
// grave3(x,y,s,text) a tiny folded-paper gravestone for an ex-plant (comic prop)
function grave3(x,y,s=1,text='RIP'){X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.2;ell(0,3,52,8,'#000',0);X.globalAlpha=1;
 X.beginPath();X.moveTo(-44,0);X.lineTo(-44,-70);X.arc(0,-70,44,Math.PI,0);X.lineTo(44,0);X.closePath();X.fillStyle='#f4f1ea';X.fill();X.lineWidth=5;X.strokeStyle='#151515';X.stroke();
 line([[0,-100],[0,-72]],5,'#555');line([[-12,-90],[12,-90]],5,'#555');txt('RIP',0,-52,20,'#555',0,'900 ');txt(text,0,-26,17,'#151515',0,'900 ');X.restore()}
// wateringCan3(x,y,s,{tilt:0..1,t,pour}) held by its handle at (x,y); pour draws a water arc + drops from the spout
function wateringCan3(x,y,s=1,o={}){const t=o.t||0,tl=C(o.tilt||0);X.save();X.translate(x,y);X.rotate(tl*.7);X.scale(s,s);
 rr(-60,-10,120,90,22,'#3aa6a0',6);X.lineWidth=12;X.strokeStyle='#151515';X.beginPath();X.arc(-6,-12,46,Math.PI*1.05,Math.PI*1.95);X.stroke();X.lineWidth=7;X.strokeStyle='#3aa6a0';X.beginPath();X.arc(-6,-12,46,Math.PI*1.05,Math.PI*1.95);X.stroke();
 X.fillStyle='#3aa6a0';X.beginPath();X.moveTo(50,30);X.lineTo(140,-30);X.lineTo(150,-18);X.lineTo(58,56);X.closePath();X.fill();X.lineWidth=5;X.strokeStyle='#151515';X.stroke();
 ell(150,-26,16,9,'#2c8a85',5,.6);X.globalAlpha=.3;rr(-48,4,30,60,12,'#ffffff',0);X.globalAlpha=1;
 if(o.pour&&tl>.5){X.strokeStyle='rgba(120,200,255,.85)';X.lineWidth=6;for(let k=0;k<5;k++){const ph=(t*3+k*.2)%1;X.beginPath();X.arc(150+k*4-ph*10,-20+ph*120,4,0,7);X.fillStyle='rgba(140,210,255,.9)';X.fill()}
  X.beginPath();X.moveTo(150,-20);X.quadraticCurveTo(175,30,165,110);X.stroke()}
 X.restore()}
// jungle3(t,k,o) the room overgrown: big swaying leaves in a deterministic scatter over world box o.x0..o.x1, o.y0..o.y1; o.hole=[x,y,r] keeps a gap (a face)
function jungle3(t,k,o={}){const x0=o.x0??-200,x1=o.x1??1280,y0=o.y0??300,y1=o.y1??1900,N=Math.round((o.n||70)*C(k));
 for(let i=0;i<N;i++){const x=x0+rnd(i*3+1)*(x1-x0),y=y0+rnd(i*3+2)*(y1-y0);if(o.hole){const[hx,hy,hr]=o.hole;if(Math.hypot(x-hx,y-hy)<hr)continue}
  const len=(110+rnd(i*7)*130)*Math.min(1,C(k*1.4-i/N*.4)),a=(rnd(i*5)-.5)*3+Math.sin(t*1.3+i)*.06;if(len<8)continue;
  leaf3(x,y,len,a,i%3?'#3f8a44':(i%2?'#5fb25c':'#2f7038'),{split:i%4==0,curl:(rnd(i*11)-.5)*.6,bg:o.bg})}}
// weekChip3(text,p) a big date chip near the top that flips in (screen space, inside the safe box)
function weekChip3(text,p,col='#2f7038'){if(p<=0)return;X.save();X.setTransform(1,0,0,1,0,0);X.translate(540,380);X.scale(1,Math.max(.05,eo(C(p))));rr(-210,-62,420,124,30,col,7);txt(text,0,4,70,'#ffffff',0,'900 ');X.restore()}
// ---- 2026-11-29 20:00 STORY 2 car-park kit ----
// carPark3(t,{lvl:'2',name:'RED',col:'#e2533d',night:1,flick:1,cars:[{x,col,flip,eyes}],sweep:1}) multi-storey car park level:
// beamed ceiling + fluorescent tubes (one flickers), open far wall with a night city, painted pillars with a giant level number,
// parked cars (pcar), bay lines in perspective, EXIT sign, pay machine, puddle + drip, passing headlight sweep. Floor y≈1350.
function carPark3(t,o={}){const col=o.col||'#e2533d',lvl=o.lvl||'2',nm=o.name||'RED',hz=1330;
 let g=X.createLinearGradient(0,300,0,hz);g.addColorStop(0,'#2a2f3a');g.addColorStop(1,'#454b57');X.fillStyle=g;X.fillRect(-2000,-1000,5200,hz+1000);
 // open slot in the far wall: night city
 X.save();X.beginPath();X.rect(-2000,690,5200,260);X.clip();
 g=X.createLinearGradient(0,690,0,950);g.addColorStop(0,o.dusk?'#f08a5a':'#141a3a');g.addColorStop(1,o.dusk?'#ffd08a':'#3a3570');X.fillStyle=g;X.fillRect(-2000,690,5200,260);
 for(let k=0;k<40;k++){const bx=-1200+k*110+rnd(k)*40,bh=90+rnd(k+7)*150;X.fillStyle=o.dusk?'#7a4a6a':'#0d1028';X.fillRect(bx,950-bh,90,bh);
  for(let w=0;w<6;w++)if(rnd(k*9+w)>.45){X.fillStyle=(Math.sin(t*1.3+k+w)>-.8)?'rgba(255,214,120,.9)':'rgba(255,214,120,.2)';X.fillRect(bx+12+(w%3)*24,950-bh+16+Math.floor(w/3)*34,12,16)}}
 if(!o.dusk)for(let k=0;k<12;k++){X.globalAlpha=.6+.4*Math.sin(t*2+k);circ(-900+k*260+rnd(k+3)*90,720+rnd(k+1)*40,2.5,'#fff',0);X.globalAlpha=1}
 X.restore();rr(-2000,940,5200,40,0,'#5a606c',0);rr(-2000,670,5200,26,0,'#5a606c',0);
 // ceiling + beams
 g=X.createLinearGradient(0,-600,0,670);g.addColorStop(0,'#15181e');g.addColorStop(1,'#2c313b');X.fillStyle=g;X.fillRect(-2000,-1000,5200,1670);
 for(let k=-6;k<=12;k++){const x=k*240;X.fillStyle='#22262e';X.fillRect(x,-1000,46,1670);X.fillStyle='rgba(255,255,255,.05)';X.fillRect(x,-1000,8,1670)}
 rr(-2000,560,5200,60,0,'#1d2027',0);
 // tubes
 for(let k=-3;k<=6;k++){const x=k*360+60,on=!(o.flick&&k==1&&Math.sin(t*23)+Math.sin(t*7.1)>.9);
  if(on)glow(x+90,520,260,'200,230,255',.35);rr(x,500,180,20,10,on?'#eef8ff':'#5a6270',3)}
 // floor
 g=X.createLinearGradient(0,hz,0,1950);g.addColorStop(0,'#3a3e45');g.addColorStop(1,'#25282d');X.fillStyle=g;X.fillRect(-2000,hz,5200,1000);
 X.save();X.globalAlpha=.08;for(let k=0;k<70;k++)circ(-600+rnd(k)*2400,hz+40+rnd(k+5)*560,3+rnd(k+2)*6,'#fff',0);X.restore();
 for(let k=-8;k<=14;k++){const x=k*260;line([[x,hz],[x+(x-540)*.9,1950]],8,'rgba(255,255,255,.55)')}
 line([[-2000,hz+4],[3200,hz+4]],6,'rgba(255,255,255,.4)');
 // pillars
 for(const px of(o.pillars||[-260,330,940,1550])){rr(px-62,560,124,hz-560+10,6,'#8f949c',5);X.fillStyle='rgba(0,0,0,.18)';X.fillRect(px+20,566,40,hz-566);
  rr(px-62,820,124,260,4,col,4);txt(lvl,px,930,120,'#fff',0,'900 ');txt(nm,px,1035,30,'#fff',0,'900 ');
  X.save();X.translate(px,hz+6);X.scale(1,.2);X.globalAlpha=.3;circ(0,0,120,'#000',0);X.restore();
  for(let s=0;s<6;s++){X.fillStyle=s%2?'#151515':'#ffd23f';X.fillRect(px-62,hz-120+s*20,124,20)}}
 // EXIT sign
 if(o.exit!==0){rr(o.exitX||640,610,170,64,10,'#1f9a55',5);txt('EXIT ➜',(o.exitX||640)+85,644,32,'#fff',0,'900 ');glow((o.exitX||640)+85,642,120,'60,220,120',.25)}
 // pay machine
 if(o.pay!==undefined){const mx=o.pay;rr(mx-50,1110,100,230,12,'#d9a63a',5);rr(mx-34,1130,68,50,6,'#1c3a3a',3);txt('PAY',mx,1210,26,'#151515',0,'900 ');rr(mx-20,1240,40,10,4,'#151515',0)}
 // passing headlights on the far wall
 if(o.sweep!==0){const sx=((t*520)%3400)-900;X.save();X.globalAlpha=.25;const lg=X.createRadialGradient(sx,1150,10,sx,1150,320);lg.addColorStop(0,'rgba(255,240,200,.9)');lg.addColorStop(1,'rgba(255,240,200,0)');X.fillStyle=lg;X.fillRect(sx-340,820,680,520);X.restore()}
 // parked cars
 for(const c of(o.cars||[])){pcar(c.x,hz+20,c.s||.46,{t,col:c.col,col2:c.col2||'rgba(0,0,0,.25)',flip:c.flip});if(c.eyes)carEyes3(c.x,hz+20,c.s||.46,t,c.eyes,c.flip);if(c.blink)carBlink3(c.x,hz+20,c.s||.46,c.blink,c.flip)}
 // puddle + drip
 const pdx=o.puddle||200;X.save();X.translate(pdx,hz+300);X.scale(1,.22);X.globalAlpha=.55;circ(0,0,150,'#5a6a86',0);X.globalAlpha=.5;X.strokeStyle='#cfe0ff';X.lineWidth=6;const rp=(t*1.1)%1;X.beginPath();X.arc(0,0,20+rp*120,0,7);X.stroke();X.restore();
 const dp=(t*1.1)%1;circ(pdx,lerp(620,hz+300,dp*dp),5,'#cfe0ff',0)}
// carEyes3: cartoon eyes in a pcar windscreen (the car 'recognises' you). e={look:[x,y],lid:0..1,brow}
function carEyes3(x,gy,s,t,e,flip){const sx=flip?-1:1;X.save();X.translate(x,gy);X.scale(s*sx,s);
 for(const d of[0,1]){const ex=(d?205:80),ey=-350;ell(ex,ey,52,66,'#fff',7);const lk=e.look||[0,0];circ(ex+lk[0]*sx*20,ey+lk[1]*18+6,26,'#151515',0);circ(ex+lk[0]*sx*20-8,ey+lk[1]*18,8,'#fff',0);
  if(e.lid){X.save();X.beginPath();X.ellipse(ex,ey,52,66,0,0,7);X.clip();X.fillStyle='#b9bec6';X.fillRect(ex-56,ey-70,112,132*e.lid);X.restore();path(()=>X.ellipse(ex,ey,52,66,0,0,7),null,7)}
  line([[ex-40,ey-86+(e.brow&&d?-16:0)],[ex+40,ey-86+(e.brow&&!d?-16:0)]],14,'#151515')}X.restore()}
// carBlink3: indicator flash on a pcar (p>0 = unlocked, blinking orange + 'beep' arcs)
function carBlink3(x,gy,s,p,flip){if(p<=0)return;const on=Math.floor(p*6)%2==0;if(!on)return;const sx=flip?-1:1;
 for(const lx of[426,-434]){glow(x+lx*s*sx,gy-208*s,90,'255,170,40',.8);circ(x+lx*s*sx,gy-208*s,14,'#ffb02e',0)}}
// carFob3(x,y,s,p): car key fob in a hand; p>0 sends signal arcs
function carFob3(x,y,s=1,p=0){X.save();X.translate(x,y);X.scale(s,s);rr(-26,-50,52,90,20,'#1d1f24',5);circ(0,-22,11,'#e2533d',0);circ(0,10,9,'#8a929c',0);
 X.lineWidth=5;X.strokeStyle='#151515';X.beginPath();X.arc(0,-62,14,0,7);X.stroke();
 if(p>0)for(let k=0;k<3;k++){const q=(p*2+k*.33)%1;X.globalAlpha=1-q;X.strokeStyle='#7cf0a0';X.lineWidth=6;X.beginPath();X.arc(0,-50,30+q*90,-2.4,-.7);X.stroke()}X.restore()}

// ---------- craft ladder 2026-11-29 22:00 (armlist_kinetic): the ARM TO-DO LIST kit ----------
// inkArm3(x,y,s,{t,rot,skin,sleeve,notes:[{txt,col,wash:0..1 (ink runs + fades),gone:0..1 (peels off upwards)}],heart:0..1 (kid draws a heart),drops:0..1 shower water,pen:[x,y] local pen tip})
// Close-up FOREARM prop: (x,y) = wrist, the arm runs along +x (rot in rad) to a rolled sleeve at 980 px; black mitten hand at the wrist (look3 style). Handwritten ink notes are written along the arm.
function inkArm3(x,y,s=1,o={}){const t=o.t||0,OUT='#151515',skin=o.skin||'#c98d63';X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 X.save();X.globalAlpha=.18;X.fillStyle='#000';X.beginPath();X.ellipse(470,150,560,60,0,0,7);X.fill();X.restore();
 // forearm (tapers to the wrist), rolled sleeve at the elbow end
 const g=X.createLinearGradient(0,-130,0,130);g.addColorStop(0,_mx(skin,'#ffffff',.18));g.addColorStop(.55,skin);g.addColorStop(1,_mx(skin,'#000000',.22));
 X.fillStyle=g;X.strokeStyle=OUT;X.lineWidth=11;X.beginPath();X.moveTo(0,-112);X.quadraticCurveTo(420,-150,1000,-172);X.lineTo(1000,172);X.quadraticCurveTo(420,150,0,112);X.closePath();X.fill();X.stroke();
 X.save();X.globalAlpha=.25;X.strokeStyle='#fff';X.lineWidth=12;X.beginPath();X.moveTo(80,-60);X.quadraticCurveTo(420,-96,900,-108);X.stroke();X.restore();
 rr(940,-205,260,410,44,o.sleeve||'#2f8f83',10);X.strokeStyle='rgba(0,0,0,.25)';X.lineWidth=6;for(let k=0;k<3;k++){X.beginPath();X.moveTo(970+k*60,-185);X.lineTo(970+k*60,185);X.stroke()}
 // mitten hand at the wrist
 X.fillStyle=OUT;X.beginPath();X.ellipse(-80,0,124,112,0,0,7);X.fill();X.beginPath();X.ellipse(-36,-108,46,34,-.6,0,7);X.fill();
 // ink notes
 const N=o.notes||[];X.textBaseline='middle';
 N.forEach((n,i)=>{const gone=C(n.gone||0),wash=C(n.wash||0);if(gone>=1)return;const POS=[[260,-78],[700,-86],[470,4],[270,86],[700,92]],pp=n.x!=null?[n.x,n.y]:POS[i%5];const nx=pp[0],ny=pp[1];
  X.save();X.translate(nx+gone*60,ny-gone*420);X.rotate((i%2?.05:-.04)+gone*.6);X.globalAlpha=(1-wash*.92)*(1-gone);
  X.font=`700 ${n.size||44}px 'Comic Relief','Comic Sans MS',Inter`;X.fillStyle=n.col||'#1f3fbf';X.textAlign='center';
  if(wash>0){X.save();X.globalAlpha*=.5;for(let k=0;k<6;k++){const dx=-120+k*48,len=wash*(60+rnd(k+i*7)*120);X.strokeStyle=n.col||'#1f3fbf';X.lineWidth=7;X.beginPath();X.moveTo(dx+10*wash,-10);X.lineTo(dx+len,-10+wash*8);X.stroke()}X.restore();X.filter=`blur(${wash*6}px)`}
  X.fillText(n.txt,0,0);X.filter='none';
  if(n.ul){X.strokeStyle=n.col||'#1f3fbf';X.lineWidth=6;X.beginPath();X.moveTo(-X.measureText(n.txt).width/2,34);X.quadraticCurveTo(0,44,X.measureText(n.txt).width/2,30);X.stroke()}
  X.restore()});
 // the kid's heart (drawn stroke by stroke) + 'DAD'
 if(o.heart>0){const k=C(o.heart);X.save();X.translate(480,-14);X.rotate(0);X.scale(.95,.95);X.strokeStyle='#e2353a';X.lineWidth=13;X.lineCap='round';X.beginPath();const steps=Math.floor(60*k);for(let q=0;q<=steps;q++){const a=q/60*Math.PI*2,hx=16*Math.pow(Math.sin(a),3)*5.2,hy=-(13*Math.cos(a)-5*Math.cos(2*a)-2*Math.cos(3*a)-Math.cos(4*a))*5.2;q?X.lineTo(hx,hy-20):X.moveTo(hx,hy-20)}X.stroke();
  if(k>.75){X.globalAlpha=C((k-.75)/.25);X.font="700 54px 'Comic Relief',Inter";X.fillStyle='#e2353a';X.textAlign='center';X.fillText('DAD',0,92)}X.restore()}
 // shower water running over the arm
 if(o.drops>0){X.save();X.globalAlpha=.55*o.drops;for(let k=0;k<22;k++){const q=(t*1.6+rnd(k*3))%1,xx=rnd(k)*900+40;X.strokeStyle=k%2?'#bfe6ff':'#ffffff';X.lineWidth=6;X.beginPath();X.moveTo(xx,-150+q*300);X.lineTo(xx,-150+q*300+40);X.stroke();X.fillStyle='rgba(255,255,255,.8)';X.beginPath();X.arc(rnd(k+40)*900+40,rnd(k+9)*160-80,6+rnd(k)*6,0,7);X.fill()}X.restore()}
 if(o.pen){const[px,py]=o.pen;X.save();X.translate(px,py);X.rotate(-.9);rr(-14,-210,28,190,10,o.penc||'#e2353a',6);X.fillStyle='#f4f4f4';X.beginPath();X.moveTo(-14,-20);X.lineTo(14,-20);X.lineTo(0,10);X.closePath();X.fill();X.strokeStyle=OUT;X.lineWidth=5;X.stroke();X.restore()}
 X.restore()}
// inkFly3(txt,x0,y0,x1,y1,p,col): one handwritten note flying off the arm into the phone (screen space), shrinking as it lands
function inkFly3(txt,x0,y0,x1,y1,p,col='#1f3fbf'){if(p<=0||p>=1)return;const k=eio(p);X.save();X.setTransform(1,0,0,1,0,0);const x=lerp(x0,x1,k),y=Math.max(360,lerp(y0,y1,k)-Math.sin(p*Math.PI)*90);X.translate(x,y);X.rotate(lerp(-.2,.1,k));X.scale(lerp(1.1,.45,k),lerp(1.1,.45,k));X.globalAlpha=1-C((p-.8)/.2);
 X.font="700 64px 'Comic Relief',Inter";X.textAlign='center';X.textBaseline='middle';const w=X.measureText(txt).width+50;rr(-w/2,-50,w,100,24,'#fdf3e3',6);X.fillStyle=col;X.fillText(txt,0,2);X.restore()}

// ===== craft ladder 2026-11-30 08:00 (car-interior kit, example pipeline/examples/cyber_kinetic/) =====
// carInside3(t,o): view from the DASHBOARD looking back into a family car: roof, rear window with a scrolling street (o.speed px/s, 0 = parked;
// o.school = school front + SCHOOL sign in the rear window), side windows with passing blur, back bench (o.seat), front-seat headrest behind the driver.
// Draw order: carInside3(t,o) -> back-seat passengers -> carFront3(t,o) (driver seat) -> driver -> carDash3(t,o) (wheel, dash, mirror + swinging air freshener).
function carInside3(t,o={}){const sp=o.speed==null?160:o.speed,night=o.night;
 X.fillStyle=night?'#1b1d2a':'#3a3f4b';X.fillRect(-2000,-2000,5080,6000);
 // rear window scenery
 X.save();X.beginPath();X.roundRect(250,500,580,370,60);X.clip();
 const g=X.createLinearGradient(0,500,0,870);g.addColorStop(0,night?'#1c2450':'#9fd3f5');g.addColorStop(1,night?'#4a3a6a':'#fde7c4');X.fillStyle=g;X.fillRect(250,500,580,370);
 const off=(t*sp)%360;
 if(o.school){rr(300,600,480,260,0,'#c96f4f',0);rr(400,620,280,70,14,'#2f5d8a',0);txt('SCHOOL',540,655,48,'#fff',0,'900 ');for(const wx of[330,700])rr(wx,720,60,80,6,'#9fd0f0',0);rr(500,720,80,140,6,'#6a3a24',0);
  for(let k=0;k<4;k++){const kx=320+k*130+Math.sin(t*2+k)*10;circ(kx,800,16,'#fff',4);rr(kx-14,814,28,40,10,['#e53935','#1e88e5','#ffb300','#43a047'][k],0)}}
 else{pblur(2,()=>{for(let k=-1;k<4;k++){const hx=250+k*360+off;rr(hx,640,200,190,0,['#e8b38a','#c9d6a3','#e39a9a'][(k+9)%3],0);path(()=>{X.moveTo(hx-14,640);X.lineTo(hx+100,575);X.lineTo(hx+214,640);X.closePath()},'#7a4a3a',0);rr(hx+30,690,50,50,4,night?'#ffd77a':'#bfe3f7',0);rr(hx+120,690,50,50,4,night?'#ffd77a':'#bfe3f7',0);
   circ(hx+300,700,52,'#5aa05a',0);rr(hx+294,740,12,90,4,'#6a4a2a',0)}});}
 X.fillStyle='#5f6470';X.fillRect(250,830,580,40);X.restore();
 rr(250,500,580,370,60,null,14);X.save();X.globalAlpha=.12;X.fillStyle='#fff';X.beginPath();X.moveTo(300,510);X.lineTo(420,510);X.lineTo(330,860);X.lineTo(260,860);X.fill();X.restore();
 // side windows (cut by the frame edge) with motion streaks
 for(const sx of[-120,960]){X.save();X.beginPath();X.roundRect(sx,430,240,520,40);X.clip();X.fillStyle=night?'#2a2f55':'#bfe3f7';X.fillRect(sx,430,240,520);X.globalAlpha=.5;for(let k=0;k<6;k++){const yy=520+k*70,xx=((t*sp*2.2+k*97)%360);X.fillStyle=k%2?'#7fbf7f':'#e0c09a';X.fillRect(sx+240-xx,yy,120,26)}X.restore();rr(sx,430,240,520,40,null,12)}
 // roof + grab handle + interior light
 X.fillStyle=night?'#262838':'#4a505d';X.fillRect(-200,0,1480,430);rr(380,300,320,60,30,'#5b6170',6);circ(540,330,16,night?'#ffe9a8':'#d9dde6',4);
 // back bench
 const sc=o.seat||'#2f3442';rr(170,880,740,520,90,sc,10);rr(230,920,280,380,60,'rgba(255,255,255,.06)',0);rr(570,920,280,380,60,'rgba(255,255,255,.06)',0);
 line([[540,900],[540,1380]],6,'rgba(0,0,0,.35)');}
function carFront3(t,o={}){const sc=o.front||'#252a36';const x=o.dx||360;rr(x-230,1020,460,900,120,sc,10);rr(x-130,880,260,190,60,sc,10);rr(x-30,1060,60,60,0,'#1a1d26',0);}
function seatbelt3(x0,y0,x1,y1,s=1){line([[x0,y0],[x1,y1]],34*s,'#151515');line([[x0,y0],[x1,y1]],22*s,'#4b5160');}
function carDash3(t,o={}){const night=o.night,x=o.dx||360;
 // steering wheel (back side, seen from the dash) in front of the driver
 X.save();X.translate(x+10,1520);X.rotate(Math.sin(t*1.3)*.06*(o.speed===0?0:1));X.lineWidth=46;X.strokeStyle='#151515';X.beginPath();X.ellipse(0,0,250,120,0,Math.PI*1.05,Math.PI*1.95);X.stroke();X.lineWidth=30;X.strokeStyle='#2c2f38';X.beginPath();X.ellipse(0,0,250,120,0,Math.PI*1.05,Math.PI*1.95);X.stroke();X.restore();
 const g=X.createLinearGradient(0,1560,0,1920);g.addColorStop(0,'#2a2d36');g.addColorStop(1,'#14161c');X.fillStyle=g;X.beginPath();X.moveTo(-200,1600);X.quadraticCurveTo(540,1540,1280,1600);X.lineTo(1280,2100);X.lineTo(-200,2100);X.closePath();X.fill();
 line([[-200,1600],[540,1556],[1280,1600]],8,'#3c404c');
 rr(620,1640,240,90,16,night?'#0b2a2a':'#0f1a22',6);txt(o.clock||'08:10',740,1685,46,night?'#5ef0c0':'#7fd4ff',0,'800 ');
 // rear-view mirror + swinging air freshener (background life)
 rr(430,250,220,70,30,'#1c1f27',8);rr(446,262,188,46,22,night?'#30355a':'#9fb7d0',0);line([[540,220],[540,250]],10,'#1c1f27');
 const sw=Math.sin(t*2.4)*.25;X.save();X.translate(540,320);X.rotate(sw);line([[0,0],[0,40]],3,'#eee');X.translate(0,40);path(()=>{X.moveTo(0,0);X.lineTo(28,40);X.lineTo(14,40);X.lineTo(34,72);X.lineTo(-34,72);X.lineTo(-14,40);X.lineTo(-28,40);X.closePath()},'#2fb36a',4);X.restore();}
// headphones3(x,y,s,o): over-ear headphones (o.col cups, o.band, o.tag = price tag text e.g. '-50%'), o.wear = drawn as worn (band arc only above y)
function headphones3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);X.rotate(o.rot||0);const c=o.col||'#ff4f8b';
 X.lineWidth=26;X.strokeStyle='#151515';X.beginPath();X.arc(0,10,110,Math.PI*1.08,Math.PI*1.92);X.stroke();X.lineWidth=14;X.strokeStyle=o.band||'#f2f2f2';X.beginPath();X.arc(0,10,110,Math.PI*1.08,Math.PI*1.92);X.stroke();
 for(const d of[-1,1]){rr(d*105-30,-10,60,100,26,c,7);rr(d*105-(d>0?34:-4)-0,6,30,68,14,'rgba(255,255,255,.35)',0)}
 if(o.tag){X.save();X.translate(120,90);X.rotate(.25);rr(-62,-30,124,60,14,'#ffd23f',6);txt(o.tag,0,2,34,'#151515',0,'900 ');X.restore()}X.restore()}
// shopLaptop3(x,y,s,o): laptop with a shop page: product (headphones) + button that turns into ORDERED ✓ (o.p 0..1 = press progress, o.ordered)
function shopLaptop3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);gshadow(0,24,300,.3);
 path(()=>{X.moveTo(-300,0);X.lineTo(300,0);X.lineTo(340,30);X.lineTo(-340,30);X.closePath()},'#aab3bd',7);rr(-280,-380,560,372,22,'#2e3440',8);rr(-256,-356,512,324,10,'#fbfbfd',0);rr(-256,-356,512,48,10,'#7b2ff7',0);txt('🛒 CYBER MONDAY',-90,-332,26,'#fff',0,'800 ');
 headphones3(-120,-210,.62,{col:'#ff4f8b'});txt('-50%',90,-250,58,'#e53935',0,'900 ');txt('ends 23:59',90,-196,26,'#555',0,'700 ');
 if(o.ordered){circ(-110,-90,30,'#25d366',0);txt('✓',-110,-88,38,'#fff',0,'900 ');txt('ORDERED',40,-90,40,'#1a8a4a',0,'900 ')}else{const k=o.p||0;rr(-150,-120,300,62,31,k>.5?'#5a1fc0':'#7b2ff7',0);txt('ORDER NOW',0,-89,32,'#fff',0,'900 ')}
 X.restore()}
// ---------- craft ladder 2026-11-30 10:00 FUN FACT (dolphin reel, pipeline/examples/dolphin_doc/) ----------
// missingPoster3(x,y,s,{rot,fall,face}) hand-drawn 'MISSING' poster of you (tape corners, red header, doodled face with long dark hair, 'LAST SEEN: 3 WEEKS AGO')
// granCam3(t,{poster,laugh,talk,gasp}) grandma's side of a video call (cosy flowery wallpaper, framed photo, lamp, grey bun + specs + pearls);
//   draw it inside videoCall3: videoCall3(x,y,s,{t,name:'Grandma',fn:tt=>granCam3(tt,{poster:1})}). poster: 1 = held up, 0 = lowered/away.
function missingPoster3(x,y,s=1,o={}){X.save();X.translate(x,y+(o.fall||0)*400);X.rotate((o.rot||0)+(o.fall||0)*.6);X.scale(s,s);X.globalAlpha=1-C((o.fall||0)*1.3)*.0;
 X.fillStyle='rgba(0,0,0,.18)';X.fillRect(-150+10,-200+12,300,400);rr(-150,-200,300,400,6,'#fbf6e8',6);
 X.fillStyle='rgba(255,230,140,.75)';for(const [a,b,r] of [[-140,-196,-.5],[140,-196,.5]]){X.save();X.translate(a,b);X.rotate(r);X.fillRect(-36,-12,72,24);X.restore()}
 X.font="900 64px Inter";X.fillStyle='#e0322f';X.textAlign='center';X.textBaseline='middle';X.fillText('MISSING',0,-140);
 rr(-90,-95,180,170,10,'#ffffff',5);X.fillStyle='#3a2418';X.beginPath();X.ellipse(0,-10,62,74,0,Math.PI,0);X.lineTo(62,60);X.lineTo(-62,60);X.closePath();X.fill();
 circ(0,-5,48,'#f2d2b6',5);X.fillStyle='#151515';circ(-17,-10,6,'#151515',0);circ(17,-10,6,'#151515',0);X.strokeStyle='#151515';X.lineWidth=4;X.beginPath();X.arc(0,14,14,.15*Math.PI,.85*Math.PI);X.stroke();
 X.fillStyle='#3a2418';X.beginPath();X.ellipse(0,-42,50,20,0,Math.PI,0);X.fill();
 X.font="800 28px Inter";X.fillStyle='#151515';X.fillText('LAST SEEN:',0,112);X.fillStyle='#e0322f';X.fillText('3 WEEKS AGO',0,150);X.restore()}
function granCam3(t,o={}){const g=X.createLinearGradient(0,-200,0,200);g.addColorStop(0,'#f2d7c9');g.addColorStop(1,'#e2b9a6');X.fillStyle=g;X.fillRect(-300,-200,600,400);
 X.fillStyle='rgba(200,110,130,.35)';for(let i=0;i<9;i++)for(let j=0;j<5;j++){const x=-280+i*70+(j%2)*35,y=-180+j*80;X.beginPath();for(let k=0;k<5;k++){const a=k*1.2566;X.ellipse(x+Math.cos(a)*8,y+Math.sin(a)*8,7,5,a,0,7)}X.fill()}
 rr(-250,-150,110,130,6,'#b98b4e',6);rr(-236,-136,82,102,4,'#bfe0f0',0);circ(-195,-95,18,'#f2d2b6',3);
 X.fillStyle='#ffe6a8';X.beginPath();X.moveTo(190,-170);X.lineTo(250,-170);X.lineTo(270,-110);X.lineTo(170,-110);X.closePath();X.fill();X.fillStyle='rgba(255,230,160,.25)';X.beginPath();X.arc(220,-120,120,0,7);X.fill();
 const hop=o.laugh?Math.abs(Math.sin(t*9))*8:0;
 sm(-10,330-hop,.42,{t,hair:'bun',hairc:'#cfd3da',col:'#f0cdb0',jumper:'#7a5aa8',lashes:1,eyes:o.laugh?'happy':(o.gasp?'wide':'open'),brow:o.laugh?'up':(o.poster?'angry':'worried'),mouth:o.laugh?'grin':(o.gasp?'o':'frown'),talk:o.talk?t:null,look:[.2,0],armR:o.poster?150:20,bendR:o.poster?-30:0,armL:o.poster?150:20,bendL:o.poster?30:0,noshadow:1});
 specs(-10+.2*14*.42,330-hop-845*.42,.42);X.strokeStyle='#f4f4f4';X.lineWidth=5;X.setLineDash([2,9]);X.beginPath();X.arc(-10,330-hop-640*.42,46,.2*Math.PI,.8*Math.PI);X.stroke();X.setLineDash([]);
 if(o.poster)missingPoster3(150,-10+Math.sin(t*4)*4,.42,{rot:.08});}

// craft ladder 2026-11-30 12:00 STORY (sleepover, pipeline/examples/sleepover_look3/): frontDoor3() mint hallway with the front door OPEN onto a dusk street
// (coral->magenta->indigo sky, first stars, far houses with lit windows, lamp post, a car driving off with tail lights = o.car 0..1, porch step, wreath);
// o.mess = laundry basket + shoes pile + post on the mat; o.lights = fairy lights along the banister; doorway x 560..900 (stand a visitor at x≈730, feet y≈1600, s≈.6)
function frontDoor3(t,o={}){const hz=1300;proom(t,{hz,win:null,frame:null,plant:null,lamp:0,wall:o.wall||'#bfe3d6',wall2:o.wall2||'#9fcfbf',floor:'#a7754c',floor2:'#7f5434'});
 // wainscot
 X.fillStyle='rgba(255,255,255,.35)';X.fillRect(-3000,hz-300,8000,10);for(let k=-10;k<30;k++){X.strokeStyle='rgba(60,110,95,.18)';X.lineWidth=4;X.strokeRect(k*150+10,hz-280,120,220)}
 const DX=560,DW=340,DT=560;
 // left: stairs + banister (+ fairy lights)
 stairs3(-60,hz+20,{n:7,w:62,h:78,col:'#9a6a40',riser:'#f7f1e6',side:'#a9d6c7'});
 X.strokeStyle='#6a4426';X.lineWidth=14;X.beginPath();X.moveTo(-40,hz-120);X.lineTo(400,hz-640);X.stroke();for(let k=0;k<7;k++){line([[-20+k*62,hz-120-k*72],[-20+k*62,hz+10-k*78]],6,'#6a4426')}
 if(o.lights)for(let k=0;k<12;k++){const lx=-30+k*38,ly=hz-110-k*44+Math.sin(k)*6,on=(Math.sin(t*4+k*1.7)>-.2);circ(lx,ly,8,['#ffd23f','#ff5a7a','#7cf0a0','#6ab8ff'][k%4],3);if(on)glow(lx,ly,34,'255,230,170',.45)}
 // outside through the doorway
 X.save();X.beginPath();X.rect(DX,DT,DW,hz-DT);X.clip();
 const g=X.createLinearGradient(0,DT,0,hz);const d=o.dusk==null?1:o.dusk;g.addColorStop(0,d?'#2a2a6e':'#7fb6e6');g.addColorStop(.45,d?'#b04a8a':'#bfe0f7');g.addColorStop(1,d?'#ff9a6a':'#fff1d6');X.fillStyle=g;X.fillRect(DX,DT,DW,hz-DT);
 if(d)for(let k=0;k<9;k++){X.globalAlpha=.5+.5*Math.sin(t*3+k);circ(DX+((k*97)%DW),DT+20+((k*53)%160),2.5,'#fff',0)}X.globalAlpha=1;
 pblur(2,()=>{for(let k=0;k<4;k++){const hx=DX-60+k*120,hh=180+(k%2)*50;X.fillStyle=['#5a3f6e','#6e4a72','#4e3a64','#634770'][k];X.fillRect(hx,1010-hh,110,hh+60);X.beginPath();X.moveTo(hx-8,1010-hh);X.lineTo(hx+55,960-hh);X.lineTo(hx+118,1010-hh);X.fill();for(let w=0;w<2;w++){X.fillStyle=(k+w)%3?'#ffd98a':'#3a2d50';X.fillRect(hx+18+w*48,1040-hh,26,32)}}});
 // lamp post + light cone
 rr(DX+300,820,10,300,3,'#2b2440',0);circ(DX+305,815,16,'#fff3c4',0);glow(DX+305,815,120,'255,230,170',.5);
 // road + car leaving
 X.fillStyle='#3c3550';X.fillRect(DX,1080,DW,70);X.fillStyle='#b3a39a';X.fillRect(DX,1150,DW,160);
 if(o.car!=null){const cx=lerp(DX+120,DX+DW+260,eo(C(o.car)));pcar(cx,1120,.32,{t,col:'#4a8fe0',col2:'#2f6ab0'});glow(cx-70,1100,40,'255,60,60',.7)}
 // porch step
 rr(DX-20,hz-40,DW+40,40,6,'#c9b8a8',6);X.restore();
 // door frame + open door leaf (swung inward, right)
 X.strokeStyle='#151515';X.lineWidth=8;rr(DX-26,DT-30,DW+52,30,6,'#f7f1e6',7);rr(DX-26,DT-30,26,hz-DT+30,4,'#f7f1e6',7);rr(DX+DW,DT-30,26,hz-DT+30,4,'#f7f1e6',7);
 X.fillStyle='#d9485a';X.beginPath();X.moveTo(DX+DW+26,DT-10);X.lineTo(DX+DW+170,DT-60);X.lineTo(DX+DW+170,hz+60);X.lineTo(DX+DW+26,hz);X.closePath();X.fill();X.stroke();
 X.strokeStyle='rgba(0,0,0,.2)';X.lineWidth=6;X.strokeRect(DX+DW+60,DT+60,80,260);X.strokeRect(DX+DW+60,DT+380,80,260);circ(DX+DW+150,DT+420,9,'#ffd23f',4);
 // wreath on the open door
 X.save();X.strokeStyle='#2f7a45';X.lineWidth=22;X.beginPath();X.arc(DX+DW+100,DT+150,46,0,7);X.stroke();for(let k=0;k<8;k++){circ(DX+DW+100+Math.cos(k*.8)*46,DT+150+Math.sin(k*.8)*46,6,'#e2353a',0)}X.restore();
 // wall: mirror, coat hooks with coats, framed photo
 X.fillStyle='#e9e2d6';rr(420,640,120,150,10,'#c99a52',6);rr(432,652,96,126,6,'#fde3ea',0);X.fillStyle='#ff5a7a';circ(480,715,22,'#ff9aa8',0);
 rr(200,520,170,16,6,'#6a4426',5);for(let k=0;k<3;k++){const cx0=230+k*55;X.fillStyle=['#e0a43a','#3f5a80','#8a3a5a'][k];X.beginPath();X.moveTo(cx0-24,536);X.lineTo(cx0+24,536);X.lineTo(cx0+30,720);X.lineTo(cx0-30,720);X.closePath();X.fill();X.strokeStyle='#151515';X.lineWidth=5;X.stroke()}
 // rug
 X.save();X.globalAlpha=.9;ell(540,hz+300,330,60,'#e86a8a',6);ell(540,hz+300,250,40,'#f6c2cf',0);X.restore();
 if(o.mess){// laundry basket overflowing + shoe pile + post on the mat
  rr(60,hz+120,150,120,14,'#d8c2a0',6);for(let k=0;k<6;k++){X.fillStyle=['#4a8fe0','#ff5a7a','#ffd23f','#7cc47c','#fff','#b07ae0'][k];X.beginPath();X.ellipse(80+k*24,hz+110-Math.abs(Math.sin(k*1.3))*40,32,20,k,0,7);X.fill();X.strokeStyle='#151515';X.lineWidth=4;X.stroke()}
  for(let k=0;k<4;k++){ell(620+k*58,hz+150+(k%2)*20,34,14,['#151515','#c8553d','#4a8fe0','#7a4a2a'][k],4)}
  for(let k=0;k<3;k++){X.save();X.translate(640+k*50,hz+60);X.rotate(-.3+k*.25);rr(-40,-26,80,52,4,'#fffaf0',4);X.restore()}}
}
// rolled sleeping bag with straps (hold under an arm: draw in holdL/holdR), o.col
function sleepBag3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);X.rotate(o.rot||0);const c=o.col||'#ff7a3d';
 rr(-110,-55,220,110,55,c,7);X.strokeStyle='rgba(0,0,0,.18)';X.lineWidth=6;for(let k=-1;k<=1;k++){X.beginPath();X.moveTo(k*55,-52);X.quadraticCurveTo(k*55+12,0,k*55,52);X.stroke()}
 ell(110,0,30,55,'#ffd9b8',6);X.strokeStyle='#151515';X.lineWidth=4;X.beginPath();for(let a=0;a<12;a+=.5)X.lineTo(110+Math.cos(a)*a*2,Math.sin(a)*a*4);X.stroke();
 for(const sx of[-60,50])rr(sx,-62,16,124,4,'#2b2f3a',0);X.restore()}
// pillow fort: blanket over two chairs + cushions + fairy lights + glow inside (o.kids fn draws inside)
function pillowFort3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 glow(0,-120,260,'255,210,140',.45);
 X.fillStyle='#3a2a50';X.beginPath();X.moveTo(-230,0);X.lineTo(-170,-300);X.lineTo(170,-300);X.lineTo(230,0);X.closePath();X.fill();
 if(o.kids){X.save();X.beginPath();X.moveTo(-230,0);X.lineTo(-170,-300);X.lineTo(170,-300);X.lineTo(230,0);X.closePath();X.clip();o.kids();X.restore()}
 const g=X.createLinearGradient(-300,0,300,0);g.addColorStop(0,'#7a5ae0');g.addColorStop(1,'#a07af0');X.fillStyle=g;X.strokeStyle='#151515';X.lineWidth=8;
 for(const d of[-1,1]){X.beginPath();X.moveTo(d*120,-330);X.quadraticCurveTo(d*240,-320,d*300,-40+Math.sin(t*2+d)*4);X.lineTo(d*330,10);X.lineTo(d*230,10);X.quadraticCurveTo(d*200,-200,d*150,-300);X.closePath();X.fill();X.stroke()}
 X.beginPath();X.moveTo(-200,-300);X.quadraticCurveTo(0,-390,200,-300);X.quadraticCurveTo(0,-330,-200,-300);X.closePath();X.fill();X.stroke();
 X.fillStyle='#fff';for(let k=0;k<14;k++){circ(-260+k*40,-200+Math.sin(k)*40,6,'rgba(255,255,255,.6)',0)}
 for(let k=0;k<11;k++){const a=k/10,lx=lerp(-210,210,a),ly=-300-Math.sin(a*Math.PI)*70+10;circ(lx,ly,8,['#ffd23f','#ff5a7a','#7cf0a0','#6ab8ff'][k%4],3);if(Math.sin(t*5+k*2)>-.3)glow(lx,ly,30,'255,230,170',.5)}
 for(let k=0;k<4;k++){rr(-300+k*150,-50,130,70,30,['#ffd23f','#ff9db8','#7cc47c','#6ab8ff'][k],6)}
 X.restore()}
// popcorn bowl (hold in a hand)
function popcorn3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);for(let k=0;k<14;k++){const px=-70+(k*37)%140,py=-30-((k*23)%50);X.fillStyle='#fff8e0';X.strokeStyle='#151515';X.lineWidth=4;X.beginPath();for(let j=0;j<5;j++){const a=j/5*6.28;X.arc(px+Math.cos(a)*9,py+Math.sin(a)*9,9,0,7)}X.fill();X.stroke()}
 X.fillStyle='#e2353a';X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.moveTo(-95,-30);X.lineTo(95,-30);X.lineTo(70,50);X.lineTo(-70,50);X.closePath();X.fill();X.stroke();X.fillStyle='#fff';for(let k=0;k<3;k++){X.beginPath();X.moveTo(-60+k*50,-30);X.lineTo(-40+k*50,-30);X.lineTo(-35+k*45,50);X.lineTo(-50+k*45,50);X.closePath();X.fill()}X.restore()}

// ---------- craft ladder 2026-11-30 13:00 (WHAT IS: Sara's card, MASCOT HOST format) ----------
// officeOpen3(t,{clock,dusk,walker:0|1,bunting:0..1}) bright open-plan office: big windows with a blurred city skyline + drifting clouds,
//   ceiling pendant lamps, back row of desks with glowing monitors, a whiteboard with sticky notes, wall clock, coffee machine with steam,
//   tall plants, a passer-by with a mug walking across the back (walker), birthday bunting across the windows (bunting). floor y≈1260.
// officeDesk3(x,y,s,{mon,mug,plant,lit,papers}) front desk (y = desk top) with monitor, mug, pen pot, small plant.
// bdayCard3(x,y,s,{sigs:0..6,open:0..1,rot,t}) big birthday card (cake + 'HAPPY BIRTHDAY SARA!'); sigs = handwritten signatures appear one by one.
// flipChart3(x,y,s,{lines:[...],flip:0..1,title,t}) easel flip chart (y = feet): marker-drawn lines; flip animates the page turn.
// acceptPhone3(x,y,s,{p,name,col}) small phone with the Memopai invite card: 'Accept' button gets tapped at p>.5 -> green ✓ Accepted.
// pointer3(x0,y0,x1,y1,s) presenter's pointer stick (draw in memo's hand position).
function officeOpen3(t,o={}){const hz=1260;
 const g=X.createLinearGradient(0,-300,0,hz);g.addColorStop(0,'#eef1f6');g.addColorStop(1,'#d9dfe9');X.fillStyle=g;X.fillRect(-3000,-3000,8000,4300);
 // windows with city
 for(let k=-2;k<6;k++){const wx=-260+k*330;X.save();X.beginPath();X.rect(wx,180,290,760);X.clip();
  const sg=X.createLinearGradient(0,180,0,940);sg.addColorStop(0,o.dusk?'#ff9f7a':'#8fc8f2');sg.addColorStop(1,o.dusk?'#ffd2a0':'#dff1ff');X.fillStyle=sg;X.fillRect(wx,180,290,760);
  X.globalAlpha=.85;for(let c=0;c<3;c++){const cx=((c*410+k*137+t*14)%1600)-300;ell(cx,300+c*70,90,26,'rgba(255,255,255,.9)',0);ell(cx+60,290+c*70,60,22,'rgba(255,255,255,.9)',0)}X.globalAlpha=1;
  pblur(3,()=>{for(let b=0;b<6;b++){const bw=40+rnd(k*9+b)*50,bh=180+rnd(k*7+b*3)*360,bx=wx+b*52-10;X.fillStyle=b%2?'#9fb2c8':'#b7c6d8';X.fillRect(bx,940-bh,bw,bh);X.fillStyle='rgba(255,255,255,.55)';for(let r=0;r<bh/40-1;r++)for(let q=0;q<2;q++)X.fillRect(bx+8+q*(bw/2-4),950-bh+r*40,bw/2-14,14)}});
  X.restore();rr(wx,180,290,760,6,null,0);X.strokeStyle='#c3ccd8';X.lineWidth=16;X.strokeRect(wx,180,290,760);X.lineWidth=8;X.beginPath();X.moveTo(wx+145,180);X.lineTo(wx+145,940);X.stroke()}
 X.fillStyle='#cfd6e1';X.fillRect(-3000,940,8000,40);
 // bunting
 if(o.bunting){const n=26;for(let k=0;k<n;k++){const p=C(o.bunting*1.4-k/n*.4);if(p<=0)continue;const x=-200+k*60,y=260+Math.sin(k/n*Math.PI)*60+Math.sin(t*2+k)*4;X.save();X.translate(x,y);X.scale(p,p);X.fillStyle=['#ff5a7a','#ffd23f','#5ad1ff','#8fe07a','#c79bff'][k%5];X.beginPath();X.moveTo(-24,0);X.lineTo(24,0);X.lineTo(0,46);X.closePath();X.fill();X.restore()}X.strokeStyle='#7a6a8a';X.lineWidth=3;X.beginPath();for(let k=0;k<n;k++){const x=-200+k*60,y=260+Math.sin(k/n*Math.PI)*60;k?X.lineTo(x,y):X.moveTo(x,y)}X.stroke()}
 // pendant lamps
 for(let k=0;k<4;k++){const lx=-60+k*400;line([[lx,-400],[lx,120]],4,'#555');X.fillStyle='#2b3a4a';X.beginPath();X.moveTo(lx-60,170);X.lineTo(lx+60,170);X.lineTo(lx+30,120);X.lineTo(lx-30,120);X.closePath();X.fill();glow(lx,190,170,'255,230,170',.35)}
 // whiteboard + clock (left wall section)
 rr(-560,330,0,0,0,null,0);
 // back desks row with monitors + colleagues' chairs
 for(let k=-1;k<6;k++){const dx=-120+k*300;X.fillStyle='#b98b5e';X.fillRect(dx-120,1090,240,22);X.fillStyle='#8a6545';X.fillRect(dx-110,1112,12,150);X.fillRect(dx+98,1112,12,150);
  rr(dx-70,990,140,92,8,'#2a2f3a',0);X.fillStyle=(Math.sin(t*1.3+k)>.7)?'#bfe6ff':'#7fb8e8';X.fillRect(dx-62,998,124,76);X.fillStyle='#2a2f3a';X.fillRect(dx-6,1082,12,10);
  if(k%2==0){rr(dx-50,1120,100,40,16,'#3c4a62',0)}}
 // plants
 for(const px of[-330,1420]){rr(px-50,1120,100,140,14,'#e9e2d6',0);for(let l=0;l<9;l++){const a=-Math.PI/2+(l-4)*.32+Math.sin(t*1.5+l)*.04;X.save();X.translate(px,1125);X.rotate(a);ell(70+l%3*12,0,70,20,l%2?'#3f9a5c':'#56b36f',0);X.restore()}}
 // coffee machine with steam (right)
 X.fillStyle='#c7cdd6';X.fillRect(1180,1110,300,150);rr(1250,950,150,160,14,'#3a3f48',0);circ(1325,1000,16,'#ff5a5a',0);rr(1300,1060,50,40,6,'#fff',0);
 for(let k=0;k<3;k++){const q=(t*.6+k/3)%1;X.globalAlpha=(1-q)*.5;circ(1325+Math.sin(q*6+k)*14,1050-q*120,10+q*14,'#fff',0)}X.globalAlpha=1;
 // wall clock
 const cx=810,cy=110;circ(cx,cy,58,'#fff',8);const hh=o.clock||[10,0];for(let k=0;k<12;k++){const a=k/12*Math.PI*2;line([[cx+Math.sin(a)*44,cy-Math.cos(a)*44],[cx+Math.sin(a)*50,cy-Math.cos(a)*50]],4,'#333')}
 const ah=(hh[0]%12+hh[1]/60)/12*Math.PI*2,am=hh[1]/60*Math.PI*2;line([[cx,cy],[cx+Math.sin(ah)*28,cy-Math.cos(ah)*28]],7,'#222');line([[cx,cy],[cx+Math.sin(am)*40,cy-Math.cos(am)*40]],5,'#222');
 // passer-by with a mug at the back
 if(o.walker){const wx=((t*120)%1900)-300;sm(wx,1250,.42,{t,walk:t,hair:'spike',hairc:'#5a3a22',col:'#c98e64',jumper:'#7a5cc4',look:[.8,0],noshadow:1,armR:120,bendR:-120,holdR:(x,y)=>{rr(x-14,y-30,28,32,6,'#fff',4)}})}
 // floor (carpet tiles)
 const fg=X.createLinearGradient(0,hz,0,2100);fg.addColorStop(0,'#8a94a8');fg.addColorStop(1,'#646e84');X.fillStyle=fg;X.fillRect(-3000,hz,8000,3000);
 X.strokeStyle='rgba(255,255,255,.07)';X.lineWidth=3;for(let k=-10;k<=10;k++){X.beginPath();X.moveTo(540+k*60,hz);X.lineTo(540+k*300,2100);X.stroke()}
 for(let k=1;k<8;k++){const y=hz+k*k*14;X.beginPath();X.moveTo(-3000,y);X.lineTo(5000,y);X.stroke()}}
function officeDesk3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);gshadow(0,420,480,.25);
 X.fillStyle='#6d4c34';X.fillRect(-400,30,22,400);X.fillRect(378,30,22,400);rr(-460,-14,920,50,12,'#d3a574',7);
 if(o.mon!==0){const mx=o.mx==null?-230:o.mx;rr(mx-170,-360,340,220,16,'#2a2f3a',7);X.fillStyle=o.lit?'#cfe9ff':'#7fb8e8';X.fillRect(mx-152,-342,304,184);X.fillStyle='rgba(40,60,90,.45)';for(let k=0;k<5;k++)X.fillRect(mx-130,-320+k*32,200-k*24,12);line([[mx,-140],[mx,-16]],16,'#2a2f3a');rr(mx-80,-24,160,18,8,'#2a2f3a',0)}
 if(o.mug!==0){rr(150,-90,64,76,12,'#ff6b6b',6);X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.arc(220,-52,18,-1.4,1.4);X.stroke();for(let k=0;k<2;k++){const q=((o.t||0)*.7+k/2)%1;X.globalAlpha=(1-q)*.45;circ(180+Math.sin(q*6)*8,-100-q*80,8+q*10,'#fff',0)}X.globalAlpha=1}
 rr(270,-110,56,96,10,'#3c4a62',6);line([[285,-110],[278,-170]],6,'#ffd23f');line([[305,-110],[318,-160]],6,'#5ad1ff');
 if(o.papers){for(let k=0;k<3;k++){X.save();X.rotate(-.06+k*.05);rr(-40+k*10,-30-k*6,170,24,4,'#fff',4);X.restore()}}
 if(o.plant!==0){rr(360,-80,60,70,10,'#e9e2d6',6);for(let l=0;l<5;l++){X.save();X.translate(390,-82);X.rotate(-Math.PI/2+(l-2)*.45);ell(34,0,34,11,'#4caf6a',0);X.restore()}}
 X.restore()}
function bdayCard3(x,y,s=1,o={}){const op=C(o.open==null?1:o.open),t=o.t||0;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);gshadow(0,190,300,.25);
 const W=260,H=360;
 // right page
 rr(0,-H/2,W,H,10,'#fffaf0',7);
 X.save();X.font="700 30px 'Comic Relief','Inter'";X.fillStyle='#2a2a4a';X.textAlign='left';
 const S=o.sigs||0,names=['– You','– You 🙃','Ana ♡','Leo!','Marko 🎉','HBD! Ivo'];
 const shown=o.list||names;
 for(let k=0;k<shown.length;k++){const p=C(S-k);if(p<=0)continue;X.globalAlpha=p;X.save();X.translate(26+(k%2)*110,-120+Math.floor(k/2)*86+(k%2)*30);X.rotate(-.08+(k%3)*.06);X.fillStyle=['#2a2a4a','#2a2a4a','#d0346a','#1f7ae0','#1a9a5a','#8a3ac4'][k%6];X.fillText(shown[k],0,0);X.restore()}
 X.restore();
 // left page (front, folding)
 X.save();X.scale(lerp(-1,1,op),1);rr(0,-H/2,-W,H,10,op>.5?'#fff3f6':'#ff7aa2',7);X.restore();
 if(op>.5){X.save();const k=(op-.5)*2;X.globalAlpha=k;X.translate(-W/2,0);
  rr(-70,10,140,70,10,'#ffb3c7',5);rr(-56,-30,112,44,8,'#fff',5);for(let c=-1;c<=1;c++){line([[c*34,-30],[c*34,-62]],7,'#ffd23f');ell(c*34,-74,7,12,'#ff9f3d',0)}
  txt('HAPPY',0,-130,40,'#e0457b',0,'900 ');txt('BIRTHDAY',0,-88,34,'#e0457b',0,'900 ');txt('SARA!',0,128,40,'#5a3ad0',0,'900 ');X.restore()}
 else{txt('🎂',-W/2,10,90,'#fff',0,'400 ')}
 X.restore()}
function flipChart3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 line([[-170,-40],[-200,0]],16,'#5a4030');line([[170,-40],[200,0]],16,'#5a4030');line([[0,-500],[0,0]],16,'#5a4030');
 rr(-210,-680,420,540,14,'#fff',7);rr(-230,-700,460,40,12,'#3c4a62',6);
 const fl=C(o.flip||0);
 X.save();X.beginPath();X.rect(-200,-660,400,510);X.clip();
 const L=o.lines||[];X.textAlign='center';
 for(let k=0;k<L.length;k++){const p=C((o.draw==null?1:o.draw)*L.length-k);if(p<=0)continue;const it=L[k];X.save();X.globalAlpha=Math.min(1,p*1.5);
  X.font=`700 ${it.size||40}px 'Comic Relief','Inter','Noto Color Emoji'`;X.fillStyle=it.col||'#2a2a4a';X.fillText(it.txt,0,-600+(it.y!=null?it.y:k*70));
  if(it.ul){X.strokeStyle=it.col||'#2a2a4a';X.lineWidth=6;X.beginPath();const w=X.measureText(it.txt).width*p;X.moveTo(-w/2,-588+(it.y!=null?it.y:k*70));X.lineTo(w/2,-584+(it.y!=null?it.y:k*70));X.stroke()}X.restore()}
 if(fl>0&&fl<1){X.fillStyle='#f4f4f8';X.save();X.translate(0,-660);X.scale(1,1-fl);X.fillRect(-200,0,400,510);X.restore();X.fillStyle='rgba(0,0,0,.12)';X.fillRect(-200,-660+510*(1-fl),400,14)}
 X.restore();X.restore()}
function acceptPhone3(x,y,s=1,o={}){const p=C(o.p||0);X.save();X.translate(x,y);X.scale(s,s);gshadow(0,190,140,.25);
 rr(-95,-180,190,360,26,'#1b1b1f',6);rr(-82,-160,164,320,16,'#ece5dd',0);
 X.fillStyle='#075e54';X.fillRect(-82,-160,164,46);txt(o.name||'Ana',0,-128,22,'#fff',0,'800 ');
 rr(-70,-96,140,150,14,'#fff',0);if(MAS.complete&&MAS.naturalWidth){X.drawImage(MAS,-24,-90,48,48*MAS.height/MAS.width)}
 txt('Memopai',0,-12,20,'#075e54',0,'900 ');txt('wants to remind you',0,14,15,'#444',0,'700 ');txt(o.what||'🎂 Sign the card',0,36,15,'#444',0,'700 ');
 const ok=p>.5;rr(-64,72,128,48,24,ok?'#25d366':'#128c7e',0);txt(ok?'✓ Accepted':'Accept',0,104,ok?19:22,'#fff',0,'900 ');
 if(p>.3&&p<.75){const q=(p-.3)/.45;X.globalAlpha=1-q;X.strokeStyle='#fff';X.lineWidth=5;X.beginPath();X.arc(0,96,20+q*50,0,7);X.stroke();X.globalAlpha=1}
 if(ok)sparkles(0,96,C((p-.5)/.4),8,90,'#8fff9f');
 X.restore()}
function pointer3(x0,y0,x1,y1,s=1){line([[x0,y0],[x1,y1]],8*s,'#5a4030');circ(x1,y1,8*s,'#ff5a5a',0)}

// ===== craft ladder 2026-11-30 14:00 HALF-HALF (fringe_split): HAIR SALON kit =====
// salon3(t,{grey,clock:[h,m],client:0|1,snow,dryer}) bright terracotta + sage salon: window with a street (snow/passers-by), 2 mirror stations with bulb rings,
// shelf of bottles, hanging plants, hood dryer, wall clock, poster, checker floor (y≈1500..). Station chair centres at x 380 and x 820 (seat y≈1450).
function salon3(t,o={}){const g=X.createLinearGradient(0,-300,0,1500);g.addColorStop(0,o.grey?'#cfc2b8':'#f2cdb4');g.addColorStop(1,o.grey?'#b5a89e':'#e7b293');X.fillStyle=g;X.fillRect(-3000,-3000,8000,4500);
 X.fillStyle=o.grey?'#9fae9f':'#7fae93';X.fillRect(-3000,1080,8000,420);X.strokeStyle='rgba(255,255,255,.35)';X.lineWidth=4;for(let x=-1000;x<2200;x+=90){X.beginPath();X.moveTo(x,1080);X.lineTo(x,1500);X.stroke()}
 // window
 X.save();rr(-120,260,300,520,18,'#fff',10);X.beginPath();X.roundRect(-110,270,280,500,12);X.clip();const sk=X.createLinearGradient(0,270,0,770);sk.addColorStop(0,'#9cc6e4');sk.addColorStop(1,'#dcebf3');X.fillStyle=sk;X.fillRect(-110,270,280,500);
 for(let k=0;k<3;k++){rr(-100+k*95,560-k*40,80,260,6,['#c9876a','#9a7fb0','#d9b46a'][k],0);for(let w=0;w<3;w++)rr(-88+k*95,590-k*40+w*60,22,30,3,'rgba(255,240,180,.8)',0)}
 const wx=((t*70)%460)-120;sm(wx,800,.22,{t,walk:t,eyes:'open',mouth:'smile',jumper:'#3a6aa8',noshadow:1});
 if(o.snow!==0)for(let k=0;k<22;k++){const q=(t*.18+rnd(k))%1;circ(-110+rnd(k+3)*280+Math.sin(t+k)*10,270+q*500,4,'#fff',0)}X.restore();line([[30,260],[30,780]],8,'#fff');
 // poster
 X.save();X.translate(1180,470);X.rotate(.03);rr(-90,-120,180,240,8,'#fff8ee',7);circ(0,-30,52,'#151515',0);X.fillStyle='#e2508a';X.beginPath();X.ellipse(0,-58,62,38,0,Math.PI,0);X.fill();txt('STYLE',0,80,30,'#e2508a',0,'900 ');X.restore();
 // shelf + bottles
 rr(470,700,300,16,6,'#8a5a3c',5);for(let k=0;k<7;k++){const bx=490+k*40,c=['#e2508a','#5ab0d8','#ffd23f','#7fc49a','#c4b2ff','#ff8a3d','#fff'][k];rr(bx,640-(k%3)*14,28,60+(k%3)*14,8,c,4)}
 // hanging plants
 for(const px of [420,1000]){line([[px,-60],[px,330]],4,'#6b4a30');rr(px-40,330,80,60,14,'#e2853a',5);for(let k=0;k<5;k++){X.save();X.translate(px-30+k*15,390);X.rotate(Math.sin(t*1.3+k)*.12);X.fillStyle='#4a9a5a';X.beginPath();X.ellipse(0,40+k%2*30,12,40+k%2*30,0,0,7);X.fill();X.restore()}}
 // clock
 if(o.clock){const[h,m]=o.clock;circ(780,380,62,'#fff',7);for(let k=0;k<12;k++){const a=k/12*Math.PI*2;line([[780+Math.sin(a)*48,380-Math.cos(a)*48],[780+Math.sin(a)*54,380-Math.cos(a)*54]],4,'#151515')}const ha=(h%12+m/60)/12*Math.PI*2,ma=m/60*Math.PI*2;line([[780,380],[780+Math.sin(ha)*30,380-Math.cos(ha)*30]],8,'#151515');line([[780,380],[780+Math.sin(ma)*44,380-Math.cos(ma)*44]],5,'#151515')}
 // mirror stations
 for(const mx of [380,820]){rr(mx-150,760,300,300,150,'#f7e8d8',9);X.save();X.globalAlpha=.55;const mg=X.createLinearGradient(mx-130,780,mx+130,1040);mg.addColorStop(0,'#dfeef5');mg.addColorStop(1,'#a8c4d2');X.fillStyle=mg;X.beginPath();X.roundRect(mx-130,780,260,260,130);X.fill();X.restore();
  X.strokeStyle='rgba(255,255,255,.7)';X.lineWidth=8;X.beginPath();X.moveTo(mx-70,830);X.lineTo(mx-100,880);X.stroke();
  for(let k=0;k<9;k++){const a=Math.PI*(1+k/8);const bx=mx+Math.cos(a)*170,by=910+Math.sin(a)*170;circ(bx,by,11,o.grey?'#e8e2da':'#fff3b0',3);if(!o.grey)glow(bx,by,34,'255,230,140',.35)}
  rr(mx-170,1070,340,26,8,'#8a5a3c',5)}
 // hood dryer
 if(o.dryer!==0){const dx=1180;line([[dx,1500],[dx,1150]],10,'#9aa7b4');X.save();X.translate(dx-40,1100);X.rotate(-.35);ell(0,0,95,70,'#c4b2ff',7);X.restore()}
 // floor
 for(let i=-10;i<30;i++)for(let j=0;j<6;j++){X.fillStyle=(i+j)%2?(o.grey?'#d9d4ce':'#f6efe6'):(o.grey?'#8b8580':'#3a3540');X.beginPath();const y0=1500+j*j*22+j*40,y1=1500+(j+1)*(j+1)*22+(j+1)*40,k0=1+j*.28,k1=1+(j+1)*.28;X.moveTo(540+(i*90-540)*k0,y0);X.lineTo(540+((i+1)*90-540)*k0,y0);X.lineTo(540+((i+1)*90-540)*k1,y1);X.lineTo(540+(i*90-540)*k1,y1);X.fill()}
 X.fillStyle='rgba(0,0,0,.1)';X.fillRect(-3000,1500,8000,16)}
// salonChair3(x,y,s,{col}) styling chair (y = floor), seat top at y-330*s
function salonChair3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);ell(0,-10,120,22,'#2b2b33',6);rr(-14,-180,28,170,8,'#9aa7b4',5);rr(-120,-250,240,80,26,o.col||'#e2508a',7);rr(-110,-470,220,240,40,o.col||'#e2508a',7);rr(-130,-300,40,24,10,'#2b2b33',5);rr(90,-300,40,24,10,'#2b2b33',5);X.restore()}
// scissors3(x,y,s,{open:0..1,rot,kitchen}) big scissors (kitchen = chunky orange handles)
function scissors3(x,y,s=1,o={}){const op=(o.open||0)*.45;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);for(const sd of[-1,1]){X.save();X.rotate(sd*op);X.fillStyle='#d4dbe2';X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.moveTo(0,0);X.lineTo(150,-8*sd);X.lineTo(150,4*sd);X.lineTo(0,14*sd);X.closePath();X.fill();X.stroke();ell(-50,22*sd,o.kitchen?36:28,o.kitchen?24:18,o.kitchen?'#ff7a1a':'#e2508a',6);X.restore()}circ(0,0,8,'#151515',0);X.restore()}
// hairBits3(x,y,p,col) locks of hair snipped and falling (p 0..1)
function hairBits3(x,y,p,col='#1e1410'){if(p<=0)return;X.save();for(let k=0;k<7;k++){const q=C(p*1.2-k*.04);X.save();X.translate(x-40+k*14+Math.sin(q*6+k)*30,y+q*q*520);X.rotate(q*4+k);X.strokeStyle=col;X.lineWidth=7;X.lineCap='round';X.beginPath();X.moveTo(-18,0);X.quadraticCurveTo(0,-14,18,0);X.stroke();X.restore()}X.restore()}
// apptCard3(x,y,s,{day,time,rot}) small appointment card from the salon
function apptCard3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);rr(-130,-80,260,160,14,'#fff8ee',6);rr(-130,-80,260,44,14,'#e2508a',0);txt('✂️ SALON',0,-58,26,'#fff',0,'900 ');txt(o.day||'THU',0,-6,40,'#151515',0,'900 ');txt(o.time||'10:00',0,46,44,'#e2508a',0,'900 ');X.restore()}
// partyBack3(t,{grey}) Christmas-party photo wall: dark navy, string lights, tinsel garland, tree, flash pops
function partyBack3(t,o={}){const g=X.createLinearGradient(0,-300,0,1600);g.addColorStop(0,o.grey?'#3a3f4a':'#2b2a5e');g.addColorStop(1,o.grey?'#22252c':'#171637');X.fillStyle=g;X.fillRect(-3000,-3000,8000,6000);
 if(!o.grey)bokeh?.(t);for(let r=0;r<3;r++)fairyLights3(-200,320+r*170,1300,320+r*170,60,t,16);
 X.save();X.translate(1080,1500);X.fillStyle=o.grey?'#4a5a4e':'#2f7a4a';for(let k=0;k<4;k++){X.beginPath();X.moveTo(0,-620+k*130);X.lineTo(-170+k*-25,-380+k*130);X.lineTo(170+k*25,-380+k*130);X.fill()}txt('⭐',0,-640,70,'#fff',0,'400 ');X.restore();
 X.fillStyle=o.grey?'#3a3a40':'#5a3a2a';X.fillRect(-3000,1500,8000,800)}

// ---------- 2026-11-30 owner: "explain it like they're 5": steps3() = the 1-2-3 of Memopai on screen in every reel ----------
// steps3(step 1..3, p 0..1 fade, {labels:[...], y}) screen-space strip at the top (use INSTEAD of label3 in that shot):
// three numbered dots (done = green ✓, current = big yellow) + the current step's words. Default labels = the product in 3 steps.
function steps3(step,p=1,o={}){if(p<=0)return;const L=o.labels||['You text Memopai 💬','It pings on time ⏰','Done ✅'];const y=Math.max(o.y||330,320);
 X.save();X.setTransform(1,0,0,1,0,0);const k=eo(C(p));X.globalAlpha=C(p*2);X.translate(540,y+lerp(-40,0,k));
 rr(-330,-6,660,190,40,'rgba(255,255,255,.96)',0);X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.roundRect(-330,-6,660,190,40);X.stroke();
 for(let i=0;i<3;i++){const x=-150+i*150,cur=i+1===step,done=i+1<step;if(i<2){X.strokeStyle=done?'#25d366':'#cfcfd8';X.lineWidth=8;X.beginPath();X.moveTo(x+34,46);X.lineTo(x+116,46);X.stroke()}
  const R=cur?36+Math.sin(C(p*3)*Math.PI)*6:28;circ(x,46,R,done?'#25d366':cur?'#ffd23f':'#ececf2',0);X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.arc(x,46,R,0,7);X.stroke();
  txt(done?'✓':String(i+1),x,46+R*.36,R*1.0,done?'#fff':'#151515',0,'900 ')}
 const s=L[step-1]||'';let fs=54;X.font=`900 ${fs}px 'Inter Display',Inter,'Noto Color Emoji'`;while(X.measureText(s).width>600&&fs>34){fs-=2;X.font=`900 ${fs}px 'Inter Display',Inter,'Noto Color Emoji'`}
 txt(s,0,150,fs,'#151515',0,'900 ');X.restore()}
// ---- classroom / parents' evening kit (2026-11-30 19:00 LIFE, example pipeline/examples/petra_look3/) ----
// classroom3(t,{clock:[h,m],dusk,warm,board,bunting}) primary-school classroom at parents' evening: dusk window with a swaying tree + street lamp,
// chalkboard ('PARENTS' EVENING 🍎' by default), kids' crayon drawings, ABC bunting, coat pegs with school bags, bookshelf, wall clock, floor at y≈1250
function classroom3(t,o={}){const hz=1250,dk=o.dusk?1:0;
 proom(t,{win:null,frame:null,plant:0,lamp:0,wall:o.warm?'#fde6b8':'#e7e0c4',wall2:o.warm?'#f6cf96':'#cfc6a6',floor:'#b98a5c',floor2:'#8a6440',hz});
 // window (left) with dusk sky, tree, lamp post
 const wx=40;rr(wx-150,300,300,560,14,'#fffaf2',7);X.save();X.beginPath();X.rect(wx-135,315,270,530);X.clip();
 const sg=X.createLinearGradient(0,315,0,845);if(dk){sg.addColorStop(0,'#24285e');sg.addColorStop(.6,'#8a4a8a');sg.addColorStop(1,'#ff9a6a')}else{sg.addColorStop(0,'#8fd0ff');sg.addColorStop(1,'#e4f5ff')}X.fillStyle=sg;X.fillRect(wx-140,310,280,540);
 if(dk)for(let k=0;k<12;k++){X.globalAlpha=.4+.4*Math.sin(t*2+k);circ(wx-120+(k*53)%250,330+(k*37)%180,2.5,'#fff',0)}X.globalAlpha=1;
 X.fillStyle=dk?'#3a2f4e':'#7fb06a';X.fillRect(wx-140,760,280,90);
 X.save();X.translate(wx+60,840);X.rotate(Math.sin(t*1.3)*.04);X.fillStyle='#5a3a2a';X.fillRect(-10,-220,20,220);X.fillStyle=dk?'#3e5a4a':'#5aa05a';circ(0,-250,90,X.fillStyle,0);circ(-60,-200,60,X.fillStyle,0);circ(60,-200,60,X.fillStyle,0);X.restore();
 line([[wx-80,850],[wx-80,560]],8,'#2a2a34');if(dk){circ(wx-80,550,14,'#ffe8a0',0);glow(wx-80,560,120,'255,220,140',.7)}
 X.restore();line([[wx,315],[wx,845]],10,'#fffaf2');line([[wx-135,580],[wx+135,580]],10,'#fffaf2');
 // chalkboard
 rr(250,340,560,330,16,'#8a5a32',8);rr(268,358,524,294,8,'#2f5a46',0);X.save();X.globalAlpha=.08;X.fillStyle='#fff';for(let k=0;k<5;k++)X.fillRect(290+k*95,380+((k*37)%60),80,10);X.restore();
 const bl=o.board||["PARENTS' EVENING","Thu 6 pm 🍎"];txt(bl[0],530,450,46,'#f4f4ea',0,"700 ");if(bl[1])txt(bl[1],530,540,52,'#ffd23f',0,"700 ");
 rr(300,654,460,18,6,'#a8784a',4);rr(330,640,40,14,4,'#fff',0);rr(390,642,30,12,4,'#ffd23f',0);
 // ABC bunting
 const L='ABCDEFG';for(let k=0;k<7;k++){const bx=260+k*84,by=290+Math.sin(k*.9)*8+Math.sin(t*2+k)*3;X.fillStyle=['#ff6b6b','#ffd23f','#4dabf7','#69db7c','#da77f2','#ff922b','#38d9a9'][k];X.beginPath();X.moveTo(bx-34,by);X.lineTo(bx+34,by);X.lineTo(bx,by+62);X.closePath();X.fill();X.strokeStyle='#151515';X.lineWidth=3;X.stroke();txt(L[k],bx,by+22,28,'#151515',0,'900 ')}
 line([[220,288],[860,292]],3,'#6a5040');
 // kids' drawings (right)
 const dr=[[880,420,-.06,'#ff8fab'],[1010,470,.05,'#8fd3ff'],[880,610,.04,'#b2f2bb']];for(const[d0,d1,d2,dc]of dr){X.save();X.translate(d0,d1);X.rotate(d2+Math.sin(t*1.5+d0)*.01);rr(-60,-70,120,140,4,'#fffef6',4);circ(-25,-35,14,'#ffd23f',0);rr(-30,0,60,40,4,dc,3);X.fillStyle='#e8584a';X.beginPath();X.moveTo(-36,2);X.lineTo(0,-28);X.lineTo(36,2);X.fill();line([[-50,55],[50,55]],6,'#69db7c');circ(0,-60,7,'#e8584a',0);X.restore()}
 // wall clock
 const ck=o.clock||[18,0];wclock(1000,780,.55,ck[0],ck[1]);
 // coat pegs + school bags (right wall, low)
 line([[860,960],[1180,960]],10,'#9a6a3a');for(let k=0;k<4;k++){const px=890+k*80;circ(px,962,8,'#555',0);X.save();X.translate(px,1000+Math.sin(t*1.2+k)*2);rr(-28,0,56,70,14,['#e8584a','#4dabf7','#ffd23f','#69db7c'][k],4);rr(-16,14,32,22,6,'rgba(255,255,255,.4)',0);X.restore()}
 // bookshelf (left low)
 rr(-180,980,340,270,8,'#a8784a',7);for(let r=0;r<2;r++){line([[-170,1090+r*90],[150,1090+r*90]],8,'#7a5432');for(let k=0;k<8;k++){rr(-160+k*38,1020+r*90,30,68,4,['#e8584a','#4dabf7','#ffd23f','#69db7c','#da77f2','#ff922b'][(k+r*3)%6],3)}}
 if(o.bunting){for(let k=0;k<10;k++){const bx=120+k*90,by=250+Math.sin(k)*10;X.fillStyle=['#ff6b9a','#ffd23f','#7cf0a0'][k%3];X.beginPath();X.moveTo(bx-30,by);X.lineTo(bx+30,by);X.lineTo(bx,by+44);X.fill()}}
 if(!o.warm){X.save();X.globalCompositeOperation='multiply';X.fillStyle='rgba(150,150,190,.22)';X.fillRect(-3000,-3000,8000,8000);X.restore()}else glow(540,500,700,'255,225,170',.25)}
// kidTable3(x,y,s,{t,plate:0..1 biscuits left,crumbs,tea}) low kid-size table (top at y) with a plate of biscuits + a mug of tea
function kidTable3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);gshadow(0,190,330,.25);
 line([[-230,10],[-230,190]],16,'#7a5432');line([[230,10],[230,190]],16,'#7a5432');rr(-280,-20,560,40,12,'#f2c24a',6);
 const n=Math.round(6*(o.plate==null?1:o.plate));ell(-70,-30,110,26,'#ffffff',5);for(let k=0;k<n;k++){circ(-130+(k%3)*58,-44-Math.floor(k/3)*14,24,'#c98a4a',4);circ(-130+(k%3)*58,-44-Math.floor(k/3)*14,8,'#7a4a2a',0)}
 if(o.crumbs)for(let k=0;k<7;k++)circ(-120+k*30,-30+(k%2)*6,4,'#c98a4a',0);
 if(o.tea!==0){rr(110,-90,80,74,12,'#4dabf7',5);X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.arc(195,-55,18,-1.4,1.4);X.stroke();const t=o.t||0;X.save();X.globalAlpha=.45;for(let k=0;k<2;k++){X.strokeStyle='#fff';X.lineWidth=5;X.beginPath();X.moveTo(140+k*22,-100);X.bezierCurveTo(130+k*22+Math.sin(t*3)*8,-130,155+k*22,-150,140+k*22,-180);X.stroke()}X.restore()}
 X.restore()}
// tinyChair3(x,y,s,{col,name,web,squash}) a tiny primary-school chair (seat at y), optional name card + cobweb between the legs
function tinyChair3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);gshadow(0,150,110,.22);const c=o.col||'#4dabf7';
 line([[-60,0],[-60,150]],12,'#555');line([[60,0],[60,150]],12,'#555');line([[-60,0],[-60,-140]],12,'#555');line([[60,0],[60,-140]],12,'#555');
 rr(-78,-150,156,70,16,c,6);rr(-82,-14,164,30,10,c,6);
 if(o.name){rr(-60,-128,120,40,8,'#fff',4);txt(o.name,0,-108,26,'#151515',0,'900 ')}
 if(o.web){X.save();X.globalAlpha=.7*o.web;X.strokeStyle='#eee';X.lineWidth=2;for(let k=0;k<6;k++){X.beginPath();X.moveTo(-60,20+k*20);X.quadraticCurveTo(0,50+k*18,60,20+k*20);X.stroke()}for(let k=0;k<4;k++){X.beginPath();X.moveTo(-60+k*40,20);X.lineTo(-60+k*40,130);X.stroke()}circ(10,60,6,'#151515',0);X.restore()}
 X.restore()}
// reportCard3(p,{rows:[[label,grade,col]],title,y}) screen-space school report card that drops in; the last row's grade gets a big circled stamp
function reportCard3(p,o={}){if(p<=0)return;X.save();X.setTransform(1,0,0,1,0,0);const k=eo(C(p)),y=o.y||470;X.translate(540,y+lerp(-80,0,k));X.rotate(lerp(-.15,-.03,k));X.globalAlpha=C(p*2);
 rr(-300,-120,600,(o.rows||[]).length*92+160,18,'#fffdf4',7);rr(-300,-120,600,74,18,'#2f5a46',0);txt(o.title||'PARENT REPORT 📋',0,-82,38,'#fff',0,'900 ');
 (o.rows||[]).forEach((r,i)=>{const yy=-10+i*92;txt(r[0],-260,yy,40,'#151515',0,'800 ','left');const last=i==o.rows.length-1;const sp=last?C((p-.4)/.4):1;
  if(sp>0){X.save();X.translate(200,yy);X.scale(lerp(2,1,eo(sp)),lerp(2,1,eo(sp)));X.globalAlpha=sp;txt(r[1],0,4,last?70:48,r[2]||'#151515',0,'900 ');if(last){X.strokeStyle=r[2]||'#e8584a';X.lineWidth=7;X.beginPath();X.ellipse(0,0,74,52,-.1,0,7);X.stroke()}X.restore()}
  if(!last)line([[-260,yy+46],[260,yy+46]],2,'rgba(0,0,0,.15)')});
 X.restore()}

// ---------- craft ladder 2026-11-30 20:00 STORY 2 (grandma_station): train-station kit ----------
// suitcase3(x,y,s,{col,tilt,snow,handle,stk}) big wheeled suitcase, (x,y) = wheels on the ground; tilt in rad (+ leans right), handle = extended pull handle (0..1), snow = snow cap on top, stk = travel stickers
function suitcase3(x,y,s=1,o={}){const col=o.col||'#d94a6a',c2=o.col2||'#a8324e';X.save();X.translate(x,y);X.scale(s,s);X.rotate(o.tilt||0);
 X.save();X.globalAlpha=.2;X.fillStyle='#000';X.beginPath();X.ellipse(0,8,150,18,0,0,7);X.fill();X.restore();
 const h=o.handle==null?1:o.handle;if(h>0){line([[-50,-380],[-50,-380-200*h]],12,'#555');line([[50,-380],[50,-380-200*h]],12,'#555');rr(-70,-400-200*h,140,34,14,'#2a2a2a',5)}
 rr(-130,-390,260,370,30,col,7);for(const k of[-60,0,60])line([[k,-372],[k,-38]],6,c2);rr(-130,-230,260,26,6,c2,0);
 X.save();X.globalAlpha=.25;X.fillStyle='#fff';X.beginPath();X.ellipse(-80,-300,22,60,0,0,7);X.fill();X.restore();
 if(o.stk){circ(70,-300,34,'#ffd23f',4);txt('✈',70,-290,34,'#151515',0,'900 ');rr(-100,-150,96,56,10,'#4dabf7',4);txt('ROMA',-52,-114,24,'#fff',0,'900 ')}
 for(const wx of[-90,90]){circ(wx,-8,20,'#2a2a2a',4)}
 if(o.snow){X.fillStyle='#fff';X.beginPath();X.moveTo(-134,-388);for(let k=0;k<=8;k++)X.lineTo(-134+k*33.5,-400-o.snow*(16+((k*7)%3)*8));X.lineTo(134,-388);X.closePath();X.fill();X.strokeStyle='rgba(120,140,180,.6)';X.lineWidth=3;X.stroke()}
 X.restore()}
// pigeon3(x,y,s,{t,walk,flip,peck,look}) grey city pigeon (feet at y), walk = waddle phase, peck = head down 0..1
function pigeon3(x,y,s=1,o={}){const t=o.t||0,w=o.walk!=null?Math.sin(o.walk*12):0,pk=o.peck||0;X.save();X.translate(x,y-Math.abs(w)*6);X.scale(s*(o.flip?-1:1),s);
 X.save();X.globalAlpha=.2;X.fillStyle='#000';X.beginPath();X.ellipse(0,8+Math.abs(w)*6,60,10,0,0,7);X.fill();X.restore();
 line([[-10,-30],[-14+w*8,0]],5,'#e2766a');line([[12,-30],[14-w*8,0]],5,'#e2766a');
 X.fillStyle='#8a8fa4';X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.ellipse(0,-60,62,40,-.15,0,7);X.fill();X.stroke();
 X.fillStyle='#6a6f86';X.beginPath();X.moveTo(-50,-70);X.lineTo(-100,-48);X.lineTo(-48,-44);X.fill();X.stroke();
 X.fillStyle='#9aa0b6';X.beginPath();X.ellipse(-6,-66,36,22,-.2,0,7);X.fill();line([[-30,-62],[20,-60]],3,'#5a5f76');line([[-26,-52],[16,-50]],3,'#5a5f76');
 const hx=46+pk*20,hy=-100+pk*70;X.fillStyle='#7a7f96';X.beginPath();X.ellipse(36+pk*10,-84+pk*40,22,26,.3,0,7);X.fill();
 X.save();X.globalAlpha=.8;X.fillStyle='#5fbf9a';X.beginPath();X.ellipse(36+pk*10,-80+pk*40,18,12,.3,0,7);X.fill();X.restore();
 circ(hx,hy,22,'#8a8fa4',5);circ(hx+6,hy-4,6,'#ff8a3a',0);circ(hx+7,hy-4,3,'#151515',0);
 X.fillStyle='#e6b04a';X.beginPath();X.moveTo(hx+18,hy);X.lineTo(hx+36,hy+6);X.lineTo(hx+18,hy+10);X.fill();X.restore()}
// train3(x,y,s,{t,n,col,lit}) side view of a modern commuter train (x = nose of the first car, cars extend to the LEFT), y = rail level
function train3(x,y,s=1,o={}){const n=o.n||3,col=o.col||'#2f6fb8',W=900;X.save();X.translate(x,y);X.scale(s,s);
 for(let c=0;c<n;c++){const x0=-W*(c+1)-c*20;
  rr(x0,-520,W,470,40,'#e9edf3',7);rr(x0,-200,W,60,0,col,0);rr(x0,-140,W,40,0,'#ffd23f',0);
  for(let k=0;k<5;k++){const wx=x0+60+k*170;rr(wx,-430,120,150,16,o.lit?'#ffe6a8':'#3a4a66',5);if(o.lit){glow(wx+60,-355,90,'255,220,150',.35)}
   if(o.lit&&((k+c)%2)){circ(wx+60,-330,26,'#3a2a2a',0);rr(wx+34,-308,52,30,10,['#e8584a','#4dabf7','#69db7c'][(k+c)%3],0)}}
  rr(x0+W/2-60,-450,120,330,10,'#c9d0db',5);line([[x0+W/2,-450],[x0+W/2,-120]],4,'#7a8496');
  for(const wx of[x0+150,x0+W-150])for(const d of[-50,50]){circ(wx+d,-20,40,'#2a2a34',5);circ(wx+d,-20,14,'#7a7a8a',0)}}
 // nose
 X.fillStyle='#e9edf3';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(0,-520);X.quadraticCurveTo(140,-500,170,-220);X.lineTo(170,-50);X.lineTo(0,-50);X.closePath();X.fill();X.stroke();
 X.fillStyle='#3a4a66';X.beginPath();X.moveTo(10,-480);X.quadraticCurveTo(110,-460,135,-300);X.lineTo(10,-300);X.closePath();X.fill();X.stroke();
 rr(0,-200,165,60,0,col,0);circ(140,-110,20,'#fff7c0',4);glow(140,-110,90,'255,250,200',.5);X.restore()}
// station3(t,{clock:[h,m],dusk,train:{x,lit,n},snow,board,people}) night train platform: snowy sky + town lights beyond, canopy with hanging lamps, tracks, yellow edge line,
//   back wall with a departures board, posters, vending machine, bench, big hanging clock (screen-centre x≈540, platform floor y≈1500, rails y≈1300)
function station3(t,o={}){const hz=1300;
 psky(o.dusk?'#3b3f78':'#1c2148',o.dusk?'#7b5f9e':'#3b3f78',o.dusk?'#f0a27a':'#6a5a8e',hz);
 for(let k=0;k<24;k++){X.save();X.globalAlpha=.4+.4*Math.sin(t*2+k);circ(-500+rnd(k)*2100,-100+rnd(k+4)*500,3,'#fff',0);X.restore()}
 // far town: roofs + lit windows (cheap, no blur)
 for(let k=-4;k<10;k++){const bx=k*210-300,bh=180+rnd(k+40)*220;X.fillStyle='#2c2d55';X.fillRect(bx,hz-120-bh,190,bh+120);for(let q=0;q<6;q++){if(rnd(k*7+q)>.45)rr(bx+20+(q%3)*55,hz-90-bh+Math.floor(q/3)*70,34,40,4,'#ffd98a',0)}}
 // church spire
 X.fillStyle='#2c2d55';X.beginPath();X.moveTo(860,hz-520);X.lineTo(900,hz-760);X.lineTo(940,hz-520);X.fill();X.fillRect(850,hz-520,100,400);
 // tracks
 X.fillStyle='#3a3540';X.fillRect(-3000,hz-40,8000,120);for(let k=-30;k<60;k++)rr(k*70-((o.trs||0)%70),hz+10,40,20,3,'#5a4636',0);line([[-3000,hz+4],[5000,hz+4]],8,'#a8a8b8');line([[-3000,hz+44],[5000,hz+44]],8,'#a8a8b8');
 if(o.train)train3(o.train.x,hz+40,o.train.s||.9,{t,n:o.train.n||3,lit:o.train.lit!==0});
 // platform
 const pg=X.createLinearGradient(0,hz+80,0,2400);pg.addColorStop(0,'#8a8494');pg.addColorStop(1,'#5a5464');X.fillStyle=pg;X.fillRect(-3000,hz+80,8000,3000);
 rr(-3000,hz+80,8000,34,0,'#ffd23f',0);for(let k=-40;k<80;k++)rr(k*60,hz+90,30,14,0,'#151515',0);
 for(let k=0;k<14;k++)line([[-600+k*200,hz+130],[-1400+k*340,2400]],3,'rgba(255,255,255,.08)');
 if(o.snow!==0)X.save(),X.globalAlpha=.9,X.fillStyle='#eef2fa',X.fillRect(-3000,hz+114,8000,10),X.restore();
 // canopy + posts + lamps
 X.fillStyle='#24263a';X.beginPath();X.moveTo(-3000,-200);X.lineTo(5000,-200);X.lineTo(5000,60);X.lineTo(-3000,60);X.fill();rr(-3000,40,8000,30,0,'#c0392b',0);
 for(let k=-3;k<8;k++){const px=k*520-160;rr(px-14,60,28,hz+100,6,'#3a3d55',0);}
 for(let k=-3;k<8;k++){const lx=k*520+100;line([[lx,60],[lx,170]],5,'#1a1a24');rr(lx-50,170,100,40,14,'#2a2a34',0);glow(lx,220,260,'255,226,160',.4);X.save();X.globalAlpha=.08;X.fillStyle='#ffe6b0';X.beginPath();X.moveTo(lx-40,210);X.lineTo(lx-260,hz+300);X.lineTo(lx+260,hz+300);X.lineTo(lx+40,210);X.fill();X.restore()}
 // hanging clock
 const cl=o.clock||[18,0],ccx=o.clockX==null?540:o.clockX,ccy=330;line([[ccx,60],[ccx,250]],6,'#1a1a24');circ(ccx,ccy,88,'#fdfbf4',8);for(let k=0;k<12;k++){const a=k/12*6.283;line([[ccx+Math.sin(a)*70,ccy-Math.cos(a)*70],[ccx+Math.sin(a)*80,ccy-Math.cos(a)*80]],5,'#151515')}
 const mA=cl[1]/60*6.283,hA=((cl[0]%12)+cl[1]/60)/12*6.283;line([[ccx,ccy],[ccx+Math.sin(hA)*44,ccy-Math.cos(hA)*44]],10,'#151515');line([[ccx,ccy],[ccx+Math.sin(mA)*66,ccy-Math.cos(mA)*66]],6,'#151515');circ(ccx,ccy,8,'#e8584a',0);
 // departures board + snow on the canopy edge
 if(o.board!==0){const bx=o.boardX==null?-60:o.boardX;rr(bx-170,420,340,150,12,'#141826',6);txt('PLATFORM 2',bx,460,26,'#ffd23f',0,'900 ');txt(o.board||'18:00  ON TIME',bx,515,34,'#ffb84a',0,'800 ');}
 if(o.snow!==0)psnow(t,.8,60);
 if(o.people){const px=((t*70)%2600)-800;sm(px,hz+260,.42,{t,walk:t,col:'#c99a76',jumper:'#4a6a9a',hair:'mop',hairc:'#2a1d16',noshadow:1})}}

// ===== craft ladder 2026-11-30 22:00 (bus_kinetic): BUS-INTERIOR kit =====
// busInside3(t,{speed,sun,night,pax,display})  one-point-perspective city bus looking down the aisle to the rear window
//   (vanishing box x 390..690, y 700..1000). Side windows scroll a morning street (houses, trees, lamp posts) in perspective,
//   yellow grab poles, swaying hand straps, ceiling light strips, LED destination board, back-row passengers (pax:0 = none).
//   Characters: a seated passenger at x 300..460 with feet ~y 1820, s .8, then busSeatFront3(x,y,s) drawn OVER the lower body.
// busSeatFront3(x,y,s,col)  the seat-back in front of the camera (hides a seated character's legs)
// ticketReader3(x,y,s,{state:'red'|'green'|'idle',p,t})  handheld inspector's card reader (screen ✗ EXPIRED / ✓ VALID + LED flash rings)
// busPass3(x,y,s,{month,exp,valid,rot,name})  monthly bus pass card (photo, month, red EXPIRED stamp or green ✓)
// INSPECTOR = sm(...,{cap:'#1f2f4f',jumper:'#24365a',badge:1,lid:.35,brow:'angry'}) + ticketReader3 in holdR
function busInside3(t,o={}){const B={x0:390,x1:690,y0:700,y1:1000},N={x0:-260,x1:1340,y0:-420,y1:2300};const sp=o.speed??1;
 const dz=z=>1-1/(1+z*.42);const L=(a,b,k)=>a+(b-a)*k;
 const pt=(side,z,f)=>{const d=dz(z);const x=side<0?L(N.x0,B.x0,d):L(N.x1,B.x1,d);const y=L(L(N.y0,B.y0,d),L(N.y1,B.y1,d),f);return[x,y]};
 const quad=(a,b,c,d,fill)=>{X.beginPath();X.moveTo(...a);X.lineTo(...b);X.lineTo(...c);X.lineTo(...d);X.closePath();X.fillStyle=fill;X.fill()};
 // ceiling + floor + walls
 quad([N.x0,N.y0],[N.x1,N.y0],[B.x1,B.y0],[B.x0,B.y0],o.night?'#3a4152':'#e9edf1');
 const fg=X.createLinearGradient(0,B.y1,0,N.y1);fg.addColorStop(0,'#4a5262');fg.addColorStop(1,'#2c323d');quad([B.x0,B.y1],[B.x1,B.y1],[N.x1,N.y1],[N.x0,N.y1],fg);
 X.strokeStyle='rgba(255,210,63,.75)';X.lineWidth=10;for(const s of[-1,1]){X.beginPath();X.moveTo(540+s*40,B.y1);X.lineTo(540+s*360,N.y1);X.stroke()}
 X.strokeStyle='rgba(255,255,255,.06)';X.lineWidth=4;for(let z=0;z<9;z++){const zz=(z+((t*sp*0)%1));const a=pt(-1,zz,1),b=pt(1,zz,1);X.beginPath();X.moveTo(a[0]+60,a[1]);X.lineTo(b[0]-60,b[1]);X.stroke()}
 for(const s of[-1,1])quad(s<0?[N.x0,N.y0]:[N.x1,N.y0],s<0?[B.x0,B.y0]:[B.x1,B.y0],s<0?[B.x0,B.y1]:[B.x1,B.y1],s<0?[N.x0,N.y1]:[N.x1,N.y1],s<0?(o.night?'#5d6a7a':'#d8dee4'):(o.night?'#55606f':'#cfd6dd'));
 // side windows with the street scrolling past (towards the back = towards the vanishing point)
 const fw0=.2,fw1=.5;
 for(const s of[-1,1]){X.save();X.beginPath();const a=pt(s,0,fw0),b=pt(s,9,fw0),c=pt(s,9,fw1),d=pt(s,0,fw1);X.moveTo(...a);X.lineTo(...b);X.lineTo(...c);X.lineTo(...d);X.closePath();X.clip();
  const sg=X.createLinearGradient(0,-200,0,900);sg.addColorStop(0,o.night?'#1d2a4a':(o.sun?'#ffcf8a':'#bfe0f5'));sg.addColorStop(1,o.night?'#3d4a6a':(o.sun?'#ffe9c4':'#eaf6fd'));X.fillStyle=sg;X.fillRect(-400,-600,1900,2000);
  const cols=['#e7a25a','#c9645a','#8fb3c9','#f0d27a','#9ac38a','#d68fb0','#f2efe6'];
  const items=[];for(let k=0;k<14;k++){let z=((k*0.75-(t*sp*1.6))%10.5+10.5)%10.5-.6;items.push([z,k])}
  items.sort((p,q)=>q[0]-p[0]);
  for(const[z,k]of items){const w=.55;const kind=k%3;const p0=pt(s,z,0),p1=pt(s,z+w,0);
   const top=kind==1?.16:.06,bot=fw1+.02;const A=pt(s,z,top),Bq=pt(s,z+w,top),Cq=pt(s,z+w,bot),D=pt(s,z,bot);
   if(kind==1){// tree
    const m=pt(s,z+w/2,.3),r=Math.abs(A[0]-Bq[0])*.6+6;X.fillStyle='#5a8a4e';X.beginPath();X.arc(m[0],m[1],r,0,7);X.fill();X.fillStyle='#6f4a2e';const tb=pt(s,z+w/2,bot);X.fillRect(m[0]-r*.12,m[1],r*.24,tb[1]-m[1]);}
   else{quad(A,Bq,Cq,D,cols[k%cols.length]);X.fillStyle='rgba(255,255,255,.55)';for(const f of[.12,.26]){const wa=pt(s,z+w*.2,top+f),wb=pt(s,z+w*.45,top+f),wc=pt(s,z+w*.45,top+f+.06),wd=pt(s,z+w*.2,top+f+.06);quad(wa,wb,wc,wd,o.night?'rgba(255,214,120,.9)':'rgba(255,255,255,.6)');const wa2=pt(s,z+w*.6,top+f),wb2=pt(s,z+w*.85,top+f),wc2=pt(s,z+w*.85,top+f+.06),wd2=pt(s,z+w*.6,top+f+.06);quad(wa2,wb2,wc2,wd2,o.night?'rgba(255,214,120,.9)':'rgba(255,255,255,.6)')}}}
  X.fillStyle='rgba(255,255,255,.16)';X.fillRect(-400,-600,1900,2000);X.restore();
  // window pillars
  for(let z=0;z<=9;z+=1.5){const a=pt(s,z,fw0-.02),b=pt(s,z,fw1+.02);X.strokeStyle=o.night?'#2b3140':'#9aa4ae';X.lineWidth=Math.max(4,30*(1-dz(z)));X.beginPath();X.moveTo(...a);X.lineTo(...b);X.stroke()}
  for(const f of[fw0,fw1]){X.strokeStyle='#7d8792';X.lineWidth=6;X.beginPath();X.moveTo(...pt(s,0,f));X.lineTo(...pt(s,9,f));X.stroke()}}
 // rear window: the road behind, a following car
 X.save();X.beginPath();X.rect(B.x0+20,B.y0+40,B.x1-B.x0-40,150);X.clip();const rg=X.createLinearGradient(0,B.y0,0,B.y0+190);rg.addColorStop(0,o.night?'#24345a':(o.sun?'#ffc77a':'#cde8f7'));rg.addColorStop(1,o.night?'#3a4a6a':'#f7efe0');X.fillStyle=rg;X.fillRect(B.x0,B.y0,400,200);
 X.fillStyle='#6d7480';X.beginPath();X.moveTo(500,B.y0+190);X.lineTo(580,B.y0+190);X.lineTo(545,B.y0+120);X.lineTo(535,B.y0+120);X.fill();const cy=B.y0+165+Math.sin(t*2)*3;rr(510,cy-22,60,30,10,'#3fa7d6',3);X.restore();
 rr(B.x0+14,B.y0+34,B.x1-B.x0-28,162,14,'rgba(0,0,0,0)',8);
 // back bench + passengers
 rr(B.x0+10,B.y0+200,B.x1-B.x0-20,70,16,'#2f8f8a',5);
 if(o.pax!==0){const bob=k=>Math.sin(t*5+k)*2;sm(470,B.y0+300+bob(1),.16,{t,hair:'bun',hairc:'#8a5a34',jumper:'#e86a5a',lashes:1,look:[0,.2],noshadow:1});sm(615,B.y0+300+bob(2),.16,{t,cap:'#e2353a',jumper:'#4a7bd1',look:[-.3,0],eyes:Math.sin(t*.9)>.85?'closed':null,noshadow:1,headphones:1})}
 rr(B.x0+10,B.y0+240,B.x1-B.x0-20,60,14,'#2a7d78',5);
 // LED destination board above the rear window
 rr(B.x0+40,B.y0-26,B.x1-B.x0-80,46,8,'#151515',4);txt(o.display||'12 · CITY CENTRE',540,B.y0-2,24,'#ffb02e',0,'800 ');
 // seats along both walls (far -> near)
 for(let z=8;z>=0;z-=1.15){for(const s of[-1,1]){const a=pt(s,z,.5),b=pt(s,z+.5,.5);const d=1-dz(z);const sw=Math.abs(b[0]-a[0])+40*d,sh=Math.max(12,330*d);const x=s<0?a[0]+sw*.1:a[0]-sw*1.1;rr(x,a[1]-sh*.15,sw,sh,Math.max(4,40*d),z%2.3<1.15?'#2f8f8a':'#33a39b',Math.max(2,7*d));X.fillStyle='rgba(255,255,255,.12)';for(let k=0;k<3;k++)X.fillRect(x+sw*.15,a[1]-sh*.05+k*sh*.22,sw*.7,sh*.06)}}
 // ceiling light strips + hand rail + swaying straps
 for(const s of[-1,1]){X.strokeStyle=o.night?'rgba(255,240,200,.95)':'rgba(255,255,255,.95)';X.lineWidth=18;X.beginPath();X.moveTo(...pt(s,0,.06).map((v,i)=>i?v:v+s*-260));X.lineTo(...pt(s,9,.06).map((v,i)=>i?v:v+s*-30));X.stroke()}
 for(const s of[-1,1]){const r0=pt(s,0,.13),r1=pt(s,9,.13);const rx=k=>L(r0[0]+s*-330,r1[0]+s*-36,k),ry=k=>L(r0[1],r1[1],k);X.strokeStyle='#b8c0c8';X.lineWidth=10;X.beginPath();X.moveTo(rx(0),ry(0));X.lineTo(rx(1),ry(1));X.stroke();
  for(let z=.4;z<8;z+=1.1){const k=dz(z);const x=rx(k/dz(9)),y=ry(k/dz(9)),sc=1-k;const sw=Math.sin(t*2.4+z)*12*sc;X.strokeStyle='#e9e9e9';X.lineWidth=Math.max(2,10*sc);X.beginPath();X.moveTo(x,y);X.lineTo(x+sw,y+120*sc);X.stroke();X.strokeStyle='#ffd23f';X.lineWidth=Math.max(2,12*sc);X.beginPath();X.ellipse(x+sw,y+150*sc,26*sc,32*sc,0,0,7);X.stroke()}}
 // yellow grab poles
 for(const[s,z]of[[-1,.9],[1,1.6],[-1,3.4],[1,4.6]]){const k=dz(z),x=L(s<0?-40:1120,s<0?470:610,k),y0=L(N.y0,B.y0,k),y1=L(N.y1,B.y1,k),w=Math.max(5,30*(1-k));X.strokeStyle='#151515';X.lineWidth=w+6;X.beginPath();X.moveTo(x,y0);X.lineTo(x,y1);X.stroke();X.strokeStyle='#ffc21a';X.lineWidth=w;X.beginPath();X.moveTo(x,y0);X.lineTo(x,y1);X.stroke();X.strokeStyle='rgba(255,255,255,.5)';X.lineWidth=w*.25;X.beginPath();X.moveTo(x-w*.2,y0);X.lineTo(x-w*.2,y1);X.stroke()}
 // light pass: sun strips sliding across the floor
 if(o.sun&&!o.night){X.save();X.globalAlpha=.13;X.fillStyle='#ffd27a';for(let k=0;k<3;k++){const off=((t*sp*260+k*520)%1560)-300;X.beginPath();X.moveTo(off,1200);X.lineTo(off+180,1200);X.lineTo(off+420,2000);X.lineTo(off+180,2000);X.fill()}X.restore()}
}
function busSeatFront3(x,y,s=1,col='#2f8f8a'){X.save();X.translate(x,y);X.scale(s,s);
 rr(-260,-40,520,420,70,col,9);rr(-230,-10,460,60,30,'rgba(255,255,255,.14)',0);X.fillStyle='rgba(255,255,255,.1)';for(let k=0;k<4;k++)X.fillRect(-200,70+k*70,400,22);
 rr(-280,-70,560,70,35,'#d9dde2',8);rr(150,-120,60,70,16,'#ffc21a',6);X.restore()}
function ticketReader3(x,y,s=1,o={}){const st=o.state||'idle',p=o.p??1,t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);X.rotate(o.rot||0);
 rr(-70,-150,140,280,30,'#2b2f38',8);rr(-56,-130,112,120,14,st=='red'?'#e53935':st=='green'?'#20b25a':'#9fb6c8',5);
 if(st=='red'){txt('✗',0,-82,70,'#fff',0,'900 ');txt('EXPIRED',0,-30,22,'#fff',0,'900 ')}else if(st=='green'){txt('✓',0,-82,70,'#fff',0,'900 ');txt('VALID',0,-30,24,'#fff',0,'900 ')}else txt('TAP',0,-62,30,'#24365a',0,'900 ');
 for(let k=0;k<3;k++)circ(-32+k*32,20,10,'#4a5060',3);rr(-46,50,92,50,12,'#3a404c',4);
 const led=st=='red'?'#ff3b30':st=='green'?'#25d366':'#ffb02e';circ(0,-170,14,led,5);
 if(st!='idle'&&p<1){X.globalAlpha=1-p;X.strokeStyle=led;X.lineWidth=10;for(let k=0;k<2;k++){X.beginPath();X.arc(0,-80,90+p*160+k*50,0,7);X.stroke()}X.globalAlpha=1}
 X.restore()}
function busPass3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);X.rotate(o.rot||0);
 rr(-200,-125,400,250,26,'#ffffff',8);rr(-200,-125,400,70,26,'#2f6fd6',0);X.fillStyle='#2f6fd6';X.fillRect(-200,-80,400,25);
 txt('🚌 MONTHLY PASS',0,-88,30,'#fff',0,'900 ');rr(-175,-40,110,140,14,'#d8e6f5',5);circ(-120,10,26,'#f1c9a5',4);X.fillStyle='#151515';X.beginPath();X.arc(-120,0,28,Math.PI,0);X.fill();
 txt(o.month||'NOV',60,10,64,'#151515',0,'900 ');txt(o.name||'STUDENT',60,70,24,'#5a6170',0,'800 ');
 if(o.exp){X.save();X.translate(40,20);X.rotate(-.22);X.globalAlpha=Math.min(1,o.exp);const k=1+Math.max(0,1-o.exp)*1.2;X.scale(k,k);rr(-150,-46,300,92,14,'rgba(0,0,0,0)',0);X.strokeStyle='#e53935';X.lineWidth=10;X.strokeRect(-150,-44,300,88);txt('EXPIRED',0,4,54,'#e53935',0,'900 ');X.restore()}
 if(o.valid){X.save();X.translate(120,-10);X.globalAlpha=Math.min(1,o.valid);circ(0,0,54,'#25d366',7);txt('✓',0,4,64,'#fff',0,'900 ');X.restore()}
 X.restore()}

// ---- craft ladder 2026-12-01 08:00 (Santa letter): hallway3() morning hallway set, santaLetter3() crayon letter to Santa, postbox3() red pillar postbox ----
// hallway3(t,{frost,mess,coatCol,lamp}) : cosy morning hallway, floor y~1500: frosty window with snowy roofs + falling snow (x 640..920), coat hooks with 3 coats (x 150..470, coatCol = the dad's coat in the middle, its pocket at ~(330,980)), mirror, radiator with steam, stairs + banister at the back right, shoe rack, post on the mat
function hallway3(t,o={}){const hz=1500;proom(t,{hz,win:null,frame:null,plant:null,lamp:0,wall:o.wall||'#f2e1c8',wall2:o.wall2||'#e3c9a6',floor:'#9a6a44',floor2:'#734b2e'});
 // wainscot
 X.fillStyle='#d9c3a3';X.fillRect(-3000,1180,8000,320);for(let k=-10;k<20;k++){rr(k*120,1210,96,260,6,'rgba(255,255,255,.18)',0)}line([[-3000,1180],[5000,1180]],8,'#b59a78');
 // stairs at the back right (behind the window wall)
 X.save();for(let k=0;k<7;k++){rr(960-k*0+k*0,1500-k*110,500,110,0,k%2?'#c79b6d':'#b88a5c',5)}line([[960,1500],[1300,740]],14,'#5a3a22');for(let k=0;k<6;k++)line([[1000+k*55,1440-k*122],[1000+k*55,1290-k*122]],8,'#5a3a22');X.restore();
 // window with a snowy street
 const wx=640,wy=500,ww=300,wh=420;rr(wx-16,wy-16,ww+32,wh+32,10,'#fffaf0',8);
 X.save();X.beginPath();X.rect(wx,wy,ww,wh);X.clip();const g=X.createLinearGradient(0,wy,0,wy+wh);g.addColorStop(0,'#bcd3ea');g.addColorStop(1,'#eef4fb');X.fillStyle=g;X.fillRect(wx,wy,ww,wh);
 for(let k=0;k<4;k++){const hx=wx-30+k*95,hh=140+(k%2)*50;X.fillStyle=['#c98f7a','#a9b6c8','#d6b98f','#9fb39a'][k];X.fillRect(hx,wy+wh-hh,85,hh);X.fillStyle='#fff';X.beginPath();X.moveTo(hx-8,wy+wh-hh);X.lineTo(hx+42,wy+wh-hh-40);X.lineTo(hx+93,wy+wh-hh);X.fill();rr(hx+25,wy+wh-hh+40,30,36,3,k%2?'#ffd98a':'#6e7f96',0)}
 X.fillStyle='#fff';for(let i=0;i<26;i++){const sx=wx+((rnd(i)*ww+t*20*(0.5+rnd(i+9)))%ww),sy=wy+((rnd(i+3)*wh+t*70*(0.6+rnd(i+5)))%wh);circ(sx,sy,3+rnd(i+1)*3,'#fff',0)}
 X.restore();line([[wx+ww/2,wy],[wx+ww/2,wy+wh]],10,'#fffaf0');line([[wx,wy+wh/2],[wx+ww,wy+wh/2]],10,'#fffaf0');
 if(o.frost){X.save();X.globalAlpha=.5;for(const[cx,cy]of[[wx,wy],[wx+ww,wy],[wx,wy+wh],[wx+ww,wy+wh]]){const rg=X.createRadialGradient(cx,cy,0,cx,cy,120);rg.addColorStop(0,'#ffffff');rg.addColorStop(1,'rgba(255,255,255,0)');X.fillStyle=rg;X.fillRect(cx-120,cy-120,240,240)}X.restore()}
 glow(wx+ww/2,wy+wh/2,380,'255,245,220',.3);
 // radiator under the window with a little steam
 rr(wx+10,1220,ww-20,170,10,'#f7f7f2',6);for(let k=0;k<7;k++)line([[wx+40+k*38,1240],[wx+40+k*38,1370]],5,'rgba(0,0,0,.12)');
 X.save();X.globalAlpha=.25;for(let k=0;k<3;k++){const sy=1200-((t*40+k*40)%120);X.strokeStyle='#fff';X.lineWidth=6;X.beginPath();X.moveTo(wx+80+k*70,sy+40);X.quadraticCurveTo(wx+100+k*70+Math.sin(t*3+k)*12,sy+10,wx+80+k*70,sy-20);X.stroke()}X.restore();
 // mirror + hook rail on the left
 rr(470,560,130,200,60,'#c9a66b',7);rr(484,574,102,172,50,'#dbe8f2',0);line([[500,600],[530,680]],8,'rgba(255,255,255,.8)');
 rr(120,700,380,30,8,'#7a5234',6);for(let k=0;k<3;k++)circ(180+k*120,715,10,'#d4b06a',4);
 const cc=[o.coatCol||'#2f5d8a','#c0473a','#4f7f52'];[1,0,2].forEach(k=>{const cx=180+k*120,c=k==1?(o.coatCol||'#2f5d8a'):cc[k==0?1:2],big=k==1;X.save();X.translate(cx,720);X.fillStyle=c;X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.moveTo(-50,0);X.lineTo(50,0);X.quadraticCurveTo(big?95:70,180,big?85:62,big?460:380);X.lineTo(big?-85:-62,big?460:380);X.quadraticCurveTo(big?-95:-70,180,-50,0);X.fill();X.stroke();line([[0,10],[0,big?450:370]],5,'rgba(0,0,0,.25)');if(big){rr(-70,240,62,16,4,'rgba(0,0,0,.25)',0);}X.restore()});
 // shoe rack + boots, post on the mat
 rr(110,1420,380,20,6,'#6d4a2e',5);for(let k=0;k<4;k++){rr(130+k*88,1370,70,50,22,['#3d3d3d','#e57373','#5c6bc0','#8d6e63'][k],5)}
 rr(560,1520,300,60,10,'#7f9a6a',5);txt('WELCOME',710,1550,26,'rgba(255,255,255,.7)',0,'900 ');
 if(o.mess){X.save();X.translate(650,1540);X.rotate(-.2);rr(-40,-26,80,52,4,'#fff',4);X.restore();X.save();X.translate(760,1548);X.rotate(.25);rr(-40,-26,80,52,4,'#f3e3b5',4);X.restore()}
 if(o.lamp!==0){line([[300,0],[300,380]],5,'#333');X.fillStyle='#f6c66b';X.beginPath();X.moveTo(240,460);X.lineTo(360,460);X.lineTo(330,380);X.lineTo(270,380);X.fill();glow(300,470,300,'255,210,140',.28)}}
// santaLetter3(x,y,s,{rot,crumple,open}) : crayon envelope to Santa 260x170*s ('SANTA', 'NORTH POLE', a drawn star + tree, a heart stamp); crumple 0..1 adds creases
function santaLetter3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 X.globalAlpha=.2;ell(6,96,130,12,'#000',0);X.globalAlpha=1;rr(-130,-85,260,170,10,'#fff8ec',7);
 X.beginPath();X.moveTo(-122,-78);X.lineTo(0,8);X.lineTo(122,-78);X.strokeStyle='rgba(0,0,0,.35)';X.lineWidth=4;X.stroke();
 X.save();X.font="700 34px 'Comic Relief', sans-serif";X.fillStyle='#d32f2f';X.textAlign='center';X.textBaseline='middle';X.fillText('SANTA',-6,22);X.font="700 22px 'Comic Relief', sans-serif";X.fillStyle='#2e7d32';X.fillText('NORTH POLE',-6,54);X.restore();
 rr(78,-62,40,46,4,'#e53935',3);txt('❤',98,-38,22,'#fff',0,'900 ');
 txt('⭐',-96,-46,26,'#000',0,'400 ');
 X.fillStyle='#2e7d32';X.beginPath();X.moveTo(-100,70);X.lineTo(-84,34);X.lineTo(-68,70);X.fill();
 if(o.crumple){X.save();X.globalAlpha=.3*o.crumple;X.strokeStyle='#8a7a6a';X.lineWidth=3;for(const l of[[[-130,-20],[-40,-50],[60,-10],[130,-40]],[[-90,85],[-30,30],[40,60],[90,-85]],[[-130,40],[0,70],[130,30]]]){X.beginPath();l.forEach((p,i)=>i?X.lineTo(...p):X.moveTo(...p));X.stroke()}X.restore()}
 X.restore()}
// postbox3(x,feetY,s,{t,slot,glow}) : red pillar postbox (height 640*s) with a cap, a black slot (slot 0..1 = a letter sliding in), a white collection plate ('Last collection 17:30'), a little snow cap
function postbox3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);gshadow(0,6,160,.35);
 rr(-120,-560,240,560,30,'#d6261f',8);X.fillStyle='rgba(0,0,0,.12)';X.fillRect(60,-550,50,540);X.fillStyle='rgba(255,255,255,.18)';X.fillRect(-100,-540,26,520);
 X.fillStyle='#d6261f';X.strokeStyle='#151515';X.lineWidth=8;X.beginPath();X.ellipse(0,-560,150,70,0,Math.PI,0);X.lineTo(150,-540);X.lineTo(-150,-540);X.closePath();X.fill();X.stroke();
 X.fillStyle='#fff';X.beginPath();X.ellipse(0,-600,120,34,0,Math.PI,0);X.fill();
 rr(-150,-560,300,30,10,'#b81e18',6);rr(-90,-440,180,30,12,'#151515',4);
 rr(-70,-360,140,120,10,'#f4f1e8',5);txt('LAST',0,-330,20,'#151515',0,'900 ');txt('COLLECTION',0,-305,18,'#151515',0,'900 ');txt('17:30',0,-268,30,'#d6261f',0,'900 ');
 rr(-130,-40,260,40,8,'#a81c16',6);
 if(o.slot>0&&o.slot<1){const k=o.slot;X.save();X.beginPath();X.rect(-200,-700,400,272);X.clip();santaLetter3(0,-430-170*(1-k)*0.8+40*k,.55,{rot:0});X.restore();}
 X.restore()}

// ---------- craft ladder 2026-12-01 10:00 (elephant_doc): stage3(t,{lit,spot:[x],star,crowd}) school-hall NATIVITY stage: red velvet curtains with swag,
// painted night-sky backdrop with a cardboard star on a string, hay bales, wooden stage edge, footlights, spotlight cone that tracks spot x,
// optional crowd = back-of-head audience row in front (parents' heads, phones up). Floor of the stage at y 1450 (characters feet there).
function stage3(t,o={}){X.save();const g=X.createLinearGradient(0,0,0,1500);g.addColorStop(0,'#1d2350');g.addColorStop(1,'#3a3f7a');X.fillStyle=g;X.fillRect(-1500,-1500,4500,2950);
 // painted stars
 X.fillStyle='rgba(255,255,230,.8)';for(let k=0;k<40;k++){const sx=rnd(k*3)*1400-160,sy=150+rnd(k*7)*900,tw=.5+.5*Math.sin(t*3+k);X.globalAlpha=.4+tw*.6;X.beginPath();X.arc(sx,sy,3+k%3,0,7);X.fill()}X.globalAlpha=1;
 // cardboard hills + stable roof
 X.fillStyle='#2c6b4a';X.beginPath();X.moveTo(-300,1300);X.quadraticCurveTo(200,1050,620,1250);X.quadraticCurveTo(950,1080,1400,1300);X.lineTo(1400,1460);X.lineTo(-300,1460);X.fill();
 X.fillStyle='#8a5a32';X.beginPath();X.moveTo(640,1040);X.lineTo(900,880);X.lineTo(1160,1040);X.closePath();X.fill();X.fillRect(680,1040,440,30);
 // cardboard star on a string
 if(o.star!==0){const sw=Math.sin(t*1.5)*.08;X.save();X.translate(540,140);X.rotate(sw);X.strokeStyle='#ddd';X.lineWidth=3;X.beginPath();X.moveTo(0,0);X.lineTo(0,330);X.stroke();X.translate(0,400);glow(0,0,170,'255,220,120',.5);X.fillStyle='#ffd23f';X.strokeStyle='#c99a1a';X.lineWidth=6;X.beginPath();for(let k=0;k<10;k++){const r=k%2?34:80,a=-Math.PI/2+k*Math.PI/5;X.lineTo(Math.cos(a)*r,Math.sin(a)*r)}X.closePath();X.fill();X.stroke();X.restore()}
 // hay bales
 for(const hx of[180,880]){rr(hx-90,1350,180,100,14,'#e2b84a',6);X.strokeStyle='rgba(150,100,20,.6)';X.lineWidth=3;for(let k=0;k<6;k++){X.beginPath();X.moveTo(hx-80,1365+k*14);X.lineTo(hx+80,1362+k*14);X.stroke()}}
 // stage floor + edge
 X.fillStyle='#9a6a3e';X.fillRect(-1500,1450,4500,140);X.fillStyle='#6b4528';X.fillRect(-1500,1590,4500,500);
 X.strokeStyle='rgba(0,0,0,.18)';X.lineWidth=3;for(let k=-10;k<30;k++){X.beginPath();X.moveTo(k*90,1450);X.lineTo(k*90-30,1590);X.stroke()}
 for(let k=0;k<9;k++){const fx=60+k*125;glow(fx,1592,60,'255,210,120',o.lit?.45:.15);X.fillStyle='#333';X.fillRect(fx-18,1588,36,14)}
 // spotlight
 if(o.lit){const sx=o.spot==null?540:o.spot;X.save();X.globalCompositeOperation='lighter';const sg=X.createLinearGradient(0,-200,0,1500);sg.addColorStop(0,'rgba(255,240,200,.0)');sg.addColorStop(1,'rgba(255,240,200,.28)');X.fillStyle=sg;X.beginPath();X.moveTo(sx-40,-200);X.lineTo(sx+40,-200);X.lineTo(sx+260,1500);X.lineTo(sx-260,1500);X.fill();X.globalAlpha=.35;X.fillStyle='rgba(255,240,200,.5)';X.beginPath();X.ellipse(sx,1490,260,40,0,0,7);X.fill();X.restore()}
 // curtains
 for(const sd of[-1,1]){X.save();X.translate(sd<0?-40:1120,0);X.scale(sd,1);const cg=X.createLinearGradient(0,0,260,0);cg.addColorStop(0,'#7a0f1e');cg.addColorStop(.5,'#c2213a');cg.addColorStop(1,'#8a1426');X.fillStyle=cg;X.beginPath();X.moveTo(-400,-400);X.lineTo(200+Math.sin(t*.8)*6,-400);X.quadraticCurveTo(120,700,260,1450);X.lineTo(-400,1450);X.fill();
  X.strokeStyle='rgba(60,0,10,.35)';X.lineWidth=6;for(let k=0;k<4;k++){X.beginPath();X.moveTo(150-k*55,-400);X.quadraticCurveTo(80-k*55,700,200-k*60,1450);X.stroke()}
  X.fillStyle='#ffd23f';X.beginPath();X.ellipse(140,880,22,40,.3,0,7);X.fill();X.restore()}
 const vg=X.createLinearGradient(0,-400,0,0);X.fillStyle='#8a1426';X.fillRect(-1500,-400,4500,330);X.fillStyle='#c2213a';for(let k=-8;k<20;k++){X.beginPath();X.arc(k*160+80,-70,80,0,Math.PI);X.fill()}
 X.restore()}
// crowdRow3(t,{cheer,phones:[i...],y}) back-of-heads audience row (draw last, in front): 6 heads with varied hair, two phones filming
function crowdRow3(t,o={}){const y=o.y||1900,cols=['#2a1a14','#7a3b1e','#c9a46a','#1d1d1d','#8a8a8a','#5a2a1a'],sk=['#e9b896','#9a6440','#f1c9a0','#6b4430','#d8a27a','#c48a5c'];
 for(let k=0;k<6;k++){const hx=40+k*200+(k%2)*20,hop=o.cheer?Math.abs(Math.sin(t*6+k))*18:0,hy=y-hop;X.fillStyle='#2b2f45';X.beginPath();X.ellipse(hx,hy+170,130,120,0,0,7);X.fill();X.fillStyle=sk[k];X.beginPath();X.arc(hx,hy,78,0,7);X.fill();X.fillStyle=cols[k];X.beginPath();X.arc(hx,hy-8,80,Math.PI*.95,Math.PI*2.05);X.fill();
  if((o.phones||[]).includes(k)){rr(hx+40,hy-220,70,120,12,'#1b1b1f',0);rr(hx+47,hy-212,56,104,8,'#7fd0ff',0);X.strokeStyle='#1d1d1d';X.lineWidth=22;X.lineCap='round';X.beginPath();X.moveTo(hx+60,hy+60);X.lineTo(hx+75,hy-110);X.stroke()}
  if(o.cheer&&k%2==0){X.strokeStyle='#1d1d1d';X.lineWidth=22;X.lineCap='round';X.beginPath();X.moveTo(hx-60,hy+60);X.lineTo(hx-90+Math.sin(t*10+k)*15,hy-120);X.stroke();X.fillStyle='#1d1d1d';X.beginPath();X.arc(hx-90+Math.sin(t*10+k)*15,hy-130,24,0,7);X.fill()}}}

// ---- 2026-12-01 12:00 STORY 'Christmas cards in the drawer' kit ----
// cardStack3(x,y,s,{n,tag,dust,t,rot,string}): string-tied stack of stamped Christmas envelopes (y = bottom centre). tag = paper luggage tag text ('2025'), dust 0..1 = dust puff
function cardStack3(x,y,s=1,o={}){const n=o.n||6,t=o.t||0;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 const cols=['#c0392b','#2f8a4a','#fffef6','#e8584a','#1f6f5a','#f4e1c1'];
 for(let k=0;k<n;k++){const yy=-k*14,dx=Math.sin(k*1.7)*8;rr(-120+dx,yy-70,240,70,6,cols[k%cols.length],4);
  if(k==n-1){line([[-120+dx,yy-70],[dx,yy-30],[120+dx,yy-70]],3,'rgba(0,0,0,.35)');rr(70+dx,yy-62,36,40,3,'#ffd23f',3);txt('🎄',88+dx,yy-34,22,'#000',0,'400 ');
   line([[-90+dx,yy-28],[20+dx,yy-28]],3,'rgba(30,30,60,.55)');line([[-90+dx,yy-14],[0+dx,yy-14]],3,'rgba(30,30,60,.55)')}}
 if(o.string!==0){const top=-(n-1)*14-70;line([[0,6],[0,top-4]],5,'#b5835a');line([[-124,-40],[124,-40]],5,'#b5835a');circ(0,top-10,10,'#b5835a',0);ell(-16,top-18,16,10,'#b5835a',0);ell(16,top-18,16,10,'#b5835a',0)}
 if(o.tag){X.save();X.translate(140,-(n-1)*14-40);X.rotate(.25+Math.sin(t*3)*.08);line([[-30,-10],[0,0]],3,'#8a6a4a');rr(0,-30,110,60,8,'#f6e7c8',4);circ(16,0,6,'#8a6a4a',0);txt(o.tag,62,12,32,'#c0392b',0,'900 ');X.restore()}
 if(o.dust>0){const d=o.dust;X.save();for(let k=0;k<9;k++){const a=k/9*6.28,rr2=40+d*150;X.globalAlpha=(1-d)*.55;circ(Math.cos(a)*rr2,-60+Math.sin(a)*rr2*.6-d*40,18+d*30,'#d8cfc0',0)}X.restore()}
 X.restore()}
// sideboard3(x,y,s,{open,stack,t,dust,tag,empty,top:fn}): wooden sideboard (y = floor), top drawer slides out toward camera by open 0..1; stack = draw the card stack inside
function sideboard3(x,y,s=1,o={}){const op=o.open||0,t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);gshadow(0,0,300,.25);
 rr(-280,-420,560,400,14,'#8a5a36',6);rr(-262,-400,524,20,6,'#a8744a',0);
 for(const sx of[-1,1])rr(sx*140-110,-250,220,210,10,'#7a4c2c',5),circ(sx*140+sx*-80,-150,9,'#e8c46a',3);
 rr(-250,-26,24,26,4,'#5e3b22',0);rr(226,-26,24,26,4,'#5e3b22',0);
 if(o.top)o.top();
 // drawer: grows + drops as it slides out
 const dw=500+op*60,dh=110+op*40,dy=-380+op*40;
 if(op>0){rr(-dw/2,dy-op*30,dw,dh*0.55+op*30,8,'#3a2414',0);if(o.stack&&!o.empty)o.stack(0,dy+dh*0.45);}
 rr(-dw/2,dy+dh*0.45-(op>0?0:0),dw,dh*0.55,10,'#9c6a40',6);circ(0,dy+dh*0.72,12,'#e8c46a',3);
 if(o.empty&&op>.5){X.save();X.globalAlpha=C((op-.5)/.3);rr(-170,dy-op*40-110,340,90,45,'#fff',5);txt('EMPTY ✅',0,dy-op*40-50,56,'#1f8a4a',0,'900 ');X.restore()}
 X.restore()}
// cardShelf3(t,{gap:0..1 (1 = empty gap), filled:0..1, n, wall, x}): a relative's living-room wall with a long shelf of standing Christmas cards, one GAP in the middle, garland, lamp glow, window snow
function cardShelf3(t,o={}){const wall=o.wall||'#b9a6d6',wall2=o.wall2||'#8f7ab8';const g=X.createLinearGradient(0,-200,0,1300);g.addColorStop(0,wall);g.addColorStop(1,wall2);X.fillStyle=g;X.fillRect(-3000,-3000,8000,4400);
 for(let k=-12;k<30;k++){X.fillStyle='rgba(255,255,255,.06)';X.fillRect(k*90,-3000,30,4300)}
 const fg=X.createLinearGradient(0,1300,0,2000);fg.addColorStop(0,'#7a5a4a');fg.addColorStop(1,'#4e382e');X.fillStyle=fg;X.fillRect(-3000,1300,8000,3000);
 // window with snow at night
 const wx=o.win??-120;rr(wx-170,380,340,440,14,'#fffaf2',6);X.save();X.beginPath();X.rect(wx-150,400,300,400);X.clip();const sg=X.createLinearGradient(0,400,0,800);sg.addColorStop(0,'#1c2452');sg.addColorStop(1,'#3d4790');X.fillStyle=sg;X.fillRect(wx-150,400,300,400);
 for(let k=0;k<30;k++){const sx=wx-150+((k*67+t*20)%300),sy=400+((k*131+t*60)%400);circ(sx,sy,3,'#fff',0)}X.restore();line([[wx,400],[wx,800]],10,'#fffaf2');
 // framed photo + clock
 rr(1060,520,160,200,8,'#c99a52',5);rr(1076,536,128,168,4,'#f6e0c8',0);circ(1140,600,30,'#e8b48a',0);rr(1100,640,80,60,20,'#2f6fb8',0);
 // shelf + cards
 const sy=900,x0=o.x0??180,x1=o.x1??980;rr(x0-60,sy,x1-x0+120,26,6,'#6b4428',5);
 strlights(t,sy-260,3,60);
 const n=o.n||9,gapI=Math.floor(n/2);for(let k=0;k<n;k++){const cx=x0+(x1-x0)*k/(n-1);if(k==gapI)continue;const h=110+((k*37)%40),w=80+((k*23)%30);
  X.save();X.translate(cx,sy);X.rotate(((k%3)-1)*.06);rr(-w/2,-h,w,h,4,['#fffef6','#c0392b','#2f8a4a','#f4e1c1','#1f6f5a'][k%5],4);txt(['🎄','⭐','❄','🔔','🎁'][k%5],0,-h/2+12,34,'#000',0,'400 ');X.restore()}
 const gx=x0+(x1-x0)*gapI/(n-1);
 if(o.filled>0){const f=eo(C(o.filled));X.save();X.translate(gx,sy-lerp(160,0,f));X.globalAlpha=C(o.filled*3);rr(-55,-140,110,140,4,'#ffd23f',5);txt('🎄',0,-80,44,'#000',0,'400 ');txt('Love,',0,-28,20,'#c0392b',0,'800 ');X.restore();if(f>=1)sparkles(gx,sy-80,C((o.filled-1)*2),10,140,'#ffd23f')}
 else if(o.gap){X.save();X.globalAlpha=.6+.4*Math.sin(t*5);X.setLineDash([12,10]);X.strokeStyle='#ffd23f';X.lineWidth=5;X.strokeRect(gx-55,sy-140,110,140);X.setLineDash([]);X.restore()}
 // lamp + glow
 glow(900,700,420,'255,214,150',.35);
 return gx}

// ===== craft ladder 2026-12-01 14:00 (suit_split): dry-cleaner kit =====
// garment3(x,y,s,{col,kind:'suit'|'dress'|'shirt',bag,tag,sw}) a garment on a hanger (hook at x,y) in a see-through plastic bag with a paper ticket
function garment3(x,y,s,o={}){const c=o.col||'#2c3e66';X.save();X.translate(x,y);X.rotate(o.sw||0);X.scale(s,s);X.strokeStyle='#151515';X.lineCap='round';X.lineJoin='round';
 X.lineWidth=6;X.beginPath();X.arc(0,-18,14,Math.PI,2.2*Math.PI);X.stroke();X.beginPath();X.moveTo(0,-4);X.lineTo(-70,30);X.lineTo(70,30);X.closePath();X.stroke();
 X.fillStyle=c;X.lineWidth=6;X.beginPath();if(o.kind==='dress'){X.moveTo(-34,22);X.lineTo(34,22);X.lineTo(70,240);X.quadraticCurveTo(0,260,-70,240);X.closePath()}else{X.moveTo(-66,28);X.lineTo(66,28);X.lineTo(72,230);X.lineTo(-72,230);X.closePath()}X.fill();X.stroke();
 if(o.kind!=='dress'){X.fillStyle='#fff';X.beginPath();X.moveTo(-26,26);X.lineTo(0,96);X.lineTo(26,26);X.closePath();X.fill();X.stroke();if(o.kind!=='shirt'){X.fillStyle='rgba(0,0,0,.22)';for(const d of[-1,1]){X.beginPath();X.moveTo(d*26,26);X.lineTo(d*56,40);X.lineTo(d*22,130);X.lineTo(d*4,96);X.closePath();X.fill();X.stroke()}}X.fillStyle='#c8323c';X.beginPath();X.moveTo(-6,40);X.lineTo(6,40);X.lineTo(4,92);X.lineTo(-4,92);X.closePath();X.fill()}
 if(o.bag!==0){X.fillStyle='rgba(225,240,255,.32)';X.strokeStyle='rgba(255,255,255,.75)';X.lineWidth=4;X.beginPath();X.moveTo(-8,8);X.lineTo(-84,40);X.lineTo(-90,262);X.lineTo(90,262);X.lineTo(84,40);X.lineTo(8,8);X.closePath();X.fill();X.stroke();X.strokeStyle='rgba(255,255,255,.55)';X.lineWidth=6;X.beginPath();X.moveTo(-60,70);X.lineTo(-64,220);X.stroke()}
 if(o.tag){X.save();X.translate(60,40);X.rotate(.25);rr(-4,0,56,34,6,'#ff8fb1',4);X.font="900 18px Inter";X.fillStyle='#151515';X.textAlign='center';X.textBaseline='middle';X.fillText(o.tag,24,18);X.restore()}X.restore()}
// dcTicket3(x,y,s,{rot,day,num}) pink dry-cleaning collection ticket ('THU · closes 18:00')
function dcTicket3(x,y,s,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);X.shadowColor='rgba(0,0,0,.25)';X.shadowBlur=10;rr(-120,-70,240,140,12,'#ffb3c8',6);X.shadowColor='transparent';X.strokeStyle='rgba(0,0,0,.25)';X.setLineDash([8,8]);X.lineWidth=4;X.beginPath();X.moveTo(-120,-20);X.lineTo(120,-20);X.stroke();X.setLineDash([]);
 X.font="900 30px Inter";X.fillStyle='#151515';X.textAlign='center';X.textBaseline='middle';X.fillText(o.num||'No. 0417 👔',0,-44);X.font="900 40px Inter";X.fillText(o.day||'THU',0,10);X.font="800 24px Inter";X.fillText(o.close||'closes 18:00',0,48);X.restore()}
// dryClean3(t,{grey,clock:[h,m],run,bell}) bright mint dry cleaner's inside: shop sign, moving garment conveyor (run = speed), wall clock, window onto the street with a passer-by, counter (top y 1330) with bell + ticket roll + attendant gap
function dryClean3(t,o={}){X.save();X.setTransform(X.getTransform());const W='#cfeee2',W2='#b4e0cf';
 const g=X.createLinearGradient(0,200,0,1500);g.addColorStop(0,W);g.addColorStop(1,W2);X.fillStyle=g;X.fillRect(-400,-200,1900,2400);
 // floor
 X.fillStyle='#e9e2d4';X.fillRect(-400,1500,1900,800);X.strokeStyle='rgba(0,0,0,.08)';X.lineWidth=3;for(let k=-6;k<16;k++){X.beginPath();X.moveTo(k*110,1500);X.lineTo(k*160-300,2100);X.stroke()}
 // window (right) onto street
 rr(700,420,300,560,18,'#7fb8d8',8);X.save();X.beginPath();X.roundRect(708,428,284,544,12);X.clip();const sk=X.createLinearGradient(0,428,0,972);sk.addColorStop(0,'#9fd0ec');sk.addColorStop(1,'#e6f3fa');X.fillStyle=sk;X.fillRect(700,420,300,560);
 for(let k=0;k<4;k++)rr(712+k*80,640-k%2*60,70,340,4,['#e2a87a','#c97d6a','#d9c08a','#a9b8c9'][k],3);X.fillStyle='#8c8c96';X.fillRect(700,900,300,80);
 const px=700+((t*70)%420)-60;sm(px,975,.32,{t,walk:t,hair:'bun',hairc:'#555',jumper:'#e2508a',noshadow:1});X.restore();X.strokeStyle='#ffffff';X.lineWidth=10;X.beginPath();X.moveTo(850,428);X.lineTo(850,972);X.stroke();
 txt('✨',760,470,40,'#fff',0,'400 ');
 // sign
 rr(150,300,520,110,22,'#1f6f5c',7);txt('DRY CLEANING',410,358,52,'#ffffff',0,'900 ');circ(600,340,8,'#ffd23f',0);
 // clock
 if(o.clock){const[h,m]=o.clock;circ(600,520,58,'#ffffff',7);X.save();X.translate(600,520);X.strokeStyle='#151515';X.lineCap='round';X.lineWidth=8;X.rotate((h%12+m/60)/12*Math.PI*2);X.beginPath();X.moveTo(0,0);X.lineTo(0,-30);X.stroke();X.restore();X.save();X.translate(600,520);X.strokeStyle='#e2353a';X.lineCap='round';X.lineWidth=6;X.rotate(m/60*Math.PI*2);X.beginPath();X.moveTo(0,0);X.lineTo(0,-44);X.stroke();X.restore()}
 // conveyor rail + moving garments
 X.strokeStyle='#8a96a3';X.lineWidth=14;X.beginPath();X.moveTo(110,640);X.lineTo(690,640);X.stroke();for(let k=0;k<5;k++){X.fillStyle='#6b7684';X.fillRect(120+k*140,560,10,80)}
 const run=o.run==null?1:o.run,cols=['#2c3e66','#e2508a','#ffffff','#7a5a3a','#2a9d8f','#c8323c','#ffd23f','#5b4a8a'];
 for(let k=0;k<8;k++){let gx=130+((k*90+t*40*run)%720);if(gx>680)continue;garment3(gx,660,.62,{col:cols[k],kind:k%3==1?'dress':(k%3==2?'shirt':'suit'),tag:k%2?'#'+(3100+k*7):null,sw:Math.sin(t*2+k)*.04*run})}
 // counter
 rr(80,1330,920,60,14,'#f4efe6',7);rr(100,1390,880,420,10,'#1f6f5c',7);X.fillStyle='rgba(255,255,255,.12)';for(let k=0;k<6;k++)X.fillRect(130+k*150,1420,100,360);
 // bell + ticket roll
 X.fillStyle='#d4a017';X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.arc(260,1330,38,Math.PI,0);X.closePath();X.fill();X.stroke();circ(260,1288,8,'#d4a017',5);rr(214,1326,92,10,4,'#8a6a10',4);
 rr(780,1270,90,60,10,'#ffffff',6);X.fillStyle='#ffb3c8';X.fillRect(796,1300,58,30);
 if(o.grey)X.restore();else X.restore()}
// dryFront3(t,{dusk,shut:0..1,sign}) the same dry cleaner's from the pavement: brick front, shop window with the rail inside (your suit hangs there), door with OPEN/CLOSED sign, roller shutter coming down (shut), street lamp, passer-by
function dryFront3(t,o={}){const dk=o.dusk?1:0;const sk=X.createLinearGradient(0,-200,0,700);sk.addColorStop(0,dk?'#3a4a7a':'#9fd0ec');sk.addColorStop(1,dk?'#e99a7a':'#e6f3fa');X.fillStyle=sk;X.fillRect(-400,-200,1900,900);
 X.fillStyle='#b5523b';X.fillRect(-400,300,1900,1260);X.strokeStyle='rgba(0,0,0,.12)';X.lineWidth=4;for(let y=320;y<1560;y+=44){X.beginPath();X.moveTo(-400,y);X.lineTo(1500,y);X.stroke();for(let x=-400+((y/44)%2)*50;x<1500;x+=100){X.beginPath();X.moveTo(x,y);X.lineTo(x,y+44);X.stroke()}}
 rr(140,330,800,120,20,'#1f6f5c',8);txt('DRY CLEANING',540,392,60,'#ffffff',0,'900 ');
 // window with interior
 rr(140,500,520,820,14,'#2b2b33',8);X.save();X.beginPath();X.rect(150,510,500,800);X.clip();X.fillStyle=dk?'#6f8f86':'#cfeee2';X.fillRect(150,510,500,800);X.strokeStyle='#8a96a3';X.lineWidth=12;X.beginPath();X.moveTo(150,640);X.lineTo(650,640);X.stroke();
 const cols=['#7a5a3a','#e2508a','#2c3e66','#2a9d8f'];for(let k=0;k<4;k++)garment3(220+k*120,660,.6,{col:cols[k],kind:k==1?'dress':'suit',tag:k==2?'YOURS':null});
 X.fillStyle='rgba(255,255,255,.18)';X.beginPath();X.moveTo(150,510);X.lineTo(330,510);X.lineTo(150,800);X.fill();
 const sh=C(o.shut||0);if(sh>0){X.fillStyle='#9aa3ad';X.fillRect(150,510,500,800*sh);X.strokeStyle='rgba(0,0,0,.25)';X.lineWidth=4;for(let y=530;y<510+800*sh;y+=26){X.beginPath();X.moveTo(150,y);X.lineTo(650,y);X.stroke()}}X.restore();
 // door
 rr(700,500,240,1000,12,'#1f6f5c',8);rr(730,540,180,420,8,dk?'#4a5a72':'#bfe0f0',6);const cl=o.sign==='closed';rr(745,700,150,70,10,cl?'#e2353a':'#1faa59',5);txt(cl?'CLOSED':'OPEN',820,736,34,'#fff',0,'900 ');circ(910,1040,12,'#d4a017',5);
 // pavement + lamp
 X.fillStyle='#8c8c96';X.fillRect(-400,1500,1900,700);X.fillStyle='#a8a8b2';X.fillRect(-400,1500,1900,30);
 X.fillStyle='#2b2b33';X.fillRect(1010,560,18,960);circ(1019,550,30,dk?'#ffe08a':'#e0e0e0',6);if(dk)glow(1019,560,220,'255,220,140',.45);
 if(o.walker!==0){const wx=-120+((t*90)%1400);sm(wx,1720,.5,{t,walk:t,hair:'spike',hairc:'#333',jumper:'#4a6fa5',noshadow:1})}}
// weddingHall3(t,{grey,flash}) blush wedding reception: flower arch with fairy-light garland, gold balloons, rows of white chairs with bows at the back, 3-tier cake on a table at the right, photographer at the left edge
function weddingHall3(t,o={}){const g=X.createLinearGradient(0,0,0,1600);g.addColorStop(0,'#f6d9d6');g.addColorStop(1,'#efc4c0');X.fillStyle=g;X.fillRect(-400,-200,1900,2400);
 X.fillStyle='#e6b8b2';for(let k=-3;k<12;k++)X.fillRect(k*120,0,6,1500);
 X.fillStyle='#d9b38c';X.fillRect(-400,1500,1900,700);X.strokeStyle='rgba(0,0,0,.08)';X.lineWidth=3;for(let k=-6;k<16;k++){X.beginPath();X.moveTo(k*120,1500);X.lineTo(k*170-280,2100);X.stroke()}
 // garland of lights
 for(let r=0;r<2;r++){X.strokeStyle='#5a7a4a';X.lineWidth=5;X.beginPath();for(let x=-100;x<=1200;x+=20){const y=330+r*80+Math.sin((x/1300)*Math.PI)*90;x==-100?X.moveTo(x,y):X.lineTo(x,y)}X.stroke();for(let x=-80;x<=1200;x+=60){const y=330+r*80+Math.sin((x/1300)*Math.PI)*90;const on=.5+.5*Math.sin(t*4+x*.05+r);circ(x,y+10,9,`rgba(255,${210+on*40|0},120,1)`,0);glow(x,y+10,30,'255,220,140',.25*on)}}
 // arch of flowers
 X.strokeStyle='#ffffff';X.lineWidth=26;X.beginPath();X.arc(540,1100,330,Math.PI,0);X.stroke();X.beginPath();X.moveTo(210,1100);X.lineTo(210,1520);X.moveTo(870,1100);X.lineTo(870,1520);X.stroke();
 const fc=['#ff8fb1','#ffffff','#ffd1dc','#e2508a','#fff3b0'];for(let k=0;k<=26;k++){const a=Math.PI+k/26*Math.PI;const fx=540+Math.cos(a)*330,fy=1100+Math.sin(a)*330;circ(fx,fy,22+((k*7)%3)*5,fc[k%5],4);X.fillStyle='#5a9a5a';X.beginPath();X.ellipse(fx+16,fy+12,16,8,a,0,7);X.fill()}
 // balloons
 for(const[bx,by,c]of[[150,640,'#e8c060'],[210,560,'#ffffff'],[930,600,'#e8c060'],[870,520,'#ffd1dc']]){X.strokeStyle='#999';X.lineWidth=3;X.beginPath();X.moveTo(bx,by+60);X.lineTo(bx+Math.sin(t*2+bx)*10,by+260);X.stroke();ell(bx,by+Math.sin(t*2+bx)*8,48,58,c,5)}
 // chairs
 for(let k=0;k<6;k++){const cx=140+k*160;rr(cx-44,1250,88,110,14,'#ffffff',5);rr(cx-44,1350,88,20,6,'#f4f4f4',4);X.fillStyle='#e2508a';X.beginPath();X.ellipse(cx-14,1300,16,10,.4,0,7);X.ellipse(cx+14,1300,16,10,-.4,0,7);X.fill()}
 // cake table right
 rr(800,1320,220,30,8,'#ffffff',5);rr(820,1350,180,170,6,'#fbe9ec',5);rr(840,1240,140,80,10,'#ffffff',5);rr(860,1180,100,62,10,'#ffffff',5);rr(880,1130,60,52,10,'#ffffff',5);circ(910,1118,10,'#e2508a',3);
 if(o.flash>0){X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=C(o.flash)*.8;X.fillStyle='#fff';X.fillRect(0,0,1080,1920);X.restore()}}
// ---- 2026-12-01 22:00 violin kit (pipeline/examples/violin_kinetic/) ----
// violin3(x,y,s,{rot,bow:-1..1 bow position (null = no bow),t}) a violin centred on its body; draw in holdL at the chin
function violin3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 // neck + scroll
 rr(-14,-250,28,170,8,'#2a1a12',4);X.save();X.translate(0,-262);circ(0,0,20,'#7a3f1c',5);circ(0,0,8,'#5a2a10',0);X.restore();
 for(const py of[-238,-214])for(const sx of[-1,1])line([[sx*14,py],[sx*30,py-4]],6,'#3a2414');
 // body (two bouts)
 X.fillStyle='#c4601f';X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();
 X.moveTo(0,-95);X.bezierCurveTo(70,-100,78,-40,48,-12);X.bezierCurveTo(38,0,38,10,52,22);X.bezierCurveTo(95,60,80,135,0,140);
 X.bezierCurveTo(-80,135,-95,60,-52,22);X.bezierCurveTo(-38,10,-38,0,-48,-12);X.bezierCurveTo(-78,-40,-70,-100,0,-95);X.closePath();X.fill();X.stroke();
 X.save();X.globalAlpha=.35;ell(-18,-50,22,30,'#ffd08a',0);ell(-22,70,28,36,'#ffd08a',0);X.restore();
 // f-holes, fingerboard, bridge, tailpiece, strings
 for(const sx of[-1,1]){X.beginPath();X.moveTo(sx*26,-8);X.quadraticCurveTo(sx*34,25,sx*24,58);X.lineWidth=4;X.strokeStyle='#151515';X.stroke()}
 rr(-11,-90,22,110,6,'#151515',0);rr(-26,30,52,9,3,'#f2d9a8',3);rr(-13,72,26,52,8,'#151515',0);
 X.lineWidth=1.5;X.strokeStyle='#e9e2d0';for(const k of[-6,-2,2,6]){X.beginPath();X.moveTo(k,-250);X.lineTo(k*1.4,110);X.stroke()}
 circ(0,138,7,'#151515',0);
 X.restore();
 if(o.bow!=null){const b=o.bow;X.save();X.translate(x,y);X.rotate((o.rot||0)+1.25);X.scale(s,s);X.translate(b*120-20,10);
  line([[-210,0],[210,0]],7,'#5a3218');line([[-205,9],[205,9]],3,'#f4ecda');rr(196,-6,24,24,4,'#151515',0);X.restore()}}
// hairbrush3(x,y,s,{rot}) a pink paddle hairbrush (the stand-in "violin")
function hairbrush3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 rr(-16,0,32,170,14,'#ff7aa8',5);ell(0,-60,62,82,'#ff7aa8',6);ell(0,-60,46,64,'#ffd1e1',0);
 for(let i=0;i<5;i++)for(let j=0;j<6;j++)circ(-28+i*14,-104+j*17,3.5,'#151515',0);X.restore()}
// violinCase3(x,y,s,{name,rot,glow:0..1,t}) a black violin case with a name tag (bottom at y, stands upright leaning at rot)
function violinCase3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);gshadow(0,0,80,.25);
 if(o.glow)glow(0,-200,220,'255,210,90',.6*o.glow);
 X.fillStyle='#1d1d26';X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.moveTo(-70,0);X.bezierCurveTo(-90,-120,-90,-200,-48,-250);X.lineTo(-30,-420);X.quadraticCurveTo(0,-445,30,-420);X.lineTo(48,-250);X.bezierCurveTo(90,-200,90,-120,70,0);X.closePath();X.fill();X.stroke();
 line([[-62,-130],[62,-130]],4,'#3a3a48');rr(-26,-300,52,14,6,'#c9a227',3);
 X.save();X.globalAlpha=.25;ell(-30,-120,14,80,'#ffffff',0);X.restore();
 if(o.name){X.save();X.translate(48,-210);X.rotate(.25+Math.sin((o.t||0)*3)*.08);line([[0,0],[18,30]],3,'#c9a227');rr(-4,30,88,48,8,'#fffaf0',4);txt(o.name,40,54,26,'#151515',0,'900 ');X.restore()}
 X.restore()}
// musicRoom3(t,{clock:[h,m],warm,notes}) a school MUSIC ROOM: wood panel wall, big winter window, staff-line banner, xylophone, drum, music stands
function musicRoom3(t,o={}){proom(t,{win:null,frame:null,plant:0,lamp:0,wall:'#f6dcb0',wall2:'#e9c08a',floor:'#a8744a',floor2:'#7a5232',hz:1300});
 // wood panelling
 X.fillStyle='#c98f5a';X.fillRect(-3000,1000,8000,300);for(let k=-10;k<20;k++)rr(k*110,1020,90,260,6,'rgba(255,255,255,.12)',0);line([[-3000,1000],[5000,1000]],8,'#9a6a3a');
 // big window (left) with a winter morning
 const wx=-60,wy=330,ww=330,wh=560;rr(wx-14,wy-14,ww+28,wh+28,12,'#fffaf2',7);X.save();X.beginPath();X.rect(wx,wy,ww,wh);X.clip();
 const g=X.createLinearGradient(0,wy,0,wy+wh);g.addColorStop(0,'#9fd2ff');g.addColorStop(1,'#fff1d6');X.fillStyle=g;X.fillRect(wx,wy,ww,wh);
 X.fillStyle='#e9f1f7';X.fillRect(wx,wy+wh-90,ww,90);for(let k=0;k<3;k++){const tx=wx+60+k*110;X.fillStyle='#6a4a3a';X.fillRect(tx-6,wy+wh-200,12,120);circ(tx,wy+wh-210,46,'#ffffff',4)}
 for(let i=0;i<18;i++){const sx=wx+((rnd(i)*ww+t*15)%ww),sy=wy+((rnd(i+4)*wh+t*55*(0.6+rnd(i+2)))%wh);circ(sx,sy,3,'#fff',0)}
 X.restore();line([[wx+ww/2,wy],[wx+ww/2,wy+wh]],10,'#fffaf2');line([[wx,wy+wh*.45],[wx+ww,wy+wh*.45]],10,'#fffaf2');glow(wx+ww/2,wy+wh/2,360,'255,240,210',.35);
 // staff-line banner with bouncing notes
 rr(330,330,560,250,18,'#fffef6',7);for(let i=0;i<5;i++)line([[360,380+i*36],[860,380+i*36]],3,'#8a8a9a');
 txt('𝄞',395,450,150,'#3b1f5a',0,'400 ');const nc=['#e2483d','#ffb020','#2f9e6e','#3a6fd8','#9b4dca'];
 for(let k=0;k<5;k++){const nx=500+k*72,ny=470-((k*2)%5)*20+Math.sin(t*4+k)*5;ell(nx,ny,17,12,nc[k],4);line([[nx+15,ny],[nx+15,ny-70]],5,'#151515')}
 // wall clock + poster
 const ck=o.clock||[9,0];wclock(990,450,.5,ck[0],ck[1]);
 X.save();X.translate(1010,700);X.rotate(.05);rr(-70,-90,140,180,6,'#3b1f5a',4);txt('🎻',0,-20,70,'#fff',0,'400 ');txt('ORCHESTRA',0,56,20,'#ffd23f',0,'900 ');X.restore();
 // xylophone on a low bench (right) + drum (left)
 X.save();X.translate(900,1180);rr(-140,30,280,26,6,'#7a5232',5);for(let k=0;k<7;k++){rr(-126+k*38,-40+k*4,30,74-k*8,5,nc[k%5],4)}X.restore();
 X.save();X.translate(150,1200);ell(0,-90,90,26,'#f4f0e6',5);rr(-90,-90,180,110,8,'#d23b3b',5);for(let k=0;k<5;k++)line([[-90+k*45,-80],[-70+k*45,10]],3,'#ffd23f');ell(0,20,90,24,'#a82a2a',5);X.restore();
 // music stands (back row)
 for(const sx of[310,770]){line([[sx,1290],[sx,1080]],6,'#2a2a34');line([[sx-40,1300],[sx,1290],[sx+40,1300]],5,'#2a2a34');X.save();X.translate(sx,1060);X.rotate(-.08);rr(-70,-50,140,80,6,'#2a2a34',3);rr(-62,-44,124,66,4,'#fffef6',0);for(let i=0;i<3;i++)line([[-52,-30+i*20],[52,-30+i*20]],2,'#999');X.restore()}
 if(o.warm!==0)glow(540,700,700,'255,215,150',.22);}

// craft ladder 2026-12-02 08:00 (St Nicholas boot, pipeline/examples/nikola_kinetic/):
// nickBoot3(x,y,s,{mud:0..1,shine:0..1,sweets:0..1,snail,rot,t,col}) = a kid's red winter boot (origin = middle of the sole, toe to the right),
//   mud splats + dripping clods, a snail crawling up the shaft, shine = sparkle glints, sweets = mandarins, chocolate coins + candy cane piled out of the top
// winSill3(t,{dawn,night,boot:fn(x,y),lights}) = cosy living-room wall with a big window onto snowy roofs (chimney smoke, moon/dawn), deep white sill (y 1180),
//   curtains, fairy lights, radiator, plant pot; boot fn gets the sill centre (540,1180)
function nickBoot3(x,y,s=1,o={}){const t=o.t||0,m=C(o.mud||0),col=o.col||'#d8343f';X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 // sweets behind the opening
 const sw=C(o.sweets||0);if(sw>0){const it=[[-40,-300,'m'],[30,-310,'c'],[-5,-345,'m'],[55,-350,'k'],[-60,-340,'c'],[20,-385,'m'],[-35,-395,'c']];
  it.forEach((q,i)=>{const a=C(sw*it.length-i);if(a<=0)return;const yy=q[1]+(1-a)*60;X.save();X.globalAlpha=a;
   if(q[2]=='m'){circ(q[0],yy,34,'#ff9a1f',6);path(()=>{X.ellipse(q[0]+8,yy-34,14,7,.5,0,7)},'#3f9a3a',4)}
   else if(q[2]=='c'){circ(q[0],yy,26,'#f2c230',6);circ(q[0],yy,15,null,4)}
   else{X.lineCap='round';X.strokeStyle='#151515';X.lineWidth=26;X.beginPath();X.moveTo(q[0],yy+60);X.lineTo(q[0],yy-40);X.arc(q[0]-26,yy-40,26,0,Math.PI,true);X.stroke();
    X.strokeStyle='#fff';X.lineWidth=16;X.stroke();X.setLineDash([10,12]);X.strokeStyle='#e2483d';X.stroke();X.setLineDash([])}
   X.restore()})}
 // shaft + foot
 path(()=>{X.moveTo(-70,-280);X.lineTo(60,-280);X.lineTo(66,-90);X.quadraticCurveTo(190,-80,200,-20);X.lineTo(200,0);X.lineTo(-80,0);X.lineTo(-76,-150);X.closePath()},col,9);
 rr(-90,-300,170,46,20,'#f4efe6',8);for(let k=0;k<6;k++)circ(-70+k*30,-290+(k%2)*10,10,'#fffaf2',0);
 rr(-88,-8,296,30,14,'#3a2a22',8);X.fillStyle='rgba(255,255,255,.25)';X.fillRect(-50,-250,16,180);
 for(let k=0;k<3;k++){circ(-6,-230+k*44,7,'#f2c230',4)}
 if(m>0){X.save();X.globalAlpha=m;const sp=[[-40,-60,46],[60,-40,40],[140,-30,34],[-50,-160,30],[20,-120,26],[30,-220,22],[170,-10,24]];
  sp.forEach(([a,b,r],i)=>{path(()=>{X.ellipse(a,b,r*1.25,r,i,0,7)},i%2?'#6b4a2e':'#7d5634',0)});
  for(let k=0;k<3;k++){const dy=((t*40+k*30)%60);circ(-30+k*70,22+dy,8+k*2,'#6b4a2e',0)}
  path(()=>{X.moveTo(90,-60);X.quadraticCurveTo(130,-110,170,-90);X.quadraticCurveTo(130,-70,90,-60)},'#5fa83f',4);X.restore()}
 if(o.snail){const sy=-60-((t*18)%160);X.save();X.translate(-74,sy);circ(-14,0,22,'#c98a4b',6);X.strokeStyle='#151515';X.lineWidth=4;X.beginPath();X.arc(-14,0,10,0,5);X.stroke();
  path(()=>{X.ellipse(-4,22,28,9,0,0,7)},'#d9c7a3',4);X.lineWidth=4;X.beginPath();X.moveTo(18,18);X.lineTo(28,-6);X.moveTo(12,18);X.lineTo(16,-8);X.stroke();X.restore()}
 const sh=C(o.shine||0);if(sh>0){for(let k=0;k<4;k++){const ph=(t*1.6+k*.37)%1,a=Math.sin(ph*Math.PI)*sh;if(a<=0)continue;X.save();X.globalAlpha=a;X.translate([-40,40,120,-20][k],[-200,-120,-40,-60][k]);X.rotate(ph);X.fillStyle='#fff';
  X.beginPath();for(let j=0;j<8;j++){const r=j%2?6:26,an=j*Math.PI/4;X.lineTo(Math.cos(an)*r,Math.sin(an)*r)}X.fill();X.restore()}}
 X.restore()}
function winSill3(t,o={}){const night=o.night,dawn=o.dawn;
 const g=X.createLinearGradient(0,-300,0,1900);g.addColorStop(0,night?'#3a2c4f':'#f2d9c4');g.addColorStop(1,night?'#24193a':'#dcb79a');X.fillStyle=g;X.fillRect(-3000,-3000,8000,6000);
 // wallpaper dots
 X.fillStyle=night?'rgba(255,255,255,.05)':'rgba(255,255,255,.22)';for(let r=0;r<22;r++)for(let c=-4;c<16;c++){X.beginPath();X.arc(c*90+(r%2)*45,r*90-200,7,0,7);X.fill()}
 const wx0=230,wx1=850,wy0=330,wy1=1150;X.save();X.beginPath();X.rect(wx0,wy0,wx1-wx0,wy1-wy0);X.clip();
 const sg=X.createLinearGradient(0,wy0,0,wy1);if(night){sg.addColorStop(0,'#14204a');sg.addColorStop(1,'#3b4f86')}else if(dawn){sg.addColorStop(0,'#8fa6e0');sg.addColorStop(.6,'#f6b8b0');sg.addColorStop(1,'#ffe0b0')}else{sg.addColorStop(0,'#a9cbee');sg.addColorStop(1,'#eef4fb')}
 X.fillStyle=sg;X.fillRect(wx0,wy0,wx1-wx0,wy1-wy0);
 if(night){circ(720,450,46,'#fff6d6',0);glow(720,450,160,'255,240,200',.35);for(let k=0;k<20;k++){X.fillStyle='rgba(255,255,255,'+(.4+.4*Math.sin(t*3+k))+')';X.fillRect(wx0+((k*97)%600),wy0+((k*53)%300),4,4)}}
 else if(dawn){glow(560,1000,360,'255,200,140',.55)}
 // far roofs + chimney smoke
 pblur(2,()=>{for(let k=0;k<6;k++){const bx=wx0-60+k*120,bh=180+(k%3)*60;X.fillStyle=night?'#2a3560':'#b9a6b8';X.fillRect(bx,1150-bh,110,bh);
   X.fillStyle=night?'#ffd98a':'#ffe7b8';if(k%2==0){X.fillRect(bx+22,1150-bh+50,26,30);X.fillRect(bx+62,1150-bh+50,26,30)}
   X.fillStyle='#fbfdff';X.beginPath();X.moveTo(bx-12,1150-bh+6);X.lineTo(bx+55,1150-bh-60);X.lineTo(bx+122,1150-bh+6);X.fill()}});
 for(let k=0;k<6;k++){const ph=(t*.35+k/6)%1;X.fillStyle=`rgba(255,255,255,${.5*(1-ph)})`;X.beginPath();X.arc(400+Math.sin(ph*6+k)*30,880-ph*360,20+ph*40,0,7);X.fill()}
 rr(380,880,40,70,4,night?'#4a3a5a':'#9c6b5a',0);
 psnow(t,.55,40);X.restore();
 // frame + cross bars
 X.lineWidth=26;X.strokeStyle='#fffaf2';X.strokeRect(wx0,wy0,wx1-wx0,wy1-wy0);X.lineWidth=12;X.beginPath();X.moveTo(540,wy0);X.lineTo(540,wy1);X.moveTo(wx0,700);X.lineTo(wx1,700);X.stroke();
 X.lineWidth=6;X.strokeStyle='#151515';X.strokeRect(wx0-13,wy0-13,wx1-wx0+26,wy1-wy0+26);
 // curtains
 for(const d of[-1,1]){const cx=d<0?wx0-40:wx1+40,sw=Math.sin(t*1.2+d)*6;path(()=>{X.moveTo(cx-90*d*-1,260);X.lineTo(cx+60*d,260);X.quadraticCurveTo(cx+90*d+sw,800,cx+40*d,1260);X.lineTo(cx-110*d*-1+sw,1260);X.closePath()},night?'#7a2f4a':'#c8484f',7);
  X.strokeStyle='rgba(0,0,0,.18)';X.lineWidth=6;for(let k=1;k<4;k++){X.beginPath();X.moveTo(cx+(-60+k*35)*d,280);X.lineTo(cx+(-50+k*40)*d+sw,1240);X.stroke()}}
 rr(100,236,880,26,12,'#8a5a3a',6);
 if(o.lights!==0)fairyLights3(wx0-20,300,wx1+20,300,70,t,16);
 // radiator + sill
 rr(300,1250,480,220,16,'#f4f4f2',7);for(let k=0;k<8;k++)rr(320+k*58,1262,40,196,14,'#ffffff',4);
 rr(170,1150,740,52,10,'#fffaf2',8);X.fillStyle='rgba(0,0,0,.12)';X.fillRect(176,1196,728,10);
 // plant pot on the sill (right)
 rr(790,1060,90,92,14,'#e07a4f',6);for(let k=0;k<5;k++){const a=-1.9+k*.45+Math.sin(t*1.5+k)*.05;path(()=>{X.ellipse(835+Math.cos(a)*55,1060+Math.sin(a)*55,46,18,a,0,7)},'#4f9a52',5)}
 // floor
 const fg=X.createLinearGradient(0,1500,0,2000);fg.addColorStop(0,night?'#4a3456':'#b98a62');fg.addColorStop(1,night?'#2c1f38':'#8d613f');X.fillStyle=fg;X.fillRect(-3000,1500,8000,2000);
 X.fillStyle='rgba(0,0,0,.08)';for(let k=-10;k<20;k++)X.fillRect(k*120,1500,6,600);
 if(o.boot)o.boot(540,1150);
 if(night){X.save();X.globalCompositeOperation='multiply';X.fillStyle='rgba(60,50,110,.25)';X.fillRect(-3000,-3000,8000,6000);X.restore()}}

// ---------- craft ladder 2026-12-02 10:00 FUN FACT (squirrel / burnt cookies): festive BAKING KITCHEN set + props ----------
// bakeKitchen3(t,{smoke:0..1,alarm:bool,oven:0..1 door open,glow:0..1 oven light,calm,outside:fn(t)}) evening Christmas kitchen:
//  teal walls, fairy lights, snowy dusk window (neighbour's lit house; outside(t) draws on the sill, sill y=900, x 620..920), copper pans,
//  jar shelf, wooden counter (top y=1200) with rolling pin/cutters/flour, built-in OVEN at x 130..450 (door drops open), ceiling smoke + alarm at (720,330)
function bakeKitchen3(t,o={}){const sm_=o.smoke||0;
 const g=X.createLinearGradient(0,-300,0,1500);g.addColorStop(0,'#24534f');g.addColorStop(1,'#3f7a70');X.fillStyle=g;X.fillRect(-2000,-2000,5200,3600);
 // subtle wallpaper dots
 X.fillStyle='rgba(255,255,255,.05)';for(let r=0;r<16;r++)for(let c=-4;c<16;c++){X.beginPath();X.arc(c*90+(r%2)*45,r*80+300,6,0,7);X.fill()}
 // window
 const wx0=610,wx1=930,wy0=430,wy1=900;X.save();X.beginPath();X.rect(wx0,wy0,wx1-wx0,wy1-wy0);X.clip();
 const sg=X.createLinearGradient(0,wy0,0,wy1);sg.addColorStop(0,'#1d2a5a');sg.addColorStop(1,'#6a6fb0');X.fillStyle=sg;X.fillRect(wx0,wy0,wx1-wx0,wy1-wy0);
 X.fillStyle='#fff7d0';for(let k=0;k<6;k++){X.globalAlpha=.6+.4*Math.sin(t*2+k);X.beginPath();X.arc(wx0+30+k*55,wy0+30+(k*37)%60,2.5,0,7);X.fill()}X.globalAlpha=1;
 pblur(1.5,()=>{X.fillStyle='#2a2f4a';X.fillRect(wx0+20,700,200,200);X.beginPath();X.moveTo(wx0+0,700);X.lineTo(wx0+120,620);X.lineTo(wx0+240,700);X.fill();
  X.fillStyle='#ffd27a';X.fillRect(wx0+50,740,50,50);X.fillRect(wx0+140,740,50,50);X.fillStyle='#e8eef8';X.fillRect(wx0,860,wx1-wx0,60)});
 X.fillStyle='#ffffff';for(let k=0;k<26;k++){const xx=wx0+((k*67)%320),yy=wy0+((k*131+t*60*(1+k%3*.3))%470);X.globalAlpha=.8;X.beginPath();X.arc(xx+Math.sin(t+k)*6,yy,3+(k%3),0,7);X.fill()}X.globalAlpha=1;
 X.restore();X.lineWidth=20;X.strokeStyle='#f4efe6';X.strokeRect(wx0,wy0,wx1-wx0,wy1-wy0);X.lineWidth=10;X.beginPath();X.moveTo((wx0+wx1)/2,wy0);X.lineTo((wx0+wx1)/2,wy1);X.stroke();
 rr(wx0-30,wy1,wx1-wx0+60,26,6,'#f4efe6',5);X.lineWidth=5;X.strokeStyle='#151515';X.strokeRect(wx0-10,wy0-10,wx1-wx0+20,wy1-wy0+20);
 if(o.outside)o.outside(t);
 // little wreath on the window
 X.save();X.translate((wx0+wx1)/2,wy0+70);X.lineWidth=16;X.strokeStyle='#2f7a3a';X.beginPath();X.arc(0,0,34,0,7);X.stroke();X.fillStyle='#e2353a';for(let k=0;k<6;k++){X.beginPath();X.arc(Math.cos(k)*34,Math.sin(k)*34,6,0,7);X.fill()}X.restore();
 // copper pans on a rail
 X.strokeStyle='#151515';X.lineWidth=8;X.beginPath();X.moveTo(140,470);X.lineTo(470,470);X.stroke();
 [[190,1.0],[290,.8],[390,.9]].forEach(([px,s],i)=>{const sw=Math.sin(t*1.3+i)*.05;X.save();X.translate(px,470);X.rotate(sw);X.lineWidth=7;X.beginPath();X.moveTo(0,0);X.lineTo(0,40*s);X.stroke();
  ell(0,40*s+70*s,52*s,60*s,'#c8733a',6);X.fillStyle='rgba(255,230,190,.45)';X.beginPath();X.ellipse(-18*s,40*s+50*s,12*s,26*s,.3,0,7);X.fill();X.restore()});
 // jar shelf
 rr(120,770,370,18,4,'#8a5a34',5);[['FLOUR','#f4efe6'],['SUGAR','#fde6ef'],['🍪','#ffe2a8']].forEach(([l,c],i)=>{const jx=150+i*115;rr(jx,660,90,110,18,c,5);rr(jx+8,646,74,22,6,'#8a5a34',4);txt(l,jx+45,720,l.length>2?20:40,'#3a2a20',0,'900 ')});
 // fairy lights
 const cols=['#ff5a5a','#ffd23f','#4fd1ff','#7dff8a','#ff9ad5'];X.strokeStyle='#1a1a1a';X.lineWidth=3;X.beginPath();for(let x=-100;x<=1180;x+=20){const y=330+Math.sin((x+100)/1280*Math.PI*3)*28+30;x===-100?X.moveTo(x,y):X.lineTo(x,y)}X.stroke();
 for(let k=0;k<22;k++){const x=-80+k*60,y=330+Math.sin((x+100)/1280*Math.PI*3)*28+42,on=.5+.5*Math.sin(t*4+k*1.7);X.fillStyle=cols[k%5];X.globalAlpha=.35+.65*on;X.beginPath();X.ellipse(x,y,8,12,0,0,7);X.fill();X.globalAlpha=.25*on;X.beginPath();X.arc(x,y,26,0,7);X.fill();X.globalAlpha=1}
 // smoke alarm
 const al=o.alarm&&Math.sin(t*14)>0;rr(670,300,100,34,14,'#f4f4f4',5);X.fillStyle=al?'#ff2a2a':'#5a1a1a';X.beginPath();X.arc(720,320,8,0,7);X.fill();if(al){X.globalAlpha=.35;X.fillStyle='#ff2a2a';X.beginPath();X.arc(720,320,60,0,7);X.fill();X.globalAlpha=1}
 // floor
 const fg=X.createLinearGradient(0,1480,0,2000);fg.addColorStop(0,'#b07a4a');fg.addColorStop(1,'#7a4e2c');X.fillStyle=fg;X.fillRect(-2000,1480,5200,800);X.strokeStyle='rgba(60,30,10,.35)';X.lineWidth=4;for(let k=-10;k<20;k++){X.beginPath();X.moveTo(540+(k-5)*60,1480);X.lineTo(540+(k-5)*160,2000);X.stroke()}
 // counter (base cabinets) + top
 rr(-200,1220,1480,280,0,'#1f4a42',0);for(let k=0;k<6;k++){if(k===0||k===1)continue;rr(470+(k-2)*200+10,1240,180,240,10,'#2a5d53',5);rr(470+(k-2)*200+80,1260,40,10,5,'#d8c9a8',0)}
 rr(-200,1190,1480,36,6,'#c99a62',6);X.fillStyle='rgba(255,255,255,.18)';X.fillRect(-200,1194,1480,8);
 // tiles behind counter
 X.fillStyle='rgba(255,255,255,.12)';for(let r=0;r<3;r++)for(let c=-2;c<14;c++)X.fillRect(c*84+(r%2)*42,1060+r*42,78,38);
 // counter props: bowl, rolling pin, star cutters, flour dust
 ell(820,1170,70,30,'#f4efe6',5);X.fillStyle='#f6e2b8';X.beginPath();X.ellipse(820,1158,58,14,0,0,7);X.fill();
 rr(560,1168,150,20,10,'#e0b07a',4);rr(540,1172,24,12,6,'#a8723a',3);rr(706,1172,24,12,6,'#a8723a',3);
 X.fillStyle='rgba(255,255,255,.55)';for(let k=0;k<14;k++){X.beginPath();X.arc(600+((k*53)%260),1186-(k%3)*3,3+(k%3),0,7);X.fill()}
 X.save();X.translate(960,1176);X.fillStyle='#c0c8d0';X.strokeStyle='#151515';X.lineWidth=4;X.beginPath();for(let k=0;k<10;k++){const a=-Math.PI/2+k*Math.PI/5,r=k%2?9:20;X.lineTo(Math.cos(a)*r,Math.sin(a)*r)}X.closePath();X.fill();X.stroke();X.restore();
 // OVEN
 rr(130,1230,320,270,10,'#2b2b30',6);rr(150,1240,280,40,6,'#3a3a40',0);for(let k=0;k<4;k++){ell(185+k*70,1260,12,12,'#d8d8d8',3)}
 const od=C(o.oven||0),gl=o.glow==null?1:o.glow;
 X.save();X.translate(290,1480);
 // inner cavity (visible when open)
 rr(-130,-190,260,190,6,`rgba(255,${lerp(120,90,sm_)|0},40,${.35+.4*gl})`,0);
 X.fillStyle='rgba(40,40,40,.9)';X.fillRect(-130,-110,260,6);
 // door: rotates down around the bottom edge
 X.scale(1,Math.cos(od*Math.PI*.46));rr(-140,-200,280,200,10,'#3a3a40',6);rr(-110,-175,220,120,10,`rgba(255,150,60,${.25+.5*gl*(1-od*.5)})`,4);rr(-90,-40,180,16,8,'#c0c0c8',3);X.restore();
 // smoke from the oven + ceiling smoke
 if(sm_>0){X.save();for(let k=0;k<14;k++){const u=((t*.35+k/14)%1),px=290+Math.sin(k*2.1+t)*60+u*(k%2?260:-60),py=1300-u*1050,r=40+u*140;X.globalAlpha=sm_*(1-u*.8)*.8;X.fillStyle=k%3?'#55555c':'#77777e';X.beginPath();X.arc(px,py,r*1.15,0,7);X.fill()}
  X.globalAlpha=sm_*.75;const cg=X.createLinearGradient(0,150,0,820);cg.addColorStop(0,'#4a4a50');cg.addColorStop(1,'rgba(90,90,96,0)');X.fillStyle=cg;X.fillRect(-2000,-500,5200,1200);X.restore()}
 if(o.calm){X.save();X.globalAlpha=.12;X.fillStyle='#ffd27a';X.fillRect(-2000,-2000,5200,4000);X.restore()}
}
// cookieTray3(x,y,s,{burnt:0..1,smoke,t,rot}) baking tray with 8 star/round cookies (golden -> black + smoke wisps); hold it in holdR/holdL
function cookieTray3(x,y,s=1,o={}){const b=C(o.burnt||0),t=o.t||0;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 rr(-150,-24,300,48,8,'#9aa4ae',6);rr(-138,-18,276,30,6,'#b8c2cc',0);
 for(let k=0;k<8;k++){const cx=-105+(k%4)*70,cy=-6+(k>3?14:-6)-10;const c=hexmix('#e8a54a','#2a1a12',b);
  if(k%2){X.save();X.translate(cx,cy);X.fillStyle=c;X.strokeStyle='#151515';X.lineWidth=4;X.beginPath();for(let j=0;j<10;j++){const a=-Math.PI/2+j*Math.PI/5,r=j%2?11:24;X.lineTo(Math.cos(a)*r,Math.sin(a)*r*.55)}X.closePath();X.fill();X.stroke();X.restore()}
  else ell(cx,cy,24,12,c,4);
  if(b<.5){X.fillStyle='#fff';X.globalAlpha=.6*(1-b*2);X.beginPath();X.arc(cx-5,cy-3,3,0,7);X.fill();X.globalAlpha=1}}
 if(o.smoke){for(let k=0;k<7;k++){const u=((t*.6+k/7)%1);X.globalAlpha=(1-u)*.75;X.fillStyle=k%2?'#555':'#777';X.beginPath();X.arc(-110+k*36+Math.sin(t*3+k)*14,-30-u*220,18+u*44,0,7);X.fill()}X.globalAlpha=1}
 if(!o.burnt&&o.steam!==0){X.strokeStyle='rgba(255,255,255,.7)';X.lineWidth=5;for(let k=0;k<3;k++){const u=((t*.8+k/3)%1);X.globalAlpha=1-u;X.beginPath();X.moveTo(-60+k*60,-30-u*90);X.quadraticCurveTo(-50+k*60+Math.sin(t*4+k)*14,-60-u*90,-60+k*60,-90-u*90);X.stroke()}X.globalAlpha=1}
 X.restore()}
// ovenMitt3(x,y,s,col) quilted oven mitt over a hand
function ovenMitt3(x,y,s=1,col='#e2353a'){X.save();X.translate(x,y);X.scale(s,s);ell(0,0,30,24,col,5);ell(-22,-14,12,16,col,5);X.strokeStyle='rgba(255,255,255,.5)';X.lineWidth=3;X.beginPath();X.moveTo(-14,-10);X.lineTo(16,14);X.moveTo(0,-20);X.lineTo(24,0);X.stroke();X.restore()}
// catRun3(x,y,s,{t,flip,fur}) a startled cat fleeing (bounding gallop, puffed tail, speed lines)
function catRun3(x,y,s=1,o={}){const t=o.t||0,ph=Math.sin(t*16),c=o.fur||'#f2a24e';X.save();X.translate(x,y-Math.abs(ph)*14*s);X.scale(s*(o.flip?-1:1),s);
 X.strokeStyle='rgba(20,20,20,.45)';X.lineWidth=5;for(let k=0;k<3;k++){X.beginPath();X.moveTo(-120-k*10,-50+k*22);X.lineTo(-190-k*20,-50+k*22);X.stroke()}
 X.lineCap='round';X.strokeStyle='#151515';X.lineWidth=16;X.beginPath();X.moveTo(-40,-30);X.lineTo(-60+ph*30,10);X.moveTo(40,-30);X.lineTo(60-ph*30,10);X.stroke();X.strokeStyle=c;X.lineWidth=9;X.stroke();
 ell(0,-50,62,30,c,6);X.save();X.translate(-58,-62);X.rotate(-.9+ph*.2);ell(0,-40,14,40,c,6);X.restore();
 ell(62,-78,30,26,c,6);X.fillStyle=c;X.strokeStyle='#151515';X.lineWidth=5;for(const d of[-1,1]){X.beginPath();X.moveTo(62+d*10-8,-96);X.lineTo(62+d*18,-122);X.lineTo(62+d*24,-94);X.closePath();X.fill();X.stroke()}
 ell(72,-82,8,9,'#fff',3);X.fillStyle='#151515';X.beginPath();X.arc(74,-82,4,0,7);X.fill();X.restore()}

// ---- TV QUIZ-SHOW kit (2026-12-02 18:00 FUN FACT 2, example pipeline/examples/quiz_show/) ----
// quizShow3(t,{lights,beams,crowd,glowL,glowR,mood}) game-show studio: navy-plum back wall with a chasing-bulb arch, two sweeping spotlight beams,
//   glossy stage floor (hz 1360) with reflections, audience heads bobbing in the foreground (y>1700), side LED towers. mood:'win' = warm gold wash, 'lose' = red flash.
// scoreBoard3(x,y,s,{l,r,a,b,rows:[[label,'L'|'R'|null,p]],flash,t}) big studio scoreboard: two team names + flip-digit scores + up to 2 'round' rows that tick in.
// podium3(x,y,s,{name,col,lit,t,buzz}) contestant podium (origin = top centre): coloured front with name plate, bulb strip, red buzzer (buzz 0..1 = pressed + glow ring).
// diary3(x,y,s,{open,lines:[..],rot,t}) small paper pocket diary with ribbon (open 0..1), handwritten lines appear as it opens.
// missedCalls3(x,y,s,{n,name,p}) phone lock-screen card with N missed calls stacked (slides in with p).
function quizShow3(t,o={}){const hz=1360;
 const g=X.createLinearGradient(0,-400,0,hz);g.addColorStop(0,'#1a1036');g.addColorStop(.6,'#3a1d5c');g.addColorStop(1,'#5b2a6e');X.fillStyle=g;X.fillRect(-3000,-3000,8000,4400);
 // back wall panels
 for(let k=-6;k<16;k++){const x=k*120;rr(x+8,560,104,hz-600,10,k%2?'rgba(255,255,255,.035)':'rgba(0,0,0,.08)',0)}
 // chasing-bulb arch
 const cx=540,cy=1050,R=620;for(let i=0;i<=34;i++){const a=Math.PI+i/34*Math.PI,bx=cx+Math.cos(a)*R,by=cy+Math.sin(a)*R*.9;const on=(o.lights!==0)&&((i+Math.floor(t*8))%3===0);
  circ(bx,by,13,on?'#ffe9a0':'#6b4a3a',3);if(on)glow(bx,by,46,'255,220,120',.5)}
 // side LED towers
 for(const sx of[60,1020]){rr(sx-46,520,92,hz-560,14,'#120a24',5);for(let j=0;j<10;j++){const on=Math.sin(t*5+j*.7+sx)>0;rr(sx-30,550+j*76,60,54,8,on?(sx<540?'#ff5c8a':'#3ef0ff'):'#2a1a44',0)}}
 // floor
 const fg=X.createLinearGradient(0,hz,0,2100);fg.addColorStop(0,'#2b1440');fg.addColorStop(1,'#120820');X.fillStyle=fg;X.fillRect(-3000,hz,8000,1400);
 for(let k=-12;k<24;k++)line([[540+(k-6)*60,hz],[540+(k-6)*260,2200]],2,'rgba(255,255,255,.07)');
 X.save();X.globalAlpha=.18;ell(540,hz+120,520,60,'#ff8ad8',0);X.restore();
 // spotlight beams
 if(o.beams!==0){X.save();X.globalCompositeOperation='screen';for(const [bx,ph,col] of [[200,0,'255,240,200'],[880,1.7,'200,230,255']]){const sw=Math.sin(t*.9+ph)*240;
  const gg=X.createLinearGradient(bx,-200,540+sw,hz);gg.addColorStop(0,`rgba(${col},.55)`);gg.addColorStop(1,`rgba(${col},0)`);X.fillStyle=gg;X.beginPath();X.moveTo(bx-20,-200);X.lineTo(bx+20,-200);X.lineTo(540+sw+170,hz+40);X.lineTo(540+sw-170,hz+40);X.closePath();X.fill()}X.restore()}
 if(o.glowL)glow(330,1200,380,'255,120,200',.35*o.glowL);if(o.glowR)glow(760,1200,380,'80,230,255',.35*o.glowR);
 if(o.mood==='win')glow(540,900,900,'255,210,120',.28);
 if(o.mood==='lose'){X.save();X.setTransform(1,0,0,1,0,0);X.fillStyle='rgba(255,40,40,.12)';X.fillRect(0,0,1080,1920);X.restore()}}
function quizCrowd3(t,o={}){if(o.crowd===0)return;const n=9;for(let i=0;i<n;i++){const x=-40+i*145+(i%2)*30,b=Math.abs(Math.sin(t*(3+rnd(i)*2)+i))*(o.cheer?34:10),y=1880-b+(i%2)*40;
  ell(x,y+150,92,120,'#0c0616',0);circ(x,y,60,'#0c0616',0);if(o.cheer){line([[x-50,y+60],[x-80,y-60-b]],18,'#0c0616');line([[x+50,y+60],[x+80,y-60-b]],18,'#0c0616')}}
 X.save();X.globalAlpha=.25;X.fillStyle='#ff9ad8';X.fillRect(-3000,1860,8000,4);X.restore()}
function scoreBoard3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 rr(-360,-150,720,300,30,'#0d0820',10);rr(-344,-134,688,268,22,'#1c1236',0);
 for(let i=0;i<24;i++){const on=((i+Math.floor(t*10))%4)===0;circ(-330+i*28.7,-142,6,on?'#ffe9a0':'#5a4030',0);circ(-330+i*28.7,142,6,on?'#ffe9a0':'#5a4030',0)}
 const fl=o.flash||0;
 txt(o.l||'GRANDPARENTS',-180,-92,36,'#ff8ad8',0,'900 ');txt(o.r||'YOU',180,-92,36,'#7fe8ff',0,'900 ');
 for(const [sx,v,c] of [[-180,o.a,'#ff8ad8'],[180,o.b,'#7fe8ff']]){rr(sx-80,-60,160,120,14,'#07040f',0);line([[sx-80,0],[sx+80,0]],3,'rgba(255,255,255,.15)');txt(String(v==null?0:v),sx,4,104,'#fff',0,'900 ');}
 txt('VS',0,0,44,'#ffd23f',0,'900 ');
 if(fl>0){X.save();X.globalAlpha=fl;rr(-344,-134,688,268,22,'rgba(255,230,120,.25)',0);X.restore()}
 X.restore();
 const rows=o.rows||[];rows.forEach((rw,i)=>{const p=C(rw[2]==null?1:rw[2]);if(p<=0)return;X.save();X.translate(x,y+s*(200+i*96));X.scale(s*lerp(.7,1,eo(p)),s*lerp(.7,1,eo(p)));X.globalAlpha=C(p*2);
  rr(-330,-40,660,80,40,'#fffaf0',6);txt(rw[0],-110,2,38,'#151515',0,'900 ');const w=rw[1];
  rr(60,-30,250,60,30,w==='L'?'#ff5c8a':w==='R'?'#25c6e8':'#999',0);txt(w==='L'?'GRANDPARENTS ✓':w==='R'?'YOUNG ✓':'?',185,2,w?28:34,'#fff',0,'900 ');X.restore()});}
function podium3(x,y,s=1,o={}){const t=o.t||0,col=o.col||'#ff5c8a',bz=C(o.buzz||0);X.save();X.translate(x,y);X.scale(s,s);
 path(()=>{X.moveTo(-150,0);X.lineTo(150,0);X.lineTo(125,380);X.lineTo(-125,380);X.closePath()},col,8);
 path(()=>{X.moveTo(-150,0);X.lineTo(-40,0);X.lineTo(-60,380);X.lineTo(-125,380);X.closePath()},'rgba(255,255,255,.18)',0);
 rr(-165,-26,330,34,12,'#f5f0ff',7);
 rr(-110,60,220,74,14,'#fffaf0',6);let fs=44;X.font=`900 ${fs}px 'Inter Display',Inter`;while(X.measureText(o.name||'').width>196&&fs>24){fs-=2;X.font=`900 ${fs}px 'Inter Display',Inter`}txt(o.name||'',0,99,fs,'#151515',0,'900 ');
 for(let i=0;i<7;i++){const on=o.lit&&((i+Math.floor(t*9))%2===0);circ(-90+i*30,200,9,on?'#fff6b0':'rgba(0,0,0,.25)',0)}
 // buzzer
 ell(80,-34,46,14,'#2a2a34',5);ell(80,-44-(1-bz)*10,36,20,bz>0?'#ff3b3b':'#d62828',5);if(bz>0){glow(80,-50,150,'255,80,80',.6*bz);X.save();X.globalAlpha=1-bz;X.strokeStyle='#ffd23f';X.lineWidth=6;X.beginPath();X.ellipse(80,-44,60+bz*90,24+bz*30,0,0,7);X.stroke();X.restore()}
 X.restore()}
function diary3(x,y,s=1,o={}){const op=C(o.open==null?1:o.open);X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 rr(-10,-150,20,330,6,'#c0392b',0);
 // pages
 rr(-200*op,-130,200*op,260,10,'#fffaf0',6);rr(0,-130,200,260,10,'#fffaf0',6);for(let i=0;i<6;i++){line([[-180*op,-80+i*36],[-20*op,-80+i*36]],2,'rgba(80,120,200,.35)');line([[20,-80+i*36],[180,-80+i*36]],2,'rgba(80,120,200,.35)')}
 const L=o.lines||[];X.save();X.font="700 30px 'Comic Relief','Inter Display'";L.forEach((s_,i)=>{const a=C(op*1.6-.4-i*.25);if(a>0){X.globalAlpha=a;X.fillStyle=i===0?'#c0392b':'#22305a';X.textAlign='left';X.fillText(s_,30,-60+i*72)}});X.restore();
 if(op<1){X.save();X.scale(1-op,1);rr(-200,-130,200,260,10,'#7a3b2a',6);X.restore()}
 line([[60,128],[70,200]],8,'#c0392b');X.restore()}
function missedCalls3(x,y,s=1,o={}){const p=C(o.p==null?1:o.p);if(p<=0)return;const n=o.n||3;X.save();X.translate(x,y+(1-eo(p))*300);X.scale(s,s);X.globalAlpha=C(p*2);
 rr(-200,-330,400,660,56,'#151515',10);const g=X.createLinearGradient(0,-300,0,300);g.addColorStop(0,'#2b3a67');g.addColorStop(1,'#6a3a7a');X.fillStyle=g;X.beginPath();X.roundRect(-180,-310,360,620,44);X.fill();
 txt('11:42',0,-220,74,'#fff',0,'800 ');txt('Thursday 3 December',0,-160,22,'rgba(255,255,255,.8)',0,'600 ');
 for(let i=0;i<n;i++){const a=C(p*n*1.2-i*.6);if(a<=0)continue;X.save();X.globalAlpha=a;rr(-160,-100+i*92,320,78,22,'rgba(255,255,255,.92)',0);circ(-118,-61+i*92,24,'#e2483d',0);txt('📞',-118,-59+i*92,24,'#fff',0,'400 ');
  X.textAlign='left';txt(o.name||'Dentist 🦷',-82,-74+i*92,24,'#151515',0,'900 ','left');txt('Missed call',-82,-46+i*92,20,'#e2483d',0,'700 ','left');X.restore()}
 X.restore()}

// craft ladder 2026-12-02 22:00 (REMINDER FOR TOMORROW 'ice-cube car'): FROSTY DAWN DRIVEWAY kit
// frostDrive3(t,{dawn:0..1 (0 = blue hour 08:05 grey-blue, 1 = warmer peach sunrise), gy:ground y (default 1700), neighbour:1})
//  blue-hour suburb: gradient sky + fading stars + moon, blurred far roofs with lit windows + chimney smoke, frosted hedge,
//  street lamp still on (glow cone), white frosted lawn with twinkling crystals, pavement, kerb, a neighbour's iced car far back,
//  a cat on the garden wall. Ground line = o.gy.
// frostCar3(x,y,s,{t,ice:0..1,clear:0..1 (wiped share of the front side window),smiley:0..1 (the kid's wiped peephole in the rear window),
//  kid:{mouth,wide,hairc}, col,col2, flip, steam, bounce, spin}) = pcar under a crystalline ice sheet + frost on the roof/bonnet.
// loyaltyCard3(x,y,s,{rot}) tiny shop card used as a scraper; scraper3(x,y,s,{rot}) proper ice scraper; thermo3(x,y,s,{v:0..1,label})
function frostDrive3(t,o={}){const gy=o.gy||1700,dw=o.dawn||0;
 psky(hexmix('#16254a','#3a4f86',dw),hexmix('#4b6aa3','#c99bb0',dw),hexmix('#9db6d8','#ffd2a1',dw),gy-500);
 X.save();for(let k=0;k<26;k++){const a=(1-dw)*(.4+.6*Math.abs(Math.sin(t*1.5+k)));X.globalAlpha=a*.8;circ(rnd(k+3)*1400-160,rnd(k+9)*700+40,2+rnd(k)*3,'#ffffff',0)}X.restore();
 glow(880,360,160,'230,240,255',.35*(1-dw*.6));circ(880,360,48,'#f4f6ff',0);circ(900,350,44,hexmix('#3a4f86','#c99bb0',dw),0);
 pblur(3,()=>{for(let k=0;k<7;k++)snowRoof(-300+k*240,gy-470,190,200+rnd(k+4)*110,['#8d7fa8','#7a8fb5','#a38c8c','#8aa0a8'][k%4],t,k)});
 // frosted hedge + garden wall with a cat
 X.fillStyle='#3d5d62';X.beginPath();X.moveTo(-3000,gy-260);for(let x=-600;x<=1700;x+=60)X.lineTo(x,gy-300-Math.abs(Math.sin(x*.05))*40);X.lineTo(5000,gy-260);X.lineTo(5000,gy-200);X.lineTo(-3000,gy-200);X.fill();
 X.save();X.globalAlpha=.55;X.fillStyle='#e8f1ff';for(let x=-600;x<=1700;x+=34)ell(x,gy-292-Math.abs(Math.sin(x*.05))*40,22,8,'#e8f1ff',0);X.restore();
 rr(-3000,gy-220,8000,90,0,'#9a8a86',0);for(let k=-30;k<60;k++)rr(k*90+(k%2)*45,gy-220,86,42,3,'rgba(0,0,0,.07)',0);rr(-3000,gy-226,8000,14,4,'#eef4ff',0);
 if(o.cat!==0){const cx=180,cy=gy-226,tw=Math.sin(t*2)*.4;X.save();X.translate(cx,cy);ell(0,-30,46,30,'#2b2b33',0);circ(38,-62,24,'#2b2b33',0);path(()=>{X.moveTo(24,-80);X.lineTo(30,-104);X.lineTo(42,-82)},'#2b2b33',0);path(()=>{X.moveTo(44,-80);X.lineTo(56,-102);X.lineTo(60,-76)},'#2b2b33',0);
  const bl=(Math.sin(t*1.3)>.95)?1:0;if(!bl){circ(34,-64,4,'#ffd23f',0);circ(48,-64,4,'#ffd23f',0)}X.strokeStyle='#2b2b33';X.lineWidth=10;X.lineCap='round';X.beginPath();X.moveTo(-40,-24);X.quadraticCurveTo(-80,0+tw*30,-70,40);X.stroke();X.restore()}
 // neighbour's iced car far back
 if(o.neighbour!==0)pblur(2,()=>frostCar3(-120,gy-180,.42,{t,ice:1,col:'#4a6fb0',col2:'#355590'}));
 // street lamp
 const lx=960;rr(lx-10,gy-900,20,720,6,'#2a2f3d',0);path(()=>{X.moveTo(lx,gy-900);X.quadraticCurveTo(lx,gy-960,lx-80,gy-960)},null,14);rr(lx-130,gy-975,100,34,12,'#2a2f3d',0);
 const la=1-dw*.7;glow(lx-80,gy-930,260,'255,214,140',.55*la);X.save();X.globalAlpha=.12*la;path(()=>{X.moveTo(lx-120,gy-945);X.lineTo(lx-380,gy);X.lineTo(lx+220,gy);X.lineTo(lx-40,gy-945);X.closePath()},'#ffd98a',0);X.restore();
 // frosted lawn + pavement + kerb + road
 const lg=X.createLinearGradient(0,gy-140,0,gy+40);lg.addColorStop(0,'#cfdcef');lg.addColorStop(1,'#e9f0fa');X.fillStyle=lg;X.fillRect(-3000,gy-140,8000,180);
 rr(-3000,gy+30,8000,26,0,'#b9c3d1',0);const rg=X.createLinearGradient(0,gy+56,0,gy+700);rg.addColorStop(0,'#7f8899');rg.addColorStop(1,'#5f6778');X.fillStyle=rg;X.fillRect(-3000,gy+56,8000,1200);
 X.save();X.globalAlpha=.25;for(let k=0;k<30;k++)ell(-400+k*80,gy+150+rnd(k)*300,40+rnd(k+1)*60,6,'#dfe8f5',0);X.restore();
 for(let k=0;k<40;k++){const a=Math.max(0,Math.sin(t*3+k*1.7));if(a>.6){const sx=rnd(k+11)*1300-100,sy=gy-120+rnd(k+21)*150;X.save();X.globalAlpha=(a-.6)*2.4;line([[sx-9,sy],[sx+9,sy]],3,'#fff');line([[sx,sy-9],[sx,sy+9]],3,'#fff');X.restore()}}}
function iceSheet(a,t,seed=0){if(a<=0)return;X.save();X.globalAlpha=a;const g=X.createLinearGradient(-300,-480,300,-260);g.addColorStop(0,'#eef6ff');g.addColorStop(.5,'#cfe2f6');g.addColorStop(1,'#f6fbff');X.fillStyle=g;X.fillRect(-500,-520,1000,300);
 X.strokeStyle='rgba(255,255,255,.9)';X.lineWidth=3;for(let k=0;k<26;k++){const cx=-300+rnd(k+seed)*600,cy=-460+rnd(k+seed+40)*200,r=10+rnd(k+seed+7)*26;for(let j=0;j<3;j++){const an=j*Math.PI/3+rnd(k)*.5;X.beginPath();X.moveTo(cx-Math.cos(an)*r,cy-Math.sin(an)*r);X.lineTo(cx+Math.cos(an)*r,cy+Math.sin(an)*r);X.stroke()}}
 X.strokeStyle='rgba(150,180,215,.45)';X.lineWidth=2;for(let k=0;k<14;k++){const cx=-300+rnd(k+seed+90)*600,cy=-470+rnd(k+seed+60)*200;X.beginPath();X.moveTo(cx,cy);X.lineTo(cx+40*Math.cos(k),cy+30*Math.sin(k*2));X.lineTo(cx+70*Math.cos(k*1.3),cy+10);X.stroke()}X.restore()}
function frostCar3(x,y,s,o={}){const t=o.t||0,ice=o.ice==null?1:o.ice,clr=o.clear||0,sm_=o.smiley||0,fl=o.flip?-1:1;
 pcar(x,y,s,{t,col:o.col||'#d8452f',col2:o.col2||'#a93322',flip:o.flip,spin:o.spin,bounce:o.bounce,steam:o.steam,driver:o.driver});
 if(o.kid)kidInCar(x,y-(o.bounce?Math.abs(Math.sin(t*9))*6:0),s,Object.assign({flip:o.flip},o.kid));
 X.save();X.translate(x,y);X.scale(s*fl,s);
 const RW=()=>{X.moveTo(-270,-265);X.lineTo(-195,-440);X.lineTo(-20,-440);X.lineTo(-20,-265);X.closePath()},FW=()=>{X.moveTo(10,-265);X.lineTo(10,-440);X.lineTo(150,-440);X.lineTo(285,-265);X.closePath()};
 // rear window ice with an optional wiped peephole (the kid's face shows through)
 X.save();X.beginPath();RW();if(sm_>0){X.moveTo(-130+92*sm_,-322);X.arc(-130,-322,92*sm_,0,Math.PI*2,true)}X.clip('evenodd');iceSheet(ice,t,1);X.restore();
 if(sm_>0&&ice>0){X.save();X.globalAlpha=ice*.9;X.strokeStyle='rgba(255,255,255,.95)';X.lineWidth=10;X.beginPath();X.arc(-130,-322,92*sm_,0,7);X.stroke();X.restore()}
 // front window ice, wiped from the top down by o.clear
 X.save();X.beginPath();FW();X.clip();X.beginPath();X.rect(-100,-460+clr*200,500,400);X.clip();iceSheet(ice,t,5);
 if(clr>0&&clr<1){X.globalAlpha=ice;line([[0,-460+clr*200],[300,-460+clr*200]],8,'#ffffff')}X.restore();
 // frost on roof + bonnet + mirror sparkle
 if(ice>0){X.save();X.globalAlpha=ice*.95;path(()=>{X.moveTo(-210,-470);X.quadraticCurveTo(-200,-492,-170,-492);X.lineTo(150,-492);X.quadraticCurveTo(185,-492,205,-468);X.lineTo(195,-458);X.lineTo(-205,-458);X.closePath()},'#f2f8ff',0);
  rr(300,-280,150,22,10,'#f2f8ff',0);rr(-450,-280,140,22,10,'#f2f8ff',0);for(let k=0;k<5;k++)ell(-400+k*190,-268,40,7,'#f7fbff',0);
  for(let k=0;k<8;k++){const a=Math.max(0,Math.sin(t*4+k*2.1));if(a>.7){const sx=-250+rnd(k+3)*520,sy=-470+rnd(k+5)*200;X.globalAlpha=ice*(a-.7)*3;line([[sx-10,sy],[sx+10,sy]],3,'#fff');line([[sx,sy-10],[sx,sy+10]],3,'#fff')}}X.restore()}
 X.restore()}
function loyaltyCard3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);rr(-55,-34,110,68,10,o.col||'#ffcc33',5);rr(-55,-14,110,16,0,'#e2533d',0);txt('★ CLUB',0,20,20,'#151515',0,'900 ');X.restore()}
function scraper3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);rr(-14,0,28,120,12,o.col||'#1f8fff',5);path(()=>{X.moveTo(-70,0);X.lineTo(70,0);X.lineTo(40,-60);X.lineTo(-40,-60);X.closePath()},o.col||'#1f8fff',5);line([[-62,-4],[62,-4]],6,'#bfe4ff');X.restore()}
function thermo3(x,y,s=1,o={}){const v=C(o.v==null?.3:o.v);X.save();X.translate(x,y);X.scale(s,s);rr(-40,-330,80,360,40,'#ffffff',8);circ(0,40,64,'#ffffff',8);
 const lvl=-300+(1-v)*280;rr(-18,lvl,36,40-lvl+20,18,'#3aa0ff',0);circ(0,40,44,'#3aa0ff',0);for(let k=0;k<6;k++)line([[22,-280+k*50],[34,-280+k*50]],5,'#151515');
 if(o.label)txt(o.label,0,150,64,'#ffffff',12,'900 ');X.restore()}

// craft ladder 2026-12-02 (owner request: BREAKING NEWS parody reel): NEWS STUDIO kit (fictional channel 'MEMO NEWS 24', our own brand)
// newsStudio3(t,{wall:fn(t) drawn inside the big video wall (local box 0..760 x 0..470), wallX,wallY}) dark-navy TV studio: lighting rig with
//  swinging beams, back video wall + two side screens (city skyline loops), floor-to-ceiling LED strips, glossy floor with reflections.
// newsDesk3(t,{y}) curved anchor desk (draw AFTER the anchor so it hides her legs), logo strip 'MEMO NEWS 24'. Desk top y = o.y (default 1380).
// newsBug3(t,{time}) screen-space LIVE bug top-left + clock top-right (inside the safe box).
// newsBanner3(head,sub,p,t,{y,tab}) screen-space red 'BREAKING NEWS' tab + white headline bar + scrolling ticker (clipped to x 150..930), y default 1150.
// mic3(x,y,s,{rot,flag}) handheld reporter mic with a cube flag; newsWallMap(t,p) wall content: country map with ✓ pins popping.
function newsStudio3(t,o={}){X.fillStyle='#0b1430';X.fillRect(-3000,-3000,8000,8000);
 const g=X.createLinearGradient(0,0,0,1500);g.addColorStop(0,'#0b1838');g.addColorStop(1,'#16306a');X.fillStyle=g;X.fillRect(-3000,0,8000,1500);
 // lighting rig + beams
 rr(-400,250,1900,26,6,'#2a3350',0);for(let k=0;k<7;k++){const lx=40+k*170;rr(lx-22,276,44,52,10,'#3a4466',0);const sw=Math.sin(t*.8+k)*.35;
  X.save();X.globalCompositeOperation='screen';X.globalAlpha=.10;X.translate(lx,328);X.rotate(sw);path(()=>{X.moveTo(-18,0);X.lineTo(-170,1300);X.lineTo(170,1300);X.lineTo(18,0);X.closePath()},k%2?'#7fb2ff':'#ff6f8a',0);X.restore();circ(lx,326,10,'#fff6d8',0)}
 // LED strips
 for(const lx of[70,1010]){for(let k=0;k<14;k++){const a=.4+.6*Math.abs(Math.sin(t*2-k*.4));rr(lx-8,400+k*70,16,50,6,`rgba(80,170,255,${a})`,0)}glow(lx,880,220,'80,160,255',.25)}
 // side screens with skyline loops
 for(const[sx,sy]of[[-120,560],[1000,560]]){rr(sx,sy,200,360,14,'#05091a',6);X.save();X.beginPath();X.rect(sx+8,sy+8,184,344);X.clip();
  const sg=X.createLinearGradient(0,sy,0,sy+360);sg.addColorStop(0,'#3b2a7a');sg.addColorStop(1,'#ff8a5c');X.fillStyle=sg;X.fillRect(sx,sy,200,360);
  for(let k=0;k<8;k++){const bx=sx+((k*60-t*30)%480+480)%480-80,bh=90+rnd(k)*160;rr(bx,sy+360-bh,52,bh,2,'#1a1440',0);for(let w=0;w<4;w++)if(rnd(k*5+w)>.4)rr(bx+10+(w%2)*20,sy+380-bh+Math.floor(w/2)*30,12,14,1,'#ffd98a',0)}X.restore()}
 // main video wall
 const wx=o.wallX==null?160:o.wallX,wy=o.wallY==null?520:o.wallY;rr(wx-14,wy-14,788,498,20,'#05091a',0);glow(wx+380,wy+235,520,'90,150,255',.35);
 X.save();X.beginPath();X.rect(wx,wy,760,470);X.clip();X.translate(wx,wy);if(o.wall)o.wall(t);else newsWallMap(t,1);X.restore();
 X.save();X.globalAlpha=.08;for(let y=wy;y<wy+470;y+=6)rr(wx,y,760,2,0,'#ffffff',0);X.restore();
 // glossy floor
 const fg=X.createLinearGradient(0,1500,0,2000);fg.addColorStop(0,'#1d2c5c');fg.addColorStop(1,'#0a1230');X.fillStyle=fg;X.fillRect(-3000,1500,8000,1200);
 X.save();X.globalAlpha=.18;for(let k=0;k<7;k++)ell(40+k*170,1600,40,180,'#9fc4ff',0);X.restore();}
function newsDesk3(t,o={}){const y=o.y||1380;X.save();
 path(()=>{X.moveTo(60,y);X.quadraticCurveTo(540,y-60,1020,y);X.lineTo(980,y+400);X.lineTo(100,y+400);X.closePath()},'#e9eef8',8);rr(150,y+260,780,140,0,'#c9d3e6',0);X.save();X.globalAlpha=.25;for(let k=0;k<6;k++)rr(190+k*130,y+280,90,100,10,'#8fa0c0',0);X.restore();
 path(()=>{X.moveTo(60,y);X.quadraticCurveTo(540,y-60,1020,y);X.lineTo(1020,y+26);X.quadraticCurveTo(540,y-34,60,y+26);X.closePath()},'#b8c4dc',0);
 const sw=(t*120)%900;X.save();path(()=>{X.moveTo(120,y+90);X.quadraticCurveTo(540,y+40,960,y+90);X.lineTo(950,y+170);X.quadraticCurveTo(540,y+120,130,y+170);X.closePath()},'#d7263d',0);X.clip();
 X.globalAlpha=.25;rr(sw-100,y+20,80,200,0,'#fff',0);X.globalAlpha=1;txt('MEMO NEWS 24',540,y+112,46,'#ffffff',0,'900 ');X.restore();X.restore()}
function newsBug3(t,o={}){X.save();X.setTransform(1,0,0,1,0,0);const bl=Math.sin(t*5)>0;rr(160,318,150,62,12,'#d7263d',0);circ(190,349,9,bl?'#fff':'rgba(255,255,255,.35)',0);txt('LIVE',245,350,34,'#fff',0,'900 ');
 rr(740,318,170,62,12,'rgba(5,9,26,.8)',0);txt(o.time||'21:58',825,350,34,'#fff',0,'800 ');X.restore()}
function newsBanner3(head,sub,p,t,o={}){if(p<=0)return;const y=o.y||1150,k=eo(C(p));X.save();X.setTransform(1,0,0,1,0,0);
 X.save();X.beginPath();X.rect(150,y-80,780,80);X.clip();rr(lerp(-200,150,k),y-70,340,66,8,'#d7263d',0);txt(o.tab||'BREAKING NEWS',lerp(-30,320,k),y-37,34,'#fff',0,'900 ');X.restore();
 X.save();X.beginPath();X.rect(150,y,780*k,190);X.clip();rr(150,y,780,118,8,'#ffffff',0);txt(head,540,y+46,o.size||48,'#0b1430',0,'900 ');if(sub)txt(sub,540,y+94,30,'#d7263d',0,'800 ');
 rr(150,y+126,780,58,8,'#0b1430',0);X.beginPath();X.rect(160,y+126,760,58);X.clip();X.font="800 30px 'Inter Display',Inter,'Noto Color Emoji'";
 const tk=o.ticker||'BIRTHDAYS ON TIME ✅   BINS OUT ON THE RIGHT DAY ✅   DENTIST APPOINTMENTS KEPT ✅   MUM CALLED BACK ✅   ';const tw=X.measureText(tk).width;const off=(t*140)%tw;
 X.fillStyle='#ffd23f';X.textAlign='left';X.textBaseline='middle';X.fillText(tk+tk+tk,930-off-tw,y+156);X.restore();X.restore()}
function mic3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);rr(-16,0,32,170,12,'#222630',5);rr(-40,20,80,70,10,'#d7263d',5);txt(o.flag||'M24',0,56,26,'#fff',0,'900 ');
 circ(0,-30,44,'#3a3f4c',6);X.save();X.globalAlpha=.4;for(let k=-2;k<=2;k++)line([[k*14,-66],[k*14,6]],3,'#8a90a0');X.restore();X.restore()}
function newsWallMap(t,p){const g=X.createLinearGradient(0,0,0,470);g.addColorStop(0,'#123a7a');g.addColorStop(1,'#0a1d45');X.fillStyle=g;X.fillRect(0,0,760,470);
 X.save();X.globalAlpha=.15;for(let x=0;x<760;x+=40)line([[x,0],[x,470]],2,'#9fc4ff');for(let y=0;y<470;y+=40)line([[0,y],[760,y]],2,'#9fc4ff');X.restore();
 const gx=380,gy2=270,R=170;glow(gx,gy2,300,'90,170,255',.45);const gg=X.createRadialGradient(gx-60,gy2-60,20,gx,gy2,R);gg.addColorStop(0,'#5fb0ff');gg.addColorStop(1,'#1b4fa8');X.fillStyle=gg;X.beginPath();X.arc(gx,gy2,R,0,7);X.fill();
 X.save();X.beginPath();X.arc(gx,gy2,R,0,7);X.clip();const rot=(t*30)%340;X.fillStyle='#3fbf7a';
 for(let k=0;k<6;k++){const cx=gx-R+((k*120+rot)%680)-170,cy=gy2-90+rnd(k+2)*170;X.beginPath();X.ellipse(cx,cy,50+rnd(k)*40,30+rnd(k+1)*40,rnd(k+3),0,7);X.fill()}
 X.strokeStyle='rgba(255,255,255,.35)';X.lineWidth=3;for(let k=-2;k<=2;k++){X.beginPath();X.ellipse(gx,gy2,R*Math.abs(Math.cos(k*.5+t*.3)),R,0,0,7);X.stroke();X.beginPath();X.moveTo(gx-R,gy2+k*60);X.lineTo(gx+R,gy2+k*60);X.stroke()}X.restore();
 X.strokeStyle='#ffffff';X.lineWidth=5;X.beginPath();X.arc(gx,gy2,R,0,7);X.stroke();
 for(let k=0;k<9;k++){const a=C((p*9-k)*1.0),an=k*2.4,px=gx+Math.cos(an)*R*(.3+.6*rnd(k+3)),py=gy2+Math.sin(an)*R*(.3+.6*rnd(k+8));if(a>0){const sc=eo(C(a*2));X.save();X.translate(px,py);X.scale(sc,sc);glow(0,0,60,'60,255,140',.5*(1-a*.5));circ(0,0,22,'#25d366',4);txt('✓',0,2,26,'#fff',0,'900 ');X.restore()}}
 txt('BREAKING',380,60,54,'#ffffff',0,'900 ');}

// ---------- craft ladder 2026-12-03 08:00: refillable advent-calendar kit (example pipeline/examples/teabag_kinetic/) ----------
// feltCal3(x,y,s,{t,fill:n,open:[n...],tea:n,hi:n,glow,choc:n,chocP}) = felt advent calendar hanging from a wooden dowel (origin = dowel centre),
//   6x4 numbered pockets; pockets with number <= fill (and > max(open)) show a gold coin peeking out; open:[] = emptied; tea = the pocket with a teabag tag;
//   hi = pulse ring on one pocket; choc/chocP = a coin rising out of pocket choc (0..1). feltCalPos(x,y,s,n) -> world [x,y] of pocket n's mouth.
function feltCalPos(x,y,s,n){const c=(n-1)%6,r=Math.floor((n-1)/6);return[x+(-215+c*86)*s,y+(70+r*96)*s]}
function chocCoin3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);circ(0,0,26,'#f2c230',5);circ(0,0,17,null,3);X.fillStyle='rgba(255,255,255,.55)';X.beginPath();X.ellipse(-8,-9,8,4,-.6,0,7);X.fill();txt('★',0,8,20,'#b8860b',0);X.restore()}
function teabag3(x,y,s=1,o={}){const t=o.t||0,sw=Math.sin(t*(o.sp||3.2))*(o.swing??.25);X.save();X.translate(x,y);X.scale(s,s);X.rotate(sw);
 X.strokeStyle='#f4efe4';X.lineWidth=4;X.beginPath();X.moveTo(0,0);X.lineTo(0,110);X.stroke();
 rr(-22,-28,44,30,4,'#e8463c',4);txt('TEA',0,-7,15,'#fff',0,'900 ');
 X.save();X.translate(0,110);rr(-42,0,84,104,10,'#e9dcc0',5);X.fillStyle='rgba(120,80,40,.18)';for(let i=0;i<9;i++)X.fillRect(-34+(i%3)*24,14+Math.floor(i/3)*28,14,10);X.fillStyle='#d8c8a6';X.fillRect(-42,0,84,14);X.restore();X.restore()}
function feltCal3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 X.strokeStyle='#6b4a2a';X.lineWidth=5;X.beginPath();X.moveTo(-250,0);X.lineTo(0,-90);X.lineTo(250,0);X.stroke();circ(0,-92,9,'#c9a24a',4);
 gshadow(0,420,300,.12);
 const sway=Math.sin(t*1.3)*.006;X.rotate(sway);
 path(()=>{X.moveTo(-270,8);X.lineTo(270,8);X.lineTo(270,404);for(let k=0;k<=9;k++){const xx=270-k*60;X.lineTo(xx-30,436);X.lineTo(xx-60,404)}X.closePath()},'#1f6b4a',6);
 X.fillStyle='rgba(255,255,255,.07)';for(let k=0;k<26;k++)X.fillRect(-262+k*21,14,3,388);
 // stitched border
 X.setLineDash([10,9]);X.strokeStyle='#f6e7c8';X.lineWidth=3;X.strokeRect(-252,22,504,372);X.setLineDash([]);
 rr(-296,-12,592,26,13,'#9a6a3a',5);circ(-300,1,16,'#c43b3b',5);circ(300,1,16,'#c43b3b',5);
 const cols=['#d8343f','#f4ead6','#e9a23b','#d8343f','#f4ead6','#3e8fd0'];const open=o.open||[];const mo=open.length?Math.max(...open):0;
 for(let n=1;n<=24;n++){const c=(n-1)%6,r=Math.floor((n-1)/6),px=-215+c*86,py=70+r*96,pc=cols[(n+r)%6];
  const full=n<=(o.fill||0)&&n>mo&&!open.includes(n)&&n!==o.tea;
  if(full&&!(o.choc===n)){chocCoin3(px+(n%2?-8:8),py-6,.78,{rot:n*.7})}
  if(o.choc===n){const k=C(o.chocP||0);chocCoin3(px,py-6-k*70,.9,{rot:k*3})}
  if(o.tea===n){X.strokeStyle='#f4efe4';X.lineWidth=3;X.beginPath();X.moveTo(px+10,py+4);X.quadraticCurveTo(px+22,py+22,px+18,py+40);X.stroke();rr(px+4,py+38,30,22,3,'#e8463c',3)}
  path(()=>{X.moveTo(px-36,py);X.lineTo(px+36,py);X.lineTo(px+32,py+70);X.quadraticCurveTo(px,py+80,px-32,py+70);X.closePath()},pc,4);
  X.fillStyle='rgba(0,0,0,.1)';X.fillRect(px-36,py,72,8);
  const dk=pc==='#f4ead6';txt(String(n),px,py+52,30,dk?'#c43b3b':'#fff',0,'900 ');
  if(open.includes(n)){X.fillStyle='rgba(0,0,0,.35)';X.beginPath();X.ellipse(px,py+2,30,6,0,0,7);X.fill()}
  if(o.hi===n){const pu=.5+.5*Math.sin(t*9);X.strokeStyle=`rgba(255,226,80,${.6+.4*pu})`;X.lineWidth=7;X.beginPath();X.roundRect(px-46,py-16,92,104,18);X.stroke();if(o.glow)glow(px,py+36,120,'255,220,120',.35)}}
 X.restore()}
// lounge3(t,{night,dawn,cal:{...feltCal3 opts},tree:1,lampOn}) = festive living room: rose wallpaper (plum at night), garland with bulbs, window right
//   (snowy street + lamp posts), Christmas tree left with blinking lights + presents, floor lamp, frames, sofa at the back, rug; calendar on the wall at (540,520) s .95.
function lounge3(t,o={}){const n=o.night,d=o.dawn,hz=1440;const SG=o.wall==='sage';
 const g=X.createLinearGradient(0,-300,0,hz);g.addColorStop(0,SG?(n?'#1f3a3a':'#c9dcc0'):n?'#3b2a4c':d?'#e8b9b0':'#f0b6aa');g.addColorStop(1,SG?(n?'#142828':'#9fbd98'):n?'#2a1d38':d?'#d4948c':'#dc8f86');X.fillStyle=g;X.fillRect(-3000,-3000,8000,6000);
 X.fillStyle=n?'rgba(255,255,255,.04)':'rgba(255,255,255,.12)';for(let k=-12;k<26;k++){X.fillRect(k*70,-3000,26,6000)}
 for(let k=-8;k<20;k++){X.fillStyle=n?'rgba(255,220,180,.06)':'rgba(255,255,255,.22)';const xx=k*140+35,yy=200+(k%2)*70;X.beginPath();X.moveTo(xx,yy-14);X.lineTo(xx+10,yy);X.lineTo(xx,yy+14);X.lineTo(xx-10,yy);X.fill()}
 // window right
 const wx0=780,wx1=1060,wy0=360,wy1=1000;X.save();X.beginPath();X.rect(wx0,wy0,wx1-wx0,wy1-wy0);X.clip();
 const sg=X.createLinearGradient(0,wy0,0,wy1);if(n){sg.addColorStop(0,'#0e1838');sg.addColorStop(1,'#283a70')}else if(d){sg.addColorStop(0,'#5d74b8');sg.addColorStop(1,'#f3b9a0')}else{sg.addColorStop(0,'#3c4f8c');sg.addColorStop(1,'#8a96c8')}X.fillStyle=sg;X.fillRect(wx0,wy0,wx1-wx0,wy1-wy0);
 pblur(2,()=>{X.fillStyle=n?'#1a2140':'#4a4f78';for(let k=0;k<4;k++){X.beginPath();X.moveTo(wx0-20+k*90,900);X.lineTo(wx0+25+k*90,820-(k%2)*30);X.lineTo(wx0+70+k*90,900);X.fill();X.fillRect(wx0-20+k*90,900,90,120)}
  for(let k=0;k<6;k++){const on=(k*7)%3!==0;X.fillStyle=on?'#ffd27a':'#2a2f50';X.fillRect(wx0+5+k*48,920+(k%2)*30,20,22)}});
 X.fillStyle='#f4f6ff';X.fillRect(wx0,960,wx1-wx0,60);psnow(t,.55,26);
 X.restore();X.lineWidth=20;X.strokeStyle='#fffaf2';X.strokeRect(wx0,wy0,wx1-wx0,wy1-wy0);X.lineWidth=10;X.beginPath();X.moveTo(wx0,680);X.lineTo(wx1,680);X.stroke();
 rr(wx0-30,wy1+6,wx1-wx0+60,26,8,'#fffaf2',5);
 // frames left wall
 rr(150,330,150,120,8,'#c99a52',5);X.fillStyle=n?'#55607a':'#9fd0e0';X.fillRect(164,344,122,92);X.fillStyle='#f6f2e6';X.beginPath();X.moveTo(164,436);X.lineTo(225,370);X.lineTo(286,436);X.fill();
 rr(190,480,90,110,8,'#2f2f3a',5);X.fillStyle='#f4c9a8';X.fillRect(202,492,66,86);circ(235,525,16,'#f6e2cc',3);
 // garland
 X.strokeStyle='#2f7a4a';X.lineWidth=18;X.beginPath();X.moveTo(-100,300);for(let k=0;k<6;k++)X.quadraticCurveTo(k*260+30,380,k*260+160,300);X.stroke();
 const bc=['#ffd23f','#ff5a7a','#7cd0ff','#7cf0a0'];for(let k=0;k<18;k++){const xx=-60+k*80,yy=300+Math.abs(Math.sin((xx+100)/260*Math.PI))*55;const on=.4+.6*(.5+.5*Math.sin(t*3+k*1.9));X.globalAlpha=on;circ(xx,yy+14,10,bc[k%4],3);X.globalAlpha=1;if(n||d)glow(xx,yy+14,40,'255,220,140',.25*on)}
 // floor + skirting + rug
 X.fillStyle=n?'#e8dccb':'#fff6ea';X.fillRect(-3000,hz-26,8000,26);
 const fg=X.createLinearGradient(0,hz,0,2000);fg.addColorStop(0,n?'#5a3d2c':'#b9845a');fg.addColorStop(1,n?'#3a281e':'#8e5f3c');X.fillStyle=fg;X.fillRect(-3000,hz,8000,3000);
 X.strokeStyle='rgba(40,20,5,.2)';X.lineWidth=3;for(let k=-8;k<=8;k++){X.beginPath();X.moveTo(540+k*50,hz);X.lineTo(540+k*240,2000);X.stroke()}
 X.fillStyle=n?'#6b2f3a':'#c94b55';X.beginPath();X.ellipse(540,1740,470,120,0,0,7);X.fill();X.strokeStyle='rgba(255,240,220,.5)';X.lineWidth=6;X.beginPath();X.ellipse(540,1740,420,100,0,0,7);X.stroke();
 // sofa back
 if(o.sofa!==0)psofa(540,1450,.62,n?'#2f5a6b':'#3f8a8a',n?'#24485a':'#2f7272');
 // tree left
 if(o.tree!==0){xtree(120,1450,1.25,t);for(const[px,pw,pc]of[[60,90,'#3e8fd0'],[175,70,'#f2c230'],[110,60,'#d8343f']]){rr(px-pw/2,1450-pw*.8,pw,pw*.8,6,pc,5);X.fillStyle='#fff';X.fillRect(px-5,1450-pw*.8,10,pw*.8)}
  if(n||d)glow(120,1200,260,'255,210,140',.22)}
 // floor lamp right
 X.strokeStyle='#2a2a2a';X.lineWidth=8;X.beginPath();X.moveTo(930,1440);X.lineTo(930,820);X.stroke();rr(880,1430,100,16,8,'#2a2a2a',0);
 path(()=>{X.moveTo(880,830);X.lineTo(980,830);X.lineTo(960,750);X.lineTo(900,750);X.closePath()},'#f6e2b8',5);
 if(n||o.lampOn){glow(930,830,330,'255,200,120',n?.55:.3);X.save();X.globalCompositeOperation='screen';X.globalAlpha=n?.18:.08;X.fillStyle='#ffd9a0';X.beginPath();X.moveTo(885,832);X.lineTo(975,832);X.lineTo(1200,1500);X.lineTo(660,1500);X.fill();X.restore()}
 // calendar
 if(o.cal!==0)feltCal3(540,500,.95,Object.assign({t},o.cal||{}));
 if(n){X.save();X.fillStyle='rgba(20,10,40,.18)';X.fillRect(-3000,-3000,8000,6000);X.restore()}}

// ---- Fish-tank kit (2026-12-03 10:00 FUN FACT octopus, pipeline/examples/octopus_doc/) ----
// fishTank3(x,y,s,{t,murk:0..1,snorkel,eyes,happy,sparkle:0..1,fishX,fishY,flip,lid}) home aquarium on a wooden cabinet; (x,y) = top of the cabinet (tank bottom).
// murk = algae green (only two eyes show when eyes:1), snorkel = the fish's yellow snorkel pokes out of the surface (sight gag).
function fishTank3(x,y,s=1,o={}){const t=o.t||0,m=C(o.murk||0),W=460,H=300;X.save();X.translate(x,y);X.scale(s,s);
 gshadow(0,236,300,.3);rr(-250,0,500,236,14,'#7a5236',7);rr(-230,26,220,190,10,'#8d6242',5);rr(10,26,220,190,10,'#8d6242',5);circ(-30,120,9,'#d9b26a',4);circ(30,120,9,'#d9b26a',4);
 const fx=o.fishX!=null?o.fishX:Math.sin(t*.9)*120,fy=o.fishY!=null?o.fishY:-165+Math.sin(t*1.7)*12,ff=o.flip!=null?(o.flip?-1:1):(Math.cos(t*.9)>0?1:-1);
 X.save();X.beginPath();X.roundRect(-W/2,-H,W,H,14);X.clip();
 const wg=X.createLinearGradient(0,-H,0,0);wg.addColorStop(0,hexmix('#8fe0f5','#6f8f2a',m));wg.addColorStop(1,hexmix('#2f8fc0','#34501a',m));X.fillStyle=wg;X.fillRect(-W/2,-H,W,H);
 X.globalCompositeOperation='lighter';for(let i=0;i<3;i++){const rx=-180+i*150+Math.sin(t*.6+i)*20;X.fillStyle=`rgba(200,250,255,${.12*(1-m)})`;X.beginPath();X.moveTo(rx,-H);X.lineTo(rx+40,-H);X.lineTo(rx+110,0);X.lineTo(rx+40,0);X.fill()}X.globalCompositeOperation='source-over';
 for(let i=0;i<42;i++)circ(-W/2+6+i*11.2,-12+(i%3)*5,9,['#f2c94c','#e86a5a','#6fcf97','#f7f1e3'][i%4],0);
 for(let i=0;i<5;i++){const px=-195+i*92;X.strokeStyle=i%2?'#2f9e5a':'#41b56b';X.lineWidth=13;X.lineCap='round';X.beginPath();X.moveTo(px,-12);for(let j=1;j<=5;j++)X.lineTo(px+Math.sin(t*1.5+i+j*.7)*11*j/3,-12-j*(28+i%3*6));X.stroke()}
 rr(110,-125,96,114,6,'#c4ae90',5);for(let k=0;k<3;k++)rr(110+k*37,-148,22,26,3,'#c4ae90',4);rr(142,-62,32,52,14,'#3a2a1a',0);
 for(let i=0;i<6;i++){const by=-((t*70+i*55)%H);circ(-150+(i%2)*14+Math.sin(t*3+i)*5,by,5+(i%3)*2,'rgba(255,255,255,.55)',2)}
 // the fish 'Captain' (orange, white stripes)
 X.save();X.translate(fx,fy);X.scale(ff,1);const wag=Math.sin(t*9)*.3;
 X.save();X.translate(-44,0);X.rotate(wag);path(()=>{X.moveTo(0,0);X.lineTo(-42,-32);X.quadraticCurveTo(-30,0,-42,32);X.closePath()},'#ff7b2e',6);X.restore();
 path(()=>{X.moveTo(-14,-28);X.quadraticCurveTo(4,-60,26,-26)},'#ff7b2e',5);ell(0,0,54,35,'#ff8c38',6);rr(-20,-31,11,62,5,'#fff',0);rr(8,-33,9,66,5,'#fff',0);
 circ(28,-9,13,'#fff',4);circ(31,-9,6,'#111',0);if(o.happy)path(()=>X.arc(38,10,9,.2,Math.PI-.2),null,4);else path(()=>{X.moveTo(32,15);X.lineTo(46,12)},null,4);
 if(o.snorkel){rr(16,-24,30,28,9,'rgba(190,235,255,.75)',4)}
 X.restore();
 if(m>0){X.fillStyle=`rgba(64,104,26,${.9*m})`;X.fillRect(-W/2,-H,W,H);for(let i=0;i<34;i++)circ(-W/2+(i*53)%W,-H+((i*97+t*6)%H),6+(i%4)*4,`rgba(34,70,14,${.55*m})`,0);
  for(let i=0;i<10;i++)ell(-W/2+(i*47)%W,-H+30+(i*61)%(H-40),22,9,`rgba(120,160,40,${.5*m})`,0,i);
  if(o.eyes){const ex=fx+ff*28;circ(ex,fy-9,15,'#fff',4);circ(ex+ff*3,fy-9,7,'#111',0)}}
 X.fillStyle='rgba(255,255,255,.2)';X.fillRect(-W/2,-H,W,24);
 X.restore();
 if(o.snorkel){const sx=fx+ff*12,top=-H-50;X.strokeStyle=O;X.lineWidth=17;X.lineCap='round';X.beginPath();X.moveTo(sx,Math.min(fy-20,-H+60));X.lineTo(sx,top);X.lineTo(sx+ff*22,top-14);X.stroke();X.strokeStyle='#ffd23f';X.lineWidth=10;X.stroke();
  for(let k=0;k<3;k++){const ph=(t*1.6+k/3)%1;circ(sx+ff*26+ph*10,top-24-ph*50,4+ph*6,`rgba(255,255,255,${.8*(1-ph)})`,0)}}
 rr(-W/2,-H,W,H,14,null,9);X.fillStyle='rgba(255,255,255,.25)';X.fillRect(-W/2+18,-H+30,10,H-60);
 if(o.lid!==0){rr(20,-H-24,W/2+2,28,8,'#3b3f4a',6);rr(60,-H-14,120,10,4,'#fff6c8',0)}
 if(o.sparkle){const p=o.sparkle;for(let i=0;i<7;i++){const a=(t*2+i)%1,sx=-180+i*60,sy=-60-(i*67)%220;X.save();X.translate(sx,sy);X.rotate(t+i);X.globalAlpha=p*Math.sin(a*Math.PI);X.fillStyle='#fff';X.beginPath();for(let k=0;k<8;k++){const r=k%2?5:18;X.lineTo(Math.cos(k*Math.PI/4)*r,Math.sin(k*Math.PI/4)*r)}X.fill();X.restore()}}
 X.restore()}
// fishNet3(x,y,s,{rot}) aquarium net (draw in holdR); bucket3(x,y,s,{murk}) bucket of tank water
function fishNet3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);rr(-6,-10,12,190,6,'#3fa0d8',5);X.save();X.translate(0,180);ell(0,40,46,44,'rgba(255,255,255,.35)',6);X.strokeStyle='rgba(30,40,60,.5)';X.lineWidth=2;for(let k=-3;k<=3;k++){X.beginPath();X.moveTo(k*12,4);X.lineTo(k*12,80);X.stroke()}X.restore();X.restore()}
function bucket3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);gshadow(0,0,90,.25);path(()=>{X.moveTo(-70,-120);X.lineTo(70,-120);X.lineTo(55,0);X.lineTo(-55,0);X.closePath()},'#e8505b',7);ell(0,-120,70,16,o.murk?'#5c7a2a':'#7fd6f0',6);path(()=>{X.moveTo(-66,-118);X.quadraticCurveTo(0,-210,66,-118)},null,6);X.restore()}
// ===== craft ladder 2026-12-03 13:00 WHAT IS MEMOPAI (REWIND explainer, example pipeline/examples/duck_rewind/) =====
// stairHall3(t,{water:0..1 flood, flow:+1 down / -1 rewind (water runs back up), night, calm}) hallway with a side-view staircase rising right->left
//  (bottom step nose x 760 at floor y 1600, top landing x 160 at y 880; stairPt3(u) = point on the nose line, u 0 bottom..1 top),
//  banister, open bathroom door with warm light + steam on the landing, framed photos up the wall, coat hooks, radiator, shoe pile, red runner;
//  water spills out of the bathroom, pours over every step nose (animated streaks + splashes) and pools on the floor with ripples
const ST3={x0:760,y0:1600,run:60,rise:72,n:10};
function stairPt3(u){return [lerp(ST3.x0,ST3.x0-ST3.run*ST3.n,u),lerp(ST3.y0,ST3.y0-ST3.rise*ST3.n,u)]}
function stairHall3(t,o={}){const w=C(o.water||0),fl=o.flow==null?1:o.flow,top=ST3.y0-ST3.rise*ST3.n,xl=ST3.x0-ST3.run*ST3.n;
 const g=X.createLinearGradient(0,-300,0,1600);g.addColorStop(0,o.night?'#2f4a5a':'#5f9a94');g.addColorStop(1,o.night?'#25394a':'#4c827d');X.fillStyle=g;X.fillRect(-2000,-2000,5200,3700);
 X.fillStyle='rgba(255,255,255,.06)';for(let k=-30;k<60;k++)X.fillRect(k*44,-2000,10,3200);
 X.fillStyle='#e9e1cf';X.fillRect(-2000,1180,5200,20);X.fillStyle=o.night?'#2a3e3c':'#3d6b62';X.fillRect(-2000,1200,5200,400);
 for(let k=-20;k<40;k++){X.fillStyle='rgba(0,0,0,.08)';X.fillRect(k*90,1200,4,400)}
 X.fillStyle='#d8c9a8';X.fillRect(-2000,top,xl+2000,14);
 const dx=xl-200,dw=230,dh=420;rr(dx-14,top-dh-14,dw+28,dh+14,6,'#f2ece0',5);
 const dg=X.createLinearGradient(0,top-dh,0,top);dg.addColorStop(0,'#fff3c8');dg.addColorStop(1,'#ffd98a');X.fillStyle=dg;X.fillRect(dx,top-dh,dw,dh);
 X.fillStyle='rgba(120,200,210,.35)';for(let r=0;r<8;r++)for(let c=0;c<5;c++)X.fillRect(dx+6+c*46,top-dh+10+r*46,40,40);
 rr(dx+20,top-150,190,130,30,'#ffffff',5);glow(dx+dw/2,top-dh/2,300,'255,220,140',.45);
 X.fillStyle='#c98f5a';X.beginPath();X.moveTo(dx+dw,top-dh);X.lineTo(dx+dw+70,top-dh+30);X.lineTo(dx+dw+70,top+10);X.lineTo(dx+dw,top);X.closePath();X.fill();X.lineWidth=5;X.strokeStyle='#151515';X.stroke();circ(dx+dw+56,top-dh/2,7,'#e8c060',3);
 for(let k=0;k<6;k++){const u=((t*.25+k/6)%1);X.globalAlpha=(1-u)*.35;X.fillStyle='#ffffff';X.beginPath();X.arc(dx+dw/2+Math.sin(t+k)*30,top-dh+40-u*200,30+u*50,0,7);X.fill()}X.globalAlpha=1;
 [[.3,'#ffb347'],[.55,'#ff8fb1'],[.8,'#8fd3ff']].forEach(([u,c],i)=>{const [px,py]=stairPt3(u);X.save();X.translate(px+40,py-460);X.rotate((i-1)*.04+Math.sin(t*.8+i)*.004);rr(-55,-70,110,140,6,'#3a2a20',5);rr(-42,-57,84,114,3,c,0);circ(0,-10,18,'rgba(255,255,255,.7)',0);rr(-26,18,52,30,10,'rgba(255,255,255,.55)',0);X.restore()});
 rr(870,820,260,16,6,'#8a5a3c',4);[['#d9486a',910],['#2a6fdb',990],['#f2c14e',1070]].forEach(([c,x],i)=>{X.save();X.translate(x,836);X.rotate(Math.sin(t*.9+i)*.03);X.fillStyle=c;X.beginPath();X.moveTo(-34,0);X.lineTo(34,0);X.lineTo(46,230);X.lineTo(-46,230);X.closePath();X.fill();X.lineWidth=5;X.strokeStyle='#151515';X.stroke();X.restore()});
 rr(900,1300,200,170,12,'#e9e6e0',5);for(let k=0;k<6;k++)rr(912+k*31,1312,22,146,8,'#f6f4f0',3);
 const fg=X.createLinearGradient(0,1600,0,2100);fg.addColorStop(0,'#a8744a');fg.addColorStop(1,'#6e4628');X.fillStyle=fg;X.fillRect(-2000,1600,5200,600);
 X.strokeStyle='rgba(50,25,10,.35)';X.lineWidth=4;for(let k=0;k<6;k++){const yy=1630+k*k*14;X.beginPath();X.moveTo(-2000,yy);X.lineTo(3200,yy);X.stroke()}
 X.fillStyle='#b8323a';X.beginPath();X.moveTo(800,1610);X.lineTo(1120,1610);X.lineTo(1220,1990);X.lineTo(720,1990);X.closePath();X.fill();X.fillStyle='rgba(255,220,150,.35)';X.fillRect(760,1700,440,10);X.fillRect(740,1850,470,10);
 [[960,1640,'#2b2b30'],[1010,1655,'#f2f2f2'],[980,1685,'#e85d3a']].forEach(([x,y,c])=>{ell(x,y,38,16,c,4)});
 for(let i=0;i<ST3.n;i++){const xr=ST3.x0-i*ST3.run,yt=ST3.y0-(i+1)*ST3.rise;
  X.fillStyle='#7a4e2e';X.fillRect(xr-ST3.run,yt,ST3.run,ST3.y0-yt);X.fillStyle='#5c3a22';X.fillRect(xr-ST3.run,yt,ST3.run,10);
  X.fillStyle='#2f5f8a';X.fillRect(xr-ST3.run,yt+10,ST3.run,ST3.rise-10);X.fillStyle='rgba(255,255,255,.12)';X.fillRect(xr-ST3.run,yt+16,ST3.run,6)}
 X.fillStyle='#4a2e1a';X.beginPath();X.moveTo(ST3.x0,ST3.y0);X.lineTo(xl,top);X.lineTo(xl-20,top);X.lineTo(xl-20,ST3.y0);X.closePath();X.globalAlpha=.25;X.fill();X.globalAlpha=1;
 for(let i=0;i<ST3.n;i++){const xr=ST3.x0-i*ST3.run-ST3.run*.5,yt=ST3.y0-(i+1)*ST3.rise;X.fillStyle='#f2ece0';X.fillRect(xr-5,yt-250,10,250);X.strokeStyle='rgba(0,0,0,.35)';X.lineWidth=2;X.strokeRect(xr-5,yt-250,10,250)}
 line([[ST3.x0+20,ST3.y0-310],[xl,top-250]],20,'#151515');line([[ST3.x0+20,ST3.y0-310],[xl,top-250]],13,'#9a5f36');
 rr(ST3.x0+2,ST3.y0-330,36,330,8,'#9a5f36',5);circ(ST3.x0+20,ST3.y0-342,22,'#9a5f36',5);
 if(w>0){const A=Math.min(1,w*1.4);X.save();X.globalAlpha=A;
  X.fillStyle='rgba(90,180,240,.75)';X.fillRect(dx,top-10,xl-dx+4,14);
  for(let i=0;i<ST3.n;i++){const xr=ST3.x0-i*ST3.run,yt=ST3.y0-(i+1)*ST3.rise;
   X.fillStyle='rgba(70,165,240,.92)';X.fillRect(xr-ST3.run,yt-20,ST3.run+4,24);X.fillStyle='rgba(255,255,255,.7)';X.fillRect(xr-ST3.run,yt-20,ST3.run+4,4);
   X.fillStyle='rgba(120,200,255,.6)';X.beginPath();X.moveTo(xr-2,yt-18);X.quadraticCurveTo(xr+26,yt+16,xr+20,yt+ST3.rise);X.lineTo(xr-2,yt+ST3.rise);X.closePath();X.fill();
   X.strokeStyle='rgba(255,255,255,.85)';X.lineWidth=3;for(let k=0;k<3;k++){const u=((t*1.6*fl+k/3+i*.13)%1+1)%1;X.beginPath();X.moveTo(xr+2+k*3,yt+u*ST3.rise*.8);X.lineTo(xr+4+k*3,yt+u*ST3.rise*.8+14);X.stroke()}
   for(let k=0;k<2;k++){const ph=((t*2*fl+k*.5+i*.31)%1+1)%1;X.globalAlpha=A*(1-ph);circ(xr+8+(k?14:-10)*ph,yt+ST3.rise-6-ph*18,4+ph*3,'#dff3ff',0)}X.globalAlpha=A}
  const pr=lerp(80,900,w);X.fillStyle='rgba(90,170,235,.55)';X.beginPath();X.ellipse(ST3.x0+40,1640,pr,lerp(14,120,w),0,0,7);X.fill();
  X.strokeStyle='rgba(255,255,255,.6)';X.lineWidth=3;for(let k=0;k<4;k++){const ph=((t*.7*fl+k/4)%1+1)%1;X.globalAlpha=A*(1-ph);X.beginPath();X.ellipse(ST3.x0+30,1640,40+ph*pr*.8,8+ph*lerp(10,90,w),0,0,7);X.stroke()}
  X.restore()}
 if(o.calm){X.save();X.globalAlpha=.10;X.fillStyle='#ffd27a';X.fillRect(-2000,-2000,5200,4200);X.restore()}}
// rubberDuck3(x,y,s,{t,rot,surf (pink board + spray), happy}) yellow rubber duck facing right
function rubberDuck3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 if(o.surf){X.save();X.rotate(-.05);ell(0,24,110,16,'#ff5a7a',5);X.fillStyle='#fff';X.fillRect(-90,20,180,6);X.restore();
  for(let k=0;k<6;k++){const u=((t*2+k/6)%1);X.globalAlpha=1-u;circ(-110-u*60,10-u*40+Math.sin(k)*10,6+u*6,'#dff3ff',0)}X.globalAlpha=1}
 ell(-6,-6,62,40,'#ffd23f',6);circ(34,-56,34,'#ffd23f',6);
 X.fillStyle='#ff8a1f';X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.moveTo(60,-56);X.quadraticCurveTo(96,-48,62,-38);X.closePath();X.fill();X.stroke();
 if(o.happy){X.lineWidth=5;X.beginPath();X.arc(40,-62,8,Math.PI*1.1,Math.PI*1.9);X.stroke()}else{circ(42,-64,7,'#151515',0);circ(44,-66,2.5,'#fff',0)}
 X.fillStyle='#f2b81f';X.beginPath();X.ellipse(-16,-6,30,16,-.3+Math.sin(t*8)*.15,0,7);X.fill();X.lineWidth=4;X.stroke();
 X.fillStyle='rgba(255,255,255,.45)';X.beginPath();X.ellipse(-30,-26,18,8,-.4,0,7);X.fill();X.restore()}
// bathroom3(t,{tap:0..1 running, level:0..1 tub fill (1 = overflowing), steam}) bright tiled bathroom: clawfoot tub (rim y 1330, x 250..830), tap at the left end,
//  foggy round mirror + shelf, night window with moon, towel rail, plant, bath mat
function bathroom3(t,o={}){const lv=C(o.level||0),tap=o.tap||0;
 const g=X.createLinearGradient(0,-300,0,1500);g.addColorStop(0,'#dff2ef');g.addColorStop(1,'#bfe2dc');X.fillStyle=g;X.fillRect(-2000,-2000,5200,3600);
 X.strokeStyle='rgba(120,170,165,.35)';X.lineWidth=3;for(let k=-20;k<40;k++){X.beginPath();X.moveTo(k*80,-2000);X.lineTo(k*80,1500);X.stroke()}for(let k=-20;k<40;k++){X.beginPath();X.moveTo(-2000,k*80);X.lineTo(3200,k*80);X.stroke()}
 X.fillStyle='#2f8f86';X.fillRect(-2000,1120,5200,26);
 rr(700,420,240,300,10,'#f4f4f0',6);const wg=X.createLinearGradient(0,432,0,708);wg.addColorStop(0,'#1d2a5a');wg.addColorStop(1,'#5a5fa0');rr(712,432,216,276,4,wg,0);circ(870,500,26,'#fff3c4',0);for(let k=0;k<7;k++){X.globalAlpha=.5+.5*Math.sin(t*2+k);circ(730+(k*47)%190,560+(k*61)%120,2.5,'#fff',0)}X.globalAlpha=1;X.fillStyle='#f4f4f0';X.fillRect(814,432,10,276);
 rr(170,400,300,380,150,'#cfd8dc',6);X.save();X.beginPath();X.roundRect(184,414,272,352,136);X.clip();X.fillStyle='rgba(255,255,255,.55)';X.fillRect(160,400,320,400);X.fillStyle='rgba(255,255,255,.7)';X.beginPath();X.arc(320,560,60,0,7);X.fill();X.restore();
 rr(180,800,280,18,6,'#f4f4f0',4);rr(220,740,40,60,10,'#ff8fb1',4);rr(280,760,30,40,8,'#8fd3ff',4);
 line([[960,860],[1120,860]],10,'#c0c0c8');X.fillStyle='#ffb347';X.beginPath();X.moveTo(980,860);X.lineTo(1100,860);X.lineTo(1100,1080);X.lineTo(980,1080);X.closePath();X.fill();X.lineWidth=5;X.strokeStyle='#151515';X.stroke();X.fillStyle='rgba(255,255,255,.4)';X.fillRect(980,1040,120,10);
 X.fillStyle='#d8774a';X.beginPath();X.moveTo(40,1150);X.lineTo(130,1150);X.lineTo(118,1250);X.lineTo(52,1250);X.closePath();X.fill();for(let k=0;k<6;k++){X.save();X.translate(85,1150);X.rotate(-1.2+k*.45+Math.sin(t+k)*.05);ell(0,-70,16,70,'#4f9a50',0);X.restore()}
 const fg=X.createLinearGradient(0,1500,0,2000);fg.addColorStop(0,'#e9e3d6');fg.addColorStop(1,'#cfc6b4');X.fillStyle=fg;X.fillRect(-2000,1500,5200,600);
 X.strokeStyle='rgba(0,0,0,.08)';X.lineWidth=3;for(let k=-10;k<20;k++){X.beginPath();X.moveTo(540+k*120,1500);X.lineTo(540+k*220,2000);X.stroke()}
 rr(330,1580,420,70,30,'#ff8fb1',4);
 gshadow(540,1550,360,.3);for(const fx of[320,760]){rr(fx-22,1480,44,80,14,'#e8c060',4)}
 X.fillStyle='#ffffff';X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.moveTo(250,1330);X.lineTo(830,1330);X.quadraticCurveTo(820,1500,700,1510);X.lineTo(380,1510);X.quadraticCurveTo(260,1500,250,1330);X.closePath();X.fill();X.stroke();
 X.fillStyle='rgba(150,190,200,.25)';X.beginPath();X.moveTo(270,1350);X.lineTo(810,1350);X.quadraticCurveTo(800,1420,760,1440);X.lineTo(320,1440);X.quadraticCurveTo(280,1420,270,1350);X.fill();
 if(lv>0){const wy=Math.min(lerp(1360,1318,lv),1330);X.fillStyle='rgba(110,190,240,.85)';X.beginPath();X.ellipse(540,wy,290,lv>.9?22:14,0,0,7);X.fill();
  for(let k=0;k<14;k++){circ(300+k*36+Math.sin(t*2+k)*6,wy-6-((k*13)%14)*lv,8+(k%3)*5*lv,'rgba(255,255,255,.95)',2)}
  if(lv>=1){X.fillStyle='rgba(110,190,240,.7)';X.beginPath();X.moveTo(260,1330);X.quadraticCurveTo(240,1430,236,1520);X.lineTo(262,1520);X.quadraticCurveTo(268,1420,290,1330);X.fill();ell(300,1560,200,24,'rgba(110,190,240,.6)',0)}}
 X.fillStyle='#ffffff';X.fillRect(244,1322,592,14);X.lineWidth=5;X.strokeStyle='#151515';X.strokeRect(244,1322,592,14);
 rr(268,1200,22,130,8,'#c0c0c8',4);rr(268,1196,90,24,10,'#c0c0c8',4);circ(280,1176,18,'#e8e8f0',4);
 if(tap>0){X.save();X.globalAlpha=C(tap*2);X.fillStyle='rgba(160,220,255,.8)';X.fillRect(340,1220,14,110);
  X.strokeStyle='rgba(255,255,255,.9)';X.lineWidth=3;for(let k=0;k<4;k++){const u=(t*2.5+k/4)%1;X.beginPath();X.moveTo(345,1222+u*100);X.lineTo(345,1236+u*100);X.stroke()}
  for(let k=0;k<5;k++){const u=(t*2+k/5)%1;X.globalAlpha=C(tap*2)*(1-u);circ(347+Math.cos(k*1.3)*u*40,1325-u*30,4+u*4,'#dff3ff',0)}X.restore()}
 if(o.steam){for(let k=0;k<7;k++){const u=((t*.25+k/7)%1);X.globalAlpha=(1-u)*.35*o.steam;X.fillStyle='#fff';X.beginPath();X.arc(380+k*60+Math.sin(t+k)*30,1300-u*420,30+u*60,0,7);X.fill()}X.globalAlpha=1}}
// rewindFX3(p,{t,label}) screen-space VHS rewind overlay: blue/red tint, scrolling noise bands, '◀◀ <label>' pill centred at y 760 (p 0..1 strength)
function rewindFX3(p,o={}){if(p<=0)return;const tt=o.t||0;X.save();X.setTransform(1,0,0,1,0,0);
 X.globalAlpha=.22*p;X.fillStyle='#3a8cff';X.fillRect(0,0,1080,1920);
 for(let k=0;k<7;k++){const y=((k*331+tt*1400)%1920);X.globalAlpha=.35*p;X.fillStyle=k%2?'#ffffff':'#c8d8ff';X.fillRect(0,y,1080,6+(k%3)*10);X.globalAlpha=.12*p;X.fillRect(0,y+20,1080,40)}
 X.globalAlpha=C(p*1.5);rr(540-280,700,560,120,60,'rgba(15,20,40,.85)',0);txt('◀◀ '+(o.label||'REWIND'),540,762,56,'#ffffff',0,'900 ');X.restore()}

// ===== craft ladder 2026-12-03 18:00 FUN FACT 2 (pipeline/examples/frozen_silent/): FROSTY GARDEN + WASHING LINE + SILENT-FILM kit =====
// frostGarden3(t,{night,frost,dusk,sun}) back garden: sky (day/dusk/night with stars+moon), neighbours' roofs with chimney smoke, bare trees,
// back of your house on the left (door x≈150, warm window), wooden fence (mid layer, a robin hops on it), lawn that frosts over (frost 0..1).
function frostGarden3(t,o={}){const n=o.night||0,fr=o.frost||0,du=o.dusk||0,hz=1180;
 const top=hexmix(hexmix('#8cc4ee','#f09a6a',du),'#0e1836',n),bot=hexmix(hexmix('#fbe9cf','#ffcf9a',du),'#2b3a66',n);
 const g=X.createLinearGradient(0,-500,0,hz);g.addColorStop(0,top);g.addColorStop(1,bot);X.fillStyle=g;X.fillRect(-2500,-2500,6500,2500+hz+40);
 if(n>.05){X.save();X.globalAlpha=n;for(let k=0;k<70;k++){const tw=.5+.5*Math.sin(t*3+k*1.7);circ((k*173)%1900-420,(k*97)%760-200,2+tw*2.5,'#ffffff',0)}circ(820,90,58,'#fff6d6',0);glow(820,90,240,'255,245,200',.45*n);X.restore()}
 else{const sy=lerp(60,600,du);glow(250,sy,lerp(260,380,du),du>.3?'255,170,110':'255,245,190',.55);circ(250,sy,48,du>.3?'#ffd9a0':'#fffbe0',0)}
 // far roofs + chimney smoke (background life)
 for(let k=-3;k<8;k++){const x=k*240-60,y=760+(k%2)*40,c=hexmix(hexmix('#b9c3d6','#c99a8a',du),'#1c2648',n);X.fillStyle=c;X.fillRect(x,y,220,hz-y);X.fillStyle=hexmix(hexmix('#8a6a66','#7a5050',du),'#141a34',n);X.beginPath();X.moveTo(x-14,y+4);X.lineTo(x+110,y-90);X.lineTo(x+234,y+4);X.fill();
  X.fillStyle=X.fillStyle;X.fillRect(x+150,y-110,26,60);
  for(let j=0;j<4;j++){const a=((t*.35+j*.25+k*.13)%1);X.save();X.globalAlpha=(1-a)*.35;circ(x+163+Math.sin(a*6+k)*18*a,y-120-a*170,14+a*30,n>.5?'#9aa6c8':'#f4f4f8',0);X.restore()}
  if(n>.3&&k%2){X.save();X.globalAlpha=n*.9;rr(x+40,y+60,44,50,4,'#ffd27a',0);glow(x+62,y+85,70,'255,210,120',.3*n);X.restore()}}
 // bare winter trees (mid-far)
 X.save();X.strokeStyle=hexmix(hexmix('#6b5a52','#5a3e3a',du),'#10142a',n);X.lineCap='round';
 const tree=(x,y,s)=>{const br=(x0,y0,a,l,w,d)=>{if(d>5)return;const x1=x0+Math.sin(a)*l,y1=y0-Math.cos(a)*l;X.lineWidth=w;X.beginPath();X.moveTo(x0,y0);X.lineTo(x1,y1);X.stroke();br(x1,y1,a-.42+Math.sin(t*.8+d)*.02,l*.72,w*.66,d+1);br(x1,y1,a+.38,l*.7,w*.66,d+1)};br(x,y,0,150*s,26*s,0)};
 tree(980,1150,1.25);tree(-80,1120,1.0);X.restore();
 // back of your house (left): wall, back door, warm window
 const hw=hexmix(hexmix('#e9d6bd','#e2b48e',du),'#3a3550',n);X.fillStyle=hw;X.fillRect(-500,380,590,hz+400);X.fillStyle='rgba(0,0,0,.06)';for(let r=0;r<20;r++)X.fillRect(-500,400+r*44,590,4);
 rr(-40,900,160,300,10,hexmix('#3f6f8a','#1a2840',n),6);circ(95,1060,9,'#d8b04a',3);
 rr(-200,560,170,170,10,n>.3?'#ffd27a':hexmix('#bfe3ff','#ffcfa0',du),7);line([[-115,560],[-115,730]],6,'#fff');line([[-200,645],[-30,645]],6,'#fff');if(n>.3)glow(-115,645,180,'255,210,120',.35);
 // fence (mid layer) + robin hopping on it
 const fc=hexmix(hexmix('#a0703f','#9a5a3a',du),'#2a2438',n);for(let x=90;x<1700;x+=58){rr(x,960,50,250,6,fc,4);X.save();X.globalAlpha=fr*.85;rr(x+4,958,42,14,6,'#ffffff',0);X.restore()}rr(80,1010,1640,26,4,fc,4);rr(80,1120,1640,26,4,fc,4);
 if(!o.norobin&&n<.5){const hop=Math.abs(Math.sin(t*3.2))*24,rx=560+((t*40)%300);robinMini3(rx,950-hop,1.0)}
 // lawn (frosts over) + sparkle
 const lg=X.createLinearGradient(0,hz,0,2100);lg.addColorStop(0,hexmix(hexmix('#7fb069','#6c9a58',du),'#22344a',n));lg.addColorStop(1,hexmix(hexmix('#4f8a45','#4a7040',du),'#14203a',n));X.fillStyle=lg;X.fillRect(-2500,hz,6500,1500);
 if(fr>0){X.save();X.globalAlpha=fr*.75;X.fillStyle='#eef5ff';X.fillRect(-2500,hz,6500,1500);X.globalAlpha=fr;for(let k=0;k<90;k++){const x=(k*131)%1500-200,y=hz+30+(k*71)%760,tw=Math.sin(t*4+k);if(tw>.6)circ(x,y,3+tw*3,'#ffffff',0);else{X.fillStyle='rgba(180,200,230,.5)';X.fillRect(x,y,14,3)}}X.restore()}
 // flower bed + gnome-free pot (front layer, left/right edges)
 rr(-60,1660,260,120,30,hexmix('#7a4f2c','#2a2030',n),6);for(let k=0;k<4;k++)circ(-20+k*60,1650,26,fr>.5?'#e8eef8':hexmix('#4e9a4a','#203030',n),5)}
function robinMini3(x,y,s){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle='#6a4a32';X.beginPath();X.ellipse(0,0,26,20,0,0,7);X.fill();X.fillStyle='#e8642c';X.beginPath();X.ellipse(10,4,14,12,0,0,7);X.fill();circ(18,-12,13,'#6a4a32',0);circ(22,-14,3,'#111',0);X.fillStyle='#d8a030';X.beginPath();X.moveTo(30,-12);X.lineTo(40,-9);X.lineTo(30,-7);X.fill();X.strokeStyle='#3a2a1a';X.lineWidth=3;X.beginPath();X.moveTo(-4,18);X.lineTo(-6,30);X.moveTo(6,18);X.lineTo(6,30);X.stroke();X.fillStyle='#5a3a26';X.beginPath();X.moveTo(-24,-2);X.lineTo(-44,-10);X.lineTo(-40,6);X.fill();X.restore()}
// breath3(x,y,t): little puffs of breath in the cold (put at a mouth)
function breath3(x,y,t,dir=1){for(let j=0;j<3;j++){const a=((t*.9+j/3)%1);X.save();X.globalAlpha=(1-a)*.55;circ(x+dir*a*70,y-a*30,10+a*26,'#ffffff',0);X.restore()}}
// washing line: two T-posts at x0/x1, sagging line at y; items:[{k:'shirt'|'sock'|'towel'|'jeans',x,col}], frozen 0..1 (stiff + frost), empty 1 = pegs only
function washLine3(t,o={}){const x0=o.x0??150,x1=o.x1??930,y=o.y??620,sag=o.sag??60,fz=o.frozen||0;
 for(const px of[x0,x1]){rr(px-10,y-40,20,640,6,'#8a8f98',4);rr(px-70,y-48,140,18,6,'#8a8f98',4)}
 const ly=x=>y+sag*(1-Math.pow((x-(x0+x1)/2)/((x1-x0)/2),2));X.strokeStyle='#e8e8ee';X.lineWidth=5;X.beginPath();for(let x=x0;x<=x1;x+=20)x==x0?X.moveTo(x,ly(x)):X.lineTo(x,ly(x));X.stroke();
 if(fz>0){X.save();X.globalAlpha=fz;for(let x=x0+20;x<x1;x+=34){X.fillStyle='#e8f4ff';X.beginPath();X.moveTo(x-4,ly(x)+2);X.lineTo(x,ly(x)+12+(x%3)*6);X.lineTo(x+4,ly(x)+2);X.fill()}X.restore()}
 for(const it of(o.items||[])){if(o.empty){peg3(it.x,ly(it.x));continue}const yy=ly(it.x),sw=Math.sin(t*2.2+it.x*.01)*.08*(1-fz)*(o.wind??1);
  if(it.k=='shirt')shirt3(it.x,yy,it.s||1,{col:it.col,frozen:fz,sway:sw});else if(it.k=='sock')sock3(it.x,yy,it.s||1,{col:it.col,frozen:fz,sway:sw});else if(it.k=='towel')towel3(it.x,yy,it.s||1,{col:it.col,frozen:fz,sway:sw});else if(it.k=='jeans')jeans3(it.x,yy,it.s||.6,{frozen:fz,hang:1,sway:sw,t});
  peg3(it.x-30*(it.s||1),yy);peg3(it.x+30*(it.s||1),yy)}}
function peg3(x,y){rr(x-5,y-16,10,30,3,'#f2c94c',3)}
function frost3(w,h,fz,seed=1){if(fz<=0)return;X.save();X.globalAlpha=fz*.75;for(let k=0;k<26;k++){const x=(rnd(k+seed)-.5)*w,y=rnd(k+seed+40)*h;circ(x,y,3+rnd(k+seed+9)*7,'#ffffff',0)}X.restore()}
function shirt3(x,y,s,o={}){const fz=o.frozen||0;X.save();X.translate(x,y);X.scale(s,s);X.rotate(o.sway||0);const a=lerp(.9,0,fz);// arm droop
 X.fillStyle=o.col||'#ff7a5a';X.strokeStyle='#151515';X.lineWidth=7;X.lineJoin='round';X.beginPath();X.moveTo(-60,0);X.lineTo(-60-Math.cos(a)*70,Math.sin(a)*70+10);X.lineTo(-60-Math.cos(a)*70+Math.sin(a)*40,Math.sin(a)*70+10+Math.cos(a)*40);X.lineTo(-58,60);X.lineTo(-58,190);X.lineTo(58,190);X.lineTo(58,60);X.lineTo(60+Math.cos(a)*70-Math.sin(a)*40,Math.sin(a)*70+10+Math.cos(a)*40);X.lineTo(60+Math.cos(a)*70,Math.sin(a)*70+10);X.lineTo(60,0);X.quadraticCurveTo(0,30,-60,0);X.closePath();X.fill();X.stroke();
 frost3(120,190,fz,3);if(fz>.5){for(let k=0;k<5;k++){X.fillStyle='#e8f4ff';X.beginPath();X.moveTo(-50+k*25,188);X.lineTo(-45+k*25,214+(k%2)*12);X.lineTo(-40+k*25,188);X.fill()}}X.restore()}
function sock3(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);X.rotate(o.sway||0);X.fillStyle=o.col||'#ffd23f';X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.moveTo(-18,0);X.lineTo(18,0);X.lineTo(18,90);X.quadraticCurveTo(18,120,50,122);X.quadraticCurveTo(62,140,40,148);X.lineTo(0,148);X.quadraticCurveTo(-18,140,-18,110);X.closePath();X.fill();X.stroke();frost3(40,140,o.frozen||0,7);X.restore()}
function towel3(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);X.rotate(o.sway||0);rr(-70,-4,140,200,10,o.col||'#5ac8b0',6);X.fillStyle='rgba(255,255,255,.4)';X.fillRect(-70,150,140,14);frost3(140,200,o.frozen||0,11);X.restore()}
// jeans3(x,y,s,{frozen,hang,stand,flop,t}): stand = (x,y) is the hem/feet line and the jeans stand up on their own (frozen solid);
// hang = (x,y) is the waistband on a line; flop = soft jeans dangling from a hand (wobble), use in holdR/holdL
function jeans3(x,y,s,o={}){const fz=o.frozen||0,t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);if(o.sway)X.rotate(o.sway);
 if(o.stand){X.translate(0,-300);X.rotate(Math.sin(t*1.3)*.012)}else if(o.flop){X.rotate(Math.sin(t*7)*.18)}
 X.lineJoin='round';const W=o.flop?Math.sin(t*9)*14:0;
 X.fillStyle='#3d6fb8';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-76,0);X.lineTo(76,0);X.lineTo(86+W,300);X.lineTo(14+W,300);X.lineTo(0,80);X.lineTo(-14-W,300);X.lineTo(-86-W,300);X.closePath();X.fill();X.stroke();
 rr(-80,-8,160,26,6,'#2f5a98',6);for(const bx of[-50,0,50])rr(bx-5,-10,10,30,3,'#2f5a98',3);circ(0,5,6,'#e0b040',2);
 X.strokeStyle='#e0b040';X.lineWidth=3;X.setLineDash([8,6]);X.beginPath();X.moveTo(0,20);X.lineTo(0,74);X.moveTo(-70,24);X.quadraticCurveTo(-40,60,-28,22);X.moveTo(70,24);X.quadraticCurveTo(40,60,28,22);X.stroke();X.setLineDash([]);
 rr(-88-W,276,74,24,4,'#5a8ad0',5);rr(14+W,276,74,24,4,'#5a8ad0',5);
 if(fz>0){frost3(160,300,fz,21);X.save();X.globalAlpha=fz;X.strokeStyle='#ffffff';X.lineWidth=6;X.beginPath();X.moveTo(-76,0);X.lineTo(-86,300);X.moveTo(76,0);X.lineTo(86,300);X.stroke();
  for(let k=0;k<6;k++){const hx=k<3?-80+k*22:22+(k-3)*22;X.fillStyle='#e8f4ff';X.beginPath();X.moveTo(hx,300);X.lineTo(hx+6,326+(k%2)*14);X.lineTo(hx+12,300);X.fill()}X.restore()}
 X.restore()}
// old 1905 porch (draw it in colour, then silentFilm3 on top): clapboard house, door (open 0..1), lamp-lit window, porch rail (top y=railY), steps, picket fence, gas lamp
function oldPorch3(t,o={}){const n=o.night??1,fr=o.frost||0,railY=o.railY||1150;
 const g=X.createLinearGradient(0,-400,0,1300);g.addColorStop(0,hexmix('#9ac0e0','#18203a',n));g.addColorStop(1,hexmix('#f6e2c0','#3a3e5a',n));X.fillStyle=g;X.fillRect(-2500,-2500,6500,4000);
 if(n>.4){X.save();X.globalAlpha=n;for(let k=0;k<40;k++)circ((k*173)%1500-200,(k*91)%420-120,2+(k%3),'#fff',0);circ(860,40,50,'#fff6d6',0);X.restore()}
 // house front: clapboard
 X.fillStyle='#d8c8a8';X.fillRect(-300,200,1700,1100);X.strokeStyle='rgba(60,40,20,.35)';X.lineWidth=4;for(let y=220;y<1300;y+=34){X.beginPath();X.moveTo(-300,y);X.lineTo(1400,y);X.stroke()}
 // roof edge + gutter
 X.fillStyle='#5a3e2c';X.beginPath();X.moveTo(-320,230);X.lineTo(1420,230);X.lineTo(1300,120);X.lineTo(-200,120);X.fill();
 // window with oil lamp glow + curtain
 rr(640,520,230,280,8,n>.4?'#ffd27a':'#cfe6f6',8);line([[755,520],[755,800]],8,'#fff');line([[640,660],[870,660]],8,'#fff');rr(640,520,60,280,4,'#b0503a',4);if(n>.4)glow(755,660,260,'255,200,110',.45);
 // door
 const dw=200,dop=o.door||0;rr(250,560,dw,520,6,'#3a2414',6);X.save();X.translate(250,560);X.scale(1-dop*.85,1);rr(0,0,dw,520,6,'#7a4a2a',6);rr(30,40,140,180,6,'#6a3e22',4);rr(30,280,140,190,6,'#6a3e22',4);circ(170,280,10,'#d8b04a',3);X.restore();if(dop>.2)glow(300,800,200,'255,200,110',.35*dop);
 // porch floor + rail (cup goes on top at railY)
 rr(-300,1080,1700,40,4,'#7a5a3a',5);X.fillStyle='#8a6a48';X.fillRect(-300,1120,1700,180);for(let x=-280;x<1400;x+=60)rr(x,railY,22,1300-railY,4,'#efe4cc',4);rr(-300,railY-22,1700,30,6,'#f4ead4',6);
 if(fr>0){X.save();X.globalAlpha=fr;rr(-300,railY-30,1700,14,6,'#ffffff',0);X.restore()}
 // steps + yard + picket fence + gas lamp
 X.fillStyle=hexmix('#8a9a6a','#2a3040',n);X.fillRect(-2500,1300,6500,900);if(fr>0){X.save();X.globalAlpha=fr*.7;X.fillStyle='#eef4ff';X.fillRect(-2500,1300,6500,900);X.restore()}
 for(let x=-300;x<1500;x+=70){X.fillStyle='#efe4cc';X.beginPath();X.moveTo(x,1820);X.lineTo(x,1700);X.lineTo(x+20,1676);X.lineTo(x+40,1700);X.lineTo(x+40,1820);X.fill();X.strokeStyle='#4a3a2a';X.lineWidth=4;X.stroke()}
 rr(990,700,22,1100,6,'#2a2a2a',4);rr(960,620,80,100,10,'#2a2a2a',5);rr(972,636,56,70,6,n>.4?'#ffe2a0':'#d8d8c8',0);if(n>.4)glow(1000,670,220,'255,220,150',.5)}
// sodaCup3(x,y,s,{frozen,full}): tin cup with a wooden stirring stick; (x,y)=bottom centre; frozen = frosty rim, ice dome, stick frozen in
function sodaCup3(x,y,s,o={}){const fz=o.frozen||0;X.save();X.translate(x,y);X.scale(s,s);X.save();X.translate(16,-110);X.rotate(.22);rr(-7,-120,14,150,5,'#d8b07a',4);X.restore();
 X.fillStyle='#b8bcc4';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-50,-110);X.lineTo(50,-110);X.lineTo(42,0);X.lineTo(-42,0);X.closePath();X.fill();X.stroke();X.fillStyle='rgba(255,255,255,.35)';X.fillRect(-36,-100,12,92);
 X.fillStyle=fz>.5?'#f2b0c8':'#d8406a';X.beginPath();X.ellipse(0,-108,46,12,0,0,7);X.fill();
 if(fz>0){X.save();X.globalAlpha=fz;X.fillStyle='#ffd0e0';X.beginPath();X.ellipse(0,-112,46,22,0,Math.PI,0);X.fill();frost3(100,110,fz,31);X.restore()}X.restore()}
// popsicle3(x,y,s,{col,rot,shine}): ice pop on a stick, (x,y)=stick bottom
function popsicle3(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);X.rotate(o.rot||0);rr(-9,-90,18,100,6,'#e0b77a',4);
 const c=o.col||'#ff4f7a';rr(-46,-290,92,215,40,c,7);X.save();X.globalAlpha=.45;rr(-30,-270,16,150,8,'#ffffff',0);X.restore();X.fillStyle=c;X.beginPath();X.ellipse(20,-74,10,16,0,0,7);X.fill();X.restore()}
// silentFilm3(t,p): turns everything drawn so far into a 1905 silent movie (desaturate + sepia, flicker, scratches, dust, vignette, sprocket strips); call LAST in the shot
function silentFilm3(t,p=1){if(p<=0)return;X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=C(p);
 X.globalCompositeOperation='saturation';X.fillStyle='#808080';X.fillRect(0,0,1080,1920);
 X.globalCompositeOperation='multiply';X.fillStyle='#e9c995';X.fillRect(0,0,1080,1920);X.globalCompositeOperation='source-over';
 const fi=Math.floor(t*12),f=Math.sin(fi*12.9898)*.5;X.globalAlpha=C(p)*(.05+Math.abs(f)*.08);X.fillStyle=f>0?'#fff4dc':'#1a1206';X.fillRect(0,0,1080,1920);
 X.globalAlpha=C(p)*.5;X.strokeStyle='#2a1a0a';for(let k=0;k<3;k++){const sx=rnd(fi*3+k)*1080;if(rnd(fi+k*5)>.45){X.lineWidth=1+rnd(fi+k)*2;X.beginPath();X.moveTo(sx,0);X.lineTo(sx+(rnd(k+fi*7)-.5)*30,1920);X.stroke()}}
 for(let k=0;k<12;k++){const dx=rnd(fi*5+k)*1080,dy=rnd(fi*7+k*3)*1920;X.fillStyle=k%3?'#2a1a0a':'#fff8e8';X.beginPath();X.arc(dx,dy,1.5+rnd(k+fi)*4,0,7);X.fill()}
 const vg=X.createRadialGradient(540,960,420,540,960,1200);vg.addColorStop(0,'rgba(30,18,6,0)');vg.addColorStop(1,'rgba(30,18,6,.85)');X.globalAlpha=C(p);X.fillStyle=vg;X.fillRect(0,0,1080,1920);
 X.fillStyle='#120c06';X.fillRect(0,0,66,1920);X.fillRect(1014,0,66,1920);const off=(t*480)%120;X.fillStyle='#d8cbb0';for(let y=-120+off;y<1920;y+=120){rr(18,y,30,60,8,'#d8cbb0',0);rr(1032,y,30,60,8,'#d8cbb0',0)}X.restore()}
// interTitle3(lines,p,t,{y,big}): silent-movie title card (black, ornate double border, serif); lines[0] drawn big if o.big
function interTitle3(lines,p,t,o={}){if(p<=0)return;X.save();X.setTransform(1,0,0,1,0,0);const k=eo(C(p)),y=o.y||960,fl=1+Math.sin(Math.floor(t*12)*7.1)*.012;
 X.globalAlpha=C(p*2);X.fillStyle='#0d0904';X.fillRect(0,0,1080,1920);X.translate(540,y);X.scale(lerp(.92,1,k)*fl,lerp(.92,1,k)*fl);
 X.strokeStyle='#e8dcc0';X.lineWidth=6;X.strokeRect(-380,-300,760,600);X.lineWidth=2;X.strokeRect(-356,-276,712,552);
 for(const[cx,cy]of[[-356,-276],[356,-276],[-356,276],[356,276]]){X.beginPath();X.arc(cx,cy,18,0,7);X.stroke();X.beginPath();X.arc(cx,cy,8,0,7);X.fillStyle='#e8dcc0';X.fill()}
 X.fillStyle='#f2e8d0';X.textAlign='center';X.textBaseline='middle';let yy=-((lines.length-1)*80)/2-(o.big?40:0);
 lines.forEach((L,i)=>{const big=o.big&&i==0;X.font=(big?'700 150px':'italic 600 58px')+" 'DejaVu Serif',Georgia,serif";X.fillText(L,0,yy);yy+=big?150:80});
 X.globalAlpha=.5;X.lineWidth=2;X.beginPath();X.moveTo(-160,250);X.lineTo(160,250);X.stroke();X.restore()}

// ===== 2026-12-03 19:00 HOW TO START #2 (pipeline/examples/busstart_look3/): 2D sign-up phone kit for look3 =====
// sitePhone3(t,scr,o): OUR OWN mock of the memopai.com flow (screens home/plans/number/pay/done/chat). chat: o.hi, o.msg (0..1 typing) + o.msgText, o.rep + o.repText + o.repY, o.vn voice note.
// stopStrip3(n,label,sec,a): top strip with 4 numbered dots + step words + a running STOPWATCH (sec). stopwatch3(x,y,s,sec,{run}) standalone prop.
if(typeof spring==='undefined'){var spring=k=>1-Math.cos(k*Math.PI*2.5)*Math.exp(-k*5)}
function tapAt(x,y,p){if(p<=0||p>=1)return;X.save();X.globalAlpha=1-p;X.strokeStyle='rgba(37,211,102,.9)';X.lineWidth=8;X.beginPath();X.arc(x,y,24+p*70,0,7);X.stroke();X.globalAlpha=1;circ(x,y,22*(1-p*.5),'rgba(255,255,255,.75)',0);X.restore()}
// sitePhone3: our own mock of the sign-up flow (not a screenshot), labelled memopai.com. o:{x,y,s,tap:[x,y,p],type:0..1,sel,typed}
function sitePhone3(t,scr,o={}){const cx=o.x||540,cy=o.y||905,s=o.s||1;X.save();X.translate(cx,cy);X.scale(s,s);X.translate(-250,-485);
 X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=50;rr(-14,-14,528,998,70,'#111317',0);X.shadowColor='transparent';rr(0,0,500,970,58,'#ffffff',0);
 X.save();X.beginPath();X.roundRect(0,0,500,970,58);X.clip();
 const G='#25d366',D='#1b1b1f',M='#6b7280';
 if(scr!='chat'){ // browser chrome
  X.fillStyle='#f3f4f6';X.fillRect(0,0,500,130);rr(30,62,440,52,26,'#ffffff',0);txt('🔒 memopai.com',250,89,26,D,0,'700 ');
 }
 if(scr=='home'){const g=X.createLinearGradient(0,130,0,970);g.addColorStop(0,'#f0fdf4');g.addColorStop(1,'#ffffff');X.fillStyle=g;X.fillRect(0,130,500,840);
  avatar(250,300,92,6);txt('Memopai',250,440,52,D,0,'900 ');txt('Your reminder friend',250,505,32,M,0,'700 ');txt('in WhatsApp 💬',250,548,32,M,0,'700 ');
  [['🗣️ Text or voice note',640],['🔁 Repeats if you want',700],['👵 Reminds others too',760]].forEach(([s_,y])=>txt(s_,250,y,28,D,0,'700 '));
  const pr=o.press||0;rr(70,830-pr*4,360,96,48,G,0);txt('Start now',250,880-pr*4,40,'#fff',0,'900 ')}
 if(scr=='plans'){X.fillStyle='#fff';X.fillRect(0,130,500,840);txt('Choose your plan',250,210,40,D,0,'900 ');
  [['Monthly','€3.99','/ month',300],['Yearly','€32','/ year',560]].forEach(([n,p,u,y],i)=>{const sel=o.sel===i;X.lineWidth=6;rr(40,y,420,220,32,sel?'#ecfdf3':'#f9fafb',0);X.strokeStyle=sel?G:'#e5e7eb';X.beginPath();X.roundRect(40,y,420,220,32);X.stroke();
   txt(n,80,y+56,34,M,0,'800 ','left');txt(p,80,y+128,70,D,0,'900 ','left');txt(u,80+X.measureText(p).width+16,y+138,30,M,0,'700 ','left');if(sel){circ(410,y+56,22,G,0);txt('✓',410,y+58,28,'#fff',0,'900 ')}});
  txt('Cancel anytime',250,850,28,M,0,'700 ')}
 if(scr=='number'){X.fillStyle='#fff';X.fillRect(0,130,500,840);txt('Your WhatsApp number',250,240,36,D,0,'900 ');
  rr(40,300,420,100,24,'#f9fafb',0);X.strokeStyle=G;X.lineWidth=5;X.beginPath();X.roundRect(40,300,420,100,24);X.stroke();
  const full='+385 91 ••• ••••',n=Math.floor(full.length*C(o.type||0));txt(full.slice(0,n)+(Math.sin(t*8)>0?'|':''),70,352,40,D,0,'800 ','left');
  txt('Monthly · €3.99 / month',250,470,28,M,0,'700 ');const pr=o.press||0;rr(50,560-pr*4,400,96,48,G,0);txt('Continue to payment',250,610-pr*4,34,'#fff',0,'900 ')}
 if(scr=='pay'){X.fillStyle='#f9fafb';X.fillRect(0,130,500,840);txt('Secure payment',250,220,38,D,0,'900 ');
  rr(40,280,420,260,28,'#ffffff',0);txt('💳  Card',70,330,32,D,0,'800 ','left');rr(70,370,360,64,14,'#f3f4f6',0);txt('••••  ••••  ••••  4242',250,403,28,M,0,'700 ');rr(70,450,170,64,14,'#f3f4f6',0);txt('12 / 29',155,483,28,M,0,'700 ');rr(260,450,170,64,14,'#f3f4f6',0);txt('•••',345,483,28,M,0,'700 ');
  const pr=o.press||0;rr(50,600-pr*4,400,96,48,'#1b1b1f',0);txt('Pay €3.99',250,650-pr*4,38,'#fff',0,'900 ');txt('Cancel anytime',250,750,28,M,0,'700 ')}
 if(scr=='done'){X.fillStyle='#fff';X.fillRect(0,130,500,840);const k=spring(C(o.pop||1));X.save();X.translate(250,330);X.scale(k,k);circ(0,0,90,G,0);txt('✓',0,6,100,'#fff',0,'900 ');X.restore();
  txt("You're all set!",250,500,46,D,0,'900 ');txt('Now say hi in WhatsApp',250,560,30,M,0,'700 ');const pr=o.press||0;rr(70,680-pr*4,360,96,48,G,0);txt('Open WhatsApp',250,730-pr*4,38,'#fff',0,'900 ')}
 if(scr=='chat'){X.fillStyle='#ece5dd';X.fillRect(0,0,500,970);X.fillStyle='#075e54';X.fillRect(0,0,500,150);avatar(80,100,34,4);txt('Memopai',130,86,34,'#fff',0,'800 ','left');txt('online',130,122,24,'#cfe9e4',0,'600 ','left');
  const B=(y,str,me,a,w=330)=>{if(a<=0)return;X.save();X.globalAlpha=C(a);X.font="600 30px Inter,'Noto Color Emoji'";const lines=wrapT(str,w-40,X.font);const h=lines.length*40+34;const bx=me?470-w:30;rr(bx,y,w,h,22,me?'#dcf8c6':'#ffffff',0);lines.forEach((l,i)=>txt(l,bx+20,y+36+i*40,30,D,0,'600 ','left'));X.restore();return h};
  B(200,'hi 👋',1,o.hi||0,140);if((o.msg||0)>0){const full=o.msgText||'';const n=Math.max(1,Math.floor(full.length*C(o.msg*1.0)));B(290,full.slice(0,n),1,1,400)}
  if((o.vn||0)>0){X.save();X.globalAlpha=C(o.vn);rr(170,290,300,90,22,'#dcf8c6',0);circ(212,335,22,'#075e54',0);txt('▶',214,337,22,'#fff',0,'900 ');for(let i=0;i<14;i++){const h=8+Math.abs(Math.sin(i*1.7+(o.vnPlay?t*9:0)))*26;rr(246+i*13,335-h/2,7,h,3,'#5b7a5a',0)}txt('0:04',440,362,20,M,0,'700 ','right');X.restore()}
  if((o.rep||0)>0)B(o.repY||410,o.repText||'✅ Got it! Every Sat · 10:00 · Call Mia 📞',0,o.rep,400)}
 X.restore();
 // notch + home bar
 rr(190,14,120,30,15,'#111317',0);rr(180,948,140,8,4,'#d1d5db',0);
 X.restore();
 if(o.tap)tapAt(cx+(o.tap[0]-250)*s,cy+(o.tap[1]-485)*s,o.tap[2])}
function stopwatch3(x,y,s,sec,o={}){X.save();X.translate(x,y);X.scale(s,s);rr(-14,-78,28,22,6,'#2b2f38',0);circ(0,0,62,'#2b2f38',0);circ(0,0,52,'#ffffff',0);
 X.strokeStyle='#ff8a3d';X.lineWidth=10;X.beginPath();X.arc(0,0,40,-Math.PI/2,-Math.PI/2+2*Math.PI*((sec%60)/60));X.stroke();
 const m=Math.floor(sec/60),ss=Math.floor(sec%60);txt(m+':'+String(ss).padStart(2,'0'),0,4,30,'#1b1b1f',0,'900 ');X.restore()}
function stopStrip3(n,label,sec,a=1){if(a<=0)return;X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=C(a);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=20;rr(170,300,740,96,48,'#ffffff',0);X.shadowColor='transparent';
 for(let i=1;i<=4;i++){const x=180+i*58,on=i<=n;circ(x,348,24,on?'#25d366':'#e5e7eb',0);txt(String(i),x,350,28,on?'#ffffff':'#9ca3af',0,'900 ')}
 txt(label,500,350,34,'#1b1b1f',0,'900 ','left');stopwatch3(840,350,.62,sec);X.restore()}

// ===== craft ladder 2026-12-03 22:00 (Christmas wheat kit, example pipeline/examples/wheat_kinetic/) =====
// wheatDish3(x,y,s,{t,grow:0..1,onion:0|1,ribbon:0|1,seeds:0..1,water:0..1,soil:1}): shallow ceramic dish (x,y = rim centre) with
// Christmas wheat that grows from bare seeds (grow 0) to a tall green tuft (grow 1); onion = a sad bunch of shop spring onions instead;
// ribbon = red-white-blue tricolour ribbon tied round the tuft; seeds = seed grains falling in; water = water drops.
function wheatDish3(x,y,s=1,o={}){const t=o.t||0,g=C(o.grow||0);X.save();X.translate(x,y);X.scale(s,s);
 X.save();X.globalAlpha=.22;X.fillStyle='#000';X.beginPath();X.ellipse(0,70,230,34,0,0,7);X.fill();X.restore();
 // dish body
 X.fillStyle='#f4efe6';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-200,0);X.quadraticCurveTo(-190,70,-120,72);X.lineTo(120,72);X.quadraticCurveTo(190,70,200,0);X.closePath();X.fill();X.stroke();
 X.fillStyle='#2e6fb5';for(let k=-3;k<=3;k++){X.beginPath();X.arc(k*50,38,9,0,7);X.fill()}
 // soil / seeds bed
 X.fillStyle=o.onion?'#f4efe6':(o.soil===0?'#e8d9a8':'#d9b45a');X.beginPath();X.ellipse(0,0,200,30,0,0,7);X.fill();X.stroke();
 if(!o.onion){X.fillStyle='#b8862e';for(let k=0;k<70;k++){const a=k*2.399,rr_=Math.sqrt(k/70)*180;X.beginPath();X.ellipse(Math.cos(a)*rr_,Math.sin(a)*rr_*.14,7,4,a,0,7);X.fill()}}
 // blades
 if(g>0&&!o.onion){const n=70;for(let k=0;k<n;k++){const u=(k*.6180339)%1,bx=(u-.5)*330,h=(260+((k*37)%90))*g*(o.ribbon?1:1),sw=Math.sin(t*1.6+k*.7)*14*g;
   X.strokeStyle=k%3?'#4caf50':'#7bd36a';X.lineWidth=7;X.lineCap='round';X.beginPath();X.moveTo(bx,0);X.quadraticCurveTo(bx*0.85+sw*.4,-h*.55,bx*.7+sw,-h);X.stroke()}
  if(o.ribbon&&g>.6){const ry=-110*g;X.fillStyle='#d8262e';X.fillRect(-150,ry-14,300,12);X.fillStyle='#fff';X.fillRect(-150,ry-2,300,12);X.fillStyle='#1f4fa8';X.fillRect(-150,ry+10,300,12);
   X.save();X.translate(0,ry+4);for(const sd of[-1,1]){X.fillStyle='#d8262e';X.beginPath();X.moveTo(0,0);X.quadraticCurveTo(sd*70,-60,sd*80,-10);X.quadraticCurveTo(sd*60,20,0,0);X.fill();X.strokeStyle='#151515';X.lineWidth=4;X.stroke()}circ(0,0,14,'#d8262e',4);X.restore()}}
 // spring onions gag: a shop bunch standing upright, big white bulbs with roots, rubber band, price sticker
 if(o.onion){X.save();X.translate(0,-10);for(let k=0;k<6;k++){const bx=(k-2.5)*30,lean=(k-2.5)*.07+Math.sin(t*1.2+k)*.02;X.save();X.translate(bx,0);X.rotate(lean);
   X.strokeStyle='#4d7a22';X.lineWidth=16;X.lineCap='round';X.beginPath();X.moveTo(0,-60);X.lineTo(k%2?14:-14,-330+(k%3)*30);X.stroke();
   X.strokeStyle='#76a83a';X.lineWidth=6;X.beginPath();X.moveTo(-2,-70);X.lineTo(k%2?10:-12,-300+(k%3)*30);X.stroke();
   X.strokeStyle='#e9e2c8';X.lineWidth=3;for(let q=-2;q<=2;q++){X.beginPath();X.moveTo(q*3,8);X.lineTo(q*8,30);X.stroke()}
   X.fillStyle='#fbf8ef';X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.moveTo(-12,-70);X.quadraticCurveTo(-24,-10,0,8);X.quadraticCurveTo(24,-10,12,-70);X.closePath();X.fill();X.stroke();X.restore()}
  rr(-95,-120,190,22,8,'#c0392b',4);
  X.save();X.translate(110,-170);X.rotate(.2);rr(-62,-32,124,64,14,'#ffd23f',5);txt('€0.99',0,2,30,'#151515',0,'900 ');X.restore();X.restore()}
 // seeds falling / water
 if(o.seeds>0&&o.seeds<1){X.fillStyle='#b8862e';for(let k=0;k<26;k++){const u=(o.seeds*2.2+k/26)%1;X.beginPath();X.ellipse(-40+(k%7)*14+Math.sin(k)*10,-300+u*290,6,4,k,0,7);X.fill()}}
 if(o.water>0&&o.water<1){X.fillStyle='#5ab4ff';for(let k=0;k<14;k++){const u=(o.water*2.6+k/14)%1;X.beginPath();X.ellipse(-60+(k%5)*30,-260+u*250,6,10,0,0,7);X.fill()}}
 X.restore()}
// seedBag3(x,y,s,{open,rot}): small paper bag of wheat seeds 'PŠENICA · WHEAT'
function seedBag3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 X.fillStyle='#e7c98f';X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.moveTo(-70,-90);X.lineTo(70,-90);X.lineTo(80,90);X.lineTo(-80,90);X.closePath();X.fill();X.stroke();
 X.fillStyle='#c9a768';X.fillRect(-70,-90,140,26);X.strokeRect(-70,-90,140,26);
 txt('🌾',0,0,56,'#000',0,'');txt('WHEAT',0,58,24,'#5a3a12',0,'900 ');if(o.open){X.fillStyle='#b8862e';for(let k=0;k<6;k++){X.beginPath();X.ellipse(-30+k*12,-96,6,4,k,0,7);X.fill()}}X.restore()}

// craft ladder 2026-12-04 08:00 (freezer_kinetic): GARAGE kit
// garage3(t,{flick,snow,doorDusk}) family garage at dusk: open up-and-over door onto a snowy dusk street (left, x 120..520), pegboard with tools,
// shelf with paint tins + XMAS box + blinking fairy lights, hanging bike, winter tyre stack, workbench, flickering fluorescent tube, concrete floor (y>1450) with oil stain
function garage3(t,o={}){const fl=o.flick?(Math.sin(t*37)>.93?.55:1):1;
 let g=X.createLinearGradient(0,200,0,1460);g.addColorStop(0,'#3e4a58');g.addColorStop(1,'#5f6d7b');X.fillStyle=g;X.fillRect(-600,-600,2400,2060);
 X.save();X.globalAlpha=.10;X.strokeStyle='#0d1520';X.lineWidth=3;for(let y=200;y<1460;y+=56){X.beginPath();X.moveTo(-600,y);X.lineTo(1800,y);X.stroke();for(let x=-600+((y/56)%2)*60;x<1800;x+=120){X.beginPath();X.moveTo(x,y);X.lineTo(x,y+56);X.stroke()}}X.restore();
 // open garage door -> dusk street
 X.save();X.beginPath();X.rect(110,690,430,760);X.clip();
 g=X.createLinearGradient(0,690,0,1300);g.addColorStop(0,'#1c2a5a');g.addColorStop(.6,'#7a4a8a');g.addColorStop(1,'#f0a060');X.fillStyle=g;X.fillRect(110,690,430,760);
 for(let k=0;k<12;k++){X.globalAlpha=.5+.5*Math.sin(t*2+k);circ(130+rnd(k)*400,710+rnd(k+3)*220,2,'#fff',0)}X.globalAlpha=1;
 const hs=[[100,1180,170,'#2a2f45'],[250,1150,150,'#33395a'],[380,1190,190,'#2a2f45']];for(const[hx,hy,hw,hc]of hs){X.fillStyle=hc;X.beginPath();X.moveTo(hx,hy);X.lineTo(hx+hw/2,hy-80);X.lineTo(hx+hw,hy);X.lineTo(hx+hw,1330);X.lineTo(hx,1330);X.fill();for(let w=0;w<2;w++){X.fillStyle=(Math.sin(t*.7+hx+w)>-.6)?'#ffd27a':'#3a3f5a';X.fillRect(hx+22+w*(hw-70),hy+30,30,36)}}
 glow(250,1190,160,'255,190,110',.35);
 X.fillStyle='#e9eef5';X.fillRect(110,1300,430,40);X.fillStyle='#9aa3ad';X.fillRect(110,1340,430,120);// snowy verge + drive
 X.fillStyle='#1d2030';X.fillRect(470,960,10,360);circ(475,955,16,'#ffe9a8',0);glow(475,960,120,'255,220,140',.5);
 for(let k=0;k<40;k++){const sx=110+((rnd(k)*430+Math.sin(t+k)*20)%430),sy=690+((rnd(k+9)*760+t*(60+rnd(k)*60))%760);circ(sx,sy,2+rnd(k+2)*3,'rgba(255,255,255,.85)',0)}
 X.restore();
 // door frame + rolled-up door panel
 rr(96,676,458,40,6,'#c9ced6',6);for(let i=0;i<3;i++)line([[110,690+i*10],[540,690+i*10]],2,'#8c939c');
 line([[104,716],[104,1460]],14,'#2a323c');line([[546,716],[546,1460]],14,'#2a323c');
 // shelf (top left over the door) with tins, XMAS box, fairy lights
 rr(80,560,520,22,4,'#8a5a34',5);
 rr(110,470,90,90,10,'#d9443a',5);txt('XMAS',155,515,24,'#fff',0);rr(215,500,70,60,8,'#3f7fbf',5);rr(300,488,80,72,8,'#e2c044',5);rr(395,455,150,105,8,'#c7a07a',5);txt('LIGHTS',470,508,24,'#5a3a1a',0,'800 ');
 for(let k=0;k<9;k++){const lx=100+k*58,ly=598+Math.sin(k*1.3)*10;const on=Math.sin(t*3+k*1.7)>-.3;circ(lx,ly,9,on?['#ff5a5a','#ffd23f','#5ad1ff','#7dff8a'][k%4]:'#555',3);if(on)glow(lx,ly,40,'255,220,150',.35)}
 // pegboard + tools (right wall)
 rr(600,560,380,380,10,'#b78d5e',6);X.fillStyle='rgba(60,35,10,.35)';for(let y=590;y<930;y+=30)for(let x=625;x<970;x+=30)X.fillRect(x,y,5,5);
 rr(640,600,26,150,6,'#7a5a3a',4);rr(612,600,82,36,8,'#8a9aa8',4);// hammer
 line([[740,600],[740,760]],14,'#9aa6b2');circ(740,600,22,'#9aa6b2',5);circ(740,600,9,'#b78d5e',0);// wrench
 X.save();X.translate(830,620);X.rotate(.08);rr(0,0,110,180,8,'#c8d0d8',5);rr(-30,-10,50,60,12,'#d9443a',5);for(let i=0;i<9;i++)line([[110,10+i*19],[124,18+i*19]],4,'#8a939c');X.restore();
 txt('🔧',690,860,54,'#000',0);rr(780,830,170,80,12,'#2f8f5a',5);txt('TOOLS',865,870,28,'#fff',0);
 // hanging bike (right) + tyre stack
 X.save();X.globalAlpha=.95;circ(700,1110,85,null,12);circ(900,1110,85,null,12);circ(700,1110,10,'#555',0);circ(900,1110,10,'#555',0);line([[700,1110],[780,1030],[880,1030],[900,1110]],12,'#e2533d');line([[780,1030],[800,1110],[700,1110]],12,'#e2533d');line([[800,1110],[880,1030]],12,'#e2533d');line([[870,1030],[860,990],[890,985]],8,'#222');rr(760,1012,50,16,8,'#222',0);X.restore();
 line([[700,1020],[700,960]],5,'#888');line([[900,1020],[900,960]],5,'#888');
 // floor
 g=X.createLinearGradient(0,1450,0,1960);g.addColorStop(0,'#7c838b');g.addColorStop(1,'#565c63');X.fillStyle=g;X.fillRect(-600,1450,2400,800);
 line([[-600,1452],[1800,1452]],8,'#2a323c');
 X.save();X.globalAlpha=.25;ell(260,1700,170,34,'#20262c',0);X.restore();
 X.save();X.globalAlpha=.12;for(let i=-4;i<10;i++)line([[540+i*40,1452],[540+i*180,1960]],3,'#000');X.restore();
 for(let i=0;i<3;i++){ell(990,1560-i*58,92,34,'#1f2328',7);ell(990,1560-i*58,44,15,'#444b52',4)}
 // fluorescent tube + light cone
 rr(330,230,420,30,14,fl>.9?'#f4fbff':'#9aa6b0',6);line([[400,200],[400,232]],4,'#333');line([[680,200],[680,232]],4,'#333');
 X.save();X.globalAlpha=.16*fl;X.fillStyle='#e8f6ff';X.beginPath();X.moveTo(330,260);X.lineTo(750,260);X.lineTo(1100,1500);X.lineTo(-20,1500);X.fill();X.restore();
 glow(540,250,300,'220,240,255',.5*fl);
 if(o.moth!==0){const mx=540+Math.sin(t*2.3)*120,my=330+Math.sin(t*3.7)*40;circ(mx,my,6,'#c9b48a',0);X.save();X.globalAlpha=.6;ell(mx-7,my-3,8,4,'#e8dcc0',0,Math.sin(t*40));ell(mx+7,my-3,8,4,'#e8dcc0',0,-Math.sin(t*40));X.restore()}
}
// chestFreezer3(x,y,s,{open:0..1,fog:0..1,t,glow}) white chest freezer, (x,y) = centre of the floor line under it; lid hinges at the back and swings up
function chestFreezer3(x,y,s=1,o={}){const t=o.t||0,op=C(o.open||0),W=440,H=300;X.save();X.translate(x,y);X.scale(s,s);
 gshadow(0,0,260,.35);
 // inside (when open): dark icy well
 if(op>0){rr(-W/2+10,-H-70,W-20,74,14,'#0d3a4f',6);glow(0,-H-30,220,'120,220,255',.55*op*(o.glow??1));
  X.save();X.globalAlpha=.8;rr(-W/2+30,-H-58,90,40,10,'#7fd36a',3);rr(-W/2+130,-H-62,80,44,10,'#e9f4ff',3);rr(W/2-130,-H-56,100,36,10,'#ff9a6a',3);X.restore()}
 // body
 rr(-W/2,-H,W,H,22,'#eef3f6',8);rr(-W/2+16,-H+18,W-32,8,4,'#d4dde3',0);
 rr(-W/2+30,-H+60,100,28,10,'#c9d3da',4);txt('❄️',W/2-60,-H+74,36,'#000',0);
 line([[-W/2+20,-24],[W/2-20,-24]],5,'#c9d3da');rr(-W/2+10,-14,40,14,4,'#888',0);rr(W/2-50,-14,40,14,4,'#888',0);
 // lid
 X.save();X.translate(0,-H-4);const ang=-op*1.9;X.save();X.scale(1,Math.cos(Math.min(1.57,op*1.57))*1+0.0001);X.restore();
 if(op<.05){rr(-W/2-6,-30,W+12,40,16,'#f7fafc',8);rr(-60,-6,120,18,8,'#9aa6b0',4)}
 else{const lh=lerp(40,380,C(op*1.2));rr(-W/2-6,-lh-70,W+12,lh,18,'#dfe8ee',8);rr(-W/2+20,-lh-50,W-40,lh-40,14,'#c7d3db',4);}
 X.restore();
 // fog spilling over the front
 const fg=C(o.fog||0);if(fg>0){for(let k=0;k<16;k++){const ph=(t*.35+rnd(k))%1;const fx=-W/2+rnd(k+4)*W+Math.sin(t+k)*20,fy=-H-60+ph*260+Math.max(0,ph-.3)*0;X.save();X.globalAlpha=Math.min(.7,fg*.45)*(1-ph)*(ph<.1?ph*10:1);ell(fx,fy,70+ph*60,34+ph*20,'#eef8ff',0);X.restore()}}
 X.restore()}
// colaBottle3(x,y,s,{frozen:0..1,erupt:0..1,cold:0..1,rot,t}) plastic fizzy-drink bottle, (x,y) = grip point (middle); erupt = brown ice column bursting out of the neck, cap on top
function colaBottle3(x,y,s=1,o={}){const fz=C(o.frozen||0),er=C(o.erupt||0),cd=C(o.cold||0),t=o.t||0;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 const bw=74*(1+fz*.12);const liq=fz>0?hexmix('#4a2412','#8a5a3a',fz*.6):'#4a2412';
 X.save();X.globalAlpha=.92;rr(-bw/2,-80,bw,200,30,liq,7);X.restore();
 X.beginPath();X.moveTo(-bw/2+6,-70);X.quadraticCurveTo(-24,-120,-18,-150);X.lineTo(18,-150);X.quadraticCurveTo(24,-120,bw/2-6,-70);X.closePath();X.fillStyle=liq;X.fill();X.lineWidth=7;X.strokeStyle='#151515';X.stroke();
 rr(-bw/2-2,-20,bw+4,56,8,'#d9443a',6);txt('FIZZ',0,8,26,'#fff',0,'900 ');
 X.save();X.globalAlpha=.35;rr(-bw/2+10,-70,12,180,6,'#fff',0);X.restore();
 if(fz>0){X.save();X.globalAlpha=fz*.7;for(let k=0;k<7;k++){line([[-bw/2+8+rnd(k)*(bw-16),-60+rnd(k+3)*150],[-bw/2+14+rnd(k+1)*(bw-20),-50+rnd(k+5)*150]],3,'#e9f6ff')}X.restore()}
 if(er>0){const hgt=er*170;// ice column
  for(let k=0;k<9;k++){const u=k/8,yy=-150-u*hgt,rad=(18+Math.sin(k*2.1)*6+u*26)*(.6+er*.4);circ(Math.sin(k*1.7)*12*u,yy,rad,k%2?'#7a4a2a':'#9a6a44',5)}
  X.save();X.globalAlpha=.8;for(let k=0;k<6;k++)circ(Math.sin(k*2.9)*28,-150-hgt*rnd(k+11),6,'#f3fbff',0);X.restore();
  X.save();X.translate(10,-150-hgt-30);X.rotate(.5);rr(-22,-14,44,28,6,'#d9443a',6);X.restore();}
 else{rr(-22,-176,44,28,6,'#d9443a',6)}
 if(cd>0){X.save();X.globalAlpha=cd;for(let k=0;k<12;k++){const dy=((t*30+rnd(k)*200)%200)-80;ell(-bw/2+6+rnd(k+2)*(bw-12),dy,4,6,'rgba(220,245,255,.9)',0)}glow(0,0,140,'150,220,255',.25*cd);X.restore()}
 X.restore()}
// pizzaBox3(x,y,s,{n}) stack of n pizza boxes, (x,y) = centre of the stack top
function pizzaBox3(x,y,s=1,o={}){const n=o.n||2;X.save();X.translate(x,y);X.scale(s,s);for(let i=n-1;i>=0;i--){rr(-130,i*34,260,36,6,'#d8b27a',6);line([[-120,i*34+12],[120,i*34+12]],3,'#b48a52')}txt('🍕',0,18,34,'#000',0);rr(40,6,70,22,6,'#d9443a',0);txt('HOT',75,17,16,'#fff',0);X.restore()}

// ---- craft ladder 2026-12-04 10:00 (parrot FUN FACT): parrot3() grey parrot (pet at home AND documentary hero), parrotSay3() squawk bubble, bike3() kid's bike with a flat tyre, pump3() floor pump ----
// parrot3(x,y,s,{t,flip,talk,flap:0..1,bob,look:[x,y],tail,col,fly}) : African grey, feet at (x,y), ~260 px tall at s=1, faces right (flip:1 = left). talk = time -> beak flaps; flap = wing raised; fly:1 = wings out, no feet
function parrot3(x,y,s=1,o={}){const t=o.t||0,fl=o.flip?-1:1,G=o.col||'#9ea4ab',GD='#6c737b',GL='#c9cdd2',RED=o.tail||'#d8262e';
 const bob=o.bob?Math.sin(t*9)*6:Math.sin(t*2.2)*2,fly=o.fly?1:0,fp=C(o.flap||0)+(fly?(Math.sin(t*16)*.5+.5):0);
 X.save();X.translate(x,y);X.scale(fl*s,s);
 if(!fly)gshadow(0,0,60,.22);
 // tail
 X.save();X.translate(-26,-40);X.rotate(.35+Math.sin(t*3)*.04);path(()=>{X.moveTo(-14,0);X.lineTo(-30,78);X.quadraticCurveTo(-8,92,14,80);X.lineTo(14,0);X.closePath()},RED,5);X.restore();
 // far wing when flying
 if(fly){X.save();X.translate(0,-130);X.rotate(-1.2-fp*.8);path(()=>X.ellipse(0,-60,30,74,0,0,7),GD,5);X.restore()}
 // body
 X.save();X.translate(0,bob*.3);ell(0,-84,50,80,G,5,-.22);
 X.save();X.globalAlpha=.55;for(let i=0;i<4;i++)for(let j=0;j<3;j++){path(()=>X.arc(14+j*12-i*4,-120+i*20,9,0,Math.PI),null,3,'#f0f2f4')}X.restore();
 // near wing (flap rotates around the shoulder)
 X.save();X.translate(-4,-132);X.rotate(lerp(.1,-1.5,fp));path(()=>X.ellipse(-8,46,32,66,-.25,0,7),GD,5);
 X.strokeStyle='rgba(255,255,255,.25)';X.lineWidth=3;for(let k=0;k<3;k++){X.beginPath();X.arc(-8,30+k*22,18,.2,2.6);X.stroke()}X.restore();
 // head
 const hx=24+(o.look?o.look[0]*4:0),hy=-176+bob;circ(hx,hy,44,GL,5);
 ell(hx+12,hy-2,24,20,'#f6f6f4',0);const eyeX=hx+14+(o.look?o.look[0]*3:0),eyeY=hy-4+(o.look?o.look[1]*3:0);circ(eyeX,eyeY,11,'#fbf1c4',3);circ(eyeX+2,eyeY,5,'#111',0);circ(eyeX+4,eyeY-3,2,'#fff',0);
 // beak (upper hook + lower mandible that opens when talking)
 const op=o.talk!=null&&o.talk!==false?C(Math.abs(Math.sin((o.talk||t)*13)))*.5:0;
 X.save();X.translate(hx+38,hy+4);X.rotate(op*.5);path(()=>{X.moveTo(0,8);X.quadraticCurveTo(14,10,20,20);X.quadraticCurveTo(8,22,0,16);X.closePath()},'#2a2a2a',4);X.restore();
 path(()=>{X.moveTo(hx+34,hy-14);X.quadraticCurveTo(hx+70,hy-14,hx+64,hy+22);X.quadraticCurveTo(hx+56,hy+8,hx+38,hy+10);X.closePath()},'#1f1f1f',4);
 X.restore();
 // feet
 if(!fly){for(const fx of[-12,16]){line([[fx,-14],[fx,-2]],8,'#3c3c3c');line([[fx-10,0],[fx+12,0]],7,'#3c3c3c')}}
 X.restore();}
// parrotSay3(text,x,y,p,{tx,ty,size,col,bg}) : chunky squawk bubble in WORLD coords, centred at (x,y), tail pointing to (tx,ty) (the beak)
function parrotSay3(text,x,y,p=1,o={}){if(p<=0)return;const k=sp(p*1.4,11,.42),sz=o.size||64;X.save();X.font=`900 ${sz}px 'Inter Display',Inter,'Noto Color Emoji'`;const w=X.measureText(text).width+70,h=sz*1.55;
 X.translate(x,y);X.rotate((o.rot||-.04)+Math.sin((o.t||0)*9)*.02);X.scale(Math.max(0,k),Math.max(0,k));
 const tx=(o.tx??x-40)-x,ty=(o.ty??y+h)-y;path(()=>{X.moveTo(-26,h/2-6);X.lineTo(tx,ty);X.lineTo(26,h/2-6);X.closePath()},o.bg||'#fff',6);
 rr(-w/2,-h/2,w,h,h/2,o.bg||'#fff',7);X.fillStyle=o.bg||'#fff';X.fillRect(-24,h/2-12,48,12);
 X.fillStyle=o.col||'#151515';X.textAlign='center';X.textBaseline='middle';X.fillText(text,0,4);
 for(let i=0;i<3;i++){const a=-2.4+i*.5;line([[Math.cos(a)*(w/2+14),Math.sin(a)*(h/2+14)],[Math.cos(a)*(w/2+40),Math.sin(a)*(h/2+40)]],7,'#151515')}
 X.restore();}
// bike3(x,y,s,{flat:0..1 front tyre,roll:angle,col,rot,basket}) : kid's bike side view, wheels on the ground at y, faces right. returns {bar:[x,y] handlebar top, seat:[x,y]} in world coords
function bike3(x,y,s=1,o={}){const fl=C(o.flat||0),col=o.col||'#2bb3a3',roll=o.roll||0,R=92;
 X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);gshadow(0,0,250,.25);
 const wheel=(cx,cy,flat)=>{const ry=R-38*flat,rx=R+14*flat,cyy=cy+38*flat*.9;
  path(()=>X.ellipse(cx,cyy+ (R-ry)*.1,rx,ry,0,0,7),'#1b1b1b',4);path(()=>X.ellipse(cx,cyy+(R-ry)*.1,rx-16,ry-16,0,0,7),'#dfe3e6',0);
  path(()=>X.arc(cx,cy-4*flat,R-28,0,7),null,5,'#9aa3ab');X.save();X.strokeStyle='#b8c0c7';X.lineWidth=3;for(let k=0;k<12;k++){const a=roll+k*Math.PI/6;X.beginPath();X.moveTo(cx,cy-4*flat);X.lineTo(cx+Math.cos(a)*(R-30),cy-4*flat+Math.sin(a)*(R-30));X.stroke()}X.restore();circ(cx,cy-4*flat,10,'#555',3);
  if(flat>.3){X.save();X.globalAlpha=flat;line([[cx-rx+20,cy+R-6],[cx+rx-20,cy+R-6]],10,'#111');X.restore()}};
 const RH=[-160,-R],FH=[160,-R+22*fl],BB=[-10,-96],ST=[-70,-250],HT=[112,-238];
 wheel(RH[0],RH[1],0);wheel(FH[0],FH[1]+(-22*fl),fl);
 // chain + chainring
 path(()=>{X.moveTo(RH[0],RH[1]-14);X.lineTo(BB[0],BB[1]-22);X.arc(BB[0],BB[1],22,-Math.PI/2,Math.PI/2);X.lineTo(RH[0],RH[1]+14)},null,4,'#444');circ(BB[0],BB[1],24,'#9aa3ab',4);
 // frame tubes
 for(const[a,b]of[[RH,BB],[RH,ST],[BB,ST],[ST,HT],[BB,HT]])line([a,b],18,'#151515');for(const[a,b]of[[RH,BB],[RH,ST],[BB,ST],[ST,HT],[BB,HT]])line([a,b],11,col);
 line([HT,FH],14,'#151515');line([HT,FH],8,'#c9ced3');
 // seat + post
 line([ST,[ST[0]-8,ST[1]-30]],10,'#333');ell(ST[0]-14,ST[1]-38,48,15,'#2a2a2a',4);
 // stem + bars + grips + bell
 const BR=[HT[0]-14,HT[1]-62];line([HT,BR],12,'#333');line([[BR[0]-30,BR[1]+6],[BR[0]+20,BR[1]-4]],12,'#333');rr(BR[0]-56,BR[1]-4,34,20,9,'#e2508a',4);circ(BR[0]+12,BR[1]+18,10,'#ffd23f',3);
 if(o.basket){rr(HT[0]+10,HT[1]-40,90,70,10,'#c98c4a',5);for(let k=0;k<4;k++)line([[HT[0]+22+k*20,HT[1]-36],[HT[0]+22+k*20,HT[1]+26]],3,'#8a5a2a')}
 // pedal
 const pa=roll*.6;line([BB,[BB[0]+Math.cos(pa)*38,BB[1]+Math.sin(pa)*38]],8,'#444');rr(BB[0]+Math.cos(pa)*38-16,BB[1]+Math.sin(pa)*38-6,32,12,4,'#222',2);
 X.restore();const W=(p)=>{const c=Math.cos(o.rot||0),si=Math.sin(o.rot||0);return[x+(p[0]*c-p[1]*si)*s,y+(p[0]*si+p[1]*c)*s]};
 return{bar:W([BR[0]-10,BR[1]-6]),seat:W([ST[0]-14,ST[1]-52]),front:W(FH)};}
// pump3(x,y,s,{p:0..1 stroke,tx,ty}) : floor pump standing at (x,y), handle pushed down by p; hose curves to (tx,ty) (the valve)
function pump3(x,y,s=1,o={}){const p=C(o.p||0);X.save();X.translate(x,y);X.scale(s,s);
 rr(-60,-16,120,22,8,'#2a2a2a',4);rr(-22,-210,44,196,14,'#e53935',5);circ(0,-150,18,'#fff',4);line([[0,-150],[8,-158]],3,'#e53935');
 const hy=-210-lerp(110,10,p);line([[0,-210],[0,hy]],10,'#9aa3ab');rr(-70,hy-16,140,24,12,'#222',4);X.restore();
 if(o.tx!=null){X.save();X.strokeStyle='#1b1b1b';X.lineWidth=9*s;X.lineCap='round';X.beginPath();X.moveTo(x+20*s,y-30*s);X.bezierCurveTo(x+120*s,y+10*s,o.tx-40,o.ty+60,o.tx,o.ty);X.stroke();X.restore()}}

// ===== craft ladder 2026-12-04 13:00 (sourdough kitchen-cam kit, example pipeline/examples/sourdough_cam/) =====
// sourdough3(x,y,s,{t,ooze:0..1,face:'happy'|'mad'|'sleep'|'wide',lid,bubble,flour}) glass starter jar 'Bob': (x,y) = jar bottom centre.
// ooze 0 = calm dough inside; 0.3 = domes over the rim; 1 = a bubbling blob spilling down with two crawling tendrils (reach to the left/right)
function sourdough3(x,y,s=1,o={}){const t=o.t||0,oz=C(o.ooze||0),OUT='#151515',D1='#f1dcae',D2='#d8b77c';X.save();X.translate(x,y);X.scale(s,s);X.lineJoin='round';X.lineCap='round';
 X.save();X.globalAlpha=.22;X.fillStyle='#000';X.beginPath();X.ellipse(0,6,120+oz*90,16,0,0,7);X.fill();X.restore();
 const lvl=lerp(-120,-215,Math.min(1,oz*2+ .25));
 // dough inside the glass
 X.save();X.beginPath();X.roundRect(-88,-230,176,230,26);X.clip();const g=X.createLinearGradient(0,lvl,0,0);g.addColorStop(0,D1);g.addColorStop(1,D2);X.fillStyle=g;X.fillRect(-90,lvl,180,240);
 for(let k=0;k<14;k++){const bx=-70+rnd(k)*140,by=lvl+20+rnd(k+5)*(-lvl-30),br=4+rnd(k+9)*9+Math.sin(t*3+k)*2;X.fillStyle='rgba(255,250,235,.75)';X.beginPath();X.arc(bx,by,br,0,7);X.fill();X.strokeStyle='rgba(150,110,60,.5)';X.lineWidth=2;X.stroke()}
 X.restore();
 // glass
 X.fillStyle='rgba(200,235,255,.18)';X.strokeStyle=OUT;X.lineWidth=7;X.beginPath();X.roundRect(-88,-230,176,230,26);X.fill();X.stroke();
 X.fillStyle='rgba(255,255,255,.45)';X.beginPath();X.roundRect(-70,-205,16,150,8);X.fill();
 // label 'BOB'
 rr(-52,-110,104,48,8,'#fff7e0',4);txt('BOB',0,-85,30,'#7a4a1c',0,'900 ');
 // rim
 rr(-96,-246,192,22,8,'#c9d6de',6);
 // lid (pushed up / tilted when oozing)
 if(o.lid!==0){const lr=oz>.2?-.5*C((oz-.2)/.4):0,ly=-262-oz*120;X.save();X.translate(oz>.2?-60*oz:0,ly);X.rotate(lr);rr(-100,-18,200,34,10,'#e2584a',6);X.restore()}
 // blob over the rim
 if(oz>0||o.dome){const h=lerp(20,150,oz),w=lerp(96,150,oz);X.fillStyle=D1;X.strokeStyle=OUT;X.lineWidth=7;X.beginPath();X.moveTo(-96,-236);
  for(let k=0;k<=12;k++){const a=Math.PI*(1-k/12),wob=Math.sin(t*4+k*1.7)*6*oz;X.lineTo(Math.cos(a)*(w+wob),-236-Math.sin(a)*(h+wob))}X.lineTo(96,-236);X.closePath();X.fill();X.stroke();
  // drips down the glass
  for(const[dx,len]of[[-70,.7],[20,1],[78,.5]]){const L=len*oz*(150+Math.sin(t*2+dx)*12);X.fillStyle=D1;X.beginPath();X.moveTo(dx-16,-240);X.lineTo(dx-14,-240+L);X.arc(dx,-240+L,15,Math.PI,0,true);X.lineTo(dx+16,-240);X.fill();X.stroke();X.fillRect(dx-12,-246,24,14)}
  // crawling tendrils (arms)
  if(oz>.5){const k2=C((oz-.5)/.5);for(const sd of[-1,1]){X.strokeStyle=OUT;X.lineWidth=36;X.beginPath();X.moveTo(sd*100,-280);const ex=sd*(130+k2*170),ey=-200+k2*190+Math.sin(t*3+sd)*12;X.quadraticCurveTo(sd*(170+k2*60),-330,ex,ey);X.stroke();X.strokeStyle=D1;X.lineWidth=24;X.stroke();X.fillStyle=D1;X.beginPath();X.arc(ex,ey,20,0,7);X.fill();X.strokeStyle=OUT;X.lineWidth=6;X.stroke()}}
  // bubbles popping on the blob
  for(let k=0;k<6;k++){const u=(t*.8+k/6)%1;X.globalAlpha=1-u;X.strokeStyle='rgba(120,80,30,.8)';X.lineWidth=3;X.beginPath();X.arc(-60+k*24,-250-h*.5+rnd(k)*30,4+u*10,0,7);X.stroke()}X.globalAlpha=1;
  // face on the blob
  const fy=-236-h*.55,fc=o.face||'wide';
  if(fc==='sleep'){X.strokeStyle=OUT;X.lineWidth=6;for(const ex of[-28,28]){X.beginPath();X.arc(ex,fy,12,.2,Math.PI-.2);X.stroke()}}
  else{for(const ex of[-30,30]){circ(ex,fy,fc==='wide'?19:15,'#fff',5);circ(ex+(fc==='mad'?0:4),fy+3,fc==='wide'?8:7,OUT,0)}
   if(fc==='mad'){X.strokeStyle=OUT;X.lineWidth=7;X.beginPath();X.moveTo(-50,fy-30);X.lineTo(-12,fy-18);X.moveTo(50,fy-30);X.lineTo(12,fy-18);X.stroke()}}
  X.strokeStyle=OUT;X.lineWidth=6;X.beginPath();if(fc==='happy'||fc==='sleep')X.arc(0,fy+22,16,.2,Math.PI-.2);else if(fc==='mad'){X.moveTo(-16,fy+34);X.quadraticCurveTo(0,fy+20,16,fy+34)}else X.ellipse(0,fy+32,12,15,0,0,7);X.stroke()}
 else if(o.face){const fy=lvl+40,fc=o.face;if(fc==='happy'||fc==='sleep'){X.strokeStyle=OUT;X.lineWidth=5;for(const ex of[-24,24]){X.beginPath();X.arc(ex,fy,10,fc==='sleep'?.2:Math.PI+.2,fc==='sleep'?Math.PI-.2:-.2);X.stroke()}X.beginPath();X.arc(0,fy+16,12,.2,Math.PI-.2);X.stroke()}}
 if(o.flour){X.fillStyle='rgba(255,255,255,.85)';for(let k=0;k<10;k++){const u=(t*1.4+k/10)%1;X.beginPath();X.arc(-20+rnd(k)*40,-420+u*200,5,0,7);X.fill()}}
 X.restore()}
// kitchenCam3(t,{time,cam,a}) screen-space night-vision CCTV overlay: green phosphor grade, scanlines, grain, vignette, REC dot + timestamp chip (y 330), corner brackets. a = 0..1 fade.
function kitchenCam3(t,o={}){const a=o.a==null?1:o.a;if(a<=0)return;X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=a;
 X.globalCompositeOperation='multiply';X.fillStyle='rgb(90,210,120)';X.fillRect(0,0,1080,1920);
 X.globalCompositeOperation='screen';X.fillStyle='rgba(20,70,30,.55)';X.fillRect(0,0,1080,1920);
 X.globalCompositeOperation='source-over';X.fillStyle='rgba(0,0,0,.16)';for(let y=(t*90)%6;y<1920;y+=6)X.fillRect(0,y,1080,2);
 for(let k=0;k<260;k++){X.fillStyle=`rgba(220,255,220,${.05+rnd(k+Math.floor(t*24)*7)*.12})`;X.fillRect(rnd(k*3+Math.floor(t*24))*1080,rnd(k*5+Math.floor(t*24)*3)*1920,3,3)}
 const v=X.createRadialGradient(540,960,420,540,960,1150);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,20,0,.75)');X.fillStyle=v;X.fillRect(0,0,1080,1920);
 if(!o.clean){rr(170,300,740,70,35,'rgba(5,25,10,.75)',0);if(Math.sin(t*6)>-.3){circ(215,335,14,'#ff3b4f',0);glow(215,335,40,'255,60,80',.5)}
  txt(o.cam||'CAM 2 · KITCHEN',250,337,34,'#d8ffd8',0,'800 ','left');txt(o.time||'03:12',870,337,34,'#d8ffd8',0,'800 ','right')}
 X.strokeStyle='rgba(220,255,220,.85)';X.lineWidth=7;X.lineCap='round';for(const[bx,by,d,v2]of[[150,420,1,1],[930,420,-1,1],[150,1600,1,-1],[930,1600,-1,-1]]){X.beginPath();X.moveTo(bx,by+v2*60);X.lineTo(bx,by);X.lineTo(bx+d*60,by);X.stroke()}
 X.restore()}
// ===== craft ladder 2026-12-04 18:00 FUN FACT 2: VINTAGE NEWSPAPER look + voucher/lottery props =====
// voucher3(x,y,s,{rot,fold,expired,used,title,val,until}): gift voucher card (ribbon corner, gold border); fold 0..1 squashes it into a folded wedge; expired = red EXPIRED stamp; used = green USED ✓
function voucher3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s*lerp(1,.28,o.fold||0));
 X.globalAlpha=.22;rr(-150,-86,312,186,16,'#000',0);X.globalAlpha=1;rr(-160,-96,320,192,16,'#fff4e6',6);
 X.strokeStyle='#d4a43a';X.lineWidth=5;X.strokeRect(-144,-80,288,160);
 X.fillStyle='#e8507a';X.beginPath();X.moveTo(70,-96);X.lineTo(110,-96);X.lineTo(160,-46);X.lineTo(160,-6);X.closePath();X.fill();
 X.fillStyle='#2a1a12';X.textAlign='center';X.textBaseline='middle';X.font="900 44px Inter,'Noto Color Emoji'";X.fillText(o.title||'SPA DAY 💆',-6,-34);
 X.font="900 54px Inter";X.fillStyle='#c0392b';X.fillText(o.val||'€50',-6,18);X.font="700 22px Inter";X.fillStyle='#7a6050';X.fillText(o.until||'valid until 31 March',-6,60);
 if(o.expired){X.save();X.rotate(-.22);X.globalAlpha=Math.min(1,o.expired);X.strokeStyle='#d62828';X.lineWidth=7;rr(-138,-40,276,80,10,'rgba(255,255,255,0)',0);X.strokeRect(-138,-40,276,80);X.fillStyle='#d62828';X.font="900 56px Inter";X.fillText('EXPIRED',0,4);X.restore()}
 if(o.used){X.save();X.rotate(-.18);X.globalAlpha=Math.min(1,o.used);X.strokeStyle='#1f9a4a';X.lineWidth=7;X.strokeRect(-120,-40,240,80);X.fillStyle='#1f9a4a';X.font="900 54px Inter,'Noto Color Emoji'";X.fillText('USED ✓',0,4);X.restore()}
 X.restore()}
// lottoTicket3(x,y,s,{rot,glow}): lottery ticket (5 numbers + 2 stars, barcode, perforated edge); generic, no brand
function lottoTicket3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);if(o.glow)glow(0,0,320,'255,220,120',o.glow*.5);
 X.globalAlpha=.25;rr(-130,-200,272,412,14,'#000',0);X.globalAlpha=1;rr(-140,-210,280,420,14,'#fffdf4',6);
 X.fillStyle='#f2c230';X.fillRect(-134,-204,268,70);X.fillStyle='#2a1a12';X.font="900 40px Inter";X.textAlign='center';X.textBaseline='middle';X.fillText('JACKPOT',0,-168);
 const N=[7,14,23,38,45];N.forEach((n,i)=>{const cx=-100+i*50,cy=-90;X.beginPath();X.arc(cx,cy,22,0,7);X.fillStyle='#fff';X.fill();X.strokeStyle='#2a1a12';X.lineWidth=3;X.stroke();X.fillStyle='#2a1a12';X.font="800 22px Inter";X.fillText(n,cx,cy+1)});
 for(const[i,n]of[[0,3],[1,9]]){const cx=-30+i*60,cy=-30;X.fillStyle='#f2c230';X.beginPath();for(let k=0;k<10;k++){const a=-Math.PI/2+k*Math.PI/5,r=k%2?11:24;X.lineTo(cx+Math.cos(a)*r,cy+Math.sin(a)*r)}X.closePath();X.fill();X.stroke();X.fillStyle='#2a1a12';X.font="800 16px Inter";X.fillText(n,cx,cy+2)}
 X.fillStyle='#8a7a6a';for(let k=0;k<5;k++)X.fillRect(-110,20+k*22,220-(k%3)*40,8);
 for(let k=0;k<34;k++){X.fillStyle='#151515';X.fillRect(-110+k*6.5,140,k%3?3:5,46)}
 X.fillStyle='#e9e2d0';for(let k=0;k<14;k++){X.beginPath();X.arc(-140,-190+k*28,5,0,7);X.fill()}X.restore()}
// newsPaper3(t,{spin,head:[l1,l2],kick,date,pic:fn,picH,cap,mast,tilt}): full-screen vintage newspaper page (world coords, page 900x1360 centred on 540,1000).
// spin 0..1 = the classic movie spin-in (from tiny + 2 turns to flat); pic(x,y,w,h) draws the photo, turned to halftone newsprint automatically
function newsPaper3(t,o={}){const sp=o.spin==null?1:o.spin,k=eo(C(sp));X.save();X.translate(540,1000);X.rotate((1-k)*Math.PI*4+(o.tilt||-.03));X.scale(lerp(.05,1,k),lerp(.05,1,k));
 X.globalAlpha=.35;rr(-440,-660,900,1360,6,'#000',0);X.globalAlpha=1;
 const pg=X.createLinearGradient(-450,-680,450,680);pg.addColorStop(0,'#f1e7cf');pg.addColorStop(1,'#e2d3b0');X.fillStyle=pg;X.fillRect(-450,-680,900,1360);
 for(let i=0;i<70;i++){X.globalAlpha=.06;X.fillStyle=i%2?'#8a6a3a':'#fff';X.fillRect(-450+rnd(i)*900,-680+rnd(i+9)*1360,2+rnd(i+3)*60,1.5)}X.globalAlpha=1;
 X.fillStyle='#1a1410';X.textAlign='center';X.textBaseline='middle';X.font="900 76px 'DejaVu Serif',Georgia,serif";X.fillText(o.mast||'The Evening Post',0,-600);
 X.fillRect(-410,-552,820,5);X.fillRect(-410,-540,820,2);X.font="italic 600 24px 'DejaVu Serif',Georgia,serif";X.fillText(o.date||'',0,-518);X.fillRect(-410,-498,820,2);
 if(o.kick){X.font="800 34px Inter";X.fillStyle='#b8261e';X.fillText(o.kick,0,-458)}
 X.fillStyle='#1a1410';const H=o.head||[];H.forEach((L,i)=>{X.font="900 "+(L.length>12?84:104)+"px 'DejaVu Serif',Georgia,serif";let w=X.measureText(L).width;X.save();if(w>700)X.scale(700/w,1);X.fillText(L,0,-380+i*104);X.restore()});
 const py=-380+H.length*104-20,ph=o.picH||460;X.save();X.beginPath();X.rect(-410,py,820,ph);X.clip();X.fillStyle='#cfc4ab';X.fillRect(-410,py,820,ph);if(o.pic)o.pic(0,py+ph/2,820,ph);
 X.globalCompositeOperation='saturation';X.fillStyle='#808080';X.fillRect(-410,py,820,ph);X.globalCompositeOperation='multiply';X.fillStyle='#e8dcc0';X.fillRect(-410,py,820,ph);X.globalCompositeOperation='source-over';
 X.fillStyle='rgba(20,14,10,.16)';for(let yy=py;yy<py+ph;yy+=9)for(let xx=-410+((yy/9)%2)*4.5;xx<410;xx+=9){X.beginPath();X.arc(xx,yy,1.6,0,7);X.fill()}X.restore();
 X.strokeStyle='#1a1410';X.lineWidth=3;X.strokeRect(-410,py,820,ph);
 if(o.cap){X.font="italic 600 24px 'DejaVu Serif',Georgia,serif";X.fillStyle='#3a2e24';X.fillText(o.cap,0,py+ph+28)}
 const by=py+ph+60;for(let c=0;c<3;c++)for(let l=0;l<Math.max(0,Math.floor((620-by)/22));l++){X.fillStyle='rgba(40,30,20,.42)';X.fillRect(-410+c*280,by+l*22,(l%7==6?150:256)-rnd(c*40+l)*20,7)}
 X.globalAlpha=.10;X.fillStyle='#000';X.fillRect(-4,-680,8,1360);X.globalAlpha=1;
 const vg=X.createRadialGradient(0,0,300,0,0,900);vg.addColorStop(0,'rgba(90,60,20,0)');vg.addColorStop(1,'rgba(90,60,20,.28)');X.fillStyle=vg;X.fillRect(-450,-680,900,1360);X.restore()}
// newsDesk3(t): the world behind the paper = an old wooden desk under a green banker's lamp, coffee ring, pencil, scattered clippings (fills the frame edges)
function newsDesk3(t){const g=X.createRadialGradient(540,800,100,540,1000,1500);g.addColorStop(0,'#7a5232');g.addColorStop(1,'#2a160a');X.fillStyle=g;X.fillRect(-2000,-2000,5000,6000);
 X.strokeStyle='rgba(30,15,5,.35)';X.lineWidth=3;for(let k=-20;k<60;k++){X.beginPath();X.moveTo(-1000,k*60+Math.sin(k)*20);X.bezierCurveTo(0,k*60+30,1000,k*60-30,2100,k*60+10);X.stroke()}
 for(let i=0;i<6;i++){X.save();X.translate(lerp(-150,1230,rnd(i+70)),lerp(150,1900,rnd(i+80)));X.rotate(rnd(i+90)*1.4-.7);rr(-120,-150,240,300,4,'#e6dcc2',0);X.fillStyle='rgba(40,30,20,.35)';for(let l=0;l<9;l++)X.fillRect(-100,-120+l*28,200-(l%3)*40,8);X.restore()}
 glow(540,500,1100,'255,220,150',.22+Math.sin(t*2)*.01)}

// ---- craft ladder 2026-12-04 22:00 (Forgot it Friday tutu): SATURDAY-MORNING football pitch kit ----
// pitchDay3(t,{frost,sun,goal,parents,cx,cy,z,amp,flags}) bright frosty morning grass pitch: pale winter sky + low sun, far tree line with
//   bare trees + red clubhouse 'FC' with a flag, parents' sideline behind a rail (coffee cups, steam, scarves, one waving), corner flags,
//   goal with net, mowing stripes, frost sparkle, breath puffs; world floor y≈1240 front line, goal at y 1010.
function treeBare3(x,y,s,t){X.save();X.translate(x,y);X.scale(s,s);X.strokeStyle='#5b4a52';X.lineCap='round';
 const br=(l,a,w,d)=>{if(d>4)return;X.lineWidth=w;const ex=Math.sin(a)*l,ey=-Math.cos(a)*l;X.beginPath();X.moveTo(0,0);X.lineTo(ex,ey);X.stroke();X.save();X.translate(ex,ey);br(l*.72,a-.45+Math.sin(t*.8+d)*.03,w*.65,d+1);br(l*.7,a+.4,w*.65,d+1);X.restore()};br(120,0,18,0);X.restore()}
function pitchDay3(t,o={}){X.setTransform(1,0,0,1,0,0);
 const g=X.createLinearGradient(0,0,0,1000);g.addColorStop(0,'#8ec5ff');g.addColorStop(.7,'#d8ecff');g.addColorStop(1,'#fff1d6');X.fillStyle=g;X.fillRect(0,0,1080,1000);
 glow(820,520,360,'255,236,180',.7);circ(820,520,70,'#fff6d8',0);
 for(let i=0;i<4;i++){const cx=((i*330+t*14)%1500)-200;X.fillStyle='rgba(255,255,255,.75)';X.beginPath();X.ellipse(cx,260+i*70,120,30,0,0,7);X.ellipse(cx+70,245+i*70,80,34,0,0,7);X.fill()}
 // birds
 X.strokeStyle='#3a3f55';X.lineWidth=4;for(let k=0;k<4;k++){const bx=((t*60+k*90)%1300)-100,by=330+k*24+Math.sin(t*3+k)*8,f=Math.sin(t*12+k)*10;X.beginPath();X.moveTo(bx-16,by-f);X.quadraticCurveTo(bx-6,by-6,bx,by);X.quadraticCurveTo(bx+6,by-6,bx+16,by-f);X.stroke()}
 cam(o.cx||540,o.cy||1000,o.z||1,t,o.amp??.12);
 ((fn)=>fn())(()=>{X.globalAlpha=.8;X.fillStyle='#9fb6a8';X.beginPath();X.moveTo(-400,900);for(let i=0;i<=20;i++)X.lineTo(-400+i*100,850+Math.sin(i*1.7)*40);X.lineTo(1500,960);X.lineTo(-400,960);X.fill();
  for(let i=0;i<8;i++)treeBare3(-300+i*240+rnd(i)*80,960,.9+rnd(i+5)*.5,t);X.globalAlpha=1});
 // clubhouse
 rr(640,760,330,200,10,'#c8553d',6);X.fillStyle='#8a3a2a';X.beginPath();X.moveTo(620,770);X.lineTo(805,690);X.lineTo(990,770);X.closePath();X.fill();
 for(let k=0;k<3;k++)rr(670+k*95,800,60,56,6,'#ffe6a8',4);rr(840,880,60,80,6,'#5a2a1e',4);txt('FC',805,740,34,'#fff',6);
 line([[980,770],[980,600]],6,'#555');const fw=Math.sin(t*4)*8;X.fillStyle='#2f7de1';X.beginPath();X.moveTo(980,600);X.quadraticCurveTo(1030,610+fw,1070,600+fw*.5);X.lineTo(1066,650+fw*.5);X.quadraticCurveTo(1030,656+fw,980,646);X.fill();
 const tg=X.createLinearGradient(0,950,0,2100);tg.addColorStop(0,o.frost?'#9cc9a2':'#5aa860');tg.addColorStop(.3,'#4f9e55');tg.addColorStop(1,'#3f8a46');X.fillStyle=tg;X.fillRect(-400,950,1900,1300);
 for(let i=0;i<9;i++){X.fillStyle=i%2?'rgba(255,255,255,.07)':'rgba(0,40,0,.05)';const x0=-400+i*210;X.beginPath();X.moveTo(x0,950);X.lineTo(x0+210,950);X.lineTo(x0+210+(x0+105-540)*1.4,2200);X.lineTo(x0+(x0+105-540)*1.4,2200);X.fill()}
 if(o.frost){X.fillStyle='rgba(255,255,255,.8)';for(let k=0;k<60;k++){const fx=rnd(k)*1600-260,fy=980+rnd(k+9)*1000,a=.5+.5*Math.sin(t*5+k);if(a>.8){X.globalAlpha=a;X.fillRect(fx,fy,5,5)}}X.globalAlpha=1}
 // sideline rail + parents
 if(o.parents!==0){line([[-400,958],[1500,958]],8,'#e9edf2');for(let i=-4;i<20;i++)line([[i*90,958],[i*90,1000]],6,'#e9edf2');
  const P=[[60,'#e2508a','bun'],[200,'#ffc531','cap'],[330,'#7bc86c','curl'],[760,'#5ad1ff','beanie'],[880,'#ff7a45','bob'],[1010,'#c4b2ff','afro']];
  for(const[i,[px,pc,ph]]of P.entries()){const bob=Math.sin(t*3+i)*4,wave=(i===3||o.cheer)?Math.sin(t*8+i)*30:0;
   sm(px,1000+bob,.36,{t,hair:ph==='cap'?null:ph,cap:ph==='cap'?'#1f2f4f':null,beanie:ph==='beanie'?'#d23c3c':null,puffer:pc,armR:o.cheer?160+wave:(i===3?150+wave:60),bendR:o.cheer?-20:-80,armL:o.cheer?-160-wave:20,mouth:o.cheer?'grin':(i%2?'smile':'o'),noshadow:1,
    holdR:(i%3===1&&!o.cheer)?(hx,hy)=>{rr(hx-14,hy-30,28,36,6,'#fff',4);X.globalAlpha=.4;circ(hx+Math.sin(t*2+i)*6,hy-50-((t*30)%30),8,'#fff',0);X.globalAlpha=1}:null});
   X.globalAlpha=.35*(.5+.5*Math.sin(t*2+i));circ(px+30,840+bob,12,'#fff',0);X.globalAlpha=1}}
 X.save();X.strokeStyle='rgba(255,255,255,.85)';X.lineWidth=8;X.beginPath();X.moveTo(-400,1010);X.lineTo(1500,1010);X.stroke();X.beginPath();X.moveTo(150,1010);X.lineTo(60,1240);X.lineTo(1020,1240);X.lineTo(930,1010);X.stroke();X.restore();
 if(o.flags!==0)for(const fx of[-120,1200]){line([[fx,1012],[fx,880]],5,'#333');const w2=Math.sin(t*5+fx)*6;X.fillStyle='#ffd23f';X.beginPath();X.moveTo(fx,880);X.lineTo(fx+(fx<540?50:-50),895+w2);X.lineTo(fx,912);X.fill()}
 if(o.goal!==0)goal3d(540,1010,1.0,t,o.net||0);
}
// goal with a net that bulges (net 0..1) when the ball goes in
function goal3d(x,y,s=1,t=0,net=0){X.save();X.translate(x,y);X.scale(s,s);X.save();X.globalAlpha=.45;X.strokeStyle='#fff';X.lineWidth=2;const b=net*40*Math.max(0,Math.sin(net*Math.PI));
 for(let i=-250;i<=250;i+=26){X.beginPath();X.moveTo(i,-300);X.quadraticCurveTo(i*.9,-160-b,i*.86,-20);X.stroke()}for(let j=-300;j<=-20;j+=26){X.beginPath();X.moveTo(-250,j);X.quadraticCurveTo(0,j-b*.6,250,j);X.stroke()}X.restore();
 line([[-260,0],[-260,-320],[260,-320],[260,0]],22,'#151515');line([[-260,0],[-260,-320],[260,-320],[260,0]],12,'#ffffff');X.restore()}
function ballK(x,y,s=1,rot=0){X.save();X.translate(x,y);X.scale(s,s);X.rotate(rot);circ(0,0,34,'#fff',6);
 X.fillStyle='#151515';X.beginPath();for(let k=0;k<5;k++){const a=k*1.2566-1.57;X.lineTo(Math.cos(a)*12,Math.sin(a)*12)}X.closePath();X.fill();
 for(let k=0;k<5;k++){const a=k*1.2566-1.57;line([[Math.cos(a)*12,Math.sin(a)*12],[Math.cos(a)*30,Math.sin(a)*30]],4,'#151515')}X.restore()}
// kitBag3(x,y,s,{t,open,mud,name,rot}) zip-up sports holdall; open = the muddy blue kit pokes out, mud = brown splats + stink cloud
function kitBag3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 X.globalAlpha=.22;X.fillStyle='#000';X.beginPath();X.ellipse(0,6,250,26,0,0,7);X.fill();X.globalAlpha=1;
 line([[-120,-230],[-60,-330],[60,-330],[120,-230]],18,'#151515');line([[-120,-230],[-60,-330],[60,-330],[120,-230]],8,'#2a2a33');
 rr(-240,-240,480,240,90,'#24365a',8);rr(-240,-150,480,40,0,'#2f7de1',0);rr(-90,-210,180,60,14,'#fff',5);txt(o.name||'EMA',0,-178,40,'#24365a',0);
 if(o.open){const k=C(o.open);X.save();X.translate(40,-240);X.rotate(-.3);rr(-110,-120*k,220,150*k,24,'#2f7de1',7);
  if(k>.5){txt('7',0,-50*k,80*k,'#fff',8);X.fillStyle='#6b4a2a';for(let i=0;i<7;i++){X.beginPath();X.arc(-80+rnd(i)*160,-110*k+rnd(i+4)*120*k,10+rnd(i+2)*14,0,7);X.fill()}}X.restore();
  // muddy sock
  X.save();X.translate(-130,-240);X.rotate(-.9);rr(-20,-120*k,40,130*k,18,'#f2f2f2',6);X.fillStyle='#6b4a2a';X.beginPath();X.arc(0,-90*k,16,0,7);X.fill();X.restore()}
 if(o.mud){X.fillStyle='#6b4a2a';for(let i=0;i<9;i++){X.beginPath();X.arc(-200+rnd(i+11)*400,-200+rnd(i+3)*180,8+rnd(i)*16,0,7);X.fill()}}
 X.restore();if(o.mud)stink(x,y-320*s,t,o.mud,s*1.2)}
// hairdryer3(x,y,s,{rot,on,t}) hand-held hairdryer (draw in holdR), on = air lines + wobble
function hairdryer3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 rr(-24,0,48,120,14,'#151515',0);rr(-18,6,36,108,10,'#ff5c8a',0);rr(-60,-60,170,90,40,'#151515',0);rr(-54,-54,158,78,34,'#ff5c8a',0);circ(-40,-15,30,'#151515',0);circ(-40,-15,22,'#ffd1e0',0);rr(104,-46,30,62,8,'#151515',0);
 if(o.on){X.strokeStyle='rgba(255,255,255,.8)';X.lineWidth=6;for(let k=0;k<4;k++){const ph=(t*3+k/4)%1;X.globalAlpha=1-ph;X.beginPath();X.moveTo(140+ph*160,-40+k*18);X.quadraticCurveTo(170+ph*160,-50+k*18+Math.sin(t*20+k)*8,200+ph*160,-40+k*18);X.stroke()}X.globalAlpha=1}
 X.restore()}
// ===== 2026-12-05 08:00 TURKEY/NUGGET kit (example pipeline/examples/nugget_kinetic) =====
// xmasDining3(t,{dusk}) Christmas-Day dining room: bottle-green damask wallpaper, big window onto a snowy daytime street (kids sledging, lit houses), garland with bulbs, framed picture, wall clock 13:00, tree with presents on the right, sideboard + candles. Floor line y≈1460; table goes in front (xmasTable3 at y≈1380).
function xmasDining3(t,o={}){const du=o.dusk?1:0;
 let g=X.createLinearGradient(0,-200,0,1460);g.addColorStop(0,'#1f4a3a');g.addColorStop(1,'#2d6650');X.fillStyle=g;X.fillRect(-600,-600,2400,2060);
 X.save();X.globalAlpha=.16;for(let y=-160;y<1460;y+=110)for(let x=-560+((y/110)%2)*70;x<1800;x+=140){X.fillStyle='#e9c46a';X.beginPath();X.moveTo(x,y-26);X.quadraticCurveTo(x+22,y,x,y+26);X.quadraticCurveTo(x-22,y,x,y-26);X.fill()}X.restore();
 rr(-600,1080,2400,26,4,'#7a4a2a',5);X.fillStyle='#5a2e22';X.fillRect(-600,1106,2400,354);// wainscot
 X.save();X.globalAlpha=.25;for(let x=-560;x<1800;x+=160)rr(x,1140,120,280,10,null,4);X.restore();
 // window
 rr(200,330,520,660,18,'#f4ead8',10);X.save();X.beginPath();X.rect(222,352,476,616);X.clip();
 g=X.createLinearGradient(0,352,0,968);g.addColorStop(0,du?'#2a3570':'#9fd0ff');g.addColorStop(1,du?'#e89a70':'#e8f4ff');X.fillStyle=g;X.fillRect(222,352,476,616);
 for(const[hx,hy,hw,hc]of[[210,760,170,'#c4523f'],[390,730,150,'#3f7fbf'],[540,770,190,'#e2a03a']]){X.fillStyle=hc;X.beginPath();X.moveTo(hx,hy);X.lineTo(hx+hw/2,hy-80);X.lineTo(hx+hw,hy);X.lineTo(hx+hw,980);X.lineTo(hx,980);X.fill();X.fillStyle='#fff';X.beginPath();X.moveTo(hx-6,hy+2);X.lineTo(hx+hw/2,hy-86);X.lineTo(hx+hw+6,hy+2);X.lineTo(hx+hw/2,hy-60);X.fill();for(let w=0;w<2;w++){X.fillStyle=(Math.sin(t*.8+hx+w)>-.5)?'#ffd27a':'#33395a';X.fillRect(hx+24+w*(hw-74),hy+30,26,32)}}
 X.fillStyle='#f6fbff';X.fillRect(222,880,476,100);
 // sledging kid crossing the window
 const sx=222+((t*90)%620)-60;rr(sx-30,868,70,14,6,'#c8323c',4);circ(sx,846,16,'#fff',4);rr(sx-12,852,26,18,6,'#3f7fbf',3);
 for(let k=0;k<36;k++){const fx=222+((rnd(k)*476+Math.sin(t+k)*18)%476),fy=352+((rnd(k+5)*616+t*(50+rnd(k)*50))%616);circ(fx,fy,2+rnd(k+1)*3,'rgba(255,255,255,.9)',0)}
 X.restore();line([[460,352],[460,968]],10,'#f4ead8');line([[222,640],[698,640]],10,'#f4ead8');
 rr(180,980,560,30,8,'#f4ead8',8);
 glow(460,640,420,du?'255,170,110':'210,235,255',.28);
 // curtains
 for(const[cx,f]of[[150,1],[770,-1]]){X.fillStyle='#a8323a';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(cx-60*f,300);X.lineTo(cx+60*f,300);X.quadraticCurveTo(cx+40*f,700,cx+70*f,1060);X.lineTo(cx-60*f,1060);X.closePath();X.fill();X.stroke();for(let i=0;i<3;i++)line([[cx-30*f+i*28*f,320],[cx-20*f+i*30*f,1040]],3,'rgba(0,0,0,.25)')}
 rr(60,286,860,26,12,'#c9a24a',6);
 // garland with bulbs across the top
 X.save();X.strokeStyle='#1d5a32';X.lineWidth=26;X.beginPath();X.moveTo(40,240);X.quadraticCurveTo(460,330,900,240);X.stroke();X.restore();
 for(let k=0;k<12;k++){const u=k/11,lx=lerp(40,900,u),ly=240+Math.sin(u*Math.PI)*45;const on=Math.sin(t*3+k*1.9)>-.3;circ(lx,ly+10,9,on?['#ff5a5a','#ffd23f','#5ad1ff','#ff9be0'][k%4]:'#555',3);if(on)glow(lx,ly+10,36,'255,220,150',.4)}
 // wall clock
 circ(860,520,58,'#f7efe0',7);for(let i=0;i<12;i++){const a=i*Math.PI/6;line([[860+Math.cos(a)*46,520+Math.sin(a)*46],[860+Math.cos(a)*52,520+Math.sin(a)*52]],4,'#151515')}line([[860,520],[860,478]],6,'#151515');line([[860,520],[860+Math.sin(t*.5)*40,520-Math.cos(t*.5)*40]],3,'#c8323c');
 // framed picture
 rr(-60,420,170,210,8,'#c9a24a',7);rr(-44,436,138,178,4,'#9fc4e8',3);ell(25,560,60,30,'#5a8a4a',0);
 // tree on the right
 X.save();X.translate(1010,1460);for(let i=0;i<4;i++){X.fillStyle=['#1d6a3a','#227a42','#2a8a4a','#33994f'][i];X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-170+i*30,-160-i*170);X.lineTo(0,-360-i*170);X.lineTo(170-i*30,-160-i*170);X.closePath();X.fill();X.stroke()}
 for(let k=0;k<14;k++){const bx=(rnd(k)-.5)*240*(1-k/16),by=-220-k*48;circ(bx,by,13,['#c8323c','#ffd23f','#5ad1ff'][k%3],4);if(Math.sin(t*2+k)>.4)glow(bx,by,30,'255,230,160',.5)}
 txt('⭐',0,-880,70,'#000',0);rr(-200,-90,120,90,8,'#c8323c',6);rr(-60,-70,110,70,8,'#3f7fbf',6);line([[-140,-90],[-140,0]],6,'#ffd23f');X.restore();
 // floor
 g=X.createLinearGradient(0,1460,0,1960);g.addColorStop(0,'#8a5634');g.addColorStop(1,'#5e3620');X.fillStyle=g;X.fillRect(-600,1460,2400,800);
 X.save();X.globalAlpha=.18;for(let i=-6;i<14;i++)line([[i*120,1460],[i*120-200+i*20,1960]],3,'#2a1408');X.restore();line([[-600,1460],[1800,1460]],8,'#3a2010');
 X.save();X.globalAlpha=.35;ell(540,1720,520,90,'#7a1f2a',0);X.restore();
}
// nugget3(x,y,s,{crown,t,face}) one golden chicken nugget (optionally with a tiny paper crown + sad face); (x,y)=centre
function nugget3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);gshadow(0,40,70,.25);
 X.fillStyle='#e0a347';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-70,10);X.bezierCurveTo(-80,-40,-20,-52,10,-40);X.bezierCurveTo(60,-56,86,-10,70,22);X.bezierCurveTo(60,50,-50,52,-70,10);X.closePath();X.fill();X.stroke();
 X.save();X.globalAlpha=.55;for(let k=0;k<14;k++)circ(-55+rnd(k)*110,-30+rnd(k+7)*60,4,'#b8782a',0);X.restore();
 ell(-20,-22,26,9,'rgba(255,240,190,.6)',0,-.3);
 if(o.face){circ(-18,0,5,'#151515',0);circ(18,0,5,'#151515',0);X.lineWidth=4;X.strokeStyle='#151515';X.beginPath();X.arc(0,22,12,Math.PI*1.15,Math.PI*1.85);X.stroke()}
 if(o.crown){X.save();X.translate(6,-46);X.rotate(-.12+Math.sin(t*3)*.04);X.fillStyle='#ffd23f';X.beginPath();X.moveTo(-34,8);X.lineTo(-34,-16);X.lineTo(-20,-4);X.lineTo(-8,-24);X.lineTo(4,-6);X.lineTo(18,-24);X.lineTo(30,-4);X.lineTo(34,-16);X.lineTo(34,8);X.closePath();X.fill();X.stroke();X.restore()}
 X.restore()}
// turkey3(x,y,s,{t,steam}) big roast turkey on its back, drumsticks with paper frills; (x,y)=centre bottom on the platter
function turkey3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 for(const f of[-1,1]){X.save();X.scale(f,1);X.fillStyle='#b8642a';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(70,-60);X.quadraticCurveTo(170,-150,190,-200);X.quadraticCurveTo(200,-230,175,-232);X.quadraticCurveTo(120,-150,40,-100);X.fill();X.stroke();
  X.fillStyle='#fff';X.beginPath();X.moveTo(172,-226);X.lineTo(190,-262);X.lineTo(200,-232);X.lineTo(214,-256);X.lineTo(206,-214);X.closePath();X.fill();X.stroke();X.restore()}
 X.fillStyle='#c8742e';X.strokeStyle='#151515';X.lineWidth=8;X.beginPath();X.ellipse(0,-90,190,120,0,Math.PI,0);X.lineTo(190,-20);X.quadraticCurveTo(0,20,-190,-20);X.closePath();X.fill();X.stroke();
 X.save();X.globalAlpha=.5;ell(-60,-150,70,30,'#f0b066',0,-.3);X.restore();ell(60,-120,40,16,'rgba(255,230,170,.5)',0,.4);
 for(let k=0;k<5;k++)ell(-150+k*75,-8,26,12,['#5a9a3a','#e65a3a','#ffd23f','#5a9a3a','#e65a3a'][k],4);
 if(o.steam){X.save();for(let k=0;k<3;k++){const ph=(t*.6+k/3)%1;X.globalAlpha=.5*(1-ph);X.strokeStyle='#fff';X.lineWidth=10;X.beginPath();X.moveTo(-60+k*60,-220-ph*120);X.bezierCurveTo(-90+k*60,-260-ph*120,-30+k*60,-290-ph*120,-60+k*60,-330-ph*120);X.stroke()}X.restore()}
 X.restore()}
// xmasTable3(x,y,s,{t,dish:'nugget'|'turkey'|null,lid:0..1}) long Christmas table: red cloth with gold runner, plates, crackers, glasses, candles + a big silver platter in the middle (y = table top). lid = dome cloche lifting up off the platter.
function xmasTable3(x,y,s=1,o={}){const t=o.t||0,lid=C(o.lid??1);X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.25;ell(0,330,650,40,'#000',0);X.globalAlpha=1;for(const lx of[-560,560])rr(lx-14,40,28,290,6,'#5e3620',5);
 X.fillStyle='#b5262f';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-640,-30);X.lineTo(640,-30);X.lineTo(650,170);X.quadraticCurveTo(0,200,-650,170);X.closePath();X.fill();X.stroke();
 rr(-640,-40,1280,60,14,'#c52f38',7);rr(-140,-38,280,56,6,'#e9c46a',4);
 for(let k=-1;k<=1;k+=2){for(let i=0;i<2;i++){const px=k*(250+i*230);ell(px,-14,90,20,'#fff',5);ell(px,-16,60,12,'#eef1f6',0);
  X.save();X.translate(px+70*k,-36);rr(-12,-60,24,60,8,'rgba(220,240,255,.7)',4);X.restore();
  X.save();X.translate(px-10,-30);X.rotate(.15*k);rr(-55,-12,110,24,10,['#3f7fbf','#ffd23f'][i],4);line([[-30,-12],[-30,12]],4,'#151515');line([[30,-12],[30,12]],4,'#151515');X.restore()}}
 for(const cx of[-170,170]){rr(cx-10,-130,20,100,6,'#fff6e0',4);const fl=1+Math.sin(t*14+cx)*.12;ell(cx,-148,8,16*fl,'#ffb52a',3);glow(cx,-148,60,'255,200,120',.6)}
 // platter
 ell(0,-24,190,34,'#cfd6de',7);ell(0,-28,150,24,'#e9eef3',0);
 if(o.dish==='turkey')turkey3(0,-30,.62,{t,steam:1});
 if(o.dish==='nugget')nugget3(0,-62,.85,{crown:1,t,face:1});
 // cloche
 if(lid<1){X.save();X.translate(lid*60,-30-lid*260);X.rotate(lid*.5);X.globalAlpha=1-C((lid-.7)/.3);X.fillStyle='#dfe5eb';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.ellipse(0,0,170,150,0,Math.PI,0);X.closePath();X.fill();X.stroke();ell(-50,-90,40,22,'rgba(255,255,255,.7)',0,-.5);circ(0,-160,18,'#c9ced6',6);X.restore()}
 X.restore()}
// butcherStall3(t,{sold:0..4,behind:fn}) Saturday Christmas-market butcher stall: red/white striped awning, chalkboard 'CHRISTMAS ORDERS 🦃', glass counter with 4 turkeys (sold k = SOLD tags), hanging sausage strings, market lights, other stalls + shoppers behind, snowy morning sky. Counter top y≈1180.
function butcherStall3(t,o={}){
 let g=X.createLinearGradient(0,-300,0,900);g.addColorStop(0,'#bfe0ff');g.addColorStop(1,'#fff3e2');X.fillStyle=g;X.fillRect(-600,-600,2400,1600);
 // far stalls + shoppers
 for(let i=0;i<5;i++){const bx=-260+i*330,bc=['#2f7a52','#3f6fbf','#c4523f','#7b4fc9','#e2a03a'][i];rr(bx,620,260,330,8,'#f2e6d2',5);X.fillStyle=bc;X.fillRect(bx-10,580,280,60);for(let k=0;k<6;k++)ell(bx+k*46,640,23,16,bc,3);
  for(let k=0;k<5;k++){const on=Math.sin(t*3+k+i)>-.2;circ(bx+20+k*55,600,6,on?'#ffd23f':'#777',2)}}
 for(let k=0;k<6;k++){const px=((k*230+t*(k%2?40:-35))%1600+1600)%1600-260;sm(px,980,.34,{t,walk:t*1.2+k,hair:['bun','curl','bob','afro','pixie','long'][k],hairc:'#3a2a1a',jumper:['#c8323c','#3f7fbf','#2f8f5a','#7b4fc9','#e2a03a','#e2508a'][k],flip:k%2,noshadow:1})}
 X.fillStyle='#eef3f8';X.fillRect(-600,960,2400,60);
 // main stall frame + awning
 rr(60,300,960,880,10,'#7a4a2a',8);rr(90,330,900,850,6,'#f6efe3',5);
 for(let k=0;k<10;k++){X.fillStyle=k%2?'#fff':'#c8323c';X.fillRect(30+k*102,180,102,140)}rr(30,180,1020,140,4,null,8);
 for(let k=0;k<10;k++){X.fillStyle=k%2?'#fff':'#c8323c';X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.moveTo(30+k*102,320);X.lineTo(132+k*102,320);X.quadraticCurveTo(81+k*102,370,30+k*102,320);X.fill();X.stroke()}
 rr(330,210,420,80,14,'#151515',0);txt('BUTCHER · MESAR',540,250,40,'#ffd23f',0,'900 ');
 // hanging sausage strings + hooks
 for(let s2=0;s2<3;s2++){const hx=150+s2*90;line([[hx,340],[hx,380]],4,'#666');for(let k=0;k<4;k++){const sy=400+k*58+Math.sin(t*2+s2)*4;ell(hx+Math.sin(t*2+s2+k)*3,sy,16,30,'#a8452a',5)}}
 // chalkboard
 X.save();X.translate(700,560);X.rotate(.04+Math.sin(t)*.01);rr(-180,-160,360,300,12,'#2a2f2a',8);rr(-180,-160,360,300,12,null,12);txt('CHRISTMAS',0,-96,44,'#fff',0,"700 ");txt('ORDERS',0,-44,44,'#fff',0,"700 ");txt('OPEN 🦃',0,12,44,'#ffd23f',0,"700 ");txt('big ones go first!',0,80,28,'#9fe0b0',0,"600 ");X.restore();
 if(o.behind)o.behind();// e.g. the butcher standing behind the counter
 // glass counter with turkeys
 rr(80,1180,920,300,10,'#e6e9ee',8);rr(100,1000,880,190,10,'rgba(210,235,255,.55)',6);
 const sold=o.sold||0;for(let k=0;k<4;k++){const tx=210+k*220;ell(tx,1170,90,14,'#d7dde3',4);turkey3(tx,1166,.36);
  if(k<sold){X.save();X.translate(tx,1080);X.rotate(-.2);rr(-62,-24,124,48,8,'#c8323c',5);txt('SOLD',0,1,30,'#fff',0);X.restore()}}
 line([[100,1000],[980,1000]],5,'rgba(255,255,255,.8)');
 g=X.createLinearGradient(0,1480,0,1960);g.addColorStop(0,'#d9dde2');g.addColorStop(1,'#a9b0b8');X.fillStyle=g;X.fillRect(-600,1480,2400,600);
 for(let k=0;k<40;k++){const fx=((rnd(k)*1400+Math.sin(t+k)*20)%1400)-160,fy=((rnd(k+9)*1900+t*(60+rnd(k)*50))%1900);circ(fx,fy,2+rnd(k+2)*3,'rgba(255,255,255,.85)',0)}
}
// orderTicket3(x,y,s,{p,name,date}) butcher's paper order ticket being written: '🦃 1 x TURKEY · <name> · 24 DEC ✓'; p = how much is written 0..1
function orderTicket3(x,y,s=1,o={}){const p=C(o.p??1);X.save();X.translate(x,y);X.rotate(-.06);X.scale(s,s);gshadow(0,150,130,.2);
 rr(-140,-150,280,300,10,'#fffbea',7);for(let i=0;i<5;i++)line([[-120,-80+i*48],[120,-80+i*48]],2,'rgba(80,120,200,.35)');rr(-140,-150,280,46,10,'#c8323c',0);txt('ORDER',0,-127,30,'#fff',0);
 const L=['🦃 1 x TURKEY',o.name||'IVO','24 DEC ✓'];for(let i=0;i<3;i++){const k=C(p*3-i);if(k>0){X.save();X.beginPath();X.rect(-130,-100+i*60,260*k,56);X.clip();txt(L[i],0,-72+i*60,34,i==2?'#1f8a4a':'#1d2a5a',0,"700 ");X.restore()}}
 X.restore()}

// ===== craft ladder 2026-12-05 10:00 FUN FACT (scrub-jay / coffee kit, example pipeline/examples/jay_doc/) =====
// coffeeJar3(x,y,s,{fill:0..1,rot,lid:0|1,beans:n falling beans,t,label}): glass coffee jar with a brown label; x,y = bottom centre (in holdR: y = hand)
function coffeeJar3(x,y,s=1,o={}){const t=o.t||0,f=C(o.fill==null?1:o.fill);X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 X.fillStyle='rgba(220,235,245,.55)';X.beginPath();X.roundRect(-62,-190,124,190,22);X.fill();
 if(f>0){const top=-12-166*f;X.save();X.beginPath();X.roundRect(-58,-186,116,182,20);X.clip();X.fillStyle='#4a2c18';X.fillRect(-60,top,120,-top);for(let k=0;k<40*f;k++){X.fillStyle=k%2?'#6b3f22':'#2e1a0d';X.beginPath();X.ellipse(-50+rnd(k)*100,top+8+rnd(k+3)*(-top-14),9,6,rnd(k+5)*3,0,7);X.fill()}X.restore()}
 else{X.fillStyle='#4a2c18';X.beginPath();X.ellipse(-14,-14,8,5,.4,0,7);X.fill()}
 X.lineWidth=7;X.strokeStyle='#151515';X.beginPath();X.roundRect(-62,-190,124,190,22);X.stroke();
 X.strokeStyle='rgba(255,255,255,.7)';X.lineWidth=7;X.beginPath();X.moveTo(-44,-160);X.lineTo(-44,-40);X.stroke();
 rr(-56,-128,112,62,8,'#c98a3e',5);X.save();X.translate(0,-97);X.rotate(-(o.rot||0));txt(o.label||'COFFEE',0,0,26,'#fff',0);X.restore();
 if(o.lid!==0){rr(-68,-214,136,30,10,'#d64545',6)}
 const n=o.beans||0;for(let k=0;k<n;k++){const u=((t*.9+k/n)%1);X.save();X.translate(Math.sin(k*2.3)*14,-220-u*-260);X.rotate(u*6+k);X.fillStyle='#4a2c18';X.beginPath();X.ellipse(0,0,10,7,0,0,7);X.fill();X.strokeStyle='#151515';X.lineWidth=3;X.stroke();line([[-6,0],[6,0]],2,'#c98a3e');X.restore()}
 X.restore()}
// toaster3(x,y,s,{pop:0..1}) promoted from the bus_kinetic scene file; y = bottom
function toaster3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);const pop=o.pop||0;
 for(const dx of[-38,38]){rr(dx-30,-150-pop*90,60,80,14,'#e6b36a',5);rr(dx-24,-150-pop*90,48,20,8,'#c98a3e',0)}
 rr(-110,-130,220,140,34,'#d9dde2',8);rr(-96,-118,192,30,14,'rgba(255,255,255,.5)',0);for(const dx of[-38,38])rr(dx-34,-138,68,14,6,'#2b2f38',3);rr(96,-80,22,40,6,'#e53935',4);
 if(o.face){circ(-40,-70,9,'#151515',0);circ(40,-70,9,'#151515',0);X.lineWidth=5;X.strokeStyle='#151515';X.beginPath();X.arc(0,-56,14,.3,Math.PI-.3);X.stroke()}
 X.restore()}
// zzzWords3(x,y,text,p,t): sleepy mumble letters drifting up from a mouth (e.g. 'mmmorning...')
function zzzWords3(x,y,text,p,t){if(p<=0)return;X.save();for(let i=0;i<text.length;i++){const u=((t*.5+i*.06)%1);X.globalAlpha=C(p)*(1-u)*.95;X.font="italic 800 38px Inter";X.fillStyle='#ffffff';X.strokeStyle='#151515';X.lineWidth=6;X.textAlign='center';const xx=x+i*24+Math.sin(t*2+i)*6,yy=y-u*90-i*6;X.strokeText(text[i],xx,yy);X.fillText(text[i],xx,yy)}X.restore()}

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

// ---------- craft ladder 2026-12-05 18:00 FUN FACT 2 (latefee_vhs): VHS RETRO look kit ----------
// vhsFX(t,{osd:'PLAY ▶',date:'JUN 1997',glitch:0..1,warm}) screen-space VHS pass: scanlines, chroma fringe, wobbling tracking band, noise, OSD text in the safe box
function vhsFX(t,o={}){X.save();X.setTransform(1,0,0,1,0,0);
 X.globalCompositeOperation='multiply';X.fillStyle=o.warm===0?'rgba(200,220,255,.18)':'rgba(255,214,170,.22)';X.fillRect(0,0,1080,1920);
 X.globalCompositeOperation='source-over';X.fillStyle='rgba(0,0,0,.13)';for(let y=0;y<1920;y+=6)X.fillRect(0,y,1080,2);
 const g=o.glitch||0,by=((t*260)%2300)-200;X.globalCompositeOperation='screen';
 X.fillStyle=`rgba(255,255,255,${.06+.18*g})`;X.fillRect(0,by,1080,26+60*g);for(let k=0;k<60;k++){X.fillStyle=`rgba(255,255,255,${.25*rnd(k+Math.floor(t*24)*7)})`;X.fillRect(rnd(k*3+Math.floor(t*24))*1080,by+rnd(k+9)*(30+60*g),20+rnd(k)*80,2)}
 X.fillStyle='rgba(255,40,80,.05)';X.fillRect(4,0,1080,1920);X.fillStyle='rgba(40,200,255,.05)';X.fillRect(-4,0,1080,1920);
 X.globalCompositeOperation='source-over';for(let k=0;k<140;k++){X.fillStyle=`rgba(255,255,255,${.12*rnd(k+Math.floor(t*30)*13)})`;X.fillRect(rnd(k*7+Math.floor(t*30))*1080,rnd(k*11+Math.floor(t*30))*1920,2,2)}
 const vg=X.createRadialGradient(540,960,500,540,960,1250);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(0,0,0,.55)');X.fillStyle=vg;X.fillRect(0,0,1080,1920);
 X.font="700 46px 'Courier New', monospace";X.textBaseline='top';X.lineWidth=6;X.strokeStyle='rgba(0,0,0,.5)';
 if(o.osd||o.date){X.fillStyle='rgba(12,10,24,.94)';X.fillRect(150,284,740,76)}
 if(o.osd){X.textAlign='left';X.strokeText(o.osd,170,300);X.fillStyle='#f2f6ff';X.fillText(o.osd,170,300)}
 if(o.date){X.textAlign='right';X.strokeText(o.date,880,300);X.fillStyle='#ffe680';X.fillText(o.date,880,300)}
 X.restore()}
// vhsTape3(x,y,s,{rot,label,col,late,t}) black VHS cassette with two reels + paper label; late = red 'LATE' sticker
function vhsTape3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);X.globalAlpha=.25;rr(-182,-92,376,200,16,'#000',0);X.globalAlpha=1;
 rr(-188,-100,376,200,16,'#1d1d22',6);rr(-150,-80,300,62,8,o.col||'#f4efe4',4);X.fillStyle='#151515';X.font="900 30px Inter";X.textAlign='center';X.textBaseline='middle';X.fillText(o.label||'MOVIE NIGHT',0,-49);
 rr(-110,0,220,70,10,'#2c2c33',4);for(const d of[-1,1]){circ(d*62,35,26,'#e8e8ea',3);X.save();X.translate(d*62,35);X.rotate((o.t||0)*3*d);for(let k=0;k<6;k++){X.rotate(Math.PI/3);X.fillStyle='#1d1d22';X.fillRect(-3,-22,6,12)}X.restore()}
 X.fillStyle='rgba(255,255,255,.12)';X.fillRect(-180,-96,360,10);
 if(o.late){X.save();X.translate(120,-70);X.rotate(.25);circ(0,0,44,'#e0262b',4);X.fillStyle='#fff';X.font="900 24px Inter";X.fillText('LATE',0,2);X.restore()}X.restore()}
// crtTV3(x,y,s,{t,fn,on:0..1}) chunky 90s CRT TV on a stand; fn() draws inside a 520x400 screen centred at (0,0) local; on = power-on line animation
function crtTV3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.25;ell(0,330,330,30,'#000',0);X.globalAlpha=1;
 rr(-80,250,160,80,10,'#3a3a42',5);rr(-340,-280,680,560,46,'#5d5a63',7);rr(-322,-262,644,524,40,'#4b4851',0);
 X.save();rr(-270,-215,540,430,60,'#0d1014',6);X.beginPath();X.roundRect?X.roundRect(-262,-207,524,414,54):X.rect(-262,-207,524,414);X.clip();
 const on=o.on==null?1:o.on;if(on>0&&o.fn){X.save();X.scale(1,Math.max(.01,C(on*2)));o.fn(o.t||0);X.restore()}
 if(on<1){X.fillStyle='rgba(255,255,255,.9)';X.fillRect(-262*(1-C(on*2-1)),-3,524*(1-C(on*2-1)),6)}
 X.fillStyle='rgba(0,0,0,.18)';for(let yy=-210;yy<210;yy+=5)X.fillRect(-270,yy,540,2);
 const gl=X.createRadialGradient(-120,-120,10,-120,-120,320);gl.addColorStop(0,'rgba(255,255,255,.22)');gl.addColorStop(1,'rgba(255,255,255,0)');X.fillStyle=gl;X.fillRect(-270,-215,540,430);X.restore();
 for(let k=0;k<3;k++)circ(250,232-k*0+0,0,'#000',0);rr(180,224,110,22,8,'#2c2a30',3);circ(-250,236,10,on>0?'#ff4d4d':'#552222',3);X.restore()}
// videoStore3(t,{clerk:fn,counter:1,neon}) 1990s video rental shop: neon VIDEO sign, wall of tape boxes with coloured spines, NEW RELEASES header, posters, checkered floor; draw people after, counter via o.counter
function videoStore3(t,o={}){const hz=1360;const g=X.createLinearGradient(0,-300,0,hz);g.addColorStop(0,'#2b1f4f');g.addColorStop(1,'#43306e');X.fillStyle=g;X.fillRect(-2000,-2000,5000,hz+2000);
 for(let r=0;r<2;r++)for(let c=-6;c<12;c++){const cx=c*190,cy=-120+r*90;}
 // shelves
 const cols=['#e94f37','#3a86ff','#ffbe0b','#8338ec','#06d6a0','#ff006e','#fb5607','#4cc9f0'];
 for(let sh=0;sh<4;sh++){const sy=560+sh*190;rr(-300,sy+130,1680,22,4,'#2a1b12',3);for(let k=0;k<44;k++){const bx=-300+k*38+((sh*13)%20),h=120+((k*7+sh*3)%3)*6;X.fillStyle=cols[(k*3+sh*5)%8];X.fillRect(bx,sy+130-h,32,h);X.fillStyle='rgba(255,255,255,.55)';X.fillRect(bx+6,sy+150-h,20,8);X.fillStyle='rgba(0,0,0,.25)';X.fillRect(bx+26,sy+130-h,6,h)}}
 rr(80,410,920,90,14,'#ffe14d',6);X.fillStyle='#2b1f4f';X.font="900 60px Inter";X.textAlign='center';X.textBaseline='middle';X.fillText('NEW RELEASES',540,457);
 // neon sign
 const fl=(Math.sin(t*23)>.92)?.4:1;X.save();X.shadowColor='#ff3fd0';X.shadowBlur=40*fl;X.strokeStyle=`rgba(255,120,230,${fl})`;X.lineWidth=12;X.font="900 130px Inter";X.strokeText('VIDEO',540,250);X.restore();X.fillStyle=`rgba(255,220,250,${.9*fl})`;X.font="900 130px Inter";X.fillText('VIDEO',540,250);
 glow(540,250,420,'255,80,220',.25*fl);
 // floor
 const fg=X.createLinearGradient(0,hz,0,2100);fg.addColorStop(0,'#2a2340');fg.addColorStop(1,'#16121f');X.fillStyle=fg;X.fillRect(-2000,hz,5000,1200);
 X.save();for(let r=0;r<10;r++)for(let c=-10;c<20;c++){if((r+c)%2)continue;const y0=hz+r*r*9+r*30,y1=hz+(r+1)*(r+1)*9+(r+1)*30;const xa=540+(c*70-540)*(1+r*.25),xb=540+((c+1)*70-540)*(1+r*.25),xc=540+((c+1)*70-540)*(1+(r+1)*.25),xd=540+(c*70-540)*(1+(r+1)*.25);X.fillStyle='rgba(255,255,255,.06)';X.beginPath();X.moveTo(xa,y0);X.lineTo(xb,y0);X.lineTo(xc,y1);X.lineTo(xd,y1);X.fill()}X.restore();
 bokeh(t,'255,120,220',6,150,600);
 if(o.counter)vsCounter()}
// vsCounter(): the shop counter on its own, so a clerk can stand BEHIND it (draw the clerk, then vsCounter())
function vsCounter(){rr(-200,1430,1480,60,10,'#c8553d',6);rr(-200,1490,1480,500,0,'#8f3a2a',6);X.fillStyle='rgba(255,255,255,.1)';for(let k=0;k<12;k++)X.fillRect(-200+k*130,1500,60,500)}
// lateFee3(x,y,s,{amt,cur,title,rot,p}) receipt/letter with a big LATE FEE line; p = how much has printed out (0..1)
function lateFee3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);const p=o.p==null?1:C(o.p),H=440*p;X.globalAlpha=.25;rr(-146,-6,300,H+12,6,'#000',0);X.globalAlpha=1;
 X.fillStyle='#fffdf4';X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.moveTo(-150,-10);X.lineTo(150,-10);X.lineTo(150,H);for(let k=0;k<=12;k++)X.lineTo(150-k*25,H+(k%2?12:0));X.closePath();X.fill();X.stroke();
 X.save();X.beginPath();X.rect(-150,-10,300,H);X.clip();X.fillStyle='#151515';X.textAlign='center';X.textBaseline='middle';X.font="700 30px 'Courier New', monospace";X.fillText(o.title||'RECEIPT',0,40);
 X.fillStyle='rgba(0,0,0,.35)';for(let k=0;k<3;k++)X.fillRect(-110,90+k*34,220-k*40,8);
 X.fillStyle='#d62828';X.font="900 34px Inter";X.fillText('LATE FEE',0,250);X.font="900 84px Inter";X.fillText(o.amt||'$40.00',0,330);X.restore();X.restore()}
// ===== craft ladder 2026-12-05 19:00 HOW TO START #3 (pipeline/examples/frogwash_look3/): UTILITY ROOM + FROG kit =====
// utilityRoom3(t,{murk:0..1 green stale tint, warm:0..1 sorted glow, bulb:1 swinging bulb, rack:1 drying rack, dusk:1}) laundry room:
// tiled teal wall, rainy dusk window with plants, detergent shelf, pegboard (scissors, pegs, clock), swinging bulb, drying rack with socks,
// washer on a wooden plinth at x 560 (plinth top y 1440 -> draw washer(560,1440,.9,...) yourself), overflowing basket at x 840, floor y 1560.
function utilityRoom3(t,o={}){const mk=C(o.murk||0),wm=C(o.warm||0);
 const g=X.createLinearGradient(0,0,0,1600);g.addColorStop(0,hexmix('#2f6f73','#3a5a3a',mk));g.addColorStop(1,hexmix('#4f9a96','#5b7a4a',mk));X.fillStyle=g;X.fillRect(-2000,-2000,5200,3600);
 // subway tiles
 X.fillStyle='rgba(255,255,255,.10)';for(let r=0;r<22;r++)for(let c=-6;c<20;c++)X.fillRect(c*96+(r%2)*48,700+r*44,90,38);
 X.fillStyle='rgba(255,255,255,.05)';for(let r=0;r<12;r++)for(let c=-6;c<20;c++){X.beginPath();X.arc(c*110+(r%2)*55,r*60+40,5,0,7);X.fill()}
 // window (rainy dusk) with plants on the sill
 const wx0=150,wx1=430,wy0=470,wy1=860;X.save();X.beginPath();X.rect(wx0,wy0,wx1-wx0,wy1-wy0);X.clip();
 const sg=X.createLinearGradient(0,wy0,0,wy1);sg.addColorStop(0,o.day?'#9fd6ff':'#2a3a6e');sg.addColorStop(1,o.day?'#e8f6ff':'#c27a8a');X.fillStyle=sg;X.fillRect(wx0,wy0,400,400);
 X.fillStyle=o.day?'#9ab0c8':'#22284a';for(let k=0;k<5;k++){const bx=wx0+k*62-10,bh=120+(k*53)%110;X.fillRect(bx,wy1-bh,54,bh);if(!o.day){X.fillStyle='#ffd27a';for(let j=0;j<3;j++)if((k+j)%2)X.fillRect(bx+10+(j%2)*22,wy1-bh+20+j*30,12,14);X.fillStyle='#22284a'}}
 X.strokeStyle='rgba(220,235,255,.55)';X.lineWidth=3;for(let k=0;k<30;k++){const rx=wx0+((k*37)%300),ry=wy0+((k*91+t*700)%420);X.beginPath();X.moveTo(rx,ry);X.lineTo(rx-6,ry+26);X.stroke()}
 X.restore();X.lineWidth=18;X.strokeStyle='#f4efe6';X.strokeRect(wx0,wy0,wx1-wx0,wy1-wy0);X.lineWidth=9;X.beginPath();X.moveTo((wx0+wx1)/2,wy0);X.lineTo((wx0+wx1)/2,wy1);X.stroke();
 rr(wx0-26,wy1,wx1-wx0+52,24,6,'#f4efe6',5);
 [[200,'#c8603a'],[300,'#5a8fe8'],[390,'#e2b04a']].forEach(([px,pc],i)=>{rr(px-26,wy1-44,52,46,8,pc,5);const sw=Math.sin(t*1.4+i)*.08;X.save();X.translate(px,wy1-44);X.rotate(sw);for(let j=0;j<5;j++){X.save();X.rotate(-.9+j*.45);ell(0,-34,12,30,j%2?'#3d8a3a':'#57a84a',4);X.restore()}X.restore()});
 // pegboard with tools + clock
 rr(620,430,330,250,10,'#c9a06a',6);X.fillStyle='rgba(60,40,20,.35)';for(let r=0;r<6;r++)for(let c=0;c<9;c++){X.beginPath();X.arc(645+c*35,455+r*38,4,0,7);X.fill()}
 X.save();X.translate(700,520);X.rotate(Math.sin(t*1.1)*.05);line([[0,-30],[0,60]],8,'#151515');ell(0,80,22,30,'#e2353a',5);X.restore();
 ['#ff5a5a','#ffd23f','#4fd1ff','#7dff8a'].forEach((c,i)=>{rr(760+i*26,500,14,44,5,c,3)});
 circ(880,600,46,'#fffaf0',6);const hh=(o.clock||[19,10]);line([[880,600],[880+Math.sin(hh[0]/12*Math.PI*2)*24,600-Math.cos(hh[0]/12*Math.PI*2)*24]],7,'#151515');line([[880,600],[880+Math.sin(hh[1]/60*Math.PI*2)*34,600-Math.cos(hh[1]/60*Math.PI*2)*34]],5,'#151515');
 // shelf with detergent bottles + folded towels
 rr(120,1000,330,18,4,'#8a5a34',5);[['#3fa9f5',1],['#ff7aa8',.9],['#7bd389',.8]].forEach(([c,s],i)=>{const bx=150+i*70;rr(bx,1000-110*s,52,110*s,14,c,5);rr(bx+12,1000-126*s,28,20,5,'#f4f4f4',3);rr(bx+8,1000-80*s,36,30,6,'rgba(255,255,255,.75)',0)});
 [['#f2c94c'],['#e86a5a'],['#5a8fe8']].forEach(([c],i)=>rr(360,982-i*26,80,24,8,mk>.5&&!wm?hexmix(c,'#7a8a6a',.5):c,4));
 // swinging bulb
 const sw=Math.sin(t*1.6)*.12;X.save();X.translate(560,-200);X.rotate(sw);line([[0,0],[0,520]],5,'#151515');rr(-16,520,32,30,6,'#555',3);X.globalAlpha=.25+.15*wm;circ(0,575,140,'#ffe9a8',0);X.globalAlpha=1;circ(0,575,34,'#fff3c4',5);X.restore();
 // floor
 const fg=X.createLinearGradient(0,1560,0,2000);fg.addColorStop(0,'#c7b39a');fg.addColorStop(1,'#8f7a62');X.fillStyle=fg;X.fillRect(-2000,1560,5200,800);
 X.strokeStyle='rgba(80,60,40,.3)';X.lineWidth=4;for(let k=-8;k<18;k++){X.beginPath();X.moveTo(540+(k-5)*90,1560);X.lineTo(540+(k-5)*190,2000);X.stroke()}line([[-2000,1600],[3200,1600]],3,'rgba(80,60,40,.25)');line([[-2000,1680],[3200,1680]],3,'rgba(80,60,40,.25)');
 rr(-200,1540,1480,24,0,'#e8e0d0',0);
 // plinth for the washer
 rr(330,1440,460,120,10,'#8a5a34',6);rr(345,1455,430,16,4,'rgba(255,255,255,.18)',0);
 // drying rack with socks (left)
 if(o.rack!==0){X.save();X.translate(150,1560);line([[-60,0],[40,-330]],8,'#c0c8d0');line([[100,0],[0,-330]],8,'#c0c8d0');for(let k=0;k<3;k++)line([[-40+k*6,-260+k*80],[80-k*6,-260+k*80]],6,'#c0c8d0');
  ['#ff5a5a','#ffd23f','#4fd1ff','#c77ddb'].forEach((c,i)=>{const bx=-30+i*30,by=-252+(i%2)*80,s2=Math.sin(t*2+i)*.1;X.save();X.translate(bx,by);X.rotate(s2);rr(-10,0,20,46,6,c,4);rr(-10,36,30,14,6,c,4);X.restore()});X.restore()}
 if(mk>0){X.save();X.globalAlpha=mk*.18;X.fillStyle='#6a8a2a';X.fillRect(-2000,-2000,5200,4000);X.restore()}
 if(wm>0){X.save();X.globalAlpha=wm*.12;X.fillStyle='#ffd27a';X.fillRect(-2000,-2000,5200,4000);X.restore()}
}
// laundryBasket3(x,floorY,s,{fresh:0..1, t}) wicker basket with towels (fresh = fluffy + sparkles)
function laundryBasket3(x,y,s=1,o={}){const f=C(o.fresh||0),t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=.22;ell(0,4,130,18,'#000',0);X.globalAlpha=1;
 [['#f2c94c',-60],['#e86a5a',0],['#5a8fe8',60]].forEach(([c,dx],i)=>{ell(dx,-150-(i%2)*14-f*16,62+f*8,40+f*6,c,5)});
 X.beginPath();X.moveTo(-120,-150);X.lineTo(-96,0);X.lineTo(96,0);X.lineTo(120,-150);X.closePath();X.fillStyle='#c9925a';X.fill();X.lineWidth=6;X.strokeStyle='#151515';X.stroke();
 X.strokeStyle='rgba(90,50,20,.5)';X.lineWidth=4;for(let k=1;k<5;k++){X.beginPath();X.moveTo(-120+k*5,-150+k*30);X.lineTo(120-k*5,-150+k*30);X.stroke()}
 if(f>.3)sparkles(0,-200,((t*.7)%1),8,140,'#fffbe0');X.restore()}
// frog3(x,y,s,{t,croak:0..1 throat sac, blink, wave:0..1 (lifts a hand), towel:1 tiny towel on its head, look:[x,y], hop:0..1})
function frog3(x,y,s=1,o={}){const t=o.t||0,hop=Math.sin(C(o.hop||0)*Math.PI)*60;X.save();X.translate(x,y-hop);X.scale(s,s);
 X.globalAlpha=.25;ell(0,8,70,12,'#000',0);X.globalAlpha=1;
 // back legs
 ell(-52,-10,30,18,'#4caf50',5,-.3);ell(52,-10,30,18,'#4caf50',5,.3);ell(-70,2,22,8,'#3e9442',4);ell(70,2,22,8,'#3e9442',4);
 // body
 ell(0,-40,66,48,'#5cc45a',6);ell(0,-24,44,26,'#d8f0a0',0);
 // throat sac
 const cr=C(o.croak||0);if(cr>0)ell(0,-12+cr*6,22+cr*22,14+cr*18,'#f2f7c0',5);
 // front legs
 line([[-30,-14],[-36,4]],8,'#3e9442');line([[30,-14],[36,4]],8,'#3e9442');
 if(o.wave){const a=-1.2-Math.sin(t*10)*.4*C(o.wave);X.save();X.translate(38,-30);X.rotate(a);line([[0,0],[44,0]],8,'#3e9442');circ(48,0,9,'#3e9442',0);X.restore()}
 // eyes on top
 const lk=o.look||[0,0],bl=o.blink||(Math.sin(t*1.7)>.97?1:0);[-28,28].forEach(ex=>{circ(ex,-84,24,'#5cc45a',6);circ(ex,-86,16,'#fff',4);if(bl)line([[ex-12,-86],[ex+12,-86]],5,'#151515');else circ(ex+lk[0]*6,-86+lk[1]*6,8,'#151515',0)});
 // mouth
 X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.moveTo(-34,-50);X.quadraticCurveTo(0,o.sad?-56:-36,34,-50);X.stroke();
 circ(-40,-56,6,'rgba(255,120,140,.5)',0);circ(40,-56,6,'rgba(255,120,140,.5)',0);
 if(o.towel){X.save();X.translate(0,-104);rr(-44,-16,88,28,12,'#ff9ad5',5);rr(20,-6,26,34,8,'#ff9ad5',4);X.strokeStyle='rgba(255,255,255,.7)';X.lineWidth=3;X.beginPath();X.moveTo(-36,0);X.lineTo(36,0);X.stroke();X.restore()}
 X.restore()}
// fly3(x,y,t,k) a buzzing fly doing loops (stink/old-food gag)
function fly3(x,y,t,k=0){const a=t*6+k*2.3,px=x+Math.cos(a)*40+Math.sin(a*2.1)*16,py=y+Math.sin(a*1.3)*26;X.save();X.translate(px,py);circ(0,0,7,'#151515',0);X.globalAlpha=.6;ell(-6,-8,8,5,'#dff',2,Math.sin(t*60));ell(6,-8,8,5,'#dff',2,-Math.sin(t*60));X.restore()}
// craft ladder 2026-12-05 22:00 (frying-pan tennis, pipeline/examples/pan_kinetic/):
// tennisHall3(t,{cx,cy,z,amp,cheer,dusk}) indoor tennis club hall: arched steel roof trusses + hanging lights, high window strip with drifting clouds,
//   TENNIS CLUB banner, scoreboard, green back curtain, bench with sports bags, ball basket, ball machine, terracotta court with perspective lines,
//   net at world y≈1200 (posts x 40/1040), a coach at the back; floor y 1050..; kids stand with feet at y 1690..1790. Calls cam() itself.
// racket3(x,y,s,{rot,col,t,swing}) tennis racket, (x,y) = bottom of the grip, head points up (-y); draw in holdL/holdR.
// fryPan3(x,y,s,{rot,egg,shine,t}) frying pan, (x,y) = end of the handle, pan points up; egg = a fried egg stuck in it (the sight gag).
// tball3(x,y,s,rot) tennis ball with seam.
function tball3(x,y,s=1,rot=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);circ(0,0,26,'#d7f04a',5);X.strokeStyle='#fff';X.lineWidth=4;
 X.beginPath();X.arc(-30,0,22,-.9,.9);X.stroke();X.beginPath();X.arc(30,0,22,Math.PI-.9,Math.PI+.9);X.stroke();X.globalAlpha=.35;circ(-8,-9,8,'#fff',0);X.globalAlpha=1;X.restore()}
function racket3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);const c=o.col||'#2f7de1';
 rr(-13,-100,26,100,10,'#151515',0);rr(-9,-96,18,92,8,'#f4f4f4',0);for(let k=0;k<5;k++)line([[-9,-90+k*18],[9,-80+k*18]],3,'#c9c9c9');
 X.strokeStyle='#151515';X.lineWidth=16;X.beginPath();X.moveTo(-8,-100);X.lineTo(-40,-130);X.moveTo(8,-100);X.lineTo(40,-130);X.stroke();X.strokeStyle=c;X.lineWidth=8;X.stroke();
 X.save();X.beginPath();X.ellipse(0,-205,62,84,0,0,7);X.clip();X.strokeStyle='rgba(255,255,255,.85)';X.lineWidth=2.5;for(let i=-60;i<=60;i+=14){X.beginPath();X.moveTo(i,-300);X.lineTo(i,-110);X.stroke()}for(let j=-290;j<=-120;j+=14){X.beginPath();X.moveTo(-70,j);X.lineTo(70,j);X.stroke()}X.restore();
 X.strokeStyle='#151515';X.lineWidth=18;X.beginPath();X.ellipse(0,-205,64,86,0,0,7);X.stroke();X.strokeStyle=c;X.lineWidth=9;X.stroke();
 X.globalAlpha=.5;X.strokeStyle='#fff';X.lineWidth=3;X.beginPath();X.ellipse(0,-205,64,86,0,3.6,4.6);X.stroke();X.globalAlpha=1;
 if(o.swing){X.globalAlpha=.35*o.swing;X.strokeStyle='#fff';X.lineWidth=6;for(let k=1;k<4;k++){X.beginPath();X.arc(0,0,200+k*22,-2.2,-1.2);X.stroke()}X.globalAlpha=1}X.restore()}
function fryPan3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 rr(-12,-120,24,120,10,'#151515',0);rr(-8,-116,16,112,8,'#5a3a22',0);circ(0,-12,5,'#151515',0);rr(-10,-140,20,30,4,'#7d8590',4);
 circ(0,-220,92,'#151515',0);circ(0,-220,84,'#4a4f58',0);circ(0,-220,70,'#2c3038',0);
 X.globalAlpha=.35;X.strokeStyle='#fff';X.lineWidth=6;X.beginPath();X.arc(0,-220,76,3.5,4.4);X.stroke();X.globalAlpha=1;
 if(o.egg){X.fillStyle='#fffdf4';X.strokeStyle='#151515';X.lineWidth=4;X.beginPath();for(let k=0;k<=12;k++){const a=k/12*6.283,r=44+Math.sin(a*3+1)*9;X.lineTo(Math.cos(a)*r+6,-222+Math.sin(a)*r*.9)}X.closePath();X.fill();X.stroke();circ(10,-226,19,'#ffc21a',4);X.globalAlpha=.6;circ(4,-232,6,'#fff',0);X.globalAlpha=1}
 if(o.shine){X.globalAlpha=o.shine;X.strokeStyle='#ffd23f';X.lineWidth=6;for(let k=0;k<8;k++){const a=k/8*6.283;line([[Math.cos(a)*105,-220+Math.sin(a)*105],[Math.cos(a)*140,-220+Math.sin(a)*140]],6,'#ffd23f')}X.globalAlpha=1}
 X.restore()}
function tennisHall3(t,o={}){X.setTransform(1,0,0,1,0,0);const g=X.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#1f4c5c');g.addColorStop(1,'#163742');X.fillStyle=g;X.fillRect(0,0,1080,1920);
 cam(o.cx||540,o.cy||1000,o.z||1,t,o.amp??.12);
 // back wall + window strip with sky
 const wg=X.createLinearGradient(0,200,0,1060);wg.addColorStop(0,'#2b6a7a');wg.addColorStop(1,'#3d8a8f');X.fillStyle=wg;X.fillRect(-500,-200,2080,1270);
 const sk=X.createLinearGradient(0,380,0,560);sk.addColorStop(0,o.dusk?'#ff9e6b':'#9fd8ff');sk.addColorStop(1,o.dusk?'#ffd29a':'#e6f6ff');X.fillStyle=sk;X.fillRect(-500,380,2080,180);
 for(let i=0;i<5;i++){const cx=((i*420+t*18)%2300)-600;X.fillStyle='rgba(255,255,255,.85)';X.beginPath();X.ellipse(cx,470+(i%2)*30,110,24,0,0,7);X.ellipse(cx+60,455+(i%2)*30,70,26,0,0,7);X.fill()}
 for(let i=-6;i<=16;i++)rr(i*110-6,375,12,190,0,'#1d3f49',0);rr(-500,370,2080,14,0,'#1d3f49',0);rr(-500,560,2080,14,0,'#1d3f49',0);
 // roof trusses
 X.strokeStyle='#cfd8dc';X.lineWidth=10;for(let i=-2;i<=4;i++){const bx=i*300-60;X.beginPath();X.moveTo(bx-160,370);X.quadraticCurveTo(bx,120,bx+160,370);X.stroke();X.lineWidth=4;for(let k=0;k<6;k++){X.beginPath();X.moveTo(bx-140+k*56,350-Math.sin(k/5*Math.PI)*170);X.lineTo(bx-112+k*56,370);X.stroke()}X.lineWidth=10}
 // hanging lights
 for(let i=-1;i<=4;i++){const lx=i*260-20+Math.sin(t*.8+i)*4;line([[lx,120],[lx,250]],3,'#9aa');rr(lx-50,250,100,22,8,'#e9edf2',4);glow(lx,300,200,'255,244,210',.35)}
 // banner + scoreboard
 rr(60,620,520,96,14,'#ffd23f',6);txt('🎾 TENNIS CLUB',320,668,52,'#151515',0,'900 ');
 rr(660,605,300,130,12,'#151515',6);txt('HOME',735,640,22,'#9aa',0,'800 ');txt('AWAY',885,640,22,'#9aa',0,'800 ');txt(String(15+((t*.3|0)%2)*15),735,690,46,'#ff5c5c',0,'900 ');txt('0',885,690,46,'#ff5c5c',0,'900 ');
 // green back curtain
 X.fillStyle='#2f6b4a';X.fillRect(-500,760,2080,300);X.fillStyle='rgba(0,0,0,.12)';for(let i=-12;i<36;i++){const sx=i*60+Math.sin(t*1.2+i)*3;X.fillRect(sx,760,22,300)}
 rr(-500,752,2080,14,0,'#1d3f49',0);
 // bench + bags + basket + ball machine
 rr(-120,980,380,22,6,'#8a5a32',4);line([[-100,1002],[-100,1050]],8,'#151515');line([[240,1002],[240,1050]],8,'#151515');
 rr(-60,925,110,58,20,'#e2508a',4);rr(70,935,120,48,20,'#7bc86c',4);
 rr(820,950,120,100,12,'rgba(40,40,40,.9)',4);for(let k=0;k<9;k++)tball3(842+(k%4)*26,960+(k/4|0)*-16+Math.sin(k)*4,.55);
 rr(960,930,90,120,16,'#5ad1ff',5);circ(1005,950,24,'#151515',0);
 // court floor
 const fg=X.createLinearGradient(0,1050,0,2200);fg.addColorStop(0,'#c86a3f');fg.addColorStop(1,'#a8522c');X.fillStyle=fg;X.fillRect(-500,1050,2080,1250);
 X.fillStyle='#2a7f8f';X.fillRect(-500,1050,2080,24);
 X.strokeStyle='rgba(255,255,255,.92)';X.lineWidth=8;X.beginPath();X.moveTo(110,1090);X.lineTo(970,1090);X.lineTo(1240,2200);X.moveTo(110,1090);X.lineTo(-160,2200);X.moveTo(260,1090);X.lineTo(130,2200);X.moveTo(820,1090);X.lineTo(950,2200);X.moveTo(540,1090);X.lineTo(540,1200);X.stroke();
 X.globalAlpha=.08;for(let k=0;k<30;k++)circ(rnd(k)*1300-100,1150+rnd(k+3)*900,40+rnd(k+1)*60,'#fff',0);X.globalAlpha=1;
 // coach at the back (feet at net level)
 const cw=Math.sin(t*2.4);sm(540+cw*30,1160,.4,{t,hair:'bald',beard:1,cap:'#ff7a45',puffer:'#ff7a45',armR:o.cheer?160+Math.sin(t*9)*20:70+cw*20,bendR:-40,armL:o.cheer?-160:-20,mouth:o.cheer?'grin':'smile',noshadow:1,
  holdR:o.cheer?null:(hx,hy)=>tball3(hx,hy-10-Math.abs(Math.sin(t*4))*50,.6)});
 // net
 line([[40,1210],[40,1100]],12,'#151515');line([[1040,1210],[1040,1100]],12,'#151515');
 X.save();X.globalAlpha=.55;X.strokeStyle='#151515';X.lineWidth=2;for(let i=40;i<=1040;i+=18){X.beginPath();X.moveTo(i,1110);X.lineTo(i,1205);X.stroke()}for(let j=1110;j<=1205;j+=16){X.beginPath();X.moveTo(40,j);X.lineTo(1040,j);X.stroke()}X.restore();
 rr(40,1102,1000,14,4,'#fff',3);
}

// ---- Real-Christmas-tree kit (2026-12-06 08:00 REMINDER OF THE DAY, pipeline/examples/baldtree_kinetic/) ----
// lounge3 now takes {wall:'sage'} (sage-green morning / deep teal night walls) and {cal:0} (no felt calendar).
// xmasTree3(x,y,s,{t,needles:0..1,lights,star,fall:0..1,baubles}) big real fir on a red stand, (x,y) = floor under the trunk; needles 0 = bare brown
//   branches with the baubles still hanging off the sticks (sight gag), fall = needles raining down; treeStand3 draws the water bowl ({water:0..1, crack}).
// needlePile3(x,y,s,{amt:0..1,t}) needle mountain on the floor; needleSpecks(x,y,w,h,n,seed) green needles stuck on anything (the 'sparkly' dog).
function treeStand3(x,y,s=1,o={}){const w=C(o.water??1);X.save();X.translate(x,y);X.scale(s,s);gshadow(0,6,120,.28);
 path(()=>{X.moveTo(-110,0);X.lineTo(-86,-62);X.lineTo(86,-62);X.lineTo(110,0);X.closePath()},'#c4372f',6);ell(0,-62,86,16,'#8f2a24',5);
 if(w>0){ell(0,-62,74*(.6+.4*w),11*(.6+.4*w),'rgba(110,190,240,.9)',0);X.globalAlpha=.6;ell(-20,-65,20,4,'#fff',0);X.globalAlpha=1}
 else if(o.crack){X.strokeStyle='#5a1a14';X.lineWidth=3;for(const[a,b,c,d]of[[-50,-62,-20,-58],[-20,-58,0,-66],[10,-60,45,-64]]){X.beginPath();X.moveTo(a,b);X.lineTo(c,d);X.stroke()}}
 X.fillStyle='rgba(255,255,255,.25)';X.fillRect(-70,-48,14,40);X.restore()}
function needleSpecks(x,y,w,h,n=40,seed=1,col='#2f7a3a'){X.save();X.strokeStyle=col;X.lineWidth=4;X.lineCap='round';for(let i=0;i<n;i++){const px=x+(rnd(i+seed)-.5)*w,py=y+(rnd(i*3+seed)-.5)*h,a=rnd(i*7+seed)*6.3;X.beginPath();X.moveTo(px,py);X.lineTo(px+Math.cos(a)*16,py+Math.sin(a)*16);X.stroke()}X.restore()}
function needlePile3(x,y,s=1,o={}){const a=C(o.amt??1);if(a<=0)return;X.save();X.translate(x,y);X.scale(s,s);
 const W=260*(.4+.6*a),H=70*a;X.fillStyle='#4f7f3a';X.beginPath();X.moveTo(-W,0);X.quadraticCurveTo(-W*.5,-H*1.1,0,-H);X.quadraticCurveTo(W*.5,-H*1.1,W,0);X.closePath();X.fill();X.lineWidth=5;X.strokeStyle='#151515';X.stroke();
 needleSpecks(0,-H*.45,W*1.7,H*.8,Math.round(70*a),3,'#2d5f24');needleSpecks(0,-H*.4,W*1.6,H*.7,Math.round(40*a),9,'#8ab35a');
 needleSpecks(0,6,W*2.4,30,Math.round(30*a),17,'#3f7a30');X.restore()}
function xmasTree3(x,y,s=1,o={}){const t=o.t||0,nd=C(o.needles??1);X.save();X.translate(x,y);X.scale(s,s);
 const tiers=[[-160,300],[-330,250],[-490,200],[-640,150],[-770,100]];
 rr(-22,-820,44,770,10,'#6b4426',5);
 // branches (always): brown sticks drooping out of the trunk
 X.lineCap='round';const tips=[];
 tiers.forEach(([ty,hw],i)=>{for(let k=-3;k<=3;k++){if(!k)continue;const sw=Math.sin(t*1.3+i+k)*3;const ex=k/3*hw,ey=ty+Math.abs(k)/3*60+sw;X.strokeStyle='#151515';X.lineWidth=13;X.beginPath();X.moveTo(0,ty-40);X.quadraticCurveTo(ex*.5,ty-30,ex,ey);X.stroke();X.strokeStyle='#7a4f2c';X.lineWidth=7;X.stroke();tips.push([ex,ey,i,k])}});
 // foliage tufts scale with needles
 if(nd>0){tiers.forEach(([ty,hw],i)=>{const g=X.createLinearGradient(0,ty-150,0,ty+60);g.addColorStop(0,'#3f9a52');g.addColorStop(1,'#1f5e33');
  X.save();X.globalAlpha=Math.min(1,nd*1.6);X.fillStyle=g;X.strokeStyle='#151515';X.lineWidth=6;
  const H=150,ww=hw*(.55+.45*nd);X.beginPath();X.moveTo(0,ty-H-30);for(let j=0;j<=8;j++){const px=-ww+j*ww/4*1,jj=j%2?18:0;}
  X.moveTo(0,ty-H-40);X.lineTo(ww,ty+40);for(let j=6;j>=0;j--){const px=-ww+j*ww/3;X.quadraticCurveTo(px+ww/6,ty+70,px,ty+40)}X.closePath();X.fill();X.stroke();
  X.strokeStyle='rgba(160,230,150,.45)';X.lineWidth=4;for(let j=0;j<14;j++){const px=(rnd(j+i*20)-.5)*ww*1.4,py=ty-rnd(j*5+i)*H*.8+20;X.beginPath();X.moveTo(px,py);X.lineTo(px+12,py+14);X.stroke()}X.restore()})}
 // star
 if(o.star!==0){X.save();X.translate(0,-860);X.rotate(Math.sin(t*1.5)*.06);path(()=>{for(let k=0;k<10;k++){const a=-Math.PI/2+k*Math.PI/5,r=k%2?22:52;X.lineTo(Math.cos(a)*r,Math.sin(a)*r)}X.closePath()},'#ffd23f',6);X.restore();if(o.lights)glow(0,-860,120,'255,220,120',.5)}
 // lights (only if foliage) + baubles at the tips (always)
 if(o.lights&&nd>.3){const bc=['#ffd23f','#ff5a7a','#7cd0ff','#ffffff'];tiers.forEach(([ty,hw],i)=>{for(let k=0;k<6;k++){const px=-hw*.8+k*hw*.32,py=ty-20+Math.abs(px)/hw*40,on=.5+.5*Math.sin(t*3+k*1.7+i);X.globalAlpha=on*nd;circ(px,py,8,bc[(k+i)%4],0);X.globalAlpha=1;glow(px,py,34,'255,220,140',.25*on*nd)}})}
 if(o.baubles!==0){const cols=['#d8343f','#ffd23f','#3e8fd0','#c06bd8','#ff8a3d'];tips.forEach(([ex,ey,i,k],j)=>{if((i+k+9)%2)return;const sw=Math.sin(t*2+j)*(nd<.3?.25:.06);X.save();X.translate(ex,ey);X.rotate(sw);X.strokeStyle='#151515';X.lineWidth=3;X.beginPath();X.moveTo(0,0);X.lineTo(0,26);X.stroke();circ(0,46,22,cols[j%5],5);X.fillStyle='rgba(255,255,255,.55)';X.beginPath();X.arc(-7,38,6,0,7);X.fill();rr(-7,22,14,8,2,'#d9b26a',3);X.restore()})}
 // falling needles
 if(o.fall>0){X.strokeStyle='#3c7a34';X.lineWidth=4;for(let i=0;i<34;i++){const ph=(t*.9+rnd(i))%1,px=(rnd(i*3)-.5)*560+Math.sin(t*2+i)*14,py=-760+rnd(i*5)*300+ph*900;X.globalAlpha=C(o.fall)*(1-ph*.6);X.beginPath();X.moveTo(px,py);X.lineTo(px+10,py+12);X.stroke()}X.globalAlpha=1}
 X.restore();treeStand3(x,y,s,{water:o.water??1,crack:o.crack})}

// ===== 2026-12-06 hidden-presents kit (pipeline/examples/sealion_doc/) =====
// wardrobe3(x,feetY,s,o): tall double wardrobe. o: open 0..1 (doors swing out), t, gifts 0..1 (presents behind a suitcase on top, slide forward with gifts>.5),
// mess (clothes hanging half out), rail colours swing; width ~460, height ~1000 (top of the case at feetY-1000).
function wardrobe3(x,y,s=1,o={}){const t=o.t||0,op=C(o.open||0),W='#9a6a43',D='#6e4a2c';X.save();X.translate(x,y);X.scale(s,s);gshadow(0,0,300,.3);
 // presents + suitcase on top
 const gp=C(o.gifts||0),gx=lerp(-60,0,C((gp-.5)*2));
 if(gp>0){gift(-110+gx,-1000,.55,{col:'#e8483b',rib:'#ffd23f'});gift(20+gx,-1000,.45,{col:'#2bb673',rib:'#fff'});gift(120+gx,-1000,.5,{col:'#7b5cd6',rib:'#ffd23f'});}
 rr(-170+lerp(0,90,C((gp-.5)*2)),-1095,260,95,16,'#3c5a8a',6);rr(-60+lerp(0,90,C((gp-.5)*2)),-1118,40,26,8,null,6);
 // body
 rr(-230,-1000,460,980,18,W,8);rr(-230,-1000,460,60,14,D,8);rr(-210,-30,40,30,6,D,6);rr(170,-30,40,30,6,D,6);
 // inside (visible as doors open)
 X.save();X.beginPath();X.rect(-215,-930,430,890);X.clip();X.fillStyle='#3a2616';X.fillRect(-215,-930,430,890);X.fillStyle='#8a8a8a';X.fillRect(-215,-880,430,10);
 const cols=['#e86a8a','#4a8fe0','#f2c14e','#2bb673','#ff8a3d','#ffffff'];for(let i=0;i<6;i++){const hx=-170+i*68,sw=Math.sin(t*2.4+i)*(o.mess?.18:.04);X.save();X.translate(hx,-875);X.rotate(sw);
  X.strokeStyle='#bbb';X.lineWidth=4;X.beginPath();X.moveTo(0,-8);X.lineTo(-26,16);X.lineTo(26,16);X.closePath();X.stroke();rr(-30,14,60,o.mess&&i%2?420:300,12,cols[i],5);X.restore();}
 if(o.mess){X.save();X.translate(60,-120);X.rotate(.5);rr(-60,-30,120,60,14,'#4a8fe0',5);X.restore();rr(-150,-110,90,80,10,'#c9a37a',5);}
 X.restore();
 // doors: each scales from its hinge
 [[-230,1],[230,-1]].forEach(([hx,dir])=>{X.save();X.translate(hx,0);X.scale(dir*(1-op*.85),1);X.globalAlpha=1;rr(0,-940,226,920,12,op>.05?'#b07c50':W,7);
  rr(26,-900,174,380,10,null,5);rr(26,-470,174,400,10,null,5);circ(200,-480,10,'#e6c46a',4);X.restore();});
 X.restore()}
// flyJunk3(x,y,t,o): stuff tossed out of a hiding place in arcs (socks, shirts, boxes, a shoe) = 'someone is searching' loop. o: n, dir (1 right / -1 left), spread
function flyJunk3(x,y,t,o={}){const n=o.n||5,dir=o.dir||1,sp_=o.spread||1;for(let i=0;i<n;i++){const u=((t*.9+i/n)%1),vx=dir*(160+(i*53)%140)*sp_,vy=-(380+(i*71)%200);
  const px=x+vx*u*1.6,py=y+vy*u*1.6+900*u*u*1.6*1.6/2.2;X.save();X.translate(px,py);X.rotate(u*7*dir+i);X.globalAlpha=C((1-u)*5);
  const k=i%4;if(k==0)rr(-34,-14,68,28,10,'#ff7aa8',5);else if(k==1){rr(-40,-30,80,60,10,'#f2c14e',5);X.fillStyle='#151515';}
  else if(k==2)rr(-36,-26,72,52,6,'#c9a37a',5);else ell(0,0,38,18,'#4a8fe0',5);X.restore()}}

// craft ladder 2026-12-06 13:00 (WHAT IS, Christmas photo + groomer): 
// fluffDog3(x,floorY,s,{t,fluff:0..1,wag,hat,col,flip}) = a poodle-ish dog; fluff 1 = one giant untrimmed curly CLOUD with only a nose + eye shine peeking
//   (cloud r≈250*s centred ~230*s above the floor), fluff 0 = freshly trimmed: face, topknot pom, legs, pom tail. hat = Santa hat (on the cloud or the head).
// selfTimer3(p) = screen-space camera viewfinder for a self-timer photo: corner brackets, blinking red dot + '3..2..1' chip (p 0..1 = countdown), flash at p=1.
// appPhone3(x,y,s,{t,n:5,badges,shake,names}) = a phone showing a grid of generic reminder apps, each with a red badge that ticks up (no brands).
function fluffDog3(x,y,s=1,o={}){const t=o.t||0,f=C(o.fluff==null?1:o.fluff),col=o.col||'#f4e7d0',sh=o.shade||'#d6bf98',OUT='#151515';
 X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);X.lineCap='round';X.lineJoin='round';
 X.save();X.globalAlpha=.22;X.fillStyle='#1a1020';X.beginPath();X.ellipse(0,6,lerp(150,260,f),26,0,0,7);X.fill();X.restore();
 const wg=o.wag?Math.sin(t*14):Math.sin(t*2)*.2,bob=Math.abs(Math.sin(t*(o.wag?7:1.5)))*(o.wag?10:3);
 // trimmed dog underneath
 if(f<.97){X.save();X.translate(0,-bob*.5);
  for(const lx of[-95,-55,55,95]){X.strokeStyle=OUT;X.lineWidth=40;X.beginPath();X.moveTo(lx,-150);X.lineTo(lx+(lx>0?6:-6),-14);X.stroke();X.strokeStyle=col;X.lineWidth=26;X.stroke();circ(lx+(lx>0?6:-6),-14,24,col,6)}
  X.save();X.translate(-150,-205);X.rotate(-.5+wg*.5);X.strokeStyle=OUT;X.lineWidth=18;X.beginPath();X.moveTo(0,0);X.lineTo(-30,-60);X.stroke();X.strokeStyle=col;X.lineWidth=8;X.stroke();circ(-34,-72,28,col,6);X.restore();
  X.fillStyle=col;X.strokeStyle=OUT;X.lineWidth=7;X.beginPath();X.ellipse(0,-180,150,72,0,0,7);X.fill();X.stroke();
  X.beginPath();X.ellipse(80,-235,48,70,.5,0,7);X.fill();X.stroke();
  const hy=-320;X.beginPath();X.ellipse(-8+95,hy,42,64,.15,0,7);X.fill();X.stroke();
  for(const ex of[30,160]){X.fillStyle=sh;X.beginPath();X.ellipse(ex,hy+20,26,52,ex<90?.2:-.2,0,7);X.fill();X.stroke()}
  circ(95,hy-6,78,col,7);circ(95,hy-88,36,col,6);
  circ(70,hy-14,13,OUT,0);circ(122,hy-14,13,OUT,0);circ(74,hy-18,4,'#fff',0);circ(126,hy-18,4,'#fff',0);
  X.fillStyle=OUT;X.beginPath();X.ellipse(96,hy+16,16,12,0,0,7);X.fill();
  X.strokeStyle=OUT;X.lineWidth=5;X.beginPath();X.arc(96,hy+30,26,.25,Math.PI-.25);X.stroke();
  X.fillStyle='#ff7a8a';X.beginPath();X.ellipse(100,hy+56,12,15+Math.sin(t*9)*3,0,0,7);X.fill();X.stroke();
  if(o.hat&&f<.5){X.save();X.translate(95,hy-110);X.rotate(-.2);path(()=>{X.moveTo(-60,10);X.quadraticCurveTo(0,-110,70,-60);X.lineTo(50,10);X.closePath()},'#d8303a',6);rr(-70,-4,140,34,17,'#fff',6);circ(76,-62,20,'#fff',5);X.restore()}
  X.restore()}
 // the fluff cloud
 if(f>0){const R=260*f,cy=-235-bob;X.save();X.translate(0,cy);X.rotate(wg*.035);X.globalAlpha=C(f*1.6);
  const B=[];for(let k=0;k<34;k++){const a=k/34*Math.PI*2,rr2=R*(.78+rnd(k)*.18);B.push([Math.cos(a)*rr2*1.08,Math.sin(a)*rr2*.92+(Math.sin(a)>0?R*.05:0),R*(.24+rnd(k+5)*.1)])}
  for(let k=0;k<10;k++){const a=rnd(k+40)*7,d=rnd(k+60)*R*.5;B.push([Math.cos(a)*d,Math.sin(a)*d,R*.4])}
  X.fillStyle=OUT;for(const[bx,by,br]of B){X.beginPath();X.arc(bx,by,br+7,0,7);X.fill()}
  X.fillStyle=col;for(const[bx,by,br]of B){X.beginPath();X.arc(bx,by,br,0,7);X.fill()}
  X.strokeStyle=sh;X.lineWidth=5;for(let k=0;k<46;k++){const a=rnd(k+90)*7,d=rnd(k+120)*R*.86,cx=Math.cos(a)*d*1.05,cy2=Math.sin(a)*d*.9;X.beginPath();X.arc(cx,cy2,10+rnd(k)*8,rnd(k+7)*6,rnd(k+7)*6+3.4);X.stroke()}
  if(f>.5){// peeking face: eye shines + nose
   const k2=C((f-.5)*2);X.globalAlpha=k2;const blink=(Math.sin(t*1.7)>.97)?.1:1;
   for(const ex of[-R*.12,R*.2]){X.fillStyle=OUT;X.beginPath();X.ellipse(ex+R*.12,-R*.12,9,9*blink,0,0,7);X.fill();circ(ex+R*.12+3,-R*.12-3,3,'#fff',0)}
   X.fillStyle=OUT;X.beginPath();X.ellipse(R*.16,R*.08,22,16,0,0,7);X.fill();circ(R*.16-6,R*.08-5,5,'rgba(255,255,255,.7)',0);
   X.save();X.globalAlpha=k2*.8;X.fillStyle=col;for(let k=0;k<5;k++){X.beginPath();X.arc(R*(-0.08+k*.08),-R*.2+Math.sin(t*3+k)*3,R*.07,0,7);X.fill()}X.restore();
   if(o.hat){X.save();X.translate(R*.05,-R*.9);X.rotate(-.18+wg*.05);path(()=>{X.moveTo(-80,14);X.quadraticCurveTo(0,-150,96,-80);X.lineTo(70,14);X.closePath()},'#d8303a',7);rr(-92,-6,184,44,22,'#fff',7);circ(102,-82,26,'#fff',6);X.restore()}}
  X.restore()}
 X.restore()}
function selfTimer3(p,o={}){if(p<=0)return;X.save();X.setTransform(1,0,0,1,0,0);const c=o.col||'rgba(255,255,255,.92)';X.strokeStyle=c;X.lineWidth=8;X.lineCap='round';
 const x0=150,x1=930,y0=330,y1=1560,L=70;for(const[x,y,dx,dy]of[[x0,y0,1,1],[x1,y0,-1,1],[x0,y1,1,-1],[x1,y1,-1,-1]]){X.beginPath();X.moveTo(x+dx*L,y);X.lineTo(x,y);X.lineTo(x,y+dy*L);X.stroke()}
 if(p<1){const n=3-Math.floor(p*3);const on=(p*12)%1<.55;circ(250,420,16,on?'#ff3b3b':'rgba(255,59,59,.3)',0);rr(290,388,150,64,32,'rgba(0,0,0,.55)',0);txt('⏱ '+n,365,420,40,'#fff',0,'900 ')}
 else{const k=C((p-1)/.35);X.globalAlpha=1-k;X.fillStyle='#fff';X.fillRect(0,0,1080,1920)}
 X.restore()}
function appPhone3(x,y,s=1,o={}){const t=o.t||0,n=o.n||5;X.save();X.translate(x+(o.shake?Math.sin(t*60)*o.shake*8:0),y);X.scale(s,s);X.rotate(o.rot||0);
 gshadow(0,470,240,.3);rr(-230,-440,460,880,60,'#151515',0);rr(-208,-410,416,820,44,'#22324f',0);
 const g=X.createLinearGradient(0,-410,0,410);g.addColorStop(0,'#3a5a8f');g.addColorStop(1,'#7b5aa6');X.fillStyle=g;X.beginPath();X.roundRect(-208,-410,416,820,44);X.fill();
 rr(-60,-398,120,26,13,'#151515',0);txt('9:41',-140,-370,24,'#fff',0,'800 ');
 const A=o.names||[['✅','ToDo+','#3ec46d'],['📅','Planner','#ff6b5a'],['📝','Notes','#ffcf3f'],['⏰','Alarms','#5aa8ff'],['🗒️','Lists','#b06bff'],['🔔','Remind','#ff8a3d']];
 for(let k=0;k<n;k++){const c=k%3,r=Math.floor(k/3),ax=-130+c*130,ay=-250+r*190,pop=eo(C((o.p==null?1:o.p)*n-k));if(pop<=0)continue;X.save();X.translate(ax,ay);X.scale(pop,pop);
  rr(-52,-52,104,104,26,A[k][2],5);txt(A[k][0],0,0,52,'#fff',0,'400 ');txt(A[k][1],0,82,22,'#fff',0,'800 ');
  const b=o.badges?Math.floor(3+k*4+t*2*(k+1))%99:0;if(b){circ(46,-46,24,'#ff2d2d',4);txt(String(b),46,-46,22,'#fff',0,'900 ')}X.restore()}
 X.restore()}

// 2026-12-06 18:00 FUN FACT 2 (pipeline/examples/cardpen_info/)
// flatTV3(x,y,s,{t,run:0..1 penalty run-up,frozen,expired:0..1 panel,goal:0..1}) wall/stand flat TV showing a football penalty
function flatTV3(x,y,s=1,o={}){const t=o.t||0,W=520,H=300;X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.3;ell(0,H/2+140,300,22,'#000',0);X.globalAlpha=1;
 rr(-150,H/2+20,300,110,10,'#3a2a20',5);rr(-130,H/2+40,120,70,6,'#4a3628',0);rr(10,H/2+40,120,70,6,'#4a3628',0);circ(100,H/2+75,5,'#3ef0ff',0);
 rr(-30,H/2,60,28,6,'#222',0);
 rr(-W/2-16,-H/2-16,W+32,H+32,14,'#151518',5);
 X.save();X.beginPath();X.rect(-W/2,-H/2,W,H);X.clip();
 for(let i=0;i<8;i++){X.fillStyle=i%2?'#3fa34d':'#4bb85a';X.fillRect(-W/2,-H/2+i*H/8,W,H/8)}
 X.fillStyle='#2b2b40';X.fillRect(-W/2,-H/2,W,46);for(let i=0;i<40;i++){circ(-W/2+8+i*13.5,-H/2+14+(i%3)*10,5,['#e0453a','#fff','#ffd23f','#3a7fd0'][i%4],0)}
 X.strokeStyle='#fff';X.lineWidth=4;X.strokeRect(-110,-H/2+50,220,70);X.beginPath();X.arc(0,60,30,0,7);X.stroke();
 // goal net
 X.strokeStyle='#fff';X.lineWidth=6;X.strokeRect(-80,-H/2+40,160,44);X.lineWidth=1.5;for(let i=-80;i<=80;i+=12){X.beginPath();X.moveTo(i,-H/2+40);X.lineTo(i,-H/2+84);X.stroke()}
 const run=o.frozen?.7:C(o.run==null?1:o.run),g=C(o.goal||0);
 // keeper
 const kx=o.frozen?0:(g>0?lerp(0,-60,g):Math.sin(t*6)*14);rr(kx-12,-H/2+60,24,30,6,'#ffd23f',0);circ(kx,-H/2+54,9,'#f0c49a',0);
 // player running up + ball
 const px=lerp(-40,-8,run),py=lerp(120,70,run);rr(px-11,py-30,22,30,6,'#e0453a',0);circ(px,py-38,9,'#8a5a3c',0);
 const bx=g>0?lerp(10,50,g):10,by=g>0?lerp(56,-H/2+60,g):56;circ(bx,by,8,'#fff',2);
 X.fillStyle='rgba(0,0,0,.55)';rr(-W/2+12,H/2-44,150,32,8,'rgba(0,0,0,.6)',0);txt(g>0?'2 - 1':'1 - 1',-W/2+87,H/2-22,22,'#fff',0,'900 ');
 if(o.frozen){X.fillStyle='rgba(20,20,30,.45)';X.fillRect(-W/2,-H/2,W,H)}
 const e=C(o.expired||0);if(e>0){X.save();X.translate(0,10);X.scale(eo(e),eo(e));rr(-200,-78,400,156,18,'#fff',0);rr(-200,-78,400,52,18,'#e0453a',0);X.fillStyle='#e0453a';X.fillRect(-200,-40,400,14);
  txt('⚠ CARD EXPIRED',0,-50,30,'#fff',0,'900 ');txt('Update your payment',0,6,26,'#333',0,'700 ');rr(-90,30,180,36,18,'#3a7fd0',0);txt('Update',0,49,22,'#fff',0,'800 ');X.restore()}
 if(g>.3){X.globalAlpha=C((g-.3)/.2)*(.6+.4*Math.sin(t*14));txt('GOAL!',0,10,96,'#ffd23f',0,'900 ');X.globalAlpha=1}
 X.restore();
 X.globalAlpha=.12;X.fillStyle='#fff';X.beginPath();X.moveTo(-W/2,-H/2);X.lineTo(-W/2+140,-H/2);X.lineTo(-W/2+40,H/2);X.lineTo(-W/2,H/2);X.fill();X.globalAlpha=1;
 if(!o.frozen||e<.5)glow(0,0,320,o.expired?'255,80,90':'120,220,140',.18);
 X.restore()}
// bankCard3(x,y,s,{exp,name,expired:0..1 stamp,rot,col}) bank card with chip, contactless arcs, expiry date and an EXPIRED stamp
// bankCard3(x,y,s,{exp,name,expired:0..1 stamp,rot,col}) bank card with chip, contactless arcs, expiry date and an EXPIRED stamp
function bankCard3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 X.globalAlpha=.3;rr(-158,-92,330,200,22,'#000',0);X.globalAlpha=1;
 const g=X.createLinearGradient(-170,-100,170,100);g.addColorStop(0,o.col||'#3a4fd0');g.addColorStop(1,'#7a3ad0');X.fillStyle=g;rr(-170,-104,340,208,22,null,0);X.fill();X.lineWidth=5;X.strokeStyle='#151515';X.stroke();
 X.globalAlpha=.15;circ(110,-60,90,'#fff',0);circ(150,40,70,'#fff',0);X.globalAlpha=1;
 rr(-130,-40,62,48,8,'#e8c45a',3);X.strokeStyle='#a8892a';X.lineWidth=2;X.beginPath();X.moveTo(-130,-16);X.lineTo(-68,-16);X.moveTo(-99,-40);X.lineTo(-99,8);X.stroke();
 X.strokeStyle='#fff';X.lineWidth=4;for(let i=0;i<3;i++){X.beginPath();X.arc(-40,-16,10+i*9,-.8,.8);X.stroke()}
 txt('•••• •••• •••• 4821',-10,40,26,'#fff',0,'800 ');txt('EXP '+(o.exp||'11/26'),70,80,24,'#fff',0,'900 ');txt(o.name||'DAD',-110,80,20,'#dfe0ff',0,'800 ');
 const e=C(o.expired||0);if(e>0){X.save();X.rotate(-.18);X.scale(lerp(1.8,1,eo(e)),lerp(1.8,1,eo(e)));X.globalAlpha=C(e*3);X.strokeStyle='#e0453a';X.lineWidth=8;rr(-150,-40,300,80,10,null,0);X.stroke();txt('EXPIRED',0,14,56,'#e0453a',0,'900 ');X.restore()}
 X.restore()}
// ===== craft ladder 2026-12-06 22:00 (show-and-tell potato, example pipeline/examples/spud_kinetic/) =====
// spud3(x,y,s,{rot,face:0..1 marker face draws on,eyes:2|1|0 googly eyes left,wink,smile,t}) potato with a marker face; (x,y) = centre. eyes=1 = one googly eye fell off.
// toyRocket3(x,y,s,{rot,flame,t}) toy rocket, (x,y) = bottom centre, points up. teddy3(x,y,s,{rot,t}) teddy bear, (x,y)=centre. robotToy3(x,y,s,{rot,t}) tin robot, (x,y)=bottom.
// fruitBowl3(x,y,s,{t,spud:{...}}) fruit bowl with apples/banana and optionally the potato sitting on top; (x,y) = bottom centre.
// showRug3(x,y,s,{t}) round classroom carpet with stars (ellipse on the floor). googlyFall3(x,y,p) a falling googly eye.
function googly3(x,y,r,t,look){circ(x,y,r,'#fff',4);circ(x+Math.cos(t*5)*r*.25+(look||0)*r*.3,y+r*.3+Math.sin(t*7)*r*.1,r*.48,'#151515',0)}
function spud3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 X.fillStyle='#c8955a';X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();for(let k=0;k<=24;k++){const a=k/24*6.283,r=1+Math.sin(a*3+.6)*.06+Math.sin(a*5)*.04;X.lineTo(Math.cos(a)*110*r,Math.sin(a)*80*r)}X.closePath();X.fill();X.stroke();
 X.save();X.clip();X.globalAlpha=.25;circ(-30,-35,60,'#f0c88a',0);X.globalAlpha=.35;circ(30,40,70,'#9a6a38',0);X.restore();X.globalAlpha=1;
 for(const[a,b]of[[-70,30],[60,-40],[80,30],[-20,55]]){circ(a,b,5,'#7a5230',0)}
 const f=o.face==null?1:C(o.face);
 if(f>0){X.strokeStyle='#151515';X.lineWidth=7;X.lineCap='round';X.beginPath();if(o.smile===0){X.moveTo(-34,30);X.lineTo(34,30*1)}else X.arc(0,8,40,.35,.35+(Math.PI-.7)*f);X.stroke()}
 const e=o.eyes==null?2:o.eyes;if(e>=1)googly3(-34,-20,24,t,o.look);if(e>=2){if(o.wink){X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.arc(34,-18,18,3.4,6.0);X.stroke()}else googly3(34,-20,24,t+1,o.look)}
 if(e<2&&!o.wink){X.globalAlpha=.6;circ(34,-20,16,'#e8d6a8',0);X.globalAlpha=1}
 X.restore()}
function googlyFall3(x,y,p,t){if(p<=0||p>=1)return;const yy=y+p*p*420,xx=x+p*90;X.save();X.translate(xx,yy);X.rotate(p*9);googly3(0,0,24,t||0);X.restore()}
function toyRocket3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 if(o.flame){const fl=1+Math.sin(t*30)*.15;X.fillStyle='#ffb02e';X.beginPath();X.moveTo(-26,0);X.quadraticCurveTo(0,90*fl,26,0);X.fill();X.fillStyle='#fff3a0';X.beginPath();X.moveTo(-13,0);X.quadraticCurveTo(0,50*fl,13,0);X.fill()}
 X.fillStyle='#e8584a';X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.moveTo(-40,-20);X.lineTo(-80,10);X.lineTo(-40,-70);X.closePath();X.fill();X.stroke();X.beginPath();X.moveTo(40,-20);X.lineTo(80,10);X.lineTo(40,-70);X.closePath();X.fill();X.stroke();
 X.fillStyle='#f4f6fb';X.beginPath();X.moveTo(-40,0);X.lineTo(-40,-170);X.quadraticCurveTo(0,-280,40,-170);X.lineTo(40,0);X.closePath();X.fill();X.stroke();
 X.save();X.clip();X.fillStyle='#e8584a';X.fillRect(-50,-300,100,70);X.globalAlpha=.18;X.fillStyle='#000';X.fillRect(15,-300,40,300);X.restore();
 circ(0,-130,22,'#4dabf7',6);X.globalAlpha=.6;circ(-7,-137,7,'#fff',0);X.globalAlpha=1;rr(-44,-12,88,16,6,'#ffd23f',5);X.restore()}
function teddy3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);const c='#b07a48',c2='#e6c49a';
 for(const sx of[-1,1]){circ(sx*55,-95,24,c,5);circ(sx*55,-95,11,c2,0)}circ(0,-50,70,c,6);ell(0,-28,32,24,c2,4);circ(0,-38,10,'#151515',0);circ(-24,-62,8,'#151515',0);circ(24,-62,8,'#151515',0);
 ell(0,60,62,70,c,6);ell(0,66,34,40,c2,0);for(const sx of[-1,1]){ell(sx*62,30,20,34,c,5);ell(sx*38,122,26,20,c,5)}rr(-30,0,60,14,6,'#e8584a',3);X.restore()}
function robotToy3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 rr(-34,-40,24,40,6,'#8a96a8',5);rr(10,-40,24,40,6,'#8a96a8',5);rr(-50,-140,100,104,12,'#aab6c8',6);circ(-20,-100,9,'#ff6b6b',0);circ(0,-100,9,'#ffd23f',0);circ(20,-100,9,'#69db7c',0);
 rr(-42,-230,84,80,14,'#c9d3e2',6);circ(-17,-192,12,'#151515',0);circ(17,-192,12,'#151515',0);X.globalAlpha=.5+.5*Math.sin(t*6);circ(-17,-192,6,'#7cf0ff',0);circ(17,-192,6,'#7cf0ff',0);X.globalAlpha=1;
 line([[0,-230],[0,-262]],5,'#151515');circ(0,-268,10,'#ff6b6b',4);X.restore()}
function fruitBowl3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);gshadow(0,0,190,.25);
 circ(-80,-110,46,'#e8584a',5);circ(70,-112,44,'#7bc86c',5);X.fillStyle='#ffd23f';X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.moveTo(-120,-120);X.quadraticCurveTo(0,-40,120,-150);X.quadraticCurveTo(0,-70,-120,-120);X.fill();X.stroke();
 if(o.spud)spud3(0,-170,.62,Object.assign({t},o.spud));
 X.fillStyle='#4dabf7';X.beginPath();X.moveTo(-180,-90);X.quadraticCurveTo(-170,0,-60,0);X.lineTo(60,0);X.quadraticCurveTo(170,0,180,-90);X.closePath();X.fill();X.stroke();
 X.globalAlpha=.3;X.strokeStyle='#fff';X.lineWidth=6;X.beginPath();X.moveTo(-150,-70);X.quadraticCurveTo(-140,-25,-90,-15);X.stroke();X.globalAlpha=1;X.restore()}
function showRug3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);ell(0,0,520,120,'#4a7fd0',6);ell(0,0,440,96,'#5a90e0',0);
 for(let k=0;k<9;k++){const a=k/9*6.283;X.save();X.translate(Math.cos(a)*380,Math.sin(a)*78);X.scale(1,.3);txt('★',0,20,70,['#ffd23f','#ff8fab','#7cf0a0'][k%3],0,'900 ');X.restore()}
 ell(0,0,170,36,'#ffd23f',0);X.restore()}

// ---------- craft ladder 2026-12-07 08:00 REMINDER (window_kinetic): WINTER BEDROOM / OPEN-WINDOW kit ----------
// winterRoom3(t,{open:0..1,cold:0..1,drift:0..1,temp:'12°',sill:0..1,outMan:0..1,frost:0..1}) kid's bedroom with a big casement window
// (glass x 300..780, y 380..980) onto a snowy morning street (roofs, smoking chimneys, lamp post, snowy fir, a walker with a sledge);
// open = both sashes swing INTO the room + curtains blow; cold tints the room icy blue (0 = warm peach); drift = snow heap under the window;
// temp = wall thermometer (x 190) text; outMan = little snowman sitting on the OUTSIDE sill looking in; frost = frost ferns on closed glass.
const WR3={wx:300,wy:380,ww:480,wh:600,floor:1450};
function winterRoom3(t,o={}){const cold=C(o.cold??0),op=C(o.open??0),{wx:WX,wy:WY,ww:WW,wh:WH}=WR3;
 const g=X.createLinearGradient(0,0,0,1450);g.addColorStop(0,hexmix3('#ffdcc0','#d6e8f6',cold));g.addColorStop(1,hexmix3('#f2b48c','#a8c8e4',cold));X.fillStyle=g;X.fillRect(-1500,-1500,4200,2960);
 X.fillStyle=`rgba(255,255,255,${lerp(.18,.28,cold)})`;for(let i=-12;i<30;i++)X.fillRect(i*60,-200,18,1650);
 // little stars wallpaper border
 X.fillStyle=hexmix3('#e08a5a','#7fa6d0',cold);for(let i=-10;i<28;i++){X.save();X.translate(i*70+20,300);X.rotate(i);X.beginPath();for(let k=0;k<5;k++){const a=k*1.2566-1.57;X.lineTo(Math.cos(a)*12,Math.sin(a)*12);X.lineTo(Math.cos(a+.628)*5,Math.sin(a+.628)*5)}X.closePath();X.fill();X.restore()}
 // OUTSIDE
 X.save();X.beginPath();X.roundRect(WX,WY,WW,WH,16);X.clip();
 const sg=X.createLinearGradient(0,WY,0,WY+WH);sg.addColorStop(0,'#9fc3e6');sg.addColorStop(1,'#eaf2fa');X.fillStyle=sg;X.fillRect(WX,WY,WW,WH);
 // far roofs
 for(let i=0;i<6;i++){const hx=WX-40+i*100,hw=110,hh=150+rnd(i+4)*90,hy=WY+WH-90-hh;X.fillStyle=['#c98a7a','#9fb0c8','#d8b48a','#b9a0c0','#a8c4b0','#d0a090'][i];X.fillRect(hx,hy,hw,hh+120);
  path(()=>{X.moveTo(hx-12,hy);X.lineTo(hx+hw/2,hy-60);X.lineTo(hx+hw+12,hy);X.closePath()},'#f7fbff',4,'#8aa0b8');
  rr(hx+hw*.65,hy-70,18,40,3,'#8a6a5a',3);for(let k=0;k<4;k++){const ph=(t*.4+k*.25+i*.13)%1;X.globalAlpha=(1-ph)*.6;circ(hx+hw*.65+9+Math.sin(t+k)*6+ph*30,hy-80-ph*90,8+ph*16,'#ffffff',0);X.globalAlpha=1}
  for(let r=0;r<2;r++)for(let c=0;c<2;c++){X.fillStyle=rnd(i*7+r*3+c)>.4?'#ffd88a':'#6a7f9a';X.fillRect(hx+18+c*46,hy+30+r*55,26,30)}}
 // snowy ground + fence + fir + lamp + walker with sledge
 X.fillStyle='#ffffff';X.fillRect(WX,WY+WH-95,WW,120);X.fillStyle='rgba(150,180,215,.35)';X.fillRect(WX,WY+WH-95,WW,10);
 for(let i=0;i<10;i++){rr(WX+10+i*50,WY+WH-140,12,60,3,'#e8eef6',3)}line([[WX,WY+WH-120],[WX+WW,WY+WH-120]],6,'#d8e2ee');
 const fx=WX+80,fy=WY+WH-90;for(let k=0;k<4;k++){const w=90-k*18,yy=fy-40-k*55;path(()=>{X.moveTo(fx-w,yy);X.lineTo(fx,yy-80);X.lineTo(fx+w,yy);X.closePath()},'#2f6a4a',4);path(()=>{X.moveTo(fx-w*.8,yy-8);X.quadraticCurveTo(fx,yy-30,fx+w*.8,yy-8);X.lineTo(fx+w*.5,yy-30);X.lineTo(fx-w*.5,yy-30);X.closePath()},'#ffffff',0)}
 const lx=WX+WW-90;line([[lx,WY+WH-90],[lx,WY+250]],8,'#2b3446');circ(lx,WY+245,16,'#ffe9a8',4);glow(lx,WY+245,70,'255,230,160',.35);rr(lx-22,WY+222,44,10,5,'#ffffff',0);
 const wk=((t*55)%(WW+200))-100;X.save();X.translate(WX+wk,WY+WH-70);circ(0,-70,14,'#f3d0b0',3);rr(-14,-56,28,40,8,'#d8343f',3);line([[-6,-16],[-10,0]],5,'#151515');line([[6,-16],[10,0]],5,'#151515');rr(-18,-86,36,12,6,'#2a6fd0',0);line([[-14,-40],[-60,-6]],3,'#6a4a2a');rr(-90,-10,46,10,4,'#c0392b',3);X.restore();
 // falling snow outside
 for(let i=0;i<70;i++){const sx=WX+((rnd(i)*WW+t*(20+rnd(i+3)*30)+Math.sin(t+i)*10)%WW),sy=WY+((rnd(i+9)*WH+t*(60+rnd(i+5)*70))%WH);circ(sx,sy,2+rnd(i+1)*3.5,'#ffffff',0)}
 X.restore();
 // little snowman sitting on the OUTSIDE sill (payoff)
 if(o.outMan){X.save();X.globalAlpha=C(o.outMan);miniSnowman3(WX+WW*.66,WY+WH-6,.62,{t,look:[-.4,0],sad:1,hat:'#e0484f'});X.restore()}
 // frost ferns on the glass (closed only)
 if(o.frost){X.save();X.beginPath();X.roundRect(WX,WY,WW,WH,16);X.clip();X.globalAlpha=.55*C(o.frost);X.strokeStyle='#ffffff';X.lineWidth=3;
  for(let k=0;k<14;k++){const bx=WX+(k%2?WW:0),by=WY+rnd(k+2)*WH,dir=k%2?-1:1;X.beginPath();X.moveTo(bx,by);let px=bx,py=by;for(let j=0;j<7;j++){const nx=px+dir*(18+rnd(k*9+j)*14),ny=py-8+rnd(k+j)*16;X.lineTo(nx,ny);X.moveTo(nx,ny);X.lineTo(nx-dir*8,ny-12);X.moveTo(nx,ny);X.lineTo(nx-dir*8,ny+12);X.moveTo(nx,ny);px=nx;py=ny}X.stroke()}X.restore()}
 // frame + sill + sashes
 X.lineJoin='round';X.strokeStyle='#151515';X.lineWidth=40;X.beginPath();X.roundRect(WX-10,WY-10,WW+20,WH+20,20);X.stroke();X.strokeStyle='#ffffff';X.lineWidth=28;X.stroke();X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.roundRect(WX+4,WY+4,WW-8,WH-8,14);X.stroke();
 const a=op*1.2,hw=WW/2,pw=hw*Math.cos(a),sk=Math.sin(a)*46;
 for(const side of[-1,1]){const hx=side<0?WX:WX+WW,ex=hx-side*pw;
  X.fillStyle=op>0?'rgba(200,225,250,.28)':'rgba(220,235,250,.18)';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(hx,WY);X.lineTo(ex,WY-sk);X.lineTo(ex,WY+WH+sk);X.lineTo(hx,WY+WH);X.closePath();X.fill();X.stroke();
  X.strokeStyle='#ffffff';X.lineWidth=13;X.beginPath();X.moveTo(hx,WY);X.lineTo(ex,WY-sk);X.lineTo(ex,WY+WH+sk);X.lineTo(hx,WY+WH);X.closePath();X.stroke();X.strokeStyle='#151515';X.lineWidth=4;X.stroke();
  X.strokeStyle='#ffffff';X.lineWidth=9;X.beginPath();X.moveTo(hx,WY+WH*.5);X.lineTo(ex,WY+WH*.5);X.stroke();
  X.globalAlpha=.5;X.strokeStyle='#ffffff';X.lineWidth=6;X.beginPath();X.moveTo(lerp(hx,ex,.25),WY+40);X.lineTo(lerp(hx,ex,.45),WY+140);X.stroke();X.globalAlpha=1;
  rr(ex-side*14-6,WY+WH*.5-30,12,60,6,'#c9a24a',3)}
 // sill + snow on it
 rr(WX-50,WY+WH+14,WW+100,34,10,'#ffffff',7);const sl=C(o.sill??op);if(sl>0){path(()=>{X.moveTo(WX-40,WY+WH+16);for(let k=0;k<=12;k++){const xx=WX-40+k*(WW+80)/12;X.lineTo(xx,WY+WH+16-sl*(18+Math.sin(k*1.7)*10))}X.lineTo(WX+WW+40,WY+WH+16);X.closePath()},'#f7fbff',4,'#9ab4d0')}
 // curtains (blow inward when open)
 const cc=hexmix3('#e8735a','#6f8fc8',cold);for(const side of[-1,1]){const cx=side<0?WX-70:WX+WW+70,sw=Math.sin(t*1.2+side)*10+op*side*-1*(40+Math.sin(t*5+side)*25);X.fillStyle=cc;X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(cx-55,WY-70);X.lineTo(cx+55,WY-70);X.quadraticCurveTo(cx+40+sw,WY+320,cx+60+sw*1.6,WY+WH+80);X.lineTo(cx-50+sw*1.4,WY+WH+80);X.quadraticCurveTo(cx-40+sw*.5,WY+300,cx-55,WY-70);X.closePath();X.fill();X.stroke();
  X.strokeStyle='rgba(255,255,255,.35)';X.lineWidth=4;for(let k=-1;k<=1;k++){X.beginPath();X.moveTo(cx+k*25,WY-60);X.quadraticCurveTo(cx+k*25+sw*.6,WY+300,cx+k*25+sw*1.4,WY+WH+70);X.stroke()}}
 line([[WX-150,WY-70],[WX+WW+150,WY-70]],12,'#8a6a4a');circ(WX-150,WY-70,12,'#8a6a4a',4);circ(WX+WW+150,WY-70,12,'#8a6a4a',4);
 // radiator under the window (icicles when cold, heat shimmer when warm)
 const RX=WX+30,RY=WY+WH+80;rr(RX,RY,WW-60,150,14,hexmix3('#f4f4f4','#e2ecf6',cold),6);for(let k=1;k<9;k++)line([[RX+k*(WW-60)/9,RY+14],[RX+k*(WW-60)/9,RY+136]],4,'rgba(0,0,0,.18)');
 if(cold>.5){for(let k=0;k<8;k++){const ix=RX+20+k*52,il=20+rnd(k+3)*26;path(()=>{X.moveTo(ix-7,RY+150);X.lineTo(ix,RY+150+il);X.lineTo(ix+7,RY+150)},'#dff2ff',3,'#8ab0d8')}}
 else{X.strokeStyle='rgba(255,170,90,.35)';X.lineWidth=4;for(let k=0;k<5;k++){X.beginPath();const bx=RX+50+k*85;for(let j=0;j<6;j++){X.lineTo(bx+Math.sin(t*4+j+k)*8,RY-10-j*22)}X.stroke()}}
 // thermometer (left wall)
 const TX=200,TY=560;rr(TX-40,TY-120,80,300,30,'#ffffff',6);rr(TX-10,TY-95,20,220,10,'#eef2f6',3);const lvl=lerp(150,60,cold);rr(TX-10,TY+125-lvl-20,20,lvl+20,10,cold>.5?'#3a8be0':'#e0483f',0);circ(TX,TY+132,22,cold>.5?'#3a8be0':'#e0483f',5);
 for(let k=0;k<6;k++)line([[TX+12,TY-80+k*36],[TX+24,TY-80+k*36]],3,'#151515');if(o.temp)txt(o.temp,TX,TY-160,44,cold>.5?'#1f5fae':'#c0392b',10);
 // shelf with toys + poster (left / right walls)
 rr(120,820,190,22,6,'#9a6a40',5);rr(140,740,40,80,6,'#3a8be0',4);rr(185,760,36,60,6,'#ffd23f',4);path(()=>{X.moveTo(250,820);X.lineTo(250,750);X.quadraticCurveTo(270,700,290,750);X.lineTo(290,820);X.closePath()},'#e0483f',4);circ(270,770,9,'#bfe6ff',3);
 rr(850,430,120,170,8,'#fff6e0',6);path(()=>{X.moveTo(870,570);X.quadraticCurveTo(900,470,950,520);X.lineTo(955,570);X.closePath()},'#5aa86a',3);circ(935,500,8,'#151515',0);
 // floor + rug
 const fg=X.createLinearGradient(0,1450,0,1950);fg.addColorStop(0,hexmix3('#c88f62','#a9a6b6',cold));fg.addColorStop(1,hexmix3('#a46c46','#8a8aa0',cold));X.fillStyle=fg;X.fillRect(-1500,1450,4200,1500);
 X.strokeStyle='rgba(0,0,0,.15)';X.lineWidth=3;for(let k=0;k<12;k++){X.beginPath();X.moveTo(-200+k*130,1452);X.lineTo(-700+k*230,1950);X.stroke()}line([[-1500,1452],[2700,1452]],8,'#151515');
 ell(560,1760,440,85,hexmix3('#3fa39a','#8fb8d8',cold),7);ell(560,1760,350,62,null,4);
 // cold light shaft + drift
 X.save();X.globalCompositeOperation='screen';X.globalAlpha=lerp(.14,.26,cold);X.fillStyle=cold>.5?'#cfe6ff':'#ffd8a0';X.beginPath();X.moveTo(WX,WY+WH);X.lineTo(WX+WW,WY+WH);X.lineTo(WX+WW+160,1950);X.lineTo(WX-160,1950);X.closePath();X.fill();X.restore();
 if(o.drift)snowDrift3(540,1500,330*C(o.drift),70*C(o.drift),t);}
// snowDrift3(x,y,w,h,t) soft snow heap (x,y = bottom centre) with blue shading + twinkles
function snowDrift3(x,y,w,h,t=0){if(w<4)return;path(()=>{X.moveTo(x-w,y);X.bezierCurveTo(x-w*.8,y-h*.9,x-w*.3,y-h*1.2,x,y-h);X.bezierCurveTo(x+w*.3,y-h*1.25,x+w*.75,y-h*.8,x+w,y);X.closePath()},'#f8fcff',6);
 X.save();X.globalAlpha=.25;path(()=>{X.moveTo(x-w*.7,y);X.quadraticCurveTo(x,y-h*.45,x+w*.8,y);X.closePath()},'#8fb2dc',0);X.restore();
 for(let k=0;k<6;k++){const tw=.5+.5*Math.sin(t*4+k*2.1);circ(x-w*.6+k*w*.24,y-h*(.5+.3*Math.sin(k)),2+tw*3,'#ffffff',0)}}
// miniSnowman3(x,y,s,{t,look:[x,y],sad,hat:'<col>',wave}) little 2D snowman (y = bottom)
function miniSnowman3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);gshadow(0,0,90,.25);const bob=Math.sin(t*3)*3;
 circ(0,-60,62,'#fbfdff',6);circ(0,-160+bob*.5,46,'#fbfdff',6);circ(0,-240+bob,36,'#fbfdff',6);for(const k of[0,1,2])circ(0,-185+k*28+bob*.5,5,'#151515',0);
 const wv=o.wave?Math.sin(t*8)*.4:0;line([[-40,-170],[-95,-205-wv*60]],6,'#6a4426');line([[40,-170],[95,-200]],6,'#6a4426');
 const lk=o.look||[0,0];circ(-12+lk[0]*6,-250+bob,5,'#151515',0);circ(12+lk[0]*6,-250+bob,5,'#151515',0);path(()=>{X.moveTo(-4+lk[0]*6,-238+bob);X.lineTo(34+lk[0]*10,-232+bob);X.lineTo(-4+lk[0]*6,-228+bob);X.closePath()},'#ff8a2a',3);
 X.strokeStyle='#151515';X.lineWidth=4;X.beginPath();if(o.sad)X.arc(lk[0]*6,-212+bob,10,3.6,5.8);else X.arc(lk[0]*6,-226+bob,11,.3,2.8);X.stroke();
 if(o.hat){path(()=>{X.moveTo(-34,-262+bob);X.quadraticCurveTo(0,-320+bob,34,-262+bob);X.closePath()},o.hat,5);rr(-38,-270+bob,76,16,8,'#ffffff',4);circ(0,-318+bob,10,'#ffffff',4)}
 X.restore()}
// snowIn3(t,k,{n}) snowflakes streaming IN through the open window towards the camera (draw last, after the characters, for depth); k = strength 0..1
function snowIn3(t,k=1,o={}){if(k<=0)return;const {wx:WX,wy:WY,ww:WW,wh:WH}=WR3,n=o.n||90;
 for(let i=0;i<n;i++){const ph=(t*.32+rnd(i))%1,sx=WX+40+rnd(i+7)*(WW-80),sy=WY+60+rnd(i+13)*(WH-120),ex=sx+(sx-540)*1.4+(rnd(i+5)-.5)*500,ey=1500+rnd(i+3)*500;
  const xx=lerp(sx,ex,ph)+Math.sin(t*3+i)*18,yy=lerp(sy,ey,ph*ph*.6+ph*.4);X.globalAlpha=k*Math.min(1,ph*5)*(1-ph*.3);circ(xx,yy,3+ph*13,'#ffffff',ph>.6?2:0);}
 X.globalAlpha=1}
// breath3(x,y,t,k) frosty breath puffs from a mouth (x,y), drifting left/up
function breath3(x,y,t,k=1,dir=1){if(k<=0)return;for(let j=0;j<3;j++){const ph=(t*.9+j/3)%1;X.globalAlpha=k*(1-ph)*.7;circ(x+dir*ph*70,y-ph*40,10+ph*26,'#ffffff',0)}X.globalAlpha=1}

// craft ladder 2026-12-07 10:00 FUN FACT (collie boots chase): collie3(x,groundY,s,{t,pose:'run'|'sit'|'lie',speed,look,happy,flip,carry:fn(wx,wy),zzz,tongue,col,patch})
// side-view black-and-white border collie (front = +x): gallop cycle with body bounce, flapping ears, plume tail, white blaze/collar/chest, sit + sleep poses;
// carry draws an object in the mouth at WORLD coords (like holdR). boots3(x,y,s,{rot,mud,col,swing,t}) a pair of football boots dangling by their tied laces (y = lace knot).
function collie3(x,y,s=1,o={}){const t=o.t||0,pose=o.pose||'run',sp=o.speed||1,OUT='#151515',B=o.col||'#1d1d24',W='#f6f3ee',fl=o.flip?-1:1;
 const ph=t*9*sp,bob=pose==='run'?Math.abs(Math.sin(ph))*-26:0;let mouth=null;
 X.save();X.translate(x,y);X.scale(s*fl,s);X.lineCap='round';X.lineJoin='round';
 X.save();X.globalAlpha=.22;X.fillStyle='#10101a';X.beginPath();X.ellipse(0,6,pose==='lie'?230:200,22,0,0,7);X.fill();X.restore();
 const leg=(x0,y0,a,len,col)=>{const ex=x0+Math.sin(a)*len,ey=y0+Math.cos(a)*len;X.strokeStyle=OUT;X.lineWidth=30;X.beginPath();X.moveTo(x0,y0);X.lineTo(ex,ey);X.stroke();X.strokeStyle=col;X.lineWidth=18;X.stroke();X.fillStyle=W;X.strokeStyle=OUT;X.lineWidth=5;X.beginPath();X.ellipse(ex+8,ey,20,12,0,0,7);X.fill();X.stroke()};
 if(pose==='run'){X.translate(0,bob);const by=-150,str=Math.sin(ph);
  // tail plume streaming back
  X.save();X.translate(-150,by-20);X.rotate(-.35+Math.sin(ph*.5)*.25);path(()=>{X.moveTo(0,-14);X.quadraticCurveTo(-90,-40,-170,10+Math.sin(ph)*12);X.quadraticCurveTo(-120,26,-60,28);X.quadraticCurveTo(-20,24,0,16);X.closePath()},B,8);path(()=>{X.moveTo(-170,10+Math.sin(ph)*12);X.quadraticCurveTo(-150,0,-125,16);X.quadraticCurveTo(-150,26,-170,10+Math.sin(ph)*12)},W,0);X.restore();
  // far legs (darker)
  leg(-105,by+40,.9*str+.2,120,'#2a2a33');leg(95,by+40,-.9*str-.1,118,'#2a2a33');
  // body
  ell(0,by,175,72,B,9,-.04);path(()=>{X.ellipse(60,by+30,90,38,-.1,0,7)},W,0);
  // near legs
  leg(-115,by+40,-.95*str+.2,124,B);leg(110,by+40,.95*str-.1,120,B);
  // neck + head
  const hx=185,hy=by-70+Math.sin(ph*2)*4;path(()=>{X.moveTo(110,by-40);X.quadraticCurveTo(150,by-110,hx,hy-10);X.lineTo(hx+30,hy+60);X.quadraticCurveTo(150,by+20,120,by+30);X.closePath()},B,8);
  path(()=>{X.moveTo(135,by-10);X.quadraticCurveTo(165,by-60,hx+5,hy+40);X.lineTo(hx+30,hy+60);X.quadraticCurveTo(150,by+20,128,by+28);X.closePath()},W,0);
  mouth=_collieHead(hx,hy,t,o,ph,1);}
 else if(pose==='sit'){const wa=o.happy?Math.sin(t*14)*.4:Math.sin(t*2)*.1;
  X.save();X.translate(-110,-30);X.rotate(-1.2+wa);path(()=>{X.moveTo(0,-12);X.quadraticCurveTo(-60,-30,-130,0);X.quadraticCurveTo(-80,24,0,14);X.closePath()},B,8);X.restore();
  ell(-60,-70,95,72,B,9);ell(-10,-12,46,18,W,6);
  path(()=>{X.moveTo(-60,-120);X.quadraticCurveTo(-10,-290,60,-300);X.lineTo(95,-220);X.quadraticCurveTo(80,-60,40,-20);X.lineTo(-40,-30);X.closePath()},B,9);
  path(()=>{X.moveTo(20,-270);X.quadraticCurveTo(70,-240,70,-130);X.quadraticCurveTo(60,-50,30,-30);X.quadraticCurveTo(0,-150,20,-270)},W,0);
  for(const lx of[30,70]){X.strokeStyle=OUT;X.lineWidth=26;X.beginPath();X.moveTo(lx,-120);X.lineTo(lx+6,-12);X.stroke();X.strokeStyle=W;X.lineWidth=14;X.stroke();X.fillStyle=W;X.strokeStyle=OUT;X.lineWidth=5;X.beginPath();X.ellipse(lx+16,-8,22,12,0,0,7);X.fill();X.stroke()}
  mouth=_collieHead(80,-320,t,o,0,0);}
 else{// lie: asleep on its side-front, chin on paws
  X.save();X.translate(-170,-40);X.rotate(.25+Math.sin(t*1.5)*.05);path(()=>{X.moveTo(0,-12);X.quadraticCurveTo(-70,-10,-120,30);X.quadraticCurveTo(-60,30,0,14);X.closePath()},B,8);X.restore();
  const br=1+Math.sin(t*2.2)*.025;X.save();X.translate(-30,-62);X.scale(1,br);ell(0,0,165,62,B,9);path(()=>X.ellipse(50,24,90,28,0,0,7),W,0);X.restore();
  for(const lx of[120,165]){rr(lx-40,-34,110,30,15,W,5)}
  mouth=_collieHead(150,-90,t,Object.assign({},o,{sleep:1}),0,0);
  if(o.zzz!==0){X.save();X.scale(fl,1);for(let k=0;k<3;k++){const q=(t*.5+k/3)%1;X.globalAlpha=Math.sin(q*Math.PI);X.font=`900 ${34+k*10}px Inter`;X.fillStyle='#fff';X.strokeStyle=OUT;X.lineWidth=6;X.strokeText('z',fl*(200+q*60+k*14),-170-q*120);X.fillText('z',fl*(200+q*60+k*14),-170-q*120)}X.restore()}}
 let mw=null;if(mouth){const m=X.getTransform();mw={x:m.a*mouth[0]+m.c*mouth[1]+m.e,y:m.b*mouth[0]+m.d*mouth[1]+m.f}}
 X.restore();
 if(o.carry&&mw){const inv=X.getTransform().inverse();const wx=inv.a*mw.x+inv.c*mw.y+inv.e,wy=inv.b*mw.x+inv.d*mw.y+inv.f;o.carry(wx,wy)}}
function _collieHead(hx,hy,t,o,ph,run){const OUT='#151515',B=o.col||'#1d1d24',W='#f6f3ee';X.save();X.translate(hx,hy);X.rotate((o.tilt||0)*Math.PI/180);
 // ears (flap when running)
 for(const d of[-1,1]){X.save();X.translate(-20+d*22,-62);X.rotate(-.3+d*.25+(run?Math.sin(ph*2+d)*.35:0));path(()=>{X.moveTo(-18,8);X.quadraticCurveTo(-6,-60,10,-66);X.quadraticCurveTo(26,-40,22,10);X.closePath()},B,7);path(()=>{X.moveTo(-6,2);X.quadraticCurveTo(2,-40,10,-48);X.quadraticCurveTo(16,-30,12,2);X.closePath()},'#d98f8f',0);X.restore()}
 ell(0,0,74,66,B,8);
 // muzzle + white blaze
 path(()=>{X.moveTo(-6,-64);X.quadraticCurveTo(10,-20,20,10);X.quadraticCurveTo(60,4,104,22);X.quadraticCurveTo(116,44,96,58);X.quadraticCurveTo(40,70,0,50);X.quadraticCurveTo(-14,0,-6,-64)},W,8);
 circ(108,30,13,OUT,0);
 const lk=o.look||[1,0];if(o.sleep){X.strokeStyle=OUT;X.lineWidth=6;X.beginPath();X.arc(34,-8,13,.2,Math.PI-.2);X.stroke()}
 else{ell(34,-12,15,18,'#fff',5);circ(37+lk[0]*5,-12+lk[1]*5,8,OUT,0);circ(40+lk[0]*5,-16+lk[1]*5,3,'#fff',0);if(o.happy){X.strokeStyle=OUT;X.lineWidth=6;X.beginPath();X.arc(34,-32,14,Math.PI+.4,-.4);X.stroke()}}
 let m=[96,58];if(o.tongue&&!o.carry){path(()=>{X.ellipse(70,70,14,24,.2,0,7)},'#ff7a8a',5)}
 X.restore();return [hx+m[0]*Math.cos((o.tilt||0)*Math.PI/180),hy+m[1]]}
function boots3(x,y,s=1,o={}){const t=o.t||0,sw=(o.swing??1)*Math.sin(t*9)*.35,col=o.col||'#16161c',OUT='#151515';X.save();X.translate(x,y);X.scale(s,s);X.rotate(o.rot||0);
 for(const d of[-1,1]){X.save();X.rotate(sw*d*.6+d*.18);X.strokeStyle='#f6f3ee';X.lineWidth=6;X.beginPath();X.moveTo(0,0);X.lineTo(d*14,90);X.stroke();X.translate(d*14,90);
  path(()=>{X.moveTo(-26,0);X.lineTo(22,0);X.lineTo(26,70);X.quadraticCurveTo(80,78,96,104);X.quadraticCurveTo(98,120,80,122);X.lineTo(-30,122);X.quadraticCurveTo(-40,60,-26,0)},col,7);
  rr(-24,8,46,14,6,'#e8483b',0);path(()=>{X.moveTo(-10,60);X.lineTo(60,90)},null,6,'#ffd23f');
  for(let k=0;k<4;k++)rr(-24+k*30,122,12,14,3,'#f6f3ee',4);
  if(o.mud){X.globalAlpha=.75;ell(30,112,40,10,'#7a5230',0);ell(-10,100,16,8,'#7a5230',0);X.globalAlpha=1}
  X.restore()}
 circ(0,0,10,'#f6f3ee',5);X.restore()}

// ---------- craft ladder 2026-12-07 13:00 WHAT IS (skigoggles_look3): snugRoom3 grandparent's snug, readPaper3 newspaper, appForm3 reminder-app settings form, skiVisor3 loose ski goggles ----------
// snugRoom3(t,{morn,lamp,cat:fn}) deep-green wallpapered snug: snowy window (x 150..470, y 430..1000), bookcase (x 770..1060), mustard wingback armchair (seat ~ x 860, y 1500), standing lamp, side table + steaming tea, ticking wall clock, photos, rug, radiator. o.cat = callback drawn on the armchair seat.
function snugRoom3(t,o={}){const m=o.morn?1:0,hz=1460;
 const g=X.createLinearGradient(0,-400,0,hz);g.addColorStop(0,m?'#5f9a7c':'#2c5646');g.addColorStop(1,m?'#4a8266':'#1f4033');X.fillStyle=g;X.fillRect(-2000,-2000,5000,hz+2000);
 X.fillStyle=m?'rgba(255,236,170,.22)':'rgba(230,190,110,.16)';for(let r=0;r<14;r++)for(let k=-6;k<16;k++){const xx=k*110+(r%2)*55,yy=r*110+20;X.beginPath();X.moveTo(xx,yy-16);X.lineTo(xx+11,yy);X.lineTo(xx,yy+16);X.lineTo(xx-11,yy);X.fill()}
 rr(-2000,hz-150,5000,28,0,m?'#e6d8b8':'#c9b48a',0);rr(-2000,hz-30,5000,40,0,m?'#efe2c6':'#d8c49a',0);
 // floor
 const fg=X.createLinearGradient(0,hz,0,2100);fg.addColorStop(0,'#7a4a2c');fg.addColorStop(1,'#a8693f');X.fillStyle=fg;X.fillRect(-2000,hz,5000,1200);
 X.strokeStyle='rgba(40,20,10,.28)';X.lineWidth=4;for(let k=0;k<7;k++){const yy=hz+18+k*k*16;X.beginPath();X.moveTo(-2000,yy);X.lineTo(3000,yy);X.stroke()}
 X.save();X.globalAlpha=.9;ell(540,1745,470,120,'#8c2f3a',0);ell(540,1745,400,96,'#a8424c',0);X.strokeStyle='#e8c27a';X.lineWidth=6;X.setLineDash([18,14]);X.beginPath();X.ellipse(540,1745,350,80,0,0,7);X.stroke();X.setLineDash([]);X.restore();
 // window
 X.save();X.beginPath();X.rect(160,440,300,550);X.clip();const sk=X.createLinearGradient(0,440,0,990);sk.addColorStop(0,m?'#9fd2f0':'#3d5a8a');sk.addColorStop(1,m?'#e8f4fb':'#8aa6c8');X.fillStyle=sk;X.fillRect(160,440,300,550);
 if(m){glow(400,520,160,'255,240,190',.5)}
 for(let k=0;k<4;k++){const bx=150+k*85,bh=180+((k*37)%60);rr(bx,990-bh,80,bh,0,m?'#c9a58a':'#5a4a5c',0);path(()=>{X.moveTo(bx-8,990-bh);X.lineTo(bx+40,990-bh-46);X.lineTo(bx+88,990-bh)},'#f6f8fb',0);for(let w=0;w<2;w++)rr(bx+14+w*32,990-bh+40,20,26,3,m?'#8fb8d8':'#ffd27a',0)}
 path(()=>{X.moveTo(390,990);X.lineTo(430,820);X.lineTo(470,990)},'#2f6b4a',0);rr(150,960,320,40,0,'#f6f8fb',0);
 X.fillStyle='rgba(255,255,255,.9)';for(let k=0;k<26;k++){const sx=160+((k*73+t*(18+k%5*6))%300),sy=440+((k*131+t*(60+k%4*15))%550);X.beginPath();X.arc(sx,sy,3+k%3,0,7);X.fill()}
 X.restore();rr(148,428,324,574,10,null,0);rr(146,426,328,578,12,null,18);X.strokeStyle='#f3efe6';X.lineWidth=14;X.strokeRect(153,433,314,564);X.beginPath();X.moveTo(310,436);X.lineTo(310,996);X.moveTo(156,700);X.lineTo(464,700);X.stroke();
 rr(130,996,360,30,8,'#f3efe6',6);
 // curtain sway
 for(const d of[-1,1]){const cx=d<0?130:490,sw=Math.sin(t*1.3+d)*8;path(()=>{X.moveTo(cx-40,410);X.lineTo(cx+40,410);X.quadraticCurveTo(cx+30+sw,800,cx+46+sw,1090);X.lineTo(cx-46+sw,1090);X.quadraticCurveTo(cx-30+sw,800,cx-40,410)},'#b8433f',6)}
 rr(70,398,480,22,10,'#6a4a2a',5);
 // plant on sill
 rr(210,940,64,58,10,'#c8643a',5);for(let k=0;k<5;k++){const a=-1.2+k*.6+Math.sin(t*1.5+k)*.05;path(()=>{X.moveTo(242,944);X.quadraticCurveTo(242+Math.cos(a)*40,944-60,242+Math.cos(a)*70,944-90+Math.abs(k-2)*16)},null,10,'#3f8a4a')}
 // radiator
 rr(190,1180,260,190,14,'#e9e4da',6);for(let k=0;k<7;k++)rr(204+k*35,1196,22,158,8,'#f7f3ea',4);
 // photos + clock
 rr(600,520,110,140,6,'#c9a050',6);rr(612,532,86,116,4,'#9fc3a8',0);circ(655,575,18,'#f2d4b8',4);rr(632,596,46,40,12,'#c8323a',4);
 rr(612,700,140,100,6,'#c9a050',6);rr(624,712,116,76,4,'#f0c88a',0);circ(660,740,12,'#fff',3);circ(700,744,12,'#fff',3);
 X.save();X.translate(620,360);circ(0,0,62,'#fbf6ea',8);for(let k=0;k<12;k++){const a=k*Math.PI/6;line([[Math.cos(a)*46,Math.sin(a)*46],[Math.cos(a)*54,Math.sin(a)*54]],5,'#151515')}
 const hm=o.clock||[m?10:19,(t*20)%60];const ha=(hm[0]%12+hm[1]/60)/12*Math.PI*2-Math.PI/2,ma=hm[1]/60*Math.PI*2-Math.PI/2;line([[0,0],[Math.cos(ha)*28,Math.sin(ha)*28]],8,'#151515');line([[0,0],[Math.cos(ma)*42,Math.sin(ma)*42]],5,'#151515');circ(0,0,6,'#c8323a',0);X.restore();
 line([[620,422],[620+Math.sin(t*3)*24,500]],5,'#c9a050');circ(620+Math.sin(t*3)*24,506,12,'#e8c27a',4);
 // bookcase
 rr(770,330,300,1140,10,'#5a3420',8);for(let sh=0;sh<5;sh++){const yy=380+sh*210;rr(790,yy+180,260,18,4,'#7a4a2c',4);let bx=796;const cols=['#c8323a','#2f6b9a','#e8b84a','#3f8a4a','#7a3d8a','#d9783a','#f3efe6'];
  for(let b=0;bx<1040;b++){const w=26+((b*7+sh*5)%22),h=120+((b*13+sh*11)%50);if(sh==2&&b==3){rr(bx,yy+180-60,70,60,8,'#3f8a4a',4);bx+=78;continue}rr(bx,yy+180-h,w,h,4,cols[(b+sh*2)%7],4);rr(bx+4,yy+180-h+16,w-8,6,2,'rgba(255,255,255,.5)',0);bx+=w+3}}
 // standing lamp (left)
 line([[90,1460],[90,700]],10,'#3a2a20');ell(90,1468,60,14,'#3a2a20',0);path(()=>{X.moveTo(30,700);X.lineTo(150,700);X.lineTo(122,600);X.lineTo(58,600);X.closePath()},'#f2d38a',6);
 if(o.lamp!==0){glow(90,690,m?160:330,'255,214,140',m?.25:.5)}
 // armchair (right)
 X.save();X.translate(860,1520);gshadow(0,40,260,.35);rr(-170,-420,340,360,90,'#d9a23a',8);rr(-150,-400,300,300,70,'#e8b84a',0);
 rr(-210,-200,90,260,40,'#c8902e',8);rr(120,-200,90,260,40,'#c8902e',8);rr(-150,-110,300,110,30,'#e8b84a',8);rr(-180,20,30,60,6,'#5a3420',6);rr(150,20,30,60,6,'#5a3420',6);X.restore();
 if(o.cat)o.cat();
 // side table + tea
 X.save();X.translate(250,1620);gshadow(0,10,150,.3);rr(-110,-200,220,26,10,'#7a4a2c',6);rr(-12,-176,24,170,6,'#5a3420',5);ell(0,-6,70,14,'#5a3420',4);
 rr(-60,-270,58,70,12,'#f3efe6',6);path(()=>{X.arc(-2,-238,20,-1.4,1.4)},null,7);for(let k=0;k<2;k++){X.save();X.globalAlpha=.5;const ph=(t*.7+k*.5)%1;line([[-40+k*18,-280-ph*60],[-30+k*18+Math.sin(t*3+k)*10,-310-ph*70]],6,'#fff');X.restore()}
 X.restore();
 if(!m){X.save();X.globalCompositeOperation='multiply';const vg=X.createRadialGradient(540,1000,400,540,1000,1300);vg.addColorStop(0,'rgba(255,255,255,1)');vg.addColorStop(1,'rgba(150,140,170,1)');X.fillStyle=vg;X.fillRect(-1000,-1000,3200,4000);X.restore()}}
// readPaper3(x,y,s,{flip,t,wob,head}) folded broadsheet held in front of the chest (centre x,y). flip=1: upside down (masthead + headline at the bottom, inverted).
function readPaper3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);X.rotate((o.wob||0)*Math.sin(t*5)*.04+(o.rot||0));
 path(()=>{X.moveTo(-250,-190);X.quadraticCurveTo(0,-206,250,-190);X.lineTo(262,190);X.quadraticCurveTo(0,176,-262,190);X.closePath()},'#f4f0e4',8);
 line([[0,-198],[0,184]],4,'rgba(0,0,0,.25)');
 X.save();if(o.flip)X.rotate(Math.PI);
 X.fillStyle='#151515';X.font="900 44px 'DejaVu Serif',Georgia,serif";X.textAlign='center';X.textBaseline='middle';X.fillText(o.head||'DAILY NEWS',0,-150);line([[-230,-120],[230,-120]],4,'#151515');
 X.font="900 34px 'Inter Display',Inter";X.fillText(o.h2||'SNOW IS COMING',-110,-86);rr(30,-104,200,120,6,'#9fb8c8',4);circ(130,-56,24,'#fff',0);
 X.fillStyle='rgba(30,30,30,.55)';for(let r=0;r<7;r++){X.fillRect(-232,-50+r*30,230,10)}for(let r=0;r<5;r++){X.fillRect(30,34+r*30,200,10)}
 X.restore();X.restore()}
// appForm3(x,y,s,{t,scroll,shake,hl}) phone with a generic reminder-app 'New reminder' settings form: 10 fields (dropdowns, toggles, priority stars, sound, repeat...) scrolling; hl = index of the highlighted (confusing) field
function appForm3(x,y,s=1,o={}){const t=o.t||0,sc=o.scroll||0;X.save();X.translate(x+(o.shake?Math.sin(t*60)*o.shake*8:0),y);X.scale(s,s);X.rotate(o.rot||0);
 gshadow(0,560,300,.35);rr(-270,-520,540,1040,70,'#151515',0);rr(-246,-494,492,988,50,'#f4f5f8',0);
 X.save();X.beginPath();X.roundRect(-246,-494,492,988,50);X.clip();
 rr(-246,-494,492,130,0,'#5b6ee1',0);txt('New reminder',0,-420,40,'#fff',0);txt('✕',-200,-420,34,'#fff',0);txt('?',200,-420,36,'#fff',0);
 const F=[['Title','Enter title…'],['Date','DD/MM/YYYY ▾'],['Time','-- : -- ▾'],['Time zone','GMT+01:00 ▾'],['Repeat','Custom… ▾'],['Every','[ 1 ] week(s) ▾'],['Alert','15 min before ▾'],['Priority','☆☆☆☆☆'],['Sound','Marimba 3 ▾'],['Category','Uncategorised ▾'],['Snooze rule','Advanced ▾'],['Sync','OFF ⬤']];
 for(let i=0;i<F.length;i++){const yy=-330+i*118-sc*700;if(yy<-400||yy>520)continue;const h=o.hl===i;rr(-220,yy,440,100,18,h?'#fff3c4':'#fff',4);
  txt(F[i][0],-196,yy+30,26,'#6a6f80',0,'800 ','left');txt(F[i][1],-196,yy+68,30,h?'#c8323a':'#151515',0,'900 ','left')}
 rr(-220,400-sc*0,440,80,40,'#c9ccd6',0);txt('SAVE (fill all fields)',0,440,28,'#fff',0);
 X.restore();X.restore()}
// skiVisor3(x,y,s,rot) loose ski goggles (for a cat/dog/prop): visor + strap loop
function skiVisor3(x,y,s=1,rot=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.strokeStyle='#151515';X.lineWidth=14;X.beginPath();X.ellipse(0,6,124,40,0,Math.PI*.05,Math.PI*.95,true);X.stroke();X.strokeStyle='#e5397a';X.lineWidth=7;X.stroke();
 const vg=X.createLinearGradient(0,-60,0,50);vg.addColorStop(0,'#ffd23f');vg.addColorStop(.5,'#ff7a3d');vg.addColorStop(1,'#7a3dd6');rr(-108,-60,216,112,48,'#f4f4f4',8);X.fillStyle=vg;X.beginPath();X.roundRect(-96,-49,192,90,40);X.fill();X.fillStyle='rgba(255,255,255,.55)';X.beginPath();X.ellipse(-50,-28,30,9,-.25,0,7);X.fill();X.restore()}

// ===== craft ladder 2026-12-07 18:00 FUN FACT 2 (cabin_desk): snowy Christmas CABIN set + RETRO DESKTOP (2015 laptop/browser) look =====
// cabin3(t,{inside:fn(t),door:0..1,doorFn:fn(t),lit,dusk,smoke}) log cabin at dusk in the mountains: ground y 1500, cabin x 170..910,
// big lit WINDOW x 240..560, y 1090..1330 (draw people inside with `inside`: sm feet ~y 1640, s ~.42 shows head + chest), DOOR x 650..820, y 1110..1500
// (door 0 closed .. 1 swung open onto a warm hall; `doorFn` draws someone standing in the doorway BEFORE the frame), chimney smoke, roof fairy lights,
// snowy pines, two mountain layers, stars, falling snow (draw psnow yourself on top if you want more).
const CAB={wx:240,wy:1090,ww:320,wh:240,dx:650,dy:1110,dw:170,dh:390,gy:1500};
function cabin3(t,o={}){const gy=CAB.gy;
 psky(o.day?'#7fb3e6':'#1c2552',o.day?'#bcd9f5':'#55498a',o.day?'#fff0d8':'#f39a76',gy-150);
 if(!o.day)for(let k=0;k<34;k++){X.save();X.globalAlpha=.4+.6*Math.abs(Math.sin(t*1.7+k));circ(-300+rnd(k+3)*1700,-300+rnd(k+11)*900,2+rnd(k)*3,'#fff',0);X.restore()}
 // far mountains
 const mt=(y0,amp,col,snow,seed)=>{X.fillStyle=col;X.beginPath();X.moveTo(-800,gy);for(let x=-800;x<=1900;x+=60){X.lineTo(x,y0-amp*Math.abs(Math.sin(x*.004+seed))-amp*.4*Math.abs(Math.sin(x*.011+seed*2)))}X.lineTo(1900,gy);X.fill();
  if(snow){X.fillStyle=snow;for(let x=-800;x<=1900;x+=60){const yy=y0-amp*Math.abs(Math.sin(x*.004+seed))-amp*.4*Math.abs(Math.sin(x*.011+seed*2));if(yy<y0-amp*.75){X.beginPath();X.arc(x,yy+8,26,0,7);X.fill()}}}};
 mt(1050,330,o.day?'#9db4d3':'#3b3f78','rgba(255,255,255,.85)',1.3);mt(1250,220,o.day?'#7f98bd':'#2e3264','rgba(240,244,255,.7)',3.1);
 // pine rows
 for(let k=-4;k<16;k++){const px=k*95-120+(k%2)*30,ps=.55+rnd(k+40)*.25;X.save();X.globalAlpha=.75;snowPine(px,gy-120+rnd(k)*20,ps);X.restore()}
 glow(540,gy-200,700,o.day?'255,240,200':'255,170,120',.25);
 // snow ground
 X.fillStyle=o.day?'#f4f8ff':'#dfe6f6';X.fillRect(-3000,gy-10,8000,3000);X.fillStyle=o.day?'#dfe8f7':'#c3cde6';
 for(let k=0;k<9;k++){X.beginPath();X.ellipse(-200+k*190,gy+60+(k%3)*70,180,26,0,0,7);X.fill()}
 // path to the door
 X.fillStyle=o.day?'#e3ebf8':'#cfd8ee';X.beginPath();X.moveTo(CAB.dx+20,gy);X.lineTo(CAB.dx+150,gy);X.lineTo(CAB.dx+420,2100);X.lineTo(CAB.dx-250,2100);X.fill();
 // cabin body (logs)
 const x0=170,x1=910,top=gy-520;X.save();X.beginPath();X.rect(x0,top,x1-x0,520);X.clip();X.fillStyle='#8a5233';X.fillRect(x0,top,x1-x0,520);
 for(let y=top;y<gy;y+=44){rr(x0-20,y,x1-x0+40,40,20,'#9c603c',4);X.fillStyle='rgba(0,0,0,.12)';X.fillRect(x0,y+30,x1-x0,8)}X.restore();
 X.lineWidth=8;X.strokeStyle='#151515';X.strokeRect(x0,top,x1-x0,520);
 for(let y=top+10;y<gy;y+=44){circ(x0-6,y+20,20,'#b5764c',5);circ(x1+6,y+20,20,'#b5764c',5)}
 // chimney + smoke
 rr(720,top-260,90,200,6,'#7a4a3a',6);rr(708,top-280,114,36,8,'#5a3a2e',6);rr(704,top-300,122,26,13,'#fbfbff',4);
 if(o.smoke!==0)for(let i=0;i<7;i++){const ph=(t*.35+i/7)%1;X.save();X.globalAlpha=.55*(1-ph);circ(765+Math.sin(ph*5+i)*40+ph*60,top-310-ph*420,24+ph*50,'#e8e4f0',0);X.restore()}
 // roof
 path(()=>{X.moveTo(x0-80,top+10);X.lineTo(540,top-330);X.lineTo(x1+80,top+10);X.closePath()},'#5a3326',8);
 path(()=>{X.moveTo(x0-90,top+14);X.quadraticCurveTo(x0-60,top-30,x0-20,top-30);X.lineTo(540,top-350);X.lineTo(x1+20,top-30);X.quadraticCurveTo(x1+60,top-30,x1+90,top+14);X.lineTo(540,top-300);X.closePath()},'#fbfbff',6);
 for(let k=0;k<9;k++){const ix=x0-60+k*((x1-x0+120)/8);X.fillStyle='#e8f2ff';X.beginPath();X.moveTo(ix-10,top+14);X.lineTo(ix+10,top+14);X.lineTo(ix,top+40+((k*7)%3)*16);X.fill()}
 fairyLights3(x0-70,top+18,540,top-318,-10,t,8);fairyLights3(540,top-318,x1+70,top+18,-10,t+1,8);
 // attic round window
 circ(540,top-150,52,'#ffd98a',6);glow(540,top-150,90,'255,200,110',.4);
 // big window with inside
 const {wx,wy,ww,wh}=CAB;rr(wx-18,wy-18,ww+36,wh+36,10,'#5a3326',6);
 X.save();X.beginPath();X.rect(wx,wy,ww,wh);X.clip();const g=X.createLinearGradient(0,wy,0,wy+wh);g.addColorStop(0,o.dark?'#2c3448':'#ffcf86');g.addColorStop(1,o.dark?'#1e2436':'#f59f5a');X.fillStyle=g;X.fillRect(wx,wy,ww,wh);
 if(!o.dark){X.save();X.translate(wx+ww-60,wy+wh);path(()=>{X.moveTo(-50,0);X.lineTo(0,-170);X.lineTo(50,0);X.closePath()},'#2f7a3a',4);for(let q=0;q<6;q++)circ(-30+((q*37)%60),-30-q*24,7,['#e2353a','#ffd23f','#5ad1ff'][q%3],0);X.restore()}
 if(o.inside)o.inside(t);X.restore();
 X.strokeStyle='#5a3326';X.lineWidth=12;X.beginPath();X.moveTo(wx+ww/2,wy);X.lineTo(wx+ww/2,wy+wh);X.moveTo(wx,wy+wh/2);X.lineTo(wx+ww,wy+wh/2);X.stroke();
 if(!o.dark)glow(wx+ww/2,wy+wh/2,ww,'255,190,110',.35);
 rr(wx-34,wy+wh+8,ww+68,30,8,'#fbfbff',5); // snowy sill
 // door
 const {dx,dy,dw,dh}=CAB,dp=C(o.door||0);rr(dx-14,dy-14,dw+28,dh+14,8,'#5a3326',6);
 X.save();X.beginPath();X.rect(dx,dy,dw,dh);X.clip();const g2=X.createLinearGradient(0,dy,0,gy);g2.addColorStop(0,'#ffd99a');g2.addColorStop(1,'#e88a4a');X.fillStyle=g2;X.fillRect(dx,dy,dw,dh);X.restore();
 if(o.doorFn)o.doorFn(t);
 if(dp<1){const dw2=dw*(1-dp*.82);rr(dx,dy,dw2,dh,4,'#2e5a4a',6);X.save();X.strokeStyle='rgba(0,0,0,.25)';X.lineWidth=5;for(let i=1;i<4;i++){X.beginPath();X.moveTo(dx+dw2*i/4,dy+20);X.lineTo(dx+dw2*i/4,gy-20);X.stroke()}X.restore();circ(dx+dw2-22,dy+dh*.55,8,'#ffd23f',3);
  X.save();X.strokeStyle='#2f7a3a';X.lineWidth=16;X.beginPath();X.arc(dx+dw2/2,dy+110,34*(1-dp*.5),0,7);X.stroke();circ(dx+dw2/2,dy+144,10,'#e2353a',0);X.restore()}
 if(dp>0)glow(dx+dw/2,gy-80,320*dp,'255,190,110',.35);
 rr(dx-40,gy-12,dw+80,26,8,'#fbfbff',4);
 // lantern by the door
 rr(dx+dw+30,dy+70,34,52,8,'#2a2a2a',4);circ(dx+dw+47,dy+96,12,'#ffd27a',0);glow(dx+dw+47,dy+96,90,'255,210,120',.5+.15*Math.sin(t*9));
 // near pines at the edges
 snowPine(40,gy+40,1.15);snowPine(1050,gy+60,1.25);
}
// browser15(t,{fn,url,title}) RETRO DESKTOP look: dark desk + a 2015 laptop seen straight on; the screen (x 140..940, y 520..1200 world) shows an
// old-OS browser window; draw the page in fn(t) with origin at the page's top-left (page area 760 x 540 at x 160, y 640). Light glare + scanline flicker.
const BRW={x:160,y:640,w:760,h:540};
function browser15(t,o={}){X.fillStyle='#2b1d16';X.fillRect(-1000,-1000,3200,4000);
 for(let k=0;k<14;k++){X.fillStyle=k%2?'rgba(255,255,255,.025)':'rgba(0,0,0,.05)';X.fillRect(-1000,300+k*120,3200,60)}
 glow(840,300,700,'255,200,140',.18);
 // desk props: mug, sticky note, lamp light
 pmug(910,1560,1.1,'#d94a3a');rr(90,1460,150,140,6,'#ffe066',0);
 // laptop
 rr(110,470,860,770,40,'#bfc4cc',8);rr(140,500,800,710,14,'#101418',0);
 path(()=>{X.moveTo(60,1250);X.lineTo(1020,1250);X.lineTo(1080,1420);X.lineTo(0,1420);X.closePath()},'#aeb3bb',8);
 for(let r=0;r<4;r++)for(let c=0;c<12;c++){rr(100+c*74+r*6,1272+r*34,62,26,5,'#3a3f47',0)}rr(420,1390,240,22,8,'#9aa0a8',0);
 X.save();X.beginPath();X.rect(140,500,800,710);X.clip();
 X.fillStyle='#2a6aa8';X.fillRect(140,500,800,710); // desktop wallpaper
 rr(150,520,780,670,8,'#e9e9ea',4);X.fillStyle='#d1d3d8';X.fillRect(152,522,776,48);
 circ(180,546,9,'#ff5f57',0);circ(206,546,9,'#febc2e',0);circ(232,546,9,'#28c840',0);
 rr(270,532,300,34,8,'#f6f6f7',0);txt(o.title||'New Tab',420,549,20,'#333',0,"700 ");
 rr(162,580,756,44,22,'#fff',3);txt('🔒 '+(o.url||'domains'),190,602,22,'#3a3a3a',0,"500 ",'left');
 X.save();X.beginPath();X.rect(BRW.x,BRW.y,BRW.w,BRW.h);X.clip();X.translate(BRW.x,BRW.y);X.fillStyle='#fff';X.fillRect(0,0,BRW.w,BRW.h);if(o.fn)o.fn(t);X.restore();
 X.restore();
 // glare + flicker
 X.save();X.globalAlpha=.07+.02*Math.sin(t*40);X.fillStyle='#fff';X.beginPath();X.moveTo(500,500);X.lineTo(700,500);X.lineTo(420,1210);X.lineTo(220,1210);X.fill();X.restore();
}
// cursor3(x,y,click 0..1) classic arrow pointer with a click ripple
function cursor3(x,y,click=0){X.save();X.translate(x,y);if(click>0&&click<1){X.save();X.globalAlpha=1-click;X.strokeStyle='#ffb000';X.lineWidth=6;X.beginPath();X.arc(0,0,20+60*click,0,7);X.stroke();X.restore()}
 const s=click>0&&click<.3?.85:1;X.scale(s*1.5,s*1.5);path(()=>{X.moveTo(0,0);X.lineTo(0,34);X.lineTo(9,26);X.lineTo(16,41);X.lineTo(22,38);X.lineTo(15,24);X.lineTo(26,24);X.closePath()},'#fff',3);X.restore()}
// cheque3(x,y,s,{amt,memo,p,rot}) bank cheque sliding/spinning in (p 0..1)
function cheque3(x,y,s=1,o={}){const p=o.p==null?1:o.p;if(p<=0)return;X.save();X.translate(x,y);X.rotate((o.rot||-.05)+(1-eo(p))*.8);X.scale(s*lerp(.3,1,eo(p)),s*lerp(.3,1,eo(p)));X.globalAlpha=C(p*3);
 gshadow(0,190,420,.3);rr(-400,-170,800,340,18,'#eaf6ec',7);X.save();X.globalAlpha=.25;for(let k=0;k<12;k++){X.strokeStyle='#7ab88a';X.lineWidth=2;X.beginPath();X.moveTo(-400,-150+k*28);X.bezierCurveTo(-100,-170+k*28,100,-120+k*28,400,-150+k*28);X.stroke()}X.restore();
 txt('REWARD',-360,-120,30,'#2f6a3f',0,"900 ",'left');txt(o.date||'2015',360,-120,28,'#2f6a3f',0,"700 ",'right');
 txt('PAY',-360,-40,26,'#555',0,"700 ",'left');X.strokeStyle='#999';X.lineWidth=3;X.beginPath();X.moveTo(-300,-24);X.lineTo(150,-24);X.stroke();txt(o.payee||'the man who bought google.com',-290,-44,26,'#1b1b1f',0,"600 ",'left');
 rr(170,-80,200,80,12,'#fff',4);txt(o.amt||'$6,006.13',270,-40,o.amtSize||34,'#1b1b1f',0,"900 ");
 txt(o.memo||'MEMO: thanks!',-360,90,26,'#555',0,"700 ",'left');X.strokeStyle='#1b1b1f';X.lineWidth=4;X.beginPath();X.moveTo(120,110);X.bezierCurveTo(170,60,210,140,260,90);X.bezierCurveTo(290,70,320,110,350,90);X.stroke();
 X.restore()}
// leetFlip(x,y,size,from,to,p) a row of characters that flip one by one (scaleY) from `from` to `to` (e.g. '600613' -> 'GOOGLE')
function leetFlip(x,y,size,from,to,p,o={}){const n=from.length,w=size*.78;X.save();for(let i=0;i<n;i++){const q=C(p*(n*.5+1)-i*.5),ph=q<.5?1-q*2:(q-.5)*2,ch=q<.5?from[i]:to[i];const cx=x+(i-(n-1)/2)*w;
 X.save();X.translate(cx,y);X.scale(1,Math.max(.04,ph));rr(-w*.45,-size*.62,w*.9,size*1.24,16,q>=.5?(o.bg2||'#ffd23f'):(o.bg||'#ffffff'),6);txt(ch,0,4,size,'#151515',0,"900 ");X.restore()}X.restore()}

// craft ladder 2026-12-07 19:00 (doughstart_look3): NIGHT BAKING KITCHEN + growing DOUGH + braided LOAF
// bakeKitchen3(t,{oven:0..1 glow,clock:[h,m],calm}) warm terracotta night kitchen: navy window with moon + blinking town windows, fairy lights, swinging copper pans,
// spice shelf, wall clock (x 170,y 640), counter top y 1180 (x -300..1400), built-in oven x 640..900 under the counter, checker floor from y 1500.
function bakeKitchen3(t,o={}){const hz=1500;
 const g=X.createLinearGradient(0,-300,0,hz);g.addColorStop(0,'#c8674a');g.addColorStop(1,'#e8a173');X.fillStyle=g;X.fillRect(-3000,-3000,8000,6000);
 X.fillStyle='rgba(255,240,220,.28)';for(let r=0;r<5;r++)for(let c=-6;c<18;c++)X.fillRect(c*80+(r%2)*40,960+r*44,74,38);
 const wx0=330,wx1=760,wy0=360,wy1=860;X.save();X.beginPath();X.rect(wx0,wy0,wx1-wx0,wy1-wy0);X.clip();
 const sg=X.createLinearGradient(0,wy0,0,wy1);sg.addColorStop(0,'#16224a');sg.addColorStop(1,'#3b3f78');X.fillStyle=sg;X.fillRect(wx0,wy0,wx1-wx0,wy1-wy0);
 for(let k=0;k<26;k++){X.globalAlpha=.4+.4*Math.sin(t*2+k);circ(wx0+rnd(k+3)*430,wy0+rnd(k+9)*220,2.5,'#fff',0)}X.globalAlpha=1;
 circ(660,450,42,'#fff6d6',0);circ(676,440,36,'#26305e',0);
 X.fillStyle='#232a52';for(let k=0;k<6;k++){const bx=wx0-20+k*80,bh=170+rnd(k+21)*150;X.fillRect(bx,wy1-bh,70,bh);for(let j=0;j<5;j++)for(let i=0;i<2;i++){if(rnd(k*9+j*3+i)>.45){X.fillStyle=Math.sin(t*.7+k+j)>-.6?'#ffd27a':'#3a4170';X.fillRect(bx+12+i*28,wy1-bh+18+j*30,16,16);X.fillStyle='#232a52'}}}
 X.restore();X.lineWidth=22;X.strokeStyle='#fff3e4';X.strokeRect(wx0,wy0,wx1-wx0,wy1-wy0);X.lineWidth=10;X.beginPath();X.moveTo(545,wy0);X.lineTo(545,wy1);X.stroke();X.lineWidth=6;X.strokeStyle='#151515';X.strokeRect(wx0-11,wy0-11,wx1-wx0+22,wy1-wy0+22);
 rr(wx0-30,wy1+8,wx1-wx0+60,28,8,'#fff3e4',6);
 // fairy lights across the window top
 for(let k=0;k<11;k++){const x=wx0-60+k*55,y=330+Math.sin(k*.9)*18;const on=Math.sin(t*3+k*1.7)>-.3;circ(x,y,9,on?['#ffd23f','#ff6b6b','#7ee0a0','#7ab8ff'][k%4]:'#8a6a5a',3);if(on)glow(x,y,34,'255,220,140',.35)}
 X.strokeStyle='#2a1a12';X.lineWidth=3;X.beginPath();for(let k=0;k<11;k++){const x=wx0-60+k*55,y=322+Math.sin(k*.9)*18;k?X.lineTo(x,y):X.moveTo(x,y)}X.stroke();
 // hanging copper pans (swing)
 X.fillStyle='#3a2a20';X.fillRect(800,300,280,12);for(let k=0;k<3;k++){const px=840+k*80,a=Math.sin(t*1.6+k)*.08;X.save();X.translate(px,312);X.rotate(a);line([[0,0],[0,60]],5,'#3a2a20');circ(0,60+38+k*6,38+k*6,'#d9874a',5);circ(-8,52+38+k*6,14,'rgba(255,230,200,.5)',0);X.restore()}
 // spice shelf left + clock
 X.fillStyle='#6a3e24';X.fillRect(-200,500,360,14);for(let k=0;k<4;k++)rr(-170+k*80,430,56,70,10,['#f2c14e','#e86a5a','#9ed0c8','#fff3e4'][k],5);
 if(o.clock)wclock(170,660,.72,o.clock[0],o.clock[1]);
 // counter + oven
 X.fillStyle='#4a2c1a';X.fillRect(-300,1180,1700,26);X.fillStyle='#8a5a36';X.fillRect(-300,1206,1700,300);
 X.strokeStyle='rgba(0,0,0,.25)';X.lineWidth=4;for(let k=-2;k<9;k++){X.strokeRect(k*170+10,1230,150,250)}
 rr(640,1230,260,250,14,'#2b2b30',6);const og=C(o.oven||0);rr(665,1290,210,140,10,og?`rgb(${lerp(40,255,og)|0},${lerp(30,150,og)|0},${lerp(30,40,og)|0})`:'#3a3a44',5);if(og)glow(770,1360,200,'255,150,60',.45*og);rr(675,1250,190,20,8,'#9a9aa4',0);
 const fg=X.createLinearGradient(0,hz,0,2000);fg.addColorStop(0,'#3a2a2a');fg.addColorStop(1,'#1e1616');X.fillStyle=fg;X.fillRect(-300,hz,1700,700);
 X.fillStyle='rgba(255,240,220,.08)';for(let r=0;r<6;r++)for(let c=-6;c<18;c++)if((r+c)%2)X.fillRect(c*90,hz+r*80,90,80);
 glow(545,600,520,'255,200,140',.18)}
// dough3(x,y,s,{t,grow:0..1,flow:0..1 over the counter edge to the floor,face}) cream yeast dough that bulges out of a big bowl; lobes breathe
function dough3(x,y,s=1,o={}){const t=o.t||0,gr=C(o.grow??1),fl=C(o.flow||0);X.save();X.translate(x,y);X.scale(s,s);
 const col='#f6e3bf',sh='#dcbf8e';
 const lob=(lx,ly,r,k)=>{const b=1+Math.sin(t*2.1+k*1.3)*.05;X.fillStyle=sh;X.beginPath();X.ellipse(lx,ly+r*.12,r*b*1.08,r*.86*b,0,0,7);X.fill();X.fillStyle=col;X.beginPath();X.ellipse(lx,ly,r*b,r*.8*b,0,0,7);X.fill();X.fillStyle='rgba(255,255,255,.5)';X.beginPath();X.ellipse(lx-r*.3,ly-r*.35,r*.28,r*.14,-.4,0,7);X.fill()};
 // spill down the counter front (local y 0 = counter top) to the floor (y 320) and along it
 if(fl>0){X.fillStyle=col;X.beginPath();X.moveTo(-260,0);X.bezierCurveTo(-300,120*fl,-330,260*fl,-380,320*fl+4);X.lineTo(-380-360*fl,330*fl+10);X.bezierCurveTo(-700*fl,360*fl,-160,380*fl,-60,320*fl);X.bezierCurveTo(-140,200*fl,-120,80,-120,0);X.fill();
  for(let k=0;k<5;k++)lob(-380-k*80*fl,320*fl+6,lerp(10,60,fl)*(1-k*.12),k+7);}
 // bowl
 X.fillStyle='#5a8fd0';X.beginPath();X.moveTo(-170,-110);X.quadraticCurveTo(-160,0,-90,0);X.lineTo(90,0);X.quadraticCurveTo(160,0,170,-110);X.closePath();X.fill();X.strokeStyle='#151515';X.lineWidth=6;X.stroke();X.fillStyle='rgba(255,255,255,.25)';X.fillRect(-120,-80,240,16);
 // dome + lobes
 const R=lerp(150,420,gr);const pts=[[0,-110-R*.35,R*.62],[-R*.55,-110-R*.1,R*.5],[R*.55,-110-R*.12,R*.48],[-R*.95,-60,R*.38*gr],[R*.9,-55,R*.36*gr],[-R*.3,-110-R*.75,R*.42],[R*.32,-110-R*.7,R*.4]];
 pts.forEach((p,k)=>{if(p[2]>8)lob(p[0],p[1],p[2],k)});
 if(o.face){circ(-R*.18,-110-R*.6,9,'#151515',0);circ(R*.18,-110-R*.6,9,'#151515',0)}
 X.fillStyle='rgba(255,255,255,.7)';for(let k=0;k<14;k++){circ(-R*.6+rnd(k+70)*R*1.2,-110-R*.2-rnd(k+80)*R*.7,3,'rgba(255,255,255,.75)',0)}
 X.restore()}
// loaf3(x,y,s,{t,gold:0..1,steam,tray}) braided Christmas loaf (raw pale -> golden) on a baking tray
function loaf3(x,y,s=1,o={}){const t=o.t||0,gd=C(o.gold??1);X.save();X.translate(x,y);X.scale(s,s);
 if(o.tray!==0){rr(-220,-10,440,26,8,'#9aa0aa',5)}
 const c1=`rgb(${lerp(246,198,gd)|0},${lerp(227,120,gd)|0},${lerp(191,52,gd)|0})`,c2=`rgb(${lerp(228,150,gd)|0},${lerp(205,82,gd)|0},${lerp(160,30,gd)|0})`;
 for(let k=0;k<6;k++){const bx=-150+k*60;X.fillStyle=c2;X.beginPath();X.ellipse(bx,-52+4,52,46,k%2?.5:-.5,0,7);X.fill();X.fillStyle=c1;X.beginPath();X.ellipse(bx,-56,48,40,k%2?.5:-.5,0,7);X.fill();X.strokeStyle='#151515';X.lineWidth=4;X.stroke()}
 X.fillStyle=`rgba(255,250,230,${.55*gd})`;for(let k=0;k<10;k++)circ(-160+k*34,-80+Math.sin(k*2)*10,4,X.fillStyle,0);
 if(o.steam){X.save();X.globalAlpha=.45;for(let k=0;k<4;k++){const u=(t*.6+k/4)%1;circ(-90+k*60+Math.sin(u*6+k)*14,-110-u*200,14+u*26,'#fff',0)}X.restore()}
 X.restore()}

// ===== craft ladder 2026-12-07 22:00 (slow-cooker flat kit, example pipeline/examples/slowcook_kinetic/) =====
// flatDiner3(t,{night,morn,clock:[h,m],steam}): lilac student-flat dining corner. Big window x 330..790 y 330..900 onto city rooftops
// (dusk / night with stars + moon / peach morning), blinking lit windows, chimney smoke, a tram gliding past, snow; coral curtains,
// fairy-light string that blinks, jar shelf + books left (x 40..280), city poster right, swaying hanging plant, wall clock (930,760).
// Dining table top at y 1440 (draw characters BEFORE calling flatTable3 so the table hides their legs).
function flatDiner3(t,o={}){const N=o.night?1:0,M=o.morn?1:0;
 const g=X.createLinearGradient(0,-300,0,1500);g.addColorStop(0,N?'#4b3f70':(M?'#cdb8ea':'#b9a6dc'));g.addColorStop(1,N?'#2f2749':(M?'#b29ad8':'#9d88c8'));X.fillStyle=g;X.fillRect(-3000,-3000,8000,6000);
 X.fillStyle=N?'rgba(255,255,255,.05)':'rgba(255,255,255,.15)';for(let r=0;r<19;r++)for(let c=-5;c<17;c++){X.beginPath();X.arc(c*80+(r%2)*40,r*80-40,6,0,7);X.fill()}
 const wx0=330,wx1=790,wy0=330,wy1=900;X.save();X.beginPath();X.rect(wx0,wy0,wx1-wx0,wy1-wy0);X.clip();
 const sg=X.createLinearGradient(0,wy0,0,wy1);if(N){sg.addColorStop(0,'#10173a');sg.addColorStop(1,'#3d2f66')}else if(M){sg.addColorStop(0,'#ffe3b5');sg.addColorStop(1,'#ffab8c')}else{sg.addColorStop(0,'#2a2e6c');sg.addColorStop(1,'#e07b88')}
 X.fillStyle=sg;X.fillRect(wx0,wy0,wx1-wx0,wy1-wy0);
 if(N){for(let k=0;k<26;k++){X.globalAlpha=.4+.6*Math.abs(Math.sin(t*1.3+k*7));circ(wx0+(k*97)%460,wy0+(k*53)%260,2+(k%3),'#fff',0)}X.globalAlpha=1;circ(700,420,34,'#fff4d6',0);circ(686,412,30,N?'#10173a':'#fff',0)}
 else if(M){glow(470,700,220,'255,236,180',.7);circ(470,720,60,'#fff3c4',0)}
 pblur(2,()=>{X.fillStyle=N?'#262049':(M?'#d79a92':'#5a3f78');for(let k=0;k<7;k++){const bx=wx0-40+k*80,bh=170+((k*71)%120);X.fillRect(bx,wy1-120-bh,70,bh+120)}});
 const NB=[[wx0-10,610,150,'#3b2d5c'],[wx0+150,560,120,'#4a3768'],[wx0+280,640,190,'#3a2b57']];
 for(const[bx,by,bw,bc]of NB){X.fillStyle=N?bc:(M?'#c27d76':bc);X.fillRect(bx,by,bw,wy1-by);X.fillRect(bx+bw*.65,by-60,22,60);
  for(let k=0;k<3;k++){const u=(t*.35+k/3)%1;X.globalAlpha=.35*(1-u);circ(bx+bw*.65+11+Math.sin(u*5+k)*14,by-70-u*120,10+u*18,'#e8e4f0',0)}X.globalAlpha=1;
  for(let r=0;r<5;r++)for(let c=0;c<Math.floor(bw/40);c++){const on=Math.sin(t*.6+bx*.13+r*3.1+c*5.7)>(N?-.3:.4);rr(bx+12+c*40,by+24+r*58,22,30,3,on?'#ffd56b':(N?'#1f1838':'#8a5c66'),0)}}
 const tx=((t*110)%1100)-300;rr(tx,wy1-70,260,60,12,'#e8504a',0);for(let k=0;k<4;k++)rr(tx+16+k*60,wy1-60,42,26,5,'#ffe6a3',0);line([[tx+130,wy1-70],[tx+150,wy1-110]],3,'#222');line([[wx0-50,wy1-112],[wx1+50,wy1-112]],2,'#222');
 psnow(t,.6,36);
 X.globalAlpha=.16;X.fillStyle='#fff';X.beginPath();X.moveTo(wx0+70,wy0);X.lineTo(wx0+150,wy0);X.lineTo(wx0+40,wy1);X.lineTo(wx0-40,wy1);X.fill();X.globalAlpha=1;X.restore();
 X.lineWidth=22;X.strokeStyle='#fbf6ee';X.strokeRect(wx0,wy0,wx1-wx0,wy1-wy0);X.lineWidth=10;X.beginPath();X.moveTo(560,wy0);X.lineTo(560,wy1);X.moveTo(wx0,600);X.lineTo(wx1,600);X.stroke();X.lineWidth=6;X.strokeStyle='#151515';X.strokeRect(wx0-11,wy0-11,wx1-wx0+22,wy1-wy0+22);
 rr(wx0-40,wy1+8,wx1-wx0+80,30,8,'#fbf6ee',6);rr(380,wy1-56,56,64,9,'#e8823f',5);X.fillStyle='#3f8a4a';for(let k=0;k<5;k++){X.beginPath();X.ellipse(408+(k-2)*12,wy1-80,10,28,(k-2)*.45,0,7);X.fill()}
 for(const s of[-1,1]){const cx=s<0?wx0-70:wx1+70,sw=Math.sin(t*1.1+s)*8;X.fillStyle=N?'#c2564c':'#ff7a6b';X.beginPath();X.moveTo(cx-60,290);X.quadraticCurveTo(cx-s*30+sw,640,cx-50*s+sw,960);X.lineTo(cx+60*s+sw,960);X.lineTo(cx+60,290);X.closePath();X.fill();X.strokeStyle='rgba(0,0,0,.15)';X.lineWidth=5;for(let k=-1;k<=1;k++){X.beginPath();X.moveTo(cx+k*24,300);X.lineTo(cx+k*24+s*10+sw,950);X.stroke()}}
 X.fillStyle='#6b4a30';X.fillRect(wx0-160,280,wx1-wx0+320,14);
 // fairy lights
 X.strokeStyle='#222';X.lineWidth=3;X.beginPath();X.moveTo(-60,230);X.quadraticCurveTo(540,330,1140,230);X.stroke();
 for(let k=0;k<17;k++){const u=k/16,bx=lerp(-60,1140,u),by=230+Math.sin(u*Math.PI)*50;const cs=['#ffd23f','#ff6b8a','#7cf0a0','#7ab8ff'];const on=.5+.5*Math.sin(t*3+k*1.7);circ(bx,by+12,9,cs[k%4],3);if(on>.4)glow(bx,by+12,40,'255,230,150',.35*on)}
 // shelf left: jars + books
 X.fillStyle='#6b4a30';X.fillRect(20,560,280,14);for(let k=0;k<3;k++)rr(36+k*70,480,52,80,10,['#f2c14e','#9ed0c8','#e8907a'][k],5);
 for(let k=0;k<4;k++)rr(40+k*38,600+((k%2)*6),30,110-((k%2)*6),4,['#3d6fb6','#e25d4a','#f2c14e','#2f8f6a'][k],4);X.fillStyle='#6b4a30';X.fillRect(20,712,280,14);
 // poster right
 rr(850,380,170,230,8,'#fbf6ee',6);X.fillStyle='#7ab8ff';X.fillRect(866,396,138,140);X.fillStyle='#2f5a8a';X.beginPath();X.moveTo(866,536);X.lineTo(920,450);X.lineTo(960,500);X.lineTo(1004,430);X.lineTo(1004,536);X.fill();circ(980,420,14,'#ffd23f',0);txt('CITY',935,575,30,'#151515',0,'900 ');
 // hanging plant
 X.save();X.translate(820,120);X.rotate(Math.sin(t*1.2)*.06);line([[0,0],[0,150]],3,'#333');rr(-44,150,88,70,14,'#f2f2f2',5);X.fillStyle='#3f8a4a';for(let k=0;k<6;k++){const a=-1.2+k*.5;X.beginPath();X.ellipse(Math.sin(a)*50,240+Math.abs(Math.cos(a))*40+k*8,12,40,a*.5,0,7);X.fill()}X.restore();
 if(o.clock)wclock(930,780,.62,o.clock[0],o.clock[1]);
 // floor
 X.fillStyle=N?'#3a2a22':'#8a5d3c';X.fillRect(-300,1300,1700,900);X.strokeStyle='rgba(0,0,0,.18)';X.lineWidth=3;for(let k=0;k<8;k++){X.beginPath();X.moveTo(-300,1320+k*60);X.lineTo(1400,1320+k*60);X.stroke()}
 X.fillStyle='rgba(0,0,0,.18)';X.fillRect(-300,1300,1700,16);
 if(N){X.save();X.globalCompositeOperation='multiply';X.fillStyle='rgba(70,60,130,.25)';X.fillRect(-3000,-3000,8000,6000);X.restore();glow(540,1300,520,'255,190,110',.28)}}
// flatTable3(t,{cloth,candles:[lit,lit],bitten:0..1,plant,leafGone}): long dining table in front (top y 1440) with a check cloth, 2 candles, a table plant
function flatTable3(t,o={}){rr(60,1430,960,40,10,'#7a4f30',6);X.fillStyle=o.cloth||'#e8504a';X.fillRect(70,1468,940,260);
 X.fillStyle='rgba(255,255,255,.55)';for(let r=0;r<5;r++)for(let c=0;c<16;c++)if((r+c)%2==0)X.fillRect(70+c*59,1468+r*52,59,52);
 X.strokeStyle='#151515';X.lineWidth=6;X.strokeRect(70,1468,940,260);
 const cs=o.candles||[1,1];for(let i=0;i<2;i++){const cx=i?880:200,h=i==0&&o.bitten?90*(1-o.bitten*.6):90;rr(cx-14,1432-h,28,h,6,'#fff6e0',4);
  if(i==0&&o.bitten){X.fillStyle='#fff6e0';for(let k=0;k<3;k++){X.beginPath();X.arc(cx-12+k*12,1432-h,8,Math.PI,0);X.fill()}}
  if(cs[i]){const f=1+Math.sin(t*14+i)*.12;X.fillStyle='#ffb02e';X.beginPath();X.ellipse(cx,1432-h-18,8,18*f,0,0,7);X.fill();X.fillStyle='#fff3a0';X.beginPath();X.ellipse(cx,1432-h-14,4,9*f,0,0,7);X.fill();glow(cx,1432-h-18,90,'255,190,90',.5)}
  rr(cx-26,1424,52,10,4,'#c9a24a',3)}}
// slowCooker3(x,y,s,{t,on:0..1,lid:0..1 (lifted, use liftX/liftY to place it in a hand),food:'raw'|'stew',steam:0..1,dial}): oval slow cooker, base at y.
// red OFF dial / green glowing ON light; raw = pale chicken in grey water, stew = bubbling orange stew with carrots.
function slowCooker3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 X.save();X.globalAlpha=.25;X.fillStyle='#000';X.beginPath();X.ellipse(0,6,210,26,0,0,7);X.fill();X.restore();
 X.fillStyle='#2b2b33';X.beginPath();X.moveTo(-200,-170);X.lineTo(200,-170);X.quadraticCurveTo(215,-20,170,0);X.lineTo(-170,0);X.quadraticCurveTo(-215,-20,-200,-170);X.closePath();X.fill();X.strokeStyle='#151515';X.lineWidth=7;X.stroke();
 X.fillStyle='rgba(255,255,255,.12)';X.fillRect(-170,-150,60,120);
 rr(-230,-150,40,30,10,'#151515',0);rr(190,-150,40,30,10,'#151515',0);
 rr(-70,-80,140,54,14,'#3c3c46',4);const on=o.on||0;circ(-36,-53,16,on>.5?'#4fe08a':'#e24a4a',4);if(on>.5)glow(-36,-53,70,'90,255,150',.6*on);
 X.save();X.translate(26,-53);X.rotate(on>.5?.9:-.9);circ(0,0,17,'#e9e9ee',4);line([[0,0],[0,-13]],4,'#151515');X.restore();
 txt(on>.5?'ON':'OFF',62,-40,22,on>.5?'#4fe08a':'#ff8a8a',0,'900 ');
 // pot top + food
 X.fillStyle='#d7d2c8';X.beginPath();X.ellipse(0,-170,190,44,0,0,7);X.fill();X.strokeStyle='#151515';X.lineWidth=6;X.stroke();
 X.save();X.beginPath();X.ellipse(0,-168,170,34,0,0,7);X.clip();
 if(o.food==='stew'){X.fillStyle='#c4561e';X.fillRect(-180,-210,360,90);for(let k=0;k<9;k++){const bx=-140+k*34,by=-170+Math.sin(k*2.3)*14;rr(bx,by,22,12,4,k%3?'#ff8c2e':'#3f8a4a',0)}for(let k=0;k<4;k++){const u=(t*1.6+k/4)%1;X.globalAlpha=1-u;circ(-100+k*65,-170,4+u*10,'#ffb27a',2)}X.globalAlpha=1}
 else{X.fillStyle='#9aa2a6';X.fillRect(-180,-210,360,90);X.fillStyle='#f3d8c4';X.beginPath();X.ellipse(0,-176,90,36,0,0,7);X.fill();X.strokeStyle='#c9a28a';X.lineWidth=4;X.stroke();X.beginPath();X.ellipse(-80,-170,32,16,-.4,0,7);X.fill();X.stroke();X.beginPath();X.ellipse(80,-170,32,16,.4,0,7);X.fill();X.stroke()}
 X.restore();
 if(o.lid!==undefined&&o.lid<1){X.save();X.translate(0,-176-(o.lid||0)*80);slowLid3(0,0,1);X.restore()}
 const st=o.steam||0;if(st>0){X.save();for(let k=0;k<6;k++){const u=(t*.6+k/6)%1;X.globalAlpha=st*.55*(1-u);circ(-90+k*36+Math.sin(u*6+k)*24,-220-u*300,22+u*36,'#ffffff',0)}X.restore()}
 X.restore()}
function slowLid3(x,y,s=1,rot=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.fillStyle='rgba(220,235,245,.55)';X.beginPath();X.ellipse(0,0,196,46,0,Math.PI,0);X.lineTo(196,6);X.lineTo(-196,6);X.fill();X.strokeStyle='#151515';X.lineWidth=6;X.stroke();rr(-34,-62,68,26,12,'#151515',0);X.restore()}
// cereal3(x,y,s,{t,spoon}): cereal bowl with milk and loops (the sad-dinner prop)
function cereal3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle='#f4f4f8';X.beginPath();X.moveTo(-70,-30);X.quadraticCurveTo(-60,30,0,30);X.quadraticCurveTo(60,30,70,-30);X.closePath();X.fill();X.strokeStyle='#151515';X.lineWidth=5;X.stroke();
 X.fillStyle='#fffdf5';X.beginPath();X.ellipse(0,-30,70,16,0,0,7);X.fill();X.stroke();for(let k=0;k<7;k++)circ(-46+k*15,-32+Math.sin(k*2)*5,6,['#ff8c2e','#ffd23f','#ff5a7a','#7cf0a0'][k%4],2);
 if(o.spoon)line([[30,-34],[80,-90+Math.sin((o.t||0)*8)*10]],7,'#b9bcc4');X.restore()}

// ===== 2026-12-08 08:00 'frozen washing' kit =====
// backGarden3(t,{frost:0..1,dusk:0..1,gone:[ids],empty,smoke}) frosty back garden: neighbour roofs with chimney smoke, bare frosted tree, fence,
//  shed (right), back door + wall (left, x<190), frosted lawn (hz 1330) with footprints, washing line between posts x 170..910 at y≈720.
//  Line items ids: 'sock1','tee','towel','jeans','sock2','pants' ; frozen = stiff + frost + icicles, else they sway. gone = ids taken off the line.
const BG3={x0:170,x1:910,y:720,sag:70};
function bg3LineY(x){const u=(x-BG3.x0)/(BG3.x1-BG3.x0);return BG3.y+Math.sin(u*Math.PI)*BG3.sag}
function frostCoat3(fn,a){if(a<=0)return;X.save();X.globalAlpha=a*.55;X.fillStyle='#eaf6ff';fn();X.restore()}
function frozenTee3(x,y,s=1,o={}){const fr=C(o.frost??1),t=o.t||0,sw=(1-fr)*Math.sin(t*2.2+x)*.12+(o.rot||0);X.save();X.translate(x,y);X.scale(s,s);X.rotate(sw);
 const col=o.col||'#f4f4f8';const sh=()=>{X.moveTo(-70,0);X.lineTo(-130,40);X.lineTo(-105,95);X.lineTo(-70,75);X.lineTo(-70,230);X.lineTo(70,230);X.lineTo(70,75);X.lineTo(105,95);X.lineTo(130,40);X.lineTo(70,0);X.quadraticCurveTo(0,30,-70,0);X.closePath()};
 path(sh,col,6);rr(-30,-6,60,16,8,o.collar||'#2f5fa8',4);if(o.badge)circ(-36,60,14,o.badge,4);
 frostCoat3(()=>{X.beginPath();sh();X.fill()},fr);
 if(fr>.3){X.strokeStyle='rgba(255,255,255,.9)';X.lineWidth=3;for(let k=0;k<7;k++){const fx=-55+k*18,fy=30+rnd(k+3)*150;X.beginPath();X.moveTo(fx,fy);X.lineTo(fx+10,fy-10);X.moveTo(fx,fy);X.lineTo(fx-8,fy-12);X.stroke()}
  for(let k=0;k<5;k++){const ix=-60+k*30,il=(16+rnd(k+9)*26)*fr;X.fillStyle='rgba(225,242,255,.95)';X.beginPath();X.moveTo(ix-7,230);X.lineTo(ix+7,230);X.lineTo(ix,230+il);X.closePath();X.fill()}}
 X.restore()}
function frozenJeans3(x,y,s=1,o={}){const fr=C(o.frost??1),t=o.t||0,w=o.walk,sw=(1-fr)*Math.sin(t*2+x)*.1;X.save();X.translate(x,y);X.scale(s,s);X.rotate(sw+(o.rot||0));
 const ph=w!=null?Math.sin(w*7):0,lift=w!=null?Math.abs(Math.sin(w*7))*18:0;X.translate(0,-lift);
 const leg=(sx,a)=>{X.save();X.translate(sx,70);X.rotate(a);path(()=>{X.moveTo(-34,0);X.lineTo(34,0);X.lineTo(30,250);X.lineTo(-30,250);X.closePath()},o.col||'#3d63a8',6);
  X.strokeStyle='rgba(255,255,255,.35)';X.lineWidth=3;X.beginPath();X.moveTo(0,10);X.lineTo(0,240);X.stroke();rr(-32,236,64,16,4,'#2d4c86',4);
  frostCoat3(()=>{X.fillRect(-34,0,68,252)},fr);
  if(fr>.3)for(let k=0;k<3;k++){const ix=-20+k*20,il=(14+rnd(k+sx)*22)*fr;X.fillStyle='rgba(225,242,255,.95)';X.beginPath();X.moveTo(ix-6,252);X.lineTo(ix+6,252);X.lineTo(ix,252+il);X.closePath();X.fill()}X.restore()};
 leg(-36,ph*.35);leg(36,-ph*.35);
 rr(-74,0,148,80,12,o.col||'#3d63a8',6);rr(-74,0,148,18,6,'#2d4c86',4);circ(0,9,6,'#e2b84a',3);frostCoat3(()=>{X.fillRect(-74,0,148,80)},fr);
 X.restore()}
function peg3(x,y,c){rr(x-6,y-14,12,26,4,c||'#e8524a',3)}
function backGarden3(t,o={}){const fr=C(o.frost??1),dk=C(o.dusk||0),hz=1330,gone=o.gone||[];
 const g=X.createLinearGradient(0,-600,0,hz);g.addColorStop(0,hexmix('#9fc4e8','#3b3f7a',dk));g.addColorStop(.7,hexmix('#f3dfe6','#f08a5a',dk));g.addColorStop(1,hexmix('#fbefe6','#ffc27a',dk));X.fillStyle=g;X.fillRect(-3000,-3000,8000,6000);
 if(dk>0){X.save();X.globalAlpha=dk;circ(760,980,70,'#ffd27a',0);X.restore();glow(760,980,320,'255,170,90',.35*dk)}else{glow(820,420,380,'255,236,210',.3)}
 // far roofs + chimneys + smoke
 pblur(3,()=>{for(let k=-3;k<9;k++){const bx=k*190-60,by=930+(k%3)*30;X.fillStyle=hexmix('#b9c3d6','#5a4e72',dk);X.fillRect(bx,by,170,420);X.fillStyle=hexmix('#8e6f73','#43334f',dk);X.beginPath();X.moveTo(bx-14,by+4);X.lineTo(bx+85,by-70);X.lineTo(bx+184,by+4);X.fill();
  X.fillStyle=hexmix('#a05a4a','#4f3346',dk);X.fillRect(bx+120,by-80,24,60);X.fillStyle=fr>.5?'#ffffff':'#d9d9d9';X.fillRect(bx-14,by-2,198,8);
  if(k%2==0){X.fillStyle=dk>.5?'#ffd27a':'#fff2c8';X.fillRect(bx+30,by+60,34,40);X.fillRect(bx+100,by+60,34,40)}}});
 for(let k=-1;k<8;k+=2){const bx=k*190-60+132,by=930+(k%3)*30-90;for(let j=0;j<4;j++){const p=((t*.25+j/4)%1);X.save();X.globalAlpha=(1-p)*.5;circ(bx+Math.sin(t+j)*10+p*40,by-p*180,14+p*30,'#ffffff',0);X.restore()}}
 // bare tree (left back)
 X.save();X.strokeStyle=hexmix('#5b4636','#2b2030',dk);X.lineCap='round';const br=(x,y,a,l,d)=>{if(d>5)return;const x2=x+Math.cos(a)*l,y2=y+Math.sin(a)*l+Math.sin(t*1.3+d)*2;X.lineWidth=18-d*3;X.beginPath();X.moveTo(x,y);X.lineTo(x2,y2);X.stroke();if(fr>.4&&d>2){X.save();X.strokeStyle='rgba(255,255,255,.8)';X.lineWidth=3;X.beginPath();X.moveTo(x,y-3);X.lineTo(x2,y2-3);X.stroke();X.restore()}br(x2,y2,a-.45,l*.72,d+1);br(x2,y2,a+.4,l*.7,d+1)};br(330,1180,-1.57,170,0);X.restore();
 // fence
 for(let k=-2;k<12;k++){const fx=k*100;rr(fx,1060,94,280,6,hexmix('#b08560','#6a4a44',dk),4);X.fillStyle=fr>.5?'rgba(255,255,255,.9)':'rgba(0,0,0,0)';X.fillRect(fx,1056,94,10)}
 X.fillStyle=hexmix('#94704f','#5a3e3a',dk);X.fillRect(-400,1120,2000,14);X.fillRect(-400,1260,2000,14);
 // a robin hopping on the fence (background life)
 const rx=600+((t*40)%300),ry=1052-Math.abs(Math.sin(t*5))*16;circ(rx,ry-14,14,'#7a5a3a',3);circ(rx+8,ry-10,8,'#e2582a',0);circ(rx+12,ry-20,2.5,'#151515',0);
 // shed (right)
 rr(860,880,320,460,10,hexmix('#5f8f7a','#3a4f55',dk),6);X.fillStyle=hexmix('#3c5d50','#26343c',dk);X.beginPath();X.moveTo(840,890);X.lineTo(1020,800);X.lineTo(1200,890);X.closePath();X.fill();X.lineWidth=6;X.strokeStyle='#151515';X.stroke();
 if(fr>.4){X.fillStyle='#fff';X.beginPath();X.moveTo(846,886);X.lineTo(1020,804);X.lineTo(1194,886);X.lineTo(1194,872);X.lineTo(1020,792);X.lineTo(846,872);X.fill()}
 rr(950,1000,110,150,8,dk>.4?'#ffcf7a':'#cfe4f2',5);
 // back wall + door (left)
 X.fillStyle=hexmix('#e6c9a8','#8a6a6a',dk);X.fillRect(-500,600,690,1000);X.fillStyle='rgba(0,0,0,.08)';for(let r=0;r<22;r++)for(let c=0;c<7;c++)if((r+c)%2)X.fillRect(-500+c*100+(r%2)*50,610+r*44,92,38);
 rr(10,880,170,450,10,o.doorOpen?'#ffd9a0':'#c0453a',6);if(!o.doorOpen){circ(150,1110,9,'#e2b84a',3);rr(50,930,90,120,8,'#f7e7c0',4)}else glow(95,1100,260,'255,210,140',.4);
 rr(-20,1325,230,22,4,'#9a9a9a',4);
 // ground
 const gg=X.createLinearGradient(0,hz-20,0,2100);gg.addColorStop(0,hexmix('#cfe0cf','#8a8e7a',dk));gg.addColorStop(1,hexmix('#9cbf98','#5f6e57',dk));X.fillStyle=gg;X.fillRect(-3000,hz-14,8000,3000);
 if(fr>0){X.save();X.globalAlpha=fr*.75;X.fillStyle='#f4fbff';X.fillRect(-3000,hz-14,8000,3000);X.globalAlpha=fr*.6;for(let k=0;k<160;k++){const sx=rnd(k)*1200-60,sy=hz+rnd(k+1)*700;X.fillStyle='#ffffff';X.fillRect(sx,sy,3,3)}X.restore()}
 X.save();X.globalAlpha=.25;for(let k=0;k<8;k++){ell(250+k*70,1500+k*40+(k%2)*30,16,8,'#6a7f8f',0)}X.restore();
 // posts + line + items
 for(const px of[BG3.x0,BG3.x1]){rr(px-10,BG3.y-20,20,hz-BG3.y+60,4,'#8a8f96',4);rr(px-50,BG3.y-24,100,14,4,'#8a8f96',4)}
 X.beginPath();X.moveTo(BG3.x0,BG3.y);X.quadraticCurveTo((BG3.x0+BG3.x1)/2,BG3.y+BG3.sag*2,BG3.x1,BG3.y);X.lineWidth=4;X.strokeStyle='#ececec';X.stroke();
 const sockAt=(x,c)=>{const y=bg3LineY(x);X.save();X.translate(x,y);X.rotate(fr>.5?-1.25:Math.sin(t*2.4+x)*.15);path(()=>{X.moveTo(-14,0);X.lineTo(14,0);X.lineTo(14,90);X.quadraticCurveTo(14,118,-12,118);X.lineTo(-40,118);X.quadraticCurveTo(-52,100,-14,90);X.closePath()},c,5);frostCoat3(()=>X.fillRect(-50,0,66,120),fr);X.restore();peg3(x,y,'#3fb7a6')};
 if(!gone.includes('sock1'))sockAt(250,'#e86a5a');
 if(!gone.includes('tee')){const x=380,y=bg3LineY(x);frozenTee3(x,y,.62,{frost:fr,t,badge:'#e2b84a'});peg3(x-40,y);peg3(x+40,y)}
 if(!gone.includes('towel')){const x=540,y=bg3LineY(x)+2;X.save();X.translate(x,y);X.rotate((1-fr)*Math.sin(t*1.8)*.06);rr(-70,0,140,190,6,'#f2c94c',5);for(let k=0;k<3;k++)X.fillRect(-70,140+k*14,140,5);frostCoat3(()=>X.fillRect(-70,0,140,190),fr);X.restore();peg3(x-50,y);peg3(x+50,y)}
 if(!gone.includes('jeans')){const x=690,y=bg3LineY(x);frozenJeans3(x,y,.6,{frost:fr,t});peg3(x-36,y);peg3(x+36,y)}
 if(!gone.includes('sock2'))sockAt(800,'#5a8fe8');
 X.save();X.globalAlpha=.9;if(fr>.6)for(let k=0;k<26;k++){const lx=BG3.x0+k*28,ly=bg3LineY(lx);X.fillStyle='rgba(230,245,255,.95)';X.beginPath();X.moveTo(lx-3,ly+2);X.lineTo(lx+3,ly+2);X.lineTo(lx,ly+8+rnd(k)*12);X.fill()}X.restore();
 // frost sparkle in the air
 if(fr>.5){X.save();for(let k=0;k<30;k++){const sx=(rnd(k+40)*1100+t*12)%1100,sy=300+rnd(k+41)*1200;X.globalAlpha=.4+.4*Math.sin(t*3+k);circ(sx,sy,2.5,'#ffffff',0)}X.restore()}
}

// ---- School-trip kit (2026-12-08 10:00 FUN FACT chickadee, pipeline/examples/chickadee_doc/) ----
// coach3(x,y,s,{t,drive,sign,kids,wave,door,exhaust}) yellow school coach, (x,y) = road point under its middle, faces right; kids = number of waving kids in the windows (0..6);
// drive = wheel spin speed (0 parked); exhaust 0..1 puffs at the back. sign = destination board text.
function coach3(x,y,s=1,o={}){const t=o.t||0,op=o.door||0,nk=o.kids??6;X.save();X.translate(x,y);X.scale(s,s);
 X.fillStyle='rgba(0,0,0,.22)';X.beginPath();X.ellipse(0,10,920,42,0,0,7);X.fill();
 if(o.exhaust){for(let k=0;k<5;k++){const u=(t*1.4+k/5)%1;X.globalAlpha=(1-u)*.5*o.exhaust;circ(-930-u*220,-110-u*60,24+u*50,'#d7dde6',0);}X.globalAlpha=1;}
 rr(-900,-760,1800,680,60,'#f6c22c',9);rr(-900,-300,1800,70,0,'#151515',0);rr(-900,-760,1800,70,50,'#ffe07a',0);
 txt('SCHOOL TRIP',-300,-264,44,'#ffe07a',0,'900 ');
 for(let k=0;k<6;k++){const wx=-820+k*250;if(k==4)continue;rr(wx,-660,210,250,22,'#cfe9f7',6);
  const ki=k>4?k-1:k;if(ki<nk){const sk=['#f6dcc4','#8d5a3b','#f2c9a0','#c08457','#ffffff'][ki%5],jc=['#e8483b','#2f7ae0','#2bb673','#9a3ac8','#e8a33a'][ki%5];
   X.save();X.beginPath();X.roundRect(wx,-660,210,250,22);X.clip();rr(wx+40,-500,130,140,40,jc,5);circ(wx+105,-545+Math.sin(t*6+k)*4,52,sk,6);
   X.fillStyle='#151515';circ(wx+88,-552,7,'#151515',0);circ(wx+122,-552,7,'#151515',0);X.lineWidth=5;X.strokeStyle='#151515';X.beginPath();X.arc(wx+105,-530,16,.15,Math.PI-.15);X.stroke();
   if(o.wave!==0){const a=Math.sin(t*9+k*1.3)*.5;X.save();X.translate(wx+170,-520);X.rotate(-.6+a);line([[0,0],[0,-90]],10,'#151515');circ(0,-96,16,'#151515',0);X.restore();}
   X.restore();}
  line([[wx+30,-630],[wx+80,-480]],10,'rgba(255,255,255,.6)')}
 const dx=180,dw=220;rr(dx-8,-668,dw+16,590,14,'#3a3a44',6);for(const sd of[0,1]){const w=dw/2*(1-op*.82),px=sd?dx+dw-w:dx;X.save();X.globalAlpha=.85;rr(px,-660,w,575,8,'#cfe9f7',5);X.restore()}
 rr(700,-660,170,260,30,'#cfe9f7',6);circ(860,-180,30,'#fff3b0',5);circ(-880,-180,26,'#e8483b',5);
 rr(-260,-740,640,60,14,'#151515',0);txt(o.sign||'SCIENCE MUSEUM',60,-708,34,'#ffd23f',0,'800 ');
 const sp=(o.drive||0)*t*6;for(const wx of[-580,560]){circ(wx,-70,98,'#1b1b1f',0);X.save();X.translate(wx,-70);X.rotate(sp);circ(0,0,46,'#9aa0aa',6);line([[-40,0],[40,0]],8,'#5a5f68');X.restore()}
 X.restore()}
// tripSlip3(x,y,s,{rot,signed:0..1,crumple,stamp}) school-trip permission slip; (x,y) = centre. signed draws the signature stroke progressively, stamp = big red 'NOT SIGNED'.
function tripSlip3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);X.globalAlpha=.2;ell(8,200,170,16,'#000',0);X.globalAlpha=1;
 rr(-160,-210,320,410,8,'#fffdf5',7);rr(-130,-180,260,46,6,'#2f5fb0',0);txt('SCHOOL TRIP',0,-157,28,'#fff',0,'900 ');
 txt('🦕',0,-90,64,'#111',0,'400 ');txt('MUSEUM',0,-30,36,'#2f5fb0',0,'900 ');txt('MON 9:00',0,10,26,'#151515',0,'800 ');
 X.fillStyle='rgba(0,0,0,.25)';for(let k=0;k<2;k++)X.fillRect(-120,46+k*16,240-k*60,6);
 txt('Parent signature:',-40,106,20,'#555',0,'700 ');line([[-130,160],[130,160]],4,'#888');
 const sg=C(o.signed||0);if(sg>0){X.save();X.beginPath();X.rect(-130,100,260*sg,70);X.clip();X.strokeStyle='#1f3fa0';X.lineWidth=6;X.lineCap='round';X.beginPath();X.moveTo(-110,150);for(let k=0;k<=24;k++){const u=k/24;X.lineTo(-110+u*220,150-Math.sin(u*14)*14-u*10)}X.stroke();X.restore();if(sg>=1){circ(120,-170,30,'#2bb673',4);txt('✓',120,-168,36,'#fff',0,'900 ')}}
 if(o.crumple){X.save();X.globalAlpha=.25;X.strokeStyle='#8a7a6a';X.lineWidth=3;for(const l of[[[-160,-60],[-20,-110],[160,-40]],[[-160,80],[40,30],[160,110]]]){X.beginPath();l.forEach((p,i)=>i?X.lineTo(...p):X.moveTo(...p));X.stroke()}X.restore()}
 if(o.stamp>0){const k=sp(C(o.stamp)*1.5,12,.45);X.save();X.rotate(-.22);X.scale(k,k);X.globalAlpha=.9;X.strokeStyle='#d62e2e';X.lineWidth=9;X.strokeRect(-150,90,300,80);txt('NOT SIGNED',0,132,42,'#d62e2e',0,'900 ');X.restore()}
 X.restore()}

// ---- craft ladder 2026-12-08 13:00 WHAT IS (crisps Christmas lunch, example pipeline/examples/crisps_whatis/) ----
// crispBag3(x,y,s,{col,rot,t,puff,open}) family-size crisp bag (x,y = bottom centre), crinkled top/bottom seals, potato-chip badge, 'CRISPS'; puff = breathing wobble; open = torn top with chips peeking
function crispBag3(x,y,s=1,o={}){const t=o.t||0,col=o.col||'#e8342e',pf=1+(o.puff?Math.sin(t*5+x)*.03:0);X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s*pf,s/pf);
 X.globalAlpha=.18;ell(0,4,95,14,'#000',0);X.globalAlpha=1;
 X.fillStyle=col;X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-88,-20);X.quadraticCurveTo(-104,-150,-80,-262);X.lineTo(80,-262);X.quadraticCurveTo(104,-150,88,-20);X.closePath();X.fill();X.stroke();
 for(const yy of[-262,-20]){X.beginPath();for(let k=0;k<=12;k++)X.lineTo(-86+k*172/12,yy+(k%2?-12:0)*(yy<-100?1:-1));X.stroke()}
 X.save();X.globalAlpha=.28;ell(-46,-170,18,70,'#fff',0,.05);X.restore();
 circ(0,-150,46,'#ffd23f',5);ell(0,-150,30,22,'#f2b43a',3,.3);ell(-6,-156,9,6,'rgba(255,255,255,.6)',0);
 rr(-70,-92,140,40,10,'#fff',4);txt('CRISPS',0,-71,28,'#151515',0,'900 ');
 if(o.open){for(let k=0;k<5;k++)ell(-50+k*25,-268-(k%2)*16,20,12,'#f2c14e',4,k*.6)}
 X.restore()}
// chip3(x,y,s,rot) one loose potato crisp
function chip3(x,y,s=1,rot=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.fillStyle='#f2c14e';X.strokeStyle='#151515';X.lineWidth=4;X.beginPath();X.moveTo(-22,0);X.quadraticCurveTo(-18,-20,4,-18);X.quadraticCurveTo(26,-14,22,4);X.quadraticCurveTo(10,18,-10,14);X.closePath();X.fill();X.stroke();circ(-4,-4,3,'#d99a2a',0);circ(8,4,2.5,'#d99a2a',0);X.restore()}
// crispPile3(x,y,s,{t,slide:0..1,n}) a mountain of crisp bags piled on a table top at (x,y); slide = avalanche: the top bags tip and slide off the right edge, loose crisps fly
function crispPile3(x,y,s=1,o={}){const t=o.t||0,sl=C(o.slide||0),n=o.n||10,cols=['#e8342e','#2f6fd6','#2fa65a','#8a3fd1','#f08a24','#e8342e','#1f9fb0','#d6b02a','#2f6fd6','#c23a7a'];
 X.save();X.translate(x,y);X.scale(s,s);
 const pos=[[-300,0,-.08],[-120,0,.05],[60,0,-.04],[240,0,.07],[-210,-170,.12],[-30,-175,-.1],[150,-170,.08],[-120,-340,-.06],[60,-345,.1],[-30,-505,.04]];
 for(let i=0;i<Math.min(n,10);i++){const [px,py,pr]=pos[i];const top=i>=7;const k=top?eo(C((sl-(i-7)*.12)/.6)):0;
  const ax=px+k*(420+i*30),ay=py+k*k*520,ar=pr+k*(1.6+(i%2)*.8);crispBag3(ax,ay,.95,{col:cols[i],rot:ar,t,puff:1,open:i===9})}
 if(sl>0)for(let k=0;k<24;k++){const ph=C(sl*1.3-k*.02);if(ph<=0)continue;chip3(200+rnd(k)*300+ph*rnd(k+9)*260,-420+ph*(300+rnd(k+3)*500)+Math.sin(t*3+k)*8,.9+rnd(k+1)*.5,t*4+k)}
 X.restore()}
// phoneWall3(t,{n:10,names:[],mode:'seen'|'accept'|'ping'|'done',p,emoji:[],msg,y0}) screen-space wall of n phones (2 columns x 5 rows), one per relative:
//  'seen'  = grey screen, old message 'Bring the turkey 🦃' + 'Seen ✓✓ Nov 14'; 'accept' = invite card, Accept buttons get tapped one by one with p (0..1) -> '✓ Accepted';
//  'ping'  = green glow, they buzz in a ripple with p, Memopai notif + msg; 'done' = ✅ + dish emoji. Text inside x 160..920. 
function phoneWall3(t,o={}){const n=o.n||10,mode=o.mode||'seen',p=o.p==null?1:o.p,names=o.names||[],em=o.emoji||[],y0=o.y0||560,sc=o.sc||1;
 X.save();X.setTransform(sc,0,0,sc,540*(1-sc),0);
 for(let i=0;i<n;i++){const col=i%2,row=Math.floor(i/2),cx=col?700:380,cy=y0+row*196;const ki=C(p*n-i);
  const bz=(mode==='ping'&&ki>0&&ki<1)?Math.sin(t*60)*6*(1-ki):0;X.save();X.translate(cx+bz,cy);X.rotate((col?1:-1)*.02);
  if(mode==='ping'&&ki>0){X.save();X.shadowColor='rgba(60,230,140,.9)';X.shadowBlur=40*ki;rr(-150,-84,300,168,26,'#151515',0);X.restore()}
  rr(-150,-84,300,168,26,'#151515',0);const scr=mode==='seen'?'#d9d9de':(mode==='ping'&&ki>0)||mode==='done'?'#e6fbe9':'#f4f1ea';rr(-138,-72,276,144,16,scr,0);
  circ(-104,-38,24,['#ff9a7a','#9ad0ff','#ffd58a','#b9f0a0','#e0b0ff','#ffc0d8','#a0e8e0','#f5d08a','#c8c8ff','#ffb08a'][i%10],3);txt((names[i]||'?')[0],-104,-36,24,'#151515',0,'900 ');
  txt(names[i]||'',-70,-38,26,'#151515',0,'900 ','left');
  if(mode==='seen'){txt('Bring the turkey 🦃',-120,8,22,'#555',0,'700 ','left');txt('Seen ✓✓ · 14 Nov',-120,46,20,'#4a90d9',0,'800 ','left')}
  else if(mode==='accept'){txt('Memopai invite 💬',-120,4,21,'#333',0,'800 ','left');const a=ki>=1;rr(-120,24,240,40,20,a?'#25d366':'#ffffff',4);txt(a?'✓ Accepted':'Accept',0,45,22,a?'#fff':'#128c7e',0,'900 ');
   if(ki>0&&ki<1){X.globalAlpha=1-ki;circ(40,44,20+ki*40,'rgba(37,211,102,.35)',0);X.globalAlpha=1}}
  else if(mode==='ping'){if(ki>0){txt('⏰ Memopai · Sat 10:00',-120,4,21,'#128c7e',0,'900 ','left');txt(o.msg||'Bring your dish 🍗',-120,42,22,'#151515',0,'800 ','left')}else txt('…',-120,20,26,'#999',0,'900 ','left')}
  else{txt('✅ On my way',-120,8,23,'#151515',0,'900 ','left');txt(em[i]||'🍗',90,24,46,'#000',0,'400 ')}
  X.restore()}
 X.restore()}

// ---------- craft ladder 2026-12-08 18:00 FUN FACT 2 (car on the lift + Christmas film copyright, pipeline/examples/classic_tv/) ----------
// bwFilm3(t,w,h,{seed}) generic ORIGINAL black-and-white snowy small-town Christmas film frame (church, row houses, lamp, couple walking, falling snow, grain, flicker, scratches), centred at (0,0)
function bwFilm3(t,w,h,o={}){X.save();X.beginPath();X.rect(-w/2,-h/2,w,h);X.clip();const fl=.92+Math.sin(t*37)*.04+Math.sin(t*13)*.03;
 const g=X.createLinearGradient(0,-h/2,0,h/2);g.addColorStop(0,`rgb(${40*fl|0},${40*fl|0},${42*fl|0})`);g.addColorStop(1,`rgb(${120*fl|0},${120*fl|0},${122*fl|0})`);X.fillStyle=g;X.fillRect(-w/2,-h/2,w,h);
 const u=w/400;X.save();X.scale(u,u);const gy=h/2/u-40;
 X.fillStyle='#5a5a5c';X.beginPath();X.moveTo(-60,gy-170);X.lineTo(-40,gy-250);X.lineTo(-20,gy-170);X.fill();X.fillRect(-70,gy-170,60,120);// steeple
 const hs=[[-200,90,'#6e6e70'],[-130,70,'#7d7d80'],[10,80,'#727275'],[100,100,'#68686a'],[190,70,'#7a7a7c']];
 for(const[x,hh,c]of hs){X.fillStyle=c;X.fillRect(x-40,gy-hh,80,hh);X.beginPath();X.moveTo(x-48,gy-hh);X.lineTo(x,gy-hh-36);X.lineTo(x+48,gy-hh);X.fill();
  X.fillStyle=`rgba(235,235,225,${.75+Math.sin(t*3+x)*.1})`;X.fillRect(x-24,gy-hh+18,16,18);X.fillRect(x+8,gy-hh+18,16,18)}
 X.fillStyle='#d8d8d8';X.fillRect(-w,gy,w*2,200);X.fillStyle='#3a3a3c';X.fillRect(150,gy-130,6,130);circ(153,gy-134,9,'#f4f4ec',0);glow(153,gy-134,50,'255,255,255',.35);
 // couple walking in the snow
 const wx=-120+((t*14)%260);for(const[dx,hc]of[[0,'#202022'],[22,'#2c2c2e']]){X.fillStyle=hc;X.beginPath();X.ellipse(wx+dx,gy-30,9,24,0,0,7);X.fill();circ(wx+dx,gy-62,8,'#bdbdbd',0);X.fillRect(wx+dx-10,gy-74,20,6)}
 X.restore();X.fillStyle='rgba(255,255,255,.85)';for(let k=0;k<40;k++){const sx=((k*97+t*(18+k%5*6))%w)-w/2,sy=((k*61+t*(40+k%7*8))%h)-h/2;X.fillRect(sx,sy,2.2*u,2.2*u)}
 for(let k=0;k<60;k++){X.fillStyle=`rgba(${k%2?255:0},${k%2?255:0},${k%2?255:0},.12)`;X.fillRect(((Math.sin(t*90+k*7.1)+1)/2)*w-w/2,((Math.cos(t*77+k*3.3)+1)/2)*h-h/2,2,2)}
 if(Math.sin(t*5.3)>.6){X.fillStyle='rgba(255,255,255,.25)';X.fillRect(((Math.sin(t*2.1)+1)/2)*w-w/2,-h/2,1.5,h)}
 const v=X.createRadialGradient(0,0,h*.2,0,0,w*.75);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.6)');X.fillStyle=v;X.fillRect(-w/2,-h/2,w,h);X.restore()}
// retroTV3(x,y,s,{t,fn,on:0..1,legs,col}) 1970s wood-veneer TV (body 520x380, screen 360x270 at local (-50,-10)), rabbit-ear antenna, dials; fn(t) draws inside the screen at (0,0); y = floor under the legs (legs:1) or the TV's bottom
function retroTV3(x,y,s=1,o={}){const t=o.t||0,on=o.on==null?1:o.on;X.save();X.translate(x,y);X.scale(s,s);gshadow(0,0,300,.25);if(o.legs!==0){line([[-200,0],[-180,-90]],12,'#3a2414');line([[200,0],[180,-90]],12,'#3a2414');X.translate(0,-90)}
 line([[40,-380],[-60,-520]],6,'#888');line([[60,-380],[170,-500]],6,'#888');circ(-60,-520,9,'#bbb',4);circ(170,-500,9,'#bbb',4);ell(50,-385,46,20,'#2b2b2b',5);
 const wg=X.createLinearGradient(-260,0,260,0);wg.addColorStop(0,o.col||'#8a5a32');wg.addColorStop(.5,'#b07a48');wg.addColorStop(1,o.col||'#7a4c28');rr(-260,-380,520,380,30,wg,7);
 X.strokeStyle='rgba(60,30,10,.25)';X.lineWidth=3;for(let k=0;k<7;k++){X.beginPath();X.moveTo(-250,-350+k*50);X.bezierCurveTo(-100,-360+k*50,60,-330+k*50,250,-345+k*50);X.stroke()}
 rr(-245,-360,390,340,26,'#1d1d1f',6);X.save();X.translate(-50,-190);X.beginPath();X.roundRect(-180,-135,360,270,40);X.clip();X.fillStyle='#0d0f10';X.fillRect(-180,-135,360,270);
 if(on>0){X.save();X.scale(1,Math.max(.01,C(on*1.6)));if(o.fn)o.fn(t);X.restore()}
 const sg=X.createLinearGradient(-180,-135,180,135);sg.addColorStop(0,'rgba(255,255,255,.18)');sg.addColorStop(.4,'rgba(255,255,255,0)');X.fillStyle=sg;X.fillRect(-180,-135,360,270);X.restore();
 rr(165,-350,80,320,14,'#d9cdb4',5);for(let k=0;k<2;k++){circ(205,-300+k*80,24,'#3a3a3a',5);line([[205,-300+k*80],[205+Math.cos(t*.3+k*2)*16,-300+k*80+Math.sin(t*.3+k*2)*16]],5,'#ddd')}
 for(let k=0;k<5;k++)line([[180,-150+k*18],[230,-150+k*18]],4,'#8a7f68');circ(205,-55,10,on>0?'#ff5a4a':'#555',3);X.restore()}
// garage3(t,{lift:0..1,car:(x,y)=>{},snow,dusk}) car-repair workshop on a snowy evening: roll-up door with snow outside (left), pegboard with tools, tyre stack, oil drum,
// workbench + radio, swinging hanging lamps, calendar 'DEC', concrete floor with oil stain, a 2-post LIFT (posts x 170/910); car(x,y) draws the car at lift height (y = wheels, 1500 - lift*430)
const GAR3={hz:1500,ly:1520};
function garage3(t,o={}){const hz=GAR3.hz;const g=X.createLinearGradient(0,-200,0,hz);g.addColorStop(0,'#45566b');g.addColorStop(1,'#6c7d90');X.fillStyle=g;X.fillRect(-3000,-3000,8000,3000+hz);
 X.fillStyle='rgba(255,255,255,.04)';for(let k=-20;k<30;k++)X.fillRect(k*90,-3000,4,3000+hz);
 // roll-up door with snowy dusk outside
 rr(-260,300,420,900,10,'#2b3440',8);X.save();X.beginPath();X.rect(-250,640,400,550);X.clip();const sk=X.createLinearGradient(0,640,0,1190);sk.addColorStop(0,'#2b2f6a');sk.addColorStop(1,'#a77fae');X.fillStyle=sk;X.fillRect(-250,640,400,550);
 for(let k=0;k<4;k++){X.fillStyle='#1f2347';X.fillRect(-240+k*110,980-k%2*60,90,220);X.fillStyle='#ffd27a';X.fillRect(-220+k*110,1020-k%2*60,22,22)}X.fillStyle='#e9eef8';X.fillRect(-250,1150,400,50);psnowBox(t,-250,640,400,550);X.restore();
 for(let k=0;k<6;k++){rr(-250,310+k*55,400,50,4,'#9aa7b6',3)}
 // pegboard with tools
 rr(250,330,560,330,12,'#c9a46a',6);X.fillStyle='rgba(80,50,20,.35)';for(let i=0;i<14;i++)for(let j=0;j<8;j++)X.fillRect(270+i*39,350+j*38,5,5);
 for(let k=0;k<6;k++){const tx=300+k*85,sw=Math.sin(t*1.2+k)*.05;X.save();X.translate(tx,370);X.rotate(sw);line([[0,0],[0,170-k%3*30]],12,['#d23b3b','#3a6ea5','#999','#e0a020','#555','#2a9d8f'][k]);circ(0,0,10,'#444',3);X.restore()}
 X.save();X.translate(720,480);X.rotate(-.3);rr(-20,-90,40,180,8,'#f2c14e',4);X.restore();
 // calendar
 rr(860,360,150,190,8,'#fff',5);rr(860,360,150,50,8,'#c1121f',0);txt('DEC',935,386,30,'#fff',0,'900 ');txt('24',935,470,64,'#151515',0,'900 ');
 // workbench + radio (right back)
 rr(820,1240,320,30,6,'#7a5232',6);rr(840,1270,20,230,4,'#5e3e24',4);rr(1100,1270,20,230,4,'#5e3e24',4);rr(880,1150,150,90,14,'#c0392b',5);circ(920,1195,26,'#2b2b2b',4);rr(960,1170,50,12,4,'#ffd166',0);
 for(let k=0;k<3;k++){const n=(t*1.3+k/3)%1;X.globalAlpha=1-n;txt('♪',990+n*60,1120-n*120,34,'#fff',0,'900 ');X.globalAlpha=1}
 // tyre stack left front + oil drum
 for(let k=0;k<4;k++){ell(-40,1460-k*70,120,40,'#1d1d1f',6);ell(-40,1460-k*70,50,16,'#3a3a3c',3)}
 rr(140,1240,130,260,14,'#2a6f97',6);rr(140,1300,130,16,0,'#1e5070',0);rr(140,1420,130,16,0,'#1e5070',0);
 // floor
 const fg=X.createLinearGradient(0,hz,0,2100);fg.addColorStop(0,'#8e959c');fg.addColorStop(1,'#5f666d');X.fillStyle=fg;X.fillRect(-3000,hz,8000,3000);
 X.fillStyle='rgba(20,20,30,.25)';X.beginPath();X.ellipse(560,1640,260,40,0,0,7);X.fill();line([[-3000,hz],[5000,hz]],6,'#4a525a');
 X.strokeStyle='#e9c46a';X.lineWidth=10;X.setLineDash([40,30]);X.beginPath();X.moveTo(170,1900);X.lineTo(250,hz+10);X.moveTo(910,1900);X.lineTo(830,hz+10);X.stroke();X.setLineDash([]);
 // lift posts + car
 const lift=o.lift||0,cy=GAR3.ly-lift*430;
 for(const px of[150,930]){rr(px-30,560,60,980,8,'#d64545',6);rr(px-50,1520,100,30,6,'#9b2c2c',5);rr(px-34,cy-150,68,60,8,'#f2c14e',5)}
 line([[150,cy-120],[350,cy-120]],22,'#444');line([[930,cy-120],[730,cy-120]],22,'#444');
 if(o.car)o.car(540,cy);
 // hanging lamps (front, swinging)
 for(const[lx,ph]of[[300,0],[780,1.7]]){const a=Math.sin(t*1.4+ph)*.08;X.save();X.translate(lx,-200);X.rotate(a);line([[0,0],[0,520]],5,'#222');path(()=>{X.moveTo(-70,600);X.lineTo(-30,520);X.lineTo(30,520);X.lineTo(70,600);X.closePath()},'#2f3e46',6);ell(0,602,50,12,'#fff3c4',0);X.restore();glow(lx+Math.sin(a)*600,420,260,'255,236,170',.35)}
 if(o.dusk)glow(-50,900,400,'190,150,255',.25)}
function psnowBox(t,x,y,w,h){X.fillStyle='rgba(255,255,255,.9)';for(let k=0;k<26;k++){const sx=x+((k*83+Math.sin(t+k)*20+t*12)%w+w)%w,sy=y+((k*57+t*(60+k%5*15))%h);circ(sx,sy,3+k%3,'#fff',0)}}
// loadedCar3(x,y,s,{t,col,tag,wob}) family car side view (pcar) with a roof rack of wrapped presents + a mini Christmas tree that wobble; tag = red paper tag hanging from the mirror
function loadedCar3(x,y,s=1,o={}){const t=o.t||0,w=(o.wob||0)*Math.sin(t*11);pcar(x,y,s,{t,col:o.col||'#2a9d8f',col2:o.col2||'#1f776d'});X.save();X.translate(x,y-478*s);X.scale(s,s);
 line([[-230,0],[230,0]],12,'#333');const P=[[-170,-70,120,70,'#e63946','#ffd166'],[-40,-90,130,90,'#457b9d','#f1faee'],[90,-60,110,60,'#f4a261','#2a9d8f'],[-120,-140,100,50,'#8338ec','#ffbe0b']];
 P.forEach(([px,py,pw,ph,c,r],i)=>{X.save();X.translate(px+pw/2,py+ph);X.rotate(w*.04*(i%2?1:-1)+(i===3?.06:0));rr(-pw/2,-ph,pw,ph,6,c,5);X.fillStyle=r;X.fillRect(-7,-ph,14,ph);X.fillRect(-pw/2,-ph/2-7,pw,14);
  X.strokeStyle=r;X.lineWidth=6;X.beginPath();X.ellipse(-14,-ph-10,14,9,-.5,0,7);X.ellipse(14,-ph-10,14,9,.5,0,7);X.stroke();X.restore()});
 X.save();X.translate(170,-12);X.rotate(w*.06);rr(-10,-30,20,30,3,'#6b3e1f',4);for(let k=0;k<3;k++)path(()=>{X.moveTo(-60+k*12,-30-k*45);X.lineTo(0,-110-k*45);X.lineTo(60-k*12,-30-k*45);X.closePath()},'#2d6a4f',5);
 for(let k=0;k<5;k++)circ(Math.sin(k*2.3)*30,-50-k*22,6,['#ffd166','#e63946','#fff'][k%3],0);path(()=>{for(let k=0;k<10;k++){const a=-Math.PI/2+k*Math.PI/5,r=k%2?8:18;X.lineTo(Math.cos(a)*r,-215+Math.sin(a)*r)}X.closePath()},'#ffd166',3);X.restore();
 X.restore();if(o.tag){X.save();X.translate(x+180*s,y-300*s);X.rotate(Math.sin(t*2.2)*.15);line([[0,0],[0,60*s]],3,'#333');X.translate(0,60*s);rr(-110*s,0,220*s,90*s,10*s,'#e63946',4);txt(o.tag,0,45*s,30*s,'#fff',0,'900 ');X.restore()}}
// renewForm3(x,y,s,{stamp:0..1,title,rot}) 1970s official form: 'COPYRIGHT RENEWAL', typed fields, EMPTY signature line, optional 'NOT RENEWED' stamp thump
function renewForm3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);gshadow(0,250,230,.25);rr(-220,-290,440,580,6,'#f7f1dc',6);
 txt(o.title||'COPYRIGHT',0,-240,40,'#151515',0,"900 ");txt('RENEWAL · FORM R',0,-195,26,'#444',0,"800 ");line([[-180,-165],[180,-165]],4,'#151515');
 const F=['Title:  ✓','Year:  1946','Owner:  ✓','Due:  1974'];F.forEach((f,i)=>{txt(f,-170,-120+i*58,26,'#333',0,"700 'Courier New',",'left');line([[-170,-98+i*58],[170,-98+i*58]],2,'rgba(0,0,0,.3)')});
 txt('Signature:',-170,150,26,'#333',0,"800 ",'left');line([[-170,200],[170,200]],4,'#151515');txt('?',140,170,44,'#e63946',0,'900 ');
 if(o.stamp>0){const p=C(o.stamp);X.save();X.translate(0,40);X.rotate(-.22);X.scale(lerp(2.2,1,eo(p)),lerp(2.2,1,eo(p)));X.globalAlpha=C(p*2)*.9;X.strokeStyle='#d62828';X.lineWidth=10;X.strokeRect(-190,-50,380,100);txt('NOT RENEWED',0,2,52,'#d62828',0,"900 ");X.restore()}X.restore()}
// office74(t,{chair}) 1974 office: olive wallpaper, venetian-blind window onto a city, wall clock, '1974' calendar, filing cabinet, desk front (top edge y 1330) with rotary phone that rings (o.ring) and an empty swivel chair that spins
function office74(t,o={}){proom(t,{hz:1330,wall:'#6f7a4a',wall2:'#59633a',floor:'#7a5a3a',floor2:'#5a4028'});
 rr(560,330,400,470,10,'#e8e2c8',8);X.save();X.beginPath();X.rect(575,345,370,440);X.clip();const sg=X.createLinearGradient(0,345,0,785);sg.addColorStop(0,'#f2b880');sg.addColorStop(1,'#ffe3b3');X.fillStyle=sg;X.fillRect(575,345,370,440);
 for(let k=0;k<6;k++){X.fillStyle='#b08a6a';X.fillRect(585+k*62,560-((k*37)%120),50,240+((k*37)%120))}for(let k=0;k<11;k++){X.fillStyle='rgba(240,232,210,.85)';X.fillRect(575,350+k*40,370,18)}X.restore();
 circ(300,480,90,'#f4efe0',8);for(let k=0;k<12;k++){const a=k*Math.PI/6;line([[300+Math.cos(a)*72,480+Math.sin(a)*72],[300+Math.cos(a)*80,480+Math.sin(a)*80]],4,'#333')}line([[300,480],[300+Math.cos(t*.6-1.6)*55,480+Math.sin(t*.6-1.6)*55]],6,'#151515');line([[300,480],[300+Math.cos(t*6)*70,480+Math.sin(t*6)*70]],3,'#c1121f');
 rr(120,640,200,240,6,'#fff',5);rr(120,640,200,56,6,'#2a6f97',0);txt('1974',220,668,36,'#fff',0,'900 ');txt('JAN',220,760,52,'#151515',0,'900 ');
 rr(-60,760,170,570,8,'#8d99ae',7);for(let k=0;k<3;k++){rr(-45,790+k*180,140,150,6,'#a5b0c2',4);rr(0,850+k*180,50,14,6,'#555',0)}
 const ca=o.chair==null?t*2.2:o.chair;X.save();X.translate(820,1370);line([[0,0],[0,130]],14,'#333');for(let k=0;k<5;k++){const a=k*1.2566+ca*.3;line([[0,130],[Math.cos(a)*90,130+Math.sin(a)*20]],10,'#333')}
 X.scale(Math.cos(ca)>0?1:-1,1);rr(-110,-60,220,70,26,'#7b2d26',6);rr(-100*Math.abs(Math.cos(ca))-10,-330,200*Math.abs(Math.cos(ca))+20,280,40,'#8b3a30',6);X.restore();
 // desk (front)
 rr(-100,1330,1300,90,6,'#6b4423',8);rr(-100,1420,1300,700,0,'#5a381c',0);X.fillStyle='rgba(255,255,255,.06)';X.fillRect(-100,1340,1300,14);
 const rg=o.ring?Math.sin(t*40)*4:0;X.save();X.translate(230+rg,1300);ell(0,0,110,40,'#2b2b2b',6);rr(-100,-60,200,60,20,'#1f1f1f',5);circ(0,-20,36,'#e0d6c0',4);for(let k=0;k<10;k++){circ(Math.cos(k*.6)*24,-20+Math.sin(k*.6)*24,4,'#333',0)}
 X.translate(0,-70-(o.ring?Math.abs(Math.sin(t*20))*10:0));rr(-130,-26,260,40,20,'#1f1f1f',6);X.restore();
 if(o.ring){for(let k=0;k<2;k++){X.globalAlpha=.7;X.strokeStyle='#fff';X.lineWidth=6;X.beginPath();X.arc(230,1210,70+k*30+(t*80)%30,-2.6,-.5);X.stroke();X.globalAlpha=1}}
 rr(840,1250,120,90,10,'#c8b98f',5);X.fillStyle='rgba(255,255,255,.6)';for(let k=0;k<3;k++){X.beginPath();X.moveTo(870+k*25,1240);X.quadraticCurveTo(860+k*25,1200,875+k*25,1170+Math.sin(t*3+k)*6);X.strokeStyle='rgba(255,255,255,.5)';X.lineWidth=5;X.stroke()}}
// tvGuide3(x,y,s,{fill:n cells,title,sub,p}) Christmas TV-listings magazine page: masthead, 8 channel rows (number badge + time + show); rows < fill show the SAME film title in bold red with a star
function tvGuide3(x,y,s=1,o={}){const ti=o.title||'THE FILM ⭐';X.save();X.translate(x,y);X.scale(s,s);gshadow(0,560,420,.3);rr(-380,-560,760,1120,10,'#fbf6e6',7);
 rr(-380,-560,760,170,10,'#c1121f',0);txt('TV WEEK',0,-505,78,'#fff8e1',0,"900 ");txt(o.sub||'CHRISTMAS EVE · 1980s',0,-430,30,'#ffe9a8',0,"800 ");
 const shows=['News','Cartoons','Game show','Weather','Carols live','Sports','Cooking','Talk show'];const ch=[2,4,5,7,9,11,13,26];
 for(let i=0;i<8;i++){const ry=-340+i*108;line([[-350,ry+50],[350,ry+50]],2,'rgba(0,0,0,.18)');circ(-310,ry,34,'#1d3557',0);txt(String(ch[i]),-310,ry+2,34,'#fff',0,"900 ");
  txt(['6:00','7:30','8:00','8:30','9:00','9:30','10:00','11:00'][i],-230,ry,28,'#555',0,"800 ",'left');
  const f=C((o.fill||0)-i);if(f>0){X.save();X.translate(110,ry);X.scale(lerp(1.8,1,eo(f)),lerp(1.8,1,eo(f)));X.globalAlpha=C(f*2);rr(-210,-36,420,72,10,'#fff0b3',0);txt(ti,0,2,38,'#c1121f',0,"900 ");X.restore()}
  else txt(shows[i],-100,ry,32,'#222',0,"700 ",'left')}X.restore()}
// tvWall3(t,{fn,crowd:fn,p}) electronics shop window at night: brick facade, neon 'TV & RADIO' sign (flicker), big window x 140..940 y 420..1330 with 3x3 retro TVs on shelves all showing fn, glass reflections, snowy pavement (y 1450), snow; crowd(t) draws passers-by in front
function tvWall3(t,o={}){psky('#141a3a','#2a3168','#4a3f78',1450);X.fillStyle='#5a2e2a';X.fillRect(-3000,200,8000,1250);X.fillStyle='rgba(0,0,0,.14)';for(let j=0;j<40;j++)for(let i=-10;i<40;i++)X.fillRect(i*80+(j%2)*40,200+j*34,76,4);
 const nf=Math.sin(t*23)>-.85?1:.3;rr(240,230,600,130,30,'#151515',6);txt('TV & RADIO',540,298,78,`rgba(255,${120*nf+80|0},${200*nf|0},${nf})`,0,"900 ");glow(540,295,380,'255,90,180',.35*nf);
 rr(110,400,860,960,12,'#2b2b2b',10);X.save();X.beginPath();X.rect(130,420,820,920);X.clip();X.fillStyle='#1b1520';X.fillRect(130,420,820,920);
 for(let r=0;r<3;r++){rr(130,700+r*300,820,24,0,'#6b4423',0);for(let c=0;c<3;c++){const tx=270+c*270,ty=690+r*300;retroTV3(tx,ty,.42,{t:t+c*.3+r,fn:o.fn,legs:0,col:['#8a5a32','#5d4037','#a0522d'][(r+c)%3]});glow(tx-20,ty-80,180,'200,210,255',.18)}}
 X.globalAlpha=.12;X.fillStyle='#fff';X.beginPath();X.moveTo(200,420);X.lineTo(330,420);X.lineTo(160,1340);X.lineTo(130,1340);X.fill();X.beginPath();X.moveTo(700,420);X.lineTo(760,420);X.lineTo(560,1340);X.lineTo(520,1340);X.fill();X.globalAlpha=1;X.restore();
 const pg=X.createLinearGradient(0,1360,0,2000);pg.addColorStop(0,'#cfd6e6');pg.addColorStop(1,'#8f98ae');X.fillStyle=pg;X.fillRect(-3000,1360,8000,1000);X.fillStyle='rgba(180,190,255,.25)';X.fillRect(130,1360,820,80);
 if(o.crowd)o.crowd(t);psnow(t,.6,70)}

// ---------- craft ladder 2026-12-08 22:00 (locker_kinetic): parcel locker + walking parcel ----------
// parcelLocker3(x,y,s,{t,open:[col,row],p:0..1 door swing,screen:'text',blink,snow}) teal street parcel locker, feet at (x,y), ~600*s wide, ~900*s tall
//  3 columns x 5 rows of doors (col 0..2, row 0..4); the middle column rows 1-2 hold the screen + keypad. LOCKER3.door(c,r) gives a door's local rect.
const LOCKER3={door:(c,r)=>[-262+c*180,-790+r*152,164,140]};
function parcelLocker3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.25;ell(0,6,320,26,'#000',0);X.globalAlpha=1;
 rr(-285,-820,570,826,20,'#1f8a7a',7);X.fillStyle='rgba(255,255,255,.08)';X.fillRect(-270,-805,40,800);
 rr(-310,-900,620,88,22,'#16695d',7);txt('PARCEL LOCKER 📦',0,-856,40,'#fff',0,'900 ');
 if(o.snow!==0){rr(-318,-918,636,26,13,'#f4f8ff',0);for(let k=0;k<5;k++){X.fillStyle='#f4f8ff';X.beginPath();X.arc(-260+k*130,-893,16,0,Math.PI);X.fill()}}
 const op=o.open||[-1,-1],pp=C(o.p||0);
 for(let c=0;c<3;c++)for(let r=0;r<5;r++){if(c==1&&(r==1||r==2))continue;const[dx,dy,w,h]=LOCKER3.door(c,r);
  if(op[0]==c&&op[1]==r&&pp>0){rr(dx,dy,w,h,8,'#10161c',5);if(o.inside)o.inside(dx+w/2,dy+h);
   const dw=w*(1-pp*.82);X.save();X.beginPath();X.moveTo(dx,dy);X.lineTo(dx-dw*.35*pp,dy-10*pp);X.lineTo(dx-dw*.35*pp,dy+h+10*pp);X.lineTo(dx,dy+h);X.closePath();X.fillStyle='#e9eef2';X.fill();X.lineWidth=5;X.strokeStyle='#151515';X.stroke();X.restore();continue}
  rr(dx,dy,w,h,8,'#e3e9ee',5);rr(dx+w-34,dy+h/2-18,12,36,5,'#9aa6b0',0);txt(String(c*5+r+1),dx+22,dy+22,20,'#7a8790',0,'800 ')}
 // screen + keypad
 rr(-82,-640,164,128,12,'#0d1b2a',5);const bl=o.blink?(Math.sin(t*8)>0?1:.35):1;X.save();X.globalAlpha=bl;txt(o.screen||'📦',0,-576,o.screen&&o.screen.length>8?20:30,'#7CFFB2',0,'800 ');X.restore();
 if(o.blink)glow(0,-576,160,'124,255,178',.35*bl);
 for(let k=0;k<9;k++)rr(-62+(k%3)*44,-492+Math.floor(k/3)*36,36,28,6,'#c9d2d9',3);
 X.restore()}
// walkBox3(x,y,s,{t,walk,hop,tilt,look,tag,eyes,arms,kick,dangle}) a cardboard parcel on little legs, feet at (x,y), ~300*s wide, ~360*s tall.
//  walk = phase (t*k) or null; hop 0..1 lifts it; look [-1..1,-1..1] pupils; tag = red sticker text ('RETURN ↩'); eyes 0 = no face; dangle = legs hang + kick (carried)
function walkBox3(x,y,s=1,o={}){const w=o.walk==null?null:o.walk,ph=w==null?0:w*9,hop=-(o.hop||0)*120;
 const bob=w==null?0:-Math.abs(Math.sin(ph))*14;X.save();X.translate(x,y);X.scale(s,s);
 if(!o.dangle){X.globalAlpha=.22;ell(0,4,150,18,'#000',0);X.globalAlpha=1}
 for(const sd of[-1,1]){let fx,fy;const hy=-112+bob+hop;
  if(o.dangle){const k=Math.sin((o.t||0)*12+(sd>0?Math.PI:0));fx=sd*50+k*28;fy=hy+105}
  else{const q=ph+(sd>0?Math.PI:0),sw=w==null?0:Math.sin(q),lift=w==null?0:Math.max(0,-Math.cos(q))*26;fx=sd*55+sw*42;fy=-lift+hop}
  line([[sd*55,hy],[fx,fy-10]],13,'#151515');X.fillStyle='#151515';X.beginPath();X.ellipse(fx+16,fy-10,32,15,0,0,7);X.fill()}
 X.translate(0,-105+bob+hop);X.rotate(o.tilt||(w==null?0:Math.sin(ph)*.05));
 // little arms swinging
 if(o.arms!==0)for(const sd of[-1,1]){const a=w==null?.3:Math.sin(ph+(sd>0?0:Math.PI))*.6;const ax=sd*150,ay=-130,ex=ax+sd*Math.cos(a)*70,ey=ay+60+Math.sin(a)*40;line([[ax,ay],[ex,ey]],11,'#151515');X.fillStyle='#151515';X.beginPath();X.ellipse(ex,ey,17,15,0,0,7);X.fill()}
 rr(-150,-250,300,250,18,'#d9a066',7);X.fillStyle='rgba(120,70,20,.16)';X.fillRect(-146,-70,292,66);
 X.fillStyle='#ead39a';X.fillRect(-22,-246,44,242);X.fillStyle='rgba(0,0,0,.08)';X.fillRect(-22,-246,6,242);
 rr(44,-110,90,62,6,'#fff',4);X.fillStyle='#333';for(let i=0;i<3;i++)X.fillRect(56,-96+i*16,i==2?40:66,6);
 if(o.eyes!==0){const lk=o.look||[0,0];for(const ex of[-82,-18]){circ(ex,-170,26,'#fff',5);circ(ex+lk[0]*10,-170+lk[1]*10,11,'#151515',0)}
  if(o.smug){X.fillStyle='#d9a066';X.fillRect(-112,-200,124,22)}line([[-74,-120],[-50,-112],[-26,-120]],5,'#151515')}
 if(o.tag){X.save();X.translate(-80,-40);X.rotate(-.12);rr(-70,-26,140,52,10,'#e24a4a',4);txt(o.tag,0,0,24,'#fff',0,'900 ');X.restore()}
 X.restore()}

// ===== Gingerbread kit (2026-12-09 08:00 REMINDER OF THE DAY, example pipeline/examples/ginger_kinetic/) =====
// gingerHouse3(x,baseY,s,{t,fall:0..1,iced:0..1,lit}) gingerbread house on a board; fall = walls slide apart + roof slips (no icing = no glue);
// iced = white icing piping, snowy roof, gumdrops; lit = warm glow in the window. Footprint ~ x±190*s, height ~360*s above baseY.
function gingerHouse3(x,y,s=1,o={}){const t=o.t||0,f=C(o.fall||0),ic=C(o.iced||0);const G='#b8692e',GD='#8a4a1e',IC='#ffffff';
 X.save();X.translate(x,y);X.scale(s,s);
 X.globalAlpha=.25;ell(0,8,250,26,'#000',0);X.globalAlpha=1;rr(-240,-6,480,22,10,'#e9e2d6',5);
 const crumbs=f>.2;if(crumbs){for(let k=0;k<9;k++){const cx=-200+rnd(k+40)*400,cy=-2+rnd(k+3)*8;circ(cx,cy,4+rnd(k)*5,GD,0)}}
 const wob=Math.sin(t*14)*.02*f*(1-f);
 // side wall (right), leans out
 X.save();X.translate(150,0);X.rotate(f*.55+wob);path(()=>{X.moveTo(0,0);X.lineTo(70,-40);X.lineTo(70,-240);X.lineTo(0,-200);X.closePath()},GD,6);
 for(let k=0;k<3;k++)circ(35,-60-k*50,9,['#e2453a','#2fa36b','#ffd23f'][k],3);X.restore();
 // front wall, tips forward-left
 X.save();X.translate(-150,0);X.rotate(-f*.42-wob);X.translate(150,0);
 path(()=>{X.moveTo(-150,0);X.lineTo(150,0);X.lineTo(150,-200);X.lineTo(0,-300);X.lineTo(-150,-200);X.closePath()},G,7);
 X.globalAlpha=.18;path(()=>{X.moveTo(-150,0);X.lineTo(-150,-200);X.lineTo(0,-300);X.lineTo(-20,-290);X.lineTo(-130,-195);X.lineTo(-130,0);X.closePath()},'#fff',0);X.globalAlpha=1;
 // door + window
 rr(-40,-120,80,120,40,GD,6);circ(22,-58,6,'#ffd23f',0);
 const wl=o.lit?'#ffd37a':'#5a2e16';rr(60,-160,64,64,8,wl,6);if(o.lit){X.save();X.globalAlpha=.35+.1*Math.sin(t*5);circ(92,-128,70,'#ffd37a',0);X.restore()}
 line([[92,-160],[92,-96]],5,'#6b3a18');line([[60,-128],[124,-128]],5,'#6b3a18');
 rr(-124,-160,64,64,8,wl,6);line([[-92,-160],[-92,-96]],5,'#6b3a18');line([[-124,-128],[-60,-128]],5,'#6b3a18');
 // candy buttons stay (stuck on with a lick)
 for(let k=0;k<4;k++)circ(-110+k*73,-24,10,['#e2453a','#2fa36b','#ffd23f','#3d7be0'][k],3);
 // icing piping
 if(ic>0){X.save();X.globalAlpha=ic;X.lineWidth=9;X.strokeStyle=IC;X.lineCap='round';X.beginPath();for(let k=0;k<=12;k++){const px=-150+k*25;X.moveTo(px,-200+(k>6?0:0));}X.stroke();
  // scallops along the gables
  for(let k=0;k<7;k++){const a=k/7,b=(k+1)/7;X.beginPath();X.moveTo(-150+a*150,-200-a*100);X.quadraticCurveTo(-150+(a+b)/2*150,-200-(a+b)/2*100+18,-150+b*150,-200-b*100);X.stroke();
   X.beginPath();X.moveTo(a*150,-300+a*100);X.quadraticCurveTo((a+b)/2*150,-300+(a+b)/2*100+18,b*150,-300+b*100);X.stroke()}
  X.strokeRect(-128,-162,68,68);X.strokeRect(56,-162,72,68);X.beginPath();X.arc(0,-80,44,Math.PI,0);X.stroke();
  for(let k=0;k<4;k++){X.beginPath();X.arc(-110+k*73,-24,15,0,7);X.stroke()}X.restore()}
 X.restore();
 // roof: two panels; slips down-right and tilts when falling
 X.save();X.translate(f*120,f*150);X.rotate(f*.35+wob*2);
 path(()=>{X.moveTo(-200,-190);X.lineTo(0,-330);X.lineTo(30,-290);X.lineTo(-170,-150);X.closePath()},'#9c5524',6);
 path(()=>{X.moveTo(0,-330);X.lineTo(210,-190);X.lineTo(180,-150);X.lineTo(-20,-290);X.closePath()},'#a85d28',6);
 // roof tiles (chocolate buttons)
 for(let k=0;k<5;k++){circ(-170+k*36,-200-k*24,9,'#5a2e16',0);circ(30+k*36,-306+k*24,9,'#5a2e16',0)}
 if(ic>0){X.save();X.globalAlpha=ic;path(()=>{X.moveTo(-205,-192);X.lineTo(0,-338);X.lineTo(215,-192);X.quadraticCurveTo(190,-176,170,-196);X.quadraticCurveTo(150,-170,128,-206);X.quadraticCurveTo(105,-180,84,-222);X.lineTo(0,-280);X.lineTo(-84,-222);X.quadraticCurveTo(-105,-180,-128,-206);X.quadraticCurveTo(-150,-170,-170,-196);X.quadraticCurveTo(-190,-176,-205,-192);X.closePath()},IC,5);
  for(let k=0;k<5;k++)ell(-120+k*60,-250-Math.abs(k-2)*-14-(2-Math.abs(k-2))*40,12,10,['#e2453a','#2fa36b','#ffd23f','#e2453a','#2fa36b'][k],3);X.restore()}
 // chimney
 rr(90,-300,40,60,6,GD,5);if(ic>0){X.save();X.globalAlpha=ic;rr(84,-312,52,18,9,IC,4);X.restore()}
 X.restore();
 X.restore()}
// gingerMan3(x,feetY,s,{t,hold:0..1 arms up, wave, run, happy, look, sweat}) little gingerbread man with icing squiggles (~150*s tall)
function gingerMan3(x,y,s=1,o={}){const t=o.t||0,h=C(o.hold||0),run=o.run!=null;const B='#c07436';X.save();X.translate(x,y);X.scale(s,s);
 const bob=run?Math.abs(Math.sin(o.run*10))*10:0;X.translate(0,-bob);X.globalAlpha=.2;ell(0,4+bob,46,8,'#000',0);X.globalAlpha=1;
 const lg=run?Math.sin(o.run*10)*.5:0;
 X.save();X.translate(-16,-50);X.rotate(lg);rr(-14,0,28,52,13,B,5);X.restore();X.save();X.translate(16,-50);X.rotate(-lg);rr(-14,0,28,52,13,B,5);X.restore();
 const aL=lerp(-.5,-2.6,h)+(o.wave?Math.sin(t*10)*.4:0),aR=lerp(.5,2.6,h)+(run?Math.sin(o.run*10)*.6:0);
 rr(-34,-112,68,72,24,B,6);circ(0,-150,36,B,6);
 const AL=lerp(56,84,h);for(const [sx,a] of [[-30,aL],[30,aR]]){X.save();X.translate(sx,-100);X.rotate(a);rr(-12,-4,24,AL,12,B,5);X.strokeStyle='#fff';X.lineWidth=4;X.beginPath();for(let k=0;k<4;k++){X.lineTo(k%2?-7:7,10+k*(AL-20)/4)}X.stroke();X.restore()}
 circ(0,-92,6,'#e2453a',0);circ(0,-70,6,'#2fa36b',0);
 const lk=o.look||[0,0];circ(-12+lk[0]*4,-156+lk[1]*3,5,'#2a1406',0);circ(12+lk[0]*4,-156+lk[1]*3,5,'#2a1406',0);
 X.strokeStyle='#fff';X.lineWidth=4;X.lineCap='round';X.beginPath();if(o.happy)X.arc(0,-146,12,.2,Math.PI-.2);else{X.moveTo(-9,-136);X.quadraticCurveTo(0,-144,9,-136)}X.stroke();
 if(o.sweat){X.save();X.globalAlpha=.85;path(()=>{X.moveTo(34,-176);X.quadraticCurveTo(44,-160,34,-156);X.quadraticCurveTo(24,-160,34,-176)},'#8fd3ff',0);X.restore()}
 X.restore()}
// cornerShop3(x,baseY,s,{t,lit,sign}) little corner-shop front (striped awning, glowing window with jars + icing-sugar box, open door, chalk A-board)
function cornerShop3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 rr(-230,-520,460,520,0,'#3f6f6a',6);rr(-230,-560,460,60,10,'#2a4d49',6);txt(o.sign||'CORNER SHOP',0,-530,40,'#ffe9b0',0,'900 ');
 for(let k=0;k<8;k++){path(()=>{X.moveTo(-240+k*60,-500);X.lineTo(-180+k*60,-500);X.lineTo(-180+k*60,-420);X.quadraticCurveTo(-210+k*60,-400,-240+k*60,-420);X.closePath()},k%2?'#f4efe6':'#e2453a',4)}
 const g=o.lit===0?'#5f6b78':'#ffd98a';rr(-200,-380,250,240,10,g,6);if(o.lit!==0){X.save();X.globalAlpha=.25+.08*Math.sin(t*3);circ(-75,-260,190,'#ffd98a',0);X.restore()}
 for(let k=0;k<3;k++){line([[-190,-300+k*70],[40,-300+k*70]],6,'#7a5432')}
 for(let k=0;k<5;k++){rr(-180+k*44,-360,30,50,8,['#e2453a','#2fa36b','#3d7be0','#ffd23f','#e2508a'][k],3)}
 rr(-170,-290,90,60,6,'#ffffff',4);txt('ICING',-125,-268,18,'#e2453a',0,'900 ');txt('SUGAR',-125,-246,16,'#3d7be0',0,'900 ');
 for(let k=0;k<4;k++)circ(-50+k*26,-224,11,['#c07436','#e2453a','#c07436','#2fa36b'][k],3);
 rr(80,-380,120,380,8,'#2a4d49',6);rr(96,-360,88,200,6,o.lit===0?'#5f6b78':'#ffe7a8',4);circ(170,-180,6,'#ffd23f',0);
 // A-board
 X.save();X.translate(-150,0);path(()=>{X.moveTo(-50,0);X.lineTo(-30,-140);X.lineTo(30,-140);X.lineTo(50,0)},'#2b2b2b',6);txt('OPEN',0,-100,22,'#fff',0,'900 ');txt('til 8',0,-66,18,'#ffd23f',0,'700 ');X.restore();
 X.restore()}

// ===== craft ladder 2026-12-09 10:00 FUN FACT (pigeon_doc): town square kit
// pigeonFly3(x,y,s,{t,flip,land:0..1}) flying pigeon, wings flap (land 1 = wings up, legs down, about to perch)
function pigeonFly3(x,y,s=1,o={}){const t=o.t||0,f=Math.sin(t*22+(o.ph||0)),ld=o.land||0;X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);X.rotate(-.12+ld*.2);
 const wing=(sg)=>{X.save();X.scale(1,sg);X.rotate(lerp(f*.9,-.9,ld));X.fillStyle='#6a6f86';X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.moveTo(-10,-60);X.quadraticCurveTo(-40,-170,-120,-150);X.quadraticCurveTo(-70,-110,-30,-50);X.closePath();X.fill();X.stroke();
  line([[-50,-120],[-90,-140]],3,'#4a4f66');X.restore()};
 X.save();X.translate(0,-60);wing(-1);X.restore();
 if(ld>.3){line([[-8,-30],[-10,-4]],5,'#e2766a');line([[10,-30],[12,-4]],5,'#e2766a')}
 X.fillStyle='#8a8fa4';X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.ellipse(0,-60,62,34,-.1,0,7);X.fill();X.stroke();
 X.fillStyle='#6a6f86';X.beginPath();X.moveTo(-50,-66);X.lineTo(-104,-50+f*6);X.lineTo(-50,-46);X.fill();X.stroke();
 X.save();X.globalAlpha=.8;X.fillStyle='#5fbf9a';X.beginPath();X.ellipse(36,-78,18,12,.3,0,7);X.fill();X.restore();
 circ(50,-96,22,'#8a8fa4',5);circ(56,-100,6,'#ff8a3a',0);circ(57,-100,3,'#151515',0);X.fillStyle='#e6b04a';X.beginPath();X.moveTo(68,-96);X.lineTo(88,-90);X.lineTo(68,-86);X.fill();
 X.save();X.translate(0,-60);wing(1);X.restore();X.restore()}
// streetClock3(x,baseY,s,{h,m,t,sec}) green cast-iron town-square clock on a pole (face centre ~ baseY-760*s, r 120*s), hands from h:m (fractional ok)
function streetClock3(x,y,s=1,o={}){const h=o.h||0,m=o.m||0;X.save();X.translate(x,y);X.scale(s,s);
 X.save();X.globalAlpha=.22;X.fillStyle='#000';X.beginPath();X.ellipse(0,6,90,14,0,0,7);X.fill();X.restore();
 rr(-50,-60,100,60,10,'#2f5a46',6);rr(-22,-640,44,590,10,'#3a6b54',6);rr(-34,-660,68,30,8,'#2f5a46',5);
 for(let k=0;k<4;k++)rr(-30,-560+k*110,60,10,4,'#2f5a46',0);
 X.translate(0,-780);circ(0,0,140,'#2f5a46',7);circ(0,0,120,'#fffaf0',6);
 for(let k=0;k<12;k++){const a=k/12*Math.PI*2;line([[Math.sin(a)*98,-Math.cos(a)*98],[Math.sin(a)*(k%3?108:88),-Math.cos(a)*(k%3?108:88)]],k%3?4:9,'#2a2a2a')}
 const ah=((h%12)+m/60)/12*Math.PI*2,am=(m/60)*Math.PI*2;line([[0,0],[Math.sin(ah)*58,-Math.cos(ah)*58]],12,'#151515');line([[0,0],[Math.sin(am)*90,-Math.cos(am)*90]],7,'#151515');
 if(o.sec!=null){const as=o.sec*Math.PI*2;line([[0,0],[Math.sin(as)*96,-Math.cos(as)*96]],3,'#d23a2e')}
 circ(0,0,10,'#d23a2e',0);X.save();X.globalAlpha=.35;X.fillStyle='#fff';X.beginPath();X.ellipse(-46,-56,50,24,-.5,0,7);X.fill();X.restore();
 X.fillStyle='#c9a24a';X.beginPath();X.moveTo(-30,-140);X.lineTo(0,-190);X.lineTo(30,-140);X.fill();X.restore()}
// townSquare3(t,{morn}) cobbled town square: painted sky, gabled old-town facades with flower boxes + shop awnings, Christmas garland + lights, café tables, lamp posts; floor from y 1330
function townSquare3(t,o={}){const mn=o.morn?1:0;
 psky(mn?'#ffd7a8':'#9fd3ff',mn?'#ffeccc':'#d7efff','#fff6e4',1000);psun(mn?220:860,mn?520:280,90,t);
 const _pb=pblur;pblur=(px,fn)=>fn();pclouds(t,280,'#fbfbff','#d9e2f0');pblur=_pb;
 const cols=['#e7a36b','#d96b5a','#f2d27a','#8fb7a6','#c98fb0','#e7a36b','#9bb4d6'];
 for(let k=0;k<7;k++){const x=-160+k*200,h=560+rnd(k+11)*200,top=1330-h;X.fillStyle=cols[k];X.fillRect(x,top,200,h);
  X.fillStyle=hexmix(cols[k],'#000000',.25);X.beginPath();X.moveTo(x-6,top);X.lineTo(x+100,top-110-rnd(k)*40);X.lineTo(x+206,top);X.fill();
  for(let r=0;r<3;r++)for(let c=0;c<2;c++){const wx=x+34+c*82,wy=top+60+r*130;rr(wx,wy,50,78,8,mn?'#ffe2a6':'#bfe1f2',4);X.fillStyle='#e2533d';X.fillRect(wx-6,wy+80,62,10);circ(wx+10,wy+80,7,'#5fbf6a',0);circ(wx+38,wy+80,7,'#ff7aa8',0)}
  const sx=x+20;for(let q=0;q<6;q++){X.fillStyle=q%2?'#fff':(k%2?'#2f8f83':'#c0392b');X.fillRect(sx+q*27,1150,27,46)}rr(sx,1196,162,134,6,'rgba(40,30,30,.55)',0)}
 X.strokeStyle='#2f6b3a';X.lineWidth=8;X.beginPath();for(let x=-100;x<=1180;x+=20)X.lineTo(x,960+Math.sin(x/200)*40+Math.cos(x/90)*6);X.stroke();
 for(let k=0;k<14;k++){const x=-60+k*90,y=968+Math.sin(x/200)*40;circ(x,y,9,['#ffd23f','#ff6a5a','#7cc8ff','#8fe39a'][k%4],0);glow(x,y,30,'255,220,140',.5+.4*Math.sin(t*4+k))}
 const g=X.createLinearGradient(0,1330,0,1920);g.addColorStop(0,'#cbbfae');g.addColorStop(1,'#a99c88');X.fillStyle=g;X.fillRect(-3000,1330,8000,700);
 X.strokeStyle='rgba(60,40,20,.16)';X.lineWidth=3;for(let r=0;r<10;r++){const y=1350+r*r*7+r*20;X.beginPath();X.moveTo(-200,y);X.lineTo(1300,y);X.stroke();for(let c=0;c<16;c++){const x=-200+c*100+(r%2)*50;X.beginPath();X.moveTo(x,y);X.lineTo(x+(x-540)*.1,y+20+r*6);X.stroke()}}
 for(const lx of[60,1020]){rr(lx-8,800,16,540,6,'#2a2a2a',4);circ(lx,790,26,mn?'#fff3c2':'#fffbe0',5);glow(lx,790,90,'255,230,150',.4)}}

// ---- Toy-strike + month-calendar kit (2026-12-09 13:00 WHAT IS 'Every month?', pipeline/examples/strike_whatis/) ----
// teddy3(x,feetY,s,{t,col,walk,phase,sign:'TEXT',signCol,mood:'mad'|'happy',look}) marching teddy bear; sign = a picket sign held up on a stick (board centre ~ y-330*s).
// picket3(x,y,s,{text,rot,col,ink}) picket sign alone, (x,y) = the bottom of the stick; board ~ 250x130 at y-300..y-170 (local).
// monthCal3(x,y,s,{month,next,flip:0..1,ring:0..1,ping:0..1,coin,today:9}) (today = red ring on that day) wall calendar on a nail, (x,y) = nail; month = 'JANUARY'; the 1st is circled (ring) with a 💶 coin; flip turns the page over the top to `next`.
function picket3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);X.rotate(o.rot||0);
 rr(-9,-190,18,190,6,'#b98a52',5);rr(-130,-320,260,140,14,o.col||'#fff6e0',7);
 X.save();X.beginPath();X.rect(-122,-312,244,124);X.clip();const lines=String(o.text||'').split('\n');const fs=lines.length>1?46:56;
 lines.forEach((l,i)=>txt(l,0,-250+(i-(lines.length-1)/2)*fs*1.05,fs,o.ink||'#c8323a',0,'900 ',"center"));X.restore();X.restore()}
function teddy3(x,y,s=1,o={}){const t=o.t||0,c=o.col||'#b9814a',c2=o.col2||'#e6c39a',ph=o.phase||0,w=o.walk?t*7+ph:0,b=o.walk?Math.abs(Math.sin(w))*14:0,sw=o.walk?Math.sin(w):0,mad=o.mood!=='happy';
 X.save();X.translate(x,y-b*s);X.scale(s,s);gshadow(0,b+4,90,.25);
 // legs
 ell(-38+sw*10,-22,30,34,c,6);ell(38-sw*10,-22,30,34,c,6);ell(-38+sw*10,-14,18,16,c2,0);ell(38-sw*10,-14,18,16,c2,0);
 // body
 ell(0,-110,78,92,c,7);ell(0,-100,46,56,c2,0);
 // sign arm (right) up, other arm swings
 if(o.sign){const sx=60,sy=-150;picket3(sx+12,sy+20,.82,{text:o.sign,rot:.06+Math.sin(t*3+ph)*.06,col:o.signCol,ink:o.ink});ell(52,-150,24,40,c,6,-.5)}
 else ell(66,-120+sw*8,24,42,c,6,.5);
 ell(-66,-120-sw*8,24,42,c,6,-.5);
 // head
 X.translate(0,-230);const tl=Math.sin(t*3+ph)*.06;X.rotate(tl);
 circ(-58,-58,26,c,6);circ(58,-58,26,c,6);circ(-58,-58,13,c2,0);circ(58,-58,13,c2,0);
 circ(0,0,76,c,7);ell(0,26,36,28,c2,4);ell(0,12,13,9,'#2a1a12',0);
 const lk=o.look||[0,0];circ(-28+lk[0]*4,-14+lk[1]*4,9,'#151515',0);circ(28+lk[0]*4,-14+lk[1]*4,9,'#151515',0);circ(-25+lk[0]*4,-17,3,'#fff',0);circ(31+lk[0]*4,-17,3,'#fff',0);
 if(mad){line([[-44,-36],[-14,-26]],7,'#151515');line([[44,-36],[14,-26]],7,'#151515');line([[-12,44],[12,44]],5,'#2a1a12')}
 else{X.lineWidth=5;X.strokeStyle='#2a1a12';X.beginPath();X.arc(0,34,14,.2,Math.PI-.2);X.stroke();circ(-46,18,9,'rgba(255,120,140,.5)',0);circ(46,18,9,'rgba(255,120,140,.5)',0)}
 X.restore()}
function monthCal3(x,y,s=1,o={}){const f=C(o.flip||0);X.save();X.translate(x,y);X.scale(s,s);
 const page=(m,ring,coin,shade)=>{rr(-170,30,340,380,14,'#ffffff',7);rr(-170,30,340,92,14,'#d63a3a',0);X.fillStyle='#d63a3a';X.fillRect(-170,90,340,32);
  txt(m,0,78,44,'#ffffff',0);const D=['M','T','W','T','F','S','S'];for(let i=0;i<7;i++)txt(D[i],-138+i*46,146,22,'#9a9a9a',0);
  for(let d=1;d<=30;d++){const k=d-1+0,cx=-138+(k%7)*46,cy=190+Math.floor(k/7)*44;txt(String(d),cx,cy,d===1?30:24,d===1?'#151515':'#555',0)}
  if(ring>0){X.save();X.strokeStyle='#25a35a';X.lineWidth=7;X.lineCap='round';X.beginPath();X.arc(-138,190,30,-Math.PI/2,-Math.PI/2+Math.PI*2*C(ring));X.stroke();X.restore()}
  if(o.today&&m===o.month){const k=o.today-1,cx=-138+(k%7)*46,cy=190+Math.floor(k/7)*44;X.save();X.strokeStyle='#c8323a';X.lineWidth=6;X.beginPath();X.arc(cx,cy,24,0,7);X.stroke();X.restore()}
  if(coin){circ(-104,160,20,'#ffd23f',4);txt('€',-104,161,24,'#8a5a00',0)}
  if(shade){X.fillStyle=`rgba(0,0,0,${shade})`;X.fillRect(-170,30,340,380)}};
 line([[0,0],[-80,32]],4,'#555');line([[0,0],[80,32]],4,'#555');circ(0,0,8,'#888',3);
 page(o.next||o.month,f>0?(o.ring??1):0,f>.5&&o.coin,0);
 // current page flipping up over the top
 if(f<1){X.save();X.translate(0,30);X.scale(1,Math.cos(f*Math.PI));X.translate(0,-30);if(Math.cos(f*Math.PI)>0)page(o.month,o.ring??1,o.coin,f*.4);else{rr(-170,30,340,380,14,'#eee',7)}X.restore()}
 for(let i=0;i<6;i++)circ(-125+i*50,30,7,'#333',0);
 if(o.ping>0){const p=C(o.ping);X.save();X.translate(150,-10);X.scale(.6+.4*eo(p),.6+.4*eo(p));X.globalAlpha=C(p*3);circ(0,0,46,'#25d366',6);txt('🔔',0,2,44,'#fff',0);X.restore();glow(150,-10,140,'90,230,150',.35*p)}
 X.restore()}

// craft ladder 2026-12-09 18:00 FUN FACT 2 (ferry + Munich 1972, example pipeline/examples/ferry72_film/):
// harbour3(t,{ferryX,fs,ferry:fn(x,y),morn,lights,clock,gull:fn}) winter-morning island harbour: peach->blue sky, island hills with white houses + bell tower,
//   sea band (hz 1160..1480) with shimmer + wake, stone quay (y>=1480) with block texture, tyre fenders, 2 bollards (BOLL3 = [[250,1530],[880,1530]]),
//   ticket kiosk (left, clock + 'TICKETS'), lamp post with a wreath + string lights, gulls in the sky. Ferry drawn between sea and quay by o.ferry or ferryX.
// ferry3(x,y,s,{t,pax,wave,name,smoke}) white car ferry with blue stripe, red keel, bridge windows, funnel smoke, deck rail; pax = fn(t) drawing passengers in local coords (deck y≈-250)
// gull3(x,y,s,{t,flap,wave,pie,laugh,look}) seagull (stands on feet at y), wave = wing wave, pie = mince pie in beak, laugh = open beak
// ferryTicket3(x,y,s,{rot,hl,date,dep}) paper ferry ticket with a big DEP time and a red marker circle (hl 0..1)
// film72(t,p) 1970s faded colour-film post filter (warm, lifted blacks, grain, flicker, gate weave, rounded Super-8 corners) - call last in a shot
// tvRoom72(t,{fn,tvX,tvY,tvS}) 1972 TV room: orange circle wallpaper, wood panelling, lava-ish lamp, plaid sofa, rug; retroTV3 with fn on screen
// race72(t,w,h,{live,run}) a 1970s TV picture of a sprint (lanes, runners in heat, 'LIVE' bug) for retroTV3's fn
// track72(t,{done,clock}) 1972 stadium: stands full of crowd dots + flags, scoreboard '100 m · HEAT 1 · FINISHED', perspective track with lanes + finish line
const BOLL3=[[250,1530],[820,1530]];
function gull3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);const bob=Math.abs(Math.sin(t*3))*3;
 line([[-10,0],[-14,-60]],7,'#e8902a');line([[14,0],[12,-60]],7,'#e8902a');line([[-24,0],[-2,0]],7,'#e8902a');line([[2,0],[24,0]],7,'#e8902a');
 X.translate(0,-60-bob);
 ell(0,-40,58,44,'#ffffff',6);
 const wv=o.wave?Math.sin(t*10)*0.6:0, fl=o.flap?Math.sin(t*26)*0.9:0;
 X.save();X.translate(-6,-56);X.rotate(-0.25+wv*-1.2+fl);ell(-36,6,60,24,'#9aa6b2',6,-0.15);ell(-80,10,20,12,'#2b2f38',0,-0.15);X.restore();
 X.save();X.translate(26,-16);ell(0,-70,34,32,'#ffffff',6);X.restore();
 const ex=34+(o.look?o.look*6:0);circ(ex,-92,7,'#151515',0);circ(ex+2,-94,2.5,'#fff',0);
 if(o.laugh){X.fillStyle='#f5b82e';X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.moveTo(52,-82);X.lineTo(96,-90+Math.sin(t*30)*4);X.lineTo(56,-76);X.closePath();X.fill();X.stroke();X.beginPath();X.moveTo(52,-74);X.lineTo(92,-60-Math.abs(Math.sin(t*30))*10);X.lineTo(54,-68);X.closePath();X.fill();X.stroke();circ(76,-81,3,'#e53935',0)}
 else{X.fillStyle='#f5b82e';X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.moveTo(52,-82);X.lineTo(98,-76);X.lineTo(52,-70);X.closePath();X.fill();X.stroke();circ(80,-76,3,'#e53935',0)}
 if(o.pie){X.save();X.translate(100,-72);ell(0,0,26,12,'#c98a3e',5);ell(0,-6,22,7,'#e8b46a',0);for(let k=-1;k<=1;k++)circ(k*9,-8,2.5,'#7a2a1a',0);X.restore()}
 X.restore()}
function ferry3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y+Math.sin(t*1.6)*4);X.rotate(Math.sin(t*1.2)*.008);X.scale(s,s);
 // wake
 X.globalAlpha=.55;for(let k=0;k<5;k++){const L=200+k*90;ell(380+k*60,10+k*4,L*.5,8+k*2,'rgba(255,255,255,.55)',0)}X.globalAlpha=1;
 // hull
 X.fillStyle='#b83228';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-460,-40);X.lineTo(460,-40);X.lineTo(400,30);X.lineTo(-420,30);X.closePath();X.fill();X.stroke();
 X.fillStyle='#ffffff';X.beginPath();X.moveTo(-470,-150);X.lineTo(480,-150);X.lineTo(460,-40);X.lineTo(-460,-40);X.closePath();X.fill();X.stroke();
 X.fillStyle='#1f5fa8';X.fillRect(-466,-104,940,22);
 txt(o.name||'ISLAND STAR',-40,-126,30,'#1f3a5f',0,'900 ');
 for(let k=0;k<9;k++)circ(-380+k*80,-62,9,'#2b3f55',3);
 // car deck opening + cars
 rr(220,-104,200,62,6,'#2a2f3a',5);rr(240,-90,70,38,10,'#e63946',0);rr(320,-88,80,36,10,'#ffd166',0);
 // superstructure
 rr(-330,-250,560,100,10,'#f6f6f6',7);for(let k=0;k<8;k++)rr(-310+k*66,-232,48,40,8,'#7fb2d9',4);
 rr(-200,-330,320,82,10,'#ffffff',7);for(let k=0;k<5;k++)rr(-184+k*62,-314,48,34,6,'#3a5f86',4);
 // rail
 line([[-340,-262],[240,-262]],4,'#1b1b1b');for(let k=0;k<12;k++)line([[-340+k*50,-262],[-340+k*50,-252]],3,'#1b1b1b');
 // funnel + smoke
 rr(10,-420,70,96,8,'#ffffff',7);rr(10,-420,70,26,4,'#1f5fa8',0);
 if(o.smoke!==0)for(let k=0;k<6;k++){const p=((t*.35+k/6)%1);X.globalAlpha=(1-p)*.5;circ(45+p*170,-440-p*160,18+p*46,'#e8e6ea',0)}X.globalAlpha=1;
 // flag
 line([[-450,-150],[-450,-260]],5,'#555');X.fillStyle='#1f5fa8';X.beginPath();X.moveTo(-450,-258);X.quadraticCurveTo(-410,-250+Math.sin(t*7)*6,-380,-244);X.lineTo(-450,-222);X.closePath();X.fill();
 if(o.pax)o.pax(t);
 X.restore()}
function ferryTicket3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 rr(-230,-130,460,260,18,'#fbf6ea',7);X.setLineDash([10,10]);line([[120,-120],[120,120]],4,'#b9ad92');X.setLineDash([]);
 rr(-230,-130,460,56,18,'#1f5fa8',0);txt('⛴ FERRY · RETURN',-50,-101,26,'#fff',0,'900 ');
 txt(o.date||'SAT 19 DEC',-55,-36,34,'#333',0,'800 ');txt('DEP',-160,38,30,'#777',0,'800 ');txt(o.dep||'08:00',-20,40,76,'#151515',0,'900 ');
 txt('A',175,-30,60,'#1f5fa8',0,'900 ');txt('12',175,40,40,'#555',0,'800 ');
 const h=C(o.hl||0);if(h>0){X.save();X.strokeStyle='#e53935';X.lineWidth=10;X.lineCap='round';X.beginPath();X.ellipse(-30,40,150,62,-.05,-1.6,-1.6+h*6.5);X.stroke();X.restore()}
 X.restore()}
function harbour3(t,o={}){const hz=1160;
 // sky
 const sg=X.createLinearGradient(0,-400,0,hz);sg.addColorStop(0,o.morn?'#7fa8d6':'#8db3dc');sg.addColorStop(.6,'#cfd9ea');sg.addColorStop(1,'#f6d7c3');X.fillStyle=sg;X.fillRect(-600,-600,2300,hz+600);
 glow(820,hz-160,420,'255,214,170',.55);circ(820,hz-150,70,'#fff1d8',0);
 for(let k=0;k<4;k++){const cx=((k*420+t*12)%1700)-300;X.globalAlpha=.75;ell(cx,260+k*90,160,34,'#ffffff',0);ell(cx+80,245+k*90,110,30,'#ffffff',0)}X.globalAlpha=1;
 // far island
 pblur(2.5,()=>{hills(hz-40,'#8fa3b8',0,0,90,2);X.fillStyle='#7d93a8';X.beginPath();X.moveTo(-200,hz);X.quadraticCurveTo(200,hz-260,520,hz-120);X.quadraticCurveTo(700,hz-60,900,hz-150);X.quadraticCurveTo(1100,hz-230,1400,hz);X.fill();
  for(let k=0;k<14;k++){const hx=40+k*62+(k%3)*12,hy=hz-110-Math.sin(k*.7)*60-(k%2)*16;rr(hx,hy,34,28,3,k%4?'#f4efe4':'#f1c8a0',0);X.fillStyle='#c0583b';X.beginPath();X.moveTo(hx-4,hy);X.lineTo(hx+17,hy-14);X.lineTo(hx+38,hy);X.fill()}
  rr(520,hz-250,30,110,4,'#efe6d2',0);X.fillStyle='#c0583b';X.beginPath();X.moveTo(516,hz-250);X.lineTo(535,hz-290);X.lineTo(554,hz-250);X.fill()});
 // sea
 const wg=X.createLinearGradient(0,hz,0,1500);wg.addColorStop(0,'#6f9bc2');wg.addColorStop(1,'#2f5f8a');X.fillStyle=wg;X.fillRect(-600,hz,2300,400);
 X.globalAlpha=.35;for(let k=0;k<26;k++){const yy=hz+12+k*13,ph=t*(.6+k*.05)*60;X.strokeStyle='#ffffff';X.lineWidth=2+k*.12;X.beginPath();for(let xx=-300;xx<1400;xx+=60){const a=(xx+ph+k*40)%240;if(a<90){X.moveTo(xx,yy);X.lineTo(xx+28+k,yy)}}X.stroke()}X.globalAlpha=1;
 glow(820,hz+40,300,'255,230,200',.35);
 // ferry
 if(o.ferry)o.ferry(t);else if(o.ferryX!=null)ferry3(o.ferryX,1330,o.fs||.62,{t});
 // gulls in the sky
 for(let k=0;k<4;k++){const gx=((k*300+t*(40+k*8))%1500)-200,gy=420+k*70+Math.sin(t*2+k)*14;X.save();X.translate(gx,gy);const f=Math.sin(t*9+k)*.5;X.strokeStyle='#3a3f48';X.lineWidth=5;X.beginPath();X.moveTo(-26,-6*f);X.quadraticCurveTo(-12,-14,0,0);X.quadraticCurveTo(12,-14,26,-6*f);X.stroke();X.restore()}
 // quay
 const qy=1480;const qg=X.createLinearGradient(0,qy,0,2000);qg.addColorStop(0,'#b9b2a6');qg.addColorStop(1,'#8f877b');X.fillStyle=qg;X.fillRect(-600,qy,2300,700);
 rr(-600,qy-14,2300,30,4,'#d8d2c6',0);X.strokeStyle='rgba(60,50,40,.25)';X.lineWidth=3;
 for(let r=0;r<6;r++){const yy=qy+24+r*80;X.beginPath();X.moveTo(-600,yy);X.lineTo(1700,yy);X.stroke();for(let k=0;k<14;k++){const xx=(k*170+(r%2)*85)-300;X.beginPath();X.moveTo(xx,yy);X.lineTo(xx,yy+80);X.stroke()}}
 for(let k=0;k<5;k++){circ(-60+k*300,qy+30,26,'#2a2a2a',5);circ(-60+k*300,qy+30,10,'#555',0)}
 // puddle with sky reflection
 X.globalAlpha=.45;ell(640,1720,170,26,'#cfe0f0',0);X.globalAlpha=1;
 for(const[bx,by]of BOLL3){rr(bx-30,by-60,60,64,12,'#2b2f38',6);ell(bx,by-62,40,14,'#3a3f4a',6)}
 // kiosk (left)
 X.save();X.translate(10,qy);rr(-160,-400,300,400,10,'#2f6f8f',7);rr(-140,-320,160,150,8,'#cfe6f2',5);X.fillStyle='rgba(255,236,190,.6)';X.fillRect(-136,-316,152,142);
 rr(-170,-470,320,80,10,'#f4ead2',7);txt('TICKETS',-10,-430,40,'#1f3a5f',0,'900 ');
 circ(90,-250,44,'#fff',6);const ck=o.clock||[8,2];const ha=((ck[0]%12)+ck[1]/60)/12*Math.PI*2,ma=ck[1]/60*Math.PI*2;line([[90,-250],[90+Math.sin(ha)*22,-250-Math.cos(ha)*22]],6,'#151515');line([[90,-250],[90+Math.sin(ma)*34,-250-Math.cos(ma)*34]],4,'#151515');X.restore();
 // lamp post with wreath + string lights
 X.save();X.translate(1010,qy);line([[0,0],[0,-760]],16,'#2b2f38');line([[0,-760],[-90,-800]],12,'#2b2f38');ell(-100,-790,40,20,'#2b2f38',5);glow(-100,-770,120,'255,220,150',.45);
 X.strokeStyle='#2d6a4f';X.lineWidth=18;X.beginPath();X.arc(0,-560,46,0,7);X.stroke();circ(0,-514,10,'#e63946',0);X.restore();
 if(o.lights!==0){X.lineWidth=3;X.strokeStyle='#333';X.beginPath();X.moveTo(-200,780);X.quadraticCurveTo(400,900,1010,860);X.stroke();for(let k=0;k<16;k++){const u=k/15,lx=lerp(-200,1010,u),ly=lerp(780,860,u)+Math.sin(u*Math.PI)*60;const on=(Math.floor(t*3)+k)%3;circ(lx,ly+10,8,['#ffd166','#ef476f','#06d6a0'][k%3],0);if(on)glow(lx,ly+10,26,'255,220,140',.4)}}
 if(o.gull)o.gull(t)}
function film72(t,p=1){if(p<=0)return;X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=C(p);
 X.globalCompositeOperation='saturation';X.globalAlpha=C(p)*.45;X.fillStyle='#808080';X.fillRect(0,0,1080,1920);
 X.globalCompositeOperation='multiply';X.globalAlpha=C(p);X.fillStyle='#f6d9ae';X.fillRect(0,0,1080,1920);
 X.globalCompositeOperation='screen';X.globalAlpha=C(p)*.22;X.fillStyle='#4a3018';X.fillRect(0,0,1080,1920);X.globalCompositeOperation='source-over';
 const fi=Math.floor(t*18);X.globalAlpha=C(p)*(.03+rnd(fi)*.05);X.fillStyle=rnd(fi+3)>.5?'#fff3d6':'#1a0e04';X.fillRect(0,0,1080,1920);
 X.globalAlpha=C(p)*.35;for(let k=0;k<160;k++){const gx=rnd(fi*11+k)*1080,gy=rnd(fi*7+k*3)*1920;X.fillStyle=k%2?'#fff8e8':'#2a1a0a';X.fillRect(gx,gy,2+rnd(k)*2,2+rnd(k+1)*2)}
 for(let k=0;k<2;k++){if(rnd(fi+k*9)>.6){X.fillStyle='#2a1a0a';X.beginPath();X.arc(rnd(fi*3+k)*1080,rnd(fi*5+k)*1920,3+rnd(k+fi)*6,0,7);X.fill()}}
 X.globalAlpha=C(p);const vg=X.createRadialGradient(540,960,520,540,960,1250);vg.addColorStop(0,'rgba(40,20,5,0)');vg.addColorStop(1,'rgba(40,20,5,.7)');X.fillStyle=vg;X.fillRect(0,0,1080,1920);
 // rounded film-gate corners
 X.fillStyle='#0c0804';X.beginPath();X.rect(0,0,1080,1920);X.roundRect(26,26,1028,1868,90);X.fill('evenodd');
 X.restore()}
function race72(t,w,h,o={}){X.save();X.fillStyle='#4f7a3c';X.fillRect(-w/2,-h/2,w,h);
 X.fillStyle='#6b5a8a';X.fillRect(-w/2,-h/2,w,h*.32);for(let k=0;k<60;k++){X.fillStyle=['#f2e6d0','#e76f51','#2a9d8f','#e9c46a'][k%4];X.fillRect(-w/2+(k*37%w),-h/2+8+(k*13%(h*.26)),5,5)}
 X.fillStyle='#c4572f';X.fillRect(-w/2,-h*.16,w,h*.5);X.strokeStyle='#fff';X.lineWidth=2;for(let k=0;k<6;k++){const yy=-h*.16+k*h*.1;X.beginPath();X.moveTo(-w/2,yy);X.lineTo(w/2,yy);X.stroke()}
 const run=o.run==null?1:o.run;for(let k=0;k<5;k++){const px=-w/2+30+((t*90*run+k*14)%(w+60))-30,py=-h*.12+k*h*.1;const lg=Math.sin(t*22+k)*8;X.strokeStyle='#151515';X.lineWidth=3;X.beginPath();X.moveTo(px,py-10);X.lineTo(px+lg,py+8);X.moveTo(px,py-10);X.lineTo(px-lg,py+8);X.stroke();X.fillStyle=['#fff','#ffd166','#e63946','#118ab2','#fff'][k];X.fillRect(px-5,py-26,10,16);X.beginPath();X.arc(px,py-32,6,0,7);X.fillStyle='#f0d2b0';X.fill()}
 if(o.live!==0&&Math.floor(t*2)%2){rr(w/2-92,-h/2+12,80,30,6,'#e53935',0);txt('LIVE',w/2-52,-h/2+28,20,'#fff',0,'900 ')}
 X.globalAlpha=.12;for(let y=-h/2;y<h/2;y+=6){X.fillStyle='#000';X.fillRect(-w/2,y,w,2)}X.restore()}
function tvRoom72(t,o={}){const hz=1420;X.fillStyle='#d9822b';X.fillRect(-600,-600,2300,hz+600);
 for(let r=0;r<16;r++)for(let c=0;c<12;c++){const cx=-200+c*130+(r%2)*65,cy=-200+r*120;circ(cx,cy,46,'#b5651d',0);circ(cx,cy,28,'#f0b04a',0);circ(cx,cy,12,'#8a4a16',0)}
 rr(-600,hz-420,2300,420,0,'#6b4226',0);for(let k=0;k<26;k++)line([[-600+k*90,hz-420],[-600+k*90,hz]],4,'rgba(30,15,5,.35)');rr(-600,hz-430,2300,22,0,'#4a2c18',0);
 // window with orange curtains
 rr(560,380,360,400,10,'#cfe3f2',8);X.fillStyle='#9cc3e0';X.fillRect(566,580,348,194);for(let k=0;k<5;k++)rr(586+k*68,600-k*6,40,80,4,'#f4efe4',0);line([[740,380],[740,780]],8,'#5a3a20');line([[560,580],[920,580]],8,'#5a3a20');
 const sw=Math.sin(t*1.3)*8;X.fillStyle='#e85d2a';X.beginPath();X.moveTo(520,360);X.quadraticCurveTo(560+sw,600,540,820);X.lineTo(620,820);X.quadraticCurveTo(600+sw,600,600,360);X.fill();X.beginPath();X.moveTo(880,360);X.quadraticCurveTo(900-sw,600,880,820);X.lineTo(960,820);X.quadraticCurveTo(940-sw,600,960,360);X.fill();
 // lamp
 line([[980,1420],[980,900]],10,'#3a2a1a');X.fillStyle='#f4a261';X.beginPath();X.moveTo(900,900);X.quadraticCurveTo(980,780,1060,900);X.closePath();X.fill();glow(980,900,180,'255,200,120',.5);
 // floor + rug
 const fg=X.createLinearGradient(0,hz,0,2000);fg.addColorStop(0,'#7a5530');fg.addColorStop(1,'#4e331b');X.fillStyle=fg;X.fillRect(-600,hz,2300,700);
 ell(560,1760,520,90,'#a8452a',0);ell(560,1760,440,70,'#d9822b',0);ell(560,1760,340,52,'#a8452a',0);
 // plaid sofa behind
 X.save();X.translate(640,hz+40);rr(-380,-330,760,240,40,'#7d8a3a',7);rr(-430,-150,860,170,40,'#6c7830',7);for(let k=-3;k<=3;k++){line([[k*110,-320],[k*110,0]],6,'rgba(220,180,80,.35)')}for(let k=0;k<4;k++)line([[-420,-130+k*40],[420,-130+k*40]],6,'rgba(220,180,80,.3)');rr(-460,-230,90,250,30,'#5d6828',7);rr(370,-230,90,250,30,'#5d6828',7);X.restore();
 if(o.fn!==undefined)retroTV3(o.tvX||250,o.tvY||1800,o.tvS||.8,{t,fn:o.fn})}
function track72(t,o={}){const hz=1000;
 X.fillStyle='#8ab4d8';X.fillRect(-600,-600,2300,900);
 // stands
 const sg=X.createLinearGradient(0,300,0,hz);sg.addColorStop(0,'#5b4a6a');sg.addColorStop(1,'#7a6a7e');X.fillStyle=sg;X.fillRect(-600,300,2300,hz-300);
 for(let r=0;r<14;r++){const yy=330+r*48;line([[-600,yy+30],[1700,yy+30]],3,'rgba(0,0,0,.25)');for(let k=0;k<70;k++){const xx=-500+k*32+(r%2)*16;const c=['#f2e6d0','#e76f51','#2a9d8f','#e9c46a','#f4a261','#ffffff'][(k*7+r*3)%6];const bob=Math.sin(t*6+k+r)*(o.cheer?4:1.2);circ(xx,yy+12-bob,9,c,0)}}
 for(let k=0;k<6;k++){const fx=-100+k*240;line([[fx,330],[fx,250]],4,'#ddd');X.fillStyle=['#e63946','#2a9d8f','#ffd166','#118ab2','#f4a261','#8338ec'][k];X.beginPath();X.moveTo(fx,250);X.quadraticCurveTo(fx+30,256+Math.sin(t*6+k)*6,fx+60,262);X.lineTo(fx,290);X.closePath();X.fill()}
 // scoreboard
 rr(250,330,580,250,14,'#1b1b1b',7);rr(266,346,548,218,8,'#0d2a1a',0);
 txt('100 m · QUARTER-FINAL',540,392,32,'#ffd166',0,'900 ');txt('HEAT 1',540,448,44,'#ffffff',0,'900 ');const dn=o.done==null?1:o.done;
 if(dn>0){X.globalAlpha=C(dn*2);txt('FINISHED',540,515,50,Math.floor(t*3)%2?'#ff5a4e':'#ffb3a8',0,'900 ');X.globalAlpha=1}
 // wall
 rr(-600,hz-30,2300,40,0,'#2f4f3a',0);for(let k=0;k<12;k++)rr(-400+k*180,hz-26,120,30,4,'#f2e6d0',0);
 // track in perspective
 X.fillStyle='#c4572f';X.beginPath();X.moveTo(-600,hz+10);X.lineTo(1700,hz+10);X.lineTo(1700,2100);X.lineTo(-600,2100);X.fill();
 X.strokeStyle='#fff';X.lineWidth=5;for(let k=-6;k<=6;k++){X.beginPath();X.moveTo(540+k*90,hz+10);X.lineTo(540+k*420,2100);X.stroke()}
 X.lineWidth=14;X.beginPath();X.moveTo(-600,1500);X.lineTo(1700,1500);X.stroke();
 for(let k=-4;k<=4;k++){const bx=540+k*235;rr(bx-30,1440,60,40,6,'#f2e6d0',4);txt(String(k+5),bx,1460,26,'#151515',0,'900 ')}
 // empty starting blocks / a lane rake
 const ck=o.clock;if(ck!=null){X.save();X.translate(880,820);rr(-110,-60,220,120,14,'#1b1b1b',6);txt(ck,0,4,58,'#ff5a4e',0,'900 ');X.restore()}
}

// craft ladder 2026-12-09 22:00 (concert-ticket queue, pipeline/examples/tickets_kinetic/):
// miniPerson3(x,feetY,s,i,t) tiny crowd person (body colour/skin/hair from index i, bob, some hold glowing phones)
// queueCrowd3(t,{rows:[[x0,x1,feetY,s,n],...],skip:[[x,y,r]]}) a snaking real-life queue, far rows first (online queue drawn as a real queue)
// arenaFront3(x,baseY,s,{t,sold:0..1,open:0..1,name}) concert hall facade: glowing glass, marquee with chasing bulbs, SOLD OUT banner drops in, lit doors
// ticketPair3(x,y,s,{rot,t}) two fanned concert tickets (perforated stub, ADMIT ONE)
// ticketLaptop3(x,y,s,{state:'wait'|'in'|'got'|'sold',clock,t}) laptop showing the ticket sale page
function miniPerson3(x,y,s,i,t){const cols=['#e2453a','#3d7be0','#ffd23f','#2fa36b','#9a3ac8','#ff8a3d','#1f2f4f','#ff5a9a','#7a5432','#e8e8ef'],sk=['#f2c9a0','#8d5a3b','#ffffff','#c08457','#f6d7bd','#5c3a24'],hc=['#151515','#2a1a14','#d8662a','#e2b04a','#6b3d2a','#9aa0aa'];
 const b=Math.abs(Math.sin(t*2.6+i*1.7))*6*s,c=cols[i%cols.length],k=sk[(i*7)%sk.length];X.save();X.translate(x,y-b);X.scale(s,s);
 X.globalAlpha=.22;ell(0,b/s+4,40,10,'#000',0);X.globalAlpha=1;
 line([[-12,-60],[-14,0]],9,'#151515');line([[12,-60],[14,0]],9,'#151515');
 rr(-30,-150,60,100,26,c,5);circ(0,-182,32,k,5);
 const h=i%4;if(h==0)path(()=>{X.arc(0,-190,33,Math.PI*1.05,Math.PI*1.95)},hc[i%6],5);else if(h==1){rr(-30,-222,60,22,10,cols[(i+3)%10],4)}else if(h==2){circ(0,-222,12,cols[(i+5)%10],4)}
 circ(-10,-186,4,'#151515',0);circ(10,-186,4,'#151515',0);
 if(i%3==0){rr(16,-130,20,32,5,'#151515',0);X.save();X.globalAlpha=.55+.3*Math.sin(t*5+i);rr(19,-127,14,24,3,'#9fe7ff',0);X.restore()}
 X.restore()}
function queueCrowd3(t,o={}){const rows=o.rows||[[880,300,1470,.32,16],[300,860,1530,.38,14],[860,300,1600,.45,12],[300,840,1690,.55,9]];let i=0;
 for(const [x0,x1,y,s,n] of rows){for(let k=0;k<n;k++){const u=n>1?k/(n-1):0,x=lerp(x0,x1,u)+Math.sin(k*2.1+y)*8;let skip=0;for(const q of (o.skip||[]))if(Math.hypot(x-q[0],y-q[1])<q[2])skip=1;if(!skip)miniPerson3(x,y+rnd(i)*10,s,i+(o.seed||0),t);i++}
  // rope barrier posts between rows
  X.save();X.globalAlpha=.9;line([[Math.min(x0,x1)-30,y+18],[Math.max(x0,x1)+30,y+18]],4,'#c8323c');for(const px of [Math.min(x0,x1)-30,Math.max(x0,x1)+30]){rr(px-5,y-70*s*2,10,70*s*2+20,4,'#c9b25a',2);circ(px,y-70*s*2,8*s*2,'#e8cf6a',2)}X.restore()}}
function arenaFront3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 // body
 path(()=>{X.moveTo(-330,0);X.lineTo(-330,-520);X.quadraticCurveTo(0,-640,330,-520);X.lineTo(330,0);X.closePath()},'#2c2f5a',7);
 for(let r=0;r<3;r++)for(let c=0;c<6;c++){const wx=-280+c*95,wy=-480+r*95;X.save();X.globalAlpha=.65+.3*Math.sin(t*2+r+c*1.3);rr(wx,wy,70,62,8,['#ffcf6a','#ff9ad0','#9fe7ff'][(r+c)%3],3);X.restore()}
 glow(0,-330,380,'255,140,220',.25);
 // marquee
 rr(-250,-210,500,120,18,'#151a3a',7);txt(o.name||'CITY ARENA',0,-176,46,'#ffe14d',0,'900 ');txt('TONIGHT · 20:00',0,-124,30,'#ffffff',0,'800 ');
 for(let k=0;k<22;k++){const bx=-240+k*480/21;const on=((k+Math.floor(t*8))%3)==0;circ(bx,-216,7,on?'#fff6b0':'#a08a3a',0);circ(bx,-84,7,on?'#fff6b0':'#a08a3a',0)}
 // doors
 const op=o.open||0;rr(-120,-80,240,80,6,'#ffe7a8',6);glow(0,-40,200,'255,220,140',.4+.2*op);rr(-120,-80,120*(1-op*.7),80,4,'#3a3f70',5);rr(120-120*(1-op*.7),-80,120*(1-op*.7),80,4,'#3a3f70',5);
 // SOLD OUT banner
 const so=o.sold||0;if(so>0){X.save();X.translate(0,-176);X.rotate(-.12);X.scale(lerp(2.2,1,eo(C(so))),lerp(2.2,1,eo(C(so))));X.globalAlpha=C(so*3);rr(-200,-46,400,92,14,'#e53935',7);txt('SOLD OUT',0,0,62,'#fff',0,'900 ');X.restore()}
 X.restore()}
function ticketPair3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 for(const [dx,r,c] of [[-26,-.22,'#ffd23f'],[26,.16,'#ff5a9a']]){X.save();X.translate(dx,0);X.rotate(r);rr(-60,-110,120,220,14,c,6);X.setLineDash([8,8]);line([[-54,40],[54,40]],4,'#151515');X.setLineDash([]);txt('🎟️',0,-50,52,'#fff',0,'800 ');txt('ADMIT',0,4,22,'#151515',0,'900 ');txt('ONE',0,26,22,'#151515',0,'900 ');txt('#'+(c=='#ffd23f'?'A12':'A13'),0,74,22,'#151515',0,'800 ');X.restore()}
 X.restore()}
function ticketLaptop3(x,y,s=1,o={}){const st=o.state||'wait',t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);gshadow(0,24,300,.3);
 path(()=>{X.moveTo(-300,0);X.lineTo(300,0);X.lineTo(340,30);X.lineTo(-340,30);X.closePath()},'#aab3bd',7);rr(-280,-380,560,372,22,'#2e3440',8);rr(-256,-356,512,324,10,'#fbfbfd',0);rr(-256,-356,512,48,10,'#1f2f6f',0);txt('🎟️ TICKETS · ON SALE 10:00',0,-332,24,'#fff',0,'800 ');
 if(st=='wait'){txt(o.clock||'09:55',0,-230,84,'#1f2f6f',0,'900 ');txt('Waiting room · opens at 10:00',0,-160,24,'#555',0,'700 ');const k=(t*.6)%1;rr(-180,-110,360,22,11,'#dfe3ee',0);rr(-180,-110,360*k,22,11,'#7b2ff7',0)}
 else if(st=='in'){circ(-150,-200,40,'#25d366',0);txt('✓',-150,-198,50,'#fff',0,'900 ');txt('IN THE QUEUE',40,-200,44,'#1a8a4a',0,'900 ');rr(-150,-120,300,62,31,'#7b2ff7',0);txt('10:00:00',0,-89,30,'#fff',0,'900 ')}
 else if(st=='got'){txt('2 TICKETS ✓',0,-220,62,'#1a8a4a',0,'900 ');txt('See you there 🎉',0,-140,32,'#333',0,'800 ')}
 else {txt('SOLD OUT',0,-200,76,'#e53935',0,'900 ');txt('You are #48,312',0,-125,30,'#555',0,'800 ')}
 X.restore()}

// ---- craft ladder 2026-12-10 08:00 REMINDER OF THE DAY (pipeline/examples/trampoline_kinetic/): trampoline + wind kit ----
// trampoline3(x,y,s,{t,roll,net,tied:0..1,dip,col,pegs}) round garden trampoline with a safety net, (x,y) = ground point under its middle.
//  roll = rotation in radians around its centre (tumbling in the wind: no shadow, use with a hop), tied 0..1 = orange anchor straps grow from the frame to ground pegs,
//  dip 0..1 = the mat sags (someone landing), col = pad colour, net 0 = no enclosure. Frame ellipse is ~600 x 140 at scale 1, frame top ~170 above the ground, net ~330 higher.
function trampoline3(x,y,s=1,o={}){const t=o.t||0,H=170,R=300,RY=70,PH=330,col=o.col||'#2f7ae0',net=o.net??1,dip=o.dip||0,tied=C(o.tied||0);X.save();X.translate(x,y);X.scale(s,s);
 if(o.roll==null){X.save();X.globalAlpha=.22;ell(0,6,R+40,34,'#000',0);X.restore()}
 X.translate(0,-H);X.rotate(o.roll||0);X.lineCap='round';X.lineJoin='round';
 const leg=(lx,w,back)=>{X.save();X.strokeStyle=back?'#6a7480':'#9aa4b0';X.lineWidth=back?11:14;X.beginPath();X.moveTo(lx,back?-RY*.55:RY*.55);X.lineTo(lx,H);X.lineTo(lx+w,H);X.lineTo(lx+w,back?-RY*.55:RY*.55);X.stroke();X.strokeStyle='#151515';X.lineWidth=3;X.stroke();X.restore()};
 leg(-210,90,1);leg(120,90,1);
 const poles=[-1,-.62,-.2,.2,.62,1];const px=a=>a*R*.98,py=a=>Math.sqrt(Math.max(0,1-a*a))*RY;
 if(net){// back net half
  X.save();X.globalAlpha=.85;poles.forEach(a=>{line([[px(a),-py(a)],[px(a),-py(a)-PH]],8,'#3a3f4a')});X.restore();
  X.save();X.globalAlpha=.28;X.strokeStyle='#151515';X.lineWidth=2;for(let k=1;k<8;k++){X.beginPath();X.ellipse(0,-PH*k/8,R*.98,RY,0,Math.PI,2*Math.PI);X.stroke()}for(let k=0;k<=24;k++){const a=-1+k/12;X.beginPath();X.moveTo(px(a),-py(a));X.lineTo(px(a),-py(a)-PH);X.stroke()}X.restore();
  X.save();X.strokeStyle='#3a3f4a';X.lineWidth=7;X.beginPath();X.ellipse(0,-PH,R*.98,RY,0,Math.PI,2*Math.PI);X.stroke();X.restore()}
 // pad ring + springs + mat
 X.save();X.fillStyle=col;X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.ellipse(0,0,R,RY,0,0,7);X.fill();X.stroke();
 X.fillStyle='#c7ccd4';X.beginPath();X.ellipse(0,dip*14,R-34,RY-12,0,0,7);X.fill();
 X.fillStyle='#1d1f26';X.beginPath();X.ellipse(0,dip*22,R-52,RY-20+dip*8,0,0,7);X.fill();
 X.strokeStyle='#8a929e';X.lineWidth=3;for(let k=0;k<36;k++){const a=k/36*Math.PI*2;X.beginPath();X.moveTo(Math.cos(a)*(R-34),Math.sin(a)*(RY-12)+dip*10);X.lineTo(Math.cos(a)*(R-52),Math.sin(a)*(RY-20)+dip*20);X.stroke()}
 X.globalAlpha=.25;X.fillStyle='#fff';X.beginPath();X.ellipse(-60,-RY*.55,R*.55,10,0,0,7);X.fill();X.restore();
 leg(-250,100,0);leg(150,100,0);
 if(net){// front net half (see-through) + front poles + padded tops
  X.save();X.globalAlpha=.22;X.strokeStyle='#151515';X.lineWidth=2;for(let k=1;k<8;k++){X.beginPath();X.ellipse(0,-PH*k/8,R*.98,RY,0,0,Math.PI);X.stroke()}for(let k=0;k<=24;k++){const a=-1+k/12;X.beginPath();X.moveTo(px(a),py(a));X.lineTo(px(a),py(a)-PH);X.stroke()}X.restore();
  [-.85,-.3,.3,.85].forEach(a=>{line([[px(a),py(a)],[px(a),py(a)-PH]],11,'#3a3f4a');rr(px(a)-10,py(a)-PH-10,20,60,8,col,3)});
  X.save();X.strokeStyle='#3a3f4a';X.lineWidth=8;X.beginPath();X.ellipse(0,-PH,R*.98,RY,0,0,Math.PI);X.stroke();X.restore()}
 // anchor straps to ground pegs
 if(tied>0&&o.roll==null){[[-250,RY*.55,-340],[250,RY*.55,340],[-170,-RY*.6,-250],[170,-RY*.6,250]].forEach(([sx,sy,gx],i)=>{const gy=H+(i<2?30:-6),u=C(tied*1.25-i*.08);if(u<=0)return;const ex=lerp(sx,gx,u),ey=lerp(sy,gy,u);line([[sx,sy],[ex,ey]],9,'#ff8a1f');line([[sx,sy],[ex,ey]],2,'#151515');if(u>=1){rr(gx-14,gy-8,28,16,5,'#9aa0aa',3);circ(gx,gy-10,6,'#151515',0)}})}
 X.restore()}
// windFX3(t,k,{dir,leaves,y0,y1}) screen-space wind: fast white streaks + spinning autumn leaves blowing across the frame. k 0..1 = strength. Draw last (after characters).
function windFX3(t,k=1,o={}){if(k<=0)return;const dir=o.dir||1,y0=o.y0??280,y1=o.y1??1700;X.save();X.setTransform(1,0,0,1,0,0);X.lineCap='round';
 for(let i=0;i<22;i++){const sp=700+rnd(i+3)*700,L=120+rnd(i+5)*220,xx=((rnd(i)*1600+t*sp)%1900)-400,yy=y0+rnd(i+1)*(y1-y0)+Math.sin(t*3+i)*20;const x0=dir>0?xx:1080-xx;
  X.globalAlpha=(.18+.22*rnd(i+7))*k;X.strokeStyle='#ffffff';X.lineWidth=3+rnd(i+2)*4;X.beginPath();X.moveTo(x0,yy);X.quadraticCurveTo(x0+dir*L*.5,yy-14,x0+dir*L,yy+4);X.stroke()}
 const nl=o.leaves??16;for(let i=0;i<nl;i++){const sp=420+rnd(i+11)*520,xx=((rnd(i+20)*1600+t*sp)%1800)-300,yy=y0+rnd(i+21)*(y1-y0)+Math.sin(t*4+i*2)*60;const x0=dir>0?xx:1080-xx;
  X.save();X.globalAlpha=.95*k;X.translate(x0,yy);X.rotate(t*(5+rnd(i)*6)*dir+i);X.scale(1,.55+.45*Math.sin(t*7+i));X.fillStyle=['#e8873a','#c9542e','#e6b23a','#9a5a2e'][i%4];X.strokeStyle='#151515';X.lineWidth=2;
  X.beginPath();X.moveTo(-18,0);X.quadraticCurveTo(0,-14,18,0);X.quadraticCurveTo(0,14,-18,0);X.fill();X.stroke();X.beginPath();X.moveTo(-18,0);X.lineTo(18,0);X.stroke();X.restore()}
 X.restore()}

// ---------- craft ladder 2026-12-10 10:00 (salmon_doc): car-boot fish kit ----------
// stink3(x,y,s,t,k) 3 wavy green smell lines rising from a point (k 0..1 strength, drawn in world space); fishWrap3(x,y,s,{rot,t,open})
// market fish wrapped in white paper (tail + head poking out, blue twine), use in holdR/holdL; shopBag3(x,y,s,{col,leek}) paper shopping bag with a leek + baguette.
function stink3(x,y,s=1,t=0,k=1){if(k<=0)return;X.save();X.translate(x,y);X.scale(s,s);X.lineCap='round';
 for(let i=0;i<3;i++){const ph=((t*.7+i/3)%1);X.globalAlpha=k*(1-ph)*.95;X.strokeStyle=i%2?'#7fd04a':'#a8e05a';X.lineWidth=14;X.beginPath();
  for(let j=0;j<=12;j++){const u=j/12,xx=(i-1)*70+Math.sin(u*9+t*4+i)*26,yy=-u*260-ph*160;j==0?X.moveTo(xx,yy):X.lineTo(xx,yy)}X.stroke()}
 X.globalAlpha=k*.35;circ(0,-120,90,'#b8e86a',0);X.restore()}
function fishWrap3(x,y,s=1,o={}){const t=o.t||0;X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);
 path(()=>{X.moveTo(-150,0);X.lineTo(-200,-40);X.lineTo(-195,40);X.closePath()},'#9fb2bf',6);
 path(()=>{X.moveTo(130,-30);X.quadraticCurveTo(195,-20,200,0);X.quadraticCurveTo(195,20,130,30);X.closePath()},'#aebfcb',6);circ(165,-6,6,'#151515',0);
 rr(-160,-48,300,96,30,'#fbf7ee',7);X.strokeStyle='rgba(0,0,0,.12)';X.lineWidth=3;for(let k=0;k<4;k++){X.beginPath();X.moveTo(-130+k*70,-44);X.lineTo(-110+k*70,44);X.stroke()}
 X.strokeStyle='#3a6ac8';X.lineWidth=6;for(const bx of[-70,50]){X.beginPath();X.moveTo(bx,-48);X.lineTo(bx+6,48);X.stroke()}X.restore()}
function shopBag3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);
 if(o.leek!==0){X.save();X.rotate(-.2);rr(-40,-260,34,190,14,'#e9f2d8',5);path(()=>{X.moveTo(-40,-250);X.quadraticCurveTo(-70,-330,-30,-360);X.quadraticCurveTo(-20,-300,-6,-250);X.closePath()},'#4f9a3a',5);X.restore();rr(20,-230,40,170,18,'#d79a52',5)}
 path(()=>{X.moveTo(-90,-110);X.lineTo(90,-110);X.lineTo(100,0);X.lineTo(-100,0);X.closePath()},o.col||'#c9a06a',7);X.strokeStyle='#151515';X.lineWidth=5;X.beginPath();X.arc(0,-110,40,Math.PI,0);X.stroke();X.restore()}
// doughBlob3(x,y,s,{t,grow:0..1,eat:0..1,face,ooze}) rising pizza dough that overflows its bowl: (x,y) = bowl base on the counter. grow 0 = neat ball in the bowl,
//   1 = a huge wobbling blob spilling over the counter edge with drips + bubbles popping; face = two dark air-bubble 'eyes' (no mouth); draw props it 'eats' BEFORE it (it covers them)
function doughBlob3(x,y,s=1,o={}){const t=o.t||0,g=C(o.grow==null?1:o.grow);X.save();X.translate(x,y);X.scale(s,s);
 const W=lerp(120,430,g),H=lerp(90,420,g),wob=Math.sin(t*2.2)*10*g,wob2=Math.cos(t*1.7)*8*g;
 X.globalAlpha=.22;ell(0,8,W*1.05,24,'#000',0);X.globalAlpha=1;
 // drips over the counter front
 if(g>.45){for(let k=0;k<4;k++){const dx=-W*.7+k*W*.45,dl=(40+k*30+Math.sin(t*1.3+k)*14)*C((g-.45)/.5);path(()=>{X.moveTo(dx-26,0);X.quadraticCurveTo(dx-24,dl,dx,dl+18);X.quadraticCurveTo(dx+24,dl,dx+26,0);X.closePath()},'#f3dfb8',5)}}
 // the blob
 const gr=X.createRadialGradient(-W*.25,-H*.7,10,0,-H*.4,W*1.1);gr.addColorStop(0,'#fff6e2');gr.addColorStop(.6,'#f3dfb8');gr.addColorStop(1,'#d9b98a');
 X.fillStyle=gr;X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.moveTo(-W,0);
 X.bezierCurveTo(-W-20+wob,-H*.45,-W*.7+wob2,-H*1.02,-W*.1,-H-wob*.6);X.bezierCurveTo(W*.35,-H*1.08+wob2,W+18-wob,-H*.6,W,0);X.closePath();X.fill();X.stroke();
 // bowl rim peeking out at the bottom
 rr(-150,-46,300,52,24,'#5aa0d8',6);X.save();X.globalAlpha=.35;rr(-130,-40,120,12,6,'#fff',0);X.restore();
 // flour dust + bubbles popping
 for(let k=0;k<7;k++){const ph=(t*.7+k*.37)%1,bx=-W*.6+rnd(k+3)*W*1.2,by=-H*(.25+rnd(k+9)*.6);X.save();X.globalAlpha=(1-ph)*.8;circ(bx,by,6+ph*16*g,'rgba(0,0,0,0)',3);X.strokeStyle='#c9a774';X.lineWidth=3;X.beginPath();X.arc(bx,by,5+ph*14*g,0,7);X.stroke();X.restore()}
 X.save();X.globalAlpha=.5;for(let k=0;k<12;k++)circ(-W*.5+rnd(k+21)*W,-H*(.55+rnd(k+5)*.35),3,'#ffffff',0);X.restore();
 if(o.face){const ey=-H*.62,bl=Math.sin(t*1.1)>.96?.15:1;ell(-W*.22,ey,24,26*bl,'#7a5a32',0);ell(W*.18,ey-8,20,22*bl,'#7a5a32',0);if(bl>.5){circ(-W*.22+6,ey-6,7,'#fff',0);circ(W*.18+6,ey-14,6,'#fff',0)}}
 X.restore()}
// ---- time-lapse car-park kit (2026-12-11 18:00 FUN FACT 2, example pipeline/examples/parked20_look3/) ----
// oldCar3(x,groundY,s,{t,col,dust:0..1,web:0..1,tree:0..1,flat:0..1,leaves:0..1,flip}) boxy 1990s hatchback that ages: dust film + finger-drawn
//   'WASH ME', cobwebs in the corners, flat tyres, a weed tree sprouting from the roof, dead leaves on the bonnet. Body x -420..420, y -390..0 (local).
function oldCar3(x,gy,s=1,o={}){const t=o.t||0,d=C(o.dust||0),col=hexmix(o.col||'#2f6fd6','#8a8378',d*.75),fl=C(o.flat||0);
 X.save();X.translate(x,gy);X.scale(s*(o.flip?-1:1),s);
 X.save();X.globalAlpha=.25;ell(0,6,460,26,'#000',0);X.restore();
 // wheels (flat = squashed)
 for(const wx of[-260,260]){ell(wx,-58+fl*16,74,74-fl*22,'#1b1b1f',7);ell(wx,-58+fl*16,34,34-fl*10,hexmix('#c9ced6','#7a7468',d),5)}
 // body: boxy hatch
 path(()=>{X.moveTo(-420,-80);X.lineTo(-420,-200);X.lineTo(-330,-220);X.lineTo(-250,-370);X.lineTo(200,-385);X.lineTo(330,-220);X.lineTo(420,-205);X.lineTo(420,-80);X.closePath()},col,8);
 rr(-430,-110,860,40,12,hexmix('#3a3a3a','#6a655c',d),0);
 path(()=>{X.moveTo(-300,-225);X.lineTo(-235,-345);X.lineTo(-30,-352);X.lineTo(-30,-225);X.closePath()},hexmix('#bfe1f2','#9a958a',d),6);
 path(()=>{X.moveTo(0,-225);X.lineTo(0,-353);X.lineTo(185,-360);X.lineTo(295,-225);X.closePath()},hexmix('#bfe1f2','#9a958a',d),6);
 rr(395,-190,30,40,8,'#ffd23f',4);rr(-428,-190,24,40,8,'#e2533d',4);
 // number plate
 rr(-90,-170,180,46,6,'#f4f4f4',4);txt(o.plate||'F-97 1',0,-147,26,'#151515',0,'800 ');
 // dust film + writing
 if(d>0){X.save();X.globalAlpha=d*.55;for(let k=0;k<90;k++){circ(-400+rnd(k)*800,-360+rnd(k+3)*280,6+rnd(k+1)*16,'#b9b2a4',0)}X.restore();
  if(d>.55){X.save();X.globalAlpha=C((d-.55)/.2)*.9;txt('WASH ME',-140,-285,34,'#e8e2d4',0,"400 ",'center');X.restore()}}
 // leaves on the bonnet
 const lv=C(o.leaves||0);for(let k=0;k<Math.floor(lv*14);k++){X.save();X.translate(240+rnd(k)*160,-215-rnd(k+9)*20);X.rotate(rnd(k+4)*6);ell(0,0,16,8,k%2?'#c8742a':'#9a5a22',3);X.restore()}
 // weed tree from the roof
 const tr=C(o.tree||0);if(tr>0){const h=220*tr,sw=Math.sin(t*1.6)*6*tr;line([[-20,-380],[-20+sw,-380-h]],10*tr+3,'#6a4a2a');
  for(let k=0;k<6;k++){const q=C(tr*1.4-k*.12);if(q<=0)continue;const a=k%2?1:-1;X.save();X.translate(-20+sw*(.4+k*.1),-400-h*(.25+k*.13));X.rotate(a*(.6+Math.sin(t*2+k)*.08));ell(a*34*q,0,40*q,18*q,k%3?'#5fb04a':'#3f8a3a',4);X.restore()}
  circ(-20+sw,-380-h,26*tr,'#4c9a3e',4)}
 X.restore();
 // cobwebs (world space, corners of the car)
 const w=C(o.web||0);if(w>0){X.save();X.globalAlpha=.75*w;X.strokeStyle='#f2f2f2';X.lineWidth=2;
  for(const [cx,cy,a0] of[[x-420*s,gy-200*s,-1.57],[x+420*s,gy-205*s,-1.57]]){for(let k=0;k<6;k++){const a=a0+(k-2.5)*.28;X.beginPath();X.moveTo(cx,cy);X.lineTo(cx+Math.cos(a)*130*s*w,cy+Math.sin(a)*130*s*w);X.stroke()}
   for(let r=1;r<=3;r++){X.beginPath();X.arc(cx,cy,r*38*s*w,a0-.75,a0+.75);X.stroke()}}X.restore()}}
// yearFlip3(year,x,y,s,{flip:0..1,col,sub}) split-flap year counter in SCREEN space; flip = progress of the current flip (top flap falling)
function yearFlip3(year,x,y,s=1,o={}){const str=String(year);X.save();X.setTransform(1,0,0,1,0,0);X.translate(x,y);X.scale(s,s);
 const n=str.length,W=118,G=14,tot=n*W+(n-1)*G;rr(-tot/2-26,-96,tot+52,192,30,'rgba(16,18,24,.9)',6);
 for(let i=0;i<n;i++){const cx=-tot/2+i*(W+G)+W/2;rr(cx-W/2,-78,W,156,14,'#23262e',4);txt(str[i],cx,4,128,o.col||'#ffd23f',0,'900 ');
  line([[cx-W/2,0],[cx+W/2,0]],4,'#0c0d10');
  if(o.flip>0&&o.flip<1&&i==n-1){X.save();const k=Math.cos(o.flip*Math.PI);X.translate(cx,0);X.scale(1,k);rr(-W/2,-78,W,78,14,'#2c3039',3);X.restore()}}
 if(o.sub)txt(o.sub,0,140,40,'#fff',10,'900 ');X.restore()}
// wreckBall3(px,py,len,ang,s) crane chain from a pivot + demolition ball (world space)
function wreckBall3(px,py,len,ang,s=1){const bx=px+Math.sin(ang)*len,by=py+Math.cos(ang)*len;
 for(let k=0;k<14;k++){const q=k/14;ell(lerp(px,bx,q),lerp(py,by,q),7*s,11*s,'#3a3d44',3,ang*-1)}circ(bx,by,62*s,'#2a2c31',6);circ(bx-18*s,by-20*s,14*s,'rgba(255,255,255,.18)',0)}

// craft ladder 2026-12-12 08:00 (socks-on-hands kit): sm o.gloves (colour|1) = knit mittens with ribbed cuff + thumb + snowflake dot; o.sockHands (colour|1) = striped socks pulled over the hands, empty toe flopping and swinging (the 'no gloves' sight gag).
// handWear3(wx,wy,ang,s,kind,col,t,side) is called from sm()'s arm (ang = forearm direction).
function handWear3(wx,wy,ang,s,kind,col,t,side){const OUT='#151515';X.save();X.translate(wx,wy);X.rotate(ang-Math.PI/2);X.scale(s*1.3,s*1.3);X.lineJoin='round';
 if(kind==='mitt'){const c=col===1?'#d23c3c':col;rr(-30,-58,60,30,10,'#f4f1ea',6);X.strokeStyle='rgba(0,0,0,.18)';X.lineWidth=3;for(let k=-20;k<=20;k+=10){X.beginPath();X.moveTo(k,-56);X.lineTo(k,-30);X.stroke()}
  path(()=>{X.moveTo(-30,-32);X.lineTo(-32,8);X.quadraticCurveTo(-30,44,0,46);X.quadraticCurveTo(30,44,32,8);X.lineTo(30,-32);X.closePath()},c,6);
  X.save();X.translate(side*30,-6);X.rotate(side*.5);path(()=>X.ellipse(0,0,12,20,0,0,7),c,5);X.restore();
  X.globalAlpha=.85;circ(0,6,7,'#ffffff',0);for(let k=0;k<6;k++){const a=k*Math.PI/3;circ(Math.cos(a)*13,6+Math.sin(a)*13,3,'#ffffff',0)}X.globalAlpha=1}
 else{const c=col===1?'#3a6ac8':col,c2='#ffd23f',sw=Math.sin(t*5+side)*.45;
  // tube from the forearm over the hand
  X.save();X.beginPath();X.moveTo(-28,-90);X.lineTo(28,-90);X.lineTo(30,20);X.quadraticCurveTo(0,40,-30,20);X.closePath();X.fillStyle=c;X.fill();X.clip();
  for(let k=-90;k<40;k+=26){X.fillStyle=c2;X.fillRect(-40,k,80,11)}X.restore();
  X.strokeStyle=OUT;X.lineWidth=6;X.beginPath();X.moveTo(-28,-90);X.lineTo(-30,20);X.moveTo(28,-90);X.lineTo(30,20);X.stroke();rr(-31,-96,62,16,6,'#f4f1ea',5);
  // the empty floppy toe (heel bump + dangling end)
  X.save();X.translate(0,22);X.rotate(sw);X.beginPath();X.moveTo(-30,-4);X.quadraticCurveTo(-34,60,-6,96);X.quadraticCurveTo(14,116,30,92);X.quadraticCurveTo(36,40,30,-4);X.closePath();X.fillStyle=c;X.fill();X.lineWidth=6;X.stroke();
  X.save();X.clip();X.fillStyle=c2;X.fillRect(-40,30,80,11);X.fillRect(-40,56,80,11);X.restore();
  path(()=>X.ellipse(10,90,20,16,.4,0,7),'#e9e3d6',5);X.restore()}
 X.restore()}
// snowball3(x,y,s,{splat:0..1,rot}) snowball in flight (soft shading + speed puff) or splatting (star burst + flying bits)
function snowball3(x,y,s=1,o={}){X.save();X.translate(x,y);X.scale(s,s);const sp=C(o.splat||0);
 if(sp<=0){if(o.trail){X.globalAlpha=.35;for(let k=1;k<4;k++)circ(-o.trail[0]*k*12,-o.trail[1]*k*12,26-k*5,'#ffffff',0);X.globalAlpha=1}
  circ(0,0,30,'#f8fbff',6);X.globalAlpha=.25;circ(8,8,18,'#9fb8d6',0);X.globalAlpha=1;circ(-9,-9,8,'#ffffff',0)}
 else{const R=30+70*eo(sp);X.globalAlpha=1-sp*.6;X.fillStyle='#f8fbff';X.beginPath();for(let k=0;k<16;k++){const a=k/16*Math.PI*2,rr2=k%2?R:R*.55;X.lineTo(Math.cos(a)*rr2,Math.sin(a)*rr2)}X.closePath();X.fill();X.strokeStyle='#151515';X.lineWidth=4;X.stroke();
  for(let k=0;k<7;k++){const a=k*.9+.3;circ(Math.cos(a)*R*1.3,Math.sin(a)*R*1.3,7,'#ffffff',3)}X.globalAlpha=1}
 X.restore()}
// snowPark3(t,{sun,crowd:fn,hill}) Saturday-morning snowy park: pale sky + low sun, distant snowy roofs with chimney smoke + church spire, sledging hill with tiny sledgers, snowy firs, lamp posts, snowy bench, a lopsided snowman, footprint trails, falling snow. Ground horizon y 1250. o.crowd(t) draws midground characters before the foreground snow bank.
function snowPark3(t,o={}){psky('#7fb3e6','#c9e2f6','#fff1df',1150);psun(820,420,80,t);
 pblur(2,()=>{for(let k=0;k<9;k++){const hx=-280+k*210,hh=180+(k*53)%110,yb=1060;rr(hx,yb-hh,170,hh,4,['#b9a2a8','#a9b8cc','#c4b0a0'][k%3],0);path(()=>{X.moveTo(hx-12,yb-hh);X.lineTo(hx+85,yb-hh-70);X.lineTo(hx+182,yb-hh);X.closePath()},'#f4f7fb',0);
   for(let j=0;j<2;j++)rr(hx+30+j*70,yb-hh+40,34,40,3,'#ffe9a8',0);
   if(k%3==1){rr(hx+120,yb-hh-60,22,50,2,'#8a6a5a',0);X.save();for(let m=0;m<4;m++){const p=(t*.25+m/4)%1;X.globalAlpha=(1-p)*.5;circ(hx+131+Math.sin(t+m)*10+p*40,yb-hh-70-p*140,14+p*26,'#ffffff',0)}X.restore()}}
  rr(520,700,60,360,2,'#c9b7a8',0);path(()=>{X.moveTo(510,700);X.lineTo(550,560);X.lineTo(590,700);X.closePath()},'#8a7a90',0);circ(550,760,16,'#fff3c4',0);});
 // sledging hill
 path(()=>{X.moveTo(-300,1180);X.quadraticCurveTo(200,900,640,1010);X.quadraticCurveTo(1000,1080,1500,1180);X.lineTo(1500,1300);X.lineTo(-300,1300);X.closePath()},'#eef5fd',0);
 for(let k=0;k<3;k++){const p=((t*.12+k/3)%1),sx=lerp(150,560,p),sy=lerp(960,1150,p)-Math.sin(p*3)*10;X.save();X.translate(sx,sy);X.rotate(.35);rr(-26,-6,52,10,4,'#c8323c',3);circ(-4,-20,9,['#ffd23f','#3a6ac8','#2f7a3a'][k],0);circ(-4,-34,8,'#f2c9a0',0);X.restore()}
 // ground
 const g=X.createLinearGradient(0,1150,0,2000);g.addColorStop(0,'#f2f7fd');g.addColorStop(1,'#dbe7f5');X.fillStyle=g;X.fillRect(-500,1180,2100,900);
 X.save();X.globalAlpha=.35;X.fillStyle='#b8cbe2';for(let k=0;k<26;k++){const fx=-100+k*55,fy=1500+Math.sin(k*1.3)*60+k*8;X.beginPath();X.ellipse(fx,fy,10,6,.3,0,7);X.fill()}X.restore();
 // firs
 for(const[fx,fy,fs]of[[60,1260,1.1],[1010,1250,1.25],[250,1200,.6],[880,1190,.55]]){X.save();X.translate(fx,fy+Math.sin(t+fx)*0);X.scale(fs,fs);rr(-14,-40,28,44,4,'#6a4a32',4);
  for(let j=0;j<3;j++){const w=150-j*36,yy=-60-j*90;path(()=>{X.moveTo(-w,yy);X.lineTo(0,yy-150);X.lineTo(w,yy);X.closePath()},'#2f6b4a',5);path(()=>{X.moveTo(-w*.6,yy-60);X.lineTo(0,yy-150);X.lineTo(w*.6,yy-60);X.quadraticCurveTo(0,yy-40,-w*.6,yy-60);X.closePath()},'#f8fbff',0)}X.restore()}
 // lamp post + bench + snowman
 rr(196,880,16,380,6,'#2b3442',4);rr(176,850,56,40,8,'#2b3442',4);circ(204,876,14,'#fff4c8',0);
 rr(700,1180,220,18,6,'#7a5232',4);rr(700,1150,220,16,6,'#7a5232',4);rr(712,1196,12,50,3,'#2b3442',0);rr(896,1196,12,50,3,'#2b3442',0);rr(700,1140,220,14,7,'#ffffff',0);
 if(o.snowman!==0)miniSnowman3(400,1240,.55,{t,hat:1,look:Math.sin(t*.7)*.5});
 if(o.crowd)o.crowd(t);
 if(o.bank!==0){path(()=>{X.moveTo(-300,1980);X.quadraticCurveTo(200,1840,540,1900);X.quadraticCurveTo(900,1950,1400,1840);X.lineTo(1400,2100);X.lineTo(-300,2100);X.closePath()},'#f8fbff',0)}
 psnow(t,.55,60)}

// ===== craft ladder 2026-12-12 10:00 FUN FACT (goats): goat3() character, goatBox3() two-step puzzle box, farmYard3() farmhouse gate set, padlock3() =====
// goat3(x,feetY,s,{t,flip,walk,chew,look:[x,y],eyes:'open'|'wide'|'happy'|'closed',col,spot,horns,beard,kid,rear,tilt,eat:fn(mx,my),blink,hop,mouth:'o'|'smile'|'bleat'})
// side view facing right (flip = left). feet at y. kid = baby goat (big head, no horns). rear = up on hind legs (front hooves on a ledge). eat callback gets the WORLD mouth point.
function goat3(x,y,s=1,o={}){const t=o.t||0,OUT='#151515',B=o.col||'#f4efe6',SP=o.spot||null,fl=o.flip?-1:1,kid=o.kid?1:0;
 const ph=(o.walk!=null&&o.walk!==false)?o.walk*7:0,wk=(o.walk!=null&&o.walk!==false)?1:0,hop=o.hop?Math.sin(C(o.hop)*Math.PI)*90:0,bob=wk?Math.abs(Math.sin(ph))*-10:0;
 X.save();X.translate(x,y);X.scale(s*fl,s);X.lineCap='round';X.lineJoin='round';
 X.save();X.globalAlpha=.22;X.fillStyle='#10101a';X.beginPath();X.ellipse(0,6,150,18,0,0,7);X.fill();X.restore();
 X.translate(0,bob-hop);const rear=C(o.rear||0);X.rotate(-rear*.55);
 const by=kid?-120:-160,bx=kid?90:120,ll=kid?95:118;
 const leg=(x0,a,col,front)=>{const y0=by+30;let ang=a;if(front&&rear>0)ang=lerp(a,-1.1,rear);const ex=x0+Math.sin(ang)*ll,ey=y0+Math.cos(ang)*ll;X.strokeStyle=OUT;X.lineWidth=kid?22:26;X.beginPath();X.moveTo(x0,y0);X.lineTo(ex,ey);X.stroke();X.strokeStyle=col;X.lineWidth=kid?12:15;X.stroke();rr(ex-12,ey-6,24,16,5,'#3a2f28',4)};
 const s1=Math.sin(ph)*.5*wk;
 leg(-bx*.7,-s1,hexmix(B,'#888888',.35),0);leg(bx*.62,s1,hexmix(B,'#888888',.35),1);
 // tail
 X.save();X.translate(-bx-4,by-30);X.rotate(-.9+Math.sin(t*9)*.35);ell(0,-16,10,22,B,6);X.restore();
 ell(0,by,bx+4,kid?50:62,B,8);
 if(SP){X.save();X.beginPath();X.ellipse(0,by,bx,kid?46:58,0,0,7);X.clip();ell(-40,by-20,50,36,SP,0);ell(60,by+24,34,26,SP,0);X.restore()}
 leg(-bx*.55,s1,B,0);leg(bx*.78,-s1,B,1);
 // neck + head
 const tilt=(o.tilt||0)*Math.PI/180+(o.chew?Math.sin(t*6)*.04:0),hx=bx+(kid?26:40),hy=by-(kid?66:90);
 path(()=>{X.moveTo(bx-46,by-30);X.quadraticCurveTo(bx-10,by-80,hx-10,hy+10);X.lineTo(hx+26,hy+40);X.quadraticCurveTo(bx+20,by+10,bx-20,by+30);X.closePath()},B,8);
 X.save();X.translate(hx,hy);X.rotate(tilt);const hs=kid?1.12:1;X.scale(hs,hs);
 // horns
 if(o.horns!==0&&!kid){for(const d of[-1,1]){X.save();X.translate(-6+d*10,-46);path(()=>{X.moveTo(-8,0);X.quadraticCurveTo(-30,-60,-62,-64);X.quadraticCurveTo(-36,-44,8,0);X.closePath()},'#c9b28a',6);X.restore()}}
 // ears (sideways, flop)
 for(const d of[-1,1]){X.save();X.translate(-20,-24+d*6);X.rotate(d<0?-.5+Math.sin(t*2.3)*.12:.5+Math.sin(t*2.1+1)*.12);ell(-38,0,36,13,d<0?hexmix(B,'#888888',.25):B,6);ell(-38,0,24,6,'#e9a3a3',0);X.restore()}
 // head (long muzzle)
 path(()=>{X.moveTo(-34,-40);X.quadraticCurveTo(10,-60,34,-30);X.quadraticCurveTo(72,0,74,30);X.quadraticCurveTo(70,58,40,56);X.quadraticCurveTo(0,54,-20,30);X.quadraticCurveTo(-48,0,-34,-40)},B,8);
 if(SP)ell(-4,-30,22,16,SP,0);
 // nostril + mouth
 ell(62,22,5,7,'#4a3a34',0);
 const mo=o.mouth||(o.chew?'chew':'smile');
 if(mo==='bleat'||mo==='o'){ell(48,46,mo==='bleat'?16:10,mo==='bleat'?14:8,'#5a2a2a',5)}
 else if(mo==='chew'){const k=Math.sin(t*12);path(()=>{X.moveTo(30,44);X.quadraticCurveTo(48,48+k*4,64,42)},null,5)}
 else path(()=>{X.moveTo(30,42);X.quadraticCurveTo(48,52,64,40)},null,5);
 // beard
 if(o.beard!==0&&!kid){path(()=>{X.moveTo(22,52);X.quadraticCurveTo(24,96+Math.sin(t*4)*4,34,104);X.quadraticCurveTo(40,80,44,54)},hexmix(B,'#cfc7b8',.5),5)}
 // eye with the goat's sideways bar pupil
 const ey=o.eyes||'open',blink=o.blink!==0&&((t*.7+(o.seed||0))%3.1)<.12;const lk=o.look||[0,0];
 if(ey==='closed'||blink)path(()=>{X.moveTo(-6,-14);X.quadraticCurveTo(6,-6,18,-14)},null,5);
 else if(ey==='happy')path(()=>{X.moveTo(-6,-10);X.quadraticCurveTo(6,-24,18,-10)},null,6);
 else{const er=ey==='wide'?22:17;ell(6,-14,er,er*.9,'#fff6cf',5);rr(6+lk[0]*6-11,-14+lk[1]*5-4,22,8,4,'#151515',0);if(o.lid){X.save();X.beginPath();X.ellipse(6,-14,er,er*.9,0,0,7);X.clip();rr(-20,-14-er,52,er*o.lid*1.6,0,B,0);X.restore();path(()=>{X.moveTo(6-er,-14-er+er*o.lid*1.6);X.lineTo(6+er,-14-er+er*o.lid*1.6)},null,5)}}
 X.restore();
 // world mouth point for props (eat callback)
 let mw=null;{const c=Math.cos(tilt),sn=Math.sin(tilt),lx=48*hs,ly=46*hs;const px=hx+c*lx-sn*ly,py=hy+sn*lx+c*ly;const m=X.getTransform();mw={x:m.a*px+m.c*py+m.e,y:m.b*px+m.d*py+m.f}}
 X.restore();
 if(o.eat&&mw){const inv=X.getTransform().inverse();o.eat(inv.a*mw.x+inv.c*mw.y+inv.e,inv.b*mw.x+inv.d*mw.y+inv.f)}}
// goatBox3(x,baseY,s,{rope:0..1 pulled, lever:0..1 lifted, food:0..1 dropped, label}) two-step puzzle feeder (pull the rope, then lift the lever)
function goatBox3(x,y,s=1,o={}){const rp=C(o.rope||0),lv=C(o.lever||0),fd=C(o.food||0);X.save();X.translate(x,y);X.scale(s,s);gshadow(0,0,210,.3);
 rr(-170,-330,340,330,16,'#b9824a',8);for(let k=0;k<4;k++)line([[-170,-330+k*82+40],[170,-330+k*82+40]],4,'rgba(80,40,10,.35)');
 rr(-120,-120,240,90,12,'#5a3a22',6);// food tray window
 if(fd>0){for(let k=0;k<7;k++){const kx=-90+k*30,ky=lerp(-260,-70,eo(C(fd*1.4-k*.06)));ell(kx,ky,13,9,'#e8b84a',3)}}
 // lever on the right side, pivots up
 X.save();X.translate(120,-230);X.rotate(lerp(.25,-1.05,eo(lv)));rr(-8,-8,150,22,10,'#e2353a',6);circ(140,3,16,'#fff',5);X.restore();circ(120,-230,14,'#333',5);
 // rope on the left, pulled = stretched down/out
 const ry=lerp(0,70,eo(rp));line([[-140,-300],[-170-ry*.6,-170+ry]],8,'#d8c08a');circ(-170-ry*.6,-160+ry,16,'#d8c08a',5);
 if(o.label)txt(o.label,0,-360,30,'#fff',8);
 X.restore()}
// padlock3(x,y,s,{shut:0..1}) chunky gold padlock
function padlock3(x,y,s=1,o={}){const k=C(o.shut==null?1:o.shut);X.save();X.translate(x,y);X.scale(s,s);
 X.lineCap='round';X.strokeStyle='#151515';X.lineWidth=26;X.beginPath();X.arc(0,-40+lerp(-26,0,eo(k)),34,Math.PI,0);X.stroke();X.strokeStyle='#b8bcc6';X.lineWidth=14;X.stroke();
 rr(-50,-44,100,84,16,'#f2c14e',8);circ(0,-8,10,'#151515',0);rr(-4,-4,8,22,3,'#151515',0);X.restore()}
// farmYard3(t,{dusk:0..1,gate:0..1 open,lock:0..1,lights,snow}) farmhouse at the end of a stone-walled yard; wooden 5-bar gate centred at x 540, gate post hinge x 360, latch x 720, feet line y ≈ 1640
function farmYard3(t,o={}){const d=C(o.dusk==null?1:o.dusk);
 psky(hexmix('#7fb6e6','#2a2f5e',d),hexmix('#cfe6f5','#8a5f8f',d),hexmix('#fff1d8','#f0a070',d),1200);
 if(d>.3){X.fillStyle=`rgba(255,255,255,${(d-.3)*1.2})`;for(let k=0;k<40;k++){const sx=(k*197)%1300-100,sy=(k*113)%700-200;X.beginPath();X.arc(sx,sy,1.5+k%3,0,7);X.fill()}}
 X.save();X.globalAlpha=1;circ(860,260,46,'#fff4d6',0);glow(860,260,180,'255,240,200',.35*d);X.restore();
 pblur(3,()=>{docRidge(1050,hexmix('#9cc7a6','#4a4f7a',d),{amp:170,seed:3,step:220})});
 docRidge(1130,hexmix('#79ad74','#3c4a5c',d),{amp:90,seed:9,step:160,pines:1,ph:90,pc:hexmix('#4f8a52','#2a3a42',d)});
 // farmhouse (right of centre, behind the wall)
 X.save();X.translate(700,1240);rr(-230,-330,460,330,6,hexmix('#efe3cc','#9a8a9a',d),8);for(let r=0;r<6;r++)for(let c=0;c<8;c++){if((r+c)%3==0)rr(-220+c*56+(r%2)*20,-320+r*54,40,22,6,'rgba(120,90,60,.18)',0)}
 path(()=>{X.moveTo(-260,-320);X.lineTo(0,-500);X.lineTo(260,-320);X.closePath()},hexmix('#b5533c','#6a3040',d),8);
 rr(130,-520,56,120,4,'#8a5a44',6);for(let k=0;k<4;k++){const q=(t*.25+k/4)%1;X.save();X.globalAlpha=(1-q)*.55;circ(158+Math.sin(t+k)*10+q*60,-540-q*220,20+q*40,'#dfe3ea',0);X.restore()}
 const lit=d>.4;for(const wx of[-150,100]){rr(wx-45,-260,90,100,6,lit?'#ffd27a':'#9cc6e8',6);line([[wx,-260],[wx,-160]],5);line([[wx-45,-210],[wx+45,-210]],5);if(lit)glow(wx,-210,140,'255,200,110',.45)}
 rr(-50,-140,100,140,8,'#3f6a4a',6);circ(30,-70,7,'#f2c14e',3);if(lit)glow(0,-160,90,'255,210,130',.5);
 // wreath on the door
 X.save();X.translate(0,-100);X.strokeStyle='#2f6b3a';X.lineWidth=16;X.beginPath();X.arc(0,0,24,0,7);X.stroke();for(let k=0;k<6;k++){circ(Math.cos(k)*24,Math.sin(k)*24,5,'#d43a3a',0)}X.restore();X.restore();
 // bare tree left
 X.save();X.translate(180,1240);line([[0,0],[0,-260]],22,'#3a2c26');line([[0,-150],[-80,-260]],12,'#3a2c26');line([[0,-200],[70,-320]],12,'#3a2c26');line([[-40,-210],[-60,-300]],7,'#3a2c26');X.restore();
 // yard ground
 const g=X.createLinearGradient(0,1230,0,1920);g.addColorStop(0,hexmix('#8fb86a','#4a5a5a',d));g.addColorStop(1,hexmix('#6a9a4a','#2f3a3e',d));X.fillStyle=g;X.fillRect(-2000,1230,5000,1200);
 if(o.snow){X.fillStyle='rgba(240,246,255,.8)';X.beginPath();X.ellipse(540,1600,900,120,0,0,7);X.fill()}
 // muddy path to the gate
 path(()=>{X.moveTo(460,1240);X.lineTo(620,1240);X.lineTo(820,1920);X.lineTo(260,1920);X.closePath()},hexmix('#a98a62','#5a4a48',d),0);
 // stone walls
 for(const side of[-1,1]){const x0=side<0?-400:740,x1=side<0?340:1500;rr(x0,1420,x1-x0,170,14,hexmix('#a8a094','#5c5866',d),6);for(let k=0;k<26;k++){const sx=x0+20+(k*53)%(x1-x0-40),sy=1440+(k%3)*48;ell(sx,sy,24,16,hexmix('#bdb5a8','#6c6876',d),3)}}
 // gate posts
 rr(330,1360,40,280,6,'#6a4a32',7);rr(710,1360,40,280,6,'#6a4a32',7);
 // 5-bar gate (swings open towards the camera around the left post)
 const go=C(o.gate||0),sc=Math.cos(go*1.25);X.save();X.translate(350,1400);X.scale(Math.max(.12,sc),1);
 for(let k=0;k<5;k++)rr(0,k*46,370,16,5,'#c9a06a',5);rr(0,-10,22,220,5,'#b88a56',5);rr(350,-10,22,220,5,'#b88a56',5);line([[10,206],[360,0]],12,'#b88a56');X.restore();
 // latch / padlock on the right post
 if(go<.05){rr(690,1470,60,22,6,'#888',5);if(o.lock!=null)padlock3(730,1540,.55,{shut:o.lock})}
 if(o.lights){for(let k=0;k<9;k++){const lx=-200+k*55,ly=-300+Math.abs(k-4)*0;}}
}
// doorShut3(p,o): (2026-12-12 13:00 WHAT IS, 'Gran's cake' kit) closes the always-open front door of frontDoor3():
// p 0..1 = the red door leaf swings from open (right) into the doorway; o.lock 0..1 = the brass deadbolt slides + green click glow;
// o.t for the wreath bob; o.night 0..1 dims the hallway a touch (21:00). Call right after frontDoor3(t,...) in the same cam().
function doorShut3(p,o={}){const DX=560,DW=340,DT=560,hz=1300,k=eio(C(p)),t=o.t||0;
 if(o.night){X.save();X.globalAlpha=.22*C(o.night);X.fillStyle='#1a1440';X.fillRect(-400,-400,2000,2400);X.restore()}
 if(k<=0)return;X.save();
 // leaf: hinge on the left jamb, width shrinks from the open side view to full width as it swings in
 const w=lerp(150,DW,k),x0=DX+DW-w*(1-k)-(k>0?0:0);const lx=lerp(DX+DW+20,DX,k);
 X.fillStyle='#d9485a';X.strokeStyle='#151515';X.lineWidth=8;X.beginPath();X.moveTo(lx,DT);X.lineTo(lx+w,DT-lerp(50,0,k));X.lineTo(lx+w,hz+lerp(60,0,k));X.lineTo(lx,hz);X.closePath();X.fill();X.stroke();
 X.globalAlpha=k;X.strokeStyle='rgba(0,0,0,.22)';X.lineWidth=6;X.strokeRect(lx+w*.16,DT+70,w*.68,280);X.strokeRect(lx+w*.16,DT+400,w*.68,260);X.globalAlpha=1;
 // wreath + letterbox
 X.save();X.strokeStyle='#2f7a45';X.lineWidth=22*k+6;X.beginPath();X.arc(lx+w*.5,DT+160+Math.sin(t*3)*3,46*k+8,0,7);X.stroke();for(let i=0;i<8;i++)circ(lx+w*.5+Math.cos(i*.8)*(46*k+8),DT+160+Math.sin(i*.8)*(46*k+8),6*k+1,'#e2353a',0);X.restore();
 rr(lx+w*.3,DT+370,w*.4,22,5,'#c9a24a',4);
 // handle + deadbolt
 const hx=lx+w-46;circ(hx,DT+440,12,'#ffd23f',4);
 const L=C(o.lock||0);rr(hx-14,DT+360,28,46,6,'#c9a24a',4);rr(lerp(hx-4,hx+26,L),DT+376,lerp(14,40,L),14,4,'#8a6a2a',3);
 if(L>0){glow(hx+16,DT+383,lerp(30,110,L),'90,230,150',.6*(1-C((L-.6)/.4))+.15);}
 X.restore()}
