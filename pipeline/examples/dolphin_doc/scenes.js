// 2026-11-30 10:00 FUN FACT — "'Mum! Grandma's holding a MISSING poster of you!'" (A dolphin remembers a friend's name for 20 years.)
// Hit-recipe opener (kid's line + Grandma on a laptop video call holding a MISSING poster of you) -> look4doc v4 UNDERWATER documentary
// (bottlenose signature whistles, Bruck 2013) -> 'You couldn't do three weeks' -> Memopai weekly 'call Mum' -> you call first -> poster down.
// craft ladder: look4doc docOcean()/dolphin()/whistleWave(); look3 missingPoster3()/granCam3()
const MUM={hair:'long',hairc:'#3a2418',col:'#e9b896',jumper:'#2f8f83',lashes:1,seed:2.2};
const KID={hair:'spike',hairc:'#1d1d1d',col:'#9a6440',tee:'#ff7a45',seed:4.1};
function lounge(t,o={}){proom(t,{win:640,plant:940,frame:[230,560],lamp:1,wall:o.warm?'#f5e1c4':'#d7dbe8',wall2:o.warm?'#ecc99d':'#bfc6d9',curtain:'#d39a2b',curtain2:'#a97818',floor:'#8a6446',floor2:'#6b4a32'});
 psofa(540,1590,1.1,'#2e4d7a','#233d63');catNap3(800,1450,.55,{t});
 const bx=((t*80)%1500)-200;X.save();X.translate(bx,540+Math.sin(t*3)*12);X.strokeStyle='#333';X.lineWidth=5;X.beginPath();X.moveTo(-16,0);X.quadraticCurveTo(-8,-11+Math.sin(t*18)*7,0,0);X.quadraticCurveTo(8,-11+Math.sin(t*18)*7,16,0);X.stroke();X.restore();}
function table(){X.save();X.globalAlpha=.25;ell(560,1700,330,30,'#000',0);X.globalAlpha=1;rr(250,1440,620,40,14,'#a8754a',7);X.fillStyle='#7a5132';X.fillRect(290,1480,24,210);X.fillRect(806,1480,24,210);
 rr(760,1386,58,54,10,'#ffffff',6);X.strokeStyle='rgba(255,255,255,.6)';X.lineWidth=4;X.beginPath();X.moveTo(780,1376);X.quadraticCurveTo(770,1350,784,1330);X.stroke();X.restore()}
const LAP=(t,o)=>videoCall3(540,1440,.82,{t,name:'Grandma',time:o.time||'SUN 10:47',fn:tt=>granCam3(tt,o)});
// A: HOOK. Tight inside the laptop (Grandma + MISSING poster), pull out: YOU frozen with a mug, kid runs in pointing
sh(0,(t,r)=>{const k=eio(C(r/2.6));cam(lerp(610,540,k),lerp(1230,1060,k),lerp(2.2,.98,k),t,.35);lounge(t);
 sm(300,1760,.95,Object.assign({t,eyes:r>1?'wide':'open',brow:'worried',mouth:'o',sweat:r>1.6,look:[.5,.3],armR:60,bendR:-100,holdR:(x,y)=>{rr(x-10,y-40,50,56,10,'#ffd23f',5)}},MUM));
 table();LAP(t,{poster:1,talk:1});
 const kx=lerp(1000,800,eo(C(r/.9)));sm(kx,1760,.7,Object.assign({t,walk:r<.9?t:null,talk:r<3.4?t:null,brow:'up',mouth:'open',flip:1,look:[-.6,0],armL:115,bendL:0},KID));
 label3('You, 3 weeks later 😬',C((r-1.9)/.3));});
// B: close on your guilty face over the laptop lid
sh(T('f1')-.08,(t,r)=>{cam(lerp(330,360,eo(r/2.6)),lerp(1000,1030,eo(r/2.6)),lerp(1.45,1.6,eo(r/2.6)),t,.4,lerp(-3,0,eo(r/.5)));lounge(t);
 sm(300,1760,.95,Object.assign({t,eyes:'wide',brow:'sad',mouth:'wavy',sweat:1,look:[.6,.4],armR:60,bendR:-100,holdR:(x,y)=>{rr(x-10,y-40,50,56,10,'#ffd23f',5)}},MUM));
 table();LAP(t,{poster:1});
 if(r>.7)docWord('3 WEEKS. NO CALL. 📵',540,560,72,r-.7,{key:1,bg:'#14203a',maxW:760});});
// C: whip underwater: a dolphin glides in (tracking pan), its whistle pulses, chip + the whistle contour
sh(T('b1')-.08,(t,r)=>{docBg('#0b6a96','#06395e','#021426');const k=C(r/2.2);cam(lerp(300,600,eo(r/3.2)),lerp(1000,1060,eo(r/3.2)),lerp(.95,1.08,eio(C(r/3.2))),t,.3,lerp(7,0,eo(r/.5)));docOcean(t);
 dolphin(lerp(-350,520,eo(k)),980+Math.sin(t*1.5)*20,.95,{t,swim:1,tilt:Math.sin(t*1.5)*.06,whistle:C((r-1.6)/.3)});
 docChip('Bottlenose dolphin · Chicago Zoological Society',C((r-.15)/.4));
 whistleWave(540,1360,620,230,r-1.7,{label:'HER WHISTLE = HER NAME'});});
// D: the test: an underwater speaker plays an old friend's whistle, counter 20 YEARS APART
sh(T('b2')-.08,(t,r)=>{docBg('#0a5b84','#053050','#021426');cam(lerp(640,560,eo(r/3.4)),lerp(1080,1030,eo(r/3.4)),lerp(1.15,1.0,eo(r/3.4)),t,.3);docOcean(t,{spk:[790,980],playing:r>.6});
 dolphin(lerp(260,330,eo(r/3.4)),1020,.8,{t,swim:1,look:[1,0],tilt:-.05});
 docCounter(540,560,20,r-1.3,{label:'YEARS APART',dur:1.2});
 if(r>.5&&r<1.6)docPill("🔊 OLD FRIEND'S WHISTLE",540,1360,52,r-.5,{bg:DOC_OR,col:'#fff'});});
// E: she knows it: turns to the speaker, whistles back, stamp; then the viewer twist
sh(T('b3')-.08,(t,r)=>{docBg('#0d6f9c','#063c62','#021426');cam(lerp(520,600,eo(r/3)),lerp(1040,1000,eo(r/3)),lerp(1.2,1.35,eo(r/3)),t,.3);docOcean(t,{spk:[860,980],playing:1});
 const hop=Math.sin(C(r/.8)*Math.PI)*70;dolphin(450,1100-hop,.8,{t,swim:1,happy:r>.5,whistle:r>.4?1:0,tilt:-.2*Math.sin(C(r/.8)*Math.PI)});
 if(r<1.6){X.save();X.setTransform(.8,0,0,.8,108,104);stampBig('SHE KNEW!','#25b35a',-7,C((r-.25)/.22),520);X.restore()}
 else docWord('YOU: 3 WEEKS 🙃',540,540,84,r-1.6,{key:1,from:'up',bg:'#14203a',maxW:760});});
// G: the Memopai beat: the exact message -> recurring ✅
sh(T('s1')+.55,(t,r)=>{NOFX=1;docBg('#0d3b30','#125c48','#1d8566');cam(540,lerp(990,960,eo(r/3)),lerp(.97,1.0,eo(r/3)),t,.3,lerp(2,0,eo(r/1.2)));
 phoneUI(540,960,1.16,r,{typing:r>1.7&&r<2.3,list:[{a:-1,date:'MON 30 NOV'},{a:.2,me:1,text:'"Every Sunday at 11, remind me: call Mum ☎️"',time:'10:02'},{a:2.3,me:0,text:'✅ Got it! Every Sunday · 11:00 🔁',time:'10:02'}]});});
// H: Sunday 11:00: notification, YOU walk in, put the mug down, open the laptop: Grandma gasps (no poster yet)
sh(T('s2')-.1,(t,r)=>{const wx=lerp(-80,300,eo(C(r/1.5)));cam(lerp(420,540,eo(r/3)),lerp(1000,1040,eo(r/3)),lerp(1.05,.98,eo(r/3)),t,.4);lounge(t,{warm:1});
 sm(wx,1760,.95,Object.assign({t,walk:r<1.5?t:null,eyes:'happy',brow:'up',mouth:'smile',look:[.6,.2],armR:r>1.5?40:20,bendR:-20},MUM));
 table();LAP(t,{gasp:r>2.2,poster:r<2.2,time:'SUN 11:00'});
 notif(338,C((r-.05)/.3)*(1-C((r-2.1)/.25)),'Memopai','⏰ 11:00 · ☎️ Call Mum');});
// I: payoff, frame-1 framing reversed: Grandma laughing, the poster dropping away, kid waves, you grin
sh(T('p1')-.1,(t,r)=>{cam(lerp(560,540,eo(r/3)),lerp(1120,1040,eo(r/3)),lerp(1.25,.98,eo(r/3)),t,.4);lounge(t,{warm:1});
 sm(300,1760,.95,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.5,.3],armL:150,bendL:20},MUM));
 table();videoCall3(540,1440,.82,{t,name:'Grandma',time:'SUN 11:01',fn:tt=>{granCam3(tt,{laugh:1});missingPoster3(150,-10,.42,{rot:.08,fall:C(r/1.1)})}});
 sm(800,1760,.7,Object.assign({t,flip:1,eyes:'happy',brow:'up',mouth:'grin',look:[-.6,0],armL:150+Math.sin(t*8)*20,bendL:-20},KID));
 docWord('POSTER: DOWN. 💛',540,520,74,r-.5,{key:1,from:'left',bg:'#14203a',maxW:760});});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): YOU with the mug, Grandma's MISSING poster on the laptop, kid pointing
sh(1000,(t,r)=>{cam(540,1080,1.05,t,0);lounge(2);
 sm(300,1760,.95,Object.assign({t:0,eyes:'wide',brow:'worried',mouth:'o',sweat:1,look:[.5,.3],armR:60,bendR:-100,holdR:(x,y)=>{rr(x-10,y-40,50,56,10,'#ffd23f',5)}},MUM));
 table();LAP(1,{poster:1});
 sm(800,1760,.7,Object.assign({t:0,brow:'up',mouth:'open',flip:1,look:[-.6,0],armL:115,bendL:0},KID));});
