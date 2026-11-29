// 2026-11-29 12:00 STORY — "'Mum... where is everybody?'" (12 plates. One guest: the dog.)
// craft ladder (look3.js): sm hair 'bob', partyHat3(), crown3(), partyTable3(), inviteFan3()
const YOU={hair:'bob',hairc:'#7a3b1e',col:'#f6d6bd',lashes:1};
const KID={hair:'spike',hairc:'#2a1a12',col:'#c08457'};
const SIT={legL:82,kneeL:82,legR:-82,kneeR:-82};
const HD=(y,s)=>y-767*s;
function phoneH(hx,hy,rot=-.15,on=0){X.save();X.translate(hx,hy-30);X.rotate(rot);if(on)glow(0,0,130,'130,240,160',.45);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,on?'#25d366':'#3a4a66',0);X.restore()}
function grade(c,a){X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='multiply';X.fillStyle=`rgba(${c},${a})`;X.fillRect(0,0,1080,1920);X.restore()}
function brackets(x,y,w,h,p,col='#ff3b3b'){if(p<=0)return;const k=lerp(1.6,1,eo(p)),W=w*k,H=h*k,L=50;X.save();X.globalAlpha=C(p*2);X.strokeStyle=col;X.lineWidth=10;X.lineCap='round';
 for(const[sx,sy]of[[-1,-1],[1,-1],[-1,1],[1,1]]){X.beginPath();X.moveTo(x+sx*W/2,y+sy*H/2-sy*L);X.lineTo(x+sx*W/2,y+sy*H/2);X.lineTo(x+sx*W/2-sx*L,y+sy*H/2);X.stroke()}X.restore()}
// party dog sitting on a chair with a hat; o.cream = cake on the nose, o.slice = plate with a slice in front
function partyDog(x,y,s,t,o={}){chair3(x-20*s,y+40*s,s*1.1,{col:'#c8975a'});dog(x,y,s,{t,wag:1,eyes:o.eyes||'happy',look:o.look||[0,0],tilt:o.tilt||0});
 const hx=x+70*s,hy=y-345*s;partyHat3(hx-10*s,hy-80*s,.42*s/.5*.9,-.25,'#4a8fe0','#ffffff');
 if(o.cream){ell(hx,hy+40*s,26*s,16*s,'#ffffff',4);circ(hx+16*s,hy+30*s,8*s,'#ff7aa8',0)}}
function guests(t,happy){const cs=['#ff5a7a','#4a8fe0','#ffd23f','#7cc47c','#b07ae0','#ff9a3c'],hs=['bun','mop','curl','braids','puffs','pigtails'],hc=['#e2508a','#d8662a',null,'#2a1a14','#1e1714','#c8602a'],sk=['#ffffff','#f2c9a0','#8d5a3b','#c08457','#6b4430','#f6d6bd'];
 for(let k=0;k<6;k++){const x=[180,290,400,560,700,820][k],hop=Math.abs(Math.sin(t*5+k*1.3))*14;sm(x,1560-hop,.48,{t:t+k+3,hair:['curl','afro','bun','spike','mop','braids'][k],hairc:['#151515','#1e1714','#ffd23f','#7a3b1e','#3a2a1a','#2a1a14'][k],col:['#f2c9a0','#6b4430','#ffffff','#c08457','#f6d6bd','#8d5a3b'][k],eyes:'happy',mouth:k%2?'open':'grin',brow:'up',look:[(470-x)/500,0],armL:150,bendL:-20,armR:20,noshadow:1,lashes:k==2?1:0});partyHat3(x,HD(1560-hop,.48)-.48*112,.26,k%2?.25:-.25,cs[k%6])}
 const xs=[230,330];for(let k=0;k<2;k++){const x=xs[k],hop=Math.abs(Math.sin(t*6+k))*18;
  sm(x,1640-hop,.6,{t:t+k,hair:hs[k],hairc:hc[k],col:sk[k],jumper:cs[k],eyes:'happy',mouth:k%2?'grin':'open',talk:k%2?null:t,brow:'up',look:[(470-x)/500,0],armL:140+Math.sin(t*5+k)*20,bendL:-30,armR:30,bendR:-20,lashes:k%2?0:1,noshadow:1});
  partyHat3(x,HD(1640-hop,.6)-.6*112,.32,(k%2?.2:-.2),cs[(k+2)%6])}}
// A: the party room. Tight on the kid in the crown, pull out to the empty table for 12, whip-pan to the dog with cream on its nose
function shotA(t,r,cv,happy){
 const pull=cv?1:eo(C((r-.2)/1.4)),dz=(cv||happy)?0:eo(C((r-2.0)/.55));
 if(happy)cam(lerp(560,540,eo(C(r/2.5))),lerp(1230,1200,eo(C(r/2.5))),lerp(1.22,1.1,eo(C(r/3))),t,.08);
 else cam(lerp(450,540,pull)+dz*120,lerp(1140,1200,pull)+dz*70,lerp(1.95,1.1,pull)+dz*.4,t,.06);
 partyRoom(t,{sun:1,win:820});
 // wall: '7' balloon, banner, frame, shelf with a present pile
 numBalloon(180,560,.9,t,'7','#ff5a7a');balloon(900,1150,.9,t,'#4a8fe0');balloon(960,1180,.8,t+1,'#ffd23f');
 wclock(860,1010,.45,3,happy?20:40);
 for(let k=0;k<3;k++){const gx=90+k*70;gift(gx,1270,.45,{col:['#ff5a7a','#7cc47c','#ffd23f'][k]})}
 const ky=1680,kx=470,ks=.78;
 sm(kx,ky,ks,Object.assign({t,eyes:happy?'happy':(r<1.6?'open':'sad'),brow:happy?'up':'sad',mouth:happy?'grin':(r<1.4&&!cv?'open':'frown'),talk:(!happy&&!cv&&r<1.4)?t:null,look:happy?[.2,-.1]:[Math.sin(t*1.5)*.7,-.1],tear:!happy&&r>1.4?1:0,
  armL:happy?150+Math.sin(t*7)*12:30,bendL:happy?-140:-40,armR:happy?150:30,bendR:happy?-140:-40,jumper:'#2f8a7a',noshadow:1},KID));
 crown3(kx,HD(ky,ks)-ks*118,ks*.62,{num:7,tilt:happy?.08:-.14});
 if(happy){guests(t,1);sm(650,1690,.8,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.6,.2],armL:30,bendL:-30,armR:95,bendR:-40,holdR:(x,y)=>{plate(x+20,y+10,.45);X.fillStyle='#ffd9e6';X.strokeStyle='#151515';X.lineWidth=4;X.beginPath();X.moveTo(x-10,y+4);X.lineTo(x+50,y+4);X.lineTo(x+20,y-32);X.closePath();X.fill();X.stroke()},jumper:'#e0a43a',noshadow:1},YOU));partyHat3(650,HD(1690,.8)-.8*112,.36,.18,'#7cc47c')}
 partyDog(happy?790:745,1500,.5,t,{cream:!happy,look:happy?[-.3,.2]:[.5,.4],tilt:happy?0:Math.sin(t*3)*6,eyes:happy?'happy':'wide'});
 partyTable3(540,1460,.66,{t,n:12,cake:0});
 cake(happy?560:640,1440,.36,{t});
 
 if(happy){confetti(r,50)}
 if(!happy&&!cv)brackets(780,1270,220,300,C((r-2.35)/.3));
 grade(happy?'255,215,170':'200,205,225',happy?.08:.12);
 if(cv)return;
 if(!happy){if(r>.25&&r<2.2)label3('His 7th birthday 🎈',C((r-.25)/.2)*(1-C((r-2.0)/.2)));if(r>2.6)label3('The only guest 🐶',C((r-2.6)/.2))}
 else{if(r>1.6)label3('You, sorted 😌',C((r-1.6)/.2))}}
sh(0,(t,r)=>shotA(t,r));
// B: hallway. You at the coat rack, hand in the pocket, twelve sealed invitations fan out
const B0=T('b1')-.3;
sh(B0,(t,r)=>{const z=eo(C(r/3));cam(lerp(560,600,z),lerp(1150,1080,z),lerp(1.05,1.28,z),t,.06);
 hallway(t,{});
 rr(820,560,170,220,10,'#c9a77a',6);rr(836,576,138,188,6,'#9fd0f0',0);
 coatRack3(560,1500,.9,['#8a6aa8','#c8553d','#3f5a80']);
 const lift=C((r-.5)/1.1);
 sm(420,1830,1.02,Object.assign({t,eyes:lift>.6?'wide':'open',brow:lift>.6?'worried':'flat',mouth:lift>.6?'o':'flat',look:[.6,.1],sweat:lift>.8?1:0,armL:20,bendL:-20,armR:lerp(40,95,lift),bendR:lerp(-20,-60,lift),
  holdR:(x,y)=>inviteFan3(x+30,y+10,.8,lift),jumper:'#3f5a80'},YOU));
 if(lift>.9)sparkles(640,1150,C((r-1.6)/.5),8,160,'#ff5a7a');
 grade('200,205,225',.1);
 if(r>.2)label3('Your coat pocket 🧥',C((r-.2)/.2))});
// C: rewind whirl → night kitchen table: you write the invitations, the 🎉 thought, Memo hops on, the thought flies into the phone
const C0=T('rw')-.3,DV=.7,MP=2.6;
sh(C0,(t,r)=>{const q=r-DV,tr=eo(C(q/4.4));
 if(r<DV){const w=r/DV;cam(560,1100,1.28+w*.6,t,0,-w*6.28);hallway(t,{});coatRack3(560,1500,.9,['#8a6aa8','#c8553d','#3f5a80']);inviteFan3(620,1180,.62,1);
  X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=w;X.fillStyle='#1d2238';X.fillRect(0,0,1080,1920);X.restore();
  X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=Math.sin(w*Math.PI);txt('⏪',540,960,200,'#fff',0,'400 ');X.restore();return}
 cam(lerp(440,560,tr),1150,lerp(1.18,1.05,tr),t,.08);
 proom(t,{win:520,night:1,lamp:300,wall:'#b9a4c9',wall2:'#9884ad',floor:'#6e4f3a',floor2:'#553b2a',curtain:'#3f5a80',curtain2:'#2f4766'});
 winFX(t,520,{});
 wclock(860,640,.6,9,15);fridge3(150,1500,.9,{});
 rr(250,1420,640,34,8,'#9a6a3a',6);rr(280,1454,24,260,4,'#7a4a2a',4);rr(836,1454,24,260,4,'#7a4a2a',4);
 const done=C(q/1.2),stack=Math.round(done*12);
 for(let k=0;k<stack;k++)envelope3(380,1410-k*5,.42,-.05+k*.01);
 const talk=q>MP-DV-.2;
 sm(640,1800,1.0,Object.assign({t,eyes:'open',brow:talk?'up':'flat',mouth:talk?'smile':'flat',talk:talk?t:null,look:talk?[.3,-.3]:[-.5,.5],
  armL:talk?60:40+Math.sin(t*14)*6,bendL:talk?-60:-110,armR:talk?140:40,bendR:talk?-130:-30,holdR:(x,y)=>{if(talk)phoneH(x,y,.2,1)},jumper:'#8a3a5a',noshadow:1},YOU,SIT));
 const hy=HD(1800,1.0),ta=C((q-1.1)/.3)*(1-C((q-2.4)/.2));
 thought3(790,hy-110,130,ta,700,hy-40,(x,yy)=>{X.save();X.font="70px 'Noto Color Emoji'";X.textAlign='center';X.fillText('🎉',x,yy-10);X.restore();txt('hand out Mon',x,yy+62,30,'#151515',0,'900 ')});
 const mp=C((q-(MP-DV))/.5);if(mp>0){memo(800,1420,.5,{t,hop:mp,glow:1});if(mp<1)sparkles(800,1310,mp,10,170)}
 const fl=C((q-2.4)/.7);if(fl>0&&fl<1){X.save();X.font="74px 'Noto Color Emoji'";X.textAlign='center';X.fillText('🎉',lerp(790,700,eo(fl)),lerp(hy-110,hy+150,eo(fl))-Math.sin(fl*Math.PI)*60);X.restore()}
 if(fl>=1)sparkles(700,hy+150,C((q-3.1)/.5),8,120,'#7cf0a0');
 grade('120,130,200',.12);
 if(q<MP-DV+.3)label3('You, 3 weeks earlier 🌙',C((q-.1)/.2));else label3('Memopai 😎 · in WhatsApp',C((q-(MP-DV)-.3)/.2))});
// E: the WhatsApp chat (voice note → transcript → ✅)
const E0=T('s2')-.15;
sh(E0,(t,r)=>{NOFX=1;X.setTransform(1,0,0,1,0,0);const g=X.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#5a2a6a');g.addColorStop(1,'#1f6a6a');X.fillStyle=g;X.fillRect(0,0,1080,1920);glow(540,900,700,'255,210,230',.3);
 for(let k=0;k<26;k++){const x=(k*173)%1080,y=((k*311)+t*90)%1920;X.save();X.globalAlpha=.6;rr(x,y,14,24,3,['#ff5a7a','#ffd23f','#7cf0a0','#4a8fe0'][k%4],0);X.restore()}
 const q=r+.6;phoneUI(540,930,1.16,q,{typing:q>1.3&&q<1.8,list:[{a:0,me:1,voice:1,dur:'0:03',pl:C(q/1),time:'21:16'},{a:.4,me:1,text:'"Monday at 8, remind me: hand out the party invitations 🎉"',time:'21:16'},{a:1.8,me:0,text:'✅ Got it! Mon 08:00 → 🎉 Hand out the invitations',time:'21:16'}]})});
// F: Monday 08:00 school gate: notification, he runs to two classmates with envelopes, they jump
const F0=T('s3')-.2,NT=.3;
sh(F0,(t,r)=>{const wk=eo(C(r/2.8));cam(lerp(440,600,wk),lerp(1160,1120,wk),lerp(1.12,1.02,wk),t,.08);
 {const _pb=pblur;pblur=(px,fn)=>fn();school(t,{warm:1,h:8,m:0});pblur=_pb}
 X.fillStyle='#9a9a9a';X.fillRect(-300,1480,1700,700);for(let k=-3;k<12;k++)line([[k*120,1480],[k*120-40,1920]],4,'rgba(255,255,255,.25)');
 const run=eo(C((r-1.0)/.9));
 for(let k=0;k<2;k++){const x=780+k*110,jump=r>1.9?Math.abs(Math.sin(t*7+k))*30:0;sm(x,1700-jump,.58,{t:t+k,hair:k?'braids':'mop',hairc:k?'#2a1a14':'#d8662a',col:k?'#8d5a3b':'#ffffff',jumper:k?'#9a3ac8':'#e0a43a',eyes:r>1.9?'happy':'open',mouth:r>1.9?'grin':'smile',brow:'up',look:[-.6,0],armL:r>1.9?150:20,bendL:-20,armR:r>1.9?150:20,bendR:-20,lashes:k})}
 const kx=lerp(470,690,run);
 sm(kx,1730,.66,Object.assign({t,walk:run>0&&run<1?t:null,eyes:'happy',brow:'up',mouth:'grin',look:[.6,0],armR:r>1.0?110:20,bendR:-20,holdR:(x,y)=>{if(r>1.0)envelope3(x+10,y-10,.32,-.2)},armL:20,bendL:-20,jumper:'#2f8a7a'},KID));
 if(r>1.9)for(let k=0;k<2;k++)envelope3(790+k*110,1250+Math.sin(t*6+k)*10,.28,.2);
 sm(300,1840,.98,Object.assign({t,eyes:r>NT&&r<1.0?'wide':'happy',brow:'up',mouth:r>1.0?'grin':'o',look:r<1.0?[.2,-.4]:[.7,0],armL:30,bendL:-30,armR:r<1.6?120:30,bendR:r<1.6?-120:-20,holdR:(x,y)=>{if(r<1.6)phoneH(x,y,.3,r>NT)},puffer:'#c8553d'},YOU));
 if(r>NT&&r<1.9)notif(338,C((r-NT)/.3)*(1-C((r-1.7)/.2)),'Memopai','🎉 Hand out the party invitations · 08:00');
 if(r>1.9)label3('Monday, 08:00 ⏰',C((r-1.9)/.2))});
// G: payoff = the same party framing, full of kids; the dog gets the first slice
sh(T('p1')-.45,(t,r)=>shotA(t,r,0,1));
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,1.0,1));
