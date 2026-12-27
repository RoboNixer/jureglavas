// RESKIT (2026-12-27 13:00 WHAT IS 'Your New Year's list. Same as last year... and the year before.' / How do I start Memopai?): drawings for reel.html kinds `resfridge` + `signup`
// RSKITCH(u,{ok}) = YOUR KITCHEN ON NEW YEAR'S DAY MORNING (world 1080x1920): terracotta wall with cream subway tiles, a window (x 70..330, y 430..820) onto snowy
//   roofs + falling snow (.rssn), a sagging gold 'HAPPY NEW YEAR' streamer banner (.rsbn swings), three deflating gold number balloons '2 0 2 6' (.rsbl bob, ok=1 -> '2027'),
//   a wall clock (.rsmh moves), a counter on the left with a mug + leftover party hats, checker floor.
// RSFRIDGE({ok,lists}) = a big MINT RETRO FRIDGE (x 360..860, y 320..1580, chrome handle) WALLPAPERED with yellowing New Year's lists (RSLIST, years 2019..2026,
//   oldest = most yellow, every one says the same 3 things), curling corners (.rsl sway), round magnets. ok=1: the door is clean, one card '2027 · on Memopai ✓' with a mascot magnet.
// RSNEW(year) = the NEW list that slaps onto the door (.rsnew, `slapAt`).
// RSPER(o) = waist-up person on TBPAL + o.party (paper party hat colour) + o.mug (mug in front of the chest with steam .rsst) + o.paper (holding a list up).
// Reuse for any 'same promise every year / lists / notes on the fridge / New Year / kitchen morning' story.
(function(){const K='#1b1416';const ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const R=i=>{const x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};
window.RSKITCH=(u,o={})=>{const ok=!!o.ok;let g=`<defs><linearGradient id="${u}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${ok?'#e0764e':'#c9603e'}"/><stop offset="1" stop-color="${ok?'#f08f62':'#b9543a'}"/></linearGradient>
 <linearGradient id="${u}sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${ok?'#bfe3ff':'#c9d6ea'}"/><stop offset="1" stop-color="${ok?'#fff1cf':'#eef2f8'}"/></linearGradient>
 <radialGradient id="${u}sun" cx=".25" cy=".3" r=".8"><stop offset="0" stop-color="#fff4c8" stop-opacity="${ok?.55:.25}"/><stop offset="1" stop-color="#fff4c8" stop-opacity="0"/></radialGradient></defs>`;
 g+=`<rect x="-300" y="-300" width="1680" height="2520" fill="url(#${u}w)"/>`;
 // wallpaper pinstripes
 for(let i=0;i<30;i++)g+=`<rect x="${-200+i*60}" y="-300" width="10" height="1500" fill="#fff" opacity=".07"/>`;
 // tile splash band behind the counter
 g+=`<rect x="-300" y="1040" width="1680" height="420" fill="#f3e6d2"/>`;for(let r=0;r<7;r++)for(let c=0;c<24;c++)g+=`<rect x="${-300+c*72+(r%2)*36}" y="${1044+r*60}" width="68" height="56" rx="6" fill="#fbf3e6" stroke="#e2d2ba" stroke-width="2"/>`;
 // window
 g+=`<g><rect x="60" y="420" width="280" height="410" rx="12" fill="#f6efe4"/><rect x="78" y="438" width="244" height="374" fill="url(#${u}sky)"/>
 ${[0,1,2,3].map(i=>`<path d="M${78+i*70} 812V${700-R(i)*70}H${130+i*70}V812Z" fill="${['#8a9bb4','#9aa9c0','#7f90aa','#a3b1c6'][i]}"/><path d="M${74+i*70} ${704-R(i)*70}L${104+i*70} ${670-R(i)*70}L${134+i*70} ${704-R(i)*70}Z" fill="#fff"/>`).join('')}
 <rect x="230" y="600" width="18" height="60" fill="#6b7a94"/><g class="rssm">${[0,1,2].map(i=>`<circle data-i="${i}" cx="239" cy="590" r="14" fill="#fff" opacity=".6"/>`).join('')}</g>
 <g class="rssn">${[...Array(22)].map((_,i)=>`<circle data-i="${i}" cx="${90+R(i)*220}" cy="${450+R(i+9)*340}" r="${3+R(i+3)*4}" fill="#fff"/>`).join('')}</g>
 <rect x="78" y="616" width="244" height="12" fill="#f6efe4"/><rect x="194" y="438" width="12" height="374" fill="#f6efe4"/><rect x="40" y="826" width="320" height="26" rx="8" fill="#efe4d2"/></g>`;
 // sun wash
 g+=`<rect x="-300" y="-300" width="1680" height="2520" fill="url(#${u}sun)"/>`;
 // clock
 g+=`<g transform="translate(940 520)"><circle r="78" fill="#fbf3e6" stroke="#2a1a14" stroke-width="10"/>${[...Array(12)].map((_,i)=>{const a=i*Math.PI/6;return ln(`M${Math.cos(a)*58} ${Math.sin(a)*58}L${Math.cos(a)*66} ${Math.sin(a)*66}`,'#2a1a14',5)}).join('')}<g class="rshh">${ln('M0 0V-36','#2a1a14',9)}</g><g class="rsmh">${ln('M0 0V-56','#c8102e',6)}</g><circle r="8" fill="#2a1a14"/></g>`;
 // banner (HAPPY NEW YEAR) swinging + streamers
 const L='HAPPY NEW YEAR';g+=`<g class="rsbn" style="transform-origin:540px 250px">${ln('M40 250Q540 380 1040 250','#d4a017',5)}${[...L].map((ch,i)=>{const x=80+i*66,y=258+Math.sin(i/(L.length-1)*Math.PI)*104;return ch==' '?'':`<g transform="translate(${x} ${y}) rotate(${((i-6.5)*-2.4).toFixed(1)})"><path d="M-28 0H28L0 70Z" fill="${['#ffd23f','#1fb5a0','#ff4d6d','#3a86ff'][i%4]}"/><text y="34" text-anchor="middle" font-family="Anton" font-size="30" fill="#2a1a14">${ch}</text></g>`}).join('')}</g>`;
 // counter on the left (low, under the window)
 g+=`<rect x="-300" y="1460" width="660" height="70" fill="#2f4858"/><rect x="-300" y="1530" width="660" height="400" fill="#3a5a6c"/>`;
 // floor
 for(let r=0;r<6;r++)for(let c=0;c<14;c++)g+=`<rect x="${-300+c*120}" y="${1580+r*90}" width="120" height="90" fill="${(r+c)%2?'#2a1a14':'#f3e6d2'}" opacity=".92"/>`;
 // number balloons, top-left corner, deflating (old) / fresh 2027 (ok)
 const nums=ok?['2','0','2','7']:['2','0','2','6'];
 g+=`<g>${nums.map((n,i)=>`<g class="rsbl" data-i="${i}" transform="translate(${110+i*60} ${ok?380:460})">${ln(`M0 60Q${(i-1.5)*8} 200 ${(i-1.5)*4} 330`,'#d4a017',3)}<g transform="rotate(${ok?0:(-14+i*9)}) scale(${ok?1:.82},${ok?1:.7})"><text y="60" text-anchor="middle" font-family="Anton" font-size="150" fill="${ok?'#ffd23f':'#c9a237'}" stroke="${ok?'#b8860b':'#8a6a1f'}" stroke-width="4">${n}</text></g></g>`).join('')}</g>`;
 return g};
// one resolution list (paper), origin = its top-left, w 220 h 270
window.RSLIST=(y,age,o={})=>{const pc=['#fffdf5','#fbf4dc','#f6eccb','#f1e3b8','#ecdaa6','#e6cf95','#dfc383','#d6b672'][Math.min(7,age)];
 return `<g><rect x="6" y="8" width="220" height="276" rx="6" fill="#000" opacity=".16"/><path d="M0 0H220V246Q190 252 172 276H0Z" fill="${pc}"/><path class="rscr" d="M220 246Q192 250 172 276Q198 256 220 246Z" fill="#c9b07a"/>
 ${[0,1,2,3,4].map(i=>ln(`M14 ${88+i*36}H206`,'#9cc2e6',2)).join('')}${ln('M38 70V270','#e8a0a0',2)}
 <text x="110" y="52" text-anchor="middle" font-family="Caveat,'Comic Relief',cursive" font-weight="700" font-size="44" fill="#c8102e">${y} ★</text>
 <text x="46" y="114" font-family="Caveat,'Comic Relief',cursive" font-size="28" fill="#203a5a">1. Call Gran more</text>
 <text x="46" y="150" font-family="Caveat,'Comic Relief',cursive" font-size="28" fill="#203a5a">2. Book dentist</text>
 <text x="46" y="186" font-family="Caveat,'Comic Relief',cursive" font-size="28" fill="#203a5a">3. Remember stuff</text>
 <circle cx="110" cy="-2" r="20" fill="${o.mag||'#e8304a'}"/><circle cx="104" cy="-8" r="7" fill="#fff" opacity=".45"/></g>`};
window.RSFRIDGE=(o={})=>{const ok=!!o.ok;let g=`<g><rect x="380" y="340" width="500" height="1250" rx="70" fill="#000" opacity=".2"/>
 <rect x="360" y="320" width="500" height="1260" rx="70" fill="#9fdcc8"/><rect x="380" y="330" width="40" height="1230" rx="20" fill="#fff" opacity=".18"/>
 <path d="M360 640H860" stroke="#7fbfaa" stroke-width="8"/><rect x="392" y="440" width="22" height="150" rx="11" fill="#d9e1e4" stroke="#9aa6aa" stroke-width="3"/><rect x="392" y="700" width="22" height="300" rx="11" fill="#d9e1e4" stroke="#9aa6aa" stroke-width="3"/>
 <rect x="560" y="1530" width="100" height="22" rx="8" fill="#d9e1e4"/><text x="610" y="1546" text-anchor="middle" font-family="Inter" font-weight="800" font-size="16" fill="#6f7a7e">FRIGOMAT</text>`;
 if(!ok){const yrs=[2019,2020,2021,2022,2023,2024,2025,2026],P=[[450,360,-6],[650,372,5],[440,680,4],[640,668,-5],[456,960,-3],[652,950,6],[444,1240,5],[642,1226,-4]],mg=['#e8304a','#ffd23f','#3a86ff','#2ec27e','#ff8a1f','#b46cff','#e8304a','#3a86ff'];
  g+=yrs.map((y,i)=>`<g class="rsl" data-i="${i}" data-x="${P[i][0]}" data-y="${P[i][1]}" data-r="${P[i][2]}" transform="translate(${P[i][0]} ${P[i][1]}) rotate(${P[i][2]})">${RSLIST(y,7-i,{mag:mg[i]})}</g>`).join('')}
 else{g+=`<g class="rsok" transform="translate(500 760) rotate(-3)"><rect x="6" y="10" width="236" height="300" rx="16" fill="#000" opacity=".18"/><rect width="236" height="300" rx="16" fill="#fff"/>
  <text x="118" y="70" text-anchor="middle" font-family="Anton" font-size="62" fill="#13222b">2027</text>${ln('M30 92H206','#e8304a',5)}
  <text x="118" y="150" text-anchor="middle" font-family="Caveat,'Comic Relief',cursive" font-weight="700" font-size="40" fill="#1f7a4a">on Memopai ✓</text>
  <text x="118" y="200" text-anchor="middle" font-family="Caveat,'Comic Relief',cursive" font-size="32" fill="#203a5a">Sun 18:00 · Gran 📞</text>
  <text x="118" y="244" text-anchor="middle" font-family="Caveat,'Comic Relief',cursive" font-size="32" fill="#203a5a">Dentist · Mon 9:00 ⏰</text>
  <g transform="translate(118 -8)"><circle r="42" fill="#e9fbef" stroke="#1f9d55" stroke-width="5"/><image href="../../assets/mascot.png" x="-36" y="-36" width="72" height="72"/></g></g>
  <g transform="translate(470 470)"><circle r="22" fill="#ffd23f"/></g><g transform="translate(760 1200)"><circle r="22" fill="#3a86ff"/></g>`}
 return g+'</g>'};
window.RSNEW=(y)=>`<g class="rsnew" style="opacity:0">${RSLIST(y,0,{mag:'#ffd23f'})}</g>`;
window.RSPER=(o={})=>{let g=TBPAL(o);
 if(o.party){g+=`<g class="rsph" transform="translate(${o.partyX||28} -470) rotate(${o.partyR||14})"><path d="M-50 40L0 -96L50 40Z" fill="${o.party}"/>${[0,1,2].map(i=>`<circle cx="${-30+i*30}" cy="${10-i*30}" r="8" fill="#fff" opacity=".7"/>`).join('')}<circle cy="-100" r="16" fill="#ffd23f"/>${ln('M-50 40Q0 70 50 40','#fff',3,'opacity=".6"')}</g>`}
 if(o.mug){g+=`<g transform="translate(70 -120)"><rect x="-44" y="-70" width="88" height="96" rx="14" fill="${o.mug}"/><path d="M44 -50Q86 -40 44 2" stroke="${o.mug}" stroke-width="14" fill="none"/><text y="-8" text-anchor="middle" font-family="Anton" font-size="26" fill="#fff">2027</text><circle cx="-60" cy="-20" r="24" fill="${o.sk||'#e8b898'}"/><circle cx="60" cy="-6" r="22" fill="${o.sk||'#e8b898'}"/>
  <g class="rsst">${[0,1].map(i=>ln(`M${-14+i*26} -84Q${-24+i*26} -110 ${-12+i*26} -136`,'#fff',6,'opacity=".6"')).join('')}</g></g>`}
 return g};
})();
