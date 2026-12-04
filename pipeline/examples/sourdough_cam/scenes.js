// 2026-12-04 13:00 WHAT IS MEMOPAI — "Can it remind me every week?" KITCHEN-CAM explainer (craft ladder look3: sourdough3, kitchenCam3)
const YOU={hair:'manbun',tiec:'#3a2a1c',hairc:'#3a2a1c',col:'#f0c8a0',beard:1,pj:'#7fa7d9'};
const FLAT={hair:'afro',col:'#7a4a2c',tee:'#ff8a3d'};
const L3=['You text it once 💬','Sunday 10:00: ping ⏰','Bob fed ✅'];
const FX=720,FY=1600,FS=.9; // fridge on the floor
const JX=FX,JY=FY-FS*370+4; // jar on the top shelf
function grade(c,a){X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='multiply';X.fillStyle=`rgba(${c},${a})`;X.fillRect(0,0,1080,1920);X.restore()}
const spoon=(x,y)=>{line([[x,y],[x+40,y-70]],10,'#9aa7b2');ell(x+46,y-80,18,12,'#c9d6de',5,-.9)};
const phoneHand=(on)=>(x,y)=>{rr(x-26,y-60,52,100,11,'#1b1b1f',4);rr(x-19,y-51,38,80,6,on?'#25d366':'#3a4a6a',0);if(on)glow(x,y-10,90,'120,255,190',.5)};
function kitchen(t,o={}){kitchenIn3(t,o);fridge3(FX,FY,FS,{open:o.open==null?.85:o.open,dark:o.dark});}
// A: frame 1 = night-vision kitchen cam: Bob oozes out of the open fridge, flatmate in a towel... (tee) runs in pointing; lights on -> YOU in pyjamas
function shotA(t,r,cv){const night=cv?1:1-C((r-3.0)/.35);
 if(cv)cam(640,990,1.05,t,0);else if(r<3.0)cam(lerp(560,660,eio(C(r/3))),lerp(1080,1160,eio(C(r/3))),lerp(1.0,1.12,eio(C(r/3))),t,.03);
 else{const k=eio(C((r-3.1)/3.6));cam(lerp(660,600,k),lerp(1160,1130,k),lerp(1.12,1.0,k),t,.05)}
 kitchen(t,{clock:[3,12],dark:1});
 const oz=cv?1:lerp(.55,1,C(r/2.2));sourdough3(JX,JY+20,.84,{t,ooze:oz,face:r<3?'mad':'wide'});
 const fx=cv?330:lerp(-60,330,eo(C(r/.9)));
 sm(fx,1760,.6,Object.assign({t},FLAT,{walk:(!cv&&r<.9)?t*1.4:null,eyes:'wide',brow:'up',mouth:'open',look:[.8,-.4],talk:(!cv&&r<2.8)?t:null,armR:150,bendR:5,armL:30,bendL:30,sweat:1}));
 if(!cv&&r>3.0){const yx=lerp(1180,520,eo(C((r-3.0)/.9)));
  sm(yx,1770,.62,Object.assign({t},YOU,{flip:1,walk:r<3.9?t*1.2:null,eyes:r>4.2?'wide':'tired',lid:r>4.2?0:.5,brow:r>4.2?'worried':null,mouth:r>4.2?'o':'wavy',look:[.6,-.5],sweat:r>4.4?1:0,armL:20,bendL:40,armR:30,bendR:40}))}
 if(night>0)grade('20,30,60',.12*night);
 kitchenCam3(t,{a:night,clean:cv,time:'03:12'});
 if(cv)return;
 if(r>3.4&&r<6.0)label3('Bob 🍞 · 5 Sundays unfed',C((r-3.4)/.25)*(1-C((r-5.8)/.2)));
 if(r>6.0)stampBig('5 SUNDAYS','#ff5a5a',-6,C((r-6.0)/.25),560)}
sh(0,(t,r)=>shotA(t,r));
// B: daytime, Memo hops onto the counter next to the (sleepy) jar: what is it + 'Every week?' -> YES
sh(T('q1')-.12,(t,r)=>{const k=eio(C(r/4.5));cam(lerp(560,620,k),lerp(1180,1120,k),lerp(1.15,1.05,k),t,.04);
 kitchen(t,{warm:1,clock:[9,58],open:.85});
 sourdough3(JX,JY,.72,{t,ooze:.35,face:'sleep'});
 const mp=C((r-.3)/.6);if(mp>0){memo(400,1180,.4,{t,hop:mp,glow:1,wave:r>1.1});if(mp<1)sparkles(400,1080,mp,10,160)}
 sm(250,1780,.6,Object.assign({t},YOU,{eyes:'open',mouth:'smile',look:[.6,-.2],armL:30,bendL:30,armR:60,bendR:70,holdR:phoneHand(0)}));
 if(r<3.3)label3('Memopai 💬 in WhatsApp',C((r-.4)/.25));
 else if(r<4.6)qBubble3('Every week? 🔁',C((r-3.3)/.25));
 if(r>4.6)exWord('YES ✓',540,820,170,r-4.6,{col:'#7dffc4',side:'#0b4a36',rot:-5});});
// C: step 1 — the one message, recurring
sh(T('s1')-.12,(t,r)=>{NOFX=1;cam(540,960,1.0,t,0);kitchen(t,{warm:1,clock:[9,59]});grade('60,40,30',.35);
 const g=eo(C(r/.4));phoneUI(540,1060,lerp(.8,1.0,g),r,{list:[{a:-1,date:'SUNDAY'},{a:.35,me:1,text:'Every Sunday at 10, remind me: feed Bob 🍞',time:'09:59'},{a:1.5,me:0,text:'✅ Got it! Every Sunday · 10:00 🔁',time:'09:59'}],typing:r>.9&&r<1.5});
 if(r>.05&&r<.6)tapRipple3(820,1560,C((r-.05)/.5));
 steps3(1,C((r-.2)/.3),{labels:L3});});
// D: Sunday 10:00 — the ping lands; YOU spoons flour in; Bob purrs. Week chips flip by (recurring)
sh(T('s2')-.1,(t,r)=>{const k=eio(C(r/2.8));cam(lerp(520,640,k),lerp(1150,1120,k),lerp(1.05,1.18,k),t,.05);
 kitchen(t,{warm:1,clock:[10,0]});
 const fed=r>1.3;sourdough3(JX,JY,.72,{t,ooze:fed?.1:.3,face:fed?'happy':'sleep',flour:r>1.2&&r<2.4});
 const yx=lerp(380,520,eo(C((r-.9)/.5)));
 sm(yx,1770,.62,Object.assign({t},YOU,{walk:r>.9&&r<1.4?t*1.2:null,eyes:fed?'happy':'open',mouth:fed?'grin':'smile',look:[.7,-.4],armR:r>1.3?120:90,bendR:r>1.3?-40:20,holdR:r>1.3?spoon:phoneHand(r<1.3),armL:30,bendL:40}));
 if(r<1.3)notif(338,C((r-.1)/.3)*(1-C((r-1.15)/.15)),'Memopai','⏰ Sun 10:00 · Feed Bob 🍞');
 else steps3(r<2.0?2:3,1,{labels:L3});
 if(r>1.6&&r<2.4)sparkles(JX,JY-200,C((r-1.6)/.8),10,160,'#25d366');});
// E: payoff — frame-1 framing, daylight: Bob calm in his jar... and one little tendril waves ('Mostly')
sh(T('p1')-.35,(t,r)=>{const k=eio(C(r/2.2));cam(lerp(560,640,k),lerp(1080,1180,k),lerp(1.0,1.05,k),t,.04);
 kitchen(t,{warm:1,clock:[10,5]});
 const wav=r>1.5?C((r-1.5)/.4):0;sourdough3(JX,JY,.72,{t,ooze:.12+wav*.48,face:wav>0?'happy':'sleep'});
 sm(330,1760,.6,Object.assign({t},FLAT,{eyes:'happy',mouth:'grin',look:[.6,-.3],armR:160,bendR:10,armL:30,bendL:30,holdR:(x,y)=>{ell(x+10,y-30,60,36,'#d9a05b',6);line([[x-20,y-45],[x+10,y-40]],5,'#b37a3a');line([[x+5,y-50],[x+35,y-45]],5,'#b37a3a')}}));
 sm(520,1770,.62,Object.assign({t},YOU,{flip:1,eyes:'happy',mouth:'grin',look:[.5,-.4],armL:140,bendL:-20,armR:30,bendR:30}));
 if(r>.6)label3('You, sorted 😌',C((r-.6)/.25));});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER: clean frame-1 (CCTV look, no text)
sh(1000,(t,r)=>shotA(2,0,1));
// STILLS (label-free) for the grid post; push content down ~250 px for 4:5 crops
const SD=250;
sh(2000,(t,r)=>{cam(640,1180-SD,1.05,3,0);kitchen(3,{clock:[3,12],dark:1});sourdough3(JX,JY,.72,{t:3,ooze:1,face:'mad'});sm(330,1760,.6,Object.assign({t:3},FLAT,{eyes:'wide',brow:'up',mouth:'open',look:[.8,-.4],armR:150,bendR:5,armL:30,bendL:30,sweat:1}));grade('20,30,60',.12);kitchenCam3(3,{clean:1});});
sh(2001,(t,r)=>{cam(620,1120-SD,1.05,3,0);kitchen(3,{warm:1,clock:[9,59]});sourdough3(JX,JY,.72,{t:3,ooze:.35,face:'sleep'});memo(400,1180,.4,{t:3,glow:1,wave:1});sm(250,1780,.6,Object.assign({t:3},YOU,{eyes:'open',mouth:'smile',look:[.6,-.2],armR:95,bendR:20,holdR:phoneHand(1),armL:30,bendL:30}));});
sh(2002,(t,r)=>{cam(640,1120-SD,1.12,3,0);kitchen(3,{warm:1,clock:[10,0]});sourdough3(JX,JY,.72,{t:3,ooze:.1,face:'happy',flour:1});sm(520,1770,.62,Object.assign({t:3},YOU,{eyes:'happy',mouth:'grin',look:[.7,-.4],armR:120,bendR:-40,holdR:spoon,armL:30,bendL:40}));});
sh(2003,(t,r)=>{cam(640,1180-SD,1.05,3,0);kitchen(3,{warm:1,clock:[10,5]});sourdough3(JX,JY,.72,{t:3,ooze:.6,face:'happy'});sm(330,1760,.6,Object.assign({t:3},FLAT,{eyes:'happy',mouth:'grin',look:[.6,-.3],armR:30,bendR:30,armL:30,bendL:30}));sm(520,1770,.62,Object.assign({t:3},YOU,{flip:1,eyes:'happy',mouth:'grin',look:[.5,-.4],armL:140,bendL:-20,armR:30,bendR:30}));});
