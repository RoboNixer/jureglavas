// ---------- CHRISTMAS-MORNING KIT v29 (2026-12-08 14:00 HALF-HALF 'Your hand vs Memopai'). Reusable in the HOME set (x=500).
// TREE (low-poly fir left of the sofa, star, baubles, blinking fairy lights) + GIFTS under it: xmasOn(on,t).
// ROBOT toy: robot(x,z,ry,t,{on,dance,s,y}) on = cyan eyes + glowing chest heart + swinging arms + hop/spin; off = head drops, eyes dark.
// santaHat(c,on) Santa hat on any mkChar head. BATT (4 x AA blister pack) + battAt(c,side) puts it in a hand.
// REMOTE TV remote + remoteAt(c,open) (battery cover off, 2 batteries out). RBOX robot gift box with 'BATTERIES NOT INCLUDED' label: rboxAt(x,y,z,ry).
// 2D: handCard(cx,y,a,p,wash,o) big palm with 'BATTERIES!' written in pen (p = writing progress, wash = soap bubbles wipe the ink).
// Cast: DADX (YOU: warm-brown skin, black side hair + beard, green Christmas jumper) + NOA (kid, ginger spikes, red pyjamas; use s:.72).
const XMAS=new THREE.Group();HOME.add(XMAS);const XLIGHTS=[];
(function(){const G=XMAS;G.position.set(-4.55,0,-3.0);
 cyl(.09,.5,0x6b4423,0,.25,0,G);const pot=cyl(.32,.4,0xc0392b,0,.2,0,G,8);
 [[1.05,1.1,.95],[.85,1.0,1.65],[.62,.9,2.3],[.38,.7,2.85]].forEach(([r,h,y])=>{const m=new THREE.Mesh(new THREE.ConeGeometry(r,h,8),ML(0x1f7a4a));m.position.y=y;m.castShadow=true;G.add(m)});
 const star=new THREE.Mesh(new THREE.OctahedronGeometry(.17),MB(0xffd23f));star.position.y=3.32;star.scale.set(1,1.2,.5);G.add(star);XMAS.star=star;
 const bc=[0xe63946,0xffd23f,0x4ea8de,0xf4f1de,0xe76f51];for(let i=0;i<16;i++){const lv=i%4,ang=i*2.4,r=[.95,.78,.56,.34][lv]*.92,y=[.75,1.4,2.05,2.65][lv];
  const b=new THREE.Mesh(new THREE.SphereGeometry(.075,8,6),ML(bc[i%5]));b.position.set(Math.sin(ang)*r,y,Math.cos(ang)*r);G.add(b)}
 for(let i=0;i<26;i++){const y=.55+i*.088,r=(1.0-(y-.4)/3.0*1.0)*1.0+.02,ang=i*1.15;const l=new THREE.Mesh(new THREE.SphereGeometry(.045,6,4),MB(0xfff3b0));l.position.set(Math.sin(ang)*r,y,Math.cos(ang)*r);G.add(l);XLIGHTS.push(l)}
 const gc=[[0xe63946,0xffd23f],[0x4ea8de,0xffffff],[0x2a9d8f,0xe63946],[0xf4a261,0x1d3557],[0x9b5de5,0xffd23f]];
 [[.9,.2,.45,.42,.3],[1.3,.6,.3,.3,.3],[-.2,.95,.5,.32,.4],[.55,.9,.36,.5,.36],[-.85,.5,.3,.26,.3]].forEach(([x,z,w,h,d],i)=>{const g=new THREE.Group();g.position.set(x,h/2,z);g.rotation.y=i*.5;G.add(g);
  box(w,h,d,gc[i][0],0,0,0,g);box(w+.01,h+.01,.06,gc[i][1],0,0,0,g,false);box(.06,h+.01,d+.01,gc[i][1],0,0,0,g,false);box(.14,.08,.14,gc[i][1],0,h/2+.04,0,g,false)});
})();XMAS.visible=false;
function xmasOn(on,t=0){XMAS.visible=!!on;if(!on)return;XLIGHTS.forEach((l,i)=>{const k=Math.sin(t*4+i*1.7)>0;l.material.color.setHex(k?[0xfff3b0,0xff6b6b,0x7ae7ff,0xb8ff7a][i%4]:0x3a3a2a)});XMAS.star.rotation.y=t*.8}
// ROBOT toy (about 0.75 tall)
const ROBOT=new THREE.Group();SC.add(ROBOT);ROBOT.visible=false;
(function(){const G=ROBOT,M=0x9fb8d0,D=0x52657a;
 ROBOT.legL=box(.1,.2,.12,D,-.09,.1,0,G);ROBOT.legR=box(.1,.2,.12,D,.09,.1,0,G);box(.14,.05,.18,0x2b3442,-.09,.02,.03,G);box(.14,.05,.18,0x2b3442,.09,.02,.03,G);
 ROBOT.body=new THREE.Group();ROBOT.body.position.y=.2;G.add(ROBOT.body);const B=ROBOT.body;
 box(.36,.3,.24,M,0,.15,0,B);box(.24,.14,.02,0x2b3442,0,.17,.125,B,false);ROBOT.heart=box(.07,.07,.02,MB(0x333333),0,.17,.14,B,false);
 ROBOT.head=new THREE.Group();ROBOT.head.position.y=.31;B.add(ROBOT.head);const H=ROBOT.head;
 box(.3,.22,.24,M,0,.11,0,H);box(.24,.12,.02,0x1b2330,0,.12,.125,H,false);ROBOT.eL=box(.06,.05,.02,MB(0x333333),-.06,.13,.14,H,false);ROBOT.eR=box(.06,.05,.02,MB(0x333333),.06,.13,.14,H,false);
 box(.04,.08,.04,D,-.17,.11,0,H);box(.04,.08,.04,D,.17,.11,0,H);cyl(.012,.12,D,0,.28,0,H);ROBOT.bulb=new THREE.Mesh(new THREE.SphereGeometry(.035,8,6),MB(0x552222));ROBOT.bulb.position.y=.35;H.add(ROBOT.bulb);
 const arm=d=>{const p=new THREE.Group();p.position.set(d*.22,.26,0);B.add(p);box(.07,.2,.08,D,0,-.1,0,p);box(.09,.06,.09,0xffd23f,0,-.22,0,p);return p};ROBOT.aL=arm(-1);ROBOT.aR=arm(1);})();
function robot(x,z,ry,t,o={}){ROBOT.visible=true;const s=o.s||1,on=!!o.on;ROBOT.scale.set(s,s,s);
 const d=o.dance?1:0,hop=d?Math.abs(Math.sin(t*6))*.08:0;ROBOT.position.set(x,(o.y||0)+hop,z);ROBOT.rotation.y=ry+(d?Math.sin(t*3)*.6:0);
 ROBOT.head.rotation.set(on?Math.sin(t*6)*.12*d:.55,on?Math.sin(t*3)*.3*d:0,on?0:.25);ROBOT.body.rotation.set(on?0:.25,0,on?Math.sin(t*6)*.12*d:0);
 ROBOT.aL.rotation.set(on?(d?-2.4+Math.sin(t*12)*.6:-.3):.15,0,on?-.2:-.05);ROBOT.aR.rotation.set(on?(d?-2.4-Math.sin(t*12)*.6:-.3):.15,0,on?.2:.05);
 ROBOT.legL.rotation.x=d?Math.sin(t*12)*.4:0;ROBOT.legR.rotation.x=d?-Math.sin(t*12)*.4:0;
 const ec=on?0x7ae7ff:0x2a2a2a;ROBOT.eL.material.color.setHex(ec);ROBOT.eR.material.color.setHex(ec);ROBOT.heart.material.color.setHex(on?(Math.sin(t*8)>0?0xff4d6d:0xff9fb2):0x333333);ROBOT.bulb.material.color.setHex(on?(Math.sin(t*10)>0?0xff3b3b:0xffd23f):0x552222)}
// Santa hat on a character head
function santaHat(c,on){if(!c.shat){const g=new THREE.Group();g.position.set(0,.66,0);c.hd.add(g);box(.6,.1,.54,0xffffff,0,0,0,g,false);
  const cn=new THREE.Mesh(new THREE.ConeGeometry(.27,.5,8),ML(0xd62828));cn.position.set(.04,.28,-.02);cn.rotation.z=-.35;g.add(cn);
  const pm=new THREE.Mesh(new THREE.SphereGeometry(.07,8,6),ML(0xffffff));pm.position.set(.2,.5,-.02);g.add(pm);c.shat=g}c.shat.visible=!!on}
// 4 x AA blister pack
const BATT=new THREE.Group();SC.add(BATT);BATT.visible=false;
(function(){box(.24,.3,.015,0xff8c1a,0,0,0,BATT,false);box(.2,.08,.02,0x1d3557,0,.1,.01,BATT,false);for(let i=0;i<4;i++){cyl(.022,.17,0x222222,-.075+i*.05,-.04,.03,BATT,8);cyl(.023,.05,0xd4a017,-.075+i*.05,.025,.03,BATT,8)}})();
function battAt(c,side='R',on=1){BATT.visible=!!on;if(!on)return;const v=handPos(c,side);BATT.position.set(v.x,v.y+.08,v.z+.06);BATT.rotation.set(0,c.g.rotation.y,0)}
// TV remote
const REMOTE=new THREE.Group();SC.add(REMOTE);REMOTE.visible=false;
(function(){box(.09,.3,.04,0x1b1b1f,0,0,0,REMOTE);box(.03,.03,.01,0xe63946,0,.11,.022,REMOTE,false);for(let i=0;i<6;i++)box(.02,.02,.01,0x9aa0a6,-.02+(i%2)*.04,.05-Math.floor(i/2)*.045,.022,REMOTE,false);
 REMOTE.cover=box(.085,.14,.012,0x2a2a30,0,-.07,-.026,REMOTE,false);REMOTE.b1=cyl(.018,.12,0xd4a017,-.02,-.07,-.03,REMOTE,8);REMOTE.b2=cyl(.018,.12,0xd4a017,.02,-.07,-.03,REMOTE,8)})();
function remoteAt(c,side,open,t=0){REMOTE.visible=true;const v=handPos(c,side);REMOTE.position.set(v.x,v.y+.05,v.z+.08);REMOTE.rotation.set(-.6,c.g.rotation.y+Math.PI,Math.sin(t*9)*.15*open);
 REMOTE.cover.visible=!open;REMOTE.b1.visible=REMOTE.b2.visible=true;REMOTE.b1.position.set(-.02,-.07-open*.22,-.03-open*.1);REMOTE.b2.position.set(.02,-.07-open*.3,-.03-open*.04)}
// robot gift box with a readable label
const RBOX=new THREE.Group();SC.add(RBOX);RBOX.visible=false;
(function(){box(.6,.46,.34,0x4ea8de,0,.23,0,RBOX);const lt=ctex(512,384,(c)=>{c.fillStyle='#ffffff';c.fillRect(0,0,512,384);c.fillStyle='#1d3557';c.font="900 64px Inter";c.textAlign='center';c.fillText('ROBO',256,80);c.fillText('DANCER',256,150);
  c.fillStyle='#e63946';c.fillRect(20,200,472,160);c.fillStyle='#fff';c.font="900 50px Inter";c.fillText('BATTERIES',256,268);c.fillText('NOT INCLUDED',256,334)});
 const pl=new THREE.Mesh(new THREE.PlaneGeometry(.5,.375),new THREE.MeshBasicMaterial({map:lt}));pl.position.set(0,.24,.172);RBOX.add(pl)})();
function rboxAt(x,y,z,ry=0){RBOX.visible=true;RBOX.position.set(x,y,z);RBOX.rotation.y=ry}
const _b3x=begin3d;begin3d=function(s,o){XMAS.visible=false;ROBOT.visible=false;BATT.visible=false;REMOTE.visible=false;RBOX.visible=false;return _b3x(s,o)};
// 2D big palm with pen writing (screen space)
function handCard(cx,y,a,p,wash=0,o={}){if(a<=0)return;X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=C(a);X.translate(cx,y+(1-eo(C(a)))*40);X.rotate(o.rot!=null?o.rot:-.08);const s=o.s||1;X.scale(s,s);
 const SK=o.skin||'#c68a5e',SD='#a8714a';X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=24;X.fillStyle=SK;
 [[-118,-40,58,190],[-56,-80,58,230],[6,-70,58,220],[66,-38,54,180]].forEach(([fx,fy,fw,fh])=>{rr(fx,fy-150,fw,fh,29,SK,0)});
 X.save();X.translate(-150,90);X.rotate(-.7);rr(-30,-110,64,170,32,SK,0);X.restore();rr(-130,-10,250,230,70,SK,0);X.shadowColor='transparent';
 X.strokeStyle=SD;X.lineWidth=5;X.lineCap='round';[[-90,120,40,150],[-80,70,70,40]].forEach(([x1,y1,x2,y2])=>{X.beginPath();X.moveTo(x1,y1);X.quadraticCurveTo((x1+x2)/2,(y1+y2)/2+20,x2,y2);X.stroke()});
 const ink=1-C(wash);if(ink>0){X.save();X.globalAlpha=C(a)*ink;X.beginPath();X.rect(-140,-60,280*C(p),200);X.clip();X.rotate(-.06);
  X.font="900 58px 'Comic Relief','Comic Sans MS',Inter";X.textAlign='center';X.fillStyle='#14215a';X.fillText('BATTERIES!',-4,60);X.fillText('🔋',0,130);X.restore()}
 if(wash>0){for(let i=0;i<14;i++){const ph=(i*.37+wash*1.3)%1,bx=-130+((i*73)%260),by=170-ph*320,r=12+(i%4)*9;X.globalAlpha=C(a)*C(wash*3)*(1-ph*.6);
  X.fillStyle='rgba(255,255,255,.55)';X.strokeStyle='rgba(120,170,220,.9)';X.lineWidth=3;X.beginPath();X.arc(bx,by,r,0,7);X.fill();X.stroke();X.fillStyle='#fff';X.beginPath();X.arc(bx-r*.35,by-r*.35,r*.22,0,7);X.fill()}}
 if(o.pen&&p<1){const px=-140+280*C(p);X.globalAlpha=C(a);X.save();X.translate(px,40);X.rotate(.6);rr(-10,-130,20,130,8,'#1d3557',0);rr(-10,-20,20,26,4,'#c0c7d1',0);X.restore()}
 X.restore()}
const DADX=mkChar({shirt:0x2e7d32,pants:0x2b2d42,hair:0x15100c,style:'side',skin:0xc68a5e,shoes:0x8d5a3b});addBeard(DADX,0x15100c);
const NOA=mkChar({shirt:0xd62839,pants:0xd62839,hair:0xe07a2b,style:'spiky',skin:0xf3cfb3,shoes:0xffffff});
