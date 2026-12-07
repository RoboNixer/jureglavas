// ---------- JUNGLE kit v22 (2026-12-05 16:00 POLICEMAN 'He watered his neighbours' plants'): a living room grown into a JUNGLE inside the HOME set (x=500).
// jungle(t,{g:0..1 growth, night:1, cops:0|1, tape:1, cuffs:0|1}) : monsteras, a ceiling-high FICUS (world x 499, z -1.4), ferns, hanging vines over the window,
// a tomato plant on the dining table, ivy creeping over the TV, pothos trails; every leaf sways. NIGHT window sky + red/blue cop light washes.
// Props: SUITC(col) ski suitcase, CAN3 watering can (green), TMEAS tape measure (yellow, .tape strip scales), FCUFF giant cuffs on the ficus trunk, CTAPE crime tape round the ficus.
// Cast: HORV (Mr Horvat: navy ski jacket, beanie, glasses, stubble), HMRS (Mrs Horvat: red ski jacket, bun), LUKA (neighbour: green cardigan, curly hair, slippers).
const JUNG=new THREE.Group();HOME.add(JUNG);const JLEAF=[];let FICUS,FICT,NSKY,JCOPL=[];
(function(){const G=JUNG;const greens=[0x2f8a4a,0x3fa55a,0x267a3e,0x4cb86a,0x1f6b35];
 const leafM=greens.map(c=>new THREE.MeshLambertMaterial({color:c,side:THREE.DoubleSide}));
 const pot=(x,z,s,col)=>{const g=new THREE.Group();g.position.set(x,0,z);g.scale.set(s,s,s);G.add(g);const p=new THREE.Mesh(new THREE.CylinderGeometry(.26,.2,.45,8),ML(col||0xc8643c));p.position.y=.22;p.castShadow=true;g.add(p);box(.44,.04,.44,0x5a3a22,0,.44,0,g,false);return g};
 // monstera: split heart leaves on long stems
 const monstera=(x,z,s,n=9)=>{const g=pot(x,z,s,0xe9e2d0);for(let i=0;i<n;i++){const st=new THREE.Group();st.position.y=.45;st.rotation.set(Math.cos(i*2.4)*.7,i*2.4,0);g.add(st);
   box(.04,1.1+(i%3)*.35,.04,0x3b7a3a,0,.55+(i%3)*.17,0,st,false);const L=new THREE.Group();L.position.y=1.1+(i%3)*.35;st.add(L);
   const lf=new THREE.Mesh(new THREE.CircleGeometry(.42,7),leafM[i%5]);lf.rotation.x=-1.0;L.add(lf);for(let k=0;k<3;k++){const cut=box(.05,.02,.3,0x1e2a20,-.18+k*.18,.01,.1,L,false);cut.visible=false}
   JLEAF.push({o:st,b:st.rotation.x,ph:i})}return g};
 // fern: arching fronds
 const fern=(x,y,z,s)=>{const g=new THREE.Group();g.position.set(x,y,z);g.scale.set(s,s,s);G.add(g);box(.4,.35,.4,0x9a6b4a,0,.17,0,g);for(let i=0;i<12;i++){const f=new THREE.Group();f.position.y=.35;f.rotation.set(1.0,i*.52,0);g.add(f);
   for(let k=0;k<6;k++){const l=box(.32-k*.04,.02,.09,greens[(i+k)%5],0,0,.12+k*.13,f,false);l.rotation.x=-k*.12}JLEAF.push({o:f,b:1.0,ph:i*.7})}return g};
 // big ficus (the suspect) with foliage blobs
 FICUS=new THREE.Group();FICUS.position.set(-1.0,0,-1.5);G.add(FICUS);const fp=pot(0,0,1.6,0x8a3c2a);fp.position.set(0,0,0);G.remove(fp);FICUS.add(fp);
 FICT=new THREE.Group();FICUS.add(FICT);cyl(.12,3.6,0x7a5232,0,2.4,0,FICT,7);[[.5,2.6,.2],[-.55,3.2,-.1],[.35,3.9,.25],[-.3,4.4,.1]].forEach(([x,y,z])=>{const b=box(.07,.9,.07,0x7a5232,x*.5,y,z*.5,FICT);b.rotation.z=-x*1.4});
 const blob=new THREE.IcosahedronGeometry(.62,0);[[0,4.4,0,1.3],[.8,3.8,.3,1],[-.85,3.5,.2,1.05],[.5,2.9,-.4,.85],[-.5,4.9,-.2,.9],[.9,4.7,.1,.8],[-1.0,4.3,.4,.75],[0,3.3,.6,.8],[.2,5.3,.2,.7]].forEach(([x,y,z,s],i)=>{
   const m=new THREE.Mesh(blob,leafM[i%5]);m.position.set(x,y,z);m.scale.set(s*1.3,s*1.1,s*1.3);m.castShadow=true;FICT.add(m);JLEAF.push({o:m,b:0,ph:i,blob:1})});
 // monsteras + ferns around the room
 monstera(-4.6,-1.4,1.7,11);monstera(1.0,-3.0,1.5,10);monstera(-5.2,1.2,1.4,9);monstera(4.8,-1.6,1.6,10);monstera(1.6,1.6,1.2,8);monstera(-3.4,1.4,1.5,10);monstera(3.6,1.0,1.6,11);monstera(-2.6,-3.2,1.4,9);monstera(3.2,-2.6,1.3,9);monstera(-5.3,-3.3,1.6,10);fern(0.6,0,0.2,1.2);fern(-2.2,0,1.0,1.1);
 fern(-3.4,.7,-2.7,1.3);fern(-1.6,.7,-2.7,1.1);fern(2.2,.82,-.9,.9);fern(-5.6,1.95,.2,1.0);fern(5.0,.95,-3.4,1.0);
 // vines hanging from the top of the back wall + over the window, and ivy creeping up the walls
 for(let i=0;i<22;i++){const v=new THREE.Group();v.position.set(-5.6+i*.52,5.6,-3.7+(i%2)*.08);G.add(v);const len=1.2+((i*37)%10)/10*2.2;
   for(let k=0;k<len/.22;k++){const l=box(.16,.02,.12,greens[(i+k)%5],((k%2)?.06:-.06),-k*.22,.04,v,false);l.rotation.set(1.2,0,(k%2?.5:-.5))}JLEAF.push({o:v,b:0,ph:i*.9,vine:1})}
 for(let i=0;i<40;i++){const y=.3+((i*53)%40)/40*4.4,z=-3.6+((i*29)%30)/30*5;const l=box(.02,.18,.2,greens[i%5],-5.82,y,z,G,false);l.rotation.x=i}
 for(let i=0;i<30;i++){const x=-5.5+((i*41)%30)/30*11,y=.3+((i*17)%30)/30*3.6;const l=box(.2,.18,.02,greens[i%5],x,y,-3.82,G,false);l.rotation.z=i}
 // tomato plant on the dining table + pothos over the fridge
 const tom=new THREE.Group();tom.position.set(2.8,.8,-.9);G.add(tom);box(.3,.25,.3,0xc8643c,0,.12,0,tom);for(let i=0;i<7;i++){const s=box(.03,1.0,.03,0x3b7a3a,Math.sin(i)*.1,.7,Math.cos(i)*.1,tom,false);s.rotation.set(Math.cos(i)*.4,0,Math.sin(i*2)*.4)}
 const tg=new THREE.IcosahedronGeometry(.08,0);for(let i=0;i<14;i++){const r=new THREE.Mesh(tg,ML(0xe53935));r.position.set(Math.sin(i*1.7)*.32,.5+((i*7)%10)/10*.8,Math.cos(i*1.7)*.32);tom.add(r)}
 for(let i=0;i<14;i++){const l=box(.18,.02,.14,greens[i%5],4.9+Math.sin(i)*.4,2.35-i*.12,-2.9,G,false);l.rotation.set(1.3,0,i)}
 // night sky over the window (in front of HOMESKY) + cop light washes
 NSKY=new THREE.Mesh(new THREE.PlaneGeometry(3.4,2.4),new THREE.MeshBasicMaterial({map:ctex(512,384,(c)=>{const gr=c.createLinearGradient(0,0,0,384);gr.addColorStop(0,'#0c1433');gr.addColorStop(1,'#2b3a6b');c.fillStyle=gr;c.fillRect(0,0,512,384);
   c.fillStyle='#fff';for(let i=0;i<60;i++){c.globalAlpha=.4+rnd(i)*.6;c.fillRect(rnd(i+3)*512,rnd(i+7)*230,2,2)}c.globalAlpha=1;c.fillStyle='#f4f1d0';c.beginPath();c.arc(410,80,26,0,7);c.fill();
   for(let i=0;i<10;i++){const w=36+rnd(i)*40,h=80+rnd(i+3)*150,x=i*54-8;c.fillStyle='#1a2140';c.fillRect(x,384-h,w,h);c.fillStyle='#ffd27a';for(let yy=384-h+10;yy<370;yy+=20)for(let xx=x+6;xx<x+w-8;xx+=12)if(rnd(xx*3+yy)>.6)c.fillRect(xx,yy,6,9)}})}));
 NSKY.position.set(-2.5,3.25,-3.85);G.add(NSKY);
 [0xff2a2a,0x2a5bff].forEach((c,i)=>{const l=new THREE.PointLight(c,0,12);l.position.set(-2.5+i*1.2,3.2,-2.6);G.add(l);JCOPL.push(l)});
})();
// props
function SUITC(col){const g=new THREE.Group();SC.add(g);box(.62,.82,.3,col,0,.5,0,g);box(.64,.05,.32,0x222222,0,.62,0,g,false);box(.05,.36,.05,0x333333,-.14,1.06,0,g,false);box(.05,.36,.05,0x333333,.14,1.06,0,g,false);box(.33,.05,.06,0x333333,0,1.24,0,g,false);
 [-.22,.22].forEach(x=>cyl(.05,.05,0x111111,x,.06,.12,g,8).rotation.z=Math.PI/2);box(.18,.12,.02,0xffffff,.12,.65,.16,g,false);g.visible=false;return g}
const SUIT1=SUITC(0xe0457b),SUIT2=SUITC(0x2fb5c8);
const CAN3=new THREE.Group();SC.add(CAN3);(function(){const b=new THREE.Mesh(new THREE.CylinderGeometry(.16,.18,.3,10),ML(0x2fa866));CAN3.add(b);const sp=box(.05,.05,.42,0x2fa866,0,.06,.28,CAN3,false);sp.rotation.x=-.6;box(.12,.1,.04,0x2fa866,0,.18,.48,CAN3,false);
 const h=new THREE.Mesh(new THREE.TorusGeometry(.12,.025,5,10,Math.PI),ML(0x1f7a48));h.position.set(0,.16,-.08);h.rotation.y=Math.PI/2;CAN3.add(h);CAN3.visible=false})();
const TMEAS=new THREE.Group();SC.add(TMEAS);(function(){box(.18,.18,.08,0xf2c41a,0,0,0,TMEAS);box(.1,.1,.09,0x222222,0,0,0,TMEAS,false);const s=new THREE.Group();TMEAS.add(s);box(.06,1,.01,0xffe14d,0,.5,0,s,false);
 for(let i=0;i<10;i++)box(.07,.01,.012,0x222222,0,i*.1+.05,0,s,false);TMEAS.tape=s;TMEAS.visible=false})();
const FCUFF=new THREE.Group();FICUS.add(FCUFF);(function(){[0,.42].forEach(dx=>{const r=new THREE.Mesh(new THREE.TorusGeometry(.2,.04,6,14),ML(0xc8ccd2));r.position.set(dx-.2,1.5,.2);FCUFF.add(r)});box(.26,.04,.04,0xb0b4ba,0,1.5,.2,FCUFF,false);FCUFF.visible=false})();
const CTAPE=new THREE.Group();FICUS.add(CTAPE);(function(){const tx=ctex(512,32,(c)=>{for(let i=0;i<16;i++){c.fillStyle=i%2?'#111':'#ffd400';c.beginPath();c.moveTo(i*32,0);c.lineTo(i*32+32,0);c.lineTo(i*32+16,32);c.lineTo(i*32-16,32);c.fill()}c.fillStyle='#ffd400';c.fillRect(150,6,212,20);c.fillStyle='#111';c.font='900 18px Inter';c.textAlign='center';c.fillText('POLICE LINE · DO NOT CROSS',256,23)},[2,1]);
 const m=new THREE.MeshBasicMaterial({map:tx,side:THREE.DoubleSide});for(let i=0;i<4;i++){const a=i*Math.PI/2;const p=new THREE.Mesh(new THREE.PlaneGeometry(2.1,.14),m);p.position.set(Math.sin(a)*1.05,1.1+(i%2)*.06,Math.cos(a)*1.05);p.rotation.y=a+Math.PI/2;CTAPE.add(p)}
 [[1,1],[1,-1],[-1,1],[-1,-1]].forEach(([a,b])=>box(.06,1.2,.06,0xffd400,a*1.05*.707+a*.32,.6,b*1.05*.707+b*.32,CTAPE,false));CTAPE.visible=false})();
const _b3dj=begin3d;begin3d=function(s,o){[SUIT1,SUIT2,CAN3,TMEAS].forEach(p=>p.visible=false);return _b3dj(s,o)};
// jungle state: g = growth 0..1 (0.25 = normal houseplants), sway, night window, cop lights
function jungle(t,o={}){const g=o.g!=null?o.g:1;JUNG.visible=true;const k=lerp(.25,1.3,g);
 JUNG.children.forEach(c=>{if(c!==FICUS&&c!==NSKY&&c.type==='Group'&&c.position.y<1.5)c.scale.setScalar((c.userData.s0||(c.userData.s0=c.scale.x))*k)});
 FICUS.scale.setScalar(lerp(.35,1,g));
 JLEAF.forEach(l=>{const w=Math.sin(t*1.6+l.ph)*.06;if(l.blob)l.o.rotation.set(w,l.ph,w*.5);else if(l.vine)l.o.rotation.z=w*.8;else l.o.rotation.x=l.b+w});
 NSKY.visible=!!o.night;CTAPE.visible=!!o.tape;FCUFF.visible=!!o.cuffs;
 const ph=Math.floor(t*6)%2;JCOPL[0].intensity=o.cops?(ph?2.2:.3):0;JCOPL[1].intensity=o.cops?(ph?.3:2.2):0;
 if(o.night){SC.background=new THREE.Color(0x101830);HEMI.intensity=.7;HEMI.color.set(0xd8deff);HEMI.groundColor&&HEMI.groundColor.set(0x40506a);SUN.intensity=.55;SUN.color.set(0xffe2b8)}
}
function addCurls(c,col){for(let i=0;i<9;i++)box(.17,.17,.17,col,-.22+(i%3)*.22,.66+Math.floor(i/3)*.03,-.18+Math.floor(i/3)*.18,c.hd)}
const HORV=mkChar({shirt:0x22407a,pants:0x2c2c34,glasses:1,stubble:1,hair:0x3a2a1a,skin:0xf0c49a,shoes:0x222222});addBeanie(HORV,0xe0457b);
const HMRS=mkChar({shirt:0xd63a3a,pants:0x2b2b44,hair:0x6b3a1f,style:'bun',skin:0xc58a5e,shoes:0xffffff});
const LUKA=mkChar({shirt:0x5f9e4f,pants:0x6a5a48,skin:0xe2b08a,shoes:0x8a6a4a});addCurls(LUKA,0x2a1a10);
