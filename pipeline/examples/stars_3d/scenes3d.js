const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800;let MODE='night';
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1450);return _b3t(s,o)};
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,600,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
const LBL=['You text Memopai 💬','Sun 22:00: ping! ⏰','First on the blanket ✅'];
function base(t,fz,mode){MODE=mode||'night';window._ft=t;begin3d('town');townLight(t,MODE,fz);snowGround(1);if(MODE=='night')skyStars();
 [BOOKDROP,POSTBOX,DANCESIGN,TREESTAND,ARCH41,TENT41,typeof CARDS!='undefined'?CARDS:null,typeof LIBSIGN!='undefined'?LIBSIGN:null].forEach(o=>{if(typeof o!=='undefined'&&o)o.visible=false})}
function finish3(t,o={}){townLife(t,Object.assign({snow:0,motes:0,birds:0,smoke:1,cars:0},o));townFX(t,MODE);grade(MODE,.5)}
TOWN.children.forEach(ch=>{const p=ch.position;if((Math.abs(p.x-6.4)<.01&&Math.abs(p.z-0.5)<.01)||(Math.abs(p.x-5.2)<.01&&Math.abs(p.z-5)<.01)||(Math.abs(p.x-2.2)<.01&&Math.abs(p.z-2)<.01))ch.visible=false});
const WIN=[OX+6.86,1.75,-0.2];
// the street on blankets, looking up (neighbours)
function street(t){const N=[[DAD36,1.0,1.9,.5],[GRAN36,2.1,-1.9,-.3],[MUM36,-0.3,-0.9,.15],[ELLA,2.9,0.9,-.2]];
 N.forEach(([c,x,z,ry],i)=>{blanketAt(i+2,OX+x,z-1.0,ry);lie(c,{t,x:OX+x,z:z,ry:ry+PI,s:c===ELLA?.75:1,face:Math.sin(t*1.3+i)>.2?'wide:o':'happy:smile',aR:i%2?-2.9:-.2,aL:i%2?-2.9:-.6,zR:i%2?0:.6})})}
// A: OPENER last year: crane DOWN from a sky full of shooting stars to the street on blankets; the kid shouts up at Dad's dark window, Zzz floats out
function shotA(t,r,still){base(t,0,'night');street(t);
 P(KID42,{t,x:OX+4.4,z:-0.1,s:.8,ry:r<1.2?-1.2:-1.75+Math.sin(t*2)*.15,face:'wide:shout',talk:r<4?t:0,aR:-2.5,aL:-.4,zR:.75,hop:r<4?Math.abs(Math.sin(t*5))*.06:0});
 if(still)return;
 const c=eio(C(r/1.7));cam3(t,mix3([OX-2.6,1.6,3.4],[OX-1.6,2.5,2.7],c),mix3([OX+5,7.5,-3],[OX+4.6,1.9,-0.3],c),52,.3);finish3(t);
 meteors(t,{rate:6,rad:[812,34,-24],len:7});zzz(WIN,t,{a:C((r-1.2)/.4),sz:84});
 townTitle(C((r-.05)/4.2),{l1:'LAST YEAR...',l2:'Dad slept through it 😴',y:520})}
sh(0,(t,r)=>shotA(t,r,0));
// B: tilt up into the sky: the meteor shower, date + rate chips
sh(T('s1'),(t,r)=>{base(t,0,'night');street(t);const a=r*.07;
 cam3(t,[OX+0.2,0.9,3.8],[OX+Math.sin(a)*6,lerp(9,16,eio(C(r/3))),-14],60,.2);finish3(t);meteors(t,{rate:5.5,seed:7});
 popTxt([540,760],'SUNDAY 13 DEC 🌠',(r-.1)/2.3,'#ffffff',66);popTxt([540,760],'UP TO 120 AN HOUR ✨',(r-2.3)/2.4,'#ffd23f',62)});
// C: FRIDAY morning (today): Dad on the doorstep with coffee, texts Memopai
sh(T('s2'),(t,r)=>{base(t,1.9,'morning');const x=OX+6.0,z=1.9;
 P(DAD42,{t,x,z,ry:-PI/2+.25,hold:'phone',holdL:'mug',aR:-1.5,aL:-1.2,face:r>5.2?'happy:grin':'happy:smile',hx:.12});
 cam3(t,mix3([OX+3.2,1.8,3.8],[OX+3.9,1.7,3.0],eio(C(r/3))),[x,1.45,z],46,.3);finish3(t,{birds:1});
 popTxt([540,1180],'FRIDAY · TODAY ☕',r/1.1,'#ffffff',64);
 if(r>.9){chatPanel(C((r-.9)/.3));waBubble(870,720,640,"Sunday at 10 PM, remind me: shooting stars, go outside 🌠",1,C((r-1.2)/.4),'08:02');
  if(r>4.6)waBubble(210,930,640,"✅ Got it! Sunday · 22:00 · Shooting stars 🌠",0,C((r-4.6)/.35),'08:02')}
 steps3(1,C((r-.9)/.35),{labels:LBL})});
// D: Sunday 22:00: Dad dozing at his door, PING, he jolts awake
sh(T('s3'),(t,r)=>{base(t,1.9,'night');const x=OX+6.1,z=1.9,up=r>.45;
 P(DAD42,{t,x,z:z-.15,ry:-PI/2+.35,hold:'phone',aR:up?-1.6:-.6,face:up?'wide:open':'sleepy:flat',hx:up?0:.35,hz:up?0:.15,hop:up?Math.max(0,Math.sin(C((r-.45)/.35)*PI))*.35:0});
 cam3(t,mix3([OX+2.2,1.8,4.9],[OX+2.9,1.8,4.1],eio(C(r/1.8))),[x,1.6,z-.2],48,.3);finish3(t);meteors(t,{rate:2.5,seed:11});
 if(!up)zzz([x,2.2,z],t,{sz:60});
 notif(720,C((r-.1)/.2)*(1-C((r-1.7)/.2)),'Memopai · Sun 22:00','🌠 Shooting stars, go outside!');
 popTxt([540,1150],'PING!',(r-.35)/1.0,'#25d366',72);steps3(2,C((r-.1)/.3),{labels:LBL})});
// E+F: sky first, tilt DOWN to Dad on the blanket (reverse of A), then pan to the kid asleep next to him
function payoff(t,r){base(t,-4,'night');
 blanketAt(0,OX+0.4,-3.65,0);blanketAt(1,OX+1.75,-3.9,0);
 lie(DAD42,{t,x:OX+0.4,z:-4.6,ry:PI,face:'happy:grin',aR:-2.9,aL:-2.9});
 const zz=r>T('p1')-T('s4')+.6;lie(KID42,{t,x:OX+1.75,z:-4.6,ry:PI,s:.72,face:zz?'sleepy:o':'wide:o',aR:zz?-.2:-2.7,aL:-.2,hz:zz?.25:0});
 const c=eio(C(r/1.3)),pn=eio(C((r-(T('p1')-T('s4')))/1.4));
 const look=mix3(mix3([OX+0.6,15,9],[OX+0.5,0.5,-3.0],c),[OX+1.7,0.4,-3.3],pn);
 cam3(t,mix3([OX+0.9,2.9,-6.6],[OX+1.9,2.6,-6.2],pn),look,50,.25);finish3(t);meteors(t,{rate:3.5,seed:23,rad:[801,40,70],dz:-1});
 if(zz)zzz([OX+1.75,.8,-3.3],t,{sz:56})}
sh(T('s4'),(t,r)=>{payoff(t,r);popTxt([540,1150],'Wish made ✨',(r-2.3)/1.6,'#ffd23f',62);steps3(3,C((r-.1)/.3),{labels:LBL})});
sh(T('p1'),(t,r)=>{payoff(t,r+(T('p1')-T('s4')))});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: the kid shouting at the window, street on blankets, sky full of meteors
sh(1000,(t,r)=>{shotA(3.2,3.2,1);townLife(3.2,{snow:0,birds:0,cars:0});cam3(3.2,[OX-1.6,2.5,2.7],[OX+4.6,1.9,-0.3],54,0);townFX(3.2,'night');grade('night',.4);meteors(3.3,{rate:6,seed:3});zzz(WIN,3.2,{sz:84})});
