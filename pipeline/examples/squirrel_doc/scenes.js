// 2026-12-02 10:00 FUN FACT — "Observe the human. It put cookies in the oven... and left the house." (fox squirrel chunking)
// NATURE-DOC PARODY of YOU (no kid line): burnt Christmas cookies, partner home in a headset -> fox squirrel buries 10,000 nuts a year and sorts them
// (Delgado & Jacobs 2017) -> Memopai reminds Marko (Accept once) in 12 minutes -> golden cookies, squirrel on the sill.
// craft ladder: look3 bakeKitchen3()/cookieTray3()/ovenMitt3()/catRun3(); look4doc v6 docPark()/squirrel()/nutIcon()/docSoil()
const YOU={hair:'perm',hairc:'#24140c',col:'#a8714a',puffer:'#e0a43a',lashes:1,seed:7.1};
const MARKO={hair:'mop',hairc:'#c8642a',col:'#f1c9a0',beard:1,beardc:'rgba(200,100,42,.95)',jumper:'#2f6fb5',headset:'#ff4fd8',seed:8.3};
const LAB=['You text Memopai 💬',"Marko's phone pings ⏰",'Cookies saved ✅'];
const trayB=(t,b,sm)=>(x,y)=>{cookieTray3(x+50,y-12,1.05,{burnt:b,smoke:sm,t,rot:-.08,steam:b?0:1});ovenMitt3(x,y,1)};
function dancer(x,s,t,o={}){const n=Math.sin(t*7);sm(x,1760,s,Object.assign({t,flip:1,eyes:'closed',brow:'up',mouth:'smile',tilt:n*8,lean:n*4,armL:150+n*20,bendL:30,armR:130-n*20,bendR:40,legL:6+Math.abs(n)*10},MARKO,o))}
// A: HOOK. tight on the black smoking tray, pull out: YOU in your coat, smoke everywhere, alarm, cat flees, Marko dancing in his headset
sh(0,(t,r)=>{const k=eio(C(r/2.4));cam(lerp(470,540,k),lerp(1020,1060,k),lerp(1.5,1.02,k),t,.35);bakeKitchen3(t,{smoke:1,alarm:1,oven:1,glow:.6});
 dancer(780,.86,t);
 sm(380,1760,.95,Object.assign({t,eyes:'wide',brow:'worried',mouth:'o',sweat:1,look:[.3,.3],armR:95,bendR:-80,holdR:trayB(t,1,1)},YOU));
 if(r<1.8)catRun3(lerp(120,1150,C(r/1.6)),1780,.8,{t});
 docChip('Specimen: you · Kitchen, 17:14',C((r-1.0)/.4));});
// B: the stand-alone joke: track across to Marko, eyes shut, dancing in a headset while the smoke rolls past
sh(T('f1')-.08,(t,r)=>{const k=eo(C(r/2.2));cam(lerp(480,700,k),lerp(1060,1000,k),lerp(1.1,1.42,k),t,.4);bakeKitchen3(t,{smoke:1,alarm:1,oven:1,glow:.6});
 dancer(780,.86,t);
 sm(330,1760,.95,Object.assign({t,eyes:'open',lid:.4,brow:'angry',mouth:'flat',look:[1,0],armR:70,bendR:-70,holdR:trayB(t,1,1)},YOU));
 if(r>1.1)docWord('🎧 HEARD NOTHING',540,560,64,r-1.1,{key:1,bg:'#2a1d4a',maxW:720});});
// C: whip to the autumn campus: a fox squirrel bounds in along the path (tracking), digs, counter 10,000
sh(T('b1')-.08,(t,r)=>{const sx=lerp(-120,560,eo(C(r/1.6)));cam(lerp(380,560,eo(C(r/1.8))),lerp(1120,1180,eo(r/3)),lerp(1.0,1.12,eo(r/3)),t,.3,lerp(8,0,eo(r/.5)));docPark(t);
 squirrel(sx,1560,1.15,{t,run:r<1.6,dig:r>=1.6,nut:r<1.6?'walnut':0});
 docChip('Fox squirrel · UC Berkeley campus',C((r-.2)/.4));
 if(r>1.0)docCounter(540,690,10000,r-1.0,{label:'NUTS BURIED A YEAR',dur:1.1});});
// D: underground cross-section: the caches appear in groups by type, walnuts with walnuts... CHUNKING
sh(T('b2')-.08,(t,r)=>{cam(540,lerp(980,1040,eo(r/4.5)),lerp(1.04,1.0,eo(r/4.5)),t,.25);
 const G=[{type:'walnut',x:300,y:960,n:6,label:'WALNUTS',p:C((r-.4)/.8)},{type:'almond',x:770,y:960,n:6,label:'ALMONDS',p:C((r-1.6)/.8)},{type:'hazelnut',x:300,y:1290,n:5,label:'HAZELNUTS',p:C((r-2.4)/.6)},{type:'pecan',x:770,y:1290,n:5,label:'PECANS',p:C((r-2.9)/.6)}];
 docSoil(t,{surf:700,groups:G});
 const tx=r<1.6?300:r<2.4?770:r<2.9?300:770;squirrel(lerp(240,tx,C(r/4)),692,.62,{t,run:true,flip:0});
 if(r>3.5)docPill('CHUNKING 🧠',540,470,64,r-3.5,{bg:DOC_OR,col:'#fff'});});
// E: Memopai beat: NEXT BATCH chat -> remind Marko in 12 minutes
sh(T('s1')-.1,(t,r)=>{NOFX=1;docBg('#0d3b30','#125c48','#1d8566');cam(540,lerp(990,960,eo(r/3)),lerp(.97,1.0,eo(r/3)),t,.3,lerp(2,0,eo(r/1.2)));
 phoneUI(540,980,1.12,r-.3,{typing:r>2.9&&r<3.5,list:[{a:-1,date:'TODAY'},{a:.4,me:1,text:'"In 12 minutes, remind Marko: cookies out 🍪"',time:'17:00'},{a:3.5,me:0,text:"✅ Got it! 17:12 · I'll remind Marko 🍪",time:'17:00'}]});
 if(r<1.3)docWord('NEXT BATCH 🍪',540,420,70,r,{key:1,bg:'#14203a',maxW:700});else steps3(1,C((r-1.3)/.3),{labels:LAB});});
// F: Marko taps Accept -> 17:12 his phone pings -> he takes out golden cookies
sh(T('s2')-.1,(t,r)=>{const k=eo(C(r/3.4));cam(lerp(640,560,k),lerp(1000,1050,k),lerp(1.25,1.05,k),t,.35);bakeKitchen3(t,{smoke:0,oven:r>2.2?1:0,glow:1});
 if(r<1.5){dancer(420,.9,t,{eyes:'open',armR:70,bendR:-110,armL:40,bendL:0,tilt:0,lean:0});acceptPhone3(680,1120,.95,{p:C((r-.4)/.5),name:'Marko',what:'Cookies out 🍪'});}
 else{sm(560,1760,.9,Object.assign({t,flip:1,eyes:r>2.2?'happy':'open',brow:'up',mouth:r>2.2?'grin':'o',look:[-.6,.3],armR:70,bendR:-70,holdR:r>2.2?trayB(t,0,0):null},MARKO));
  notif(338,C((r-1.55)/.3)*(1-C((r-2.9)/.25)),'Memopai','⏰ 17:12 · Cookies out 🍪');
  if(r>3.0)steps3(2,C((r-3.0)/.3),{labels:LAB});}});
// G: payoff in frame-1 framing: no smoke, golden cookies, YOU walks in, cat back, squirrel on the sill outside with a walnut
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/3));cam(lerp(540,560,k),lerp(1060,1020,k),lerp(1.02,1.12,k),t,.3);
 bakeKitchen3(t,{calm:1,outside:(tt)=>squirrel(800,898,.38,{t:tt,hold:1,nib:1,flip:1})});
 sm(lerp(160,380,eo(C(r/1.2))),1760,.95,Object.assign({t,walk:r<1.2?t:null,eyes:'happy',brow:'up',mouth:'grin',look:[.6,0],armL:160,bendL:20},YOU));
 sm(740,1760,.88,Object.assign({t,flip:1,eyes:'happy',brow:'up',mouth:'grin',look:[-.6,0],armR:80,bendR:-70,holdR:trayB(t,0,0)},MARKO));
 if(r>.3&&r<2.1)steps3(3,C((r-.3)/.3),{labels:LAB});
 if(r>2.1)label3('You, sorted 😌',C((r-2.1)/.3));});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): frame-1 picture without chip: smoke, black tray, YOU in coat, Marko dancing, cat fleeing
sh(1000,(t,r)=>{cam(520,1080,1.08,t,0);bakeKitchen3(2,{smoke:1,alarm:1,oven:1,glow:.6});dancer(790,.86,2.3);
 sm(390,1760,.95,Object.assign({t:0,eyes:'wide',brow:'worried',mouth:'o',sweat:1,look:[.3,.3],armR:95,bendR:-80,holdR:trayB(2,1,1)},YOU));catRun3(820,1800,.75,{t:.2});});
