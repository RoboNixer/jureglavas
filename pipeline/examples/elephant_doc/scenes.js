// 2026-12-01 10:00 FUN FACT — "'Mum! I'm the sheep in the school play... and it's TODAY!'" (Elephant grandmas remember for the whole herd.)
// Hit-recipe opener (kid in pyjamas with the school note -> homemade bath-mat sheep) -> look4doc v5 SAVANNA documentary (elephant matriarchs,
// Tarangire 1993 drought, Foley 2008) -> YOU grows elephant ears ('that grandma is you') -> Memopai reminds you AND Dan (Accept) -> proper sheep on stage.
// craft ladder: look4doc docSavanna()/docAcacia()/elephant()/docDrop(); look3 sm o.sheep (1 homemade / 2 fleece), o.elears, stage3(), crowdRow3()
const MUM={hair:'long',hairc:'#b5532a',col:'#f1c9a0',jumper:'#6c4bb6',lashes:1,seed:3.3};
const KID={hair:'afro',hairc:'#1d1d1d',col:'#8a5a3a',pj:'#ff9fbf',seed:5.2};
const DAN={hair:'spike',hairc:'#2a1a14',col:'#7a4a30',beard:1,jumper:'#2f8f5a',seed:6.4};
const MUG=(x,y)=>{rr(x-10,y-40,50,56,10,'#ffd23f',5)};
function note(x,y,s,rot){X.save();X.translate(x,y);X.rotate(rot||0);X.scale(s,s);rr(-120,-150,240,300,8,'#fffdf5',6);X.font="900 34px Inter";X.textAlign='center';X.fillStyle='#c0392b';X.fillText('SCHOOL PLAY',0,-90);X.fillStyle='#222';X.font="800 30px Inter";X.fillText('Part: SHEEP 🐑',0,-30);X.fillText('Costume needed',0,20);X.fillStyle='#c0392b';X.font="900 38px Inter";X.fillText('TUE 1 DEC',0,90);X.restore()}
function kitch(t,o={}){kitchenIn3(t,o);X.save();X.globalAlpha=.25;ell(560,1720,420,30,'#000',0);X.globalAlpha=1;X.restore();
 // wall clock + fridge with drawings
 X.save();X.translate(900,560);X.fillStyle='#fff';X.strokeStyle='#333';X.lineWidth=8;X.beginPath();X.arc(0,0,62,0,7);X.fill();X.stroke();X.lineWidth=7;X.beginPath();X.moveTo(0,0);X.lineTo(Math.cos(-Math.PI/2+ (o.h||7.67)/12*Math.PI*2)*34,Math.sin(-Math.PI/2+(o.h||7.67)/12*Math.PI*2)*34);X.stroke();X.lineWidth=4;X.beginPath();X.moveTo(0,0);X.lineTo(Math.cos(-Math.PI/2+t*.5)*50,Math.sin(-Math.PI/2+t*.5)*50);X.stroke();X.restore();
 rr(110,700,170,820,16,'#e8eef2',6);rr(130,900,60,90,4,'#ffd8a8',0);rr(200,1000,60,70,4,'#c8f0d0',0);X.fillStyle='#999';X.fillRect(250,860,10,120);}
// A: HOOK. tight on the kid holding the note, pull out to YOU frozen with a mug
sh(0,(t,r)=>{const k=eio(C(r/2.4));cam(lerp(620,540,k),lerp(1080,1060,k),lerp(1.5,1.0,k),t,.35);kitch(t);
 sm(380,1760,.95,Object.assign({t,eyes:r>1.2?'wide':'open',brow:'worried',mouth:'o',sweat:r>1.6,look:[.6,.2],armR:60,bendR:-100,holdR:MUG},MUM));
 sm(690,1760,.68,Object.assign({t,talk:r<2.6?t:null,brow:'up',mouth:'open',flip:1,look:[-.6,0],armL:100,bendL:40,armR:100,bendR:40,legL:6+Math.sin(t*14)*8},KID));note(610,1420,.62,-.06);
 label3('Your kid, 07:40 🐑',C((r-1.4)/.3));});
// B: the homemade sheep: bath mat + cotton balls flying on, push-in, stand-alone gag
sh(T('f1')-.08,(t,r)=>{cam(lerp(560,600,eo(r/3.4)),lerp(1080,1120,eo(r/3.4)),lerp(1.05,1.3,eo(r/3.4)),t,.4,lerp(-4,0,eo(r/.5)));kitch(t,{h:7.75});
 const n=Math.round(lerp(4,40,C(r/2.4)));
 sm(640,1760,.74,Object.assign({},KID,{pj:0,t,sheep:1,balls:n,brow:'sad',mouth:'wavy',flip:1,look:[-.4,.1],armL:40,armR:30}));
 sm(330,1760,.95,Object.assign({t,eyes:'wide',brow:'worried',mouth:'grin',sweat:1,look:[.7,.3],armR:70+Math.sin(t*12)*15,bendR:-60,holdR:(x,y)=>{rr(x-14,y-60,36,70,8,'#fff',5);rr(x-6,y-80,20,24,4,'#ff8a1f',0)}},MUM));
 for(let k=0;k<4;k++){const u=((r*1.6+k/4)%1);X.fillStyle='#fff';X.strokeStyle='#ccc';X.lineWidth=3;X.beginPath();X.arc(lerp(420,620,u),lerp(1000,1150,u)-Math.sin(u*Math.PI)*140,16,0,7);X.fill();X.stroke()}
 if(r>.9)docWord('1 BATH MAT + 40 COTTON BALLS',540,560,62,r-.9,{key:1,bg:'#2a1d4a',maxW:740});});
// C: whip to the savanna at dawn: the elephant family walks in (tracking), chip
sh(T('b1')-.08,(t,r)=>{const px=lerp(260,560,eo(r/3));cam(px,lerp(1080,1100,eo(r/3)),lerp(.95,1.05,eio(C(r/3))),t,.3,lerp(7,0,eo(r/.5)));docSavanna(t);
 const ex=lerp(-60,330,eo(C(r/2.8)));elephant(ex+240,1640,1.15,{t,walk:r<2.8,wise:1});elephant(ex+20,1680,.62,{t:t+.4,walk:r<2.8,dusty:1});elephant(ex-260,1650,.9,{t:t+.9,walk:r<2.8});
 docChip('Elephant matriarch · Tarangire, Tanzania',C((r-.2)/.4));
 if(r>1.4)docPill('GRANDMA = THE MEMORY 🧠',540,600,54,r-1.4,{bg:DOC_OR,col:'#fff'});});
// D: the drought: cracked earth, she leads the herd to the waterhole, 35-year counter
sh(T('b2')-.08,(t,r)=>{cam(lerp(420,620,eo(r/5)),lerp(1060,1110,eo(r/5)),lerp(1.0,1.12,eo(r/5)),t,.3);docSavanna(t,{drought:1,hole:[860,1470,520],sunY:820});
 const ex=lerp(160,560,eo(C(r/4.4)));elephant(ex,1620,1.0,{t,walk:r<4.4,wise:1,dusty:1,trunk:r>4.4?.8:0});elephant(ex-260,1590,.5,{t:t+.5,walk:r<4.4,dusty:1});elephant(ex-470,1570,.65,{t:t+1,walk:r<4.4,dusty:1});
 if(r<2.2)docPill('1993 DROUGHT ☀️',540,560,60,r-.1,{bg:'#8a3b12',col:'#fff'});
 else docCounter(540,600,35,r-2.2,{label:'YEARS SINCE THE LAST ONE',dur:1.2});
 if(r>3.4)docDrop(860,1380-Math.sin(C((r-3.4)/.6)*Math.PI)*60,1.1);});
// E: back home: YOU grow elephant ears, to-dos orbit your head, 'YOU = GRANDMA'
sh(T('b3')-.08,(t,r)=>{cam(lerp(380,360,eo(r/3)),lerp(1040,1000,eo(r/3)),lerp(1.2,1.45,eo(r/3)),t,.35);kitch(t,{h:7.8});
 sm(360,1760,.95,Object.assign({t,elears:eo(C((r-1.3)/.5)),eyes:r>1.6?'wide':'open',brow:'worried',mouth:r>1.6?'o':'flat',look:[.3,-.6],armR:60,bendR:-100,holdR:MUG},MUM));
 const icons=['🐑','🎂','🦷','📦','🗑️'];X.save();X.font="64px 'Noto Color Emoji'";X.textAlign='center';X.textBaseline='middle';icons.forEach((ic,i)=>{const a=t*1.4+i*Math.PI*2/5,p=C((r-.2-i*.12)/.3);X.globalAlpha=p;X.fillText(ic,360+Math.cos(a)*230,1010+Math.sin(a)*80-110)});X.restore();
 if(r>1.6)docWord('YOU = GRANDMA 🐘',540,560,84,r-1.6,{key:1,from:'up',bg:'#2a1d4a',maxW:760});});
// G: Memopai beat: LAST WEEK chat -> remind me AND Dan
sh(T('s1')-.1,(t,r)=>{NOFX=1;docBg('#0d3b30','#125c48','#1d8566');cam(540,lerp(990,960,eo(r/3)),lerp(.97,1.0,eo(r/3)),t,.3,lerp(2,0,eo(r/1.2)));
 phoneUI(540,980,1.12,r-.3,{typing:r>3.2&&r<3.8,list:[{a:-1,date:'TUE 24 NOV'},{a:.4,me:1,text:'"Sunday at 6, remind me and Dan: sheep costume for Tuesday 🐑"',time:'19:12'},{a:3.8,me:0,text:'✅ Got it! Sun 18:00 · I\'ll remind you and Dan 🐑',time:'19:12'}]});
 if(r<1.4)docWord('⏪ LAST WEEK',540,420,70,r,{key:1,bg:'#14203a',maxW:700});else steps3(1,C((r-1.4)/.3),{labels:['You text Memopai 💬','Both phones ping ⏰','Sheep done ✅']});});
// H: Dan taps Accept -> Sunday 18:00 both phones ping -> Dan sews the fleece sheep
sh(T('s2')-.1,(t,r)=>{cam(lerp(600,540,eo(r/3.8)),lerp(1060,1040,eo(r/3.8)),lerp(1.12,1.0,eo(r/3.8)),t,.35);kitch(t,{warm:1,h:6});
 if(r<1.5){sm(400,1760,.95,Object.assign({t,eyes:'open',brow:'up',mouth:'smile',look:[.7,.2],armR:70,bendR:-110},DAN));acceptPhone3(700,1060,1.0,{p:C((r-.5)/.5),name:'Dan',what:'Sheep costume 🐑'});}
 else{sm(330,1760,.95,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.6,.2],armL:150,bendL:20},MUM));
  sm(700,1760,.95,Object.assign({t,flip:1,eyes:'open',brow:'up',mouth:'smile',look:[-.3,.5],armL:60+Math.sin(t*10)*14,bendL:-90,armR:50,bendR:-80},DAN));
  sm(560,1500,.5,Object.assign({t,sheep:2,noshadow:1,eyes:'closed',mouth:'smile'},{col:'#fffaf0',limb:'#3a3030',out:'#3a3030'}));
  notif(338,C((r-1.6)/.3)*(1-C((r-3.2)/.25)),'Memopai','⏰ Sun 18:00 · Sheep costume for Tuesday 🐑');
  if(r>3.3)steps3(2,1,{labels:['You text Memopai 💬','Both phones ping ⏰','Sheep done ✅']});}});
// I: payoff: school stage, the kid in the fleece sheep under the spotlight, you + Dan cheering from the front row
sh(T('p1')-.1,(t,r)=>{const k=eo(C(r/3.2));cam(lerp(540,540,k),lerp(900,1080,k),lerp(1.3,1.0,k),t,.35);stage3(t,{lit:1,spot:560});
 sm(560,1450,.66,Object.assign({},KID,{pj:0,t,sheep:2,eyes:'happy',brow:'up',mouth:'grin',armL:150+Math.sin(t*6)*15,bendL:20,armR:150-Math.sin(t*6)*15,bendR:20,legL:6+Math.abs(Math.sin(t*5))*10}));
 crowdRow3(t,{cheer:1,phones:[2,3],y:1900});
 if(r>.6&&r<2.4)steps3(3,C((r-.6)/.3),{labels:['You text Memopai 💬','Both phones ping ⏰','Sheep done ✅']});
 if(r>2.4)label3('You, sorted 😌',C((r-2.4)/.3));});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): kid in the homemade bath-mat sheep, YOU with the glue, big
sh(1000,(t,r)=>{cam(500,1090,1.12,t,0);kitch(2,{h:7.75});
 sm(660,1760,.74,Object.assign({},KID,{pj:0,t:0,sheep:1,balls:40,brow:'sad',mouth:'wavy',flip:1,look:[-.4,.1],armL:40,armR:30}));
 sm(370,1760,.95,Object.assign({t:0,eyes:'wide',brow:'worried',mouth:'grin',sweat:1,look:[.7,.3],armR:80,bendR:-60,holdR:(x,y)=>{rr(x-14,y-60,36,70,8,'#fff',5);rr(x-6,y-80,20,24,4,'#ff8a1f',0)}},MUM));});
