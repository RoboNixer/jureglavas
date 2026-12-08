// ===== 3D kit v23 (2026-12-05 20:00 'In this town' #11: forget something = your ROOF lights up in Christmas bulbs and tells the whole street) =====
// bulbSign(wp,text,o)  marquee bulb lettering anchored at world point wp=[x,y,z], billboarded toward the camera (call AFTER cam3, it is 2D):
//                      o = {u: letter height in world units (1.3), on: 0..1 (flicker-off when falling), col:'#ffd23f', board:1, t, blink:0..1, ph}
//                      size follows the camera distance, so it reads right in a top-down drone shot and in a low street shot
// roofTop(sd,z)        world point just above a street house roof (uses HOUSES from lean3d.js): sd -1 left / 1 right side, z = 8,1,-6,-13,-20,-27
// roofSign(sd,z,text,o) = bulbSign(roofTop(sd,z),text,o)
// flick(r,t0)          1 -> 0 with a 0.6 s electric flicker starting at t0 (sign switching off)
// swimGear(c,{goggles,arm,ring})  goggles on the forehead, orange armbands, yellow/red swim ring around the waist (per character, toggled per shot; begin3d hides nothing on the char, so pass 0 to hide)
// Cast: DAD11 (ginger side hair + ginger beard, navy jumper), MUM11 (long chestnut hair, coral coat), NINA (kid, black pony, teal swimsuit top + swim gear), KOS (Mr Kos: white side hair, glasses, red Christmas jumper)
const BTX={};
function bulbPts(text){if(BTX[text])return BTX[text];const H=64,cv=document.createElement('canvas'),g0=cv.getContext('2d');g0.font="900 52px Inter, 'Inter Display', sans-serif";
 const W=Math.ceil(g0.measureText(text).width)+24;cv.width=W;cv.height=H;const g=cv.getContext('2d');g.fillStyle='#fff';g.font="900 52px Inter, 'Inter Display', sans-serif";g.textAlign='center';g.textBaseline='middle';g.fillText(text,W/2,H/2+3);
 const d=g.getImageData(0,0,W,H).data,pts=[],st=6;for(let y=3;y<H;y+=st)for(let x=3;x<W;x+=st){if(d[(y*W+x)*4+3]>110)pts.push([(x-W/2)/H,(y-H/2)/H])}return BTX[text]={pts,w:W/H,st:st/H}}
function bulbSign(wp,text,o={}){const on=o.on==null?1:C(o.on);if(on<=0.01)return;const u=o.u||1.3,col=o.col||'#ffd23f',t=o.t||0;
 const A=new THREE.Vector3(...wp),R=new THREE.Vector3().setFromMatrixColumn(CAM.matrixWorld,0).normalize(),B=A.clone().add(R.multiplyScalar(u));
 const a=A.clone().project(CAM),b=B.clone().project(CAM);if(a.z>1||a.z<-1)return;const sx=(a.x+1)/2*1080,sy=(1-a.y)/2*1920;let k=Math.hypot((b.x-a.x)/2*1080,(b.y-a.y)/2*1920);if(k<6)return;
 k=Math.min(k,(o.maxH||110)/1);const P0=bulbPts(text);let h=k,w=P0.w*k;const mw=o.maxW||700;if(w>mw){k*=mw/w;h=k;w=mw}if(!o.clamp&&(sy-h*.6<275||sy>1560||sx<120||sx>960))return;UI();X.save();X.translate(C(sx,150+w/2>930?540:150+w/2,Math.max(150+w/2,930-w/2)),Math.max(sy-h*.5,(o.minY||330)+h*.7));
 if(o.board!==0){X.globalAlpha=.55*on;rr(-w/2-h*.18,-h*.62,w+h*.36,h*1.24,h*.2,'#140d1c',0);X.globalAlpha=on;X.strokeStyle=col;X.lineWidth=Math.max(1.5,h*.035);X.beginPath();X.roundRect?X.roundRect(-w/2-h*.18,-h*.62,w+h*.36,h*1.24,h*.2):X.rect(-w/2-h*.18,-h*.62,w+h*.36,h*1.24);X.stroke()}
 // glow halo
 X.globalCompositeOperation='lighter';const gr=X.createRadialGradient(0,0,h*.2,0,0,w*.7);gr.addColorStop(0,col+'55');gr.addColorStop(1,col+'00');X.globalAlpha=on*(.7+.3*Math.sin(t*6+(o.ph||0)));X.fillStyle=gr;X.fillRect(-w*.8,-h*1.6,w*1.6,h*3.2);
 const r=Math.max(1.1,P0.st*k*.42);P0.pts.forEach(([px,py],i)=>{const bl=o.blink?((Math.sin(t*9+i*.7+(o.ph||0))>.2)?1:.45):1;X.globalAlpha=on*bl*.35;X.fillStyle=col;X.beginPath();X.arc(px*k,py*k,r*2.1,0,7);X.fill();X.globalAlpha=on*bl;X.fillStyle='#fffbe8';X.beginPath();X.arc(px*k,py*k,r,0,7);X.fill()});
 X.globalCompositeOperation='source-over';X.restore()}
function roofTop(sd,z){const hs=houseAt(sd,z);if(!hs)return[OX+sd*9.2,7,z];const bb=new THREE.Box3().setFromObject(hs),c=bb.getCenter(new THREE.Vector3()),hw=(bb.max.x-bb.min.x)/2;return[c.x-sd*hw*.55,bb.max.y-.6,c.z]}
function roofSign(sd,z,text,o={}){bulbSign(roofTop(sd,z),text,o)}
function flick(r,t0){if(r<t0)return 1;const q=r-t0;if(q>.6)return 0;return(Math.sin(q*90)>0?1:.15)*(1-q/.6*.6)}
function swimGear(c,o={}){if(!c.sw){c.sw={};const gg=new THREE.Group();c.hd.add(gg);box(.18,.12,.06,0x2ec4b6,-.12,.5,.27,gg,false);box(.18,.12,.06,0x2ec4b6,.12,.5,.27,gg,false);box(.6,.05,.5,0x1a1a1a,0,.5,0,gg,false);c.sw.g=gg;
  const band=arm=>{const m=new THREE.Mesh(new THREE.TorusGeometry(.13,.07,6,12),ML(0xff7a1a));m.rotation.x=Math.PI/2;m.position.set(0,-.36,0);arm.add(m);return m};c.sw.a=[band(c.AL),band(c.AR)];
  const ring=new THREE.Group();c.body.add(ring);for(let i=0;i<8;i++){const m=new THREE.Mesh(new THREE.TorusGeometry(.5,.15,6,8,Math.PI/4+.02),ML(i%2?0xffffff:0xff3b3b));m.rotation.set(Math.PI/2,0,i*Math.PI/4);ring.add(m)}ring.position.y=.92;c.sw.r=ring}
 c.sw.g.visible=o.goggles!==0;c.sw.a.forEach(m=>m.visible=o.arm!==0);c.sw.r.visible=o.ring!==0}
const DAD11=mkChar({shirt:0x22305a,pants:0x3a3f4a,hair:0xc4622d,style:'side',skin:0xf3cfb0,shoes:0x2a1d14});addBeard(DAD11,0xc4622d);
const MUM11=mkChar({shirt:0xff7f6e,pants:0x2c3e50,skin:0xb9825c,shoes:0x6b3a2a});addLong(MUM11,0x5a2e1a);
const NINA=mkChar({shirt:0x16b3a5,pants:0x16b3a5,skin:0xe8b896,hair:0x111111,style:'pony',tiec:0xffd23f,shoes:0xffd23f});
const KOS=mkChar({shirt:0xc0392b,pants:0x4a4f5a,hair:0xf2f2f2,style:'bald',glasses:1,mus:1,skin:0xf0c8a0,shoes:0x3a2814});(function(c){for(let i=-2;i<=2;i++)box(.08,.08,.02,0xffffff,i*.12,1.3,.18,c.body,false);box(.5,.06,.02,0x1e8449,0,1.18,.18,c.body,false)})(KOS);
