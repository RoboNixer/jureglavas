// 2026-12-10 10:00 FUN FACT — 'Mum! The fish was in the car all night... every cat in the street is here!' (salmon find home by smell years later; you forgot a fish after one night)
// EXPERIMENT: frame 1 = a CROWD OF CATS swarming the family car (one big readable picture that moves: cats keep arriving, climbing the roof) + first SALMON fact + first DOC RIVER world.
// craft ladder: look4doc docRiver()/salmon()/docPine(), look3 stink3()/fishWrap3()/shopBag3()
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'manbun',hairc:'#2a1a12',col:'#b0754c',beard:1,beardc:'rgba(40,24,14,.9)',seed:3.3},o));
const KID=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'braids',hairc:'#2a1a14',col:'#f2c9a0',jumper:'#e0a43a',seed:5.1},o));
const LAB=['You text Memopai 💬','18:00: it pings ⏰','Fish in the fridge ✅'];
const CC=[['#f2a24e','#d9782a'],['#8a8a8a','#5a5a5a'],['#2a2a2a','#111'],['#f4f0e8','#d8d0c0'],['#c98c62','#8a5a3a'],['#e8b060','#b07a30']];
const CX=560,CG=1470,CS=.9; // car x, ground y, scale (boot = left side)
const BOOT=[CX-300*CS,CG-300*CS];
// cat spots: [x, floorY, s, flip, colour, arrive-from]
const CATS=[[CX-40,CG-470*CS,.27,0,0],[CX+120,CG-470*CS,.27,1,3],[CX-170,CG-460*CS,.25,0,2],[CX+300*CS,CG-250*CS,.27,1,1],[BOOT[0]+10,CG-250*CS,.26,0,4],
 [330,1530,.3,0,5],[480,1545,.31,1,1],[640,1540,.3,0,3],[790,1530,.3,1,0],[230,1500,.27,1,2],[CX+330*CS,CG-200*CS,.22,1,5],[870,1490,.26,0,4]];
function cats(t,n,o={}){for(let i=0;i<CATS.length;i++){const k=C(n-i);if(k<=0)continue;const c=CATS[i],fromR=i%2,tx=c[0],ty=c[1];
 const x=k<1?lerp(fromR?1250:-170,tx,eo(k)):tx,y=k<1?lerp(1740,ty,eo(k))-Math.sin(k*Math.PI)*120:ty;
 cat3(x,y,c[2],{t:t+i,col:CC[c[4]][0],stripe:CC[c[4]][1],flip:c[3],look:o.look||[c[3]?-.6:.6,0],eyes:o.eyes||(i%3==0?'wide':'open'),lid:o.lid!=null?o.lid:(i%2?.35:0),mouth:i%4==1?'meow':'w'})}}
function car(t,o={}){pcar(CX,CG,CS,{t,col:o.col||'#3a6ac8',col2:'#2a4f98'})}
function street(t,o={}){const _pb=pblur;pblur=(px,fn)=>fn();xmasStreet3(t,Object.assign({lit:[1,1,1]},o));pblur=_pb}
// A: HOOK. tight on the stinking boot + roof cat, crane out to the whole street: cats keep arriving, kid points, Dad at the door
sh(0,(t,r)=>{const k=eio(C((r-.15)/2.8));cam(lerp(BOOT[0]+60,540,k),lerp(1250,1180,k),lerp(1.65,1.0,k),t,.4);street(t,{day:1});
 car(t);stink3(BOOT[0]-10,BOOT[1]+40,1.1,t,1);cats(t,5+r*2.2);
 KID(210,1810,.5,t,{look:[1,-.2],eyes:'wide',brow:'up',mouth:r<4.2?'open':'o',talk:r<4.2?t:0,armL:120,bendL:0});
 DAD(820,1820,.62,t,{flip:1,pj:'#3b6fb6',mug:1,look:[-1,-.1],eyes:'wide',brow:'worried',mouth:'o',sweat:1,armR:60,bendR:-70});
 if(r>3)label3('You, next morning 😬',C((r-3)/.3));});
// B: flashback YESTERDAY 17:40, dusk: Dad climbs out with shopping, pats the boot 'later', walks off (tracking pan)
sh(T('f1')-.08,(t,r)=>{const k=eo(C(r/2.1));cam(lerp(420,720,k),1180,1.08,t,.3,lerp(-5,0,eo(r/.4)));street(t,{lit:[1,0,1]});
 car(t);const dx=lerp(330,900,eo(C((r-.5)/1.6)));
 DAD(dx,1800,.62,t,{flip:0,jumper:'#5a7a3a',look:[1,-.1],eyes:'open',brow:'up',mouth:'smirk',walk:r>.5&&r<2.1?t*1.4:null,armL:-40,bendL:20,holdL:(x,y)=>shopBag3(x,y+120,.55,{}),armR:r<.6?-150:40,bendR:r<.6?-20:-30});
 if(r<.9){txt('"Later" 👋',BOOT[0]+200,1000,56,'#fff',12)}
 docChip('⏪ YESTERDAY 17:40 · fish in the boot 🐟',C(r/.3),{y:318});});
// C: documentary river: salmon leap the waterfall upstream, smell trail draws to HOME STREAM, counter
sh(T('b1')-.08,(t,r)=>{const k=eio(C(r/4.4));cam(lerp(640,560,k),lerp(1280,1150,k),lerp(1.3,1.0,k),t,.3,lerp(4,0,eo(r/.5)));docRiver(t,{trail:C((r-1.2)/1.8)});
 for(let i=0;i<3;i++){const ph=((r*.55+i/3)%1);const x=lerp(900,470,ph),y=ph<.5?lerp(1480,1300,ph*2):1300;
  if(ph>.35&&ph<.75){const u=(ph-.35)/.4;salmon(lerp(760,520,u),lerp(1330,1050,u)-Math.sin(u*Math.PI)*170,.42,{t:t+i,flip:1,tilt:lerp(.6,-.3,u),leap:1})}
  else if(ph<=.35)salmon(lerp(1000,760,ph/.35),1480-i*40,.42,{t:t+i,flip:1})
  else salmon(lerp(470,100,(ph-.75)/.25),1080,.36,{t:t+i,flip:1,happy:1})}
 docChip('🐟 Salmon · NOAA Fisheries',C((r-.2)/.4),{y:318});
 if(r>3)docPill('HOME STREAM ✓',360,980,44,C((r-3)/.3),{bg:'#2bb673',col:'#fff'});
 if(r>.9&&r<3)docCounter(540,560,4,r-.9,{dur:1.2,label:'YEARS AT SEA'});});
// D: back at the car, close: cats staring at the boot; score pill
sh(T('b2')-.08,(t,r)=>{cam(lerp(540,575,eo(r/1.5)),lerp(1300,1260,eo(r/1.5)),lerp(1.16,1.26,eo(r/1.8)),t,.5);street(t,{day:1});
 car(t);stink3(BOOT[0]-10,BOOT[1]+40,1.1,t,1);cats(t,12,{look:[-1,0]});
 DAD(760,1820,.62,t,{flip:1,pj:'#3b6fb6',mug:1,look:[-1,0],lid:.5,brow:'sad',mouth:'wavy'});
 docPill('🐟 Salmon: years · YOU: 1 night ✗',540,560,38,C(r/.25),{bg:'#14203a',col:'#fff'});});
// E: chat: voice note -> transcript -> Memopai confirms
sh(T('s1')-.08,(t,r)=>{NOFX=1;docBg('#1e3b5a','#2f6f8f','#7cc8c0');cam(540,lerp(990,960,eo(r/3)),lerp(.97,1.0,eo(r/3)),t,.3,lerp(2,0,eo(r/1.2)));
 const q=r-.2;phoneUI(540,1070,1.0,q,{list:[{a:-1,date:'FRI 17:40'},{a:.4,me:1,voice:1,dur:'0:03',pl:C((q-.4)/2.6),time:'17:40'},{a:3.2,me:1,text:'🎙️ "At 6, remind me: fish in the car 🐟"',time:'17:40'},{a:4.4,me:0,text:'✅ Got it! Today · 18:00 · Fish in the car 🐟',time:'17:40'}]});
 steps3(1,C((r-.2)/.3),{labels:LAB});});
// F: 18:00 dusk, parked outside: ping, Dad takes the fish out and carries it in
sh(T('s2')-.1,(t,r)=>{const k=eio(C(r/2.4));cam(lerp(420,600,k),lerp(1200,1170,k),lerp(1.15,1.02,k),t,.35);street(t,{lit:[1,1,1]});car(t);
 const got=r>1.2,dx=got?lerp(300,820,eo(C((r-1.3)/1.1))):300;
 DAD(dx,1800,.62,t,{jumper:'#5a7a3a',look:got?[1,-.1]:[0,.3],eyes:got?'happy':'open',brow:'up',mouth:got?'grin':'o',walk:got&&r<2.4?t*1.4:null,armR:got?70:110,bendR:got?-80:-110,
  holdR:got?(x,y)=>fishWrap3(x+30,y,.55,{rot:-.1}):(x,y)=>{rr(x-26,y-52,52,92,10,'#222',5);rr(x-20,y-46,40,78,6,'#7cc8ff',0)}});
 notif(338,C((r-.05)/.3)*(1-C((r-1.15)/.2)),'Memopai','⏰ 18:00 · Fish in the car 🐟');
 if(r>1.45)steps3(r>1.95?3:2,C((r-1.45)/.3),{labels:LAB});});
// G: payoff: next evening, no stink, two cats still sniff the boot, one on the roof; Dad at the door shrugs
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/2.4));cam(lerp(380,540,k),lerp(1240,1180,k),lerp(1.4,1.0,k),t,.3);street(t,{lit:[1,1,1]});car(t);
 cat3(BOOT[0]-40,1520,.3,{t,col:'#2a2a2a',stripe:'#111',look:[1,-.2],lid:.2,mouth:'w'});cat3(BOOT[0]+120,1535,.3,{t:t+1,col:'#f2a24e',stripe:'#d9782a',flip:1,look:[-1,-.3],mouth:'w'});
 cat3(CX+40,CG-470*CS,.27,{t:t+2,col:'#f4f0e8',stripe:'#d8d0c0',look:[-.5,.4],lid:.4});
 DAD(820,1820,.62,t,{flip:1,jumper:'#5a7a3a',mug:1,look:[-1,0],eyes:'happy',brow:'up',mouth:'smirk',armL:lerp(-20,-120,eo(C((r-.6)/.4))),bendL:-30});
 docChip('🐟 Fish: in the fridge since 18:02 ✅',C((r-.1)/.3),{y:318});});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean frame-1 wide
sh(1000,(t,r)=>{cam(540,1180,1.0,1.3,0);street(1.3,{day:1});car(1.3);stink3(BOOT[0]-10,BOOT[1]+40,1.1,1.3,1);cats(1.3,12);
 KID(210,1810,.5,1.3,{look:[1,-.2],eyes:'wide',brow:'up',mouth:'open',armL:120,bendL:0});
 DAD(820,1820,.62,1.3,{flip:1,pj:'#3b6fb6',mug:1,look:[-1,-.1],eyes:'wide',brow:'worried',mouth:'o',sweat:1});});
