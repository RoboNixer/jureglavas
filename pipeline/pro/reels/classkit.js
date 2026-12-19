// CLASSKIT (2026-12-19 16:00 CHAT STORY): THE CLASS HAMSTER you forgot to take home for the holidays. A sunflower-yellow CLASSROOM
// (chalkboard, big window onto a snowy street, paper-snowflake garland, alphabet strip, kids' drawings, clock, little tree, teacher's desk,
// pupils' desks with chairs up for the holidays), NIBBLES the hamster (paper crown, red pen, tie), his CAGE, photo bubbles for the class chat.
// Shared by reel.html kind `classpet`, chat option `school`, PICS.nib. Prefix CK.
(function(){const K='#1b1a3a',ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const rr=(i)=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
// plain striped jumper pattern for PJPER bodies
window.CKPAT=(id,a='#2f6fd6',b='#ffd43b')=>`<pattern id="${id}" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="60" height="60" fill="${a}"/><rect y="38" width="60" height="12" fill="${b}"/></pattern>`;
// NIBBLES, sitting, bottom centre at 0,0, ~200 tall. o {crown, pen, tie, wave (0..1 right paw up), look -1..1, mood 'boss'|'happy'}
window.CKHAM=(o={})=>{const lk=(o.look||0)*6,boss=o.mood!='happy';return `<ellipse cx="0" cy="4" rx="96" ry="14" fill="#000" opacity=".22"/>
 <path d="M-92 -10Q-110 -120 -60 -168Q0 -206 60 -168Q110 -120 92 -10Q60 8 0 8Q-60 8 -92 -10Z" fill="#e39a45"/>
 <path d="M-56 -6Q-70 -80 -30 -110Q0 -124 30 -110Q70 -80 56 -6Q30 4 0 4Q-30 4 -56 -6Z" fill="#fff3df"/>
 <g transform="translate(-58 -170)"><circle r="26" fill="#e39a45"/><circle r="15" fill="#f7a9b6"/></g><g transform="translate(58 -170)"><circle r="26" fill="#e39a45"/><circle r="15" fill="#f7a9b6"/></g>
 <ellipse cx="-56" cy="-112" rx="30" ry="24" fill="#fff3df"/><ellipse cx="56" cy="-112" rx="30" ry="24" fill="#fff3df"/>
 <g class="vey" style="transform-origin:-32px -140px"><circle cx="-32" cy="-140" r="13" fill="${K}"/><circle cx="${-28+lk*.3}" cy="-145" r="4.5" fill="#fff"/></g>
 <g class="vey" style="transform-origin:32px -140px"><circle cx="32" cy="-140" r="13" fill="${K}"/><circle cx="${36+lk*.3}" cy="-145" r="4.5" fill="#fff"/></g>
 ${boss?ln('M-48 -164L-18 -154M48 -164L18 -154',K,5):''}
 <path d="M-10 -118Q0 -110 10 -118Q0 -106 -10 -118Z" fill="#e8576d"/>${ln(boss?'M-14 -100Q0 -96 14 -100':'M-14 -102Q0 -88 14 -102',K,4)}
 ${ln('M-24 -112L-70 -120M-24 -106L-72 -102M24 -112L70 -120M24 -106L72 -102','#7b5a3a',2.5,'opacity=".7"')}
 ${o.tie?`<path d="M-12 -84H12L8 -74L18 -30L0 -14L-18 -30L-8 -74Z" fill="#e03131"/><path d="M-12 -84H12L6 -72H-6Z" fill="#a61e1e"/>`:''}
 <g class="ckpw" style="transform-origin:40px -60px"><g transform="rotate(${-(o.wave||0)*120} 40 -60)"><ellipse cx="44" cy="-46" rx="17" ry="13" fill="#f7a9b6"/></g></g>
 <ellipse cx="-44" cy="-46" rx="17" ry="13" fill="#f7a9b6"/>
 ${o.pen?`<g transform="translate(-46 -50) rotate(-35)"><rect x="-7" y="-60" width="14" height="96" rx="5" fill="#e03131"/><path d="M-7 36L0 52L7 36Z" fill="#ffe8cc"/><rect x="-7" y="-60" width="14" height="16" fill="#a61e1e"/></g>`:''}
 <ellipse cx="-40" cy="-4" rx="24" ry="11" fill="#f7a9b6"/><ellipse cx="40" cy="-4" rx="24" ry="11" fill="#f7a9b6"/>
 ${o.crown?`<g class="ckcr" transform="translate(0 -196)"><path d="M-54 10L-58 -40L-30 -14L0 -50L30 -14L58 -40L54 10Z" fill="#ffd43b" stroke="#e0a800" stroke-width="4" stroke-linejoin="round"/><circle cx="-30" cy="-2" r="6" fill="#e03131"/><circle cx="0" cy="-6" r="6" fill="#1c7ed6"/><circle cx="30" cy="-2" r="6" fill="#2f9e44"/></g>`:''}`};
// the cage, bottom centre at 0,0, ~ 300 wide. o {ham:1, open 0..1, crown, wave}
window.CKCAGE=(o={})=>`<rect x="-150" y="-14" width="300" height="30" rx="10" fill="#1c7ed6"/><rect x="-150" y="-14" width="300" height="10" rx="5" fill="#74c0fc"/>
 <rect x="-130" y="-30" width="260" height="20" fill="#f4dcb0"/>${o.ham?`<g transform="translate(-10 -16) scale(.62)">${CKHAM({crown:o.crown,wave:o.wave,mood:'happy'})}</g>`:''}
 <g transform="translate(78 -30)"><circle r="38" fill="none" stroke="#ff6b6b" stroke-width="8" transform="translate(0 -40)"/><path d="M0 -40V0" stroke="#ff6b6b" stroke-width="6"/></g>
 <path d="M-140 -14V-190Q0 -270 140 -190V-14" fill="none" stroke="#adb5bd" stroke-width="6"/>${[...Array(13)].map((_,i)=>{const x=-120+i*20,y=-190-Math.sqrt(Math.max(0,1-(x/140)**2))*72;return `<path d="M${x} -14V${y.toFixed(0)}" stroke="#ced4da" stroke-width="3.5"/>`}).join('')}
 <path d="M-140 -110H140" stroke="#ced4da" stroke-width="3"/><path d="M-16 -262Q0 -296 16 -262" stroke="#868e96" stroke-width="7" fill="none"/>
 <g transform="translate(-60 -200)"><rect x="-58" y="-26" width="116" height="40" rx="8" fill="#fff" stroke="#ffd43b" stroke-width="4"/><text y="2" text-anchor="middle" style="font:800 24px 'Inter Display'" fill="#13222b">NIBBLES</text></g>`;
// a pupil's desk with the chair upside down on it, bottom centre at 0,0
const PDESK=(c='#4dabf7')=>`<rect x="-150" y="-180" width="300" height="26" rx="6" fill="#c98b4e"/><path d="M-130 -154V0M130 -154V0" stroke="#868e96" stroke-width="12"/>
 <g transform="translate(0 -180)"><rect x="-100" y="-16" width="200" height="16" rx="5" fill="${c}"/><path d="M-90 -16V-130M90 -16V-130M-80 -16V-130" stroke="#868e96" stroke-width="10"/><rect x="-96" y="-30" width="192" height="80" rx="8" fill="${c}" transform="translate(0 -64)"/></g>`;
const SNOWF=(s)=>`<g transform="scale(${s})">${[0,60,120].map(a=>`<path d="M0 -30V30" transform="rotate(${a})" stroke="#fff" stroke-width="6" stroke-linecap="round"/>`).join('')}<circle r="8" fill="#fff"/></g>`;
// the classroom; o {night, board:'text\nline2', plate:'TEACHER: NIBBLES', chairsUp}
window.CKROOM=(u,o={})=>{const N=o.night,wall=N?'#3d4a8a':'#ffd66b',wall2=N?'#323e78':'#ffc94a';
 const kidsArt=[[150,560,'#ff8787','☃'],[150,760,'#74c0fc','🐹']];
 return `<defs><linearGradient id="${u}kw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${N?'#0b1236':'#8fd3ff'}"/><stop offset="1" stop-color="${N?'#2a3570':'#dff3ff'}"/></linearGradient>
 <radialGradient id="${u}kl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe9a8" stop-opacity="${N?.75:.0}"/><stop offset="1" stop-color="#ffe9a8" stop-opacity="0"/></radialGradient>
 <clipPath id="${u}kc"><rect x="690" y="380" width="270" height="520"/></clipPath></defs>
 <rect x="-200" y="-200" width="1480" height="1500" fill="${wall}"/>${[...Array(16)].map((_,i)=>`<rect x="${-200+i*100}" y="-200" width="50" height="1500" fill="${wall2}" opacity=".5"/>`).join('')}
 <rect x="-200" y="1100" width="1480" height="40" fill="${N?'#26306a':'#e8a93a'}"/>
 <rect x="-200" y="1240" width="1480" height="900" fill="${N?'#2b2f52':'#c98b4e'}"/>${[...Array(12)].map((_,i)=>`<path d="M${-200+i*140} 1240L${-500+i*220} 2140" stroke="${N?'#23264a':'#b47a40'}" stroke-width="6"/>`).join('')}
 <g transform="translate(0 300)">${'ABCDEFGHIJK'.split('').map((c,i)=>`<g transform="translate(${130+i*76} 0)"><rect x="-32" y="-30" width="64" height="64" rx="8" fill="${['#ff8787','#74c0fc','#8ce99a','#ffd43b','#da77f2'][i%5]}"/><text y="18" text-anchor="middle" style="font:900 42px 'Inter Display'" fill="#13222b">${c}</text></g>`).join('')}</g>
 <path d="M80 360Q540 430 1000 360" stroke="#fff" stroke-width="3" fill="none" opacity=".8"/>${[...Array(9)].map((_,i)=>{const x=130+i*104,y=370+Math.sin(i/8*Math.PI)*34;return `<g class="cksf" data-i="${i}" transform="translate(${x} ${y+30})">${SNOWF(.7)}</g>`}).join('')}
 <g transform="translate(380 470)"><circle r="44" fill="#fff" stroke="#13222b" stroke-width="7"/><path class="ckhh" d="M0 0V-22" stroke="#13222b" stroke-width="7" stroke-linecap="round"/><path class="ckmh" d="M0 0V-34" stroke="#e03131" stroke-width="4" stroke-linecap="round"/></g>
 <rect x="120" y="540" width="520" height="360" rx="12" fill="#a0673a"/><rect x="138" y="558" width="484" height="324" rx="6" fill="${N?'#1f4a3a':'#2f6b4f'}"/><rect x="150" y="880" width="460" height="16" rx="4" fill="#8a5530"/><rect x="200" y="868" width="50" height="12" rx="3" fill="#fff"/>
 <g class="ckbd" style="font:700 52px 'Caveat','Comic Relief',cursive" fill="#f8f9fa">${(o.board||'').split('\n').map((l,i)=>`<text x="380" y="${660+i*74}" text-anchor="middle">${l}</text>`).join('')}</g>
 <g class="ckbd2" style="font:700 50px 'Caveat','Comic Relief',cursive" fill="#ffe066" opacity="0">${(o.board2||'').split('\n').map((l,i)=>`<text x="380" y="${808+i*60}" text-anchor="middle">${l}</text>`).join('')}</g>
 <rect x="676" y="366" width="298" height="548" rx="10" fill="#f8f9fa"/><rect x="690" y="380" width="270" height="520" fill="url(#${u}kw)"/>
 <g clip-path="url(#${u}kc)"><g fill="${N?'#1a1f45':'#c5d4e6'}"><path d="M690 720H760V620L790 600L820 620V720H880V560H960V900H690Z"/></g>${N?[[712,660],[842,600],[912,640],[912,700],[740,690]].map(([x,y])=>`<rect class="ckwl" x="${x}" y="${y}" width="16" height="20" fill="#ffd43b"/>`).join(''):''}
  <rect x="690" y="800" width="270" height="100" fill="#f1f3f5"/><path d="M930 900V680" stroke="#495057" stroke-width="8"/><circle cx="930" cy="676" r="14" fill="${N?'#ffe066':'#dee2e6'}"/>${N?`<circle cx="930" cy="676" r="60" fill="#ffe066" opacity=".2"/>`:''}
  <g class="ckout"></g><g class="cksn"></g></g>
 <path d="M825 380V900M690 640H960" stroke="#f8f9fa" stroke-width="12"/><rect x="664" y="896" width="322" height="26" rx="6" fill="#f8f9fa"/>
 <g class="ckfog" opacity="0"><ellipse cx="770" cy="790" rx="60" ry="30" fill="#fff" opacity=".35"/><ellipse cx="880" cy="800" rx="46" ry="24" fill="#fff" opacity=".35"/></g>
 <g transform="translate(60 1110)"><path d="M0 -330L90 -150H50L120 0H-120L-50 -150H-90Z" fill="#2f9e44"/><rect x="-16" y="0" width="32" height="40" fill="#8a5530"/>${[...Array(8)].map((_,i)=>`<circle class="cktl" data-i="${i}" cx="${(rr(i)-.5)*150*(i/8+.2)}" cy="${-280+i*36}" r="9" fill="${['#ffd43b','#ff6b6b','#74c0fc'][i%3]}"/>`).join('')}<path d="M0 -360L10 -334L38 -334L16 -318L24 -292L0 -308L-24 -292L-16 -318L-38 -334L-10 -334Z" fill="#ffd43b"/></g>
 <g transform="translate(560 900)"><rect x="-130" y="-30" width="260" height="380" rx="40" fill="${N?'#3b2a2a':'#5c3b2e'}"/><rect x="-118" y="-18" width="236" height="356" rx="34" fill="${N?'#4a3434':'#7a4d3a'}"/></g>
 <ellipse cx="560" cy="1150" rx="${N?320:0}" ry="200" fill="url(#${u}kl)"/>
 <rect x="230" y="1150" width="660" height="34" rx="8" fill="#b06b38"/><rect x="250" y="1184" width="620" height="230" fill="#9a5a2c"/><rect x="270" y="1204" width="270" height="190" rx="8" fill="#8a4e24"/><rect x="580" y="1204" width="270" height="190" rx="8" fill="#8a4e24"/>
 <circle cx="520" cy="1300" r="9" fill="#ffd43b"/><circle cx="600" cy="1300" r="9" fill="#ffd43b"/>
 <g transform="translate(320 1150)"><path d="M0 0V-120L50 -170" stroke="#343a40" stroke-width="10" fill="none"/><path d="M20 -200L100 -150L70 -120Z" fill="#e03131"/><rect x="-36" y="-10" width="72" height="14" rx="6" fill="#343a40"/>${N?`<path d="M80 -140L250 40H-30Z" fill="#ffe9a8" opacity=".18"/>`:''}</g>
 <g transform="translate(800 1150)"><path d="M-30 0V-60H30V0Z" fill="#fff"/><path d="M30 -48Q54 -44 50 -24Q46 -12 30 -14" stroke="#fff" stroke-width="8" fill="none"/><text y="-22" text-anchor="middle" style="font:800 13px Inter" fill="#e03131">BEST</text><text y="-8" text-anchor="middle" style="font:800 11px Inter" fill="#e03131">TEACHER</text>
  <g transform="translate(-90 -6)"><circle r="30" fill="#e03131"/><path d="M0 -28Q6 -44 16 -46" stroke="#5c3b2e" stroke-width="5" fill="none"/><ellipse cx="12" cy="-38" rx="12" ry="6" fill="#2f9e44"/></g></g>
 <g transform="translate(560 1262)"><rect x="-200" y="-40" width="400" height="70" rx="10" fill="#fff8e1" stroke="#c98b4e" stroke-width="6"/><text y="10" text-anchor="middle" style="font:900 36px 'Inter Display';letter-spacing:.02em" fill="#13222b">${o.plate||'Mrs Novak'}</text></g>
 ${o.chairsUp?`<g transform="translate(130 1760) scale(1.25)">${PDESK('#4dabf7')}</g><g transform="translate(960 1780) scale(1.3)">${PDESK('#ff8787')}</g>`:`<g transform="translate(130 1760) scale(1.25)"><rect x="-150" y="-180" width="300" height="26" rx="6" fill="#c98b4e"/><path d="M-130 -154V0M130 -154V0" stroke="#868e96" stroke-width="12"/></g><g transform="translate(960 1780) scale(1.3)"><rect x="-150" y="-180" width="300" height="26" rx="6" fill="#c98b4e"/><path d="M-130 -154V0M130 -154V0" stroke="#868e96" stroke-width="12"/></g>`}`};
window.CKSNOWF=SNOWF;
// photo bubbles for the class chat (530x390): v 'staff' | 'desk' | 'board'
window.CKPIC=(v)=>{const B=(c)=>`<svg viewBox="0 0 530 390" width="530" height="390" style="position:absolute;inset:0">${c}</svg>`;
 if(v=='staff')return B(`<rect width="530" height="390" fill="#e7d8f5"/><rect x="330" y="40" width="150" height="120" rx="8" fill="#a5d8ff" stroke="#fff" stroke-width="10"/><rect x="40" y="60" width="160" height="40" rx="6" fill="#fff"/><text x="120" y="88" text-anchor="middle" style="font:800 22px Inter" fill="#7048e8">STAFF ROOM</text>
  <path d="M60 330V230Q60 200 90 200H440Q470 200 470 230V330Z" fill="#7048e8"/><rect x="40" y="300" width="450" height="60" rx="18" fill="#845ef7"/>
  <g transform="translate(250 304) scale(.8)">${CKHAM({mood:'happy'})}</g><g transform="translate(330 270)"><rect x="-22" y="-40" width="44" height="40" rx="6" fill="#fff"/><path d="M-12 -52Q-6 -64 0 -52Q6 -64 12 -52" stroke="#adb5bd" stroke-width="4" fill="none"/></g><rect x="0" y="360" width="530" height="30" fill="#5f3dc4"/>`);
 if(v=='desk')return B(`<rect width="530" height="390" fill="#ffd66b"/><rect x="40" y="30" width="300" height="190" rx="8" fill="#2f6b4f" stroke="#a0673a" stroke-width="10"/><text x="190" y="140" text-anchor="middle" style="font:700 38px Caveat,cursive" fill="#fff">Mrs Novak</text><path d="M120 150L260 120" stroke="#e03131" stroke-width="7"/>
  <rect x="0" y="270" width="530" height="120" fill="#9a5a2c"/><rect x="0" y="256" width="530" height="24" fill="#b06b38"/><g transform="translate(265 262) scale(.95)">${CKHAM({pen:1,mood:'boss'})}</g><g transform="translate(430 250) scale(.7)"><path d="M-30 0V-60H30V0Z" fill="#fff"/></g><rect x="30" y="220" width="120" height="40" rx="4" fill="#74c0fc"/><rect x="40" y="200" width="110" height="24" rx="4" fill="#ff8787"/>`);
 return B(`<rect width="530" height="390" fill="#2f6b4f"/><rect x="0" y="0" width="530" height="390" fill="none" stroke="#a0673a" stroke-width="22"/><text x="265" y="120" text-anchor="middle" style="font:700 66px Caveat,cursive" fill="#fff">NO HOMEWORK!</text><text x="300" y="186" text-anchor="middle" style="font:700 44px Caveat,cursive" fill="#ffe066">— Mr N. 🐹</text>
  <rect x="0" y="330" width="530" height="60" fill="#8a5530"/><g transform="translate(150 340) scale(.7)">${CKHAM({crown:1,pen:0,mood:'boss',wave:.9})}</g><rect x="300" y="318" width="60" height="16" rx="3" fill="#fff"/>`)};
})();
