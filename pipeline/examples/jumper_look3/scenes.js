// 2026-11-28 20:00 STORY 2 — "'Mum! I'm the only one not in a Christmas jumper!'"
// craft ladder (look3.js): sm o.xmas (+o.lights) Christmas jumper, sm hair 'puffs', playground3(), kidCrowd3(), schoolLetter3(), radiator3(), bookbagDive3()
const YOU={hair:'bun',hairc:'#3b2618',col:'#f3d2b4',puffer:'#2f8a7a',lashes:1};
const KID={hair:'puffs',hairc:'#1e1714',col:'#8d5a3b',lashes:1};
const SIT={legL:82,kneeL:82,legR:-82,kneeR:-82};
const HD=(y,s)=>y-767*s;
function phoneH(hx,hy,rot=-.15,on=0){X.save();X.translate(hx,hy-30);X.rotate(rot);if(on)glow(0,0,130,'130,240,160',.45);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,on?'#25d366':'#3a4a66',0);X.restore()}
function grade(c,a){X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='multiply';X.fillStyle=`rgba(${c},${a})`;X.fillRect(0,0,1080,1920);X.restore()}
function brackets(x,y,w,h,p,col='#ff3b3b'){if(p<=0)return;const k=lerp(1.6,1,eo(p)),W=w*k,H=h*k,L=60;X.save();X.globalAlpha=C(p*2);X.strokeStyle=col;X.lineWidth=10;X.lineCap='round';
 for(const[sx,sy]of[[-1,-1],[1,-1],[-1,1],[1,1]]){X.beginPath();X.moveTo(x+sx*W/2,y+sy*H/2-sy*L);X.lineTo(x+sx*W/2,y+sy*H/2);X.lineTo(x+sx*W/2-sx*L,y+sy*H/2);X.stroke()}X.restore()}
// A: playground. Tight on her shouting, pull out to the crowd of jumpers + lock-on, pan to you at the railing with a coffee
function shotA(t,r,cv,nol,happy){
 const pull=cv?.85:eo(C((r-1.0)/1.5)),pan=cv?0:eo(C((r-3.0)/1.2));
 if(happy)cam(lerp(500,560,eo(C(r/2.2))),lerp(1110,1150,eo(C(r/2.2))),lerp(1.15,1.03,eo(C(r/2.6))),t,.08);else cam(lerp(470,520,pull)+pan*110,lerp(1010,1150,pull),lerp(1.9,1.0,pull)+pan*.12,t,.08);
 {const _pb=pblur;pblur=(px,fn)=>fn();playground3(t,{warm:happy,frost:!happy});pblur=_pb}
 kidCrowd3(t,{gasp:happy&&r>.8});
 const kx=happy?lerp(260,470,eo(C(r/1.6))):470;
 sm(kx,1730,.8,Object.assign({t,walk:happy&&r<1.6?t:null,eyes:happy?'happy':'open',brow:happy?'up':'angry',mouth:happy?'grin':((!cv&&r<2.5)?'open':'frown'),talk:(!happy&&!cv&&r<2.5)?t:null,look:happy?[.3,-.2]:[.2,-.3],
  armL:happy?150+Math.sin(t*7)*14:(r<2.5?40:-20),bendL:happy?-150:(r<2.5?-20:-130),armR:happy?30:(r<2.5?120:-20),bendR:happy?-20:(r<2.5?-40:-130),jumper:happy?'#c8323c':'#7a7f88',xmas:happy?1:0,lights:happy?1:0,blush:happy?1:0},KID));
 if(happy)sparkles(kx,1300,C((r-.6)/.8),10,200,'#ffd23f');
 sm(790,1790,.98,Object.assign({t,eyes:happy?'happy':'wide',brow:happy?'up':'worried',mouth:happy?'grin':'o',look:[-.7,.1],sweat:!happy&&r>3?1:0,
  armL:happy?150+Math.sin(t*8)*10:60,bendL:happy?-140:-80,holdL:(x,y)=>{if(!happy)pmug(x+10,y+20,.9,'#c8323c')},armR:20,bendR:-20},YOU));
 if(!happy&&!cv&&!nol)brackets(470,1340,330,560,C((r-1.6)/.4)*(1-C((r-3.0)/.3)));
 if(!happy)grade('150,180,230',.16);else grade('255,210,160',.08);
 if(cv||nol)return;
 if(!happy){if(r>1.7&&r<3.1){X.save();X.setTransform(1,0,0,1,0,0);const pp=C((r-1.8)/.2);X.translate(540,560);X.scale(lerp(1.4,1,eo(pp)),lerp(1.4,1,eo(pp)));X.globalAlpha=pp;rr(-230,-50,460,100,50,'#c8323c',6);txt('NO JUMPER: 1',0,2,50,'#fff',0,'900 ');X.restore()}
  if(r>3.3)label3('You, school run 😬',C((r-3.3)/.2))}
 else{if(r>1.8)label3('You, sorted 😌',C((r-1.8)/.2))}}
sh(0,(t,r)=>shotA(t,r));
// B: the book bag on the playground floor: crumpled letter + an October banana (stink lines, a fly)
const B0=T('b1')-.3;
function bagShot(t,r){cam(lerp(520,560,eo(C(r/3))),lerp(1500,1560,eo(C(r/3))),lerp(1.35,1.6,eo(C(r/3.2))),t,.06);
 {const _pb=pblur;pblur=(px,fn)=>fn();playground3(t,{frost:1});pblur=_pb;X.save();X.setTransform(1,0,0,1,0,0);X.fillStyle='rgba(225,232,242,.45)';X.fillRect(0,0,1080,1920);X.restore()}
 X.fillStyle='rgba(200,208,220,.9)';X.fillRect(-200,1380,1500,700);
 schoolbag3(560,1720,1.15,{col:'#7e57c2',open:1});
 const up=eo(C((r-.3)/.5));
 schoolLetter3(470,lerp(1640,1520,up),.62,{rot:-.18,crumple:1});
 banana3(690,lerp(1660,1590,up),.8,{t,fossil:1});stink(690,1520,t,C((r-.8)/.4),.8);
 const fx=690+Math.cos(t*5)*70,fy=1440+Math.sin(t*9)*30;circ(fx,fy,7,'#151515',0);X.save();X.globalAlpha=.6;ell(fx-6,fy-8,8,5,'#cfe6ff',0);ell(fx+6,fy-8,8,5,'#cfe6ff',0);X.restore();
 grade('150,180,230',.14)}
sh(B0,(t,r)=>{bagShot(t,r);label3('The book bag 🎒',C((r-.2)/.2))});
// C: dive into the bag → Monday night kitchen: the letter falls out, the 🎄 thought, Memo hops on the table, the thought flies into the phone
const C0=T('rw')-.3,DV=1.0,MP=2.9;
sh(C0,(t,r)=>{if(r<DV){bagShot(t,3+r);bookbagDive3(r/DV*1.1);return}
 const q=r-DV,tr=eo(C(q/4.6));cam(lerp(420,560,tr),1150,lerp(1.16,1.05,tr),t,.08);
 proom(t,{win:520,night:1,lamp:300,wall:'#c9b49a',wall2:'#a8917a',floor:'#7a5a3e',floor2:'#5e432c',curtain:'#3f5a80',curtain2:'#2f4766'});
 winFX(t,520,{snow:1});
 wclock(860,640,.6,9,10);fridge3(150,1500,.9,{});
 rr(250,1420,640,34,8,'#9a6a3a',6);rr(280,1454,24,260,4,'#7a4a2a',4);rr(836,1454,24,260,4,'#7a4a2a',4);
 const fall=eo(C((q-.2)/.6));
 schoolbag3(360,1420,.7,{col:'#7e57c2',open:1});
 schoolLetter3(lerp(380,520,fall),lerp(1300,1380,fall),lerp(.2,.42,fall),{rot:lerp(-.8,.1,fall)});
 const talk=q>2.6;
 sm(640,1800,1.0,Object.assign({t,eyes:q>.8&&q<1.4?'wide':'open',brow:talk?'up':(q>.8?'up':'flat'),mouth:talk?'smile':(q>.8&&q<1.6?'o':'flat'),talk:talk?t:null,look:talk?[.3,-.3]:[-.6,.4],
  armL:60,bendL:-60,armR:talk?140:40,bendR:talk?-130:-30,holdR:(x,y)=>{if(talk)phoneH(x,y,.2,1)},puffer:0,jumper:0,noshadow:1},YOU,SIT,{puffer:null}));
 const hy=HD(1800,1.0),ta=C((q-1.0)/.3)*(1-C((q-2.7)/.2));
 thought3(760,hy-200,140,ta,690,hy-90,(x,yy)=>{X.save();X.font="70px 'Noto Color Emoji'";X.textAlign='center';X.fillText('🎄',x,yy-10);X.restore();txt('jumper Thu',x,yy+62,32,'#151515',0,'900 ')});
 const mp=C((q-(MP-DV))/.5);if(mp>0){memo(800,1420,.5,{t,hop:mp,glow:1});if(mp<1)sparkles(800,1310,mp,10,170)}
 const fl=C((q-2.7)/.7);if(fl>0&&fl<1){X.save();X.font="74px 'Noto Color Emoji'";X.textAlign='center';X.fillText('🎄',lerp(760,700,eo(fl)),lerp(hy-200,hy+150,eo(fl))-Math.sin(fl*Math.PI)*60);X.restore()}
 if(fl>=1)sparkles(700,hy+150,C((q-3.4)/.5),8,120,'#7cf0a0');
 grade('120,130,200',.12);
 if(q<MP-DV+.2)label3('You, Monday 21:10 🌙',C((q-.1)/.2));else label3('Memopai 😎 · in WhatsApp',C((q-(MP-DV)-.2)/.2))});
// E: the WhatsApp chat (voice note → transcript → ✅)
const E0=T('s2')-.15;
sh(E0,(t,r)=>{NOFX=1;X.setTransform(1,0,0,1,0,0);const g=X.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#1f4a7a');g.addColorStop(1,'#2f8a5a');X.fillStyle=g;X.fillRect(0,0,1080,1920);glow(540,900,700,'255,230,180',.3);
 for(let k=0;k<26;k++){const x=(k*173)%1080,y=((k*311)+t*90)%1920;circ(x,y,4+(k%3)*3,'rgba(255,255,255,.7)',0)}
 const q=r+.6;phoneUI(540,930,1.16,q,{typing:q>1.3&&q<1.8,list:[{a:0,me:1,voice:1,dur:'0:04',pl:C(q/1),time:'21:11'},{a:.4,me:1,text:'"Wednesday at 7pm, remind me: Christmas jumper for tomorrow 🎄"',time:'21:11'},{a:1.8,me:0,text:'✅ Got it! Wed 19:00 → 🎄 Christmas jumper',time:'21:11'}]})});
// F: Wednesday 19:00 living room: notification, you pull the jumper out of the loft box, she bounces, jumper onto the radiator
const F0=T('s3')-.2,NT=.35;
sh(F0,(t,r)=>{const wk=eo(C(r/3.2));cam(lerp(460,600,wk),1150,lerp(1.1,1.03,wk),t,.08);
 proom(t,{win:820,night:1,lamp:200,wall:'#f0d9b8',wall2:'#dcbf98',floor:'#a8794e',floor2:'#86603c',curtain:'#c8553d',curtain2:'#a3402d'});
 fairyLights3(-80,620,1180,620,60,t,16);
 wclock(300,620,.7,7,0);
 radiator3(740,1500,.72,{jumper:r>2.4?'#c8323c':null,t});
 rr(330,1500,260,200,10,'#c8975a',7);rr(320,1480,280,40,6,'#b08048',6);txt('XMAS',460,1600,40,'#7a4a2a',0,'900 ');
 const pull=C((r-1.0)/.5),hold=r>1.0&&r<2.4;
 sm(560,1810,1.0,Object.assign({t,eyes:r>NT&&r<1.0?'wide':'happy',brow:'up',mouth:r>1.0?'grin':'o',look:r<1.0?[.2,-.4]:[-.3,.2],
  armL:hold?150:(r<1.0?60:20),bendL:hold?-40:-60,holdL:(x,y)=>{if(hold){X.save();X.translate(x,y-40);X.rotate(Math.sin(t*6)*.08);X.fillStyle='#c8323c';X.strokeStyle='#151515';X.lineWidth=6;X.beginPath();X.moveTo(-90,0);X.lineTo(90,0);X.lineTo(110,160);X.lineTo(-110,160);X.closePath();X.fill();X.stroke();X.strokeStyle='#fff';X.beginPath();for(let k=0;k<=8;k++)X.lineTo(-90+k*22.5,70+(k%2?-10:10));X.stroke();circ(0,30,12,'#ff2a2a',4);X.restore()}},
  armR:r<1.0?120:30,bendR:r<1.0?-120:-20,holdR:(x,y)=>{if(r<1.0)phoneH(x,y,.3,r>NT)},puffer:0},YOU,{puffer:null}));
 const hop=Math.abs(Math.sin(t*7))*(r>1.4?40:0);
 sm(250,1800-hop,.72,Object.assign({t,eyes:'happy',brow:'up',mouth:r>1.4?'grin':'smile',look:[.6,-.2],armL:r>1.4?160:20,bendL:-20,armR:r>1.4?160:20,bendR:-20,jumper:'#7a7f88'},KID));
 if(r>NT&&r<2.0)notif(338,C((r-NT)/.3)*(1-C((r-1.8)/.2)),'Memopai','🎄 Christmas jumper for tomorrow · 19:00');
 if(r>2.0)label3('Wednesday, 19:00 ⏰',C((r-2.0)/.2))});
// G: payoff = playground again, golden: she struts in, the lights blink, the crowd stares
sh(T('p1')-.45,(t,r)=>shotA(t,r,0,0,1));
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,2.6,1));
