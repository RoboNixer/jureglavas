// 2026-12-03 14:00 HALF-HALF #7: FAMILY GROUP CHAT vs MEMOPAI (first 3D UP/DOWN split). Grandpa's 80th: the group message drowns in memes (top) vs Memopai reminds each kid at 10:00 (bottom).
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),GX=503.4,GZ=-1.72,FX=302.4,FZ=-2.55;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:80px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1560));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
function chip(text,y,a,bg='#1e2a44',fg='#fff',cx=540){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font="900 40px 'Inter Display',Inter,'Noto Color Emoji'";const w=Math.min(720,X.measureText(text).width+64);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=18;rr(cx-w/2,y-36,w,72,36,bg,0);X.shadowColor='transparent';txt(text,cx,y+2,40,fg,0,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1062);HOMECLK.grey.visible=HOMECLK.gold.visible=false;if(typeof SUITC!='undefined')SUITC.visible=false;const r=_b3t(s,o);if(s=='home')[HOMECLK.grey,HOMECLK.gold].forEach(c=>c.visible=false);return r};
const LBL={lt:'Family group chat 😩',lb:'Memopai 😌',lbY:1580};
// grandpa at the dining table with the cake. half: -1 top, 1 bottom. ring = phone at the ear
function gpa(tt,r,half,o={}){begin3d('home');homeMood(half<0?'grey':'gold',tt);hatOn(GPA2,half<0?.32:.15);
 cakeAt(GX,-1.02,{t:tt,melt:half<0?(o.melt||.6):.1});
 if(o.call){sitOn(GPA2,{t:tt,x:GX,z:GZ,ry:0,y:-.28,hold:'phone',aR:-2.75,zR:.35,aL:o.wave?-2.2+Math.sin(tt*8)*.3:-.3,face:'happy:grin',talk:tt,hx:-.05,tilt:Math.sin(tt*3)*.04})}
 else{sitOn(GPA2,{t:tt,x:GX,z:GZ,ry:0,y:-.28,aR:-.9,aL:-.9,face:o.face||'sad:flat',hx:o.look?.25:.05,hy:o.hy||0,lean:.08});
  EPH.visible=true;EPH.position.set(GX-.55,.83,-.85);EPH.rotation.set(-PI/2,0,.3);if(EPH.scr)EPH.scr.material.color.setHex(o.lit?0x25d366:0x111111)}
 const d=(o.d||5.5)*1.25,a=o.a||0,ly=half<0?2.3:1.5;cam3(tt,[GX+Math.sin(a)*d+.15,1.95+(o.cy||0),GZ+Math.cos(a)*d],[GX,ly+(o.ly||0),GZ+.2],50,.3)}
// mum on the flat's teal sofa with her phone. sx shifts her left in frame
function mum(tt,r,half,o={}){begin3d('flat',{bg:half<0?0xc9d2dc:0xf3e2c4});
 sitOn(MUM7,{t:tt,x:FX,z:FZ,ry:.15,hold:'phone',aR:-1.55,zR:.2,aL:-.4,face:o.face||'happy:smile',hx:.1,talk:o.talk?tt:0});
 const d=(o.d||5.5)*1.15,ly=half<0?2.5:1.78;cam3(tt,[FX+(o.sx==null?.6:o.sx)+.2,2.0,FZ+d],[FX+(o.sx==null?.6:o.sx),ly,FZ+.2],50,.3)}

// A HOOK: Sunday 10:15. top: Grandpa alone, candles melting, silent phone ('Eighty today... and not one phone call.'); bottom: same Grandpa laughing on the phone
function shotA(t,r,still){const rr_=still?1.5:r;split3UDd(t,tt=>gpa(tt,rr_,-1,{ly:still?.3:0,melt:.35+rr_*.12,d:lerp(5.0,4.6,C(rr_/3.4)),look:rr_>1.6,hy:rr_>1.6?.25:0}),
 tt=>gpa(tt,rr_,1,{call:1,d:lerp(5.0,4.6,C(rr_/3.4)),a:-.12}),LBL);
 if(still)return;chip('SUN 10:15',720,C(r/.3),'#1e2a44',"#fff",290);popTxt([300,620],'🔇 0 calls',(r-1.6)/1.8,'#ffffff',46);popTxt([760,1230],'📞📞',(r-.6)/2.2,'#ffd23f',58)}
sh(0,(t,r)=>shotA(t,r,0));

// B 'Same Sunday, twice. The family group chat, or Memopai.' camera pulls back from both Grandpas to the room
sh(T('h1'),(t,r)=>{const dur=T('s1')-T('h1'),k=eio(C(r/dur));
 split3UDd(t,tt=>gpa(tt,r,-1,{melt:.6+k*.15,d:lerp(4.6,6.6,k),a:lerp(0,-.3,k),face:'sad:sad',look:1}),tt=>gpa(tt,r,1,{call:1,wave:1,d:lerp(4.6,6.6,k),a:lerp(0,-.3,k)}),LBL)});

// C 'On Friday you wrote in the group...' full screen: YOU (mum) on the sofa typing; the family group chat card
sh(T('s1'),(t,r)=>{capLow();begin3d('flat',{bg:0xf3e2c4});const a=lerp(-.4,.2,eio(C(r/4.4)));
 sitOn(MUM7,{t,x:FX,z:FZ,ry:.15,hold:'phone',aR:-1.55,zR:.2,aL:-.4,face:r>2.4?'happy:grin':'happy:smile',hx:.1});
 cam3(t,[FX+Math.sin(a)*5.6+.3,2.3,FZ+Math.cos(a)*5.6],[FX+.3,1.55,FZ],46,.3);
 chip('FRIDAY · You 👩',360,C(r/.3));groupChat(540,1290,C((r-.7)/.35),{h:340})});

// D 'Two hundred memes later, nobody saw it.' top: the message drowns in memes; bottom: same mum, calm
sh(T('s2'),(t,r)=>{const dur=T('s3')-T('s2');split3UDd(t,tt=>mum(tt,r,-1,{face:r>1.2?'sad:flat':'wide:flat',sx:-.75}),tt=>mum(tt,r,1,{sx:.75}),LBL);
 groupChat(700,600,1,{flood:C(r/dur*1.1),h:480,s:.72})});

// E 'Or you text Memopai... to remind the kids. Each taps Accept once.' bottom: the WhatsApp message + ✅ + Accept chips; top: still scrolling memes
sh(T('s3'),(t,r)=>{const dur=T('s4')-T('s3');split3UDd(t,tt=>mum(tt,r,-1,{face:'sleepy:flat',sx:-.75}),tt=>mum(tt,r,1,{face:r>2.6?'happy:grin':'happy:smile',sx:-.75}),LBL);
 groupChat(700,600,1,{flood:1,h:480,s:.72});
 steps3(1,C((r-.2)/.35),{y:1112});UI();
 waBubble(890,1325,580,"Sunday at 10, remind Luka and Mia: call Grandpa, it's his 80th 🎂",1,C((r-.5)/.3),'21:04');
 chip('✅ Got it! Sun 10:00',1566,C((r-2.2)/.3)*(1-C((r-3.2)/.2)),'#ffffff','#111',540);
 chip('Luka ✓ Accept',1566,C((r-3.3)/.3),'#1faa59','#fff',375);chip('Mia ✓ Accept',1566,C((r-3.9)/.3),'#1faa59','#fff',700)});

// F 'Sunday, ten o'clock. Both kids get a ping... and they call.' bottom: both phones ping (Memopai); top: only a meme notification, 💤
function kidRoom(tt,r,half){begin3d('home');homeMood(half<0?'grey':'gold',tt);const a=lerp(.5,.1,eio(C(r/3.4)));cam3(tt,[500-2.5+Math.sin(a)*6,2.0,-1+Math.cos(a)*6],[500-2.5,half<0?1.9:1.1,-2.6],50,.3)}
sh(T('s4'),(t,r)=>{split3UDd(t,tt=>kidRoom(tt,r,-1),tt=>kidRoom(tt,r,1),LBL);chip('SUN 10:00',430,C(r/.3)*(1-C((r-2.5)/.3)));
 kidPhone(380,600,C(r/.3),'Luka',{meme:1,zz:1});kidPhone(700,600,C((r-.1)/.3),'Mia',{meme:1,zz:1});
 const pg=C((r-.6)/.35);kidPhone(380,1360,C(r/.3),'Luka',{ping:pg,ring:pg>0&&r<2.2,t});kidPhone(700,1360,C((r-.1)/.3),'Mia',{ping:C((r-.9)/.35),ring:r>.9&&r<2.4,t});
 steps3(2,C((r-.6)/.35),{y:1112})});

// G 'Grandpa's phone rings. Then rings again.' top: silent, he stares at it; bottom: rings, he answers, then the second call
sh(T('s5'),(t,r)=>{split3UDd(t,tt=>gpa(tt,r,-1,{melt:.85,look:1,d:lerp(4.8,4.3,C(r/2.6)),a:.15}),
 tt=>gpa(tt,r,1,r<.7?{d:lerp(4.8,4.3,C(r/2.6)),a:.15,lit:1,face:'wide:open',look:1}:{call:1,d:lerp(4.8,4.3,C(r/2.6)),a:.15}),LBL);
 popTxt([760,1250],'📞 Luka',r/1.3,'#ffd23f',52);popTxt([760,1250],'📞 Mia',(r-1.3)/1.3,'#ffd23f',52);popTxt([300,640],'...',(r-.4)/2,'#ffffff',60);
 steps3(3,C((r-.3)/.35),{y:1112,labels:['You text Memopai 💬','Kids get a ping ⏰','Grandpa gets his calls ✅']})});

// H 'A group chat hopes someone reads it. Memopai pings each one, on time.' the warm half slides up over the grey one; orbit around the happy Grandpa
sh(T('p1'),(t,r)=>{const dy=lerp(960,0,eio(C((r-.2)/1.0)));if(dy<500)capLow();
 split3UDd(t,tt=>gpa(tt,r,-1,{melt:.95,face:'sad:sad'}),tt=>{gpa(tt,r,1,{call:1,wave:1,d:lerp(5.2,6.4,eio(C(r/4))),a:lerp(-.4,.1,eio(C(r/4))),ly:dy<10?.45:0})},Object.assign({dy},LBL));
 sparkles(540,820,C((r-1.2)/1.4),14,340);chip('Grandpa: 2 calls 😌',460,C((r-1.4)/.35),'#1faa59')});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: clean copy of A
sh(1000,(t,r)=>shotA(t,1.5,1));
