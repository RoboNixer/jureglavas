// ===== 3D kit v28 (2026-12-08 12:00 'In this town' #16): forget something = you can't stop HOPPING. Until you do it =====
// hopY(t,f,h,ph)  bounce height (abs sine, f hops per second)
// hopP(c,o)       P() + a hop: o.hop3={f,h,ph,k}; k 0..1 fades the hop out (= the feet land); squash on each landing, arms flail up, knees tuck in the air
// land3(c,p)      one-off big landing squash (p 0..1) after k reaches 1 (THUD)
// CAKEBOX         bakery cake box (white, pink ribbon + bow, window with a pink cake + candle); cakeBox(c,{dy,dz}) carries it in front of a character
// cast MUM16 (ginger long hair, green coat), DAD16 (black side hair + beard, grey jumper), kid ROKO (spiky, orange hoodie), GRAN16 (grey bun, glasses, lilac), BAKR16 (white + tall chef hat), COACH (red tracksuit, white stripes, headband, whistle)
function hopY(t,f=2.2,h=.55,ph=0){return Math.abs(Math.sin((t*f+ph)*Math.PI))*h}
function hopP(c,o){const hp=o.hop3||{},f=hp.f||2.2,h=(hp.h??.55)*(1-C(hp.k||0)),ph=hp.ph||0,t=o.t||0;
 const y=hopY(t,f,h,ph),air=h>.04?C(y/(h*.3)):0,oo=Object.assign({},o);oo.y=(o.y||0)+y;
 if(h>.04){if(oo.aL==null)oo.aL=-2.5+Math.sin(t*9+ph)*.45;if(oo.aR==null)oo.aR=-2.5-Math.sin(t*9+ph)*.45;if(oo.zL==null)oo.zL=-.45;if(oo.zR==null)oo.zR=.45}
 P(c,oo);if(h>.04){const s=c.g.scale.x,e=(1-air)*.2;c.g.scale.set(s*(1+e),s*(1-e),s*(1+e));c.LL.rotation.x=-.55*air;c.LR.rotation.x=-.25*air}}
function land3(c,p){if(p<=0||p>=1)return;const e=Math.sin(p*Math.PI)*Math.exp(-p*2.2)*.3,s=c.g.scale.x;c.g.scale.set(s*(1+e),s*(1-e),s*(1+e))}
const CAKEBOX=new THREE.Group();SC.add(CAKEBOX);(function(G){box(.62,.36,.5,0xfdfbf7,0,.18,0,G);box(.64,.03,.52,0xf3e9dc,0,.37,0,G);
 box(.09,.385,.52,0xf06292,0,.19,0,G,false);box(.64,.385,.09,0xf06292,0,.19,0,G,false);
 const b1=box(.16,.1,.05,0xf06292,-.08,.42,0,G,false);b1.rotation.z=.5;const b2=box(.16,.1,.05,0xf06292,.08,.42,0,G,false);b2.rotation.z=-.5;box(.06,.06,.06,0xd81b60,0,.42,0,G,false);
 box(.3,.16,.01,0xbfe6ff,.16,.2,.255,G,false);box(.24,.08,.012,0xf7a1c4,.16,.17,.26,G,false);box(.02,.06,.014,0x5dade2,.16,.24,.262,G,false);box(.02,.02,.016,0xffc04a,.16,.28,.264,G,false);
 G.visible=false})(CAKEBOX);PHONES.push(CAKEBOX);
function cakeBox(c,o={}){c.g.updateMatrixWorld(true);const v=new THREE.Vector3(0,o.dy??.86,o.dz??.5);c.g.localToWorld(v);CAKEBOX.visible=true;CAKEBOX.position.copy(v);CAKEBOX.rotation.set(0,c.g.rotation.y,0);CAKEBOX.scale.setScalar(c.g.scale.y)}
const MUM16=mkChar({shirt:0x2e8b57,pants:0x2c3e50,skin:0xf3d1b5,shoes:0x8e3b2f});addLong(MUM16,0xd2691e);
const DAD16=mkChar({shirt:0x8a8f99,pants:0x24324a,hair:0x1a1a1a,style:'side',skin:0xb07a52,shoes:0x222222});addBeard(DAD16,0x1a1a1a);
const ROKO=mkChar({shirt:0xf28c28,pants:0x34495e,hood:1,hair:0x3b2a1a,style:'spiky',skin:0xb07a52,shoes:0xffffff});
const GRAN16=mkChar({shirt:0xb39ddb,pants:0x5d4a6e,hair:0xcfcfcf,style:'bun',glasses:1,skin:0xf0cdb0,shoes:0x4a3a2a});
const BAKR16=mkChar({shirt:0xffffff,pants:0xeeeeee,hair:0x333333,style:'side',skin:0xe0ac85,shoes:0x222222});
const CHEF=new THREE.Group();cyl(.2,.32,0xffffff,0,.16,0,CHEF,14);cyl(.26,.12,0xffffff,0,.36,0,CHEF,14);BAKR16.hd.add(CHEF);CHEF.position.set(0,.5,0);
const COACH=mkChar({shirt:0xd62839,pants:0xd62839,hair:0x2a1a10,style:'spiky',skin:0x8d5a3b,shoes:0xffffff});
box(.64,.04,.36,0xffffff,0,1.0,0,COACH.body,false);box(.04,.6,.36,0xffffff,.33,1.15,0,COACH.body,false);box(.04,.6,.36,0xffffff,-.33,1.15,0,COACH.body,false);
const HBAND=box(.5,.07,.5,0xffffff,0,.32,0,COACH.hd,false);const WHISTLE=box(.07,.05,.1,0xc0c0c0,.08,1.3,.2,COACH.body,false);
