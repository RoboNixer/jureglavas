// 2026-12-01 'IN THIS TOWN' trend reel: every time you forget something, your a rain cloud follows you. My dad had eleven. (In this town #2)
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800;
// trend-style ONE-WORD captions, centred, smaller
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
function headXY(c,neck){const p=c.g.position,s=c.g.scale.y;return proj(p.x,p.y+(2.35+neck)*s,p.z)}
function boingTxt(xy,p,sz=74){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,200,880),C(y-90,330,1300));const k=spring(p*1.6);X.scale(.4+.6*k,.4+.6*k);X.rotate(-.12+Math.sin(p*20)*.05);X.globalAlpha=1-C((p-.7)/.3);txt('BOING!',0,0,sz,'#ffd23f',13,'900 ');X.restore()}
function chip(text,y,a,bg='#1faa59',fg='#fff'){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font="900 44px 'Inter Display',Inter,'Noto Color Emoji'";const w=Math.min(720,X.measureText(text).width+70);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=18;rr(540-w/2,y-40,w,80,40,bg,0);X.shadowColor='transparent';txt(text,540,y+2,44,fg,0,'900 ');X.restore()}
function C3(v,a,b){return Math.max(a,Math.min(b,v))}
function walkers(t,list){list.forEach(([c,x,z0,dir,neck,sp])=>{const z=z0+dir*(sp||1.1)*t;P(c,{t,x,z,ry:dir>0?0:PI,walk:t,neck,face:'sleepy:flat',hx:.1})})}
// ladder for the barber (static in the town)
const BENCH=new THREE.Group();TOWN.add(BENCH);BENCH.position.set(6.25,0,-4.6);box(.6,.1,1.6,0x8a5a30,0,.45,0,BENCH);[-.6,.6].forEach(z=>box(.5,.45,.1,0x2c2f36,0,.22,z,BENCH));box(.1,.5,1.6,0x8a5a30,.28,.75,0,BENCH);
const LADDER=new THREE.Group();TOWN.add(LADDER);LADDER.position.set(5.9,0,-5.0);[-.35,.35].forEach(x=>box(.08,1.9,.08,0x8a5a30,x,.95,0,LADDER));for(let i=0;i<4;i++)box(.7,.06,.08,0x8a5a30,0,.35+i*.45,0,LADDER);
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1290);LADDER.visible=false;if(typeof MEGA!=='undefined')MEGA.visible=false;return _b3t(s,o)};
const _b3u=begin3d;begin3d=function(s,o){ow();capMid(1290);LADDER.visible=false;BENCH.visible=false;if(typeof MEGA!=='undefined')MEGA.visible=false;return _b3u(s,o)};
function flash(a){if(a<=0)return;UI();X.fillStyle=`rgba(255,255,255,${a*.8})`;X.fillRect(0,0,1080,1920)}
function bolt(xy,a){if(a<=0)return;UI();const[x,y]=xy;X.save();X.globalAlpha=a;X.fillStyle='#ffe14d';X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.moveTo(x,y);X.lineTo(x-40,y+110);X.lineTo(x-5,y+110);X.lineTo(x-35,y+230);X.lineTo(x+45,y+80);X.lineTo(x+8,y+80);X.lineTo(x+30,y);X.closePath();X.fill();X.stroke();X.restore()}
function popTxt(xy,text,p,col='#ffffff'){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,220,860),C(y,330,1300));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,54,col,12,'900 ');X.restore()}
function cloudWalkers(t,list){let i=0;list.forEach(([c,x,z0,dir,n,sp])=>{const z=z0+dir*(sp||1.1)*t;P(c,{t,x,z,ry:dir>0?0:PI,walk:t,face:n?'sad:sad':'happy:smile',hx:.1});if(n){cloudStack(c,n,t,{i0:i});i+=n}})}

// A: HOOK. sunny town, drone down: everyone walks under their own little rain cloud
sh(0,(t,r)=>{begin3d('town');townLight(t,'day',-4);
 cloudWalkers(r,[[HUSB,OX-4.2,-12,1,2],[WIFE,OX-4.6,-4,1,1,.9],[T1,OX+4.2,3,-1,3],[T3,OX+4.5,-9,1,1,.8],[BOSS,OX-4.0,5,-1,2],[T2,OX+4.0,-18,1,2],[T4,OX+4.3,9,-1,1]]);
 const k=eio(C(r/4.8));cam3(t,mix3([OX-1,16,24],[OX+2.0,3.6,11],k),mix3([OX,0,-12],[OX,2.8,-1],k),44,.4)});

// B: 'Forgot the bins? Cloud.' (a cloud puffs in over him at his bin) 'Forgot the dentist? THUNDER.' (a dark cloud + lightning over her)
sh(T('s1'),(t,r)=>{begin3d('town');townLight(t,'day',2);const c1=.95,c2=2.1,th=2.55;
 P(T1,{t,x:OX-4.9,z:2.6,ry:PI/2-.3,face:r>c1?'sad:o':'sleepy:flat',hx:r>c1?-.35:0});WBIN.visible=true;WBIN.position.set(OX-6.0,0,3.4);WBIN.rotation.y=PI/2;
 if(r>c1)putCloud(0,OX-4.9,3.25,2.6,{t,s:.8*spring((r-c1)/.6)});
 P(T3,{t,x:OX-4.6,z:.6,ry:PI/2+.2,face:r>th?'wide:o':'sleepy:flat',hold:'phone',aR:-1.3,hx:r>th?-.3:.3});if(r>c2)putCloud(1,OX-4.6,3.3,.6,{t,s:.9*spring((r-c2)/.6),dark:1});
 cam3(t,mix3([OX+.6,2.2,9.4],[OX+.2,2.5,8.4],eio(C(r/3.1))),[OX-4.8,2.4,1.8],50,.5);
 popTxt(proj(OX-4.9,4.0,2.6),'☁️',(r-c1)/1.1);const fa=r>th&&r<th+.5?Math.max(0,1-(r-th)/.18)+(r>th+.25&&r<th+.35?.7:0):0;flash(fa*.6);bolt(proj(OX-4.6,3.0,.6),r>th&&r<th+.6?1:0);SHK=r>th&&r<th+.4?8:0});

// C: 'My dad had eleven.' tilt up a tower of 11 clouds over Dad, soaked, in front of his house
sh(T('s2'),(t,r)=>{begin3d('town');townLight(t,'day',2);
 P(PAPA,{t,x:OX-5.4,z:2.4,ry:PI/2-.2,face:'sad:sad',hx:.15,aL:-.15,aR:-.15});cloudStack(PAPA,11,t,{s:.85,dark:1});
 P(LILA,{t,x:OX-3.7,z:3.6,ry:-PI/2+.6,face:'sad:flat'});
 const k=eio(C(r/2.6));cam3(t,[OX+.8,lerp(2.2,3.4,k),13.4],[OX-5.0,lerp(2.6,5.6,k),2.6],60,.4);
 chip('☁️ × 11',380,C((r-.7)/.3),'#ffffff','#1b1b1f')});

// D: 'So I texted Memopai...' Lila (sunny, no cloud) texts; the chat appears: remind PAPA every Monday at 7
sh(T('s3'),(t,r)=>{begin3d('town');townLight(t,'day',2);
 P(LILA,{t,x:OX-3.6,z:4.2,ry:.5,hold:'phone',aR:-1.25,zR:.15,face:'happy:smile',hx:.25});P(PAPA,{t,x:OX-5.6,z:2.0,ry:.6,face:'sad:sad'});cloudStack(PAPA,11,t,{s:.85,dark:1});
 cam3(t,mix3([OX-1.2,1.9,9.2],[OX-1.8,2.0,8.6],eio(C(r/5))),[OX-4.0,1.9,3.4],46,.3);
 if(r>1.0){const a=C((r-1.0)/.3);UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(190,360,700,900,56,'#ece5dd',0);X.shadowColor='transparent';rr(190,360,700,130,56,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(190,440,700,50);avatar(268,425,40,4);txt('Memopai',330,410,40,'#ffffff',0,'900 ','left');txt('online',330,452,26,'#d0f0e8',0,'600 ','left');X.restore();
  waBubble(860,560,560,'Remind Dad every Monday at 7: bins out 🗑️',1,C((r-1.2)/.3),'18:02');
  if(r>3.4)waBubble(220,800,560,'✅ Got it! Dad · every Mon 07:00 · 🗑️ Bins out',0,C((r-3.4)/.3),'18:02');
  chip('① You text Memopai 💬',1430,C((r-1.1)/.3))}});

// E: 'Dad got one message. He tapped Accept.' Dad's phone: the reminder request -> Accept -> ✓ Accepted
function acceptCard(p,tap){UI();X.save();X.globalAlpha=C(p);X.fillStyle='rgba(8,12,30,.4)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(200,420,680,640,52,'#ffffff',0);X.shadowColor='transparent';
 avatar(300,520,50,4);txt('Memopai',380,500,42,'#128c7e',0,'900 ','left');txt('to Dad',380,548,30,'#6b7280',0,'700 ','left');
 txt('Lila set a reminder for you:',540,660,36,'#1b1b1f',0,'700 ');txt('Every Monday 07:00',540,730,46,'#1b1b1f',0,'900 ');txt('🗑️ Bins out',540,800,46,'#1b1b1f',0,'900 ');
 const ok=tap>=1;rr(300,880,480,110,55,ok?'#e8f8ee':'#25d366',0);txt(ok?'✓ Accepted':'Accept',540,936,48,ok?'#1faa59':'#ffffff',0,'900 ');
 if(tap>0&&tap<1){X.strokeStyle='rgba(37,211,102,.8)';X.lineWidth=8;X.beginPath();X.arc(560,936,30+tap*90,0,7);X.stroke();circ(560,936,26,'rgba(255,255,255,.7)',0)}X.restore()}
sh(T('s4'),(t,r)=>{begin3d('town');townLight(t,'day',2);
 P(PAPA,{t,x:OX-5.4,z:2.4,ry:.9,hold:'phone',aR:-1.3,zR:.15,face:r>1.6?'happy:smile':'wide:o',hx:.3});cloudStack(PAPA,11,t,{s:.85,dark:1});
 cam3(t,mix3([OX-2.8,2.4,7.4],[OX-3.2,2.6,6.6],eio(C(r/2.6))),[OX-5.2,2.6,2.4],48,.3);
 acceptCard(C((r-.2)/.3),C((r-1.3)/.4));chip('Dad taps Accept once 👆',1430,C((r-.3)/.3))});

// F: Monday 07:00 morning: ping; Dad rolls the bin to the kerb; the bottom cloud bursts
sh(T('s5'),(t,r)=>{begin3d('town');townLight(t,'morning',2);const mv=eio(C((r-1.0)/1.4)),pp=C((r-2.55)/.5);
 const dx=lerp(OX-5.4,OX-3.6,mv);P(PAPA,{t,x:dx,z:2.4,ry:PI/2,walk:mv>0&&mv<1?t:null,face:r>2.6?'happy:grin':'happy:smile',aR:-.9,zR:.1,aL:-.2});
 WBIN.visible=true;WBIN.position.set(dx+.75,0,2.4);WBIN.rotation.y=PI/2;cloudStack(PAPA,11,t,{s:.85,dark:1,pops:[pp]});
 cam3(t,mix3([OX+.8,2.4,9.6],[OX+.4,3.0,8.8],eio(C(r/3.5))),[OX-4.3,3.0,2.4],52,.4);
 notif(338,C(r/.25)*(1-C((r-1.7)/.25)),'Memopai · Mon 07:00','⏰ Bins out 🗑️');
 chip(r<2.5?'② 07:00: ping ⏰':'③ Bins out ✅',1430,C((r-.15)/.3));popTxt(proj(dx,3.6,2.4),'POP!',(r-2.55)/1.0,'#ffd23f');if(pp>0&&pp<1)sparkles(...proj(dx,3.4,2.4),pp,12,200)});

// G: 'Then the dentist. Then Mum's birthday. Pop, pop.' Dad strolls down the pavement, clouds burst one after another, the sun hits him
sh(T('s6'),(t,r)=>{begin3d('town');townLight(t,'day',-4);const z=lerp(3.0,-2.0,r/2.9);
 P(PAPA,{t,x:OX-4.2,z,ry:PI,walk:t,face:'happy:grin'});const pops=[1];const T0=[.45,1.35,1.95,2.15,2.3,2.42,2.52,2.6,2.68,2.75];for(let k=1;k<11;k++)pops.push(C((r-T0[k-1])/.45));cloudStack(PAPA,11,t,{s:.85,pops:pops.slice(0)});
 cam3(t,[OX-1.4,2.4,z-7.8],[OX-4.2,2.9,z],56,.4);
 popTxt(proj(OX-4.2,3.4,z),'Dentist ✅',(r-.45)/1.0);popTxt(proj(OX-4.2,4.0,z),'Mum’s birthday 🎂✅',(r-1.35)/1.0)});

// H: 'Soon the neighbours wanted his weather guy. By spring, the whole street had sun.' neighbours with clouds crowd around sunny Dad; crane up: clouds burst all along the street
sh(T('s7'),(t,r)=>{begin3d('town');townLight(t,'day',0);
 P(PAPA,{t,x:OX-4.6,z:0,ry:PI/2-.7,face:'happy:grin',aR:-1.3,hold:'phone',zR:.15});
 const N=[[T1,OX-2.7,1.4,-PI/2-.5,3],[T3,OX-2.5,-.6,-PI/2+.2,2],[WIFE,OX-3.6,-1.6,-.3,2],[BOSS,OX-1.6,.4,-PI/2,1]];let i=0;
 N.forEach(([c,x,z,ry,n],j)=>{P(c,{t,x,z,ry,face:'wide:o',talk:r<2,aL:j%2?-1.2:null});const pp=C((r-2.3-j*.2)/.5);cloudStack(c,n,t,{i0:i,pops:Array(n).fill(pp)});i+=n});
 cloudWalkers(r,[[HUSB,OX+4.2,-8,1,0],[T2,OX+4.3,-14,1,0],[T4,OX-4.3,-12,1,0]]);
 const k=eio(C((r-1.6)/2.4));cam3(t,mix3([OX-2.6,2.3,7.2],[OX+1.5,9.5,11.5],k),mix3([OX-3.4,2.4,0],[OX-1,1,-10],k),50,.4)});

// I: 'Well... except at the umbrella shop.' the umbrella kiosk in full sun: SALE -90%, the seller alone
sh(T('p1'),(t,r)=>{begin3d('town');townLight(t,'day',-17);
 P(USELL,{t,x:OX+3.35,z:-15.3,ry:-PI/2-.6,face:r>2.4?'sad:sad':'sleepy:flat',aL:-.4,aR:-.4,zL:.3,zR:-.3,hx:.2});
 cloudWalkers(r,[[T1,OX+2.6,-24,1,0],[WIFE,OX-4.2,-22,1,0,.9],[HUSB,OX-4.4,-10,-1,0]]);
 const k=eio(C(r/4.4));cam3(t,mix3([OX-.6,2.6,-9.4],[OX+1.2,2.0,-14.4],k),mix3([OX+4.3,1.8,-17],[OX+4.5,1.6,-17],k),46,.3);
 if(r>2.6){UI();X.save();X.globalAlpha=C((r-2.6)/.3);txt('☀️',780,520,90,'#fff',0,'400 ');X.restore()}});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: Dad under his 11-cloud tower, low angle, Lila dry beside him
sh(1000,(t,r)=>{begin3d('town');townLight(t,'day',2);P(PAPA,{t,x:OX-5.4,z:2.4,ry:PI/2-.5,face:'sad:sad',hx:-.1});cloudStack(PAPA,11,t,{s:.85,dark:1});P(LILA,{t,x:OX-4.0,z:3.4,ry:-PI/2+.9,face:'happy:smile'});
 cam3(t,[OX-1.4,1.0,7.6],[OX-5.0,4.6,2.4],60,0)});
