// 2026-12-02 16:00 POLICEMAN — "He put the bins out on time. The street called the police." (Officer Gary toon, satire)
// craft ladder (toonlib): dawnStreet() terraced street at sunrise / night, DSX(k), peekWin() curtain-twitching neighbour (+phone, ✓ Accepted),
// binBags() pile with flies, policeTape(), fpBrush() + dust, banana(), medal(), copWash(), toon o.robe (dressing gown + pyjama V + belt)
const MAN={hair:'bald',hairc:'#d6d6d6',skin:'#e3a982',hand:'#e3a982',robe:'#6f86c9',shirt:'#6f86c9',belt:'#2d3f73',pj:'#f4c9d4',pants:'#f4c9d4',shoes:'#8a5a3a',mustache:1,glasses:1};
const NB=[{skin:'#f2c49c',hair:'bun',hairc:'#b8b8b8',curlers:1,shirt:'#e86aa6',curt:'#3f8f6a'},{skin:'#8a5a3c',hair:'cap',hairc:'#2d4a8a',shirt:'#f2a03d',curt:'#c0563f'},{skin:'#c68a5e',hair:'curl',hairc:'#2a1a12',shirt:'#3fb07a',curt:'#8a6bb8'},{skin:'#f6d0b0',hair:'bald',hairc:'#ddd',shirt:'#4aa3e0',curt:'#e2a33d'}];
const NBT=[{hair:'bun',shirt:'#e86aa6',pants:'#5a4a7a',eyes:'happy',mouth:'smile'},{hair:'buzz',skin:'#8a5a3c',hand:'#8a5a3c',shirt:'#f2a03d',pants:'#2f3b57',eyes:'happy',mouth:'grin'},{hair:'afro',skin:'#c68a5e',hand:'#c68a5e',shirt:'#3fb07a',pants:'#3a4660',eyes:'happy',mouth:'smile'}];
function grade(c,a){X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='multiply';X.fillStyle=`rgba(${c},${a})`;X.fillRect(0,0,1080,1920);X.restore()}
function man(x,y,s,o={}){toon(x,y,s,Object.assign({},MAN,o))}
function binAt(x,y,s,o={}){wbin(x,y,s,Object.assign({col:'#2f7d4f',dark:'#1f5a38'},o))}
// handle-held bin being wheeled (tilted back)
function wheelBin(x,y,s,t){wbin(x,y,s,{tilt:-12,col:'#2f7d4f',dark:'#1f5a38'})}
// ================= SHOTS =================
// A — 11 years: towering bin bags at No 12, flies; pull back to the man at his door with a mug
sh(0,(t,r)=>{const pb=eo(C((r-.4)/1.8));cam(lerp(620,600,pb),lerp(1250,1220,pb),lerp(1.6,1.32,pb),t,.25);
 dawnStreet(t,{});binBags(700,1460,1.0,{t,n:12});binAt(860,1460,.5,{tilt:58,lid:.6});
 man(450,1340,.6,{t,eyes:'sleepy',mouth:'flat',armR:-60,holdR:(x,y)=>{rr(x-18,y-30,36,40,8,'#f4ede2',4);rr(x+14,y-22,12,20,6,null,4,'#333')}});
 X.setTransform(1,0,0,1,0,0);if(r>.5)tag(540,330,'BIN DAY MISSED: 11 YEARS 🪰','#ffe14d',C((r-.5)/.25))});
// B — Tuesday 07:00: tracking as he wheels the clean bin to the kerb
sh(T('h2'),(t,r)=>{const w=eo(C(r/2.0));const mx=lerp(400,640,w),my=lerp(1330,1450,w);cam(lerp(470,640,w),1230,1.45,t,.3);
 dawnStreet(t,{});for(const k of [0,2,3])binAt(DSX(k)+130,1300,.42,{});
 man(mx,my,.6,{t,walk:w<1?t:null,eyes:'happy',mouth:'smile',armR:-150});wheelBin(mx+95,my+6,.5,t);
 X.setTransform(1,0,0,1,0,0);if(r>.5)tag(540,330,'TUESDAY 07:00 · BIN OUT ✓','#8ff07a',C((r-.5)/.25))});
// C — curtains twitch: the neighbours peek, phones up (pan across the windows)
sh(T('h3'),(t,r)=>{const pn=eo(C(r/1.6));cam(lerp(300,900,pn),960,1.75,t,.2);dawnStreet(t,{});
 const W=[[DSX(0)+90,880,0],[DSX(0)+95,1120,1],[DSX(2)-90,880,2],[DSX(2)+90,880,3]];
 W.forEach(([wx,wy,i],j)=>{const p=C((r-.1-j*.28)/.35);peekWin(wx,wy,1,Object.assign({t,peek:p,phone:C((r-.5-j*.28)/.3)},NB[i]))});
 X.setTransform(1,0,0,1,0,0);if(r>.6)tag(540,330,'📞 911 · 911 · 911','#ff8a7a',C((r-.6)/.25))});
// D — the cruiser slides in, siren; Gary jumps out pointing; hands up
function shotD(t,r,cv){const sl=cv?1:eo(C(r/.7));cam(cv?650:lerp(740,640,eo(C(r/1.4))),1230,cv?1.42:lerp(1.25,1.45,eo(C((r-1)/1.4))),t,.4);dawnStreet(t,{});
 for(const k of [0,2])peekWin(DSX(k)+90,880,1,Object.assign({t,peek:1,phone:1},NB[k==0?0:2]));
 binAt(640,1450,.5,{});if(cv)policeTape(540,1340,760,1350,t);
 cruiser(lerp(1800,1000,sl),1640,.55,{t,siren:1,speed:sl<1?14:0});
 const out=cv?1:eo(C((r-.6)/.4));gary(lerp(880,780,out),1600,.66,{t,eyes:'angry',mouth:'scream',talk:!cv&&r>.6&&r<2.4?t:null,armR:out>.5?-95:null,flip:1});
 man(490,1450,.62,{t,eyes:'wide',mouth:'o',sweat:1,armL:-160,armR:160});
 copWash(t,.22);if(!cv&&r>.75&&r<.85)SHK=8;
 X.setTransform(1,0,0,1,0,0);if(!cv&&r>1.2)tag(540,330,'CRIME SCENE 🚨','#ffe14d',C((r-1.2)/.25))}
sh(T('g1'),(t,r)=>shotD(t,r,0));
// E — close: tape round the bin, fingerprint brush, puff... one banana
sh(T('s1'),(t,r)=>{const ban=C((r-1.7)/.4);cam(lerp(660,640,r/3),lerp(1240,1210,r/3),lerp(1.65,1.85,eo(C(r/3))),t,.3);dawnStreet(t,{});
 binAt(640,1450,.62,{lid:ban>0?.7:0});policeTape(470,1300,820,1310,t);policeTape(470,1380,820,1395,t+.5);
 const bru=Math.sin(t*9)*12;gary(840,1520,.6,{t,eyes:ban>0?'wide':'sleepy',mouth:ban>.6?'o':'flat',flip:1,armR:ban>0?-170:-60,
  holdR:(x,y)=>{if(ban>0)banana(x,y-20,.55,Math.sin(t*4)*.2);else fpBrush(x,y,.5,-.5+bru*.01,t,(r*1.4)%1)}});
 copWash(t,.12);X.setTransform(1,0,0,1,0,0);if(r>1.9)tag(540,330,'EVIDENCE: 1 BANANA 🍌','#ffe14d',C((r-1.9)/.25))});
// F — interrogation at the gate: torch in his face
sh(T('g2'),(t,r)=>{cam(lerp(560,590,r/1.9),lerp(1170,1150,r/1.9),lerp(1.55,1.75,eo(C(r/1.9))),t,.35);dawnStreet(t,{});binAt(860,1450,.5,{});policeTape(760,1330,1000,1340,t);
 man(460,1450,.62,{t,eyes:'wide',mouth:'o',sweat:1,armL:-150,armR:150});
 gary(lerp(760,690,eo(C(r/.5))),1460,.64,{t,eyes:'angry',talk:r<1.8?t:null,flip:1,tilt:-8,armR:-95,holdR:(x,y)=>{X.save();X.translate(x,y);X.rotate(-1.4);rr(-14,-50,28,80,8,'#2a2a30',4);X.restore();X.save();X.globalCompositeOperation='screen';X.globalAlpha=.35;path(()=>{X.moveTo(x-20,y);X.lineTo(x-260,y-90);X.lineTo(x-260,y+60);X.closePath()},'#fff6b0',0);X.restore()}});
 copWash(t,.12)});
// G — he holds up his phone (push in), then the chat
sh(T('s2'),(t,r)=>{cam(lerp(500,520,r),lerp(1220,1140,eo(C(r/1.5))),lerp(1.45,1.75,eo(C(r/1.5))),t,.2);dawnStreet(t,{});
 man(460,1450,.62,{t,eyes:'happy',mouth:'grin',armR:-175,holdR:(x,y)=>{glow(x,y-40,140,'130,240,160',.6);rr(x-30,y-90,60,104,12,'#1b1b1f',4);rr(x-24,y-82,48,86,6,'#e9fbe9',0);avatar(x,y-50,16,3)}});
 gary(680,1460,.62,{t,eyes:'wide',mouth:'o',flip:1,armR:20});copWash(t,.08)});
sh(T('s2')+1.7,(t,r)=>{cam(540,960,1,t,.2);burst('#2d3f73','#344a86',t*.3);NOFX=1;
 phoneUI(540,930,1.16,r,{typing:r>1.0&&r<1.6,list:[{a:.2,me:1,text:'Every Monday at 21:00, remind me: bins out 🗑️',time:'20:14'},{a:1.6,me:0,text:'✅ Got it! Every Monday · 21:00 🔁',time:'20:14'}]})});
// H — Monday 21:00: the ping, then he wheels it out under the lamp
sh(T('s3'),(t,r)=>{const w=eo(C((r-1.3)/2.0));const mx=lerp(420,640,w),my=lerp(1330,1450,w);cam(lerp(480,640,w),1220,lerp(1.6,1.42,w),t,.25);
 dawnStreet(t,{night:1});man(mx,my,.6,{t,walk:r>1.3&&w<1?t:null,eyes:r<1.3?'wide':'happy',mouth:'smile',armR:r<1.3?-170:-150,
  holdR:r<1.3?(x,y)=>{glow(x,y-30,110,'130,240,160',.6);rr(x-22,y-70,44,76,10,'#1b1b1f',3);rr(x-17,y-64,34,62,5,'#bff3c8',0)}:null});
 wheelBin(mx+95,my+6,.5,t);
 X.setTransform(1,0,0,1,0,0);if(r<1.6)notif(338,C(r/.25),'Memopai','⏰ 21:00 · Bins out 🗑️');else tag(540,330,'MONDAY · HE DOES IT 🗑️','#8ff07a',C((r-1.6)/.25))});
// I — chat: remind the neighbours
sh(T('s4'),(t,r)=>{cam(540,960,1,t,.2);burst('#2d3f73','#344a86',t*.3);NOFX=1;
 phoneUI(540,930,1.16,r,{typing:r>.9&&r<1.3,list:[{a:.1,me:1,text:'Every Monday at 21:00, remind Ana, Ivo and Mrs Kos: bins out 🗑️',time:'20:31'},{a:1.3,me:0,text:'✅ Invites sent to Ana, Ivo and Mrs Kos 👋',time:'20:31'}]})});
// J — night street: ✓ Accepted pops in three windows, then their bins roll out together
sh(T('s4')+2.1,(t,r)=>{const cr=eo(C((r-1.0)/1.6));cam(540,lerp(1000,1110,cr),1.0,t,.2);dawnStreet(t,{night:1});
 [[DSX(0)+90,880,0],[DSX(2)-90,880,2],[DSX(0)+95,1120,3]].forEach(([wx,wy,i],j)=>peekWin(wx,wy,1,Object.assign({t,peek:1,lit:1,accept:C((r-.15-j*.25)/.25)},NB[i])));
 const ks=[[170,250],[330,400],[700,790]];ks.forEach((k,j)=>{const w=eo(C((r-1.2-j*.15)/1.3));const bx=lerp(k[0],k[1],w),by=lerp(1330,1450,w);toon(bx,by,.5,Object.assign({t,walk:w>0&&w<1?t+j:null,armR:-150},NBT[j]));wheelBin(bx+80,by+6,.42,t)});
 binAt(DSX(1)+130,1450,.5,{});man(DSX(1)-60,1450,.55,{t,eyes:'happy',mouth:'grin',armL:-150,armR:150})});
// K — Tuesday dawn: crane down a street of bins, all out on time
sh(T('s5'),(t,r)=>{const cr=eo(C(r/1.7));cam(lerp(540,600,cr),lerp(700,1150,cr),lerp(1.0,1.05,cr),t,.15);dawnStreet(t,{});
 for(let k=-1;k<=4;k++)binAt(DSX(k)+130,1450,.48,{});for(let k=0;k<3;k++)toon(DSX([0,2,3][k])-40,1440,.48,Object.assign({t,armR:-150+Math.sin(t*8+k)*30,eyes:'happy'},NBT[k]));
 man(DSX(1)-40,1450,.52,{t,eyes:'happy',mouth:'grin',armR:-150+Math.sin(t*8)*30});
 X.setTransform(1,0,0,1,0,0);if(r>.6)tag(540,330,'BINS OUT: 6 / 6 ✓','#8ff07a',C((r-.6)/.25))});
// L — and Gary got a medal
sh(T('s5')+1.75,(t,r)=>{const pin=eo(C((r-.2)/.35));cam(lerp(560,540,r/2),lerp(1260,1240,r/2),lerp(1.35,1.48,eo(C(r/2))),t,.25);dawnStreet(t,{});
 for(let k=0;k<3;k++)binAt(DSX(k)+130,1450,.48,{});
 for(let k=0;k<3;k++)toon([330,440,700][k],1400,.42,Object.assign({t,armL:-60+Math.sin(t*14+k)*40,armR:60-Math.sin(t*14+k)*40,eyes:'happy'},NBT[k]));
 man(790,1420,.46,{t,eyes:'sleepy',mouth:'flat',armR:-130,holdR:(x,y)=>{rr(x-14,y-40,28,48,6,'#1b1b1f',3)}});
 gary(540,1530,.72,{t,eyes:'happy',mouth:'grin',belly:1,armL:-30,armR:-30});medal(540+16,1530-290*.72-10+lerp(-200,0,pin),.75,{t});
 sparkles(560,1250,C((r-.5)/.8),12,240);
 X.setTransform(1,0,0,1,0,0);if(r>.6)tag(540,330,'🏅 HERO OF BIN DAY: GARY','#ffe14d',C((r-.6)/.25))});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotD(t,2.5,1));
