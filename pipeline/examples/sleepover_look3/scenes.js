// 2026-11-30 12:00 STORY — "'Mum! Lily's here for the sleepover!'" (You said yes 3 weeks ago.)
// craft ladder (look3.js): sm o.mask (green face mask) + o.towel (towel turban) + o.cuke, frontDoor3() dusk doorway set, sleepBag3(), pillowFort3(), popcorn3()
const YOU={hair:'long',hairc:'#c9a24a',col:'#e8b48a',lashes:1};         // mum: dark-blonde long hair, tan skin (hair hidden under the towel in the opener)
const MUMMASK={mask:1,towel:'#ff9db8',jumper:'#b9a7e8'};                   // lilac dressing gown + pink towel + green mask
const KID={hair:'afro',hairc:'#1e1714',col:'#8d5a3b'};                    // your daughter
const LILY={hair:'pigtails',hairc:'#e0a03a',col:'#f6d6bd',lashes:1,tiec:'#7cc47c'};
const HD=(y,s)=>y-767*s;
function phoneH(hx,hy,rot=-.15,on=0){X.save();X.translate(hx,hy-30);X.rotate(rot);if(on)glow(0,0,130,'130,240,160',.45);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,on?'#25d366':'#3a4a66',0);X.restore()}
function grade(c,a){X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='multiply';X.fillStyle=`rgba(${c},${a})`;X.fillRect(0,0,1080,1920);X.restore()}
function maskJar(x,y,s){X.save();X.translate(x,y);X.scale(s,s);rr(-40,-60,80,70,12,'#eaf7e4',5);rr(-44,-74,88,22,8,'#7cc47c',5);txt('MASK',0,-18,20,'#2f6a3a',0,'900 ');X.restore()}
// A: the doorway. Tight on your masked face, pull out: Lily on the step with a sleeping bag + pillow, your daughter jumping on the stairs.
function shotA(t,r,cv,happy){
 const pull=cv?1:eo(C((r-.15)/1.5));
 if(happy)cam(lerp(620,560,eo(C(r/2.5))),lerp(1180,1160,eo(C(r/2.5))),lerp(1.25,1.08,eo(C(r/3))),t,.08);
 else cam(lerp(360,560,pull),lerp(1080,1160,pull),lerp(1.9,1.08,pull),t,.06);
 frontDoor3(t,{dusk:1,mess:!happy,lights:happy,car:happy?null:0});
 if(happy){pizza3(470,1330,.5,{t,steam:1});pillowFort3(130,1430,.5,{t})}
 // Lily on the step
 const lb=Math.sin(t*3)*4;
 sm(780,1600,.62,Object.assign({t,eyes:happy?'happy':'open',brow:'up',mouth:happy?'grin':'smile',look:[-.6,0],armL:happy?150:40,bendL:happy?-30:-90,armR:30,bendR:-30,
  holdL:(x,y)=>{if(!happy)sleepBag3(x+20,y+10,.42,{col:'#ff7a3d',rot:-.1})},holdR:(x,y)=>{rr(x-10,y-20,110,70,30,'#fff',5)},jumper:'#ff5a7a',noshadow:1,mask:happy&&r>2.0?1:0},LILY));
 // your daughter on the stairs
 const hop=happy?Math.abs(Math.sin(t*6))*30:Math.abs(Math.sin(t*7))*26;
 sm(600,1590-hop,.48,Object.assign({t,eyes:'happy',brow:'up',mouth:(!happy&&!cv&&r<2)?'open':'grin',talk:(!happy&&!cv&&r<1.9)?t:null,look:[.6,.1],armL:150+Math.sin(t*8)*15,bendL:-20,armR:150,bendR:20,jumper:'#7cc47c',noshadow:1},KID,happy?{mask:1,towel:'#6ab8ff'}:{}));
 // you
 const fr=happy?0:C((r-1.6)/.3);
 sm(360,1800,1.0,Object.assign({t,eyes:happy?'happy':'wide',brow:happy?'up':'worried',mouth:happy?'grin':'o',look:happy?[.6,0]:[.5,-.1],sweat:!happy&&r>2.2?1:0,
  armL:happy?30:20,bendL:-20,armR:happy?100:lerp(40,120,fr),bendR:happy?-60:-110,tilt:happy?0:Math.sin(t*2)*2,
  holdR:(x,y)=>{if(happy)popcorn3(x+30,y-10,.6);else{X.save();rr(x-20,y-40,46,60,8,'#ffffff',5);rr(x-20,y-40,46,16,6,'#e86a8a',5);X.restore()}},noshadow:0},YOU,MUMMASK,happy?{}:{cuke:r<1.4||cv?1:0}));
 if(happy)sparkles(700,1000,C((r-2.0)/.6),10,200,'#7cf0a0');
 grade(happy?'255,215,175':'215,200,230',happy?.07:.1);
 if(cv)return;
 if(!happy){if(r>.3)label3('You, Friday 19:00 😳',C((r-.3)/.2))}
 else{if(r>1.8)label3('You, sorted 😌',C((r-1.8)/.2))}}
sh(0,(t,r)=>shotA(t,r));
// B: kitchen at dusk. Lily's mum's car pulls away in the window; you open the fridge: one yoghurt.
const B0=T('b1')-.3;
sh(B0,(t,r)=>{const z=eo(C((r-.8)/1.8));cam(lerp(360,580,z),lerp(1080,1140,z),lerp(1.15,1.32,z),t,.06);
 proom(t,{win:330,night:1,lamp:0,plant:null,wall:'#c8e6dc',wall2:'#a8d4c4',floor:'#8a6a52',floor2:'#6a4c38',curtain:'#e86a8a',curtain2:'#c04a6a'});
 X.save();X.beginPath();X.rect(330-190,280,380,520);X.clip();const g=X.createLinearGradient(0,280,0,800);g.addColorStop(0,'#2a2a6e');g.addColorStop(.6,'#b04a8a');g.addColorStop(1,'#ff9a6a');X.fillStyle=g;X.fillRect(140,280,380,520);
 for(let k=0;k<3;k++){X.fillStyle='#4e3a64';X.fillRect(150+k*130,620,110,200);X.fillStyle='#ffd98a';X.fillRect(175+k*130,660,24,30)}
 const cx=lerp(330,640,eo(C(r/1.6)));pcar(cx,760,.36,{t,col:'#4a8fe0',col2:'#2f6ab0'});glow(cx-80,740,40,'255,60,60',.8);X.restore();
 X.fillStyle='#fffaf2';X.fillRect(322,280,16,520);X.fillRect(140,530,380,14);
 // counter + cupboards
 rr(-200,1180,600,40,8,'#e8dcc8',6);rr(-200,1220,600,300,6,'#7fb6a8',6);for(let k=0;k<3;k++)rr(-170+k*190,1250,160,240,10,'#93c6b8',5);
 for(let k=0;k<3;k++)rr(-170+k*190,880,160,200,10,'#93c6b8',5);
 const op=C((r-.9)/.5);
 fridge3(690,1560,.95,{open:op,inside:(x,y)=>{rr(-146,-476,292,462,18,'#f4fbff',0);glow(0,-260,240,'255,245,200',.5*op);line([[-130,-330],[130,-330]],5,'rgba(140,170,190,.8)');line([[-130,-170],[130,-170]],5,'rgba(140,170,190,.8)');
  X.save();X.translate(0,-190);rr(-30,-60,60,60,8,'#ffffff',5);rr(-32,-66,64,14,6,'#ff9db8',4);X.restore();
  X.strokeStyle='rgba(120,120,120,.6)';X.lineWidth=2;for(let k=0;k<5;k++){X.beginPath();X.moveTo(110,-470);X.lineTo(110-k*14,-430+k*4);X.stroke()}}});
 sm(400,1820,.98,Object.assign({t,eyes:op>.6?'wide':'open',brow:'worried',mouth:op>.6?'wavy':'flat',look:op>.3?[.8,-.2]:[-.5,-.3],sweat:op>.8?1:0,armL:20,bendL:-20,armR:op>0?110:30,bendR:op>0?-30:-20},YOU,MUMMASK));
 grade('210,200,235',.1);
 if(r>.2)label3(op>.5?'Your fridge 🥶':'Her mum: gone 🚗',C((r-.2)/.2))});
// C: rewind whirl -> 3 weeks earlier, autumn school gate: Lily's mum asks, you say yes, the thought flies into the phone, Memo hops on
const C0=T('rw')-.3,DV=.7,MP=3.2;
sh(C0,(t,r)=>{const q=r-DV,tr=eo(C(q/4.4));
 if(r<DV){const w=r/DV;cam(560,1100,1.3+w*.6,t,0,-w*6.28);frontDoor3(t,{dusk:1,mess:1});
  X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=w;X.fillStyle='#e8a050';X.fillRect(0,0,1080,1920);X.restore();
  X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=Math.sin(w*Math.PI);txt('⏪',540,960,200,'#fff',0,'400 ');X.restore();return}
 cam(lerp(420,560,tr),1150,lerp(1.2,1.05,tr),t,.08);
 {const _pb=pblur;pblur=(px,fn)=>fn();school(t,{warm:1,h:15,m:15});pblur=_pb}
 X.fillStyle='#9a9a9a';X.fillRect(-300,1480,1700,700);
 for(let k=0;k<9;k++){const lx=((k*157+t*60)%1300)-100,ly=600+((k*211+t*120)%900);X.save();X.translate(lx,ly);X.rotate(t*2+k);X.fillStyle=['#e0702a','#d8a02a','#c8402a'][k%3];X.beginPath();X.ellipse(0,0,16,9,0,0,7);X.fill();X.restore()}
 // Lily's mum (asks), Lily + your kid
 const ask=q<1.0;
 sm(820,1760,.86,{t,hair:'bun',hairc:'#3a2418',col:'#c08457',lashes:1,puffer:'#3f5a80',eyes:'happy',brow:'up',mouth:ask?'open':'grin',talk:ask?t:null,look:[-.6,0],armL:ask?70:20,bendL:-40,armR:20,bendR:-20});
 sm(690,1790,.5,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[-.4,0],armL:150,bendL:-20,armR:20,jumper:'#ff5a7a',noshadow:1},LILY));
 const talk=q>MP-DV-.4;
 sm(380,1830,1.0,Object.assign({t,eyes:'happy',brow:'up',mouth:talk?'smile':'grin',talk:talk?t:null,look:talk?[.2,-.3]:[.6,0],armL:20,bendL:-20,armR:talk?140:30,bendR:talk?-130:-20,holdR:(x,y)=>{if(talk)phoneH(x,y,.2,1)},puffer:'#e0a43a'},YOU));
 const hy=HD(1830,1.0),ta=C((q-.9)/.3)*(1-C((q-2.6)/.2));
 thought3(560,hy-120,130,ta,470,hy-50,(x,yy)=>{X.save();X.font="70px 'Noto Color Emoji'";X.textAlign='center';X.fillText('🍕',x,yy-10);X.restore();txt('Lily, Fri',x,yy+62,30,'#151515',0,'900 ')});
 const mp=C((q-(MP-DV))/.5);if(mp>0){memo(560,1500,.45,{t,hop:mp,glow:1});if(mp<1)sparkles(560,1400,mp,10,170)}
 const fl=C((q-2.6)/.6);if(fl>0&&fl<1){X.save();X.font="74px 'Noto Color Emoji'";X.textAlign='center';X.fillText('🍕',lerp(560,470,eo(fl)),lerp(hy-120,hy+150,eo(fl))-Math.sin(fl*Math.PI)*60);X.restore()}
 grade('255,225,190',.08);
 if(q<MP-DV+.3)label3('You, 3 weeks earlier 🍂',C((q-.1)/.2));else label3('Memopai 😎 · in WhatsApp',C((q-(MP-DV)-.3)/.2))});
// E: the WhatsApp chat
const E0=T('s2')-.15;
sh(E0,(t,r)=>{NOFX=1;X.setTransform(1,0,0,1,0,0);const g=X.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#ff8a6a');g.addColorStop(1,'#7a3a9a');X.fillStyle=g;X.fillRect(0,0,1080,1920);glow(540,900,700,'255,230,200',.3);
 for(let k=0;k<18;k++){const x=(k*173)%1080,y=((k*311)+t*80)%1920;X.save();X.globalAlpha=.5;X.font="44px 'Noto Color Emoji'";X.fillText(['🍕','⭐','🌙','🍿'][k%4],x,y);X.restore()}
 const q=r+.6;phoneUI(540,930,1.16,q,{typing:q>1.6&&q<2.1,list:[{a:0,me:1,text:'"Friday at 4, remind me: Lily\'s sleepover. Buy pizza 🍕"',time:'15:16'},{a:2.1,me:0,text:'✅ Got it! Fri 16:00 → 🛏️ Lily\'s sleepover · buy pizza',time:'15:16'}]})});
// F: Friday 16:00 living room: notification, then you build the pillow fort, pizza on the table
const F0=T('s3')-.2,NT=.3;
sh(F0,(t,r)=>{const wk=eo(C(r/3.6));cam(lerp(420,620,wk),lerp(1150,1180,wk),lerp(1.15,1.02,wk),t,.08);
 proom(t,{win:780,lamp:180,plant:null,wall:'#ffe0c8',wall2:'#f6c8a8',floor:'#a7754c',floor2:'#7f5434',curtain:'#7a5ae0',curtain2:'#5a3ac0'});
 psofa(330,1500,.75,'#e86a8a','#c04a6a');
 const fort=C((r-1.6)/1.2);
 if(fort>0){X.save();X.globalAlpha=C(fort*2);pillowFort3(650,1560,.62*lerp(.6,1,eo(fort)),{t});X.restore()}
 if(r>1.2){pizza3(380,1640,.45,{t,steam:1})}
 const bring=eo(C((r-1.2)/.8));
 sm(lerp(300,470,bring),1840,.96,Object.assign({t,walk:bring>0&&bring<1?t:null,eyes:r>NT&&r<1.2?'wide':'happy',brow:'up',mouth:r>1.2?'grin':'o',look:r<1.2?[.2,-.4]:[.7,0],armL:r>1.6?120:30,bendL:-40,armR:r<1.2?120:60,bendR:r<1.2?-120:-40,holdR:(x,y)=>{if(r<1.2)phoneH(x,y,.3,r>NT);else popcorn3(x+20,y,.5)},jumper:'#3f8a7a'},YOU));
 sm(220,1640,.5,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.6,0],armL:150+Math.sin(t*8)*20,bendL:-20,armR:150,bendR:20,jumper:'#7cc47c',noshadow:1},KID,{y:0}));
 if(r>NT&&r<1.7)notif(338,C((r-NT)/.3)*(1-C((r-1.5)/.2)),'Memopai','🛏️ Lily\'s sleepover · buy pizza · 16:00');
 if(r>1.8)label3('Friday, 16:00 ⏰',C((r-1.8)/.2))});
// G: payoff = the same doorway: you open it with popcorn, fort + pizza behind, three face masks
sh(T('p1')-.45,(t,r)=>shotA(t,r,0,1));
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,2.0,1));
