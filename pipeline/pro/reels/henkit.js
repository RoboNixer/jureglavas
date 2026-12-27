// ---------- henkit.js (2026-12-27 19:00 LIFE 'Every evening this week, you forgot to shut the hens in... so by Friday, they've moved in.') ----------
// HNROOM(u,{ok}) = A COUNTRY-COTTAGE LIVING ROOM AT DUSK IN WINTER: straw-and-cream striped wallpaper over a barn-red wainscot, a big sash window (x 170..520,
//   y 400..900) onto the snowy back garden with the HEN COOP (miss = door wide open, dark, empty | ok = door shut, warm lit window, smoke from the cottage chimney),
//   falling snow in the window (`.hnsn`), a wall clock with a moving hand (`.hnmh`), a framed egg print, a shelf of egg cups, a wall TV on the right showing
//   'FARM LIFE' (`.hntv` flicker), a floor lamp, an oak floor + braided rug, a coffee table with an egg box.
// HNSOFA({part}) back|front = a barn-red sofa (back x 170..910, seat y ~1290, arms) drawn in two layers so people sit IN it.
// HNHEN(o) = an original hen, origin = feet. o {col, dark, flip, peck (class hnhd head), remote (holds a TV remote under one foot), sit}. Reuse for any farm / garden story.
// HNSPOTS = the 6 hen spots in the room (rug, seat with the remote, sofa back, partner's lap, on the TV, right armrest) used by the `hens` kind (`n` shows the first n).
// HNFEATH(n) = drifting feathers (`.hnft`).
(function(){const ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const R=i=>{const x=Math.sin(i*91.7+47.3)*43758.5453;return x-Math.floor(x)};
window.HNHEN=(o={})=>{const c=o.col||'#a8582a',d=o.dark||'#6e3415',f=o.flip?-1:1;
 const legs=o.sit?'':`${ln('M-14 -26L-20 0M-20 0L-36 4M-20 0L-8 6','#e8a020',7)}${ln('M14 -26L16 0M16 0L2 6M16 0L30 4','#e8a020',7)}`;
 const rem=o.remote?`<g transform="translate(-4 -4) rotate(-8)"><rect x="-34" y="-10" width="68" height="20" rx="8" fill="#1d1d24"/><circle cx="-18" cy="0" r="4" fill="#e8304a"/><circle cx="-4" cy="0" r="3" fill="#bbb"/><circle cx="8" cy="0" r="3" fill="#bbb"/><circle cx="20" cy="0" r="3" fill="#bbb"/></g>`:'';
 return `<g transform="scale(${f} 1)"><ellipse cx="0" cy="${o.sit?-4:2}" rx="62" ry="10" fill="rgba(0,0,0,.22)"/>${legs}${rem}
 <g class="hnb"><path d="M44 -84Q96 -176 122 -112Q128 -70 70 -44Z" fill="${d}"/><path d="M52 -88Q92 -150 108 -110" stroke="${c}" stroke-width="8" fill="none" stroke-linecap="round"/>
 <ellipse cx="4" cy="${o.sit?-52:-70}" rx="72" ry="${o.sit?50:56}" fill="${c}"/><ellipse cx="-8" cy="${o.sit?-30:-46}" rx="48" ry="22" fill="#fff" opacity=".12"/>
 <path d="M-4 ${o.sit?-70:-88}Q44 ${o.sit?-84:-102} 64 ${o.sit?-56:-74}Q40 ${o.sit?-36:-50} -6 ${o.sit?-46:-62}Z" fill="${d}"/>
 <g class="hnhd" style="transform-origin:-40px ${o.sit?-80:-98}px"><path d="M-30 ${o.sit?-70:-88}Q-60 ${o.sit?-96:-114} -50 ${o.sit?-128:-146}" stroke="${c}" stroke-width="40" fill="none" stroke-linecap="round"/>
 <circle cx="-56" cy="${o.sit?-132:-150}" r="30" fill="${c}"/>
 <path d="M-76 ${o.sit?-156:-174}Q-72 ${o.sit?-184:-202} -60 ${o.sit?-164:-182}Q-54 ${o.sit?-192:-210} -42 ${o.sit?-166:-184}Q-30 ${o.sit?-186:-204} -30 ${o.sit?-154:-172}Z" fill="#e2242c"/>
 <path d="M-84 ${o.sit?-138:-156}L-108 ${o.sit?-128:-146}L-84 ${o.sit?-120:-138}Z" fill="#f0a020"/><ellipse cx="-82" cy="${o.sit?-110:-128}" rx="8" ry="13" fill="#e2242c"/>
 <circle cx="-64" cy="${o.sit?-140:-158}" r="7" fill="#111"/><circle cx="-66" cy="${o.sit?-143:-161}" r="2.4" fill="#fff"/></g></g></g>`};
window.HNSPOTS=[
 {x:300,y:1590,s:1.0,col:'#a8582a',dark:'#6e3415'},                 // 0 rug (Monday)
 {x:380,y:1300,s:.86,col:'#f4efe4',dark:'#c9c0ae',remote:1,sit:1},  // 1 seat, the remote
 {x:470,y:1090,s:.78,col:'#2a2a33',dark:'#111118',flip:1,sit:1},    // 2 sofa back
 {x:670,y:1300,s:.7,col:'#d98a3a',dark:'#9a5420',sit:1},            // 3 partner's lap
 {x:840,y:770,s:.62,col:'#f4efe4',dark:'#c9c0ae',flip:1,sit:1},     // 4 on top of the TV
 {x:250,y:1240,s:.74,col:'#8a4a22',dark:'#5a2a10',sit:1}];          // 5 left armrest
window.HNFEATH=(n=14)=>`<g class="hnftG">${[...Array(n)].map((_,i)=>`<g class="hnft" data-i="${i}"><path d="M0 -26Q16 -6 0 26Q-16 -6 0 -26Z" fill="${['#f4efe4','#c47a3a','#2a2a33'][i%3]}" opacity=".85"/>${ln('M0 -22V30','#7a5a3a',2)}</g>`).join('')}</g>`;
window.HNROOM=(u,o={})=>{const ok=!!o.ok;
 let g=`<defs><pattern id="${u}w" width="90" height="90" patternUnits="userSpaceOnUse"><rect width="90" height="90" fill="#f6ecd2"/><rect width="38" height="90" fill="#efdcae"/><ellipse cx="64" cy="46" rx="7" ry="9" fill="#e6c98a" opacity=".55"/></pattern>
 <linearGradient id="${u}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${ok?'#1b2550':'#141a3c'}"/><stop offset=".7" stop-color="${ok?'#6a4a8a':'#3a3a6a'}"/><stop offset="1" stop-color="${ok?'#e9967a':'#7a6a8a'}"/></linearGradient>
 <linearGradient id="${u}f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a6a3c"/><stop offset="1" stop-color="#5e3a1c"/></linearGradient>
 <radialGradient id="${u}l" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd98a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>
 <clipPath id="${u}c"><rect x="170" y="400" width="350" height="500"/></clipPath></defs>
 <rect x="-300" y="-300" width="1680" height="1700" fill="url(#${u}w)"/><rect x="-300" y="1000" width="1680" height="400" fill="#9e2f2a"/>${ln('M-300 1000H1380','#7a1f1c',14)}${[...Array(16)].map((_,i)=>ln(`M${-280+i*110} 1020V1390`,'#8a2622',6)).join('')}
 <rect x="-300" y="1390" width="1680" height="900" fill="url(#${u}f)"/>${[...Array(10)].map((_,i)=>ln(`M-300 ${1430+i*58}H1380`,'#4e2e14',3,'opacity=".5"')).join('')}`;
 // window onto the snowy garden + coop
 g+=`<g clip-path="url(#${u}c)"><rect x="170" y="400" width="350" height="500" fill="url(#${u}s)"/><circle cx="450" cy="470" r="26" fill="#f4f0dc" opacity="${ok?.7:.95}"/>
 <path d="M170 760Q260 720 360 750T520 740V900H170Z" fill="#dfe6f2"/><path d="M170 800Q300 780 520 800V900H170Z" fill="#eef2f8"/>
 ${[...Array(9)].map((_,i)=>`<rect x="${178+i*40}" y="728" width="12" height="70" fill="#5a4030"/><path d="M${178+i*40} 728l6 -10l6 10Z" fill="#fff"/>`).join('')}${ln('M170 748H520M170 778H520','#5a4030',6)}
 <g transform="translate(330 800)"><rect x="-74" y="-30" width="10" height="34" fill="#4a2e1c"/><rect x="64" y="-30" width="10" height="34" fill="#4a2e1c"/><rect x="-84" y="-118" width="168" height="92" fill="#b8642e"/>${[0,1,2,3].map(i=>ln(`M-84 ${-100+i*22}H84`,'#9a4e20',3)).join('')}
 <path d="M-100 -116L0 -178L100 -116Z" fill="#7a2a1c"/><path d="M-100 -116L0 -178L100 -116L92 -110L0 -166L-92 -110Z" fill="#fff"/>
 ${ok?`<rect x="-30" y="-92" width="44" height="58" fill="#6a3418"/><rect x="-26" y="-88" width="36" height="50" fill="#8a4a22"/>${ln('M-26 -88L10 -38M10 -88L-26 -38','#6a3418',4)}<rect x="30" y="-98" width="34" height="28" fill="#ffcf6a"/><circle cx="47" cy="-84" r="40" fill="url(#${u}l)"/>`
   :`<rect x="-30" y="-92" width="44" height="58" fill="#120c08"/><g transform="translate(-36 -26) rotate(-62)"><rect x="0" y="-2" width="58" height="44" fill="#8a4a22"/></g><rect x="30" y="-98" width="34" height="28" fill="#2a2030"/>`}
 ${ln('M-8 -34L-50 0','#8a5a30',10)}</g>
 <g class="hnsnG">${[...Array(26)].map((_,i)=>`<circle class="hnsn" data-i="${i}" cx="${180+R(i)*330}" cy="420" r="${2+R(i+9)*3}" fill="#fff" opacity=".9"/>`).join('')}</g></g>
 <rect x="158" y="388" width="374" height="524" rx="6" fill="none" stroke="#fbf6ea" stroke-width="24"/>${ln('M345 400V900M170 650H520','#fbf6ea',12)}<rect x="138" y="904" width="414" height="30" rx="6" fill="#fbf6ea"/>
 <path d="M120 360Q160 640 118 940H170Q190 640 172 360Z" fill="#c23a32"/><path d="M570 360Q530 640 572 940H520Q500 640 518 360Z" fill="#c23a32"/>${ln('M100 360H590','#8a5a30',10)}
 ${[0,1,2,3,4,5,6].map(i=>`<circle cx="${125+i*75}" cy="362" r="9" fill="#e8c06a"/>`).join('')}`;
 // shelf of egg cups + framed egg print + clock
 g+=`<rect x="600" y="430" width="300" height="16" rx="4" fill="#8a5a30"/>${[0,1,2,3].map(i=>`<g transform="translate(${630+i*72} 430)"><path d="M-18 0H18L12 -26H-12Z" fill="${['#e8304a','#2f7ae0','#ffd23f','#1fb57a'][i]}"/><ellipse cx="0" cy="-36" rx="15" ry="19" fill="#fbf3e0"/></g>`).join('')}
 <g transform="translate(980 520)"><rect x="-70" y="-90" width="140" height="180" fill="#5a3a1c"/><rect x="-58" y="-78" width="116" height="156" fill="#fbf3e0"/><ellipse cx="0" cy="-6" rx="30" ry="40" fill="#e8c46a"/><text y="62" text-anchor="middle" font-family="Anton,'Inter Display'" font-size="24" fill="#9e2f2a">FRESH EGGS</text></g>
 <g transform="translate(750 330)"><circle r="56" fill="#fbf6ea" stroke="#8a5a30" stroke-width="10"/>${[...Array(12)].map((_,i)=>{const a=i/12*Math.PI*2;return `<circle cx="${(Math.sin(a)*42).toFixed(0)}" cy="${(-Math.cos(a)*42).toFixed(0)}" r="3.5" fill="#5a3a1c"/>`}).join('')}<g class="hnhh">${ln('M0 0V-26','#2a1a10',7)}</g><g class="hnmh">${ln('M0 0V-40','#2a1a10',4)}</g><circle r="6" fill="#9e2f2a"/></g>`;
 // wall TV (x 720..960, y 560..740) 'FARM LIFE'
 g+=`<g><rect x="712" y="560" width="256" height="176" rx="12" fill="#101014"/><rect class="hntvs" x="724" y="572" width="232" height="152" rx="5" fill="#3e8a3a"/><path d="M724 680Q800 650 870 676T956 666V724H724Z" fill="#2a6a28"/><circle cx="910" cy="606" r="16" fill="#ffe27a"/>
 <rect x="740" y="584" width="120" height="28" rx="6" fill="rgba(0,0,0,.45)"/><text x="800" y="604" text-anchor="middle" font-family="Inter" font-weight="800" font-size="18" fill="#fff">🌾 FARM LIFE</text><rect class="hntv" x="724" y="572" width="232" height="152" rx="5" fill="#fff" opacity="0"/></g>`;
 // floor lamp right
 g+=`<g transform="translate(1010 1000)">${ln('M0 0V-330','#3a2a1c',10)}<path d="M-70 -330H70L46 -430H-46Z" fill="#f2d49a"/><circle cy="-360" r="160" fill="url(#${u}l)"/><ellipse cy="380" rx="70" ry="14" fill="#3a2a1c"/>${ln('M0 0V380','#3a2a1c',10)}</g>`;
 // braided rug + coffee table with an egg box
 g+=`<ellipse cx="540" cy="1640" rx="470" ry="130" fill="#c98a3a"/><ellipse cx="540" cy="1640" rx="400" ry="104" fill="none" stroke="#9e2f2a" stroke-width="16"/><ellipse cx="540" cy="1640" rx="320" ry="80" fill="none" stroke="#efdcae" stroke-width="12"/>
 <g transform="translate(760 1560)"><rect x="-130" y="-20" width="260" height="26" rx="8" fill="#7a4a24"/>${ln('M-110 6V80M110 6V80','#5a3418',12)}<g transform="translate(-30 -20)"><rect x="-56" y="-26" width="112" height="28" rx="6" fill="#d9c7a4"/>${[-36,-12,12,36].map(x=>`<ellipse cx="${x}" cy="-28" rx="10" ry="13" fill="${ok?'#f4e2b8':'#fbf3e0'}"/>`).join('')}</g><path class="hnmg" d="M58 -20h34v-34h-34Z" fill="#2f7ae0"/></g>`;
 return g};
window.HNSOFA=(part)=>part=='back'
 ?`<path d="M190 1300V1110Q190 1060 250 1060H830Q890 1060 890 1110V1300Z" fill="#a8322d"/>${[0,1,2].map(i=>`<path d="M${215+i*222} 1290V1120Q${215+i*222} 1092 ${245+i*222} 1092H${405+i*222}Q${435+i*222} 1092 ${435+i*222} 1120V1290Z" fill="#b93a33"/>`).join('')}${ln('M200 1300H880','#7a1f1c',6)}`
 :`<path d="M200 1300H880Q900 1300 900 1330V1430H180V1330Q180 1300 200 1300Z" fill="#8e2925"/>${ln('M190 1330H890','#c4463e',8)}<rect x="130" y="1170" width="110" height="270" rx="44" fill="#9a2d28"/><rect x="840" y="1170" width="110" height="270" rx="44" fill="#9a2d28"/><rect x="138" y="1180" width="94" height="60" rx="30" fill="#b93a33"/><rect x="848" y="1180" width="94" height="60" rx="30" fill="#b93a33"/>${[200,860].map(x=>`<rect x="${x}" y="1430" width="22" height="34" rx="6" fill="#3a2010"/>`).join('')}<path d="M560 1314q-6 -20 18 -22q16 16 -18 22Z" fill="#f4efe4"/>`;
})();
