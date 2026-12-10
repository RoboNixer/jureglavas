// 2026-12-10 16:00 POLICEMAN — "His smoke alarm chirped for three years. The day it stopped, the police showed up." (Officer Gary toon, good-deed satire)
// craft ladder (toonlib CHIRP kit): smokeAlarm() ceiling alarm with red chirp flash/rings + green OK LED, chirpFX() comic CHIRP! pop, chirpBird() songbird that chirps like the alarm, bat9v() (old = rusty), landing() upstairs landing set (perspective ceiling, bedroom door, banister, window street, pendant lamp, dust motes)
const HIM={hair:'messy',hairc:'#1d1d1d',skin:'#d9a27a',hand:'#d9a27a',mustache:1,shirt:'#3a7bd5',pants:'#55606e',shoes:'#2a2a2a'};
function him(x,y,s,o={}){toon(x,y,s,Object.assign({},HIM,o))}
const NB={hair:'cap',hairc:'#2f8f6a',shirt:'#e2a33d',skin:'#8a5a3c',lit:1,curt:'#7a4fa0'};
function phoneH(x,y,s=1){glow(x,y-30,110*s,'130,240,160',.6);rr(x-22*s,y-70*s,44*s,76*s,10*s,'#1b1b1f',3);rr(x-17*s,y-64*s,34*s,62*s,5*s,'#bff3c8',0)}
function torch(t,x,y,dir=1){X.save();X.translate(x,y);X.rotate(-1.4*dir);rr(-14,-50,28,80,8,'#2a2a30',4);X.restore();X.save();X.globalCompositeOperation='screen';X.globalAlpha=.35;path(()=>{X.moveTo(x-20*dir,y);X.lineTo(x-260*dir,y-90);X.lineTo(x-260*dir,y+60);X.closePath()},'#fff6b0',0);X.restore()}
const ch=(r,a,p=1.0)=>{const q=((r-a)%p+p)%p;return r<a?0:C(1-q/.35)};   // chirp pulse every p s after a
const W12=[DSX(1)-90,880];   // his upstairs window (No 12)
// ================= SHOTS =================
// A1 — night street: dolly in on No 12, its upstairs window flashes red with every chirp
sh(0,(t,r)=>{const pi=eo(C(r/2.3));cam(lerp(560,480,pi),lerp(1060,960,pi),lerp(1.15,1.55,pi),t,.2);dawnStreet(t,{night:1});
 const c=ch(r,.25,.9);if(c>0){X.save();X.globalCompositeOperation='screen';X.globalAlpha=.55*c;rr(W12[0]-52,W12[1]-60,104,120,3,'#ff3030',0);X.restore();glow(W12[0],W12[1],160,'255,40,40',.5*c)}
 chirpFX(W12[0]+40,W12[1]-150,((r-.25)%.9)/.9,{rot:-.15});
 X.setTransform(1,0,0,1,0,0);if(r>.4)tag(540,330,'CHIRPING SINCE 2023 🔔','#ff8a7a',C((r-.4)/.25))});
// A2 — next morning (silence): the cruiser slides in, tape goes round No 12, the neighbour at No 14 on the phone, Gary marches up
function shotA2(t,r,cv){const pb=cv?1:eo(C(r/1.8));cam(lerp(640,610,pb),cv?1045:lerp(1080,1120,pb),lerp(1.4,1.15,pb),t,.25);dawnStreet(t,{});
 peekWin(DSX(2)-90,880,1,Object.assign({t,peek:1,phone:1},NB));
 cruiser(cv?900:lerp(1700,900,eo(C(r/.6))),1760,.62,{t,siren:1,speed:!cv&&r<.6?1:0});
 policeTape(240,1300,860,1290,t);
 him(380,1460,.62,{t,eyes:'wide',mouth:'o',armL:150,armR:115,holdR:(x,y)=>bat9v(x,y-20,.6,.2)});
 gary(cv?690:lerp(900,690,eo(C((r-.3)/.8))),1520,.64,{t,eyes:'angry',mouth:'scream',flip:1,armR:-95,walk:!cv&&r<1.1?t:null});
 copWash(t,.2);X.setTransform(1,0,0,1,0,0);if(!cv&&r>.3)tag(540,330,'🤫 SILENCE → 🚨','#ffe14d',C((r-.3)/.25))}
sh(2.3,(t,r)=>shotA2(t,r,0));
// B — night landing: he shuffles out of the bedroom in his robe, the alarm chirps over his head, he shrugs 'tomorrow' and walks back
sh(T('h2'),(t,r)=>{const w=eo(C(r/1.2));cam(lerp(420,520,eo(C(r/2.8))),lerp(1180,1080,eo(C(r/2.8))),lerp(1.25,1.45,eo(C(r/2.8))),t,.2);
 const c=ch(r,.5,1.1);landing(t,{night:1,open:1,chirp:c,lamp:0});const back=r>2.1;
 him(lerp(240,470,w)-(back?C((r-2.1)/.8)*220:0),1560,.66,{t,robe:'#6a4c93',pj:'#bfe0f2',walk:(r<1.2||back)?t:null,flip:back,eyes:c>.5?'wide':(r>1.4&&r<2.1?'sleepy':'sleepy'),mouth:c>.5?'o':'flat',armL:r>1.4&&r<2.1?60:-20,armR:r>1.4&&r<2.1?60:-20,tilt:r>1.4&&r<2.1?6:0});
 X.setTransform(1,0,0,1,0,0);if(r<1.5)tag(540,330,'NIGHT 1,095 🔔','#ff8a7a',C((r-.1)/.25));else tag(540,330,'“TOMORROW.” 🙄','#ffe14d',C((r-1.5)/.25))});
// C — dawn street: crane up a lamp post to a little bird that chirps EXACTLY like the alarm
sh(T('b1'),(t,r)=>{const up=eo(C(r/1.6));cam(lerp(640,770,up),lerp(1300,980,up),lerp(1.1,1.7,up),t,.2);dawnStreet(t,{});
 for(const [k,dx] of [[0,-90],[1,90],[2,95]]){peekWin(DSX(k)+dx,k==2?1120:880,1,{t,peek:.9,hair:['bun','bald','curl'][k],hairc:['#ddd','#ccc','#6a3a1a'][k],shirt:['#c0563f','#4aa3e0','#6abf69'][k],skin:['#f2c49c','#c98a5e','#f2d0b0'][k],lit:0})}
 const c=ch(r,1.6,.9);chirpBird(800,886,.62,{t,chirp:c,look:c>0?1:0});chirpFX(880,740,r>1.6?((r-1.6)%.9)/.9:0,{rot:.1});
 X.setTransform(1,0,0,1,0,0);if(r>1.7)tag(540,330,'EVEN THE BIRDS 🐦','#ffe14d',C((r-1.7)/.25))});
// D — morning: pan from his quiet window to No 14: the neighbour peeks out... and dials
sh(T('s0'),(t,r)=>{const pn=eo(C((r-.4)/1.4));cam(lerp(470,770,pn),lerp(1000,960,pn),1.55,t,.2);dawnStreet(t,{});
 peekWin(DSX(2)-90,880,1,Object.assign({t,peek:C((r-1.2)/.6),phone:C((r-2.0)/.5)},NB));
 X.setTransform(1,0,0,1,0,0);if(r<1.9)tag(540,330,'09:15 · NO CHIRP 🤫','#bfe8ff',C((r-.1)/.25));else tag(540,330,'📞 POLICE!','#ff8a7a',C((r-1.9)/.2))});
// E — landing: Gary storms up the stairs, tapes off the hallway; he is on the step ladder with the new battery, hands up
function shotE(t,r){const st=eo(C((r-.2)/.7));cam(lerp(600,560,eo(C(r/2.4))),lerp(1120,1080,eo(C(r/2.4))),lerp(1.15,1.3,eo(C(r/2.4))),t,.35);
 landing(t,{tape:r>1.0});ladderT(560,1570,.82,{});
 him(560,1395,.6,{t,eyes:'wide',mouth:'o',sweat:1,armL:150,armR:115,holdR:(x,y)=>bat9v(x,y-20,.55,.2)});
 gary(lerp(1050,740,st),1600,.68,{t,eyes:'angry',mouth:'scream',talk:r>.3&&r<2.5?t:null,armR:-95,flip:1,walk:st<1?t:null});
 copWash(t,.2);if(r>.82&&r<.9)SHK=9;X.setTransform(1,0,0,1,0,0);if(r>1.1)tag(540,330,'CRIME SCENE: CEILING 🚨','#ffe14d',C((r-1.1)/.25))}
sh(T('g1'),shotE);
// F — evidence file: the old battery 'came with the house'
sh(T('s1'),(t,r)=>{const op=eo(C((r-.3)/.6));cam(lerp(520,540,r/3),lerp(1080,1040,r/3),lerp(1.2,1.35,eo(C(r/3))),t,.2);landing(t,{tape:1});
 gary(720,1580,.62,{t,eyes:r>1.6?'wide':'squint',mouth:r>1.6?'o':'flat',flip:1,armR:-60});
 caseFile(460,1040,1.0,{open:op,title:'EVIDENCE · OLD BATTERY',lines:['BATTERY: 1','AGE:','CAME WITH','THE HOUSE 🏠'],photo:()=>bat9v(0,0,1.2,-.15,{old:1})});
 copWash(t,.08);X.setTransform(1,0,0,1,0,0);if(r>1.7)tag(540,330,'IT CAME WITH THE HOUSE 🏠','#ffe14d',C((r-1.7)/.25))});
// G — torch interrogation under the alarm
sh(T('g2'),(t,r)=>{cam(lerp(500,530,r/1.8),lerp(1120,1090,r/1.8),lerp(1.35,1.55,eo(C(r/1.8))),t,.35);landing(t,{tape:1});
 him(400,1560,.64,{t,eyes:'wide',mouth:'o',sweat:1,armL:150,armR:150});
 gary(lerp(740,650,eo(C(r/.5))),1580,.64,{t,eyes:'angry',talk:r<1.4?t:null,flip:1,tilt:-8,armR:-95,holdR:(x,y)=>torch(t,x,y)});copWash(t,.1)});
// H — he lifts his phone (push in) -> the chat with Memopai from last night
sh(T('s2'),(t,r)=>{cam(lerp(470,450,r),lerp(1180,1110,eo(C(r/1.4))),lerp(1.35,1.75,eo(C(r/1.4))),t,.2);landing(t,{tape:1});
 him(420,1560,.64,{t,eyes:'happy',mouth:'grin',armR:150,holdR:(x,y)=>{glow(x,y-40,140,'130,240,160',.6);rr(x-30,y-90,60,104,12,'#1b1b1f',4);rr(x-24,y-82,48,86,6,'#e9fbe9',0);avatar(x,y-50,16,3)}});
 gary(620,1580,.62,{t,eyes:'wide',mouth:'o',flip:1,armR:20})});
sh(T('s2')+1.6,(t,r)=>{cam(540,960,1,t,.2);burst('#3f6f7a','#4f7f8a',t*.3);NOFX=1;
 phoneUI(540,930,1.16,r,{sub:'his chat',typing:r>1.3&&r<1.9,list:[{a:.1,date:'WED 9 DEC'},{a:.25,me:1,text:'Remind me tomorrow at 9: buy a battery for the smoke alarm 🔋',time:'23:40'},{a:2.0,me:0,text:'✅ Got it! Thu 10 Dec · 09:00 🔋',time:'23:40'}]})});
// I1 — 9:00 street: the ping, then a tracking shot as he walks home with the battery
sh(T('s3'),(t,r)=>{const w=eo(C((r-.8)/1.0));const mx=lerp(330,640,w);cam(lerp(360,600,w),1230,1.45,t,.3);dawnStreet(t,{});
 him(mx,1450,.6,{t,walk:r>.8&&w<1?t:null,eyes:r<.3?'sleepy':'happy',mouth:r<.6?'o':'smile',armR:r<.8?140:60,holdR:r<.8?(x,y)=>phoneH(x,y):(x,y)=>bat9v(x,y-10,.5,.2)});
 X.setTransform(1,0,0,1,0,0);notif(338,C(r/.25),'Memopai','⏰ 9:00 · buy a battery for the smoke alarm 🔋')});
// I2 — landing: up the ladder, click, the LED turns green
sh(T('s3')+1.8,(t,r)=>{cam(560,lerp(1060,1000,r/1.5),lerp(1.3,1.45,r/1.5),t,.2);const ok=r>.7;landing(t,{ok});ladderT(560,1570,.82,{});
 him(560,1395,.6,{t,eyes:ok?'happy':'squint',mouth:ok?'grin':'flat',armR:160,armL:ok?120:-20,holdR:!ok?(x,y)=>bat9v(x,y-20,.5,.1):null});
 if(r>.6&&r<1.0)chirpFX(SA[0]+140,SA[1]+120,(r-.6)/.4,{txt:'CLICK',col:'#3ddc6a'});
 X.setTransform(1,0,0,1,0,0);if(r>.8)tag(540,330,'HE CHANGED IT HIMSELF ✅','#8ff07a',C((r-.8)/.25))});
// J — case closed... then CHIRP: everybody jumps and stares at the (green) alarm
sh(T('s4'),(t,r)=>{const pb=eo(C(r/2.4));cam(lerp(520,560,pb),lerp(1120,1060,pb),lerp(1.3,1.45,pb),t,.25);landing(t,{ok:1});const jump=r>1.55;const j=jump?Math.sin(C((r-1.55)/.35)*Math.PI)*40:0;
 him(380,1560-j,.62,{t,eyes:jump?'wide':'happy',mouth:jump?'o':'smile',armL:jump?150:-20,armR:jump?150:-20});
 gary(700,1580-j,.62,{t,eyes:jump?'wide':'happy',mouth:jump?'scream':'smile',flip:1,armR:!jump?120:150,holdR:!jump?(x,y)=>policeTape(x-60,y,x+60,y+30,t):null});
 if(jump){chirpFX(720,1000,C((r-1.55)/.9),{rot:.12});if(r<1.65)SHK=8}
 X.setTransform(1,0,0,1,0,0);if(r>.2&&r<1.6)tag(540,330,'CASE CLOSED ✓','#8ff07a',C((r-.2)/.25));if(r>=1.6)tag(540,330,'...CHIRP?! 😳','#ff8a7a',C((r-1.6)/.2))});
// K — the street: Gary interrogates the bird on the lamp post with his torch; it chirps back
sh(T('s5'),(t,r)=>{const pi=eo(C(r/2.4));cam(lerp(700,740,pi),lerp(1180,1060,pi),lerp(1.3,1.5,pi),t,.25);dawnStreet(t,{});
 const c=ch(r,.4,1.2);chirpBird(800,886,.62,{t,chirp:c,flip:1,sweat:1,look:-1});if(c>0)chirpFX(700,760,((r-.4)%1.2)/1.2,{rot:-.1});
 gary(620,1460,.64,{t,eyes:'angry',talk:c<.2?t:null,armR:140,holdR:(x,y)=>{X.save();X.translate(x,y);X.rotate(-.4);rr(-14,-50,28,80,8,'#2a2a30',4);X.restore();X.save();X.globalCompositeOperation='screen';X.globalAlpha=.3;path(()=>{X.moveTo(x+10,y-40);X.lineTo(870,820);X.lineTo(740,960);X.closePath()},'#fff6b0',0);X.restore()}});
 X.setTransform(1,0,0,1,0,0);if(r>.3)tag(540,330,'SUSPECT #2 🐦','#ffe14d',C((r-.3)/.25))});
sh(T('cta'),(t,r)=>endcard(t,r));
// cover (clean copy of A2, no tag)
sh(1000,(t,r)=>shotA2(t,3,1));
