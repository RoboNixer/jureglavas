// 2026-12-11 14:00 HALF-HALF #15: "I'll do it later" vs MEMOPAI (3D UP/DOWN split). Same dad, same house, same Christmas lights.
// Top: he said 'off before bed', fell asleep; 03:00 the house blazes, the kid shouts, the rooster crows because it thinks it's morning.
// Bottom: he texted Memopai 'Every night at 23:00 remind me: Christmas lights off', 23:00 ping, plug out; 03:00 the street sleeps.
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),HX=600;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:80px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1560));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
function chip(text,y,a,bg='#1e2a44',fg='#fff',cx=540){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font="900 40px 'Inter Display',Inter,'Noto Color Emoji'";const tw=X.measureText(text).width,w=Math.min(720,tw+64);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=18;
 rr(cx-w/2,y-38,w,76,38,bg,0);X.shadowColor='transparent';const k=Math.min(1,(w-64)/tw);X.translate(cx,y+2);X.scale(k,k);txt(text,0,0,40,fg,0,'900 ');X.restore()}
function memoNote(cx,y,a,title,body){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.translate(cx,y+(1-eo(C(a)))*-30);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=24;rr(-250,-95,500,200,36,'#ffffff',0);X.shadowColor='transparent';
 avatar(-192,-40,34,4);txt('Memopai',-144,-54,30,'#111',0,'900 ','left');txt(title,-144,-18,22,'#6b7280',0,'600 ','left');txt(body,-220,50,30,'#111',0,'800 ','left');X.restore()}
function zzz(x,y,t,a=1){if(a<=0)return;UI();X.save();for(let i=0;i<3;i++){const ph=(t*.6+i/3)%1;X.globalAlpha=a*(1-ph);txt('z',x+ph*60+i*8,y-ph*110,30+i*10+ph*14,'#eaf2ff',8,'900 ')}X.restore()}
function starsTw(t,y0,h,a=1){UI();X.save();for(let i=0;i<26;i++){const x=120+(i*173.7)%840,y=y0+(i*97.3)%h;X.globalAlpha=a*(.35+.65*Math.abs(Math.sin(t*1.7+i)));X.fillStyle='#fffbe6';X.beginPath();X.arc(x,y,2+(i%3),0,7);X.fill()}X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1062);return _b3t(s,o)};
const LBL={lt:"“I'll do it later” 😩",lb:'Memopai 😌',lbY:1580,grey:0};

// the house front framed for one half. mode: 'blaze' (03:00 lights on, chaos) | 'dark' (03:00 lights off, asleep) | 'eve' (22:00 lights on, normal)
function yard(tt,mode,o={}){const half=o.half||(mode=='blaze'?-1:1);begin3d('house',{bg:0x0e1630});houseSnow(1);TAPE.visible=false;
 const lk=o.lk!=null?o.lk:(mode=='dark'?0:1);houseDark(tt,mode=='dark'?(o.dk!=null?o.dk:1):(mode=='blaze'?.2:0));COPS.forEach(g=>g.visible=false);COPL.forEach(l=>l.intensity=0);lightsOn(lk,tt,{chase:mode=='blaze',boost:mode=='blaze'?1.25:1});
 if(mode=='blaze'){HEMI.intensity=.75;HEMI.color.set(0xffd6b0)}else if(mode=='dark'){HEMI.intensity=.42;HEMI.color.set(0x7f95e8);SUN.intensity=.3}
 HSDOOR.rotation.y=-(o.door||0)*1.6;
 const dd=o.dad==null?(mode=='blaze'?'squint':0):o.dad;const wk=C(o.wk||0);
 if(dd=='squint')P(DADL,{t:tt,x:HX+1.0,z:1.3,ry:-.2,aR:-2.5,zR:-.45,aL:-.4,face:'wide:o',hz:Math.sin(tt*2)*.08,lean:-.08});
 else if(dd=='admire')P(DADL,{t:tt,x:HX+.45,z:1.5,ry:.15,aR:-1.6+Math.sin(tt*2)*.1,zR:-.2,aL:-.5,face:'happy:grin',hy:Math.sin(tt*1.4)*.2});
 else if(dd=='say')P(DADL,{t:tt,x:HX+.45,z:1.5,ry:.15,aR:-2.0,zR:.3,aL:-.4,face:'happy:smile',talk:tt});
 else if(dd=='yawn')P(DADL,{t:tt,x:HX+lerp(.45,.1,wk),z:lerp(1.5,-2.6,wk),ry:wk>.05?PI:.1,walk:wk>.05&&wk<1?tt:null,aR:wk<.05?-2.8:null,aL:wk<.05?-2.8:null,face:'sleepy:o',wsp:6});
 else if(dd=='phone')P(DADL,{t:tt,x:HX+.45,z:1.5,ry:.1,hold:'phone',aR:-1.55,aL:-.4,face:o.grin?'happy:grin':'happy:smile',hy:Math.sin(tt)*.1});
 else if(dd=='plug'){const k=C(o.pk||0);P(DADL,{t:tt,x:HX+lerp(.45,1.2,C(k*2)),z:lerp(1.5,-3.2,C(k*2)),ry:k<.5?PI*.92:PI*.85,walk:k<.5?tt:null,aR:k>.5?-1.2:null,face:'happy:smile'});plugAt(DADL,k>.62?C((k-.62)/.2):0)}
 const kd=o.kid==null?(mode=='blaze'?'shout':0):o.kid;
 if(kd=='shout')P(POPPY,{t:tt,x:HX-.6,z:1.95,ry:.35,s:.7,aR:-1.6,zR:.6,aL:-.3,face:'wide:open',talk:tt,hop:Math.abs(Math.sin(tt*6))*.05});
 const rm=o.roo==null?(mode=='blaze'?'crow':'sleep'):o.roo;
 if(rm){const cr=rm=='crow'?(Math.sin(tt*2.2)>-.2?1:0):0;rooster(HX-1.75,.95,3.92,-.55,{t:tt,crow:cr,sleep:rm=='sleep',flap:1,s:1.45})}
 const d=o.d||15,a=o.a||0,lx=HX+(o.lx||0),lz=-.5;
 cam3(tt,[lx+Math.sin(a)*d,2.7+(o.cy||0),lz+Math.cos(a)*d],[lx,2.6+(o.ly||0)+(half<0?.3:-1.15),lz],50,.3);
 blaze2D(lk*(mode=='blaze'?1:.55),tt);
 UI();X.save();X.globalCompositeOperation='multiply';X.fillStyle=mode=='dark'?'rgba(150,170,235,.55)':mode=='blaze'?'rgba(255,236,220,.15)':'rgba(190,190,235,.3)';X.fillRect(0,0,1080,1920);X.restore();
 if(mode=='dark')starsTw(tt,half<0?40:1000,300,.9)}

// A HOOK: top = blazing house, kid shouts, rooster crows, dad squints; bottom = same house dark, rooster asleep, z z z
function shotA(t,r,still){const k=eio(C(r/4.2));
 split3UDd(t,tt=>yard(tt,'blaze',still?{d:17,a:.05,ly:1.1,cy:1.2}:{d:lerp(16.5,14.5,k),a:lerp(-.15,.05,k)}),tt=>{yard(tt,'dark',{d:lerp(16.5,14.5,k),a:lerp(.15,-.05,k)});if(!still){const p=scr3(HX-1.75,1.8,3.92);zzz(p[0]+30,p[1]-20,tt,1)}},LBL);
 chip('⏰ 03:00',885,still?0:C((r-.3)/.3),'#3a1f5f','#fff',540);if(still)return;
 popTxt([380,560],'COCK-A-DOODLE-DOO?!',(r-.4)/2.4,'#ffe14d',48)}
sh(0,(t,r)=>shotA(t,r,0));
// B 'Same house, same lights. Only one dad texted Memopai...' both cameras crane up + orbit
sh(T('h1'),(t,r)=>{const dur=T('s1')-T('h1'),k=eio(C(r/dur));
 split3UDd(t,tt=>yard(tt,'blaze',{d:lerp(14.5,19,k),a:lerp(.05,-.4,k),cy:lerp(0,2.6,k),ly:lerp(0,1.2,k)}),tt=>{yard(tt,'dark',{d:lerp(14.5,19,k),a:lerp(-.05,.4,k),cy:lerp(0,2.6,k),ly:lerp(0,1.2,k)});const p=scr3(HX-1.75,1.8,3.92);zzz(p[0]+30,p[1]-20,tt,1)},LBL);
 chip('🏠 Same house. Same lights.',885,C((r-.4)/.3),'#1e2a44','#fff',540)});
// C 'At ten, both dads said: I'll switch them off before bed.'
sh(T('s1'),(t,r)=>{const dur=T('s1b')-T('s1'),k=eio(C(r/dur));
 split3UDd(t,tt=>yard(tt,'eve',{half:-1,dad:r<1.0?'admire':'say',roo:'look',d:lerp(12,10.5,k),a:lerp(-.3,-.1,k),lx:.6}),tt=>yard(tt,'eve',{half:1,dad:r<1.0?'admire':'say',roo:'look',d:lerp(12,10.5,k),a:lerp(.3,.1,k),lx:.6}),LBL);
 chip('THU 22:00 🎄',885,1,'#1e2a44','#fff',540);
 popTxt([600,600],'"Off before bed" 👍',(r-.9)/2.0,'#ffffff',46)});
// D 'Top Dad fell asleep on the sofa. The lights didn't.'
sh(T('s1b'),(t,r)=>{const dur=T('s2')-T('s1b'),k=eio(C(r/dur));
 split3UDd(t,tt=>{yard(tt,'eve',{half:-1,dad:'yawn',wk:(r-.6)/1.4,door:C((r-1.3)/.4)*(1-C((r-2.1)/.4)),roo:'look',d:lerp(12,13.5,k),a:lerp(-.1,.15,k),lx:lerp(.6,-.8,k)});if(r>2.2){const p=scr3(HX-3,1.5,-3.9);zzz(p[0],p[1]-40,tt,C((r-2.2)/.3))}},
  tt=>yard(tt,'eve',{half:1,dad:'phone',roo:'look',d:lerp(12,11,k),a:lerp(.1,.25,k),lx:.2}),LBL);
 chip(r<2.2?'🥱 22:05':'🛋️ 22:10 · Dad: asleep',885,1,'#1e2a44','#fff',540)});
// E 'Bottom Dad texted: Every night at eleven, remind me: lights off.'
sh(T('s2'),(t,r)=>{const dur=T('s3')-T('s2'),k=eio(C(r/dur));
 split3UDd(t,tt=>yard(tt,'eve',{half:-1,dad:0,roo:'sleep',d:lerp(15,13,k),a:lerp(.15,-.1,k)}),
  tt=>yard(tt,'eve',{half:1,dad:'phone',grin:r>2.4,roo:'sleep',d:lerp(11.5,10.5,k),a:.25,lx:.2,ly:-.1}),LBL);
 chip(r<1.9?'🌙 23:30 · still on':'🌙 00:45 · still on',885,1,'#3a1f5f','#fff',540);
 steps3(1,C((r-.2)/.35),{y:1112,labels:['You text Memopai 💬','It pings at 23:00 ⏰','Lights off ✅']});UI();
 waBubble(890,1330,620,"Every night at 23:00 remind me: Christmas lights off 🎄",1,C((r-.4)/.3),'22:02');
 chip('✅ Got it! Every day · 23:00',1566,C((r-2.4)/.3),'#ffffff','#111',540)});
// F 'Eleven o'clock, ping. Plug out. Every single night.'
sh(T('s3'),(t,r)=>{const dur=T('p1')-T('s3'),k=eio(C(r/dur));const fk=flick(r,2.1);
 split3UDd(t,tt=>yard(tt,'blaze',{half:-1,dad:0,kid:0,roo:r>1.6?'crow':'sleep',d:lerp(13,15,k),a:lerp(-.1,-.35,k),cy:.4}),
  tt=>yard(tt,r>2.7?'dark':'eve',{half:1,lk:fk,dk:C((r-2.7)/.4),dad:r<.9?'phone':'plug',pk:(r-.9)/1.3,roo:'sleep',d:lerp(11.5,12.5,k),a:lerp(-.1,-.3,k),lx:.6}),LBL);
 chip(r<1.6?'🔆 01:00 · still on':'🐓 02:00 · still on',885,1,'#3a1f5f','#fff',540);
 memoNote(540,1390,C((r-.1)/.3)*(1-C((r-1.2)/.3)),'Every day · 23:00','🎄 Christmas lights off');
 steps3(r<1.2?2:3,1,{y:1112,labels:['You text Memopai 💬','It pings at 23:00 ⏰','Lights off ✅']})});
// G 'Three AM. Only one house is keeping the street awake.' calm half takes over
sh(T('p1'),(t,r)=>{const dy=lerp(960,0,eio(C((r-.5)/1.1)));if(dy<500)capLow();const k=eio(C(r/3.6));
 split3UDd(t,tt=>yard(tt,'blaze',{d:14.5}),tt=>{yard(tt,'dark',{d:lerp(14,17,k),a:lerp(.2,-.15,k),cy:lerp(0,1.6,k),ly:dy<10?lerp(1.15,2.3,k):0});const p=scr3(HX-1.75,1.8,3.92);zzz(p[0]+30,p[1]-20,tt,1)},Object.assign({dy},LBL));
 if(dy>200)chip('⏰ 03:00',885,1,'#3a1f5f','#fff',540);
 chip('Lights off at 23:00. Street asleep 😴',460,C((r-1.7)/.35),'#1faa59')});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
sh(1000,(t,r)=>shotA(t,1.2,1));
sh(2000,(t,r)=>{yard(t,'blaze',{half:1,d:15,roo:'crow'})});
sh(2100,(t,r)=>{yard(t,'dark',{half:1,d:15})});
