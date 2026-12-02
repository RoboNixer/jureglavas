// 2026-12-02 22:00 REMINDER FOR TOMORROW — "'Dad! The bell rings in ten minutes... and our car's an ice cube!'"
// look: kinetic type + phone with a look3 cast; NEW frosty blue-hour DRIVEWAY exterior (after the 20:00 3D glowing town at night)
// NEW cast: DAD = grey-streaked short 'spike' hair, stubble, deep-brown skin, mustard puffer; kid ZARA = puffs, in the back seat
// craft ladder: frostDrive3(), frostCar3() (ice sheet, wiped peephole, scrape wipe), loyaltyCard3(), scraper3(), thermo3() in look3.js
const GY=1700;
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'spike',hairc:'#3a3a3a',beard:1,beardc:'rgba(40,30,25,.55)',col:'#8a5a3c',puffer:'#e0a21f'},o));
const KID={hairc:'#1d1410'};
function car(t,o={}){frostCar3(o.x||640,GY,1.15,Object.assign({t,flip:1,col:'#d8452f',col2:'#a93322'},o));}
// A: tight on the kid's wiped peephole in the iced back window, pull out: dad scraping with a loyalty card at 08:05
function scrapeScene(t,r,o={}){frostDrive3(t,{dawn:o.dawn||0,gy:GY});
 car(t,{ice:1,smiley:1,clear:o.clear||0,kid:Object.assign({mouth:o.kidTalk&&Math.sin(t*14)>0?'o':null,wide:1},KID)});
 const sw=Math.sin(t*9);
 DAD(300,GY+30,.9,t,{armR:lerp(105,135,(sw+1)/2),bendR:-20,armL:30,mouth:'o',brow:'worried',sweat:1,look:[.7,-.2],
  holdR:(hx,hy)=>loyaltyCard3(hx+16,hy-6,.75,{rot:-.5+sw*.2})});
 breath3(370,GY+30-800*.9+40,t,1,1);}
sh(0,(t,r)=>{const k=eio(C(r/2.8));cam(lerp(790,500,k),lerp(1330,1270,k),lerp(2.3,1.05,k),t,.5);
 scrapeScene(t,r,{kidTalk:r<4.2});label3('Your kid, tomorrow 08:05 🥶',C((r-.4)/.3),400);});
// B: icy forecast board: the date, the thermometer drops, TONIGHT -3°C
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#0f2347',c2:'#5fa8e8',words:['TONIGHT','-3°C','FROST','❄️'],glow:'170,220,255',gy:1000});
 cam(540,lerp(980,940,eo(r/3)),lerp(1.06,1.0,eo(r/3)),t,.3,lerp(1,-1,eo(C(r/3))));
 kinDate(540,620,1.0,r,{wd:'THURSDAY',d:'3',m:'DECEMBER'});
 X.setTransform(1,0,0,1,0,0);psnow(t,.7,60);
 const ent=eo(C((r-.5)/.5));if(ent>0){X.save();X.globalAlpha=ent;thermo3(540,1140+(1-ent)*400,.8,{v:lerp(.7,.12,eio(C((r-.8)/1.4)))});X.restore()}
 kinWord('TONIGHT: -3°C ❄️',540,1430,84,r-1.6,{col:'#0f2347',bg:'#ffffff',rot:-4,maxW:690});
 SHK=(r>1.6&&r<1.85)?7:0;});
// C: close on the card vs the ice: a 2 cm clean stripe... then the card snaps
sh(T('j1')-.1,(t,r)=>{const snap=r>2.5;cam(lerp(380,420,eo(r/3.5)),lerp(1220,1250,eo(r/3.5)),lerp(1.5,1.75,eo(r/3.5)),t,1.2,Math.sin(t*7)*.8);
 frostDrive3(t,{dawn:0,gy:GY});car(t,{ice:1,smiley:1,clear:lerp(0,.06,C(r/2.5)),kid:Object.assign({mouth:null},KID)});
 const sw=Math.sin(t*12);
 DAD(300,GY+30,.9,t,{armR:snap?100:lerp(105,135,(sw+1)/2),bendR:-20,armL:30,mouth:snap?'open':'frown',brow:snap?'up':'angry',sweat:1,look:[.7,-.2],eyes:snap?'wide':null,
  holdR:(hx,hy)=>{if(!snap)loyaltyCard3(hx+16,hy-6,.75,{rot:-.5+sw*.2});else{const q=C((r-2.5)/.6);X.save();X.translate(hx+16,hy-6);X.rotate(-.5);
   X.save();X.beginPath();X.rect(-70,-50,70,100);X.clip();loyaltyCard3(-q*40,q*20,.75,{rot:-q*.8});X.restore();
   X.save();X.beginPath();X.rect(0,-50,80,100);X.clip();loyaltyCard3(q*90,q*160,.75,{rot:q*2});X.restore();X.restore();}}});
 breath3(370,GY+30-800*.9+40,t,1,1);
 X.setTransform(1,0,0,1,0,0);kinWord('20 MINUTES 🙃',540,1300,86,r-1.2,{col:'#fff',bg:'#151515',rot:-4,maxW:690});
 if(snap)SHK=(r<2.75)?9:0;});
// D: the chat tonight (step 1)
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#10223f',c2:'#1f8a7a',words:['TONIGHT','07:30','ONE MESSAGE','WHATSAPP'],glow:'140,255,210',gy:1000});
 cam(540,lerp(1000,960,eo(r/3)),lerp(1.04,1.0,eo(r/3)),t,.3);
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1010,1.12,q,{typing:q>2.6&&q<3.1,list:[{a:-1,date:'WED 2 DEC · 21:58'},{a:.2,me:1,text:'Tomorrow at 7:30, remind me: scrape the car ❄️🚗',time:'21:58'},{a:3.1,me:0,text:'✅ Got it! Tomorrow · 07:30 ❄️',time:'21:58'}]});X.restore();
 steps3(1,C((r-.3)/.3));});
// E: 07:30 (step 2): ping, coffee on the roof, real scraper, the ice wipes off fast
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/3.4));cam(lerp(440,500,k),lerp(1250,1260,k),lerp(1.3,1.1,k),t,.5);
 frostDrive3(t,{dawn:.45,gy:GY});
 const cl=eio(C((r-1.0)/1.8));
 car(t,{ice:1-C((r-2.6)/.6),smiley:0,clear:cl,kid:null});
 mug3(560,GY-492*1.15-30,.8,{t});
 const sw=Math.sin(t*6);
 DAD(300,GY+30,.9,t,{armR:r>1?lerp(100,140,(sw+1)/2):60,bendR:-20,armL:30,mouth:r>1.2?'smile':'o',brow:'up',look:[.7,-.2],
  holdR:(hx,hy)=>scraper3(hx+16,hy-10,.7,{rot:-1.2+sw*.15})});
 breath3(370,GY+30-800*.9+40,t,.8,1);
 notif(338,C(r/.3)*(1-C((r-1.4)/.3)),'Memopai','⏰ 07:30 · Scrape the car ❄️🚗');
 if(r>1.5)steps3(2,C((r-1.5)/.3),{labels:['You text Memopai 💬','It pings at 07:30 ⏰','Done ✅']});});
// F: 08:05, same framing as A: clear windows, kid waves, dad drives off on time (loop rhyme)
sh(T('p2')-.1,(t,r)=>{cam(500,1270,1.05,t,.4);frostDrive3(t,{dawn:.9,gy:GY});
 const go=eio(C((r-1.0)/1.6));car(t,{x:lerp(640,-700,go),ice:0,smiley:0,kid:Object.assign({mouth:null,wide:0},KID),driver:1,spin:go>0?-14:0,steam:.7,bounce:go>0});
 for(let i=0;i<4;i++){const a=C((r-.2-i*.25)/1.2);if(a>0&&a<1)sparkles(700,1250,a,10,240,'#ffd23f')}
 X.setTransform(1,0,0,1,0,0);kinWord('ON TIME ✅',540,1300,90,r-.9,{col:'#08301a',bg:'#25d366',rot:-3,maxW:690});
 steps3(3,C((r-.2)/.3),{labels:['You text Memopai 💬','It pings at 07:30 ⏰','Done ✅']});});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean copy of shot A, wide, lower
sh(1000,(t,r)=>{cam(500,1180,1.05,2,0);scrapeScene(2,2,{});});
