// 2026-12-06 10:00 FUN FACT — "Mum! Dad hid the presents so well... now even he can't find them!" (Rio the sea lion remembered a puzzle for 10 years)
// EXPERIMENT: house-scale 'home turned upside down' frame 1 in FUN FACT (bedroom torn apart by the search, junk flying out of the wardrobe) + viewer question in captions.
// craft ladder: look4doc v10 seaLion() + docPool() sunset marine-lab pool + symCard()/testBoard() matching test; look3 wardrobe3() + flyJunk3()
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'afro',hairc:'#1a1410',beard:1,beardc:'#1a1410',col:'#6b4630',jumper:'#d8433a',seed:4.1},o));
const KID=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'pigtails',hairc:'#e8b84a',col:'#f6d2b5',pj:'#7fc6ff',lashes:1,seed:9.3},o));
const LAB=['You text Memopai 💬','20 Dec: ping ⏰','Presents found ✅'];
const FY=1720,WX=300,WY=1560,WS=.92;
function torch(on){return (x,y)=>{if(on){X.save();X.globalCompositeOperation='lighter';const g=X.createRadialGradient(x-60,y-120,10,x-60,y-120,260);g.addColorStop(0,'rgba(255,240,170,.55)');g.addColorStop(1,'rgba(255,240,170,0)');X.fillStyle=g;X.beginPath();X.moveTo(x,y);X.lineTo(x-330,y-300);X.lineTo(x-160,y+40);X.closePath();X.fill();X.restore()}
 X.save();X.translate(x,y);X.rotate(-.6);rr(-14,-60,28,90,8,'#333',5);rr(-20,-74,40,22,6,'#ffd23f',5);X.restore()}}
function clutter(t){[[150,1700,'#ff7aa8',.3],[640,1760,'#4a8fe0',-.4],[880,1690,'#f2c14e',.8],[420,1790,'#2bb673',.1]].forEach(([x,y,c,r])=>{X.save();X.translate(x,y);X.rotate(r);rr(-46,-18,92,36,12,c,5);X.restore()});
 rr(720,1600,120,90,10,'#c9a37a',5);X.save();X.translate(780,1600);X.rotate(-.3);rr(-60,-20,120,20,6,'#b28a60',5);X.restore();sock3(560,1650,.5,{col:'#e8483b',sway:.6});}
function room(t,o={}){const _pb=pblur;pblur=(px,f)=>f();nightRoom3(t,{dawn:o.night?0:1,clock:o.clock||'09:14'});pblur=_pb;
 if(o.mess)clutter(t);wardrobe3(WX,WY,WS,{t,open:o.open||0,mess:o.mess,gifts:o.gifts??0});if(o.junk)flyJunk3(WX+60,WY-620,t,{n:6,dir:1});}
function chip(txt,p,o={}){if(p<=0)return;X.save();X.setTransform(1,0,0,1,0,0);const k=sp(C(p)*1.6,12,.45),y=o.y||392;X.translate(540,y);X.scale(Math.max(0,k),Math.max(0,k));
 X.font="900 48px Inter,'Noto Color Emoji'";const w=Math.min(X.measureText(txt).width+70,740);rr(-w/2,-48,w,96,48,'#14203a',6);X.textAlign='center';X.textBaseline='middle';X.fillStyle='#fff';X.fillText(txt,0,4,w-50);X.restore()}
const panic=(t)=>({eyes:'wide',brow:'worried',mouth:'open',sweat:1,talk:0});
// A: HOOK. close on junk flying out of the open wardrobe, pull out: dad with a torch in the wrecked bedroom, kid points
sh(0,(t,r)=>{const k=eio(C((r-.15)/2.2));cam(lerp(380,560,k),lerp(1020,1160,k),lerp(1.6,1.0,k),t,.4);room(t,{open:1,mess:1,junk:1});
 DAD(560,FY,.95,t,Object.assign(panic(t),{look:[-1,-.3],tilt:Math.sin(t*3)*4,armR:lerp(140,165,Math.sin(t*4)*.5+.5),bendR:-20,holdR:torch(1),armL:lerp(30,120,Math.sin(t*5)*.5+.5),bendL:30}));
 KID(800,FY,.74,t,{look:[-1,-.2],eyes:'wide',brow:'up',mouth:r<4.2?'open':'grin',talk:r<4.2?t:0,armR:lerp(20,80,eo(C(r/.4))),bendR:0,armL:-20,bendL:30,flip:1});});
// B: November night: wardrobe closed, dad sneaks the gifts up on top, smug; label
sh(T('f1')-.08,(t,r)=>{const k=eo(C(r/2.4));cam(lerp(500,470,k),lerp(1120,1060,k),lerp(1.05,1.3,k),t,.4,lerp(-6,0,eo(r/.4)));room(t,{night:1,clock:'23:40',gifts:C((r-.6)/.5)*.5});
 const up=C(r/.7);DAD(560,FY,.95,t,{look:[-.8,-.6],eyes:r>1.3?'happy':'open',brow:r>1.3?'smug':'up',mouth:r>1.3?'smirk':'o',armR:lerp(90,168,up),bendR:-10,holdR:r<.8?(x,y)=>gift(x,y+60,.4,{col:'#e8483b'}):null,armL:r>1.3?168:20,bendL:r>1.3?-135:20,walk:r<.5?t:null});
 if(r>.9)label3('You, November 😌',C((r-.9)/.3));});
// C: marine lab pool at sunset: Rio learns the matching puzzle, picks the right card
sh(T('b1')-.08,(t,r)=>{const k=eio(C(r/3.8));cam(lerp(480,600,k),lerp(1080,1060,k),lerp(1.12,1.2,k),t,.3,lerp(6,0,eo(r/.5)));docPool(t,{});
 const pick=r>2.4?1:-1;seaLion(350,1420,.95,{t,nod:r>1.4&&r<2.4?1:0,look:[1,r>1.4?.5:-.2],happy:r>2.6,wet:1});
 testBoard(700,1420,.78,{sample:'circle',choices:['tri','circle'],pick,ok:C((r-2.6)/.3)});
 docChip('California sea lion · UC Santa Cruz',C((r-.2)/.4));
 if(r>.9)docPill('LEARNS A PUZZLE 🧩',540,640,46,r-.9,{bg:DOC_OR,col:'#fff'});});
// D: ten years later, dusk: new cards, she still picks right; then whip home to the wrecked bedroom with the score chip
sh(T('b2')-.08,(t,r)=>{const sw=2.9;
 if(r<sw){const k=eio(C(r/2.8));cam(lerp(620,520,k),lerp(1060,1100,k),lerp(1.3,1.12,k),t,.3);docPool(t,{dusk:.6,sign:'10 YEARS ON'});
  const pick=r>1.4?0:-1;seaLion(350,1420,.95,{t,nod:r>.8&&r<1.4?1:0,look:[1,.5],bark:r>1.6&&r<2.4?1:0,happy:r>1.6,wet:1});
  testBoard(700,1420,.78,{sample:'star',choices:['star','moon'],pick,ok:C((r-1.5)/.3)});
  if(r<1.6)docPill('10 YEARS LATER ⏳',540,640,56,r-.1,{bg:'#14203a',col:'#fff'});else docPill('STILL RIGHT ✓',540,640,56,r-1.6,{bg:'#2bb673',col:'#fff'});}
 else{const q=r-sw,k=eo(C(q/1.3));cam(lerp(600,560,k),lerp(1100,1140,k),lerp(1.35,1.15,k),t,.4,lerp(-8,0,eo(q/.3)));room(t,{open:1,mess:1,junk:1});
  DAD(560,FY,.95,t,Object.assign(panic(t),{look:[-1,-.3],armR:150,bendR:-20,holdR:torch(1),armL:100,bendL:40,tilt:Math.sin(t*3)*4}));
  chip('🦭 RIO: 10 YEARS · YOU: 3 WEEKS',C(q/.3),{y:400});}});
// E: Memopai beat: the November message -> ✅ Sun 20 Dec 10:00
sh(T('s1')-.1,(t,r)=>{NOFX=1;docBg('#3a1f5a','#5a2f7a','#8a4a9a');cam(540,lerp(990,960,eo(r/3)),lerp(.97,1.0,eo(r/3)),t,.3,lerp(2,0,eo(r/1.2)));
 phoneUI(540,1070,1.0,r-.3,{typing:r>2.4&&r<3.0,list:[{a:-1,date:'SUN 15 NOV'},{a:.6,me:1,text:"Remind me on 20 Dec: presents are on top of the wardrobe 🎁",time:'23:41'},{a:3.0,me:0,text:"✅ Got it! Sun 20 Dec · 10:00 🎁",time:'23:41'}]});
 steps3(1,C((r-.2)/.3),{labels:LAB});});
// F: 20 Dec morning: ping, dad reaches up, the presents slide out from behind the suitcase
sh(T('s2')-.1,(t,r)=>{const k=eio(C(r/2.6));cam(lerp(420,470,k),lerp(1050,1000,k),lerp(1.15,1.28,k),t,.35);const g=lerp(.5,1,C((r-1.1)/.8));room(t,{clock:'10:00',gifts:g});
 const got=r>1.9;DAD(560,FY,.95,t,{look:[-.8,-.6],eyes:got?'happy':'open',brow:'up',mouth:got?'grin':'smile',armR:lerp(95,170,C((r-.9)/.5)),bendR:-10,holdR:got?(x,y)=>gift(x,y+50,.42,{col:'#2bb673',rib:'#fff'}):(x,y)=>{rr(x-22,y-70,44,80,10,'#222',5);rr(x-16,y-62,32,60,6,'#5ad1a0',0)},armL:20,bendL:20});
 notif(338,C((r-.1)/.3)*(1-C((r-1.6)/.25)),'Memopai',"⏰ Sun 20 Dec · Presents: top of the wardrobe 🎁");
 if(r>1.7)steps3(2,C((r-1.7)/.3),{labels:LAB});});
// G: payoff, frame-1 framing reversed: tidy room, presents on the rug, kid cheering, dad relieved
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/2.8));cam(lerp(520,560,k),lerp(1120,1160,k),lerp(1.08,1.0,k),t,.3);room(t,{clock:'10:05',gifts:0});
 gift(300,1660,.42,{col:'#7b5cd6'});
 DAD(600,FY,.95,t,{look:[1,0],eyes:'happy',brow:'up',mouth:'smile',armR:150,bendR:20,armL:-20,bendL:30,tilt:Math.sin(t*2)*2});
 KID(800,FY,.74,t,{look:[-1,0],eyes:'happy',brow:'up',mouth:'grin',armL:160,bendL:20,armR:160,bendR:20,flip:1,hop:t,holdR:(x,y)=>gift(x+40,y+40,.4,{col:'#e8483b'})});
 if(r<1.4)steps3(3,C((r-.1)/.3),{labels:LAB});else chip('🦭 RIO 10 YEARS · YOU 1 MESSAGE ✅',C((r-1.4)/.3),{y:400});});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): frame-1 picture, clean
sh(1000,(t,r)=>{cam(540,1150,1.02,t,0);room(1.3,{open:1,mess:1,junk:1});
 DAD(560,FY,.95,1.3,Object.assign(panic(1.3),{look:[-1,-.3],armR:155,bendR:-20,holdR:torch(1),armL:110,bendL:30}));
 KID(800,FY,.74,1.3,{look:[-1,-.2],eyes:'wide',brow:'up',mouth:'open',armR:80,bendR:0,armL:-20,bendL:30,flip:1});});
