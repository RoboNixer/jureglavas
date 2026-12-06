const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=800,GBX=794.0,GBZ=-11.45;
function ow(){if(window._ow)return;window._ow=1;const n=[];CH.forEach(c=>c.ws.forEach((w,k)=>n.push({a:c.wt[k],ws:[w],wt:[c.wt[k]],q:c.q})));for(let i=0;i<n.length;i++)n[i].b=i+1<n.length?Math.min(n[i+1].a,n[i].a+.9):n[i].a+.8;CH.length=0;n.forEach(x=>CH.push(x));
 document.head.insertAdjacentHTML('beforeend','<style>#cap{font-size:86px!important;-webkit-text-stroke:12px #111}#cap span.on{transform:scale(1.04)!important}</style>')}
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
const _b3t=begin3d;begin3d=function(s,o){ow();capMid(1290);return _b3t(s,o)};
function fol(t,list){list.forEach(([c,x,z0,dir,s,sp])=>{const z=z0+dir*(sp||1)*t;P(c,{t,x,z,ry:dir>0?0:PI,walk:t,s:s||1,face:'happy:smile'})})}
function headTop(c){const v=new THREE.Vector3();c.hd.getWorldPosition(v);return[v.x,v.y+.76*c.g.scale.x,v.z]}
// WhatsApp chat panel (screen space)
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,540,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
// 2026-12-06 12:00 'IN THIS TOWN' #12: forget something = you turn INVISIBLE until you do it (only your hat, glasses + scarf float). Mum forgot Teo's Tuesday football pickup -> weekly reminder + SNOOZE.
const LBL=['Mum texts Memopai 💬','16:15: ping! ⏰','Teo picked up ✅'];
const GH=[MUM12,T1,T3,T4,HUSB];
function base(t,fz,m){begin3d('town');townLight(t,m=='morning'?'morning':m=='dusk'?'night':'day',fz);GH.forEach(c=>ghost(c,1));dogHat(0)}
function finish3(t,m,o={}){townLife(t,Object.assign({motes:1,birds:1},o));townFX(t,m=='morning'?'morning':'day');grade(m=='morning'?'morning':'dusk',m=='morning'?.45:.38)}
// walkers on the pavements: [char, x, z0, dir, ghostA(r)]
function walkers(t,r,fade){[[T1,OX+3.9,-2,-1,1.2],[T3,OX-3.9,-20,1,2.0],[T4,OX+3.9,-24,1,2.8],[HUSB,OX-3.9,-1,-1,-1]].forEach(([c,x,z0,dir,ft],i)=>{const z=z0+dir*1.1*t%14;
 P(c,{t,x,z:z0+dir*((1.1*t)%10),ry:dir>0?0:PI,walk:t,face:'happy:smile'});let a=1;if(fade=='out')a=ft<0?0:1-C((r-ft)/.45);if(fade=='in')a=C((r-(ft<0?.4:ft*.35+.2))/.4);ghost(c,a);
 if(fade=='out'&&ft>0)ghostPuff(i,x,1.2,c.g.position.z,(r-ft)/.7);if(fade=='in')ghostPuff(i,x,1.2,c.g.position.z,(r-(ft<0?.4:ft*.35+.2))/.7)})}
function teoBall(t,o={}){const x=o.x||GBX+1.0,z=o.z||GBZ+.7;P(TEO,Object.assign({t,x,z,s:.72,ry:-1.6,aL:-.3,aR:-.3,face:'sad:flat'},o.p||{}));if(o.ball!==0)ball3(x+.25,.17+(o.bounce?Math.abs(Math.sin(t*5))*.5:0),z+.35,t,{spin:o.bounce?1:0})}
// A: OPENER. top-down drone over the afternoon town: walkers vanish one by one (only hats + scarves keep walking); lands on Teo at the bench, Mum's floating hat arriving
function shotA(t,r,still){base(t,GBZ);walkers(t,r,'out');teoBall(t,{p:{face:'sad:flat'}});
 P(MUM12,{t,x:GBX+1.3,z:GBZ+5.5-C(r/4.2)*3.6,ry:PI,walk:r<4.2?t:null});ghost(MUM12,0);
 if(still)return;
 droneOpen(t,r,{dur:4.3,h:30,end:[GBX+7.4,2.3,GBZ+3.4],look:[GBX+.6,1.3,GBZ+.6]});finish3(t,'gold');
 townTitle(C((r-.15)/3.6),{l1:'IN THIS TOWN...',l2:'forget something = invisible 👻',y:560})}
sh(0,(t,r)=>shotA(t,r,0));
// B: kid line. low dolly: Teo hops + points at the floating hat, glasses + scarf (Mum)
sh(T('h0'),(t,r)=>{base(t,GBZ);const k=eio(C(r/3.8));
 teoBall(t,{p:{ry:-2.3,aR:-2.8,zR:-.4,face:r<3.2?'wide:open':'sad:o',talk:r<3.4?t:0,hop:r<3.0?Math.abs(Math.sin(t*6))*.05:0}});
 P(MUM12,{t,x:GBX+1.8,z:GBZ-.3,ry:1.1,aR:-1.2,face:'sad:o',hop:Math.abs(Math.sin(t*2.2))*.02});ghost(MUM12,0);
 cam3(t,mix3([GBX+7.4,2.3,GBZ+3.4],[GBX+6.4,1.8,GBZ+2.0],k),mix3([GBX+.6,1.3,GBZ+.6],[GBX+1.3,1.3,GBZ+.2],k),56,.3);finish3(t,'gold',{cars:0});
 const h=headTop(MUM12);popTxt(proj(h[0],h[1]+.35,h[2]),'MUM 👻',(r-.6)/2.6,'#ffffff',52)});
// C: three Tuesdays: orbit; Teo alone with the ball, the hat runs in late each time; chip TUE ⚽ 1 HOUR LATE
sh(T('s1'),(t,r)=>{base(t,GBZ);const L=(T('s2')-T('s1'))/3,i=Math.min(2,Math.floor(r/L)),q=r-i*L;
 teoBall(t,{bounce:q<L*.55,p:{ry:-1.2,face:'sad:flat',aL:-.4,aR:-.4}});
 const zz=GBZ+7.5-C(q/(L*.8))*5.6;P(MUM12,{t,x:GBX+1.6,z:zz,ry:PI,walk:t*1.6,wsp:12});ghost(MUM12,0);
 const a=lerp(.65,-.15,eio(C(r/5.2))),R=8.5;cam3(t,[GBX+.8+Math.cos(a)*R,2.6,GBZ+1.2+Math.sin(a)*R],[GBX+1.0,1.2,GBZ+1.4],54,.3);finish3(t,'gold',{cars:0});
 popTxt([540,620],['TUE ⚽ 1 HOUR LATE','TUE ⚽ 1 HOUR LATE','TUE ⚽ 1 HOUR LATE'][i],(q-L*.05)/(L*.9),'#ffd23f',54)});
// D: morning, Mum (visible) on the bench texts Memopai; chat panel
sh(T('s2'),(t,r)=>{base(t,GBZ,'morning');
 sitOn(MUM12,{t,x:GBX+.02,z:GBZ,ry:PI/2,hold:'phone',aR:-1.7,zR:.2,face:r>2.2?'happy:smile':'sleepy:flat',hx:.1});
 cam3(t,mix3([GBX+4.6,1.7,GBZ+3.4],[GBX+3.5,1.45,GBZ+2.5],eio(C(r/3))),[GBX+.2,1.1,GBZ-.4],46,.3);finish3(t,'morning',{cars:0});
 if(r>.35){chatPanel(C((r-.35)/.3));if(r>.6)waBubble(870,720,620,"Every Tuesday at 4:15, remind me: pick up Teo from football ⚽",1,C((r-.6)/.3),'09:12');
  if(r>1.9)waBubble(210,950,620,"✅ Got it! Every Tue · 16:15 ⚽",0,C((r-1.9)/.3),'09:12')}
 steps3(1,C((r-.35)/.35),{labels:LBL})});
// E: Tuesday 16:15 at the bakery: busy chatting, ping -> 'snooze' -> 16:25 ping again
sh(T('s3'),(t,r)=>{base(t,GBZ);const k=eio(C(r/5));
 P(MUM12,{t,x:GBX+1.6,z:GBZ+.3,ry:.2+(r>4.6?.7:0),hold:'phone',aR:r>1.2?-1.6:-.3,zR:.2,face:r>4.7?'wide:o':r>1.2?'sleepy:smile':'happy:grin',talk:r<1.2?t:0,hx:.2});
 P(BAKER,{t,x:GBX+1.3,z:GBZ-1.0,ry:1.4,aR:-1.4+Math.sin(t*5)*.4,face:'happy:grin',talk:r<4?t:0});
 cam3(t,mix3([GBX+7.6,2.0,GBZ+3.6],[GBX+6.6,1.8,GBZ+3.0],k),[GBX+1.4,1.3,GBZ-.3],50,.3);finish3(t,'gold',{cars:0});
 notif(338,C((r-1.3)/.25)*(1-C((r-2.3)/.25)),'Memopai · Tue 16:15','⚽ Pick up Teo from football');
 const cp=C((r-2.4)/.25)*(1-C((r-4.35)/.25));if(cp>0){chatPanel(cp);UI();X.save();X.globalAlpha=cp;waBubble(870,760,520,'snooze 😅',1,C((r-2.6)/.3),'16:15');if(r>3.2)waBubble(210,930,560,'⏰ OK! Again at 16:25',0,C((r-3.2)/.3),'16:15');X.restore()}
 notif(338,C((r-4.7)/.25),'Memopai · 16:25','⚽ Pick up Teo from football');
 if(r>1.5&&r<2.35)steps3(2,C((r-1.5)/.3),{y:560,labels:LBL})});
// F: tracking: Mum walks up the pavement, all of her; Teo runs to her with the ball
sh(T('s4'),(t,r)=>{base(t,GBZ);const z=GBZ+5.8-r*1.15;
 P(MUM12,{t,x:GBX+1.4,z,ry:PI,walk:t,face:'happy:grin',aR:r>2.2?-2.6:-.4});
 const tz=r<1.6?GBZ+.7:GBZ+.7+(r-1.6)*1.0;teoBall(t,{x:GBX+1.1,z:Math.min(tz,z-.8),ball:r<1.6?1:0,p:{ry:r<1.6?-1.4:0,walk:r>1.6?t*1.3:null,face:r>1.4?'happy:grin':'sad:flat',aL:r>1.6?-2.8:-.3,aR:r>1.6?-2.8:-.3,hop:r>1.6?Math.abs(Math.sin(t*8))*.06:0}});
 cam3(t,mix3([GBX+8.8,2.2,GBZ-3.8],[GBX+7.8,2.0,GBZ-3.2],eio(C(r/3))),[GBX+1.3,1.0,(z+GBZ)/2+.4],52,.3);finish3(t,'gold',{cars:0});
 steps3(3,C((r-.2)/.3)*(1-C((r-2.0)/.3)),{y:600,labels:LBL});popTxt([540,700],'ALL OF HER ✅',(r-2.0)/1.15,'#ffffff',54)});
// G: drone pull-up: the hats get their people back one by one
sh(T('s5'),(t,r)=>{base(t,-10);walkers(t,r,'in');const k=eio(C(r/3.1));teoBall(t,{ball:0,p:{face:'happy:grin',ry:0}});P(MUM12,{t,x:GBX+1.6,z:GBZ+.9,ry:-.5,face:'happy:smile'});
 cam3(t,mix3([OX+7,3.2,-3],[OX+4,22,1],k),mix3([OX,1.2,-9],[OX,0,-10],k),58,.2);finish3(t,'gold');
 popTxt([540,640],"EVERYONE'S BACK 👋",(r-1.6)/1.6,'#ffd23f',54)});
// H: callback: a red bobble hat trots along the pavement at knee height... it's Rex. Mum + Teo walk behind
sh(T('p1'),(t,r)=>{base(t,GBZ);dogHat(1);const k=eio(C(r/3.4)),dz=GBZ+3.2-r*.7;
 rex(GBX+1.2,dz,PI,t,{walk:t,wag:1});
 P(MUM12,{t,x:GBX+2.0,z:dz+2.2,ry:PI,walk:t,face:'happy:grin'});P(TEO,{t,x:GBX+1.6,z:dz+2.8,ry:PI,s:.72,walk:t*1.2,face:'happy:grin'});
 cam3(t,mix3([GBX+4.0,1.0,dz-4.4],[GBX+5.4,1.8,dz-5.6],k),mix3([GBX+1.3,.55,dz+.3],[GBX+1.5,.9,dz+1.1],k),52,.25);finish3(t,'gold',{cars:0});
 popTxt([540,700],'JUST REX 🐕',(r-1.9)/1.6,'#ffffff',54)});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: mid-descent, floating hats on the pavements + Teo at the bench
sh(1000,(t,r)=>{shotA(2.0,3.4,1);townLife(2.0,{motes:1,birds:1,cars:0});cam3(2.0,[GBX+8,6,GBZ+5.6],[GBX+.8,1.2,GBZ+.6],50,0);CAM.up.set(0,1,0);townFX(2.0,'day');grade('dusk',.38)});
