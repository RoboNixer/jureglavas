// BUCKETKIT (2026-12-27 08:00 REMINDER OF THE DAY 'You borrowed the neighbours' chairs for Christmas. So today... their Sunday lunch is on buckets.'):
// drawings for reel.html kind `buckets` (borrowed-it-and-never-gave-it-back / returns / neighbours stories).
// BKROOM(u,{ok}) = THE NEIGHBOURS' DINING ROOM AT SUNDAY NOON (world 1080x1920): duck-egg blue lattice wallpaper, picture rail, cream wainscot below y 1060,
//   a string of Christmas cards (.bkcd swing), coral curtains (.bkcu sway), ticking wall clock (.bkhh/.bkmh, x 905 y 470), plate dresser on the right,
//   lamp sideboard on the left, oak floor + rug from y 1560. The big sash window (x 300..780, y 340..900) looks across a sunny snowy road at YOUR pink house:
//   'wrong' = a TOWER OF SIX DINING CHAIRS stacked in your bay window; 'ok' = your Christmas tree there + LEO (.bkleo, your teen) crossing the road
//   carrying the last chair over his head. Smoking chimneys (.bksk), drifting snow sparkle (.bksn), a robin on the sill (.bkrb).
// BKSEATS(ok) = what everyone sits on (drawn BEHIND the table, visible under the short cloth): 'wrong' = Grandad on an aluminium STEPLADDER (towering),
//   Sandra on an upturned RED BUCKET, Dad bouncing on a blue GYM BALL (.bkball); 'ok' = three matching wooden dining chairs.
// BKTABLE(ok) = Sunday roast table, front edge y 1180: roast chicken, roast potatoes, gravy boat (.bkgv slosh), plates, glasses, crackers, red-check
//   cloth to y 1290, table legs; 'ok' adds a plate of mince pies with a 'Thanks! x' tag.
// BKCAST(ok) = [[x,torsoBottomY,scale,PLPER opts],...] the cast (Grandad / Sandra the deadpan neighbour / Dad). Reusable: any 'they're making do because of you' story.
(function(){const K='#1b1a3a',ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const R=i=>{const x=Math.sin(i*91.7+47.3)*43758.5453;return x-Math.floor(x)};
const CARD=['#e8304a','#2ec27e','#ffd23f','#3a86ff','#ff8ab0','#ffffff','#e8304a','#1f8a5a'];
window.BKCAST=ok=>[
 [270,ok?1265:1005,.8,{sk:'#f0c8aa',beard:'#ecebf2',shirt:'#3f7a4a',arms:'rest',crown:'#ff8ab0'}],
 [540,ok?1265:1250,.88,{sk:'#c98a62',hair:'curl',shirt:'#1fa3a0',arms:ok?'cheers':'cross',crown:'#ffd23f'}],
 [770,ok?1265:1290,.82,{sk:'#f2cfb0',beard:'#b8542a',shirt:'#d8263a',stripe:'#ffffff',arms:'rest',crown:'#3a86ff'}]];
const chairStack=()=>{let g='';for(let i=0;i<6;i++){const y=800-i*34,x=598+(i%2?7:-7);g+=`<g transform="translate(${x} ${y}) scale(1.35)"><path d="M-30 0H30M-26 0V-46M26 0V-46M-26 -46H26M-26 -30H26" stroke="#8a5a32" stroke-width="7" fill="none" stroke-linecap="round"/></g>`}return g};
const tree=()=>`<g transform="translate(598 790)"><path d="M0 -150L50 -60H24L64 10H-64L-24 -60H-50Z" fill="#1f7a4a"/><rect x="-10" y="10" width="20" height="18" fill="#7a4a2a"/><path d="M0 -168l6 12h12l-10 8 4 13-12-8-12 8 4-13-10-8h12z" fill="#ffd23f"/>${[[-20,-70],[18,-40],[-30,-10],[26,-6],[0,-100]].map(([x,y],i)=>`<circle class="bktl" cx="${x}" cy="${y}" r="6" fill="${CARD[i]}"/>`).join('')}</g>`;
const leo=()=>`<g class="bkleo"><g transform="translate(0 0)"><path d="M-14 0V-34M14 0V-34" stroke="#2a3a5a" stroke-width="12" stroke-linecap="round"/><path d="M-20 -32Q-22 -78 0 -80Q22 -78 20 -32Z" fill="#ff8a1f"/>${ln('M-18 -70L-30 -110M18 -70L30 -110','#ff8a1f',10)}<circle cy="-94" r="15" fill="#c98a62"/><path d="M-15 -98Q-14 -114 0 -114Q14 -114 15 -98Z" fill="#1b1416"/><g transform="translate(0 -128)"><path d="M-34 0H34M-30 0V24M30 0V24M-30 -40H30V0M-30 -26H30" stroke="#8a5a32" stroke-width="7" fill="none" stroke-linecap="round"/></g></g></g>`;
window.BKROOM=(u,o={})=>{const ok=!!o.ok;
 let g=`<defs><pattern id="${u}p" width="80" height="80" patternUnits="userSpaceOnUse"><rect width="80" height="80" fill="#bfe1dc"/><path d="M0 40L40 0L80 40L40 80Z" fill="none" stroke="#fff" stroke-width="3" opacity=".7"/><circle cx="40" cy="40" r="5" fill="#f59a8a" opacity=".7"/></pattern>
 <linearGradient id="${u}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7cc4ff"/><stop offset="1" stop-color="#d6efff"/></linearGradient>
 <radialGradient id="${u}g" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff3c0" stop-opacity=".6"/><stop offset="1" stop-color="#fff3c0" stop-opacity="0"/></radialGradient></defs>`;
 g+=`<rect x="-200" y="-200" width="1480" height="1400" fill="url(#${u}p)"/>`;
 g+=`<rect x="-200" y="296" width="1480" height="18" fill="#f7f3ea"/><rect x="-200" y="1060" width="1480" height="1100" fill="#f3ede0"/>${[...Array(12)].map((_,i)=>`<rect x="${-180+i*124}" y="1092" width="104" height="300" rx="8" fill="#ece4d2" stroke="#d9cfb8" stroke-width="4"/>`).join('')}<rect x="-200" y="1052" width="1480" height="24" fill="#fbf8f1"/>`;
 // window
 const houses=`<g><rect x="300" y="340" width="480" height="560" fill="url(#${u}s)"/><circle cx="690" cy="410" r="38" fill="#fff6c0"/><circle cx="690" cy="410" r="90" fill="url(#${u}g)"/>
  <ellipse class="bkcl" cx="420" cy="420" rx="70" ry="18" fill="#fff" opacity=".9"/>
  <rect x="300" y="560" width="130" height="260" fill="#9ab8d8"/><path d="M296 566L365 500L434 566Z" fill="#fff"/>
  <rect x="460" y="520" width="280" height="300" fill="#f29aa8"/><path d="M450 528L600 430L750 528Z" fill="#fff"/><rect x="680" y="440" width="26" height="60" fill="#8a4a3a"/><rect x="676" y="434" width="34" height="12" fill="#fff"/>
  <rect x="510" y="600" width="176" height="210" rx="4" fill="#fff8de" stroke="#fff" stroke-width="8"/>${ok?tree():chairStack()}
  <rect x="700" y="680" width="34" height="140" fill="#2b5aa8"/><rect x="470" y="540" width="40" height="50" fill="#fff8de" stroke="#fff" stroke-width="5"/>
  <rect x="740" y="580" width="60" height="240" fill="#e8d9b8"/>
  <g class="bksk">${[0,1,2,3,4].map(i=>`<circle data-i="${i}" r="12" fill="#fff" opacity=".7"/>`).join('')}</g>
  <rect x="300" y="818" width="480" height="30" fill="#eef3f8"/><rect x="300" y="846" width="480" height="60" fill="#8a94a8"/><path d="M300 874H780" stroke="#fff" stroke-width="5" stroke-dasharray="36 26"/>
  ${ok?leo():''}
  <g class="bksn">${[...Array(16)].map((_,i)=>`<circle data-i="${i}" r="${2.5+(i%3)}" fill="#fff"/>`).join('')}</g></g>`;
 g+=`<clipPath id="${u}w"><rect x="300" y="340" width="480" height="560"/></clipPath><g clip-path="url(#${u}w)">${houses}</g>
  <rect x="292" y="332" width="496" height="576" rx="6" fill="none" stroke="#fff" stroke-width="20"/>${ln('M540 340V900','#fff',12)}${ln('M300 620H780','#fff',12)}
  <rect x="270" y="900" width="540" height="26" rx="8" fill="#fff"/>
  <g class="bkrb"><g transform="translate(360 888)"><ellipse rx="22" ry="17" fill="#7a5030"/><ellipse cx="7" cy="4" rx="12" ry="11" fill="#e8502a"/><circle cx="15" cy="-12" r="11" fill="#7a5030"/><circle cx="19" cy="-14" r="3" fill="#111"/><path d="M25 -12L34 -9L25 -7Z" fill="#e8a020"/></g></g>`;
 // curtains
 g+=[[230,1],[850,-1]].map(([x,d],i)=>`<g class="bkcu" data-i="${i}" style="transform-origin:${x}px 330px"><path d="M${x-70} 330H${x+70}Q${x+60+d*10} 700 ${x+80} 1040H${x-80}Q${x-60} 700 ${x-70} 330Z" fill="#f2806e"/>${ln(`M${x-30} 340Q${x-20} 700 ${x-40} 1030M${x+20} 340Q${x+30} 700 ${x+30} 1030`,'#d8604e',6)}</g>`).join('')+`<rect x="140" y="318" width="800" height="16" rx="8" fill="#c99a3a"/>`;
 // card string
 g+=ln('M120 370Q540 430 960 370','#7a5a3a',3)+[...Array(9)].map((_,i)=>{const x=150+i*97,y=375+Math.sin(i/8*Math.PI)*58;return `<g class="bkcd" data-i="${i}" style="transform-origin:${x}px ${y}px"><rect x="${x-24}" y="${y}" width="48" height="64" rx="3" fill="${CARD[i%8]}" stroke="#fff" stroke-width="3"/><path d="M${x} ${y+16}l10 22h-20z" fill="${i%8==1?'#fff':'#1f7a4a'}" opacity=".85"/></g>`}).join('');
 // left sideboard + lamp, right dresser + clock
 g+=`<rect x="-40" y="880" width="250" height="180" rx="8" fill="#8a5a32"/><rect x="-30" y="900" width="230" height="20" fill="#a8703e"/><path d="M80 880V780" stroke="#3a2a1a" stroke-width="8"/><path d="M40 780H120L100 720H60Z" fill="#ffd58a"/><circle cx="80" cy="760" r="110" fill="url(#${u}g)"/><rect x="130" y="830" width="50" height="50" rx="6" fill="#fff" stroke="#c99a3a" stroke-width="6"/>`;
 g+=`<rect x="870" y="600" width="220" height="460" fill="#2e6b6b"/>${[0,1,2].map(r=>`<rect x="880" y="${640+r*120}" width="200" height="10" fill="#1f4f4f"/>${[0,1,2].map(c=>`<circle cx="${915+c*62}" cy="${610+r*120}" r="26" fill="#fff" stroke="${CARD[(r+c)%8]}" stroke-width="7"/>`).join('')}`).join('')}`;
 g+=`<g transform="translate(905 470)"><circle r="62" fill="#fff" stroke="#c99a3a" stroke-width="10"/>${[...Array(12)].map((_,i)=>`<rect x="-3" y="-54" width="6" height="12" fill="#333" transform="rotate(${i*30})"/>`).join('')}<g class="bkhh"><rect x="-4" y="-34" width="8" height="38" rx="4" fill="#222"/></g><g class="bkmh"><rect x="-3" y="-50" width="6" height="54" rx="3" fill="#d8263a"/></g><circle r="6" fill="#222"/></g>`;
 // floor + rug
 g+=`<rect x="-200" y="1560" width="1480" height="600" fill="#c08850"/>${[...Array(10)].map((_,i)=>ln(`M-200 ${1580+i*40}H1280`,'#a8723e',4)).join('')}<ellipse cx="540" cy="1700" rx="560" ry="120" fill="#d8504a"/><ellipse cx="540" cy="1700" rx="500" ry="96" fill="none" stroke="#ffd23f" stroke-width="8" stroke-dasharray="20 14"/>`;
 return g};
// seats (behind the table)
window.BKSEATS=(ok)=>{const C=BKCAST(ok);let g='';
 if(ok){C.forEach(([x,ty,s])=>{g+=`<g transform="translate(${x} 0)"><path d="M-120 ${ty-300}H120" stroke="#7a4a26" stroke-width="22" stroke-linecap="round"/>${[-90,-30,30,90].map(dx=>ln(`M${dx} ${ty-290}V${ty}`,'#8a5a32',12)).join('')}${ln(`M-112 ${ty-300}V${ty}M112 ${ty-300}V${ty}`,'#7a4a26',18)}<rect x="-130" y="${ty-6}" width="260" height="26" rx="8" fill="#8a5a32"/>${ln(`M-112 ${ty+20}L-118 1590M112 ${ty+20}L118 1590M-70 ${ty+20}L-74 1560M70 ${ty+20}L74 1560`,'#7a4a26',16)}</g>`});return g}
 const [g0,s0,d0]=C;
 // stepladder for Grandad
 {const x=g0[0],top=g0[1];g+=`<g>${ln(`M${x-120} 1600L${x-72} ${top-10}M${x+120} 1600L${x+72} ${top-10}`,'#c3cad6',20)}${ln(`M${x-120} 1600L${x-72} ${top-10}`,'#e8edf4',8)}${[...Array(5)].map((_,i)=>{const y=top+80+i*110,k=(y-top)/(1600-top),w=72+k*48;return `<rect x="${x-w}" y="${y}" width="${w*2}" height="16" rx="5" fill="#9aa4b4"/>`}).join('')}<rect x="${x-96}" y="${top-14}" width="192" height="26" rx="6" fill="#8a94a8"/><rect x="${x+76}" y="${top-60}" width="34" height="48" rx="6" fill="#ff8a1f"/></g>
  <g transform="translate(${x} ${top})">${ln('M-46 0V200M46 0V200','#3a4a6a',44)}<path d="M-78 214Q-80 192 -46 192Q-12 194 -14 214ZM14 214Q12 192 46 192Q80 194 78 214Z" fill="#2a1a14"/></g>`}
 // bucket for Sandra
 {const x=s0[0],top=s0[1];g+=`<g><path d="M${x-120} ${top}H${x+120}L${x+150} 1590H${x-150}Z" fill="#e8304a"/><rect x="${x-130}" y="${top-14}" width="260" height="22" rx="10" fill="#c81e38"/>${ln(`M${x-140} 1460H${x+140}`,'#c81e38',8)}${ln(`M${x-150} 1580Q${x} 1650 ${x+150} 1580`,'#c81e38',10)}<path d="M${x-150} 1590Q${x} 1520 ${x+150} 1590" stroke="#9a9aa8" stroke-width="6" fill="none"/><ellipse cx="${x-60}" cy="1400" rx="16" ry="60" fill="#fff" opacity=".22"/></g>`}
 // gym ball for Dad
 {const x=d0[0];g+=`<g class="bkball" data-x="${x}"><ellipse cx="${x}" cy="1594" rx="140" ry="16" fill="#000" opacity=".2"/><g class="bkbb"><circle cx="${x}" cy="1450" r="146" fill="#2f7ae0"/><path d="M${x-146} 1450Q${x} 1390 ${x+146} 1450" stroke="#5a9cf0" stroke-width="8" fill="none"/><ellipse cx="${x-56}" cy="1380" rx="40" ry="22" fill="#fff" opacity=".35"/></g></g>`}
 return g};
window.BKTABLE=(ok)=>{let g=`<path d="M150 1120H930L960 1185H120Z" fill="#fbfaf6"/>
 <path d="M120 1184H960V1290Q900 1300 840 1290Q780 1300 720 1290Q660 1300 600 1290Q540 1300 480 1290Q420 1300 360 1290Q300 1300 240 1290Q180 1300 120 1290Z" fill="#fff"/>
 ${[...Array(14)].map((_,i)=>`<rect x="${126+i*60}" y="1250" width="30" height="30" fill="#e8304a" opacity=".85"/>`).join('')}${ln('M120 1240H960','#e8304a',6)}
 ${ln('M170 1290V1610M910 1290V1610','#7a4a26',26)}`;
 // plates + glasses
 g+=[200,400,680,880].map(x=>`<ellipse cx="${x}" cy="1150" rx="70" ry="20" fill="#fff" stroke="#dde3ea" stroke-width="5"/><ellipse cx="${x}" cy="1148" rx="40" ry="11" fill="#e8d2a8"/>`).join('');
 g+=[300,780].map(x=>`<path d="M${x-20} 1050H${x+20}L${x+14} 1140H${x-14}Z" fill="rgba(220,240,255,.7)" stroke="#fff" stroke-width="4"/><path d="M${x-16} 1090H${x+16}L${x+14} 1138H${x-14}Z" fill="#c8384a" opacity=".8"/>`).join('');
 // roast chicken centre
 g+=`<ellipse cx="540" cy="1158" rx="140" ry="26" fill="#e4e8ee"/><ellipse cx="540" cy="1124" rx="96" ry="52" fill="#d9882e"/><ellipse cx="520" cy="1094" rx="44" ry="16" fill="#f0b25a" opacity=".8"/><path d="M620 1100Q676 1080 666 1052Q656 1040 640 1056" stroke="#c9782a" stroke-width="22" fill="none" stroke-linecap="round"/><circle cx="664" cy="1048" r="12" fill="#fff"/><path d="M460 1100Q404 1080 414 1052Q424 1040 440 1056" stroke="#c9782a" stroke-width="22" fill="none" stroke-linecap="round"/><circle cx="416" cy="1048" r="12" fill="#fff"/>`;
 g+=`<g transform="translate(350 1150)"><ellipse rx="50" ry="16" fill="#fff"/>${[[-20,-8],[4,-12],[24,-6],[-8,-18],[14,-22]].map(([x,y])=>`<ellipse cx="${x}" cy="${y}" rx="16" ry="12" fill="#e8b04a"/>`).join('')}</g>`;
 g+=`<g class="bkgv" style="transform-origin:740px 1150px"><path d="M700 1150Q700 1112 740 1112H780Q800 1112 812 1098Q808 1150 760 1156H710Z" fill="#fff" stroke="#dde3ea" stroke-width="4"/><ellipse cx="744" cy="1116" rx="34" ry="7" fill="#7a3a1a"/></g>`;
 g+=`<g transform="translate(250 1168) rotate(-8)"><rect x="-50" y="-12" width="100" height="24" rx="10" fill="#e8304a"/><rect x="-14" y="-12" width="28" height="24" fill="#ffd23f"/></g>`;
 if(ok)g+=`<g transform="translate(860 1150)"><ellipse rx="64" ry="18" fill="#fff" stroke="#dde3ea" stroke-width="4"/>${[[-28,-14],[0,-20],[28,-14],[-14,-30],[14,-30]].map(([x,y])=>`<ellipse cx="${x}" cy="${y}" rx="17" ry="11" fill="#d8963a"/><path d="M${x-8} ${y-4}l8 -4 8 4" stroke="#fff" stroke-width="3" fill="none"/>`).join('')}<g transform="translate(-30 -64) rotate(-10)"><rect x="-58" y="-24" width="116" height="44" rx="6" fill="#f4e4c0" stroke="#c99a3a" stroke-width="3"/><text x="0" y="8" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="30" fill="#b02a2a">Thanks! x</text></g></g>`;
 return g};
})();
