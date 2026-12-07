// 2026-12-07 13:00 WHAT IS MEMOPAI — "Do I need special words?" Grandad reads the paper in SKI GOGGLES (forgot to collect his new glasses)
// look3; NEW set snugRoom3 (deep-green snug, snowy window, bookcase, mustard wingback, lamp, tea, ticking clock); NEW sm o.ski, readPaper3, appForm3, skiVisor3
// cast: GRANDAD (bald grey, white moustache, warm-brown skin, burgundy cardigan) + kid NOA (mop hair orange, freckles, yellow jumper) + cat
const GRAN=(x,y,s,t,o={})=>{sm(x,y,s,Object.assign({t,hair:'bald',hairc:'#e4e4ea',col:'#b9825a',jumper:'#7a2632'},o));const fl=o.flip?-1:1,lk=o.look||[0,0];const hx=x+(lk[0]||0)*14*s*fl,hy=y-845*s;
 if(o.specs)specs(hx+(lk[0]||0)*6*s*fl,hy+82*s+(lk[1]||0)*10*s,s);stache(hx,hy+(o.mouth==='open'||o.mouth==='o'||o.mouth==='grin'?100:112)*s,s*.9,'#f2f2f4')};
const NOA=(x,y,s,t,o={})=>sm(x,y,s,Object.assign({t,hair:'mop',hairc:'#d8662a',col:'#f1c7a4',jumper:'#e8b62a'},o));
const SL={labels:['He texts Memopai 💬','10:00: ping! ⏰','Glasses on ✅']};
const CATX=850,CATY=1415;
// the reading scene: ok = new glasses, paper right way up, cat in the goggles
function readSet(t,r,o={}){const ok=o.ok;
 snugRoom3(t,{morn:o.morn,cat:()=>{cat3(CATX,CATY,.55,{t,look:ok?[0,0]:[-.6,-.1],lid:ok?.0:.5,eyes:ok?'happy':'open',mouth:ok?'smile':'w'});if(ok)skiVisor3(CATX+2,CATY-206,.52,Math.sin(t*2)*.05)}});
 const tr=ok?0:Math.sin(t*2.6)*1; // trombone reading: paper in / out
 const s=.9,gx=500,gy=1800;
 GRAN(gx,gy,s,t,{ski:ok?0:1,specs:ok?1:0,armL:ok?30:lerp(40,70,(tr+1)/2),bendL:ok?95:lerp(60,30,(tr+1)/2),armR:ok?30:lerp(40,70,(tr+1)/2),bendR:ok?95:lerp(60,30,(tr+1)/2),mouth:ok?'smile':'wavy',brow:ok?'up':'worried',tilt:ok?0:Math.sin(t*1.7)*4,look:ok?[0,.5]:[0,0]});
 readPaper3(gx,gy-520*s+(ok?0:tr*14),ok?.62:lerp(.6,.7,(tr+1)/2),{t,flip:ok?0:1,wob:ok?.2:1});
 if(o.kid){const k=o.kid;NOA(lerp(-60,255,eo(C(k))),1830,.68,t,{walk:k<1?t:0,armR:k>=1?150:30,bendR:-10,mouth:o.talk?'open':'grin',talk:o.talk?t:0,brow:'up',look:[.8,-.2],eyes:ok?'happy':null})}}
// A: tight on the ski goggles, pull out: Grandad trombone-reads the upside-down paper, Noa runs in pointing
sh(0,(t,r)=>{const k=eio(C((r-.2)/2.8));cam(lerp(500,540,k),lerp(1060,1180,k),lerp(1.9,1.06,k),t,.4);
 readSet(t,r,{kid:C((r-.6)/1.4),talk:r<5});
 if(r>3.0)label3('Glasses ready since Mon 👓',C((r-3.0)/.3),400);});
// B: his reminder app: a 12-box form scrolls, he gives up
sh(T('h2')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#1f3a5a',c2:'#5b6ee1',words:['DATE','TIME','REPEAT','SOUND','PRIORITY'],glow:'170,190,255',gy:1000});
 cam(540,lerp(1010,960,eo(r/4.4)),lerp(1.06,1.0,eo(r/4.4)),t,.3,lerp(1.5,-1.5,eo(C(r/4.4))));
 const sk=r>3.4?C((r-3.4)/.2)*(1-C((r-3.9)/.3)):0;appForm3(540,900,.8,{t,scroll:eio(C((r-.6)/2.4)),hl:Math.floor(C((r-.6)/2.4)*8)+2,shake:sk});
 X.setTransform(1,0,0,1,0,0);
 if(r<1.7)kinWord('READY SINCE MONDAY 👓',540,1380,66,r-.2,{col:'#151515',bg:'#ffd23f',rot:-3,maxW:690});
 else if(r<3.4)kinWord('12 BOXES TO FILL 😵',540,1380,70,r-1.7,{col:'#fff',bg:'#151515',rot:3,maxW:690});
 else kinWord('HE GAVE UP 🙃',540,1380,80,r-3.4,{col:'#fff',bg:'#c8323a',rot:-3,maxW:690});});
// C: special words? NO. Memo hops onto the side table next to Grandad
sh(T('q1')-.1,(t,r)=>{const k=eio(C(r/4.6));cam(lerp(420,500,k),lerp(1180,1230,k),lerp(1.28,1.14,k),t,.4);
 snugRoom3(t,{cat:()=>cat3(CATX,CATY,.55,{t,lid:.5,look:[-.5,0]})});
 GRAN(560,1800,.9,t,{ski:1,armR:120,bendR:-50,mouth:r>2.4?'smile':'o',brow:'up',look:[-.6,-.2],holdR:(hx,hy)=>{X.save();X.translate(hx+6,hy-60);X.rotate(-.1);rr(-48,-86,96,172,16,'#151515',0);rr(-41,-78,82,156,10,'#ece5dd',0);rr(-41,-78,82,28,10,'#075e54',0);for(let i=0;i<3;i++){circ(-20,-30+i*42,12,i==0?'#25d366':'#c9c2b8',0);rr(-4,-36+i*42,40,7,3,'#7a7a7a',0)}X.restore()}});
 const hop=C((r-.9)/.8);memo(255,1395,.62,{t,hop,wave:r>1.8?1:0,glow:1});
 if(r>1.8)glow(255,1180,220,'90,230,150',.3*C((r-1.8)/.4));
 if(r<2.6)qBubble3('Special words? 🤔',C((r-.1)/.3)*(1-C((r-2.4)/.2)),{y:400});
 if(r>2.5&&r<3.4){X.setTransform(1,0,0,1,0,0);kinWord('NO ✓',540,520,120,r-2.5,{col:'#08301a',bg:'#25d366',rot:-4,maxW:600});SHK=(r<2.75)?6:0}
 if(r>3.4)label3('Lives in WhatsApp 💬',C((r-3.4)/.3),400);});
// D: the chat, typed like to a friend (step 1)
sh(T('s1')-.1,(t,r)=>{NOFX=1;kinBg(t,{c1:'#1f4033',c2:'#2f8a6a',words:['WHATSAPP','10:00','LIKE A FRIEND','👓'],glow:'140,255,210',gy:1000});
 cam(540,lerp(1000,960,eo(r/4)),lerp(1.04,1.0,eo(r/4)),t,.3);
 const k=eo(C(r/.5));X.save();X.translate(0,(1-k)*900);const q=r-.2;
 phoneUI(540,1010,1.12,q,{typing:q>2.6&&q<3.1,list:[{a:-1,date:'MON 7 DEC · 13:04'},{a:.2,me:1,text:'remind me tomorrow at 10 get my glasses pls 👓',time:'13:04'},{a:3.1,me:0,text:'✅ Got it! Tue 8 Dec · 10:00 👓',time:'13:04'}]});X.restore();
 steps3(1,C((r-.3)/.3),SL);});
// E: Tuesday 10:00, the ping; Grandad puts on his cap and walks out
sh(T('s2')-.1,(t,r)=>{const k=eio(C(r/2.2));cam(lerp(480,600,k),lerp(1200,1220,k),lerp(1.18,1.1,k),t,.4);
 snugRoom3(t,{morn:1,clock:[10,0],cat:()=>cat3(CATX,CATY,.55,{t,lid:.3,look:[-.6,0]})});
 const w=C((r-.9)/1.3);GRAN(lerp(470,700,w),1800,.9,t,{ski:1,cap:'#5a4a3a',walk:w>0&&w<1?t:0,armR:w>0?20:150,bendR:w>0?0:-150,mouth:'grin',brow:'up',look:[.6,-.1],holdR:(hx,hy)=>{if(w<=0)rr(hx-18,hy-60,36,70,10,'#151515',0)}});
 notif(338,C((r-.1)/.3)*(1-C((r-1.4)/.3)),'Memopai','⏰ 10:00 · Get your glasses 👓');
 if(r>1.4)steps3(2,C((r-1.4)/.3),SL);});
// F: same framing as A: new glasses, paper right way up, the cat wears the goggles
sh(T('p1')-.1,(t,r)=>{const k=eio(C(r/2.6));cam(lerp(560,540,k),lerp(1120,1180,k),lerp(1.5,1.06,k),t,.4);
 readSet(t,r,{ok:1,morn:1,kid:1.2});
 if(r<1.6)steps3(3,C((r-.1)/.3),SL);
 if(r>1.7){X.setTransform(1,0,0,1,0,0);kinWord('RIGHT WAY UP ✅',540,560,76,r-1.7,{col:'#151515',bg:'#ffd23f',rot:-3,maxW:690})}});
// G: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean wide of the ski-goggle reading
sh(1000,(t,r)=>{cam(540,1180,1.06,2,0);readSet(2.3,5,{kid:1});});
// STILLS (t>=2000), label-free, for the grid post (SD pushes content down for 4:5)
sh(2000,(t,r)=>{cam(540,1080,1.12,2,0);readSet(2.3,5,{kid:1});});
sh(2001,(t,r)=>{cam(540,1080,1.12,2,0);readSet(2.3,5,{ok:1,morn:1,kid:1.2});});
sh(2002,(t,r)=>{cam(470,1130,1.2,2,0);snugRoom3(2,{cat:()=>cat3(CATX,CATY,.55,{t:2,lid:.5,look:[-.5,0]})});GRAN(560,1800,.9,2,{ski:1,armR:120,bendR:-50,mouth:'smile',brow:'up',look:[-.6,-.2]});memo(255,1395,.62,{t:2,wave:1,glow:1});});
sh(2003,(t,r)=>{NOFX=1;kinBg(2,{c1:'#1f3a5a',c2:'#5b6ee1',words:['DATE','TIME','REPEAT'],glow:'170,190,255',gy:1000});cam(540,960,1,2,0);appForm3(540,960,.8,{t:2,scroll:.35,hl:5});});
