// Kit v38 hall3d.js (2026-12-10 14:00 HALF-HALF): FRONT HALLWAY set at x=1700 (SETS.hall).
// Red front door with glass pane, letterbox + Christmas wreath, garland with blinking bulbs over the door, side window (day/rain/night sky),
// coat-hook rail with 4 hanging coats, wooden bench + shoe rack, staircase with banister on the left, radiator, mirror, umbrella stand, key bowl, plant.
// hallMood(k,t) k='grey'|'gold'|'night'; hallClock('7:30'|'8:30'|'21:00'|null).
// XJ = folded red Christmas jumper prop (white tree + bobble); xjAt(x,y,z,ry) / xjHand(c,side).
// PILE = 9 hall items (coats, school bags, shoes, a scarf) that land on the bench one by one: pileOn(k 0..1, t, {dig}) (dig = top items jump and fly about).
// xjumper(c) adds a knitted tree + blinking lights to any mkChar body (use on a second copy of a character, e.g. IVYX vs IVYG uniform).
// Cast: MUMJ (deep-brown skin, black curls, teal cardigan), IVYG (kid, grey school jumper, dark ponytail) / IVYX (same kid, red Christmas jumper).
const HALL=new THREE.Group();HALL.position.x=1700;SC.add(HALL);SETS.hall=[HALL,1700];
const HX0=1700,BENCH={x:1702.05,y:.47,z:-2.55};let HSKY={},HRAIN,HCLK={},HBULBS=[],HLAMP;
(function(){const G=HALL;
 const tile=ctex(256,256,(c)=>{for(let i=0;i<4;i++)for(let j=0;j<4;j++){c.fillStyle=(i+j)%2?'#2d3a4a':'#ece4d4';c.fillRect(i*64,j*64,64,64)}},[6,6]);
 const f=new THREE.Mesh(new THREE.PlaneGeometry(12,12),new THREE.MeshLambertMaterial({map:tile}));f.rotation.x=-Math.PI/2;f.receiveShadow=true;G.add(f);
 const wp=ctex(256,256,(c)=>{c.fillStyle='#2f6b5e';c.fillRect(0,0,256,256);c.fillStyle='#3a7a6c';for(let i=0;i<256;i+=32)c.fillRect(i,0,12,256);c.fillStyle='rgba(255,220,150,.18)';for(let i=0;i<256;i+=64)for(let j=0;j<256;j+=64){c.beginPath();c.arc(i+22,j+32,5,0,7);c.fill()}},[8,3]);
 const WM=new THREE.MeshLambertMaterial({map:wp});box(12,6,.3,WM,0,3,-3.15,G);box(.3,6,12,WM,-4.2,3,0,G);box(.3,6,12,WM,4.2,3,0,G);
 box(12,1.1,.06,0xf3efe6,0,.55,-2.98,G,false);box(12,.08,.1,0xffffff,0,1.12,-2.97,G,false);box(12,.18,.08,0xffffff,0,.09,-2.96,G,false);
 // front door
 box(1.62,2.86,.14,0xffffff,.3,1.43,-2.95,G);const DR=0xb3202a;box(1.3,2.62,.1,DR,.3,1.31,-2.88,G);
 box(.5,.62,.02,MB(0xcfe6f2),.3,2.05,-2.82,G,false);box(.5,.04,.03,0xffffff,.3,2.05,-2.81,G,false);box(.04,.62,.03,0xffffff,.3,2.05,-2.81,G,false);
 [[-.27,.65],[.27,.65],[-.27,1.25],[.27,1.25]].forEach(([a,b])=>box(.42,.42,.02,0x9a1b23,.3+a,b,-2.82,G,false));
 box(.4,.08,.03,0xd4af37,.3,1.0,-2.81,G,false);cyl(.05,.08,0xd4af37,.82,1.25,-2.8,G,10).rotation.x=Math.PI/2;
 const wr=new THREE.Mesh(new THREE.TorusGeometry(.26,.09,8,18),ML(0x1f6b3a));wr.position.set(.3,2.05,-2.76);G.add(wr);
 for(let i=0;i<8;i++){const a=i/8*Math.PI*2;box(.06,.06,.04,MB(i%2?0xe74c3c:0xf1c40f),.3+Math.cos(a)*.26,2.05+Math.sin(a)*.26,-2.7,G,false)}box(.16,.12,.05,0xc0392b,.3,1.8,-2.7,G,false);
 // garland + bulbs over the door
 for(let i=0;i<14;i++){const x=-.55+i*.13;box(.16,.12,.14,0x1e6b38,.3+x-.3,2.98+Math.sin(i*.9)*.03,-2.9,G,false)}
 for(let i=0;i<9;i++){const m=new THREE.MeshBasicMaterial({color:[0xff4d4d,0xffd23f,0x4dd2ff][i%3]});const b=box(.06,.08,.06,m,-.4+i*.15+.3-.3+.3,2.9,-2.82,G,false);HBULBS.push(b)}
 // side window left of the door (3 skies)
 const skyC=(k)=>ctex(256,320,(c)=>{const gr=c.createLinearGradient(0,0,0,320);gr.addColorStop(0,k=='gold'?'#7cc4f2':k=='night'?'#0e1a3a':'#8d99a8');gr.addColorStop(1,k=='gold'?'#ffe9c0':k=='night'?'#2a3a66':'#c6ccd4');c.fillStyle=gr;c.fillRect(0,0,256,320);
  if(k=='night'){c.fillStyle='#fff';for(let i=0;i<30;i++)c.fillRect(rnd(i)*256,rnd(i+7)*200,2,2);c.fillStyle='#fdf3c8';c.beginPath();c.arc(190,60,18,0,7);c.fill()}
  if(k=='gold'){c.fillStyle='rgba(255,236,170,.95)';c.beginPath();c.arc(60,70,26,0,7);c.fill()}
  for(let i=0;i<6;i++){const w=34+rnd(i)*30,h=70+rnd(i+3)*90,x=i*46-6;c.fillStyle=k=='gold'?'#c98f6d':k=='night'?'#1b2440':'#6f7682';c.fillRect(x,320-h,w,h);c.fillStyle=k=='night'?'#ffd77a':k=='gold'?'#ffe8b0':'#9aa3ae';for(let yy=320-h+10;yy<310;yy+=18)for(let xx=x+6;xx<x+w-8;xx+=11)if(rnd(xx*3+yy)>.5)c.fillRect(xx,yy,5,8)}
  c.fillStyle='#f4f7fb';c.fillRect(0,300,256,20)});
 ['grey','gold','night'].forEach(k=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(1.2,1.6),new THREE.MeshBasicMaterial({map:skyC(k)}));m.position.set(-1.7,2.0,-2.99);G.add(m);HSKY[k]=m});
 const rt=ctex(64,128,(c)=>{c.strokeStyle='rgba(225,235,255,.8)';c.lineWidth=2;for(let i=0;i<20;i++){const x=rnd(i)*64,y=rnd(i+5)*128;c.beginPath();c.moveTo(x,y);c.lineTo(x-3,y+16);c.stroke()}},[2,1]);
 HRAIN=new THREE.Mesh(new THREE.PlaneGeometry(1.2,1.6),new THREE.MeshBasicMaterial({map:rt,transparent:true}));HRAIN.position.set(-1.7,2.0,-2.98);G.add(HRAIN);
 box(1.38,.1,.2,0xffffff,-1.7,1.17,-2.9,G);box(1.38,.1,.14,0xffffff,-1.7,2.84,-2.93,G);box(.1,1.7,.14,0xffffff,-2.37,2.0,-2.93,G);box(.1,1.7,.14,0xffffff,-1.03,2.0,-2.93,G);box(1.2,.05,.06,0xffffff,-1.7,2.0,-2.92,G,false);
 // radiator under window
 for(let i=0;i<7;i++)box(.12,.6,.12,0xf4f4f4,-2.1+i*.135,.62,-2.85,G,false);box(1.0,.05,.14,0xe0e0e0,-1.7,.94,-2.85,G,false);
 // coat rail + 4 coats on the back wall (right)
 box(1.9,.08,.08,0x6b4a2e,2.05,2.3,-2.92,G);[[1.35,0x1f3b6b],[1.85,0xd9a441],[2.3,0x2e7d4f],[2.75,0xe07aa0]].forEach(([x,c],i)=>{box(.06,.12,.12,0xd4af37,x,2.28,-2.86,G,false);const g=new THREE.Group();g.position.set(x,2.2,-2.82);G.add(g);g.rotation.z=(i%2?-.04:.04);
  box(.46,.95,.16,c,0,-.5,0,g);box(.14,.2,.18,c,0,-.02,0,g,false);box(.12,.7,.18,c,-.27,-.42,.0,g);box(.12,.7,.18,c,.27,-.42,0,g);box(.03,.7,.17,0xffffff,0,-.52,.0,g,false)});
 // bench + shoe rack
 box(1.7,.08,.52,0x8a5a30,2.05,.45,-2.55,G);[[-.78,-.2],[.78,-.2],[-.78,.2],[.78,.2]].forEach(([a,b])=>box(.07,.44,.07,0x6b4a2e,2.05+a,.22,-2.55+b,G,false));box(1.6,.04,.44,0x6b4a2e,2.05,.12,-2.55,G,false);
 [[1.5,0xe74c3c],[1.75,0x222222],[2.25,0x3498db],[2.55,0xf1c40f]].forEach(([x,c])=>{box(.12,.1,.26,c,x,.19,-2.55,G,false);box(.12,.1,.26,c,x+.14,.19,-2.55,G,false)});
 // staircase + banister on the left
 for(let i=0;i<9;i++){box(1.2,.24,.4,0xd8c3a0,-3.45,.12+i*.24,1.0-i*.4,G);box(1.2,.03,.42,0x8a5a30,-3.45,.25+i*.24,1.0-i*.4,G,false)}
 for(let i=0;i<9;i++)box(.05,.9,.05,0xffffff,-2.88,.7+i*.24,1.0-i*.4,G,false);const ban=box(.1,.08,3.9,0x6b4a2e,-2.88,1.3+.24*4,-.6,G,false);ban.rotation.x=Math.atan2(.24,.4);
 box(.14,1.3,.14,0x6b4a2e,-2.88,.65,1.15,G);box(.2,.14,.2,0x6b4a2e,-2.88,1.36,1.15,G,false);
 // mirror, umbrella stand, key table, plant, frames, ceiling lamp
 box(.7,1.0,.05,0xd4af37,-1.7,3.4+0.0,-2.98,G,false);box(.6,.9,.02,MB(0xbcd2dd),-1.7,3.4,-2.95,G,false);
 cyl(.18,.6,0x34495e,1.0,.3,-2.6,G,12);[[.95,0xe74c3c],[1.06,0x2980b9]].forEach(([x,c])=>{box(.05,.95,.05,c,x,.75,-2.6,G,false);box(.12,.14,.05,c,x+.04,1.22,-2.6,G,false)});
 box(.7,.05,.36,0x8a5a30,3.5,.95,-2.75,G);box(.05,.9,.05,0x6b4a2e,3.22,.48,-2.62,G,false);box(.05,.9,.05,0x6b4a2e,3.78,.48,-2.62,G,false);cyl(.14,.06,0xf2f2f2,3.42,1.0,-2.75,G,12);box(.08,.03,.12,0xd4af37,3.42,1.04,-2.75,G,false);
 plant3(G,3.65,-2.4,.9);frame3(G,2.1,3.35,-2.98,0xe9a23b,0,.8,.6);frame3(G,3.2,3.2,-2.98,0x6fb3ee,0,.5,.65);frame3(G,-3.0,3.6,-2.98,0x7dc383,0,.5,.5);
 HLAMP=new THREE.Group();HLAMP.position.set(.8,6,-1.2);G.add(HLAMP);box(.02,1.6,.02,0x222222,0,-.8,0,HLAMP,false);box(.5,.3,.5,0xd9a441,0,-1.75,0,HLAMP,false);box(.26,.06,.26,MB(0xfff3c8),0,-1.92,0,HLAMP,false);
 HCLK['7:30']=clock3(G,-.85,2.75,-2.98,'7:30',0,.38);HCLK['8:30']=clock3(G,-.85,2.75,-2.98,'8:30',0,.38);HCLK['21:00']=clock3(G,-.85,2.75,-2.98,'9:00',0,.38);
})();
function hallClock(k){Object.entries(HCLK).forEach(([kk,c])=>c.visible=kk==k)}
function hallMood(k,t=0){Object.entries(HSKY).forEach(([kk,m])=>m.visible=kk==k);HRAIN.visible=k=='grey';HRAIN.material.map.offset.y=-t*1.6;
 HBULBS.forEach((b,i)=>b.material.color.setHex(Math.sin(t*4+i*1.7)>(k=='grey'?.6:-.2)?[0xff4d4d,0xffd23f,0x4dd2ff][i%3]:0x333333));
 const n=k=='night';HEMI.intensity=n?.35:k=='gold'?.95:.7;SUN.intensity=n?.25:k=='gold'?.85:.55;HEMI.color.set(n?0x8fa6ff:k=='gold'?0xfff1d8:0xdfe6f0);
 SC.background=new THREE.Color(n?0x101830:0xe9e2c8);hallClock(n?'21:00':null)}
// jumper prop
const XJ=new THREE.Group();SC.add(XJ);XJ.visible=false;(function(){box(.52,.13,.4,0xc0392b,0,.065,0,XJ);box(.5,.02,.04,0xffffff,0,.12,.14,XJ,false);box(.5,.02,.04,0xffffff,0,.12,-.14,XJ,false);
 const tr=new THREE.Group();tr.position.set(0,.135,0);XJ.add(tr);[[.22,.0],[.16,.07],[.1,.13]].forEach(([w,z])=>box(w,.01,.08,0x1e8a46,0,0,.06-z,tr,false));box(.05,.012,.05,0xf1c40f,0,0,-.11,tr,false)})();
function xjAt(x,y,z,ry=0,s=1){XJ.visible=true;XJ.position.set(x,y,z);XJ.rotation.set(0,ry,0);XJ.scale.set(s,s,s)}
function xjHand(c,side='R'){const v=handPos(c,side);xjAt(v.x,v.y-.1,v.z+.1,0,.9);XJ.rotation.x=-1.1}
// pile of hall stuff on the bench
const PILE=[];(function(){const items=[[.62,.16,.46,0x1f3b6b,0,.0,.0,.1],[.6,.14,.44,0x7f8c8d,.05,.15,.02,-.15],[.42,.3,.2,0x8e44ad,-.12,.3,.05,.3],[.5,.14,.4,0xd9a441,.1,.42,-.02,.2],[.26,.12,.3,0x222222,-.25,.52,.1,.6],
 [.26,.12,.3,0x222222,.22,.55,.08,-.5],[.42,.3,.2,0x16a085,.05,.62,-.05,-.25],[.6,.06,.12,0xe74c3c,0,.8,.06,.9],[.5,.15,.42,0x2e7d4f,-.04,.88,0,-.1]];
 items.forEach(([w,h,d,c,x,y,z,r],i)=>{const g=new THREE.Group();SC.add(g);g.visible=false;box(w,h,d,c,0,0,0,g);if(h>=.28){box(w*.6,.05,.05,0x333333,0,h/2+.04,0,g,false);box(w*.8,.12,.02,0xffffff,0,-.02,d/2+.01,g,false)}
  PILE.push({g,x,y:y+.2,z,r})})})();
function pileOn(k,t,o={}){const n=PILE.length;PILE.forEach((p,i)=>{const a=C(k*n-i);p.g.visible=a>0;if(a<=0)return;const fall=(1-eo(a))*1.4;let dy=0,dr=0,dx=0;
 if(o.dig&&i>=n-4){const ph=t*5+i*1.3;dy=Math.max(0,Math.sin(ph))*.55;dr=Math.sin(ph)*.8;dx=Math.sin(ph*.5)*.35}
 p.g.position.set(BENCH.x+p.x+dx,BENCH.y+p.y+fall+dy,BENCH.z+p.z);p.g.rotation.set(dr*.5,p.r+dr,dr*.3);if(a<1&&a>.85)p.g.scale.set(1.05,.9,1.05);else p.g.scale.set(1,1,1)})}
function pileOff(){PILE.forEach(p=>p.g.visible=false)}
const _b3h=begin3d;begin3d=function(s,o){XJ.visible=false;pileOff();return _b3h(s,o)};
// Christmas-jumper decal on a character
function xjumper(c){const b=c.body;[[.36,1.06],[.26,1.18],[.16,1.3]].forEach(([w,y])=>box(w,.12,.03,0x1e8a46,0,y,.18,b,false));box(.07,.07,.03,0xf1c40f,0,1.4,.185,b,false);box(.58,.05,.03,0xffffff,0,.88,.18,b,false);box(.58,.05,.03,0xffffff,0,1.48,.18,b,false);
 c.xl=[];for(let i=0;i<5;i++){const m=new THREE.MeshBasicMaterial({color:0xff4d4d});c.xl.push(box(.04,.04,.03,m,-.14+i*.07,1.02+(i%3)*.12,.2,b,false))}}
function xjBlink(c,t){(c.xl||[]).forEach((b,i)=>b.material.color.setHex(Math.sin(t*6+i*2)>0?[0xff4d4d,0xffd23f,0x4dd2ff][i%3]:0x552222))}
const MUMJ=mkChar({shirt:0x1f8a8a,pants:0x2f3640,skin:0x7a4a2c,shoes:0x6b3a20});addCurly(MUMJ,0x111111);
const IVYG=mkChar({shirt:0x8c939d,pants:0x1f2a44,hair:0x2a1810,style:'pony',tiec:0xc0392b,skin:0x7a4a2c,shoes:0x222222});
const IVYX=mkChar({shirt:0xc0392b,pants:0x1f2a44,hair:0x2a1810,style:'pony',tiec:0x1e8a46,skin:0x7a4a2c,shoes:0x222222});xjumper(IVYX);
