// 2026-12-08 22:00 REMINDER FOR TOMORROW — "'Mum! Dad forgot the parcel... and now it's walking away!'"
// look: kinetic type + phone with a look3 cast; NEW colour mood: snowy indigo dusk street + teal locker + mustard kinetic world
// NEW cast: DAD (bald, brown beard, red puffer), LOLA (puffs + pink ties, yellow puffer); YOU = Mum (the one who texts)
// craft ladder: look3 parcelLocker3 / walkBox3 (parcel on legs)
const DAD=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'bald',hairc:'#5a3a22',beard:1,beardc:'#5a3a22',col:'#e8b48e',puffer:'#d9443a'},o));
const KID=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'puffs',hairc:'#24140c',tiec:'#ff7ab0',col:'#8d5a3b',puffer:'#f2b632',lashes:1},o));
const LAB=['You text Memopai 💬',"Dad's phone pings ⏰",'Parcel home ✅'];
const LX=250,LY=1600,LS=.62;
function flakes(t,n=46){X.save();X.fillStyle='rgba(255,255,255,.85)';for(let k=0;k<n;k++){const fx=((rnd(k)*1400+Math.sin(t+k)*30)%1400)-160,fy=((rnd(k+50)*2200+t*(60+rnd(k+9)*70))%2200)-140;X.beginPath();X.arc(fx,fy,2+rnd(k+3)*4,0,7);X.fill()}X.restore()}
function lockerStreet(t,o={}){xmasStreet3(t,{lit:[1,1,0,1],walker:o.walker??1,lampX:760});
 const g=X.createLinearGradient(0,1540,0,1920);g.addColorStop(0,'#c9cde0');g.addColorStop(1,'#9ea4c0');X.fillStyle=g;X.fillRect(-2000,1540,5000,600);
 X.fillStyle='#eef2fb';X.fillRect(-2000,1530,5000,22);X.strokeStyle='rgba(60,60,100,.12)';X.lineWidth=3;for(let k=-6;k<14;k++){X.beginPath();X.moveTo(k*160,1552);X.lineTo(k*200-200,1920);X.stroke()}
 X.save();X.globalAlpha=.5;for(let k=0;k<14;k++){X.fillStyle='#ffffff';X.beginPath();X.ellipse(-200+k*110+rnd(k)*60,1560+rnd(k+4)*300,30+rnd(k+2)*40,6,0,0,7);X.fill()}X.restore();
 parcelLocker3(LX,LY,LS,{t,screen:o.screen||'📦 1 for you!',blink:o.blink??1,open:o.open,p:o.p,inside:o.inside})}
// A: push-out from the walking parcel to the whole street
function shotA(t,r){const bx=lerp(480,610,C(r/3.8));
 lockerStreet(t);
 DAD(330,1790,.8,t,{armR:165,bendR:-125,armL:20,mouth:'o',brow:'worried',eyes:'wide',look:[.6,.2],tilt:-4});
 walkBox3(bx,1785,.74,{t,walk:t*1.1,tag:'RETURN ↩',look:[1,0],smug:1});
 KID(790,1790,.72,t,{flip:1,armR:105,bendR:-10,armL:30,mouth:'open',talk:r<3.8?t:0,brow:'up',eyes:'wide',look:[-.7,0]});
 flakes(t)}
sh(0,(t,r)=>{const k=eio(C((r-.2)/2.6));cam(lerp(560,540,k),lerp(1600,1250,k),lerp(1.9,1.1,k),t,.5);
 shotA(t,r);label3('Last week: day 4 📦',C((r-.3)/.3),400);});
// B: Dad walks past the locker three times and waves (tracking pan per pass)
sh(T('h2')-.1,(t,r)=>{const pass=Math.min(2,Math.floor(r/1.25)),u=C((r-pass*1.25)/1.25);const dx=lerp(-60,1140,u);
 cam(lerp(360,640,u),1250,1.14,t,.4);
 lockerStreet(t,{walker:0});
 const near=C(1-Math.abs(dx-LX-120)/260);
 DAD(dx,1790,.8,t,{walk:t*2.4,armL:lerp(20,165,near),bendL:lerp(0,30,near),mouth:'smile',eyes:near>.5?'happy':null,brow:'up',look:[-1,-.2]});
 flakes(t);
 label3(['Monday 👋','Tuesday 👋','Wednesday 👋'][pass],C(u*5),400);});
// C: kinetic world: A FEW DAYS -> THEN BACK IT GOES
sh(T('j1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#1d2f63',c2:'#f2b632',words:['LOCKER','3 DAYS','RETURN','📦'],glow:'255,210,120',gy:1000});
 cam(540,lerp(990,950,eo(r/4)),lerp(1.06,1.0,eo(r/4)),t,.3,lerp(-1,1,eo(C(r/4))));
 const bx=lerp(-200,1280,C(r/3.9));walkBox3(bx,1560,1.05,{t,walk:t*1.3,tag:'RETURN ↩',look:[1,0],hop:Math.abs(Math.sin(t*4))*.25});
 X.setTransform(1,0,0,1,0,0);
 if(r<1.9)kinWord('A FEW DAYS 📦',540,640,96,r-.2,{col:'#151515',bg:'#fff',rot:-4,maxW:690});
 else kinWord('THEN BACK IT GOES ↩',540,640,80,r-1.9,{col:'#fff',bg:'#e24a4a',rot:3,maxW:690});
 if(r>2.6){X.save();X.globalAlpha=C((r-2.6)/.3);rr(270,790,540,90,45,'#151515',0);txt("Grandma's present 🎁",540,836,48,'#fff',0,'800 ');X.restore()}
 SHK=(r>1.9&&r<2.15)?6:0;});
// D: the chat (step 1)
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#1d2f63',c2:'#1f8a7a',words:['TOMORROW','17:30','PARCEL','WHATSAPP'],glow:'140,255,210',gy:1000});
 cam(540,lerp(1000,960,eo(r/3)),lerp(1.04,1.0,eo(r/3)),t,.3);
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1010,1.12,q,{typing:q>3.0&&q<3.6,list:[{a:-1,date:'TUE 8 DEC · 22:05'},{a:.3,me:1,text:'Tomorrow at 17:30, remind Dad: pick up the parcel at the locker 📦',time:'22:05'},{a:3.6,me:0,text:"✅ Got it! I'll remind Dad · Wed 17:30 📦",time:'22:05'}]});X.restore();
 steps3(1,C((r-.3)/.3),{labels:LAB});});
// E: Accept, then tomorrow 17:30: ping on his way home, locker opens, parcel hops into his arms
sh(T('p1')-.1,(t,r)=>{const w=eio(C((r-1.3)/1.3));const dx=lerp(-40,520,w);
 cam(lerp(300,470,eio(C((r-1.2)/2.2))),1250,1.14,t,.4);
 const op=C((r-2.9)/.35),hp=C((r-3.25)/.6);
 lockerStreet(t,{walker:0,screen:hp>0?'✓ Collected':'📦 1 for you!',blink:hp>0?0:1,open:[2,3],p:op,inside:(ix,iy)=>{if(hp<=0&&op>0)walkBox3(ix,iy,.26,{t,look:[1,-.3],arms:0})}});
 const carry=hp>=1;
 DAD(dx,1790,.8,t,{walk:w>0&&w<1?t*2.4:null,armL:carry?75:(r>2.6?60:20),bendL:carry?70:0,armR:carry?75:30,bendR:carry?-70:0,mouth:r>1.6?'grin':'smile',eyes:r>1.6&&r<3?'wide':null,brow:'up',look:[-.6,-.2]});
 if(hp>0){const sx=LX+(98+82)*LS,sy=LY-194*LS;const ex=dx,ey=1600;const k2=eio(hp);const bx=lerp(sx,ex,k2),by=lerp(sy,ey,k2)-Math.sin(hp*Math.PI)*170;walkBox3(bx,by,lerp(.26,.5,k2),{t,dangle:1,look:[.5,-.3]})}
 flakes(t);
 X.setTransform(1,0,0,1,0,0);
 if(r<1.45){const a=C(r/.25)*(1-C((r-1.25)/.2));if(a>0){X.save();X.globalAlpha=a;X.fillStyle='rgba(10,14,30,.45)';X.fillRect(0,0,1080,1920);acceptPhone3(540,900,1.9,{p:C((r-.55)/.35),name:'From Mum',what:'📦 Parcel at the locker'});X.restore()}}
 notif(338,C((r-1.5)/.3)*(1-C((r-2.9)/.3)),'Memopai','From Mum: ⏰ 17:30 · Parcel at the locker 📦');
 if(r>2.9)steps3(2,C((r-2.9)/.3),{labels:LAB});});
// F: same street framing as A: Dad carries it home, legs kicking, Lola cheers
sh(T('p2')-.1,(t,r)=>{const k=eio(C(r/2.4));cam(540,lerp(1330,1250,k),lerp(1.24,1.1,k),t,.5);
 lockerStreet(t,{screen:'✓ Collected',blink:0});
 const dx=lerp(360,470,C(r/3));
 DAD(dx,1790,.8,t,{walk:t*1.6,armL:75,bendL:70,armR:75,bendR:-70,mouth:'grin',eyes:'happy',brow:'up',look:[.4,0]});
 walkBox3(dx,1600,.5,{t,dangle:1,look:[-.6,.2],smug:1});
 const hop=Math.abs(Math.sin(t*6))*40;
 KID(780,1790-hop,.72,t,{flip:1,armR:160,bendR:-20,armL:160,bendL:20,mouth:'grin',eyes:'happy',brow:'up'});
 if(r>1.2)confetti(r-1.2,50);
 flakes(t);
 X.setTransform(1,0,0,1,0,0);kinWord('PARCEL HOME ✅',540,640,84,r-1.3,{col:'#08301a',bg:'#25d366',rot:-3,maxW:690});
 steps3(3,C((r-.2)/.3),{labels:LAB});});
// G: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean copy of shot A, wide
sh(1000,(t,r)=>{cam(540,1250,1.1,2,0);shotA(2,2);});
