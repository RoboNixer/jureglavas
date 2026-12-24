// FISHKIT (2026-12-24 12:00 STORY 'Mum gave you one job for Christmas Eve: the fish. So... it's fish fingers.'): drawings for reel.html kind `fisheve`,
// chat flag `ice` (phone on a crushed-ice fishmonger's counter with lemons + parsley) and theme `placecard` (cream place-card caption strips, navy + coral).
// FEROOM(u,{ok}) = CHRISTMAS EVE DINING ROOM at night in world coords (1080x1920): midnight-blue wallpaper with gold star sprigs, gilt mirror + framed
//   seascape, a sash window on the left (x 110..400, y 360..860) onto a snowy street (lit houses, lamp post, falling snow .fesn), coral velvet curtains,
//   a gold-bead garland, a Christmas tree on the right (lights .fel blink), a swinging brass pendant lamp (.felp, pivot 560,0) with a warm cone, navy panelling.
// FETABLE(o) = the dinner table front layer: white cloth with a gold runner (top y 1170..1250, drape to 1440), 4 white candles (.fefl flames flicker),
//   plates, wine glasses, crackers, a pine sprig. Draw it OVER the people (they stand behind it, body hidden below the waist).
// FEPLAT(o) = silver platter, origin = platter centre. o.real 0 = 11 FISH FINGERS laid out as a fish (lemon-slice eye, parsley tail fin, ketchup smile);
//   o.real 1 = a whole roast fish with lemon slices, herbs, cherry tomatoes and rising steam (.fest).
// FEMUM(o) = Mum: silver bob, pearl earrings, red glasses on a chain, burgundy velvet dress with a gold brooch. Origin = floor, head 0,-610 (.vhd, PJFACE).
//   Moods (.md, toggled with HMOOD on '.feM'): dead (arms crossed, deadpan) | cheese (arms open, beaming).
// FEYOU(o) = YOU: warm tan skin, black swept quiff, short stubble, cream cable-knit jumper with a navy snowflake band. Origin = floor, head 0,-640.
//   Moods on '.feY': nerv (ta-da arms, gritted teeth, sweat drop .fesw) | cheese (thumbs up).
(function(){const K='#1b1a3a',ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
 const g=(m,c)=>`<g class="md" data-m="${m}">${c}</g>`;
 const spr=(x,y)=>`<g transform="translate(${x} ${y})" fill="#c9a44a" opacity=".55"><path d="M0 -14L3 -3L14 0L3 3L0 14L-3 3L-14 0L-3 -3Z"/><circle cx="18" cy="-16" r="3"/><circle cx="-16" cy="18" r="2.5"/></g>`;
 window.FEROOM=(u,o={})=>{
  const stars=[...Array(9)].map((_,r)=>[...Array(8)].map((_,c)=>spr(-200+c*190+(r%2)*95,-120+r*150)).join('')).join('');
  const house=(x,w,h,c,lit)=>`<rect x="${x}" y="${820-h}" width="${w}" height="${h}" fill="${c}"/><path d="M${x-8} ${820-h}L${x+w/2} ${780-h}L${x+w+8} ${820-h}Z" fill="#eef4ff"/>${lit.map(([dx,dy])=>`<rect x="${x+dx}" y="${820-h+dy}" width="22" height="28" rx="3" fill="#ffc861"/>`).join('')}`;
  const tlt=[...Array(22)].map((_,i)=>{const y=470+i*32,w=(y-430)*.38;return `<circle class="fel" cx="${(900+Math.sin(i*2.1)*w*.8).toFixed(0)}" cy="${y}" r="9" fill="${['#ffe680','#ff8aa8','#9ce8ff','#b6ff9a'][i%4]}"/>`}).join('');
  const tier=(y,w,h)=>`<path d="M900 ${y}L${900+w} ${y+h}Q900 ${y+h+30} ${900-w} ${y+h}Z" fill="#1f6a48"/><path d="M900 ${y}L${900-w} ${y+h}Q${900-w*.5} ${y+h+24} 900 ${y+h+12}Z" fill="#164f36"/>`;
  return `<defs><linearGradient id="${u}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14204a"/><stop offset="1" stop-color="#1d2e66"/></linearGradient>
   <linearGradient id="${u}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1236"/><stop offset="1" stop-color="#3a4a8a"/></linearGradient>
   <radialGradient id="${u}l" cx=".5" cy="0" r="1"><stop offset="0" stop-color="#ffd98a" stop-opacity=".55"/><stop offset="1" stop-color="#ffb04a" stop-opacity="0"/></radialGradient>
   <clipPath id="${u}c"><rect x="122" y="372" width="266" height="476"/></clipPath></defs>
  <rect x="-900" y="-700" width="2900" height="2700" fill="url(#${u}w)"/>${stars}
  <rect x="-900" y="1010" width="2900" height="1200" fill="#101a3c"/>${[...Array(14)].map((_,i)=>`<rect x="${-560+i*160}" y="1036" width="128" height="120" rx="6" fill="none" stroke="#2a3a72" stroke-width="5"/>`).join('')}<rect x="-900" y="1000" width="2900" height="18" fill="#c9a44a" opacity=".7"/>
  <g clip-path="url(#${u}c)"><rect x="122" y="372" width="266" height="476" fill="url(#${u}s)"/><circle cx="330" cy="440" r="22" fill="#fff6d8"/>
   ${house(110,110,190,'#2a3266',[[16,40],[66,40],[16,110]])}${house(240,130,240,'#33407a',[[20,50],[80,50],[50,130]])}
   <rect x="196" y="600" width="8" height="220" fill="#1a2040"/><circle cx="200" cy="600" r="16" fill="#ffe8a0"/><circle cx="200" cy="600" r="44" fill="#ffe8a0" opacity=".18"/>
   <path d="M100 800Q250 776 400 802V860H100Z" fill="#eef4ff"/><g class="fesn" fill="#fff">${[...Array(22)].map((_,i)=>`<circle data-i="${i}" r="${2.5+(i*7%4)}"/>`).join('')}</g></g>
  <path fill-rule="evenodd" d="M108 358H402V862H108ZM122 372V604H248V372ZM262 372V604H388V372ZM122 618V848H248V618ZM262 618V848H388V618Z" fill="#f3ead8"/>
  <rect x="92" y="858" width="326" height="26" rx="6" fill="#f3ead8"/>
  <path d="M60 330Q110 600 90 1000H30Q50 600 0 330Z" fill="#e8665a"/><path d="M450 330Q400 600 420 1000H480Q460 600 510 330Z" fill="#e8665a"/><path d="M40 330Q100 560 70 1000" stroke="#c94a40" stroke-width="10" fill="none"/><path d="M470 330Q410 560 440 1000" stroke="#c94a40" stroke-width="10" fill="none"/>
  <rect x="-10" y="312" width="540" height="24" rx="12" fill="#c9a44a"/>
  <path d="M0 336Q130 380 255 340Q380 380 520 336" stroke="#2f7a52" stroke-width="18" fill="none"/>${[...Array(9)].map((_,i)=>`<circle class="fel" cx="${30+i*60}" cy="${352+Math.sin(i/8*Math.PI)*16}" r="8" fill="${['#ffd25c','#ff8aa8','#9ce8ff'][i%3]}"/>`).join('')}
  <g transform="translate(610 560)"><rect x="-96" y="-120" width="192" height="240" rx="14" fill="#c9a44a"/><rect x="-80" y="-104" width="160" height="208" fill="#a9c8e8"/><path d="M-80 30Q-40 0 0 30Q40 60 80 30V104H-80Z" fill="#2a5a8a"/><path d="M-80 60Q-40 34 0 60Q40 86 80 60V104H-80Z" fill="#1d4470"/><path d="M-30 -40L0 -70L30 -40L0 -10Z" fill="#fff" opacity=".85"/><path d="M-6 -10V20" stroke="#fff" stroke-width="4"/></g>
  ${tier(420,90,190)}${tier(540,140,220)}${tier(680,190,250)}${tier(840,240,260)}${tlt}<path d="M900 400L912 430H944L918 448L928 480L900 460L872 480L882 448L856 430H888Z" fill="#ffd23f"/>
  <g class="felp" style="transform-origin:560px 0px"><rect x="556" y="-200" width="8" height="560" fill="#7a5a2a"/><path d="M480 420Q560 330 640 420Z" fill="#c9a44a"/><ellipse cx="560" cy="420" rx="80" ry="14" fill="#8a6a2a"/><ellipse cx="560" cy="426" rx="26" ry="12" fill="#fff6c8"/><path d="M490 426L330 1180H790L630 426Z" fill="url(#${u}l)"/></g>`};
 window.FETABLE=(o={})=>{const cand=(x,h,i)=>`<rect x="${x-11}" y="${1190-h}" width="22" height="${h}" rx="4" fill="#fbf6ea"/><path class="fefl" data-i="${i}" style="transform-origin:${x}px ${1190-h}px" d="M${x} ${1190-h-38}Q${x+12} ${1190-h-14} ${x} ${1190-h}Q${x-12} ${1190-h-14} ${x} ${1190-h-38}Z" fill="#ffc24a"/><circle cx="${x}" cy="${1190-h-14}" r="34" fill="#ffd98a" opacity=".22"/>`;
  const glass=x=>`<g transform="translate(${x} 1196)"><path d="M-20 -86Q-22 -40 0 -34Q22 -40 20 -86Z" fill="#e9f2ff" opacity=".7"/><path d="M-17 -62Q-16 -40 0 -36Q16 -40 17 -62Z" fill="#a8243a" opacity=".85"/><rect x="-2" y="-36" width="4" height="30" fill="#e9f2ff"/><ellipse cx="0" cy="-4" rx="16" ry="5" fill="#e9f2ff"/></g>`;
  return `<path d="M-120 1180Q540 1150 1200 1180L1240 1460H-160Z" fill="#fbf8f2"/><path d="M-120 1180Q540 1150 1200 1180L1206 1214Q540 1186 -126 1214Z" fill="#e9e2d2"/>
  <path d="M300 1168H780L820 1460H260Z" fill="#c9a44a" opacity=".55"/>${[...Array(12)].map((_,i)=>`<path d="M${-120+i*120} 1240Q${-60+i*120} 1350 ${-120+i*120} 1460" stroke="#e6dfcf" stroke-width="6" fill="none"/>`).join('')}
  <ellipse cx="150" cy="1206" rx="88" ry="18" fill="#fff" stroke="#d8d0c0" stroke-width="4"/><ellipse cx="930" cy="1206" rx="88" ry="18" fill="#fff" stroke="#d8d0c0" stroke-width="4"/>
  ${glass(240)}${glass(850)}${cand(330,110,0)}${cand(372,80,1)}${cand(760,96,2)}${cand(800,124,3)}
  <g transform="translate(140 1222) rotate(-8)"><rect x="-60" y="-12" width="120" height="24" rx="10" fill="#d6283e"/><rect x="-14" y="-14" width="28" height="28" fill="#ffd23f"/></g>
  <g transform="translate(950 1222) rotate(6)"><rect x="-60" y="-12" width="120" height="24" rx="10" fill="#2f7a52"/><rect x="-14" y="-14" width="28" height="28" fill="#ffd23f"/></g>`};
 const FF=(x,y,r)=>`<g transform="translate(${x} ${y}) rotate(${r})"><rect x="-44" y="-15" width="88" height="30" rx="9" fill="#e0902a"/><rect x="-40" y="-12" width="80" height="12" rx="6" fill="#f4b54a"/>${[-26,-6,14,30].map(d=>`<circle cx="${d}" cy="4" r="2.5" fill="#b8661a"/>`).join('')}</g>`;
 window.FEPLAT=(o={})=>{const base=`<ellipse cx="0" cy="18" rx="250" ry="62" fill="#000" opacity=".2"/><ellipse cx="0" cy="0" rx="246" ry="64" fill="#c8ccd6"/><ellipse cx="0" cy="-6" rx="222" ry="52" fill="#e8ebf2"/><ellipse cx="-60" cy="-22" rx="90" ry="12" fill="#fff" opacity=".6"/>`;
  if(!o.real){const fing=[[-80,-26,-12],[-80,0,4],[-80,24,16],[-10,-34,-8],[-10,-6,2],[-10,22,10],[60,-24,-6],[60,4,4],[50,28,12]].map(a=>FF(...a)).join('');
   return base+`<g transform="translate(-6 -18) scale(1 .78)">${fing}${FF(150,-26,-34)}${FF(150,26,34)}
    <path d="M150 0L210 -50L200 0L210 50Z" fill="#4caf50"/>${ln('M170 -20L200 -40M170 20L200 40','#2e7d32',5)}
    <g transform="translate(-118 -8)"><circle r="22" fill="#ffe24a"/><circle r="17" fill="#fff6a8"/>${[0,1,2,3,4,5].map(i=>`<path d="M0 0L${(15*Math.cos(i*1.047)).toFixed(1)} ${(15*Math.sin(i*1.047)).toFixed(1)}" stroke="#ffe24a" stroke-width="3"/>`).join('')}<circle r="6" fill="${K}"/></g>
    ${ln('M-150 24Q-128 44 -104 30','#d62c2c',7)}</g>`}
  return base+`<g transform="translate(0 -24)"><path d="M-190 0Q-120 -70 40 -60Q130 -52 170 0Q130 52 40 60Q-120 70 -190 0Z" fill="#c9a86a"/><path d="M-170 0Q-110 -50 40 -46Q120 -40 150 0" fill="#e0c88a"/><path d="M160 0L230 -50Q220 0 230 50Z" fill="#b8925a"/>
   ${[-110,-60,-10,40,90].map(x=>ln(`M${x} -40L${x+30} 40`,'#7a5a2a',6)).join('')}<circle cx="-150" cy="-10" r="10" fill="#fff"/><circle cx="-150" cy="-10" r="5" fill="${K}"/>
   ${[-80,10,100].map(x=>`<g transform="translate(${x} -2)"><ellipse rx="26" ry="10" fill="#ffe24a"/><ellipse rx="20" ry="7" fill="#fff6a8"/></g>`).join('')}
   ${[[-200,40],[200,44],[-30,62],[130,-58]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="15" fill="#e8243c"/><circle cx="${x-4}" cy="${y-5}" r="4" fill="#fff" opacity=".6"/>`).join('')}
   ${[[-120,-48],[60,52],[180,-30]].map(([x,y])=>`<path d="M${x} ${y}q10 -16 22 -4q-12 10 -22 4Z" fill="#3a9a4a"/>`).join('')}
   <g class="fest" opacity=".55">${[-90,0,90].map(x=>ln(`M${x} -70Q${x-20} -110 ${x} -150Q${x+20} -190 ${x} -230`,'#fff',9)).join('')}</g></g>`};
 window.FEMUM=(o={})=>{const sk='#f1c7a6',hr='#d9dce6',dr='#7a1f3a';
  const head=`<g class="vhd" transform="translate(0 -610)"><path d="M-96 -20Q-104 -110 0 -112Q104 -110 96 -20L100 70Q60 88 50 60Q30 -40 0 -50Q-30 -40 -50 60Q-60 88 -100 70Z" fill="${hr}"/>
   <path d="M-76 -10Q-78 -84 0 -86Q78 -84 76 -10Q78 82 0 88Q-78 82 -76 -10Z" fill="${sk}"/>${window.PJFACE?PJFACE('#9a9aaa',sk,'#a23a4a'):''}
   <circle cx="-34" cy="-6" r="31" fill="none" stroke="#c8243a" stroke-width="6"/><circle cx="34" cy="-6" r="31" fill="none" stroke="#c8243a" stroke-width="6"/>${ln('M-4 -8H4','#c8243a',6)}${ln('M-64 0Q-110 120 -60 200M64 0Q110 120 60 200','#c9a44a',2.5,'stroke-dasharray="4 5"')}
   <path d="M-80 -30Q-70 -104 10 -100Q80 -96 84 -24Q40 -70 -20 -64Q-56 -60 -80 -30Z" fill="${hr}"/><path d="M-40 -96Q20 -110 70 -70" stroke="#fff" stroke-width="6" fill="none" opacity=".7"/>
   <circle cx="-80" cy="34" r="9" fill="#fff"/><circle cx="80" cy="34" r="9" fill="#fff"/><circle cx="-78" cy="31" r="3" fill="#e8e8f0"/></g>`;
  const body=`<path d="M-140 -240Q-150 -500 -64 -528H64Q150 -500 140 -240Z" fill="${dr}"/><path d="M-64 -528Q0 -480 64 -528" fill="none" stroke="#5a1028" stroke-width="10"/><path d="M-40 -470Q-10 -380 -60 -260" stroke="#9a2a4a" stroke-width="8" fill="none" opacity=".6"/>
   <g transform="translate(-50 -470)"><circle r="16" fill="#c9a44a"/><circle r="8" fill="#e8243c"/></g>`;
  const arms=g('dead',`${ln('M-122 -480Q-160 -380 -40 -380L70 -392','#6a1a32',46)}${ln('M122 -480Q160 -380 40 -400L-70 -404','#7a1f3a',46)}<circle cx="80" cy="-394" r="24" fill="${sk}"/><circle cx="-80" cy="-404" r="24" fill="${sk}"/>`)
   +g('cheese',`${ln('M-120 -480Q-200 -560 -190 -660','#7a1f3a',44)}<circle cx="-190" cy="-672" r="25" fill="${sk}"/>${ln('M120 -480Q200 -560 190 -660','#7a1f3a',44)}<circle cx="190" cy="-672" r="25" fill="${sk}"/>`);
  return `<ellipse cx="0" cy="6" rx="160" ry="24" fill="#000" opacity=".22"/><path d="M-110 -250L-130 0H130L110 -250Z" fill="#5a1028"/>${body}${arms}${head}`};
 window.FEYOU=(o={})=>{const sk='#d9a27a',hr='#16141e',jm='#f3ead6';
  const knit=[...Array(7)].map((_,i)=>`<path d="M${-96+i*32} -500V-260" stroke="#e2d6bc" stroke-width="8" stroke-dasharray="10 8"/>`).join('');
  const band=`<rect x="-140" y="-420" width="280" height="46" fill="#1f2e66"/>${[...Array(7)].map((_,i)=>`<g transform="translate(${-108+i*36} -397)" stroke="#fff" stroke-width="3"><path d="M-9 0H9M0 -9V9M-6 -6L6 6M6 -6L-6 6"/></g>`).join('')}`;
  const head=`<g class="vhd" transform="translate(0 -640)"><path d="M-80 -14Q-82 -96 0 -98Q82 -96 80 -14Q82 86 0 92Q-82 86 -80 -14Z" fill="${sk}"/><circle cx="-82" cy="4" r="16" fill="${sk}"/><circle cx="82" cy="4" r="16" fill="${sk}"/>
   ${window.PJFACE?PJFACE('#16141e',sk,'#7a3a2a'):''}<path d="M-80 30Q-76 92 0 94Q76 92 80 30Q60 74 0 70Q-60 74 -80 30Z" fill="#3a2a24" opacity=".45"/>
   <path d="M-84 -30Q-96 -120 -10 -130Q40 -170 90 -120Q100 -80 84 -34Q70 -80 20 -86Q-40 -96 -84 -30Z" fill="${hr}"/><path d="M-20 -128Q30 -168 80 -130" stroke="#3a3850" stroke-width="7" fill="none"/>
   <path class="fesw" d="M66 -64Q80 -38 68 -26Q55 -30 57 -46Z" fill="#9fd8ff"/></g>`;
  const arms=g('nerv',`${ln('M-124 -480Q-230 -470 -270 -400','#ece0c6',44)}<circle cx="-282" cy="-392" r="25" fill="${sk}"/>${ln('M124 -480Q220 -500 240 -600','#ece0c6',44)}<g transform="translate(244 -616)"><circle r="25" fill="${sk}"/>${ln('M-8 -20V-46M6 -22V-48M18 -14L30 -38','#c48a62',8)}</g>`)
   +g('cheese',`${ln('M-124 -480Q-180 -420 -130 -330','#ece0c6',44)}<circle cx="-126" cy="-322" r="25" fill="${sk}"/>${ln('M124 -480Q200 -520 210 -610','#ece0c6',44)}<g transform="translate(212 -626)"><rect x="-22" y="-18" width="44" height="40" rx="14" fill="${sk}"/><rect x="-10" y="-60" width="18" height="48" rx="9" fill="${sk}"/></g>`);
  return `<ellipse cx="0" cy="6" rx="160" ry="24" fill="#000" opacity=".22"/><path d="M-100 -250L-110 0H110L100 -250Z" fill="#2a2a3a"/><path d="M-140 -240Q-150 -500 -60 -530H60Q150 -500 140 -240Z" fill="${jm}"/>${knit}${band}<path d="M-56 -530Q0 -496 56 -530" stroke="#1f2e66" stroke-width="16" fill="none"/>${arms}${head}`};
 // chat backdrop `ice`: fishmonger's crushed-ice counter, lemons, parsley, a price tag 'COD · €14.90/kg' (no brands)
 window.ICEBOARD=()=>`<svg width="1480" height="2320" style="position:absolute;left:0;top:0"><rect width="1480" height="2320" fill="#cfe6f2"/>${[...Array(260)].map((_,i)=>`<path d="M${(i*97)%1480} ${(i*61)%2320}l${8+i%9} ${-6-i%5}l${10+i%7} ${8}l${-6} ${12+i%6}Z" fill="${['#ffffff','#e6f4fb','#b8d8ea'][i%3]}" opacity=".9"/>`).join('')}
  ${[[140,300],[1300,520],[200,1900],[1280,1980],[700,2150]].map(([x,y],i)=>`<g transform="translate(${x} ${y}) rotate(${i*40})"><ellipse rx="70" ry="54" fill="#ffe24a"/><ellipse rx="56" ry="42" fill="#fff6a8"/>${[0,1,2,3,4,5].map(k=>`<path d="M0 0L${(46*Math.cos(k*1.047)).toFixed(0)} ${(36*Math.sin(k*1.047)).toFixed(0)}" stroke="#ffe24a" stroke-width="5"/>`).join('')}</g>`).join('')}
  ${[[1200,260],[260,620],[1320,1600],[120,1300]].map(([x,y])=>`<g transform="translate(${x} ${y})">${[0,1,2,3,4].map(k=>`<path d="M0 0q${30*Math.cos(k*1.25)} ${30*Math.sin(k*1.25)} ${60*Math.cos(k*1.25)} ${60*Math.sin(k*1.25)}" stroke="#2f8a3a" stroke-width="12" fill="none"/><circle cx="${(60*Math.cos(k*1.25)).toFixed(0)}" cy="${(60*Math.sin(k*1.25)).toFixed(0)}" r="20" fill="#3fae4a"/>`).join('')}</g>`).join('')}
  <g transform="translate(1180 1200) rotate(8)"><rect x="-110" y="-60" width="220" height="120" rx="14" fill="#fff"/><rect x="-110" y="-60" width="220" height="34" rx="14" fill="#1f2e66"/><text x="0" y="-36" font-family="Inter" font-weight="800" font-size="24" fill="#fff" text-anchor="middle">FRESH TODAY</text><text x="0" y="16" font-family="Inter" font-weight="900" font-size="34" fill="#1f2e66" text-anchor="middle">€14.90/kg</text></g></svg>`;
})();
