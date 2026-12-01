// 2026-12-01 18:00 FUN FACT 2 — "Mum! There's a spider living in your running shoes!" PAPER CUT-OUT v2 (look6paper kit v2: hallP, trainersP, spiderP, calP, barP, parkStreetP)
const MUM={hair:'bob',hairc:'#3b2416',jumper:'#e85d3f',limb:'#2a1d14'};
const RUN={hair:'bob',hairc:'#3b2416',jumper:'#3f9e8f',limb:'#2a1d14',cap:'#f2b134'};
const KID={hair:'pigtails',hairc:'#c9772f',jumper:'#7b5ea7',limb:'#2a1d14'};
function mug(x,y){cutout(()=>{X.fillStyle='#fff6e2';X.beginPath();X.roundRect(x-24,y-10,48,56,8);X.fill();X.strokeStyle='#fff6e2';X.lineWidth=8;X.beginPath();X.arc(x+26,y+16,14,-1.4,1.4);X.stroke();X.fillStyle='#e85d3f';X.fillRect(x-24,y+8,48,10)},{d:4})}
function shoesHeld(x,y){X.save();X.translate(x,y+40);X.scale(.42,.42);trainersP(0,0,1,{web:0});X.restore()}
function homeA(t,r,o={}){hallP(t,{dusk:o.dusk,open:o.open||0,outside:()=>parkStreetP(t,{dusk:o.dusk,runner:o.runner,who:RUN})})}
// A: HOOK. tight on the cobwebbed new trainers + dangling spider, pull back: kid pointing, mum in the doorway with her tea, guilty
function shotA(t,r,clean){const q=pq(r),tq=pq(t);const pb=clean?1:eio(C((r-.2)/1.6));
 cam(lerp(420,540,pb),lerp(1460,1080,pb),lerp(2.1,1.0,pb),t,.3);homeA(t,r);
 trainersP(430,1650,.78,{web:1,spider:1,t:tq,dust:1});
 cutout(()=>sm(230,1760,.72,Object.assign({t:tq,eyes:'wide',brow:'up',mouth:clean||r<2.6?'open':'o',talk:clean?0:tq,look:[.6,.4],armR:clean?95:lerp(40,95,C(q/.4)),bendR:0,armL:-20,tilt:pjit(r)},KID)),{d:8});
 const mx=clean?760:lerp(1000,760,eo(C((q-.3)/.8)));
 cutout(()=>sm(mx,1760,1.05,Object.assign({t:tq,walk:!clean&&q>.3&&q<1.1?tq:null,eyes:clean||r>1.4?'open':'happy',lid:clean||r>1.4?.35:0,brow:clean||r>1.4?'worried':'up',mouth:clean||r>1.4?'wavy':'smile',flip:1,look:[-.6,.5],sweat:clean||r>1.8,armR:70,bendR:-60,tilt:pjit(r),holdR:(x,y)=>mug(x,y)},MUM)),{d:10});
 paperGrain();if(!clean)label3('Your running shoes 🕸️',C((r-1.6)/.3));}
sh(0,(t,r)=>shotA(t,r,0));
// B: the calendar flips Jan -> Dec while you keep giving the thumbs up: "next week"
sh(T('f0')-.1,(t,r)=>{const q=pq(r),tq=pq(t);cam(540,lerp(900,1020,eo(r/2.4)),lerp(1.08,1.0,eo(r/2.4)),t,.3);
 paperBg('#e9d6b0','#d9bf93');X.fillStyle='rgba(140,90,40,.1)';for(let i=0;i<12;i++)X.fillRect(-200+i*130,0,40,1500);
 cutout(()=>{X.fillStyle='#7b5ea7';X.beginPath();X.roundRect(140,1180,800,280,40);X.fill();X.fillStyle='#6a4f93';X.beginPath();X.roundRect(110,1240,120,240,30);X.fill();X.beginPath();X.roundRect(850,1240,120,240,30);X.fill()},{d:9});
 X.fillStyle='#c99a68';X.fillRect(-200,1470,1500,700);
 const k=Math.min(10,Math.floor(C((r-.2)/2.0)*11));const f=((r-.2)/2.0*11)%1;
 calP(540,480,1.0,Math.max(0,k),k>=10?1:eo(C(f*1.6)));
 cutout(()=>sm(540,1640,.95,Object.assign({t:tq,eyes:'happy',brow:'up',mouth:'smile',talk:tq,look:[0,0],armR:150+Math.sin(tq*8)*10,bendR:-30,armL:-30,tilt:pjit(r)},MUM)),{d:10});
 paperGrain();if(r>2.0)paperTag('"Next week" 👍',540,1240,(r-2.0)/.25,{size:56,rot:.04});});
// C: 2002, a UK study: three groups of people (camera cranes across them)
sh(T('f1')-.1,(t,r)=>{const q=pq(r),tq=pq(t);cam(lerp(470,610,eio(C(r/3.8))),lerp(1080,1040,eo(r/3)),lerp(1.08,1.0,eo(r/3.8)),t,.3);
 paperBg('#2c4a6b','#1f3550');X.strokeStyle='rgba(255,255,255,.07)';X.lineWidth=2;for(let i=0;i<30;i++){X.beginPath();X.moveTo(-200+i*60,0);X.lineTo(-200+i*60,1920);X.stroke();X.beginPath();X.moveTo(-200,i*70);X.lineTo(1300,i*70);X.stroke()}
 cutout(()=>{X.fillStyle='#3a6a8f';X.fillRect(-200,1420,1500,600)},{d:8});
 const G=[[300,'#9aa7b1','A'],[540,'#6fa8dc','B'],[780,'#f2b134','C']];
 G.forEach((g,gi)=>{cutout(()=>{X.fillStyle='#fff6e2';X.beginPath();X.roundRect(g[0]-60,860,120,110,14);X.fill();X.fillStyle='#2a1d14';X.font='900 80px Inter';X.textAlign='center';X.textBaseline='middle';X.fillText(g[2],g[0],918)},{d:6});
  for(let k=0;k<3;k++){const x=g[0]-64+k*64,ap=C((r-.3-gi*.5-k*.12)/.3);if(ap<=0)continue;
   cutout(()=>sm(x,lerp(1700,1480,eo(ap)),.42,{t:tq+k,eyes:'open',brow:gi==2?'up':'flat',mouth:gi==2?'smile':'smile',col:'#fff6e2',jumper:g[1],hair:['curl','bob','spike'][k],hairc:['#3b2416','#c9772f','#2a1d14'][k],limb:'#2a1d14',tilt:pjit(r,k+gi*3),armR:gi==2?60:0,bendR:-40,holdR:gi==2?(xx,yy)=>{cutout(()=>{X.fillStyle='#fff6e2';X.fillRect(xx-22,yy-14,44,56);X.fillStyle='#e85d3f';X.fillRect(xx-22,yy-14,44,10)},{d:3})}:null}),{d:6})}});
 paperGrain();docChip('UK study · 2002 · 248 adults',C(r/.3),{x:160,y:318});});
// D: the result as paper bars: A + B ~ a third, C (wrote down the day + time) 91% — camera pushes in on C
sh(T('f2')-.1,(t,r)=>{const tq=pq(t);const r3=r-(T('f3')-T('f2'));const push=eio(C((r3-.2)/1.2));
 cam(lerp(540,590,push),lerp(1040,1060,push),lerp(1.0,1.08,push),t,.3);
 paperBg('#fff1d6','#f3dcb0');X.fillStyle='rgba(42,29,20,.06)';for(let i=0;i<24;i++)X.fillRect(-200,300+i*60,1500,3);
 cutout(()=>{X.fillStyle='#2a1d14';X.fillRect(170,1300,740,10)},{d:3});
 barP(300,1300,170,320,C((r-.3)/.7),'#9aa7b1','A\njust go','38%');
 barP(540,1300,170,295,C((r-.6)/.7),'#6fa8dc','B\nmotivated','35%');
 barP(780,1300,170,620,C((r3-.6)/.9),'#f2b134','C\nday + time','91%');
 if(r3>.2)cutout(()=>{X.save();X.translate(780,1300-lerp(0,620,eo(C((r3-.6)/.9)))+200);X.rotate(.06);X.fillStyle='#fff6e2';X.fillRect(-110,-70,220,120);X.fillStyle='#e85d3f';X.fillRect(-110,-70,220,22);X.fillStyle='#2a1d14';X.font="800 34px 'Comic Relief',Inter";X.textAlign='center';X.fillText('Tue 18:00',0,6);X.fillText('park',0,42);X.restore()},{d:5});
 if(r3>1.4)paperDots(t,16);
 paperGrain();docChip('Exercised that week',C(r/.3),{x:160,y:318});});
// E: the Memopai beat: the exact message -> ✅ (step 1)
sh(T('s1')-.1,(t,r)=>{NOFX=1;paperBg('#0b5c4a','#13886a');paperDots(t,14,['#25d366','#fff6e2','#f2b134']);
 cam(540,lerp(1000,980,eo(r/3)),1.0,t,.2);
 phoneUI(540,1130,1.0,r,{typing:r>2.0&&r<2.7,list:[{a:-1,date:'TUE 1 DEC'},{a:.5,me:1,text:'Remind me every Tuesday at 18:00: go for a run 🏃',time:'17:58'},{a:2.7,me:0,text:'✅ Got it! Every Tue · 18:00 🏃',time:'17:58'}]});
 steps3(1,C(r/.3),{labels:['You text Memopai 💬','18:00: it pings ⏰','You run ✅']});paperGrain(.1);});
// F: Tuesday 18:00, dusk hallway: the ping, you grab the shoes (web snaps) and head out the door (step 2 -> 3)
sh(T('s2')-.1,(t,r)=>{const q=pq(r),tq=pq(t);const wx=q<1.1?lerp(260,420,C(q/.6)):lerp(420,820,C((q-1.1)/1.1));
 cam(lerp(480,640,eio(C(r/2.6))),1080,lerp(1.08,1.0,eo(r/2.6)),t,.35);homeA(t,r,{dusk:1,open:C((q-1.0)/.4)});
 if(q<1.0)trainersP(430,1650,.78,{web:C(1-(q-.7)/.2),t:tq});
 cutout(()=>sm(wx,1760,1.05,Object.assign({t:tq,walk:(q<.6||q>1.1)?tq*1.4:null,eyes:'happy',brow:'up',mouth:q>1.0?'grin':'smile',look:[.6,0],armR:q>.9?70:20,bendR:-30,tilt:pjit(r),holdR:q>.9?(x,y)=>shoesHeld(x,y):null},RUN)),{d:10});
 notif(338,C((r-.05)/.3)*(1-C((r-1.4)/.25)),'Memopai','⏰ 18:00 · Go for a run 🏃');
 if(r>1.55)steps3(3,(r-1.55)/.3,{labels:['You text Memopai 💬','18:00: it pings ⏰','You run ✅']});
 paperGrain();});
// G: payoff = frame 1 reversed: same hallway, shoes gone, you jog past outside, the spider moves out with a tiny suitcase
sh(T('p1')-.1,(t,r)=>{const q=pq(r),tq=pq(t);cam(lerp(560,470,eo(C(r/2.2))),lerp(1100,1250,eo(C(r/2.2))),lerp(1.0,1.2,eo(C(r/2.2))),t,.3);
 homeA(t,r,{dusk:1,open:1,runner:lerp(-100,1200,C(r/2.4))});
 X.strokeStyle='rgba(255,255,255,.5)';X.lineWidth=2;X.beginPath();X.moveTo(380,1560);X.lineTo(330,1600);X.stroke();
 spiderP(lerp(430,260,C(q/2)),1600,.95,{t:tq,walk:1,bag:1});
 paperGrain();label3('You, Tuesday 18:05 😌',C(r/.3));});
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): clean pulled-back frame 1
sh(1000,(t,r)=>shotA(1.37,3,1));
