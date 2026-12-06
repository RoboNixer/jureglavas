// 2026-12-06 13:00 WHAT IS MEMOPAI — "Do I need another app?" Christmas photo ruined by an untrimmed fluff-cloud dog
// look3 + kinetic; rose Christmas lounge (day) + plum kinetic + Monday dawn; NEW cast MUM (red bun, olive skin, round glasses, red Xmas knit) + ZARA (brown skin, braids, green Xmas knit) + MAX the poodle
// craft ladder: fluffDog3 (fluff 1..0), selfTimer3 (viewfinder + 3..2..1 + flash), appPhone3 (generic reminder-app grid with ticking badges)
const MUM=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bun',hairc:'#b3362b',col:'#ecc39c',lashes:1,glass:1,jumper:'#c8323a',xmas:1},o));
const ZARA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'braids',hairc:'#1d1410',col:'#8a5534',lashes:1,jumper:'#2f8a4a',xmas:1,lights:1},o));
const SL={labels:['You text Memopai 💬','9:00: ping! ⏰','Booked ✅']};
// the Christmas photo set: f = fluff (1 = cloud, 0 = trimmed)
function photoSet(t,r,o={}){const f=o.f==null?1:o.f,ok=f<.5;
 lounge3(t,{tree:1,lampOn:1,cal:0,sofa:1});
 rr(400,1640,290,80,30,'#c8323a',6);rr(400,1640,290,26,13,'#e8555c',0);fluffDog3(545,1645,.76,{t,fluff:f,wag:ok?1:0,hat:1});
 MUM(275,1790,.86,t,{armR:ok?150:40,bendR:ok?-20:-30,armL:ok?40:20,mouth:ok?'grin':'o',eyes:ok?'happy':null,brow:ok?'up':'worried',look:[.6,-.1],sweat:ok?0:1});
 const j=ok?Math.abs(Math.sin(t*6))*40:0;
 ZARA(812,1790-j,.74,t,{flip:1,armR:ok?165:135,bendR:ok?-10:-15,armL:ok?160:30,mouth:ok?'grin':(o.talk?'open':'frown'),talk:o.talk?t:0,eyes:ok?'happy':null,brow:ok?'up':'angry',look:[-.7,0]});}
// A: through the self-timer: 3..2..1, FLASH, then the camera pulls out: the dog is a fluff cloud
sh(0,(t,r)=>{const k=eio(C((r-.3)/2.6));cam(lerp(560,540,k),lerp(1400,1230,k),lerp(1.6,1.08,k),t,.5);
 photoSet(t,r,{talk:r<4.4});
 selfTimer3(r<1.5?C(r/1.5)*.999:1+(r-1.5),{});
 if(r>2.6)label3('Christmas photo 📸',C((r-2.6)/.3),400);});
// B: kinetic: Mum's phone with five reminder apps, badges ticking; 'Need a 6th app?' -> NO
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#3a1730',c2:'#8a2e4f',words:['APPS','5','REMINDERS','🔔'],glow:'255,160,200',gy:1000});
 cam(540,lerp(1000,960,eo(r/4)),lerp(1.05,1.0,eo(r/4)),t,.3,lerp(-1,1,eo(C(r/4))));
 const sk=r>3.4?C((r-3.4)/.2)*(1-C((r-3.8)/.3)):0;appPhone3(540,860,.85,{t,n:5,badges:1,p:C((r-.1)/1.6),shake:sk});
 X.setTransform(1,0,0,1,0,0);
 if(r<2.9)kinWord('5 REMINDER APPS 📲',540,1340,70,r-.6,{col:'#fff',bg:'#151515',rot:-3,maxW:690});
 else if(r<3.6)kinWord('STILL NO GROOMER ✂️',540,1340,70,r-2.9,{col:'#151515',bg:'#ffd23f',rot:3,maxW:690});
 if(r>2.0)qBubble3('Need a 6th app? 📲',C((r-2.0)/.3)*(1-C((r-3.6)/.2)),{y:380});
 if(r>3.6){kinWord('NO ✓',540,1340,120,r-3.6,{col:'#08301a',bg:'#25d366',rot:-4,maxW:600});SHK=(r<3.85)?7:0}});
// C: what it is: Memo hops onto the sofa arm, Mum holds up her phone with the WhatsApp chat list
sh(T('q1')-.1,(t,r)=>{const k=eio(C(r/4.5));cam(lerp(620,540,k),lerp(1150,1200,k),lerp(1.25,1.1,k),t,.4);
 lounge3(t,{tree:1,lampOn:1,cal:0,sofa:1});
 fluffDog3(240,1700,.62,{t,fluff:1,hat:1});
 MUM(470,1790,.88,t,{armR:120,bendR:-55,mouth:r>1.2?'smile':'o',brow:'up',look:[.5,-.3],holdR:(hx,hy)=>{X.save();X.translate(hx+10,hy-70);X.rotate(.12);rr(-62,-110,124,220,18,'#151515',0);rr(-54,-100,108,200,12,'#ece5dd',0);rr(-54,-100,108,34,12,'#075e54',0);
   for(let i=0;i<3;i++){circ(-30,-40+i*52,16,i==0?'#25d366':'#c9c2b8',0);rr(-8,-48+i*52,52,8,4,'#7a7a7a',0);rr(-8,-34+i*52,36,6,3,'#b0b0b0',0)}X.restore()}});
 const hop=C((r-.5)/.8);memo(735,1520,.85,{t,hop,wave:r>1.4?1:0,glow:1});
 if(r>1.3)glow(735,1250,260,'90,230,150',.3*C((r-1.3)/.4));
 label3('Lives in WhatsApp 💬',C((r-.6)/.3),400);});
// D: the chat (step 1)
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#3a1730',c2:'#1f8a6a',words:['WHATSAPP','09:00','NO APP','✂️'],glow:'140,255,210',gy:1000});
 cam(540,lerp(1000,960,eo(r/3.4)),lerp(1.04,1.0,eo(r/3.4)),t,.3);
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1010,1.12,q,{typing:q>2.4&&q<2.9,list:[{a:-1,date:'SUN 6 DEC · 13:02'},{a:.2,me:1,text:"Remind me tomorrow at 9: book Max's groomer ✂️",time:'13:02'},{a:2.9,me:0,text:'✅ Got it! Mon 7 Dec · 09:00 ✂️',time:'13:02'}]});X.restore();
 steps3(1,C((r-.3)/.3),SL);});
// E: Monday 9:00: the ping, Mum calls the groomer: BOOKED
sh(T('s2')-.1,(t,r)=>{const k=eio(C(r/2.6));cam(lerp(480,540,k),lerp(1180,1200,k),lerp(1.22,1.12,k),t,.4);
 lounge3(t,{tree:1,lampOn:0,cal:0,sofa:1,dawn:1});
 fluffDog3(760,1700,.66,{t,fluff:1,hat:0});
 const call=r>1.1;MUM(430,1790,.9,t,{armR:call?150:110,bendR:call?-150:-60,mouth:call?'grin':'o',talk:call?t:0,brow:'up',look:[.3,-.2],eyes:r>1.8?'happy':null,
  holdR:(hx,hy)=>{if(!call){X.save();X.translate(hx+10,hy-70);rr(-50,-90,100,180,16,'#151515',0);rr(-43,-82,86,164,10,'#25d366',0);X.restore()}else{rr(hx-18,hy-60,36,70,10,'#151515',0)}},armL:40});
 notif(338,C((r-.15)/.3)*(1-C((r-1.3)/.3)),'Memopai',"⏰ 09:00 · Book Max's groomer ✂️");
 if(r>1.3){steps3(r<1.8?2:3,C((r-1.3)/.3),SL)}
 if(r>1.5){X.setTransform(1,0,0,1,0,0);kinWord('BOOKED ✅',540,1240,84,r-1.5,{col:'#08301a',bg:'#25d366',rot:-3,maxW:600})}});
// F: one week later, same photo framing as A: Max has a face; flash
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/2.2));cam(lerp(545,540,k),lerp(1330,1230,k),lerp(1.32,1.08,k),t,.5);
 photoSet(t,r,{f:0});
 if(r>.1)selfTimer3(r<1.1?C((r-.1)/1.0)*.999:1+(r-1.1));
 if(r>1.6){X.setTransform(1,0,0,1,0,0);kinWord('MAX HAS A FACE ✅',540,520,74,r-1.6,{col:'#151515',bg:'#ffd23f',rot:-3,maxW:690})}});
// G: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean wide of the fluff-cloud photo
sh(1000,(t,r)=>{cam(540,1230,1.08,2,0);photoSet(2,5);});
// STILLS (t>=2000), label-free
sh(2000,(t,r)=>{cam(540,1000,1.15,2,0);photoSet(2,5);});
sh(2001,(t,r)=>{cam(540,1000,1.15,2,0);photoSet(2,5,{f:0});});
sh(2002,(t,r)=>{cam(540,1200,1.1,2,0);lounge3(2,{tree:1,lampOn:1,cal:0,sofa:1});fluffDog3(240,1700,.62,{t:2,fluff:1,hat:1});MUM(470,1790,.88,2,{armR:120,bendR:-55,mouth:'smile',brow:'up'});memo(735,1520,.85,{t:2,wave:1,glow:1});});
