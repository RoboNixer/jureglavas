// 2026-12-04 18:00 FUN FACT 2 — "Mum! Gran's spa voucher was holding up the table. It ran out in March!" (look3 dining room + NEW VINTAGE NEWSPAPER look)
const YOU={hair:'bob',hairc:'#e0b45a',col:'#f2c9a8',jumper:'#2e7d6b'};
const KID={hair:'afro',hairc:'#1d1410',col:'#7a4a30',jumper:'#ffb02e'};
const GRAN={hair:'bun',hairc:'#e8e8ea',col:'#f0d0b8',jumper:'#b04a7a',lashes:1};
// dining room at night: window with snowy street, fairy lights, picture frames, small tree, the wobbly table (tilt = wobble angle)
function dining(t,o={}){proom(t,{win:830,night:1,curtain:'#3d6fb8',curtain2:'#2c548f',wall:'#f4d9b8',wall2:'#e2bc94'});
 X.save();X.beginPath();X.rect(640,280,380,520);X.clip();for(let k=0;k<40;k++){X.fillStyle='rgba(255,255,255,.8)';X.beginPath();X.arc(640+rnd(k)*380,(280+rnd(k+3)*520+t*60*(0.5+rnd(k+7)))%800+0,3+rnd(k+1)*3,0,7);X.fill()}X.restore();
 fairyLights3(-60,230,1140,230,70,t,18);frame3(380,520,.8,{});frame3(150,600,.6,{});
 xtree(140,1330,.75,t);bokeh(t,'255,210,140',8,300,900);
 const tl=o.tilt||0;X.save();X.translate(600,1500);X.rotate(tl);X.translate(-600,-1500);ctable(600,1500,1.15);
 pmug(470,1320+tl*120,.7,'#e8507a');pmug(720,1310-tl*120,.7,'#5ac8b0');X.restore();
 if(o.wedge){X.save();X.translate(770,1505);X.rotate(-.1);rr(-26,-10,52,16,4,'#fff4e6',3);X.fillStyle='#d4a43a';X.fillRect(-20,-6,40,3);X.restore()}}
// A: HOOK. Close on the EXPIRED voucher the kid just pulled from under the leg, pull out: the table tips, mugs slosh, you freeze with a plate of cookies
function shotA(t,r,lab=1){const k=eio(C((r-.8)/1.4));cam(lerp(420,560,k),lerp(1020,1130,k),lerp(1.8,1.0,k),t,.3);
 const tl=Math.sin(t*9)*.035*(r<4?1:0)+.02;dining(t,{tilt:tl});
 sm(330,1760,.74,Object.assign({t,talk:r>.05&&r<4.5?t:null,brow:'up',mouth:'open',eyes:'wide',look:[1,-.2],armR:160,bendR:-10,holdR:(x,y)=>voucher3(x,y-40,.62,{rot:-.12,expired:C((r-.3)/.3)}),armL:-40},KID));
 sm(730,1800,.95,Object.assign({t,eyes:r>1.6?'wide':'open',brow:r>1.6?'worried':'up',mouth:r>1.6?'o':'smile',sweat:r>2.2,look:[-1,0],armR:80,bendR:-60,holdR:(x,y)=>{X.save();ell(x,y-6,70,18,'#fff',4);for(let i=0;i<4;i++)circ(x-36+i*24,y-16,13,'#c48a4a',3);X.restore()},armL:20},YOU));
 if(lab)label3("Gran's spa voucher 💆",C((r-1.0)/.3));}
sh(0,(t,r)=>shotA(t,r));
// B: last Christmas: Gran hands you the envelope by the tree, you beam: "I'll book it after New Year 👍"
sh(T('f1')-.1,(t,r)=>{const k=eio(C(r/2.2));cam(lerp(480,560,k),lerp(1100,1060,k),lerp(1.15,1.0,k),t,.25);
 dining(t,{});confetti(r*.6,26);
 sm(330,1790,.9,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[1,0],armR:lerp(40,95,eo(C(r/.6))),bendR:-20,holdR:r<.9?(x,y)=>voucher3(x+20,y-10,.38,{rot:.2}):null,armL:20},GRAN));
 sm(760,1800,.95,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',talk:r>.4&&r<2.2?t:null,look:[-.8,-.2],armR:150,bendR:-30,armL:r>.9?120:30,bendL:-40,holdL:r>.9?(x,y)=>voucher3(x,y-30,.42,{rot:-.15}):null},YOU));
 thought3(560,770,170,C((r-.5)/.3),740,980,()=>{txt("I'll book it",0,-26,36,'#151515',0,'800 ');txt('after New Year 👍',0,24,36,'#151515',0,'800 ')});
 label3('Last Christmas 🎄',C((r-.1)/.3))});
// B2: the table wobbles, you fold the voucher and wedge it under the leg; calendar flips JAN -> FEB -> MAR, stamp EXPIRED
sh(T('f2')-.1,(t,r)=>{const k=eio(C(r/1.6));cam(lerp(700,640,k),lerp(1380,1300,k),lerp(1.9,1.35,k),t,.2);
 const in_=C((r-.2)/.7);dining(t,{tilt:in_<1?Math.sin(t*10)*.03:0,wedge:in_>=1});
 if(in_<1){X.save();X.translate(lerp(980,800,eo(in_)),1500);X.scale(1,1);voucher3(0,-10,.3,{fold:1});X.restore()}
 sm(lerp(1000,900,eo(in_)),1830,.95,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[-1,.5],lean:-12,armL:-20,bendL:-40,armR:30},YOU));
 const m=Math.min(2,Math.floor(C((r-.6)/1.0)*3));if(r>.6){X.save();X.setTransform(1,0,0,1,0,0);kinWord(['JANUARY','FEBRUARY','MARCH'][m],540,560,96,C((r-.6-m*.33)/.15)*1.2,{bg:'#ffffff',col:'#151515'});X.restore()}
 if(r>1.5)stampBig('EXPIRED','#d62828',-10,C((r-1.5)/.25),900)});
// C: newspaper spins in on an old desk: '£63.8M JACKPOT / WHO HAS IT?', photo of the winning ticket
sh(T('b1')-.2,(t,r)=>{const k=eio(C((r-1.0)/4));cam(540,lerp(1000,1040,k),lerp(.94,1.02,k),t,.15);newsDesk3(t);
 newsPaper3(t,{spin:C(r/.9),mast:'The Evening Post',date:'Friday, 15 June 2012',kick:'EUROMILLIONS · DRAW OF 8 JUNE 2012',head:['£63.8M WINNER','WHERE ARE YOU?'],
  pic:(x,y,w,h)=>{const g=X.createLinearGradient(0,y-h/2,0,y+h/2);g.addColorStop(0,'#b8a888');g.addColorStop(1,'#8a7a5a');X.fillStyle=g;X.fillRect(-w/2,y-h/2,w,h);lottoTicket3(lerp(-40,40,k),y+10,.95,{rot:-.12+Math.sin(t)*.02})},cap:'The ticket was bought near Stevenage, England.'});
});
// D: second edition: '180 DAYS LATER / NOBODY CAME', a tear-off calendar counts 180 -> 0 in the photo, then UNCLAIMED stamp
sh(T('b2')-.15,(t,r)=>{const k=eio(C(r/3));cam(lerp(540,560,k),lerp(1040,980,k),lerp(.96,1.04,k),t,.15);newsDesk3(t);
 const n=Math.max(0,Math.round(180*(1-C((r-.6)/1.5))));
 newsPaper3(t,{spin:C(r/.7),tilt:.03,mast:'The Evening Post',date:'December 2012',kick:'180 DAYS TO CLAIM',head:['NOBODY CAME.'],picH:560,
  pic:(x,y,w,h)=>{X.fillStyle='#a89878';X.fillRect(-w/2,y-h/2,w,h);rr(-170,y-200,340,400,18,'#fff',6);X.fillStyle='#c0392b';X.fillRect(-164,y-194,328,90);X.fillStyle='#fff';X.font="900 48px Inter";X.textAlign='center';X.fillText('DAYS LEFT',0,y-146);X.fillStyle='#1a1410';X.font="900 190px Inter";X.fillText(n,0,y+70);if(r>.6&&n>0){X.save();X.translate(120,y+160);X.rotate(Math.sin(t*20)*.2);rr(-60,-20,120,40,6,'#fff',3);X.restore()}},cap:'£63.8 million went unclaimed.'});
 if(r>2.2){const p=C((r-2.2)/.25);X.save();X.setTransform(1,0,0,1,0,0);X.translate(540,1180);X.scale(lerp(1.6,.72,p),lerp(1.6,.72,p));X.globalAlpha=C(p*3);stampFit('UNCLAIMED','#d62828',-12);X.restore()}});
// E: this Christmas: Gran hands you the NEXT voucher; you voice-note Memopai on the spot (step 1), the voucher flies into the phone
const E0=T('s1')-.2,EC=T('s3')-E0-.2;
sh(E0,(t,r)=>{const k=eio(C(r/EC));cam(lerp(560,600,k),lerp(1080,1040,k),lerp(1.0,1.16,k),t,.25);
 dining(t,{wedge:1});
 sm(300,1790,.9,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[1,0],armR:30,armL:20},GRAN));
 sm(720,1800,.96,Object.assign({t,eyes:'open',brow:'up',mouth:'open',talk:r>.6?t:null,look:[-.3,-.3],armR:150,bendR:-140,holdR:(x,y)=>{X.save();X.translate(x,y-30);glow(0,0,130,'130,240,160',.45);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,'#25d366',0);X.restore()},armL:90,bendL:-40,holdL:r<1.6?(x,y)=>voucher3(x,y-30,.4,{rot:-.1}):null},YOU));
 if(r>1.4){const f=eo(C((r-1.4)/.5));if(f<1)voucher3(lerp(560,760,f),lerp(1180,1000,f),lerp(.4,.08,f),{rot:f*3});sparkles(760,1000,C((r-1.8)/.6),10,120,'#7cf0a0')}
 steps3(1,C((r-.3)/.3),{labels:['Voice-note Memopai 🎤','1 Feb: it pings ⏰','Spa booked ✅']})});
sh(E0+EC,(t,r)=>{NOFX=1;X.fillStyle='#24323f';X.fillRect(-500,-500,2200,3000);for(let k=0;k<20;k++){X.globalAlpha=.08;circ((k*197)%1080,(k*331+t*40)%1920,30+(k%4)*20,'#7cf0a0',0)}X.globalAlpha=1;
 const q=r+.4;phoneUI(540,980,1.0,q,{list:[{a:0,me:1,voice:1,dur:'0:04',pl:C(q/.8),time:'20:14'},{a:.35,me:1,text:'1 Feb, remind me: book the spa with Gran 💆',time:'20:14'},{a:1.0,me:0,text:'✅ Got it! Mon 1 Feb · 10:00 💆',time:'20:14'}]});
 steps3(1,1,{labels:['Voice-note Memopai 🎤','1 Feb: it pings ⏰','Spa booked ✅']})});
// F: 1 February, frosty morning: the reminder lands (step 2), you phone the spa and book (step 3)
sh(T('s2')-.1,(t,r)=>{const k=eio(C(r/3.2));cam(lerp(640,540,k),lerp(1060,1100,k),lerp(1.15,1.0,k),t,.2);
 proom(t,{win:300,curtain:'#e8a33a',curtain2:'#c9862a',wall:'#dfeaf2',wall2:'#c4d6e2'});X.save();X.beginPath();X.rect(110,280,380,520);X.clip();for(let i=0;i<30;i++){X.fillStyle='#fff';X.beginPath();X.arc(110+rnd(i)*380,(280+rnd(i+2)*520+t*50)%800,3,0,7);X.fill()}X.restore();
 calPage3(780,560,.7,{});pmug(860,1330,.8,'#ffd23f');
 const call=r>1.4;
 sm(560,1800,.98,Object.assign({t,eyes:r>.3&&r<1.4?'wide':'happy',brow:'up',mouth:call?'open':'o',talk:call?t:null,look:[.3,-.3],armR:call?170:130,bendR:call?-150:-120,holdR:(x,y)=>{X.save();X.translate(x,y-30);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,'#25d366',0);X.restore()},armL:20},YOU));
 if(call)txt('📞 "Two for the spa, please!"',540,780,40,'#151515',0,'800 ');
 if(r<1.4)notif(338,C((r-.15)/.3)*(1-C((r-1.2)/.2)),'Memopai','⏰ Mon 1 Feb · 10:00 · Book the spa with Gran 💆');
 else steps3(r>2.4?3:2,C((r-1.4)/.3),{labels:['Voice-note Memopai 🎤','1 Feb: it pings ⏰','Spa booked ✅']})});
// G: PAYOFF. Spa: you + Gran in face masks, cucumbers, the voucher stamped USED; whip to the dining table, still wobbling
const PW=1.6;
sh(T('p1')-.3,(t,r)=>{if(r<PW){const k=eio(C(r/PW));cam(lerp(600,540,k),lerp(1150,1100,k),lerp(1.2,1.04,k),t,.2);salon3(t,{});
  sm(360,1800,.9,Object.assign({t,eyes:'closed',brow:'up',mouth:'smile',look:[1,0],mask:1,towel:'#ffffff',cuke:1,armR:120,bendR:-90,holdR:(x,y)=>voucher3(x,y-30,.4,{used:C((r-.3)/.3)}),armL:20},GRAN));
  sm(730,1800,.95,Object.assign({t,eyes:'closed',brow:'up',mouth:'smile',mask:1,towel:'#f6c6d6',cuke:1,armR:30,armL:150,bendL:-30},YOU));
  label3('You + Gran, sorted 😌',C((r-.2)/.3))}
 else{const q=r-PW,k=eio(C(q/1.5));cam(lerp(600,560,k),lerp(1300,1250,k),lerp(1.3,1.18,k),t,.3);dining(t,{tilt:Math.sin(t*11)*.05});
  sm(390,1780,.74,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[1,0],armR:80,bendR:-20,armL:20},KID));
  label3('The table 🙃',C(q/.3))}});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,2.6,0));
