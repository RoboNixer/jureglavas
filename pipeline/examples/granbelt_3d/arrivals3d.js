// ===== KIT v40 (2026-12-11 13:00 WHAT IS 'Gran on the baggage belt'): AIRPORT ARRIVALS / BAGGAGE CLAIM hall at x=1400 =====
// begin3d('arr',{bg:0xbfdcf2}). Local coords: floor 18x16, back wall z=-5.2 with windows onto a dusk apron (plane tail, tower),
// big 'ARRIVALS' sign + sliding exit doors (x 3..5.4, `ARRDOOR` open 0..1 via arrMood), flight board 'BAGGAGE 3 · FLIGHT 12 · ON BELT'.
// BAGGAGE CAROUSEL: stadium belt centred at (0, z=0): straights x -LH..LH, radius BR. `beltPos(s)` -> [x,z,ry(outward)], `BELTL` length.
// Moving slats + 9 bags ride it (`belt(t,speed)`), rubber-flap tunnel on the back straight, monitor on a pole 'BAGGAGE 3'.
// Props: GSUIT (Gran's red suitcase lying flat) + `granRide(c,s,t,o)` = a sitting character riding a suitcase on the belt;
// `SIGN3` 'GRAN 💛' welcome board (pin with signAt(c)); waiting extras W1..W3 with trolleys (`arrLife(t)`).
const ARR=new THREE.Group();ARR.position.x=1400;SC.add(ARR);SETS.arr=[ARR,1400];
const LH=2.4,BR=1.25,BELTL=4*LH+2*Math.PI*BR,BY=.46;
function beltPos(s){s=((s%BELTL)+BELTL)%BELTL;const A=Math.PI*BR;
 if(s<2*LH)return[-LH+s,BR,0];s-=2*LH;if(s<A){const a=s/BR;return[LH+BR*Math.sin(a),BR*Math.cos(a),a]}s-=A;
 if(s<2*LH)return[LH-s,-BR,Math.PI];s-=2*LH;const a=s/BR;return[-LH-BR*Math.sin(a),-BR*Math.cos(a),Math.PI+a]}
let ARRDOOR=[],BSLATS=[],BBAGS=[],ARRW=[];
(function(){const G=ARR;
 const tile=ctex(256,256,(c)=>{for(let y=0;y<4;y++)for(let x=0;x<4;x++){c.fillStyle=(x+y)%2?'#d7dce4':'#c6ccd6';c.fillRect(x*64,y*64,64,64)}c.strokeStyle='rgba(90,100,120,.35)';c.lineWidth=2;for(let i=0;i<=4;i++){c.beginPath();c.moveTo(i*64,0);c.lineTo(i*64,256);c.stroke();c.beginPath();c.moveTo(0,i*64);c.lineTo(256,i*64);c.stroke()}},[7,7]);
 const fl=new THREE.Mesh(new THREE.PlaneGeometry(20,18),new THREE.MeshLambertMaterial({map:tile}));fl.rotation.x=-Math.PI/2;fl.position.z=2;fl.receiveShadow=true;G.add(fl);
 // walls + ceiling with light strips
 box(.3,7,18,0xece7dc,-9,3.5,2,G);box(.3,7,18,0xece7dc,9,3.5,2,G);box(20,.3,18,0xf2f2ee,0,7,2,G,false);for(let i=-3;i<=3;i++)box(.8,.06,12,MB(0xfffbe8),i*2.6,6.84,1,G,false);
 // back wall: lower solid band, windows above onto a dusk apron
 box(20,2.2,.3,0x4a5a72,0,1.1,-5.2,G);box(20,.4,.3,0x4a5a72,0,6.6,-5.2,G);for(let i=-4;i<=4;i++)box(.16,4.6,.3,0x3a475a,i*2.2,4.4,-5.2,G);
 const sky=new THREE.Mesh(new THREE.PlaneGeometry(120,50),new THREE.MeshBasicMaterial({map:ctex(512,256,(c)=>{const g=c.createLinearGradient(0,0,0,256);g.addColorStop(0,'#3b4f8f');g.addColorStop(.55,'#e78f7a');g.addColorStop(1,'#ffd29a');c.fillStyle=g;c.fillRect(0,0,512,256);c.fillStyle='#ffe9b0';c.beginPath();c.arc(380,190,26,0,7);c.fill();c.fillStyle='#2c3550';for(let i=0;i<20;i++){const h=8+rnd(i+7)*26;c.fillRect(i*27,240-h,22,h+20)}for(let i=0;i<30;i++){c.fillStyle='rgba(255,230,160,.9)';c.fillRect(rnd(i)*512,226+rnd(i+3)*20,3,3)}})}));sky.position.set(0,18,-50);G.add(sky);
 const tar=new THREE.Mesh(new THREE.PlaneGeometry(80,44),new THREE.MeshLambertMaterial({color:0x5d626c}));tar.rotation.x=-Math.PI/2;tar.position.set(0,-.02,-28);G.add(tar);
 for(let i=-8;i<=8;i++)box(1.6,.02,.25,MB(0xfff2b0),i*4,0,-16,G,false);
 // a parked plane tail + a tug with blinking light outside
 const tail=new THREE.Group();tail.position.set(-6,0,-14);G.add(tail);const fu=new THREE.Mesh(new THREE.CylinderGeometry(1,1,12,12),ML(0xf4f6fa));fu.rotation.x=Math.PI/2;fu.position.y=2.2;tail.add(fu);box(.2,3.4,2,0x2a6fd6,0,4.6,4.6,tail);box(5,.15,1.6,0xdfe5ee,0,2.2,3.6,tail);
 const tw=new THREE.Group();tw.position.set(10,0,-30);G.add(tw);cyl(.8,9,0xd9dfe6,0,4.5,0,tw,10);cyl(1.8,1.4,0x2f4a6a,0,9.5,0,tw,10);
 G.userData.beacon=new THREE.Mesh(new THREE.SphereGeometry(.14,8,6),MB(0xff3030));G.userData.beacon.position.set(3,1.2,-10);G.add(G.userData.beacon);box(1.6,.8,1,0xf1c40f,3,.5,-10,G);
 // ARRIVALS sign + sliding doors (right of centre)
 box(4.2,.9,.12,label('ARRIVALS  ✈',768,160,'#f2c94c','#14181f',96),4.2,2.75,-5.0,G,false);
 box(2.8,2.2,.1,0x2b3442,4.2,1.1,-5.02,G,false);
 [0,1].forEach(k=>{const d=new THREE.Mesh(new THREE.BoxGeometry(1.2,2.1,.06),new THREE.MeshPhongMaterial({color:0xbfe3ff,transparent:true,opacity:.45,shininess:90}));d.position.set(4.2+(k?.6:-.6),1.05,-4.95);G.add(d);ARRDOOR.push(d)});
 box(1.2,.32,.06,label('EXIT →',256,72,'#1fa35b','#ffffff',48),7.2,2.4,-5.0,G,false);
 // flight board left
 box(4.4,1.8,.14,MB(0x0e1117),-4.6,3.0,-5.0,G);box(4.2,1.62,.01,new THREE.MeshBasicMaterial({map:ctex(512,200,(c)=>{c.fillStyle='#0e1117';c.fillRect(0,0,512,200);c.font='900 26px Inter';c.fillStyle='#f2c94c';c.fillText('ARRIVALS ✈',14,32);c.font='800 22px Inter';[['14:55','FLIGHT 12','LANDED','#7CFC9A'],['15:20','FLIGHT 7','ON TIME','#fff'],['15:45','FLIGHT 31','ON TIME','#fff'],['16:10','FLIGHT 9','DELAYED','#ff8a80']].forEach(([a,b,s,col],i)=>{const y=74+i*34;c.fillStyle='#fff';c.fillText(a,14,y);c.fillText(b,110,y);c.fillStyle=col;c.fillText(s,330,y)})})}),-4.6,3.0,-4.92,G,false);
 // benches, plants, pillars
 [-7.4,7.4].forEach(x=>[-3,3.5].forEach(z=>box(.7,7,.7,0xdfe3ea,x,3.5,z,G)));plant3(G,-8.2,-4.3,1.2);plant3(G,8.2,-4.3,1.2);plant3(G,-8.2,5,1);
 for(let k=0;k<3;k++)box(.6,.45,.6,0x2a6fd6,-7.6+k*.66,.45,1.2,G);box(2,.5,.08,0x2a6fd6,-6.94,.75,.9,G);
 // CAROUSEL
 const met=0x9aa3ae,dark=0x2a2c31,isl=0xc8ced6;
 box(2*LH,BY-.04,2*BR+.9,met,0,(BY-.04)/2,0,G);[-LH,LH].forEach(x=>cyl(BR+.45,BY-.04,met,x,(BY-.04)/2,0,G,32));
 box(2*LH,.04,2*BR+.8,dark,0,BY-.02,0,G,false);[-LH,LH].forEach(x=>cyl(BR+.4,.04,dark,x,BY-.02,0,G,32));
 box(2*LH,.9,2*BR-1.0,isl,0,.45,0,G);[-LH,LH].forEach(x=>cyl(BR-.5,.9,isl,x,.45,0,G,32));box(2*LH,.06,2*BR-.9,0xe4e8ee,0,.92,0,G,false);
 // rubber-flap tunnel on the island's back
 box(1.6,1.5,1.1,0x6b7686,0,.75+.2,-.2,G);for(let i=0;i<7;i++)box(.2,.9,.03,0x1d1f24,-.6+i*.2,.6,.36,G,false);
 // monitor on pole
 const mo=new THREE.Group();mo.position.set(-1.4,0,0);G.add(mo);cyl(.06,3.2,0x666666,0,2.2,0,mo,8);box(1.6,.8,.1,0x1b1f27,0,3.8,0,mo);box(1.5,.7,.01,label('BAGGAGE 3 · FLIGHT 12',512,240,'#1f6fd6','#ffffff',54),0,3.8,.06,mo,false);
 // slats
 for(let i=0;i<44;i++){const m=box(.36,.03,.8,0x3a3d44,0,BY+.01,0,G,false);BSLATS.push(m)}
 // bags
 const cols=[0x1f2833,0x2d6a4f,0x6c5ce7,0x111111,0xe67e22,0x34495e,0xb33939,0x2c3e50,0x16a085];
 cols.forEach((c,i)=>{const g=new THREE.Group();G.add(g);if(i%3==2){box(.5,.32,.32,c,0,.16,0,g);box(.3,.04,.04,0x222222,0,.36,0,g,false)}else{box(.62,.24,.42,c,0,.12,0,g);box(.2,.04,.06,0x222222,0,.26,0,g,false)}if(i==4)box(.1,.12,.02,MB(0xffd400),.3,.18,.22,g,false);BBAGS.push(g)});
 // waiting extras with trolleys
 [[0x8e44ad,0x2c3e50,0xe0c080,'pony',0xf6d7b4],[0x16a085,0x3b3f48,0x1a1a1a,'spiky',0x6b4428],[0xc0392b,0x22313f,0x5a3a20,'side',0xc68e64]].forEach(([s,p,h,st,sk],i)=>{const c=mkChar({shirt:s,pants:p,hair:h,style:st,skin:sk,shoes:0x333333});ARRW.push(c)});
})();
const GSUIT=new THREE.Group();SC.add(GSUIT);(function(g){box(.86,.3,.52,0xd62828,0,.15,0,g);box(.88,.04,.54,0x8e1c1c,0,.15,0,g,false);box(.3,.06,.06,0x333333,.46,.15,0,g,false);[-.3,.3].forEach(x=>box(.05,.31,.53,0xb02020,x,.155,0,g,false));box(.16,.1,.02,MB(0xffd400),-.2,.22,.27,g,false);g.visible=false})(GSUIT);
const GSTAND=GSUIT.clone();SC.add(GSTAND);GSTAND.visible=false;
const SIGN3=new THREE.Group();SC.add(SIGN3);box(1.05,.55,.03,label('GRAN 💛',480,250,'#ffffff','#d62828',84),0,0,0,SIGN3);SIGN3.visible=false;
const GRAN40=mkChar({shirt:0x8e6bbf,pants:0x4a4a5a,hair:0xe2e2e2,style:'bun',glasses:1,skin:0xf0c8a0,shoes:0x6b3a2a});addScarf(GRAN40,0xd62828);
const IVAN=mkChar({shirt:0x2c5f8a,pants:0x2f2f38,hair:0x2b1a10,style:'side',stubble:1,skin:0xd9a07a,shoes:0x5a3a20});
const MUM40=mkChar({shirt:0xe9b949,pants:0x3b4a6b,hair:0x2a1810,style:'pony',skin:0x8d5a3b,shoes:0xffffff});addLong(MUM40,0x2a1810);
function belt(t,sp=.55,skip=-1){const s0=t*sp;BSLATS.forEach((m,i)=>{const[x,z,ry]=beltPos(s0+i*BELTL/BSLATS.length);m.position.set(x,BY+.01,z);m.rotation.y=ry});
 BBAGS.forEach((g,i)=>{if(i==skip){g.visible=false;return}g.visible=true;const[x,z,ry]=beltPos(s0+1.1+i*BELTL/10);g.position.set(x,BY+.02,z);g.rotation.y=ry+(i%2?.2:-.15)})}
// a sitting character riding a suitcase on the belt at arc position s
function granRide(c,s,t,o={}){const[x,z,ry]=beltPos(s);GSUIT.visible=true;GSUIT.position.set(1400+x,BY+.02,z);GSUIT.rotation.y=ry;
 P(c,Object.assign({t,x:1400+x,y:.04,z,ry:ry+(o.turn||0),face:'happy:smile',aR:-.2,aL:-.2},o.p||{}));sitPose(c)}
function signAt(c){const ry=c.g.rotation.y,p=c.g.position;SIGN3.visible=true;SIGN3.position.set(p.x+Math.sin(ry)*.5,1.2,p.z+Math.cos(ry)*.5);SIGN3.rotation.set(0,ry,0)}
function arrMood(t,o={}){const d=C(o.door||0);ARRDOOR[0].position.x=4.2-.6-d*1.1;ARRDOOR[1].position.x=4.2+.6+d*1.1;ARR.userData.beacon.material.color.setHex(Math.sin(t*6)>0?0xff3030:0x551010);
 const W=[[-5.2,2.6,.5],[5.8,2.2,-.6],[-6.2,3.9,.3]];ARRW.forEach((c,i)=>{if(o.extras===0){c.g.visible=false;return}const[x,z,ry]=W[i];P(c,{t,x:1400+x,z,ry:ry+Math.sin(t*.7+i)*.25,face:i==1?'wide:o':'sleepy:flat',hold:i==0?'phone':null,aR:i==0?-1.3:null,hy:Math.sin(t*.9+i*2)*.3})})}
const _b3dg=begin3d;begin3d=function(s,o){[GSUIT,GSTAND,SIGN3].forEach(p=>p.visible=false);return _b3dg(s,o)};
