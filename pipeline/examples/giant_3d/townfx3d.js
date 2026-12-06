// ===== 3D kit v17 (2026-12-03, owner: "In this town videos should start with 'In this town' and then from top, and make the graphics and animations better") =====
// Load AFTER town3d.js + upside3d.js (needs TOWN, townLight, P, mkChar). Everything here is opt-in per shot, nothing old breaks.
//
// OPENER (mandatory for every IN THIS TOWN reel since 2026-12-03 22:30):
//   droneOpen(t,r,{dur,end:[x,y,z],look:[x,y,z],h,spin,fov})  camera starts HIGH above the town looking straight DOWN at the roofs
//        (top-down drone), spirals and descends, then tilts up into the street and lands on end/look (the hero shot). r = shot clock.
//        Returns k 0..1 (descent progress) so the scene can time the rule picture (e.g. people flip as the camera arrives).
//   townTitle(p,{l1,l2,y})  2D kinetic title 'IN THIS TOWN...' (each word drops in on a spring, gold underline sweeps, l2 = the rule
//        in small caps, e.g. 'forget something = you float'). Use p = C(r/2.2) during the drone; fades out by itself at p≈1.
// LOOK:
//   townFX(t,mode)  call right after townLight(): depth fog matched to the light (day/morning/dusk/night), stronger key light + rim,
//        sets the right fog so far houses, the square and the clock tower fade into the sky instead of ending hard.
//   grade(mode,a)   2D colour grade AFTER cam3(): warm/cool split toning, soft light leak from the sun side, vignette. a = strength (1).
// LIFE (background never static):
//   townLife(t,o)   moving traffic (2 cars driving both lanes, wheels spinning, headlights at dusk/night), a flock of birds circling
//        over the roofs (flapping), chimney smoke puffs rising from 6 roofs, swaying trees (finds the town's tree canopies once),
//        drifting leaves/dust motes. o = {cars:1,birds:1,smoke:1,sway:1,motes:1,snow:0}
// ANIMATION:
//   squash(c,p)     stretch-and-squash a character on a landing/jump (p 0..1 over ~.35 s after impact) for follow-through
//   lookAtCam(c)    returns the ry that turns character c to the camera (use in P(c,{ry:lookAtCam(c)}) after cam setup... uses CAM pos)

const FXK={};
function townFX(t,mode='day'){const col={day:0xbfe0ff,morning:0xf6c0a8,dusk:0x9a6a9c,night:0x16203e}[mode]||0xbfe0ff;
 if(!SC.fog)SC.fog=new THREE.Fog(col,30,120);SC.fog.color.setHex(col);SC.fog.near=mode=='night'?30:42;SC.fog.far=mode=='night'?110:150;
 SUN.intensity*=1.12;HEMI.intensity*=1.04;
 if(!FXK.rim){FXK.rim=new THREE.DirectionalLight(0xffffff,.0);SC.add(FXK.rim,FXK.rim.target)}
 FXK.rim.color.setHex(mode=='night'?0x7f9cff:mode=='dusk'?0xff9c7a:0xfff0d0);FXK.rim.intensity=mode=='night'?.35:.28;
 FXK.rim.position.set(CAM.position.x-8,9,CAM.position.z-14);FXK.rim.target.position.set(800,0,CAM.position.z-6);FXK.rim.target.updateMatrixWorld()}
// fog must not wash the sky backdrop / stars
(function(){if(typeof TSKY!='undefined')TSKY.material.fog=false;if(typeof TSTARS!='undefined')TSTARS.children.forEach(s=>s.material.fog=false)})();

// ---------- drone opener ----------
function droneOpen(t,r,o={}){const dur=o.dur||4.2,k=eio(C(r/dur)),h=o.h||46,end=o.end||[806,1.6,-8],look=o.look||[800,1.2,-14];
 // phase 1 (0..0.55): straight top-down, slow spin + descent from h to h*.45; phase 2 (0.55..1): swoop down and tilt up into the street
 const a=C(k/.55),b=eio(C((k-.55)/.45)),spin=(o.spin??.9)*(1-a)*(1-b);
 const cx=look[0]+Math.sin(spin)*2,cz=look[2]+6+Math.cos(spin)*2;
 const top=[cx,lerp(h,h*.45,eio(a)),cz],topLook=[look[0],0,look[2]-1];
 const p=mix3(top,end,b),l=mix3(topLook,look,b);
 // up vector: while looking straight down use 'north' (-z) as screen-up, rotated by the spin; blend to world up as we tilt
 const ux=Math.sin(-spin)*(1-b),uz=-Math.cos(spin)*(1-b);CAM.up.set(ux,b,uz).normalize();
 cam3(t,p,l,lerp(o.fovTop||52,o.fov||46,b),b*.35);CAM.up.set(0,1,0);return k}

// ---------- kinetic title ----------
function townTitle(p,o={}){if(p<=0||p>=1)return;UI();const l1=(o.l1||'IN THIS TOWN...').split(' '),y=o.y||560,out=C((p-.78)/.22);
 X.save();X.globalAlpha=1-out;X.font="900 112px Inter,'Noto Color Emoji'";const gap=26,ws=l1.map(w=>X.measureText(w).width);
 const sc=Math.min(1,700/(ws.reduce((a,b)=>a+b,0)+gap*(l1.length-1)));const W=(ws.reduce((a,b)=>a+b,0)+gap*(l1.length-1))*sc;let x=540-W/2;
 l1.forEach((w,i)=>{const q=C((p*3.2)-i*.28),s=spring(q),dy=(1-C(q*1.4))*-160;X.save();X.translate(x+ws[i]*sc/2,y+dy);X.scale(sc*(.6+.4*s),sc*(.6+.4*s));X.rotate((1-C(q*1.5))*-.25);
  X.lineJoin='round';X.lineWidth=22;X.strokeStyle='rgba(15,12,30,.92)';X.textAlign='center';X.textBaseline='middle';X.strokeText(w,0,0);X.fillStyle='#ffffff';X.fillText(w,0,0);X.restore();x+=(ws[i]+gap)*sc});
 const u=eo(C((p-.22)/.3));if(u>0){X.fillStyle='#ffd23f';X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=10;rr(540-W/2,y+66,W*u,16,8,'#ffd23f',0);X.shadowBlur=0}
 if(o.l2){const q=eo(C((p-.38)/.25));if(q>0){X.globalAlpha=(1-out)*q;X.font="800 46px Inter,'Noto Color Emoji'";const w2=Math.min(760,X.measureText(o.l2).width+64);rr(540-w2/2,y+112+(1-q)*30,w2,76,38,'rgba(15,12,30,.78)',0);txt(o.l2,540,y+164+(1-q)*30,46,'#ffffff',0,'800 ')}}
 X.restore()}

// ---------- colour grade + vignette (2D, after cam3) ----------
function grade(mode='day',a=1){UI();X.save();const warm={day:'255,214,150',morning:'255,170,130',dusk:'255,140,110',night:'120,150,255'}[mode]||'255,214,150';
 X.globalCompositeOperation='soft-light';let g=X.createLinearGradient(0,0,1080,1920);g.addColorStop(0,`rgba(${warm},${.45*a})`);g.addColorStop(1,`rgba(40,60,120,${.35*a})`);X.fillStyle=g;X.fillRect(0,0,1080,1920);
 X.globalCompositeOperation='screen';g=X.createRadialGradient(980,240,0,980,240,700);g.addColorStop(0,`rgba(${warm},${.22*a})`);g.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=g;X.fillRect(0,0,1080,1920);
 X.globalCompositeOperation='source-over';g=X.createRadialGradient(540,960,520,540,960,1250);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,`rgba(8,6,20,${.42*a})`);X.fillStyle=g;X.fillRect(0,0,1080,1920);X.restore()}

// ---------- town life ----------
const LIFE={cars:[],birds:[],smoke:[],trees:null,motes:[]};
(function(){const G=TOWN;
 const mk=(c)=>{const g=new THREE.Group();G.add(g);box(1.9,.55,3.8,c,0,.55,0,g);box(1.7,.5,2,c,0,1.06,-.2,g);box(1.74,.4,2.04,0x9fc6e0,0,1.04,-.2,g,false);
  g.wh=[[.92,1.15],[-.92,1.15],[.92,-1.15],[-.92,-1.15]].map(([a,b])=>{const w=cyl(.3,.24,0x151515,a,.3,b,g,10);w.rotation.z=Math.PI/2;return w});
  g.hl=[-.6,.6].map(x=>box(.35,.18,.05,MB(0xfff6c8),x,.62,1.92,g,false));g.tl=[-.65,.65].map(x=>box(.3,.16,.05,MB(0xff3030),x,.62,-1.92,g,false));return g};
 LIFE.cars=[mk(0x8e44ad),mk(0x16a085)];
 for(let i=0;i<9;i++){const b=new THREE.Group();G.add(b);const body=box(.22,.12,.34,0x2c2f3a,0,0,0,b,false);b.wl=box(.55,.03,.18,0x2c2f3a,-.36,0,0,b,false);b.wr=box(.55,.03,.18,0x2c2f3a,.36,0,0,b,false);LIFE.birds.push(b)}
 const smm=new THREE.MeshLambertMaterial({color:0xf2f2f2,transparent:true,opacity:.6});
 for(let i=0;i<30;i++){const s=new THREE.Mesh(new THREE.IcosahedronGeometry(.35,0),smm.clone());G.add(s);LIFE.smoke.push(s)}
 const mm=new THREE.MeshBasicMaterial({color:0xfff2c8,transparent:true,opacity:.7});
 for(let i=0;i<60;i++){const m=new THREE.Mesh(new THREE.PlaneGeometry(.06,.06),mm);G.add(m);LIFE.motes.push(m)}})();
// chimney positions = the 0x7a3b2e chimney boxes of the houses (found once)
function _chimneys(){if(LIFE.ch)return LIFE.ch;LIFE.ch=[];TOWN.traverse(m=>{if(m.isMesh&&m.geometry.parameters&&m.geometry.parameters.width==.5&&m.geometry.parameters.height==1.4){const v=new THREE.Vector3();m.getWorldPosition(v);LIFE.ch.push([v.x-800,v.y+.7,v.z])}});return LIFE.ch}
function _trees(){if(LIFE.trees)return LIFE.trees;LIFE.trees=[];TOWN.children.forEach(g=>{if(g.isGroup&&g.children.length==3&&g.children[0].geometry&&g.children[0].geometry.parameters.width==.24)LIFE.trees.push(g)});return LIFE.trees}
function townLife(t,o={}){const on=k=>o[k]!==0&&o[k]!==false,dark=SC.background&&SC.background.getHSL({}).l<.3;
 // traffic: two cars in the centre lane (x=0, clear of the parked cars at x=±2.2), driving away (-z), half a loop apart, loop z 14..-42
 LIFE.cars.forEach((c,i)=>{c.visible=on('cars');if(!c.visible)return;const sp=4.4,dir=-1,span=56,z=14-((t*sp+i*span/2)%span);
  c.position.set(0,0,z+(o.carZ||0));c.scale.setScalar(.85);c.rotation.y=dir<0?Math.PI:0;c.wh.forEach(w=>w.rotation.x=t*sp*3);const hlc=dark?0xfff6c8:0xdfe6ee;c.hl.forEach(h=>h.material.color.setHex(hlc))});
 // birds: flock circling over the roofs near the action
 const bz=o.birdZ??-12;LIFE.birds.forEach((b,i)=>{b.visible=on('birds');if(!b.visible)return;const a=t*.55+i*.7,R=7+(i%3)*1.4;b.position.set(Math.cos(a)*R,9+Math.sin(t*1.3+i)*.6+(i%3)*.5,bz+Math.sin(a)*R*.6);b.rotation.y=-a;const f=Math.sin(t*14+i)*.7;b.wl.rotation.z=f;b.wr.rotation.z=-f});
 // smoke puffs from chimneys
 const ch=_chimneys();LIFE.smoke.forEach((s,i)=>{s.visible=on('smoke')&&ch.length>0;if(!s.visible)return;const c=ch[i%Math.min(6,ch.length)],u=((t*.35)+i*.137)%1;s.position.set(c[0]+u*.8+Math.sin(t+i)*.15,c[1]+u*3.2,c[2]-u*.4);const sc=.5+u*1.6;s.scale.set(sc,sc,sc);s.material.opacity=.55*(1-u);s.material.color.setHex(dark?0x8a8aa0:0xf4f4f4)});
 // trees sway
 if(on('sway'))_trees().forEach((g,i)=>{g.rotation.z=Math.sin(t*1.4+i*.9)*.035;g.rotation.x=Math.cos(t*1.1+i)*.025});
 // motes / snow
 const snow=o.snow;LIFE.motes.forEach((m,i)=>{m.visible=on('motes')||!!snow;if(!m.visible)return;const u=((t*(snow?.12:.04))+i*.0167)%1;m.position.set(((i*37)%20)-10+Math.sin(t*.7+i)*.6,snow?8-u*8:1+((i*13)%5)+Math.sin(t+i)*.3,(o.motesZ??-10)+((i*53)%24)-12);m.lookAt(CAM.position.x-800,CAM.position.y,CAM.position.z);m.material.color.setHex(snow?0xffffff:0xfff2c8);m.scale.setScalar(snow?2.2:1)})}

// ---------- animation helpers ----------
function squash(c,p){if(p<=0||p>=1)return;const e=Math.sin(p*Math.PI)*Math.exp(-p*2.5),sx=1+e*.22,sy=1-e*.26;c.g.scale.set(c.g.scale.x*sx,c.g.scale.y*sy,c.g.scale.z*sx)}
function lookAtCam(c){return Math.atan2(CAM.position.x-c.g.position.x,CAM.position.z-c.g.position.z)}
