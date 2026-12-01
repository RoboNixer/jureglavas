// 2026-12-01 08:00 REMINDER OF THE DAY — "'Dad! My letter to Santa was in your coat pocket!'"
// look: kinetic type + phone with a look3 cast; NEW hallway3() morning hallway set + santaLetter3() + postbox3(); crisp snowy-blue morning + postbox red
// cast: KID = girl, puffs hair, brown skin, red-white pyjamas, bunny slippers feel; DAD = curly dark hair, beard, light-olive skin, navy coat
const KID=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'puffs',hairc:'#1d1410',tiec:'#e53935',col:'#8d5a3b',pj:'#f28b82',lashes:1},o));
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'curl',hairc:'#2b1a10',col:'#d9b48f',beard:1,puffer:'#2f5d8a'},o));
const nopb=fn=>{const _pb=pblur;pblur=(px,f)=>f();fn();pblur=_pb;};
// A: tight on the kid holding the crumpled Santa letter up at the camera, pull out to reveal Dad at the door in his coat, keys in hand
sh(0,(t,r)=>{const k=eio(C((r-.3)/2.4));cam(lerp(420,560,k),lerp(820,1000,k),lerp(1.75,1.0,k),t,.6);
 hallway3(t,{frost:1,mess:1,coatCol:'#7a6a5a'});
 DAD(700,1640,.9,t,{flip:1,look:[-.6,.2],mouth:r>1.2?'o':'smile',brow:r>1.2?'worried':'up',sweat:r>2.2,armR:40,bendR:-60,armL:-10,holdL:(hx,hy)=>{txt('🔑',hx,hy+10,46,'#000',0,'400 ')}});
 KID(400,1660,.78,t,{armR:lerp(40,165,eo(C(r/.35))),bendR:-15,armL:20,mouth:r<2.4?'open':'frown',talk:r<2.4?t:0,brow:'angry',look:[.5,-.1],holdR:(hx,hy)=>santaLetter3(hx+20,hy-70,.75,{rot:-.12+Math.sin(t*6)*.04,crumple:1})});
 label3('Your kid, 7:45 ✉️',C((r-.25)/.3),400);});
// B: Dad takes the letter, camera dollies right; kinetic date + promise
sh(T('h2')-.1,(t,r)=>{cam(lerp(500,600,eio(C(r/3))),lerp(1000,960,eo(r/3)),lerp(1.0,1.1,eo(C(r/3))),t,.5,lerp(-1.2,.8,eo(C(r/3))));
 hallway3(t,{frost:1,mess:1,coatCol:'#7a6a5a'});
 KID(350,1660,.78,t,{armL:-20,armR:-20,bendL:60,bendR:60,brow:'angry',mouth:'frown',look:[.5,-.1],tilt:Math.sin(t*2)*2});
 DAD(700,1640,.9,t,{flip:1,look:[.1,.5],mouth:'wavy',brow:'worried',sweat:1,armR:35,bendR:-115,holdR:(hx,hy)=>santaLetter3(hx-10,hy-30,.55,{rot:.15,crumple:1})});
 X.setTransform(1,0,0,1,0,0);
 kinWord('1 DECEMBER 🎄',540,560,92,r-.3,{from:'left',col:'#fff',bg:'#c62828',rot:-3,maxW:660});
 kinWord('PROMISED: FRIDAY',540,700,74,r-1.5,{col:'#151515',bg:'#ffd23f',rot:2,maxW:640});});
// C: push-in on the coat on the hook: 4 tally marks appear on a sticky tag on the pocket, then 'NOT THE NORTH POLE'
sh(T('j1')-.1,(t,r)=>{const k=eo(C(r/3.2));cam(lerp(360,330,k),lerp(1000,960,k),lerp(1.35,1.9,k),t,.4);
 hallway3(t,{frost:1,mess:1,coatCol:'#2f5d8a'});
 // the letter peeking out of the coat pocket (pocket at ~ (330,980))
 X.save();X.beginPath();X.rect(200,700,260,268);X.clip();santaLetter3(318,960-lerp(0,30,C((r-.3)/.5)),.42,{rot:-.2,crumple:1});X.restore();
 rr(256,960,120,40,8,'#24486c',5);
 // a spider starting a tiny web on it = 4 days
 const n=Math.floor(C((r-.4)/1.4)*4.99);for(let i=0;i<n;i++)line([[250+i*16,1030],[256+i*16,1066]],6,'#151515');if(n>=4)line([[244,1060],[316,1036]],6,'#151515');
 if(n>0)txt('DAYS',282,1090,18,'#151515',0,'900 ');
 X.setTransform(1,0,0,1,0,0);
 if(r<1.8){X.save();X.globalAlpha=1-C((r-1.5)/.3);kinWord('◀ SINCE FRIDAY',540,560,76,r-.15,{col:'#151515',bg:'#ffd23f',rot:2,maxW:640});X.restore();}
 kinWord('NOT THE NORTH POLE 🙅',540,560,76,r-1.9,{col:'#fff',bg:'#151515',rot:-3,maxW:680});});
// D: frosty-blue kinetic world: the WhatsApp chat (text -> ✅ reply)
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#0f3b5f',c2:'#3a8fd0',words:['TODAY','12:30','COPY THIS','SANTA ✉️'],glow:'180,220,255',gy:1000});
 cam(540,lerp(1000,960,eo(r/3)),lerp(1.04,1.0,eo(r/3)),t,.3);
 const out=C((r-1.3)/.4);
 if(out<1){X.save();X.globalAlpha=1-out;X.translate(0,-out*500);kinDate(540,820,1.0,r,{wd:'TUESDAY',d:'1',m:'DECEMBER'});X.restore()}
 if(r>1.3){const k=eo(C((r-1.3)/.5));X.save();X.translate(0,(1-k)*900);const q=r-1.4;
  phoneUI(540,960,1.16,q,{typing:q>1.6&&q<2.2,list:[{a:-1,date:'TUE 1 DEC · 07:47'},{a:0,me:1,text:"Remind me at 12:30: post Mia's letter to Santa ✉️🎅",time:'07:47'},{a:2.2,me:0,text:'✅ Got it! Today · 12:30 ⏰ Post Mia\'s letter to Santa ✉️',time:'07:47'}]});X.restore()}});
// E: 12:30 sunny snowy street: Dad walks in (tracking), the ping, letter into the red postbox, sparkles
sh(T('p1')-.1,(t,r)=>{const w=C(r/1.4);cam(lerp(420,560,eio(C(r/2.2))),lerp(1040,1000,eo(r/2.6)),lerp(1.0,1.12,eio(C(r/2.6))),t,.5);
 nopb(()=>street3(t,{}));
 // snow on the pavement + a passer-by with a dog in the back
 X.fillStyle='rgba(255,255,255,.7)';X.fillRect(-3000,1360,8000,26);
 X.save();X.globalAlpha=.8;sm(((t*70)%1500)-200,1300,.3,{walk:t,noshadow:1,hair:'bob',hairc:'#7a3b1c',puffer:'#9c6ad0'});X.restore();
 postbox3(740,1560,.9,{t,slot:C((r-1.6)/.6)});
 const drop=r>1.4;
 DAD(lerp(180,520,eo(w)),1640,.88,t,{walk:w<1?t:null,look:[.6,-.1],mouth:r>1.9?'grin':'smile',eyes:r>2.1?'happy':null,brow:'up',armR:drop?lerp(60,100,C((r-1.4)/.3)):30,bendR:-30,holdR:r<1.75?(hx,hy)=>santaLetter3(hx+20,hy-30,.5,{rot:.1,crumple:.6}):null});
 if(r>2)sparkles(740,1080,C((r-2)/1),14,280,'#ffd23f');
 notif(338,C((r-.15)/.3)*(1-C((r-1.3)/.3)),'Memopai','⏰ 12:30 · Post Mia\'s letter to Santa ✉️');
 X.setTransform(1,0,0,1,0,0);if(r>2.05)kinWord('POSTED ✅',540,520,96,r-2.05,{col:'#08301a',bg:'#25d366',rot:-3,maxW:640});});
// F: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): the kid holding up the letter, Dad behind (low enough for the cover lines at y 440..800)
sh(1000,(t,r)=>{cam(540,780,.98,2,0);hallway3(2,{frost:1,mess:1,coatCol:'#7a6a5a'});
 DAD(700,1640,.9,2,{flip:1,look:[-.6,.2],mouth:'o',brow:'worried',sweat:1,armR:40,bendR:-60});
 KID(400,1660,.78,2,{armR:165,bendR:-15,armL:20,mouth:'open',brow:'angry',look:[.5,-.1],holdR:(hx,hy)=>santaLetter3(hx+20,hy-70,.75,{rot:-.12,crumple:1})});});
// STILLS for Stories (t>=2000, no labels/captions)
sh(2000,(t,r)=>{cam(340,980,1.7,2,0);hallway3(2,{frost:1,mess:1,coatCol:'#2f5d8a'});X.save();X.beginPath();X.rect(200,700,260,268);X.clip();santaLetter3(318,940,.42,{rot:-.2,crumple:1});X.restore();rr(256,960,120,40,8,'#24486c',5);});
sh(2001,(t,r)=>{cam(560,1080,1.45,2,0);nopb(()=>street3(2,{}));X.fillStyle='rgba(255,255,255,.7)';X.fillRect(-3000,1360,8000,26);postbox3(740,1560,.9,{t:2});DAD(500,1640,.88,2,{look:[0,-.5],mouth:'o',brow:'up',armR:120,bendR:-90,armL:20,holdR:(hx,hy)=>{rr(hx-40,hy-80,80,140,14,'#151515',0);rr(hx-32,hy-70,64,118,8,'#25d366',0);txt('⏰',hx,hy-10,34,'#000',0,'400 ')},holdL:(hx,hy)=>santaLetter3(hx,hy-20,.45,{rot:.2,crumple:.6})});});
sh(2002,(t,r)=>{cam(640,1060,1.45,2,0);nopb(()=>street3(2,{}));X.fillStyle='rgba(255,255,255,.7)';X.fillRect(-3000,1360,8000,26);postbox3(740,1560,.9,{t:2,slot:.5});DAD(520,1640,.88,2,{look:[.6,-.1],mouth:'grin',eyes:'happy',brow:'up',armR:100,bendR:-30});sparkles(740,1080,.5,14,280,'#ffd23f');});
