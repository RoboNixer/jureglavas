// 2026-11-30 13:00 WHAT IS MEMOPAI — "Can Memopai remind other people?" (MASCOT HOST + flip chart, opened by the hit recipe in a NEW office set)
// craft ladder (look3.js): officeOpen3(), officeDesk3(), bdayCard3(), flipChart3(), acceptPhone3(), pointer3()
const YOU={hair:'curl',hairc:'#20140e',col:'#a8693f',jumper:'#ffb627'};
const MARKO={hair:'spike',hairc:'#c9a26a',col:'#f1c9a5',beard:1,beardc:'rgba(150,110,60,.9)',jumper:'#3a6fd8'};
const SARA={hair:'braids',hairc:'#1a1210',col:'#6b4128',lashes:1,jumper:'#e94e8a'};
const ANA={hair:'bun',hairc:'#7a3b1f',col:'#f3d2b5',lashes:1,jumper:'#2ea47a'};
const LEO={hair:'afro',hairc:'#1d1512',col:'#8d5a3b',jumper:'#7a5cc4'};
function grade(c,a){X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='multiply';X.fillStyle=`rgba(${c},${a})`;X.fillRect(0,0,1080,1920);X.restore()}
function phoneHand(x,y,s,lit){X.save();X.translate(x,y-40);X.scale(s,s);rr(-36,-64,72,128,14,'#1b1b1f',5);rr(-28,-54,56,108,8,lit?'#25d366':'#2a3550',0);if(lit)txt('🎂',0,8,34,'#fff',0,'400 ');X.restore()}
function pingRing(x,y,t,p){if(p<=0)return;for(let k=0;k<2;k++){const q=(t*1.6+k/2)%1;X.globalAlpha=(1-q)*.7*p;X.strokeStyle='#25d366';X.lineWidth=6;X.beginPath();X.arc(x,y,20+q*70,0,7);X.stroke()}X.globalAlpha=1}
// A: frame 1 tight on the card (one signature: yours, twice), pull out: Marko leans in shouting, Sara walks past at the back
function shotA(t,r,cv){const pull=cv?1:eo(C((r-.25)/1.8));
 if(cv)cam(560,1080,1.0,t,0);else cam(lerp(640,560,pull),lerp(1260,1080,pull),lerp(2.1,1.0,pull)+eo(C((r-3.6)/1.4))*.18,t,.06);
 officeOpen3(t,{clock:[9,47],walker:1});
 const yell=!cv&&r<2.0,mk=cv?1:eo(C(r/.6));
 sm(lerp(1060,800,mk),1830,.9,Object.assign({t,walk:(!cv&&r<.6)?t:null,flip:1,eyes:'wide',brow:'up',mouth:yell?'open':'o',talk:yell?t:null,look:[-.7,.3],armL:110,bendL:-30,armR:40,bendR:-30,lean:-8},MARKO));
 sm(400,1900,1.08,Object.assign({t,eyes:'open',lid:.15,brow:'worried',mouth:'wavy',sweat:r>2?1:0,look:[.5,.5],tilt:-4,armR:60,bendR:-40},YOU));
 officeDesk3(470,1480,.92,{t,mx:-200,papers:1,plant:0});
 bdayCard3(640,1330,.62,{open:1,sigs:2,rot:-.05,t});
 if(cv)return;
 if(r>2.2)label3('Signatures: 1 🙃',C((r-2.2)/.2))}
sh(0,(t,r)=>shotA(t,r));
// B: the host. Memo hops onto the desk with a mini flip chart and a pointer: 'Can it remind OTHER people?' -> 'YES ✓'
const B0=T('q1')-.3;
sh(B0,(t,r)=>{const u=eo(C(r/3.2));cam(lerp(470,560,u),lerp(1230,1180,u),lerp(1.25,1.05,u),t,.05,lerp(.02,-.01,u));
 officeOpen3(t,{clock:[9,48],walker:1});if(r<.5){X.save();X.globalAlpha=1-r/.5;X.setTransform(1,0,0,1,0,0);for(let k=0;k<5;k++){X.strokeStyle='rgba(255,255,255,.7)';X.lineWidth=10;X.beginPath();X.arc(540,960,200+k*150+r*400,r*12+k,r*12+k+4);X.stroke()}X.restore()}
 sm(310,1900,1.0,Object.assign({t,eyes:'wide',brow:'up',mouth:'o',look:[.8,.1],armR:70,bendR:-40},YOU));
 officeDesk3(540,1500,1.0,{t,mon:0,mug:1,plant:1,papers:0});
 const yes=C((r-3.3)/.4);
 flipChart3(700,1490,.62,{t,draw:C((r-1.2)/.9),lines:[{txt:'Can it remind',size:46},{txt:'OTHER',size:76,col:'#e0457b',ul:1,y:96},{txt:'people?',size:52,y:180},{txt:yes>0?'YES ✓':'',size:96,col:'#1a9a5a',y:330}]});
 if(yes>0&&yes<1)sparkles(700,1110,yes,12,200,'#8fff9f');
 const mp=C((r-.1)/.5);if(mp>0){memo(430,1490,.5,{t,hop:mp,glow:1,wave:r>.7&&r<3.2});if(r>.7)pointer3(490,1390,lerp(560,600,(Math.sin(t*3)+1)/2),lerp(1180,1080,yes),1)}
 if(r<1.4)label3('⏪ Monday 9:48',C(r/.2)*(1-C((r-1.2)/.2)));else qBubble3('Can it remind other people? 🤔',C((r-1.4)/.25))});
// C: one WhatsApp message -> ✅; then each colleague taps Accept once
const C0=T('s2')-.2;
sh(C0,(t,r)=>{NOFX=1;X.setTransform(1,0,0,1,0,0);const g=X.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#ffe0ea');g.addColorStop(1,'#d8e7ff');X.fillStyle=g;X.fillRect(0,0,1080,1920);
 glow(200,500,600,'255,140,190',.3);glow(900,1400,600,'120,180,255',.3);
 for(let k=0;k<18;k++){const q=((k*311)+t*50)%1920;X.fillStyle=['#ff5a7a','#ffd23f','#5ad1ff','#8fe07a'][k%4];X.globalAlpha=.35;X.fillRect((k*173)%1080,q,14,24);X.globalAlpha=1}
 const sw=eo(C((r-1.85)/.35));
 if(sw<1){X.save();X.translate(0,-sw*1400);phoneUI(540,1010,1.0,r+.2,{list:[{a:0,me:1,text:'Fri 10:00, remind Ana, Leo & Marko: sign Sara\'s card 🎂',time:'Mon 09:49'},{a:.7,me:0,text:'✅ Got it! I\'ll remind all 3 on Fri at 10:00 🎂',time:'Mon 09:49'}]});X.restore()}
 if(sw>0){X.save();X.translate(0,(1-sw)*1400);const nm=['Ana','Leo','Marko'];for(let k=0;k<3;k++){acceptPhone3(290+k*250,1060+(k==1?-40:0),1.05,{p:C((r-2.15-k*.28)/.5),name:nm[k]})}X.restore();
  label3('Each taps Accept once 👆',C((r-2.0)/.2))}});
// D: Friday 10:00 — tracking pan across the office, three phones ping at once; then close on the card filling up
const D0=T('s3')-.2;
sh(D0,(t,r)=>{if(r<1.45){const u=eo(C(r/1.45));cam(lerp(430,650,u),1120,1.1,t,.06);
  officeOpen3(t,{clock:[10,0]});
  const P=[[340,ANA,1],[600,LEO,0],[860,MARKO,1]];
  for(let k=0;k<3;k++){const [x,c,f]=P[k],ping=C((r-.25)/.2);sm(x,1520,.66,Object.assign({t,flip:f,eyes:ping?'wide':'open',brow:'up',mouth:ping?'o':'smile',look:[0,.6],armR:130,bendR:-140,holdR:(hx,hy)=>phoneHand(hx,hy,.9,ping>0)},c));pingRing(x+(f?-40:40),1080,t,ping)}
  label3('Friday 10:00 📅',C(r/.2))}
 else{const q=r-1.45,u=eo(C(q/1.2));cam(lerp(560,540,u),lerp(1180,1240,u),lerp(1.15,1.45,u),t,.04);
  officeOpen3(t,{clock:[10,2]});officeDesk3(540,1520,1.0,{t,mon:0,mug:1,plant:1});
  const sg=2+C(q/1.1)*3.2;bdayCard3(560,1330,.85,{open:1,sigs:sg,t});
  const hx=lerp(560,760,(sg%1)),hy=1250+Math.floor(sg-2)*40;line([[hx+300,hy+260],[hx+40,hy+30]],22,'#151515');circ(hx+40,hy+30,26,'#151515',0);line([[hx+30,hy+20],[hx-10,hy-20]],8,'#1f7ae0');
  if(q>.3)label3('Card: full ✓',C((q-.3)/.2))}});
// E: payoff — Sara opens the full card, bunting + confetti, you lean back with your coffee
const E0=T('p1')-.45;
sh(E0,(t,r)=>{const u=eo(C(r/2.6));cam(lerp(600,540,u),lerp(1150,1080,u),lerp(1.2,1.0,u),t,.05,lerp(-.02,0,u));
 officeOpen3(t,{clock:[10,15],bunting:C(r/1.2)});
 for(const [x,c,f] of [[330,ANA,0],[560,LEO,0],[780,MARKO,1]])sm(x,1500,.62,Object.assign({t,flip:f,eyes:'happy',brow:'up',mouth:'grin',armL:-150+Math.sin(t*8+x)*10,bendL:10,armR:150,bendR:-10},c));
 const op=eo(C((r-.3)/.5));
 sm(650,1860,.95,Object.assign({t,eyes:op>.5?'happy':'wide',brow:'up',mouth:op>.5?'grin':'o',blush:1,look:[0,.5],armL:130,bendL:-120,armR:130,bendR:-120,holdR:(x,y)=>bdayCard3(x-40,y-120,.5,{open:op,sigs:5.2,t})},SARA));
 sm(300,1900,1.0,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',lean:-6,look:[.8,0],armR:130,bendR:-130,holdR:(x,y)=>{rr(x-26,y-60,52,62,10,'#ff6b6b',5)},armL:40,bendL:-40},YOU));
 if(op>.6)confetti(r-.8,60);
 grade('255,210,170',.05);
 if(r>.9)label3('You, sorted 😌',C((r-.9)/.2))});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,2.5,1));
