// 2026-11-30 14:00 HALF-HALF "Did you cut your fringe with the KITCHEN scissors?!"
// craft ladder (look3.js): sm o.chop (wonky self-cut fringe), salon3() hair-salon set, salonChair3(), scissors3(), hairBits3(), apptCard3(), partyBack3()
const YOU={hair:'bob',hairc:'#1e1410',col:'#e8c39e',jumper:'#2a9d8f',lashes:1};
const BRO={hair:'curl',hairc:'#1e1410',col:'#e8c39e',jumper:'#ffb000'};
const STY={hair:'afro',hairc:'#2a1a14',col:'#8a5a3c',jumper:'#2b2b33',lashes:1};
function withDY(dy,f){const c0=cam;cam=(cx,cy,z,t,a,rot)=>c0(cx,cy+dy,z*.93,t,a,rot);try{f()}finally{cam=c0}}
const LT='Without Memopai 😩',LB='With Memopai 😌',SP={lt:LT,lb:LB,lbY:1570};
function phoneH(hx,hy,rot=-.15,on=0){X.save();X.translate(hx,hy-30);X.rotate(rot);if(on)glow(0,0,130,'130,240,160',.5);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,on?'#25d366':'#3a4a66',0);X.restore()}
function bath(t,grey){bathroom(t,{shower:0,dim:grey?.8:0});X.save();X.globalAlpha=grey?.5:1;rr(150,300,220,330,20,'#ffffff',7);for(let k=0;k<4;k++)rr(175+k*50,560-k*30,34,60+k*30,8,['#e2508a','#5ab0d8','#ffd23f','#7fc49a'][k],4);X.restore();
 rr(780,360,200,120,14,'#f4f6f8',6);if(!grey)glow(880,420,160,'255,230,160',.35);circ(880,560,26,'#7fc49a',5);for(let k=0;k<3;k++){X.save();X.translate(860+k*20,540);X.rotate(-.5+k*.5);X.fillStyle='#4a9a5a';X.beginPath();X.ellipse(0,-40,12,36,0,0,7);X.fill();X.restore()}}
function counter(){rr(260,1420,560,90,20,'#ffffff',7);X.fillStyle='#dfe7ee';X.beginPath();X.ellipse(540,1440,170,26,0,0,7);X.fill();rr(520,1360,40,70,8,'#b8c4cf',5);rr(200,1500,680,400,0,'#c9d6de',7)}

// ---------- A: Thursday night, bathroom (camera = the mirror). top: wonky fringe + kitchen scissors, brother shouts; bottom: neat bob, brother thumbs up ----------
function topA(t,r){const u=eio(C((r-.4)/2.4));cam(lerp(560,520,u),lerp(1060,1180,u),lerp(1.5,1.08,u),t,.12);bath(t,1);
 sm(540,1760,.96,Object.assign({t,chop:1,eyes:'open',brow:'worried',mouth:'wavy',sweat:1,look:[.3,0],armL:20,armR:150,bendR:-70,holdR:(x,y)=>scissors3(x,y,.55,{open:.5+Math.sin(t*5)*.3,rot:-1.9,kitchen:1})},YOU));
 counter();
 sm(240,1700,.7,Object.assign({t,eyes:'open',brow:'up',mouth:r<2.4?'open':'o',talk:r<2.4?t:null,look:[.7,-.3],armR:120+Math.sin(t*7)*6,bendR:-10,armL:20},BRO))}
function botA(t,r){cam(lerp(520,560,eio(r/5)),1180,1.08,t,.1);bath(t,0);
 sm(540,1760,.96,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[.2,-.2],armL:20,armR:140,bendR:-80,tilt:Math.sin(t*2)*4},YOU));counter();
 sm(250,1760,.68,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.7,-.4],armR:150,bendR:-30,armL:20},BRO));if(r>.8)sparkles(540,860,C((r-.8)/.8),8,200)}
function ovA(t,r){return (tt,y0,y1)=>{const a=C((r-.2)/.3)*(1-C((r-4.6)/.3));if(a>0)splitTag('Thursday night 🌙',470,y0+800,'#5a6f9a','#fff',a)}}
sh(0,(t,r)=>{capMid(1040);splitPanel3(t,tt=>withDY(90,()=>topA(tt,r)),tt=>botA(tt,r),Object.assign({ovT:ovA(t,r)},SP))});

// ---------- B: six weeks ago, salon reception: the stylist hands you the card THU 10:00 (tracking walk in). top thinks 'I'll remember 🙃' ----------
function salonDesk(){rr(640,1330,460,40,10,'#8a5a3c',6);rr(660,1370,420,330,10,'#e2508a',7);txt('✂️',870,1500,60,'#fff',0,'400 ')}
function bookB(t,r,top){const u=eio(C(r/1.6));cam(lerp(360,600,u),1200,1.06,t,.1);salon3(t,{grey:top,clock:[11,20],dryer:0});
 sm(880,1700,.84,Object.assign({t,eyes:'happy',brow:'up',mouth:r<1.4?'open':'smile',talk:r<1.4?t:null,look:[-.6,0],armL:r>.8&&r<2.4?95:20,bendL:-10,holdL:r>.8&&r<2.4?(x,y)=>apptCard3(x-40,y,.5,{rot:-.1}):null,armR:-20},STY));
 salonDesk();
 const yx=lerp(200,520,u),got=r>=2.4;sm(yx,1760,.96,Object.assign({t,walk:u<1?t:null,eyes:'happy',brow:'up',mouth:'smile',look:[.6,-.1],armR:got?-60:-20,bendR:got?60:0,holdR:got?(x,y)=>apptCard3(x+10,y-10,.45,{rot:.2}):null},YOU));
 if(top){const a=C((r-2.6)/.3);thought3(yx+60,760,150,a,yx+40,880,(x,y)=>txt("I'll remember 🙃",x,y,44,'#151515',0,'900 '))}}
function agoT(t,r,dy){return (tt,y0,y1)=>{const a=C(r/.25)*(1-C((r-3.7)/.3));if(a>0)splitTag('6 weeks ago 📅',165,y0+dy,'#e2508a','#fff',a)}}
sh(T('s1')-.08,(t,r)=>{capMid(1040);splitPanel3(t,tt=>withDY(90,()=>bookB(tt,r,1)),tt=>bookB(tt,r,0),Object.assign({ovT:agoT(t,r,800)},SP))});

// ---------- C: outside the salon window (street). top: strolls off, the card slips into a bin; bottom: voice-notes Memopai ----------
function street(t,top){salon3(t,{grey:top,dryer:0,clock:0})}
function topC(t,r){cam(lerp(420,600,C(r/3.6)),1220,1.08,t,.1);street(t,1);const u=eio(C((r-.3)/2.4));
 sm(lerp(420,760,u),1760,.96,Object.assign({t,walk:u>0&&u<1?t:null,eyes:'happy',lid:.3,brow:'flat',mouth:'smirk',look:[.5,0],flip:1,armL:30,armR:-30},YOU));
 const cp=C((r-1)/.8);if(cp>0&&cp<1)apptCard3(lerp(560,640,cp),lerp(1350,1640,cp*cp),.35,{rot:cp*3});rr(600,1600,110,150,12,'#6b7280',6);rr(590,1585,130,26,8,'#4b5563',5)}
function botC(t,r){cam(lerp(420,460,C(r/3)),1200,1.08,t,.1);street(t,0);const up=eo(C(r/.4));
 sm(440,1760,.96,Object.assign({t,eyes:'open',brow:'up',mouth:r<1.6?'open':'smile',talk:r<1.6?t:null,look:[.4,-.2],armR:lerp(-20,140,up),bendR:-120,holdR:(x,y)=>phoneH(x,y,-.3,1),armL:-60,bendL:60,holdL:(x,y)=>apptCard3(x-10,y,.4,{rot:-.2})},YOU));
 if(r<1.7)for(let k=0;k<3;k++){X.save();X.globalAlpha=.6*(1-((t*2+k/3)%1));X.strokeStyle='#25d366';X.lineWidth=6;X.beginPath();X.arc(500,860,40+((t*2+k/3)%1)*90,-.7,.7);X.stroke();X.restore()}
 const mp=C((r-1.6)/.5);if(mp>0)memo(760,1500,.42,{t,wave:1,hop:mp,glow:1})}
function chatC(t,r){return (tt,y0,y1)=>{const y=y0+150;
 waBubble(885,y,470,'🎤 0:04  “Thursday at 9, remind me: hairdresser at 10 ✂️”',1,C((r-.2)/.3),'11:24');
 if(r>1.5)waBubble(455,y+250,450,'✅ Got it! Thu 09:00 · ✂️ Hairdresser at 10',0,C((r-1.5)/.3),'11:24')}}
sh(T('s2')-.08,(t,r)=>{capMid(1040);splitPanel3(t,tt=>withDY(90,()=>topC(tt,r)),tt=>botC(tt,r),Object.assign({ovB:chatC(t,r)},SP))});

// ---------- D: Thursday 10:00 in the salon. top: empty chair, stylist taps her wrist at the clock; bottom: ping -> you in the chair, blow-dry ----------
function topD(t,r){cam(lerp(820,620,eio(C(r/3))),1200,lerp(1.25,1.08,eio(C(r/3))),t,.1);salon3(t,{grey:1,clock:[10,0]});salonChair3(380,1760,.9,{col:'#b0a0a8'});
 sm(700,1760,.92,Object.assign({t,eyes:'open',lid:.4,brow:'angry',mouth:'frown',look:[-.6,-.3],armL:110,bendL:-60,armR:-110+Math.sin(t*6)*10,bendR:90,tilt:-3},STY))}
function botD(t,r){const u=eio(C(r/2.5));cam(lerp(560,520,u),1200,lerp(1.0,1.12,u),t,.1);salon3(t,{clock:[10,0]});salonChair3(380,1760,.9);
 sm(380,1530,.8,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.3,-.1],armL:20,armR:-20,legL:82,kneeL:82,legR:-82,kneeR:-82,noshadow:1},YOU));
 sm(650,1760,.92,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[-.6,-.3],armL:120+Math.sin(t*8)*12,bendL:-40,holdL:(x,y)=>{rr(x-60,y-30,90,50,16,'#e2508a',5);rr(x-30,y+10,30,60,8,'#2b2b33',4);for(let k=0;k<3;k++){X.save();X.globalAlpha=.5*(1-((t*3+k/3)%1));X.strokeStyle='#fff';X.lineWidth=5;X.beginPath();X.arc(x-80-((t*3+k/3)%1)*60,y-5,20,2.2,4.1);X.stroke();X.restore()}},armR:-20},STY));
 if(r>1.4)sparkles(380,620,C((r-1.4)/.8),8,180)}
function pingD(t,r){return (tt,y0,y1)=>{const p=C((r-.05)/.3)*(1-C((r-1.5)/.2));if(p>0){X.save();X.globalAlpha=C(p*2);const yy=y0+150+lerp(-60,0,eo(p));X.shadowColor='rgba(0,0,0,.3)';X.shadowBlur=20;rr(160,yy,740,150,34,'rgba(250,250,252,.98)',5);X.shadowColor='transparent';avatar(240,yy+75,48,4);
  txt('Memopai · Thu 09:00',300,yy+48,30,'#6b7280',0,'700 ','left');txt('⏰ Hairdresser at 10 ✂️',300,yy+100,38,'#151515',0,'800 ','left');X.restore()}}}
function thuT(t,r){return (tt,y0,y1)=>{const a=C(r/.25)*(1-C((r-4)/.3));if(a>0)splitTag('Thursday 10:00',165,y0+800,'#5a6f9a','#fff',a)}}
sh(T('s3')-.08,(t,r)=>{capMid(1040);splitPanel3(t,tt=>withDY(90,()=>topD(tt,r)),tt=>botD(tt,r),Object.assign({ovT:thuT(t,r),ovB:pingD(t,r)},SP))});

// ---------- E: Thursday night again, push-in. top: snip... the fringe falls; bottom: you twirl your new hair in the mirror ----------
function topE(t,r){const u=eio(C(r/2.2));cam(540,lerp(1150,1000,u),lerp(1.1,1.6,u),t,.08);bath(t,1);const snip=r>1.6;
 sm(540,1760,.96,Object.assign({t,chop:snip?1:0,eyes:snip?'open':'open',brow:snip?'worried':'flat',mouth:snip?'o':'wavy',sweat:snip?1:0,look:[0,-.4],armL:20,armR:160,bendR:-95,holdR:(x,y)=>scissors3(x,y,.55,{open:snip?0:.6,rot:-1.6,kitchen:1})},YOU));
 hairBits3(540,880,C((r-1.6)/1.2));counter()}
function botE(t,r){cam(lerp(540,560,C(r/3)),1180,1.08,t,.1);bath(t,0);
 sm(540,1760,.96,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.2,-.2],armL:20,armR:150,bendR:-60,tilt:Math.sin(t*3)*8},YOU));counter();if(r>.6)sparkles(540,860,C((r-.6)/.8),10,220)}
function ovE(t,r){return (tt,y0,y1)=>{if(r>1.6&&r<3.4)splitTag('✂️ SNIP',165,y0+800,'#e2353a','#fff',C((r-1.6)/.2))}}
sh(T('k1')-.08,(t,r)=>{capMid(1040);splitPanel3(t,tt=>withDY(90,()=>topE(tt,r)),tt=>botE(tt,r),Object.assign({ovT:ovE(t,r)},SP))});

// ---------- F: Friday, Christmas party photo wall. top: you in a beanie, brother giggles; bottom: shiny hair, camera flash -> the warm half takes over ----------
function topF(t,r){cam(540,1180,1.08,t,.1);partyBack3(t,{grey:1});
 sm(560,1760,.96,Object.assign({t,beanie:'#9aa0a8',eyes:'open',lid:.4,brow:'flat',mouth:'wavy',look:[-.3,0],armL:20,armR:-20},YOU));
 sm(280,1760,.68,Object.assign({t,eyes:'closed',brow:'up',mouth:'grin',look:[.7,-.3],armR:110,bendR:-120,armL:-110,bendL:120,tilt:Math.sin(t*12)*5},BRO))}
function sortedF(t,r){cam(lerp(560,540,C(r/2)),lerp(1200,1150,C(r/2)),lerp(1.08,1.0,eo(r/2)),t,.1);partyBack3(t,{});
 sm(560,1760,.96,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.1,-.2],armL:150,bendL:-30,armR:-20,tilt:Math.sin(t*2)*4},YOU));
 sm(280,1760,.68,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.7,-.4],armR:150,bendR:-30,armL:20},BRO));
 const fl=Math.max(0,1-Math.abs(r-1.2)/.15);if(fl>0){X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=fl*.8;X.fillStyle='#fff';X.fillRect(0,0,1080,1920);X.restore()}if(r>1.2)sparkles(560,860,C((r-1.2)/.8),10,240)}
sh(T('p1')-.08,(t,r)=>{const d=lerp(960,0,eio(C((r-1.1)/.9)));if(d<300)capLow();else capMid(1040);
 splitPanel3(t,tt=>withDY(90,()=>topF(tt,r)),tt=>sortedF(tt,r),Object.assign({div:d},SP));if(r>2.1)label3('You, sorted 😌',C((r-2.1)/.2))});
sh(T('cta'),(t,r)=>{capLow();endcard(t,r)});
function topCv(t){cam(560,870,1.55,t,0);bath(t,1);sm(560,1760,.96,Object.assign({t,chop:1,eyes:'open',brow:'worried',mouth:'wavy',sweat:1,look:[.3,0],armL:20,armR:150,bendR:-70,holdR:(x,y)=>scissors3(x,y,.55,{open:.6,rot:-1.9,kitchen:1})},YOU));hairBits3(560,1000,.5);counter()}
sh(1000,(t,r)=>{capMid(1040);splitPanel3(t,tt=>topCv(tt),tt=>botA(tt,3.0),SP)});
