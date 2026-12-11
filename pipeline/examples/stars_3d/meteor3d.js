// ===== kit v42 (2026-12-11 08:00 REMINDER OF THE DAY, first 3D reminder of the day: Geminid shooting stars) =====
// meteors(t,{rate,seed,rad,len,sky}) = a meteor SHOWER in the 3D night sky: streaks fly away from a radiant point (world coords),
//   projected through CAM every frame, so they move correctly with any camera move (crane, tilt, orbit). Draw AFTER cam3/finish3.
// BLANKETS (6 tartan picnic blankets) + blanketAt(i,x,z,ry) ; lie(c,o) = P() a character lying on its back, face up (o.ry = heading of the feet->head line)
// zzz(wp,t,o) = rising 'Z z z' from any world point (window, sleeping kid) ; wishTxt() ; cast DAD42 (purple jumper, glasses), KID42 (orange coat, green tie pony)
function _proj(x,y,z){const v=new THREE.Vector3(x,y,z);CAM.updateMatrixWorld();v.project(CAM);return{x:(v.x+1)*540,y:(1-v.y)*960,ok:v.z>-1&&v.z<1}}
function meteors(t,o={}){const fz=o.dz||1,rate=o.rate||2.2,seed=o.seed||42,R=o.rad||[808,46,-70],len=o.len||9,dur=o.dur||.75;
 UI();X.save();X.globalCompositeOperation='lighter';X.lineCap='round';
 const i0=Math.floor((t-dur)*rate)-1,i1=Math.floor(t*rate)+1;
 for(let i=i0;i<=i1;i++){if(i<0)continue;const ts=(i+rnd(i*7+seed))/rate,a=(t-ts)/dur;if(a<0||a>1)continue;
  const ang=rnd(i*3+seed)*Math.PI*2,el=.15+rnd(i*5+seed)*.7,sp=14+rnd(i*11+seed)*18;
  const d=[Math.cos(ang)*Math.cos(el),-Math.abs(Math.sin(el))*.55-.15,(Math.sin(ang)*Math.cos(el)*.6+.35)*fz];
  const s0=sp*.6,hd=s0+a*len*1.4,tl=Math.max(s0,hd-len*(.4+.6*Math.min(1,a*3)));
  const H=_proj(R[0]+d[0]*hd,R[1]+d[1]*hd,R[2]+d[2]*hd),T=_proj(R[0]+d[0]*tl,R[1]+d[1]*tl,R[2]+d[2]*tl);
  if(!H.ok||!T.ok)continue;const fade=Math.sin(Math.PI*Math.min(1,a*1.1)),big=rnd(i*13+seed)>.82?1.8:1;
  const g=X.createLinearGradient(T.x,T.y,H.x,H.y);g.addColorStop(0,'rgba(120,170,255,0)');g.addColorStop(.7,`rgba(170,210,255,${.55*fade})`);g.addColorStop(1,`rgba(255,255,255,${fade})`);
  X.strokeStyle=g;X.lineWidth=5*big;X.beginPath();X.moveTo(T.x,T.y);X.lineTo(H.x,H.y);X.stroke();X.lineWidth=14*big;X.globalAlpha=.25;X.stroke();X.globalAlpha=1;
  const gl=X.createRadialGradient(H.x,H.y,0,H.x,H.y,26*big);gl.addColorStop(0,`rgba(255,255,255,${fade})`);gl.addColorStop(1,'rgba(150,200,255,0)');X.fillStyle=gl;X.beginPath();X.arc(H.x,H.y,26*big,0,7);X.fill()}
 X.restore()}
const BLANKETS=[];
(function(){const cols=[['#c0392b','#f5d0a9'],['#2e86c1','#f4f1de'],['#27ae60','#f6e58d'],['#8e44ad','#f8c291'],['#d35400','#ffeaa7'],['#16a085','#fab1a0']];
 cols.forEach(([ca,cb])=>{const m=new THREE.MeshLambertMaterial({map:ctex(128,128,(g)=>{g.fillStyle=ca;g.fillRect(0,0,128,128);g.fillStyle=cb;g.globalAlpha=.55;for(let k=0;k<128;k+=32){g.fillRect(k,0,12,128);g.fillRect(0,k,128,12)}g.globalAlpha=1;g.fillStyle='rgba(0,0,0,.18)';for(let k=16;k<128;k+=32){g.fillRect(k,0,4,128);g.fillRect(0,k,128,4)}})});
  const b=box(1.3,.05,2.3,m,0,0,0,SC,false);b.visible=false;BLANKETS.push(b);PHONES.push(b)})})();
function blanketAt(i,x,z,ry=0){const b=BLANKETS[i];b.visible=true;b.position.set(x,.2,z);b.rotation.set(0,ry,0)}
function lie(c,o){P(c,Object.assign({},o,{ry:0}));c.g.rotation.order='YXZ';c.g.rotation.set(-Math.PI/2,o.ry||0,0);c.g.position.y=(o.y||.2)+.17;
 // feet at (x,z); body extends along -z rotated by ry
 }
function zzz(wp,t,o={}){const p=_proj(wp[0],wp[1],wp[2]);if(!p.ok)return;UI();X.save();const a=o.a??1;
 for(let k=0;k<3;k++){const f=((t*.55+k/3)%1);X.globalAlpha=a*Math.sin(Math.PI*f);txt(k%2?'z':'Z',p.x+f*70+Math.sin(t*3+k)*10,p.y-f*170,(o.sz||70)*(.6+f*.6),'#ffffff',10,'900 ')}X.restore()}
const DAD42=mkChar({shirt:0x6c4fa3,pants:0x2d3436,hair:0x2b1d14,style:'side',stubble:1,glasses:1,skin:0xc68a5e,shoes:0x3d2b1f});
const KID42=mkChar({shirt:0xf39c12,pants:0x34495e,hair:0x161616,style:'pony',tiec:0x2ecc71,skin:0xc68a5e,shoes:0xe84393});
// clean starry night sky (no city-window texture) for sky shots: skyStars() after townLight(...,'night')
const SKYSTAR=ctex(1024,512,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#070b24');gr.addColorStop(.55,'#141a4a');gr.addColorStop(1,'#33306a');g.fillStyle=gr;g.fillRect(0,0,w,h);
 const mw=g.createLinearGradient(0,h,w,0);mw.addColorStop(.3,'rgba(160,140,255,0)');mw.addColorStop(.5,'rgba(190,170,255,.16)');mw.addColorStop(.7,'rgba(160,140,255,0)');g.fillStyle=mw;g.fillRect(0,0,w,h);
 for(let i=0;i<520;i++){const x=rnd(i*3)*w,y=rnd(i*3+1)*h*.92,r=rnd(i*3+2)<.93?1.1:2.4;g.fillStyle=`rgba(255,255,${220+rnd(i)*35|0},${.5+rnd(i+9)*.5})`;g.beginPath();g.arc(x,y,r,0,7);g.fill()}});
function skyStars(){TSKY.material.map=SKYSTAR;TSKY.material.needsUpdate=true;SC.background=new THREE.Color(0x070b24)}
