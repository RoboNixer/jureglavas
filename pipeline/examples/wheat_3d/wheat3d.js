// ===== KIT v49 wheat3d (2026-12-12 22:00 REMINDER FOR TOMORROW 'St Lucy Christmas wheat') =====
// mkWheat(par,x,y,z,{ribbon,candle,s}) a Croatian Christmas-wheat bowl (St Lucy's Day, 13 Dec): glazed bowl, soil, ~110 wheat blades,
//   optional red-white-blue ribbon + candle. wheatGrow(W,g,t,{droop,wind}) g 0..1 = bare mud -> knee-high wheat (staggered blades, sway);
//   droop 0..1 = the ONE sad sprout of a forgotten bowl falling over. W.flame flickers via wheatGrow.
// SEEDBAG paper sack 'WHEAT' + seedFall(from,to,p,t) grains pouring from a hand into a bowl.
// XTREE2 small Christmas tree for the HOME living corner (xtree2(t)), CANDLES on the table.
function mkWheat(par,x,y,z,o={}){const W=new THREE.Group();W.position.set(x,y,z);par.add(W);const s=o.s||1;W.scale.setScalar(s);
 const bowl=new THREE.Mesh(new THREE.CylinderGeometry(.24,.16,.15,16),new THREE.MeshLambertMaterial({color:o.col||0xf4efe6}));bowl.position.y=.075;bowl.castShadow=true;W.add(bowl);
 const band=new THREE.Mesh(new THREE.CylinderGeometry(.243,.225,.035,16),MB(o.band||0x2f6fae));band.position.y=.11;W.add(band);
 const soil=new THREE.Mesh(new THREE.CylinderGeometry(.22,.22,.02,16),new THREE.MeshLambertMaterial({color:0x4a3324}));soil.position.y=.145;W.add(soil);
 W.blades=[];for(let i=0;i<110;i++){const a=i*2.399,r=Math.sqrt((i+.5)/110)*.2;const g=new THREE.Group();g.position.set(Math.cos(a)*r,.15,Math.sin(a)*r);W.add(g);
  const b=box(.016,1,.016,i%3?0x6fbf3f:0x8fd14f,0,.5,0,g,false);g.h=.42+rnd(i*7)*.2;g.d=rnd(i*3+1)*.35;g.lean=(rnd(i+9)-.5)*.35;g.rotation.y=a;W.blades.push(g)}
 W.sprout=new THREE.Group();W.sprout.position.set(.05,.15,.03);W.add(W.sprout);box(.02,.16,.02,0x9acd5a,0,.08,0,W.sprout,false);box(.05,.02,.02,0x9acd5a,.02,.15,0,W.sprout,false);W.sprout.visible=false;
 if(o.ribbon){W.rib=new THREE.Group();W.add(W.rib);[0xd62828,0xffffff,0x1f4fa8].forEach((c,k)=>{const tz=new THREE.Mesh(new THREE.TorusGeometry(.13,.018,4,20),MB(c));tz.rotation.x=PI/2;tz.position.y=.27+k*.035;W.rib.add(tz)});
  box(.06,.12,.02,0xd62828,.13,.22,.02,W.rib,false).rotation.z=.4;box(.06,.12,.02,0x1f4fa8,.15,.21,-.02,W.rib,false).rotation.z=.7}
 if(o.candle){W.cnd=new THREE.Group();W.add(W.cnd);cyl(.035,.2,0xfff8e7,0,.25,0,W.cnd,10);W.flame=new THREE.Mesh(new THREE.ConeGeometry(.025,.07,6),MB(0xffc93c));W.flame.position.y=.39;W.cnd.add(W.flame);
  W.glow=new THREE.Mesh(new THREE.SphereGeometry(.06,8,6),new THREE.MeshBasicMaterial({color:0xffb347,transparent:true,opacity:.35}));W.glow.position.y=.39;W.cnd.add(W.glow)}
 return W}
function wheatGrow(W,g,t,o={}){W.visible=true;const wind=o.wind==null?1:o.wind;
 W.blades.forEach((b,i)=>{const k=C3((g-b.d*.6)/(1-b.d*.6+.0001),0,1);const h=Math.max(.001,b.h*eo(k));b.scale.set(1,h,1);b.visible=k>0;b.rotation.z=b.lean*(.4+k*.6)+Math.sin(t*2.2+i*.7)*.04*wind;b.rotation.x=Math.cos(t*1.9+i)*.03*wind});
 if(W.rib)W.rib.visible=g>.75&&o.ribbon!==0,W.rib&&W.rib.scale.setScalar(1);
 if(W.cnd){W.cnd.visible=o.candle!==0;const f=1+Math.sin(t*17)*.12+Math.sin(t*29)*.08;W.flame.scale.set(f,1+Math.sin(t*23)*.2,f);W.glow.scale.setScalar(f*1.2)}
 W.sprout.visible=o.droop!=null;if(o.droop!=null)W.sprout.rotation.z=-1.35*eo(C3(o.droop,0,1))+Math.sin(t*3)*.03}
// seed bag + falling grains
const SEEDBAG=new THREE.Group();SC.add(SEEDBAG);(function(g){box(.26,.34,.16,0xd8b98a,0,.17,0,g);box(.27,.06,.17,0xc4a271,0,.35,0,g,false);
 const lt=new THREE.Mesh(new THREE.PlaneGeometry(.22,.16),new THREE.MeshBasicMaterial({map:ctex(128,96,(c)=>{c.fillStyle='#f6ead2';c.fillRect(0,0,128,96);c.fillStyle='#6b4a2e';c.font="900 30px Inter";c.textAlign='center';c.fillText('WHEAT',64,44);c.font="700 26px Inter";c.fillText('🌾',64,82)})}));lt.position.set(0,.17,.081);g.add(lt)})(SEEDBAG);SEEDBAG.visible=false;
const GRAINS=[];for(let i=0;i<36;i++){const m=box(.025,.018,.018,0xe0b54a,0,0,0,SC,false);m.visible=false;GRAINS.push(m)}
function seedFall(a,b,p,t){GRAINS.forEach((m,i)=>{const ph=((p*2.2+rnd(i)*1.0)%1);const on=p>0&&p<1;m.visible=on;if(!on)return;const sx=(rnd(i+3)-.5)*.22,sz=(rnd(i+5)-.5)*.22;
 m.position.set(a[0]+(b[0]-a[0])*ph+sx*ph,a[1]+(b[1]-a[1])*ph*ph,a[2]+(b[2]-a[2])*ph+sz*ph);m.rotation.set(t*9+i,t*7+i,0)})}
// small Christmas tree in the HOME living corner + table candles
const XTREE2=new THREE.Group();XTREE2.position.set(1.1,0,-3.1);HOME.add(XTREE2);const XB2=[];
(function(g){cyl(.1,.3,0x6b3f1f,0,.15,0,g,8);box(.5,.28,.5,0xc0392b,0,.14,0,g);[[.95,.85,.55],[.75,.75,1.1],[.55,.65,1.6],[.32,.5,2.0]].forEach(([r,h,y],i)=>{const m=new THREE.Mesh(new THREE.ConeGeometry(r,h,8),new THREE.MeshLambertMaterial({color:i%2?0x1f7a44:0x23874c,flatShading:true}));m.position.y=y;m.castShadow=true;g.add(m)});
 const st=new THREE.Mesh(new THREE.OctahedronGeometry(.14,0),MB(0xffd23f));st.position.y=2.38;g.add(st);g.star=st;const cols=[0xff4d4d,0xffd23f,0x4dd2ff,0xff8ad8,0x7dff7a];
 for(let i=0;i<30;i++){const y=.45+rnd(i+40)*1.7,r=(1-(y-.3)/2.1)*.92+.04,a=i*2.399;const b=box(.07,.07,.07,MB(cols[i%5]),Math.cos(a)*r,y,Math.sin(a)*r,g,false);b.base=cols[i%5];XB2.push(b)}})(XTREE2);
function xtree2(t){XTREE2.visible=true;XB2.forEach((b,i)=>{b.material.color.setHex(b.base);b.material.color.multiplyScalar(Math.sin(t*3+i*1.7)>-.2?1:.25)});XTREE2.star.rotation.y=t*1.2}
// table runner (red) + two candlesticks for the Christmas Eve table
const XRUN=new THREE.Group();HOME.add(XRUN);box(1.85,.012,.36,0xb3202a,2.8,.807,-.9,XRUN,false);[[2.05,-1.15],[3.55,-1.15]].forEach(([x,z])=>{cyl(.05,.06,0xd4af37,x,.83,z,XRUN,8);cyl(.025,.26,0xfff8e7,x,.99,z,XRUN,8);const f=new THREE.Mesh(new THREE.ConeGeometry(.02,.06,6),MB(0xffc93c));f.position.set(x,1.15,z);XRUN.add(f)});
