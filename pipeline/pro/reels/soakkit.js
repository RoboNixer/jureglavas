// SOAKKIT (2026-12-25 22:00 REMINDER FOR TOMORROW 'Leave the roasting tin to soak tonight... and by New Year's Eve, it's a pond.'):
// drawings for reel.html kind `soak` and theme `lilypad` (lily-pad green caption strips + pond-yellow highlight, stamp = a green enamel tag).
// SKKITCH(u,{day}) = YOUR KITCHEN SINK seen straight on (world 1080x1920): coral-pink metro-tile wall, a sash window above the sink (x 300..780,
//   y 360..800) = NIGHT: navy sky, snowy roofs with lit windows and FIREWORKS (.skfw bursts, data-i) for New Year's Eve | DAY: pale winter sky, snowy roofs,
//   drifting clouds (.skcl). Herb pots on the sill (y 800), a wall clock (.skhd minute hand) at x 170 y 460, a tea-towel rail, a brass swan-neck tap at x 540,
//   oak worktop (y 1060..1110) with the SINK (x 250..830), navy cabinet doors below (y 1110..1920), a striped tea towel (.sktw sways).
// SKPOND() = the ROASTING TIN in the sink turned into a POND (front layer): green water with ripples (.skrp), lily pads, a pink lily, bulrushes + reeds
//   swaying (.skrd), algae dripping over the rim, a FROG on the big pad (.skfr: throat pulse .skth, blink .vey, hop), a yellow rubber DUCK circling (.skdk),
//   a DRAGONFLY (.skdf) zig-zagging, a 'MUM' masking-tape label on the tin.
// SKCLEAN() = same sink in daylight: empty shiny sink with soap bubbles (.skbb), the SHINY TIN upright on a drying rack (glints .skgl, 'MUM' label), and the
//   FROG on the windowsill in a tiny gold paper crown (callback, .skfr2).
(function(){
 const ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
 const frog=(cls,s=1,crown=0)=>`<g class="${cls}"><g transform="scale(${s})">
  <ellipse cx="0" cy="6" rx="78" ry="16" fill="#000" opacity=".18"/>
  <path d="M-70 0Q-80 -40 -52 -62Q0 -86 52 -62Q80 -40 70 0Q40 14 0 12Q-40 14 -70 0Z" fill="#5fb84a"/>
  <path d="M-46 -8Q0 8 46 -8Q30 4 0 6Q-30 4 -46 -8Z" fill="#cfe9a0"/>
  <ellipse class="skth" cx="0" cy="-14" rx="30" ry="14" fill="#e6f5b8" style="transform-box:fill-box;transform-origin:center"/>
  <path d="M-80 2Q-96 -6 -92 -22Q-74 -18 -62 -6Z" fill="#4a9a3a"/><path d="M80 2Q96 -6 92 -22Q74 -18 62 -6Z" fill="#4a9a3a"/>
  ${[-1,1].map(k=>`<g transform="translate(${k*32} -70)"><circle r="24" fill="#5fb84a"/><circle r="16" fill="#fff"/><g class="vey" style="transform-box:fill-box;transform-origin:center"><circle r="10" cx="${k*2}" cy="2" fill="#1a1a1a"/><circle r="3.5" cx="${k*2+4}" cy="-2" fill="#fff"/></g></g>`).join('')}
  ${ln('M-26 -30Q0 -18 26 -30','#2e6a26',5)}
  <ellipse cx="-44" cy="-34" rx="9" ry="5" fill="#ff8a9a" opacity=".55"/><ellipse cx="44" cy="-34" rx="9" ry="5" fill="#ff8a9a" opacity=".55"/>
  ${crown?`<g transform="translate(0 -96)"><path d="M-34 0L-34 -26L-17 -10L0 -32L17 -10L34 -26L34 0Z" fill="#ffd23f" stroke="#c99a10" stroke-width="3"/></g>`:''}
 </g></g>`;
 const duck=s=>`<g class="skdk"><g transform="scale(${s})"><ellipse cx="0" cy="22" rx="58" ry="10" fill="#0a3a20" opacity=".3"/><path d="M-50 10Q-56 -26 -10 -22Q30 -20 50 -2Q46 22 0 24Q-40 24 -50 10Z" fill="#ffd23f"/><path d="M-44 -6Q-62 -14 -58 -30Q-44 -22 -36 -12Z" fill="#f2b81a"/>
  <circle cx="22" cy="-40" r="26" fill="#ffd23f"/><path d="M44 -42Q66 -40 66 -32Q60 -26 44 -30Z" fill="#ff7a1a"/><circle cx="30" cy="-46" r="5" fill="#1a1a1a"/><circle cx="32" cy="-48" r="1.8" fill="#fff"/>
  <path d="M-18 -8Q4 -2 18 -14" stroke="#e2a010" stroke-width="5" fill="none" stroke-linecap="round"/></g></g>`;
 window.SKKITCH=(u,o={})=>{const day=o.day;
  const tiles=[...Array(15)].map((_,r)=>[...Array(10)].map((_,c)=>`<rect x="${-40+c*120+(r%2)*60}" y="${r*74}" width="116" height="70" rx="8" fill="${(r*3+c)%7==0?'#ee9484':'#f4a596'}"/>`).join('')).join('');
  const sky=day?`<rect x="300" y="360" width="480" height="440" fill="#bfe2ff"/><g class="skcl"><ellipse cx="420" cy="430" rx="70" ry="22" fill="#fff" opacity=".9"/><ellipse cx="640" cy="470" rx="90" ry="26" fill="#fff" opacity=".8"/></g><circle cx="700" cy="420" r="34" fill="#fff6c8"/>`
   :`<rect x="300" y="360" width="480" height="440" fill="#13194a"/>${[[340,400],[470,380],[740,410],[610,392],[400,470],[700,500]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="2.5" fill="#fff"/>`).join('')}
    <g class="skfwg">${[[430,470,'#ff5aa8'],[640,440,'#ffd23f'],[560,540,'#5ae0ff']].map(([x,y,c],i)=>`<g class="skfw" data-i="${i}" transform="translate(${x} ${y})">${[...Array(12)].map((_,k)=>{const a=k*Math.PI/6;return `<line x1="${(Math.cos(a)*14).toFixed(1)}" y1="${(Math.sin(a)*14).toFixed(1)}" x2="${(Math.cos(a)*52).toFixed(1)}" y2="${(Math.sin(a)*52).toFixed(1)}" stroke="${c}" stroke-width="6" stroke-linecap="round"/>`}).join('')}<circle r="8" fill="#fff"/></g>`).join('')}</g>`;
  const roofs=`<path d="M300 690L360 640L410 670L470 620L540 662L600 630L660 668L720 628L780 660V800H300Z" fill="${day?'#7a8aa8':'#0c1030'}"/>${ln('M300 690L360 640L410 670L470 620L540 662L600 630L660 668L720 628L780 660','#fff',10)}
   ${[[340,710],[430,720],[520,700],[610,716],[700,706]].map(([x,y],i)=>`<rect class="skwn" data-i="${i}" x="${x}" y="${y}" width="24" height="28" fill="${day?'#dfe8f4':'#ffd27a'}"/>`).join('')}`;
  const win=`${sky}${roofs}<rect x="292" y="352" width="496" height="456" fill="none" stroke="#fffaf2" stroke-width="20" rx="6"/>${ln('M540 360V800','#fffaf2',14)}${ln('M300 584H780','#fffaf2',14)}
   <path d="M270 340H810" stroke="#2b3a6a" stroke-width="12" stroke-linecap="round"/>
   <path d="M282 346Q300 520 290 820L330 820Q312 560 318 346Z" fill="#7ac0a0"/><path d="M798 346Q780 520 790 820L750 820Q768 560 762 346Z" fill="#7ac0a0"/>
   <rect x="270" y="800" width="540" height="30" rx="8" fill="#fffaf2"/>`;
  const pots=[[360,'#d8704a'],[720,'#4a7ad8']].map(([x,c])=>`<g transform="translate(${x} 800)"><path d="M-30 -50H30L22 0H-22Z" fill="${c}"/>${[-18,-6,6,18].map((k,i)=>`<ellipse cx="${k}" cy="${-66-i%2*12}" rx="10" ry="20" fill="#3a9a4a" transform="rotate(${k*1.4} ${k} -60)"/>`).join('')}</g>`).join('');
  const clock=`<g transform="translate(180 470)"><circle r="66" fill="#fffaf2" stroke="#2b3a6a" stroke-width="10"/>${[...Array(12)].map((_,i)=>{const a=i*Math.PI/6;return `<circle cx="${(Math.cos(a)*48).toFixed(1)}" cy="${(Math.sin(a)*48).toFixed(1)}" r="4" fill="#2b3a6a"/>`}).join('')}<path d="M0 0L${day?'0 -36':'-6 -38'}" stroke="#2b3a6a" stroke-width="8" stroke-linecap="round"/><path class="skhd" d="M0 0L0 -50" stroke="#e8245e" stroke-width="5" stroke-linecap="round"/><circle r="6" fill="#2b3a6a"/></g>`;
  const rail=`<g transform="translate(890 520)"><rect x="-6" y="-120" width="12" height="190" rx="6" fill="#c99a40"/>${[0,1,2].map(i=>`<circle cx="0" cy="${-100+i*70}" r="14" fill="#c99a40"/>`).join('')}${[[-30,-60,'#e8245e'],[34,10,'#ffd23f']].map(([x,y,c])=>`<g transform="translate(${x} ${y})"><rect x="-22" y="-26" width="44" height="52" rx="8" fill="${c}"/><rect x="-14" y="-40" width="28" height="18" rx="5" fill="#fffaf2"/></g>`).join('')}</g>`;
  const tap=`<g transform="translate(540 0)"><rect x="-26" y="1010" width="52" height="56" rx="10" fill="#c99a40"/>${ln('M0 1020V880Q0 830 50 830Q96 830 96 880V920','#d8aa48',26)}<rect x="80" y="914" width="32" height="20" rx="6" fill="#b38630"/>
   <g transform="translate(-70 1030)"><rect x="-14" y="-30" width="28" height="40" rx="8" fill="#d8aa48"/><rect x="-30" y="-44" width="60" height="16" rx="8" fill="#e8c068"/></g><g transform="translate(70 1030)"><rect x="-14" y="-30" width="28" height="40" rx="8" fill="#d8aa48"/><rect x="-30" y="-44" width="60" height="16" rx="8" fill="#e8c068"/></g></g>`;
  const top=`<rect x="-40" y="1060" width="1160" height="56" fill="#c8894a"/><rect x="-40" y="1060" width="1160" height="12" fill="#e0a868"/>${[90,330,610,880].map(x=>ln(`M${x} 1076Q${x+60} 1084 ${x+130} 1078`,'#a8703a',3)).join('')}
   <path d="M250 1062H830L812 1100H268Z" fill="#9aa4b2"/><path d="M262 1066H818" stroke="#e6ecf2" stroke-width="6"/>`;
  const cabs=`<rect x="-40" y="1116" width="1160" height="820" fill="#20305e"/>${[[-20,1140,360],[360,1140,360],[740,1140,360]].map(([x,y,w])=>`<rect x="${x+14}" y="${y}" width="${w-28}" height="760" rx="14" fill="#263a72" stroke="#16224a" stroke-width="6"/><rect x="${x+54}" y="${y+40}" width="${w-108}" height="680" rx="10" fill="none" stroke="#31478a" stroke-width="6"/><rect x="${x+w/2-50}" y="${y+60}" width="100" height="14" rx="7" fill="#c99a40"/>`).join('')}
   <g class="sktw" style="transform-origin:420px 1150px"><rect x="370" y="1130" width="100" height="40" rx="10" fill="#c99a40"/><path d="M372 1150H468L476 1420Q420 1436 364 1420Z" fill="#fffaf2"/>${[1190,1250,1310,1370].map(y=>`<rect x="368" y="${y}" width="104" height="18" fill="#e8245e" opacity=".85"/>`).join('')}</g>`;
  return `<defs><radialGradient id="${u}lg" cx=".5" cy=".3" r=".7"><stop offset="0" stop-color="${day?'#fff6e8':'#ffd8a8'}" stop-opacity=".55"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient></defs>
   ${tiles}${win}${pots}${clock}${rail}${tap}${top}${cabs}<rect width="1080" height="1920" fill="url(#${u}lg)"/>${day?'':'<rect width="1080" height="1920" fill="#0a1040" opacity=".22"/>'}`};
 window.SKPOND=()=>`<g>
  <path d="M232 1000Q232 960 300 956H780Q848 960 848 1000L836 1092Q540 1120 244 1092Z" fill="#5a6470"/>
  <path d="M244 990Q244 966 300 964H780Q836 966 836 990L826 1040Q540 1062 254 1040Z" fill="#8a96a2"/>
  <path d="M262 1000Q262 980 310 978H770Q818 980 818 1000L810 1034Q540 1052 270 1034Z" fill="#2f7a4a"/>
  <path d="M270 1010Q540 1040 810 1010L810 1030Q540 1050 270 1030Z" fill="#245e38" opacity=".7"/>
  ${[[400,1010,1],[650,1016,1.3],[520,1004,.8]].map(([x,y,s],i)=>`<ellipse class="skrp" data-i="${i}" cx="${x}" cy="${y}" rx="${34*s}" ry="${7*s}" fill="none" stroke="#bfe8c8" stroke-width="3" style="transform-box:fill-box;transform-origin:center"/>`).join('')}
  ${[[300,1068],[420,1080],[660,1082],[780,1066]].map(([x,y],i)=>`<path d="M${x} ${y-30}Q${x+6} ${y} ${x-2} ${y+30+i*8}" stroke="#3a9a4a" stroke-width="12" fill="none" stroke-linecap="round" opacity=".9"/>`).join('')}
  <g class="skrd" data-i="0" style="transform-origin:320px 1010px">${ln('M320 1010Q316 860 330 760','#3a8a3a',8)}<rect x="318" y="752" width="26" height="84" rx="13" fill="#7a4a2a" transform="rotate(4 330 790)"/></g>
  <g class="skrd" data-i="1" style="transform-origin:352px 1012px">${ln('M352 1012Q360 900 346 820','#3a8a3a',7)}<rect x="334" y="812" width="22" height="70" rx="11" fill="#6a3e22"/></g>
  <g class="skrd" data-i="2" style="transform-origin:770px 1012px">${ln('M770 1012Q776 880 760 790','#3a8a3a',8)}<rect x="746" y="782" width="26" height="86" rx="13" fill="#7a4a2a" transform="rotate(-5 760 820)"/></g>
  ${[[290,1004,-20],[300,1006,10],[790,1004,18],[800,1008,-8]].map(([x,y,r],i)=>`<g class="skrd" data-i="${i+3}" style="transform-origin:${x}px ${y}px"><path d="M${x} ${y}Q${x+r} ${y-90} ${x+r*2} ${y-160}" stroke="#5aba5a" stroke-width="7" fill="none" stroke-linecap="round"/></g>`).join('')}
  <ellipse cx="640" cy="1008" rx="96" ry="22" fill="#4aa84a"/><path d="M640 1008L736 1004L720 996Z" fill="#2f7a4a"/>
  <ellipse cx="440" cy="1022" rx="60" ry="13" fill="#4aa84a"/><path d="M440 1022L500 1018L488 1012Z" fill="#2f7a4a"/>
  <g transform="translate(450 1012)">${[0,1,2,3,4].map(k=>`<ellipse cx="0" cy="-12" rx="9" ry="20" fill="#ff8ab8" transform="rotate(${-60+k*30})"/>`).join('')}<circle r="8" fill="#ffd23f"/></g>
  <g class="skfrW" transform="translate(640 1004)">${frog('skfr',.95)}</g>
  <g class="skdkW">${duck(.7)}</g>
  <g class="skdf"><ellipse cx="0" cy="0" rx="30" ry="5" fill="#3ac8d8"/><ellipse cx="-6" cy="-10" rx="22" ry="7" fill="#dff8ff" opacity=".8" class="skwg"/><ellipse cx="-6" cy="10" rx="22" ry="7" fill="#dff8ff" opacity=".8" class="skwg"/><circle cx="30" cy="0" r="7" fill="#1a8a9a"/></g>
  <g transform="translate(540 1076) rotate(-2)"><rect x="-70" y="-22" width="140" height="44" rx="4" fill="#f2e6b8"/><text x="0" y="12" text-anchor="middle" font-family="Comic Relief,Comic Sans MS,cursive" font-weight="700" font-size="30" fill="#2b3a6a">MUM ♥</text></g>
 </g>`;
 window.SKCLEAN=()=>`<g>
  <path d="M262 1062H818" stroke="#e6ecf2" stroke-width="6"/>
  <g class="skbbG">${[...Array(12)].map((_,i)=>`<circle class="skbb" data-i="${i}" r="${8+(i%4)*5}" fill="#ffffff" fill-opacity=".35" stroke="#fff" stroke-width="3"/>`).join('')}</g>
  <g transform="translate(340 1060)"><rect x="-90" y="-10" width="180" height="12" rx="6" fill="#c99a40"/>${[-70,-40,-10,20,50,80].map(x=>`<rect x="${x-4}" y="-130" width="8" height="128" rx="4" fill="#c99a40"/>`).join('')}
   <g transform="translate(0 -12) rotate(-10)"><path d="M-80 0Q-86 -160 -60 -190H60Q86 -160 80 0Z" fill="#cfd8e2"/><path d="M-62 -10Q-66 -150 -46 -176H46Q66 -150 62 -10Z" fill="#eef4fa"/>
    <path class="skgl" d="M-40 -150L-20 -40" stroke="#fff" stroke-width="12" stroke-linecap="round"/><path class="skgl" d="M10 -160L22 -100" stroke="#fff" stroke-width="8" stroke-linecap="round"/>
    <g transform="translate(0 -70) rotate(4)"><rect x="-54" y="-18" width="108" height="36" rx="4" fill="#f2e6b8"/><text x="0" y="10" text-anchor="middle" font-family="Comic Relief,Comic Sans MS,cursive" font-weight="700" font-size="24" fill="#2b3a6a">MUM ♥</text></g></g></g>
  <g class="skspk">${[[200,880],[300,920],[240,960]].map(([x,y],i)=>`<path class="sksp" data-i="${i}" d="M${x} ${y-16}L${x+4} ${y-4}L${x+16} ${y}L${x+4} ${y+4}L${x} ${y+16}L${x-4} ${y+4}L${x-16} ${y}L${x-4} ${y-4}Z" fill="#fff" style="transform-box:fill-box;transform-origin:center"/>`).join('')}</g>
  <g class="skfrW2" transform="translate(470 796)">${frog('skfr2',.6,1)}</g>
 </g>`;
})();
