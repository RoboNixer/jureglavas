// 2026-11-29 10:00 FUN FACT — "'Dad! A chimp beat you... and you forgot my swimming bag!'"
// Hit-recipe opener (kid's line + kid in goggles/swim cap + Dad's lost tablet game) -> look4doc v3 LAB documentary (Ayumu, Kyoto) -> viewer test -> Memopai weekly reminder -> payoff.
const DAD={hair:'spike',hairc:'#d8b25a',beard:1,beardc:'#c79a45',tee:'#2f8f83',col:'#f6d7bd',seed:1.5};
const KID={swimcap:'#ff4f7b',goggles:1,tee:'#ffd23f',col:'#a86b45'};
const SCORE=(w,h)=>{X.fillStyle='#10233a';X.fillRect(-w/2,-h/2,w,h);X.textAlign='center';X.textBaseline='middle';X.font="900 44px Inter,'Noto Color Emoji'";X.fillStyle='#7dff9a';X.fillText('🐒 5/5',0,-40);X.fillStyle='#ff6a5a';X.fillText('YOU 1/5',0,30);X.font="800 22px Inter";X.fillStyle='#9fb3c8';X.fillText('MEMORY GAME',0,78)};
const VCELLS=[[1,.62,.55],[2,-.6,-.35],[3,.55,-.62],[4,-.55,.62],[5,-.02,.08]];
function swimBag3(x,y,s=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);X.strokeStyle='#151515';X.lineWidth=8;X.beginPath();X.moveTo(-60,-60);X.quadraticCurveTo(0,-150,60,-60);X.stroke();
 rr(-95,-70,190,110,40,'#2f7de1',7);X.fillStyle='#ffffff';X.fillRect(-95,-22,190,14);X.font="900 40px 'Noto Color Emoji'";X.textAlign='center';X.textBaseline='middle';X.fillText('🏊',0,14);X.restore()}
function lounge(t,o={}){proom(t,{win:600,plant:930,frame:[230,560],lamp:1,wall:o.warm?'#f7e2c6':'#dde6d4',wall2:o.warm?'#efcfa6':'#c6d3bc',curtain:'#3a8f8a',curtain2:'#2c706c',floor:'#b98a5e',floor2:'#93683f'});psofa(520,1560,1.15,'#c96a4a','#a8553a');
 // background life: a bird crossing the window, a ticking wall clock
 const bx=((t*90)%1600)-300;X.save();X.translate(bx,560+Math.sin(t*3)*14);X.strokeStyle='#333';X.lineWidth=5;X.beginPath();X.moveTo(-18,0);X.quadraticCurveTo(-9,-12+Math.sin(t*18)*7,0,0);X.quadraticCurveTo(9,-12+Math.sin(t*18)*7,18,0);X.stroke();X.restore();
 X.fillStyle='#fff';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.arc(860,640,52,0,7);X.fill();X.stroke();X.beginPath();X.moveTo(860,640);X.lineTo(860,604);X.moveTo(860,640);X.lineTo(860+Math.cos(t)*30,640+Math.sin(t)*30);X.stroke();}
function hall(t){proom(t,{wall:'#dfe8ef',wall2:'#c9d6e0'});rr(620,820,300,700,14,'#7a4a2c',8);X.fillStyle='#e8c34a';X.beginPath();X.arc(660,1180,14,0,7);X.fill();rr(680,880,180,200,10,'rgba(200,230,255,.6)',6);
 hallTable3(280,1520,1,{});X.fillStyle='#fff';X.strokeStyle='#151515';X.lineWidth=7;X.beginPath();X.arc(300,700,58,0,7);X.fill();X.stroke();X.beginPath();X.moveTo(300,700);X.lineTo(300,655);X.moveTo(300,700);X.lineTo(300,745);X.stroke();X.font="800 26px Inter";X.fillStyle='#151515';X.textAlign='center';X.fillText('8:00',300,792);
 X.fillStyle='rgba(255,240,200,.25)';X.beginPath();X.moveTo(680,880);X.lineTo(860,880);X.lineTo(1100,1700);X.lineTo(560,1700);X.fill();}
// A: HOOK. Tight on the tablet score, pull out: Dad holding it, the kid in goggles + swim cap pointing (kid's line at 0.05 s)
sh(0,(t,r)=>{const k=eio(C(r/2.4));cam(lerp(470,540,k),lerp(1190,1080,k),lerp(1.8,.98,k),t,.4);lounge(t);
 sm(390,1760,1.0,Object.assign({t,eyes:r>.6?'wide':'open',brow:'worried',mouth:'o',sweat:r>1,look:[.6,0],armR:70,bendR:-95,holdR:(x,y)=>tablet3(x+40,y-30,.95,{fn:SCORE,rot:-.06})},DAD));
 const kx=lerp(980,740,eo(C(r/.9)));sm(kx,1760,.74,Object.assign({t,walk:r<.9?t:null,talk:r<2.9?t:null,brow:'angry',mouth:'open',flip:1,look:[-.6,0],armL:150,bendL:10},KID));
 label3('You, Saturday 😅',C((r-1.7)/.3));});
// B: close on your face, tablet 'GAME OVER', the kid's goggles peek in
sh(T('f1')-.08,(t,r)=>{cam(lerp(440,470,eo(r/2.8)),lerp(1000,1030,eo(r/2.8)),lerp(1.45,1.62,eo(r/2.8)),t,.4,lerp(-3,0,eo(r/.5)));lounge(t);
 sm(390,1760,1.0,Object.assign({t,eyes:'wide',brow:'sad',mouth:'wavy',sweat:1,look:[.4,.3],armR:70,bendR:-95,holdR:(x,y)=>tablet3(x+40,y-30,.95,{fn:SCORE,rot:-.06})},DAD));
 sm(lerp(820,580,eo(C((r-.4)/.6))),1760,.74,Object.assign({t,brow:'angry',mouth:'smirk',flip:1,look:[-.7,0],armL:40,bendL:-60},KID));
 if(r>1.2)docWord('LOST TO A CHIMP 🐒',540,560,84,r-1.2,{key:1});});
// C: whip into the LAB documentary: the chimp knuckle-walks to the touchscreen booth (tracking pan), context chip
sh(T('b1')-.08,(t,r)=>{docBg('#0a1220','#13213a','#0b1424');const k=C(r/1.8);cam(lerp(280,560,eo(r/2.6)),lerp(1080,1120,eo(r/2.6)),lerp(.95,1.05,eio(C(r/2.8))),t,.4,lerp(6,0,eo(r/.5)));docLab(t,{bx:640});
 memTest(720,1000,300,220,{frame:1,state:i=>r>1.9&&r<2.6?'num':'off'});
 chimp(lerp(-200,430,eo(k)),1560,1.15,{t,walk:k<1?t:null,look:k<1?[1,0]:[.8,-.3],reach:0});
 docChip('Ayumu · Kyoto University',C((r-.15)/.4));docWord('REAL CHIMP',540,560,110,r-.6,{key:1,from:'left'});});
// D: the task, close on the screen: numbers flash for 0.21 s, then white squares (and once more)
sh(T('b2')-.08,(t,r)=>{docBg('#0a1220','#13213a','#0b1424');cam(lerp(700,720,eo(r/3.6)),lerp(990,1000,eo(r/3.6)),lerp(2.1,2.35,eo(r/3.6)),t,.25);docLab(t,{bx:640});
 const on=(r>.35&&r<.56)||(r>2.3&&r<2.51);memTest(720,1000,300,220,{frame:1,state:i=>on?'num':(r>.56?'sq':'off')});
 chimp(430,1560,1.15,{t,look:[.8,-.3],wow:on});
 if(r>.9)docPill('⏱ 0.21 SECONDS',540,1330,64,r-.9,{bg:DOC_OR,col:'#fff'});});
// E: he taps them in order (over the shoulder), each square turns green, stamp
sh(T('b3')-.08,(t,r)=>{docBg('#0a1220','#13213a','#0b1424');cam(lerp(560,620,eo(r/2.8)),lerp(1060,1020,eo(r/2.8)),lerp(1.35,1.55,eo(r/2.8)),t,.35);docLab(t,{bx:640});
 const n=Math.floor(C((r-.2)/1.5)*5.99);memTest(720,1000,300,220,{frame:1,state:i=>i<n?'ok':'sq'});
 chimp(470,1560,1.15,{t,look:[.9,-.4],reach:r>.15&&n<5?.75+.25*Math.abs(Math.sin(r*6.3)):(n>=5?0:.3),grin:n>=5});
 if(r>1.9){X.save();X.setTransform(1,0,0,1,0,0);stampBig('CHIMP WINS','#25b35a',-7,C((r-1.9)/.22),1330);X.restore()}});
// F: YOUR TURN. Full-screen test for the viewer: numbers for 0.7 s, squares, 'WHERE WAS THE 3?', reveal
sh(T('q1')-.1,(t,r)=>{NOFX=1;docBg('#0a1220','#122440','#0a1220');X.save();X.setTransform(1,0,0,1,0,0);X.translate(540,1000);X.scale(lerp(.92,1,eo(C(r/.4))),lerp(.92,1,eo(C(r/.4))));
 const rev=r>2.05;memTest(0,0,700,520,{frame:1,cells:VCELLS,sz:96,state:i=>r<.15?'off':(r<.85?'num':(rev&&i===2?'ok':(rev?'num':'sq')))});X.restore();
 docWord('YOUR TURN 👀',540,520,96,r-.05,{from:'up'});if(r>.95&&!rev)docWord('WHERE WAS THE 3?',540,1420,82,r-.95,{key:1});
 if(rev)docPill('YOUR SCORE? 👇',540,1420,60,r-2.05,{bg:'#25b35a',col:'#fff'});});
// G: the Memopai beat: voice note -> transcript -> recurring ✅
sh(T('s1')+.75,(t,r)=>{NOFX=1;docBg('#0d3b30','#125c48','#1d8566');cam(540,lerp(990,960,eo(r/3)),lerp(.97,1.0,eo(r/3)),t,.3,lerp(2,0,eo(r/1.2)));
 phoneUI(540,960,1.16,r,{typing:r>2.0&&r<2.6,list:[{a:-1,date:'SUN 29 NOV'},{a:.15,me:1,voice:1,dur:'0:04',pl:C((r-.15)/1.3),time:'10:02'},{a:1.1,me:1,text:'"Every Saturday at 8, remind me: swimming bag 🏊"',time:'10:02'},{a:2.6,me:0,text:'✅ Got it! Every Saturday · 08:00 🔁',time:'10:02'}]});});
// H: Saturday 08:00 in the hall: notification, you walk in with the bag, the kid bounces
sh(T('s2')-.1,(t,r)=>{const wx=lerp(-60,420,eo(C(r/1.6)));cam(lerp(420,540,eo(r/2.4)),1000,lerp(1.0,.94,eo(r/2.4)),t,.45);hall(t);
 const hop=Math.max(0,Math.sin(C((r-1.7)/.5)*Math.PI))*60;
 sm(740,1760-hop,.74,Object.assign({t,flip:1,eyes:r>1.6?'happy':'open',brow:'up',mouth:r>1.6?'grin':'smile',look:[-.6,0],armL:r>1.6?160:40,bendL:-20,armR:r>1.6?150:30},KID));
 sm(wx,1760,1.0,Object.assign({t,walk:r<1.6?t:null,eyes:'happy',brow:'up',mouth:'smile',look:[.6,0],armR:40,bendR:-20,holdR:(x,y)=>swimBag3(x+10,y+60,.9,{rot:.1})},DAD));
 notif(338,C((r-.05)/.3)*(1-C((r-2.4)/.25)),'Memopai','⏰ 08:00 · 🏊 Swimming bag');});
// I: payoff, frame-1 framing: tablet still says the chimp won, kid with the bag on the shoulder, both grinning
sh(T('p1')-.1,(t,r)=>{cam(lerp(560,540,eo(r/3)),lerp(1060,1000,eo(r/3)),lerp(1.05,.94,eo(r/3)),t,.4);lounge(t,{warm:1});
 sm(390,1760,1.0,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.6,0],armR:70,bendR:-95,holdR:(x,y)=>tablet3(x+40,y-30,.95,{fn:SCORE,rot:-.06})},DAD));
 sm(730,1760,.74,Object.assign({t,flip:1,eyes:'happy',brow:'up',mouth:'grin',look:[-.6,0],armL:20,bendL:-30,holdL:(x,y)=>swimBag3(x,y+50,.75,{rot:-.1})},KID));
 docWord('THE CHIMP STILL WINS. 🐒',540,430,60,r-.15,{from:'left',bg:'#14203a',col:'#ffffff',maxW:760});docWord('YOU REMEMBERED THE BAG. 🏊',540,570,60,r-1.6,{key:1,from:'right',bg:'#14203a',maxW:760});});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): Dad with the lost score, kid in goggles pointing, low in frame
sh(1000,(t,r)=>{cam(540,960,.92,t,0);lounge(2);
 sm(390,1760,1.0,Object.assign({t:0,eyes:'wide',brow:'worried',mouth:'o',sweat:1,look:[.6,0],armR:70,bendR:-95,holdR:(x,y)=>tablet3(x+40,y-30,.95,{fn:SCORE,rot:-.06})},DAD));
 sm(740,1760,.74,Object.assign({t:0,brow:'angry',mouth:'open',flip:1,look:[-.6,0],armL:150,bendL:10},KID));});
