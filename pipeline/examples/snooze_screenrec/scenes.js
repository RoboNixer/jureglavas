// 2026-11-29 13:00 WHAT IS MEMOPAI — "What if it pings at a bad time? Reply snooze." (SCREEN-RECORD explainer opened by the hit recipe)
// craft ladder (look3.js): sm hair 'long', sm headset, gameDen3(), tvBoss3(), screenRec3(), tapRipple3()
const YOU={hair:'long',hairc:'#3a2418',col:'#e8b48a',lashes:1,jumper:'#ff8a3d',headset:'#3ef0ff'};
const BAE={hair:'spike',hairc:'#151515',col:'#8d5a3b',beard:1,beardc:'rgba(30,20,15,.9)',jumper:'#2ea47a'};
const TV=[300,860,360,220];
function grade(c,a){X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='multiply';X.fillStyle=`rgba(${c},${a})`;X.fillRect(0,0,1080,1920);X.restore()}
function padHands(o,mash){return Object.assign({armL:150,bendL:-150,armR:150,bendR:-150,holdR:(x,y)=>pad3(x-30+(mash?Math.sin(mash*40)*4:0),y-6,.9,(mash?Math.sin(mash*31)*.06:0))},o)}
function phoneHand(x,y,s,on,txt2){X.save();X.translate(x,y-40);X.scale(s,s);rr(-40,-70,80,140,14,'#1b1b1f',5);rr(-32,-60,64,120,8,on?'#25d366':'#2a3550',0);if(txt2){txt('✓',0,-12,44,'#fff',0,'900 ');txt(txt2,0,32,15,'#fff',0,'800 ')}X.restore()}
function sofaYou(t,x,o){sm(x,1960,1.2,Object.assign({t},YOU,o));psofa(560,1900,1.25,'#5a3f9a','#43307a')}
// A: frame 1 tight on the boss fight, pull out across the den: your partner shouts from the kitchen doorway; then the reminder lands mid-fight
function shotA(t,r,cv){const pull=cv?1:eo(C((r-.3)/1.9)),push=cv?0:eo(C((r-3.2)/1.4));
 if(cv)cam(560,930,1.0,t,0);else cam(lerp(lerp(300,560,pull),560,push),lerp(lerp(900,1150,pull),1080,push),lerp(1.9,1.0,pull)+push*.28,t,.08);
 const hp=lerp(.55,.12,C(r/5));gameDen3(t,{tv:TV,hp,lives:1,door:860,shelf:1080,hit:Math.sin(t*2)>.3});
 const pinged=!cv&&r>5.0,yell=!cv&&r<2.9;
 const bx=lerp(1020,790,eo(C(r/.7)));
 sm(cv?790:bx,1700,.82,Object.assign({t,walk:(!cv&&r<.7)?t:null,flip:1,eyes:'wide',brow:'angry',mouth:yell?'open':'frown',talk:yell?t:null,look:[-.8,.1],armL:120,bendL:-40,armR:30,bendR:-30},BAE));
 sofaYou(t,480,padHands({eyes:pinged?'wide':'open',lid:pinged?0:.2,brow:pinged?'worried':'angry',mouth:pinged?'o':'flat',sweat:pinged?1:0,look:pinged?[.1,.6]:[-.9,-.2],tilt:pinged?0:-6},pinged?0:t));
 grade('120,110,200',.12);
 if(cv)return;
 if(r>2.9&&r<4.9)label3('You, final boss 🎮',C((r-2.9)/.2)*(1-C((r-4.7)/.2)));
 if(r>5.0)notif(338,C((r-5.0)/.3),'Memopai','⏰ Book the garage for the car 🚗')}
sh(0,(t,r)=>shotA(t,r));
// B: the question. Memo hops onto the sofa arm; you swivel between the TV and the phone
const B0=T('q1')-.3;
sh(B0,(t,r)=>{const u=eo(C(r/3.8));cam(lerp(420,600,u),lerp(1000,1120,u),lerp(1.22,1.0,u),t,.06,lerp(-.03,.01,u));
 gameDen3(t,{tv:TV,hp:.12,lives:1,door:860,shelf:1080,hit:1});
 const sw=Math.sin(r*7)>0;
 sofaYou(t,500,{eyes:'wide',brow:'worried',mouth:'wavy',sweat:1,look:sw?[-.9,-.1]:[.6,.5],tilt:sw?-8:6,armL:150,bendL:-150,holdL:(x,y)=>pad3(x+20,y,.85,.2),armR:120,bendR:-130,holdR:(x,y)=>phoneHand(x,y,.9,1)});
 const mp=C((r-.4)/.5);if(mp>0){memo(780,1420,.5,{t,hop:mp,glow:1,wave:r>1});if(mp<1)sparkles(780,1300,mp,10,160)}
 grade('120,110,200',.1);
 if(r<2.0)label3('Memopai 😎 · in your WhatsApp',C((r-.5)/.2));else qBubble3('What if it pings at a bad time? 🤔',C((r-2.0)/.25))});
// C: SCREEN-RECORD of the chat: reminder → you type "snooze" → 😴 back in 10 minutes
const C0=T('s2')-.2;
sh(C0,(t,r)=>{NOFX=1;X.setTransform(1,0,0,1,0,0);const g=X.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#2a1a5a');g.addColorStop(1,'#14465a');X.fillStyle=g;X.fillRect(0,0,1080,1920);
 const lp=.5+.5*Math.sin(t*1.3);glow(200,500,600,'255,60,200',.25+lp*.15);glow(900,1400,600,'62,240,255',.25+(1-lp)*.15);
 for(let k=0;k<22;k++){circ((k*173)%1080,((k*311)+t*60)%1920,3+k%4,'rgba(255,255,255,.18)',0)}
 const q=r+.2;phoneUI(540,1010,1.0,q,{list:[{a:0,me:0,text:'⏰ Book the garage for the car 🚗',time:'20:14'},{a:1.0,me:1,text:'snooze',time:'20:14'},{a:1.6,me:0,text:'😴 OK! I\'ll remind you again in 10 minutes.',time:'20:14'}]});
 tapRipple3(820,1560,C((r-.55)/.5));
 screenRec3(t,r)});
// D: ten minutes later: boss down, VICTORY, the reminder comes back, you book the garage
const D0=T('s3')-.2;
sh(D0,(t,r)=>{const u=eo(C(r/1.4)),v=eo(C((r-1.6)/1.2));cam(lerp(lerp(320,520,u),560,v),lerp(940,1100,u),lerp(1.5,1.0,u)+v*.22,t,.07);
 const win=C((r-.7)/.4);gameDen3(t,{tv:TV,hp:lerp(.12,0,C(r/.7)),lives:1,win,door:860,shelf:1080,hit:r<.7});
 const up=win>0&&r<1.6,ph=r>1.7;
 sofaYou(t,520,up?{eyes:'happy',brow:'up',mouth:'grin',armL:-160,bendL:10,armR:160,bendR:-10,holdR:(x,y)=>pad3(x,y-20,.85,.4),look:[-.5,-.3]}:
  ph?{eyes:'open',brow:'up',mouth:'smile',look:[.3,.7],armR:130,bendR:-140,holdR:(x,y)=>phoneHand(x,y,1.0,1,r>2.4?'Mon 9:00':''),armL:40,bendL:-60}:
  padHands({eyes:'wide',brow:'angry',mouth:'grin',look:[-.9,-.2]},t));
 if(win>0&&win<1)sparkles(300,820,win,14,240);
 grade('120,110,200',.08);
 if(r<1.4)label3('10 minutes later ⏱️',C(r/.2)*(1-C((r-1.2)/.2)));
 else if(r<2.5)notif(338,C((r-1.5)/.3)*(1-C((r-2.3)/.2)),'Memopai','⏰ Book the garage for the car 🚗');
 else label3('Garage: booked ✓',C((r-2.5)/.2))});
// E: payoff: partner walks in, high five over the sofa; TV keeps celebrating
const E0=T('p1')-.45;
sh(E0,(t,r)=>{const u=eo(C(r/2.4));cam(lerp(560,540,u),lerp(1120,1060,u),lerp(1.12,1.0,u),t,.05);
 gameDen3(t,{tv:TV,hp:0,lives:1,win:1,door:860,shelf:1080});
 const wk=eo(C(r/.8)),bx=lerp(980,760,wk),hi=eo(C((r-.9)/.25));
 sm(bx,1720,.86,Object.assign({t,walk:r<.8?t:null,flip:1,eyes:'happy',brow:'up',mouth:'grin',look:[-.6,.2],armL:lerp(30,150,hi),bendL:lerp(-30,20,hi),armR:20,bendR:-20},BAE));
 sofaYou(t,520,{eyes:'happy',brow:'up',mouth:'grin',blush:1,look:[.6,-.2],armR:lerp(40,150,hi),bendR:lerp(-40,10,hi),armL:150,bendL:-150,holdL:(x,y)=>pad3(x+20,y,.85,.2)});
 if(hi>.9&&r<1.5)sparkles(690,860,C((r-1.1)/.4),12,140);
 grade('255,200,160',.06);
 if(r>.5)label3('You, sorted 😌',C((r-.5)/.2))});
sh(T('cta'),(t,r)=>endcard(t,r));
sh(1000,(t,r)=>shotA(t,2.5,1));
