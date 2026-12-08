// ===== 3D kit v31 (2026-12-08 20:00 'In this town' #17): forget something = you turn GREY like an old photo. Until you do it =====
// greyObj(g,k)      desaturate every mesh colour inside a group (k 0..1, keeps brightness = black-and-white photo look); works on REX, pigeons, props
// greyify(c,k)      greyObj on a character + swaps its face texture to a grey skin when k>.5 (call BEFORE P()). begin3d resets everything greyed.
// colourBurst(xy,p) 2D rainbow ring + colour flecks bursting from a screen point (the moment the colour comes back)
// photoEdge(a)      2D old-photo look for a shot: sepia-grey vignette + grain + 2 scratches (a 0..1)
// cast MUM20 (black curly hair, mustard coat), LUKA (teen, teal hoodie, side hair, headphones), MIRA (kid, purple coat, pony with yellow tie)
const GREYED=new Set();
function greyObj(g,k){k=C(k);if(k>0)GREYED.add(g);g.traverse(m=>{if(!m.isMesh)return;(Array.isArray(m.material)?m.material:[m.material]).forEach(mt=>{if(!mt||!mt.color)return;
 if(!mt.userData.oc)mt.userData.oc=mt.color.clone();const o=mt.userData.oc,l=(o.r*.3+o.g*.59+o.b*.11)*.92;mt.color.setRGB(o.r+(l-o.r)*k,o.g+(l-o.g)*k,o.b+(l-o.b)*k)})})}
function greyHex(h){const r=parseInt(h.slice(1,3),16),g=parseInt(h.slice(3,5),16),b=parseInt(h.slice(5,7),16),l=Math.round((r*.3+g*.59+b*.11)*.92);return '#'+[l,l,l].map(v=>v.toString(16).padStart(2,'0')).join('')}
function greyify(c,k){greyObj(c.g,k);if(!c._skc0)c._skc0=c.skc;const key=k>.5?'g':'c';if(c._gk!==key){c._gk=key;c.skc=key=='g'?greyHex(c._skc0):c._skc0;c.tex={}}}
const _b3g=begin3d;begin3d=function(s,o){GREYED.forEach(g=>greyObj(g,0));GREYED.clear();CHARS.forEach(c=>{if(c._gk=='g'){c._gk='c';c.skc=c._skc0;c.tex={}}});return _b3g(s,o)};
function colourBurst(xy,p){if(p<=0||p>=1)return;UI();const[x,y]=xy,cols=['#ff5a5f','#ffb400','#ffe14d','#3ddc84','#29b6f6','#7e57c2','#ff6fb5'];X.save();
 const k=eo(p);X.globalAlpha=1-C((p-.55)/.45);X.lineWidth=18*(1-k)+4;cols.forEach((c,i)=>{X.strokeStyle=c;X.beginPath();X.arc(x,y,60+k*(260+i*26),0,7);X.stroke()});
 for(let i=0;i<36;i++){const a=i*2.4,d=40+k*(200+(i*37)%180);circ(x+Math.cos(a)*d,y+Math.sin(a)*d*.9,12*(1-k)+4,cols[i%7],0)}X.restore()}
function photoEdge(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;const g=X.createRadialGradient(540,960,420,540,960,1150);g.addColorStop(0,'rgba(60,55,50,0)');g.addColorStop(1,'rgba(40,36,32,.55)');X.fillStyle=g;X.fillRect(0,0,1080,1920);
 const f=Math.floor((window._ft||0)*12);for(let i=0;i<260;i++){const h=Math.sin(i*91.7+f*13.1)*43758.5;const r=h-Math.floor(h);const x=(r*1080*7.3)%1080,y=(r*1920*3.1)%1920;X.fillStyle=i%2?'rgba(255,255,255,.10)':'rgba(0,0,0,.12)';X.fillRect(x,y,3,3)}
 X.strokeStyle='rgba(255,255,255,.16)';X.lineWidth=2;[[230+f%7*9,0],[790-f%5*11,0]].forEach(([x])=>{X.beginPath();X.moveTo(x,0);X.lineTo(x+14,1920);X.stroke()});X.restore()}
const MUM20=mkChar({shirt:0xe0a526,pants:0x2b2f3a,skin:0x8d5a3b,shoes:0x5a2d1f});addCurly(MUM20,0x16110d);
const LUKA=mkChar({shirt:0x13a89e,pants:0x2c3e50,hood:1,hair:0x6b3e1f,style:'side',skin:0xf1c6a5,shoes:0xf2f2f2});
(function(){const H=new THREE.Group();box(.62,.06,.12,0x222222,0,.72,0,H,false);box(.08,.2,.18,0xff5a5f,-.31,.42,0,H,false);box(.08,.2,.18,0xff5a5f,.31,.42,0,H,false);LUKA.hd.add(H)})();
const MIRA=mkChar({shirt:0x8e44ad,pants:0x34495e,hair:0x2a1a10,style:'pony',tiec:0xffd23f,skin:0xc68a5e,shoes:0xff6fb5});
