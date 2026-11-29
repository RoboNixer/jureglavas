// 2026-11-29 19:00 LIFE WITH vs WITHOUT — "Mate... that's your third dead plant this year." (POV: you start using Memopai)
// craft ladder (look3.js): houseplant3(), leaf3(), grave3(), wateringCan3(), jungle3(), weekChip3(), hexmix()
const YOU={hair:'long',hairc:'#b8487e',col:'#8d5a3b',lashes:1,jumper:'#e0a43a'};
const MATE={hair:'mop',hairc:'#d8662a',col:'#f6d6bd',beard:1,jumper:'#5a4ab0'};
const SIT={legL:82,kneeL:82,legR:-82,kneeR:-82};
const HD=(y,s)=>y-767*s;
function phoneH(hx,hy,rot=-.15,on=0){X.save();X.translate(hx,hy-30);X.rotate(rot);if(on)glow(0,0,130,'130,240,160',.45);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,on?'#25d366':'#3a4a66',0);X.restore()}
function grade(c,a){X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='multiply';X.fillStyle=`rgba(${c},${a})`;X.fillRect(0,0,1080,1920);X.restore()}
// the flat: sage wall, big window with city roofs, bookshelf, frames, clock, rug, plant table under the window
function flat(t,o={}){const w=o.warm||0;
 proom(t,{win:620,hz:1430,wall:hexmix('#c9d3cf','#f1e2c4',w),wall2:hexmix('#aebbb6','#e2c9a0',w),floor:'#a8794f',floor2:'#86603e',curtain:'#4f8a7a',curtain2:'#3c6e62',lamp:0});
 // roofs in the window
 X.save();X.beginPath();X.rect(430,280,380,520);X.clip();for(let k=0;k<7;k++){const rx=410+k*62,rh=90+rnd(k+3)*120;X.fillStyle=k%2?'#8c98a8':'#a3adba';X.fillRect(rx,800-rh,58,rh);X.fillStyle='#6f7b8c';X.beginPath();X.moveTo(rx-4,800-rh);X.lineTo(rx+29,800-rh-34);X.lineTo(rx+62,800-rh);X.fill();
  for(let j=0;j<3;j++){X.fillStyle=(w>.5&&(k+j)%2)?'#ffe9a8':'#d8dee6';X.fillRect(rx+10+(j%2)*24,800-rh+20+Math.floor(j/2)*34,14,18)}}
 const bx=(t*40)%500;X.fillStyle='#333';X.beginPath();X.ellipse(430+bx,360+Math.sin(t*4)*6,10,4,0,0,7);X.fill();line([[420+bx,360+Math.sin(t*4)*6],[430+bx,352+Math.sin(t*12)*8],[440+bx,360+Math.sin(t*4)*6]],3,'#333');X.restore();
 // bookshelf left
 rr(40,520,250,560,10,'#7a5236',7);for(let s=0;s<4;s++){rr(52,640+s*120,226,14,3,'#5e3e28',0);for(let b=0;b<7;b++){const bh=70+rnd(s*9+b)*30;rr(60+b*30,654+s*120-bh-14+ (s==0?-120:0)*0+0,24,bh,3,['#c8553d','#3f5a80','#e0a43a','#4f8a7a','#8a6aa8','#e8e2d0','#2f7038'][(s+b)%7],3)}}
 frame3(900,560,.55,{});wclock(190,420,.45,o.h??9,o.m??0);
 // rug + plant table under the window
 X.save();X.globalAlpha=.9;ell(560,1700,420,70,'#d9c8a6',0);X.globalAlpha=1;X.restore();ell(560,1700,330,50,'#c9b48c',0);
 rr(370,1180,440,34,8,'#b78a5a',6);rr(400,1214,20,230,4,'#8a6038',4);rr(760,1214,20,230,4,'#8a6038',4);rr(392,1330,396,14,4,'#8a6038',0);
 for(let k=0;k<3;k++)rr(420+k*60,1312-k*4,50,18,4,['#3f5a80','#e8e2d0','#c8553d'][k],3);
 if(o.sun){X.save();X.globalCompositeOperation='screen';X.globalAlpha=.22*o.sun;X.fillStyle='#fff1b8';X.beginPath();X.moveTo(430,800);X.lineTo(810,800);X.lineTo(1100,1800);X.lineTo(200,1800);X.fill();X.restore()}}
function sofa(){psofa(270,1830,.72,'#4f8a7a','#3c6e62');rr(130,1580,120,90,30,'#e0a43a',5)}
function graves(){grave3(392,1180,.74,'STEVE I');grave3(452,1180,.74,'STEVE II')}
// A: tight on crispy Steve III + two paper graves, pull out to the flatmate pointing, pan to you freezing on the sofa
function shotA(t,r,cv){const pull=cv?1:eo(C((r-.15)/1.8)),pan=cv?0:eo(C((r-2.6)/1.6));
 cam(lerp(630,560,pull)-pan*45,lerp(960,1180,pull)+pan*40,lerp(2.1,1.06,pull)+pan*.08,t,.07);
 flat(t,{h:9,m:40});houseplant3(560,1180,.82,{t,life:0,grow:1.3,name:'STEVE III',fall:cv?0:C((r-.3)/2.2)});graves();sofa();
 const sy=1790;sm(258,sy,.95,Object.assign({t,eyes:r>1.4||cv?'wide':'open',brow:'worried',mouth:r>1.4||cv?'o':'flat',look:[.7,-.2],sweat:r>3?1:0,armL:20,bendL:-30,armR:40,bendR:-90,holdR:(x,y)=>phoneH(x,y,.3,0),noshadow:1},YOU,SIT));
 const mx=lerp(1000,715,cv?1:eo(C(r/.8)));sm(mx,1830,1.0,Object.assign({t,walk:(!cv&&r<.8)?t:null,eyes:'open',lid:.35,brow:'up',mouth:(!cv&&r<2.3)?'open':'smirk',talk:(!cv&&r<2.3)?t:null,look:[-.8,-.3],armL:138,bendL:-12,armR:40,bendR:-90,holdR:(x,y)=>mug3(x+10,y,.6,{t,steam:1})},MATE));
 grade('190,200,215',.16);if(cv)return;
 if(r>.3&&r<2.4)label3('Steve III 🥀',C((r-.3)/.2)*(1-C((r-2.2)/.2)));if(r>2.7)label3('You, without Memopai 😬',C((r-2.7)/.2))}
sh(0,(t,r)=>shotA(t,r));
// B: day 1 with Memopai: push-in on you, the 💧 thought, voice note, Memo hops onto the sofa arm, the drop flies into the phone
const B0=T('rw')-.3,MP=1.6;
sh(B0,(t,r)=>{const z=eo(C(r/4.5));cam(lerp(470,380,z),lerp(1230,1210,z),lerp(1.12,1.42,z),t,.07);
 flat(t,{h:9,m:45,warm:.35*z});houseplant3(560,1180,.82,{t,life:.35,grow:1.0,name:'STEVE IV'});sofa();
 const talk=r>MP+.4;sm(258,1790,.95,Object.assign({t,eyes:'open',brow:talk?'up':'flat',mouth:talk?'smile':'flat',talk:talk?t:null,look:talk?[.2,-.2]:[.8,-.4],armL:20,bendL:-30,armR:talk?135:40,bendR:talk?-130:-90,holdR:(x,y)=>phoneH(x,y,.2,talk),noshadow:1},YOU,SIT));
 const hy=HD(1790,.95),ta=C((r-.4)/.3)*(1-C((r-2.6)/.2));
 thought3(470,hy-120,120,ta,380,hy-40,(x,yy)=>{X.save();X.font="70px 'Noto Color Emoji'";X.textAlign='center';X.fillText('💧',x,yy-12);X.restore();txt('water Steve',x,yy+58,28,'#151515',0,'900 ')});
 const mp=C((r-MP)/.5);if(mp>0){memo(560,1640,.45,{t,hop:mp,glow:1});if(mp<1)sparkles(560,1540,mp,10,160)}
 const fl=C((r-2.6)/.7);if(fl>0&&fl<1){X.save();X.font="70px 'Noto Color Emoji'";X.textAlign='center';X.fillText('💧',lerp(470,410,eo(fl)),lerp(hy-120,hy+190,eo(fl))-Math.sin(fl*Math.PI)*60);X.restore()}
 if(fl>=1)sparkles(410,hy+190,C((r-3.3)/.5),8,120,'#7cf0a0');
 grade('190,200,215',.16*(1-z));
 if(r<MP+.5)label3('Day 1 with Memopai 💧',C((r-.1)/.2));else label3('Memopai 😎 · in WhatsApp',C((r-MP-.5)/.2))});
// C: the WhatsApp chat (voice note → transcript → ✅ recurring)
const C0=T('s2')-.15;
sh(C0,(t,r)=>{NOFX=1;X.setTransform(1,0,0,1,0,0);const g=X.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#2f7038');g.addColorStop(1,'#1f4f6a');X.fillStyle=g;X.fillRect(0,0,1080,1920);glow(540,900,700,'220,255,200',.28);
 for(let k=0;k<16;k++){const x=(k*197)%1080,y=((k*331)+t*70)%2100-100;leaf3(x,y,60+(k%3)*20,t*.6+k,'rgba(120,200,120,.35)',{})}
 const q=r+.6;phoneUI(540,930,1.16,q,{typing:q>1.4&&q<1.9,list:[{a:0,me:1,voice:1,dur:'0:03',pl:C(q/1),time:'09:52'},{a:.4,me:1,text:'"Every Sunday at 10, remind me: water Steve 🌱"',time:'09:52'},{a:1.9,me:0,text:'✅ Got it! Every Sunday · 10:00 🔁 💧 Water Steve',time:'09:52'}]})});
// D: Sunday 10:00: notification, you get up with the watering can, walk to the window, Steve perks up
const D0=T('s3')-.2,NT=.25;
sh(D0,(t,r)=>{const wk=eo(C((r-.9)/1.0));cam(lerp(380,600,eo(C(r/2.0))),lerp(1200,1120,eo(C(r/2.0))),lerp(1.2,1.1,eo(C(r/2.0))),t,.08);
 flat(t,{h:10,m:0,warm:.7,sun:1});const pour=C((r-1.9)/.3);houseplant3(560,1180,.82,{t,life:lerp(.45,.85,C((r-2.0)/.6)),grow:1.1,name:'STEVE IV',perk:C((r-2.0)/.6)});sofa();
 const yx=lerp(250,400,wk),stand=C((r-.7)/.3);
 sm(yx,lerp(1790,1810,stand),lerp(.95,1.0,stand),Object.assign({t,walk:wk>0&&wk<1?t:null,eyes:r>NT&&r<.9?'wide':'happy',brow:'up',mouth:r>1.9?'grin':'smile',look:r<.9?[.2,-.4]:[.8,-.3],armL:20,bendL:-20,armR:r<.8?130:lerp(60,120,pour),bendR:r<.8?-130:-20,holdR:(x,y)=>{if(r<.8)phoneH(x,y,.3,r>NT);else wateringCan3(x+10,y+20,.75,{t,tilt:pour,pour:1})},noshadow:1},YOU,stand<1?SIT:{}));
 if(pour>.5)sparkles(560,960,C((r-2.1)/.7),10,180,'#7cf0a0');
 if(r>NT&&r<1.9)notif(338,C((r-NT)/.3)*(1-C((r-1.7)/.2)),'Memopai','💧 Water Steve · Sunday 10:00');
 if(r>1.9)label3('Sunday, 10:00 ⏰',C((r-1.9)/.2))});
// E: time-lapse on the plant table: WEEK 4 → WEEK 12, sun sweeps, Steve grows, light warms
const E0=T('e1')-.25;
sh(E0,(t,r)=>{const g=C(r/2.3),z=eo(g);cam(600,lerp(1000,900,z),lerp(1.55,1.3,z),t,.05);
 flat(t,{h:Math.floor(r*40)%12,m:(r*900)%60,warm:.85,sun:.6+.4*Math.sin(r*6)});const w12=C((r-1.15)/.6);
 houseplant3(560,1180,.82,{t:t*3,life:1,grow:lerp(1.9,3.6,eo(w12))+(1-w12)*eo(C(r/1))*0,name:'STEVE IV'});graves();
 if(w12>0&&w12<1)sparkles(560,800,w12,12,260,'#7cf0a0');
 if(r<1.2)weekChip3('WEEK 4 🌿',C(r/.2)*(1-C((r-1.05)/.15)));else weekChip3('WEEK 12 🌳',C((r-1.2)/.2))});
// F: payoff = frame 1 reversed: the flat is a jungle, the flatmate's head pokes out of the leaves with his mug; you, calm, phone face down
function shotF(t,r){const z=eo(C(r/2.2));cam(lerp(600,560,z),lerp(1050,1180,z),lerp(1.45,1.06,z),t,.06);
 flat(t,{h:10,m:0,warm:1,sun:.8});houseplant3(560,1180,.95,{t,life:1,grow:4.2,name:'STEVE IV'});sofa();
 sm(258,1790,.95,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[.6,-.2],armL:20,bendL:-30,armR:40,bendR:-90,noshadow:1},YOU,SIT));
 X.save();X.fillStyle='#151515';X.translate(290,1600);X.rotate(.2);rr(-40,-18,80,36,8,'#1b1b1f',4);X.restore();
 jungle3(t,1,{x0:-150,x1:1230,y0:250,y1:1950,n:85,hole:[258,HD(1790,.95)+20,240]});
 const mh=HD(1830,1.0);sm(760,1830,1.0,Object.assign({t,eyes:'open',lid:.3,brow:'flat',mouth:r>.2&&r<1.9?'open':'flat',talk:r>.2&&r<1.9?t:null,look:[-.6,0],armL:20,bendL:-20,armR:90,bendR:-60,holdR:(x,y)=>mug3(x+10,y,.6,{t,steam:1}),noshadow:1},MATE));
 jungle3(t+2,1,{x0:620,x1:1050,y0:mh+260,y1:1950,n:30});
 for(let k=0;k<6;k++)leaf3(660+k*40,mh-130-(k%2)*30,110,-1.4+k*.55,k%2?'#3f8a44':'#5fb25c',{split:k%2==0});
 if(r>1.2)label3('You, sorted 😌',C((r-1.2)/.2))}
sh(T('p1')-.5,(t,r)=>shotF(t,r));
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,2.4,1));
