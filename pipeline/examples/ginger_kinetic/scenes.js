// 2026-12-09 08:00 REMINDER OF THE DAY — "'Mum! The gingerbread house is falling down... you forgot the icing again!'"
// look: kinetic type + phone with a look3 cast; NEW cosy cinnamon kitchen at dusk (kitchenIn3 warm + a wooden table), dusk street with a NEW corner shop
// NEW cast: YOU = MUM (long copper hair, fair freckled skin, teal jumper), kid ARLO (dark curls, light-brown skin, red jumper)
// craft ladder (look3): gingerHouse3 (fall / iced / lit), gingerMan3 (hold / run / wave), cornerShop3
const MUM=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'long',hairc:'#b8502a',col:'#f2c9a8',jumper:'#2f8f83',lashes:1},o));
const ARLO=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'curl',hairc:'#2e1c10',col:'#d9a37c',jumper:'#e34b3c'},o));
const SL={labels:['You send a voice note 🎤','17:00: it pings ⏰','Roof on ✅']};
const phoneH=(x,y,s=1)=>{X.save();X.translate(x,y);X.scale(s,s);rr(-34,-62,68,124,14,'#1d1d24',5);rr(-26,-50,52,96,8,'#2fd06e',0);circ(0,-30,9,'#ffffff',0);rr(-18,-12,36,6,3,'#ffffff',0);rr(-18,0,26,6,3,'#ffffff',0);X.restore()};
const bagH=(x,y,s=1)=>{X.save();X.translate(x,y);X.scale(s,s);path(()=>{X.moveTo(-50,0);X.lineTo(50,0);X.lineTo(42,110);X.lineTo(-42,110);X.closePath()},'#e8d3a8',5);line([[-28,0],[-20,-34],[20,-34],[28,0]],6,'#151515');rr(-26,-30,22,46,6,'#ffffff',4);txt('MILK',-15,-6,12,'#3d7be0',0,'900 ');X.restore()};
// kitchen at dusk: window, garland, shelf with jars, wooden table (top y 1330)
function kitchen(t,o={}){kitchenIn3(t,{warm:1});
 // garland of lights across the top of the window
 for(let k=0;k<14;k++){const gx=200+k*52,gy=360+Math.sin(k/13*Math.PI)*40;circ(gx,gy,9,['#ffd23f','#e2453a','#2fa36b','#3d7be0'][k%4],0);X.save();X.globalAlpha=.3+.25*Math.sin(t*4+k);circ(gx,gy,22,['#ffd23f','#e2453a','#2fa36b','#3d7be0'][k%4],0);X.restore()}
 // shelf on the left with jars
 rr(40,820,200,16,6,'#7a5432',4);for(let k=0;k<3;k++){rr(56+k*60,744,46,76,10,['#f4efe6','#ffe0a3','#d8efe0'][k],4)}
 // cooling rack + rolling pin on the right wall shelf
 rr(860,820,190,16,6,'#7a5432',4);ell(950,800,60,16,'#d9b48a',4);
 // steam from a mug on the shelf
 for(let k=0;k<3;k++){X.save();X.globalAlpha=.25*(1-((t*.6+k/3)%1));circ(900+Math.sin(t*2+k)*8,780-((t*.6+k/3)%1)*90,12,'#fff',0);X.restore()}
}
function table(t){X.save();rr(90,1330,900,46,14,'#9a6a3e',6);rr(130,1376,40,500,8,'#7a5432',6);rr(910,1376,40,500,8,'#7a5432',6);X.globalAlpha=.25;rr(110,1336,860,10,5,'#fff',0);X.restore();
 // flour dust + cutter + bowl on the table
 X.save();X.globalAlpha=.6;for(let k=0;k<14;k++)circ(220+rnd(k+70)*120,1322+rnd(k+2)*8,3+rnd(k)*4,'#fff',0);X.restore();
}
// A: falling house (no icing) — gingerbread man runs in and holds the roof
function houseFall(t,r,o={}){kitchen(t);
 const fall=o.fall!=null?o.fall:lerp(.3,.85,eio(C(r/3)));
 MUM(270,1760,.8,t,{armR:150,bendR:-150,armL:30,bendL:-40,holdL:(hx,hy)=>bagH(hx,hy+10,.8),mouth:r<2?'o':'frown',brow:'worried',eyes:r>1.8?'closed':null,look:[.6,.2]});
 ARLO(795,1650,.72,t,{flip:1,armL:150+Math.sin(t*12)*8,bendL:-30,armR:150,bendR:-30,mouth:'open',talk:r<3.4?t:0,brow:'up',eyes:'wide',look:[-.7,.3]});
 table(t);
 gingerHouse3(520,1325,1.04,{t,fall});
 const run=C((r+.6)/.9),gx=lerp(330,600,run);
 gingerMan3(gx+fall*40,1322,.95,{t,run:run<1?t:null,hold:C((r-.1)/.3),sweat:r>.3,look:[0,-1]});}
function houseIced(t,r){kitchen(t);
 const hop=Math.abs(Math.sin(t*6))*C((r-.6)/.3)*28;
 MUM(270,1760-hop*.6,.8,t,{armR:150,bendR:-20,armL:150,bendL:-20,mouth:'grin',eyes:'happy',blush:1,look:[.6,.2]});
 ARLO(795,1650-hop,.72,t,{flip:1,armL:155,bendL:-20,armR:155,bendR:-20,mouth:'grin',eyes:'happy',brow:'up',blush:1});
 table(t);gingerHouse3(520,1325,1.04,{t,iced:1,lit:1});
 gingerMan3(705,1322,.95,{t,wave:1,happy:1,hold:.55});
 X.save();for(let k=0;k<12;k++){const sx=360+rnd(k+11)*360,sy=940+((t*60+rnd(k)*400)%380);X.globalAlpha=.7;circ(sx,sy,3+rnd(k+5)*3,'#fff',0)}X.restore();}
// A: push-in on the collapse
sh(0,(t,r)=>{const k=eio(C((r-.2)/3.2));cam(lerp(540,550,k),lerp(1200,1160,k),lerp(1.1,1.24,k),t,.6);houseFall(t,r);
 label3('No icing. Again 🍪',C((r-.2)/.3),400);});
// B: kinetic date card — today + the two broken promises
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#4a2412',c2:'#d98a4a',words:['ICING','MON','TUE','🍪'],glow:'255,214,160',gy:1000});
 cam(540,lerp(990,950,eo(r/3.8)),lerp(1.06,1.0,eo(r/3.8)),t,.3,lerp(1,-1,eo(C(r/3.8))));
 kinDate(540,600,1.0,r,{wd:'WEDNESDAY',d:'9',m:'DECEMBER'});
 X.setTransform(1,0,0,1,0,0);for(let i=0;i<26;i++){const sx=(rnd(i)*1080+t*20)%1080,sy=(rnd(i+3)*1920+t*(40+rnd(i)*40))%1920;X.globalAlpha=.45+.35*Math.sin(t*4+i);circ(sx,sy,2+rnd(i+1)*4,'#fff3d6',0)}X.globalAlpha=1;
 kinWord("MON: 'I'LL GRAB IT' ❌",540,1000,70,r-.8,{col:'#fff',bg:'#151515',rot:-4,maxW:700});
 if(r>1.9){kinWord("TUE: 'I'LL GRAB IT' ❌",540,1160,70,r-1.9,{col:'#151515',bg:'#ffd23f',rot:3,maxW:700});SHK=(r<2.15)?6:0}});
// C: the chat (step 1): voice note + its words + Memopai's ✅
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#4a2412',c2:'#2f8f83',words:['17:00','🎤','WHATSAPP','🍪'],glow:'200,255,230',gy:1000});
 cam(540,lerp(1000,960,eo(r/4)),lerp(1.04,1.0,eo(r/4)),t,.3);
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1010,1.12,q,{typing:q>2.6&&q<3.1,list:[{a:-1,date:'WED 9 DEC · 07:52'},{a:.2,me:1,voice:1,dur:'0:04',pl:C((q-.3)/1.6),time:'07:52'},{a:1.3,me:1,text:'"Remind me at 5: icing sugar on the way home 🍪"',time:'07:52'},{a:3.1,me:0,text:'✅ Got it! Today · 17:00 🍪 Icing sugar',time:'07:52'}]});X.restore();
 steps3(1,C((r-.3)/.3),SL);});
// D: 17:00 dusk street, tracking pan with Mum, the ping, she turns into the corner shop
sh(T('p1')-.1,(t,r)=>{const u=C(r/1.9),mx=lerp(200,470,eo(u));cam(lerp(380,560,eo(C(r/2.6))),1190,1.08,t,.4);
 const _pb=pblur;pblur=(px,fn)=>fn();xmasStreet3(t,{lit:[1,1,1,1],walker:0});pblur=_pb;
 cornerShop3(720,1500,.95,{t});
 const turn=C((r-2.7)/.4);
 MUM(mx+turn*60,1770,.8,t,{walk:u<1||turn>0&&turn<1?t:null,flip:0,armR:r>1.5&&r<2.9?60:20,bendR:r>1.5&&r<2.9?-70:0,holdR:(hx,hy)=>{if(r>1.5&&r<2.9)phoneH(hx,hy-40,.9)},scarf:1,mouth:r>1.7&&r<2.6?'o':'smile',brow:r>1.7&&r<2.6?'up':null,look:r>2.6?[1,0]:[.4,-.3]});
 const n1=C((r-1.6)/.3)*(1-C((r-3.2)/.25));notif(338,n1,'Memopai',"⏰ 17:00 · Icing sugar 🍪 on the way home");
 if(r>3.3)steps3(2,C((r-3.3)/.3),SL);});
// E: same framing as A — iced, standing, cheering (loop rhyme)
sh(T('p2')-.1,(t,r)=>{const k=eio(C(r/2.2));cam(lerp(550,540,k),lerp(1160,1200,k),lerp(1.24,1.08,k),t,.5);houseIced(t,r);
 X.setTransform(1,0,0,1,0,0);kinWord('ROOF ON ✅',540,1290,80,r-1.0,{col:'#4a1e00',bg:'#ffd23f',rot:-3,maxW:690});
 steps3(3,C((r-.2)/.3),SL);});
// F: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean collapse frame, man holding the roof
sh(1000,(t,r)=>{cam(545,1180,1.14,2,0);houseFall(2,2.4,{fall:.6});});
// STILLS (t>=2000), label-free
sh(2000,(t,r)=>{cam(555,1200,1.2,2,0);houseFall(2,2.4,{fall:.6});});
sh(2001,(t,r)=>{cam(540,1220,1.05,2,0);houseIced(2,2);});
sh(2002,(t,r)=>{cam(540,1150,1.6,2,0);houseIced(2,2);});
sh(2003,(t,r)=>{cam(500,1190,1.1,2,0);const _pb=pblur;pblur=(px,fn)=>fn();xmasStreet3(2,{lit:[1,1,1,1],walker:0});pblur=_pb;cornerShop3(720,1500,.95,{t:2});MUM(420,1770,.8,2,{armR:60,bendR:-70,holdR:(hx,hy)=>phoneH(hx,hy-40,.9),scarf:1,mouth:'o',brow:'up',look:[.4,-.3]});notif(338,1,'Memopai',"⏰ 17:00 · Icing sugar 🍪");});
sh(2004,(t,r)=>{cam(560,1170,1.5,2,0);houseFall(2,2.4,{fall:.6});});
