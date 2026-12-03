// 2026-12-03 HOOK-LOOP sample: 'You have 47 seconds to save €312.' Stressed countdown hook -> open loop -> rewind -> stakes -> buzz -> password panic -> payoff -> hidden-detail reveal -> loop back to frame 1.
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),YX=504.6,YZ=-.6,FX=302.4,FZ=-2.55;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:80px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1560));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
function chip(text,y,a,bg='#1e2a44',fg='#fff',cx=540){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font="900 40px 'Inter Display',Inter,'Noto Color Emoji'";const w=Math.min(720,X.measureText(text).width+64);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=18;rr(cx-w/2,y-36,w,72,36,bg,0);X.shadowColor='transparent';txt(text,cx,y+2,40,fg,0,'900 ');X.restore()}
function dim(a){UI();X.save();const g=X.createRadialGradient(540,900,200,540,900,1150);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,'+a+')');X.fillStyle=g;X.fillRect(0,0,1080,1920);X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(905);HOMECLK.grey.visible=HOMECLK.gold.visible=false;if(typeof SUITC!='undefined')SUITC.visible=false;const r=_b3t(s,o);if(s=='home')[HOMECLK.grey,HOMECLK.gold].forEach(c=>c.visible=false);return r};
function guests(t,k=1){dance(T1,501.3,.5,t,0);dance(T2,502.6,1.5,t,1.3);dance(T3,500.4,1.3,t,2.1);dance(WIFE,501.6,2.1,t,3.0);dance(HUSB,503.3,.6,t,4.2)}
// YOU at the kitchen counter, stressed over the phone. close camera, face ~y 640
function youKitchen(t,o={}){begin3d('home');partyMood(t);guests(t);
 P(YOU8,{t,x:YX,z:YZ,ry:-.25,hold:'phone',aR:-1.45,zR:.25,aL:o.aL!=null?o.aL:-.5,face:o.face||'wide:flat',hx:.18,shake:o.shake||0,hop:o.hop||0});
 const d=(o.d||2.6)*1.6,a=o.a||.15;cam3(t,[YX+Math.sin(a)*d,1.95,YZ+Math.cos(a)*d],[YX-.05,o.ly||1.42,YZ],40,o.wob==null?.6:o.wob)}
const DUE=47; // seconds left at the hook
// A HOOK: flash, heartbeat, red countdown 00:47 ticking, phone close-up 'Renews tonight 00:00 · €312', thumb over Cancel
function shotA(t,r,still){youKitchen(t,{d:lerp(2.9,2.5,eo(C(r/3.8))),a:.18,shake:still?0:.004});dim(.55);
 timerBig(DUE-(still?0:Math.floor(r)),372,{t,pulse:1});bigPhone(540,1262,.85,(w,h)=>scrPlan(w,h,{thumb:still?.3:C(r/3.5),t}),{t,shake:still?0:2});
 if(!still)impact(r/.25)}
sh(0,(t,r)=>shotA(t,r,0));
// B 'And ten minutes ago, you had no idea.' whip out to the wide: the party behind her, she alone at the counter
sh(T('h1'),(t,r)=>{begin3d('home');partyMood(t);guests(t);const k=eio(C(r/2));
 P(YOU8,{t,x:YX,z:YZ,ry:-.25,hold:'phone',aR:-1.45,zR:.25,aL:-.5,face:'wide:flat',hx:.18});
 cam3(t,[lerp(YX+.66,504.6,k),lerp(1.95,2.5,k),lerp(YZ+4.1,7.4,k)],[lerp(YX-.05,503.5,k),lerp(1.42,1.3,k),lerp(YZ,-.2,k)],lerp(40,54,k),.4);
 timerBig(DUE-4-Math.floor(r),372,{t,pulse:1});popTxt([330,560],'🎉🎶',(r-.3)/1.6,'#ffd23f',60)});
// C 'Three weeks ago: a free trial. I'll cancel it later.' VHS rewind -> day flat, sofa, trial screen tapped. hidden detail: a 0.5 s voice note
function flatDay(t,o={}){begin3d('flat',{bg:0xf3e2c4});const vn=o.vn||0;
 sitOn(YOU8,{t,x:FX,z:FZ,ry:.15,hold:'phone',aR:vn>0?-2.55:-1.55,zR:vn>0?.4:.2,aL:-.4,face:o.face||'happy:smile',hx:.1,talk:vn>0?t:0});
 const a=o.a||0,d=(o.d||4.6)*1.12;cam3(t,[FX+.55+Math.sin(a)*d,2.1,FZ+Math.cos(a)*d],[FX+.55,1.3,FZ],42,.3)}
sh(T('s1'),(t,r)=>{const vn=r>2.25&&r<2.85?1:0;flatDay(t,{a:lerp(-.2,.15,eio(C(r/3))),vn,face:r>1.4?'happy:grin':'happy:smile'});
 if(!vn)bigPhone(700,1250,.62,(w,h)=>scrTrial(w,h,{tap:C((r-.8)/.5)}));else popTxt([620,640],'🎤',(r-2.25)/.6,'#ffffff',70);
 chip('3 weeks earlier',372,C((r-.4)/.3)*(1-C((r-2.1)/.2)));popTxt([380,640],"'I'll cancel it later' 👍",(r-1.4)/1.0,'#ffffff',50);rewindFX3(1-C(r/.6),{t,label:'3 WEEKS EARLIER'})});
// D 'Later never came. At midnight it renews for a year... and your phone's in your bag.' days flip -> party, she dances, the bag on a chair
sh(T('s2'),(t,r)=>{const dur=T('s3')-T('s2');
 if(r<1.4){flatDay(t,{a:.15+r*.1,face:'happy:smile'});const day=1+Math.floor(C(r/1.3)*20.99);chip('Day '+day+' of the trial 📅',372,1,'#6c3fc5');return}
 begin3d('home');partyMood(t);guests(t);dance(YOU8,502.0,1.2,t,.6);bagAt(502.2,.98,-3.25,{t});if(r<3.05){const k=eio(C((r-1.4)/1.65));cam3(t,[lerp(500.4,503.6,k),lerp(2.2,2.8,k),7.2],[502.2,1.3,.9],46,.3)}else{const k=eio(C((r-3.05)/(dur-3.05)));cam3(t,[502.6,lerp(1.9,1.75,k),lerp(-1.0,-1.3,k)],[502.2,1.1,-3.25],46,.3)}
 chip('Dec 18 · 23:49 🎉',372,C((r-1.5)/.3)*(1-C((r-3.0)/.2)));popTxt([600,1150],'📱 in here',(r-3.2)/1.4,'#ffd23f',54)});
// E 'Then, at ten to midnight, your bag buzzes.' the bag shakes + glows, Memopai notification drops in
sh(T('s3'),(t,r)=>{begin3d('home');partyMood(t);guests(t);bagAt(502.2,.98,-3.25,{t,buzz:1});
 const k=eio(C(r/2));cam3(t,[502.5+Math.sin(t*40)*.004,1.6,-1.5-k*.4],[502.2,1.12,-3.25],44,.2);
 notif(338,C((r-.3)/.5),'Memopai · 23:50',"🧘 Cancel the yoga trial. Renews at midnight: €312")});
// F 'Wrong password. Reset code. The clock keeps going.' handheld panic, screens: wrong password -> code -> plan; timer runs 01:31 -> 00:49
sh(T('s4'),(t,r)=>{const dur=T('s5')-T('s4');youKitchen(t,{d:2.3,a:-.1+Math.sin(t*2)*.05,face:'wide:open',shake:.006,wob:1.6,aL:-1.2});dim(.6);
 const sec=lerp(91,49,C(r/dur));timerBig(sec,372,{t,pulse:1,bpm:2.6});
 const scr=r<1.0?(w,h)=>scrPass(w,h,{bad:r>.35}):r<2.1?(w,h)=>scrCode(w,h,{p:(r-1.0)/1.0}):(w,h)=>scrPlan(w,h,{thumb:C((r-2.1)/.8),t});
 bigPhone(540,1262,.85,scr,{t,shake:r>.35&&r<.8?6:1.5})});
// G 'Cancelled. With forty-seven seconds to spare.' tap -> green 'Plan cancelled · €0 charged', timer freezes green, she exhales, friends cheer
sh(T('s5'),(t,r)=>{const done=r>.45;youKitchen(t,{d:lerp(2.4,3.6,eio(C((r-.6)/1.8))),a:.2,face:done?'happy:grin':'wide:open',aL:done?-2.6:-1.0,hop:done?Math.abs(Math.sin(r*7))*.08*(1-C((r-1.6)/.6)):0,ly:lerp(1.6,1.5,C(r/2))});
 dim(done?.25:.6);timerBig(DUE,372,{t,col:done?'green':'red',pulse:!done});bigPhone(540,1262,.85,done?(w,h)=>scrDone(w,h):(w,h)=>scrPlan(w,h,{tap:r/.45,thumb:1,t}));
 if(done)confetti(r-.45,70)});
// H 'Because three weeks ago, you sent Memopai one voice note on WhatsApp.' rewind to the hidden detail: the voice note + transcript + ✅
sh(T('s6'),(t,r)=>{flatDay(t,{a:.1,d:lerp(4.6,3.4,eio(C(r/3))),vn:r<1.6?1:0,face:'happy:smile'});
 bigPhone(650,1235,.8,(w,h)=>scrChat(w,h,{vn:(r-.5)/.8,tr:(r-1.2)/.4,rp:(r-2.2)/.3}));chip('Memopai = your reminder in WhatsApp',372,C((r-.4)/.3),'#1faa59');rewindFX3(1-C(r/.5),{t,label:'3 WEEKS EARLIER'})});
// I CTA + LOOP: 'Text it once... and you'll never need 47 seconds again.' calm party (phone face down, she laughs), memopai.com; last 0.9 s cuts back to frame 1
sh(T('cta'),(t,r)=>{const end=TL.total-T('cta');if(r>end-.95){shotA(t,0,0);return}
 begin3d('home');partyMood(t);guests(t);dance(YOU8,502.1,2.6,t,.4);const k=eio(C(r/3.5));cam3(t,[lerp(502.8,501.6,k),lerp(2.3,2.8,k),lerp(7.0,8.2,k)],[502.1,1.35,1.2],44,.3);
 chip('memopai.com',372,C((r-.3)/.3),'#1faa59');popTxt([540,700],'Text it once 💬',(r-.5)/2.2,'#ffffff',58)});
// cover = frame 1 still
sh(1000,(t,r)=>shotA(t,0,1));
