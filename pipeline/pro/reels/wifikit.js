// WIFIKIT (2026-12-27 16:00 CHAT STORY 'Say "next weekend" to Gran's Wi-Fi... and she's on the neighbour's. Up a ladder.'): drawings for reel.html kind `wifi`
// WFGARD(u,{ok}) = GRAN'S SNOWY BACK GARDEN ON A SATURDAY AFTERNOON (world 1080x1920): peach-to-lilac winter sky with a low sun + drifting clouds (.wfcl),
//   distant roofs with smoking chimneys (.wfsm), the NEIGHBOUR'S yellow-render house on the right (x 560..1080): upstairs window with a ROUTER on the sill whose
//   lights blink (.wfrl) + Wi-Fi arcs that pulse (.wfwa), downstairs window where MR HORVAT (bald, grey moustache, mug) watches deadpan (.wfhv, PJFACE moods
//   on '.wfH'); GRAN'S OWN back door on the left (x 30..300, warm hallway light, wreath, WELCOME mat), a wooden fence with snow caps (top y 1150), a bird
//   table with a hopping robin (.wfrb), a garden gnome in a bobble hat, snowy lawn with footprints, falling snow (.wfsn). ok=1 = sunny, the ladder FOLDED
//   against the fence (WFLADDER folded), Mr Horvat waves (no mug).
// WFLADDER(x,top,{folded}) aluminium stepladder, feet at y 1640 (open) or leaning folded against the fence.
// WFGRAN(u,{ok}) = GRAN full body (lilac curls GRANH, red glasses, plum quilted coat, mint scarf, pink fluffy slippers). ok=0: both arms UP holding a tablet
//   over her head toward the neighbour's router (WFTAB with 1 flickering bar .wfbar); ok=1: in her doorway, one hand waving, the tablet in the other showing
//   FULL BARS + your face on a video call. Origin = shoulders (0,0), feet ~ y 452, head 0,-118. Moods on '.wfG'.
// WFTAB(full) = a tablet with Wi-Fi bars and a tiny video-call face. WFPIC(o) = photo bubble (PICS.wfgran): Gran's selfie from the top of the ladder.
// Reuse for any garden / neighbour / 'Gran did it herself' / Wi-Fi / tech-support-for-family story.
(function(){const K='#1e1a24',ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
 const g=(m,c)=>`<g class="md" data-m="${m}">${c}</g>`;
 const rn=i=>{const x=Math.sin(i*91.7+5.3)*43758.5453;return x-Math.floor(x)};
 window.WFTAB=(full)=>`<g><rect x="-110" y="-80" width="220" height="160" rx="18" fill="#22222c"/><rect x="-96" y="-66" width="192" height="132" rx="10" fill="${full?'#9fd8f8':'#3a3f52'}"/>
  ${full?`<circle cx="0" cy="-6" r="34" fill="#c48a66"/><path d="M-34 -14Q-30 -50 0 -50Q30 -50 34 -14Q20 -36 0 -36Q-20 -36 -34 -14Z" fill="#2a1a14"/><circle cx="-12" cy="-8" r="5" fill="#1e1a24"/><circle cx="12" cy="-8" r="5" fill="#1e1a24"/>${ln('M-12 10Q0 20 12 10','#7a2a20',5)}<path d="M-50 66Q-46 30 0 30Q46 30 50 66Z" fill="#2a8a6a"/>`
   :`<circle cx="0" cy="0" r="26" fill="none" stroke="#8a90a8" stroke-width="8" stroke-dasharray="40 30" class="wfspin"/><text x="0" y="52" text-anchor="middle" font-family="Inter" font-weight="800" font-size="16" fill="#c8cce0">Connecting…</text>`}
  <g transform="translate(66 -52)">${[0,1,2,3].map(i=>`<rect class="${full?'':'wfbar'}" data-i="${i}" x="${i*9-14}" y="${-i*6}" width="6" height="${8+i*6}" rx="2" fill="${full||i==0?'#2ecc71':'#6a7088'}"/>`).join('')}</g></g>`;
 const wave=(x,y)=>`<g class="wfwa" transform="translate(${x} ${y})">${[0,1,2].map(i=>`<path data-i="${i}" d="M${-30-i*26} ${-14-i*18}Q0 ${-44-i*30} ${30+i*26} ${-14-i*18}" stroke="#7ad8ff" stroke-width="10" fill="none" stroke-linecap="round"/>`).join('')}</g>`;
 window.WFLADDER=(x,top,o={})=>{if(o.folded){return `<g transform="translate(${x} 1640) rotate(-8)">${ln('M-26 0L-26 -560M26 0L26 -560','#c3cad6',20)}${[...Array(5)].map((_,i)=>`<rect x="-34" y="${-90-i*100}" width="68" height="14" rx="5" fill="#9aa4b4"/>`).join('')}<rect x="-40" y="-580" width="80" height="24" rx="6" fill="#8a94a8"/></g>`}
  return `<g><ellipse cx="${x}" cy="1646" rx="190" ry="20" fill="#000" opacity=".16"/>${ln(`M${x-130} 1640L${x-70} ${top}M${x+130} 1640L${x+70} ${top}`,'#c3cad6',22)}${ln(`M${x-130} 1640L${x-70} ${top}`,'#eef2f8',8)}
   ${[...Array(4)].map((_,i)=>{const y=top+90+i*105,k=(y-top)/(1640-top),w=70+k*58;return `<rect x="${x-w}" y="${y}" width="${w*2}" height="16" rx="5" fill="#9aa4b4"/>`}).join('')}<rect x="${x-96}" y="${top-12}" width="192" height="26" rx="6" fill="#8a94a8"/>
   <rect x="${x+84}" y="${top+20}" width="34" height="46" rx="6" fill="#ff8a1f"/></g>`};
 window.WFGARD=(u,o={})=>{const ok=o.ok;
  const sky=`<rect width="1080" height="1200" fill="url(#${u}sk)"/><circle cx="300" cy="${ok?380:560}" r="${ok?70:90}" fill="${ok?'#fff7d6':'#ffd9a0'}" opacity=".95"/><circle cx="300" cy="${ok?380:560}" r="170" fill="${ok?'#fff7d6':'#ffb98a'}" opacity=".22"/>
   <g class="wfcl">${[[120,300,1],[620,240,1.3],[420,420,.8]].map(([x,y,s],i)=>`<g data-i="${i}" data-x="${x}" transform="translate(${x} ${y}) scale(${s})"><ellipse rx="110" ry="30" fill="#fff" opacity=".55"/><ellipse cx="-50" cy="-18" rx="60" ry="30" fill="#fff" opacity=".5"/><ellipse cx="40" cy="-24" rx="70" ry="34" fill="#fff" opacity=".5"/></g>`).join('')}</g>`;
  const roofs=`<path d="M0 860L80 800L160 850L240 780L330 830L420 790L520 840V1000H0Z" fill="${ok?'#8aa0c8':'#8a7aa8'}"/><path d="M0 860L80 800L160 850L240 780L330 830L420 790L520 840" stroke="#fff" stroke-width="12" fill="none"/>
   ${[[110,770],[260,750],[440,760]].map(([x,y],i)=>`<rect x="${x}" y="${y}" width="24" height="46" fill="#6a5a88"/><g class="wfsm" data-i="${i}" data-x="${x+12}" data-y="${y-6}">${[0,1,2].map(j=>`<circle data-j="${j}" cx="${x+12}" cy="${y-6}" r="14" fill="#fff" opacity=".5"/>`).join('')}</g>`).join('')}
   ${[[60,900],[200,880],[330,910],[450,890]].map(([x,y])=>`<rect x="${x}" y="${y}" width="30" height="34" fill="#ffd98a"/>`).join('')}`;
  // neighbour's house (right)
  const nb=`<g><rect x="560" y="300" width="560" height="900" fill="${ok?'#f4d78a':'#e8c47a'}"/><path d="M540 310L820 170L1120 310Z" fill="#9a4a3a"/><path d="M540 310L820 170L1120 310" stroke="#fff" stroke-width="20" fill="none"/>
   <rect x="930" y="150" width="50" height="110" fill="#8a3a2a"/><rect x="920" y="140" width="70" height="20" fill="#fff"/>
   <!-- upstairs window + router -->
   <rect x="660" y="400" width="250" height="230" fill="#f6efe0"/><rect x="676" y="416" width="218" height="198" fill="url(#${u}wn)"/><path d="M785 416V614M676 515H894" stroke="#f6efe0" stroke-width="10"/>
   <rect x="640" y="626" width="290" height="24" rx="4" fill="#f6efe0"/><g transform="translate(785 606)"><rect x="-60" y="-22" width="120" height="30" rx="8" fill="#2a2a34"/>${ln('M-40 -22V-62M40 -22V-62','#2a2a34',8)}${[0,1,2,3].map(i=>`<circle class="wfrl" data-i="${i}" cx="${-36+i*24}" cy="-7" r="5" fill="#2ecc71"/>`).join('')}</g>${wave(785,540)}
   <!-- downstairs window + Mr Horvat -->
   <rect x="640" y="780" width="290" height="270" fill="#f6efe0"/><rect x="656" y="796" width="258" height="238" fill="#ffd98a"/><rect x="656" y="796" width="258" height="238" fill="url(#${u}in)"/>
   <rect x="664" y="1000" width="242" height="34" fill="#c97a4a" opacity=".6"/>
   <g class="wfhv" data-ok="${ok?1:0}"><g class="wfH" transform="translate(785 936) scale(.62)">${HORV(ok)}</g></g>
   <path d="M785 796V1034" stroke="#f6efe0" stroke-width="10"/><rect x="620" y="1044" width="330" height="24" rx="4" fill="#f6efe0"/>
   ${ok?'':`<g transform="translate(980 1020)"><rect x="-40" y="-90" width="80" height="90" rx="10" fill="#3a6a4a"/><path d="M-30 -90Q0 -160 30 -90" fill="#2a8a4a"/></g>`}</g>`;
  // Gran's back door (left)
  const door=`<g><rect x="0" y="640" width="330" height="560" fill="#c8b4d8"/>${[...Array(10)].map((_,i)=>`<path d="M0 ${660+i*54}H330" stroke="#b4a0c8" stroke-width="5"/>`).join('')}<rect x="60" y="720" width="220" height="480" fill="#fbe7b8"/><rect x="60" y="720" width="220" height="480" fill="url(#${u}hl)"/>
   <rect x="74" y="736" width="40" height="180" rx="6" fill="#e8c8a0"/><path d="M200 760H260V900H200Z" fill="#e8a84a" opacity=".5"/><rect x="40" y="704" width="260" height="22" fill="#fbf6ec"/>
   <rect x="40" y="704" width="22" height="500" fill="#fbf6ec"/><rect x="278" y="704" width="22" height="500" fill="#fbf6ec"/>
   <g transform="translate(170 680)"><circle r="40" fill="none" stroke="#2a7a4a" stroke-width="18"/><circle cx="-20" cy="-26" r="7" fill="#e8304a"/><circle cx="24" cy="-20" r="7" fill="#e8304a"/><path d="M-14 30L0 44L14 30Z" fill="#e8304a"/></g>
   <rect x="40" y="1196" width="270" height="40" fill="#d8d4dc"/><rect x="80" y="1226" width="180" height="22" rx="4" fill="#7a5a3a"/></g>`;
  const fence=`<g>${[...Array(14)].map((_,i)=>{const x=300+i*58;return `<rect x="${x}" y="1150" width="50" height="230" rx="6" fill="${i%2?'#9a6a42':'#a8764a'}"/><path d="M${x-2} 1158Q${x+25} 1132 ${x+52} 1158Q${x+25} 1170 ${x-2} 1158Z" fill="#fff"/>`}).join('')}<rect x="300" y="1200" width="820" height="18" fill="#7a5232"/><rect x="300" y="1310" width="820" height="18" fill="#7a5232"/></g>`;
  const lawn=`<path d="M0 1236H1080V1920H0Z" fill="${ok?'#f6f9ff':'#eef0fa'}"/><path d="M0 1360Q540 1320 1080 1380V1920H0Z" fill="${ok?'#ffffff':'#f4f4fc'}"/>
   ${[...Array(9)].map((_,i)=>`<ellipse cx="${200+i*42+(i%2)*20}" cy="${1700-i*44}" rx="16" ry="9" fill="#c8cce0" opacity=".7"/>`).join('')}
   <g transform="translate(200 1560)"><rect x="-10" y="-300" width="20" height="300" fill="#7a5232"/><rect x="-90" y="-310" width="180" height="20" rx="4" fill="#9a6a42"/><path d="M-110 -310L0 -380L110 -310Z" fill="#a8463a"/><path d="M-110 -310L0 -380L110 -310" stroke="#fff" stroke-width="10" fill="none"/>
    <g class="wfrb" transform="translate(30 -328)"><ellipse rx="22" ry="17" fill="#7a5a3a"/><circle cx="14" cy="-4" r="12" fill="#e8442a"/><circle cx="20" cy="-14" r="10" fill="#7a5a3a"/><circle cx="23" cy="-16" r="2.5" fill="#1e1a24"/><path d="M29 -14L37 -12L29 -10Z" fill="#e8a83a"/><path d="M-20 -2L-36 -8L-34 4Z" fill="#5a3a2a"/></g></g>
   <g transform="translate(860 1520)"><ellipse cy="10" rx="50" ry="12" fill="#000" opacity=".15"/><path d="M-34 0Q-40 -70 0 -76Q40 -70 34 0Z" fill="#2a6ac8"/><circle cy="-96" r="28" fill="#f2c6a8"/><path d="M-28 -90Q0 -60 28 -90Q20 -50 0 -46Q-20 -50 -28 -90Z" fill="#fff"/><path d="M-30 -110Q0 -200 30 -110Z" fill="#e8304a"/><circle cy="-186" r="12" fill="#fff"/></g>`;
  const snow=`<g class="wfsn">${[...Array(36)].map((_,i)=>`<circle data-i="${i}" cx="${(i*97)%1080}" cy="0" r="${3+(i%3)*1.5}" fill="#fff" opacity=".9"/>`).join('')}</g>`;
  return `<svg viewBox="0 0 1080 1920" width="1080" height="1920"><defs><linearGradient id="${u}sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${ok?'#8cc4f0':'#b49ad8'}"/><stop offset=".6" stop-color="${ok?'#cfe6f8':'#f4b8b0'}"/><stop offset="1" stop-color="${ok?'#fff1d8':'#ffd8a8'}"/></linearGradient>
   <linearGradient id="${u}wn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3a5a"/><stop offset="1" stop-color="#5a4a6a"/></linearGradient><radialGradient id="${u}in" cx=".5" cy=".4" r=".7"><stop offset="0" stop-color="#fff2c8" stop-opacity=".6"/><stop offset="1" stop-color="#c88a4a" stop-opacity=".5"/></radialGradient>
   <radialGradient id="${u}hl" cx=".5" cy=".3" r=".8"><stop offset="0" stop-color="#fff6d8" stop-opacity=".9"/><stop offset="1" stop-color="#e8a84a" stop-opacity=".4"/></radialGradient></defs>
   ${sky}${roofs}${nb}${door}${lawn}${fence}${ok?WFLADDER(420,0,{folded:1}):''}${snow}</svg>`};
 window.HORV=(ok)=>{const sk='#f0c8a8';return `<path d="M-130 260Q-140 60 -60 40H60Q140 60 130 260Z" fill="#3a5a8a"/><path d="M-40 40L0 110L40 40Z" fill="#f6efe0"/>
  ${ok?`${ln('M110 80Q190 -20 150 -140','#3a5a8a',44)}<circle cx="150" cy="-150" r="26" fill="${sk}"/>`:`${ln('M-110 80Q-40 160 40 150','#3a5a8a',44)}<g transform="translate(60 140)"><path d="M-30 -50H30V10Q0 22 -30 10Z" fill="#e8f0f8" stroke="#9aa4b4" stroke-width="4"/><path d="M30 -38Q50 -38 48 -16Q46 -4 28 -6" stroke="#9aa4b4" stroke-width="7" fill="none"/></g>`}
  <g class="vhd" transform="translate(0 -90)"><circle cx="-80" cy="4" r="16" fill="${sk}"/><circle cx="80" cy="4" r="16" fill="${sk}"/><path d="M-78 -14Q-80 -92 0 -94Q80 -92 78 -14Q80 84 0 90Q-80 84 -78 -14Z" fill="${sk}"/>
   <path d="M-82 10Q-92 -40 -70 -64M82 10Q92 -40 70 -64" stroke="#c8c8d0" stroke-width="24" fill="none" stroke-linecap="round"/>${window.PJFACE?PJFACE('#9a9aa2',sk,'#8a3a3a'):''}
   <path d="M-56 36Q-28 18 0 28Q28 18 56 36Q34 54 0 46Q-34 54 -56 36Z" fill="#8a8a94"/></g>`};
 const coat=(u)=>`<pattern id="${u}gc" width="44" height="44" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="44" height="44" fill="#7a2a6a"/><path d="M0 22H44M22 0V44" stroke="#5e1a52" stroke-width="4"/></pattern>`;
 window.WFGRAN=(u,o={})=>{const ok=o.ok,sk='#f2c6a8';
  const body=PJBODY(u+'gc',ok?{sk,nk:'#e2ad8e',sl:'#ff8fbf',la:'M-100 44Q-150 140 -96 180',lh:[-96,182,6],ra:'M100 44Q180 -20 150 -150',rh:[150,-152,-4]}
   :{sk,nk:'#e2ad8e',sl:'#ff8fbf',la:'M-100 44Q-150 -80 -70 -250',lh:[-70,-252,6],ra:'M100 44Q150 -80 70 -250',rh:[70,-252,-6]});
  const tab=ok?`<g transform="translate(-96 200) rotate(-8) scale(.8)">${WFTAB(1)}</g>`:`<g class="wftb" transform="translate(0 -330) rotate(-4) scale(.9)">${WFTAB(0)}</g>`;
  const scarf=`<path d="M-70 -18Q0 30 70 -18L76 20Q0 60 -76 20Z" fill="#3ec8a8"/><path d="M40 20L56 160L82 156L64 18Z" fill="#3ec8a8"/>${[0,1,2].map(i=>ln(`M${46+i*8} 160V180`,'#3ec8a8',6)).join('')}`;
  return `<defs>${coat(u)}</defs>${body}${scarf}<g class="vhd wfgh" transform="translate(0 -118)">${GRANH(false)}</g>${tab}`};
 window.WFPIC=(o={})=>`<svg viewBox="0 0 530 390" width="530" height="390" style="position:absolute;left:0;top:0"><g transform="translate(-260 -330) scale(.7)">${WFGARD('wfp'+(o.ok?1:0),{ok:o.ok})}</g>
  <g transform="translate(-260 -330) scale(.7)">${WFLADDER(540,1180)}<g transform="translate(540 715) scale(1)">${WFGRAN('wfpg',{})}</g></g>
  <text x="510" y="378" text-anchor="end" font-family="Inter" font-weight="800" font-size="20" fill="#fff" stroke="#00000066" stroke-width="4" paint-order="stroke">found some 🙂📶</text></svg>`;
})();
