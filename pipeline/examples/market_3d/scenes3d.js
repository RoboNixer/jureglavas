const PI=Math.PI,UI=()=>X.setTransform(1,0,0,1,0,0);const HO=500;
function sweat(x,y,t,a=1){X.save();X.globalAlpha=a;const yy=y+((t*60)%30);X.fillStyle='#8fd3ff';X.strokeStyle='#2b6c99';X.lineWidth=4;X.beginPath();X.moveTo(x,yy-26);X.quadraticCurveTo(x+16,yy,x,yy+8);X.quadraticCurveTo(x-16,yy,x,yy-26);X.fill();X.stroke();X.restore()}
function pill2(text,y,col,bg,p){if(p<=0)return;X.save();X.translate(540,y);const k=eo(C(p));X.scale(k,k);let fs=48;X.font="900 "+fs+"px Inter,'Noto Color Emoji'";while(X.measureText(text).width>640&&fs>28){fs-=2;X.font="900 "+fs+"px Inter,'Noto Color Emoji'"}const w=Math.min(X.measureText(text).width+70,760);X.fillStyle=bg;X.beginPath();X.roundRect(-w/2,-42,w,84,42);X.fill();X.fillStyle=col;X.textAlign='center';X.textBaseline='middle';X.fillText(text,0,3);X.restore()}
const DARK='rgba(14,18,34,.88)';
// 2D: the Accept card in the husband's WhatsApp (remind-other-people step)
function inviteCard3(a,tap,o={}){if(a<=0)return;UI();X.save();X.globalAlpha=a;const y=600+(1-eo(a))*80;
 X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=34;rr(200,y,680,600,54,'#ffffff',0);X.shadowColor='transparent';rr(200,y,680,70,54,'#075e54',0);X.fillStyle='#075e54';X.fillRect(200,y+40,680,30);txt('WhatsApp · Dino’s phone',540,y+48,28,'#ffffff',0,'800 ');
 avatar(540,y+150,52,4);txt('Memopai',540,y+245,40,'#128c7e',0,'900 ');txt(o.who||'Ana wants me to remind you:',540,y+300,32,'#333',0,'600 ');txt(o.when||'🛒 Every Friday · 17:00',540,y+358,40,'#111',0,'900 ');txt(o.what||'The shopping',540,y+406,32,'#555',0,'700 ');
 const done=tap>.5,bx=540,by=y+510;rr(bx-200,by-46,400,92,46,done?'#e7f7ee':'#25d366',0);txt(done?'✓ Accepted':'Accept',bx,by+12,40,done?'#128c7e':'#ffffff',0,'900 ');
 if(tap>0&&tap<1){X.globalAlpha=a*(1-tap);X.strokeStyle='#25d366';X.lineWidth=8;X.beginPath();X.arc(bx+40,by,30+tap*90,0,7);X.stroke()}X.restore()}
// people at till 4 (local x 0): hero on the customer side, cashier behind the till
const HX=MX-.95,HZ=1.9,CX=MX+.85,CZ=2.65;
function hero(t,o={}){P(DINO,Object.assign({t,x:HX,z:HZ,ry:.7,face:'happy:grin'},o))}
function cashier(t,o={}){P(CASH,Object.assign({t,x:CX,z:CZ,ry:-1.05,face:'happy:smile'},o))}
// A: HOOK. till 4: the items slide over the scanner (beep beep), the list is complete; the cashier freezes and calls the police. dolly push-in
sh(0,(t,r)=>{mkt(t,{});const k=C(r/2.2);beltItems(k);
 hero(t,{face:'happy:grin',aR:-.4+Math.sin(t*3)*.1});trolleyAt(HX-.2,.5,PI*.1,{full:0});
 const call=r>2.4;cashier(t,{face:call?'wide:o':'happy:smile',hold:call?'phone':null,aR:call?-2.5:-1.1+Math.sin(t*7)*.35,zR:call?.35:.1,hy:call?.3:0});
 const q=eio(C(r/3.8));cam3(t,mix3([MX-.6,2.5,8.2],[MX-.3,2.05,6.0],q),mix3([MX,1.2,2.2],[MX-.05,1.45,2.3],q),46,.4);
 UI();if(!call){const n=Math.min(4,Math.floor(k*4.5+.2));pill2('SHOPPING LIST: '+n+'/4 '+(n==4?'✅':'🛒'),345,n==4?'#7CFC9A':'#ffffff',DARK,C(sp(r-.15,10,.5)))}else pill2('📞 POLICE',345,'#ffe14d','rgba(150,10,10,.9)',C(sp(r-2.45,12,.5)))});
// B: orbit around him: eleven years of forgotten milk flash by; today the whole list, he lifts the batteries
sh(T('s1'),(t,r)=>{mkt(t,{});beltItems(1);BITEMS[3].visible=false;
 const up=r>3.6;hero(t,{face:up?'happy:grin':'happy:smile',aR:up?-2.6:-.4,zR:up?.2:.06,hy:Math.sin(t*1.4)*.15});if(up){pinTo(BITEMS[3],DINO,'R',-.84,.2);BITEMS[3].rotation.set(0,PI/2,0)}
 cashier(t,{face:'wide:o',hold:'phone',aR:-2.5,zR:.35,talk:1});trolleyAt(HX-.2,.5,PI*.1,{full:0});
 const a=lerp(-.35,.3,eio(C(r/5.8)));cam3(t,[HX+Math.sin(a)*5.0,2.0,HZ+Math.cos(a)*5.0],[HX+.45,1.45,HZ+.2],48,.4);
 UI();const yrs=['2015','2016','2017','2018','2019','2020','2021','2022','2023','2024','2025'];
 if(r<3.4){const n=Math.min(11,1+Math.floor(r/.28));pill2('FORGOT THE MILK: '+yrs.slice(Math.max(0,n-2),n).map(y=>y+' ❌').join(' '),345,'#ff8a80',DARK,1)}else pill2('TODAY: 4/4 ✅ EVEN THE 🔋',345,'#7CFC9A',DARK,C(sp(r-3.4,12,.5)))});
// C: the cashier on the shop loudspeaker; crane up over the aisles: every shopper freezes, the till light turns red
sh(T('s2'),(t,r)=>{mkt(t,{red:1,freeze:r>.6,ft:T('s2')});beltItems(1);
 cashier(t,{face:'wide:o',aR:-1.3,zR:.25,talk:1,lean:.15,hy:-.25});hero(t,{face:'wide:o'});trolleyAt(HX-.2,.5,PI*.1,{full:0});
 const q=eio(C(r/2.5));cam3(t,mix3([MX-.4,1.95,5.4],[MX-.6,4.3,8.8],q),mix3([MX+.75,1.75,2.6],[MX-.5,1.0,-1.6],q),lerp(42,56,q),.3);
 UI();pill2('📢 CODE RED · TILL 4',345,'#ffe14d','rgba(150,10,10,.9)',C(sp(r-.1,12,.5)))});
// D: the doors slide open: the chief storms in with the megaphone, rookie + cop behind, the police car flashing outside. tracking pan
sh(T('s3'),(t,r)=>{const dr=C(r/.6);mkt(t,{cops:1,red:1,door:dr,freeze:1,ft:T('s2')});beltItems(1);
 const a=C(r/2.4);P(CHIEF,{t,x:MX+lerp(8.6,1.0,eo(a)),z:lerp(1.5,4.0,eo(a)),ry:lerp(-PI/2,-2.3,a),walk:a<1?t:null,face:r>2.4?'angry:shout':'angry:flat',talk:r>2.4,aR:-1.5,zR:.3,hy:r>2.4?.3:0});pinTo(MEGA,CHIEF,'R',-.8,.3);MEGA.rotation.set(0,lerp(-PI/2,-2.3,a),0);
 const b=C((r-.5)/2.2);P(ROOK3,{t,x:MX+lerp(9.0,3.0,eo(b)),z:lerp(1.2,3.4,eo(b)),ry:-1.7,walk:b>0&&b<1?t:null,face:'wide:o'});
 const c2=C((r-.9)/2.2);P(COP2,{t,x:MX+lerp(9.2,3.6,eo(c2)),z:lerp(2.0,4.6,eo(c2)),ry:-1.9,walk:c2>0&&c2<1?t:null,face:'angry:flat'});
 hero(t,{face:r>2.4?'wide:o':'happy:smile',ry:PI/2+.5,aL:r>3?-2.9:-.2,aR:r>3?-2.9:-.3,zL:r>3?.2:0,zR:r>3?-.2:.06});cashier(t,{face:'wide:o'});trolleyAt(HX-.2,.5,PI*.1,{full:0});
 const q=eio(C(r/4.4));cam3(t,mix3([MX+3.4,2.3,9.6],[MX+.4,2.3,8.8],q),mix3([MX+6.5,1.3,1.5],[MX+.3,1.4,3.0],q),50,.4);
 UI();if(r>4.0)pill2('🚨 DOORS LOCKED',345,'#ffe14d','rgba(150,10,10,.9)',C(sp(r-4.0,12,.5)))});
// E: he holds up his phone; chief + rookie lean in. push-in, then the explainer pill
sh(T('s4'),(t,r)=>{mkt(t,{cops:1,red:1,freeze:1,ft:T('s2')});beltItems(1);
 hero(t,{face:'happy:smile',hold:'phone',aR:lerp(-.3,-2.2,eo(C(r/.7))),zR:.2,ry:.35});
 P(CHIEF,{t,x:MX-2.2,z:2.5,ry:1.25,face:'wide:o',lean:.18,hx:.15,aR:-.6});MEGA.visible=false;P(ROOK3,{t,x:MX-2.5,z:1.1,ry:1.0,face:'wide:o',lean:.12});
 cashier(t,{face:'wide:o'});trolleyAt(HX-.2,.5,PI*.1,{full:0});
 const q=eio(C(r/5.1));cam3(t,mix3([MX-1.2,2.1,7.0],[MX-1.25,1.95,5.6],q),[MX-1.4,1.6,2.0],46,.4);
 UI();if(r>.9)pill2('Memopai = reminder friend 💬',345,'#ffffff','#128c7e',C(sp(r-.9,12,.5)));if(r>3.2)pill2('in WhatsApp · reminds others too 👥',450,'#ffffff',DARK,C(sp(r-3.2,12,.5)))});
// F: 'Arrest the phone!' : low angle, chief points, the cop slaps cuffs-sized evidence bag over the phone
sh(T('s5'),(t,r)=>{mkt(t,{cops:1,red:1,freeze:1,ft:T('s2')});beltItems(1);
 P(CHIEF,{t,x:MX-2.2,z:2.5,ry:.9,face:'angry:shout',talk:1,aR:-1.6,zR:-.2,lean:.12});
 hero(t,{face:'wide:o',hold:'phone',aR:-2.2,zR:.2,ry:.35});P(COP2,{t,x:MX-3.0,z:1.4,ry:.9,face:'angry:flat',aR:-1.6,aL:-1.6});cashier(t,{face:'wide:o'});
 SHK=r<.3?7:0;const q=eio(C(r/1.3));cam3(t,mix3([MX-2.4,.95,6.2],[MX-2.2,1.0,5.3],q),[MX-1.8,1.95,2.3],52,.3);SHK=0;
 UI();pill2('📱 UNDER ARREST',345,'#ffe14d','rgba(150,10,10,.9)',C(sp(r-.1,14,.5)))});
// G: the wife's chat with Memopai (last week) -> the Accept card on his phone
sh(T('s6'),(t,r)=>{NOFX=0;UI();burst("#0f4a44","#1f9e8a",t*.25);
 if(r<3.7){phoneUI(540,lerp(990,950,eo(r/4)),lerp(1.0,1.06,eo(r/4)),r,{list:[{a:0,date:'FRI 4 DEC · 19:02'},
  {a:.25,me:1,text:'Remind Dino every Friday at 5 PM: the shopping 🛒',time:'19:02'},
  {a:1.6,me:0,text:'✅ Got it! I’ll ask Dino to tap Accept. Every Friday · 17:00 🛒',time:'19:02'}]});pill2('His wife Ana’s WhatsApp 📱',345,'#ffffff',DARK,C(sp(r-.1,12,.5)))}
 else{inviteCard3(C((r-3.75)/.35),C((r-5.2)/.5));pill2('He taps Accept. Once.',345,'#7CFC9A',DARK,C(sp(r-3.8,12,.5)))}});
// H: today, Friday 17:00: he walks in through the sliding doors with a trolley as the ping lands. tracking dolly
sh(T('s7'),(t,r)=>{mkt(t,{door:C(r/.8)});
 const a=C(r/3.3);const x=MX+lerp(9.2,4.6,eo(a)),z=lerp(1.5,2.6,eo(a));hero(t,{x,z,ry:-PI/2-.2,walk:a<1?t:null,face:'happy:grin',aR:-1.0,aL:-1.0});trolleyAt(x-.85,z+.05,-PI/2-.2,{full:0});
 const q=eio(C(r/3.4));cam3(t,mix3([MX+7.4,2.0,6.8],[MX+3.0,1.9,6.6],q),[x-.4,1.3,z],48,.4);
 UI();const n1=C((r-.1)/.3)*C((2.4-r)/.25);if(n1>0)notif(338,n1,'Memopai ⏰ Fri 17:00 · from Ana','The shopping: milk, eggs, bread, batteries 🛒');
 if(r>2.4)pill2('HE DOES THE SHOPPING ✅',345,'#7CFC9A',DARK,C(sp(r-2.4,12,.5)))});
// I: the chief's own phone pings (from HIS wife) -> he puts a milk carton on the belt, beep, everyone stares
sh(T('s8'),(t,r)=>{mkt(t,{cops:1,freeze:1,ft:T('s2')});
 const put=r>2.5,pp=eo(C((r-2.5)/.6));
 P(CHIEF,{t,x:MX-.85,z:lerp(3.6,1.0,pp),ry:put?PI/2:.25,walk:put&&pp<1?t:null,face:put?'sleepy:flat':'wide:o',hold:put?null:'phone',aR:put?-1.2:-1.9,zR:.2,hx:put?.2:-.1});
 if(put){pinTo(MILKC,CHIEF,'R',-.84,.2)}
 cashier(t,{face:put?'happy:grin':'wide:o',aR:put?-1.0:-.3});hero(t,{x:MX-2.3,z:1.7,ry:.6,face:'happy:grin',aR:-2.6+Math.sin(t*9)*.3,zR:.3});P(ROOK3,{t,x:MX-3.1,z:2.4,ry:.7,face:'happy:smile'});
 const q=eio(C(r/4.4));cam3(t,mix3([MX-1.0,2.4,8.6],[MX-.9,2.05,7.0],q),mix3([MX-.8,1.6,3.2],[MX-.6,1.35,2.2],q),46,.4);
 UI();const n1=C((r-.1)/.3)*C((2.5-r)/.25);if(n1>0)notif(338,n1,'Memopai ⏰ from Sanja (your wife)','Buy milk 🥛 · again');
 if(r<2.5){const h=scr3(MX-.85,2.5,lerp(3.6,1.0,pp));sweat(h[0]+70,h[1],t,C((r-.6)/.3))}
 if(r>3.0)pill2('CHIEF: MILK 🥛 ✅',345,'#7CFC9A',DARK,C(sp(r-3.0,12,.5)))});
sh(T('cta'),(t,r)=>{endcard(t,r)});
// cover: him at till 4 with the complete shopping, cashier on the loudspeaker, chief storming in with the megaphone, cop washes
sh(1000,(t,r)=>{mkt(1.3,{cops:1,red:1,door:1,freeze:1,ft:1});beltItems(1);
 hero(t,{face:'happy:grin',aR:-2.6,zR:.2,ry:.6});pinTo(BITEMS[3],DINO,'R',-.84,.2);
 cashier(t,{face:'wide:o',aR:-1.3,zR:.25,lean:.15,hy:-.25});trolleyAt(HX-.2,.5,PI*.1,{full:0});
 P(CHIEF,{t,x:MX+1.15,z:4.7,ry:-.6,face:'angry:shout',aR:-1.5,zR:.3});CHIEF.g.updateMatrixWorld(true);pinTo(MEGA,CHIEF,'R',-.8,.3);MEGA.rotation.set(0,-.7,0);
 P(ROOK3,{t,x:MX+2.3,z:3.3,ry:-.9,face:'wide:o'});
 cam3(t,[MX-.3,2.3,9.8],[MX+.75,1.3,2.8],50,0)});
