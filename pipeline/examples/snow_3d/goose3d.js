// ===== 3D kit v18 (2026-12-04 12:00 'In this town' #8): GEESE (waddle, honk, peck, land, fly in a V) + SNOW on the lawns + cast DAD6/NIKA + banknote =====
// mkGoose() / GEESE[0..15] (hidden by begin3d like props). goose(i,x,z,ry,t,o): o.walk = waddle clock, o.honk 0..1 (neck up + beak open),
//   o.peck 0..1 (head down to the ground), o.fly 0..1 (wings out + flapping, use with o.y), o.s scale, o.sit (lying down)
// gooseTrail(gi0,n,lead:[x,z],dir:+1|-1,t,o) = n geese in a wobbly line behind a walker (dir = the walker's z direction), honking in turn
// flyGeese(gi0,n,c:[x,y,z],ry,t)  = V formation flying (c = leader, ry = heading)
// snowGround(on) = white snow cover over the town lawns (roads + pavements stay clear)
// NOTE3 = a green banknote prop, note3(x,y,z,ry,vis)
function mkGoose(){const g=new THREE.Group();SC.add(g);const W=0xf7f7f2,O=0xf08a24,G=0xd9d9d0;
 const b=new THREE.Group();g.add(b);g.b=b;box(.42,.34,.66,W,0,.48,0,b);box(.36,.2,.5,G,0,.34,-.02,b,false);box(.24,.16,.2,W,0,.58,-.38,b);box(.16,.1,.12,G,0,.66,-.46,b,false);
 g.wl=new THREE.Group();g.wl.position.set(-.22,.58,0);b.add(g.wl);box(.06,.22,.5,0xe9e9e2,-.02,-.04,-.05,g.wl);
 g.wr=new THREE.Group();g.wr.position.set(.22,.58,0);b.add(g.wr);box(.06,.22,.5,0xe9e9e2,.02,-.04,-.05,g.wr);
 g.nk=new THREE.Group();g.nk.position.set(0,.6,.24);b.add(g.nk);box(.12,.5,.12,W,0,.25,0,g.nk);
 g.hd=new THREE.Group();g.hd.position.set(0,.52,0);g.nk.add(g.hd);box(.17,.16,.26,W,0,.02,.04,g.hd);
 box(.03,.04,.04,0x111111,-.09,.06,.08,g.hd,false);box(.03,.04,.04,0x111111,.09,.06,.08,g.hd,false);
 box(.1,.05,.18,O,0,.02,.24,g.hd,false);g.jaw=new THREE.Group();g.jaw.position.set(0,-.01,.16);g.hd.add(g.jaw);box(.09,.03,.16,0xd8701a,0,-.015,.08,g.jaw,false);
 g.lg=[-.1,.1].map(x=>{const p=new THREE.Group();p.position.set(x,.32,0);g.add(p);box(.05,.3,.05,O,0,-.15,0,p,false);box(.14,.03,.18,O,0,-.3,.05,p,false);return p});
 g.visible=false;PHONES.push(g);return g}
const GEESE=[];for(let i=0;i<16;i++)GEESE.push(mkGoose());
function goose(i,x,z,ry,t,o={}){const g=GEESE[i];g.visible=true;const s=o.s||1,w=o.walk,f=C(o.fly||0),h=C(o.honk||0),pk=C(o.peck||0);
 g.scale.setScalar(s);g.position.set(x,(o.y||0)+(w!=null?Math.abs(Math.sin(w*9))*.03:0)-(o.sit?.26*s:0),z);g.rotation.set(0,ry,0);
 g.b.rotation.set(0,0,w!=null?Math.sin(w*9)*.13:0);g.b.rotation.x=f*-.15;
 g.lg.forEach((l,k)=>{l.visible=!o.sit;l.rotation.x=w!=null?Math.sin(w*9+k*Math.PI)*.6:f*.9});
 const fl=f>0?Math.sin(t*16+i)*1.0*f:0;g.wl.rotation.z=-f*1.2-fl;g.wr.rotation.z=f*1.2+fl;
 g.nk.rotation.x=lerp(lerp(-.15+(w!=null?Math.sin(w*9)*.08:Math.sin(t*1.7+i)*.06),-.55,h),1.7,pk)+f*.9;g.hd.rotation.x=lerp(h*-.25,-1.2,pk)-f*.6;
 g.jaw.rotation.x=h*.65*(.6+.4*Math.abs(Math.sin(t*30)))}
function gooseTrail(gi0,n,lead,dir,t,o={}){for(let k=0;k<n;k++){const gap=o.gap||.85,z=lead[1]-dir*(1.0+gap*k),x=lead[0]+Math.sin(t*2.2+k*1.3)*.18+(o.dx||0)*(k%2?1:-1);
  const hk=o.honk===0?0:Math.max(0,Math.sin(t*2.6+k*2.1)-.82)/.18;goose(gi0+k,x,z,dir>0?0:Math.PI,t,{walk:o.still?null:t*1.15+k*.4,honk:hk,s:o.s||1})}}
function flyGeese(gi0,n,c,ry,t,o={}){for(let k=0;k<n;k++){const row=Math.ceil(k/2),sd=k%2?1:-1,dx=k?sd*row*.9:0,dz=-row*.9;
  const x=c[0]+Math.cos(ry)*dx+Math.sin(ry)*dz,z=c[2]-Math.sin(ry)*dx+Math.cos(ry)*dz;goose(gi0+k,x,z,ry,t+k*.3,{fly:1,y:c[1]+Math.sin(t*3+k)*.12,s:o.s||1})}}
const SNOWG=new THREE.Mesh(new THREE.PlaneGeometry(90,160),new THREE.MeshLambertMaterial({color:0xeef3f8,transparent:true,opacity:.82}));SNOWG.rotation.x=-Math.PI/2;SNOWG.position.set(0,.006,-30);SNOWG.receiveShadow=true;TOWN.add(SNOWG);SNOWG.visible=false;
function snowGround(on){SNOWG.visible=!!on}
const NOTE3=box(.32,.02,.17,0x5fae6a,0,0,0,SC,false);NOTE3.visible=false;PHONES.push(NOTE3);
function note3(x,y,z,ry,vis){NOTE3.visible=vis!==false;NOTE3.position.set(x,y,z);NOTE3.rotation.set(-.6,ry,0)}
const DAD6=mkChar({shirt:0xd4a017,pants:0x2d3446,hair:0x1a1a1a,style:'bald',glasses:1,skin:0x6e4630,shoes:0x5a3d24});addBeard(DAD6,0x9a9a9a);addScarf(DAD6,0x2e86c1);
const NIKA=mkChar({shirt:0xe84393,pants:0x34495e,hood:1,hair:0x6b3e1f,style:'pony',tiec:0xffd23f,skin:0xf3cfae,shoes:0xffffff});
