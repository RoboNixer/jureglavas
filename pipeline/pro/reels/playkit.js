// PLAYKIT (2026-12-26 13:00 WHAT IS MEMOPAI 'Gran's eightieth. You were in charge of booking... so she's at the kids' table in soft play.')
// PLSOFT(u) a bright SOFT-PLAY CAFE (teal jungle wall, bunting, climbing frame with tubes + nets, red spiral slide with kids sliding (.plk), ball pit (.plb), rubber floor tiles)
// PLLUIGI(u,{}) a warm Italian restaurant 'LUIGI'S' inside (oxblood wall, framed pictures, swinging pendant lamps (.pllamp) with light cones, snowy night window, string lights, wood panelling)
// PLFRONT(u) LUIGI'S shopfront AT NIGHT: green striped awning, dark windows with chairs on tables, door with a swinging CLOSED sign (.plcs), chalk A-board 'OPENS MON 10:00', lamp post, moon, snow (.plsn)
// PLTABLE(kind) 'kids' = tiny yellow table with crayons, juice boxes, KIDS MENU, cupcake with one '80' candle | 'proper' = white tablecloth, big 80 cake with flickering candles (.plfl), wine glasses, candles, flowers
// PLPER(o) waist-up seated person built on TBPAL (o.knees = knees poking above a tiny table; o.gran = grey curls + pearls + '80' sash; o.crown = paper crown colour)
(function(){const K='#1b1416';const ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const R=i=>{const x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const BALLC=['#ff4d6d','#ffd23f','#3a86ff','#2ec27e','#ff8a1f','#b46cff'];
window.PLSOFT=(u)=>{let g=`<defs><linearGradient id="${u}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2bb3c0"/><stop offset="1" stop-color="#5fd0c8"/></linearGradient><radialGradient id="${u}s" cx=".5" cy=".3" r=".7"><stop offset="0" stop-color="#fff6c2" stop-opacity=".55"/><stop offset="1" stop-color="#fff6c2" stop-opacity="0"/></radialGradient></defs>`;
 g+=`<rect x="-200" y="-200" width="1480" height="1400" fill="url(#${u}w)"/>`;
 // painted jungle leaves on the wall
 for(let i=0;i<14;i++){const x=-120+i*95,y=200+R(i)*260,rot=-40+R(i+3)*80,c=['#1f8f7a','#25a58a','#178070'][i%3];g+=`<path transform="translate(${x} ${y}) rotate(${rot})" d="M0 0Q60 -90 0 -200Q-60 -90 0 0Z" fill="${c}" opacity=".7"/>`}
 g+=`<rect x="-200" y="-200" width="1480" height="1400" fill="url(#${u}s)"/>`;
 // sun painted on wall
 g+=`<circle cx="190" cy="420" r="80" fill="#ffd23f"/>${[...Array(10)].map((_,i)=>{const a=i*Math.PI/5;return ln(`M${190+Math.cos(a)*100} ${420+Math.sin(a)*100}L${190+Math.cos(a)*135} ${420+Math.sin(a)*135}`,'#ffd23f',12)}).join('')}`;
 // climbing frame
 const tube=(x,y,w,c)=>`<rect x="${x}" y="${y}" width="${w}" height="70" rx="35" fill="${c}"/><rect x="${x+10}" y="${y+10}" width="${w-20}" height="16" rx="8" fill="#fff" opacity=".3"/>`;
 g+=`<g>${[150,420,690,960].map(x=>`<rect x="${x-14}" y="440" width="28" height="660" fill="#e8304a"/>`).join('')}
 ${tube(120,470,380,'#3a86ff')}${tube(560,560,420,'#ffd23f')}${tube(80,740,300,'#2ec27e')}
 <rect x="420" y="680" width="270" height="240" fill="none" stroke="#fff" stroke-width="4" opacity=".0"/>
 ${[...Array(8)].map((_,i)=>ln(`M${430+i*34} 700V930`,'#fff',3,'opacity=".7"')).join('')}${[...Array(7)].map((_,i)=>ln(`M420 ${700+i*34}H690`,'#fff',3,'opacity=".7"')).join('')}
 <rect x="130" y="900" width="840" height="34" rx="10" fill="#ff8a1f"/></g>`;
 // spiral slide from (880,600) down to (760,1060)
 g+=`<path d="M900 560Q1010 700 860 760Q700 820 820 920Q930 1000 760 1080" stroke="#c81e3a" stroke-width="86" fill="none" stroke-linecap="round"/><path d="M900 560Q1010 700 860 760Q700 820 820 920Q930 1000 760 1080" stroke="#ff4d6d" stroke-width="58" fill="none" stroke-linecap="round"/>`;
 // kids on the slide (moved in U along the same path)
 g+=[0,1,2].map(i=>`<g class="plk" data-i="${i}"><circle cy="-46" r="24" fill="${['#e8b898','#8d5a3b','#f2c9a0'][i]}"/><path d="M-22 -40Q-26 -70 0 -74Q26 -70 22 -40" fill="${['#2a1a14','#1b1416','#c8641e'][i]}"/><rect x="-22" y="-22" width="44" height="44" rx="14" fill="${BALLC[i+1]}"/>${ln('M-20 -10L-48 -40M20 -10L48 -40',BALLC[i+1],10)}</g>`).join('');
 // bunting
 g+=ln('M-60 300Q540 380 1140 300','#fff',4);g+=[...Array(13)].map((_,i)=>{const x=-20+i*90,y=300+Math.sin((x+60)/1200*Math.PI)*80*.98;return `<path class="plbt" data-i="${i}" style="transform-origin:${x}px ${y}px" d="M${x-30} ${y}L${x+30} ${y}L${x} ${y+56}Z" fill="${BALLC[i%6]}"/>`}).join('');
 // sign
 g+=`<g transform="translate(300 600) rotate(-4)"><rect x="-150" y="-56" width="300" height="112" rx="26" fill="#ffd23f" stroke="#e8304a" stroke-width="10"/><text y="-6" text-anchor="middle" font-family="Anton" font-size="48" fill="#e8304a">JUNGLE JIM'S</text><text y="38" text-anchor="middle" font-family="Inter" font-weight="800" font-size="26" fill="#1b5a8a">SOFT PLAY · CAFÉ</text></g>`;
 // ball pit
 g+=`<rect x="80" y="980" width="920" height="140" rx="30" fill="#3a86ff"/>`;
 for(let i=0;i<46;i++){const x=110+(i%23)*38+(i>22?18:0),y=990+(i>22?26:0);g+=`<circle class="plb" data-i="${i}" cx="${x}" cy="${y}" r="20" fill="${BALLC[i%6]}"/>`}
 g+=`<rect x="80" y="1020" width="920" height="100" rx="20" fill="#2f6fe0"/>${ln('M110 1040H970','#fff',6,'opacity=".35"')}`;
 // rubber floor
 for(let r=0;r<5;r++)for(let c=0;c<9;c++){const y=1120+r*r*22+r*40,h=40+r*30,w=1480/9;g+=`<rect x="${-200+c*w}" y="${y}" width="${w+1}" height="${h+44}" fill="${BALLC[(r+c)%6]}" opacity=".85"/>`}
 return g};
window.PLLUIGI=(u)=>{let g=`<defs><radialGradient id="${u}c" cx=".5" cy="0" r="1"><stop offset="0" stop-color="#ffd58a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd58a" stop-opacity="0"/></radialGradient></defs><rect x="-200" y="-200" width="1480" height="2320" fill="#6e1a22"/>`;
 for(let i=0;i<16;i++)g+=`<rect x="${-200+i*96}" y="-200" width="48" height="1400" fill="#7d2029" opacity=".6"/>`;
 // snowy night window
 g+=`<rect x="560" y="420" width="360" height="470" rx="10" fill="#14203a"/><circle cx="820" cy="500" r="34" fill="#fff4cf"/>${[0,1,2].map(i=>`<path d="M${580+i*120} 890V${760-i*40}L${640+i*120} ${720-i*40}L${700+i*120} ${760-i*40}V890Z" fill="#26324e"/><rect x="${620+i*120}" y="${790-i*30}" width="22" height="26" fill="#ffd36b"/>`).join('')}<rect x="560" y="860" width="360" height="30" fill="#f3f6ff"/>`;
 g+=`<g class="plsn">${[...Array(18)].map((_,i)=>`<circle data-i="${i}" r="${3+R(i)*3}" fill="#fff"/>`).join('')}</g>`;
 g+=`<rect x="548" y="408" width="384" height="494" rx="14" fill="none" stroke="#3a1a0e" stroke-width="22"/>${ln('M740 420V890M560 655H920','#3a1a0e',12)}`;
 // framed pictures
 const fr=(x,y,w,h,sky,hill)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#d9a437"/><rect x="${x+14}" y="${y+14}" width="${w-28}" height="${h-28}" fill="${sky}"/><path d="M${x+14} ${y+h-14}L${x+w*.4} ${y+h*.45}L${x+w*.7} ${y+h*.7}L${x+w-14} ${y+h*.5}V${y+h-14}Z" fill="${hill}"/>`;
 g+=fr(150,430,240,180,'#f4c27a','#5b7a3a')+fr(190,650,170,220,'#9ad0ec','#3a6a8a');
 // string lights
 g+=ln('M-60 330Q540 420 1140 330','#3a1a0e',4)+[...Array(16)].map((_,i)=>{const x=-40+i*76,y=330+Math.sin((x+60)/1200*Math.PI)*90;return `<circle class="plsl" data-i="${i}" cx="${x}" cy="${y+12}" r="10" fill="#ffd36b"/>`}).join('');
 // wood panelling + floor
 g+=`<rect x="-200" y="1080" width="1480" height="1100" fill="#4a2414"/>${[...Array(12)].map((_,i)=>`<rect x="${-180+i*124}" y="1100" width="104" height="160" rx="6" fill="#3a1c10"/>`).join('')}<rect x="-200" y="1060" width="1480" height="24" fill="#2e160b"/>`;
 // pendant lamps
 g+=[300,780].map((x,i)=>`<g class="pllamp" data-i="${i}" style="transform-origin:${x}px -200px"><path d="M${x} -200V300" stroke="#1a0c06" stroke-width="5"/><path d="M${x-300} 1200L${x-60} 330H${x+60}L${x+300} 1200Z" fill="url(#${u}c)"/><path d="M${x-70} 340Q${x} 250 ${x+70} 340Z" fill="#1f5a3a"/><ellipse cx="${x}" cy="342" rx="26" ry="12" fill="#ffe7a3"/></g>`).join('');
 return g};
window.PLFRONT=(u)=>{let g=`<defs><linearGradient id="${u}n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1330"/><stop offset="1" stop-color="#27325e"/></linearGradient><radialGradient id="${u}l" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd58a" stop-opacity=".5"/><stop offset="1" stop-color="#ffd58a" stop-opacity="0"/></radialGradient></defs><rect x="-200" y="-200" width="1480" height="2320" fill="url(#${u}n)"/>`;
 g+=[...Array(30)].map((_,i)=>`<circle class="plst" data-i="${i}" cx="${-150+R(i)*1380}" cy="${-150+R(i+50)*520}" r="${1.5+R(i+9)*2.5}" fill="#fff"/>`).join('');
 g+=`<circle cx="860" cy="120" r="56" fill="#fff4cf"/><circle cx="884" cy="104" r="50" fill="#0f1838"/>`;
 // building facade
 g+=`<rect x="40" y="360" width="1000" height="900" fill="#c9b79a"/>${[...Array(18)].map((_,i)=>ln(`M40 ${380+i*48}H1040`,'#b6a283',3)).join('')}`;
 // awning
 g+=`<path d="M60 470H1020L990 600H90Z" fill="#1f6a3e"/>${[...Array(12)].map((_,i)=>`<path d="M${60+i*80} 470H${100+i*80}L${98+i*78} 600H${90+i*76}Z" fill="#f3efe2"/>`).join('')}<path d="M90 600Q120 640 150 600Q180 640 210 600Q240 640 270 600Q300 640 330 600Q360 640 390 600Q420 640 450 600Q480 640 510 600Q540 640 570 600Q600 640 630 600Q660 640 690 600Q720 640 750 600Q780 640 810 600Q840 640 870 600Q900 640 930 600Q960 640 990 600Z" fill="#1f6a3e"/>`;
 g+=`<rect x="230" y="380" width="620" height="80" rx="12" fill="#1f6a3e"/><text x="540" y="442" text-anchor="middle" font-family="Anton" font-size="62" fill="#ffd36b" letter-spacing="4">LUIGI'S</text>`;
 // dark windows with chairs upside down on tables
 const win=x=>`<rect x="${x}" y="680" width="300" height="400" fill="#141a2c"/>${[0,1].map(j=>{const cx=x+80+j*140;return `<rect x="${cx-50}" y="960" width="100" height="12" fill="#2b3350"/>${ln(`M${cx-40} 972V1060M${cx+40} 972V1060`,'#2b3350',8)}<path d="M${cx-34} 958V890H${cx+34}V958M${cx-34} 900H${cx+34}" stroke="#2b3350" stroke-width="7" fill="none"/>`}).join('')}<rect x="${x}" y="680" width="300" height="400" fill="none" stroke="#2f1a10" stroke-width="16"/><path d="M${x+30} 700L${x+120} 700L${x+40} 800Z" fill="#fff" opacity=".07"/>`;
 g+=win(80)+win(700);
 // door + CLOSED sign
 g+=`<rect x="410" y="660" width="260" height="600" fill="#2f1a10"/><rect x="430" y="680" width="220" height="300" fill="#141a2c"/><circle cx="640" cy="1010" r="10" fill="#d9a437"/>`;
 g+=`<g class="plcs" style="transform-origin:540px 700px">${ln('M500 700L540 690L580 700','#d9a437',4)}<rect x="450" y="700" width="180" height="96" rx="10" fill="#e8304a"/><text x="540" y="764" text-anchor="middle" font-family="Anton" font-size="52" fill="#fff">CLOSED</text></g>`;
 // pavement, lamp, A-board
 g+=`<rect x="-200" y="1260" width="1480" height="900" fill="#dfe7f2"/><rect x="-200" y="1260" width="1480" height="30" fill="#b7c3d6"/>`;
 g+=`<g transform="translate(820 1290)"><path d="M-90 300L-50 0H50L90 300Z" fill="#6b4a2a"/><path d="M-70 270L-40 30H40L70 270Z" fill="#1c2a24"/><text y="96" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="40" fill="#fff">Opens</text><text y="150" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="46" fill="#ffd36b">MON</text><text y="204" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="46" fill="#fff">10:00</text></g>`;
 g+=`<g><rect x="170" y="700" width="16" height="600" fill="#22283a"/><circle cx="178" cy="690" r="28" fill="#ffe7a3"/><circle cx="178" cy="690" r="170" fill="url(#${u}l)"/></g>`;
 g+=`<g class="plsn">${[...Array(36)].map((_,i)=>`<circle data-i="${i}" r="${3+R(i)*4}" fill="#fff"/>`).join('')}</g>`;
 return g};
window.PLTABLE=(kind)=>{if(kind=='kids'){let g=`<path d="M140 1400H940L910 1460H170Z" fill="#ffc21a"/><rect x="140" y="1380" width="800" height="34" rx="14" fill="#ffd23f"/>${ln('M210 1460V1560M870 1460V1560','#e8304a',22)}`;
  g+=`<g transform="translate(250 1384) rotate(-6)"><rect x="-70" y="-14" width="140" height="18" rx="4" fill="#fff"/><text y="-20" text-anchor="middle" font-family="Anton" font-size="30" fill="#e8304a">KIDS MENU 🦁</text></g>`;
  g+=[[380,'#ff4d6d'],[420,'#3a86ff'],[455,'#2ec27e']].map(([x,c],i)=>`<rect x="${x}" y="${1376-i*2}" width="12" height="60" rx="4" fill="${c}" transform="rotate(${70+i*8} ${x} 1380)"/>`).join('');
  g+=[[660,'#ff8a1f'],[790,'#b46cff']].map(([x,c])=>`<g transform="translate(${x} 1380)"><rect x="-26" y="-70" width="52" height="70" rx="6" fill="${c}"/><rect x="-18" y="-56" width="36" height="22" fill="#fff" opacity=".8"/>${ln('M10 -70L22 -100','#fff',5)}</g>`).join('');
  g+=`<g transform="translate(540 1384)"><path d="M-34 0L-28 -40H28L34 0Z" fill="#ff8ab0"/><path d="M-34 -40Q0 -80 34 -40Z" fill="#fff3f7"/><rect x="-5" y="-96" width="10" height="40" fill="#ffd23f"/><text y="-104" text-anchor="middle" font-family="Anton" font-size="26" fill="#fff">80</text><path class="plfl" style="transform-origin:0 -98px" d="M0 -126Q10 -110 0 -98Q-10 -110 0 -126Z" fill="#ff9a1f"/></g>`;
  return g}
 let g=`<path d="M100 1380H980L1010 1600H70Z" fill="#fbf7ef"/><path d="M100 1380H980" stroke="#e6dfd0" stroke-width="6"/>${[...Array(8)].map((_,i)=>ln(`M${140+i*110} 1390Q${150+i*110} 1500 ${130+i*112} 1600`,'#ece5d6',4)).join('')}`;
 g+=`<g transform="translate(540 1386)"><ellipse cx="0" cy="0" rx="150" ry="26" fill="#e7e1d6"/><rect x="-120" y="-120" width="240" height="120" rx="16" fill="#ffb3c8"/><path d="M-120 -96Q-90 -70 -60 -96Q-30 -70 0 -96Q30 -70 60 -96Q90 -70 120 -96V-120H-120Z" fill="#fff"/><text y="-30" text-anchor="middle" font-family="Anton" font-size="64" fill="#e8304a">80</text>${[-80,-40,0,40,80].map(x=>`<rect x="${x-5}" y="-170" width="10" height="50" fill="${BALLC[(x/40+2)%6]}"/><path class="plfl" style="transform-origin:${x}px -172px" d="M${x} -202Q${x+10} -186 ${x} -172Q${x-10} -186 ${x} -202Z" fill="#ff9a1f"/>`).join('')}</g>`;
 g+=[230,850].map(x=>`<g transform="translate(${x} 1386)"><path d="M-26 -110H26Q30 -60 0 -50Q-30 -60 -26 -110Z" fill="rgba(255,255,255,.35)" stroke="#fff" stroke-width="4"/><path d="M-24 -84H24Q24 -60 0 -54Q-24 -60 -24 -84Z" fill="#9a1f2a"/>${ln('M0 -50V0M-22 0H22','#fff',5)}</g>`).join('');
 g+=[340,740].map(x=>`<g transform="translate(${x} 1386)"><rect x="-10" y="-90" width="20" height="90" fill="#fff8e6"/><path class="plfl" style="transform-origin:0 -92px" d="M0 -122Q10 -106 0 -92Q-10 -106 0 -122Z" fill="#ffb01f"/><circle cy="-104" r="40" fill="#ffd36b" opacity=".18"/></g>`).join('');
 return g};
window.PLPER=(o={})=>{let g=TBPAL(o);
 if(o.gran){g=`<g>${g}</g>`;const hd=`<g transform="translate(0 -360)">${[-86,-62,-34,0,34,62,86].map(x=>`<circle cx="${x}" cy="${-80+Math.abs(x)*.42}" r="30" fill="#e9e6ef"/>`).join('')}<g transform="translate(0 -18)"><path d="M-74 -26H-6V14H-74ZM6 -26H74V14H6Z" fill="none" stroke="#b02a5a" stroke-width="7"/>${ln('M-6 -10H6','#b02a5a',7)}</g></g>`;
  const sash=`<path d="M-110 -240L-60 -250L110 -20L60 0Z" fill="#ffd23f"/><text transform="translate(10 -110) rotate(54)" text-anchor="middle" font-family="Anton" font-size="44" fill="#b02a5a">80</text>${[-40,-20,0,20,40].map((x,i)=>`<circle cx="${x}" cy="${-262+Math.abs(x)*.3}" r="8" fill="#fff"/>`).join('')}`;
  g=g.replace('<g class="vhd"',`${sash}<g class="vhd"`)+hd}
 if(o.crown){g+=`<g class="plcr" transform="translate(0 -480)"><path d="M-80 30L-80 -30L-40 0L0 -46L40 0L80 -30L80 30Z" fill="${o.crown}"/>${ln('M-80 30H80','#fff',6,'opacity=".5"')}</g>`}
 if(o.knees){const c=o.knees;g+=`<g class="plkn"><ellipse cx="-62" cy="-44" rx="58" ry="46" fill="${c}"/><ellipse cx="62" cy="-44" rx="58" ry="46" fill="${c}"/><ellipse cx="-70" cy="-60" rx="22" ry="12" fill="#fff" opacity=".18"/><ellipse cx="54" cy="-60" rx="22" ry="12" fill="#fff" opacity=".18"/></g>`}
 return g};
})();
