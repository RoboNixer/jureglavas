// ===== 3D kit v11 (2026-12-02 20:00 'In this town' #5): GLOWING townsfolk + MOTHS + headphones / dressing gown / pyjamas =====
// glowify(c,k,hi,li)  k 0..1: the character glows like a lamp (emissive body, softer on the face so it stays readable), optional halo sprite HALOS[hi]
//                     and warm PointLight GLOWL[li] (3 in the pool) that lights the street around them. Call AFTER P(). begin3d resets every glow.
// moth(i,x,y,z,t,o) / mothsAround(i0,n,[x,y,z],t,{r,sp,flap})  16 low-poly moths (pale basic material, flapping wings) orbiting any point
// addHeadphones(c,col) addRobe(c,col) addPyjama(c,dotCol)
const HALOT=ctex(128,128,(g)=>{const r=g.createRadialGradient(64,64,0,64,64,64);r.addColorStop(0,'rgba(255,244,190,1)');r.addColorStop(.3,'rgba(255,218,100,.6)');r.addColorStop(1,'rgba(255,200,60,0)');g.fillStyle=r;g.fillRect(0,0,128,128)});
const HALOS=[],GLOWL=[];
for(let i=0;i<10;i++){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:HALOT,blending:THREE.AdditiveBlending,depthWrite:false,transparent:true,fog:false}));s.visible=false;SC.add(s);HALOS.push(s);PHONES.push(s)}
for(let i=0;i<3;i++){const l=new THREE.PointLight(0xffd36a,0,11,1.3);SC.add(l);GLOWL.push(l)}
const GLC=new THREE.Color(0xffd36a);
function glowify(c,k,hi=-1,li=-1,t=0){c._gl=k>0;c.g.traverse(m=>{if(!m.isMesh)return;(Array.isArray(m.material)?m.material:[m.material]).forEach(mt=>{if(!mt.emissive)return;mt.emissive.copy(GLC).multiplyScalar(k*(mt===c.fm?.2:.55))})});
 if(k<=0)return;const v=new THREE.Vector3();c.body.getWorldPosition(v);const s=c.g.scale.x||1;v.y+=1.2*s;const fl=1+Math.sin(t*7+(hi+1)*2)*.05;
 if(hi>=0){const h=HALOS[hi];h.visible=true;h.position.copy(v);const z=3.1*s*k*fl;h.scale.set(z,z*1.25,1);h.material.opacity=.75*k}
 if(li>=0){const l=GLOWL[li];l.position.copy(v);l.position.y+=.3;l.intensity=2.6*k*fl}}
// ---- moths ----
const MOTHS=[];(function(){for(let i=0;i<16;i++){const g=new THREE.Group();SC.add(g);const mb=MB(0xf3ead2);
 box(.035,.035,.1,MB(0x8a7a5a),0,0,0,g,false);g.wl=new THREE.Group();g.add(g.wl);g.wr=new THREE.Group();g.add(g.wr);
 box(.11,.008,.09,mb,-.06,0,0,g.wl,false);box(.11,.008,.09,mb,.06,0,0,g.wr,false);g.visible=false;PHONES.push(g);MOTHS.push(g)}})();
function moth(i,x,y,z,t,o={}){const g=MOTHS[i];if(!g)return;g.visible=true;const s=o.s||1;g.scale.set(s,s,s);g.position.set(x,y,z);g.rotation.y=o.ry||0;const f=Math.sin(t*(o.flap||38)+i*1.3)*.9;g.wl.rotation.z=f;g.wr.rotation.z=-f}
function mothsAround(i0,n,c,t,o={}){const r=o.r||.9,sp=o.sp||1;for(let j=0;j<n;j++){const a=t*sp*(1.6+(j%3)*.6)*(j%2?1:-1)+j*2.4,rr=r*(.55+.45*Math.abs(Math.sin(j*1.9)));
 moth(i0+j,c[0]+Math.cos(a)*rr,c[1]+Math.sin(t*3*sp+j)*.35*r+(j%3-1)*.25*r,c[2]+Math.sin(a)*rr,t,{ry:-a+(j%2?0:Math.PI),s:o.s||1,flap:o.flap})}}
// ---- costume parts ----
function addHeadphones(c,col){box(.6,.06,.12,col,0,.73,0,c.hd,false);[-1,1].forEach(d=>{box(.05,.3,.1,col,d*.3,.56,0,c.hd,false);box(.1,.24,.22,0xe74c3c,d*.32,.32,0,c.hd)})}
function addRobe(c,col){box(.7,.8,.42,col,0,1.1,0,c.body);box(.3,.08,.44,0xffffff,0,.95,.01,c.body,false);box(.66,.5,.4,col,0,.55,0,c.g);box(.14,.32,.03,0xf8f3e6,0,1.32,.215,c.body,false)}
function addPyjama(c,dc){for(let i=0;i<6;i++)box(.06,.06,.02,dc,-.18+(i%3)*.18,1.0+Math.floor(i/3)*.25,.18,c.body,false)}
// cast
const LUKA=mkChar({shirt:0x5b4bc4,pants:0x2d3436,hood:1,hair:0x5a3a22,style:'side',skin:0xd9a47a,shoes:0xffffff,phoneCol:0x25d366});addHeadphones(LUKA,0x151515);
const NINA=mkChar({shirt:0xf6a5c0,pants:0xf6a5c0,hair:0x24160c,style:'bun',skin:0x8d5a3b,shoes:0xffffff});addPyjama(NINA,0xffffff);
const MUMG=mkChar({shirt:0x48c9b0,pants:0x48c9b0,skin:0xf0c8a8,shoes:0xf8c291,phoneCol:0x25d366});addLong(MUMG,0xb5651d);addRobe(MUMG,0x48c9b0);
const _b3gl=begin3d;begin3d=function(s,o){const r=_b3gl(s,o);CHARS.forEach(c=>{if(c._gl)glowify(c,0)});GLOWL.forEach(l=>l.intensity=0);if(typeof FSTALL!='undefined')FSTALL.visible=false;return r};
