// 2026-11-29 20:00 STORY 2 — 'Love... which floor did we park on?' (multi-storey car park, older couple)
// craft ladder (look3.js): carPark3() car-park level set, carEyes3() car that 'recognises' you, carBlink3() indicator unlock, carFob3() key fob
const GMA={hair:'bun',hairc:'#dedede',col:'#f2c9a0',lashes:1,jumper:'#7a3a8a'};
const GPA={hair:'bald',col:'#a86e4a',beard:1,beardc:'#f0f0f0',jumper:'#3f7a5a'};
const HD=(y,s)=>y-767*s;
function grade(c,a){X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='multiply';X.fillStyle=`rgba(${c},${a})`;X.fillRect(0,0,1080,1920);X.restore()}
function phoneH(hx,hy,rot=-.15,on=0){X.save();X.translate(hx,hy-30);X.rotate(rot);if(on)glow(0,0,130,'130,240,160',.45);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,on?'#25d366':'#3a4a66',0);X.restore()}
const bagH=(c,o={})=>(x,y)=>gbag(x,y+108,.48,Object.assign({col:c},o));
const RED={lvl:'2',name:'RED',col:'#e2533d'},BLUE={lvl:'4',name:'BLUE',col:'#2f6fd6'};
const CARS2=[{x:-330,col:'#4a8fe0'},{x:120,col:'#ffd23f',flip:1},{x:640,col:'#c9ced6',col2:'#9aa0a8'},{x:1150,col:'#7cc47c',flip:1},{x:1640,col:'#b07ae0'}];
function couple(t,gx,gy,s,o={}){// grandpa left, grandma (YOU) right
 const happy=o.happy,lost=!happy;
 sm(gx,gy,s,Object.assign({t,eyes:happy?'happy':'open',brow:happy?'up':'worried',mouth:o.gtalk?'open':(happy?'grin':'frown'),talk:o.gtalk?t:null,look:o.glook||[Math.sin(t*1.7)*.8,-.1],
  armL:20,bendL:-15,armR:o.gArm||20,bendR:-15,holdL:bagH('#c9925a',{baguette:1}),holdR:o.gHold||null,walk:o.walk?t:null,sweat:lost&&o.sweat?1:0},GPA));
 const yx=gx+(o.dx||230);
 sm(yx,gy+10,s*.96,Object.assign({t,eyes:happy?'happy':(o.yeyes||'open'),brow:happy?'up':'worried',mouth:happy?'smile':'o',look:o.ylook||[Math.sin(t*1.3+2)*.8,-.2],
  armL:o.yArmL||20,bendL:-15,armR:20,bendR:-15,holdL:o.yHoldL||null,holdR:bagH('#e2533d',{leaf:1}),walk:o.walk?t+.3:null,sweat:lost&&o.sweat?1:0},GMA))}
// A: level 2 RED, night. Tight on grandpa asking, pull out to both lost among the cars
function shotA(t,r,cv){const p=cv?1:eo(C((r-.15)/1.8));
 cam(lerp(400,540,p),lerp(HD(1760,.9)+20,1150,p),lerp(2.1,1.06,p),t,.06);
 carPark3(t,Object.assign({flick:1,cars:CARS2,pay:860,exitX:150},RED));
 couple(t,400,1760,.9,{gtalk:!cv&&r<1.9,sweat:r>3,glook:r<1.9&&!cv?[.6,-.1]:null,dx:250});
 grade('190,200,230',.12);
 if(cv)return;
 if(r>2.4)label3('You, level ??? 😬',C((r-2.4)/.2))}
sh(0,(t,r)=>shotA(t,r));
// B: tracking shot, the couple walks past the same silver car. Its eyes follow them. Lap 4.
const B0=T('b1')-.3;
sh(B0,(t,r)=>{const w=C(r/6),wx=lerp(1050,80,w);
 cam(wx+250,1140,1.12,t,.05);
 const cars=[{x:-420,col:'#7cc47c'},{x:60,col:'#4a8fe0',flip:1},{x:820,s:.56,col:'#c9ced6',col2:'#9aa0a8',eyes:{look:[C((wx+120-820)/300+1)*2-1,.1],lid:r>2.2?.45:0,brow:r>2.2?1:0}},{x:1400,col:'#ffd23f',flip:1}];
 carPark3(t,Object.assign({flick:1,cars,sweep:1,exitX:900},RED));
 couple(t,wx,1760,.86,{walk:1,dx:230,sweat:1,glook:[-.6,0],ylook:[-.4,-.1]});
 grade('190,200,230',.12);
 if(r>.3)label3('Same car. Lap 4 🔁',C((r-.3)/.2))});
// C: rewind whirl -> level 4 BLUE at 5 pm (dusk): you step out of your red car, voice-note Memopai, Memo hops on the bonnet
const C0=T('rw')-.3,DV=.7,MP=1.9;
sh(C0,(t,r)=>{if(r<DV){const w=r/DV;cam(540,1150,1.12+w*.6,t,0,-w*6.28);carPark3(t,Object.assign({cars:CARS2},RED));
  X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=w;X.fillStyle='#1d2238';X.fillRect(0,0,1080,1920);X.restore();
  X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=Math.sin(w*Math.PI);txt('⏪',540,960,200,'#fff',0,'400 ');X.restore();return}
 const q=r-DV,z=eo(C(q/4.5));cam(lerp(470,560,z),lerp(1120,1150,z),lerp(1.2,1.08,z),t,.06);
 carPark3(t,Object.assign({dusk:1,cars:[{x:-120,col:'#ffd23f'},{x:760,col:'#c8553d',col2:'#9a3a28',flip:1}],pillars:[260,1300],exitX:-200,sweep:0},BLUE));
 const talk=q>.6;
 sm(380,1780,.92,Object.assign({t,eyes:'open',brow:'up',mouth:talk?'smile':'flat',talk:talk?t:null,look:talk?[.4,-.3]:[.6,0],armL:20,bendL:-15,armR:talk?140:30,bendR:talk?-130:-20,holdR:(x,y)=>{if(talk)phoneH(x,y,.2,1)},holdL:(x,y)=>carFob3(x,y+40,.8,0)},GMA));
 const hy=HD(1780,.92),ta=C((q-.7)/.3)*(1-C((q-2.6)/.2));
 thought3(560,hy-130,135,ta,450,hy-40,(x,yy)=>{txt('🅿️ 4 BLUE',x,yy-14,40,'#2f6fd6',0,'900 ');txt('⏰ till 8',x,yy+44,34,'#151515',0,'900 ')});
 const mp=C((q-MP)/.5);if(mp>0){memo(800,1430,.5,{t,hop:mp,glow:1});if(mp<1)sparkles(800,1320,mp,10,170)}
 const fl=C((q-2.6)/.7);if(fl>0&&fl<1)txt('🅿️',lerp(560,450,eo(fl)),lerp(hy-130,hy+150,eo(fl))-Math.sin(fl*Math.PI)*60,70,'#2f6fd6',0,'900 ');
 grade('255,210,170',.08);
 if(q<MP+.3)label3('You, 5 pm, level 4 🅿️',C((q-.1)/.2));else label3('Memopai 😎 · in WhatsApp',C((q-MP-.3)/.2))});
// E: the WhatsApp chat
const E0=T('s2')-.15;
sh(E0,(t,r)=>{NOFX=1;X.setTransform(1,0,0,1,0,0);const g=X.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#1f3a7a');g.addColorStop(1,'#1f6a6a');X.fillStyle=g;X.fillRect(0,0,1080,1920);glow(540,900,700,'180,220,255',.3);
 for(let k=0;k<18;k++){const x=(k*173)%1080,y=((k*311)+t*70)%1920;X.save();X.globalAlpha=.25;txt(k%2?'🅿️':'4',x,y,44,'#fff',0,'900 ');X.restore()}
 const q=r+.6;phoneUI(540,930,1.16,q,{typing:q>1.5&&q<2.0,list:[{a:0,me:1,voice:1,dur:'0:04',pl:C(q/1),time:'17:02'},{a:.4,me:1,text:'"At 7:45, remind me: parking ends at 8. Car\'s on level 4, blue 🅿️"',time:'17:02'},{a:2.0,me:0,text:'✅ Got it! Today 19:45 ⏰ Parking ends at 8 · 🅿️ Level 4, blue',time:'17:02'}]})});
// F: 19:45 at the lifts: notification, you both walk straight to the red car at the blue pillar, it blinks open
const F0=T('s3')-.2,NT=.3;
sh(F0,(t,r)=>{const wk=eo(C((r-1.1)/2.2)),wx=lerp(160,560,wk);cam(lerp(380,640,wk),1140,lerp(1.14,1.04,wk),t,.06);
 carPark3(t,Object.assign({flick:0,cars:[{x:-300,col:'#4a8fe0'},{x:1040,col:'#c8553d',col2:'#9a3a28',flip:1,blink:r>2.6?r-2.6:0}],pillars:[-560,330,1500],exitX:520,pay:-100},BLUE));
 // lift doors on the left
 rr(-260,1000,220,330,8,'#b8bec8',5);line([[-150,1000],[-150,1330]],5,'#151515');rr(-232,950,164,40,8,'#151515',0);txt('LIFT ▲▼',-150,972,24,'#7cf0a0',0,'900 ');
 couple(t,wx,1760,.86,{happy:r>1.1,walk:wk>0&&wk<1,dx:220,gHold:null,yArmL:r<1.8?55:20,yHoldL:(x,y)=>{if(r<1.8)phoneH(x,y,.3,r>NT);else if(r>2.4)carFob3(x,y,.8,r-2.4)},glook:[.6,0],ylook:r<1.1?[.2,-.4]:[.6,0]});
 grade('190,205,240',.08);
 if(r>NT&&r<2.1)notif(338,C((r-NT)/.3)*(1-C((r-1.9)/.2)),'Memopai','⏰ 19:45 · Parking ends at 8 · 🅿️ Level 4, blue');
 if(r>2.1)label3('7:45 pm, level 4 ✅',C((r-2.1)/.2))});
// G: payoff = frame-1 framing reversed: level 4 BLUE, both by the red car, it blinks, camera pushes back in on grandpa's grin (bookend)
sh(T('p1')-.45,(t,r)=>{const pin=eo(C((r-1.6)/1.5));
 cam(lerp(560,420,pin),lerp(1150,HD(1760,.9)+40,pin),lerp(1.06,1.9,pin),t,.05);
 carPark3(t,Object.assign({cars:[{x:-200,col:'#ffd23f'},{x:960,col:'#c8553d',col2:'#9a3a28',flip:1,blink:r%1.4},{x:1700,col:'#4a8fe0'}],pillars:[200,1400],exitX:-500},BLUE));
 couple(t,400,1760,.9,{happy:1,dx:250,glook:[.3,-.1],ylook:[-.4,-.1]});
 sparkles(560,1050,C(r/.8),10,260,'#7cf0a0');
 grade('255,225,190',.06);
 if(r>.3)label3('You, sorted 😌',C((r-.3)/.2))});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,2.6,1));
