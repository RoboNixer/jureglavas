// 2026-12-07 14:00 HALF-HALF #11: YOUR MEMORY vs MEMOPAI (3D UP/DOWN split, first OUTDOOR split).
// Same dad, same frosty Friday night. Top = the hose stayed on the outside tap: the tap froze into an ICE FOUNTAIN and the lawn is an ice rink,
// Dad skates across in his dressing gown + slippers with a kettle; bottom = he texted Memopai, Friday 16:00 ping, hose unhooked + coiled, snowman.
// ---------- kit v26: garden3d (GARDEN set, SETS.garden at x=1000): back wall of a house (brick, back door with warm glass, window, gutter, snowy roof),
// patio, picket fences, snowy firs, shed, bird feeder, LAWN_S snow lawn / ICE glossy ice rink, brass outside TAP, HOSE_L hose lying on the lawn,
// HOSE_C hose coiled on a wall hook, ICEF ice fountain growing out of the tap (iceGrow(k)) + gutter icicles, KETTLE prop (kettleOn(c)),
// beanie(c,col), cast DADG (dressing gown, pyjamas, beard, blue beanie) + NELA (kid, yellow puffer, ginger ponytail, green scarf).
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),GX=1000,TAPX=GX+.6;
const GARDEN=new THREE.Group();SC.add(GARDEN);SETS.garden=[GARDEN,GX];
const PH=(c,o={})=>new THREE.MeshPhongMaterial(Object.assign({color:c,shininess:110,specular:0xffffff},o));
const LAWN_S=new THREE.Mesh(new THREE.PlaneGeometry(16,14),new THREE.MeshLambertMaterial({color:0xf1f5fa}));LAWN_S.rotation.x=-PI/2;LAWN_S.position.set(GX,.01,1.5);LAWN_S.receiveShadow=true;GARDEN.add(LAWN_S);
const ICE=new THREE.Mesh(new THREE.PlaneGeometry(16,14),PH(0x9fd6ee,{shininess:160}));ICE.rotation.x=-PI/2;ICE.position.set(GX,.02,1.5);ICE.receiveShadow=true;GARDEN.add(ICE);
// ice cracks / shine streaks on the rink
const ICELINES=new THREE.Group();ICE.add(ICELINES);
(function(){const tx=ctex(512,512,x=>{x.clearRect(0,0,512,512);x.strokeStyle='rgba(255,255,255,.75)';x.lineWidth=3;for(let i=0;i<26;i++){x.beginPath();let px=Math.random()*512,py=Math.random()*512;x.moveTo(px,py);for(let k=0;k<4;k++){px+=(Math.random()-.5)*90;py+=(Math.random()-.5)*90;x.lineTo(px,py)}x.stroke()}
 x.fillStyle='rgba(255,255,255,.35)';for(let i=0;i<10;i++){x.save();x.translate(Math.random()*512,Math.random()*512);x.rotate(-.6);x.fillRect(-60,-4,120,8);x.restore()}});
 const m=new THREE.Mesh(new THREE.PlaneGeometry(16,14),new THREE.MeshBasicMaterial({map:tx,transparent:true}));m.position.z=.005;ICELINES.add(m)})();
// back wall with bricks
(function(){const tx=ctex(512,256,x=>{x.fillStyle='#c98e6a';x.fillRect(0,0,512,256);for(let r=0;r<16;r++)for(let c=0;c<9;c++){const o=(r%2)*28;x.fillStyle=['#b97a58','#c4876a','#ad6f4f','#cf957a'][(r*7+c*3)%4];x.fillRect(c*60-o+2,r*16+2,56,12)}});
 const wall=box(13,5.4,.4,new THREE.MeshLambertMaterial({map:tx}),GX,2.7,-3.25,GARDEN);
 box(13.2,.2,.32,0x4b5563,GX,5.35,-2.95,GARDEN);// gutter
 const roof=box(13.6,.25,3.2,0x6b3a2e,GX,6.1,-3.9,GARDEN);roof.rotation.x=.55;const rs=box(13.6,.12,3.0,0xf4f8fc,GX,6.3,-3.85,GARDEN);rs.rotation.x=.55;
 box(1.3,2.3,.12,0xf2efe8,GX-1.75,1.15,-3.03,GARDEN);box(1.05,2.1,.12,0x2e5e4e,GX-1.75,1.06,-2.98,GARDEN);
 box(.55,.75,.02,new THREE.MeshBasicMaterial({color:0xffd98a}),GX-1.75,1.5,-2.91,GARDEN);box(.08,.08,.1,0xd4af37,GX-1.4,1.0,-2.9,GARDEN);
 box(1.6,.22,.7,0x9aa0a6,GX-1.75,.11,-2.7,GARDEN);
 box(1.9,1.4,.1,0xf7f7f7,GX+2.7,2.2,-3.03,GARDEN);box(1.66,1.16,.02,new THREE.MeshBasicMaterial({color:0xffe2a0}),GX+2.7,2.2,-2.96,GARDEN);
 box(.07,1.16,.05,0xf7f7f7,GX+2.7,2.2,-2.94,GARDEN);box(1.66,.07,.05,0xf7f7f7,GX+2.7,2.2,-2.94,GARDEN);box(2.1,.12,.3,0xf7f7f7,GX+2.7,1.45,-2.9,GARDEN);
 // little plant pots on the sill + a hanging lantern by the door
 [[2.1,0xe76f51],[2.7,0x2a9d8f],[3.3,0xe9c46a]].forEach(([dx,c])=>{cyl(.11,.18,c,GX+dx,1.6,-2.88,GARDEN);box(.14,.16,.14,0x2d6a4f,GX+dx,1.76,-2.88,GARDEN)});
 cyl(.03,.4,0x222222,GX-3.3,2.6,-2.95,GARDEN);box(.22,.3,.22,new THREE.MeshBasicMaterial({color:0xffc861}),GX-3.3,2.3,-2.9,GARDEN);
 box(5.6,.05,1.4,0x8d9196,GX-.6,.035,-2.35,GARDEN);// patio
})();
// outside tap (brass) + pipe
const TAP=new THREE.Group();GARDEN.add(TAP);box(.06,.7,.06,0x9ca3af,TAPX,.45,-3.0,TAP);box(.14,.14,.26,0xc9a227,TAPX,.8,-2.9,TAP);cyl(.04,.12,0xc9a227,TAPX,.68,-2.8,TAP);cyl(.09,.04,0xb91c1c,TAPX,.9,-2.9,TAP);
// hose lying on the lawn, still screwed onto the tap
function tube(pts,r,col,par){const cv=new THREE.CatmullRomCurve3(pts.map(p=>new THREE.Vector3(p[0],p[1],p[2])));const m=new THREE.Mesh(new THREE.TubeGeometry(cv,80,r,6,false),typeof col=='number'?ML(col):col);m.castShadow=true;par.add(m);return m}
const HOSE_L=new THREE.Group();GARDEN.add(HOSE_L);tube([[TAPX,.66,-2.8],[TAPX+.05,.2,-2.6],[TAPX+.4,.06,-2.1],[TAPX+1.3,.06,-1.7],[TAPX+1.8,.06,-.8],[TAPX+1.1,.06,-.1],[TAPX+.3,.06,-.5],[TAPX+.5,.06,-1.2],[TAPX+1.2,.06,-1.1],[TAPX+1.4,.06,-.5]],.05,0x2fa84f,HOSE_L);
const HOSE_C=new THREE.Group();GARDEN.add(HOSE_C);box(.08,.08,.3,0x374151,GX+1.7,1.55,-2.95,HOSE_C);
for(let i=0;i<4;i++){const m=new THREE.Mesh(new THREE.TorusGeometry(.34-i*.015,.05,6,22),ML(0x2fa84f));m.position.set(GX+1.7+i*.01,1.25-i*.02,-2.9+i*.05);m.castShadow=true;HOSE_C.add(m)}
// ice fountain: crystal spikes out of the tap, a frozen arc of spray landing in an ice mound, icicles under the tap + along the gutter
const ICEF=new THREE.Group();GARDEN.add(ICEF);const ICEM=PH(0xcff0ff,{transparent:true,opacity:.82,shininess:180,flatShading:true});const SPK=[];
(function(){const sp=[[0,1.5,0,0],[.25,1.1,.35,-.2],[-.22,1.0,-.4,.1],[.1,.8,.6,.3],[-.1,.7,-.7,-.3],[.35,.6,.9,0],[-.3,.55,-.9,.2],[0,1.2,.15,.45],[.15,.9,-.2,-.5]];
 sp.forEach(([dx,h,rz,rx])=>{const m=new THREE.Mesh(new THREE.ConeGeometry(.12,h,5),ICEM);m.geometry.translate(0,h/2,0);m.position.set(TAPX+dx*.4,.82,-2.72);m.rotation.set(rx,0,rz);ICEF.add(m);SPK.push(m)});
 const arc=tube([[TAPX,.9,-2.7],[TAPX+.5,1.9,-2.3],[TAPX+1.2,1.6,-1.8],[TAPX+1.7,.6,-1.45],[TAPX+1.85,.05,-1.35]],.08,ICEM,ICEF);SPK.push(arc);
 const mound=new THREE.Mesh(new THREE.IcosahedronGeometry(.5,1),ICEM);mound.scale.set(1,.45,1);mound.position.set(TAPX+1.85,.05,-1.35);ICEF.add(mound);SPK.push(mound);
 for(let i=0;i<6;i++){const m=new THREE.Mesh(new THREE.ConeGeometry(.05,.3+i%3*.15,5),ICEM);m.rotation.x=PI;m.position.set(TAPX-.12+i*.05,.62-(.15+i%3*.07),-2.78);ICEF.add(m)}
 for(let i=0;i<34;i++){const L=.25+((i*37)%11)/11*.7;const m=new THREE.Mesh(new THREE.ConeGeometry(.06,L,5),ICEM);m.rotation.x=PI;m.position.set(GX-6+i*.36,5.25-L/2,-2.85);ICEF.add(m)}})();
function iceGrow(k){SPK.forEach((m,i)=>{const kk=C(k*1.4-i*.04);m.scale.set(Math.max(.01,kk),Math.max(.01,kk),Math.max(.01,kk))})}
// picket fences, firs, shed, bird feeder, snow heaps
(function(){for(const sx of[-1,1])for(let z=-3;z<5;z+=.42){box(.14,1.1,.06,0x9c7b55,GX+sx*6,.55,z,GARDEN);box(.16,.06,.1,0xf4f8fc,GX+sx*6,1.13,z,GARDEN,false)}
 for(const sx of[-1,1]){box(.06,.08,8,0x8a6a45,GX+sx*6,.75,1,GARDEN);box(.06,.08,8,0x8a6a45,GX+sx*6,.3,1,GARDEN)}
 [[GX-4.7,-1.6,1.1],[GX+4.9,.2,1.25],[GX-5.2,1.8,.85]].forEach(([x,z,s])=>{cyl(.12*s,.6*s,0x5b3a22,x,.3*s,z,GARDEN);[[1.0,.9],[.8,1.6],[.55,2.25]].forEach(([r,y])=>{const c=new THREE.Mesh(new THREE.ConeGeometry(r*s,1.0*s,7),ML(0x1f5e3a));c.position.set(x,y*s,z);c.castShadow=true;GARDEN.add(c);const w=new THREE.Mesh(new THREE.ConeGeometry(r*s*.7,.35*s,7),ML(0xf4f8fc));w.position.set(x,(y+.36)*s,z);GARDEN.add(w)})});
 box(1.9,2.0,1.5,0x7a5a3a,GX+4.3,1.0,-2.1,GARDEN);const sr=box(2.2,.15,1.9,0x3d3d3d,GX+4.3,2.15,-2.1,GARDEN);box(2.2,.1,1.9,0xf4f8fc,GX+4.3,2.26,-2.1,GARDEN);box(.7,1.4,.05,0x5c4129,GX+4.0,.7,-1.34,GARDEN);
 cyl(.04,1.7,0x5b3a22,GX-3.4,.85,.4,GARDEN);box(.5,.3,.4,0xb5651d,GX-3.4,1.8,.4,GARDEN);box(.6,.08,.5,0xf4f8fc,GX-3.4,2.0,.4,GARDEN);
 [[GX-5.3,-.5,.7],[GX+5.3,2.4,.8],[GX-3.8,-2.6,.6],[GX+3.6,-1.0,.5]].forEach(([x,z,r])=>{const m=new THREE.Mesh(new THREE.IcosahedronGeometry(r,1),new THREE.MeshLambertMaterial({color:0xf4f8fc,flatShading:true}));m.scale.y=.4;m.position.set(x,0,z);GARDEN.add(m)})})();
// a robin on the feeder that hops
const ROBIN=new THREE.Group();GARDEN.add(ROBIN);box(.16,.14,.22,0x6b4f3a,0,0,0,ROBIN);box(.12,.1,.04,0xe4572e,0,-.01,.11,ROBIN,false);box(.1,.1,.1,0x6b4f3a,0,.1,.08,ROBIN);box(.04,.03,.06,0xf4a261,0,.1,.15,ROBIN,false);ROBIN.position.set(GX-3.4,2.12,.45);
// kettle prop + beanie
const KETTLE=new THREE.Group();(function(){const b=new THREE.Mesh(new THREE.CylinderGeometry(.11,.14,.24,10),PH(0xd8dde3));KETTLE.add(b);box(.05,.05,.16,0xd8dde3,0,.02,.16,KETTLE);box(.04,.12,.18,0x222222,0,.16,-.02,KETTLE);KETTLE.visible=false})();
function kettleOn(c,on=1){if(KETTLE.parent!==c.AL)c.AL.add(KETTLE);KETTLE.position.set(0,-.82,.06);KETTLE.visible=!!on}
function beanie(c,col,pom=0xffffff){box(.62,.26,.56,col,0,.74,0,c.hd);box(.64,.08,.58,0xffffff,0,.62,0,c.hd);box(.14,.14,.14,pom,0,.92,0,c.hd)}
const DADG=mkChar({shirt:0x8e2b3a,pants:0x5b6d8f,hair:0x1d1d1d,style:'side',skin:0x8d5a3b,shoes:0x6b4a2b});addBeard(DADG,0x1d1d1d);beanie(DADG,0x2e86de);box(.66,.07,.38,0xf2c94c,0,.86,0,DADG.body);
const NELA=mkChar({shirt:0xffc93c,pants:0x2d3a5a,hair:0xb5532a,style:'pony',skin:0xf3c9a5,shoes:0xe74c3c});addScarf(NELA,0x2ecc71);
const _b3g=begin3d;begin3d=function(s,o){KETTLE.visible=false;SNOWMEN.forEach(g=>g.visible=false);return _b3g(s,o)};

// ---------- 2D helpers ----------
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:80px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1560));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
function chip(text,y,a,bg='#1e2a44',fg='#fff',cx=540){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font="900 40px 'Inter Display',Inter,'Noto Color Emoji'";const w=Math.min(720,X.measureText(text).width+64);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=18;rr(cx-w/2,y-36,w,72,36,bg,0);X.shadowColor='transparent';txt(text,cx,y+2,40,fg,0,'900 ');X.restore()}
function flakes(t,y0,h,n=46){UI();X.save();X.fillStyle='rgba(255,255,255,.85)';for(let i=0;i<n;i++){const sp=40+(i*53)%60,x=((i*197.3)+Math.sin(t*.9+i)*30)%1080,y=y0+((i*131.7+t*sp)%h);const r=2+(i%4);X.globalAlpha=.4+(i%5)*.12;X.beginPath();X.arc(x,y,r,0,7);X.fill()}X.restore()}
function memoNote(cx,y,a,title,body){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.translate(cx,y+(1-eo(C(a)))*-30);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=24;rr(-230,-95,460,200,36,'#ffffff',0);X.shadowColor='transparent';
 avatar(-172,-40,34,4);txt('Memopai',-124,-54,30,'#111',0,'900 ','left');txt(title,-124,-18,22,'#6b7280',0,'600 ','left');txt(body,-200,50,30,'#111',0,'800 ','left');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1062);return _b3t(s,o)};
const LBL={lt:'Your memory 😩',lb:'Memopai 😌',lbY:1580,grey:0};

// ---------- the garden, framed for one half. half -1 = frozen (forgot), 1 = sorted ----------
// o: d dist, a orbit, cy cam height add, ly look add, ice 0..1, dad: 'skate'|'fall'|'walk'|'phone'|'coil'|'roll'|'snow', kid
function garden(tt,half,o={}){const fz=half<0;begin3d('garden',{bg:fz?0x9fb4cc:0xc4dcf2,dim:fz?.85:1.05});
 ICE.visible=fz&&(o.ice==null||o.ice>0);LAWN_S.visible=!ICE.visible;ICE.material.opacity=1;HOSE_L.visible=fz||o.hoseL;HOSE_C.visible=!HOSE_L.visible;ICEF.visible=fz;if(fz)iceGrow(o.ice==null?1:o.ice);
 ROBIN.position.y=2.12+Math.abs(Math.sin(tt*3.1))*(Math.sin(tt*.7)>0?.06:0);ROBIN.rotation.y=Math.sin(tt*.9)*.8;
 const dd=o.dad||(fz?'skate':'snow');let dx=GX-.6,dz=-.6;DADG.g.rotation.x=0;DADG.g.rotation.z=0;
 if(dd=='skate'){const ph=tt*1.1;dx=GX-.8+Math.sin(ph)*.55;P(DADG,{t:tt,x:dx,z:-.3,ry:Math.cos(ph)>0?1.2:-1.2,aL:-1.4+Math.sin(tt*6)*.9,aR:-2.6+Math.sin(tt*7+1)*.8,face:'wide:o',lean:Math.sin(tt*5)*.12,hop:Math.abs(Math.sin(tt*5))*.04});DADG.g.rotation.z=Math.sin(tt*5)*.18;kettleOn(DADG)}
 else if(dd=='fall'){const k=C(o.fk||0);P(DADG,{t:tt,x:GX-.9,z:-.3,ry:.4,y:-k*.75,aL:-1.4-k*1.2,aR:-2.0-k*1.0,face:k>.5?'sad:open':'wide:o'});DADG.g.rotation.x=-k*1.15;kettleOn(DADG)}
 else if(dd=='walk'){const k=C(o.wk||0);P(DADG,{t:tt,x:lerp(GX-1.9,GX-.2,k),z:-1.6,ry:PI/2,walk:k<1?tt:null,aR:o.wave?-2.4+Math.sin(tt*9)*.4:-.3,face:o.wave?'happy:smile':'happy:smile'})}
 else if(dd=='phone'){P(DADG,{t:tt,x:GX-1.2,z:-1.6,ry:.35,hold:'phone',aR:-1.55,aL:-.4,face:o.grin?'happy:grin':'happy:smile',hy:Math.sin(tt)*.12})}
 else if(dd=='coil'){const k=C(o.ck||0);P(DADG,{t:tt,x:GX+1.2,z:-2.2,ry:PI+.2,aR:-1.6-Math.sin(tt*6)*.4*(k<1),aL:-1.4,face:'happy:smile'})}
 else if(dd=='roll'){P(DADG,{t:tt,x:GX+.5,z:-.4,ry:.9,aR:-1.3,aL:-1.3,lean:.25,face:'happy:grin',walk:tt,wsp:5})}
 else{P(DADG,{t:tt,x:GX+.6,z:-.5,ry:.7,aR:o.hi?-2.9:-1.2+Math.sin(tt*2)*.2,aL:-.6,face:'happy:grin',hop:o.hi?Math.abs(Math.sin(tt*6))*.06:0})}
 // the kid
 if(fz){P(NELA,{t:tt,x:GX-1.75,z:-2.3,ry:.25,s:.72,aR:-2.7,zR:.2,face:o.kidTalk?'wide:open':'wide:o',talk:o.kidTalk?tt:0,hop:o.kidTalk?Math.abs(Math.sin(tt*6))*.05:0})}
 else if(o.kid!==0){P(NELA,{t:tt,x:GX+2.2,z:-.2,ry:-.9,s:.72,aR:o.hi?-2.9:-1.0+Math.sin(tt*3)*.3,aL:-.8,face:'happy:grin',hop:Math.abs(Math.sin(tt*4))*.05})}
 // snowman (bottom): k grows
 if(!fz&&o.sm!==0)snowman(0,GX+1.35,-.15,.3,tt,{scarf:0xe63946,hat:o.smHat?0x2e86de:null,hs:'beanie',k:o.sm==null?1:o.sm});
 const d=(o.d||10)*1.25,a=o.a||0,lx=GX+.2+(o.lx||0),lz=-1.3;cam3(tt,[lx+Math.sin(a)*d,2.3+(o.cy||0),lz+Math.cos(a)*d],[lx,1.45+(o.ly||0)+(fz?.35:-1.1),lz],50,.3);
 // grade the half: cold blue vs warm
 UI();X.save();X.globalCompositeOperation=fz?'multiply':'soft-light';X.fillStyle=fz?'rgba(150,180,225,.35)':'rgba(255,190,110,.35)';X.fillRect(0,0,1080,1920);X.restore();flakes(tt,fz?0:960,960,fz?60:34)}

// A HOOK: top = ice-rink garden, ice fountain from the tap, dad skating with a kettle, kid at the door shouting; bottom = snowman, dad + kid laughing
function shotA(t,r,still){const R=still?1.2:r,k=eio(C(R/4));
 split3UDd(t,tt=>garden(tt,-1,{kidTalk:!still,d:lerp(10.5,9.4,k),a:lerp(-.15,.05,k)}),tt=>garden(tt,1,{d:lerp(10.5,9.4,k),a:lerp(.15,-.05,k)}),LBL);
 chip('🧊 −6°C · SAT 08:00',885,still?1:C((r-.3)/.3),'#1e3a5f','#fff',540);if(still)return;
 popTxt([720,620],'⛲ TAP?!',(r-1.2)/2.2,'#cff0ff',58)}
sh(0,(t,r)=>shotA(t,r,0));
// B 'Same dad. Same frosty night. Only one forgot the garden hose.' both cameras crane up + orbit, hose highlighted
sh(T('h1'),(t,r)=>{const dur=T('s1')-T('h1'),k=eio(C(r/dur));
 split3UDd(t,tt=>garden(tt,-1,{d:lerp(9.4,11.5,k),a:lerp(.05,-.4,k),cy:lerp(0,1.6,k)}),tt=>garden(tt,1,{dad:'roll',sm:.6+k*.4,d:lerp(9.4,11.5,k),a:lerp(-.05,.4,k),cy:lerp(0,1.6,k)}),LBL);
 chip('🟢 Hose still on the tap',885,C((r-1.4)/.3),'#c0392b','#fff',540)});
// C 'Friday, frost on the way. I'll unhook it later... Your memory said nothing.' top: FRIDAY flashback, ice 0 -> grows over the night; dad walks past the hose, waves it off
sh(T('s1'),(t,r)=>{const dur=T('s2')-T('s1'),k=eio(C(r/dur)),night=C((r-1.9)/1.6);
 split3UDd(t,tt=>{garden(tt,-1,{dad:r<2.2?'walk':'skate',wk:r/2.2,wave:r>.9&&r<2.2,ice:night,kid:0,d:lerp(10,9,k),a:lerp(-.3,.1,k)});},tt=>garden(tt,1,{dad:'phone',sm:0,kid:0,hoseL:1,d:lerp(10,9.2,k),a:lerp(.3,.05,k)}),LBL);
 chip(r<2.0?'FRI 08:10 · Frost tonight ❄️':(r<3.2?'FRI 23:00 🥶':'SAT 08:00 🧊'),885,1,r<2.0?'#1e2a44':'#1e3a5f','#fff',540);
 popTxt([700,520],'"Later" 👋',(r-.9)/1.6,'#ffffff',54)});
// D 'Or you text Memopai once. It's a reminder friend in your WhatsApp.' bottom: Dad on the back step with his phone, the message + ✅
sh(T('s2'),(t,r)=>{const dur=T('s3')-T('s2');split3UDd(t,tt=>garden(tt,-1,{d:9.6,a:-.1}),tt=>garden(tt,1,{dad:'phone',grin:r>2.4,sm:0,kid:0,hoseL:1,d:lerp(8.8,7.6,C(r/dur)),a:.2,lx:-1.4,ly:-.1}),LBL);
 steps3(1,C((r-.2)/.35),{y:1112});UI();
 waBubble(890,1330,600,"Today at 16:00 remind me: unhook the hose 🧊",1,C((r-.5)/.3),'08:12');
 chip('✅ Got it! Today · 16:00',1566,C((r-2.2)/.3),'#ffffff','#111',540)});
// E 'Friday at five, it pings. Hose off, tap shut, before dark.' top: dad slips and falls; bottom: 17:00 ping, hose coiled on the hook
sh(T('s3'),(t,r)=>{const dur=T('p1')-T('s3');
 split3UDd(t,tt=>garden(tt,-1,{dad:r>1.0?'fall':'skate',fk:(r-1.0)/.5,d:lerp(9.4,8.4,C(r/dur)),a:.15}),tt=>garden(tt,1,{dad:'coil',ck:(r-1.2)/1.4,hoseL:r<1.3,sm:0,kid:0,d:lerp(9,8,C(r/dur)),a:-.2,lx:.8}),LBL);
 if(r>1.1&&r<1.7)popTxt([380,560],'BONK! 💥',(r-1.1)/.6,'#ffd23f',64);
 memoNote(540,1400,C((r-.2)/.3)*(1-C((r-1.4)/.3)),'Fri · 16:00','🧊 Unhook the hose');
 steps3(r<1.5?2:3,1,{y:1112,labels:['You text Memopai 💬','It pings at 16:00 ⏰','Hose off ✅']})});
// F 'Same frost. Only one dad's skating in his slippers.' warm half takes over, snowman gets Dad's beanie, high five
sh(T('p1'),(t,r)=>{const dy=lerp(960,0,eio(C((r-.3)/1.0)));if(dy<500)capLow();const hi=r>1.6;
 split3UDd(t,tt=>garden(tt,-1,{dad:'skate'}),tt=>garden(tt,1,{hi,smHat:r>1.2,d:lerp(8.4,7.4,eio(C(r/3))),a:lerp(-.3,.2,eio(C(r/3))),lx:1.0,ly:dy<10?.9:0}),Object.assign({dy},LBL));
 sparkles(540,820,C((r-1.6)/1.2),14,340);chip('Hose off. Snowman on. 😌',460,C((r-1.6)/.35),'#1faa59')});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
sh(1000,(t,r)=>shotA(t,1.2,1));
// clean label-free stills for posts
sh(2000,(t,r)=>{garden(t,-1,{d:9.4,a:0})});
sh(2100,(t,r)=>{garden(t,1,{d:9.4,a:0})});
