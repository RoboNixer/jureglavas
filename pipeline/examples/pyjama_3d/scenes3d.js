// 2026-12-02 19:00 LIFE WITH vs WITHOUT: PYJAMA DAY (3D classroom, kit v10). Without: 'I'll remember' at Monday pick-up -> Friday in a school tie.
// With: hands full, a voice note to Memopai -> Thursday 20:00 ping -> green dino onesie. Kid line at 0.05 s.
const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0),OX=1300,HX=497.5,HZ=-2.55;
function proj(x,y,z){const v=new THREE.Vector3(x,y,z).project(CAM);return[(v.x+1)/2*1080,(1-v.y)/2*1920]}
function popTxt(xy,text,p,col='#ffffff',sz=56){if(p<=0||p>=1)return;UI();const[x,y]=xy;X.save();X.translate(C(x,250,830),C(y,340,1250));const k=spring(p*1.6);X.scale(.5+.5*k,.5+.5*k);X.globalAlpha=1-C((p-.75)/.25);txt(text,0,0,sz,col,12,'900 ');X.restore()}
function chip(text,y,a,bg='#1e2a44',fg='#fff',cx=540){if(a<=0)return;UI();X.save();X.globalAlpha=C(a);X.font="900 42px 'Inter Display',Inter,'Noto Color Emoji'";const w=Math.min(720,X.measureText(text).width+64);X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=18;rr(cx-w/2,y-38,w,76,38,bg,0);X.shadowColor='transparent';txt(text,cx,y+2,42,fg,0,'900 ');X.restore()}
function headTop(c){const v=new THREE.Vector3();c.hd.getWorldPosition(v);return[v.x,v.y+.76*c.g.scale.x,v.z]}
function chatPanel(a){if(a<=0)return;UI();X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.45)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(170,560,740,560,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(170,560,740,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(170,630,740,50);avatar(250,620,40,4);txt('Memopai',312,606,40,'#ffffff',0,'900 ','left');txt('online',312,648,26,'#d0f0e8',0,'600 ','left');X.restore()}
// voice-note bubble (my side): play icon, waveform, 0:04, then the transcript line under it (kit v10)
function vnBubble(y,p,t,o={}){if(p<=0)return;UI();X.save();X.globalAlpha=C(p*1.6);const k=eo(C(p));X.translate(880,y);X.scale(lerp(.7,1,k),lerp(.7,1,k));
 rr(-560,0,560,o.tr?190:110,28,'#d9fdd3',4);avatar(-504,55,34,4);X.fillStyle='#4a4a4a';X.beginPath();X.moveTo(-440,35);X.lineTo(-412,55);X.lineTo(-440,75);X.fill();
 for(let i=0;i<22;i++){const h=10+Math.abs(Math.sin(i*1.9+(o.live?t*9:0)))*34;rr(-390+i*14,55-h/2,8,h,4,i<(o.prog==null?22:o.prog*22)?'#2a9d8f':'#9fb8b3',0)}
 txt('0:04',-80,94,24,'#667781',0,'600 ');txt('🎤',-40,56,34,'#111',0,'');
 if(o.tr){X.globalAlpha=C(p*1.6)*C(o.tr);txt('"Thursday 8 pm, remind me:',-530,138,30,'#333',0,'italic 600 ','left');txt("Noah's pyjamas for Friday 🦖\"",-530,174,30,'#333',0,'italic 600 ','left')}X.restore()}
// thought bubble above a head, pops into a puff (kit v10)
function thinkBub(c,text,p,pop){if(p<=0)return;const[x,y]=proj(...headTop(c));const bx=C(x+170,400,690),by=C(y-190,600,1200);UI();X.save();
 if(pop>0){X.globalAlpha=1-C(pop/.6);X.translate(bx,by);X.scale(1+pop*.8,1+pop*.8);X.translate(-bx,-by)}else X.globalAlpha=C(p*2);
 const k=spring(C(p)*1.4);X.translate(bx,by);X.scale(k,k);[[-90,95,14],[-55,70,22]].forEach(([a,b,r])=>circ(a,b,r,'#fff',5));
 X.font="900 44px 'Inter Display',Inter,'Noto Color Emoji'";const w=X.measureText(text).width+90;rr(-w/2,-62,w,124,62,'#ffffff',5);txt(text,0,2,44,'#151515',0,'900 ');X.restore();
 if(pop>0&&pop<.7){UI();X.save();X.globalAlpha=1-pop/.7;for(let i=0;i<8;i++){const a=i/8*PI*2,d=60+pop*260;circ(bx+Math.cos(a)*d,by+Math.sin(a)*d,10,'#ffd23f',0)}X.restore()}}
// 3D prop: a green dino onesie on a hanger, held up (kit v10)
const ONES=new THREE.Group();SC.add(ONES);(function(){const g=ONES,gc=0x58b947;box(.52,.62,.05,gc,0,0,0,g);box(.18,.5,.05,gc,-.33,.05,0,g).rotation.z=-.5;box(.18,.5,.05,gc,.33,.05,0,g).rotation.z=.5;box(.2,.45,.05,gc,-.14,-.5,0,g);box(.2,.45,.05,gc,.14,-.5,0,g);
 box(.36,.3,.04,0xa6dd8a,0,0,.03,g,false);box(.36,.3,.08,gc,0,.45,-.02,g);[[-.1,.62],[.05,.66],[.18,.6]].forEach(([x,y])=>{const s=box(.08,.08,.06,0xf39c12,x,y,0,g);s.rotation.z=.78});box(.04,.16,.02,0x8a8f99,0,.66,0,g,false);g.visible=false})();
const _b3on=begin3d;begin3d=function(s,o){ONES.visible=false;return _b3on(s,o)};
const DOOR=[-1.15,-2.95],KP=[[-1.95,-1.6],[.6,-2.35],[.75,-1.2],[-.2,-.5],[.75,-.05],[-1.5,.2]];
const faceTo=(kx,kz,tx,tz)=>Math.atan2(tx-kx,tz-kz);
function classKids(t,r,mode){KP.forEach(([x,z],i)=>{const c=KIDS[i],look=faceTo(x,z,DOOR[0],DOOR[1]);
 if(mode=='stare'){const k=eo(C((r-.25-i*.08)/.5));P(c,{t,s:.72,x:OX+x,z,ry:lerp(.2*Math.sin(i),look,k),face:k>.5?(i%2?'wide:o':'wide:open'):'happy:smile',aR:i==1&&r>1.2?-1.55:null,aL:i==4&&r>1.6?-2.7:null,hop:i==2?Math.max(0,Math.sin((r-1)*9))*.05:0})}
 else if(mode=='laugh'){P(c,{t,s:.72,x:OX+x,z,ry:look,face:'happy:open',talk:i%2?t:0,aR:i==1?-1.55:-.3,aL:i==3?-2.4:null,hop:Math.abs(Math.sin(t*9+i))*.05,tilt:Math.sin(t*10+i)*.05})}
 else if(mode=='cheer'){const k=C((r-.5-i*.06)/.3);P(c,{t,s:.72,x:OX+x,z,ry:look,face:'happy:grin',aL:-2.8*k,aR:-2.8*k,zL:-.3*k,zR:.3*k,hop:k*Math.abs(Math.sin(t*8+i))*.22})}
 else if(mode=='dance'){P(c,{t,s:.72,x:OX+x+Math.sin(t*2+i)*.15,z:z+Math.cos(t*2+i)*.15,ry:t*1.5+i,face:'happy:grin',aL:-2.6+Math.sin(t*8+i)*.4,aR:-2.6-Math.sin(t*8+i)*.4,hop:Math.abs(Math.sin(t*7+i))*.2})}
 if(c.tail)c.tail.rotation.y=Math.sin(t*6+i)*.35})}
function classCam(t,r,dur,still){const k=still?.3:eio(C(r/dur));cam3(t,mix3([OX+.15,3.7,4.6],[OX-.55,2.25,1.3],k),mix3([OX-.6,.55,-2.2],[OX-1.1,1.0,-2.9],k),50,.4)}
// A: HOOK. Friday 8:00, a class in onesies turns and stares: one boy in a school tie at the door, dad behind with the bag
function shotA(t,r,still){begin3d('class');classLight(t,'morning');CLDOOR.rotation.y=-1.45;const w=still?1:eo(C(r/1.1));
 P(NOAH,{t,s:.72,x:OX+DOOR[0],z:lerp(-3.8,DOOR[1],w),ry:.45,walk:w<1?t:null,face:(still||r>1.2)?'wide:open':'happy:smile',talk:(!still&&r>.1&&r<4.1)?t:0,aR:r>1.6&&!still?-1.3:null,zR:r>1.6&&!still?.3:null});
 P(PAPI,{t,x:OX-1.3,z:lerp(-4.7,-4.15,w),ry:.25,walk:w<1?t:null,holdL:'bag',face:'wide:o',hx:-.08});
 P(TEACHP,{t,x:OX+1.55,z:-3.1,ry:-.75,face:'wide:o',aR:-.5});classKids(t,still?1.5:r,'stare');classCam(t,r,4.4,still);
 if(still)return;label3('Without Memopai 😩',C(r/.25));chip('FRIDAY 8:00 🧸',505,C((r-.4)/.3),'#e8458b')}
sh(0,(t,r)=>shotA(t,r,0));
// B: 'That's your Friday without Memopai.' reverse angle over the kids: they giggle, he wilts, dad facepalms
sh(T('h1'),(t,r)=>{begin3d('class');classLight(t,'morning');CLDOOR.rotation.y=-1.45;
 P(NOAH,{t,s:.72,x:OX+DOOR[0],z:DOOR[1],ry:.45,face:'sad:sad',hx:.15*C(r/.8),aL:-.2,aR:-.2});
 const fp=C((r-.4)/.4);P(PAPI,{t,x:OX-1.3,z:-4.15,ry:.25,holdL:'bag',face:'sad:flat',aR:-2.75*fp,zR:-.35*fp,hx:.18*fp});
 P(TEACHP,{t,x:OX+1.55,z:-3.1,ry:-.75,face:'happy:smile'});classKids(t,r,'laugh');
 const k=eio(C(r/1.8));cam3(t,mix3([OX-.5,2.8,-3.72],[OX-.45,2.5,-3.6],k),mix3([OX+.2,.5,-.4],[OX+.3,.6,-.7],k),54,.4);label3('Without Memopai 😩',1)});
// C: 'On Monday, the teacher said: Friday is pyjama day. You said: got it, I'll remember.' + 'You did not.' Monday 15:15 pick-up, empty class, orbit
sh(T('s1'),(t,r)=>{begin3d('class');classLight(t,'after');CLBOARD.pj.visible=false;CLBOARD.fri.visible=true;const d1=T('s1b')-T('s1');
 const tk=r<2.4;P(TEACH,{t,x:OX+2.1,z:-2.7,ry:tk?-.5:-.9,face:'happy:open',talk:tk?t:0,aR:tk?-2.3:-.3,zR:tk?.8:.06});
 const up=r>2.6&&r<d1+.2;P(PAPI,{t,x:OX-.3,z:-1.55,ry:.45,holdL:'bag',face:r>d1?'wide:o':'happy:smile',hx:up?Math.sin(t*9)*.08:0,aR:up?-1.7:-.2,talk:(r>2.6&&r<3.6)?t:0});
 P(NOAH,{t,s:.72,x:OX-.85,z:-1.25,ry:.6,face:'sleepy:flat',aL:-.4});
 const a=lerp(-.55,.35,eio(C(r/(d1+.8))));cam3(t,[OX+.75+Math.sin(a)*7.5,2.3,-2.0+Math.cos(a)*7.5],[OX+.75,1.6,-2.1],48,.3);
 label3('Monday 15:15 · pick-up',C(r/.3));thinkBub(PAPI,"I'll remember 👍",C((r-3.0)/.4),C((r-d1-.15)/.6))});
// D: 'Rewind. Same Monday, hands full. You send Memopai a voice note...' VHS rewind -> warm Monday, phone to mouth, voice note -> chat transcript + ✅
sh(T('s2'),(t,r)=>{begin3d('class');classLight(t,r<.9?'after':'warm');CLBOARD.pj.visible=false;CLBOARD.fri.visible=true;
 const rec=r>1.0&&r<2.9;P(TEACH,{t,x:OX+2.1,z:-2.7,ry:-.9,face:'happy:smile'});
 P(PAPI,{t,x:OX-.3,z:-1.55,ry:.45,holdL:'bag',hold:'phone',aR:rec?-2.55:-1.4,zR:rec?.45:.2,face:rec?'happy:open':'happy:smile',talk:rec?t:0,hx:rec?.1:0});
 P(NOAH,{t,s:.72,x:OX-.85,z:-1.25,ry:.6,face:'happy:smile',aL:-.4});
 const k=eio(C(r/2.6));cam3(t,mix3([OX+1.25,2.0,3.4],[OX+.15,2.1,1.7],k),[OX-.3,1.7,-1.55],46,.3);
 if(r<1.0)vhsRewind3(t,r/1.0,'MONDAY');
 UI();if(rec)voiceRec3(540,1180,.92,t,{live:1,sec:(r-1.0)*2.2});
 const cp=C((r-2.9)/.3);chatPanel(cp);if(cp>0){vnBubble(720,C((r-3.0)/.3),t,{tr:C((r-3.4)/.35),prog:C((r-3.0)/1.2)});if(r>4.4)waBubble(204,940,560,'✅ Got it! Thu · 20:00 🦖',0,C((r-4.4)/.3),'15:16')}
 steps3(1,C((r-1.1)/.35),{labels:['You voice-note Memopai 🎤','It pings on time ⏰','Dino day ✅']})});
// E: 'Thursday at 20:00, it pings: pyjamas for Noah.' cosy night living room, sofa, notification, he jumps up with the dino onesie
sh(T('s3'),(t,r)=>{begin3d('home');homeNight(t);const up=C((r-1.7)/.5);
 if(up<=0)sitOn(PAPI,{t,x:HX,z:HZ,y:-.08,ry:0,hold:'phone',aR:-1.5,zR:.2,face:r>.4?'wide:open':'sleepy:flat'});
 else{P(PAPI,{t,x:HX+up*.35,z:HZ+.35+up*.5,ry:-.15,face:'happy:grin',aR:-2.1,zR:.1,aL:-.3,hop:Math.sin(up*PI)*.18});const h=handPos(PAPI,'R');ONES.visible=true;ONES.position.set(h.x,h.y-.25,h.z+.12);ONES.rotation.set(0,-.2,Math.sin(t*5)*.08)}
 const k=eio(C(r/2.8));cam3(t,mix3([HX+.3,2.1,HZ+7.4],[HX+.5,2.0,HZ+5.8],k),[HX+.3,1.6,HZ],46,.3);
 notif(338,C((r-.25)/.35)*(1-C((r-1.9)/.3)),'Memopai',"🦖 20:00 · Noah's pyjamas for Friday!");chip('THURSDAY 20:00',505,C((r-.1)/.3)*(1-C((r-1.9)/.3)),'#2b3f6b');
 steps3(2,C((r-2.0)/.35),{labels:['You voice-note Memopai 🎤','It pings on time ⏰','Dino day ✅']})});
// F: 'Friday. Same door, same class. One very happy dinosaur.' same framing as A, now the green dino onesie: the class cheers
sh(T('s4'),(t,r)=>{begin3d('class');classLight(t,'warm');CLDOOR.rotation.y=-1.45;const w=eo(C(r/1.0));
 P(NOAHD,{t,s:.72,x:OX+DOOR[0],z:lerp(-3.8,DOOR[1],w),ry:.45,walk:w<1?t:null,face:'happy:grin',aL:r>1.1?-2.8:null,aR:r>1.1?-2.8:null,hop:r>1.1?Math.abs(Math.sin(t*8))*.2:0});if(NOAHD.tail)NOAHD.tail.rotation.y=Math.sin(t*9)*.5;
 P(PAPI,{t,x:OX-1.3,z:-4.15,ry:.25,holdL:'bag',face:'happy:grin',aR:r>1.4?-2.6:-.2});
 P(TEACHP,{t,x:OX+1.55,z:-3.1,ry:-.75,face:'happy:grin',aL:-1.4,aR:-1.4,zL:.4+Math.sin(t*14)*.2,zR:-.4-Math.sin(t*14)*.2});classKids(t,r,'cheer');classCam(t,r,3.6,0);
 chip('FRIDAY 8:00 🦖',505,C(r/.3)*(1-C((r-2.0)/.3)),'#1faa59');steps3(3,C((r-1.9)/.35),{labels:['You voice-note Memopai 🎤','It pings on time ⏰','Dino day ✅']})});
// G: 'You didn't remember. You didn't have to.' crane up over the dancing class, dad waves from the door
sh(T('p1'),(t,r)=>{begin3d('class');classLight(t,'warm');CLDOOR.rotation.y=-1.45;
 P(NOAHD,{t,s:.72,x:OX+.4,z:-.3,ry:t*1.2,face:'happy:grin',aL:-2.7,aR:-2.7,hop:Math.abs(Math.sin(t*7))*.22});if(NOAHD.tail)NOAHD.tail.rotation.y=Math.sin(t*9)*.5;
 P(PAPI,{t,x:OX-1.3,z:-4.0,ry:.3,face:'happy:grin',aR:-2.8,zR:Math.sin(t*8)*.3});P(TEACHP,{t,x:OX+1.55,z:-3.1,ry:-.75,face:'happy:grin',aR:-2.6,aL:-2.6});classKids(t,r,'dance');
 const k=eio(C(r/2.4));cam3(t,mix3([OX+.4,1.5,4.2],[OX+.4,6.0,3.6],k),mix3([OX+.2,1.0,-1.2],[OX+.3,.2,-1.2],k),50,.3);chip('You, sorted 😌',505,C((r-.6)/.35),'#1faa59')});
sh(T('cta'),(t,r)=>{USE3D=false;capLow();endcard(t,r)});
// cover: clean copy of A
sh(1000,(t,r)=>shotA(t,2.2,1));
