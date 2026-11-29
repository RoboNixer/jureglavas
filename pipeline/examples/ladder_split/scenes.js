// 2026-11-29 14:00 HALF-HALF "Dad... the neighbour wants her ladder back. Since August!"
// craft ladder (look3.js): sm hair 'bald' (+head shine, side tufts), ladder3() (ivy, robin nest, cobweb), litHouse3() (fairy-lit or dark house front), xmasStreet3() (dusk Christmas street: stars, lit far roofs, lamp post, fences, passer-by + dog)
const YOU={hair:'bald',hairc:'#3a2a20',beard:1,beardc:'rgba(58,42,32,.92)',col:'#f0c8a8',jumper:'#2f6f8f'};
const KID={hair:'curl',hairc:'#1e1410',col:'#8a5a3c',jumper:'#d94a4a'};
const NB={hair:'bun',hairc:'#c9c9d2',col:'#e8c0a0',jumper:'#9a4a6a',lashes:1};
function withDY(dy,f){const c0=cam;cam=(cx,cy,z,t,a,rot)=>c0(cx,cy+dy,z*.93,t,a,rot);try{f()}finally{cam=c0}}
const LT='Without Memopai 😩',LB='With Memopai 😌',SP={lt:LT,lb:LB,lbY:1570};
function neighbour(x,y,s,o={}){sm(x,y,s,Object.assign({t:o.t},NB,o));const fl=o.flip?-1:1,lk=o.look||[0,0];specs(x+(lk[0]||0)*20*s*fl,y-845*s+82*s+(lk[1]||0)*10*s,s)}
function lightsBox(x,y,s){X.save();X.translate(x,y);X.scale(s,s);rr(-70,-50,140,90,8,'#c99a5a',5);txt('LIGHTS',0,0,24,'#5a3a20',0,'900 ');X.restore();fairyLights3(x-60*s,y-50*s,x+60*s,y-50*s,-30*s,0,4)}
function phoneH(hx,hy,rot=-.15,on=0){X.save();X.translate(hx,hy-30);X.rotate(rot);if(on)glow(0,0,130,'130,240,160',.5);rr(-36,-62,72,124,12,'#1b1b1f',5);rr(-28,-52,56,104,7,on?'#25d366':'#3a4a66',0);X.restore()}
function mug(x,y){rr(x-22,y-40,44,46,8,'#e2353a',4);X.save();X.globalAlpha=.4;for(let k=0;k<2;k++){X.strokeStyle='#fff';X.lineWidth=4;X.beginPath();X.moveTo(x-6+k*12,y-48);X.quadraticCurveTo(x+6+k*12,y-70,x-4+k*12,y-92);X.stroke()}X.restore()}
function leaves(t,a=1){for(let k=0;k<14;k++){const ph=(t*.25+k/14)%1;X.save();X.globalAlpha=a*(1-ph*.6);X.translate(-200+rnd(k)*1500+Math.sin(t*2+k)*60,400+ph*1400);X.rotate(t*2+k);X.fillStyle=['#e2853a','#c9502a','#e2b03a'][k%3];X.beginPath();X.ellipse(0,0,18,9,0,0,7);X.fill();X.restore()}}

// ---------- A: December dusk. top: kid shouts, neighbour's house the only dark one, ladder in YOUR garden; bottom: her house blazing, she's up the ladder ----------
function topA(t,r){const z=lerp(1.45,1.05,eio(C((r-.6)/2.2)));cam(lerp(360,560,eio(C((r-.6)/2.2))),lerp(1050,1180,eio(C((r-.6)/2.2))),z,t,.12);
 xmasStreet3(t,{grey:1,lit:[1,1,0,1]});
 neighbour(860,1650,.62,{t,eyes:'open',lid:.35,brow:'angry',mouth:'frown',armL:150,bendL:-120,armR:-150,bendR:120,look:[-.6,0]});lightsBox(860,1440,.6);
 ladder3(250,1760,.62,{t,rot:.14,ivy:1,nest:1,web:1});
 sm(580,1760,.96,Object.assign({t,eyes:'open',brow:'worried',mouth:'wavy',sweat:1,look:[-.5,0],armL:20,armR:-25,lean:-4},YOU));
 sm(340,1760,.68,Object.assign({t,eyes:'open',brow:'up',mouth:r<2.7?'open':'o',talk:r<2.7?t:null,look:[.7,-.3],armR:110+Math.sin(t*7)*6,bendR:-10,armL:20},KID))}
function botA(t,r){cam(lerp(520,600,eio(r/6)),1180,1.05,t,.1);xmasStreet3(t,{lit:[1,1,1,1]});
 ladder3(1000,1490,.62,{t,rot:-.04});neighbour(1000,1250,.55,{t,eyes:'happy',brow:'up',mouth:'smile',armR:130+Math.sin(t*3)*20,bendR:-20,armL:160,bendL:-40});
 sm(470,1760,.96,Object.assign({t,eyes:'happy',brow:'up',mouth:'smile',look:[.6,-.4],armL:20,armR:-100,bendR:110,holdR:(x,y)=>mug(x,y)},YOU));
 sm(300,1760,.68,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.7,-.5],armR:140+Math.sin(t*6)*18,bendR:-20,armL:20},KID));
 if(r>1)sparkles(1000,900,C((r-1)/.8),6,200)}
function ovA(t,r){return (tt,y0,y1)=>{const a=C((r-.2)/.3)*(1-C((r-2.6)/.3));if(a>0)splitTag('Since August 🍂',165,y0+470,'#ff8a3d','#fff',a)}}
sh(0,(t,r)=>{capMid(1040);splitPanel3(t,tt=>withDY(230,()=>topA(tt,r)),tt=>botA(tt,r),Object.assign({tagA:C(r/.3),ovT:ovA(t,r)},SP))});

// ---------- B: 'a robin lives on it now' — top crane up the ivy ladder to the nest; bottom: same fence, empty, tidy ----------
function topB(t,r){const u=eio(C(r/2.4));cam(lerp(300,330,u),lerp(1600,1180,u),lerp(1.5,1.75,u),t,.08);xmasStreet3(t,{grey:1,lit:[1,1,0,1],walker:0});
 ladder3(300,1760,1.0,{t,rot:.1,ivy:1,nest:1,web:1,hop:r>1.6?C((r-1.6)/.3)*(1-C((r-2)/.3)):0})}
function botB(t,r){cam(lerp(300,360,C(r/3)),1500,1.4,t,.08);xmasStreet3(t,{lit:[1,1,1,1],walker:0});
 rr(250,1690,110,80,10,'#c9663a',5);for(let k=0;k<5;k++)circ(280+k*14,1670-Math.abs(k-2)*14,20,['#e2353a','#ffd23f','#e2508a'][k%3],4);robin3(470,1730,.5,{t,mood:'happy',hop:Math.max(0,Math.sin(t*4))*.5})}
function ovB(t,r){return (tt,y0,y1)=>{const a=C((r-.3)/.3)*(1-C((r-2.8)/.3));if(a>0)splitTag('New tenant 🐦',165,y0+470,'#3a8a4a','#fff',a)}}
sh(T('k1')-.08,(t,r)=>{capMid(1040);splitPanel3(t,tt=>topB(tt,r),tt=>botB(tt,r),Object.assign({ovT:ovB(t,r)},SP))});

// ---------- C: August, sunny. she hands the ladder over the fence, you walk it home (tracking pan). top thinks 'I'll remember 🙃' ----------
function augC(t,r,top){const u=eio(C((r-.5)/2.2)),yx=lerp(820,420,u);cam(lerp(780,460,u),1200,1.08,t,.1);xmasStreet3(t,{day:1,walker:0});
 neighbour(1000,1650,.62,{t,eyes:'happy',brow:'up',mouth:r<1?'open':'smile',talk:r<1?t:null,look:[-.6,0],armL:r<.8?100:20,armR:-20});
 sm(yx,1760,.96,Object.assign({t,walk:u>0&&u<1?t:null,eyes:'happy',brow:'up',mouth:'smile',look:[.5,-.2],flip:u>0&&u<1?1:0,armR:-80,bendR:20,holdR:(x,y)=>ladder3(x+20,y+160,.42,{rot:-.15})},YOU));
 if(top){const a=C((r-1.9)/.3);thought3(yx+200,800,150,a,yx+200,890,(x,y)=>txt("I'll remember 🙃",x,y,44,'#151515',0,'900 '))}}
function augOv(t,r,dy){return (tt,y0,y1)=>{const a=C(r/.25)*(1-C((r-3.3)/.3));if(a>0)splitTag('August ☀️',165,y0+dy,'#ff8a3d','#fff',a)}}
sh(T('s1')-.08,(t,r)=>{capMid(1040);splitPanel3(t,tt=>withDY(230,()=>augC(tt,r,1)),tt=>augC(tt,r,0),Object.assign({ovT:augOv(t,r,470),ovB:augOv(t,r,330)},SP))});

// ---------- D: top drops the ladder against the fence and strolls off; bottom voice-notes Memopai ----------
function topD(t,r){cam(lerp(420,380,C(r/3)),1220,1.1,t,.1);xmasStreet3(t,{day:1,walker:0});ladder3(190,1760,.62,{t,rot:.18});
 const u=eio(C((r-.6)/2));sm(lerp(420,620,u),1760,.96,Object.assign({t,walk:u>0&&u<1?t:null,eyes:'happy',lid:.3,brow:'flat',mouth:'smirk',look:[.5,0],armL:30,armR:-30},YOU))}
function botD(t,r){cam(lerp(420,460,C(r/3)),1200,1.1,t,.1);xmasStreet3(t,{day:1,walker:0});ladder3(190,1760,.62,{t,rot:.18});const up=eo(C(r/.4));
 sm(440,1760,.96,Object.assign({t,eyes:'open',brow:'up',mouth:r<1.6?'open':'smile',talk:r<1.6?t:null,look:[.4,-.2],armR:lerp(-20,140,up),bendR:-120,holdR:(x,y)=>phoneH(x,y,-.3,1)},YOU));
 if(r<1.7)for(let k=0;k<3;k++){X.save();X.globalAlpha=.6*(1-((t*2+k/3)%1));X.strokeStyle='#25d366';X.lineWidth=6;X.beginPath();X.arc(500,860,40+((t*2+k/3)%1)*90,-.7,.7);X.stroke();X.restore()}
 const mp=C((r-1.6)/.5);if(mp>0)memo(720,1500,.42,{t,wave:1,hop:mp,glow:1})}
function chatD(t,r){return (tt,y0,y1)=>{const y=y0+150;
 waBubble(885,y,460,'🎤 0:04  “Saturday at 10, remind me: give the ladder back next door 🪜”',1,C((r-.2)/.3),'11:02');
 if(r>1.5)waBubble(455,y+250,450,'✅ Got it! Sat 10:00 · 🪜 Ladder back next door',0,C((r-1.5)/.3),'11:02')}}
sh(T('s2')-.08,(t,r)=>{capMid(1040);splitPanel3(t,tt=>withDY(230,()=>topD(tt,r)),tt=>botD(tt,r),Object.assign({ovB:chatD(t,r)},SP))});

// ---------- E: Saturday 10:00. top naps in a deck chair, leaves pile on the ladder; bottom: ping -> carry it back -> she hands you a cake tin ----------
function topE(t,r){cam(lerp(420,460,C(r/3)),1220,1.12,t,.1);xmasStreet3(t,{day:1,walker:0});ladder3(190,1760,.62,{t,rot:.18,ivy:.35});
 rr(470,1640,280,30,8,'#3a7ac9',5);line([[490,1670],[530,1780]],8,'#151515');line([[730,1670],[690,1780]],8,'#151515');line([[740,1640],[780,1420]],10,'#3a7ac9');
 sm(610,1880,.8,Object.assign({t,eyes:'closed',brow:'flat',mouth:'o',tilt:-14+Math.sin(t*1.5)*3,armL:30,armR:-30,legL:82,kneeL:82,legR:-82,kneeR:-82},YOU));zz(700,1080,t);leaves(t,.9)}
function zz(x,y,t){for(let k=0;k<3;k++){const ph=(t*.6+k/3)%1;X.save();X.globalAlpha=1-ph;txt('z',x+ph*110,y-ph*200,40+ph*40,'#3a4a66',8,'900 ');X.restore()}}
function botE(t,r){const u=eio(C((r-.9)/1.3));cam(lerp(420,720,u),1200,1.1,t,.1);xmasStreet3(t,{day:1,walker:0});
 neighbour(1000,1650,.62,{t,eyes:'happy',brow:'up',mouth:r>2?'grin':'smile',look:[-.6,0],armL:r>2?95:20,bendL:-20,armR:-20,holdL:r>2?(x,y)=>{ell(x-20,y,60,24,'#c9302a',5);txt('🍪',x-20,y-6,36,'#fff',0,'400 ')}:null});
 if(r<.9){sm(420,1760,.96,Object.assign({t,eyes:'open',brow:'up',mouth:'o',look:[.4,-.2],armR:120,bendR:-110,holdR:(x,y)=>phoneH(x,y,-.2,1)},YOU));ladder3(190,1760,.62,{t,rot:.18});glow(520,1000,150,'130,240,160',.5)}
 else sm(lerp(420,800,u),1760,.96,Object.assign({t,walk:u<1?t:null,eyes:'happy',brow:'up',mouth:'grin',look:[.6,-.2],armR:-80,bendR:20,holdR:(x,y)=>ladder3(x+20,y+160,.42,{rot:-.15})},YOU))}
function pingE(t,r){return (tt,y0,y1)=>{const p=C((r-.05)/.3)*(1-C((r-1.1)/.2));if(p>0){X.save();X.globalAlpha=C(p*2);const yy=y0+150+lerp(-60,0,eo(p));X.shadowColor='rgba(0,0,0,.3)';X.shadowBlur=20;rr(160,yy,740,150,34,'rgba(250,250,252,.98)',5);X.shadowColor='transparent';avatar(240,yy+75,48,4);
  txt('Memopai · Sat 10:00',300,yy+48,30,'#6b7280',0,'700 ','left');txt('⏰ Ladder back next door 🪜',300,yy+100,38,'#151515',0,'800 ','left');X.restore()}}}
function satT(t,r){return (tt,y0,y1)=>{const a=C(r/.25)*(1-C((r-2.4)/.3));if(a>0)splitTag('Saturday 10:00',165,y0+470,'#5a6f9a','#fff',a)}}
sh(T('s3')-.08,(t,r)=>{capMid(1040);splitPanel3(t,tt=>withDY(230,()=>topE(tt,r)),tt=>botE(tt,r),Object.assign({ovT:satT(t,r),ovB:pingE(t,r)},SP))});

// ---------- F: December dusk, crane down from the roofs. top: her house the only dark one, she sighs in the doorway; bottom: she hangs the last string from the ladder ----------
function topF(t,r){const u=eio(C(r/2.6));cam(lerp(960,940,u),lerp(900,1260,u),lerp(1.2,1.0,u),t,.1);xmasStreet3(t,{grey:1,lit:[1,1,0,1]});
 neighbour(950,1640,.6,{t,eyes:'open',lid:.5,brow:'sad',mouth:'frown',look:[-.4,.3],armL:150,bendL:-120,armR:-150,bendR:120});lightsBox(950,1440,.6);ladder3(190,1760,.62,{t,rot:.18,ivy:1,nest:1})}
function botF(t,r){const u=eio(C(r/2.6));cam(lerp(960,940,u),lerp(900,1260,u),lerp(1.2,1.0,u),t,.1);xmasStreet3(t,{lit:[1,1,1,1]});
 ladder3(1000,1490,.62,{t,rot:-.04});neighbour(1000,1250,.55,{t,eyes:'happy',brow:'up',mouth:'grin',armR:150+Math.sin(t*3)*15,bendR:-20,armL:160,bendL:-40});if(r>1.4)sparkles(960,800,C((r-1.4)/.8),8,260)}
function decT(t,r,dy){return (tt,y0,y1)=>{const a=C(r/.25)*(1-C((r-3)/.3));if(a>0)splitTag('December 🎄',165,y0+dy,'#c9302a','#fff',a)}}
sh(T('s4')-.08,(t,r)=>{capMid(1040);splitPanel3(t,tt=>withDY(230,()=>topF(tt,r)),tt=>botF(tt,r),Object.assign({ovT:decT(t,r,470),ovB:decT(t,r,330)},SP))});

// ---------- G: the lit half takes over: she waves from the ladder, you + kid wave back, the robin flies across ----------
function sortedG(t,r){cam(lerp(640,600,C(r/2)),lerp(1200,1150,C(r/2)),lerp(1.05,1.0,eo(r/2)),t,.1);xmasStreet3(t,{lit:[1,1,1,1]});
 ladder3(1000,1490,.62,{t,rot:-.04});neighbour(1000,1250,.55,{t,eyes:'happy',brow:'up',mouth:'grin',armR:150+Math.sin(t*6)*25,bendR:-20,armL:160,bendL:-40});
 sm(500,1760,.96,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.6,-.4],armR:150+Math.sin(t*6+1)*20,bendR:-20,armL:-100,bendL:110,holdL:(x,y)=>mug(x,y)},YOU));
 sm(330,1760,.68,Object.assign({t,eyes:'happy',brow:'up',mouth:'grin',look:[.7,-.5],armR:150+Math.sin(t*7)*20,bendR:-20,armL:20},KID));
 robin3(lerp(200,900,C(r/2)),lerp(900,760,C(r/2)),.45,{t,flap:1,mood:'happy'});if(r>.9)confetti?.(t,C((r-.9)/.6))}
sh(T('p1')-.08,(t,r)=>{const d=lerp(960,0,eio(r/.9));if(d<300)capLow();else capMid(1040);
 splitPanel3(t,tt=>withDY(230,()=>topF(tt,2.6)),tt=>sortedG(tt,r),Object.assign({div:d},SP));if(r>.95)label3('You, sorted 😌',C((r-.95)/.2))});
sh(T('cta'),(t,r)=>{capLow();endcard(t,r)});
sh(1000,(t,r)=>{capMid(1040);splitPanel3(t,tt=>withDY(230,()=>topA(tt,3.0)),tt=>botA(tt,3.0),SP)});
