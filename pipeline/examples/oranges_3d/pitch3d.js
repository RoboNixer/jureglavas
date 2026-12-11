// ---------- HALF-TIME KIT v44 (2026-12-11 22:00 REMINDER FOR TOMORROW 'Forgot it Friday: one orange'). Reusable in the TOWN set (OX=800).
// PITCH: kids' football pitch behind the east row of houses (TOWN local centre x=22, z=-6, long axis along z, 14 x 22): striped turf + white lines,
//   two goals with nets (z=PZ±11), corner flags, low green railing, dugout bench + shelter (east touchline), red/white CLUBHOUSE 'FC SNOWBALLS',
//   snack table on the west touchline at the halfway line (PITCH_TABLE), a row of pines + snowy hills beyond.  World centre = [PX, 0, PZ].
// TEAM44: 10 kids in red kits (white shorts, mixed skin/hair, goalkeeper in green) + teamAt(t,o) poses them as a crowd round a point (o.cx,o.cz,o.r, o.hold=1 gives each an orange, o.hop jumping).
// ORANGE prop: orange1At(c,on) one sad orange in the right hand (held up); ORS[i] per-kid oranges; BAGO big string bag of ~24 oranges + bagAt(c,on).
// slices(on,t) orange slices on a plate on the snack table.  Cast: MUM44 (plum puffer, blonde pony, mustard scarf), KID44 (red kit No.7, captain band, brown skin), COACH44 (navy tracksuit, cap, whistle, belly).
const PX=800+22,PZ=-6;
const PITCH=new THREE.Group();TOWN.add(PITCH);PITCH.position.set(22,0,-6);
(function(G){
 const tx=ctex(512,768,(c,w,h)=>{for(let i=0;i<14;i++){c.fillStyle=i%2?'#3e9445':'#4ba652';c.fillRect(0,i*h/14,w,h/14+1)}
  c.strokeStyle='rgba(255,255,255,.95)';c.lineWidth=7;c.strokeRect(24,24,w-48,h-48);c.beginPath();c.moveTo(24,h/2);c.lineTo(w-24,h/2);c.stroke();
  c.beginPath();c.arc(w/2,h/2,62,0,7);c.stroke();c.strokeRect(w/2-120,24,240,110);c.strokeRect(w/2-120,h-134,240,110);c.strokeRect(w/2-55,24,110,45);c.strokeRect(w/2-55,h-69,110,45);
  c.fillStyle='#fff';c.beginPath();c.arc(w/2,h/2,7,0,7);c.fill()});
 const turf=new THREE.Mesh(new THREE.PlaneGeometry(15,23),new THREE.MeshLambertMaterial({map:tx}));turf.rotation.x=-Math.PI/2;turf.position.y=.03;turf.receiveShadow=true;G.add(turf);
 const net=ctex(128,128,(c,w,h)=>{c.clearRect(0,0,w,h);c.strokeStyle='rgba(255,255,255,.9)';c.lineWidth=3;for(let i=0;i<=w;i+=16){c.beginPath();c.moveTo(i,0);c.lineTo(i,h);c.stroke();c.beginPath();c.moveTo(0,i);c.lineTo(w,i);c.stroke()}},[4,2]);
 const netM=new THREE.MeshLambertMaterial({map:net,transparent:true,side:THREE.DoubleSide,depthWrite:false});
 [-1,1].forEach(sd=>{const gz=sd*11.1,g=new THREE.Group();g.position.set(0,0,gz);G.add(g);
  [-1.8,1.8].forEach(x=>cyl(.07,1.7,0xffffff,x,.85,0,g,8));box(3.74,.12,.12,0xffffff,0,1.7,0,g);
  const back=new THREE.Mesh(new THREE.PlaneGeometry(3.6,1.6),netM);back.position.set(0,.8,sd*1.0);g.add(back);
  const top=new THREE.Mesh(new THREE.PlaneGeometry(3.6,1.0),netM);top.rotation.x=Math.PI/2;top.position.set(0,1.62,sd*.5);g.add(top);
  [-1.8,1.8].forEach(x=>{const s=new THREE.Mesh(new THREE.PlaneGeometry(1.0,1.6),netM);s.rotation.y=Math.PI/2;s.position.set(x,.8,sd*.5);g.add(s)})});
 [[-7.4,-11.4],[7.4,-11.4],[-7.4,11.4],[7.4,11.4]].forEach(([x,z],i)=>{cyl(.03,1.2,0xffffff,x,.6,z,G,6);const f=box(.34,.24,.02,i%2?0xffd23f:0xd62828,x+.17,1.08,z,G,false);f.userData.flag=1});
 // railing
 for(let z=-12.5;z<=12.5;z+=2.5)[-8.3,8.3].forEach(x=>cyl(.05,.9,0x2f6b3a,x,.45,z,G,6));[-8.3,8.3].forEach(x=>{box(.06,.06,25,0x2f6b3a,x,.86,0,G,false);box(.05,.05,25,0x2f6b3a,x,.5,0,G,false)});
 // dugout (east)
 const dg=new THREE.Group();dg.position.set(9.4,0,1.5);G.add(dg);box(.14,1.9,3.4,0x24365a,.7,.95,0,dg);box(1.6,.12,3.6,0x24365a,0,1.95,0,dg);box(1.6,1.9,.12,0x24365a,0,.95,-1.75,dg);box(1.6,1.9,.12,0x24365a,0,.95,1.75,dg);
 box(.5,.08,3.1,0xd9d9d9,.25,.5,0,dg);const dgl=new THREE.Mesh(new THREE.PlaneGeometry(3.0,.4),label('FC SNOWBALLS',768,104,'#d62828','#ffffff',64));dgl.rotation.y=-Math.PI/2;dgl.position.set(-.82,1.72,0);dg.add(dgl);
 // clubhouse (beyond the north goal)
 const ch=new THREE.Group();ch.position.set(2.5,0,-16.5);G.add(ch);box(8,3.2,4,0xf2efe6,0,1.6,0,ch);box(8.6,.3,4.6,0xd62828,0,3.3,0,ch);
 for(let i=0;i<4;i++){const w=box(1.1,.9,.06,MB(0xbfe0ff),-2.9+i*1.9,1.9,2.02,ch,false);w.userData.win=1}box(1.0,2.0,.08,0x8a3b2e,3.3,1.0,2.03,ch,false);
 const cl=new THREE.Mesh(new THREE.PlaneGeometry(5.2,.7),label('FC SNOWBALLS · U10',1024,140,'#ffffff','#d62828',78));cl.position.set(-.6,2.75,2.05);ch.add(cl);
 // garland of red/white pennants along the railing (west)
 for(let i=0;i<22;i++){const p=new THREE.Mesh(new THREE.ConeGeometry(.12,.28,3),ML(i%2?0xffffff:0xd62828));p.rotation.z=Math.PI;p.position.set(-8.3,1.0-.04*Math.sin(i),-11+i*1.05);G.add(p)}
 // snack table (west touchline, halfway)
 const tb=new THREE.Group();tb.position.set(-9.5,0,0);G.add(tb);box(.9,.08,1.8,0xf4f4f4,0,.8,0,tb);[[-.38,-.8],[.38,-.8],[-.38,.8],[.38,.8]].forEach(([x,z])=>cyl(.03,.8,0x888888,x,.4,z,tb,5));
 box(.9,.3,1.8,0xd62828,0,.6,0,tb,false);
 // pines + hills beyond (east)
 for(let i=0;i<14;i++){const x=12+(i%3)*1.6,z=-13+i*2.1;const tr=new THREE.Group();tr.position.set(x,0,z);G.add(tr);cyl(.14,.8,0x6b4a2e,0,.4,0,tr,5);
  [[1.1,1.2,1.1],[.85,1.0,1.75],[.55,.8,2.35]].forEach(([r,h,y])=>{const c=new THREE.Mesh(new THREE.ConeGeometry(r*(.9+(i%4)*.08),h,7),ML(0x2f6b45));c.position.y=y;c.castShadow=true;tr.add(c);
   const sn=new THREE.Mesh(new THREE.ConeGeometry(r*.55,h*.4,7),ML(0xf4f8fb));sn.position.y=y+h*.32;tr.add(sn)})}
 [[22,-10,9],[26,8,11],[30,-2,13]].forEach(([x,z,r])=>{const h=new THREE.Mesh(new THREE.SphereGeometry(r,16,10),ML(0xeef3f8));h.scale.y=.32;h.position.set(x,-.5,z);G.add(h)});
})(PITCH);
const PITCH_TABLE=[PX-9.5,0,PZ];
// oranges
const OGEO=new THREE.SphereGeometry(.1,10,8),OMAT=ML(0xff8a1a),LMAT=ML(0x3a8a3a);
function mkOrange(par,s=1){const g=new THREE.Group();const o=new THREE.Mesh(OGEO,OMAT);o.castShadow=true;g.add(o);const l=new THREE.Mesh(new THREE.BoxGeometry(.06,.015,.03),LMAT);l.position.set(.02,.1,0);l.rotation.z=.4;g.add(l);g.scale.setScalar(s);if(par)par.add(g);return g}
const ORANGE1=mkOrange(SC,1.15);ORANGE1.visible=false;
function orange1At(c,on=1){if(!on){ORANGE1.visible=false;return}if(ORANGE1.parent!==c.AR)c.AR.add(ORANGE1);ORANGE1.position.set(0,-.86,.1);ORANGE1.visible=true}
const BAGO=new THREE.Group();SC.add(BAGO);BAGO.visible=false;(function(g){for(let i=0;i<26;i++){const a=i*2.4,r=.07+((i*7)%5)*.035,y=-.12-((i*3)%6)*.07;mkOrange(g,1).position.set(Math.cos(a)*r,y,Math.sin(a)*r)}
 const nm=new THREE.Mesh(new THREE.SphereGeometry(.27,10,8),new THREE.MeshBasicMaterial({color:0xd62828,wireframe:true}));nm.scale.set(1,1.35,1);nm.position.y=-.3;g.add(nm);box(.04,.2,.04,0xd62828,0,.02,0,g,false)})(BAGO);
function bagAt(c,on=1){if(!on){BAGO.visible=false;return}if(BAGO.parent!==c.AR)c.AR.add(BAGO);BAGO.position.set(0,-.82,.12);BAGO.visible=true}
const SLICES=new THREE.Group();TOWN.add(SLICES);SLICES.position.set(22-9.5,.86,-6);SLICES.visible=false;(function(g){cyl(.32,.03,0xffffff,0,0,-.4,g,16);cyl(.32,.03,0xffffff,0,0,.4,g,16);
 for(let i=0;i<28;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(.07,8,6,0,Math.PI),OMAT);m.scale.set(1,.55,.45);m.position.set(Math.cos(i*1.3)*.2,.04+(i%3)*.03,(i<14?-.4:.4)+Math.sin(i*1.3)*.2);m.rotation.y=i;g.add(m)}})(SLICES);
function slices(on){SLICES.visible=!!on}
// team
const SK44=[0xf2c9a0,0x8d5a3b,0xe0b18f,0xc68642,0xf6d7b4,0x5c3a21,0xd9a066,0xf0c49a,0xb98060,0xf8dcc0];const HC44=[0x1b1410,0xd35400,0xf2d16b,0x2a1a10,0x6b3e1f,0x111111,0xc0392b,0x8a5a30,0x161616,0xe8c46a];
const ST44=['spiky','pony','side','bun','spiky','slick','pony','spiky','side','bun'];
const TEAM44=[];for(let i=0;i<10;i++){const gk=i==9;const c=mkChar({shirt:gk?0x27ae60:0xd62828,pants:gk?0x1d4f2e:0xffffff,hair:HC44[i],style:ST44[i],skin:SK44[i],shoes:0x111111,freck:i%4==1});
 box(.64,.08,.36,0xffffff,0,1.5,0,c.body,false);c.g.visible=false;TEAM44.push(c)}
const ORS=TEAM44.map(()=>{const o=mkOrange(SC,1.1);o.visible=false;return o});
function teamAt(t,o={}){const n=o.n??10,cx=o.cx??PX,cz=o.cz??PZ,r=o.r??1.6,a0=o.a0??-.9,a1=o.a1??.9;TEAM44.forEach((c,i)=>{if(i>=n||(o.hide&&o.hide(i))){c.g.visible=false;ORS[i].visible=false;return}
  const k=n>1?i/(n-1):0,a=a0+(a1-a0)*k,rr2=r+((i*7)%3)*.45,x=cx+Math.sin(a)*rr2,z=cz+Math.cos(a)*rr2,ph=i*.9;
  const hop=o.hop?Math.abs(Math.sin(t*(6+i%3)+ph))*o.hop:0,reach=o.reach?(-2.3+Math.sin(t*5+ph)*.35):null;
  P(c,{t,x,z,s:.64+((i*3)%4)*.02,ry:Math.atan2(cx-x,cz-z)+(o.ry||0),hop,face:o.face?o.face(i):(i%3?'wide:open':'wide:o'),aR:o.hold?-2.7+Math.sin(t*6+ph)*.25:reach??(-.2+Math.sin(t*3+ph)*.2),aL:o.cheer?-2.8+Math.sin(t*7+ph)*.2:(reach!=null?reach-.2:-.2),walk:o.walk?t+ph:null});
  const or=ORS[i];if(o.hold){if(or.parent!==c.AR)c.AR.add(or);or.position.set(0,-.86,.1);or.visible=true}else or.visible=false})}
const MUM44=mkChar({shirt:0x6a2c91,pants:0x2b2f3a,hair:0xe8c46a,style:'pony',skin:0xf2c9a0,shoes:0x3a2a1a,hood:1});box(.66,.12,.4,0xf4c430,0,1.52,0,MUM44.body,false);box(.14,.36,.06,0xf4c430,.16,1.3,.2,MUM44.body,false);
const KID44=mkChar({shirt:0xd62828,pants:0xffffff,hair:0x111111,style:'spiky',skin:0x8d5a3b,shoes:0x111111});box(.64,.08,.36,0xffffff,0,1.5,0,KID44.body,false);box(.08,.12,.4,0xffd23f,-.33,1.32,0,KID44.body,false);
const COACH44=mkChar({shirt:0x24365a,pants:0x24365a,hair:0x6b3e1f,style:'bald',cap:1,capc:0xd62828,belly:1,stubble:1,skin:0xe8b48a,shoes:0xffffff});box(.04,.3,.02,0xffffff,0,1.3,.24,COACH44.body,false);
