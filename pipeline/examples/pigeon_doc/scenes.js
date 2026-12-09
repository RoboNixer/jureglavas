// 2026-12-09 10:00 FUN FACT — "Mate... I waited so long, the pigeons think I'm a statue!" (pigeons: ~1,000 pictures; you forgot one coffee)
// EXPERIMENT: SHORT FUN FACT (~30 s, 8 lines, no viewer test) + absurd MOVING frame 1 (pigeons landing on a stood-up friend) + first ADULT-FRIEND line in FUN FACT (no kid).
// craft ladder: look3 pigeonFly3() flying/landing pigeon, streetClock3() town-square clock with live hands, townSquare3() cobbled old-town square (facades, awnings, garland lights, lamps)
const MARKO=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'curl',hairc:'#3a2a1e',col:'#c98c62',jumper:'#2f8f83',beard:1,beardc:'rgba(50,34,24,.9)',seed:2.2},o));
const YOU=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'pixie',hairc:'#d8a24a',col:'#f4d2b4',jumper:'#e2508a',lashes:1,seed:7.7},o));
const LAB=['You text Memopai 💬','10:30: ping ⏰','There first ✅'];
const cup=(x,y)=>{rr(x-22,y-50,44,56,8,'#fffaf0',5);rr(x-24,y-58,48,14,6,'#7a4a2a',4);rr(x-22,y-30,44,14,0,'#c98c62',0)};
// pigeons perched on a standing figure (MARKO at x,feet y,s): spots relative to feet, appear one by one as n grows
const PERCH=[[15,-848,.36],[-125,-572,.32],[125,-572,.32,1],[-185,-440,.28],[185,-440,.28,1],[-75,-835,.3,1],[-20,-560,.28]];
function perched(x,y,s,t,n){for(let i=0;i<PERCH.length;i++){const k=C(n-i);if(k<=0)continue;const p=PERCH[i],px=x+p[0]*s,py=y+p[1]*s;
 if(k<1)pigeonFly3(lerp(px+(p[3]?400:-400),px,eo(k)),lerp(py-500,py,eo(k)),p[2]*s*1.6,{t,flip:p[3]?1:0,land:k,ph:i});
 else pigeon3(px,py,p[2]*s*1.9,{t,flip:p[3]?1:0,peck:Math.max(0,Math.sin(t*3+i*1.7))*.25})}}
function ground(t,n){for(let i=0;i<n;i++){const x=180+i*170+Math.sin(t*.8+i)*30;pigeon3(x,1720+(i%2)*40,.55,{t,flip:i%2,walk:t+i,peck:Math.max(0,Math.sin(t*4+i*2))})}}
function flyers(t,n,y0=500){for(let i=0;i<n;i++){const x=((t*180+i*360)%1500)-200;pigeonFly3(x,y0+i*70+Math.sin(t*2+i)*20,.42,{t,ph:i*1.3})}}
function markoPose(r,t,o={}){return Object.assign({look:[0,-.1],eyes:'open',lid:.45,brow:'flat',mouth:'flat',armR:70,bendR:-60,armL:-70,bendL:60,holdR:(x,y)=>cup(x,y),holdL:(x,y)=>cup(x,y)},o)}
// A: HOOK. tight on Marko's deadpan face + pigeon on his head; pull out: square, clock 13:00, more pigeons land; YOU runs in
sh(0,(t,r)=>{const k=eio(C((r-.2)/2.6));cam(lerp(540,560,k),lerp(820,1150,k),lerp(1.7,1.0,k),t,.4);townSquare3(t,{});
 streetClock3(860,1500,.78,{h:13,m:2+r*.1,sec:(r%60)/60});
 ground(t,4);const MX=480;
 MARKO(MX,1760,1.0,t,markoPose(r,t,{mouth:r<3.7?'open':'flat',talk:r<3.7?t:0,look:r>2.4?[1,0]:[0,-.1]}));
 perched(MX,1760,1.0,t,3+r*1.2);flyers(t,2,420);
 if(r>1.9)YOU(lerp(1150,800,eo(C((r-1.9)/1.3))),1790,.9,t,{flip:1,look:[-1,-.1],eyes:'wide',brow:'worried',mouth:'o',walk:r<3.2?t*1.5:null,sweat:1,armR:140,bendR:-30});
 if(r>2.6)label3('You, 2 hours late 😬',C((r-2.6)/.3));});
// B: time-lapse: clock spins 11:00 -> 13:00, crane down, pigeons pile up one by one on Marko, sun moves
sh(T('f1')-.08,(t,r)=>{const k=eo(C(r/2.9)),hh=11+2*k;cam(lerp(700,560,k),lerp(900,1120,k),lerp(1.25,1.02,k),t,.3,lerp(-5,0,eo(r/.4)));townSquare3(t,{});
 streetClock3(860,1500,.78,{h:hh,m:(hh%1)*60,sec:(r*6)%1});ground(t,3);
 MARKO(480,1760,1.0,t,markoPose(r,t,{look:[0,-.1],eyes:'open',lid:.3+k*.4}));perched(480,1760,1.0,t,k*7);flyers(t,3,380);
 const hs=Math.floor(hh),ms=Math.floor((hh%1)*60);docChip('☕ Coffee at 11:00 · now '+hs+':'+String(ms).padStart(2,'0'),C(r/.3),{y:318});});
// C: documentary: dark lab, pigeon pecks a screen of picture cards that keep changing, counter to 1,000
const PICS=['🌳','🏠','🚗','⛵','🍎','🎈','🌸','🐟','🎸','⚽','🍩','🚲'];
sh(T('b1')-.08,(t,r)=>{const k=eio(C(r/4.4));cam(lerp(540,560,k),lerp(1000,1080,k),lerp(1.25,1.0,k),t,.3,lerp(4,0,eo(r/.5)));docLab(t,{bx:540,spot:1});
 X.save();X.translate(0,110);rr(250,640,580,520,30,'#1d222c',8);rr(275,665,530,470,16,'#0b0e14',0);
 const ph=Math.floor(r*2.4);for(let i=0;i<9;i++){const cx=345+(i%3)*175,cy=730+Math.floor(i/3)*150,sel=(i+ph)%5==0;rr(cx-70,cy-60,140,120,14,sel?'#2bb673':'#2a3140',0);txt(PICS[(i*5+ph*7)%12],cx,cy+4,62,'#fff',0)}
 X.restore();glow(540,1010,420,'120,180,255',.25);
 rr(380,1290,320,40,10,'#5a4030',5);
 pigeon3(lerp(420,470,eo(C(r/1))),1440,1.9,{t,peck:Math.max(0,Math.sin(t*7))*.6*(r>1?1:0),flip:0});
 docChip('🐦 Pigeons · Fagot & Cook, PNAS 2006',C((r-.2)/.4),{y:318});
 if(r>1.4)docCounter(540,515,1000,r-1.4,{dur:2.2,label:'PICTURES REMEMBERED'});});
// D: back on Marko close + pigeons, score pill
sh(T('b2')-.08,(t,r)=>{cam(lerp(500,520,eo(r/1.5)),lerp(1000,960,eo(r/1.5)),lerp(1.12,1.28,eo(r/1.8)),t,.5);townSquare3(t,{});streetClock3(860,1500,.78,{h:13,m:5});
 MARKO(480,1760,1.0,t,markoPose(r,t,{look:[.6,-.1],brow:'up',lid:.5,mouth:'smirk'}));perched(480,1760,1.0,t,7);
 docPill('🐦 1,000 pictures · YOU: 1 coffee ✗',540,560,38,C(r/.25),{bg:'#14203a',col:'#fff'});});
// E: Memopai chat (you text it)
sh(T('s1')-.08,(t,r)=>{NOFX=1;docBg('#1e3b5a','#2f6f8f','#7cc8c0');cam(540,lerp(990,960,eo(r/3)),lerp(.97,1.0,eo(r/3)),t,.3,lerp(2,0,eo(r/1.2)));
 flyers(t,2,300);
 phoneUI(540,1070,1.0,r-.2,{typing:r>3.4&&r<3.9,list:[{a:-1,date:'TODAY 13:10'},{a:1.2,me:1,text:'Saturday 10:30, remind me: coffee with Marko at 11, by the clock ☕',time:'13:10'},{a:3.9,me:0,text:'✅ Got it! Sat · 10:30 · Coffee with Marko at 11 ☕',time:'13:10'}]});
 steps3(1,C((r-.2)/.3),{labels:LAB});});
// F: Saturday morning square, ping 10:30, YOU walks to the clock and waits first (clock 10:52)
sh(T('s2')-.1,(t,r)=>{const k=eio(C(r/3));cam(lerp(420,560,k),lerp(1150,1120,k),lerp(1.2,1.02,k),t,.35);townSquare3(t,{morn:1});
 const late=r>1.6,hh=late?10.87:10.5;streetClock3(860,1500,.78,{h:Math.floor(hh),m:(hh%1)*60});ground(t,2);
 YOU(lerp(220,560,eo(C((r-.3)/1.8))),1780,.95,t,{look:[.3,-.1],eyes:r>.3?'open':'open',brow:'up',mouth:'smile',walk:r<2.1?t*1.3:null,armR:110,bendR:-110,holdR:(x,y)=>{rr(x-26,y-52,52,92,10,'#222',5);rr(x-20,y-46,40,78,6,'#7cc8ff',0)}});
 notif(338,C((r-.05)/.3)*(1-C((r-1.5)/.2)),'Memopai','⏰ 10:30 · Coffee with Marko at 11 ☕');
 if(r>1.6)steps3(2,C((r-1.6)/.3),{labels:LAB});});
// G: payoff: YOU + Marko clink coffees by the clock (10:58); pigeons land on a stranger reading the paper on a bench
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/2.6));cam(lerp(600,540,k),lerp(1100,1140,k),lerp(1.15,1.0,k),t,.3);townSquare3(t,{morn:1});streetClock3(860,1500,.78,{h:10,m:58+r*.3});
 rr(80,1560,300,24,8,'#7a4a2a',5);rr(100,1584,20,120,4,'#3a2a1e',4);rr(340,1584,20,120,4,'#3a2a1e',4);
 sm(230,1720,.62,{t,hair:'bald',col:'#e9c3a0',jumper:'#6f6f8a',beard:1,look:[0,.5],lid:.5,brow:'flat',mouth:'flat',armR:80,bendR:-80,armL:-80,bendL:80,holdR:(x,y)=>{rr(x-120,y-90,160,120,4,'#f4f0e4',5);for(let q=0;q<5;q++)rr(x-108,y-76+q*20,130,6,2,'#9a9488',0)}});
 for(let i=0;i<4;i++){const ld=C((r-.4-i*.35)/.5),pp=[[230,1100],[170,1330],[290,1330],[300,1555]][i];if(ld<=0)continue;if(ld<1)pigeonFly3(lerp(pp[0]-300,pp[0],eo(ld)),lerp(pp[1]-400,pp[1],eo(ld)),.4,{t,land:ld,ph:i});else pigeon3(pp[0],pp[1],.32,{t,flip:i%2})}
 YOU(560,1770,.9,t,{look:[1,-.1],eyes:'happy',brow:'up',mouth:'grin',armR:lerp(60,110,eo(C(r/.6))),bendR:-50,holdR:(x,y)=>cup(x,y)});
 MARKO(800,1770,.9,t,{flip:1,look:[-1,-.1],eyes:'happy',brow:'up',mouth:'grin',armR:lerp(60,110,eo(C(r/.6))),bendR:-50,holdR:(x,y)=>cup(x,y)});
 if(r<1.4)steps3(3,C((r-.1)/.3),{labels:LAB});else docChip('☕ Saturday 10:58 · you were first ✅',C((r-1.4)/.3),{y:318});});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean frame-1 picture, pulled out
sh(1000,(t,r)=>{cam(560,1150,1.0,1.3,0);townSquare3(1.3,{});streetClock3(860,1500,.78,{h:13,m:2});ground(1.3,4);
 MARKO(480,1760,1.0,1.3,markoPose(0,1.3,{look:[1,0]}));perched(480,1760,1.0,1.3,7);
 YOU(800,1790,.9,1.3,{flip:1,look:[-1,-.1],eyes:'wide',brow:'worried',mouth:'o',sweat:1,armR:140,bendR:-30});});
