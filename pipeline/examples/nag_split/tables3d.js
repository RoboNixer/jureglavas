// ---------- kit v22 (2026-12-05 14:00 HALF-HALF 'Nagging vs Memopai'): HEADPH big over-ear headphones for any head (headOn(c,on)),
// megaOn(c,on) = the police MEGA megaphone in a character's right hand (point it with aR -1.5), FCARDS flashcard stack + flying cards
// with times-table faces (cardsAt(x,z,{t,flip,fly})), cast LARA (teen girl, teal hoodie, ponytail) + DAD10 (mustard jumper, glasses, beard).
const HEADPH=new THREE.Group();(function(){const c=0x1f2a44,cu=0xff4d6d;box(.62,.06,.12,c,0,.7,0,HEADPH,false);box(.06,.34,.1,c,-.31,.52,0,HEADPH,false);box(.06,.34,.1,c,.31,.52,0,HEADPH,false);
 box(.1,.24,.24,cu,-.32,.3,0,HEADPH,false);box(.1,.24,.24,cu,.32,.3,0,HEADPH,false);HEADPH.visible=false})();
function headOn(c,on=1){if(HEADPH.parent!==c.hd)c.hd.add(HEADPH);HEADPH.visible=!!on}
function megaOn(c,on=1){if(MEGA.parent!==c.AR)c.AR.add(MEGA);MEGA.position.set(0,-.78,.02);MEGA.rotation.set(PI/2,0,0);MEGA.visible=!!on}
function cardTex(q,a){return ctex(128,84,(x)=>{x.fillStyle='#fffdf5';x.fillRect(0,0,128,84);x.fillStyle='#e85d75';x.fillRect(0,0,128,10);x.fillStyle='#1d2b5a';x.font='900 34px Inter';x.textAlign='center';x.textBaseline='middle';x.fillText(q,64,40);if(a){x.fillStyle='#1faa59';x.font='900 20px Inter';x.fillText(a,64,70)}})}
const FCARDS=new THREE.Group();SC.add(FCARDS);const FLY=[];
(function(){for(let i=0;i<6;i++){const m=box(.34,.012,.23,0xfffdf5,(i%2)*.01,.01+i*.012,0,FCARDS,false);m.rotation.y=(i%3-1)*.06}
 [['7×8','56'],['6×9','54'],['8×4','32']].forEach(([q,a],i)=>{const g=new THREE.Group();const m=new THREE.Mesh(new THREE.PlaneGeometry(.34,.23),new THREE.MeshBasicMaterial({map:cardTex(q,a),side:THREE.DoubleSide}));g.add(m);FCARDS.add(g);FLY.push(g)});FCARDS.visible=false})();
function cardsAt(x,z,o={}){FCARDS.visible=true;FCARDS.position.set(x,.81,z);const t=o.t||0,fl=o.fly||0;
 FLY.forEach((g,i)=>{const k=C(fl*3-i);g.visible=o.hold?i==0:k>0;if(o.hold&&i==0){g.position.set(0,.45,.15);g.rotation.set(-.35,0,0);return}
  g.position.set(-.1+i*.18+Math.sin(t*2+i)*.03,.15+k*(.5+i*.12)+Math.sin(t*3+i)*.03,.05+k*.15);g.rotation.set(-1.1+k*.7,Math.sin(t+i)*.2,(i-1)*.25)})}
const LARA=mkChar({shirt:0x2ec4b6,pants:0x34495e,hair:0x2b1a10,style:'pony',tiec:0xffd23f,skin:0xb87a55,shoes:0xffffff,hood:1});
const DAD10=mkChar({shirt:0xe0a526,pants:0x3d4b5c,hair:0x5a3a22,style:'side',skin:0xf0c49c,glasses:1,shoes:0x3a2814});addBeard(DAD10,0x5a3a22);
const _b3dtb=begin3d;begin3d=function(s,o){HEADPH.visible=false;FCARDS.visible=false;return _b3dtb(s,o)};
