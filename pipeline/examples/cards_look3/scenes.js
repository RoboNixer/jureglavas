// 2026-12-01 12:00 STORY — "'Mum! Last year's Christmas cards... they're still in the drawer!'" (You wrote all 12. You never posted them.)
// craft ladder (look3.js): cardStack3() string-tied stamped card stack with a '2025' tag + dust puff, sideboard3() sideboard with a sliding drawer, cardShelf3() a relative's card shelf with ONE gap
const YOU={hair:'pixie',hairc:'#1a1a1a',col:'#8d5a3b',lashes:1,jumper:'#e0a43a'};          // mum: black pixie cut, dark brown skin, mustard jumper
const KID={hair:'mop',hairc:'#c8541e',col:'#f3cfb3',jumper:'#2f6fb8',specs:1};             // your son: ginger mop, glasses, blue jumper
const AUNT={hair:'bun',hairc:'#c9c3d6',col:'#e8b48a',lashes:1,specs:1,jumper:'#b0457a'};   // Auntie Vesna: grey bun, specs, plum cardigan
const LBL=['You text Memopai 💬','It pings Saturday ⏰','Cards posted ✅'];
function grade(c,a){X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='multiply';X.fillStyle=`rgba(${c},${a})`;X.fillRect(0,0,1080,1920);X.restore()}
function phoneH(hx,hy,rot=-.15,on=0){X.save();X.translate(hx,hy-30);X.rotate(rot);if(on)glow(0,0,130,'130,240,160',.45);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,on?'#25d366':'#3a4a66',0);X.restore()}
function pingRing(x,y,t,p){if(p<=0)return;for(let k=0;k<2;k++){const q=(t*1.6+k/2)%1;X.globalAlpha=(1-q)*.7*p;X.strokeStyle='#25d366';X.lineWidth=6;X.beginPath();X.arc(x,y,16+q*40,0,7);X.stroke()}X.globalAlpha=1}
function bauble(x,y,s=1){line([[x,y-30*s],[x,y-10*s]],3,'#c9a24a');circ(x,y+14*s,26*s,'#c0392b',4);circ(x-8*s,y+6*s,7*s,'rgba(255,255,255,.6)',0)}
// your living room: deep green walls, night window, lit tree, sofa, garland, lamp; day:1 = sunny Saturday
function lounge(t,o={}){const d=o.day;
 proom(t,{win:300,night:!d,lamp:null,frame:[620,560],wall:d?'#cfe3d4':'#2f5a48',wall2:d?'#a9cdb5':'#1f4034',floor:'#a7754c',floor2:'#6f4a2e',curtain:'#c0392b',curtain2:'#8f2a20'});
 strlights(t,300,4,70);
 // bookshelf on the far left
 rr(-260,700,220,560,8,'#6b4428',5);for(let k=0;k<4;k++){rr(-250,760+k*130,200,10,3,'#4e3220',0);for(let b=0;b<6;b++)rr(-240+b*30,690+k*130,24,70-(b%3)*10,3,['#e8584a','#ffd23f','#4dabf7','#2f8a4a'][(b+k)%4],0)}
 xtree(1000,1400,1.15,t);for(let k=0;k<3;k++)gift(930+k*70,1420,.35+k*.05,{col:['#e8584a','#4dabf7','#ffd23f'][k]});
 psofa(140,1520,.9,'#c98a3a','#a86e28');
 glow(1000,1000,380,'255,214,150',d?.15:.45);
 if(!d){X.save();X.globalAlpha=.25;for(let k=0;k<6;k++)circ(200+k*170,330+Math.sin(t*2+k)*8,60,'#ffd890',0);X.restore()}}
// A: tight on your son holding up the dusty stack from the open drawer; pull out to you frozen with a bauble
function shotA(t,r,cv){const pull=cv?.85:eo(C((r-.6)/1.8));
 cam(cv?540:lerp(620,530,pull),cv?1090:lerp(1330,1230,pull),cv?1.1:lerp(1.6,1.13,pull),t,.05);
 lounge(t);
 sideboard3(760,1700,.72,{open:cv?1:eo(C(r/.5)),t,top:()=>{xtree(-160,-430,.35,t);rr(80,-520,110,100,6,'#c99a52',4);rr(92,-508,86,76,3,'#fde3ea',0)}});
 const lift=cv?1:eo(C((r-.15)/.5));
 sm(610,1830,.8,Object.assign({t,eyes:'wide',brow:'up',mouth:cv||r<2.9?'open':'o',talk:!cv&&r<2.9?t:null,look:[-.5,-.1],armL:lerp(20,75,lift),bendL:-70,armR:lerp(20,75,lift),bendR:70},KID));
 cardStack3(620,lerp(1720,1500,lift),.8,{n:6,tag:'2025',t,dust:cv?0:C(r/1.2)});
 const fr=C((r-.9)/.3);
 sm(330,1800,1.0,Object.assign({t,eyes:fr>.5||cv?'wide':'open',brow:'worried',mouth:fr>.5||cv?'o':'smile',look:[.8,-.1],sweat:r>2.4||cv?1:0,armL:20,bendL:-30,armR:60,bendR:-110,lean:-4,
  holdR:(x,y)=>bauble(x,y-20,1)},YOU));
 grade('200,230,210',.08);
 if(cv)return;
 if(r>1.2&&r<3.3)label3('You, 1 December 😳',C((r-1.2)/.2));
 else if(r>=3.3)label3('Written: 12 · Posted: 0',C((r-3.3)/.2))}
sh(0,(t,r)=>shotA(t,r));
// B: Auntie Vesna's lilac living room: tracking pan along her card shelf to the ONE gap; she walks in, taps it, frowns
const B0=T('b1')-.25;
sh(B0,(t,r)=>{const z=eo(C(r/1.9));cam(lerp(320,560,z),lerp(1020,1100,z),lerp(1.25,1.08,z),t,.05);
 const gx=cardShelf3(t,{gap:1});
 cat3(240,1640,.55,{t,flip:0});
 const w=C(r/1.3),tap=r>1.3;
 sm(lerp(900,700,w),1760,.86,Object.assign({t,walk:w<1?t:null,flip:1,eyes:'open',lid:tap?.4:.15,brow:tap?'angry':'flat',mouth:tap?'frown':'flat',look:[-.7,-.3],armL:tap?150+Math.sin(t*10)*8:20,bendL:tap?-40:-20,armR:20,bendR:-20},AUNT));
 grade('210,190,240',.08);
 if(r>.3)label3('Auntie Vesna 🤨',C((r-.3)/.2))});
// C: your living room: you TYPE the reminder, the ✉️ thought flies into the phone, Memo hops onto the sideboard
const C0=T('rw')-.3;
sh(C0,(t,r)=>{const tr=eo(C(r/3.2));cam(lerp(560,500,tr),lerp(1150,1130,tr),lerp(1.02,1.16,tr),t,.06);
 lounge(t);
 sideboard3(760,1700,.72,{open:0,t,top:()=>{cardStack3(60,-430,.4,{n:6,tag:'2025',t})}});
 sm(430,1820,1.0,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[.2,-.3],armL:30,bendL:-20,armR:140,bendR:-130,
  holdR:(x,y)=>phoneH(x,y,.2,1)},YOU));
 const hy=1820-767,ta=C((r-.3)/.3)*(1-C((r-1.5)/.2));
 thought3(650,hy-110,130,ta,520,hy-40,(x,yy)=>{X.save();X.font="66px 'Noto Color Emoji'";X.textAlign='center';X.fillText('✉️',x,yy-14);X.restore();txt('Sat 10:00',x,yy+58,30,'#151515',0,'900 ')});
 const fl=C((r-1.5)/.6);if(fl>0&&fl<1){X.save();X.font="72px 'Noto Color Emoji'";X.textAlign='center';X.fillText('✉️',lerp(650,560,eo(fl)),lerp(hy-110,hy+130,eo(fl))-Math.sin(fl*Math.PI)*60);X.restore()}
 const mp=C((r-1.9)/.5);if(mp>0){memo(800,1180,.4,{t,hop:mp,glow:1});if(mp<1)sparkles(800,1080,mp,10,170)}
 grade('200,230,210',.06);
 steps3(1,C((r-.2)/.25),{labels:LBL})});
// E: the WhatsApp chat
const E0=T('s2')-.15;
sh(E0,(t,r)=>{NOFX=1;X.setTransform(1,0,0,1,0,0);const g=X.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#2f8a5a');g.addColorStop(1,'#1c3a5a');X.fillStyle=g;X.fillRect(0,0,1080,1920);glow(540,900,700,'255,240,200',.25);
 for(let k=0;k<18;k++){const x=(k*173)%1080,y=((k*311)+t*80)%1920;X.save();X.globalAlpha=.35;X.font="44px 'Noto Color Emoji'";X.fillText(['✉️','🎄','⭐','📮'][k%4],x,y);X.restore()}
 const q=r+.6;phoneUI(540,930,1.16,q,{typing:q>2.0&&q<2.5,list:[{a:0,me:1,text:'Saturday at 10:00, remind me: post the Christmas cards ✉️',time:'19:42'},{a:2.5,me:0,text:'✅ Got it! Sat 5 Dec · 10:00 ✉️',time:'19:42'}]})});
// F: Saturday 10:00, sunny living room: ping, you grab the card stack off the sideboard and head out, your son waves
const F0=T('s3')-.2;
sh(F0,(t,r)=>{const wk=eo(C(r/3.3));cam(lerp(480,620,wk),lerp(1140,1150,wk),lerp(1.12,1.0,wk),t,.07);
 lounge(t,{day:1});
 const grab=C((r-1.2)/.4),go=C((r-2.1)/1.1);
 sideboard3(760,1700,.72,{open:0,t,top:()=>{if(grab<1)cardStack3(60,-430,.4,{n:6,t,string:1})}});
 sm(300,1790,.62,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.7,-.2],armL:30,bendL:-30,armR:150,bendR:Math.sin(t*9)*25},KID));
 const ping=C((r-.1)/.2);
 sm(lerp(560,900,go),1830,.98,Object.assign({t,walk:go>0&&go<1?t:null,eyes:r>.2?'wide':'open',brow:'up',mouth:r>.8?'grin':'o',look:[.4,-.4],armL:grab>0?40:30,bendL:-60,armR:75,bendR:-95,
  holdR:(x,y)=>{phoneH(x,y,.3,1);pingRing(x,y-30,t,ping*(1-grab))},holdL:(x,y)=>{if(grab>=1)cardStack3(x,y+30,.34,{n:6,t})}},Object.assign({},YOU,{puffer:'#c0392b',jumper:null})));
 grade('255,240,215',.04);
 if(r<1.5)notif(338,C(r/.25)*(1-C((r-1.3)/.2)),'Memopai','⏰ Sat 10:00 · Post the Christmas cards ✉️');
 if(r>1.45)steps3(2,C((r-1.45)/.25),{labels:LBL})});
// G: Auntie Vesna's shelf: your card drops into the gap, she beams
const G0=T('p1')-.3;
sh(G0,(t,r)=>{const z=eo(C(r/2.4));cam(lerp(560,540,z),lerp(1000,1080,z),lerp(1.22,1.06,z),t,.05);
 cardShelf3(t,{filled:C((r-.2)/.8)+C((r-1.0)/.5)});
 cat3(240,1640,.55,{t,flip:0});
 const hap=r>.9;
 sm(720,1760,.86,Object.assign({t,flip:1,eyes:hap?'happy':'open',brow:'up',mouth:hap?'grin':'o',look:[-.7,-.3],armL:hap?140:120,bendL:-40,armR:hap?140:20,bendR:hap?30:-20},AUNT));
 if(hap)sparkles(700,1000,C((r-1.0)/.7),12,220,'#ffd23f');
 grade('255,225,200',.05);
 steps3(3,C(r/.25),{labels:LBL})});
// H: payoff in frame-1 framing: your son opens the same drawer: empty
const H0=T('p2')-.3;
function shotH(t,r,cv){const pull=cv?1:eo(C(r/1.6));cam(lerp(620,530,pull),lerp(1330,1230,pull),lerp(1.5,1.13,pull),t,.05);
 lounge(t);
 sideboard3(700,1700,.72,{open:cv?1:eo(C((r-.2)/.5)),empty:1,t,top:()=>{xtree(-160,-430,.35,t);rr(80,-520,110,100,6,'#c99a52',4);rr(92,-508,86,76,3,'#fde3ea',0)}});
 sm(470,1830,.8,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.6,-.1],armL:-30,bendL:0,armR:100,bendR:-20},KID));
 sm(270,1800,1.0,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[.8,-.1],armL:20,bendL:-30,armR:60,bendR:-110,holdR:(x,y)=>pmug(x,y,1)},YOU));
 grade('200,230,210',.05);
 if(cv)return;
 if(r>1.0)label3('You, sorted 😌',C((r-1.0)/.2))}
sh(H0,(t,r)=>shotH(t,r));
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,2.6,1));
