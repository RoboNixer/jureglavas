// 2026-12-05 14:00 HALF-HALF #9: NAGGING vs MEMOPAI (3D UP/DOWN split). Same dad, same week: top = he follows Lara with a MEGAPHONE shouting
// times tables while she wears headphones (NAG #40); bottom = one text to Memopai, a daily 17:00 reminder to Lara (she taps Accept once), she practises.
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),GX=503.4,GZ=-1.72,HX=497.5,HZ=-2.55;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:80px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1560));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
function chip(text,y,a,bg='#1e2a44',fg='#fff',cx=540){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font="900 40px 'Inter Display',Inter,'Noto Color Emoji'";const w=Math.min(720,X.measureText(text).width+64);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=18;rr(cx-w/2,y-36,w,72,36,bg,0);X.shadowColor='transparent';txt(text,cx,y+2,40,fg,0,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1062);HOMECLK.grey.visible=HOMECLK.gold.visible=false;if(typeof SUITC!='undefined')SUITC.visible=false;const r=_b3t(s,o);if(s=='home')[HOMECLK.grey,HOMECLK.gold].forEach(c=>c.visible=false);return r};
const LBL={lt:'Nagging 😩',lb:'Memopai 😌',lbY:1580};
// the dining table scene. half -1 = nagging (megaphone, headphones), 1 = calm (mug, flashcards)
function table(tt,r,half,o={}){begin3d('home');homeMood(half<0?'grey':'gold',tt);
 if(half<0){sitOn(LARA,{t:tt,x:GX,z:GZ,ry:0,y:-.22,s:.8,aR:-.9,aL:o.talk?-2.4+Math.sin(tt*9)*.3:-.9,face:o.talk?'wide:shout':'sleepy:flat',talk:o.talk?tt:0,hx:o.talk?-.1:.12,hy:o.talk?.35:Math.sin(tt*1.3)*.2,lean:o.talk?0:.18});headOn(LARA,1);
  const wx=o.walk?Math.sin(tt*1.2)*.5:0;P(DAD10,{t:tt,x:GX+.8+wx*.6,z:GZ+.05,ry:-PI/2+.35,walk:o.walk?tt:null,aR:-1.5+Math.sin(tt*14)*.05,aL:-.4+Math.sin(tt*7)*.2,face:o.hoarse?'sad:open':'wide:shout',talk:tt,shake:o.hoarse?0:.02,lean:-.05});megaOn(DAD10,1);cardsAt(GX,GZ+.55,{t:tt})}
 else{const pr=o.prac!=null?o.prac:1;sitOn(LARA,{t:tt,x:GX,z:GZ,ry:0,y:-.22,s:.8,aR:pr?-1.3:-.9,aL:-.9,face:o.face||'happy:grin',hx:.12,hy:Math.sin(tt*1.5)*.15});
  cardsAt(GX,GZ+.55,{t:tt,hold:pr&&!o.fly,fly:o.fly||0});
  if(o.dadSit)sitOn(DAD10,{t:tt,x:GX+.85,z:GZ+.1,ry:-.5,y:-.28,hold:o.phone?'phone':'mug',aR:o.phone?-1.55:-1.2,zR:.2,aL:-.5,face:o.dface||'happy:smile',hx:.1});
  else P(DAD10,{t:tt,x:GX+.8,z:GZ+.05,ry:-.6,hold:'mug',aL:-.4,aR:-1.3+Math.sin(tt*1.3)*.1,face:o.dface||'happy:smile',hy:Math.sin(tt)*.15})}
 const d=(o.d||5.0)*1.45,a=o.a||0,ly=half<0?2.02:1.02;cam3(tt,[GX+.4+Math.sin(a)*d,1.95+(o.cy||0),GZ+Math.cos(a)*d],[GX+.4,ly+(o.ly||0),GZ+.2],50,.3)}
// Memopai notification on Lara's phone (screen space)
function memoNote(cx,y,a){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.translate(cx,y+(1-eo(C(a)))*-30);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=24;rr(-200,-100,400,210,36,'#ffffff',0);X.shadowColor='transparent';
 avatar(-142,-44,34,4);txt('Memopai',-94,-58,30,'#111',0,'900 ','left');txt('Lara · 17:00',-94,-22,22,'#6b7280',0,'600 ','left');txt('✖️ 10 min times tables',-172,48,30,'#111',0,'800 ','left');X.restore()}
// Lara's lock screen with the Accept card
function acceptCard(cx,cy,a,p){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.translate(cx,cy);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=22;rr(-210,-120,420,240,32,'#ffffff',0);X.shadowColor='transparent';
 avatar(-150,-62,30,4);txt('Memopai',-108,-76,28,'#111',0,'900 ','left');txt('Dad wants to remind you',-108,-42,22,'#6b7280',0,'600 ','left');txt('✖️ Times tables · daily 17:00',-180,12,26,'#111',0,'800 ','left');
 const ok=p>.5;rr(-180,50,360,54,27,ok?'#1faa59':'#e8f7ee',0);txt(ok?'✓ Accepted':'Accept',0,78,28,ok?'#fff':'#1faa59',0,'900 ');X.restore();if(p>.3&&p<.6)tapRipple3(cx,cy+78,C((p-.3)/.3))}
function nagChip(n,a){chip('📢 NAG #'+n,885,a,'#c0392b','#fff',300)}

// A HOOK: top = megaphone dad vs Lara in headphones shouting the kid line; bottom = calm dad with a mug, Lara holds up '7×8 = 56'
function shotA(t,r,still){const R=still?1.4:r;split3UDd(t,tt=>table(tt,R,-1,{talk:!still,d:lerp(4.6,4.2,C(R/3))}),tt=>table(tt,R,1,{d:lerp(4.6,4.2,C(R/3)),a:-.1}),LBL);
 if(still){nagChip(40,1);return}nagChip(Math.min(40,36+Math.floor(r*2)),C(r/.25));popTxt([700,560],'7 × 8?! 📢',(r-.4)/1.6,'#ffd23f',60);popTxt([700,1250],'7 × 8 = 56 ✅',(r-.8)/2.4,'#ffffff',52)}
sh(0,(t,r)=>shotA(t,r,0));
// B 'Same dad. Same week. Two very different evenings.' both cameras crane back + orbit
sh(T('h1'),(t,r)=>{const dur=T('s1')-T('h1'),k=eio(C(r/dur));
 split3UDd(t,tt=>table(tt,r,-1,{d:lerp(4.2,5.6,k),a:lerp(0,-.35,k),walk:1}),tt=>table(tt,r,1,{d:lerp(4.2,5.6,k),a:lerp(0,-.35,k),dadSit:1}),LBL);nagChip(40+Math.floor(r*1.5),1)});
// C 'Her test is on Friday. So you nag. At four. At five. At six.' top: 16:00 / 17:00 / 18:00 chips pop, he circles the table; bottom calm
sh(T('s1'),(t,r)=>{const dur=T('s2')-T('s1'),k=eio(C(r/dur));
 split3UDd(t,tt=>table(tt,r,-1,{walk:1,d:lerp(5.2,4.4,k),a:lerp(.3,.1,k),hoarse:r>3.4}),tt=>table(tt,r,1,{dadSit:1,d:lerp(5.2,4.4,k),a:lerp(.3,.1,k)}),LBL);
 chip('📝 TEST: FRIDAY',885,C(r/.3)*(1-C((r-1.6)/.3)),'#1e2a44','#fff',730);
 ['16:00 📢','17:00 📢','18:00 📢'].forEach((s,i)=>chip(s,885,C((r-1.7-i*.75)/.2)*(1-C((r-2.35-i*.75)/.2)),'#c0392b','#fff',730));nagChip(44+Math.floor(r*2),1)});
// D 'Or you text Memopai once...' bottom: dad on the chair with his phone, the message + ✅; top keeps nagging
sh(T('s2'),(t,r)=>{const dur=T('s3')-T('s2');split3UDd(t,tt=>table(tt,r,-1,{walk:1,d:4.6,a:-.2,hoarse:1}),tt=>table(tt,r,1,{dadSit:1,phone:1,prac:0,d:lerp(4.6,4.0,C(r/dur)),a:.25,face:'happy:smile',dface:r>2.4?'happy:grin':'happy:smile'}),LBL);
 nagChip(52,1);steps3(1,C((r-.2)/.35),{y:1112});UI();
 waBubble(890,1360,580,"Every day at 17:00, remind Lara: 10 min times tables ✖️",1,C((r-.5)/.3),'16:02');
 chip('✅ Got it! Every day · 17:00 🔁',1566,C((r-2.3)/.3),'#ffffff','#111',540)});
// E 'Every day at five, it reminds Lara. She taps Accept, just once.' bottom: Lara's phone, Accept tapped
sh(T('s3'),(t,r)=>{const dur=T('s4')-T('s3');split3UDd(t,tt=>table(tt,r,-1,{walk:1,d:4.4,a:.2,hoarse:1}),tt=>table(tt,r,1,{dadSit:1,prac:0,d:lerp(4.2,3.7,C(r/dur)),a:-.15,face:r>2.6?'happy:grin':'wide:open'}),LBL);
 nagChip(57,1);steps3(1,1,{y:1112});acceptCard(540,1420,C((r-.3)/.3),C((r-1.6)/1.6))});
// F 'Five o'clock. Her phone pings... and she practises.' bottom: 17:00 ping, cards fly; top: hoarse dad, she still has headphones on
sh(T('s4'),(t,r)=>{const dur=T('p1')-T('s4');split3UDd(t,tt=>table(tt,r,-1,{hoarse:1,d:lerp(4.6,4.1,C(r/dur)),a:.1}),tt=>table(tt,r,1,{prac:1,fly:C((r-1.4)/1.5),d:lerp(4.6,4.1,C(r/dur)),a:-.2}),LBL);
 nagChip(61,1);popTxt([300,560],'(hoarse) 7... × 8... 😮‍💨',(r-.3)/2.6,'#ffffff',40);
 memoNote(540,1420,C((r-.6)/.3)*(1-C((r-1.6)/.3)));steps3(r<1.7?2:3,1,{y:1112,labels:['You text Memopai 💬','Lara gets a ping ⏰','She practises ✅']});
 popTxt([700,1250],'7 × 8 = 56 ✅',(r-1.8)/1.6,'#ffd23f',56)});
// G 'You're her dad again. Not her alarm clock.' warm half takes over the screen, orbit, high five
sh(T('p1'),(t,r)=>{const dy=lerp(960,0,eio(C((r-.2)/1.0)));if(dy<500)capLow();
 split3UDd(t,tt=>table(tt,r,-1,{hoarse:1}),tt=>{const hf=C((r-1.4)/.4);table(tt,r,1,{prac:0,fly:1,d:lerp(5.0,5.8,eio(C(r/2.6))),a:lerp(-.35,.15,eio(C(r/2.6))),ly:dy<10?.45:0,face:'happy:grin',dface:'happy:grin'});
  if(hf>0){LARA.AL.rotation.x=-2.8*hf;DAD10.AR.rotation.x=-2.8*hf}},Object.assign({dy},LBL));
 sparkles(540,820,C((r-1.4)/1.2),14,340);chip('Practised every day 😌',460,C((r-1.4)/.35),'#1faa59')});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
sh(1000,(t,r)=>shotA(t,1.4,1));
