// 2026-12-02 18:00 FUN FACT 2 — "Your grandma probably remembers appointments better than you. Scientists checked."
// look: NEW TV QUIZ-SHOW look (look3 cast in a game-show studio: chasing-bulb arch, sweeping beams, glossy floor, crowd), plum/neon mood
//       (after the 16:00 Gary toon dawn street); NEW cast: GRANDMA (grey bun, lilac cardigan) vs YOU (young man, mop hair, orange hoodie)
// craft ladder: quizShow3(), quizCrowd3(), scoreBoard3(), podium3(), diary3(), missedCalls3() in look3.js
const GRAN=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bun',hairc:'#d8d8e2',col:'#f2c9a6',jumper:'#9b6bd8',lashes:1},o));
const YOU=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'mop',hairc:'#2a1a12',col:'#c68a5c',jumper:'#ff7a2f'},o));
const PL=[330,1360],PR=[760,1360];
function stage(t,o={}){quizShow3(t,o);
 scoreBoard3(540,o.sbY||520,.9,{a:o.a==null?9:o.a,b:o.b==null?4:o.b,rows:o.rows,flash:o.flash||0,t});
 if(o.people!==0){
  GRAN(PL[0]+(o.gx||0),1740,1.0,t,Object.assign({mouth:'smile',brow:'up',look:[.3,0]},o.g||{}));
  YOU(PR[0]+(o.yx||0),1740,1.0,t,Object.assign({mouth:'smile',look:[-.3,0]},o.y||{}));}
 if(o.podiums!==0){podium3(PL[0],PL[1],.9,{name:'GRANDMA',col:'#ff5c8a',lit:1,t,buzz:o.bzL||0});podium3(PR[0],PR[1],.9,{name:'YOU',col:'#25c6e8',lit:1,t,buzz:o.bzR||0});}
 quizCrowd3(t,{cheer:o.cheer});}
// A: crane down from the bulb arch to the podiums; grandma slams the buzzer, her score flips 8 -> 9, you sweat
sh(0,(t,r)=>{const k=eio(C(r/3.6));cam(540,lerp(760,1060,k),lerp(1.22,1.0,k),t,.4);
 const bz=r>1.3?C((r-1.3)/.25)*(1-C((r-2.2)/.4)):0;
 stage(t,{a:r>1.45?9:8,b:4,flash:r>1.45?1-C((r-1.45)/.6):0,bzL:bz,
  g:{armR:bz>0?150:60,bendR:-20,mouth:r>1.45?'grin':'smile',eyes:r>1.45?'happy':null,brow:'up'},
  y:{mouth:'wavy',brow:'worried',sweat:1,look:[-.6,-.1],armL:30,armR:30}});
 if(r>1.45)sparkles(330,1200,C((r-1.45)/.9),12,240,'#ffd23f');SHK=(r>1.45&&r<1.65)?6:0;});
// B: tight on the scoreboard; the two rounds tick in (LAB -> young, AT HOME ON TIME -> grandparents), then tilt down to grandma's victory wave
sh(T('f1')-.1,(t,r)=>{const k=eio(C((r-2.1)/1.2));cam(lerp(560,520,eo(C(r/4))),lerp(700,980,k),lerp(1.25,1.02,k),t,.4,lerp(-1.5,0,k));
 stage(t,{a:9,b:4,rows:[['IN THE LAB','R',C((r-.2)/.4)],['AT HOME','L',C((r-1.9)/.4)]],
  g:{armL:r>2.2?160:20,armR:r>2.2?160:40,bendL:-10,bendR:-10,mouth:r>2.2?'grin':'smile',eyes:r>2.2?'happy':null,hop:r>2.2?C((r-2.2)/.5):0},
  y:{mouth:'frown',brow:'sad',look:[-.5,-.3]},cheer:r>2.2});});
// C: over-the-shoulder push-in on grandma: she flips open her pocket diary
sh(T('f2')-.1,(t,r)=>{const k=eio(C(r/3.4));cam(lerp(420,360,k),lerp(1080,1000,k),lerp(1.45,1.7,k),t,.4);
 stage(t,{a:9,b:4,g:{armR:95,bendR:-80,mouth:'smirk',lid:.25,brow:'smug',look:[.1,.35],holdR:(hx,hy)=>diary3(hx+30,hy-90,.85,{open:C((r-.3)/.7),lines:['Thu 9:00','Dentist','Call Ana'],rot:-.08})},
  y:{mouth:'o',look:[-.6,-.1]}});
 label3("Grandma's secret 📒",C((r-.2)/.3),400);});
// D: push-in on YOU: the smug 'I'll remember' (whip from grandma)
sh(T('m1')-.1,(t,r)=>{const k=eio(C(r/2.2));cam(lerp(700,760,k),lerp(1080,1010,k),lerp(1.5,1.75,k),t,.4,lerp(3,0,eo(C(r/.4))));
 stage(t,{a:9,b:4,g:{mouth:'o',brow:'worried',look:[.6,0]},y:{mouth:'smirk',lid:.35,brow:'smug',look:[-.2,-.2],armL:150,bendL:-120,armR:30,tilt:-6,talk:r<1.6?t:0}});
 label3('You 😎',C((r-.15)/.3),400);});
// E: crash: Thursday 11:42, three missed calls slide up; the stage goes red, his score board X
sh(T('f3')-.1,(t,r)=>{const k=eio(C(r/2));cam(lerp(760,700,k),lerp(1060,1100,k),lerp(1.3,1.2,k),t,1.2,Math.sin(t*7)*1.2);
 stage(t,{mood:'lose',a:9,b:4,y:{mouth:'open',brow:'worried',sweat:1,eyes:'wide',armL:150,armR:150,bendL:-150,bendR:-150},g:{mouth:'o',look:[.6,-.1]}});
 X.setTransform(1,0,0,1,0,0);X.fillStyle='rgba(10,5,20,.35)';X.fillRect(0,0,1080,1920);
 missedCalls3(540,1000,1.25,{n:3,name:'Dentist 🦷',p:C((r-.1)/.5)});SHK=(r>.35&&r<.6)?7:0;});
// F: the chat (step 1) over the blurred studio
sh(T('s1')-.1,(t,r)=>{cam(540,lerp(1080,1040,eo(r/4)),1.05,t,.3);stage(t,{a:9,b:4,y:{mouth:'smile'}});X.save();X.setTransform(1,0,0,1,0,0);X.fillStyle='rgba(20,10,40,.55)';X.fillRect(0,0,1080,1920);X.restore();NOFX=1;
 const k=eo(C(r/.5));X.save();X.setTransform(1,0,0,1,0,0);X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1010,1.12,q,{typing:q>2.9&&q<3.4,list:[{a:-1,date:'WED 2 DEC · 18:04'},{a:.2,me:1,text:'Remind me Thursday at 9: call the dentist 🦷',time:'18:04'},{a:3.4,me:0,text:'✅ Got it! Thu 3 Dec · 09:00 🦷',time:'18:04'}]});X.restore();
 steps3(1,C((r-.3)/.3));});
// G: Thursday 09:00 at home (step 2 -> 3): the ping lands, he picks up and calls
sh(T('s2')-.1,(t,r)=>{const k=eio(C(r/2.6));cam(lerp(500,560,k),lerp(1080,1020,k),lerp(1.05,1.2,k),t,.5);
 proom(t,{win:300,plant:860,lamp:0,frame:[820,560],wall:'#fff1d6',wall2:'#f5d9a8'});wclock(560,470,.55,9,0);
 const up=C((r-1.0)/.4);
 YOU(520,1760,.95,t,{armR:lerp(30,150,up),bendR:lerp(-20,-150,up),holdR:(hx,hy)=>{rr(hx-22,hy-44,44,88,10,'#151515',5);rr(hx-16,hy-36,32,70,6,up>0?'#7fe8ff':'#334',0)},mouth:up>.5?(r<2.2?'open':'smile'):'o',talk:up>.5?t:0,brow:'up',look:[.3,-.2],pj:'#5a6fd8',jumper:null});
 notif(338,C(r/.3)*(1-C((r-1.4)/.3)),'Memopai','⏰ 09:00 · Call the dentist 🦷');
 if(r>1.5){steps3(r<2.1?2:3,C((r-1.5)/.3),{labels:['You text Memopai 💬','Thu 9:00: ping! ⏰','You call ✅']});}});
// H: back in the studio (same framing as A): YOU's score flips 4 -> 8, grandma walks over for a high-five, confetti
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/3));cam(540,lerp(1060,1020,k),lerp(1.0,1.08,k),t,.4);
 const w=eio(C((r-.4)/1.2));
 stage(t,{mood:'win',a:9,b:r>.3?8:4,flash:r>.3?1-C((r-.3)/.6):0,gx:w*110,yx:-w*110,cheer:1,
  g:{walk:w<1?t*2:0,armR:w>=1?150:40,bendR:-10,mouth:'grin',eyes:'happy'},
  y:{walk:w<1?t*2:0,armL:w>=1?150:40,bendL:-10,mouth:'grin',eyes:'happy',flip:0}});
 if(w>=1)sparkles(545,860,C((r-1.6)/.8),12,200,'#ffd23f');confetti(r-.3,50);});
// I: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean wide studio, buzzer moment, no label
sh(1000,(t,r)=>{cam(540,900,1.0,2,0);stage(2,{sbY:-3000,a:9,b:4,bzL:.6,g:{armR:150,bendR:-20,mouth:'grin',eyes:'happy'},y:{mouth:'wavy',brow:'worried',sweat:1,look:[-.6,-.1]}});});
