// 2026-12-08 08:00 REMINDER OF THE DAY — "'Mum! My school shirt's frozen... it's standing up by itself!'"
// look: kinetic type + phone with a look3 cast; NEW frosty BACK GARDEN with a washing line (backGarden3) at dawn vs the same garden at a 16:00 sunset
// NEW cast: YOU = MUM (black bob, warm-brown skin, violet jumper), TOMI (afro, brown skin, green pyjamas), EMA (braids, pink jumper, teen)
// craft ladder: backGarden3 (frosted lawn, washing line with frozen/swaying items, roofs + chimney smoke, frosted tree, fence robin, shed, back door), frozenTee3, frozenJeans3 (walk), peg3, bg3LineY
const MUM=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bob',hairc:'#1f1410',col:'#c98d64',jumper:'#7b4fd6',lashes:1},o));
const TOMI=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'afro',hairc:'#2a1a10',col:'#8a5a3c',pj:'#2fa36b'},o));
const EMA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'braids',hairc:'#2a1a10',col:'#8a5a3c',jumper:'#e2508a',lashes:1},o));
const SL={labels:['You text Memopai 💬','It pings Ema ⏰','Washing in ✅']};
const phoneH=(x,y,s=1)=>{X.save();X.translate(x,y);X.scale(s,s);rr(-34,-62,68,124,14,'#1d1d24',5);rr(-26,-50,52,96,8,'#2fd06e',0);circ(0,-30,9,'#ffffff',0);rr(-18,-12,36,6,3,'#ffffff',0);rr(-18,0,26,6,3,'#ffffff',0);X.restore()};
// frozen morning: shirt stands on the lawn, Tomi knocks on it, Mum at the door with a mug
function morning(t,r,o={}){backGarden3(t,{frost:1,gone:o.gone||['tee']});
 const knock=Math.max(0,Math.sin(t*9))*C((r-1.2)/.2)*(1-C((r-2.6)/.2));
 frozenTee3(540,1235,.95,{frost:1,t,rot:knock*.03});gshadow(540,1470,120,.3);
 MUM(250,1760,.78,t,{armR:60,bendR:-70,holdR:(hx,hy)=>mug3(hx,hy-10,.7,{t}),mouth:r<3.5?'o':'open',brow:'up',eyes:'wide',look:[.6,0]});breath3(300,1020,t,.8,1);
 TOMI(790,1780,.86,t,{flip:1,armL:knock>0?60+knock*40:150,bendL:-60,armR:140,bendR:20,mouth:r<4?'open':'o',talk:r<3.8?t:0,brow:'up',eyes:'wide',look:[-.6,-.2]});breath3(740,1050,t,.9,-1)}
function evening(t,r){backGarden3(t,{frost:1,gone:['sock1','tee','towel','jeans','sock2'],doorOpen:1});
 laundryBasket3(560,1720,.8,{fresh:1,t});
 MUM(250,1760,.78,t,{armR:60,bendR:-70,holdR:(hx,hy)=>mug3(hx,hy-10,.7,{t}),mouth:'smile',eyes:'happy',look:[.6,0]});
 const hop=Math.abs(Math.sin(t*6))*C((r-1)/.3)*30;
 TOMI(800,1780-hop,.86,t,{flip:1,pj:0,jumper:'#f4f4f8',armL:30,bendL:-110,armR:30,bendR:-110,mouth:'grin',eyes:'happy',brow:'up',blush:1});}
// A: tight on the standing frozen shirt + Tomi knocking -> pull out to the whole frosted line
sh(0,(t,r)=>{const k=eio(C((r-.4)/2.8));cam(lerp(640,540,k),lerp(1230,1180,k),lerp(1.38,1.0,k),t,.6);morning(t,r);
 label3('Out since yesterday 🥶',C((r-.6)/.3),400);});
// B: kinetic date card
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#1d3a5c',c2:'#7fb4e0',words:['FROST','TUESDAY','-3°','🧺'],glow:'210,235,255',gy:1000});
 cam(540,lerp(990,950,eo(r/3.8)),lerp(1.06,1.0,eo(r/3.8)),t,.3,lerp(1,-1,eo(C(r/3.8))));
 kinDate(540,600,1.0,r,{wd:'TUESDAY',d:'8',m:'DECEMBER'});
 X.setTransform(1,0,0,1,0,0);for(let i=0;i<34;i++){const sx=(rnd(i)*1080+t*20)%1080,sy=(rnd(i+3)*1920+t*(40+rnd(i)*40))%1920;X.globalAlpha=.5+.4*Math.sin(t*4+i);circ(sx,sy,2+rnd(i+1)*4,'#ffffff',0)}X.globalAlpha=1;
 kinWord('OUT: YESTERDAY 9:00 🧺',540,1000,72,r-1.0,{col:'#fff',bg:'#151515',rot:-4,maxW:700});
 if(r>2.4){kinWord('NIGHT: -3° 🥶',540,1160,84,r-2.4,{col:'#151515',bg:'#bfe6ff',rot:3,maxW:690});SHK=(r<2.65)?6:0}});
// C: the frozen jeans hop-walk across the lawn to the gate, Tomi runs after them (tracking pan)
sh(T('j1')-.1,(t,r)=>{const u=C(r/2.4),jx=lerp(420,760,u);cam(lerp(470,620,eo(u)),1200,1.1,t,.5);
 backGarden3(t,{frost:1,gone:['tee','jeans']});
 frozenJeans3(jx,1170,.95,{walk:t,frost:1});gshadow(jx,1480,90,.3);
 TOMI(jx-230,1780,.86,t,{walk:t,armL:120+Math.sin(t*9)*30,armR:60-Math.sin(t*9)*30,mouth:'open',brow:'worried',sweat:1,look:[.6,0]});
 X.setTransform(1,0,0,1,0,0);kinWord('OFF TO SCHOOL 🚶',540,1250,72,r-.5,{col:'#fff',bg:'#3d63a8',rot:-3,maxW:600});});
// D: the chat (step 1) -> s2: 'AT 4: IN A MEETING' -> 'MEMOPAI → EMA'
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#1d3a5c',c2:'#e9935a',words:['16:00','EMA','WHATSAPP','🧺'],glow:'255,210,150',gy:1000});
 cam(540,lerp(1000,960,eo(r/3)),lerp(1.04,1.0,eo(r/3)),t,.3);const r2=r-(T('s2')-T('s1'));
 const k=eo(C(r/.5)),out=r2>0?eo(C(r2/.4)):0;X.save();X.translate(0,(1-k)*900+out*1400);X.scale(1,1);const q=r-.2;
 phoneUI(540,1010,1.12-out*.25,q,{typing:q>2.3&&q<2.8,list:[{a:-1,date:'TUE 8 DEC · 07:50'},{a:.2,me:1,text:'At 4 PM, remind Ema: bring the washing in 🧺',time:'07:50'},{a:2.8,me:0,text:"✅ Got it! I'll remind Ema · today 16:00 🧺",time:'07:50'}]});X.restore();
 if(r2>0){X.setTransform(1,0,0,1,0,0);kinWord('YOU AT 4: MEETING 💼',540,860,70,r2-.3,{col:'#fff',bg:'#151515',rot:-3,maxW:700});
  kinWord('MEMOPAI → EMA 📲',540,1060,70,r2-1.4,{col:'#151515',bg:'#7fe0a0',rot:3,maxW:700});}
 if(r2<0)steps3(1,C((r-.3)/.3),SL);});
// E: 16:00 sunset: Ema at the back door taps Accept, the ping lands, she takes the washing in
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/5));cam(lerp(380,560,k),lerp(1180,1150,k),lerp(1.25,1.05,k),t,.4);
 const take=C((r-3.1)/1.8);const gone=[];if(take>.1)gone.push('sock2');if(take>.3)gone.push('jeans');if(take>.5)gone.push('towel');if(take>.7)gone.push('tee');if(take>.9)gone.push('sock1');
 backGarden3(t,{frost:0,dusk:1,gone,doorOpen:1});
 laundryBasket3(560,1720,.8,{fresh:C((take-.3)/.7),t});
 const walk=C((r-2.7)/.6),ex=lerp(250,440,walk);
 EMA(ex,1770,.84,t,{walk:walk>0&&walk<1?t:null,armR:r<2.6?60:150+Math.sin(t*5)*12,bendR:r<2.6?-70:-30,armL:r<2.6?40:150-Math.sin(t*5)*12,bendL:-30,
  holdR:(hx,hy)=>{if(r<2.6)phoneH(hx,hy-40,.9)},holdL:(hx,hy)=>{if(r<1.9)acceptPhone3(hx+250,hy-130,.62,{p:C((r-.5)/.3),name:'Ema',what:'🧺 Washing in'})},
  mouth:r>2.2&&r<2.8?'o':'smile',brow:r>2.2&&r<2.8?'up':null,look:[.5,-.4]});
 const n1=C((r-2.0)/.3)*(1-C((r-3.4)/.25));notif(338,n1,'Memopai',"⏰ 16:00 · Bring the washing in 🧺 (from Mum)");
 if(r>3.5)steps3(2,C((r-3.5)/.3),SL);});
// F: same framing as A, next morning, frosty again but the line is empty: Tomi in his soft shirt, basket with folded jeans
sh(T('p2')-.1,(t,r)=>{const k=eio(C(r/2.6));cam(lerp(560,540,k),lerp(1240,1180,k),lerp(1.3,1.0,k),t,.5);evening(t,r);
 X.setTransform(1,0,0,1,0,0);kinWord('STILL SOFT ✅',540,1290,80,r-1.3,{col:'#4a1e00',bg:'#ffd23f',rot:-3,maxW:690});
 steps3(3,C((r-.2)/.3),SL);});
// G: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean frozen garden wide with the standing shirt
sh(1000,(t,r)=>{cam(560,1190,1.08,2,0);morning(2,1.0);});
// STILLS (t>=2000), label-free
sh(2000,(t,r)=>{cam(560,1220,1.3,2,0);morning(2,1.0);});
sh(2001,(t,r)=>{cam(540,1180,1.05,2,0);evening(2,2);});
sh(2002,(t,r)=>{cam(560,1200,1.15,2,0);backGarden3(2,{frost:1,gone:['tee','jeans']});frozenJeans3(620,1170,.95,{walk:2.1,frost:1});TOMI(330,1780,.86,2,{walk:2.1,mouth:'open',brow:'worried',sweat:1,look:[.6,0]});});
sh(2003,(t,r)=>{cam(520,1160,1.12,2,0);backGarden3(2,{frost:0,dusk:1,gone:['sock2','jeans'],doorOpen:1});laundryBasket3(560,1720,.8,{fresh:.5,t:2});EMA(420,1770,.84,2,{armR:150,bendR:-30,armL:150,bendL:-30,mouth:'smile',look:[.5,-.4]});});
sh(2004,(t,r)=>{cam(540,1180,1.05,2,0);backGarden3(2,{frost:1,gone:['tee']});frozenTee3(540,1235,.95,{frost:1,t:2});gshadow(540,1470,120,.3);});
sh(2005,(t,r)=>{cam(330,1080,1.7,2,0);backGarden3(2,{frost:0,dusk:1,doorOpen:1});EMA(300,1770,.84,2,{armR:60,bendR:-70,holdR:(hx,hy)=>phoneH(hx,hy-40,.9),mouth:'o',brow:'up',look:[.5,-.4]});notif(338,1,'Memopai',"⏰ 16:00 · Bring the washing in 🧺");});
sh(2006,(t,r)=>{cam(720,1150,1.6,2,0);evening(2,2);});
