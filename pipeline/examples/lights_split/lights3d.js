// ---------- kit v40 lights3d (2026-12-11 14:00 HALF-HALF "'I'll do it later' vs Memopai: Christmas lights still on at 3 AM") ----------
// Reusable on the police3d HOUSE front set (HOUSE.position.x=600):
//  XLITE      Christmas lights on the house: roof eave + 2 slope rows + gable edges + ridge, porch, door, 5 window outlines, fence, hedges, garden tree spiral,
//             a glowing wire REINDEER on the lawn and a big STAR on the ridge; 3 coloured point lights wash the facade.
//  lightsOn(k,t,{chase})  k 0..1 brightness (use flick() from roof3d for a flicker-off), chase = running bulbs.
//  blaze2D(k,t)           2D additive bloom for the bulbs + a big warm house glow (call right after cam3, inside the split half = clipped).
//  SNOWL      snowy lawn / roof / hedges / kerb layer (houseSnow(on)).
//  ROO + rooster(x,y,z,ry,{t,crow,sleep,flap})  original cartoon rooster (crow = head back + beak open; sleep = head tucked).
//  PLUG + plugAt(c,k)     outdoor socket on the wall right of the door; k>0 = the plug is in the character's hand, cable trailing.
//  robe(c,col,belt)       dressing gown (long skirt + belt + collar) on any mkChar; slippers via shoes colour.
//  houseDark(t,k)         night with the family windows dark + porch light off (k 0..1), stars brighter.
const XLITE=new THREE.Group();HOUSE.add(XLITE);const XBULB=[];const XBC=[0xff4040,0x3dff7a,0x40b4ff,0xffd84a,0xff6af0,0xfff4d6];
function bulbLine(x0,y0,z0,x1,y1,z1,n,sag=0){for(let i=0;i<=n;i++){const k=i/n;const m=new THREE.MeshBasicMaterial({color:XBC[XBULB.length%6]});const b=new THREE.Mesh(new THREE.SphereGeometry(.085,6,5),m);
 b.position.set(x0+(x1-x0)*k,y0+(y1-y0)*k-Math.sin(k*Math.PI)*sag,z0+(z1-z0)*k);XLITE.add(b);b.userData.c=new THREE.Color(m.color.getHex());XBULB.push(b)}}
(function(){
 bulbLine(-5.1,4.36,-3.68,5.1,4.36,-3.68,34,.12);// eave
 [.33,.66].forEach(k=>bulbLine(-5.0,4.4+5.55*k+.08,-3.8-3.2*k+.12,5.0,4.4+5.55*k+.08,-3.8-3.2*k+.12,30,.1));
 [-5.12,5.12].forEach(x=>bulbLine(x,4.4,-3.72,x,9.98,-6.95,14));bulbLine(-5.1,10.02,-7,5.1,10.02,-7,26);// gables + ridge
 bulbLine(-1.1,2.66,-2.68,1.1,2.66,-2.68,8,.08);[-1.02,1.02].forEach(x=>bulbLine(x,.2,-2.75,x,2.6,-2.75,8));// porch
 [[-3,1.5],[3,1.5],[-3,3.4],[3,3.4],[0,3.4]].forEach(([x,y])=>{bulbLine(x-.76,y+.62,-3.84,x+.76,y+.62,-3.84,6,.06);bulbLine(x-.76,y-.62,-3.84,x+.76,y-.62,-3.84,6);bulbLine(x-.78,y-.6,-3.84,x-.78,y+.6,-3.84,4);bulbLine(x+.78,y-.6,-3.84,x+.78,y+.6,-3.84,4)});
 [-1,1].forEach(d=>bulbLine(d*1.1,.98,3.92,d*9,.98,3.92,26,.12));// fence
 [[-2.6,-3.3],[2.6,-3.3]].forEach(([x,z])=>{bulbLine(x-1.1,1.25,z+.38,x+1.1,1.25,z+.38,8,.1)});
 for(let i=0;i<40;i++){const a=i*.62,h=1.6+i*.055,r=1.05-i*.012;const m=new THREE.MeshBasicMaterial({color:XBC[i%6]});const b=new THREE.Mesh(new THREE.SphereGeometry(.09,6,5),m);b.position.set(-7+Math.cos(a)*r,h,-1.5+Math.sin(a)*r);XLITE.add(b);b.userData.c=new THREE.Color(m.color.getHex());XBULB.push(b)}
 // wire reindeer on the lawn (front-left of the path), facing the street
 const R=new THREE.Group();R.position.set(3.4,0,-.4);R.rotation.y=-.5;XLITE.add(R);XLITE.rein=R;const W=new THREE.MeshBasicMaterial({color:0xfff2c8});XLITE.wireM=W;
 const bar=(w,h,d,x,y,z,rz=0)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),W);m.position.set(x,y,z);m.rotation.z=rz;R.add(m);return m};
 bar(1.5,.07,.07,0,1.1,0);bar(1.5,.07,.07,0,.75,0);bar(.07,.42,.07,-.75,.93,0);bar(.07,.42,.07,.75,.93,0);
 [[-.6,.2],[-.6,-.2],[.6,.2],[.6,-.2]].forEach(([x,z])=>{const l=bar(.06,.8,.06,x,.38,z);});
 bar(.07,.7,.07,.85,1.4,0,-.5);bar(.5,.32,.07,1.1,1.8,0);R.head=bar(.14,.14,.14,1.35,1.82,0);R.head.material=new THREE.MeshBasicMaterial({color:0xff3030});
 [[-.12,1],[.12,1]].forEach(([dx])=>{bar(.05,.5,.05,.95+dx,2.15,0,.4);bar(.25,.05,.05,.85+dx,2.3,0)});
 // big star on the ridge
 const st=new THREE.Group();st.position.set(0,10.75,-6.9);XLITE.add(st);XLITE.star=st;const SM=new THREE.MeshBasicMaterial({color:0xfff07a});
 for(let i=0;i<5;i++){const c=new THREE.Mesh(new THREE.ConeGeometry(.22,.75,4),SM);c.rotation.z=i*Math.PI*2/5;c.position.set(-Math.sin(i*Math.PI*2/5)*.32,Math.cos(i*Math.PI*2/5)*.32,0);st.add(c)}
 XLITE.pl=[[0,3.2,-.6,0xffe2b0,2.6,22],[-4.5,4.6,-1.6,0xff5ad2,1.3,14],[4.5,4.6,-1.6,0x5ad8ff,1.3,14]].map(([x,y,z,c,i,d])=>{const l=new THREE.PointLight(c,0,d);l.position.set(x,y,z);l.userData.i=i;HOUSE.add(l);return l});
})();
function lightsOn(k,t=0,o={}){k=Math.max(0,Math.min(1,k));XLITE.visible=k>.02;XLITE.pl.forEach((l,i)=>l.intensity=l.userData.i*k*(o.boost||1)*(1+Math.sin(t*3+i)*.08));
 XBULB.forEach((b,i)=>{const on=o.chase?(Math.sin(t*7-i*.55)>-.5?1:.25):1;b.material.color.copy(b.userData.c).multiplyScalar(.15+.85*k*on)});
 XLITE.wireM.color.setRGB(k,.95*k,.78*k);XLITE.rein.head.rotation.y=Math.sin(t*2)*.4;XLITE.star.rotation.z=Math.sin(t*1.3)*.15;XLITE.star.scale.setScalar(1+Math.sin(t*5)*.06*k)}
function blaze2D(k,t){if(k<=.02)return;X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='lighter';
 const c=scr3(HOUSE.position.x,3.2,-3.6);const g=X.createRadialGradient(c[0],c[1],10,c[0],c[1],720);g.addColorStop(0,'rgba(255,214,150,'+(.26*k)+')');g.addColorStop(.5,'rgba(255,150,120,'+(.12*k)+')');g.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=g;X.fillRect(0,0,1080,1920);
 for(let i=0;i<XBULB.length;i+=2){const b=XBULB[i];const v=new THREE.Vector3();b.getWorldPosition(v);const p=v.clone().project(CAM);if(p.z>1)continue;const x=(p.x+1)/2*1080,y=(1-p.y)/2*1920;
  const col=b.material.color,r=Math.min(46,520/Math.max(4,v.distanceTo(CAM.position)));const gg=X.createRadialGradient(x,y,0,x,y,r);gg.addColorStop(0,`rgba(${col.r*255|0},${col.g*255|0},${col.b*255|0},${.55*k})`);gg.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=gg;X.fillRect(x-r,y-r,2*r,2*r)}
 X.restore()}
// snowy layer
const SNOWL=new THREE.Group();HOUSE.add(SNOWL);
(function(){const sn=new THREE.MeshLambertMaterial({color:0xeef3fb});const g=new THREE.Mesh(new THREE.PlaneGeometry(80,25),sn);g.rotation.x=-Math.PI/2;g.position.set(0,.04,-8.6);g.receiveShadow=true;SNOWL.add(g);
 const roof=new THREE.Mesh(new THREE.CylinderGeometry(3.78,3.78,10.25,3),sn);roof.rotation.set(-Math.PI/2,0,Math.PI/2);roof.position.set(0,4.4+1.87,-7);SNOWL.add(roof);
 [[-12.5,3.3],[12.5,3.3]].forEach(([x,r])=>{const rf=new THREE.Mesh(new THREE.CylinderGeometry(r,r,8.7,3),sn);rf.rotation.set(-Math.PI/2,0,Math.PI/2);rf.position.set(x,3.8+1.63,-8);SNOWL.add(rf)});
 [[-2.6,-3.3],[2.6,-3.3]].forEach(([x,z])=>{box(2.3,.14,.75,0xeef3fb,x,.86,z,SNOWL,false);box(1.7,.14,.65,0xeef3fb,x+.2,1.25,z,SNOWL,false)});
 box(80,.08,1.5,0xe2e8f2,0,.14,5.2,SNOWL,false);box(80,.1,.4,0xeef3fb,0,.06,15.8,SNOWL,false);
 [[-7,-1.5],[7.5,-2],[-17,2]].forEach(([x,z])=>{box(2.0,.2,2.0,0xeef3fb,x,3.25,z,SNOWL,false);box(1.4,.2,1.4,0xeef3fb,x+.15,3.9,z+.1,SNOWL,false)})})();
function houseSnow(on){SNOWL.visible=!!on}
function houseDark(t,k){houseNight(t,{});HSWIN.forEach(w=>w.material.color.setRGB(lerp(1,.1,k),lerp(.82,.12,k),lerp(.55,.2,k)));HSPORCH.material.color.setRGB(lerp(1,.25,k),lerp(.88,.22,k),lerp(.6,.18,k));
 HOUSE.children.forEach(o=>{if(o.isPointLight&&!XLITE.pl.includes(o)&&o.distance==7)o.intensity=1.1*(1-k)})}
// rooster
const ROO=new THREE.Group();SC.add(ROO);ROO.visible=false;
(function(){const g=ROO,B=0xf6efe2,R=0xd62828,Y=0xf5b301;box(.46,.36,.3,B,0,.42,0,g);box(.22,.2,.26,0xe67e22,.22,.36,0,g,false);
 g.tail=new THREE.Group();g.tail.position.set(-.22,.5,0);g.add(g.tail);[[0x1e5631,.9],[0x0f3d22,.4],[0x2c7a4b,1.35]].forEach(([c,a])=>{const f=box(.08,.42,.24,c,0,.2,0,g.tail,false);f.rotation.z=a-.6;f.position.x=-Math.sin(a-.6)*.16});
 g.wing=box(.26,.18,.04,0xeadfcb,-.02,.44,.16,g,false);g.wing2=box(.26,.18,.04,0xeadfcb,-.02,.44,-.16,g,false);
 g.hd=new THREE.Group();g.hd.position.set(.22,.62,0);g.add(g.hd);box(.2,.22,.2,B,0,.1,0,g.hd);[-.05,.02,.09].forEach((x,i)=>box(.06,.09+i%2*.04,.05,R,x,.25,0,g.hd,false));
 g.bk1=box(.12,.04,.07,Y,.15,.12,0,g.hd,false);g.bk2=box(.1,.035,.06,Y,.14,.08,0,g.hd,false);box(.05,.09,.04,R,.11,.02,0,g.hd,false);
 [.08,-.08].forEach(z=>{box(.035,.035,.035,0x111111,.08,.15,z*1.3,g.hd,false)});
 [.07,-.07].forEach(z=>{box(.04,.24,.04,Y,0,.12,z,g,false);box(.14,.03,.08,Y,.04,.01,z,g,false)})})();
function rooster(x,y,z,ry,o={}){const g=ROO,t=o.t||0;g.visible=true;g.position.set(x,y,z);g.rotation.y=ry;g.scale.setScalar(o.s||1);const c=C(o.crow||0),sl=o.sleep?1:0;
 g.hd.rotation.set(sl*.3,0,c*.75-sl*1.1+(sl?0:Math.sin(t*3)*.08));g.hd.position.set(.22-sl*.12,.62-sl*.18,0);g.bk2.rotation.z=-c*.6;g.bk2.position.y=.08-c*.04;
 const fl=o.flap?Math.sin(t*26)*.7*c:0;g.wing.rotation.x=-fl;g.wing2.rotation.x=fl;g.tail.rotation.z=c*.3+Math.sin(t*2)*.04;g.position.y=y+(c>.5?Math.abs(Math.sin(t*12))*.04:0)+(sl?-.04:0);g.scale.y=(o.s||1)*(1+c*.06-sl*.08)}
// outdoor socket + plug
const PLUG=new THREE.Group();HOUSE.add(PLUG);box(.32,.36,.1,0xf2f2f2,1.2,.85,-3.9,PLUG,false);box(.06,.14,.04,0x333333,1.15,.85,-3.83,PLUG,false);box(.06,.14,.04,0x333333,1.25,.85,-3.83,PLUG,false);
const PLUGH=new THREE.Group();SC.add(PLUGH);box(.14,.2,.12,0x1b1b1b,0,0,0,PLUGH);box(.03,.08,.03,0xcfcfcf,-.03,.13,0,PLUGH,false);box(.03,.08,.03,0xcfcfcf,.03,.13,0,PLUGH,false);PLUGH.visible=false;
const PCAB=new THREE.Mesh(new THREE.CylinderGeometry(.025,.025,1,5),ML(0x1b1b1b));SC.add(PCAB);PCAB.visible=false;
function plugAt(c,k){if(!k){PLUGH.visible=false;PCAB.visible=false;return}const v=handPos(c,'R');const s=new THREE.Vector3(HOUSE.position.x+1.2,.85,-3.82);const p=s.clone().lerp(v,C(k));PLUGH.visible=true;PLUGH.position.copy(p);
 const a=new THREE.Vector3(HOUSE.position.x+1.35,.05,-3.7);const mid=a.clone().add(p).multiplyScalar(.5);PCAB.visible=true;PCAB.position.copy(mid);PCAB.scale.y=a.distanceTo(p);PCAB.lookAt(p);PCAB.rotateX(Math.PI/2)}
// dressing gown
function robe(c,col,belt=0xf2c94c){box(.66,.62,.38,col,0,.56,0,c.body,false);box(.68,.08,.4,belt,0,.98,0,c.body,false);box(.2,.36,.04,0xfff3e0,-.12,1.32,.18,c.body,false).rotation.z=.35;box(.2,.36,.04,0xfff3e0,.12,1.32,.18,c.body,false).rotation.z=-.35}
// cast: DADL (YOU: burgundy dressing gown, salt-and-pepper hair + stubble, slippers), POPPY (kid, mint star pyjamas, ginger ponytail)
const DADL=mkChar({shirt:0x8e2c48,pants:0x3a3f55,hair:0x4a4a4a,style:'side',skin:0xe8b48c,shoes:0x6b4a2e,stubble:1});robe(DADL,0x8e2c48);
const POPPY=mkChar({shirt:0x7fdcc0,pants:0x7fdcc0,hair:0xd9682b,style:'pony',tiec:0xff5d8f,skin:0xf3cfb3,shoes:0xffffff,freck:1});
[[.12,1.3],[-.15,1.05],[.18,.95]].forEach(([x,y])=>box(.07,.07,.02,0xfff07a,x,y,.18,POPPY.body,false));
const _b3x=begin3d;begin3d=function(s,o){ROO.visible=false;PLUGH.visible=false;PCAB.visible=false;return _b3x(s,o)};
