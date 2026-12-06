// 2026-12-06 16:00 POLICEMAN — "He bought the Christmas presents on December 6th. His wife called the police." (Officer Gary toon, good-deed satire)
// craft ladder (toonlib): xmasRoom() festive living room, xmasTree(), giftBox()/giftPile() wrapped mountain, petrolNight() 24/7 kiosk, tyreGauge(), shopBags(), toon o.beard + o.hat:'santa'
const HIM={hair:'buzz',hairc:'#1a1a1a',skin:'#8a5a3c',hand:'#8a5a3c',beard:1,beardc:'#1a1a1a',shirt:'#c0392b',pants:'#2f3b57',shoes:'#3a2a1a'};
const WIFE={hair:'bun',hairc:'#6b3a1e',skin:'#f2c49c',hand:'#f2c49c',shirt:'#2f8f5a',cardigan:1,glasses:1,pants:'#5a4a7a',shoes:'#7a3a5a'};
function him(x,y,s,o={}){toon(x,y,s,Object.assign({},HIM,o))}
function wife(x,y,s,o={}){toon(x,y,s,Object.assign({},WIFE,o))}
function phoneH(x,y,s=1){glow(x,y-30,110*s,'130,240,160',.6);rr(x-22*s,y-70*s,44*s,76*s,10*s,'#1b1b1f',3);rr(x-17*s,y-64*s,34*s,62*s,5*s,'#bff3c8',0)}
function mug(x,y){rr(x-18,y-30,36,40,8,'#f4ede2',4);rr(x+14,y-22,12,20,6,null,4,'#333')}
// room with tree + pile (+tape)
function room(t,o={}){xmasRoom(t,{cal:o.cal==null?6:o.cal,night:o.night});xmasTree(880,1440,.55,{t});if(o.pile!==0)giftPile(560,1520,.58,{t,drop:o.drop,tags:o.tags});
 if(o.tape){policeTape(300,1260,820,1290,t);policeTape(300,1380,820,1410,t+.6)}}
// ================= SHOTS =================
// A — Dec 24, 23:50: petrol station, he walks out of the shop with a tyre gauge + air freshener, tracking pan
sh(0,(t,r)=>{const w=eo(C((r-.2)/3.4));const mx=lerp(380,700,w);cam(lerp(420,640,w),1150,lerp(1.5,1.38,w),t,.25);petrolNight(t);
 him(mx,1480,.62,{t,walk:w<1?t:null,eyes:'happy',mouth:'grin',armR:70,armL:70,holdR:(x,y)=>tyreGauge(x,y-30,1.0,-.4),holdL:(x,y)=>{X.save();X.translate(x,y-20);X.rotate(Math.sin(t*6)*.3);line([[0,-40],[0,0]],3,'#ddd');path(()=>{X.moveTo(0,0);X.lineTo(-26,50);X.lineTo(-12,50);X.lineTo(-30,90);X.lineTo(30,90);X.lineTo(12,50);X.lineTo(26,50);X.closePath()},'#2f8f5a',4);X.restore()}});
 X.setTransform(1,0,0,1,0,0);if(r>.4)tag(540,330,'DEC 24 · 23:50 ⛽','#ffe14d',C((r-.4)/.25))});
// B — Dec 6: crane down from the calendar to the wrapped mountain, presents drop in; he spreads his arms
sh(T('h2'),(t,r)=>{const cr=eo(C(r/2.2));cam(lerp(605,560,cr),lerp(600,1080,cr),lerp(1.8,1.2,cr),t,.2);room(t,{drop:C((r-.4)/2.2),tags:r>2.6});
 him(270,1500,.62,{t,eyes:'happy',mouth:r>2.4?'grin':'smile',armR:r>2.4?135+Math.sin(t*6)*10:20,armL:r>2.4?135:20});
 X.setTransform(1,0,0,1,0,0);if(r>.3)tag(540,330,'DEC 6 · ALL WRAPPED 🎁','#8ff07a',C((r-.3)/.25))});
// C — the wife in the doorway: mug drops, push in, phone to ear
sh(T('h3'),(t,r)=>{const pi=eo(C(r/2.4));cam(lerp(420,360,pi),lerp(1080,1020,pi),lerp(1.2,1.55,pi),t,.25);room(t,{});
 rr(80,880,300,640,6,'#f4ead8',8);rr(100,900,260,620,4,'#6b4a34',0);// doorway
 const drop=C((r-.6)/.5);wife(250,1520,.62,{t,eyes:r>.5?'wide':'happy',mouth:r>.5?'o':'smile',sweat:r>1.6,armL:r>1.3?140:-60,holdL:r>1.3?(x,y)=>phoneH(x,y,.9):null,armR:-60,holdR:drop<=0?(x,y)=>mug(x,y):null});
 if(drop>0)mug(330+drop*40,1250+eo(drop)*250);
 him(760,1500,.55,{t,eyes:'happy',mouth:'grin',flip:1,armR:130+Math.sin(t*6)*10});
 X.setTransform(1,0,0,1,0,0);if(r>1.4)tag(540,330,'📞 911: "HE\'S READY?!"','#ff8a7a',C((r-1.4)/.25))});
// D — Gary storms in, tape round the presents, hands up
function shotD(t,r,cv){const st=cv?1:eo(C(r/.6));cam(cv?560:lerp(700,580,eo(C(r/1.2))),cv?1170:1060,cv?1.4:lerp(1.12,1.3,eo(C((r-.8)/1.6))),t,.35);
 room(t,{tape:cv||r>.8});
 him(cv?330:280,1500,.6,{t,eyes:'wide',mouth:'o',sweat:1,armL:150,armR:150});
 gary(lerp(1250,cv?740:760,st),1560,.66,{t,eyes:'angry',mouth:'scream',talk:!cv&&r>.5&&r<2.6?t:null,armR:-95,flip:1});
 copWash(t,.22);if(!cv&&r>.55&&r<.65)SHK=9;
 X.setTransform(1,0,0,1,0,0);if(!cv&&r>1.0)tag(540,330,'CRIME SCENE 🎄🚨','#ffe14d',C((r-1.0)/.25))}
sh(T('g1'),(t,r)=>shotD(t,r,0));
// E — last year's evidence file: a tyre gauge wrapped in a receipt
sh(T('s1'),(t,r)=>{const op=eo(C((r-.3)/.6));cam(lerp(520,540,r/4),lerp(1040,1010,r/4),lerp(1.2,1.4,eo(C(r/3))),t,.2);room(t,{tape:1});
 gary(740,1540,.62,{t,eyes:r>1.8?'wide':'squint',mouth:r>1.8?'o':'flat',flip:1,armR:-60});
 caseFile(470,1020,1.0,{open:op,title:'EVIDENCE · XMAS 2025',lines:['GIFT FOR WIFE:','1 TYRE GAUGE','WRAPPING:','1 RECEIPT ⛽'],photo:()=>tyreGauge(0,10,.75,.5,{wrapped:1})});
 copWash(t,.1);X.setTransform(1,0,0,1,0,0);if(r>2.0)tag(540,330,'LAST YEAR: 1 TYRE GAUGE','#ffe14d',C((r-2.0)/.25))});
// F — interrogation in front of the tree: torch in his face
sh(T('g2'),(t,r)=>{cam(lerp(520,560,r/1.8),lerp(1100,1080,r/1.8),lerp(1.45,1.65,eo(C(r/1.8))),t,.35);room(t,{tape:1});
 him(420,1500,.62,{t,eyes:'wide',mouth:'o',sweat:1,armL:150,armR:150});
 gary(lerp(760,690,eo(C(r/.5))),1520,.64,{t,eyes:'angry',talk:r<1.4?t:null,flip:1,tilt:-8,armR:-95,holdR:(x,y)=>{X.save();X.translate(x,y);X.rotate(-1.4);rr(-14,-50,28,80,8,'#2a2a30',4);X.restore();X.save();X.globalCompositeOperation='screen';X.globalAlpha=.35;path(()=>{X.moveTo(x-20,y);X.lineTo(x-260,y-90);X.lineTo(x-260,y+60);X.closePath()},'#fff6b0',0);X.restore()}});
 copWash(t,.12)});
// G — he holds up his phone (push in), then the chat: his November voice note + Memopai's reply
sh(T('s2'),(t,r)=>{cam(lerp(500,520,r),lerp(1140,1080,eo(C(r/1.5))),lerp(1.4,1.7,eo(C(r/1.5))),t,.2);room(t,{tape:1});
 him(420,1500,.62,{t,eyes:'happy',mouth:'grin',armR:150,holdR:(x,y)=>{glow(x,y-40,140,'130,240,160',.6);rr(x-30,y-90,60,104,12,'#1b1b1f',4);rr(x-24,y-82,48,86,6,'#e9fbe9',0);avatar(x,y-50,16,3)}});
 gary(640,1520,.62,{t,eyes:'wide',mouth:'o',flip:1,armR:20})});
sh(T('s2')+1.9,(t,r)=>{cam(540,960,1,t,.2);burst('#7a2a2a','#8e3434',t*.3);NOFX=1;
 phoneUI(540,930,1.16,r,{typing:r>2.4&&r<2.9,list:[{a:.1,date:'THU 20 NOV'},{a:.2,me:1,voice:1,pl:C((r-.4)/1.6),dur:'0:05',time:'19:12'},{a:1.0,me:1,text:'🎤 “Remind me December 6th at 10: buy the Christmas presents 🎁”',time:'19:12'},{a:2.9,me:0,text:'✅ Got it! Sun 6 Dec · 10:00 🎁',time:'19:12'}]})});
// H — Sunday 10:00: the ping on the sofa, then tracking down the snowy street with the bags
sh(T('s3'),(t,r)=>{if(r<1.5){cam(lerp(420,440,r),lerp(1120,1100,r),1.5,t,.2);room(t,{pile:0});armchair(380,1520,.55,{});
  him(380,1500,.6,{t,eyes:r<.3?'sleepy':'wide',mouth:'o',armR:140,holdR:(x,y)=>phoneH(x,y)});
  X.setTransform(1,0,0,1,0,0);notif(338,C(r/.25),'Memopai','⏰ 10:00 · Buy the Christmas presents 🎁');return}
 const k=r-1.5,w=eo(C(k/2.2));const mx=lerp(380,700,w);cam(lerp(420,660,w),1230,1.45,t,.3);dawnStreet(t,{});
 for(let q=0;q<22;q++){const sx=((rnd(q)*1300+t*20)%1300)-100,sy=((rnd(q+5)*1700+t*90)%1700);circ(sx,sy,3+rnd(q+2)*3,'#fff',0)}
 him(mx,1450,.6,{t,walk:w<1?t:null,eyes:'happy',mouth:'smile',armR:25,armL:25,holdR:(x,y)=>shopBags(x,y+120,.55,{t}),holdL:(x,y)=>shopBags(x,y+120,.5,{t:t+1,n:1})});
 X.setTransform(1,0,0,1,0,0);if(k>.3)tag(540,330,'SUN 10:00 · HE SHOPS 🛍️','#8ff07a',C((k-.3)/.25))});
// I — charges dropped: she hugs him by the presents, Gary unhooks the tape... and gets his phone out
sh(T('s4'),(t,r)=>{const pb=eo(C(r/2.8));cam(lerp(480,640,pb),lerp(1060,1080,pb),lerp(1.2,1.35,pb),t,.25);room(t,{tape:r<1.2});
 wife(330,1520,.6,{t,eyes:'happy',mouth:'grin',armR:60,armL:-60,hat:'santa'});him(420,1505,.6,{t,eyes:'happy',mouth:'grin',flip:1,armR:60});
 if(r>.3)sparkles(380,1150,C((r-.3)/.8),10,170,'#ff8ccf');
 const ph=r>2.0;gary(820,1550,.64,{t,eyes:ph?'sleepy':'happy',mouth:ph?'flat':'smile',flip:1,armR:ph?140:-60,holdR:ph?(x,y)=>phoneH(x,y):null});
 X.setTransform(1,0,0,1,0,0);if(r>.3)tag(540,330,'CHARGES DROPPED ✓','#8ff07a',C((r-.3)/.25))});
// J — Gary's own voice note (close), the ✅ comes back
sh(T('g3'),(t,r)=>{cam(lerp(700,720,r/4),lerp(1180,1160,r/4),lerp(1.6,1.8,eo(C(r/3))),t,.2);room(t,{});
 gary(720,1560,.66,{t,eyes:r>3.6?'happy':'squint',mouth:r>3.6?'grin':'flat',talk:r<3.8?t:null,flip:1,armR:140,holdR:(x,y)=>{phoneH(x,y-40);for(let k=0;k<3;k++){X.globalAlpha=.5*(1-((t*1.5+k/3)%1));circ(x,y-70,30+((t*1.5+k/3)%1)*70,null,4);X.globalAlpha=1}}});
 X.setTransform(1,0,0,1,0,0);
 if(r<3.6){const p=C(r/.25);X.globalAlpha=p;rr(300,330,480,90,45,'#fff',0);circ(355,375,26,'#e23b3b',0);txt('🎤 Voice note · Memopai',560,390,34,'#222',0);X.globalAlpha=1}
 else tag(540,330,'✅ Got it! Mon 7 Dec · 09:00','#8ff07a',C((r-3.6)/.25))});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotD(t,2.5,1));
