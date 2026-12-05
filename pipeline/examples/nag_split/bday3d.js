// ---------- kit v13 (2026-12-03 14:00 HALF-HALF 'Family group chat vs Memopai'): split3UDd() = 3D UP/DOWN split with an animated divider,
// CAKE3 birthday cake (cakeAt(x,z,{melt,lit,t})) with 8 candles whose flames flicker and melt down, PHAT3 party hat (hatOn(c,col)),
// cast GPA2 (bald, white beard, glasses, wine cardigan) + MUM7 (long dark hair, coral jumper), 2D groupChat() card with a meme flood, kidPhone() cards.
const CAKE3=new THREE.Group();SC.add(CAKE3);const CANDLES=[];
(function(){const G=CAKE3;cyl(.42,.04,0xffffff,0,.02,0,G,24);cyl(.34,.22,0xf7c6d9,0,.15,0,G,24);cyl(.35,.04,0xffffff,0,.27,0,G,24);
 for(let i=0;i<12;i++){const a=i/12*Math.PI*2;box(.05,.07,.05,0xffffff,Math.cos(a)*.33,.24,Math.sin(a)*.33,G,false)}
 for(let i=0;i<8;i++){const a=i/8*Math.PI*2,g=new THREE.Group();g.position.set(Math.cos(a)*.2,.29,Math.sin(a)*.2);G.add(g);
  const st=box(.035,.16,.035,[0x5dade2,0xf4d03f,0xec7063,0x58d68d][i%4],0,.08,0,g,false);
  const fl=new THREE.Mesh(new THREE.ConeGeometry(.03,.08,6),new THREE.MeshBasicMaterial({color:0xffc04a}));fl.position.y=.2;g.add(fl);
  const dr=box(.05,.02,.05,[0x5dade2,0xf4d03f,0xec7063,0x58d68d][i%4],0,.005,0,g,false);CANDLES.push({g,st,fl,dr})}
 CAKE3.visible=false})();
function cakeAt(x,z,o={}){CAKE3.visible=true;CAKE3.position.set(x,.8,z);const m=C(o.melt||0),t=o.t||0;
 CANDLES.forEach((c,i)=>{const h=1-m*.8;c.st.scale.y=h;c.st.position.y=.08*h;c.fl.position.y=.16*h+.04+Math.sin(t*20+i)*.005;c.fl.scale.set(1,1+Math.sin(t*17+i*2)*.25,1);c.fl.visible=o.lit!==0;c.dr.scale.set(1+m*1.6,1,1+m*1.6)})}
const PHAT3=new THREE.Group();(function(){const cone=new THREE.Mesh(new THREE.ConeGeometry(.17,.42,12),new THREE.MeshLambertMaterial({map:ctex(64,64,(c)=>{for(let i=0;i<8;i++){c.fillStyle=i%2?'#f4d03f':'#8e44ad';c.fillRect(0,i*8,64,8)}})}));cone.position.y=.21;PHAT3.add(cone);
 const pom=new THREE.Mesh(new THREE.SphereGeometry(.06,8,6),ML(0xffffff));pom.position.y=.44;PHAT3.add(pom)})();
function hatOn(c,tilt=.18){if(PHAT3.parent!==c.hd)c.hd.add(PHAT3);PHAT3.position.set(.06,.66,0);PHAT3.rotation.z=-tilt;PHAT3.visible=true}
const GPA2=mkChar({shirt:0x8e2c48,pants:0x4a4f5a,hair:0xf2f2f2,style:'bald',glasses:1,skin:0xe9b994,shoes:0x5a3d24});addBeard(GPA2,0xf4f4f4);
const MUM7=mkChar({shirt:0xf0806a,pants:0x2f3f5a,skin:0xc98d63,shoes:0xf2f2f2});addLong(MUM7,0x231612);
const _b3dbd=begin3d;begin3d=function(s,o){CAKE3.visible=false;PHAT3.visible=false;return _b3dbd(s,o)};
// split3UDd: top/bottom split, divider at dy (960 = middle, 0 = bottom half takes the whole screen); each half's view is re-centred on its own height.
// o.lt / o.lb = label pills (top pill at y 330, bottom pill at o.lbY or 1560); top half greyed + cooled like split3LRd.
function split3UDd(t,topFn,botFn,o={}){const dy=o.dy==null?960:o.dy;for(const sd of[-1,1]){const y0=sd<0?0:dy,h=sd<0?dy:1920-dy;if(h<2)continue;X.save();X.setTransform(1,0,0,1,0,0);X.beginPath();X.rect(0,y0,1080,h);X.clip();
  CAM.setViewOffset(1080,1920,0,960-(y0+h/2),1080,1920);try{(sd<0?topFn:botFn)(t)}finally{CAM.clearViewOffset()}
  if(sd<0&&o.grey!==0){X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='saturation';X.fillStyle='rgba(128,128,128,.7)';X.fillRect(0,0,1080,dy);X.globalCompositeOperation='multiply';X.fillStyle='rgba(175,188,215,.5)';X.fillRect(0,0,1080,dy);X.globalCompositeOperation='source-over'}X.restore()}
 X.save();X.setTransform(1,0,0,1,0,0);if(dy>6){X.fillStyle='#fff';X.fillRect(0,dy-6,1080,12);X.fillStyle='rgba(0,0,0,.25)';X.fillRect(0,dy+6,1080,6)}
 const pill=(text,cy,bg,a)=>{if(a<=0)return;X.font="900 40px 'Inter Display',Inter,'Noto Color Emoji'";let w=X.measureText(text).width+56;const k=Math.min(1,600/w);X.save();X.globalAlpha=a;X.translate(540,cy);X.scale(k,k);X.shadowColor='rgba(0,0,0,.3)';X.shadowBlur=14;rr(-w/2,-36,w,72,36,bg,0);X.shadowColor='transparent';txt(text,0,2,40,'#fff',0,'900 ');X.restore()};
 const la=C(dy/960);if(o.lt)pill(o.lt,330,'#5b6472',la);if(o.lb)pill(o.lb,lerp(o.lbY||1560,1560,1-la),'#1faa59',1);X.restore()}
// 2D: family group chat card. p = 0..1 meme flood (her message scrolls up and out, memes pile in, unread counter rises)
function groupChat(cx,cy,a,o={}){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.translate(cx,cy);if(o.s)X.scale(o.s,o.s);const W=560,H=o.h||470;
 X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=26;rr(-W/2,-H/2,W,H,34,'#efe7dc',0);X.shadowColor='transparent';
 rr(-W/2,-H/2,W,84,34,'#1f7a5c',0);X.fillStyle='#1f7a5c';X.fillRect(-W/2,-H/2+50,W,34);txt('👨‍👩‍👧‍👦 Family',-W/2+30,-H/2+44,32,'#fff',0,'900 ','left');
 const fl=C(o.flood||0),n=Math.round(fl*214);if(n>0){rr(W/2-150,-H/2+20,124,46,23,'#25d366',0);txt(n+' new',W/2-88,-H/2+44,26,'#073',0,'900 ')}
 X.save();X.beginPath();X.rect(-W/2,-H/2+84,W,H-84);X.clip();const off=fl*1500;
 const me="Sunday = Grandpa's 80th 🎂 Everyone call him!";const by=-H/2+130-off;
 rr(-W/2+90,by,W-120,104,22,'#d9fdd3',0);txt("Sunday = Grandpa's 80th 🎂",-W/2+112,by+40,28,'#111',0,'700 ','left');txt('Everyone call him!',-W/2+112,by+80,28,'#111',0,'700 ','left');
 const memes=['😂😂😂','🐱 GIF','lol','🤣 sticker','🐶 GIF','Uncle Ivo: 😂','🍕 meme','👍','🎅 GIF','😹😹','🦆 meme','haha'];
 for(let i=0;i<30;i++){const yy=by+150+i*82;if(yy<-H/2+60||yy>H/2+40)continue;const L=i%2==0;const s=memes[i%memes.length];const w=s.includes('GIF')||s.includes('meme')?240:180;
  const x=L?-W/2+24:W/2-24-w;rr(x,yy,w,s.includes('GIF')||s.includes('meme')?70:60,18,L?'#ffffff':'#d9fdd3',0);txt(s,x+w/2,yy+33,28,'#333',0,'800 ')}
 X.restore();X.restore()}
// 2D: a kid's phone card (name on top). ping = Memopai notification, silent = only a meme notification
function kidPhone(cx,cy,a,name,o={}){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);const sh=o.ring?Math.sin((o.t||0)*50)*5:0;X.translate(cx+sh,cy);
 X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=22;rr(-125,-190,250,380,34,'#15161c',0);X.shadowColor='transparent';rr(-112,-176,224,352,26,o.ping?'#203a5c':'#2b2d33',0);
 txt(name,0,-138,30,'#fff',0,'900 ');txt('10:00',0,-88,48,'#fff',0,'800 ');
 if(o.ping){const k=C(o.ping);X.save();X.translate(0,(1-eo(k))*-30);X.globalAlpha=C(a)*k;rr(-104,-50,208,150,20,'#ffffff',0);avatar(-72,-14,22,3);txt('Memopai',-42,-22,22,'#111',0,'900 ','left');txt('now',-42,2,17,'#6b7280',0,'600 ','left');
  txt('📞 Call Grandpa,',-90,44,21,'#111',0,'800 ','left');txt("it's his 80th 🎂",-90,74,21,'#111',0,'800 ','left');X.restore()}
 else if(o.meme){rr(-104,-40,208,80,20,'rgba(255,255,255,.85)',0);txt('😂 Uncle Ivo',0,-12,20,'#333',0,'800 ');txt('sent a GIF',0,16,20,'#555',0,'600 ')}
 if(o.zz)txt('💤',70,140,40,'#fff',0,'900 ');X.restore()}
