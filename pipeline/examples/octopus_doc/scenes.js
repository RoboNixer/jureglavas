// 2026-12-03 10:00 FUN FACT — "Mum! Captain's tank is so green... I can't even see him!" (octopuses remember who poked them)
// kid line + murky green fish tank with a snorkel -> Seattle Aquarium octopus face study (Anderson et al. 2010) -> weekly recurring Memopai reminder.
// craft ladder: look3 fishTank3()/fishNet3()/bucket3(); look4doc v7 docAquaLab()/octopus()/keeperStick3()/keeperFish3()
const YOU={hair:'pixie',hairc:'#3a2418',col:'#c98d5e',jumper:'#3f8f6e',lashes:1,seed:5.2};
const KID={hair:'afro',hairc:'#1e120a',col:'#7a4a2a',tee:'#f2c94c',seed:6.4};
const KEEP={cap:'#1f4f8f',jumper:'#2a64a8',seed:3.3};
const LAB=['You text Memopai 💬','It pings Saturday ⏰','Tank clean ✅'];
const TX=380,TY=1190; // tank position (cabinet top)
function room(t,o={}){teenRoom3(t,{});
 // poster + shelf details
 rr(150,440,170,230,10,'#ffb347',6);txt('🐠',235,530,90,'#fff',0);txt('OCEAN',235,630,34,'#fff',8);
 rr(120,760,260,18,6,'#8d6242',5);circ(160,735,22,'#e8505b',5);rr(200,705,40,55,6,'#4f8fd8',5);rr(250,715,34,45,6,'#f2c94c',5);rr(300,710,50,50,8,'#6fcf97',5);
 fishTank3(TX,TY,1,Object.assign({t},o));}
// A: HOOK. tight on the green tank (only eyes + snorkel), pull out: the boy points, horrified
sh(0,(t,r)=>{const k=eio(C(r/2.6));cam(lerp(380,520,k),lerp(1020,1120,k),lerp(1.7,1.0,k),t,.35);room(t,{murk:1,snorkel:1,eyes:1});
 sm(lerp(860,770,eo(C(r/1.2))),1760,.72,Object.assign({t,flip:1,eyes:'wide',brow:'worried',mouth:r<3.8?'open':'o',talk:r<3.8?t:0,look:[-1,.2],armR:100+Math.sin(t*8)*6,bendR:-10,armL:20,bendL:30},KID));});
// B: whip-pan right to YOU in the doorway with a mug; guilty push-in
sh(T('f1')-.08,(t,r)=>{const k=eo(C(r/2.6));cam(lerp(620,700,k),lerp(1120,1080,k),lerp(1.0,1.3,k),t,.35,lerp(-6,0,eo(r/.4)));room(t,{murk:1,snorkel:1,eyes:1});
 sm(470,1760,.72,Object.assign({t,flip:1,eyes:'open',brow:'angry',mouth:'flat',look:[1,0],armL:150,bendL:40,armR:150,bendR:40},KID));
 sm(lerp(980,800,eo(C(r/1))),1760,.95,Object.assign({t,walk:r<1?t:null,eyes:'open',lid:.3,brow:'worried',mouth:'wavy',sweat:r>1.2,look:[-1,.1],armR:80,bendR:-90,holdR:(x,y)=>{rr(x-28,y-50,56,60,10,'#fff',6);path(()=>X.arc(x+34,y-22,16,-1.4,1.4),null,6)}},YOU));
 if(r>.3)label3('You, 3 Saturdays later 😬',C((r-.3)/.3));});
// C: whip to the Seattle research tank: octopus reaches for the feeder (left), then pan to the poker (right)
function lab(t,ob){docAquaLab(t,{inside:(tt)=>octopus(540,1060,.9,Object.assign({t:tt,blink:1},ob))});}
sh(T('b1')-.08,(t,r)=>{const k=eio(C((r-2.2)/1.6));cam(lerp(400,680,k),lerp(1080,1060,k),lerp(1.05,1.12,k),t,.3,lerp(8,0,eo(r/.5)));
 lab(t,{look:r<2.6?[-1,.3]:[1,.3],reach:r<2.6?-1:0,happy:r<2.6,bar:C((r-3.4)/.5)});
 sm(280,1790,.8,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[1,0],armR:60+Math.sin(t*3)*10,bendR:-60,holdR:(x,y)=>keeperFish3(x,y,.9,{t})},KEEP));
 const poke=r>3.6?Math.sin(t*10)*14:0;sm(790,1790,.8,Object.assign({t,flip:1,eyes:'open',brow:'smug',mouth:'smirk',look:[-1,0],armR:lerp(110,70,C((r-3.2)/.4))+poke,bendR:-20,holdR:(x,y)=>keeperStick3(x,y,.9,{rot:1.9})},KEEP));
 docChip('Giant Pacific octopus · Seattle',C((r-.2)/.4));});
// D: 2 WEEKS LATER -> the octopus glares at the poker, squirts him; push in, then he's drenched
sh(T('b2')-.08,(t,r)=>{const k=eo(C(r/3));cam(lerp(560,640,k),lerp(1020,1080,k),lerp(1.15,1.0,k),t,.35);const j=C((r-1.6)/.45);
 lab(t,{look:[1,.2],bar:1,jet:j,jetTo:[380,560]});
 sm(280,1790,.8,Object.assign({t,eyes:'open',brow:'up',mouth:'o',look:[1,0],armR:40,bendR:-40,holdR:(x,y)=>keeperFish3(x,y,.9,{t})},KEEP));
 const wet=r>2.05;sm(790,1790,.8,Object.assign({t,flip:1,eyes:wet?'closed':'open',brow:wet?'sad':'smug',mouth:wet?'o':'smirk',sweat:wet,look:[-1,0],tilt:wet?Math.sin(t*20)*3:0,armR:70,bendR:-20,holdR:(x,y)=>keeperStick3(x,y,.9,{rot:1.9})},KEEP));
 if(wet)for(let i=0;i<9;i++){const ph=(t*1.5+i/9)%1;circ(730+(i*23)%130,820+ph*500,7,'rgba(200,240,255,.85)',0)}
 if(r<1.5)docWord('2 WEEKS LATER',540,560,72,r,{bg:'#14203a',maxW:720});
 else if(r>2.0)docPill('SQUIRT 💦',540,560,80,r-2.0,{bg:DOC_OR,col:'#fff'});});
// E: Memopai beat: the chat (weekly recurring)
sh(T('s1')-.1,(t,r)=>{NOFX=1;docBg('#0d3b30','#125c48','#1d8566');cam(540,lerp(990,960,eo(r/3)),lerp(.97,1.0,eo(r/3)),t,.3,lerp(2,0,eo(r/1.2)));
 phoneUI(540,980,1.12,r-.3,{typing:r>3.0&&r<3.6,list:[{a:-1,date:'TODAY'},{a:.5,me:1,text:'"Every Saturday at 10, remind me: clean Captain\'s tank 🐟"',time:'19:40'},{a:3.6,me:0,text:"✅ Got it! Every Saturday · 10:00 🐟",time:'19:40'}]});
 if(r<1.5)docWord("CAPTAIN CAN'T SQUIRT 🐟",540,1280,62,r,{key:1,bg:'#14203a',maxW:720});else steps3(1,C((r-1.5)/.3),{labels:LAB});});
// F: Saturday 10:00, it pings; YOU scrubs the tank with a net, the green drains away (tracking push)
sh(T('s2')-.1,(t,r)=>{const k=eo(C(r/3.4));cam(lerp(560,460,k),lerp(1080,1060,k),lerp(1.05,1.2,k),t,.35);const cl=C((r-1.3)/2.0);
 room(t,{murk:1-cl,snorkel:cl<.6,eyes:1,happy:cl>.8,sparkle:C((cl-.8)*5)});
 bucket3(160,1640,.9,{murk:1});
 sm(720,1760,.95,Object.assign({t,flip:1,eyes:cl>.8?'happy':'open',brow:'up',mouth:cl>.8?'grin':'smile',look:[-1,0],armR:r>1.2?120+Math.sin(t*7)*14:70,bendR:r>1.2?-30:-90,holdR:r>1.2?(x,y)=>fishNet3(x,y,.9,{rot:2.2+Math.sin(t*7)*.15}):null},YOU));
 notif(338,C((r-.2)/.3)*(1-C((r-1.5)/.25)),'Memopai',"⏰ Sat 10:00 · Clean Captain's tank 🐟");
 if(r>1.7)steps3(2,C((r-1.7)/.3),{labels:LAB});});
// G: payoff in frame-1 framing: crystal tank, Captain swims happily, the boy grins on the glass, YOU smiles
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/3));cam(lerp(540,500,k),lerp(1120,1090,k),lerp(1.0,1.1,k),t,.3);
 room(t,{murk:0,happy:1,sparkle:.8});
 sm(lerp(620,580,eo(C(r/1))),1760,.72,Object.assign({t,flip:1,eyes:'happy',brow:'up',mouth:'grin',look:[-1,0],lean:-8,armR:120,bendR:-30,armL:150,bendL:30},KID));
 sm(760,1760,.95,Object.assign({t,flip:1,eyes:'happy',brow:'up',mouth:'smile',look:[-1,0],armL:40,bendL:10},YOU));
 if(r<2.2)steps3(3,C((r-.2)/.3),{labels:LAB});else label3('You, sorted 😌',C((r-2.2)/.3));});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): frame-1 picture, clean: green tank, snorkel, eyes, boy pointing
sh(1000,(t,r)=>{cam(520,1120,1.04,t,0);room(1.3,{murk:1,snorkel:1,eyes:1});
 sm(770,1760,.72,Object.assign({t:0,flip:1,eyes:'wide',brow:'worried',mouth:'open',look:[-1,.2],armR:100,bendR:-10,armL:20,bendL:30},KID));});
// STILLS for posts (t>=2000) not needed today
