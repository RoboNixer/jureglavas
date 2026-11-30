// 2026-11-30 19:00 LIFE WITH vs WITHOUT — "'Dad! Miss Petra waited for you for an hour!'" (Parents' evening. Same week, twice.)
// craft ladder (look3.js): classroom3() parents'-evening classroom set, kidTable3() (biscuits + tea), tinyChair3() (name card + cobweb), reportCard3() report-card stamp
const YOU={hair:'mop',hairc:'#2a1d16',col:'#f0c8a0',beard:1,beardc:'rgba(60,40,28,.9)',jumper:'#d9534f'};   // dad: dark mop, stubble, red jumper
const ANA={hair:'long',hairc:'#17110e',col:'#c08457',lashes:1,jumper:'#2ea47a'};                          // your partner
const KID={hair:'puffs',hairc:'#1a1210',col:'#8d5a3b',tiec:'#ffd23f',lashes:1,jumper:'#2f4a8a'};          // your daughter, school jumper
const PETRA={hair:'bob',hairc:'#b5482a',col:'#f6d6bd',lashes:1,jumper:'#7a5cc4'};                         // Miss Petra
const SIT={legL:82,kneeL:82,legR:-82,kneeR:-82};
function grade(c,a){X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='multiply';X.fillStyle=`rgba(${c},${a})`;X.fillRect(0,0,1080,1920);X.restore()}
function phoneH(hx,hy,rot=-.15,on=0){X.save();X.translate(hx,hy-30);X.rotate(rot);if(on)glow(0,0,130,'130,240,160',.45);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,on?'#25d366':'#3a4a66',0);X.restore()}
function pingRing(x,y,t,p){if(p<=0)return;for(let k=0;k<2;k++){const q=(t*1.6+k/2)%1;X.globalAlpha=(1-q)*.7*p;X.strokeStyle='#25d366';X.lineWidth=6;X.beginPath();X.arc(x,y,16+q*40,0,7);X.stroke()}X.globalAlpha=1}
// the school letter: 'PARENTS' EVENING', big red MISSED, 'Waited: 60 min'
function letter(x,y,s,rot=0,missed=1){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.fillStyle='rgba(0,0,0,.18)';X.fillRect(-142,-172,300,360);
 rr(-150,-180,300,360,10,'#fffef8',6);rr(-150,-180,300,64,10,'#2f5a46',0);txt("PARENTS'",0,-160,30,'#fff',0,'900 ');txt('EVENING 🍎',0,-128,30,'#fff',0,'900 ');
 txt('Thu 6 pm',0,-70,36,'#151515',0,'800 ');
 if(missed){X.save();X.rotate(-.18);rr(-120,-30,240,92,14,'rgba(232,88,74,.12)',0);X.strokeStyle='#e8584a';X.lineWidth=8;X.beginPath();X.roundRect(-120,-30,240,92,14);X.stroke();txt('MISSED ❌',0,16,46,'#e8584a',0,'900 ');X.restore();
  txt('Waited: 60 min ⏰',0,118,30,'#151515',0,'800 ')}
 else{for(let k=0;k<4;k++)line([[-110,-20+k*36],[110-(k%2)*40,-20+k*36]],5,'rgba(0,0,0,.2)')}
 X.restore()}
// lounge set (shared by A and F)
function lounge(t,o={}){proom(t,{win:780,night:o.night,lamp:o.night?170:null,plant:null,wall:o.night?'#c9d6ef':'#ffe6cc',wall2:o.night?'#a8b8dc':'#f6caa6',floor:'#9a7050',floor2:'#704c32',curtain:'#e0a43a',curtain2:'#b8801f',frame:[480,560]});
 // bookshelf + TV glow on the right wall
 rr(940,820,260,430,8,'#8a5a3a',7);for(let r=0;r<3;r++){line([[950,950+r*120],[1190,950+r*120]],8,'#6a4028');for(let k=0;k<5;k++)rr(960+k*42,885+r*120,32,62,4,['#e8584a','#4dabf7','#ffd23f','#69db7c','#da77f2'][(k+r)%5],3)}
 if(o.night){glow(120,1150,420,'120,170,255',.25+.08*Math.sin(t*9)*Math.sin(t*3.3))}
 psofa(360,1480,.95,'#3f5a80','#2f466a');
 // cat on the sofa arm, tail swish
 X.save();X.translate(130,1250);ell(0,0,70,40,'#f2a65a',5);circ(55,-30,32,'#f2a65a',5);X.fillStyle='#151515';X.beginPath();X.moveTo(40,-58);X.lineTo(48,-80);X.lineTo(60,-60);X.fill();X.beginPath();X.moveTo(64,-58);X.lineTo(76,-80);X.lineTo(82,-56);X.fill();
 X.strokeStyle='#f2a65a';X.lineWidth=14;X.lineCap='round';X.beginPath();X.moveTo(-60,0);X.quadraticCurveTo(-110,-20+Math.sin(t*3)*30,-100,-70);X.stroke();X.lineWidth=4;X.strokeStyle='#151515';X.beginPath();X.arc(50,-30,6,0,3);X.stroke();X.beginPath();X.arc(68,-30,6,0,3);X.stroke();X.restore()}
// A: Thursday 19:30, lounge. Tight on your kid + the MISSED letter, pull out: you in front of the sofa with crisps and the remote.
function shotA(t,r,cv){const pull=cv?.78:eo(C((r-.9)/1.6));
 if(cv)cam(560,1020,1.0,t,0);else cam(lerp(640,540,pull),lerp(1250,1140,pull),lerp(1.6,1.05,pull),t,.06);
 lounge(t,{night:1});
 const yell=!cv&&r<2.3,run=cv?1:eo(C(r/.5));
 // you
 const fr=C((r-.6)/.3);
 sm(360,1800,1.0,Object.assign({t,eyes:fr>.5||cv?'wide':'open',brow:'worried',mouth:fr>.5||cv?'o':'smile',look:[.7,-.1],sweat:r>2.4||cv?1:0,armL:60,bendL:-90,armR:40,bendR:-70,
  holdL:(x,y)=>{X.save();X.translate(x+20,y);ell(0,0,70,26,'#ffd23f',5);for(let k=0;k<6;k++)ell(-40+k*16,-14-(k%2)*6,14,8,'#f4c06a',3);X.restore()},
  holdR:(x,y)=>{rr(x-10,y-50,26,80,8,'#2a2a34',4)}},YOU));
 // falling crisp (comic freeze beat)
 if(fr>0&&fr<1&&!cv){X.save();X.translate(420,lerp(1240,1700,fr));X.rotate(fr*6);ell(0,0,16,9,'#f4c06a',3);X.restore()}
 // your kid runs in holding up the letter
 const kx=lerp(900,660,run);
 sm(kx,1820,.66,Object.assign({t,walk:run<1?t:null,flip:1,eyes:'open',brow:'angry',mouth:yell?'open':'frown',talk:yell?t:null,look:[-.7,0],armL:140,bendL:-40,armR:150,bendR:30},KID));
 letter(kx-150,1290,.6,-.08,1);
 grade('205,205,235',.1);
 if(cv)return;
 if(r>2.4)label3('You, Thursday 19:30 😬',C((r-2.4)/.2))}
sh(0,(t,r)=>shotA(t,r));
// B: same evening, 18:50, the classroom. Tracking pan from the clock to Miss Petra alone at the tiny table, biscuits waiting, cobweb on the DAD chair.
const B0=T('b1')-.3;
sh(B0,(t,r)=>{const z=eo(C(r/1.9));cam(lerp(860,560,z),lerp(900,1120,z),lerp(1.35,1.1,z),t,.06);
 classroom3(t,{clock:[18,50],dusk:1});
 const tap=Math.sin(t*14)>0;
 sm(560,1700,.86,Object.assign({t,eyes:'open',lid:.35,brow:'sad',mouth:'flat',look:r<1?[.7,-.6]:[-.2,.3],armL:30,bendL:-40,armR:tap?62:55,bendR:-80,specs:1},PETRA));
 kidTable3(560,1430,.9,{t,plate:1});
 tinyChair3(330,1560,.8,{col:'#4dabf7',name:'DAD',web:C((r-.6)/.8)});
 tinyChair3(790,1560,.8,{col:'#ff922b'});
 grade('200,200,235',.1);
 label3('Miss Petra, 18:50 🍪',C((r-.15)/.2))});
// C: rewind whirl -> Monday 17:10 kitchen: your kid hands you the letter, you voice-note Memopai, the 🍎 thought flies into the phone, Memo hops on the counter
const C0=T('rw')-.3,DV=.7,VN=3.4;
sh(C0,(t,r)=>{const q=r-DV,tr=eo(C(q/4.6));
 if(r<DV){const w=r/DV;cam(560,1100,1.1+w*.6,t,0,-w*6.28);classroom3(t,{clock:[18,50],dusk:1});
  X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=w;X.fillStyle='#ffcf7a';X.fillRect(0,0,1080,1920);X.restore();
  X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=Math.sin(w*Math.PI);txt('⏪',540,960,200,'#fff',0,'400 ');X.restore();return}
 cam(lerp(640,520,tr),lerp(1120,1160,tr),lerp(1.25,1.05,tr),t,.08);
 proom(t,{win:330,lamp:null,plant:null,wall:'#d8f0e4',wall2:'#b8e0cc',floor:'#c49a6a',floor2:'#9a7046',curtain:'#ff8a6a',curtain2:'#e06a4a'});
 // counter + cupboards + fridge with drawings
 rr(-200,1180,560,40,8,'#f2e6d2',6);rr(-200,1220,560,300,6,'#e8a86a',6);for(let k=0;k<3;k++)rr(-170+k*180,1250,150,240,10,'#f0b880',5);
 for(let k=0;k<2;k++)rr(-170+k*180,880,150,200,10,'#f0b880',5);
 X.save();X.globalAlpha=.6;for(let k=0;k<2;k++){X.strokeStyle='#fff';X.lineWidth=5;X.beginPath();X.moveTo(120+k*30,1150);X.bezierCurveTo(110+k*30+Math.sin(t*3)*10,1100,140+k*30,1060,120+k*30,1010);X.stroke()}X.restore();rr(80,1120,110,64,14,'#555',5);
 fridge3(880,1560,.95,{open:0});rr(820,1010,90,110,4,'#fffef6',3);circ(850,1040,14,'#ffd23f',0);rr(830,1060,60,40,4,'#69db7c',2);
 const hand=C((q-.2)/.6),hold=q>.8;
 // kid hands the letter over
 sm(lerp(760,650,hand),1820,.62,Object.assign({t,walk:hand>0&&hand<1?t:null,flip:1,eyes:'happy',brow:'up',mouth:'grin',look:[-.7,-.2],armL:hold?30:110,bendL:-30,armR:20,
  holdL:(x,y)=>{if(!hold)letter(x-30,y-60,.4,-.2,0)}},KID));
 const talk=q>VN-DV-.6;
 sm(380,1830,1.0,Object.assign({t,eyes:talk?'happy':'open',brow:'up',mouth:talk?'smile':'o',talk:talk?t:null,look:talk?[.2,-.3]:[.6,.1],armL:hold?80:30,bendL:hold?-80:-20,armR:talk?140:30,bendR:talk?-130:-20,
  holdL:(x,y)=>{if(hold&&!talk)letter(x+40,y-60,.42,.1,0)},holdR:(x,y)=>{if(talk)phoneH(x,y,.2,1)}},YOU));
 const hy=1830-767,ta=C((q-(VN-DV-.4))/.3)*(1-C((q-(VN-DV+1.1))/.2));
 thought3(600,hy-110,130,ta,480,hy-40,(x,yy)=>{X.save();X.font="66px 'Noto Color Emoji'";X.textAlign='center';X.fillText('🍎',x,yy-14);X.restore();txt('Thu 6 pm',x,yy+58,32,'#151515',0,'900 ')});
 const fl=C((q-(VN-DV+1.1))/.6);if(fl>0&&fl<1){X.save();X.font="72px 'Noto Color Emoji'";X.textAlign='center';X.fillText('🍎',lerp(600,480,eo(fl)),lerp(hy-110,hy+150,eo(fl))-Math.sin(fl*Math.PI)*60);X.restore()}
 const mp=C((q-(VN-DV+1.4))/.5);if(mp>0){memo(170,1160,.42,{t,hop:mp,glow:1});if(mp<1)sparkles(170,1060,mp,10,170)}
 grade('255,230,195',.06);
 if(q<VN-DV-.5)label3('⏪ Monday, 17:10 📩',C((q-.1)/.2));else steps3(1,C((q-(VN-DV-.5))/.25),{labels:['You voice-note Memopai 🎤','Both phones ping ⏰','You both go ✅']})});
// E: the WhatsApp chat (voice note transcribed + Memopai's reply)
const E0=T('s2')-.15;
sh(E0,(t,r)=>{NOFX=1;X.setTransform(1,0,0,1,0,0);const g=X.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#ffcf6a');g.addColorStop(1,'#2f8a6a');X.fillStyle=g;X.fillRect(0,0,1080,1920);glow(540,900,700,'255,240,200',.3);
 for(let k=0;k<18;k++){const x=(k*173)%1080,y=((k*311)+t*80)%1920;X.save();X.globalAlpha=.45;X.font="44px 'Noto Color Emoji'";X.fillText(['🍎','📚','✏️','⭐'][k%4],x,y);X.restore()}
 const q=r+.6;phoneUI(540,930,1.16,q,{typing:q>2.0&&q<2.5,list:[{a:0,me:1,text:'🎤 0:04  "Thursday at 5, remind me and Ana: parents\' evening at 6 🍎"',time:'17:11'},{a:2.5,me:0,text:'✅ Got it! Thu 17:00 · I\'ll remind you and Ana 🍎',time:'17:11'}]})});
// F: Ana taps Accept, then Thursday 17:00: both phones ping in the lounge, you both grab your coats
const F0=T('s3')-.2,AC=1.25;
sh(F0,(t,r)=>{
 if(r<AC){NOFX=1;X.setTransform(1,0,0,1,0,0);const g=X.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#2f8a6a');g.addColorStop(1,'#16463a');X.fillStyle=g;X.fillRect(0,0,1080,1920);glow(540,1000,600,'180,255,210',.3);
  acceptPhone3(540,1020,1.5,{p:C((r-.35)/.5),name:'Ana',what:"🍎 Parents' evening"});label3('Ana, 1 tap 👆',C((r-.05)/.2));return}
 const q=r-AC,wk=eo(C(q/2.2));cam(lerp(480,560,wk),lerp(1120,1150,wk),lerp(1.12,1.0,wk),t,.08);
 lounge(t,{night:0});
 const ping=C(q/.2),go=C((q-1.5)/.6);
 sm(lerp(340,300,go),1820,.98,Object.assign({t,eyes:q>.1?'wide':'open',brow:'up',mouth:q>.6?'grin':'o',look:[.4,-.4],armL:go>0?150:30,bendL:-20,armR:75,bendR:-95,holdR:(x,y)=>{phoneH(x,y,.3,1);pingRing(x,y-30,t,ping*(1-go))}},YOU));
 sm(lerp(680,720,go),1820,.94,Object.assign({t,flip:1,eyes:q>.1?'wide':'open',brow:'up',mouth:q>.6?'grin':'o',look:[-.4,-.4],armL:75,bendL:-95,armR:go>0?150:30,bendR:20,holdL:(x,y)=>{phoneH(x,y,-.3,1);pingRing(x,y-30,t,ping*(1-go))}},ANA));
 if(q<1.1)notif(338,C(q/.25)*(1-C((q-.9)/.2)),'Memopai','🍎 Parents\' evening at 6 · Thu 17:00');
 if(q>1.05)steps3(2,C((q-1.05)/.25),{labels:['You voice-note Memopai 🎤','Both phones ping ⏰','You both go ✅']})});
// G: payoff: same classroom, warm, 18:00: you + Ana squeezed on the tiny chairs, Miss Petra beaming, biscuits being eaten; your kid bursts in; report card A+
const G0=T('p1')-.45,K2=T('k2')-G0;
function shotG(t,r,cv){const crane=cv?1:eo(C(r/2.2)),push=cv?0:eo(C((r-K2+.2)/1.6));
 cam(lerp(540,520,crane),lerp(780,1140,crane)-push*30,lerp(1.25,1.0,crane)+push*.12,t,.06);
 classroom3(t,{clock:[18,2],warm:1,bunting:1,board:["PARENTS' EVENING","Welcome! 🍎"]});
 sm(760,1700,.86,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',talk:r>1.2&&r<2.6?t:null,look:[-.7,.2],armL:60,bendL:-60,armR:30,bendR:-30,specs:1,flip:1},PETRA));
 tinyChair3(300,1560,.8,{col:'#4dabf7',name:'DAD'});tinyChair3(560,1560,.8,{col:'#ff922b'});
 const bob=Math.sin(t*4)*4;
 sm(300,1549+340*.8,.8,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.6,-.1],armL:40,bendL:-60,armR:100,bendR:-90,holdR:(x,y)=>{circ(x+8,y-10,22,'#c98a4a',4)}},YOU,SIT));
 sm(560,1549+340*.8+bob*0,.8,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[.6,-.1],armL:40,bendL:-60,armR:30,bendR:-50},ANA,SIT));
 kidTable3(560,1520,.95,{t,plate:cv?.6:lerp(1,.3,C((r-1)/3)),crumbs:1});
 const kin=cv?0:eo(C((r-K2+.4)/.5));
 if(kin>0){const hop=Math.abs(Math.sin(t*7))*24;sm(lerp(1120,700,kin),1860-hop,.6,Object.assign({t,walk:kin<1?t:null,flip:1,eyes:'happy',brow:'up',mouth:r>K2&&r<K2+2.2?'open':'grin',talk:r>K2&&r<K2+2.2?t:null,look:[-.7,-.2],armL:150,bendL:-20,armR:150,bendR:20},KID))}
 sparkles(560,1150,C((r-.4)/.7),10,260,'#ffd23f');
 grade('255,225,180',.05);
 if(cv)return;
 if(r<1.9)steps3(3,C(r/.25),{labels:['You voice-note Memopai 🎤','Both phones ping ⏰','You both go ✅']});
 else if(r<K2-.2)label3('You, sorted 😌',C((r-1.9)/.2));
 else reportCard3(C((r-K2+.1)/.6),{y:420,rows:[['Attendance','✓','#1faa59'],['Biscuits','eaten 🍪','#151515'],['Parent','A+','#1faa59']]})}
sh(G0,(t,r)=>shotG(t,r));
sh(T('cta'),(t,r)=>endcard(t,r));
// stills for the cover + grid post (no overlays)
sh(1000,(t,r)=>shotA(t,2.6,1));
sh(2000,(t,r)=>{cam(560,1120,1.1,t,0);classroom3(t,{clock:[18,50],dusk:1});sm(560,1700,.86,Object.assign({t,eyes:'open',lid:.35,brow:'sad',mouth:'flat',look:[-.2,.3],armL:30,bendL:-40,armR:55,bendR:-80,specs:1},PETRA));kidTable3(560,1430,.9,{t,plate:1});tinyChair3(330,1560,.8,{col:'#4dabf7',name:'DAD',web:1});tinyChair3(790,1560,.8,{col:'#ff922b'});grade('200,200,235',.1)});
sh(2100,(t,r)=>shotG(t,2.4,1));
sh(2200,(t,r)=>shotA(t,2.6,1));
