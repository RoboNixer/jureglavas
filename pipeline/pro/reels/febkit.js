// FEBKIT (2026-12-22 18:00 FUN FACT 2 'You missed Mum's birthday. So you told her... it's February 30th.')
// FBROOM(u,{ok,note,cal}) YOUR KITCHEN: forest-green striped wall at night (ok = mint morning), window right with stars + crescent moon over snowy roofs
//   (ok = blue sky, sun, a bird `.fbbd` crossing), terracotta curtains, swinging pendant lamp `.fblamp`, wall CALENDAR left (`cal` [month, day]) with an
//   optional yellow sticky note `.fbnote` slapped over the date (`note` text, e.g. '30 FEB'), cream tile splash, terracotta table, steaming mug `.fbsm`.
// FBLAP(u) a laptop VIDEO CALL on the table: Mum (silver bob, glasses, pearl earrings, plum cardigan) in her lavender room, `.fbM` PJFACE moods, name pill.
// FBYOU() YOU from the waist up behind the table (blond quiff, round glasses, green cardigan), `.fbY` PJFACE moods, sweat `.fbsw`.
// FBCAKE(text) two-tier birthday cake with pink drips + 3 candles (`.fbfl` flames), iced `text` on the front ('30 FEB' / '28 FEB ✓').
// FBALM(u) an 18th-century ALMANAC PAGE 'FEBRUARY 1712' on ink-blue: day grid 1..28 + cells `.fbc29`/`.fbc30` that pop in, red hand-drawn circle `.fbcir`,
//   year chips `.fbch` (data-i 0..3). Reuse: any 'calendar / date / birthday / anniversary / deadline' story, any video call with a parent.
(function(){const K='#1d1a24',ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const R=i=>{const x=Math.sin(i*77.3+1.7)*43758.5453;return x-Math.floor(x)};
window.FBR=R;
window.FBROOM=(u,o={})=>{const ok=o.ok,wall=ok?'#bfe3cf':'#1f4a3c',str=ok?'#a9d6bd':'#1a4034';
 let s=`<defs><linearGradient id="${u}sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${ok?'#7cc4f2':'#0d1638'}"/><stop offset="1" stop-color="${ok?'#d8f0ff':'#2c3f7a'}"/></linearGradient>
 <radialGradient id="${u}lg"><stop offset="0" stop-color="#ffd890" stop-opacity="${ok?.25:.55}"/><stop offset="1" stop-color="#ffd890" stop-opacity="0"/></radialGradient></defs>
 <rect width="1080" height="1920" fill="${wall}"/>`;
 for(let x=0;x<1080;x+=72)s+=`<rect x="${x}" y="0" width="36" height="900" fill="${str}"/>`;
 // window right
 s+=`<rect x="590" y="250" width="380" height="520" rx="14" fill="url(#${u}sk)"/>`;
 if(ok)s+=`<circle cx="860" cy="360" r="48" fill="#fff3b0"/><g opacity=".9"><ellipse cx="700" cy="420" rx="70" ry="22" fill="#fff"/><ellipse cx="740" cy="404" rx="44" ry="26" fill="#fff"/></g><g class="fbbd"><path d="M-22 0Q-11 -14 0 0Q11 -14 22 0" stroke="#24304a" stroke-width="6" fill="none" stroke-linecap="round"/></g>`;
 else{s+=`<path d="M880 330a46 46 0 1 0 30 70a38 38 0 1 1 -30 -70Z" fill="#fff6d0"/>`;for(let i=0;i<22;i++)s+=`<circle class="fbst" data-i="${i}" cx="${605+R(i)*350}" cy="${265+R(i+50)*300}" r="${2+R(i+9)*3}" fill="#fff"/>`}
 s+=`<path d="M590 640L650 590L700 625L760 570L830 620L880 585L970 640V770H590Z" fill="${ok?'#8fa6c8':'#22305a'}"/><path d="M590 650L650 600L700 635L760 580L830 630L880 595L970 650" stroke="#fff" stroke-width="12" fill="none"/>`;
 for(let i=0;i<6;i++)s+=`<rect x="${612+i*58}" y="${690+R(i+3)*30}" width="18" height="26" fill="${ok?'#fff':'#ffd36b'}" opacity="${ok?.5:.9}"/>`;
 s+=`<rect x="590" y="250" width="380" height="520" rx="14" fill="none" stroke="#f4ead6" stroke-width="22"/><path d="M780 250V770M590 510H970" stroke="#f4ead6" stroke-width="14"/>
 <rect x="580" y="770" width="400" height="26" rx="6" fill="#f4ead6"/>
 <path d="M560 230Q600 500 568 800H612Q636 500 610 230Z" fill="#d0643a"/><path d="M1000 230Q960 500 992 800H948Q924 500 950 230Z" fill="#d0643a"/><rect x="540" y="220" width="490" height="18" rx="9" fill="#8a4a2a"/>`;
 // calendar left
 const c=o.cal||['MARCH','1'];
 s+=`<g transform="translate(285 660) rotate(-2)"><rect x="-125" y="-150" width="250" height="300" rx="16" fill="#000" opacity=".18" transform="translate(8 10)"/><rect x="-125" y="-150" width="250" height="300" rx="16" fill="#fffdf6"/>
  <path d="M-125 -134Q-125 -150 -109 -150H109Q125 -150 125 -134V-74H-125Z" fill="#e5432d"/><text y="-96" text-anchor="middle" style="font:800 38px 'Inter Display'" fill="#fff" letter-spacing="3">${c[0]}</text>
  <text y="80" text-anchor="middle" style="font:900 150px/1 'Inter Display'" fill="#13222b">${c[1]}</text>
  ${[-80,-40,0,40,80].map(x=>`<rect x="${x-5}" y="-166" width="10" height="34" rx="5" fill="#8a8f98"/>`).join('')}
  ${c[2]?`<text y="132" text-anchor="middle" style="font:800 30px Inter,var(--emoji)" fill="#e5432d">${c[2]}</text>`:''}</g>`;
 if(o.note)s+=`<g class="fbnote" transform="translate(290 700)"><g><rect x="-108" y="-100" width="216" height="200" fill="#000" opacity=".2" transform="translate(6 8)"/><rect x="-108" y="-100" width="216" height="200" fill="#ffe14d"/><rect x="-108" y="-100" width="216" height="34" fill="#f5cf2c"/>
  <text y="30" text-anchor="middle" style="font:700 66px 'Comic Relief','Comic Neue',cursive" fill="#1e2a8a">${o.note}</text><path d="M-70 60Q0 76 70 56" stroke="#1e2a8a" stroke-width="5" fill="none"/></g></g>`;
 // lamp
 s+=`<g class="fblamp"><path d="M450 0V300" stroke="#222" stroke-width="5"/><ellipse cx="450" cy="420" rx="260" ry="200" fill="url(#${u}lg)"/><path d="M390 300H510L560 372H340Z" fill="#e8a23a"/><ellipse cx="450" cy="372" rx="110" ry="14" fill="#fff4c4"/></g>`;
 // tiles + table
 s+=`<rect x="0" y="880" width="1080" height="380" fill="${ok?'#fbf6ea':'#e9dfc8'}"/>`;
 for(let y=880;y<1260;y+=48)s+=`<path d="M0 ${y}H1080" stroke="${ok?'#e3d9c3':'#cbbd9f'}" stroke-width="3"/>`;
 for(let y=880,j=0;y<1260;y+=48,j++)for(let x=(j%2)*48;x<1080;x+=96)s+=`<path d="M${x} ${y}V${y+48}" stroke="${ok?'#e3d9c3':'#cbbd9f'}" stroke-width="3"/>`;
 s+=`<rect x="0" y="1240" width="1080" height="680" fill="#b8643c"/><rect x="0" y="1240" width="1080" height="30" fill="#d88a5a"/>`;
 for(let i=0;i<7;i++)s+=`<path d="M0 ${1320+i*90}Q540 ${1300+i*90+R(i)*30} 1080 ${1320+i*90}" stroke="#a2542f" stroke-width="4" fill="none" opacity=".6"/>`;
 // mug + steam
 s+=`<g transform="translate(905 1250)"><rect x="-44" y="-96" width="88" height="96" rx="14" fill="${ok?'#ffffff':'#f2efe6'}"/><path d="M44 -74Q80 -60 44 -26" stroke="${ok?'#ffffff':'#f2efe6'}" stroke-width="12" fill="none"/><text y="-36" text-anchor="middle" style="font:900 34px 'Inter Display'" fill="#e5432d">♥</text>
  ${[0,1,2].map(i=>`<path class="fbsm" data-i="${i}" d="M${-20+i*20} -110q-14 -30 0 -60q14 -30 0 -60" stroke="#fff" stroke-width="7" fill="none" opacity=".5" stroke-linecap="round"/>`).join('')}</g>`;
 return s};
window.FBMUM=()=>{const sk='#f1c7a8';return `<path d="M-160 210Q-150 70 -60 52H60Q150 70 160 210Z" fill="#7a2e5a"/><path d="M-40 52L0 120L40 52" fill="#f6e7ef"/>
 <rect x="-26" y="10" width="52" height="50" fill="${sk}"/>
 <path d="M-100 -40Q-110 -150 0 -158Q110 -150 100 -40Q104 30 80 46H-80Q-104 30 -100 -40Z" fill="#cfd3dc"/>
 <circle cx="0" cy="-40" r="80" fill="${sk}"/><circle cx="-80" cy="-24" r="9" fill="#fff" stroke="#d8d8e8" stroke-width="3"/><circle cx="80" cy="-24" r="9" fill="#fff" stroke="#d8d8e8" stroke-width="3"/>
 <path d="M-86 -70Q-60 -140 10 -130Q70 -126 90 -70Q60 -104 20 -100Q-30 -112 -86 -70Z" fill="#e3e6ee"/>
 <g class="fbM" transform="translate(0 -40) scale(.78)">${PJFACE('#9aa0ad',sk,'#b0405a')}<g fill="none" stroke="#5a2a4a" stroke-width="6"><circle cx="-34" cy="-6" r="32"/><circle cx="34" cy="-6" r="32"/><path d="M-2 -8H2"/></g></g>`};
window.FBLAP=u=>`<defs><clipPath id="${u}sc"><rect x="192" y="918" width="326" height="284" rx="10"/></clipPath></defs>
 <path d="M140 1236H570L548 1270H162Z" fill="#9aa3b0"/><rect x="172" y="896" width="366" height="330" rx="22" fill="#2a2d36"/>
 <g clip-path="url(#${u}sc)"><rect x="192" y="918" width="326" height="284" fill="#cdb8e6"/><rect x="380" y="950" width="90" height="70" rx="6" fill="#f6efe2" stroke="#8a6a3a" stroke-width="8"/><path d="M392 1008L418 978L440 998L458 984V1008Z" fill="#7bb37b"/>
  <rect x="210" y="1110" width="60" height="92" rx="8" fill="#e9d6f5"/><g class="fbMw" transform="translate(355 1110) scale(.62)">${FBMUM()}</g></g>
 <rect x="206" y="1158" width="96" height="34" rx="17" fill="rgba(0,0,0,.5)"/><text x="254" y="1182" text-anchor="middle" style="font:700 20px Inter,var(--emoji)" fill="#fff">Mum 💜</text>
 <circle cx="355" cy="906" r="4" fill="#6ee07a"/>`;
window.FBYOU=()=>{const sk='#f3c9a4';return `<path d="M-180 0V-210Q-176 -300 -60 -318H60Q176 -300 180 -210V0Z" fill="#3c8a4e"/><path d="M-60 -318L0 -220L60 -318" fill="#fff"/><path d="M0 -220V0" stroke="#2c6a3a" stroke-width="8"/>
 ${[-160,-110,-60].map(y=>`<circle cx="18" cy="${y}" r="9" fill="#e8c34a"/>`).join('')}
 <rect x="-30" y="-360" width="60" height="50" fill="${sk}"/><circle cx="-96" cy="-440" r="18" fill="${sk}"/><circle cx="96" cy="-440" r="18" fill="${sk}"/>
 <circle cx="0" cy="-440" r="96" fill="${sk}"/>
 <path d="M-92 -470Q-100 -560 -20 -580Q30 -640 80 -590Q120 -560 96 -470Q70 -530 10 -520Q-50 -530 -92 -470Z" fill="#f2c14e"/><path d="M-10 -580Q40 -650 100 -610Q60 -600 40 -560Z" fill="#e8ad2e"/>
 <g class="fbY" transform="translate(0 -430)">${PJFACE('#c9902a',sk,'#a33a2a')}<g fill="none" stroke="#2a2a3a" stroke-width="6"><circle cx="-34" cy="-6" r="33"/><circle cx="34" cy="-6" r="33"/><path d="M-1 -8H1M-67 -10L-94 -18M67 -10L94 -18"/></g></g>
 <path class="fbsw" d="M96 -520Q110 -496 96 -484Q82 -496 96 -520Z" fill="#9fd6ff"/>`};
window.FBCAKE=txt=>`<ellipse cx="0" cy="6" rx="200" ry="26" fill="#000" opacity=".2"/><ellipse cx="0" cy="0" rx="190" ry="24" fill="#f4f4f8"/>
 <rect x="-150" y="-150" width="300" height="150" rx="16" fill="#fffaf2"/><path d="M-150 -150H150V-118Q130 -96 112 -120Q92 -86 72 -118Q50 -92 28 -120Q6 -86 -18 -118Q-40 -92 -62 -120Q-84 -86 -104 -120Q-124 -96 -150 -116Z" fill="#ff8fb8"/>
 <text y="-36" text-anchor="middle" style="font:700 52px 'Comic Relief','Comic Neue',cursive,var(--emoji)" fill="#d6283c">${txt}</text>
 <rect x="-96" y="-246" width="192" height="100" rx="14" fill="#ffd1e2"/><path d="M-96 -246H96V-222Q76 -206 60 -224Q40 -200 20 -224Q0 -200 -20 -224Q-40 -200 -60 -224Q-76 -206 -96 -222Z" fill="#fff"/>
 ${[-50,0,50].map((x,i)=>`<rect x="${x-7}" y="-306" width="14" height="62" rx="5" fill="${['#4aa8ff','#ffd23f','#5fd38a'][i]}"/><g class="fbfl" data-i="${i}" transform="translate(${x} -312)"><path d="M0 -36Q16 -14 0 0Q-16 -14 0 -36Z" fill="#ffb020"/><path d="M0 -20Q7 -9 0 -2Q-7 -9 0 -20Z" fill="#fff3a0"/></g>`).join('')}`;
window.FBALM=u=>{let s=`<rect width="1080" height="1920" fill="#14213d"/>`;for(let i=0;i<60;i++)s+=`<circle class="fbst" data-i="${i}" cx="${R(i)*1080}" cy="${R(i+70)*1920}" r="${1.5+R(i+5)*2.5}" fill="#c9d6ff" opacity=".5"/>`;
 s+=`<g transform="translate(540 960) rotate(-2)"><path d="M-400 -430Q-380 -446 -300 -440L380 -436Q404 -420 398 -300L404 380Q392 404 300 398L-380 404Q-404 392 -398 300Z" fill="#000" opacity=".3" transform="translate(12 16)"/>
  <path d="M-400 -430Q-380 -446 -300 -440L380 -436Q404 -420 398 -300L404 380Q392 404 300 398L-380 404Q-404 392 -398 300Z" fill="#f1e2bf" stroke="#b58a4a" stroke-width="6"/>
  <text y="-350" text-anchor="middle" style="font:700 30px 'JetBrains Mono'" fill="#8a5a2a" letter-spacing="8">SWEDEN · ALMANAC</text>
  <text y="-276" text-anchor="middle" style="font:900 78px 'Inter Display'" fill="#2a1a0c" letter-spacing="2">FEBRUARY 1712</text>
  <path d="M-330 -244H330" stroke="#8a5a2a" stroke-width="4"/>`;
 const x0=-315,y0=-150,cw=105,ch=96;
 ['M','T','W','T','F','S','S'].forEach((d,i)=>s+=`<text x="${x0+i*cw}" y="${y0-50}" text-anchor="middle" style="font:800 28px 'JetBrains Mono'" fill="#8a5a2a">${d}</text>`);
 for(let d=1;d<=30;d++){const i=(d-1)%7,j=((d-1)/7)|0,x=x0+i*cw,y=y0+j*ch,hot=d>=29;
  s+=`<g class="${hot?'fbc'+d:''}" ${hot?'opacity="0"':''} transform="translate(${x} ${y})"><g><rect x="-46" y="-58" width="92" height="82" rx="10" fill="${hot?'#ffe9a8':'rgba(138,90,42,.08)'}"/><text y="4" text-anchor="middle" style="font:800 46px 'Inter Display'" fill="${d==30?'#d6283c':'#2a1a0c'}">${d}</text></g></g>`}
 const cx=x0+cw,cy=y0+4*ch-16;
 s+=`<path class="fbcir" d="M${cx-62} ${cy}Q${cx-60} ${cy-62} ${cx+4} ${cy-60}Q${cx+66} ${cy-54} ${cx+62} ${cy+4}Q${cx+56} ${cy+56} ${cx-4} ${cy+54}Q${cx-70} ${cy+50} ${cx-58} ${cy-20}" stroke="#d6283c" stroke-width="9" fill="none" stroke-linecap="round" stroke-dasharray="480" stroke-dashoffset="480"/>`;
 [['1700','skipped ✓','#2f7a4a'],['1704','oops ✗','#d6283c'],['1708','oops ✗','#d6283c'],['1712','+1 day','#1e4fd6']].forEach((q,i)=>s+=`<g class="fbch" data-i="${i}" opacity="0" transform="translate(${-270+i*180} 300)"><g><rect x="-82" y="-50" width="164" height="96" rx="16" fill="#fffdf6" stroke="${q[2]}" stroke-width="5"/><text y="-10" text-anchor="middle" style="font:900 36px 'Inter Display'" fill="#2a1a0c">${q[0]}</text><text y="28" text-anchor="middle" style="font:800 25px Inter,var(--emoji)" fill="${q[2]}">${q[1]}</text></g></g>`);
 return s+'</g>'};
})();
