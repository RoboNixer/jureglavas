// ===== 3D kit v27 (2026-12-07 20:00 'In this town' #15): forget something = your HAIR / BEARD grows. And grows. Until you do it =====
// mkRope(col,w,h,n)  a rope of n flat box segments (w wide, h thick, 0.22 long each, max length n*.22); hidden by begin3d
// ropeAlong(R,pts,len,o)  lays the rope along a world polyline [[x,y,z],...] up to arc length len (rest hidden); o.t+o.sway = S-wiggle on the ground part
// hairTrail(c,R,len,o)  rope from the chin (o.anchor:'chin', beard) or the back of the head ('back', hair) down to the ground, then trailing len units BEHIND the character with a wave
// ropeLen(R) = laid length (for gags); HAIRCOL = ready colours
const SEG3=.22,HAIRCOL={white:0xf2f2f2,red:0xc0392b,grey:0x8a8a8a,black:0x1a1a1a,brown:0x6b4a2e};
function mkRope(col,w=.34,h=.07,n=90){const g=new THREE.Group();SC.add(g);const geo=new THREE.BoxGeometry(w,h,SEG3*1.18),m=ML(col),segs=[];
 for(let i=0;i<n;i++){const s=new THREE.Mesh(geo,m);s.visible=false;g.add(s);segs.push(s)}
 // little hair tuft at the tip
 const tip=new THREE.Mesh(new THREE.ConeGeometry(w*.6,.3,5),m);tip.rotation.x=Math.PI/2;const tg=new THREE.Group();tg.add(tip);g.add(tg);
 g.userData={segs,tg,w};g.visible=false;PHONES.push(g);return g}
function ropeAlong(R,pts,len,o={}){const u=R.userData;R.visible=true;R.position.set(0,0,0);const t=o.t||0,sw=o.sway??0;
 // cumulative lengths
 const cum=[0];for(let i=1;i<pts.length;i++){const a=pts[i-1],b=pts[i];cum.push(cum[i-1]+Math.hypot(b[0]-a[0],b[1]-a[1],b[2]-a[2]))}
 const at=s=>{let i=1;while(i<pts.length-1&&cum[i]<s)i++;const a=pts[i-1],b=pts[i],L=cum[i]-cum[i-1]||1,k=C((s-cum[i-1])/L);return[lerp(a[0],b[0],k),lerp(a[1],b[1],k),lerp(a[2],b[2],k),(b[0]-a[0])/L,(b[2]-a[2])/L]};
 const tot=Math.min(len,cum[cum.length-1]),g0=o.ground||0;let last=null;
 u.segs.forEach((s,i)=>{const s0=i*SEG3,s1=s0+SEG3;if(s1>tot+SEG3*.5||tot<=.05){s.visible=false;return}
  const A=at(s0),B=at(Math.min(s1,tot));const wig=s0>g0?Math.sin(s0*.9-t*3)*sw*C((s0-g0)/1.2):0;
  // wiggle sideways (perpendicular to the path in xz)
  const px=-A[4],pz=A[3];A[0]+=px*wig;A[2]+=pz*wig;const wig2=s1>g0?Math.sin(s1*.9-t*3)*sw*C((s1-g0)/1.2):0;B[0]+=-B[4]*wig2;B[2]+=B[3]*wig2;
  s.visible=true;s.position.set((A[0]+B[0])/2,(A[1]+B[1])/2,(A[2]+B[2])/2);if(Math.abs(B[0]-A[0])+Math.abs(B[2]-A[2])<1e-4)B[2]+=.001;s.lookAt(B[0],B[1],B[2]);last=B});
 if(last&&tot>.05){u.tg.visible=true;u.tg.position.set(last[0],last[1],last[2]);const P2=at(Math.max(0,tot-.05));u.tg.lookAt(last[0]+(last[0]-P2[0])*5,last[1],last[2]+(last[2]-P2[2])*5)}else u.tg.visible=false;
 R.userData.len=tot;return tot}
function ropeLen(R){return R.userData.len||0}
function hairTrail(c,R,len,o={}){const ry=c.g.rotation.y,fx=Math.sin(ry),fz=Math.cos(ry),back=o.anchor=='back';
 const a=new THREE.Vector3(0,back?.44:.08,back?-.27:.25);c.hd.localToWorld(a);const sd=o.side||0;
 const pts=[[a.x,a.y,a.z]];
 if(back){pts.push([a.x-fx*.14,a.y*.55,a.z-fz*.14]);pts.push([a.x-fx*.3,.04,a.z-fz*.3])}
 else{pts.push([a.x+fx*.16,a.y*.5,a.z+fz*.16]);pts.push([a.x+fx*.22+fz*sd,.04,a.z+fz*.22-fx*sd])}
 const L0=Math.hypot(pts[1][0]-pts[0][0],pts[1][1]-pts[0][1],pts[1][2]-pts[0][2])+Math.hypot(pts[2][0]-pts[1][0],pts[2][1]-pts[1][1],pts[2][2]-pts[1][2]);
 const e=pts[2],n=16,LL=Math.max(len,.01)+.6;for(let i=1;i<=n;i++){const d=i/n*LL;pts.push([e[0]-fx*d,.04,e[2]-fz*d])}
 return ropeAlong(R,pts,Math.max(0,L0+len),{t:o.t,sway:o.sway??.3,ground:L0})}
