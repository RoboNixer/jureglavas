// pupkit.js (2026-12-25 13:00 WHAT IS MEMOPAI 'Christmas puppy. Day one. He's been at the door since lunch... holding his own lead.')
// PUP(o)      = a beagle-ish PUPPY (tan + white, floppy ears, red collar with a gold tag), origin = between the front paws on the floor, ~430 px tall at scale 1.
//               o.lead:1 = his own red lead in his mouth, hanging in a loop to the floor; o.sleep:1 = curled up asleep in a tartan bed (closed eyes, Zs);
//               o.col / o.ear = coat colours (default tan #d39556 / brown #7a4a2a). Classes for animation: .pphd head, .ppe ears, .pptl tail, .ppz Zs, .ppbr breathing body, .vey eyes (HBLINK).
// PUPHALL(u,o) = A PLUM-STRIPED HALLWAY AT NIGHT facing the front door: forest-green door with brass knob + letterbox + wreath, fanlight with falling snow (.phsn),
//               coat hooks on the left with coats + a name-labelled hook (o.name 'PIP'; o.leadOn:1 = the red lead hangs on it), radiator, side table with a lamp glow and a mini tree,
//               garland with blinking bulbs (.phb data-i), floorboards + a 'WOOF' doormat; o.day:1 = morning light through the fanlight, o.mud:1 = muddy wellies + paw prints.
// PUPBED()    = chat backdrop: a red tartan dog blanket with a chewed gold paper crown, a red lead, a bone and a tennis ball.
(()=>{
const R=i=>{const x=Math.sin(i*127.1+31.7)*43758.5453;return x-Math.floor(x)};
const TART=(id,c1,c2)=>`<pattern id="${id}" width="80" height="80" patternUnits="userSpaceOnUse"><rect width="80" height="80" fill="${c1}"/><rect x="0" y="30" width="80" height="20" fill="${c2}" opacity=".55"/><rect x="30" y="0" width="20" height="80" fill="${c2}" opacity=".55"/><rect x="0" y="38" width="80" height="4" fill="#f4d35e" opacity=".7"/><rect x="38" y="0" width="4" height="80" fill="#f4d35e" opacity=".7"/></pattern>`;
window.PUP=(o)=>{o=o||{};const c=o.col||'#d39556',e=o.ear||'#7a4a2a',w='#fff6ea',u='pp'+Math.floor(R(o.seed||3)*1e6);
 if(o.sleep) return `<defs>${TART(u+'t','#b8252f','#3b1d4a')}</defs>
  <ellipse cx="0" cy="-10" rx="250" ry="78" fill="url(#${u}t)"/><ellipse cx="0" cy="-34" rx="214" ry="52" fill="#7d1720" opacity=".35"/>
  <path d="M-250 -10 Q-260 -80 -200 -96 Q0 -132 200 -96 Q260 -80 250 -10" fill="none" stroke="#8e1b25" stroke-width="34" stroke-linecap="round"/>
  <g class="ppbr" style="transform-box:fill-box;transform-origin:50% 100%">
   <path class="pptl" d="M150 -60 Q240 -70 200 -20 Q150 10 60 -10" fill="${c}" style="transform-origin:150px -60px"/>
   <ellipse cx="20" cy="-82" rx="165" ry="70" fill="${c}"/><ellipse cx="40" cy="-60" rx="120" ry="36" fill="${w}"/>
   <ellipse cx="-90" cy="-36" rx="70" ry="24" fill="${w}"/><ellipse cx="-30" cy="-30" rx="60" ry="22" fill="${w}"/>
   <g transform="translate(-130 -92) rotate(-8)"><ellipse cx="0" cy="0" rx="92" ry="74" fill="${c}"/><path d="M-6 -70 Q8 -10 -10 40" stroke="${w}" stroke-width="30" fill="none" stroke-linecap="round"/>
    <ellipse cx="-30" cy="38" rx="60" ry="36" fill="${w}"/><ellipse cx="-62" cy="24" rx="18" ry="12" fill="#2a1a14"/>
    <path d="M-32 -8 q14 10 28 0 M26 -8 q14 10 28 0" stroke="#2a1a14" stroke-width="7" fill="none" stroke-linecap="round"/>
    <path d="M40 -40 Q96 -10 70 70 Q50 40 30 10Z" fill="${e}"/>
    <rect x="-20" y="58" width="90" height="16" rx="8" fill="#d62b38" transform="rotate(-20)"/></g>
  </g>
  <g class="ppz" font-family="Inter Display,Inter" font-weight="900" fill="#fff"><text x="-120" y="-200" font-size="54">z</text><text x="-80" y="-260" font-size="70">z</text><text x="-30" y="-330" font-size="90">Z</text></g>`;
 const lead=o.lead?`<path d="M-26 -222 Q0 -214 30 -222" stroke="#d62b38" stroke-width="16" fill="none" stroke-linecap="round"/>
   <path d="M26 -220 Q120 -150 112 -40 Q108 0 150 -4 Q196 -8 186 -50 Q176 -86 136 -70" stroke="#d62b38" stroke-width="15" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
   <circle cx="30" cy="-221" r="10" fill="#c9c2b6" stroke="#8a8378" stroke-width="3"/>`:'';
 return `<path class="pptl" d="M70 -60 Q150 -110 130 -210" stroke="${c}" stroke-width="34" fill="none" stroke-linecap="round" style="transform-origin:70px -60px"/>
  <circle cx="130" cy="-212" r="17" fill="${w}"/>
  <ellipse cx="-98" cy="-52" rx="62" ry="58" fill="${c}"/><ellipse cx="98" cy="-52" rx="62" ry="58" fill="${c}"/>
  <ellipse cx="-118" cy="-6" rx="44" ry="18" fill="${w}"/><ellipse cx="118" cy="-6" rx="44" ry="18" fill="${w}"/>
  <g class="ppbr" style="transform-box:fill-box;transform-origin:50% 100%"><ellipse cx="0" cy="-130" rx="112" ry="138" fill="${c}"/><ellipse cx="0" cy="-140" rx="60" ry="98" fill="${w}"/></g>
  <rect x="-64" y="-120" width="44" height="116" rx="20" fill="${w}"/><rect x="20" y="-120" width="44" height="116" rx="20" fill="${w}"/>
  <ellipse cx="-42" cy="-6" rx="34" ry="17" fill="${w}"/><ellipse cx="42" cy="-6" rx="34" ry="17" fill="${w}"/>
  <path d="M-54 -12 v8 M-42 -12 v8 M-30 -12 v8 M30 -12 v8 M42 -12 v8 M54 -12 v8" stroke="#d9c7b0" stroke-width="3"/>
  <ellipse cx="0" cy="-226" rx="70" ry="20" fill="#d62b38"/><circle cx="0" cy="-204" r="15" fill="#f2c14e" stroke="#b8862a" stroke-width="3"/>
  <g class="pphd" style="transform-origin:0px -240px">
   <g transform="translate(0 -300)">
    <path class="ppe" d="M-78 -46 Q-150 -40 -134 60 Q-124 104 -92 92 Q-70 30 -62 -20Z" fill="${e}" style="transform-origin:-78px -46px"/>
    <path class="ppe" d="M78 -46 Q150 -40 134 60 Q124 104 92 92 Q70 30 62 -20Z" fill="${e}" style="transform-origin:78px -46px"/>
    <ellipse cx="0" cy="0" rx="100" ry="90" fill="${c}"/>
    <path d="M0 -88 Q-16 -30 -26 20 L26 20 Q16 -30 0 -88Z" fill="${w}"/>
    <ellipse cx="0" cy="42" rx="64" ry="46" fill="${w}"/>
    <ellipse cx="0" cy="18" rx="24" ry="16" fill="#2a1a14"/><ellipse cx="-7" cy="13" rx="7" ry="4" fill="#fff" opacity=".6"/>
    <path d="M0 34 v14 M-20 52 Q0 66 20 52" stroke="#2a1a14" stroke-width="6" fill="none" stroke-linecap="round"/>
    <g class="vey" style="transform-box:fill-box;transform-origin:50% 50%"><circle cx="-42" cy="-14" r="17" fill="#2a1a14"/><circle cx="-36" cy="-20" r="6" fill="#fff"/></g>
    <g class="vey" style="transform-box:fill-box;transform-origin:50% 50%"><circle cx="42" cy="-14" r="17" fill="#2a1a14"/><circle cx="48" cy="-20" r="6" fill="#fff"/></g>
    <path d="M-62 -42 Q-44 -52 -26 -40 M26 -40 Q44 -52 62 -42" stroke="#5a341c" stroke-width="7" fill="none" stroke-linecap="round"/>
   </g>${lead}
  </g>`};
window.PUPHALL=(u,o)=>{o=o||{};const day=o.day,wall=day?'#8d4c78':'#5b2a52',wall2=day?'#7a3f67':'#4c2246';
 const snow=[...Array(26)].map((_,i)=>`<circle data-i="${i}" cx="${(400+R(i)*280).toFixed(0)}" cy="${(380+R(i+40)*120).toFixed(0)}" r="${(2+R(i+7)*4).toFixed(1)}" fill="#fff" opacity=".9"/>`).join('');
 const bulbs=[...Array(15)].map((_,i)=>{const x=110+i*62,y=316+Math.sin(i*.42)*26+((i%3)*4);return `<circle class="phb" data-i="${i}" cx="${x}" cy="${y}" r="11" fill="${['#ff5a5f','#ffd23f','#5ee08c','#5ab0ff'][i%4]}"/>`}).join('');
 return `<defs><linearGradient id="${u}w" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="${wall}"/><stop offset="1" stop-color="${wall2}"/></linearGradient>
  <pattern id="${u}s" width="70" height="70" patternUnits="userSpaceOnUse"><rect width="70" height="70" fill="url(#${u}w)"/><rect width="22" height="70" fill="#fff" opacity=".07"/></pattern>
  <radialGradient id="${u}l" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd58a" stop-opacity=".75"/><stop offset="1" stop-color="#ffd58a" stop-opacity="0"/></radialGradient>
  <linearGradient id="${u}f" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#7a4a2e"/><stop offset="1" stop-color="#4b2a18"/></linearGradient>
  <linearGradient id="${u}sky" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="${day?'#bfe3ff':'#1b2752'}"/><stop offset="1" stop-color="${day?'#fff3d6':'#3b4b86'}"/></linearGradient>
  ${TART(u+'m','#c48a3a','#8a5a20')}</defs>
 <rect x="-200" y="-100" width="1480" height="1760" fill="url(#${u}s)"/>
 <rect x="-200" y="1120" width="1480" height="30" fill="#e9dcc8"/><rect x="-200" y="1150" width="1480" height="400" fill="${day?'#c9a6bd':'#3e1c3a'}"/>
 ${[...Array(16)].map((_,i)=>`<rect x="${-200+i*96}" y="1150" width="6" height="400" fill="#000" opacity=".12"/>`).join('')}
 <rect x="-200" y="1540" width="1480" height="30" fill="#e9dcc8"/>
 <rect x="-200" y="1570" width="1480" height="500" fill="url(#${u}f)"/>
 ${[...Array(9)].map((_,i)=>`<path d="M${-200+i*190} 1570 L${-600+i*290} 2070" stroke="#2e1a0e" stroke-width="5" opacity=".5"/>`).join('')}
 <path d="M-200 280 Q540 380 1280 280" stroke="#2f5a34" stroke-width="30" fill="none"/>${bulbs}
 <rect x="314" y="360" width="452" height="1220" fill="#e9dcc8"/>
 <rect x="340" y="384" width="400" height="140" rx="70" ry="70" fill="url(#${u}sky)"/>
 <g class="phsn">${snow}</g><path d="M340 524 H740 M540 384 V524 M410 400 L470 524 M670 400 L610 524" stroke="#e9dcc8" stroke-width="8"/>
 <rect x="348" y="540" width="384" height="1040" fill="${o.door||'#1f5a45'}"/>
 <rect x="384" y="580" width="140" height="300" rx="8" fill="none" stroke="#174635" stroke-width="12"/><rect x="556" y="580" width="140" height="300" rx="8" fill="none" stroke="#174635" stroke-width="12"/>
 <rect x="384" y="960" width="140" height="520" rx="8" fill="none" stroke="#174635" stroke-width="12"/><rect x="556" y="960" width="140" height="520" rx="8" fill="none" stroke="#174635" stroke-width="12"/>
 <rect x="474" y="910" width="130" height="34" rx="8" fill="#d8b15a"/><circle cx="694" cy="1060" r="22" fill="#e0b85a" stroke="#9a7428" stroke-width="5"/>
 <g transform="translate(540 680)"><circle r="92" fill="none" stroke="#2c6b3c" stroke-width="44"/><circle r="92" fill="none" stroke="#3f8a4e" stroke-width="20" stroke-dasharray="14 18"/>
  ${[...Array(9)].map((_,i)=>`<circle cx="${(Math.cos(i*.7)*92).toFixed(0)}" cy="${(Math.sin(i*.7)*92).toFixed(0)}" r="12" fill="#d62b38"/>`).join('')}<path d="M-30 80 L0 110 L30 80 L0 96Z" fill="#d62b38"/></g>
 <g transform="translate(0 0)">
  <rect x="90" y="520" width="190" height="34" rx="10" fill="#7a4a2e"/>
  ${[115,170,225].map((x,i)=>`<path d="M${x} 554 v30 q0 18 18 18" stroke="#c9a04a" stroke-width="9" fill="none" stroke-linecap="round"/>`).join('')}
  <path d="M100 580 Q80 760 96 900 L170 900 Q176 720 140 580Z" fill="#c5632f"/><path d="M150 580 Q130 700 150 840 L220 840 Q226 700 196 580Z" fill="#3a5f8f"/>
  <rect x="200" y="606" width="110" height="46" rx="12" fill="#fff6ea" stroke="#c9b79c" stroke-width="3"/><text x="255" y="640" text-anchor="middle" font-family="Caveat,Comic Relief,cursive" font-weight="700" font-size="40" fill="#5a2a1a">${o.name||'PIP'}</text>
  <path d="M255 554 v40" stroke="#c9a04a" stroke-width="9" stroke-linecap="round"/>
  ${o.leadOn?`<path d="M255 590 Q240 700 262 800 Q284 860 300 800 Q310 720 268 600" stroke="#d62b38" stroke-width="14" fill="none" stroke-linecap="round"/><circle cx="262" cy="806" r="12" fill="#c9c2b6"/>`:''}
 </g>
 <g transform="translate(800 1080)"><rect x="0" y="0" width="230" height="22" rx="8" fill="#7a4a2e"/><rect x="18" y="22" width="16" height="420" fill="#6a3e26"/><rect x="196" y="22" width="16" height="420" fill="#6a3e26"/>
  <rect x="70" y="-30" width="70" height="30" fill="#e9dcc8"/><path d="M60 -200 L150 -200 L130 -30 L80 -30Z" fill="#f2c14e"/><ellipse cx="105" cy="-120" rx="300" ry="260" fill="url(#${u}l)"/>
  <path d="M190 -10 L160 -10 L175 -100Z" fill="#2f6a3a"/><circle cx="175" cy="-60" r="5" fill="#ffd23f" class="phb" data-i="20"/></g>
 <g transform="translate(-170 1180)"><rect x="0" y="0" width="300" height="280" rx="16" fill="#e7e1d8"/>${[...Array(8)].map((_,i)=>`<rect x="${14+i*36}" y="14" width="22" height="252" rx="10" fill="#fff"/>`).join('')}</g>
 <rect x="362" y="1560" width="356" height="70" rx="12" fill="url(#${u}m)"/><text x="540" y="1610" text-anchor="middle" font-family="Inter Display,Inter" font-weight="900" font-size="44" fill="#5a3410" opacity=".7">WOOF</text>
 ${o.mud?`<g transform="translate(250 1640)"><path d="M0 0 h70 l10 -180 h-80Z" fill="#2e7d4f"/><path d="M90 10 h70 l10 -170 h-80Z" fill="#2e7d4f"/><path d="M0 -30 h80 M90 -20 h80" stroke="#5a3b22" stroke-width="22"/></g>
  ${[...Array(6)].map((_,i)=>`<g transform="translate(${430+i*40} ${1700+(i%2)*40}) rotate(-10)" fill="#5a3b22" opacity=".7"><ellipse rx="14" ry="11"/><circle cx="-12" cy="-16" r="5"/><circle cx="0" cy="-20" r="5"/><circle cx="12" cy="-16" r="5"/></g>`).join('')}`:''}
 <ellipse cx="540" cy="1500" rx="900" ry="900" fill="url(#${u}l)" opacity="${day?.2:.32}"/>`};
window.PUPBED=()=>`<svg width="1480" height="2320" style="position:absolute;left:0;top:0"><defs>${TART('pbt','#b8252f','#3b1d4a')}</defs><rect width="1480" height="2320" fill="url(#pbt)"/>
 <rect width="1480" height="2320" fill="#000" opacity=".18"/>
 <g transform="translate(260 1900) rotate(-18)"><path d="M0 0 L40 -90 L80 -20 L130 -110 L170 -20 L220 -90 L250 0Z" fill="#f2c14e" stroke="#b8862a" stroke-width="6"/><path d="M60 -10 l20 30 l18 -26 l22 28" stroke="#b8862a" stroke-width="6" fill="none"/></g>
 <path d="M1180 520 Q1320 760 1220 980 Q1140 1150 1300 1300" stroke="#d62b38" stroke-width="26" fill="none" stroke-linecap="round"/>
 <g transform="translate(1180 1960) rotate(30)"><rect x="-120" y="-24" width="240" height="48" rx="24" fill="#f6ead2"/><circle cx="-120" cy="-24" r="34" fill="#f6ead2"/><circle cx="-120" cy="24" r="34" fill="#f6ead2"/><circle cx="120" cy="-24" r="34" fill="#f6ead2"/><circle cx="120" cy="24" r="34" fill="#f6ead2"/></g>
 <g transform="translate(240 560)"><circle r="70" fill="#c8e64a"/><path d="M-60 -36 Q0 0 -60 36 M60 -36 Q0 0 60 36" stroke="#fff" stroke-width="8" fill="none"/></g></svg>`;
})();
