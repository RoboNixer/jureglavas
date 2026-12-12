// ================= GOOFY TOON CHARACTERS =================
const SKIN='#f6c9a3';
function toon(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);const t=o.t||0;
 const w=o.walk;const ph=w!=null?Math.sin(w*10):0;const bob=w!=null?Math.abs(Math.sin(w*10))*8:0;X.translate(0,-bob);
 [-1,1].forEach((d,i)=>{const p=w!=null?(i?ph:-ph):0;line([[d*26,-150],[d*30+p*30,-30]],22,O);line([[d*26,-150],[d*30+p*30,-30]],12,o.pants||'#2f3b57');ell(d*34+p*30+d*10,-18,34,18,o.shoes||'#2a2a2a',7)});
 const arm=(d,a)=>{const ang=(a!=null?a:(d>0?18:-18)+(w!=null?Math.sin(w*10+(d>0?0:Math.PI))*30:0))*Math.PI/180;const sx=d*62,sy=-270;const ex=sx+Math.sin(ang)*d*70,ey=sy+Math.cos(ang)*70;const hx=ex+Math.sin(ang*1.3)*d*58,hy=ey+Math.cos(ang*1.3)*58;
  line([[sx,sy],[ex,ey],[hx,hy]],30,O);line([[sx,sy],[ex,ey],[hx,hy]],18,o.shirt||'#3c5a9a');circ(hx,hy,20,o.hand||SKIN,6);return [hx,hy]};
 const hl=arm(-1,o.armL);
 path(()=>{X.moveTo(-70,-300);X.quadraticCurveTo(-100,-210,-80,-140);X.quadraticCurveTo(0,-110,80,-140);X.quadraticCurveTo(100,-210,70,-300);X.quadraticCurveTo(0,-325,-70,-300)},o.shirt||'#3c5a9a',0);vol(()=>{X.moveTo(-70,-300);X.quadraticCurveTo(-100,-210,-80,-140);X.quadraticCurveTo(0,-110,80,-140);X.quadraticCurveTo(100,-210,70,-300);X.quadraticCurveTo(0,-325,-70,-300)},0,-215,100,105);path(()=>{X.moveTo(-70,-300);X.quadraticCurveTo(-100,-210,-80,-140);X.quadraticCurveTo(0,-110,80,-140);X.quadraticCurveTo(100,-210,70,-300);X.quadraticCurveTo(0,-325,-70,-300)},null,8);
 if(o.belly)ell(0,-185,62,48,o.shirt2||'#4a6ab0',6);
 if(o.badge){path(()=>{for(let k=0;k<10;k++){const a=-Math.PI/2+k*Math.PI/5,r=k%2?11:24;X.lineTo(-34+Math.cos(a)*r,-250+Math.sin(a)*r)}X.closePath()},'#f2c94c',5)}
 if(o.jabot){path(()=>{X.moveTo(-26,-302);X.lineTo(26,-302);X.lineTo(14,-236);X.lineTo(0,-226);X.lineTo(-14,-236);X.closePath()},'#fff',5);line([[0,-296],[0,-238]],3,'#bbb')}
 if(o.tie)path(()=>{X.moveTo(-10,-300);X.lineTo(10,-300);X.lineTo(16,-220);X.lineTo(0,-200);X.lineTo(-16,-220);X.closePath()},'#c0392b',5);
 if(o.cardigan){line([[0,-300],[0,-130]],6);for(let k=0;k<3;k++)circ(-14,-270+k*40,7,'#f2e6c9',3)}
 if(o.robe){const rc=o.robe,pj=o.pj||'#9fc4e8';path(()=>{X.moveTo(-82,-170);X.lineTo(-96,-70);X.quadraticCurveTo(0,-56,96,-70);X.lineTo(82,-170);X.closePath()},rc,7);  // dressing gown (2026-12-02 bins reel): hem over the legs
  path(()=>{X.moveTo(-34,-306);X.lineTo(0,-210);X.lineTo(34,-306);X.closePath()},pj,5);for(let k=0;k<3;k++)line([[-14+k*14,-296+k*6],[-8+k*8,-240]],3,'rgba(255,255,255,.6)');
  line([[-34,-306],[-4,-200],[-70,-90]],10,'rgba(0,0,0,.18)');line([[34,-306],[4,-200]],10,'rgba(0,0,0,.18)');rr(-86,-186,172,22,8,o.belt||'#7a3b2a',5);path(()=>{X.moveTo(20,-176);X.lineTo(34,-110);X.lineTo(46,-112);X.lineTo(36,-176);X.closePath()},o.belt||'#7a3b2a',4)}
 const hr=arm(1,o.armR);
 if(o.holdR)o.holdR(hr[0],hr[1]);if(o.holdL)o.holdL(hl[0],hl[1]);
 const hw=o.hw||118,hh=o.hh||108,hy=-310-hh;X.save();X.translate(0,hy);X.rotate((o.tilt||0)*Math.PI/180);
 if(o.hair=='afro'){for(let k=0;k<11;k++){const a=Math.PI+k*Math.PI/10;circ(Math.cos(a)*hw*1.05,-20+Math.sin(a)*hh*1.1,48,'#5a3a22',7)}}
 if(o.hair=='pinkbun'){circ(0,-hh-34,50,'#ff8ccf',7);for(let k=-1;k<=1;k+=2)circ(k*hw*.95,-6,42,'#ff8ccf',7)}
 if(o.hair=='messy'){for(let k=0;k<9;k++){const a=Math.PI*1.05+k*Math.PI*.9/8;path(()=>{X.moveTo(Math.cos(a)*hw*.8,Math.sin(a)*hh*.8);X.lineTo(Math.cos(a)*hw*1.25,Math.sin(a)*hh*1.25-10);X.lineTo(Math.cos(a+.18)*hw*.9,Math.sin(a+.18)*hh*.9)},'#c9772e',6)}}
 if(o.hair=='bun'){circ(0,-hh-30,46,'#d9d9d9',7);for(let k=-1;k<=1;k+=2)circ(k*hw*.95,-10,40,'#d9d9d9',7)}
 circ(-hw+4,6,26,o.skin||SKIN,7);circ(hw-4,6,26,o.skin||SKIN,7);
 ell(0,0,hw,hh,o.skin||SKIN,8);
 if(o.hair=='comb'){for(let k=0;k<3;k++)path(()=>{X.moveTo(-80+k*14,-hh+18+k*4);X.quadraticCurveTo(10,-hh-30+k*6,90,-hh+30+k*8)},null,7,'#3a2a1a')}
 if(o.hair=='buzz'){path(()=>{X.ellipse(0,0,hw,hh,0,Math.PI*1.05,Math.PI*1.95)},'#3a2f2a',8);for(let k=0;k<14;k++)circ(-80+rnd(k)*160,-hh+30+rnd(k+5)*40,3,'#6a5a50',0)}
 if(o.hair=='bun'){path(()=>{X.ellipse(0,0,hw,hh,0,Math.PI*1.02,Math.PI*1.98)},'#d9d9d9',8)}
 if(o.hair=='pinkbun'){path(()=>{X.ellipse(0,0,hw,hh,0,Math.PI*1.02,Math.PI*1.98)},'#ff8ccf',8)}
 if(o.hair=='messy'){path(()=>{X.ellipse(0,0,hw,hh,0,Math.PI*1.05,Math.PI*1.95)},'#c9772e',8)}
 if(o.hair=='bald'){[-1,1].forEach(d=>{for(let k=0;k<3;k++)circ(d*(hw*.9+4),-hh*.32+k*26,24,o.hairc||'#d9d9d9',6)});X.globalAlpha=.55;ell(-hw*.3,-hh*.62,hw*.28,hh*.12,'#fff',0,-.3);X.globalAlpha=1}  // bald dome + grey side tufts (o.hairc)
 if(o.wig){const W=o.wigc||'#f3efe6';path(()=>{X.ellipse(0,0,hw*1.04,hh*1.04,0,Math.PI*1.0,Math.PI*2.0)},W,8);for(let k=0;k<4;k++){[-1,1].forEach(d=>{circ(d*(hw+6),-hh*.35+k*36,25,W,6);circ(d*(hw+6)-d*6,-hh*.35+k*36,10,null,4,'#c9c3b5')})}for(let k=0;k<5;k++)path(()=>{X.arc(-hw*.7+k*hw*.35,-hh*.72,22,Math.PI,0)},null,5,'#c9c3b5')}  // judge's wig (2026-11-28 court reel)
 if(o.headband){rr(-hw+6,-hh*.62,hw*2-12,26,10,'#e53935',6)}
 const E=o.eyes||'sleepy',lk=o.look||0;const ey=-22;
 const eye=(ex,r,lid,pupil)=>{circ(ex,ey,r,'#fff',7);if(E!='closed'){circ(ex+lk*r/40,ey+(lid>0?r*.25:0),pupil,O,0);circ(ex+lk*r/40-pupil*.35,ey-pupil*.3+(lid>0?r*.25:0),pupil*.3,'#fff',0)}
  if(lid>0){X.save();X.beginPath();X.arc(ex,ey,r,0,7);X.clip();X.fillStyle=o.skin||SKIN;X.fillRect(ex-r-2,ey-r-2,2*r+4,(2*r+4)*lid);X.restore();line([[ex-r,ey-r+(2*r)*lid],[ex+r,ey-r+(2*r)*lid]],7);circ(ex,ey,r,null,7)}};
 const bl=o.blink?1:0;
 if(E=='closed'||E=='happy'||bl){line([[-62,ey],[-22,ey]],8);line([[22,ey],[62,ey]],8)}
 else if(E=='sleepy'){eye(-42,30,.5,11);eye(44,26,.55,10)}
 else if(E=='wide'){eye(-44,38,0,9);eye(46,30,0,8)}
 else if(E=='crazy'){eye(-46,40,0,8);X.save();X.translate(0,6);eye(46,24,0,12);X.restore()}
 else if(E=='wink'){eye(-44,34,0,10);path(()=>{X.moveTo(20,ey+6);X.quadraticCurveTo(44,ey-20,68,ey+6)},null,9);line([[18,-70],[70,-80]],10)}
 else if(E=='angry'){eye(-42,30,.35,12);eye(44,28,.35,12);line([[-80,-62],[-16,-38]],12);line([[80,-62],[16,-38]],12)}
 if(o.unibrow&&E!='angry')line([[-74,-64],[-30,-70],[0,-62],[30,-70],[74,-64]],12,'#3a2a1a');
 if(o.glasses){circ(-42,ey,40,null,8);circ(44,ey,38,null,8);line([[-2,ey],[6,ey]],6);X.globalAlpha=.25;circ(-42,ey,36,'#bfe6ff',0);circ(44,ey,34,'#bfe6ff',0);X.globalAlpha=1}
 X.globalAlpha=.45;ell(-76,34,24,14,'#ff8a8a',0);ell(78,34,24,14,'#ff8a8a',0);X.globalAlpha=1;
 circ(0,22,o.nose||34,'#f59a8e',7);circ(-10,12,9,'#fff',0);
 if(o.beard){const bc=o.beardc||'#2a1a12';const bw=(o.hw||110)*.92;path(()=>{X.moveTo(-bw,-10);X.quadraticCurveTo(-bw-6,120,0,150);X.quadraticCurveTo(bw+6,120,bw,-10);X.quadraticCurveTo(bw-14,70,40,50);X.quadraticCurveTo(0,40,-40,50);X.quadraticCurveTo(-bw+14,70,-bw,-10);X.closePath()},bc,6);ell(0,100,30,20,o.skin||'#f2c49c',0)}
 const M=o.mouth||'flat';const my=70;const tk=o.talk!=null?Math.abs(Math.sin(o.talk*17)):0;
 if(o.talk!=null&&M!='scream'){ell(0,my,20+tk*10,8+tk*22,'#6b1d1d',7);if(o.teeth)rr(-14,my-8-tk*20,28,16,3,'#fff',4)}
 else if(M=='grin'){path(()=>{X.moveTo(-46,my-10);X.quadraticCurveTo(0,my+38,46,my-10);X.closePath()},'#6b1d1d',7);rr(-18,my-12,17,22,3,'#fff',4);rr(1,my-12,17,22,3,'#fff',4)}
 else if(M=='o')ell(0,my,16,20,'#6b1d1d',7);
 else if(M=='gums'){path(()=>{X.moveTo(-50,my-14);X.quadraticCurveTo(0,my+44,50,my-14);X.closePath()},'#6b1d1d',7);path(()=>{X.moveTo(-44,my-12);X.quadraticCurveTo(0,my-2,44,my-12);X.lineTo(44,my-4);X.quadraticCurveTo(0,my+8,-44,my-4);X.closePath()},'#ff8fa3',0)}
 else if(M=='creepy'){path(()=>{X.moveTo(-60,my-16);X.quadraticCurveTo(0,my+40,60,my-16);X.quadraticCurveTo(0,my+8,-60,my-16)},'#6b1d1d',7);for(let k=-4;k<=4;k++)rr(k*12-5,my-10+Math.abs(k)*-1,10,12,2,'#fff',2)}
 else if(M=='scream'){ell(0,my+6,40,46,'#6b1d1d',8);ell(0,my+30,22,12,'#ff7f8a',0)}
 else if(M=='sad')path(()=>{X.moveTo(-26,my+8);X.quadraticCurveTo(0,my-12,26,my+8)},null,8);
 else if(M=='smile')path(()=>{X.moveTo(-30,my-6);X.quadraticCurveTo(0,my+20,30,my-6)},null,8);
 else if(M=='buck'){line([[-24,my],[24,my]],8);rr(-14,my,13,18,3,'#fff',4);rr(1,my,13,18,3,'#fff',4)}
 else line([[-22,my],[22,my]],8);
 if(o.tape){X.save();X.translate(0,my);[-.35,.35].forEach(a=>{X.save();X.rotate(a);rr(-70,-16,140,32,4,'#cfcfcf',5);X.restore()});X.restore()}
 if(o.glow){[-42,44].forEach(ex=>{X.globalAlpha=.4;circ(ex,-22,40,'#ffe14d',0);X.globalAlpha=1})}
 if(o.mustache)path(()=>{X.moveTo(-40,my-18);X.quadraticCurveTo(0,my-36,40,my-18);X.quadraticCurveTo(0,my-6,-40,my-18)},'#3a2a1a',5);
 if(o.sweat){ell(hw-10,-60+((t*60)%30),10,16,'#7fd1ff',4)}
 if(o.tear){ell(-40,10+((t*70)%60),10,15,'#7fd1ff',4)}
 if(o.hat=='santa'){X.save();X.translate(0,-hh+16);X.rotate(.12);path(()=>{X.moveTo(-hw-6,0);X.quadraticCurveTo(-20,-150,hw*1.3,-60+Math.sin(t*3)*8);X.quadraticCurveTo(30,-60,hw+6,0);X.closePath()},'#d62f2f',8);circ(hw*1.32,-58+Math.sin(t*3)*8,22,'#fff',6);rr(-hw-16,-18,2*hw+32,36,18,'#fff',7);X.restore()}
 if(o.hat=='cop'){X.save();X.translate(10,-hh+20);X.rotate(-.18);path(()=>{X.moveTo(-hw-20,10);X.quadraticCurveTo(-hw,-70,0,-80);X.quadraticCurveTo(hw,-70,hw+20,10);X.closePath()},'#1d2b4f',8);rr(-hw-24,-6,2*hw+48,30,10,'#111a33',7);path(()=>{X.moveTo(-40,-60);X.lineTo(-20,-40);X.lineTo(-40,-20);X.lineTo(-60,-40);X.closePath()},'#f2c94c',5);path(()=>{X.moveTo(-hw-10,24);X.quadraticCurveTo(-hw*.3,70,hw*.6,30)},'#0b1222',7);X.restore()}
 if(o.lightbulb){const fl=o.lightbulb;X.save();X.translate(0,-hh-120);X.globalAlpha=fl;circ(0,0,70,'rgba(255,240,150,.35)',0);X.globalAlpha=1;circ(0,0,40,fl>.5?'#ffe866':'#888',7);rr(-18,34,36,26,4,'#999',5);X.restore()}
 X.restore();X.restore()}
// JUDGE (2026-11-28): white wig + black robe + jabot; o.pj=1 = robe thrown over striped pyjama trousers + pink slippers
function judge(x,y,s,o={}){toon(x,y,s,Object.assign({wig:1,jabot:1,shirt:'#1d1d26',hair:null,mouth:'flat',eyes:'sleepy',glasses:0,pants:o.pj?'#8fb4e6':'#1d1d26',shoes:o.pj?'#ff9fc4':'#2a2a2a'},o))}
function gary(x,y,s,o={}){toon(x,y,s,Object.assign({hair:'comb',hat:'cop',unibrow:1,belly:1,badge:1,shirt:'#3c5a9a',shirt2:'#4a6ab0',mouth:'buck',hw:122,hh:112,mustache:0},o))}
// ================= BACKGROUNDS & PROPS =================
function roomWall(c1='#f1dcc0',c2='#e7c9a6',tile='#6fa59a'){X.fillStyle=c1;X.fillRect(-3000,-3000,8000,4300);X.fillStyle=c2;X.fillRect(-3000,1300,8000,3000);
 X.fillStyle=tile;X.fillRect(-3000,1060,8000,40);for(let i=-20;i<40;i++){X.fillStyle=(i%2)?'#e9d6bd':'#dcc4a5';X.fillRect(i*120,1100,120,200)}}
function office(t){roomWall('#e8dcc8','#cdb796','#3c5a9a');rr(700,330,220,280,8,'#f7f0de',7);txt('WANTED',810,380,40,'#c0392b',0);txt('???',810,500,80,'#999',0);
 rr(120,350,230,170,8,'#fff8e8',7);txt('ARRESTS',235,400,34,'#333',0);txt('0',235,470,70,'#c0392b',0);
 rr(-200,1180,1500,60,10,'#8a5a30',8);rr(-150,1240,60,300,6,'#6a4422',6);rr(1140,1240,60,300,6,'#6a4422',6);rr(820,1100,120,80,8,'#d9d9d9',6);circ(880,1090,30,'#6b3e1f',5)}
function jail(t,dim){X.fillStyle=dim?'#3a3f4d':'#8b8f9a';X.fillRect(-3000,-3000,8000,8000);for(let r=0;r<30;r++)for(let c=-10;c<20;c++){X.fillStyle=((r+c)%3==0)?(dim?'#454a59':'#9aa0ac'):(dim?'#3f4453':'#939aa6');X.fillRect(c*140+(r%2)*70,r*70-200,134,64)}
 X.fillStyle=dim?'#2a2e38':'#6e737f';X.fillRect(-3000,1300,8000,2000);rr(150,1120,520,60,10,'#6a4a2a',7)}
function bars(){for(let k=0;k<9;k++)line([[60+k*125,-200],[60+k*125,2200]],26,O),line([[60+k*125,-200],[60+k*125,2200]],14,'#8c939e');rr(-40,250,1200,40,8,'#8c939e',8)}
function lockPhone(t,p,body,time='14:59',day='Sunday'){X.setTransform(1,0,0,1,0,0);X.fillStyle='#07080c';X.fillRect(0,0,1080,1920);X.globalAlpha=.5;circ(540,820,520,'#123a26',0);X.globalAlpha=1;
 X.save();X.translate(540,860);const z=lerp(1,1.12,p);X.scale(z,z);X.rotate(-.03);rr(-330,-620,660,1240,90,'#1b1b1f',10);const g=X.createLinearGradient(0,-600,0,600);g.addColorStop(0,'#2a1240');g.addColorStop(1,'#0c2a1c');X.fillStyle=g;X.beginPath();X.roundRect(-306,-596,612,1192,70);X.fill();rr(-70,-580,140,40,20,'#000',0);
 txt(day,0,-470,34,'#fff',0,'600 ');txt(time,0,-380,130,'#fff',0,'700 ');X.translate(0,-200);X.scale(.64,.64);X.translate(-540,0);notif(0,C(p*3),'Memopai',body);X.restore()}
function calendar(x,y,s,day){X.save();X.translate(x,y);X.scale(s,s);rr(-170,-200,340,400,22,'#fff',8);rr(-170,-200,340,100,22,'#e53935',8);txt('DAY',0,-150,50,'#fff',0);txt(String(day),0,40,190,'#151515',0);X.restore()}
// ---- cruiser(x,y,s,o): police car, side view. o={t, flip, speed (wheel spin), siren (blink lights), driver:{eyes,talk,shock,angry,sweat,look}, tilt}. y = ground line under wheels.
function cruiser(x,y,s,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);if(o.tilt)X.rotate(o.tilt);X.translate(0,-160);
 X.globalAlpha=.25;ell(0,165,330,24,'#000',0);X.globalAlpha=1;
 path(()=>{X.moveTo(-210,-60);X.lineTo(-150,-190);X.lineTo(140,-190);X.lineTo(220,-60);X.closePath()},'#f4f4f4',8);
 path(()=>{X.moveTo(-180,-66);X.lineTo(-135,-170);X.lineTo(-15,-170);X.lineTo(-15,-66);X.closePath()},'#bfe3ff',6);
 path(()=>{X.moveTo(5,-66);X.lineTo(5,-170);X.lineTo(125,-170);X.lineTo(190,-66);X.closePath()},'#bfe3ff',6);
 if(o.driver){X.save();X.beginPath();X.moveTo(5,-66);X.lineTo(5,-170);X.lineTo(125,-170);X.lineTo(190,-66);X.closePath();X.clip();const d=o.driver;
  circ(95,-92,62,'#ffd2a8',6);rr(40,-168,110,40,12,'#2d3f73',6);rr(30,-136,130,14,6,'#1d2a50',4);circ(95,-150,9,'#ffd23f',3);face2(95,-88,.32,d);
  if(d.sweat){ell(150,-110+((t*60)%20),6,10,'#7fd1ff',3)}X.restore()}
 X.globalAlpha=.35;path(()=>{X.moveTo(-120,-160);X.lineTo(-90,-160);X.lineTo(-140,-80);X.lineTo(-165,-80);X.closePath()},'#fff',0);X.globalAlpha=1;
 rr(-340,-70,690,160,46,'#f4f4f4',8);X.fillStyle='#2d4a8a';X.fillRect(-334,-8,678,46);txt('POLICE',0,16,46,'#fff',0);
 const bl=o.siren?(Math.floor(t*8)%2):0;rr(-80,-222,80,34,10,bl?'#ff4d4d':'#8a1f1f',6);rr(0,-222,80,34,10,bl?'#2f6bff':'#ff4d4d',6);
 if(o.siren){X.globalAlpha=.35;circ(bl?40:-40,-205,90,bl?'#4d7dff':'#ff4d4d',0);X.globalAlpha=1}
 ell(338,-30,16,22,'#fff6b0',5);rr(-352,-40,22,40,6,'#e53935',5);
 [[-200],[210]].forEach(([wx])=>{circ(wx,95,66,'#222',8);circ(wx,95,30,'#aaa',5);const a=t*(o.speed||0);for(let k=0;k<3;k++){const b=a+k*2.09;line([[wx,95],[wx+Math.cos(b)*26,95+Math.sin(b)*26]],6,'#555')}});
 X.restore()}
// ================= CROW (craft ladder 2026-11-11 10:00) =================
// crow(x,y,s,{t,flap,angry,talk,look,squint,shock,flip,scream}) — y = feet. Reusable bird character with wing flap follow-through.
function crow(x,y,s,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);
 const fl=o.flap?Math.sin(t*22+(o.ph||0)):0;const hop=o.flap?Math.abs(fl)*-18:0;X.translate(0,hop);
 if(!o.flap){line([[-20,-60],[-26,0]],9,'#e0a030');line([[20,-60],[24,0]],9,'#e0a030');line([[-40,2],[-10,2]],8,'#e0a030');line([[6,2],[40,2]],8,'#e0a030')}
 path(()=>{X.moveTo(-60,-120);X.lineTo(-170,-90+fl*10);X.lineTo(-160,-60);X.lineTo(-60,-80);X.closePath()},'#1f2230',7);
 ell(0,-120,90,72,'#2a2e40',8);ell(10,-100,52,36,'#3a3f58',0);
 X.save();X.translate(-20,-140);X.rotate(-.6+fl*.9);ell(-60,0,80,30,'#22263a',7);X.restore();
 const hx=60,hy=-205;circ(hx,hy,62,'#2a2e40',8);
 path(()=>{X.moveTo(hx+40,hy-14);X.lineTo(hx+(o.scream?120:130),hy+(o.scream?-30:4));X.lineTo(hx+44,hy+14);X.closePath()},'#f2b134',7);
 if(o.scream||o.talk!=null){const m=o.scream?1:Math.abs(Math.sin(o.talk*16));path(()=>{X.moveTo(hx+44,hy+16);X.lineTo(hx+118,hy+10+m*34);X.lineTo(hx+44,hy+28+m*10);X.closePath()},'#e09a1e',7)}
 const lk=o.look||0;const r=22;circ(hx+14,hy-14,r,'#fff',6);
 if(o.squint){X.fillStyle='#2a2e40';X.fillRect(hx+14-r,hy-14-r,2*r,r*.9);line([[hx+14-r,hy-14-r*.1],[hx+14+r,hy-14-r*.1]],6)}
 circ(hx+14+lk*8,hy-12,o.shock?6:10,'#111',0);circ(hx+10+lk*8,hy-16,3.5,'#fff',0);
 if(o.angry||o.scream)line([[hx-16,hy-48],[hx+40,hy-30]],10,'#111');
 X.restore()}
// door(x,y,s,o): a doorway with a swinging door. y = floor line, x = centre of the frame. o.open 0..1 (swing toward camera, hinge on left),
// o.col door colour, o.frame frame colour, o.inside colour/fn seen through the opening, o.sign optional label above. Size ~ 300x560 at s=1.
function door(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);const W=300,H=560,op=C(o.open||0);
 rr(-W/2-34,-H-34,W+68,H+34,10,o.frame||'#8a5a30',8);
 X.save();X.beginPath();X.rect(-W/2,-H,W,H);X.clip();if(typeof o.inside=='function')o.inside();else{X.fillStyle=o.inside||'#2a2230';X.fillRect(-W/2,-H,W,H)}
 const g=X.createLinearGradient(-W/2,0,W/2,0);g.addColorStop(0,'rgba(0,0,0,.35)');g.addColorStop(.4,'rgba(0,0,0,0)');X.fillStyle=g;X.fillRect(-W/2,-H,W,H);X.restore();
 const k=Math.cos(op*Math.PI*.5*1.05),pw=W*k,bulge=Math.sin(op*Math.PI*.5)*40;
 if(pw>4){const hx=-W/2;path(()=>{X.moveTo(hx,-H);X.lineTo(hx+pw,-H-bulge);X.lineTo(hx+pw,bulge*.3);X.lineTo(hx,0);X.closePath()},o.col||'#b5763c',7);
  X.globalAlpha=.25;path(()=>{X.moveTo(hx+pw*.15,-H*.9);X.lineTo(hx+pw*.85,-H*.92-bulge*.85);X.lineTo(hx+pw*.85,-H*.55-bulge*.8);X.lineTo(hx+pw*.15,-H*.55);X.closePath()},'#000',0);
  path(()=>{X.moveTo(hx+pw*.15,-H*.45);X.lineTo(hx+pw*.85,-H*.45-bulge*.6);X.lineTo(hx+pw*.85,-H*.1-bulge*.3);X.lineTo(hx+pw*.15,-H*.1);X.closePath()},'#000',0);X.globalAlpha=1;
  circ(hx+pw*.86,-H*.48-bulge*.55,14,'#f2c94c',5)}
 if(o.sign){rr(-110,-H-110,220,64,12,'#fff8e8',6);txt(o.sign,0,-H-78,34,'#333',0)}
 X.restore()}
// snowman(x,y,s,{t,melt:0-1,hat:'cop'|'top'|0,scarf:'#e53935'|0,face:{...face2 opts},sweat,arms:1,wave}) — y = ground line. melt squashes + widens + puddle.
function snowman(x,y,s,o={}){const t=o.t||0,m=C(o.melt||0);X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);
  if(m>0){X.globalAlpha=.85;ell(0,8,170+m*230,22+m*26,'#bfe6ff',6);X.globalAlpha=1;ell(-40,2,60+m*90,8+m*8,'#e9f7ff',0)}
  const sy=1-m*.78,sx=1+m*.35;X.save();X.scale(sx,sy);
  const W='#f7fbff',S2='#d6e6f5';
  const ball=(cy,r)=>{circ(0,cy,r,W,8);X.save();X.beginPath();X.arc(0,cy,r-4,0,7);X.clip();X.globalAlpha=.55;circ(r*.35,cy+r*.3,r*.9,S2,0);X.globalAlpha=1;X.restore();circ(-r*.35,cy-r*.4,r*.18,'#fff',0)};
  ball(-150,150);ball(-390,112);
  if(o.arms!==0&&m<.7){const w=o.wave?Math.sin(t*9)*18:0;line([[-90,-400],[-230,-470-w],[-270,-520-w]],12,'#6b4423');line([[-230,-470-w],[-275,-455-w]],9,'#6b4423');
    line([[90,-400],[230,-460+w],[275,-500+w]],12,'#6b4423');line([[230,-460+w],[270,-430+w]],9,'#6b4423')}
  [-330,-400,-470].forEach(b=>circ(0,b+10,11,'#222',0));
  ball(-590,92);
  if(o.scarf){rr(-100,-520,200,44,20,o.scarf,7);rr(30,-500,46,140,14,o.scarf,7);line([[40,-370],[40,-350]],6,'#fff');line([[66,-370],[66,-350]],6,'#fff')}
  const f=o.face||{};const lk=f.look||0;
  if(f.talk!=null||f.shock||f.angry||f.smug||f.squint){X.save();X.translate(0,-610);face2(0,0,.55,Object.assign({},f));X.restore()}
  else{circ(-30+lk,-625,12,'#222',0);circ(30+lk,-625,12,'#222',0);[-40,-20,0,20,40].forEach((dx,i)=>circ(dx,-560+Math.abs(dx)*-.25+12,7,'#222',0))}
  path(()=>{X.moveTo(-6+lk,-602);X.lineTo(90+lk,-588);X.lineTo(-6+lk,-578);X.closePath()},'#ff8a1e',6);
  if(o.hat=='cop'){rr(-95,-700,190,50,10,'#2d3f73',7);path(()=>{X.moveTo(-80,-690);X.quadraticCurveTo(0,-790,80,-690);X.closePath()},'#2d3f73',7);rr(-110,-662,220,22,10,'#1d2a50',6);circ(0,-718,13,'#ffd23f',4)}
  else if(o.hat=='top'){rr(-70,-800,140,130,8,'#222',7);rr(-110,-680,220,24,10,'#222',7);rr(-70,-712,140,22,0,'#c62828',0)}
  X.restore();
  if(o.sweat||m>.05){for(let k=0;k<5;k++){const ph=(t*1.6+k*.23)%1,dx=(k-2)*55*sx;X.globalAlpha=1-ph;ell(dx,(-520+ph*420)*sy,9,14,'#7fd1ff',3);X.globalAlpha=1}}
  X.restore()}
// ---- wombat(x,y,s,o): chunky wombat, side-ish 3/4 view. o={t, flip, walk (leg cycle), face:{talk,smug,squint,shock,angry,look}, shades (sunglasses), hat:'boss'}. y = ground.
function wombat(x,y,s,o={}){const t=o.t||0,F='#8a6a4f',F2='#6e523b',B='#a88768';X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);
 X.globalAlpha=.25;ell(0,4,230,22,'#000',0);X.globalAlpha=1;
 const lg=o.walk?Math.sin(t*12)*14:0;[[-130,lg],[-60,-lg],[70,lg],[140,-lg]].forEach(([lx,d])=>{rr(lx-28,-70+Math.abs(d)*.3,56,74,22,F2,7);ell(lx+d*.4,0,34,14,'#4a3828',5)});
 const br=1+Math.sin(t*3)*.015;X.save();X.scale(1,br);ell(0,-150,230,135,F,8);X.save();X.beginPath();X.ellipse(0,-150,226,131,0,0,7);X.clip();X.globalAlpha=.5;ell(60,-90,230,110,F2,0);X.globalAlpha=.35;ell(-80,-230,140,50,'#c9a888',0);X.globalAlpha=1;X.restore();X.restore();
 X.save();X.translate(150,-200);X.rotate(Math.sin(t*2)*.04);
 [-1,1].forEach(d=>{ell(d*70,-120,30,38,F,7);ell(d*70,-116,15,22,'#d9a7a0',0)});
 ell(0,-20,135,120,F,8);ell(10,30,95,70,B,0);
 X.save();X.translate(0,-55);face2(0,0,.5,Object.assign({},o.face||{}));X.restore();
 ell(18,10,52,34,'#3a2a20',7);circ(2,2,9,'#000',0);circ(34,2,9,'#000',0);circ(0,-4,8,'#fff',0);
 if(o.shades){rr(-95,-80,80,40,14,'#111',6);rr(5,-80,80,40,14,'#111',6);line([[-15,-62],[5,-62]],8,'#111');X.globalAlpha=.5;line([[-80,-72],[-55,-72]],6,'#fff');X.globalAlpha=1}
 if(o.hat=='boss'){rr(-90,-200,180,70,10,'#222',7);rr(-130,-140,260,22,10,'#222',7);rr(-90,-160,180,18,0,'#c62828',0)}
 X.restore();X.restore()}
// ---- pcube(x,y,s,o): small brown cube (wombat poop "die"), 3/4 view. o={rot, dots (draw dice dots), glow}
function pcube(x,y,s,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);const a=40,b=22;
 if(o.glow){X.globalAlpha=.35;circ(0,-30,90,'#ffd23f',0);X.globalAlpha=1}
 path(()=>{X.moveTo(-a,-b);X.lineTo(0,-2*b);X.lineTo(a,-b);X.lineTo(0,0);X.closePath()},'#9b7452',5);
 path(()=>{X.moveTo(-a,-b);X.lineTo(0,0);X.lineTo(0,2*a-b);X.lineTo(-a,2*a-2*b);X.closePath()},'#6f4f33',5);
 path(()=>{X.moveTo(a,-b);X.lineTo(0,0);X.lineTo(0,2*a-b);X.lineTo(a,2*a-2*b);X.closePath()},'#5a3e27',5);
 if(o.dots){circ(0,-b,6,'#f4e3c3',0);circ(-20,20,5,'#f4e3c3',0);circ(20,24,5,'#f4e3c3',0)}X.restore()}
// brain(x,y,s,{t,talk,shock,angry,smug,squint,look,mega,armL,armR,walk,cap,col,zz,stamp}) — talking brain character (feet at y). Craft ladder 2026-11-11 16:00.
function brain(x,y,s,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);
 const w=o.walk;const ph=w!=null?Math.sin(w*12):0;const bob=w!=null?Math.abs(ph)*10:Math.sin(t*3)*4;
 [-1,1].forEach((d,i)=>{const p=w!=null?(i?ph:-ph)*22:0;line([[d*38,-70],[d*44+p,-14]],20,O);line([[d*38,-70],[d*44+p,-14]],10,'#e7849c');ell(d*50+p,-10,30,14,'#7a2e45',6)});
 X.translate(0,-bob);const P=o.col||'#ff9fb8',D='#d9607e';
 const L=[[-100,-200,92],[100,-200,92],[-50,-280,92],[55,-285,88],[-115,-130,70],[115,-130,70],[0,-140,100]];
 L.forEach(([a,b,r])=>circ(a,b,r,P,9));L.forEach(([a,b,r])=>circ(a,b,r-4,P,0));
 X.save();X.globalAlpha=.35;circ(-60,-300,40,'#fff',0);X.restore();
 const fold=(pts)=>path(()=>{X.moveTo(pts[0],pts[1]);for(let i=2;i<pts.length;i+=4)X.quadraticCurveTo(pts[i],pts[i+1],pts[i+2],pts[i+3])},null,7,D);
 fold([0,-360,-20,-300,0,-250]);fold([-150,-240,-120,-270,-90,-230,-60,-200,-30,-240]);fold([150,-240,120,-275,95,-230,70,-195,40,-235]);fold([-170,-150,-150,-110,-120,-140]);fold([170,-150,150,-110,120,-140]);
 const arm=(d,a)=>{const ang=(a!=null?a:(d>0?25:-25)+(w!=null?Math.sin(w*12+(d>0?0:3))*25:Math.sin(t*5+d)*6))*Math.PI/180;const sx=d*170,sy=-140;const ex=sx+Math.sin(ang)*d*60,ey=sy+Math.cos(ang)*60;const hx=ex+Math.sin(ang*1.2)*d*50,hy=ey+Math.cos(ang*1.2)*50;
  line([[sx,sy],[ex,ey],[hx,hy]],20,O);line([[sx,sy],[ex,ey],[hx,hy]],10,'#e7849c');circ(hx,hy,17,'#ffc2d1',6);return [hx,hy]};
 arm(-1,o.armL);const hr=arm(1,o.armR);
 X.save();X.translate(0,-170);face2(0,0,.62,{talk:o.talk,shock:o.shock,angry:o.angry,smug:o.smug,squint:o.squint,look:o.look});X.restore();
 if(o.mega){X.save();X.translate(hr[0],hr[1]);X.rotate(-.35);path(()=>{X.moveTo(0,-22);X.lineTo(120,-70);X.lineTo(120,70);X.lineTo(0,22);X.closePath()},'#ffd23f',8);ell(120,0,22,70,'#f4a51c',8);rr(-30,-14,40,60,8,'#e53935',6);
  if(o.talk!=null){for(let k=0;k<3;k++){const a=(t*3+k/3)%1;X.globalAlpha=1-a;X.beginPath();X.arc(130,0,60+a*120,-.6,.6);X.lineWidth=10;X.strokeStyle='#fff';X.stroke()}X.globalAlpha=1}X.restore()}
 if(o.cap){path(()=>{X.moveTo(-120,-300);X.quadraticCurveTo(-20,-440,140,-330);X.quadraticCurveTo(200,-260,230,-200);X.lineTo(110,-310);X.quadraticCurveTo(0,-330,-120,-300)},o.cap,8);circ(235,-195,26,'#fff',7)}
 if(o.zz){X.font="900 70px Inter";X.fillStyle='#fff';X.strokeStyle=O;X.lineWidth=8;for(let k=0;k<3;k++){const a=(t*.6+k/3)%1;X.globalAlpha=Math.sin(a*Math.PI);const zx=150+a*120+k*10,zy=-330-a*200;X.strokeText('Z',zx,zy);X.fillText('Z',zx,zy)}X.globalAlpha=1}
 X.restore()}
// ---- clockman(x,y,s,o): walking alarm-clock character ("Time"). o={t, flip, face:{talk,smug,squint,shock,angry,look}, frozen (hands stop at 10:10), spin (hands race), ring (bells shake + motion lines), cuffs (handcuffed wrists), walk (leg cycle), col (body colour)}. y = ground under feet.
function clockman(x,y,s,o={}){const t=o.t||0,B=o.col||'#e94b3c',B2='#b8352a';X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);
 const rg=o.ring?Math.sin(t*60)*.08:0;X.rotate(rg*.3);
 const lg=o.walk?Math.sin(t*12)*18:0;[[-70,lg],[70,-lg]].forEach(([lx,d])=>{line([[lx,-120],[lx+d,-30]],22,O);line([[lx,-120],[lx+d,-30]],12,'#333');ell(lx+d+12,-18,38,18,'#2a2a2a',7)});
 // bells + hammer
 [-1,1].forEach(d=>{X.save();X.translate(d*120,-470);X.rotate(d*.5+(o.ring?Math.sin(t*55+d)*.25:0));path(()=>{X.arc(0,0,62,Math.PI,0);X.closePath()},'#ffd23f',7);rr(-10,-80,20,22,6,'#ffd23f',5);X.restore()});
 line([[0,-500],[0,-560]],12,O);circ(0,-565,16,'#ffd23f',6);
 if(o.ring){X.save();X.lineWidth=8;X.strokeStyle='#fff';[1,2].forEach(k=>{X.globalAlpha=.6-k*.15;X.beginPath();X.arc(0,-470,180+k*40+(t*200%30),-2.6,-0.5);X.stroke()});X.restore()}
 // arms
 const ar=(d)=>{const up=o.cuffs?0:Math.sin(t*4+d)*10;const hx=o.cuffs?d*28:d*190,hy=o.cuffs?-150:-230+up;line([[d*150,-300],[d*175,-260],[hx,hy]],22,O);line([[d*150,-300],[d*175,-260],[hx,hy]],12,'#333');circ(hx,hy,22,'#fff',6);return[hx,hy]};
 const L=ar(-1),R=ar(1);
 // body
 circ(0,-310,190,B,9);X.save();X.beginPath();X.arc(0,-310,186,0,7);X.clip();X.globalAlpha=.4;circ(70,-240,190,B2,0);X.globalAlpha=1;X.restore();
 circ(0,-310,150,'#fffaf0',7);
 for(let k=0;k<12;k++){const a=k*Math.PI/6;line([[Math.sin(a)*128,-310-Math.cos(a)*128],[Math.sin(a)*(k%3?140:116),-310-Math.cos(a)*(k%3?140:116)]],k%3?5:9,'#333')}
 // hands (behind the face features)
 const sp=o.spin?t*14:t*.05,hA=o.frozen?-Math.PI/3*1.0:sp/12,mA=o.frozen?Math.PI/3:sp;
 X.save();X.translate(0,-310);X.globalAlpha=.35;line([[0,0],[Math.sin(hA)*70,-Math.cos(hA)*70]],12,'#333');line([[0,0],[Math.sin(mA)*110,-Math.cos(mA)*110]],8,'#333');X.globalAlpha=1;circ(0,0,10,'#333',0);X.restore();
 X.save();X.translate(0,-330);face2(0,0,.62,Object.assign({},o.face||{}));X.restore();
 if(o.cuffs)cuffs(0,-150,.32,0,1);
 X.restore()}

// ---- hbird(): hummingbird character (2026-11-11 20:00 craft ladder). o:{t,face,flip,watch,tap,phone,col,belly,throat}
// blurred fast wings (3 ghost frames), long beak, hover bob; tap 0..1 lifts the near wing to tap a tiny wristwatch.
function hbird(x,y,s,o={}){const t=o.t||0;X.save();X.translate(x,y+Math.sin(t*7)*8);X.scale(s*(o.flip?-1:1),s);
 const col=o.col||'#e8833a',bel=o.belly||'#fff3e0',thr=o.throat||'#e53935';
 // far wing blur
 for(let k=0;k<3;k++){const a=Math.sin(t*60+k*2.1);X.globalAlpha=.22;X.save();X.translate(-10,-40);X.rotate(-1.1+a*.7);ell(0,-90,34,95,'#cfe8ff',0);X.restore()}X.globalAlpha=1;
 // tail
 path(()=>{X.moveTo(-70,40);X.lineTo(-170,110);X.lineTo(-150,60);X.lineTo(-185,55);X.lineTo(-80,10);X.closePath()},col,7);
 // body
 ell(0,10,105,72,col,8,-.35);ell(18,30,62,40,bel,0,-.35);
 // head + throat
 circ(70,-55,62,col,8);path(()=>{X.moveTo(40,-15);X.quadraticCurveTo(80,20,118,-25);X.quadraticCurveTo(90,-5,40,-15)},thr,0);
 // beak
 path(()=>{X.moveTo(122,-62);X.lineTo(250,-74);X.lineTo(124,-46);X.closePath()},'#2b2b2b',5);
 face2(78,-68,.42,o.face||{});
 // near wing (blur) or tapping wing
 if(o.tap!=null){const k=o.tap;X.save();X.translate(-5,-20);X.rotate(lerp(.25,.75,k));ell(45,0,90,28,'#bfe0ff',6);X.restore();}
 else for(let k=0;k<3;k++){const a=Math.sin(t*60+k*2.1+1);X.globalAlpha=k?0.3:0.55;X.save();X.translate(-5,-30);X.rotate(-1.3+a*.8);ell(0,-95,36,100,'#e3f2ff',k?0:5);X.restore()}
 X.globalAlpha=1;
 if(o.watch){X.save();X.translate(o.tap!=null?60:30,o.tap!=null?40:60);rr(-30,-8,60,16,6,'#5a3a2a',4);circ(0,0,24,'#fff',6);line([[0,0],[0,-14]],4);line([[0,0],[10,4]],4);X.restore()}
 if(o.phone){X.save();X.translate(40,70);X.rotate(-.15);rr(-26,-46,52,92,10,'#1b1b1f',5);rr(-19,-38,38,76,6,'#25d366',0);X.restore()}
 X.restore()}
// ---- feeder(): hanging red nectar feeder prop. lvl 0..1 nectar level, swing angle in rad
function feeder(x,y,s,lvl=1,swing=0){X.save();X.translate(x,y);X.scale(s,s);X.rotate(swing);line([[0,-260],[0,-150]],5,'#444');
 rr(-60,-160,120,200,40,'rgba(230,245,255,.55)',7);if(lvl>0){X.save();X.beginPath();X.roundRect(-56,-156,112,192,36);X.clip();X.fillStyle='#ff3b4f';X.fillRect(-60,36-192*lvl,120,200);X.restore()}
 rr(-60,-160,120,200,40,null,7);ell(0,60,130,36,'#e53935',8);for(let k=-1;k<=1;k++){circ(k*80,52,18,'#ffe14d',5)}X.restore()}
// ---- endcard(t,r,o): Memopai end card (owner asked for a logo end card + spoken call to action, 2026-11-11). Full screen: mascot pops in and bobs,
// "Memopai" wordmark, tagline, green "memopai.com" pill. Use as the LAST shot: sh(T('cta'),(t,r)=>endcard(t,r)). o={tag:'tagline text', url:'memopai.com'}
function endcard(t,r,o={}){NOFX=1;X.setTransform(1,0,0,1,0,0);
 const g=X.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#17123d');g.addColorStop(.55,'#2b2070');g.addColorStop(1,'#0d2748');X.fillStyle=g;X.fillRect(0,0,1080,1920);
 glow(540,620,640,'150,140,255',.5);for(let k=0;k<26;k++){const a=.25+.5*Math.abs(Math.sin(t*1.7+k));X.globalAlpha=a;circ(rnd(k)*1080,rnd(k+50)*1300+((t*18+k*40)%60),2+rnd(k+9)*4,'#fff',0)}X.globalAlpha=1;
 const p=C(sp(r,12,.5)),bob=Math.sin(t*3)*14;
 if(MAS.complete&&MAS.naturalWidth){const w=520*p,h=w*MAS.height/MAS.width;X.save();X.globalAlpha=.3;X.fillStyle='#000';X.beginPath();X.ellipse(540,930,Math.max(1,210*p-bob),24,0,0,7);X.fill();X.restore();X.drawImage(MAS,540-w/2,650-h/2+bob,w,h)}
 const a1=C((r-.2)/.3);X.save();X.globalAlpha=a1;X.translate(0,lerp(40,0,eo(a1)));txt('Memopai',540,1050,140,'#ffffff',0);txt(o.tag||'Your reminder assistant on WhatsApp',540,1152,38,'#cfd3ff',0,'600 ');X.restore();
 const a2=C(sp(r-.5,14,.5));if(a2>0){X.save();X.translate(540,1262);X.scale(a2*.9,a2*.9);X.font="900 66px 'Inter Display',Inter";const u=o.url||'memopai.com',w=X.measureText(u).width+110;X.fillStyle='#25d366';X.beginPath();X.roundRect(-w/2,-58,w,116,58);X.fill();txt(u,0,2,66,'#08301a',0);X.restore()}}

// wbin(x,y,s,o): wheelie bin (feet at y). o.col lid/body colour, o.full 0..1 rubbish overflowing, o.tilt deg (tilted back on its wheels while pulled), o.lid 0..1 lid open, o.flies
function wbin(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);X.rotate((o.tilt||0)*Math.PI/180);const col=o.col||'#2f7d4f',dk=o.dark||'#1f5a38';
 circ(-58,-26,26,'#222',7);circ(-58,-26,9,'#888',0);
 path(()=>{X.moveTo(-90,-40);X.lineTo(-110,-330);X.lineTo(110,-330);X.lineTo(90,-40);X.closePath()},col,8);if(typeof vol==='function')vol(()=>{X.rect(-110,-330,220,290)},-20,-190,110,150);
 for(let k=0;k<3;k++)line([[-60+k*60,-290],[-52+k*52,-70]],5,dk);rr(-122,-350,244,26,8,dk,7);
 if(o.full){const f=o.full;for(let k=0;k<7;k++){const bx=-90+k*30,by=-360-rnd(k)*70*f;circ(bx,by,26+rnd(k+3)*14,['#444','#5a5a5a','#3a3a3a','#e0e0e0'][k%4],6)}X.save();X.translate(40,-430*f);X.rotate(.4);rr(-30,-20,60,40,6,'#f2c94c',5);X.restore()}
 X.save();X.translate(-122,-350);X.rotate(-(o.lid||0)*1.9);rr(0,-24,252,30,10,col,7);rr(236,-30,30,18,6,dk,5);X.restore();
 rr(96,-372,26,46,8,dk,6);
 if(o.flies){for(let k=0;k<4;k++){const a=(o.t||0)*6+k*1.6;txt('·',Math.cos(a)*90,-470+Math.sin(a*1.3)*40,60,'#111',0)}}
 X.restore()}

// ================= PARKING METER (craft ladder 2026-11-12 09:00) =================
// pmeter(x,y,s,o): parking meter on a post, feet at y. o.l1/o.l2 = two display lines (e.g. 'PAID UNTIL','2:00 PM'),
// o.col display text colour, o.flash (true = display blinks red), o.coin 0..1 coin dropping into the slot, o.t time,
// o.shake px wobble, o.glow (display glow). Head centre ≈ y-560*s.
function pmeter(x,y,s,o={}){const t=o.t||0;X.save();X.translate(x+(o.shake?Math.sin(t*70)*o.shake:0),y);X.scale(s,s);
 if(typeof gshadow==='function')gshadow(0,0,70,.3);
 rr(-16,-430,32,430,8,'#5d6470',7);rr(-34,-20,68,24,6,'#4a505a',6);
 path(()=>{X.moveTo(-110,-430);X.lineTo(-110,-640);X.quadraticCurveTo(-110,-730,0,-735);X.quadraticCurveTo(110,-730,110,-640);X.lineTo(110,-430);X.quadraticCurveTo(0,-405,-110,-430)},'#9aa6b4',8);
 if(typeof vol==='function')vol(()=>{X.rect(-110,-735,220,320)},-20,-590,110,170);
 rr(-84,-690,168,120,18,'#0f1a14',7);const bl=o.flash?(Math.floor(t*6)%2):1;
 if(o.glow!==false&&bl&&typeof glow==='function')glow(0,-630,120,o.flash?'255,80,60':'120,255,170',.25);
 if(bl){txt(o.l1||'PAID UNTIL',0,-660,24,o.col||'#7dffb0',0,'800 ');txt(o.l2||'2:00 PM',0,-612,o.l2&&o.l2.length>8?30:40,o.col||'#7dffb0',0,'900 ')}
 rr(-24,-548,48,14,6,'#222',4);rr(-60,-510,120,46,10,'#7b8592',5);txt('P',0,-487,32,'#fff',0);
 if(o.coin!=null&&o.coin<1){const p=C(o.coin);const cy=lerp(-760,-545,eo(p));X.save();X.translate(lerp(60,0,p),cy);X.rotate(p*9);X.scale(lerp(1,.6,p),1);circ(0,0,30,'#f2c94c',6);circ(0,0,20,null,4,'#c79a22');X.restore()}
 X.restore()}

// router(x,y,s,o): home WiFi router (feet at y). o={t, on:0..1 (0 = red offline LED, 1 = green + wifi arcs pulse), label}
function router(x,y,s,o={}){const t=o.t||0,on=C(o.on||0);X.save();X.translate(x,y);X.scale(s,s);gshadow(0,0,190,.28);
 [-110,110].forEach((ax,i)=>{X.save();X.translate(ax,-90);X.rotate((i?1:-1)*.18+Math.sin(t*2+i)*.03);rr(-11,-170,22,175,10,'#2b2f3a',6);circ(0,-172,14,'#2b2f3a',5);X.restore()});
 rr(-170,-120,340,110,30,'#f3f4f8',8);vol(()=>X.roundRect(-170,-120,340,110,30),0,-80,170,60);rr(-150,-28,300,16,8,'#d6d9e2',0);
 for(let k=0;k<5;k++){const lit=on>.5?(k<4||Math.sin(t*14+k)>0):(k==0&&Math.sin(t*6)>-.3);const c=on>.5?'#3bdc6a':'#ff3b30';circ(-100+k*50,-62,11,lit?c:'#b9bdc8',4);if(lit)glow(-100+k*50,-62,40,on>.5?'80,240,120':'255,70,60',.5)}
 if(o.label)txt(o.label,0,-150,30,'#151515',0);
 if(on>0){for(let k=0;k<3;k++){const ph=((t*1.2+k/3)%1);X.save();X.globalAlpha=on*(1-ph)*.9;X.lineWidth=14;X.lineCap='round';X.strokeStyle='#25d366';X.beginPath();X.arc(0,-150,60+ph*170,-Math.PI*.78,-Math.PI*.22);X.stroke();X.restore()}}
 X.restore()}
// crt(x,y,s,o): retro 1999 CRT monitor + keyboard on a desk line at y. o={t, scr:'TEXT', scr2:'2nd line', col:screen colour, glowc:'r,g,b', on}
function crt(x,y,s,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);gshadow(0,0,260,.3);
 rr(-200,-470,400,360,40,'#e6dfc9',8);vol(()=>X.roundRect(-200,-470,400,360,40),0,-290,200,180);rr(-120,-120,240,60,14,'#d4ccb2',7);
 const col=o.col||'#1d63d6';rr(-160,-430,320,250,26,col,7);X.save();X.beginPath();X.roundRect(-160,-430,320,250,26);X.clip();
 for(let k=0;k<26;k++){X.fillStyle='rgba(0,0,0,.10)';X.fillRect(-160,-430+k*10+((t*40)%10),320,4)}X.restore();
 if(o.scr)txt(o.scr,0,o.scr2?-330:-305,o.scr.length>12?30:38,'#fff',6);if(o.scr2)txt(o.scr2,0,-270,30,'#ffe14d',6);
 glow(0,-305,260,o.glowc||'90,150,255',.35);circ(150,-150,8,'#5ad16a',0);
 rr(-230,-50,460,50,12,'#d9d2bb',7);for(let r=0;r<2;r++)for(let k=0;k<9;k++)rr(-210+k*47,-42+r*20,38,14,3,'#bdb59c',0);X.restore()}

// ---- pillbox(x,y,s,{full:[7 bools]|n, open:-1..6, lidP:0-1, t}): weekly pill organizer (M T W T F S S), 2026-11-12. full: which days still hold pills
// (array, or a number = first n days full). open: index of the day whose lid is flipping open (lidP 0..1). Bottom-centre at (x,y), width ~560*s.
function pillbox(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);const D='MTWTFSS',W=76,full=Array.isArray(o.full)?o.full:D.split('').map((_,i)=>i<(o.full==null?7:o.full));
 gshadow(0,0,320,.25);rr(-290,-110,580,110,22,'#ffffff',8);vol(()=>X.roundRect(-290,-110,580,110,22),0,-60,290,60);
 for(let i=0;i<7;i++){const cx=-246+i*82;rr(cx-W/2+4,-98,W-8,86,14,'#eef3f7',5);
  if(full[i]){circ(cx-12,-46,15,['#ff6b6b','#ffd23f','#7fd1ff','#8ff07a','#c4b2ff','#ff9fd6','#ffb74d'][i],5);ell(cx+14,-38,13,9,'#ffffff',4,.4)}
  const lp=i===o.open?eo(C(o.lidP||0)):0;X.save();X.translate(cx,-104);X.scale(1,1-lp*1.9);
  X.globalAlpha=.92;rr(-W/2+2,-22,W-4,30,10,['#ff8a80','#ffd54f','#81d4fa','#a5d6a7','#b39ddb','#f48fb1','#ffcc80'][i],5);X.globalAlpha=1;
  if(lp<.5)txt(D[i],0,-7,26,'#151515',0);X.restore()}
 X.restore()}

// armchair(x,y,s,{col,col2,front}) — cosy wingback armchair, y = floor line. Call once with front:0 BEFORE the seated toon (back + seat), then with front:1 AFTER it (arm rests + cushion lip) so the character sits inside.
function armchair(x,y,s,o={}){const c=o.col||'#b5523b',c2=o.col2||'#9a4230';X.save();X.translate(x,y);X.scale(s,s);
 if(!o.front){gshadow(0,0,300,.3);rr(-60-170,-30,30,40,8,'#5a3a26',6);rr(200,-30,30,40,8,'#5a3a26',6);
  path(()=>{X.moveTo(-230,-260);X.quadraticCurveTo(-250,-640,-120,-660);X.lineTo(120,-660);X.quadraticCurveTo(250,-640,230,-260);X.closePath()},c,8);vol(()=>{X.moveTo(-230,-260);X.quadraticCurveTo(-250,-640,-120,-660);X.lineTo(120,-660);X.quadraticCurveTo(250,-640,230,-260);X.closePath()},0,-500,240,200);
  for(let k=0;k<3;k++)circ(-90+k*90,-520,8,c2,0);rr(-240,-300,480,280,40,c2,8)}
 else{rr(-280,-340,110,330,46,c,8);rr(170,-340,110,330,46,c,8);circ(-225,-330,52,c,8);circ(225,-330,52,c,8);rr(-200,-90,400,70,30,c2,7)}
 X.restore()}
// wallcal(x,y,s,{weeks:6,marks:'x'|'heart', n, p, month}) — month wall calendar; Sunday column gets n marks (X or heart) that pop in as p goes 0..1.
function wallcal(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);const W=420,H=440;gshadow(0,H/2+20,180,.15);line([[0,-H/2-40],[0,-H/2]],5,'#555');circ(0,-H/2-44,9,'#888',4);
 rr(-W/2,-H/2,W,H,18,'#fff',7);rr(-W/2,-H/2,W,86,18,'#e53935',0);X.fillStyle='#e53935';X.fillRect(-W/2,-H/2+50,W,36);txt(o.month||'SUNDAYS',0,-H/2+44,44,'#fff',0);
 const wk=o.weeks||6,cw=W/7-6,chh=(H-110)/wk;for(let r=0;r<wk;r++)for(let c=0;c<7;c++){X.fillStyle=c==6?'#ffe9e6':'#f1f1f1';X.fillRect(-W/2+8+c*(cw+5),-H/2+96+r*chh,cw,chh-6)}
 const n=o.n==null?wk:o.n,p=o.p==null?1:o.p;for(let r=0;r<n;r++){const k=C(p*n-r);if(k<=0)continue;const cx=-W/2+8+6*(cw+5)+cw/2,cy=-H/2+96+r*chh+chh/2-3;X.save();X.translate(cx,cy);X.scale(eo(k)*1.0,eo(k)*1.0);
  if(o.marks=='heart'){path(()=>{X.moveTo(0,14);X.bezierCurveTo(-30,-6,-16,-30,0,-14);X.bezierCurveTo(16,-30,30,-6,0,14)},'#ff3d71',3)}else{line([[-18,-18],[18,18]],7,'#e53935');line([[18,-18],[-18,18]],7,'#e53935')}X.restore()}
 X.restore()}
// teacup(x,y,s,{t,steam}) — cup on saucer with curling steam.
function teacup(x,y,s,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);ell(0,0,70,16,'#fff',6);path(()=>{X.moveTo(-50,-60);X.lineTo(50,-60);X.quadraticCurveTo(46,-4,0,-4);X.quadraticCurveTo(-46,-4,-50,-60);X.closePath()},'#fff',6);
 X.lineWidth=7;X.strokeStyle='#222';X.beginPath();X.arc(56,-36,18,-1.4,1.4);X.stroke();ell(0,-60,50,10,'#a0522d',4);rr(-50,-44,100,10,4,'#7ec8e3',0);
 if(o.steam!==0){X.globalAlpha=.55;for(let k=0;k<3;k++){const ph=(t*.8+k/3)%1;X.lineWidth=6;X.strokeStyle='#fff';X.beginPath();for(let j=0;j<8;j++){const yy=-70-j*14-ph*30,xx=(k-1)*20+Math.sin(j*.8+t*3+k)*10;j?X.lineTo(xx,yy):X.moveTo(xx,yy)}X.stroke()}X.globalAlpha=1}
 X.restore()}

// ================= DRILL + OLD BOOK (craft ladder 2026-11-12 18:00) =================
// drill(x,y,s,o): cordless power drill, handle bottom at (x,y). o.col body colour, o.t time, o.spin (true = bit spins + motion lines),
// o.dust 0..1 dust layer + o.cob (cobweb strands from the top), o.rot radians, o.flip mirror.
function drill(x,y,s,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s*(o.flip?-1:1),s);const col=o.col||'#f2b33d',dk=o.dark||'#2b2b30',t=o.t||0;
 gshadow&&o.shadow&&gshadow(0,6,90,.25);
 rr(-46,-40,92,40,10,dk,7);rr(-40,-34,80,24,6,'#4a4a52',0);              // battery
 path(()=>{X.moveTo(-30,-40);X.lineTo(-38,-150);X.lineTo(22,-150);X.lineTo(30,-40);X.closePath()},dk,7); // grip
 rr(-14,-128,22,30,6,'#e04b3a',4);                                        // trigger
 rr(-70,-230,190,90,30,col,8);if(typeof vol==='function')vol(()=>X.roundRect(-70,-230,190,90,30),20,-190,95,45); // body
 for(let k=0;k<4;k++)line([[-50+k*14,-216],[-50+k*14,-158]],5,'rgba(0,0,0,.25)');
 rr(118,-212,46,54,10,dk,6);                                              // chuck
 const sp=o.spin?t*40:0;X.save();X.translate(164,-185);rr(0,-7,110,14,4,'#c9ccd3',4);for(let k=0;k<5;k++){const xx=10+k*20+((sp*6)%20);if(xx<104)line([[xx,-7],[xx+10,7]],4,'#7d828e')}X.restore();
 if(o.spin){for(let k=0;k<3;k++)line([[290,-215+k*30],[330,-215+k*30]],6,'rgba(255,255,255,.8)')}
 if(o.dust){X.globalAlpha=C(o.dust)*.75;for(let k=0;k<14;k++)ell(-60+rnd(k)*200,-232+rnd(k+5)*10,14+rnd(k+2)*12,7,'#b8b0a2',0);X.globalAlpha=1}
 if(o.cob){X.globalAlpha=.8;for(let k=0;k<5;k++){const a=-1.2+k*.35;line([[20,-232],[20+Math.cos(a)*170,-232-Math.abs(Math.sin(a))*150-60]],3,'rgba(255,255,255,.9)')}
  for(let r2=1;r2<4;r2++){X.beginPath();for(let k=0;k<5;k++){const a=-1.2+k*.35;const px=20+Math.cos(a)*55*r2,py=-232-Math.abs(Math.sin(a))*50*r2-20*r2;k?X.lineTo(px,py):X.moveTo(px,py)}X.strokeStyle='rgba(255,255,255,.8)';X.lineWidth=2.5;X.stroke()}X.globalAlpha=1}
 X.restore()}
// oldbook(x,y,s,o): thick leather-bound antique book (closed), centred at (x,y). o.rot radians, o.dust 0..1 (dust puff + specks), o.label spine/cover text, o.col leather colour.
function oldbook(x,y,s,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);const col=o.col||'#7a3b22';
 rr(-120,-150,240,300,14,'#efe2bf',7);for(let k=0;k<6;k++)line([[112,-130+k*50],[112,-110+k*50]],3,'#c9b98f');   // page block
 rr(-130,-160,236,320,16,col,8);if(typeof vol==='function')vol(()=>X.roundRect(-130,-160,236,320,16),-10,0,120,160);
 rr(-130,-160,40,320,12,'rgba(0,0,0,.25)',0);for(let k=0;k<3;k++)rr(-136,-110+k*100,52,14,6,'#c9a24a',3);  // spine bands
 rr(-70,-90,150,90,10,null,5,'#c9a24a');txt(o.label||'1668',5,-45,40,'#e8c35a',0);
 for(let k=0;k<4;k++)circ(-100+k*0+rnd(k)*170,-150+rnd(k+3)*300,5,'rgba(255,255,255,.35)',0);
 if(o.dust){const d=o.dust;X.globalAlpha=C(1.2-d);for(let k=0;k<10;k++){const a=k*.63;circ(Math.cos(a)*(120+d*160),Math.sin(a)*(120+d*120),26+d*30,'rgba(210,200,180,.7)',0)}X.globalAlpha=1}
 X.restore()}

// ================= TO-DO NOTEPAD (craft ladder 2026-11-12 18:00 v2) =================
// todo(x,y,s,o): wall notepad, top-centre at (x,y). o.items = ['Call Mom back',...] (max ~4), o.title ('TO DO'),
// o.w = pad width (default 460; use 540+ with LATER stamps), per-item arrays 0..1: o.show (line pops in), o.later (red LATER stamp slams on), o.done (green tick + strike-through).
function todo(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);const it=o.items||[],n=it.length,W=o.w||460,H=120+n*112;
 X.save();X.translate(8,10);rr(-W/2,0,W,H,18,'rgba(0,0,0,.18)',0);X.restore();
 rr(-W/2,0,W,H,18,'#fffbe8',7);rr(-W/2,0,W,84,16,'#ffd23f',7);txt(o.title||'TO DO',0,44,46,'#151515',0);
 for(let k=0;k<5;k++)circ(-W/2+50+k*90,0,11,'#8a8a8a',4);
 for(let i=0;i<n;i++){const sp=o.show?C(o.show[i]||0):1;if(sp<=0)continue;const yy=150+i*112;X.save();X.globalAlpha=sp;X.translate(lerp(-40,0,eo(sp)),0);
  const dn=o.done?C(o.done[i]||0):0,lt=o.later?C(o.later[i]||0):0;
  rr(-W/2+26,yy-24,48,48,10,dn>0?'#3ecf6a':'#fff',5);if(dn>0)line([[-W/2+36,yy],[-W/2+47,yy+12],[-W/2+66,yy-14]],8,'#fff');
  txt(it[i],-W/2+92,yy+2,36,dn>0?'#8a8a8a':'#151515',0,'700 ','left');
  if(dn>0)line([[-W/2+90,yy+2],[-W/2+90+(W-130)*dn,yy+2]],5,'#3ecf6a');
  if(lt>0){X.save();X.translate(W/2-92,yy);X.rotate(-.14);const z=lerp(2.2,1,eo(lt));X.scale(z,z);X.globalAlpha=C(lt*3)*sp;path(()=>X.roundRect(-82,-28,164,56,10),'#fff',6,'#e53935');txt('LATER',0,2,36,'#e53935',0);X.restore()}
  X.restore()}
 X.restore()}
// concert ticket prop (2026-11-12 22:00): perforated stub, title, date, barcode, optional glow + pop-in
// ticket(x,y,s,{rot,col,col2,title,sub,glow,p,stub})
function ticket(x,y,s,o={}){const p=o.p==null?1:C(o.p);if(p<=0)return;X.save();X.translate(x,y);X.rotate(o.rot||0);const k=s*(o.p==null?1:lerp(.3,1,eo(p))*(1+.15*Math.sin(Math.PI*p)));X.scale(k,k);
 if(o.glow)glow(0,0,260,o.glow,.45);const c1=o.col||'#ff4f7b',c2=o.col2||'#ffd23f';
 X.save();X.globalAlpha=.25;rr(-196,-86,400,180,22,'#000',0);X.restore();
 path(()=>{X.moveTo(-200,-90);X.lineTo(200,-90);X.lineTo(200,-22);X.arc(200,0,22,-Math.PI/2,Math.PI/2,true);X.lineTo(200,90);X.lineTo(-200,90);X.lineTo(-200,22);X.arc(-200,0,22,Math.PI/2,-Math.PI/2,true);X.closePath()},c1,7);
 X.save();X.setLineDash([10,10]);line([[90,-82],[90,82]],5,'rgba(255,255,255,.75)');X.restore();
 rr(-178,-70,250,140,14,'rgba(255,255,255,.18)',0);
 txt(o.title||'CONCERT',-52,-24,46,'#fff',8);txt(o.sub||'FRI · 10:00',-52,34,32,c2,6,'800 ');
 for(let i=0;i<9;i++){X.fillStyle='rgba(255,255,255,.9)';X.fillRect(106+i*9,-56,i%3?4:7,112)}
 txt('★',145,-70,26,c2,0);X.restore()}
// wineb: wine bottle prop (optional gift bow, glint). o:{rot,col,bow,glint,label}
function wineb(x,y,s,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);const c=o.col||'#5a1626';
 path(()=>{X.moveTo(-34,90);X.lineTo(-34,-30);X.quadraticCurveTo(-34,-62,-12,-78);X.lineTo(-12,-130);X.lineTo(12,-130);X.lineTo(12,-78);X.quadraticCurveTo(34,-62,34,-30);X.lineTo(34,90);X.quadraticCurveTo(0,100,-34,90)},c,7);
 vol(()=>{X.rect(-34,-80,68,170)},0,10,34,90);rr(-16,-150,32,26,6,'#c9a24a',5);rr(-30,-8,60,58,8,o.label||'#f3e7cf',5);circ(0,20,10,c,0);
 line([[-20,-40],[-22,70]],6,'rgba(255,255,255,.35)');
 if(o.bow){path(()=>{X.moveTo(0,-70);X.quadraticCurveTo(-40,-100,-36,-60);X.closePath()},'#e53935',4);path(()=>{X.moveTo(0,-70);X.quadraticCurveTo(40,-100,36,-60);X.closePath()},'#e53935',4);circ(0,-70,8,'#c62828',3)}
 if(o.glint){X.globalAlpha=.6+.4*Math.sin((o.t||0)*8);txt('✦',-26,-60,30,'#fff',0);X.globalAlpha=1}X.restore()}

// plant(x,y,s,o): potted house plant (pot base at y). o.wilt 0..1 (0 lush upright green, 1 drooping brown), o.dead 1 = bare brown stalks + fallen leaves,
// o.bloom 0..1 pink flowers on the tips, o.t sway time, o.n stems (default 6), o.pot colour, o.big leaf size multiplier. Leaves recolour green->brown with wilt.
function plant(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);const t=o.t||0,w=C(o.wilt||0),dead=o.dead?1:0,n=o.n||6,big=o.big||1;
 const mix=(a,b,k)=>{const pa=a.match(/\w\w/g).map(h=>parseInt(h,16)),pb=b.match(/\w\w/g).map(h=>parseInt(h,16));return'rgb('+pa.map((v,i)=>Math.round(v+(pb[i]-v)*k)).join(',')+')'};
 const kk=dead?1:w,leafC=mix('3fae4a','a3843f',kk),leafD=mix('2d8a3a','7d6230',kk),stemC=mix('2f7d39','7a5a2c',kk);
 gshadow(0,6,120,.3);
 const leaf=(lx,ly,a,sz,c)=>{X.save();X.translate(lx,ly);X.rotate(a);X.beginPath();X.ellipse(0,-sz*.5,sz*.32,sz*.55,0,0,7);X.fillStyle=c;X.fill();X.lineWidth=6;X.strokeStyle=O;X.stroke();X.beginPath();X.moveTo(0,-sz*.05);X.lineTo(0,-sz*.9);X.lineWidth=3;X.strokeStyle='rgba(0,0,0,.25)';X.stroke();X.restore()};
 for(let k=0;k<n;k++){const u=n>1?k/(n-1)-.5:0,sd=u<0?-1:1;const sway=Math.sin(t*1.6+k)*.05*(1-w);
  const a0=u*1.1+sway,L=(230-Math.abs(u)*70)*(1-w*.15);const tipA=a0*(1+w*.8)+sd*w*(1.5+Math.abs(u))+(Math.abs(u)<.1?w*1.3:0);
  const bx=0,by=-118,cx=bx+Math.sin(a0)*L*.55,cy=by-Math.cos(a0)*L*.55,ex=cx+Math.sin(tipA)*L*.5,ey=cy-Math.cos(tipA)*L*.5;
  X.beginPath();X.moveTo(bx,by);X.quadraticCurveTo(cx,cy,ex,ey);X.lineWidth=16;X.strokeStyle=O;X.stroke();X.lineWidth=8;X.strokeStyle=stemC;X.stroke();
  if(!dead){leaf(ex,ey,tipA,95*big*(1-w*.25),leafC);leaf((bx+cx)/2+(cx-bx)*.3,(by+cy)/2+(cy-by)*.3,a0+sd*.9+sd*w*.8,70*big*(1-w*.25),leafD);
   if(o.bloom>0){const b=eo(C(o.bloom));circ(ex+Math.sin(tipA)*60,ey-Math.cos(tipA)*60,22*b,'#ff7aa8',5);circ(ex+Math.sin(tipA)*60,ey-Math.cos(tipA)*60,8*b,'#ffe14d',0)}}}
 if(dead){for(let k=0;k<5;k++){X.save();X.translate(-150+k*70,-6);X.scale(1,.45);leaf(0,0,1.3+k*.4,60,'#9a7a3c');X.restore()}}
 // pot
 path(()=>{X.moveTo(-82,-120);X.lineTo(82,-120);X.lineTo(64,0);X.lineTo(-64,0);X.closePath()},o.pot||'#d0683f',8);rr(-98,-142,196,36,10,o.pot2||'#e07a4f',8);
 vol(()=>{X.beginPath();X.moveTo(-82,-120);X.lineTo(82,-120);X.lineTo(64,0);X.lineTo(-64,0);X.closePath()},0,-60,90,70);
 ell(0,-142,86,10,'#5a3a22',0);X.restore()}

// wcan(x,y,s,o): watering can (base at y). o.tilt radians (pour forward), o.pour 0..1 water stream + drops from the spout, o.t time, o.col
function wcan(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);X.rotate(o.tilt||0);const t=o.t||0,col=o.col||'#3aa0d8';
 X.beginPath();X.arc(-10,-150,70,Math.PI*1.05,Math.PI*1.95);X.lineWidth=26;X.strokeStyle=O;X.stroke();X.lineWidth=14;X.strokeStyle=col;X.stroke();
 path(()=>{X.moveTo(60,-110);X.lineTo(200,-210);X.lineTo(214,-190);X.lineTo(70,-60);X.closePath()},col,8);ell(212,-206,24,14,'#2c7fb0',6);
 rr(-90,-140,170,140,24,col,8);vol(()=>X.roundRect(-90,-140,170,140,24),-5,-70,85,70);rr(-90,-90,170,18,0,'rgba(255,255,255,.35)',0);
 if(o.pour>0){X.save();X.translate(212,-206);X.rotate(-(o.tilt||0));for(let k=0;k<14;k++){const q=((t*2.2+k/14)%1);const dx=20+q*60,dy=q*q*420;X.globalAlpha=C(o.pour)*(1-q*.6);circ(dx+Math.sin(k*3)*8,dy,9-q*3,'#7fd3ff',3)}X.restore()}
 X.restore()}
// ---- 2026-11-30 craft ladder: subBox() = a personified SUBSCRIPTION / free-trial box creature (any forgotten-thing character) ----
// o: {t,col,col2,label,icon,eyes:'smug'|'happy'|'wide'|'sad',mouth:'grin'|'chomp'|'o'|'frown',walk,sit,arm:deg,hold:fn,flip,blink,noshadow}
function subBox(x,y,s,o={}){const t=o.t||0,c=o.col||'#e94b3c',c2=o.col2||'#b8352a',W=150,H=150;X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);
 const w=o.walk,ph=w!=null?Math.sin(w*11):0,bob=w!=null?Math.abs(Math.sin(w*11))*10:Math.sin(t*3+(o.seed||0))*3;
 if(!o.noshadow)gshadow(0,0,110,.25);
 if(!o.sit){[-1,1].forEach((d,i)=>{const p=w!=null?(i?ph:-ph):0;line([[d*34,-40-bob],[d*38+p*22,-12]],18,O);line([[d*34,-40-bob],[d*38+p*22,-12]],9,'#2a2a2a');ell(d*40+p*22+d*8,-8,24,12,'#2a2a2a',5)})}
 else{[-1,1].forEach(d=>{line([[d*34,-40],[d*56,-6]],18,O);line([[d*34,-40],[d*56,-6]],9,'#2a2a2a');ell(d*64,-2,24,12,'#2a2a2a',5)})}
 X.translate(0,-bob);
 // arms
 const a1=(o.arm!=null?o.arm:-20+(w!=null?ph*25:Math.sin(t*2.4+(o.seed||0))*8))*Math.PI/180;
 [[-1,-a1*.6-.3],[1,a1]].forEach(([d,a])=>{const sx=d*W/2,sy=-120,hx=sx+d*Math.cos(a)*70,hy=sy-Math.sin(a)*70;line([[sx,sy],[hx,hy]],16,O);line([[sx,sy],[hx,hy]],8,c2);circ(hx,hy,15,'#fff',5);if(d>0&&o.hold)o.hold(hx,hy)});
 // box body (3/4 view): top flap, side
 path(()=>{X.moveTo(W/2,-H-40);X.lineTo(W/2+30,-H-60);X.lineTo(W/2+30,-60);X.lineTo(W/2,-40);X.closePath()},c2,7);
 path(()=>{X.moveTo(-W/2,-H-40);X.lineTo(-W/2+30,-H-60);X.lineTo(W/2+30,-H-60);X.lineTo(W/2,-H-40);X.closePath()},o.top||'#fff3',7);
 rr(-W/2,-H-40,W,H,10,c,7);X.globalAlpha=.18;rr(-W/2+8,-H-32,W*.35,H-16,8,'#fff',0);X.globalAlpha=1;
 const flap=Math.sin(t*5+(o.seed||0))*.15;X.save();X.translate(-W/2,-H-40);X.rotate(-.5+flap);rr(0,-12,W*.5,14,4,c2,5);X.restore();X.save();X.translate(W/2,-H-40);X.rotate(.5-flap);rr(-W*.5,-12,W*.5,14,4,c2,5);X.restore();
 // face
 const bl=o.blink||((Math.floor(t*1.3+(o.seed||0))%5==0)&&((t*1.3+(o.seed||0))%1<.12)),e=o.eyes||'smug',fy=-H+15;
 [-1,1].forEach(d=>{const ex=d*30;if(bl||e=='happy'){path(()=>{X.moveTo(ex-15,fy+4);X.quadraticCurveTo(ex,fy-14,ex+15,fy+4)},null,6,O)}else{ell(ex,fy,17,e=='wide'?22:19,'#fff',5);circ(ex+5,fy+(e=='sad'?6:2),e=='wide'?7:9,O,0);if(e=='smug'){X.fillStyle=c;X.fillRect(ex-20,fy-24,40,18);line([[ex-18,fy-6],[ex+18,fy-6]],5,O)}if(e=='sad')line([[ex-14,fy-26+d*-6],[ex+14,fy-26-d*-6]],5,O)}});
 const m=o.mouth||'grin',my=fy+44;
 if(m=='grin')path(()=>{X.moveTo(-28,my-6);X.quadraticCurveTo(0,my+22,28,my-6);X.closePath()},'#7a1f1f',5);
 else if(m=='chomp'){const k=Math.abs(Math.sin(t*12));ell(0,my,24,4+k*14,'#7a1f1f',5)}
 else if(m=='o')ell(0,my,12,15,'#7a1f1f',5);else path(()=>{X.moveTo(-22,my+8);X.quadraticCurveTo(0,my-10,22,my+8)},null,6,O);
 // label sticker
 if(o.label){X.save();X.translate(0,-62);X.scale(o.flip?-1:1,1);rr(-70,-22,140,40,10,'#fff',4);txt((o.icon?o.icon+' ':'')+o.label,0,7,o.label.length>8?20:24,'#222',0,'900 ');X.restore()}
 X.restore()}
// a coin flying along an arc from (x0,y0) to (x1,y1), p 0..1
function coinFly(x0,y0,x1,y1,p,s=1){if(p<=0||p>=1)return;const x=lerp(x0,x1,p),y=lerp(y0,y1,p)-Math.sin(p*Math.PI)*160;X.save();X.translate(x,y);X.scale(s*Math.abs(Math.cos(p*12)),s);circ(0,0,22,'#f2c94c',5);txt('€',0,10,26,'#a8791a',0,'900 ');X.restore()}

// ================= DAWN STREET KIT (craft ladder 2026-12-02 16:00 POLICEMAN 'bins on time') =================
// dawnStreet(t,{night,off,lorry,smoke}) row of terraced houses at sunrise (o.night = Monday 21:00 navy + stars + lit windows). Houses k = -3..7, centre DSX(k)=k*380+160, man's house k=1 (x 540).
// Each house: door at DSX-95 (y 1310), windows: upper (DSX-90,880) / (DSX+90,880), lower (DSX+95,1120); pavement y 1320..1470, bin spot DSX+130,1450. Road below.
function DSX(k){return k*380+160}
function dawnStreet(t,o={}){const N=o.night,off=o.off||0;
 const g=X.createLinearGradient(0,-600,0,1250);if(N){g.addColorStop(0,'#0b1233');g.addColorStop(.7,'#1d2a5e');g.addColorStop(1,'#3a3f78')}else{g.addColorStop(0,'#4a4f9a');g.addColorStop(.45,'#c97a9a');g.addColorStop(.8,'#f6a77a');g.addColorStop(1,'#ffdca0')}
 X.fillStyle=g;X.fillRect(-3000,-3000,9000,4400);
 if(N){for(let k=0;k<70;k++){X.globalAlpha=.4+.5*Math.abs(Math.sin(t*1.3+k));circ(-600+rnd(k)*2400,-300+rnd(k+40)*1100,2+rnd(k+9)*3,'#fff',0)}X.globalAlpha=1;circ(1180,380,60,'#fff4d6',0);glow(1180,380,300,'255,240,200',.35)}
 else{glow(760+off*.1,980,900,'255,200,140',.55);circ(760+off*.1,1000-Math.min(80,t*6),110,'#fff1c4',0);for(let k=0;k<3;k++){const cx=((t*14+k*700)%2600)-700+off*.15;for(let j=0;j<4;j++)ell(cx+j*70,340+k*120+(j%2)*-20,80,34,'rgba(255,214,200,.75)',0)}}
 // far skyline (parallax): roofs, a church spire, a crane
 X.save();X.translate(off*.35,0);const fc=N?'#232c5c':'#a46a8a';for(let k=-6;k<16;k++){const fx=k*230,fh=120+((k*53)%5)*30;rr(fx,1100-fh,220,fh+100,0,fc,0);path(()=>{X.moveTo(fx-10,1100-fh);X.lineTo(fx+110,1100-fh-70);X.lineTo(fx+230,1100-fh);X.closePath()},fc,0)}
 path(()=>{X.moveTo(1240,1100);X.lineTo(1240,820);X.lineTo(1280,680);X.lineTo(1320,820);X.lineTo(1320,1100);X.closePath()},fc,0);X.restore();
 // terraced houses
 const BR=['#c9775a','#e0b48a','#b86a5a','#d9a07a','#a9765e','#e3c19a','#c28468'],DR=['#2f6b5a','#c0392b','#2d4a8a','#e2a33d','#6a3f8a','#2f6b5a','#c0392b'];
 for(let k=-3;k<=7;k++){const cx=DSX(k),i=((k%7)+7)%7,c=BR[i];
  rr(cx-190,700,380,620,0,c,7);for(let r=0;r<12;r++)for(let b=0;b<6;b++)if((r*7+b*3+k)%5==0)rr(cx-180+b*62+(r%2)*30,720+r*50,48,16,3,'rgba(0,0,0,.08)',0);
  path(()=>{X.moveTo(cx-205,712);X.lineTo(cx,600);X.lineTo(cx+205,712);X.closePath()},N?'#3a2a3a':'#6e3a32',7);rr(cx+90,560,46,100,4,c,6);rr(cx+84,550,58,18,4,'#5a3a30',5);
  if(o.smoke!==0){for(let p=0;p<4;p++){const q=((t*.5+p*.25+k*.13)%1);X.globalAlpha=(1-q)*.45;circ(cx+113+Math.sin(q*6+k)*20,540-q*220,22+q*30,N?'#8a90b8':'#fff2ea',0)}X.globalAlpha=1}
  const lit=N?((k*5)%3!=0):0,wc=lit?'#ffd27a':(N?'#2a3570':'#bfe0f2');
  [[-90,880],[90,880],[95,1120]].forEach(([dx,wy],wi)=>{rr(cx+dx-62,wy-70,124,140,6,'#f4ede2',6);rr(cx+dx-52,wy-60,104,120,3,wc,0);if(!lit){X.globalAlpha=.35;path(()=>{X.moveTo(cx+dx-52,wy-60);X.lineTo(cx+dx-10,wy-60);X.lineTo(cx+dx-52,wy-10);X.closePath()},'#fff',0);X.globalAlpha=1}line([[cx+dx,wy-60],[cx+dx,wy+60]],5,'#f4ede2');rr(cx+dx-70,wy+66,140,14,4,'#e8dccb',4);
   if(lit)glow(cx+dx,wy,120,'255,200,110',.25)});
  rr(cx-150,1060,110,250,6,DR[i],7);circ(cx-60,1190,7,'#f2c94c',3);rr(cx-130,1080,70,60,4,'rgba(255,255,255,.25)',0);txt(String(10+k*2),cx-95,1050,30,'#fff',0,'900 ');
  rr(cx-190,1300,380,24,0,'#8a7d70',5);for(let h=0;h<5;h++)circ(cx+10+h*36,1290-((h*17)%3)*6,26,N?'#1f4a3a':'#3f8a4a',5)}
 // pavement, kerb, road
 X.fillStyle=N?'#7a7f96':'#cfc6bb';X.fillRect(-3000,1320,9000,150);X.fillStyle=N?'#8a8fa6':'#ddd5ca';for(let k=-30;k<60;k++)X.fillRect(k*190,1320,6,150);
 X.fillStyle='#9a948c';X.fillRect(-3000,1466,9000,16);X.fillStyle=N?'#2a2d3a':'#4f525a';X.fillRect(-3000,1482,9000,700);X.fillStyle='#f2f2f2';for(let k=-30;k<60;k++)X.fillRect(k*280,1760,150,16);
 // lamp posts (still on at dawn)
 for(let k=-2;k<9;k++){const lx=k*760-20;line([[lx,1470],[lx,920]],12,'#2f3440');path(()=>{X.moveTo(lx,930);X.quadraticCurveTo(lx+20,880,lx+70,890)},null,10,'#2f3440');ell(lx+70,900,34,14,'#2f3440',4);glow(lx+70,910,N?260:160,'255,210,120',N?.55:.3);if(N){X.globalAlpha=.12;path(()=>{X.moveTo(lx+50,910);X.lineTo(lx-80,1480);X.lineTo(lx+220,1480);X.lineTo(lx+90,910);X.closePath()},'#ffd27a',0);X.globalAlpha=1}}
 if(!N){for(let b=0;b<2;b++){const bx=((t*120+b*500)%1800)-300;bird(bx,520+b*60+Math.sin(t*3+b)*14,.45,t+b)}}}
// peekWin(x,y,s,{t,skin,hair:'curl'|'bun'|'bald'|'cap',hairc,peek:0..1,phone:0..1,accept:0..1,lit,curt}) neighbour peeking between curtains (draw over a dawnStreet window centre)
function peekWin(x,y,s,o={}){const t=o.t||0,pk=C(o.peek==null?1:o.peek);X.save();X.translate(x,y);X.scale(s,s);
 X.save();X.beginPath();X.rect(-52,-60,104,120);X.clip();X.fillStyle=o.lit?'#ffcf7a':'#3a3550';X.fillRect(-52,-60,104,120);
 const fx=lerp(0,8,pk),fy=lerp(90,4,pk),sk=o.skin||'#f2c49c';rr(fx-40,fy+28,80,70,20,o.shirt||'#8a6bb8',0);ell(fx,fy,34,36,sk,4);
 if(o.hair=='bun'){circ(fx,fy-40,16,o.hairc||'#9a9a9a',3);path(()=>{X.ellipse(fx,fy,35,37,0,Math.PI*1.05,Math.PI*1.95)},o.hairc||'#9a9a9a',3)}else if(o.hair=='bald'){circ(fx-32,fy-4,9,o.hairc||'#ddd',2);circ(fx+32,fy-4,9,o.hairc||'#ddd',2)}else if(o.hair=='cap'){path(()=>{X.ellipse(fx,fy-8,36,30,0,Math.PI,0)},o.hairc||'#c0392b',3);rr(fx-6,fy-14,46,8,3,o.hairc||'#c0392b',2)}else{for(let k=0;k<6;k++)circ(fx-26+k*10,fy-32+Math.sin(k)*3,11,o.hairc||'#3a2a1a',0)}
 if(o.curlers){for(let k=0;k<3;k++)rr(fx-24+k*18,fy-46,14,20,5,'#ff9fc4',3)}
 circ(fx-12,fy-4,8,'#fff',3);circ(fx+12,fy-4,8,'#fff',3);circ(fx-11+Math.sin(t*2)*2,fy-3,3.5,'#111',0);circ(fx+13+Math.sin(t*2)*2,fy-3,3.5,'#111',0);ell(fx,fy+18,6,o.phone?6:4,'#6b1d1d',0);
 if(o.phone){const pp=C(o.phone);X.save();X.translate(fx+30,lerp(fy+80,fy+10,pp));X.rotate(-.2);rr(-11,-20,22,40,5,'#1b1b1f',3);rr(-8,-16,16,30,3,'#7ad0ff',0);X.restore();if(pp>.5){X.globalAlpha=.6;for(let r=0;r<2;r++){X.beginPath();X.arc(fx+30,fy,24+r*14+(t*30)%14,-.6,.6);X.strokeStyle='#fff';X.lineWidth=3;X.stroke()}X.globalAlpha=1}}
 X.restore();
 const cu=o.curt||'#c0563f',op=lerp(.15,.75,pk)*52;X.save();X.beginPath();X.rect(-52,-60,104,120);X.clip();
 [-1,1].forEach(d=>{path(()=>{X.moveTo(d*52,-60);X.lineTo(d*(52-op)+Math.sin(t*3+d)*3,-60);X.quadraticCurveTo(d*(52-op*.8),0,d*(52-op)+Math.sin(t*2)*2,60);X.lineTo(d*52,60);X.closePath()},cu,3);for(let f=1;f<3;f++)line([[d*(52-op*f/3),-60],[d*(52-op*f/3),60]],2,'rgba(0,0,0,.2)')});X.restore();
 if(o.accept){const ap=C(o.accept);X.save();X.translate(0,-120);X.scale(eo(ap),eo(ap));rr(-104,-34,208,60,30,'#1aa34a',5);txt('✓ Accepted',0,8,30,'#fff',0,'800 ');X.restore()}
 X.restore()}
// binBags(x,y,s,{t,n,flies}) towering pile of black rubbish bags (y = ground)
function binBags(x,y,s,o={}){const t=o.t||0,n=o.n||9;X.save();X.translate(x,y);X.scale(s,s);
 for(let k=0;k<n;k++){const row=Math.floor(Math.sqrt(k*2)),bx=-150+((k*97)%300)+row*8,by=-50-row*80-((k*31)%30),r=58+((k*13)%22);ell(bx,by,r*1.15,r,['#2b2b30','#3a3a42','#232328'][k%3],6);path(()=>{X.moveTo(bx-12,by-r+4);X.lineTo(bx,by-r-26);X.lineTo(bx+12,by-r+4)},'#2b2b30',5);X.globalAlpha=.25;ell(bx-r*.35,by-r*.35,r*.3,r*.18,'#fff',0,-.5);X.globalAlpha=1}
 rr(40,-150,70,50,6,'#f2c94c',4);X.save();X.translate(-90,-120);X.rotate(.5);rr(-12,-40,24,80,8,'#e94b3c',4);X.restore();
 if(o.flies!==0){for(let k=0;k<6;k++){const a=t*7+k*1.3;circ(Math.cos(a)*(120+k*12),-260-k*28+Math.sin(a*1.4)*40,5,'#111',0);X.globalAlpha=.5;ell(Math.cos(a)*(120+k*12)+5,-266-k*28+Math.sin(a*1.4)*40,7,3,'#cfe8ff',0);X.globalAlpha=1}}
 X.restore()}
// policeTape(x0,y0,x1,y1,t,{label}) sagging yellow POLICE LINE tape between two points
function policeTape(x0,y0,x1,y1,t,o={}){const n=14,L=Math.hypot(x1-x0,y1-y0);X.save();for(let i=0;i<n;i++){const a=i/n,b=(i+1)/n,sag=v=>Math.sin(v*Math.PI)*L*.06+Math.sin(t*3+v*6)*4;
  const ax=lerp(x0,x1,a),ay=lerp(y0,y1,a)+sag(a),bx=lerp(x0,x1,b),by=lerp(y0,y1,b)+sag(b);line([[ax,ay],[bx,by]],26,'#1a1a1a');line([[ax,ay],[bx,by]],20,'#ffd21f');
  if(i%3==1){X.save();X.translate((ax+bx)/2,(ay+by)/2);X.rotate(Math.atan2(by-ay,bx-ax));txt(o.label||'POLICE LINE',0,7,15,'#1a1a1a',0,'900 ');X.restore()}}X.restore()}
// fpBrush(x,y,s,rot,t,dust) fingerprint brush with a dust puff (dust 0..1)
function fpBrush(x,y,s,rot,t,dust=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);rr(-8,0,16,110,6,'#6a4422',4);path(()=>{X.moveTo(-10,0);X.quadraticCurveTo(-40,-50,-26,-90);X.quadraticCurveTo(0,-110,26,-90);X.quadraticCurveTo(40,-50,10,0);X.closePath()},'#2b2b30',4);X.restore();
 if(dust>0){for(let k=0;k<9;k++){const a=k*.7+t,r=dust*(40+k*9);X.globalAlpha=(1-dust)*.7;circ(x+Math.cos(a)*r,y-60+Math.sin(a)*r*.7,10+k*2,'#e8e4dc',0)}X.globalAlpha=1}}
// banana(x,y,s,rot) floppy banana peel (evidence)
function banana(x,y,s,rot=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);[-1,0,1].forEach(d=>{path(()=>{X.moveTo(0,0);X.quadraticCurveTo(d*50,30,d*70+6,90);X.quadraticCurveTo(d*40,40,d*8,4);X.closePath()},'#f2d34c',5)});
 path(()=>{X.moveTo(-18,0);X.quadraticCurveTo(0,-70,18,0);X.closePath()},'#f7e07a',5);rr(-6,-82,12,18,4,'#6a5a2a',3);for(let k=0;k<4;k++)circ(-30+k*20,50+(k%2)*14,3,'#7a5a20',0);X.restore()}
// medal(x,y,s,{t,txt}) ribbon medal (pin it on a chest: x,y = ribbon top)
function medal(x,y,s,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);X.rotate(Math.sin(t*3)*.08);path(()=>{X.moveTo(-26,0);X.lineTo(26,0);X.lineTo(12,70);X.lineTo(-12,70);X.closePath()},'#2d4a8a',4);line([[0,0],[0,70]],10,'#e94b3c');
 glow(0,110,90,'255,220,90',.5);circ(0,110,46,'#f2c94c',6);circ(0,110,32,null,4,'#c9962a');txt(o.txt||'★',0,124,36,'#c9962a',0,'900 ');X.globalAlpha=.6;ell(-14,94,10,6,'#fff',0,-.5);X.globalAlpha=1;X.restore()}
// copWash(t,a) red/blue police light wash over the whole frame (screen space)
function copWash(t,a=.18){const b=Math.floor(t*8)%2;X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='screen';const g=X.createRadialGradient(b?250:830,600,50,b?250:830,600,1100);g.addColorStop(0,b?`rgba(255,60,60,${a})`:`rgba(60,110,255,${a})`);g.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=g;X.fillRect(0,0,1080,1920);X.restore()}
// ===== 2026-12-04 16:00 POLICEMAN 'cold case' kit (Gary toon): noir cold-case room, evidence board + red string, ladder, garage, case file, sepia flashback =====
// coldRoom(t,{lamp,blinds}) dark teal precinct room at night: rainy window with venetian blinds + amber light stripes on the wall, cork evidence board (call evidenceBoard on top), COLD CASES box stack, fan shadow. Floor y>=1300.
function coldRoom(t,o={}){const g=X.createLinearGradient(0,200,0,1300);g.addColorStop(0,'#16323a');g.addColorStop(1,'#24494f');X.fillStyle=g;X.fillRect(-2000,-2000,5000,3300);
 X.fillStyle='#2b1d16';X.fillRect(-2000,1300,5000,2000);for(let i=-10;i<20;i++){line([[i*130,1300],[i*130-260,1900]],4,'rgba(0,0,0,.35)')}
 X.fillStyle='#1d3a40';X.fillRect(-2000,1250,5000,50);
 // window + rain + blinds (left)
 rr(60,470,300,520,10,'#0b1a2e',8);for(let k=0;k<26;k++){const rx=70+((k*53+t*40)%280),ry=480+((k*97+t*900)%500);line([[rx,ry],[rx-6,ry+34]],3,'rgba(160,200,255,.45)')}
 circ(250,560,34,'#f2f0d8',0);X.globalAlpha=.25;circ(250,560,70,'#f2f0d8',0);X.globalAlpha=1;
 for(let k=0;k<13;k++)rr(66,480+k*39,288,14,4,'#8a8f84',2);line([[210,470],[210,990]],4,'#555');
 // light stripes through the blinds onto the wall (amber, slanted)
 X.save();X.globalCompositeOperation='screen';for(let k=0;k<9;k++){X.globalAlpha=.10+.03*Math.sin(t*2+k);path(()=>{const y0=430+k*58;X.moveTo(360,y0);X.lineTo(1300,y0+260);X.lineTo(1300,y0+290);X.lineTo(360,y0+22);X.closePath()},'#ffb85a',0)}X.restore();
 // box stack (right)
 for(let k=0;k<3;k++){rr(850+(k%2)*20,1290-(k+1)*110,200,104,6,'#b08a5a',6);rr(900+(k%2)*20,1290-(k+1)*110+34,100,34,4,'#efe2c4',3);txt('COLD CASES',950+(k%2)*20,1290-(k+1)*110+58,18,'#5a3a1a',0)}
 // ceiling fan shadow sweeping
 X.save();X.globalAlpha=.10;X.translate(560,300);X.rotate(t*1.4);for(let k=0;k<4;k++){X.rotate(Math.PI/2);ell(150,0,150,26,'#000',0)}X.restore();
 if(o.lamp!==0){ // hanging lamp cone
  line([[600,-200],[600,330]],5,'#111');path(()=>{X.moveTo(555,330);X.lineTo(645,330);X.lineTo(675,390);X.lineTo(525,390);X.closePath()},'#2d5a3a',6);
  X.save();X.globalCompositeOperation='screen';X.globalAlpha=.16;path(()=>{X.moveTo(530,390);X.lineTo(670,390);X.lineTo(980,1300);X.lineTo(220,1300);X.closePath()},'#ffe2a0',0);X.restore()}}
// ladder sketch in a box (for polaroids)
function miniLadder(x,y,s,col='#7d8a96'){X.save();X.translate(x,y);X.scale(s,s);line([[-22,40],[-12,-40]],6,col);line([[22,40],[12,-40]],6,col);for(let k=0;k<4;k++){const yy=30-k*22;line([[-20+k*2.5,yy],[20-k*2.5,yy]],5,col)}X.restore()}
// polaroid(x,y,s,rot,draw,cap)
function polaroid(x,y,s,rot,draw,cap){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);rr(-60,-70,120,140,4,'#f7f4ea',4);rr(-50,-60,100,96,2,'#cfd8dc',2);X.save();X.beginPath();X.rect(-50,-60,100,96);X.clip();draw&&draw();X.restore();if(cap)txt(cap,0,56,17,'#333',0,'700 ');circ(0,-62,8,'#d33',3);X.restore()}
// evidence board: pins 0..N appear with p, red strings drawn with str 0..1, out=1 shows the empty last link
const EVP=[[-200,-130,'2014','lad'],[0,-150,'MISSING','big'],[205,-120,'MRS KOS','lady'],[-215,90,'"TOMORROW"','txt'],[-10,110,'GARAGE?','gar'],[200,95,'2019','spool']];
function evidenceBoard(x,y,s,o={}){const n=o.n==null?6:o.n,str=o.str==null?1:o.str;X.save();X.translate(x,y);X.scale(s,s);
 rr(-330,-260,660,500,10,'#6b4426',10);rr(-310,-240,620,460,6,'#c08d5a',3);for(let k=0;k<40;k++){circ(-300+(k*137)%600,-230+(k*71)%440,3,'rgba(90,50,20,.35)',0)}
 txt('CASE #2014: THE LADDER',0,-205,30,'#fff',6);
 const pts=EVP.slice(0,n);
 // strings
 const links=[[0,1],[1,2],[1,4],[3,4],[4,5],[0,3],[2,5]];let L=links.length*str;
 links.forEach(([a,b],i)=>{if(a>=n||b>=n)return;const k=C(L-i);if(k<=0)return;const A=EVP[a],B=EVP[b];line([[A[0],A[1]-62],[lerp(A[0],B[0],k),lerp(A[1]-62,B[1]-62,k)]],4,'#d42a2a')});
 pts.forEach((q,i)=>{const pp=o.pin?C((o.pin-i*.18)/.2):1;if(pp<=0)return;X.save();X.translate(q[0],q[1]);X.scale(lerp(1.6,1,eo(pp)),lerp(1.6,1,eo(pp)));
  polaroid(0,0,q[3]=='big'?1.35:1,(i%2?.08:-.07),()=>{if(q[3]=='lad'||q[3]=='big')miniLadder(0,-10,q[3]=='big'?1.0:.8);
   else if(q[3]=='lady'){circ(0,-14,26,'#f2c49c',3);circ(0,-44,18,'#d9d9d9',3);rr(-30,14,60,30,10,'#c96aa0',3)}
   else if(q[3]=='txt'){txt('BACK',0,-26,22,'#c0392b',0);txt('TMRW!',0,6,22,'#c0392b',0)}
   else if(q[3]=='gar'){rr(-36,-30,72,60,4,'#9aa5ad',3);for(let k=0;k<4;k++)line([[-34,-20+k*14],[34,-20+k*14]],3,'#6e7880')}
   else if(q[3]=='spool'){circ(0,-12,26,'#a7774a',3);circ(0,-12,9,'#5a3a1a',0);txt('0 m',0,26,18,'#c0392b',0)}},q[2]);X.restore()});
 if(o.big){X.globalAlpha=C(o.big);txt('MISSING SINCE 2014',0,215,30,'#ffe14d',8);X.globalAlpha=1}
 X.restore()}
// ladderT(x,y,s,{rot,col,tag}) aluminium step ladder, y = feet, 560 units tall; tag = 'PROPERTY OF MRS KOS' sticker
function ladderT(x,y,s,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);const c=o.col||'#b9c4cc';
 line([[-80,0],[-40,-560]],22,O);line([[80,0],[40,-560]],22,O);line([[-80,0],[-40,-560]],12,c);line([[80,0],[40,-560]],12,c);
 for(let k=1;k<7;k++){const yy=-k*80,w=80-k*80*40/560;line([[-w,yy],[w,yy]],18,O);line([[-w,yy],[w,yy]],9,c)}
 rr(-58,-596,116,40,8,'#8e9aa3',6);if(o.tag){rr(-70,-250,140,46,6,'#ffe14d',4);txt('MRS KOS',0,-219,22,'#222',0)}X.restore()}
// garage(t,{day}) single garage seen from inside: breeze-block walls, pegboard tools (drill), shelves of paint tins, bike on the wall, open door with sunny street + passing car
function garage(t,o={}){X.fillStyle='#8d949a';X.fillRect(-2000,-2000,5000,3500);for(let r=0;r<26;r++)for(let c=-6;c<14;c++){X.strokeStyle='rgba(0,0,0,.18)';X.lineWidth=3;X.strokeRect(c*120+(r%2)*60,r*60-100,120,60)}
 X.fillStyle='#5f666b';X.fillRect(-2000,1460,5000,800);ell(560,1700,420,80,'rgba(60,40,20,.25)',0);
 // open door (back wall) with sunny street
 rr(330,560,460,620,6,'#3b3f44',10);X.save();X.beginPath();X.rect(340,570,440,600);X.clip();const g=X.createLinearGradient(0,570,0,1170);g.addColorStop(0,'#8fd3ff');g.addColorStop(1,'#d9f2ff');X.fillStyle=g;X.fillRect(340,570,440,600);
  rr(300,820,250,260,6,'#e9a07a',5);rr(580,860,260,220,6,'#f2d27a',5);for(const hx of [360,460,630,730])rr(hx,890,50,60,4,'#9fd6f2',3);path(()=>{X.moveTo(280,830);X.lineTo(425,720);X.lineTo(570,830);X.closePath()},'#b5533c',5);
  X.fillStyle='#7a7f86';X.fillRect(340,1080,440,90);X.fillStyle='#88c46a';X.fillRect(340,1060,440,22);
  const cx=((t*260)%900)-150+340;rr(cx,1095,150,50,14,'#d9534f',4);circ(cx+30,1148,16,'#222',3);circ(cx+120,1148,16,'#222',3);X.restore();
 line([[330,580],[790,580]],16,'#cfd3d6');for(let k=0;k<3;k++)line([[340,600+k*14],[780,600+k*14]],4,'#aab0b5');
 // light from the door onto the floor
 X.save();X.globalCompositeOperation='screen';X.globalAlpha=.18;path(()=>{X.moveTo(340,1170);X.lineTo(780,1170);X.lineTo(1000,1900);X.lineTo(120,1900);X.closePath()},'#fff3c4',0);X.restore();
 // pegboard + tools (left)
 rr(-40,600,330,380,6,'#c9a06a',6);for(let r=0;r<9;r++)for(let c=0;c<8;c++)circ(-10+c*40,630+r*40,3,'#8a6a40',0);
 drill(60,760,.5,{});line([[180,660],[180,820]],8,'#555');rr(165,820,30,40,4,'#c0392b',3);line([[240,670],[230,860]],10,'#777');ell(232,672,24,12,'#999',4);
 // shelves of paint tins (right)
 for(let k=0;k<3;k++){rr(830,700+k*190,260,16,4,'#7a5a3a',4);for(let j=0;j<3;j++){const cc=['#e2574c','#4aa3e0','#f2c94c','#6abf69','#b07ad8'][(k+j)%5];rr(845+j*80,700+k*190-90,64,88,8,cc,5);rr(845+j*80,700+k*190-90,64,18,6,'#ccc',4)}}
 // bike on the wall
 X.save();X.translate(560,420);circ(-90,0,56,null,8);circ(90,0,56,null,8);line([[-90,0],[-20,-60],[60,-60],[90,0]],8,'#2f7d4f');line([[-20,-60],[10,0],[-90,0]],8,'#2f7d4f');X.restore();
 // bare bulb socket (ceiling)
 line([[560,-300],[560,300]],5,'#222')}
// caseFile(x,y,s,{open,title,lines:[...],photo:fn,stamp}) manila folder, opens with open 0..1
function caseFile(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);const op=o.open||0;
 rr(-230,-160,460,320,10,'#d8b26a',8);rr(-230,-190,150,40,8,'#d8b26a',8);
 X.save();X.transform(1,0,0,lerp(1,-.06,op),0,0);rr(-230,-160,460,320,10,'#e7c47c',8);txt(o.title||'COLD CASE',0,-90,30,'#5a3a1a',0);X.restore();
 if(op>.5){X.globalAlpha=C((op-.5)/.3);rr(-210,-150,420,300,6,'#fbf8ef',4);(o.lines||[]).forEach((l,i)=>txt(l,75,-90+i*58,i==0?30:26,i==0?'#c0392b':'#222',0,'800 '));o.photo&&polaroid(-150,-10,1.1,-.08,o.photo);X.globalAlpha=1}
 if(o.stamp){X.save();X.rotate(-.2);X.globalAlpha=C(o.stamp);rr(-200,-50,400,100,10,null,10,'#c0392b');X.strokeStyle='#c0392b';txt('CASE CLOSED',0,22,56,'#c0392b',0);X.restore()}
 X.restore()}
// lunchbox(x,y,s) pink plastic tub with a lid
function lunchbox(x,y,s){X.save();X.translate(x,y);X.scale(s,s);rr(-46,-20,92,46,10,'#ff9ccf',4);rr(-50,-32,100,18,8,'#e24f9a',4);txt('MUM',0,16,18,'#8a1f55',0);X.restore()}
// sepia(a) flashback grade + vignette + film flicker (screen space)
function sepia(t,a=1){X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='color';X.globalAlpha=.85*a;X.fillStyle='#a8834f';X.fillRect(0,0,1080,1920);
 X.globalCompositeOperation='multiply';X.globalAlpha=.25*a;X.fillStyle='#e8c89a';X.fillRect(0,0,1080,1920);X.globalCompositeOperation='source-over';
 const v=X.createRadialGradient(540,960,500,540,960,1150);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,`rgba(40,25,10,${.6*a})`);X.globalAlpha=1;X.fillStyle=v;X.fillRect(0,0,1080,1920);
 X.globalAlpha=.25*a;for(let k=0;k<3;k++){const lx=(Math.sin(t*7+k*3)*.5+.5)*1080;X.fillStyle='#fff';X.fillRect(lx,0,2,1920)}X.restore()}
// rookie: young officer with notepad (reusable cast)
const ROOK={hair:'buzz',hairc:'#3a2516',skin:'#c68a5e',hand:'#c68a5e',shirt:'#3c5a9a',pants:'#22304f',badge:1,hat:'cop'};

// ===== 2026-12-06 16:00 POLICEMAN 'presents on Dec 6' kit (Gary toon): festive living room, gift boxes + wrapped mountain, petrol-station night kiosk, tyre gauge, shopping bags; toon o.beard (+beardc), o.hat:'santa' =====
// giftBox(x,y,s,{w,h,col,rib,rot,bow,open}) wrapped present standing on y (bottom centre). open 0..1 lifts the lid.
function giftBox(x,y,s,o={}){const w=o.w||120,h=o.h||100,c=o.col||'#d63c3c',rb=o.rib||'#ffd23f';X.save();X.translate(x,y);X.scale(s,s);if(o.rot)X.rotate(o.rot);
 X.globalAlpha=.22;ell(0,4,w*.62,12,'#000',0);X.globalAlpha=1;rr(-w/2,-h,w,h,8,c,6);X.globalAlpha=.18;rr(-w/2,-h,w*.32,h,8,'#fff',0);X.globalAlpha=1;
 for(let k=0;k<4;k++){X.globalAlpha=.25;circ(-w/2+18+k*(w-36)/3,-h*.55+(k%2)*22,7,'#fff',0)}X.globalAlpha=1;
 rr(-11,-h,22,h,3,rb,4);const lid=C(o.open||0)*60;X.save();X.translate(0,-h-lid);X.rotate(C(o.open||0)*-.4);rr(-w/2-8,-26,w+16,30,8,c,6);rr(-11,-26,22,30,3,rb,4);
 if(o.bow!==0){ell(-26,-34,26,16,rb,6);ell(26,-34,26,16,rb,6);circ(0,-32,11,rb,6)}X.restore();X.restore()}
// giftPile(x,y,s,{t,n,drop,tags}) a towering mountain of wrapped presents (bottom centre at y). n = how many (max 16); drop 0..1 = boxes fall in one by one.
const GP=[[-230,0,170,130,'#d63c3c','#ffd23f'],[-40,0,190,150,'#2f8f5a','#fff'],[170,0,160,120,'#3c6fd6','#ffd23f'],[300,0,120,100,'#f2a03d','#d63c3c'],[-330,0,110,90,'#8a5ac9','#fff'],
 [-150,-135,150,120,'#f4f4f4','#d63c3c'],[50,-155,170,130,'#d63c3c','#2f8f5a'],[220,-125,120,110,'#2f8f5a','#ffd23f'],[-280,-95,100,80,'#ffd23f','#d63c3c'],
 [-60,-290,140,110,'#3c6fd6','#fff'],[110,-290,120,100,'#f2a03d','#3c6fd6'],[-200,-260,110,90,'#2f8f5a','#d63c3c'],[30,-405,120,100,'#d63c3c','#fff'],[-110,-405,100,80,'#ffd23f','#2f8f5a'],[-30,-510,90,80,'#8a5ac9','#ffd23f'],[-40,-595,60,55,'#d63c3c','#ffd23f']];
function giftPile(x,y,s,o={}){const n=Math.min(16,o.n==null?16:o.n),t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);
 for(let i=0;i<n;i++){const g=GP[i];const drop=o.drop!=null?C(o.drop*16-i):1;if(drop<=0)continue;const yy=g[1]-(1-eo(drop))*500;giftBox(g[0],yy,1,{w:g[2],h:g[3],col:g[4],rib:g[5],rot:Math.sin(i*1.7)*.03})}
 if(o.tags){[[-230,-60],[170,-50],[50,-215]].forEach(([tx,ty],k)=>{X.save();X.translate(tx+40,ty);X.rotate(.3+Math.sin(t*2+k)*.1);rr(-30,-16,60,32,6,'#fff8e1',4);txt(['HER','MUM','KIDS'][k],0,8,18,'#333',0);X.restore()})}
 X.restore()}
// xmasTree(x,y,s,{t,lights}) toon Christmas tree with blinking bulbs + star (pot bottom at y).
function xmasTree(x,y,s,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);rr(-70,-90,140,90,14,'#b5523b',6);rr(-22,-150,44,70,6,'#6b4423',5);
 [[-260,-140,-420],[-210,-400,-640],[-150,-610,-830]].forEach(([w,y0,y1])=>{path(()=>{X.moveTo(w,y0);X.quadraticCurveTo(0,y0+40,-w,y0);X.lineTo(0,y1);X.closePath()},'#2f7d4f',7);X.globalAlpha=.18;path(()=>{X.moveTo(-w,y0);X.lineTo(0,y1);X.lineTo(0,y0+20);X.closePath()},'#000',0);X.globalAlpha=1});
 X.save();X.beginPath();X.moveTo(0,-830);X.lineTo(270,-140);X.lineTo(-270,-140);X.closePath();X.clip();for(let k=0;k<4;k++){const yy=-250-k*150;X.lineWidth=6;X.strokeStyle='#e9c46a';X.beginPath();X.moveTo(-280,yy+40);X.quadraticCurveTo(0,yy+110,280,yy-10);X.stroke()}X.restore();
 const B=[['#d63c3c',-160,-200],['#ffd23f',80,-230],['#3c6fd6',-40,-330],['#d63c3c',130,-420],['#f2a03d',-120,-470],['#ffd23f',40,-560],['#3c6fd6',-60,-660],['#d63c3c',90,-260],['#f4f4f4',-200,-170],['#ffd23f',170,-180]];
 B.forEach(([c,bx,by])=>{circ(bx,by,20,c,5);X.globalAlpha=.5;circ(bx-6,by-6,6,'#fff',0);X.globalAlpha=1});
 if(o.lights!==0)for(let k=0;k<22;k++){const bx=Math.sin(k*2.3)*(40+k*7),by=-190-(k*29)%600;const on=Math.sin(t*4+k*1.9)>0,cc=['#ff5a5a','#7dff8a','#ffe14d','#7cc8ff'][k%4];circ(bx,by,8,on?cc:'#555',0);if(on){X.globalAlpha=.35;circ(bx,by,20,cc,0);X.globalAlpha=1}}
 X.save();X.translate(0,-850);X.rotate(Math.sin(t*2)*.08);path(()=>{for(let i=0;i<10;i++){const a=i*Math.PI/5-Math.PI/2,r=i%2?22:52;X[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}X.closePath()},'#ffd23f',6);X.restore();glow(0,-850,120,'255,220,90',.35);X.restore()}
// xmasRoom(t,{night,cal}) festive living room: red wallpaper stripes, snowy window (falling snow, street), fireplace with flickering fire + 3 swinging stockings,
// garland with blinking bulbs, wall calendar (cal = day number or null), framed photo, rug. Floor y>=1300. Draw tree/pile/people on top.
function xmasRoom(t,o={}){const N=o.night;X.fillStyle=N?'#5a2a2e':'#b8473f';X.fillRect(-2000,-2000,5000,3300);for(let i=-20;i<30;i++){X.fillStyle=N?'#4c2327':'#a63d36';X.fillRect(i*90,-2000,40,3300)}
 X.fillStyle=N?'#3a2a22':'#7a5034';X.fillRect(-2000,1290,5000,40);const fg=X.createLinearGradient(0,1300,0,2000);fg.addColorStop(0,N?'#4a3326':'#a8754a');fg.addColorStop(1,N?'#2a1c14':'#6e4a2c');X.fillStyle=fg;X.fillRect(-2000,1300,5000,800);
 for(let i=-10;i<20;i++){X.globalAlpha=.12;line([[i*160,1330],[i*160-300,2000]],4,'#000')}X.globalAlpha=1;
 rr(80,420,360,460,12,'#f4ead8',10);X.save();X.beginPath();X.rect(100,440,320,420);X.clip();const sg=X.createLinearGradient(0,440,0,860);sg.addColorStop(0,N?'#1b2550':'#9fc6e8');sg.addColorStop(1,N?'#3a4a80':'#e6f2fb');X.fillStyle=sg;X.fillRect(100,440,320,420);
 for(let k=0;k<4;k++){rr(110+k*85,690-k%2*40,70,180,4,N?'#2a2f55':'#d9c3a8',3);rr(125+k*85,720-k%2*40,22,26,3,N?'#ffd98a':'#fff',0)}rr(100,800,320,60,0,'#fff',0);
 for(let k=0;k<26;k++){const sx=100+((rnd(k)*320+t*20*(rnd(k+3)-.5))%320+320)%320,sy=440+((rnd(k+9)*420+t*(60+rnd(k+5)*50))%420);circ(sx,sy,3+rnd(k+2)*3,'#fff',0)}X.restore();
 line([[260,440],[260,860]],10,'#f4ead8');line([[100,650],[420,650]],10,'#f4ead8');rr(70,860,380,30,6,'#e8dcc4',6);
 if(o.cal!=null){rr(520,470,170,200,8,'#fff',6);rr(520,470,170,56,8,'#c0392b',6);txt('DEC',605,510,30,'#fff',0);txt(String(o.cal),605,630,90,'#151515',0)}
 rr(760,520,150,120,6,'#c9a36a',7);rr(774,534,122,92,4,'#9fd0e8',0);circ(810,590,18,'#f2c49c',0);circ(860,590,18,'#8a5a3c',0);
 rr(560,1000,420,300,6,'#e8dcc8',8);rr(540,980,460,40,6,'#cbbca4',7);rr(650,1090,240,210,10,'#2a1a14',6);
 for(let k=0;k<5;k++){const fl=Math.sin(t*12+k*2)*16;path(()=>{X.moveTo(680+k*40,1290);X.quadraticCurveTo(690+k*40,1200+fl,705+k*40,1170-fl*.6);X.quadraticCurveTo(720+k*40,1220,730+k*40,1290);X.closePath()},['#ff7a2a','#ffb02e','#ffd23f'][k%3],0)}
 glow(770,1220,220,'255,170,80',.35);[[620,'#d63c3c'],[770,'#2f8f5a'],[920,'#f4f4f4']].forEach(([sx,c],k)=>{X.save();X.translate(sx,1015);X.rotate(Math.sin(t*1.5+k)*.05);path(()=>{X.moveTo(-26,0);X.lineTo(26,0);X.lineTo(26,90);X.quadraticCurveTo(26,120,56,120);X.lineTo(56,150);X.lineTo(-10,150);X.quadraticCurveTo(-26,150,-26,120);X.closePath()},c,5);rr(-32,-6,64,26,8,'#fff',5);X.restore()});
 X.lineWidth=14;X.strokeStyle='#2f7d4f';X.beginPath();X.moveTo(-200,330);for(let i=1;i<=14;i++)X.quadraticCurveTo(-200+i*120-60,400,-200+i*120,330);X.stroke();
 for(let i=0;i<28;i++){const bx=-170+i*60,by=355+Math.abs(Math.sin(i*1.57))*18;const on=Math.sin(t*3+i)>0;circ(bx,by,9,on?['#ff5a5a','#ffe14d','#7cc8ff','#7dff8a'][i%4]:'#777',0)}
 X.globalAlpha=.9;ell(560,1600,520,120,N?'#2f4f3a':'#3f7a55',0);ell(560,1600,440,90,N?'#3d5f47':'#54946a',0);X.globalAlpha=1;
 if(N){X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='multiply';X.fillStyle='rgba(60,70,140,.35)';X.fillRect(0,0,1080,1920);X.restore()}}
// petrolNight(t) night petrol station: green 24/7 shop with glowing shelves, canopy with lights, two red pumps, snowy forecourt, falling snow. Ground y≈1450.
function petrolNight(t,o={}){const g=X.createLinearGradient(0,-400,0,1400);g.addColorStop(0,'#070b22');g.addColorStop(1,'#1b2450');X.fillStyle=g;X.fillRect(-2000,-2000,5000,3500);
 for(let k=0;k<40;k++){X.globalAlpha=.3+.5*Math.abs(Math.sin(t+k));circ(-400+rnd(k)*1900,-200+rnd(k+4)*700,2+rnd(k+1)*2,'#fff',0)}X.globalAlpha=1;
 X.fillStyle='#e9eef7';X.fillRect(-2000,1440,5000,700);X.globalAlpha=.25;for(let k=0;k<12;k++)ell(-300+k*160,1520+(k%3)*60,90,14,'#9aa9c8',0);X.globalAlpha=1;
 rr(-150,820,1400,630,6,'#d9dde6',8);rr(-150,780,1400,70,6,'#2f8f5a',8);txt('24/7 SHOP',540,830,46,'#fff',0);
 X.save();rr(40,900,700,440,8,'#ffe9a8',7);X.beginPath();X.rect(40,900,700,440);X.clip();for(let r=0;r<3;r++){rr(60,1000+r*110,660,14,3,'#b08a5a',0);for(let k=0;k<14;k++)rr(70+k*46,955+r*110,32,45,4,['#d63c3c','#3c6fd6','#2f8f5a','#f2a03d','#8a5ac9'][(k+r)%5],0)}X.restore();glow(390,1120,500,'255,230,150',.35);
 rr(820,960,200,480,6,'#8fb4d8',7);line([[920,960],[920,1440]],6,'#5a6a80');
 rr(-300,560,1700,110,10,'#f4f4f4',8);rr(-300,650,1700,26,4,'#d63c3c',0);for(let k=0;k<6;k++){X.globalAlpha=.6;ell(-150+k*260,680,60,12,'#fffbe0',0)}X.globalAlpha=1;
 [60,1000].forEach(px=>rr(px-14,670,28,780,4,'#c8ccd6',5));
 [150,930].forEach(px=>{rr(px-60,1180,120,270,12,'#d63c3c',7);rr(px-44,1210,88,60,6,'#1b2a3a',0);rr(px-20,1300,40,60,6,'#f4f4f4',0)});
 for(let k=0;k<30;k++){const sx=-100+((rnd(k)*1300+t*15)%1300),sy=((rnd(k+7)*1500+t*(70+rnd(k+3)*40))%1500);circ(sx,sy,3+rnd(k+1)*3,'#fff',0)}}
// tyreGauge(x,y,s,rot,{wrapped}) pencil tyre-pressure gauge (the classic petrol-station gift); wrapped = strips of receipt round it.
function tyreGauge(x,y,s,rot=0,o={}){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);rr(-14,-110,28,200,10,'#c8ccd6',6);rr(-10,-150,20,50,6,'#f4f4f4',5);for(let k=0;k<5;k++)line([[-6,-140+k*9],[6,-140+k*9]],2,'#d63c3c');rr(-20,80,40,30,8,'#2a2a2a',5);
 if(o.wrapped){for(let k=0;k<4;k++){X.save();X.translate(0,-70+k*45);X.rotate(-.25);rr(-34,-14,68,26,3,'#fbfbf2',3);for(let j=0;j<3;j++)line([[-24,-6+j*6],[20,-6+j*6]],2,'#bbb');X.restore()}}X.restore()}
// shopBags(x,y,s,{t,n}) paper shopping bags (🎁) with wrapping-paper rolls sticking out; bottom at y. Swing with t.
function shopBags(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);X.rotate(Math.sin((o.t||0)*8)*.05);
 [[-60,'#c0392b'],[40,'#2f8f5a']].slice(0,o.n||2).forEach(([bx,c])=>{line([[bx-30,-150],[bx-20,-200],[bx+20,-200],[bx+30,-150]],6,'#5a3a22');rr(bx-55,-150,110,150,6,c,6);rr(bx-20,-100,40,34,4,'#ffd23f',0);rr(bx-4,-100,8,34,0,'#d63c3c',0)});
 X.save();X.rotate(-.3);rr(-20,-260,26,140,6,'#ffd23f',4);rr(10,-250,26,130,6,'#7cc8ff',4);X.restore();X.restore()}
// ===== IN-LAW KIT (2026-12-08 16:00 POLICEMAN 'He remembered his mother-in-law's birthday', Officer Gary toon) =====
// inlawPorch(t,{open,ring,frost,cops}) frosty MORNING cottage front: peach-blue dawn sky, low sun, distant roofs with chimney smoke, mint facade,
//   blue front door at x=600 (door() s .85, bottom y 1335, opening = hallway with stairs), holly wreath, brass bell (ring = sound rings), No 12, carriage lamp,
//   left window with net curtain + cat whose tail swings, window box, doorstep + WELCOME mat, milk bottles, frosted lawn + path, hedge, wobbling gnome, robin on the fence.
//   People: on the doorstep feet y≈1340 (s .72), on the path feet y 1500-1560. Best framing cam(560,1110,1.15-1.3).
function inlawPorch(t,o={}){const sg=X.createLinearGradient(0,-300,0,900);sg.addColorStop(0,'#9cc8ec');sg.addColorStop(.6,'#ffd9b8');sg.addColorStop(1,'#ffc29a');X.fillStyle=sg;X.fillRect(-2000,-2000,5000,3000);
 glow(-60,420,520,'255,214,150',.55);circ(-60,420,90,'#fff3c4',0);
 for(let k=0;k<4;k++){const cx=((k*420+t*14)%1900)-400,cy=120+k*70;X.globalAlpha=.8;ell(cx,cy,120,34,'#fff',0);ell(cx+70,cy-20,80,30,'#fff',0);X.globalAlpha=1}
 pblur(2,()=>{for(let k=0;k<9;k++){const bx=-300+k*200,bh=180+(k%3)*50;rr(bx,880-bh,170,bh+60,4,['#c9a7a0','#b9a3b8','#a9b6c6'][k%3],0);path(()=>{X.moveTo(bx-10,880-bh);X.lineTo(bx+85,820-bh);X.lineTo(bx+180,880-bh);X.closePath()},'#7d5e66',0);rr(bx+120,800-bh,22,60,2,'#7d5e66',0);
  for(let j=0;j<3;j++){const q=((t*.25+j/3+k*.17)%1);X.globalAlpha=.45*(1-q);circ(bx+131+Math.sin(q*6+k)*14,790-bh-q*160,16+q*30,'#f4f1ee',0)}X.globalAlpha=1}});
 // facade
 X.fillStyle='#bfe3d0';X.fillRect(-300,360,1700,980);for(let i=0;i<16;i++){X.globalAlpha=.08;line([[-300,400+i*60],[1400,400+i*60]],3,'#3a6a55')}X.globalAlpha=1;
 X.fillStyle='#8a4a3a';X.fillRect(-300,300,1700,70);for(let i=0;i<34;i++)rr(-300+i*52,330,48,40,6,'#a85a46',3);
 // left window + net curtain + cat
 rr(90,560,320,320,8,'#f4ead8',9);X.save();X.beginPath();X.rect(108,578,284,284);X.clip();X.fillStyle='#ffe6b0';X.fillRect(108,578,284,284);glow(250,700,200,'255,220,140',.5);
 circ(300,800,44,'#3a3a44',0);circ(300,735,32,'#3a3a44',0);path(()=>{X.moveTo(278,715);X.lineTo(284,690);X.lineTo(296,710);X.closePath()},'#3a3a44',0);path(()=>{X.moveTo(304,710);X.lineTo(316,690);X.lineTo(322,715);X.closePath()},'#3a3a44',0);
 circ(290,732,5,'#ffe14d',0);circ(312,732,5,'#ffe14d',0);const tw=Math.sin(t*2.2)*.6;line([[338,830],[370+Math.cos(tw)*30,800-Math.sin(tw)*40]],10,'#3a3a44');
 X.globalAlpha=.55;X.fillStyle='#fff';X.fillRect(108,578,284,150);for(let i=0;i<12;i++)circ(120+i*24,728,12,'#fff',0);X.globalAlpha=1;X.restore();
 line([[250,578],[250,862]],8,'#f4ead8');line([[108,720],[392,720]],8,'#f4ead8');
 rr(80,880,340,60,8,'#7a5034',6);for(let k=0;k<7;k++){circ(110+k*48,876,22,'#2f7d4f',4);circ(110+k*48,868,6,'#d63c3c',0)}
 // right window
 rr(860,600,240,280,8,'#f4ead8',9);rr(878,618,204,244,4,'#ffe6b0',0);line([[980,618],[980,862]],8,'#f4ead8');
 // door + frame + wreath
 const op=o.open||0;
 door(600,1335,.85,{open:op,col:'#3d6fb8',frame:'#f4ead8',inside:()=>{X.fillStyle='#f6d9a8';X.fillRect(-150,-560,300,560);for(let k=0;k<6;k++)rr(20+k*20,-90-k*70,140,20,3,'#a8754a',3);rr(-120,-470,90,110,6,'#c9a36a',5);rr(-110,-460,70,90,4,'#9fd0e8',0);X.fillStyle='#d9b07a';X.fillRect(-150,-60,300,60)}});
 if(op<.35){X.globalAlpha=1-op*2.8;X.save();X.translate(600,1335-.85*400);for(let k=0;k<16;k++){const a=k/16*Math.PI*2;circ(Math.cos(a)*48,Math.sin(a)*48,18,k%2?'#2f7d4f':'#3e9460',3)}for(let k=0;k<5;k++){const a=k/5*Math.PI*2+.3;circ(Math.cos(a)*48,Math.sin(a)*48,7,'#d63c3c',0)}path(()=>{X.moveTo(-20,40);X.lineTo(0,58);X.lineTo(20,40);X.lineTo(10,80);X.lineTo(0,62);X.lineTo(-10,80);X.closePath()},'#d63c3c',3);X.restore();X.globalAlpha=1}
 rr(560,790,80,44,8,'#d6b64a',4);txt('12',600,813,30,'#3a2a1a',0);
 // bell + lamp
 circ(800,1060,20,'#d6b64a',5);circ(800,1060,8,'#8a6a2a',0);if(o.ring){for(let k=0;k<3;k++){const q=(t*2+k/3)%1;X.globalAlpha=.7*(1-q);circ(800,1060,26+q*70,null,5,'#fff');X.globalAlpha=1}}
 line([[420,820],[420,900]],6,'#333');rr(395,900,50,70,8,'#333',4);rr(403,910,34,50,4,'#ffe9a0',0);glow(420,935,90,'255,220,140',.5);
 // step + mat + bottles
 rr(380,1330,440,40,6,'#d8d0c4',6);rr(470,1316,260,20,6,'#a8754a',4);txt('WELCOME',600,1326,16,'#f4ead8',0);
 [[760,'#fff'],[790,'#fff']].forEach(([bx])=>{rr(bx-14,1262,28,58,10,'#f8f8f8',5);rr(bx-10,1256,20,12,4,o.frost?'#c0d8ef':'#2a6ad6',3)});
 // lawn + path + hedge + gnome + fence robin
 const lg=X.createLinearGradient(0,1360,0,2000);lg.addColorStop(0,'#cfe6d6');lg.addColorStop(1,'#9cc4a8');X.fillStyle=lg;X.fillRect(-2000,1360,5000,800);
 X.globalAlpha=.6;for(let k=0;k<60;k++)circ(-200+rnd(k)*1500,1380+rnd(k+3)*560,2+rnd(k+1)*3,'#fff',0);X.globalAlpha=1;
 path(()=>{X.moveTo(470,1370);X.lineTo(730,1370);X.lineTo(900,2000);X.lineTo(300,2000);X.closePath()},'#d9cfc0',5);for(let k=0;k<6;k++)line([[470-k*30,1440+k*100],[730+k*30,1440+k*100]],3,'#b8ab98');
 for(let k=0;k<9;k++)circ(-60+k*55,1400,46,'#3a7a52',5);for(let k=0;k<5;k++)circ(900+k*60,1400,46,'#3a7a52',5);
 X.save();X.translate(230,1520);X.rotate(Math.sin(t*1.6)*.05);ell(0,0,46,14,'rgba(0,0,0,.2)',0);rr(-30,-90,60,90,20,'#3c6fd6',5);circ(0,-110,26,'#f2c49c',5);path(()=>{X.moveTo(-28,-118);X.lineTo(0,-200);X.lineTo(28,-118);X.closePath()},'#d63c3c',5);path(()=>{X.moveTo(-24,-104);X.quadraticCurveTo(0,-50,24,-104)},'#fff',4);X.restore();
 line([[-200,1300],[1400,1300]],0);
 const rb=Math.abs(Math.sin(t*3))*8;X.save();X.translate(960,1350-rb);ell(0,0,22,18,'#7a5a3a',4);ell(10,4,14,12,'#e2643c',0);circ(16,-10,11,'#7a5a3a',4);circ(20,-12,3,'#111',0);X.restore();
}
// curlersOn(x,y,s,{flip,col}) pink hair rollers on top of a toon() head (x,y,s = the same as the toon call)
function curlersOn(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);X.translate(0,-418);const c=o.col||'#ff8ccf';
 [[-80,-70],[-27,-100],[27,-100],[80,-70],[-110,-10],[110,-10]].forEach(([cx,cy],k)=>{X.save();X.translate(cx,cy);X.rotate(cx/160);rr(-26,-18,52,36,12,k%2?c:'#7cc8ff',5);for(let j=0;j<3;j++)line([[-14+j*14,-16],[-14+j*14,16]],3,'rgba(0,0,0,.25)');X.restore()});X.restore()}
// bdayCake(x,y,s,{t,lit,name,poke,tape}) two-tier pink birthday cake on a plate, bottom = y; candles flicker; poke = finger dent.
function bdayCake(x,y,s,o={}){const t=o.t||0;X.save();X.translate(x,y);X.scale(s,s);ell(0,0,150,26,'#f4f4f4',6);
 rr(-120,-130,240,126,18,'#ffd0e0',7);path(()=>{X.moveTo(-120,-110);for(let k=0;k<=8;k++)X.quadraticCurveTo(-120+k*30-15,-70+(k%2)*24,-120+k*30,-110)},'#ff8cb4',0);
 rr(-80,-230,160,104,16,'#fff4d8',7);path(()=>{X.moveTo(-80,-212);for(let k=0;k<=8;k++)X.quadraticCurveTo(-80+k*20-10,-180+(k%2)*18,-80+k*20,-212)},'#ffffff',0);
 for(let k=0;k<6;k++)circ(-100+k*40,-40,7,['#7cc8ff','#ffe14d','#7dff8a'][k%3],0);if(o.name)txt(o.name,0,-60,28,'#c0392b',0,'800 ');
 for(let k=0;k<3;k++){const cx=-40+k*40;rr(cx-6,-290,12,60,4,['#7cc8ff','#ffe14d','#ff8cb4'][k],4);if(o.lit!==0){const f=Math.sin(t*14+k*2)*4;glow(cx,-305,40,'255,190,90',.5);path(()=>{X.moveTo(cx,-326+f);X.quadraticCurveTo(cx+10,-300,cx,-292);X.quadraticCurveTo(cx-10,-300,cx,-326+f)},'#ffb02e',3)}}
 if(o.poke){ell(60,-100,16,10,'#e86a98',0)}X.restore()}
// parlour(t,{cuckoo,cards,night}) the mother-in-law's parlour: dusty-rose floral wallpaper, dado rail, lace window with frosty garden, china cabinet (x 110..370),
//   cuckoo clock (x 820, bird pops with cuckoo 0..1), hanging budgie cage (x 640) with a bobbing budgie, sideboard with birthday cards (cards = N standing), framed photos,
//   patterned carpet + oval rug (floor y 1300). People feet 1480-1560.
function parlour(t,o={}){X.fillStyle='#e9c4c0';X.fillRect(-2000,-2000,5000,3300);for(let i=0;i<20;i++)for(let j=0;j<22;j++){const fx=-200+i*80+(j%2)*40,fy=-200+j*80;circ(fx,fy,7,'#d99a98',0);circ(fx,fy-10,4,'#9ab48a',0)}
 X.fillStyle='#b98a7a';X.fillRect(-2000,1000,5000,300);line([[-2000,1000],[3000,1000]],14,'#f4ead8');
 rr(430,420,300,380,10,'#f4ead8',9);X.save();X.beginPath();X.rect(448,438,264,344);X.clip();const wg=X.createLinearGradient(0,438,0,782);wg.addColorStop(0,'#bfe0f5');wg.addColorStop(1,'#eaf6ff');X.fillStyle=wg;X.fillRect(448,438,264,344);ell(580,800,200,80,'#ffffff',0);for(let k=0;k<3;k++)circ(500+k*70,720,30,'#3a7a52',0);
 for(let k=0;k<14;k++){const sx=448+((rnd(k)*264+t*10)%264),sy=438+((rnd(k+4)*344+t*50)%344);circ(sx,sy,3,'#fff',0)}X.restore();line([[580,438],[580,782]],8,'#f4ead8');
 X.globalAlpha=.6;for(let k=0;k<2;k++){X.save();X.translate(k?712:448,438);path(()=>{X.moveTo(0,0);X.lineTo(k?-90:90,0);X.quadraticCurveTo(k?-40:40,180,0,344);X.closePath()},'#fff',0);X.restore()}X.globalAlpha=1;
 // china cabinet
 rr(110,560,260,740,10,'#7a4a30',8);rr(130,580,220,420,6,'#cfe3ea',4);for(let r=0;r<3;r++){line([[130,720+r*140],[350,720+r*140]],6,'#7a4a30');for(let k=0;k<3;k++){circ(170+k*70,680+r*140,28,'#fff',4);circ(170+k*70,680+r*140,14,'#7cb8e8',0)}}
 rr(130,1020,220,260,6,'#8a5a3c',4);circ(240,1150,8,'#d6b64a',0);
 // cuckoo clock
 X.save();X.translate(830,560);path(()=>{X.moveTo(-90,-60);X.lineTo(0,-140);X.lineTo(90,-60);X.closePath()},'#5a3a22',6);rr(-75,-60,150,170,8,'#7a4a30',6);circ(0,30,50,'#f4ead8',5);
 const hh=t*.2,mm=t*1.2;line([[0,30],[Math.sin(hh)*28,30-Math.cos(hh)*28]],6,'#222');line([[0,30],[Math.sin(mm)*40,30-Math.cos(mm)*40]],4,'#222');
 rr(-18,-48,36,30,4,'#2a1a10',0);const ck=C(o.cuckoo||0);if(ck>0){X.save();X.translate(0,-33);circ(0+ck*10,0,16,'#ffe14d',4);path(()=>{X.moveTo(14+ck*10,-4);X.lineTo(30+ck*14,0);X.lineTo(14+ck*10,4);X.closePath()},'#ff8a2a',3);X.restore()}
 const pa=Math.sin(t*3)*.35;X.save();X.translate(0,110);X.rotate(pa);line([[0,0],[0,150]],4,'#d6b64a');circ(0,160,18,'#d6b64a',4);X.restore();
 [[-40,190],[40,230]].forEach(([cx,cy])=>{line([[cx,110],[cx,cy]],3,'#555');ell(cx,cy+16,10,20,'#5a3a22',3)});X.restore();
 // budgie cage
 line([[640,300],[640,420]],4,'#888');X.save();X.translate(640,420);path(()=>{X.moveTo(-60,140);X.lineTo(-60,30);X.quadraticCurveTo(0,-30,60,30);X.lineTo(60,140);X.closePath()},null,5,'#c9a36a');for(let k=-2;k<=2;k++)line([[k*24,0+Math.abs(k)*8],[k*24,140]],3,'#c9a36a');rr(-70,136,140,14,4,'#c9a36a',4);
 const bb=Math.sin(t*5)*6;ell(0,90+bb,20,26,'#6ad06a',4);circ(4,64+bb,14,'#ffe14d',4);circ(9,62+bb,3,'#111',0);line([[-50,110],[50,110]],4,'#7a5034');X.restore();
 // sideboard + cards + photos
 rr(440,1080,360,220,8,'#7a4a30',7);rr(430,1060,380,30,6,'#8a5a3c',6);const nc=o.cards==null?3:o.cards;for(let k=0;k<nc;k++){X.save();X.translate(470+k*60,1060);X.rotate((k%2?.08:-.08));path(()=>{X.moveTo(-24,0);X.lineTo(-18,-70);X.lineTo(24,-74);X.lineTo(22,0);X.closePath()},['#ffd23f','#7cc8ff','#ff8cb4','#9be37a'][k%4],4);txt('🎂',0,-36,22,'#000',0);X.restore()}
 [[200,440,'#9fd0e8'],[930,850,'#ffd7a8']].forEach(([px,py,c])=>{rr(px-55,py-65,110,130,6,'#c9a36a',6);rr(px-42,py-52,84,104,4,c,0);circ(px,py-12,18,'#f2c49c',0);ell(px,py+30,26,18,'#5a6ab0',0)});
 // carpet
 const fg=X.createLinearGradient(0,1300,0,2000);fg.addColorStop(0,'#8a3a3a');fg.addColorStop(1,'#5a2424');X.fillStyle=fg;X.fillRect(-2000,1300,5000,800);
 for(let i=0;i<14;i++)for(let j=0;j<5;j++){X.globalAlpha=.2;circ(-200+i*110+(j%2)*55,1340+j*120,16,'#ffd7a8',0)}X.globalAlpha=1;
 ell(560,1580,460,110,'#d9b08a',5);ell(560,1580,380,80,'#e9c8a0',0);
 if(o.night){X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='multiply';X.fillStyle='rgba(60,70,140,.35)';X.fillRect(0,0,1080,1920);X.restore()}}
// inviteCard(x,y,s,{p,tap,from,when,what}) a phone close-up with a Memopai remind-you invite + Accept/Decline; tap 0..1 presses Accept -> '✓ Accepted'.
function inviteCard(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);const p=C(o.p==null?1:o.p),tp=C(o.tap||0);rr(-230,-420,460,840,60,'#1b1b1f',8);rr(-210,-400,420,800,46,'#efe7dc',0);
 X.globalAlpha=p;rr(-180,-280,360,470,26,'#fff',5);avatar(0,-200,46,4);txt('Memopai',0,-122,34,'#111',0,'800 ');
 txt((o.from||'Mum-in-law')+' wants to',0,-74,24,'#555',0,'600 ');txt('remind you:',0,-44,24,'#555',0,'600 ');
 rr(-150,-14,300,108,18,'#e7f8e9',0);txt(o.when||'Every Sunday · 17:00 🔁',0,18,25,'#0a7a4a',0,'800 ');txt(o.what||'Call me ☎️',0,62,30,'#111',0,'800 ');
 if(tp<1){rr(-150,116,140,54,27,'#25d366',0);txt('Accept',-80,143,26,'#fff',0,'800 ');rr(10,116,140,54,27,'#ddd',0);txt('Decline',80,143,24,'#666',0,'700 ')}
 else{rr(-150,116,300,54,27,'#25d366',0);txt('✓ Accepted',0,143,28,'#fff',0,'800 ')}
 if(tp>0&&tp<1){X.globalAlpha=.6*(1-tp);circ(-80,143,20+tp*60,null,6,'#0a7a4a')}X.restore()}
// ===== CHIRP KIT (2026-12-10 16:00 POLICEMAN 'smoke alarm') =====
// smokeAlarm(x,y,s,{t,chirp:0..1,ok,led}) ceiling smoke alarm seen from below (y = ceiling line); chirp = red LED flash + rings; ok = green LED
function smokeAlarm(x,y,s,o={}){const t=o.t||0,ch=C(o.chirp||0);X.save();X.translate(x,y);X.scale(s,s);
 rr(-16,-6,32,14,4,'#d8d4cc',4);ell(0,26,96,34,'#f4f1ea',7);ell(0,18,96,30,'#fbf9f4',0);for(let k=-3;k<=3;k++)line([[k*20,14],[k*20,34]],4,'rgba(0,0,0,.18)');
 ell(0,34,60,14,'#e6e1d8',4);const ledc=o.ok?'#3ddc6a':(ch>0?'#ff2a2a':'#7a1d1d');circ(54,22,9,ledc,3);if(o.ok)glow(54,22,50,'60,220,110',.6);
 if(ch>0){glow(54,22,120*ch+40,'255,40,40',.7*ch);X.globalAlpha=ch;for(let r=0;r<3;r++){X.beginPath();X.arc(0,40,110+r*45+(1-ch)*60,.25*Math.PI,.75*Math.PI);X.strokeStyle='#ff4d4d';X.lineWidth=9-r*2;X.stroke()}X.globalAlpha=1}
 X.restore()}
// chirpFX(x,y,p,{txt,col,rot}) 'CHIRP!' comic word pop with rings (screen or world space)
function chirpFX(x,y,p,o={}){if(p<=0||p>=1)return;const k=eo(C(p/.25))*(1-C((p-.7)/.3)*.3),a=1-C((p-.75)/.25);X.save();X.globalAlpha=a;X.translate(x,y);X.rotate(o.rot==null?-.12:o.rot);X.scale(k,k);
 for(let r=0;r<2;r++){X.beginPath();X.arc(0,0,90+r*40+p*50,0,7);X.strokeStyle=o.col||'#ff4d4d';X.lineWidth=6;X.stroke()}
 txt(o.txt||'CHIRP!',0,18,62,'#fff',16);X.restore()}
// chirpBird(x,y,s,{t,chirp:0..1,look,flip,sweat,scared}) round little songbird (perches at y = feet)
function chirpBird(x,y,s,o={}){const t=o.t||0,ch=C(o.chirp||0);X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);const bob=Math.sin(t*6)*3-ch*8;
 line([[-10,0],[-14,-26]],5,'#c7782f');line([[10,0],[14,-26]],5,'#c7782f');X.translate(0,bob);
 ell(0,-70,58,50,'#7a5a3e',7);ell(10,-58,40,34,'#ff7a3d',0);path(()=>{X.moveTo(-50,-80);X.lineTo(-100,-100+Math.sin(t*5)*6);X.lineTo(-92,-64);X.closePath()},'#5e4430',6);
 ell(-14,-66,26,20,'#5e4430',5,.3);const ex=22+(o.look||0)*4;circ(ex,-92,12,'#fff',4);circ(ex+3,-92,6,'#111',0);if(o.scared){circ(ex,-92,15,null,4)}
 const op=ch*18;path(()=>{X.moveTo(48,-86);X.lineTo(76,-82-op*.3);X.lineTo(48,-76)},'#f2b632',4);if(op>2)path(()=>{X.moveTo(48,-74);X.lineTo(72,-66+op*.4);X.lineTo(48,-70)},'#f2b632',4);
 if(o.sweat)ell(-30,-118,7,11,'#7ad0ff',3);X.restore()}
// bat9v(x,y,s,rot,{old}) 9-volt battery (old = dusty, rusty, cobweb)
function bat9v(x,y,s,rot=0,o={}){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);rr(-34,-50,68,100,8,o.old?'#6e6a5e':'#2b2b2b',6);rr(-34,-50,68,40,8,o.old?'#8a7a4a':'#f2c94c',6);txt('9V',0,30,30,o.old?'#cfc6a6':'#fff',0);
 rr(-22,-66,16,16,3,'#bbb',4);path(()=>{X.moveTo(8,-52);X.lineTo(14,-66);X.lineTo(26,-66);X.lineTo(26,-52)},'#bbb',4);
 if(o.old){for(let k=0;k<5;k++)circ(-20+k*10,10+((k*7)%20),5,'#a0522d',0);X.globalAlpha=.5;line([[-34,-50],[0,-20],[34,-50]],2,'#fff');line([[-34,-20],[34,-20]],2,'#fff');X.globalAlpha=1}X.restore()}
// landing(t,{night,chirp,ok,lamp,tape}) upstairs landing: perspective ceiling (alarm at SA=[560,870]), teal wallpaper, bedroom door left (open 0..1), banister + stairwell right, framed photos, radiator, laundry basket, window with street
const SA=[560,870];
function landing(t,o={}){const N=o.night;
 X.fillStyle=N?'#1f3a4a':'#3f8f8a';X.fillRect(-2000,-2000,5000,3600);for(let i=-20;i<30;i++)for(let j=0;j<14;j++){X.globalAlpha=.16;circ(i*110+(j%2)*55,880+j*110,10,N?'#9fd0e0':'#e8fff6',0)}X.globalAlpha=1;
 // ceiling in perspective
 X.fillStyle=N?'#2b2f3e':'#f2ece2';path(()=>{X.moveTo(-1500,-600);X.lineTo(2600,-600);X.lineTo(1400,860);X.lineTo(-300,860);X.closePath()},X.fillStyle,0);line([[-300,860],[1400,860]],14,N?'#3a3f52':'#dcd3c4');
 // pendant lamp
 line([[880,600],[880,930]],5,'#333');path(()=>{X.moveTo(830,930);X.lineTo(930,930);X.lineTo(905,890);X.lineTo(855,890);X.closePath()},'#e2a33d',5);glow(880,960,N?(o.lamp?320:60):200,'255,210,120',N?(o.lamp?.55:.15):.3);
 // window (back wall, right) with street outside
 rr(640,980,250,300,8,'#f4ede2',8);X.save();X.beginPath();X.rect(652,992,226,276);X.clip();const g=X.createLinearGradient(0,990,0,1270);if(N){g.addColorStop(0,'#0b1233');g.addColorStop(1,'#2d3a74')}else{g.addColorStop(0,'#ffcf9a');g.addColorStop(1,'#bfe0f2')}X.fillStyle=g;X.fillRect(650,990,230,280);
  for(let k=0;k<3;k++){rr(640+k*90,1130-k*20,86,160,0,N?'#232c5c':'#c9775a',0);rr(660+k*90,1160-k*20,30,30,2,N?'#ffd27a':'#bfe0f2',0)}if(N)circ(840,1040,22,'#fff4d6',0);X.restore();line([[765,992],[765,1268]],6,'#f4ede2');line([[652,1130],[878,1130]],6,'#f4ede2');rr(626,1280,278,18,4,'#e8dccb',5);
 // bedroom door (left)
 rr(110,920,250,580,6,'#7a4f35',8);const op=C(o.open||0);X.fillStyle=N?'#0f1420':'#5a4030';X.fillRect(124,934,222,566);if(op>0&&N){glow(235,1200,160*op,'255,200,120',.4)}
 X.save();X.translate(124,934);X.scale(1-op*.75,1);rr(0,0,222,566,4,'#f0e6d6',6);rr(24,30,174,200,6,null,4);rr(24,280,174,240,6,null,4);circ(196,300,10,'#d4a017',3);X.restore();
 // framed photos + radiator + basket
 rr(420,960,150,110,6,'#fff',6);rr(432,972,126,86,3,N?'#4a5a8a':'#9fd6f2',0);circ(470,1010,14,'#f2c49c',3);circ(515,1012,14,'#c98a5e',3);
 rr(410,1110,180,140,6,'#fff',6);rr(422,1122,156,116,3,N?'#3a5a4a':'#a8e0a0',0);path(()=>{X.moveTo(422,1238);X.lineTo(480,1170);X.lineTo(520,1210);X.lineTo(578,1150);X.lineTo(578,1238);X.closePath()},N?'#2a4a3a':'#6abf69',0);
 rr(400,1330,240,120,10,'#f4f4f4',6);for(let k=0;k<6;k++)line([[420+k*38,1342],[420+k*38,1438]],6,'#ddd');
 // floor + runner rug
 X.fillStyle=N?'#4a3a30':'#a8794e';X.fillRect(-2000,1500,5000,800);for(let k=-10;k<20;k++)line([[k*140,1500],[k*180-500,2200]],3,'rgba(0,0,0,.12)');
 path(()=>{X.moveTo(280,1520);X.lineTo(760,1520);X.lineTo(900,2000);X.lineTo(160,2000);X.closePath()},N?'#6a2f3a':'#c0563f',0);for(let k=0;k<6;k++)line([[300+k*10,1530+k*80],[740-k*10+k*25,1530+k*80]],4,'rgba(255,230,180,.3)');
 rr(60,1430,150,110,14,'#d9b27a',6);for(let k=0;k<4;k++)line([[70+k*38,1440],[70+k*38,1530]],3,'#b58a50');circ(110,1424,26,'#e94b3c',0);circ(150,1420,24,'#4aa3e0',0);
 // banister + stairwell (right, foreground)
 X.fillStyle=N?'#141821':'#5a4a40';X.fillRect(920,1380,800,700);line([[900,1180],[1500,1180]],22,'#5a3a26');for(let k=0;k<8;k++)line([[920+k*60,1190],[920+k*60,1500]],10,'#f4ede2');rr(890,1150,40,360,6,'#5a3a26',6);circ(910,1140,24,'#7a4f35',5);
 if(o.tape){policeTape(120,1330,1000,1290,t);}
 smokeAlarm(SA[0],SA[1],.9,{t,chirp:o.chirp||0,ok:o.ok});
 // dust motes in the lamp light
 for(let k=0;k<14;k++){const q=(t*.08+k*.07)%1;X.globalAlpha=.35*(1-q);circ(780+rnd(k)*220,940+q*500,3,N?'#ffe7b0':'#fff',0)}X.globalAlpha=1}

// ===== POST OFFICE kit (2026-12-12 16:00 POLICEMAN 'parcel on day one') =====
// pickupCard(x,y,s,{rot,crumple}) yellow 'Sorry we missed you' card; parcelBox(x,y,s,{label,dusty,ret,rot,w,h,col}) (x,y = bottom centre);
// queueBoard(x,y,s,{num,ding}) red LED 'NOW SERVING' display; postOffice(t,o) red/cream post office interior:
//  o={num,ding,alarm,ret:0..6,tape,clerk:fn,door:0..1,night} back-room parcel shelves x 150..520 (PO.shelf), counter top y 1300 x 230..1010,
//  clerk window x 700 (clerk feet ~1520 behind the counter), queue board at (330,760), wall clock at (860,700) shows 9:10, entrance door left x<140.
const PO={shelf:[150,520],counterY:1300,clerkX:700,board:[330,760],clock:[860,700]};
function pickupCard(x,y,s,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);const cr=o.crumple||0;
 if(cr>0){path(()=>{X.moveTo(-90,-60);X.lineTo(-20,-70+cr*20);X.lineTo(95,-55);X.lineTo(85,10);X.lineTo(92,60);X.lineTo(0,52-cr*15);X.lineTo(-95,62);X.lineTo(-80,0);X.closePath()},'#ffd23f',5)}
 else rr(-95,-62,190,124,10,'#ffd23f',5);
 rr(-95,-62,190,30,[10,10,0,0],'#e2412f',0);txt('SORRY!',0,-46,20,'#fff',0,'900 ');
 txt('WE MISSED YOU',0,-6,19,'#3a2a10',0,'900 ');txt('📦',-52,32,30,'#000',0,'400 ');for(let k=0;k<3;k++)line([[-20,22+k*12],[70,22+k*12]],3,'rgba(60,40,10,.45)');X.restore()}
function parcelBox(x,y,s,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);const w=o.w||180,h=o.h||130;
 X.globalAlpha=.25;ell(0,4,w*.55,12,'#000',0);X.globalAlpha=1;
 rr(-w/2,-h,w,h,8,o.col||'#c98d52',6);path(()=>{X.moveTo(-w/2,-h);X.lineTo(-w/2+18,-h-18);X.lineTo(w/2+18,-h-18);X.lineTo(w/2,-h);X.closePath()},'#dba56a',5);
 path(()=>{X.moveTo(w/2,-h);X.lineTo(w/2+18,-h-18);X.lineTo(w/2+18,-16);X.lineTo(w/2,0);X.closePath()},'#a9733f',5);
 rr(-14,-h,28,h,0,'#e8c995',0);line([[-14,-h],[-14,0]],2,'rgba(0,0,0,.2)');line([[14,-h],[14,0]],2,'rgba(0,0,0,.2)');
 if(o.label){rr(-w/2+16,-h*.62,w*.62,h*.4,4,'#fff',4);txt(o.label,-w/2+16+w*.31,-h*.42,Math.min(26,w*.11),'#222',0,'900 ')}
 if(o.dusty){X.globalAlpha=.55*o.dusty;rr(-w/2,-h-18,w+18,40,6,'#cfcfcf',0);for(let k=0;k<12;k++)circ(-w/2+rnd(k+3)*w,-h*rnd(k+8),3,'#bbb',0);X.globalAlpha=1;
  line([[w/2-10,-h],[w/2+16,-h-30],[w/2+40,-h-10]],2,'rgba(255,255,255,.8)');line([[w/2+16,-h-30],[w/2+10,-h+10]],2,'rgba(255,255,255,.8)')}
 if(o.ret){X.save();X.rotate(-.22);X.globalAlpha=Math.min(1,o.ret);rr(-w*.46,-h*.7,w*.92,h*.34,6,null,0);X.strokeStyle='#e2412f';X.lineWidth=6;X.strokeRect(-w*.46,-h*.7,w*.92,h*.34);txt('RETURN',0,-h*.53,w*.15,'#e2412f',0,'900 ');X.restore()}
 X.restore()}
function queueBoard(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);const d=C(o.ding||0);
 line([[-60,-110],[-60,-160]],5,'#333');line([[60,-110],[60,-160]],5,'#333');rr(-150,-110,300,170,16,'#1a1a1f',7);
 txt('NOW SERVING',0,-78,24,'#ffb0a0',0,'800 ');glow(0,0,170,'255,60,40',.25+.35*d);
 txt(String(o.num||47),0,12,96,d>0?'#ffe14d':'#ff3b2f',0,'900 ');X.restore()}
function postOffice(t,o={}){const N=o.night;
 // back wall: cream with red dado band + stamp wallpaper
 X.fillStyle='#f3e6cf';X.fillRect(-2000,-2000,5200,3600);for(let i=-12;i<26;i++)for(let j=0;j<12;j++){X.globalAlpha=.12;rr(i*120+(j%2)*60,320+j*110,44,54,3,'#c0563f',0)}X.globalAlpha=1;
 rr(-2000,1080,5200,60,0,'#c0392b',0);rr(-2000,1140,5200,20,0,'#8e2a20',0);
 // sign
 rr(330,300,500,110,18,'#c0392b',8);txt('POST OFFICE',580,358,58,'#ffe9c4',0,'900 ');circ(380,355,26,'#ffd23f',5);txt('✉',380,358,30,'#c0392b',0,'900 ');
 // garland with blinking bulbs
 for(let k=0;k<14;k++){const gx=-100+k*100,gy=440+Math.sin(k*.9)*26;circ(gx,gy,20,'#2f7d4f',0);const on=Math.sin(t*4+k*1.7)>0;circ(gx+8,gy+18,8,['#ff5a5a','#ffd23f','#5ad0ff'][k%3],0);if(on)glow(gx+8,gy+18,40,'255,220,140',.5)}
 // back room opening with parcel shelves (left)
 rr(130,540,410,560,10,'#5a3a26',10);X.fillStyle='#3a2a1e';X.fillRect(142,552,386,536);glow(335,600,260,'255,210,140',.25);
 for(let r=0;r<4;r++){line([[142,680+r*130],[528,680+r*130]],10,'#8a5a36')}
 const cols=['#c98d52','#b97a45','#d9a66a','#c4874a'];for(let r=0;r<4;r++)for(let c=0;c<4;c++){const k=r*4+c;const bx=180+c*92+(k%3)*4,by=680+r*130;const big=(k*7)%3;parcelBox(bx,by-4,.38+big*.06,{w:180,h:150,col:cols[k%4],ret:(k<(o.ret||0))?1:0})}
 // wall clock 9:10 + poster + window
 const [cx,cy]=PO.clock;circ(cx,cy,64,'#fff',8);for(let k=0;k<12;k++){const a=k*Math.PI/6;line([[cx+Math.cos(a)*50,cy+Math.sin(a)*50],[cx+Math.cos(a)*58,cy+Math.sin(a)*58]],4,'#333')}
 line([[cx,cy],[cx+Math.cos(-Math.PI/2+ (9+10/60)/12*2*Math.PI)*32,cy+Math.sin(-Math.PI/2+(9+10/60)/12*2*Math.PI)*32]],8,'#222');line([[cx,cy],[cx+Math.cos(-Math.PI/2+2*Math.PI*10/60)*48,cy+Math.sin(-Math.PI/2+2*Math.PI*10/60)*48]],5,'#222');
 const sw=t*1.2;line([[cx,cy+64],[cx+Math.sin(sw)*14,cy+150]],4,'#b88a3a');circ(cx+Math.sin(sw)*14,cy+150,12,'#d4a017',3);
 rr(640,560,170,230,8,'#fff8ea',6);rr(652,572,146,120,4,'#6ab0de',0);path(()=>{X.moveTo(652,692);X.lineTo(700,620);X.lineTo(740,660);X.lineTo(798,600);X.lineTo(798,692);X.closePath()},'#2f7d4f',0);txt('SEND',725,730,30,'#c0392b',0,'900 ');txt('LOVE ♥',725,768,26,'#c0392b',0,'900 ');
 rr(880,820,260,300,10,'#fff8ea',8);X.save();X.beginPath();X.rect(892,832,236,276);X.clip();const g=X.createLinearGradient(0,830,0,1110);g.addColorStop(0,N?'#0b1233':'#9fd0ff');g.addColorStop(1,N?'#2d3a74':'#e8f4ff');X.fillStyle=g;X.fillRect(890,830,240,280);
 for(let k=0;k<3;k++){rr(892+k*90,980-k*25,84,140,0,'#b9a6c9',0);rr(906+k*90,1010-k*25,24,24,2,'#ffe7a0',0)}for(let k=0;k<16;k++){const q=(t*.12+k*.0625)%1;circ(892+rnd(k)*236+Math.sin(t+k)*8,832+q*276,4,'#fff',0)}X.restore();line([[1010,832],[1010,1108]],6,'#fff8ea');
 queueBoard(PO.board[0],PO.board[1],1,{num:o.num,ding:o.ding});
 // floor tiles
 X.fillStyle='#e9dcc4';X.fillRect(-2000,1500,5200,900);for(let i=-20;i<30;i++)for(let j=0;j<8;j++){if((i+j)%2)rr(i*120+j*0,1500+j*90,120,90,0,'#c9b89a',0)}
 // clerk behind the counter
 if(o.clerk)o.clerk();
 // counter with glass screens and windows
 rr(230,PO.counterY,820,220,6,'#c0392b',8);rr(230,PO.counterY-22,820,30,6,'#8e5a36',6);for(let k=0;k<3;k++){rr(260+k*265,PO.counterY+40,230,150,8,'#a83226',0)}
 X.globalAlpha=.22;rr(560,960,280,320,6,'#cfefff',0);X.globalAlpha=1;rr(560,960,280,320,6,null,5);txt('WINDOW 2',700,990,24,'#8e2a20',0,'900 ');line([[600,1040],[630,1010]],4,'rgba(255,255,255,.8)');
 // alarm beacon on the counter
 const al=o.alarm||0;rr(990,1240,50,44,8,'#444',4);circ(1015,1230,24,al>0&&Math.sin(t*20)>0?'#ff2a2a':'#8a1a1a',4);if(al>0){glow(1015,1230,300,'255,40,40',.55*al*(.6+.4*Math.sin(t*20)));X.save();X.globalCompositeOperation='screen';X.globalAlpha=.16*al*(.5+.5*Math.sin(t*20));X.fillStyle='#ff2020';X.fillRect(-2000,-2000,5200,4400);X.restore()}
 // queue barrier posts
 for(const qx of [40,1120]){rr(qx-10,1400,20,180,6,'#c9a227',4);ell(qx,1585,40,12,'#c9a227',4)}line([[40,1420],[300,1460]],8,'#c0392b');
 // entrance door (left foreground edge)
 const dp=C(o.door||0);X.save();X.translate(-60,0);X.scale(1-.7*dp,1);rr(0,860,170,660,6,'#2f7d4f',8);rr(26,900,118,260,6,'#bfe6ff',4);X.restore();
 if(o.tape)policeTape(200,1330,1060,1290,t);
 // ticket machine (stand, left)
 rr(130,1240,90,150,12,'#c0392b',6);rr(150,1262,50,40,6,'#ffe9c4',0);txt('TAKE A',175,1330,15,'#fff',0,'800 ');txt('NUMBER',175,1350,15,'#fff',0,'800 ');rr(168,1390,14,120,4,'#888',4);
 // dust motes in window light
 for(let k=0;k<12;k++){const q=(t*.07+k*.083)%1;X.globalAlpha=.35*(1-q);circ(700+rnd(k)*360,700+q*600,3,'#fff',0)}X.globalAlpha=1}
