// ---------- STICKY-NOTE KIT v19 (2026-12-04 14:00 HALF-HALF 'Sticky notes vs Memopai'). Reusable in the HOME set (x=500).
// NOTES = ~80 sticky notes plastered over the fridge, upper + lower cabinets, splashback and the wall by the calendar (handwritten scribbles,
// 4 colours, random tilt). notesOn(on,t) shows them and makes a few flutter. FNOTE = one loose note you can fly/fall anywhere: fnoteAt(x,y,z,rx,rz).
// backNote(c,on) sticks the 'DENTIST THU 4PM' note on a character's back (the payoff gag; swap the text with noteTex('...')).
// Cast: MUM8 (auburn ponytail, glasses, freckles, teal jumper) + MIA8 (kid, dark curls, yellow hoodie; use s:.72).
function noteTex(lines,col='#ffe066',seed=1){return ctex(128,128,(c)=>{c.fillStyle=col;c.fillRect(0,0,128,128);c.fillStyle='rgba(0,0,0,.08)';c.fillRect(0,0,128,16);
 c.strokeStyle='#2b3a67';c.lineWidth=5;c.lineCap='round';if(lines){c.fillStyle='#1d2b5a';c.font="900 30px 'Comic Relief','Comic Sans MS',Inter";c.textAlign='center';lines.forEach((l,i)=>c.fillText(l,64,52+i*36))}
 else for(let i=0;i<3;i++){c.beginPath();let x=14,y=40+i*28;c.moveTo(x,y);while(x<110-rnd(seed*7+i)*30){x+=8;c.lineTo(x,y+Math.sin(x*.4+seed+i)*5)}c.stroke()}})}
const NOTES=new THREE.Group();HOME.add(NOTES);const NOTEL=[];
(function(){const cols=['#ffe066','#ffe066','#ffe066','#ff9fb2','#a8e6a1','#9fd3ff'];const texs=[];for(let i=0;i<12;i++)texs.push(noteTex(null,cols[i%6],i+1));
 const zones=[[4.85,5.85,.25,2.2,-2.875,0],[1.35,5.9,2.3,3.0,-3.355,0],[1.2,5.6,1.1,1.95,-3.79,0],[-.65,1.25,1.3,4.2,-3.8,0],[1.15,4.6,.15,.8,-3.07,0]];
 let k=0;zones.forEach((z,zi)=>{const n=[18,18,16,16,12][zi];for(let i=0;i<n;i++){const m=new THREE.Mesh(new THREE.PlaneGeometry(.26,.26),new THREE.MeshLambertMaterial({map:texs[k%12],side:THREE.DoubleSide}));
  m.position.set(lerp(z[0],z[1],rnd(k*3+1)),lerp(z[2],z[3],rnd(k*5+2)),z[4]+.012+rnd(k)*.01);m.rotation.z=(rnd(k*7)-.5)*.5;NOTES.add(m);NOTEL.push(m);k++}})})();
NOTES.visible=false;
function notesOn(on,t=0){NOTES.visible=!!on;if(on)NOTEL.forEach((m,i)=>{if(i%6==0)m.rotation.x=-.25-Math.abs(Math.sin(t*3+i))*.35})}
const FNOTE=new THREE.Mesh(new THREE.PlaneGeometry(.3,.3),new THREE.MeshLambertMaterial({map:noteTex(['DENTIST','THU 4PM']),side:THREE.DoubleSide}));SC.add(FNOTE);FNOTE.visible=false;
function fnoteAt(x,y,z,rx=0,rz=0,ry=0){FNOTE.visible=true;FNOTE.position.set(x,y,z);FNOTE.rotation.set(rx,ry,rz)}
const BNOTE=new THREE.Mesh(new THREE.PlaneGeometry(.32,.32),new THREE.MeshLambertMaterial({map:noteTex(['DENTIST','THU 4PM'])}));BNOTE.visible=false;
function backNote(c,on){if(BNOTE.parent!==c.body)c.body.add(BNOTE);BNOTE.position.set(.04,1.2,-.176);BNOTE.rotation.set(0,Math.PI,.12);BNOTE.visible=!!on}
const MUM8=mkChar({shirt:0x2a9d8f,pants:0x3d3a4f,hair:0xa4471f,style:'pony',tiec:0xf4d03f,glasses:1,freck:1,skin:0xf1c7a6,shoes:0xe76f51});
const MIA8=mkChar({shirt:0xf4c430,pants:0x5b6bd6,hood:1,skin:0x9a6440,shoes:0xff6b9a});addCurly(MIA8,0x1b120c);
const _b3n=begin3d;begin3d=function(s,o){NOTES.visible=false;FNOTE.visible=false;BNOTE.visible=false;return _b3n(s,o)};
