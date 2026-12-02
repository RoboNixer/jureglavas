// 2026-12-02 13:00 WHAT IS MEMOPAI — "Is Memopai free?" (EXPLAINER CARD look5ex; craft ladder: gymCard3, gymBag3, cancelLaptop3, crisps3, dumbbell3)
const MUM={hair:'perm',hairc:'#2a1a14',col:'#c68a5e',jumper:'#d9486a',lashes:1};
const KID={hair:'curl',hairc:'#1e1714',col:'#8d5a3b',tee:'#ffb000'};
function lounge(t,o={}){proom(t,{wall:o.dusk?'#5a4a7a':'#f4d9c0',wall2:o.dusk?'#3e3360':'#e7bf9f',lamp:880,plant:170,win:300,frame:[560,640],night:o.dusk?1:0,hz:1240});
 // shelf with trophies-of-nothing + clock + TV glow
 rr(640,760,300,22,6,'#8a5a3c',5);for(let k=0;k<4;k++)rr(660+k*66,700,40,60,6,['#5ad1ff','#ffd23f','#8ff07a','#ff8fb1'][k],5);
 circ(420,640,46,'#fff7e8',6);X.save();X.strokeStyle='#222';X.lineWidth=5;X.beginPath();X.moveTo(420,640);X.lineTo(420+Math.sin(t*.5)*30,640-Math.cos(t*.5)*30);X.moveTo(420,640);X.lineTo(440,654);X.stroke();X.restore();
 // rug
 X.save();X.fillStyle=o.dusk?'#6a4f8a':'#c86b4a';X.beginPath();X.ellipse(560,1560,430,70,0,0,7);X.fill();X.fillStyle='rgba(255,255,255,.18)';X.beginPath();X.ellipse(560,1560,360,50,0,0,7);X.fill();X.restore();}
// A: frame 1 = the kid bursts in holding the gym's WE MISS YOU card, mum mid-crisp on the sofa; camera pulls out, then pushes on the dusty bag; frame shrinks into the explainer card
sh(0,(t,r)=>{NOFX=1;exBg(t,{c1:'#2a1446',c2:'#7a2f6a',acc:'#ffb347'});
 const g=1-C((r-4.0)/.6);
 exFrame(t,r,(t,r)=>{lounge(t);
   psofa(620,1480,1.15,'#3f7fa5','#2f6a8a');
   const sh_=C((r-.2)/.25);
   sm(720,1500,.6,Object.assign({},MUM,{t,eyes:r>.4?'wide':'open',brow:r>.4?'up':null,mouth:r>.4?'o':'smile',look:[-.5,-.1],armR:35,bendR:-50,armL:30,bendL:60,
     holdR:(hx,hy)=>crisps3(hx+20,hy-20,.6,{t,rot:.5})}));
   gymBag3(890,1520,.52,{t});
   const kx=lerp(200,430,eo(C(r/.6)));
   sm(kx,1560,.5,Object.assign({},KID,{t,walk:r<.6?t*1.4:null,eyes:'wide',mouth:'open',talk:r<2.6?t:null,brow:'up',armR:165,bendR:10,armL:160,bendL:10,lean:-6,
     holdR:(hx,hy)=>gymCard3(hx+30,hy-150,.62,{t,open:C((r-1.7)/.4),rot:-.08+Math.sin(t*6)*.04})}));
   if(r>2.9&&r<4.2)sparkles(890,1400,C((r-2.9)/1),8,120,'#ffffff');},
  {x:120,y:450,w:840,h:850,grow:g,cx:r<2.6?lerp(470,580,eio(C(r/2.4))):lerp(560,760,eio(C((r-2.9)/1))),cy:r<2.6?lerp(1020,1100,eio(C(r/2.4))):lerp(1100,1230,eio(C((r-2.9)/1))),z:r<2.6?lerp(1.32,1.0,eio(C(r/2.4))):lerp(1.0,1.35,eio(C((r-2.9)/1)))});
 if(g>.9&&r<2.7)label3('You, 9 months in 🏋️',C((r-.35)/.3));
 if(g<.3){exTitle("'I'll cancel tomorrow' 🙃",r-4.4);exChip('📅 9 months · 0 visits',540,1240,r-4.7,{bg:'#ffffff'});exProgress(0,3);} });
// B: Memopai revealed (radar) -> 'Is it free?' -> NO. -> €3.99 a month
sh(T('q1')-.12,(t,r)=>{NOFX=1;exBg(t,{c1:'#062a24',c2:'#0f6b55',acc:'#7dffc4',icons:['💶','⏰','💬','✅','🔔']});
 exFrame(t,r,(t,r)=>{X.fillStyle='#0b3d33';X.fillRect(-500,-500,2200,3000);exRadar(540,980,t,C(r/.5));glow(540,980,420,'120,255,190',.35);
   memo(540,1260,1.0,{t,hop:C(r/.6)+ (r>3.4?C((r-3.4)/.5):0),wave:1,glow:1});
   if(r>4.0){const p=C((r-4.0)/.4);X.save();X.translate(540,760);X.rotate(-.06);X.scale(eo(p),eo(p));rr(-250,-80,500,160,40,'#ffffff',8);txt('€3.99',-40,-8,84,'#0f6b55',0,'900 ');txt('/ month',150,10,34,'#3a5a50',0,'800 ');X.restore()}},
  {x:120,y:450,w:840,h:850,cx:540,cy:lerp(1040,980,eo(r/3)),z:lerp(1.1,1.0,eo(r/3)),rot:lerp(2,0,eo(r/2))});
 exTitle(r<2.6?'What is Memopai? 💬':'Is it free? 🤔',r<2.6?r:r-2.6);
 if(r<2.6)exChip('Your reminder in WhatsApp',540,1240,r-.6,{bg:'#25d366',col:'#06301a'});
 if(r>3.35&&r<4.0)exWord('NO.',540,900,190,r-3.35,{col:'#ff5a5a',side:'#7a0f0f',rot:-6});
 if(r>4.2)exChip('Paid · cancel anytime in the chat',540,1240,r-4.2,{bg:'#ffffff'});
 exProgress(1,3);});
// C: step 1 — the exact message (phone breaks out of the frame), steps3(1)
sh(T('s1')-.12,(t,r)=>{NOFX=1;exBg(t,{c1:'#10224a',c2:'#2a5aa8',acc:'#9fd0ff'});
 const g=C(r/.45);
 exFrame(t,r,(t,r)=>{X.fillStyle='#e9e2d6';X.fillRect(-500,-500,2200,3000);
   phoneUI(540,1060,lerp(.8,1.0,eio(g)),r,{list:[{a:-1,date:'TODAY'},{a:.9,me:1,text:'Remind me Friday at 6: cancel the gym 🏋️',time:'20:14'},{a:2.7,me:0,text:'✅ Got it! Friday 18:00 ⏰ Cancel the gym 🏋️',time:'20:14'}],typing:r>2.1&&r<2.7});
   if(r>.6&&r<1.4)ffinger(lerp(860,800,eo(C((r-.6)/.5))),lerp(1700,1590,eo(C((r-.6)/.5))),1,-.4);},
  {x:120,y:450,w:840,h:850,grow:g,cx:540,cy:lerp(1000,1060,eo(r/3.5)),z:lerp(1.0,1.04,eo(r/3.5))});
 steps3(1,C((r-.3)/.3),{labels:['You text Memopai 💬','Friday 18:00: ping ⏰','Cancelled ✅']});});
// D: Friday 18:00 — dusk lounge, the reminder lands, she clicks Cancel on the laptop
sh(T('s2')-.1,(t,r)=>{NOFX=1;exBg(t,{c1:'#3a1406',c2:'#c2601f',acc:'#ffe08a'});
 exFrame(t,r,(t,r)=>{lounge(t,{dusk:1});glow(300,700,260,'255,190,120',.35);
   psofa(560,1480,1.15,'#3f7fa5','#2f6a8a');
   const dn=C((r-1.6)/.3);
   sm(300,1500,.6,Object.assign({},MUM,{t,eyes:dn>0?'happy':'open',mouth:dn>0?'grin':'smile',look:[.5,.3],armR:r>.9?95:40,bendR:r>.9?20:70,armL:40,bendL:70,
     holdL:(hx,hy)=>{rr(hx-24,hy-46,48,92,10,'#1b1b1f',5);if(r>.2&&r<1.2)glow(hx,hy,80,'120,255,190',.6)}}));
   rr(450,1430,420,40,10,'#8a5a3c',6);
   cancelLaptop3(650,1430,.58,{p:C((r-.8)/.7),done:dn});
   if(dn>0&&dn<1)sparkles(650,1200,dn,12,200,'#25d366');},
  {x:120,y:450,w:840,h:850,grow:1-C(r/.35),cx:lerp(500,560,eio(C(r/1.6))),cy:lerp(1170,1220,eio(C(r/1.6))),z:lerp(1.0,1.12,eio(C(r/1.6)))});
 notif(338,C((r-.15)/.3)*(1-C((r-1.15)/.25)),'Memopai','⏰ Friday 18:00 · Cancel the gym 🏋️');
 if(r>1.35)steps3(r<1.75?2:3,C((r-1.35)/.3),{labels:['You text Memopai 💬','Friday 18:00: ping ⏰','Cancelled ✅']});});
// E: payoff — same lounge as frame 1, the card goes in the bin, mum + kid laugh, word art €3.99 vs €40
sh(T('p1')-.35,(t,r)=>{NOFX=1;exBg(t,{c1:'#24103c',c2:'#7a3cb0',acc:'#ffb347'});
 exFrame(t,r,(t,r)=>{lounge(t);psofa(620,1480,1.15,'#3f7fa5','#2f6a8a');
   sm(660,1500,.6,Object.assign({},MUM,{t,eyes:'happy',mouth:'grin',armL:150+Math.sin(t*3)*8,bendL:20,armR:150-Math.sin(t*3)*8,bendR:20,tilt:Math.sin(t*2)*5}));
   // bin + the card flying in
   rr(190,1440,120,140,14,'#9aa3b5',6);rr(180,1430,140,24,8,'#7a8396',6);
   const fp=C(r/.9);if(fp<1){const cx=lerp(400,250,fp),cy=lerp(1150,1430,fp)-Math.sin(fp*Math.PI)*220;gymCard3(cx,cy,.3*(1-fp*.4),{t,rot:fp*6})}
   sm(420,1560,.5,Object.assign({},KID,{t,eyes:'happy',mouth:'grin',armL:fp<1?150:30,bendL:20,armR:30,bendR:40}));
   memo(890,1500,.42,{t,wave:1,hop:C((r-1)/.6)});},
  {x:120,y:450,w:840,h:850,cx:lerp(560,520,eio(r/3.5)),cy:lerp(1160,1120,eo(r/3.5)),z:lerp(1.15,1.02,eo(r/3.5))});
 exTitle("That's Memopai 😌",r);
 exWord('€3.99 ✓',540,1170,110,r-.9,{col:'#7dffc4',side:'#0b4a36',rot:-4});
 if(r>2.0)exWord('€40 ✗',540,1300,90,r-2.0,{col:'#ff5a5a',side:'#7a0f0f',rot:3});
 exProgress(3,3);});
// F: end card + CTA
sh(T('cta')-.12,(t,r)=>endcard(t,r));
// COVER (t=1000): frame 1 picture inside the card, everything below y 850
sh(1000,(t,r)=>{NOFX=1;exBg(3,{c1:'#2a1446',c2:'#7a2f6a',acc:'#ffb347'});
 exFrame(3,0,(t,r)=>{lounge(3);psofa(620,1480,1.15,'#3f7fa5','#2f6a8a');
   sm(720,1500,.6,Object.assign({},MUM,{t:3,eyes:'wide',brow:'up',mouth:'o',look:[-.5,-.1],armR:35,bendR:-50,armL:30,bendL:60,holdR:(hx,hy)=>crisps3(hx+20,hy-20,.6,{t:3,rot:.5})}));
   gymBag3(890,1520,.52,{t:3});
   sm(430,1560,.5,Object.assign({},KID,{t:3,eyes:'wide',mouth:'open',brow:'up',armR:165,bendR:10,armL:160,bendL:10,lean:-6,holdR:(hx,hy)=>gymCard3(hx+30,hy-150,.62,{t:3,open:0,rot:-.08})}));},
  {x:150,y:880,w:780,h:680,cx:540,cy:1130,z:1.0,rot:0});});
// STILLS for the grid post (label-free, full screen)
sh(2000,(t,r)=>{NOFX=1;exFrame(3,0,(t,r)=>{lounge(3);psofa(620,1480,1.15,'#3f7fa5','#2f6a8a');
   sm(720,1500,.6,Object.assign({},MUM,{t:3,eyes:'wide',brow:'up',mouth:'o',look:[-.5,-.1],armR:35,bendR:-50,armL:30,bendL:60,holdR:(hx,hy)=>crisps3(hx+20,hy-20,.6,{t:3,rot:.5})}));
   gymBag3(890,1520,.52,{t:3});
   sm(430,1560,.5,Object.assign({},KID,{t:3,eyes:'wide',mouth:'open',brow:'up',armR:165,bendR:10,armL:160,bendL:10,lean:-6,holdR:(hx,hy)=>gymCard3(hx+30,hy-150,.62,{t:3,open:0,rot:-.08})}));},
  {grow:1,cx:600,cy:1150,z:1.25});});
sh(2001,(t,r)=>{NOFX=1;exFrame(3,0,(t,r)=>{lounge(3,{dusk:1});glow(300,700,260,'255,190,120',.35);psofa(560,1480,1.15,'#3f7fa5','#2f6a8a');
   sm(330,1500,.6,Object.assign({},MUM,{t:3,eyes:'happy',mouth:'grin',look:[.5,.3],armR:95,bendR:20,armL:40,bendL:70,holdL:(hx,hy)=>{rr(hx-24,hy-46,48,92,10,'#1b1b1f',5)}}));
   rr(500,1430,440,40,10,'#8a5a3c',6);cancelLaptop3(700,1430,.62,{p:1,done:1});},
  {grow:1,cx:560,cy:1180,z:1.3});});
sh(2002,(t,r)=>{NOFX=1;exFrame(3,0,(t,r)=>{lounge(3);psofa(620,1480,1.15,'#3f7fa5','#2f6a8a');
   sm(660,1500,.6,Object.assign({},MUM,{t:3,eyes:'closed',mouth:'grin',armL:150,bendL:20,armR:150,bendR:20,
     holdR:(hx,hy)=>{rr(hx-24,hy-46,48,92,10,'#1b1b1f',5)}}));
   sm(420,1560,.5,Object.assign({},KID,{t:3,eyes:'happy',mouth:'grin',armL:30,bendL:40,armR:30,bendR:40}));
   memo(870,1500,.42,{t:3,wave:1});},
  {grow:1,cx:600,cy:1150,z:1.25});});
