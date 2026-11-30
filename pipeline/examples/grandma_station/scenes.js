// 2026-11-30 20:00 STORY 2 — "'Mum! Grandma's walking up the road... with her suitcase!'" (You promised to pick her up from the 6 o'clock train.)
// craft ladder (look3.js): station3() night train platform set, train3() commuter train, suitcase3() wheeled suitcase, pigeon3() city pigeon, sm hair 'perm'
const YOU={hair:'manbun',hairc:'#8a3a1e',tiec:'#ffd23f',col:'#e8b48a',lashes:1,pj:'#7fb8d8'};            // mum in pyjamas (frame 1)
const YOUC={hair:'manbun',hairc:'#8a3a1e',tiec:'#ffd23f',col:'#e8b48a',lashes:1,puffer:'#2f9e8f'};     // mum in a teal puffer (Friday, on time)
const KID={hair:'mop',hairc:'#e8c46a',col:'#f6d6bd',jumper:'#2ea47a'};                                 // your son
const GRAN={hair:'perm',col:'#d9a582',lashes:1,specs:1,puffer:'#7a5cc4'};                              // Grandma: silver perm, specs, purple coat
function grade(c,a){X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='multiply';X.fillStyle=`rgba(${c},${a})`;X.fillRect(0,0,1080,1920);X.restore()}
function phoneH(hx,hy,rot=-.15,on=0){X.save();X.translate(hx,hy-30);X.rotate(rot);if(on)glow(0,0,130,'130,240,160',.45);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,on?'#25d366':'#3a4a66',0);X.restore()}
function pingRing(x,y,t,p){if(p<=0)return;for(let k=0;k<2;k++){const q=(t*1.6+k/2)%1;X.globalAlpha=(1-q)*.7*p;X.strokeStyle='#25d366';X.lineWidth=6;X.beginPath();X.arc(x,y,16+q*40,0,7);X.stroke()}X.globalAlpha=1}
// snowy street with YOUR front door on the left (warm open doorway, porch step)
function home(t,o={}){xmasStreet3(t,{hz:1240,lit:[1,1,1,1],walker:0,lampX:700});
 // snow on the lawns + a snowy front pavement where people walk
 X.save();X.globalAlpha=.85;X.fillStyle='#e9eef8';X.fillRect(-3000,1330,8000,3000);X.restore();
 const pv=X.createLinearGradient(0,1560,0,2000);pv.addColorStop(0,'#d6dcea');pv.addColorStop(1,'#b8c0d4');X.fillStyle=pv;X.fillRect(-3000,1560,8000,600);
 for(let k=-10;k<30;k++)line([[k*160,1560],[k*160-60,2000]],3,'rgba(120,130,160,.35)');
 // footprints in the snow (Grandma's trail)
 if(o.prints)for(let k=0;k<9;k++){const fx=1100-k*70;if(fx>o.prints)ell(fx,1790+(k%2)*24,16,8,'rgba(110,120,150,.5)',0)}
 // your house wall + open front door
 X.save();X.translate(190,0);rr(-400,880,560,1000,0,'#c98f7a',6);rr(-60,1140,230,560,8,'#ffdca0',6);glow(60,1400,360,'255,210,140',.55);
 X.save();X.translate(170,1140);X.transform(1,-.12,0,1,0,0);rr(0,0,70,560,4,'#c0392b',5);circ(52,290,8,'#ffd23f',3);X.restore();
 circ(55,1090,38,'#2f8a4a',6);circ(55,1090,14,'#c98f7a',0);for(let k=0;k<6;k++)circ(55+Math.cos(k)*32,1090+Math.sin(k)*32,6,'#e8584a',0);
 rr(-90,1690,300,40,6,'#9a8f88',5);
 // window with a lit tree inside
 rr(-330,1150,200,240,8,'#ffe6a8',6);X.fillStyle='#2f8a4a';X.beginPath();X.moveTo(-230,1180);X.lineTo(-170,1360);X.lineTo(-290,1360);X.fill();for(let k=0;k<5;k++)circ(-250+k*18,1240+k*24,6,['#ff6b6b','#ffd23f','#4dabf7'][k%3],0);X.restore();
 psnow(t,.85,70)}
// A: Friday 19:40. Your son at the open door points: Grandma trudges up the snowy road dragging her suitcase. Pull out: you in pyjamas.
function shotA(t,r,cv){const pull=cv?.75:eo(C((r-.8)/1.7));
 cam(lerp(650,540,pull),lerp(1240,1140,pull),lerp(1.35,1.02,pull),t,.05);
 home(t,{prints:cv?620:lerp(700,610,C(r/3))});
 const gx=cv?660:lerp(740,650,C(r/3));
 suitcase3(gx+175,1800,.6,{tilt:-.32,snow:1,stk:1,handle:1});
 sm(gx,1800,.82,Object.assign({t,walk:cv?.3:t*.55,flip:1,eyes:'open',lid:.35,brow:'angry',mouth:'frown',look:[-.6,0],armL:-40,bendL:0,armR:-70,bendR:-10,lean:6},GRAN));
 X.save();X.globalAlpha=.9;ell(gx-20,1800-800*.82-120,70,20,'#fff',0);X.restore();   // snow pile on her perm
 const yell=!cv&&r<2.6;
 sm(450,1800,.6,Object.assign({t,eyes:'wide',brow:'up',mouth:yell?'open':'o',talk:yell?t:null,look:[.8,0],armL:20,bendL:-30,armR:95,bendR:0},KID));
 const fr=C((r-.7)/.3);
 sm(270,1730,.82,Object.assign({t,eyes:fr>.5||cv?'wide':'open',brow:'worried',mouth:fr>.5||cv?'o':'smile',look:[.8,0],sweat:r>2.3||cv?1:0,armL:30,bendL:-60,armR:60,bendR:-110,
  holdR:(x,y)=>{rr(x-30,y-40,60,50,10,'#fff',4);rr(x-34,y-50,68,14,6,'#e8584a',0)}},YOU));    // mug of cocoa
 grade('190,200,240',.12);
 if(cv)return;
 if(r>1.4)label3('You, Friday 19:40 😳',C((r-1.4)/.2))}
sh(0,(t,r)=>shotA(t,r));
// B: earlier, 18:00 -> 19:00, the platform: Grandma alone on the bench, the train pulls away, the clock spins, the pigeon waddles off.
const B0=T('h1')-.25,BB=T('b1')-B0;
sh(B0,(t,r)=>{const z=eo(C(r/2.4)),z2=eo(C((r-BB)/2.2));
 cam(lerp(820,560,z)+z2*-20,lerp(1150,1200,z),lerp(1.3,1.08,z)+z2*.18,t,.05);
 const sp=C((r-BB+.2)/1.4),mins=Math.round(eo(sp)*60);
 station3(t,{clock:[18+Math.floor(mins/60),mins%60],train:{x:lerp(900,-1800,C(r/2.6)*C(r/2.6)),lit:1,n:3},board:sp>.5?'18:00  ARRIVED':'18:00  ON TIME',boardX:-80});
 bench3(560,1640,.9);
 suitcase3(820,1700,.62,{tilt:0,stk:1,handle:0});
 const sad=r>BB;
 sm(560,1720,.8,Object.assign({t,eyes:'open',lid:sad?.5:.15,brow:sad?'sad':'worried',mouth:sad?'frown':'flat',look:r<BB?[-.6,-.2]:[.1,.3],armL:20,bendL:-60,armR:25,bendR:-60,legL:80,kneeL:80,legR:-80,kneeR:-80,shiver:1},GRAN));
 // breath puffs in the cold
 const bp=(t*.8)%1;X.save();X.globalAlpha=.5*(1-bp);circ(500-bp*40,1050-bp*60,20+bp*30,'#fff',0);X.restore();
 // the pigeon: sits next to her, then gives up and waddles away
 const gone=C((r-BB-1.0)/1.3);
 pigeon3(lerp(360,60,gone),1615,.7,{t,walk:gone>0&&gone<1?t:null,flip:gone>0?1:0,peck:gone>0?0:Math.max(0,Math.sin(t*5))*.6});
 grade('180,190,240',.12);
 if(r<BB-.1)label3('Grandma, 18:00 🚉',C((r-.1)/.2));else label3('Grandma, 19:00 🥶',C((r-BB)/.2))});
// C: rewind whirl -> Monday, your kitchen: Grandma calls, then you voice-note Memopai; the 🚉 thought flies into the phone, Memo hops on the counter
const C0=T('rw')-.3,DV=.7,VN=T('rw')+2.3-C0;
sh(C0,(t,r)=>{const q=r-DV,tr=eo(C(q/4.6));
 if(r<DV){const w=r/DV;cam(560,1150,1.1+w*.6,t,0,-w*6.28);station3(t,{clock:[19,0],board:'18:00  ARRIVED',boardX:-80});
  X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=w;X.fillStyle='#ffd9a0';X.fillRect(0,0,1080,1920);X.restore();
  X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=Math.sin(w*Math.PI);txt('⏪',540,960,200,'#fff',0,'400 ');X.restore();return}
 cam(lerp(620,520,tr),lerp(1120,1160,tr),lerp(1.25,1.04,tr),t,.08);
 proom(t,{win:300,lamp:null,plant:null,wall:'#fde3c8',wall2:'#f6c9a0',floor:'#b98a5a',floor2:'#8a6440',curtain:'#4dabf7',curtain2:'#2f8ad8'});
 // counter, cupboards, kettle steam, calendar
 rr(-200,1180,520,40,8,'#f2e6d2',6);rr(-200,1220,520,300,6,'#7fb8a4',6);for(let k=0;k<3;k++)rr(-170+k*170,1250,140,240,10,'#94c8b4',5);
 X.save();X.globalAlpha=.6;for(let k=0;k<2;k++){X.strokeStyle='#fff';X.lineWidth=5;X.beginPath();X.moveTo(110+k*30,1110);X.bezierCurveTo(100+k*30+Math.sin(t*3)*10,1060,130+k*30,1020,110+k*30,970);X.stroke()}X.restore();rr(70,1110,100,74,16,'#e8584a',5);
 rr(820,820,180,220,8,'#fffef6',5);rr(820,820,180,50,8,'#e8584a',0);txt('NOV',910,856,28,'#fff',0,'900 ');for(let k=0;k<12;k++)rr(838+(k%4)*40,890+Math.floor(k/4)*46,30,34,3,k==9?'#ffd23f':'#eee',0);
 const call=q<VN-DV-.3,talk=!call;
 sm(420,1830,1.0,Object.assign({t,eyes:call?'happy':'happy',brow:'up',mouth:call?(Math.sin(t*6)>0?'smile':'o'):'smile',talk:t,look:call?[.6,-.1]:[.2,-.3],armL:30,bendL:-20,armR:call?155:140,bendR:call?-160:-130,
  holdR:(x,y)=>{phoneH(x,y,call?.6:.2,talk)}},Object.assign({},YOU,{pj:null,jumper:'#f2a03a'})));
 if(call){const bub=C((q-.1)/.25);if(bub>0){X.save();X.globalAlpha=bub;rr(560,880,330,110,30,'#fff',5);txt('📞 "Train gets in',725,925,30,'#151515',0,'800 ');txt('Friday at 6!"',725,965,30,'#151515',0,'800 ');X.restore()}}
 const hy=1830-767,ta=C((q-(VN-DV-.2))/.3)*(1-C((q-(VN-DV+1.3))/.2));
 thought3(640,hy-110,130,ta,520,hy-40,(x,yy)=>{X.save();X.font="66px 'Noto Color Emoji'";X.textAlign='center';X.fillText('🚉',x,yy-14);X.restore();txt('Fri 6 pm',x,yy+58,32,'#151515',0,'900 ')});
 const fl=C((q-(VN-DV+1.3))/.6);if(fl>0&&fl<1){X.save();X.font="72px 'Noto Color Emoji'";X.textAlign='center';X.fillText('🚉',lerp(640,520,eo(fl)),lerp(hy-110,hy+150,eo(fl))-Math.sin(fl*Math.PI)*60);X.restore()}
 const mp=C((q-(VN-DV+1.6))/.5);if(mp>0){memo(170,1160,.42,{t,hop:mp,glow:1});if(mp<1)sparkles(170,1060,mp,10,170)}
 grade('255,230,195',.05);
 if(q<VN-DV-.3)label3('⏪ Monday, 18:20 📞',C((q-.1)/.2));else steps3(1,C((q-(VN-DV-.3))/.25),{labels:['You tell Memopai 🎤','It pings on time ⏰','Grandma, picked up ✅']})});
// E: the WhatsApp chat
const E0=T('s2')-.15;
sh(E0,(t,r)=>{NOFX=1;X.setTransform(1,0,0,1,0,0);const g=X.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#ffb35a');g.addColorStop(1,'#3a3f8a');X.fillStyle=g;X.fillRect(0,0,1080,1920);glow(540,900,700,'255,240,200',.3);
 for(let k=0;k<18;k++){const x=(k*173)%1080,y=((k*311)+t*80)%1920;X.save();X.globalAlpha=.4;X.font="44px 'Noto Color Emoji'";X.fillText(['🚉','❄️','👵','🧳'][k%4],x,y);X.restore()}
 const q=r+.6;phoneUI(540,930,1.16,q,{typing:q>2.0&&q<2.5,list:[{a:0,me:1,text:'🎤 0:04  "Friday at 5:30, remind me: pick up Mum, train at 6 🚉"',time:'18:21'},{a:2.5,me:0,text:'✅ Got it! Fri 17:30 · Pick up Mum 🚉',time:'18:21'}]})});
// F: Friday 17:30, the hallway: the phone pings, you grab the car keys off the hook and your coat, out the door
const F0=T('s3')-.2;
sh(F0,(t,r)=>{const wk=eo(C(r/3.2));cam(lerp(460,600,wk),lerp(1130,1150,wk),lerp(1.15,1.0,wk),t,.08);
 proom(t,{win:820,lamp:null,plant:1,wall:'#d8e8f4',wall2:'#b8d0e4',floor:'#a7754c',floor2:'#7f5434',curtain:'#e8584a',curtain2:'#c0392b'});
 coatRack3(250,1560,.8,['#2f9e8f','#e8584a','#ffd23f']);
 // key hook board + keys
 rr(470,960,170,90,10,'#8a5a3a',5);const grab=C((r-1.3)/.5);if(grab<1){line([[555,1000],[555,1030]],4,'#555');circ(555,1040,12,'#ffd23f',3);rr(545,1048,20,30,4,'#aaa',2)}
 // window: snow at dusk
 const ping=C((r-.1)/.2),go=C((r-2.2)/.8);
 sm(lerp(420,640,go),1830,.98,Object.assign({t,walk:go>0&&go<1?t:null,eyes:r>.2?'wide':'open',brow:'up',mouth:r>.8?'grin':'o',look:[.4,-.4],armL:grab>0?150:30,bendL:-20,armR:75,bendR:-95,
  holdR:(x,y)=>{phoneH(x,y,.3,1);pingRing(x,y-30,t,ping*(1-go))},holdL:(x,y)=>{if(grab>=1){circ(x,y-10,12,'#ffd23f',3);rr(x-10,y,20,30,4,'#aaa',2)}}},YOUC));
 if(r<1.5)notif(338,C(r/.25)*(1-C((r-1.3)/.2)),'Memopai','⏰ Fri 17:30 · Pick up Mum, train at 6 🚉');
 if(r>1.45)steps3(2,C((r-1.45)/.25),{labels:['You tell Memopai 🎤','It pings on time ⏰','Grandma, picked up ✅']})});
// G: 18:00 platform, the train glides in, Grandma steps off, your son runs up with a WELCOME GRANDMA sign, hug
const G0=T('p1')-.4;
sh(G0,(t,r)=>{const z=eo(C(r/2.6));cam(lerp(560,540,z),lerp(1050,1180,z),lerp(1.2,1.02,z),t,.05);
 const arr=1-Math.pow(1-C(r/1.6),2);
 station3(t,{clock:[17,58],train:{x:lerp(3200,1500,arr),lit:1,n:3},board:'18:00  ARRIVING',boardX:-80});
 const out=C((r-1.2)/.6);
 suitcase3(lerp(900,800,out),1720,.6,{stk:1,handle:0});
 sm(lerp(860,720,out),1720,.78,Object.assign({t,walk:out>0&&out<1?t:null,flip:1,eyes:out>=1?'happy':'open',brow:'up',mouth:out>=1?'grin':'smile',look:[-.7,0],armL:out>=1?130:20,bendL:-30,armR:out>=1?130:20,bendR:30},GRAN));
 sm(440,1720,.82,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.7,0],armL:out>=1?120:40,bendL:-30,armR:out>=1?120:30,bendR:20},YOUC));
 const run=C((r-.3)/.9),hop=Math.abs(Math.sin(t*7))*16*(run<1?1:.3);
 sm(lerp(260,560,run),1780-hop,.56,Object.assign({t,walk:run<1?t:null,eyes:'happy',brow:'up',mouth:'open',look:[.6,-.3],armL:160,bendL:10,armR:160,bendR:-10,
  holdR:(x,y)=>{X.save();X.translate(x-60,y-80);X.rotate(Math.sin(t*5)*.06);rr(-150,-70,300,120,12,'#fffef6',6);txt('WELCOME',0,-28,38,'#e8584a',0,'900 ');txt('GRANDMA ❤️',0,22,38,'#2f6fb8',0,'900 ');X.restore()}},KID));
 if(out>=1)sparkles(620,1000,C((r-1.8)/.7),12,220,'#ffd23f');
 grade('255,230,190',.05);
 steps3(3,C(r/.25),{labels:['You tell Memopai 🎤','It pings on time ⏰','Grandma, picked up ✅']})});
// H: payoff in frame-1 framing: same snowy road, your car pulls up at the door, Grandma waving from the front seat, your son hauls the suitcase
const H0=T('p2')-.3;
function shotH(t,r,cv){const pull=cv?1:eo(C(r/2.0));cam(lerp(620,540,pull),lerp(1240,1150,pull),lerp(1.3,1.02,pull),t,.05);
 home(t,{prints:3000});
 const cx=cv?600:lerp(1500,600,1-Math.pow(1-C(r/1.4),3));
 pcar(cx,1720,.9,{t,col:'#2f9e8f',col2:'#1f7a6e',flip:1});
 X.save();X.beginPath();X.rect(cx-290,1720-460*.9,600,230*.9);X.clip();
 sm(cx+150,1720+200,.62,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[-.7,0],noshadow:1},YOUC));
 sm(cx-110,1720+180,.66,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[-.7,0],armR:165,bendR:Math.sin(t*9)*25,noshadow:1,flip:1},GRAN));
 X.restore();
 const k=C((r-1.4)/.6);
 sm(lerp(250,300,k),1860,.6,Object.assign({t,walk:k>0&&k<1?t:null,eyes:'happy',brow:'up',mouth:'grin',look:[.6,-.2],armL:30,bendL:-40,armR:-60,bendR:0},KID));
 suitcase3(lerp(380,430,k),1860,.5,{tilt:-.3,stk:1,handle:1});
 grade('255,225,190',.06);
 if(cv)return;
 if(r>1.1)label3('You, sorted 😌',C((r-1.1)/.2))}
sh(H0,(t,r)=>shotH(t,r));
sh(T('cta'),(t,r)=>endcard(t,r));
// cover + label-free stills
sh(1000,(t,r)=>shotA(t,2.6,1));
sh(2000,(t,r)=>shotH(t,2.4,1));
