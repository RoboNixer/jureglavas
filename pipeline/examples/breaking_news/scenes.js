// 2026-12-02 owner request — BREAKING NEWS parody reel ('MEMO NEWS 24', our own fictional channel)
// look: NEW TV news studio (look3 cast) + on-location vox pop on a Christmas street; navy/red broadcast palette
// craft ladder: newsStudio3(), newsDesk3(), newsBug3(), newsBanner3() (tab + headline + scrolling ticker), mic3(), newsWallMap() in look3.js
const ANCHOR=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bob',hairc:'#2a1a12',col:'#e8b48f',lashes:1,jumper:'#1f3f8a',suit:1,tie:'#d7263d'},o));
const KID=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'puffs',hairc:'#1d1410',tiec:'#ff5c8a',col:'#7a4a30',lashes:1,puffer:'#ff5c8a'},o));
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'curl',hairc:'#4a2f1d',col:'#f1c9a5',beard:1,beardc:'rgba(90,55,30,.7)',puffer:'#2f7d6d'},o));
function studio(t,r,o={}){newsStudio3(t,{wall:o.wall});
 if(!o.noAnchor)ANCHOR(540,1730,.98,t,Object.assign({talk:o.talk?t:0,mouth:o.mouth||'smile',brow:o.brow||'up',armL:8,armR:8,look:o.look||[0,.1]},o.a||{}));
 if(o.extra)o.extra(t,r);newsDesk3(t,{y:1420});}
// A: crane down from the lighting rig to the anchor; wall map fills with ✓ pins; BREAKING banner slides in
sh(0,(t,r)=>{const k=eio(C(r/2.6));cam(540,lerp(850,1000,k),lerp(1.15,1.0,k),t,.3);
 studio(t,r,{talk:r<3.4,wall:(tt)=>newsWallMap(tt,C(r/3))});
 newsBug3(t);newsBanner3('People are remembering things','Experts: "We have no idea why"',C((r-.6)/.5),t);});
// B: push INTO the video wall: three tiles stamp ✓ one by one; EXPERTS BAFFLED
sh(T('j1')-.1,(t,r)=>{const k=eio(C(r/1.0));cam(540,lerp(1000,755,k),lerp(1.0,1.12,k),t,.3);
 studio(t,r,{noAnchor:r>.35,talk:1,wall:(tt)=>{const g=X.createLinearGradient(0,0,0,470);g.addColorStop(0,'#123a7a');g.addColorStop(1,'#0a1d45');X.fillStyle=g;X.fillRect(0,0,760,470);
  const items=[['BIRTHDAY',(x,y)=>cake(x,y,.42,{t:tt})],['BIN DAY',(x,y)=>wbin(x,y,.5,{col:'#2f7d4f'})],['DENTIST',(x,y)=>tooth3(x,y-60,1.5)]];
  items.forEach(([lab,fn],i)=>{const a=C((r-.35-i*.55)/.3),x0=50+i*230;if(a<=0)return;X.save();X.globalAlpha=a;rr(x0,40,200,390,18,'#ffffff',0);fn(x0+100,300);txt(lab,x0+100,380,28,'#0b1430',0,'900 ');
   const st=C((r-.6-i*.55)/.25);if(st>0){const sc=lerp(2.2,1,eo(st));X.translate(x0+150,100);X.scale(sc,sc);X.rotate(-.2);circ(0,0,40,'#25d366',5);txt('✓',0,3,46,'#fff',0,'900 ')}X.restore()});}});
 newsBug3(t);X.setTransform(1,0,0,1,0,0);kinWord('EXPERTS BAFFLED 🤯',540,1250,84,r-2.3,{col:'#fff',bg:'#d7263d',rot:-4,maxW:690});
 SHK=(r>2.3&&r<2.55)?7:0;});
// C: LIVE on location: the reporter's mic in frame, a kid on a Christmas street, dad behind her with flowers
sh(T('k1')-.1,(t,r)=>{const k=eio(C(r/3.6));cam(lerp(600,560,k),lerp(1180,1220,k),lerp(1.22,1.1,k),t,.9);
 {const _pb=pblur;pblur=(px,fn)=>fn();xmasStreet3(t,{lit:[1,1,1,1]});pblur=_pb;}
 DAD(770,1700,.86,t,{armR:70,bendR:-80,mouth:'grin',eyes:r>2?'happy':null,brow:'up',look:[-.5,0],holdR:(hx,hy)=>bouquet3(hx,hy+20,.8,{t})});
 KID(520,1800,.76,t,{talk:r<3.6?t:0,mouth:'grin',brow:'up',armL:150,bendL:-30,armR:20,look:[-.3,0]});
 const ky=1800-767*.76;line([[-60,1560],[300,ky+150]],46,'#1f3f8a');circ(300,ky+150,30,'#e8b48f',6);mic3(330,ky+95,.8,{rot:-.5});
 newsBug3(t,{time:'21:58'});newsBanner3('LIVE: Dad remembers school play','"He even brought flowers"',C((r-.4)/.4),t,{tab:'LIVE · YOUR STREET'});});
// D: the cause: the chat (step 1)
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#0b1430',c2:'#d7263d',words:['BREAKING','MEMOPAI','WHATSAPP','✅'],glow:'255,140,140',gy:1000});
 cam(540,lerp(1000,960,eo(r/3)),lerp(1.04,1.0,eo(r/3)),t,.3);
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1010,1.12,q,{typing:q>2.6&&q<3.1,list:[{a:-1,date:'WED 2 DEC · 21:58'},{a:.2,me:1,text:"Remind me Friday at 6: Mum's birthday 🎂",time:'21:58'},{a:3.1,me:0,text:'✅ Got it! Friday · 18:00 🎂',time:'21:58'}]});X.restore();
 steps3(1,C((r-.3)/.3));});
// E: back in the studio: the wall shows Friday 18:00, the reminder lands (step 2), anchor lifts her own phone
sh(T('s2')-.1,(t,r)=>{const k=eio(C(r/2.8));cam(lerp(500,540,k),lerp(960,980,k),lerp(1.12,1.02,k),t,.4);
 studio(t,r,{talk:1,mouth:'grin',wall:(tt)=>{const g=X.createLinearGradient(0,0,0,470);g.addColorStop(0,'#3b2a7a');g.addColorStop(1,'#ff8a5c');X.fillStyle=g;X.fillRect(0,0,760,470);
  txt('FRIDAY · 18:00',380,70,52,'#fff',0,'900 ');cake(380,400,.5,{t:tt});const a=eo(C((r-1.0)/.4));if(a>0){X.save();X.translate(380,lerp(-120,200,a));rr(-320,-60,640,120,24,'#ffffff',0);memo(-250,40,.32,{t:tt});txt("⏰ Mum's birthday 🎂",40,0,40,'#0b1430',0,'900 ');X.restore()}}});
 if(r<1.1)newsBug3(t);
 if(r>1.1)steps3(2,C((r-1.1)/.3),{labels:['You text Memopai 💬','It pings on time ⏰','Done ✅']});});
// F: payoff: Memo hops onto the desk, confetti, the banner says it
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/2.6));cam(540,lerp(980,1010,k),lerp(1.02,1.1,k),t,.4);
 studio(t,r,{mouth:'grin',a:{eyes:'happy',armR:lerp(25,120,eo(C(r/.6))),bendR:-40},wall:(tt)=>newsWallMap(tt,1),
  extra:(tt,rr_)=>{}});
 const mi=eo(C((r-.2)/.6));glow(780,900,260*mi,'150,140,255',.5);memo(lerp(1250,780,mi),1060,.62,{t,hop:C((r-.2)/.8),wave:r>1});
 if(r>.9)confetti(C((r-.9)/1.6));
 newsBug3(t);newsBanner3("You don't have to remember it all",'Memopai remembers for you ✅',C((r-.3)/.4),t);});
// G: end card + 'tap our profile'
sh(T('cta')-.12,(t,r)=>{endcard(t,r);const a=C((r-1.2)/.4);if(a>0){X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=a;X.translate(540,400+Math.sin(t*4)*8);rr(-270,-48,540,96,48,'#d7263d',0);txt('👆 Full story: our profile',0,2,40,'#fff',0,'900 ');X.restore()}});
// COVER (t=1000): clean studio wide, map full of ✓, no banner
sh(1000,(t,r)=>{cam(540,1080,1.0,2,0);studio(2,2,{wall:(tt)=>newsWallMap(tt,1)});newsBug3(2);});
