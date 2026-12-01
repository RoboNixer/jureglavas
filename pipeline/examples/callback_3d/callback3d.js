// callback3d.js (2026-12-01 16:00 POLICEMAN 'He called his mum back'): NEW cast MUM (grey bob addBob, glasses, lilac cardigan, pearl necklace) + SON (curly hair, mustard hoodie, olive skin),
// interrogation LAMP (hanging cone light + SpotLight over the home dining table: interLamp(on,t)), 2D ringWaves() for a ringing phone, CHAIRSON sitPose at the table, DOG3 small low-poly dog.
function addBob(c,col){box(.58,.14,.52,col,0,.67,0,c.hd);box(.6,.42,.12,col,0,.42,-.24,c.hd);box(.1,.44,.44,col,-.3,.42,-.02,c.hd);box(.1,.44,.44,col,.3,.42,-.02,c.hd);box(.56,.1,.12,col,0,.6,.21,c.hd)}
function addPearls(c){for(let i=0;i<9;i++){const a=-1.1+i*.275;const m=new THREE.Mesh(new THREE.SphereGeometry(.03,6,6),ML(0xfdf6e3));m.position.set(Math.sin(a)*.2,1.5-Math.cos(a)*.08+.02,.15+Math.cos(a)*.05);c.body.add(m)}}
const MUM=mkChar({shirt:0xb39ddb,pants:0x5d4a6a,skin:0xf1cfb0,glasses:1,shoes:0x8e5a8a});addBob(MUM,0xcfd2d6);addPearls(MUM);
const SON=mkChar({shirt:0xe0a526,pants:0x2f3b52,hood:1,skin:0xc99a6e,shoes:0xffffff,stubble:1});addCurly(SON,0x2a1a10);
// interrogation lamp over the HOME dining table (local x 2.8, z -.9)
const ILAMP=new THREE.Group();HOME.add(ILAMP);ILAMP.position.set(2.8,3.2,-.9);
(function(){box(.02,2.0,.02,0x111111,0,1.0,0,ILAMP,false);const sh=new THREE.Mesh(new THREE.ConeGeometry(.42,.38,12,1,true),new THREE.MeshLambertMaterial({color:0x2b2b2b,side:THREE.DoubleSide}));ILAMP.add(sh);
 const bulb=new THREE.Mesh(new THREE.SphereGeometry(.12,10,10),MB(0xfff6c8));bulb.position.y=-.12;ILAMP.add(bulb);
 const beam=new THREE.Mesh(new THREE.ConeGeometry(1.25,2.4,18,1,true),new THREE.MeshBasicMaterial({color:0xfff2b0,transparent:true,opacity:.18,depthWrite:false,side:THREE.DoubleSide}));beam.position.y=-1.3;ILAMP.add(beam);ILAMP.beam=beam;
 const sl=new THREE.SpotLight(0xfff0c0,2.6,9,.7,.5);sl.position.set(0,-.1,0);ILAMP.add(sl);const tg=new THREE.Object3D();tg.position.set(0,-3,0);ILAMP.add(tg);sl.target=tg;ILAMP.sl=sl})();
ILAMP.visible=false;
function interLamp(on,t=0){ILAMP.visible=!!on;ILAMP.rotation.z=Math.sin(t*1.3)*.06;ILAMP.rotation.x=Math.cos(t*1.1)*.04;HOMELAMP.visible=!on}
// small low-poly dog (sits by the table, wags)
const DOG3=new THREE.Group();SC.add(DOG3);(function(){const c=0xc58b52,d=0x8a5a30;box(.5,.26,.24,c,0,.32,0,DOG3);box(.26,.24,.24,c,.3,.52,0,DOG3);box(.12,.1,.14,d,.47,.48,0,DOG3);box(.06,.12,.06,d,.3,.68,.08,DOG3);box(.06,.12,.06,d,.3,.68,-.08,DOG3);
 [[-.18,.08],[-.18,-.08],[.16,.08],[.16,-.08]].forEach(([x,z])=>box(.07,.2,.07,c,x,.1,z,DOG3));DOG3.tail=box(.05,.05,.24,d,-.28,.42,0,DOG3);box(.04,.04,.01,0x111111,.42,.57,.07,DOG3,false);box(.04,.04,.01,0x111111,.42,.57,-.07,DOG3,false)})();
DOG3.visible=false;PHONES.push(DOG3,ILAMP);
function dog3(x,z,ry,t){DOG3.visible=true;DOG3.position.set(x,0,z);DOG3.rotation.y=ry;DOG3.tail.rotation.y=Math.sin(t*14)*.6}
// 2D: ring waves around a screen point (ringing phone)
function ringWaves(x,y,t,a=1){X.save();X.strokeStyle='rgba(255,255,255,.9)';X.lineWidth=7;for(let i=0;i<3;i++){const q=((t*2.2+i/3)%1);X.globalAlpha=(1-q)*a;X.beginPath();X.arc(x,y,24+q*90,-.7,.7);X.stroke();X.beginPath();X.arc(x,y,24+q*90,PI-.7,PI+.7);X.stroke()}X.restore()}
