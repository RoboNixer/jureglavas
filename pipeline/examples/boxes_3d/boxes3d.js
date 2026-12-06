// ===== 3D kit v25 (2026-12-06 19:00 LIFE 'box mountain'): CARDBOARD BOX MOUNTAIN in the HOME set + parcel/remote/cushion props + night window + cast DAD13/MIA13 =====
// boxPile(n,{t,wob})  shows the first n boxes of a ~200-box parcel mountain that buries the living zone (sofa included). Boxes are built bottom-up,
//   so a small n = a few boxes on the rug, n=BOXN = floor-to-3 m mountain. pileTop(x,z,n) = height of the pile at a WORLD x,z (to stand someone on it).
// PARCEL (hand-held taped parcel, pinTo it), REMOTE3 (TV remote), CUSH3 (loose sofa cushion you can lift), FLATS (stack of flattened boxes, .n 0..6),
// STOMPB (a box that squashes flat: STOMPB.scale.y), RECY sticker on the blue wheelie bin BINS[1] (upside3d), homeNight(t) = night window + lamp mood.
// Cast: DAD13 (ginger slick hair + beard, glasses, green jumper), MIA13 (dark ponytail, yellow hoodie, brown skin).
const BOXG=new THREE.Group();HOME.add(BOXG);
const cardTex=(lab)=>ctex(128,128,(c)=>{c.fillStyle='#c8955a';c.fillRect(0,0,128,128);c.fillStyle='#b9854c';for(let i=0;i<14;i++)c.fillRect(0,i*9+3,128,2);
 c.fillStyle='rgba(230,214,170,.9)';c.fillRect(54,0,20,128);if(lab==1){c.fillStyle='#fff';c.fillRect(14,70,40,30);c.fillStyle='#333';for(let i=0;i<4;i++)c.fillRect(18,74+i*6,32-i*5,3)}
 if(lab==2){c.strokeStyle='#7a4a1c';c.lineWidth=5;c.beginPath();c.moveTo(80,92);c.lineTo(96,76);c.lineTo(112,92);c.moveTo(96,76);c.lineTo(96,112);c.stroke()}
 if(lab==3){c.fillStyle='#d23b3b';c.fillRect(78,20,40,16);c.fillStyle='#fff';c.font='900 11px Inter';c.fillText('FRAGILE',80,32)}});
const BOXM=[0,1,2,3].map(k=>new THREE.MeshLambertMaterial({map:cardTex(k)}));const BOXUG=new THREE.BoxGeometry(1,1,1);
const PILE=[];let BOXN=0;
(function(){const cells=[];for(let x=-5.3;x<=1.1;x+=.62)for(let z=-3.5;z<=1.3;z+=.62)cells.push([x,z]);
 const tgt=(x,z)=>3.3*Math.exp(-((x+2.4)**2)/7-((z+1.3)**2)/4.2)-.25;
 cells.forEach(([x,z],ci)=>{let y=0,k=0;const T=tgt(x,z);while(y<T&&k<7){const w=.42+rnd(ci*13+k)*.2,h=.3+rnd(ci*7+k*3)*.22,d=.42+rnd(ci*5+k*11)*.2;
  const m=new THREE.Mesh(BOXUG,BOXM[(ci+k)%4]);m.scale.set(w,h,d);m.position.set(x+(rnd(ci+k*17)-.5)*.12,y+h/2,z+(rnd(ci*3+k)-.5)*.12);m.rotation.y=(rnd(ci*9+k)-.5)*.5;m.castShadow=true;m.receiveShadow=true;
  m.userData={y0:y,ph:rnd(ci+k)*6};BOXG.add(m);PILE.push(m);y+=h;k++}});
 PILE.sort((a,b)=>a.userData.y0-b.userData.y0||((a.position.x+2.4)**2+(a.position.z+1.3)**2)-((b.position.x+2.4)**2+(b.position.z+1.3)**2));BOXN=PILE.length})();
function boxPile(n,o={}){const t=o.t||0;PILE.forEach((m,i)=>{m.visible=i<n;if(o.wob&&m.visible)m.rotation.z=Math.sin(t*3+m.userData.ph)*.012*m.userData.y0})}
function pileTop(x,z,n=BOXN){let h=0;for(let i=0;i<Math.min(n,PILE.length);i++){const m=PILE[i];if(Math.abs(m.position.x+500-x)<m.scale.x*.6&&Math.abs(m.position.z-z)<m.scale.z*.6)h=Math.max(h,m.position.y+m.scale.y/2)}return h}
const PARCEL=new THREE.Group();SC.add(PARCEL);(function(){const m=new THREE.Mesh(BOXUG,BOXM[1]);m.scale.set(.5,.36,.4);PARCEL.add(m)})();
const REMOTE3=new THREE.Group();SC.add(REMOTE3);box(.07,.03,.24,0x222428,0,0,0,REMOTE3);box(.03,.012,.03,0xe74c3c,0,.02,-.08,REMOTE3,false);for(let i=0;i<6;i++)box(.016,.01,.016,0xbfc5cc,-.016+(i%2)*.032,.02,-.02+Math.floor(i/2)*.04,REMOTE3,false);
const CUSH3=new THREE.Group();SC.add(CUSH3);box(.58,.46,.18,0x2e8b8b,0,0,0,CUSH3);
const FLATS=new THREE.Group();SC.add(FLATS);FLATS.sl=[];for(let i=0;i<6;i++){const m=new THREE.Mesh(BOXUG,BOXM[i%4]);m.scale.set(.9,.03,.7);m.position.set((rnd(i)-.5)*.08,i*.032,(rnd(i+3)-.5)*.08);m.rotation.y=(rnd(i+5)-.5)*.2;FLATS.add(m);FLATS.sl.push(m)}
const STOMPB=new THREE.Group();SC.add(STOMPB);(function(){const m=new THREE.Mesh(BOXUG,BOXM[2]);m.scale.set(.6,.45,.5);m.position.y=.225;STOMPB.add(m)})();
const RECY=new THREE.Mesh(new THREE.PlaneGeometry(.42,.42),label('♻️',128,128,'#1f5fa8','#ffffff',96,1));BINS[1].add(RECY);RECY.position.set(0,.62,.33);
// night window over the home window: deep-blue sky, moon, lit flats
const NSKYH=new THREE.Mesh(new THREE.PlaneGeometry(3.4,2.4),new THREE.MeshBasicMaterial({map:ctex(512,384,(c)=>{const g=c.createLinearGradient(0,0,0,384);g.addColorStop(0,'#0e1838');g.addColorStop(1,'#33406e');c.fillStyle=g;c.fillRect(0,0,512,384);
 c.fillStyle='#fff';for(let i=0;i<40;i++)c.fillRect(rnd(i)*512,rnd(i+9)*200,2,2);c.fillStyle='#fdf3c4';c.beginPath();c.arc(410,80,30,0,7);c.fill();
 for(let i=0;i<10;i++){const w=36+rnd(i)*40,h=80+rnd(i+3)*150,x=i*54-8;c.fillStyle='#1c2240';c.fillRect(x,384-h,w,h);c.fillStyle='#ffd97a';for(let yy=384-h+10;yy<370;yy+=20)for(let xx=x+6;xx<x+w-8;xx+=12)if(rnd(xx*3+yy)>.6)c.fillRect(xx,yy,6,9)}})}));
NSKYH.position.set(-2.5,3.25,-3.85);HOME.add(NSKYH);NSKYH.visible=false;
function homeNight(t){homeMood('grey',t);HOMERAIN.visible=false;NSKYH.visible=true;HEMI.color.set(0x8a9ad0);HEMI.intensity=.55;SUN.color.set(0xffc27a);SUN.intensity=.55;SC.background=new THREE.Color(0x1a2040)}
const _b3dx=begin3d;begin3d=function(s,o){[PARCEL,REMOTE3,CUSH3,FLATS,STOMPB].forEach(p=>p.visible=false);NSKYH.visible=false;boxPile(0);return _b3dx(s,o)};
const DAD13=mkChar({shirt:0x2f7d5b,pants:0x3a3f52,hair:0xc4622d,style:'slick',glasses:1,skin:0xf3cba5,shoes:0x5a3d24});addBeard(DAD13,0xc4622d);
const MIA13=mkChar({shirt:0xffc83d,pants:0x5b4b8a,hood:1,hair:0x1e130c,style:'pony',tiec:0x00bcd4,skin:0xb07a4f,shoes:0xff6b9a,phoneCol:0x25d366});
