// 2026-12-10 08:00 REMINDER OF THE DAY — "'Dad! Our trampoline's rolling down the street... again!'"
// look: kinetic type + phone with a look3 cast; NEW colour mood = windy blue-sky morning street + gusty dusk/morning back garden (after yesterday's cinnamon kitchen)
// NEW cast: YOU = DAD (dark curls + beard, brown skin, forest-green jumper), son LUKA (afro, light-brown skin, sky-blue pyjamas / red hoodie)
// craft ladder (look3): trampoline3 (tumble / net / anchor straps / mat dip), windFX3 (wind streaks + spinning leaves)
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'curl',hairc:'#1a1a1a',beard:1,beardc:'#1a1a1a',col:'#8d5a3b',jumper:'#3f7d5a'},o));
const LUKA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'afro',hairc:'#1a1209',col:'#a8714d',pj:'#6fb3e8'},o));
const SL={labels:['You text Memopai 💬','16:00: it pings Luka ⏰','Still here ✅']};
const GONE=['sock1','tee','towel','jeans','sock2'];
const phoneH=(x,y,s=1)=>{X.save();X.translate(x,y);X.scale(s,s);rr(-34,-62,68,124,14,'#1d1d24',5);rr(-26,-50,52,96,8,'#2fd06e',0);circ(0,-30,9,'#ffffff',0);rr(-18,-12,36,6,3,'#ffffff',0);rr(-18,0,26,6,3,'#ffffff',0);X.restore()};
const mugH=(x,y,s=1,t=0)=>{X.save();X.translate(x,y);X.scale(s,s);rr(-26,-40,52,60,10,'#f4efe6',5);X.lineWidth=7;X.strokeStyle='#151515';X.beginPath();X.arc(30,-12,14,-1.4,1.4);X.stroke();for(let k=0;k<2;k++){X.save();X.globalAlpha=.4*(1-((t*.7+k/2)%1));circ(Math.sin(t*2+k)*6,-56-((t*.7+k/2)%1)*60,10,'#fff',0);X.restore()}X.restore()};
// A: the trampoline tumbles down a windy morning street, the camera chases it
function street(t,r,o={}){const _pb=pblur;pblur=(px,fn)=>fn();xmasStreet3(t,{day:1,lit:[0,0,0,0],walker:0,lampX:-300});pblur=_pb;
 // swaying hedge along the lawn edge
 for(let k=0;k<9;k++){const hx=-100+k*170,sw=Math.sin(t*3+k)*6;ell(hx+sw,1600,110,46,'#4f8f4a',5)}
 const u=o.u!=null?o.u:C(r/4.3),tx=lerp(400,1120,u),th=u*9.5,gy=1600,hop=Math.abs(Math.sin(u*Math.PI*5))*60;
 // Dad chasing on the pavement, behind
 const dx=Math.max(470,tx-330);
 if(o.dad!==0)DAD(o.dadX??dx,1575,.56,t,{walk:t*1.6,armR:120,bendR:-20,armL:110,bendL:-30,mouth:'open',brow:'worried',sweat:1,look:[1,0]});
 trampoline3(tx,gy-185-hop-Math.abs(Math.sin(th))*130,.95,{t,roll:th});
 // Luka at the front of the lawn in pyjamas, pointing after it
 const lb=Math.abs(Math.sin(t*7))*14;
 LUKA(250,1810-lb,.7,t,{flip:0,armR:100+Math.sin(t*10)*6,bendR:0,armL:150,bendL:-40,mouth:'open',talk:o.talk!=null?o.talk:(r<3.9?t:0),brow:'up',eyes:'wide',look:[1,-.2]});
 windFX3(t,1,{y0:300,y1:1650});}
sh(0,(t,r)=>{const u=C(r/4.3);cam(lerp(480,620,eo(u)),lerp(1260,1230,u),lerp(1.08,1.02,u),t,.8);street(t,r);
 label3('Tied down? Nope 🌬️',C((r-.3)/.3),400);});
// B: kinetic date card — last week's promise vs tonight's wind
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#173452',c2:'#5fa8d8',words:['WIND','LATER','🌬️','THU'],glow:'200,230,255',gy:1000});
 cam(540,lerp(990,950,eo(r/3.6)),lerp(1.06,1.0,eo(r/3.6)),t,.3,lerp(1,-1,eo(C(r/3.6))));
 kinDate(540,600,1.0,r,{wd:'THURSDAY',d:'10',m:'DECEMBER'});
 kinWord("LAST WEEK: 'LATER' ❌",540,1000,70,r-.6,{col:'#fff',bg:'#151515',rot:-4,maxW:700});
 if(r>2.0){kinWord('TONIGHT: WINDY AGAIN 🌬️',540,1160,66,r-2.0,{col:'#151515',bg:'#ffd23f',rot:3,maxW:700});SHK=(r<2.25)?6:0}
 windFX3(t,.6,{leaves:8,y0:300,y1:1600});});
// C: the chat (step 1): Dad texts Memopai to remind Luka, ✅, Luka accepts
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#173452',c2:'#3f7d5a',words:['16:00','💬','WHATSAPP','🌬️'],glow:'200,255,230',gy:1000});
 cam(540,lerp(1000,960,eo(r/4.6)),lerp(1.04,1.0,eo(r/4.6)),t,.3);
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1010,1.12,q,{typing:q>1.6&&q<2.1,list:[{a:-1,date:'THU 10 DEC · 07:40'},{a:.25,me:1,text:'"At 4, remind Luka: tie the trampoline down, wind tonight 🌬️"',time:'07:40'},{a:2.1,me:0,text:"✅ Got it! I'll remind Luka today at 16:00 🌬️",time:'07:40'},{a:3.3,me:0,text:'Luka tapped Accept ✅',time:'07:41'}]});X.restore();
 steps3(1,C((r-.3)/.3),SL);});
// D: 16:00 gusty dusk garden — the ping on Luka's phone, he straps it down
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/3.6));cam(lerp(520,560,k),lerp(1210,1250,k),lerp(1.0,1.1,k),t,.5);
 backGarden3(t,{frost:0,dusk:.6,gone:GONE});
 const tie=C((r-1.9)/1.5);
 trampoline3(600,1600,.82,{t,tied:tie});
 const ph=r<1.85,lx=lerp(300,330,C((r-1.8)/.4));
 LUKA(lx,1790,.76,t,{pj:0,jumper:'#e8483b',armR:ph?60:30+Math.sin(t*8)*10*tie,bendR:ph?-70:-10,armL:ph?20:40,bendL:ph?0:-20,holdR:(hx,hy)=>{if(ph)phoneH(hx,hy-40,.9)},mouth:ph?(r>.6?'o':'smile'):'smirk',brow:ph&&r>.6?'up':null,look:ph?[.4,-.4]:[1,.4],lean:ph?0:8});
 windFX3(t,.45,{leaves:8});
 const n1=C((r-.4)/.3)*(1-C((r-1.8)/.25));notif(338,n1,'Memopai','⏰ 16:00 · Tie the trampoline down 🌬️ (from Dad)');
 if(r>1.9)steps3(2,C((r-1.9)/.3),SL);});
// E: next morning, full gale — trampoline strapped down, Luka bouncing sky-high, Dad at the back door with a mug (payoff = frame 1 reversed)
function bounce(t,r,o={}){backGarden3(t,{frost:0,dusk:0,gone:GONE,doorOpen:1});
 const ph=(t*1.6)%1,hb=Math.sin(ph*Math.PI),air=hb*210,dip=ph<.12||ph>.88?1-Math.min(ph,1-ph)/.12:0;
 DAD(255,1520,.6,t,{armR:70,bendR:-90,holdR:(hx,hy)=>mugH(hx,hy-20,.8,t),armL:20,mouth:'grin',eyes:'happy',look:[1,-.4]});
 trampoline3(600,1600,.82,{t,tied:1,dip});
 LUKA(600,1462-air,.56,t,{armR:155+hb*15,bendR:-15,armL:155+hb*15,bendL:-15,legL:hb*20,legR:-hb*20,mouth:'grin',eyes:hb>.5?'happy':null,blush:1,look:[0,-.3]});
 windFX3(t,1,{y0:300,y1:1650});}
sh(T('p2')-.1,(t,r)=>{const k=eio(C(r/3.8));cam(lerp(560,560,k),lerp(1250,1170,k),lerp(1.12,1.0,k),t,.6);bounce(t,r);
 steps3(3,C((r-.3)/.3),SL);});
// F: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean tumbling frame, trampoline mid-air in the centre
sh(1000,(t,r)=>{cam(590,1150,1.05,2,0);street(2.3,2.0,{u:.38,talk:0,dad:0});});
// STILLS (t>=2000), label-free
sh(2000,(t,r)=>{cam(540,1250,1.05,2,0);street(2.3,2.0,{u:.38,talk:0,dad:0});});
sh(2001,(t,r)=>{cam(560,1200,1.04,2,0);bounce(2.15,2);});
sh(2002,(t,r)=>{cam(560,1250,1.1,2,0);backGarden3(2,{frost:0,dusk:.6,gone:GONE});trampoline3(600,1600,.82,{t:2,tied:.5});LUKA(330,1790,.76,2,{pj:0,jumper:'#e8483b',armR:30,bendR:-10,armL:40,bendL:-20,mouth:'smirk',look:[1,.4],lean:8});windFX3(2,.45,{leaves:8});});
sh(2003,(t,r)=>{cam(580,1180,1.5,2,0);bounce(2.15,2);});
sh(2004,(t,r)=>{cam(540,1250,1.5,2,0);street(2.3,2.0,{u:.45,talk:0,dad:0});});
