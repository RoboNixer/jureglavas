// ===== 3D kit v21 (2026-12-05 12:00 'In this town' #10: forget something = you turn into a SNOWMAN until you do it) =====
// SNOWMEN[0..11]  low-poly snowmen (3 faceted snowballs, coal eyes + smile, carrot nose, stick arms, optional scarf + hat colours of the person)
// snowman(i,x,z,ry,t,{scarf,hat,k,wob,sad,mus})  k = 0..1 pop-in scale (spring); scarf/hat = hex colours (hat:'cap'|'beanie' via o.hs)
// snowify(c,po,i,k,o)  person -> snowman transform at the same spot: k<.5 person shrinks + spins, k>=.5 snowman pops; poof() at the swap
// poof(j,x,y,z,p)      white snow-puff burst (pool of 6 bursts x 10 chunks), p 0..1
// REX + rex(x,z,ry,t,{walk,sit,bark,wag,hop})  low-poly beagle-ish dog (ears, red collar, wagging tail, 4 walking legs, bark = jaw + head up)
// lead3(a,b) a red dog lead (thin box) between two world points
// GPA9 (grandpa: white side hair + moustache, glasses, brown cardigan, green flat cap), LILI (kid: black bob pony, sky-blue coat, red tie), SNOWKID
const SNW=0xf4f8fc,SNS=0xdfe8f2;
function mkSnowman(){const g=new THREE.Group();SC.add(g);const ball=(r,y)=>{const m=new THREE.Mesh(new THREE.IcosahedronGeometry(r,1),new THREE.MeshLambertMaterial({color:SNW,flatShading:true}));m.position.y=y;m.castShadow=true;m.receiveShadow=true;g.add(m);return m};
 ball(.62,.55);ball(.46,1.38);g.hd=new THREE.Group();g.hd.position.y=2.02;g.add(g.hd);const h=new THREE.Mesh(new THREE.IcosahedronGeometry(.34,1),new THREE.MeshLambertMaterial({color:SNW,flatShading:true}));h.castShadow=true;g.hd.add(h);
 box(.07,.07,.04,0x16161a,-.12,.08,.3,g.hd,false);box(.07,.07,.04,0x16161a,.12,.08,.3,g.hd,false);
 g.mouth=[-2,-1,0,1,2].map(k=>box(.045,.045,.04,0x16161a,k*.07,-.1+Math.abs(k)*.025,.3,g.hd,false));
 const n=new THREE.Mesh(new THREE.ConeGeometry(.06,.34,6),ML(0xf07a1a));n.rotation.x=Math.PI/2;n.position.set(0,0,.46);g.hd.add(n);
 [0,1,2].forEach(k=>box(.06,.06,.04,0x16161a,0,1.55-k*.18,.44-k*.02,g,false));
 g.al=box(.05,.7,.05,0x6b4a2a,-.6,1.5,0,g);g.al.rotation.z=1.0;g.ar=box(.05,.7,.05,0x6b4a2a,.6,1.5,0,g);g.ar.rotation.z=-1.0;
 g.sc=box(.78,.14,.62,0xd62828,0,1.74,0,g);g.tail=box(.16,.42,.06,0xd62828,.18,1.55,.3,g);
 g.cap=new THREE.Group();g.hd.add(g.cap);box(.56,.14,.52,0x2e7d4f,0,.3,0,g.cap);box(.5,.04,.24,0x2e7d4f,0,.24,.3,g.cap);
 g.bea=new THREE.Group();g.hd.add(g.bea);box(.6,.26,.56,0x3b5bdb,0,.32,0,g.bea);box(.14,.14,.14,0xffffff,0,.5,0,g.bea);
 g.mus=box(.26,.06,.04,0xdddddd,0,-.03,.33,g.hd,false);
 g.visible=false;PHONES.push(g);return g}
const SNOWMEN=[];for(let i=0;i<12;i++)SNOWMEN.push(mkSnowman());
function snowman(i,x,z,ry,t,o={}){const g=SNOWMEN[i];const k=o.k==null?1:o.k;if(k<=0){g.visible=false;return}g.visible=true;const s=(o.s||1)*(.2+.8*spring(C(k)));
 g.scale.set(s,s*(1+Math.sin(t*3+i)*.01),s);g.position.set(x,0,z);g.rotation.set(0,ry,o.wob?Math.sin(t*9)*.05*o.wob:0);
 g.sc.visible=g.tail.visible=o.scarf!=null;if(o.scarf!=null){g.sc.material=ML(o.scarf);g.tail.material=g.sc.material}
 g.cap.visible=o.hat!=null&&o.hs!='beanie';g.bea.visible=o.hat!=null&&o.hs=='beanie';if(o.hat!=null){const m=ML(o.hat);g.cap.children.forEach(b=>b.material=m);g.bea.children[0].material=m}
 g.mus.visible=!!o.mus;g.hd.rotation.set(o.sad?.18:0,Math.sin(t*1.3+i)*.08,o.sad?.1:0);g.mouth.forEach((b,k2)=>b.position.y=-.1+(o.sad?-1:1)*Math.abs(k2-2)*.025*(o.sad?-1:1)+(o.sad?-.05+Math.abs(k2-2)*.0:0));
 g.al.rotation.z=1.0+Math.sin(t*2+i)*.08;g.ar.rotation.z=-1.0-Math.sin(t*2.3+i)*.08}
const PUFFS=[];for(let j=0;j<6;j++){const g=new THREE.Group();SC.add(g);for(let q=0;q<10;q++){const m=new THREE.Mesh(new THREE.IcosahedronGeometry(.18,0),new THREE.MeshLambertMaterial({color:0xffffff,flatShading:true,transparent:true}));g.add(m)}g.visible=false;PHONES.push(g);PUFFS.push(g)}
function poof(j,x,y,z,p){const g=PUFFS[j];if(p<=0||p>=1){g.visible=false;return}g.visible=true;g.position.set(x,y,z);const e=eo(p);
 g.children.forEach((m,q)=>{const a=q/10*Math.PI*2,b=(q%3-1)*.6;m.position.set(Math.cos(a)*e*1.3,b*e+e*.4,Math.sin(a)*e*1.3);m.scale.setScalar(.6+e*1.8);m.material.opacity=1-p})}
function snowify(c,po,i,k,o={}){const x=po.x,z=po.z;if(k<.5){const q=k/.5;P(c,Object.assign({},po,{s:(po.s||1)*(1-eio(q)*.85),ry:(po.ry||0)+q*q*9}));}
 snowman(i,x,z,(o.ry!=null?o.ry:po.ry||0),po.t||0,Object.assign({},o,{k:C((k-.5)/.5)}));poof(o.pj||0,x,1.0,z,(k-.42)/.5)}
// dog
const REX=new THREE.Group();SC.add(REX);(function(g){const c=0xc98a4b,w=0xf5efe6,d=0x4a3222;g.b=new THREE.Group();g.add(g.b);
 box(.34,.3,.72,c,0,.46,0,g.b);box(.3,.08,.5,d,0,.62,-.04,g.b,false);box(.28,.2,.5,w,0,.36,.02,g.b,false);
 g.hd=new THREE.Group();g.hd.position.set(0,.66,.38);g.b.add(g.hd);box(.3,.28,.3,c,0,.06,.06,g.hd);box(.18,.14,.2,w,0,0,.26,g.hd);box(.08,.06,.05,0x111111,0,.06,.37,g.hd,false);
 box(.05,.05,.03,0x111111,-.08,.13,.22,g.hd,false);box(.05,.05,.03,0x111111,.08,.13,.22,g.hd,false);
 g.jaw=new THREE.Group();g.jaw.position.set(0,-.06,.2);g.hd.add(g.jaw);box(.14,.04,.16,0xd06a6a,0,-.02,.06,g.jaw,false);
 g.el=box(.07,.26,.16,d,-.17,.0,.04,g.hd);g.er=box(.07,.26,.16,d,.17,.0,.04,g.hd);box(.36,.06,.34,0xd62828,0,-.12,-.04,g.hd,false);
 g.tl=new THREE.Group();g.tl.position.set(0,.58,-.36);g.b.add(g.tl);box(.06,.06,.3,c,0,.06,-.12,g.tl).rotation.x=-.7;box(.07,.07,.08,w,0,.17,-.24,g.tl,false);
 g.lg=[[-.11,.24],[.11,.24],[-.11,-.24],[.11,-.24]].map(([x,z])=>{const p=new THREE.Group();p.position.set(x,.34,z);g.add(p);box(.09,.32,.09,c,0,-.16,0,p);box(.1,.05,.13,w,0,-.32,.02,p,false);return p});
 g.visible=false;PHONES.push(g)})(REX);
function rex(x,z,ry,t,o={}){const g=REX;g.visible=true;const s=o.s||1.25;g.scale.setScalar(s);const w=o.walk;g.position.set(x,(o.hop||0)+(w!=null?Math.abs(Math.sin(w*11))*.04:0),z);g.rotation.y=ry;
 g.lg.forEach((l,k)=>l.rotation.x=w!=null?Math.sin(w*11+(k==0||k==3?0:Math.PI))*.7:0);
 g.b.rotation.x=o.sit?-.45:0;g.b.position.y=o.sit?.05:0;if(o.sit){g.lg[2].rotation.x=g.lg[3].rotation.x=-1.3}
 const bk=C(o.bark||0);g.hd.rotation.x=-bk*.35+(o.sad?.3:0);g.jaw.rotation.x=bk*.6*Math.abs(Math.sin(t*22));
 g.tl.rotation.y=Math.sin(t*(o.sad?3:18))*(o.sad?.15:.7)*(o.wag==null?1:o.wag);g.el.rotation.z=g.er.rotation.z*-1;g.er.rotation.z=-(o.sad?.1:.25+Math.sin(t*6)*.1);g.el.rotation.z=-g.er.rotation.z}
const LEAD=box(.03,.03,1,0xd62828,0,0,0,SC,false);LEAD.visible=false;PHONES.push(LEAD);
function lead3(a,b){LEAD.visible=true;const A=new THREE.Vector3(...a),B=new THREE.Vector3(...b),m=A.clone().add(B).multiplyScalar(.5);LEAD.position.copy(m);LEAD.scale.set(1,1,A.distanceTo(B));LEAD.lookAt(B)}
function handW(c){const v=new THREE.Vector3(0,-.75,0);c.AR.localToWorld(v);return[v.x,v.y,v.z]}
const GPA9=mkChar({shirt:0x8b5a2b,pants:0x4a4f5a,skin:0xf0c8a0,hair:0xeeeeee,style:'bald',glasses:1,mus:1,shoes:0x3a2814,belt:1});(function(c){const cc=0x2e7d4f;box(.6,.16,.54,cc,0,.7,0,c.hd);box(.52,.05,.26,cc,0,.63,.34,c.hd);box(.64,.16,.44,0xd62828,0,1.5,0,c.body,false)})(GPA9);
const LILI=mkChar({shirt:0x5dade2,pants:0x34495e,skin:0xd9a074,hair:0x111111,style:'pony',tiec:0xd62828,shoes:0xd62828});
