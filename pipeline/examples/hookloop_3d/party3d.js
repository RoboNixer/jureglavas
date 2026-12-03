// ---------- kit v14 (2026-12-03 'HOOK-LOOP' sample): NIGHT PARTY mood for the HOME set + party props + 2D phone/timer kit for hook-first reels.
// partyMood(t,{lights}) = night window (stars, moon, lit city), bunting, blinking string lights, bobbing balloon clusters, cups + pizza box on the
// dining table, pink/cyan party point lights. BAG3 handbag on a dining chair: bagAt(x,y,z,{buzz,t}) (shakes + green glow when a phone buzzes inside).
// Cast YOU8 (pink top, dark ponytail with yellow tie). 2D: bigPhone(cx,cy,s,fn,o) phone body whose screen draws fn(w,h) in local coords,
// timerBig(sec,y,{col,pulse,t}) red countdown pill 00:47, scrPlan/scrTrial/scrPass/scrCode/scrDone/scrChat screens, voiceNote() bubble.
const PARTY=new THREE.Group();HOME.add(PARTY);PARTY.visible=false;const PBULBS=[],PBALL=[];let NIGHTWIN,PLA,PLB;
(function(){const G=PARTY;
 NIGHTWIN=new THREE.Mesh(new THREE.PlaneGeometry(3.4,2.4),new THREE.MeshBasicMaterial({map:ctex(512,384,(c)=>{const g=c.createLinearGradient(0,0,0,384);g.addColorStop(0,'#0b1430');g.addColorStop(1,'#2b2f5e');c.fillStyle=g;c.fillRect(0,0,512,384);
  for(let i=0;i<70;i++){c.fillStyle='rgba(255,255,255,'+(.4+rnd(i)*.6)+')';c.fillRect(rnd(i+1)*512,rnd(i+2)*200,2,2)}c.fillStyle='#fff6d8';c.beginPath();c.arc(410,70,26,0,7);c.fill();c.fillStyle='#0b1430';c.beginPath();c.arc(398,62,24,0,7);c.fill();
  for(let i=0;i<12;i++){const w=30+rnd(i)*40,h=90+rnd(i+3)*160,x=i*46-10;c.fillStyle=i%2?'#1c2244':'#232a52';c.fillRect(x,384-h,w,h);c.fillStyle='#ffd27a';for(let yy=384-h+10;yy<375;yy+=18)for(let xx=x+5;xx<x+w-6;xx+=11)if(rnd(xx*7+yy)>.6)c.fillRect(xx,yy,5,8)}})}));
 NIGHTWIN.position.set(-2.5,3.25,-3.84);G.add(NIGHTWIN);
 // bunting across the back wall (two swags)
 const cols=[0xff5a7a,0xffd23f,0x34c3ff,0x7be07b,0xb98cff];
 for(let s=0;s<2;s++)for(let i=0;i<14;i++){const x=-5.5+s*5.6+i*.38,sag=Math.sin(i/13*Math.PI)*.55;const f=new THREE.Mesh(new THREE.ConeGeometry(.14,.32,3),ML(cols[i%5]));f.rotation.x=Math.PI;f.position.set(x,4.95-sag,-3.7);G.add(f)}
 // string lights along the top of the back + side wall
 for(let i=0;i<30;i++){const b=new THREE.Mesh(new THREE.SphereGeometry(.06,6,5),MB(0xffe08a));b.position.set(-5.7+i*.4,5.55+Math.sin(i*.9)*.06,-3.75);G.add(b);PBULBS.push(b)}
 // balloon clusters (bobbing)
 [[-4.6,-2.0],[-.6,-3.2],[5.6,-.4]].forEach(([x,z],k)=>{const cl=new THREE.Group();cl.position.set(x,0,z);G.add(cl);
  for(let i=0;i<4;i++){const b=new THREE.Mesh(new THREE.SphereGeometry(.26,12,10),new THREE.MeshLambertMaterial({color:cols[(i+k)%5],emissive:0x222222}));b.scale.y=1.18;b.position.set((i-1.5)*.24,2.3+(i%2)*.32,(i%3)*.1);cl.add(b);
   box(.01,2.2,.01,0xdddddd,(i-1.5)*.12,1.15,0,cl,false)}PBALL.push(cl)});
 // party table: cups, pizza box, cake-less snacks
 box(.8,.06,.8,0xc9a66b,2.4,.83,-.9,G);box(.78,.02,.78,MB(0xf5d36b),2.4,.865,-.9,G,false);
 [[3.1,-.7,0xe74c3c],[3.3,-1.05,0x3498db],[2.9,-1.15,0x2ecc71],[3.5,-.75,0xf1c40f]].forEach(([x,z,c])=>cyl(.06,.16,c,x,.88,z,G,10));
 PLA=new THREE.PointLight(0xff4fa3,0,9);PLA.position.set(-3,3.5,0);G.add(PLA);PLB=new THREE.PointLight(0x38d6ff,0,9);PLB.position.set(1.5,3.5,1);G.add(PLB);
})();
const BAG3=new THREE.Group();SC.add(BAG3);let BAGGLOW;(function(){box(.5,.36,.18,0xb03a5b,0,.18,0,BAG3);box(.52,.1,.2,0x8e2c48,0,.33,0,BAG3,false);const h=new THREE.Mesh(new THREE.TorusGeometry(.16,.025,6,16,Math.PI),ML(0x5a1d2e));h.position.y=.38;BAG3.add(h);
 box(.06,.06,.04,0xf2c94c,0,.3,.1,BAG3,false);BAGGLOW=new THREE.Mesh(new THREE.SphereGeometry(.24,14,10),new THREE.MeshBasicMaterial({color:0x25d366,transparent:true,opacity:0,depthWrite:false}));BAGGLOW.position.y=.2;BAG3.add(BAGGLOW);BAG3.visible=false})();
function bagAt(x,y,z,o={}){BAG3.visible=true;const b=o.buzz?Math.sin((o.t||0)*60)*.025:0;BAG3.position.set(x+b,y,z);BAG3.rotation.set(0,o.ry||.3,b*2);BAGGLOW.material.opacity=o.buzz?.14+.1*Math.sin((o.t||0)*12):0}
function partyMood(t,o={}){homeMood('gold',t);HOMESKY.gold.visible=HOMESKY.grey.visible=false;HOMERAIN.visible=false;PARTY.visible=true;
 SC.background=new THREE.Color(0x141a33);HEMI.color.set(0xffd9c2);HEMI.groundColor.set(0x3a2a4a);HEMI.intensity=.62;SUN.color.set(0xffb27a);SUN.intensity=.45;
 const L=o.lights==null?1:o.lights;PLA.intensity=1.3*L*(.75+.25*Math.sin(t*3));PLB.intensity=1.1*L*(.75+.25*Math.cos(t*2.6));
 PBULBS.forEach((b,i)=>b.material.color.setHex(((Math.floor(t*3)+i)%3)?0xffe08a:0x6a5020));PBALL.forEach((c,i)=>{c.position.y=Math.sin(t*1.3+i)*.06;c.rotation.z=Math.sin(t*.9+i)*.05})}
const YOU8=mkChar({shirt:0xe84a7f,pants:0x2c2f48,skin:0xd9a07a,shoes:0xf2f2f2});addLong(YOU8,0x2b1a12);
const _b3dpt=begin3d;begin3d=function(s,o){PARTY.visible=false;BAG3.visible=false;PLA.intensity=PLB.intensity=0;return _b3dpt(s,o)};
// dance pose for a guest
function dance(c,x,z,t,ph=0,o={}){const k=t*2.2+ph;P(c,Object.assign({t,x,z,ry:Math.sin(k*.5)*.6,hop:Math.abs(Math.sin(k*3.1))*.12,aL:-2.5+Math.sin(k*3.1)*.5,aR:-1.2+Math.cos(k*3.1)*.9,zL:-.3,zR:.3,face:'happy:grin',tilt:Math.sin(k*3.1)*.08},o))}
// ---- 2D kit ----
function bigPhone(cx,cy,s,fn,o={}){UI();X.save();const sh=o.shake?Math.sin((o.t||0)*70)*o.shake:0;X.translate(cx+sh,cy);X.scale(s,s);X.rotate(o.rot||0);
 X.shadowColor='rgba(0,0,0,.55)';X.shadowBlur=40;rr(-215,-400,430,800,58,'#111216',0);X.shadowColor='transparent';rr(-200,-385,400,770,46,o.bg||'#f6f6f8',0);
 rr(-60,-372,120,26,13,'#111216',0);X.save();X.beginPath();X.rect(-200,-345,400,720);X.clip();fn(400,720);X.restore();X.restore()}
function timerBig(sec,y,o={}){UI();X.save();const s=Math.max(0,Math.ceil(sec)),mm=String(Math.floor(s/60)).padStart(2,'0'),ss=String(s%60).padStart(2,'0');const pl=o.pulse?1+.06*Math.max(0,Math.sin((o.t||0)*Math.PI*2*(o.bpm||1.6))):1;
 X.translate(540,y);X.scale(pl,pl);X.shadowColor=o.col=='green'?'rgba(30,200,90,.6)':'rgba(255,40,40,.65)';X.shadowBlur=36;rr(-215,-74,430,148,74,o.col=='green'?'#1faa59':'#e0262f',0);X.shadowColor='transparent';
 txt((o.col=='green'?'✓ ':'⏱ ')+mm+':'+ss,0,6,96,'#fff',0,'900 ');X.restore()}
function appHead(w,title,col='#6c3fc5'){X.fillStyle=col;X.fillRect(-w/2,-345,w,110);txt(title,0,-282,38,'#fff',0,'900 ')}
function scrPlan(w,h,o={}){appHead(w,'🧘 YogaFlow');txt('Your plan',0,-180,30,'#666',0,'700 ');txt('Renews tonight · 00:00',0,-130,32,'#e0262f',0,'800 ');
 txt('€312',0,-20,120,'#111',0,'900 ');txt('per year',0,52,30,'#666',0,'700 ');const tp=C(o.tap||0);rr(-160,140,320,96,48,tp>0?'#a3121a':'#e0262f',0);txt('Cancel plan',0,190,38,'#fff',0,'900 ');
 if(o.thumb!=null){X.save();X.globalAlpha=.85;X.fillStyle='#e9b994';X.beginPath();X.ellipse(70+Math.sin((o.t||0)*3)*6,300-o.thumb*90,70,120,-.4,0,7);X.fill();X.restore()}
 if(tp>0&&tp<1){X.strokeStyle='#fff';X.lineWidth=6;X.globalAlpha=1-tp;X.beginPath();X.arc(0,188,30+tp*120,0,7);X.stroke();X.globalAlpha=1}}
function scrTrial(w,h,o={}){appHead(w,'🧘 YogaFlow');txt('7 days FREE',0,-150,56,'#6c3fc5',0,'900 ');txt('then €312 / year',0,-90,30,'#999',0,'600 ');
 txt('cancel anytime*',0,-45,24,'#bbb',0,'600 ');const tp=C(o.tap||0);rr(-170,40,340,100,50,tp>0?'#4b2a8f':'#6c3fc5',0);txt('Start free trial',0,92,36,'#fff',0,'900 ');
 if(tp>0&&tp<1){X.strokeStyle='#fff';X.lineWidth=6;X.globalAlpha=1-tp;X.beginPath();X.arc(0,90,30+tp*120,0,7);X.stroke();X.globalAlpha=1}if(tp>=1)txt('✓ Trial started',0,220,34,'#1faa59',0,'900 ')}
function scrPass(w,h,o={}){appHead(w,'🧘 Log in');rr(-170,-170,340,80,16,'#fff',0);X.strokeStyle=o.bad?'#e0262f':'#ccc';X.lineWidth=4;X.strokeRect(-170,-170,340,80);txt('●●●●●●●',-140,-128,34,'#333',0,'900 ','left');
 if(o.bad){txt('✗ Wrong password',0,-40,36,'#e0262f',0,'900 ')}txt('Forgot password?',0,40,30,'#6c3fc5',0,'800 ')}
function scrCode(w,h,o={}){appHead(w,'🧘 Reset');txt('Code sent 📩',0,-180,40,'#111',0,'900 ');const code='482913',n=Math.floor(C(o.p||0)*6.99);
 for(let i=0;i<6;i++){rr(-165+i*56,-100,46,70,10,'#fff',0);X.strokeStyle=i==n?'#6c3fc5':'#ccc';X.lineWidth=4;X.strokeRect(-165+i*56,-100,46,70);if(i<n)txt(code[i],-142+i*56,-60,40,'#111',0,'900 ')}}
function scrDone(w,h,o={}){X.fillStyle='#1faa59';X.fillRect(-w/2,-345,w,720);txt('✓',0,-120,170,'#fff',0,'900 ');txt('Plan cancelled',0,40,46,'#fff',0,'900 ');txt('€0 charged',0,110,40,'#eafff0',0,'800 ')}
function scrChat(w,h,o={}){X.fillStyle='#efe7dc';X.fillRect(-w/2,-345,w,720);X.fillStyle='#1f7a5c';X.fillRect(-w/2,-345,w,100);avatar(-150,-295,30,3);txt('Memopai',-105,-305,32,'#fff',0,'900 ','left');txt('online',-105,-272,20,'#cfe9df',0,'600 ','left');
 const vp=C(o.vn||0);if(vp>0){X.globalAlpha=vp;rr(-60,-215,240,80,20,'#d9fdd3',0);txt('▶',-30,-172,30,'#1f7a5c',0,'900 ');for(let i=0;i<14;i++){const hh=8+Math.abs(Math.sin(i*1.7))*26;rr(-5+i*10,-175-hh/2,5,hh,2,i<14*vp?'#1f7a5c':'#9cc9b5',0)}txt('0:04',150,-150,18,'#557',0,'700 ');X.globalAlpha=1}
 const tp=C(o.tr||0);if(tp>0){X.globalAlpha=tp;rr(-170,-115,350,150,20,'#d9fdd3',0);['"Remind me on the 18th','at 23:50: cancel the','yoga trial 🧘"'].forEach((l,i)=>txt(l,-150,-80+i*40,25,'#111',0,'700 ','left'));X.globalAlpha=1}
 const rp=C(o.rp||0);if(rp>0){X.globalAlpha=rp;rr(-180,60,300,90,20,'#ffffff',0);txt('✅ Got it!',-160,92,26,'#111',0,'800 ','left');txt('18 Dec · 23:50 🧘',-160,128,24,'#111',0,'700 ','left');X.globalAlpha=1}}
