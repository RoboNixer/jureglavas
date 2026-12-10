// ===== 3D kit v40 (2026-12-10 19:00 LIFE 'your dog walks himself'): dog-walk kit on top of snow3d's REX =====
// rexMouth() world point of REX's mouth; rexCollar() world point of his collar.
// leadMouth(t,{len}) = REX carries his OWN red lead in his mouth, the loose end dragging on the snow behind him (LEAD + LEAD2 segments, sways).
// leash(c) = lead from a character's right hand (handW) to REX's collar = walking together.
// PAWS pool: pawTrail(pts,t0) little paw prints in the snow behind a walking dog (pts = [[x,z],...] world, appear along the path).
// popIn chips are 2D; cast YOU40 (olive skin, long auburn hair, mustard hoodie, glasses) + NEI40 (neighbour: grey beard, green coat, red bobble hat).
function rexMouth(){const v=new THREE.Vector3(0,-.04,.4);REX.hd.updateMatrixWorld(true);REX.hd.localToWorld(v);return[v.x,v.y,v.z]}
function rexCollar(){const v=new THREE.Vector3(0,-.12,0);REX.hd.updateMatrixWorld(true);REX.hd.localToWorld(v);return[v.x,v.y,v.z]}
const LEAD2=box(.03,.03,1,0xd62828,0,0,0,SC,false);LEAD2.visible=false;PHONES.push(LEAD2);
function seg(M,a,b){M.visible=true;const A=new THREE.Vector3(...a),B=new THREE.Vector3(...b),m=A.clone().add(B).multiplyScalar(.5);M.position.copy(m);M.scale.set(1,1,Math.max(.01,A.distanceTo(B)));M.lookAt(B)}
function leadMouth(t,o={}){REX.updateMatrixWorld(true);const m=rexMouth(),ry=REX.rotation.y,L=o.len||.9,sw=Math.sin(t*6)*.12;
 const mid=[m[0]-Math.sin(ry)*L*.45+Math.cos(ry)*(.18+sw),.12,m[2]-Math.cos(ry)*L*.45-Math.sin(ry)*(.18+sw)];
 const end=[m[0]-Math.sin(ry)*L+Math.cos(ry)*sw*.5,.02,m[2]-Math.cos(ry)*L-Math.sin(ry)*sw*.5];seg(LEAD,m,mid);seg(LEAD2,mid,end)}
function leash(c){REX.updateMatrixWorld(true);c.g.updateMatrixWorld(true);const h=handW(c),k=rexCollar(),mid=[(h[0]+k[0])/2,Math.min(h[1],k[1])+.12,(h[2]+k[2])/2];seg(LEAD,h,mid);seg(LEAD2,mid,k)}
const PAWS=[];for(let i=0;i<40;i++){const m=box(.07,.01,.09,0x6b7a8f,0,.012,0,SC,false);m.visible=false;PHONES.push(m);PAWS.push(m)}
function pawTrail(pts){PAWS.forEach(p=>p.visible=false);pts.slice(0,PAWS.length).forEach(([x,z],i)=>{const p=PAWS[i];p.visible=true;p.position.set(x+(i%2?.07:-.07),.012,z)})}
function trailBehind(x,z,ry,n,step=.28){const a=[];for(let i=1;i<=n;i++)a.push([x-Math.sin(ry)*i*step,z-Math.cos(ry)*i*step]);pawTrail(a)}
const YOU40=mkChar({shirt:0xe0a526,pants:0x34495e,skin:0xd9a77c,shoes:0xf4f1ea,glasses:1,hood:1,phoneCol:0x25d366});addLong(YOU40,0x8a2f1a);
const NEI40=mkChar({shirt:0x2e7d4f,pants:0x3d3d46,skin:0xf0c8a0,hair:0x9a9a9a,style:'bald',shoes:0x3a2814});addBeard(NEI40,0x9a9a9a);(function(c){box(.56,.22,.52,0xd62828,0,.62,0,c.hd);box(.16,.16,.16,0xffffff,0,.8,0,c.hd,false)})(NEI40);
