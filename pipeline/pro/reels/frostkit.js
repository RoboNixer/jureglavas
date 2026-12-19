// FROSTKIT (2026-12-19 19:00 LIFE): YOUR CAR ON A FROSTY STREET, seen from the pavement in front of the bonnet. Back: dawn/night sky, a terrace of houses with frosty roofs, smoking chimneys and lit windows, a street lamp, the neighbour's frosted hatchback + the neighbour scraping. Mid: your car front-on (roof, mirrors, wipers, bonnet, headlights, plate), a FROST layer on the windscreen with a scraped strip (SVG mask), a windscreen COVER that slides on/off, your GLOVED HAND holding a scraping tool: card (loyalty card), cd, spatula, scraper. SVG strings shared by reel.html kind `frostcar`.
window.FKSKY=(u,md)=>{const top=md=='night'?'#050a1f':'#1c2752',mid=md=='night'?'#0f1a3d':'#6b6f9e',low=md=='night'?'#1c2550':'#f3b58e';
 let st='';if(md=='night')for(let i=0;i<40;i++)st+=`<circle class="fkst" data-i="${i}" cx="${rnd(i+1)*1080}" cy="${rnd(i+40)*560}" r="${1.5+rnd(i+9)*2.5}" fill="#fff"/>`;
 return `<defs><linearGradient id="${u}sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${top}"/><stop offset=".55" stop-color="${mid}"/><stop offset="1" stop-color="${low}"/></linearGradient>
 <radialGradient id="${u}lm" r=".5"><stop offset="0" stop-color="#ffcf7a" stop-opacity=".75"/><stop offset="1" stop-color="#ffb04a" stop-opacity="0"/></radialGradient></defs>
 <rect width="1080" height="1920" fill="url(#${u}sk)"/>${st}${md!='night'?`<circle cx="840" cy="700" r="70" fill="#ffd8a8" opacity=".55"/><circle cx="840" cy="700" r="160" fill="#ffd8a8" opacity=".14"/>`:`<circle cx="820" cy="300" r="46" fill="#f4f1de"/><circle cx="820" cy="300" r="120" fill="#f4f1de" opacity=".08"/>`}`};
window.FKHOUSES=(md)=>{let d='';const cols=['#3b3350','#4a3a4f','#33405e','#463650','#3a4a5e'];
 for(let i=0;i<6;i++){const x=-60+i*210,w=200,y=560+(i%2)*30,c=cols[i%5];
  d+=`<g><rect x="${x}" y="${y}" width="${w}" height="${700-y+200}" fill="${c}"/><path d="M${x-10} ${y}L${x+w/2} ${y-110}L${x+w+10} ${y}Z" fill="#2a2338"/><path d="M${x-10} ${y}L${x+w/2} ${y-110}L${x+w+10} ${y}L${x+w} ${y-6}L${x+w/2} ${y-96}L${x} ${y-6}Z" fill="#e8eefc" opacity=".85"/>
  <rect x="${x+w*.62}" y="${y-150}" width="26" height="70" fill="#2a2338"/><rect x="${x+w*.62-4}" y="${y-156}" width="34" height="10" fill="#e8eefc"/>
  ${[0,1].map(r=>[0,1].map(c2=>{const lit=rnd(i*4+r*2+c2+3)>(md=='night'?.35:.55);return `<rect class="${lit?'fkwin':''}" data-i="${i*4+r*2+c2}" x="${x+28+c2*90}" y="${y+40+r*120}" width="56" height="72" rx="4" fill="${lit?'#ffcf7a':'#1d1a2e'}"/><rect x="${x+24+c2*90}" y="${y+110+r*120}" width="64" height="8" fill="#e8eefc" opacity=".8"/>`}).join('')).join('')}
  <rect x="${x+w/2-24}" y="${y+290}" width="48" height="${900-y-290+60}" fill="#21192e"/></g>`}
 for(let i=0;i<6;i++)d+=`<circle class="fksm" data-i="${i}" cx="0" cy="0" r="22" fill="#d9dcef" opacity="0"/>`;
 return d};
window.FKSTREET=(u,md)=>`<rect x="0" y="960" width="1080" height="960" fill="${md=='night'?'#1a2036':'#8a90a8'}"/><rect x="0" y="960" width="1080" height="40" fill="#e9eef8"/>
 <path d="M0 1010H1080V1920H0Z" fill="${md=='night'?'#232a44':'#9aa0b8'}"/><path d="M0 1010H1080" stroke="#f2f5fc" stroke-width="6" opacity=".7"/>
 ${[0,1,2,3,4,5,6,7].map(i=>`<circle cx="${70+i*135}" cy="${1030+rnd(i+70)*40}" r="${3+rnd(i)*4}" fill="#fff" opacity=".7"/>`).join('')}
 <g transform="translate(120 330)"><rect x="-8" y="0" width="16" height="660" fill="#1b1f30"/><path d="M0 0Q0 -40 60 -40H110" stroke="#1b1f30" stroke-width="14" fill="none"/><rect x="88" y="-52" width="70" height="26" rx="8" fill="#1b1f30"/><ellipse cx="123" cy="-22" rx="30" ry="9" fill="#ffd27a" class="fklamp"/>${md=='night'?`<path d="M100 -20L20 640H240Z" fill="url(#${u}lm)" opacity=".5" class="fkcone"/>`:''}</g>`;
window.FKNCAR=()=>`<g><path d="M-150 0Q-150 -60 -110 -70L-70 -130Q-60 -146 -30 -146H60Q90 -146 104 -128L140 -72Q170 -62 170 0Z" fill="#c4473a"/><path d="M-62 -122H50L88 -76H-92Z" fill="#eef3fb" opacity=".95"/><path d="M-62 -122H50L88 -76H-92Z" fill="#cfe0f5" opacity=".5"/>
 <rect x="-150" y="-30" width="320" height="34" rx="12" fill="#a63428"/><circle cx="-90" cy="8" r="30" fill="#141420"/><circle cx="110" cy="8" r="30" fill="#141420"/><rect x="-150" y="-76" width="320" height="10" fill="#eef3fb" opacity=".9"/></g>`;
// the neighbour (simple editorial figure: beanie, puffer, arm that scrapes) -- `hold` = what's in his hand
window.FKNEIGH=(hold)=>`<g><rect x="-44" y="-40" width="88" height="150" rx="40" fill="#2f6f8a"/><rect x="-36" y="100" width="28" height="80" fill="#1d2233"/><rect x="8" y="100" width="28" height="80" fill="#1d2233"/>
 <circle cx="0" cy="-80" r="42" fill="#e2b48c"/><path d="M-44 -86Q-44 -134 0 -134Q44 -134 44 -86Z" fill="#e6a31e"/><circle cx="0" cy="-138" r="13" fill="#fff"/><rect x="-46" y="-94" width="92" height="16" rx="6" fill="#c98510"/>
 <circle cx="-14" cy="-76" r="4.5" fill="#222"/><circle cx="14" cy="-76" r="4.5" fill="#222"/><path d="M-12 -56Q0 -48 12 -56" stroke="#7a3b2a" stroke-width="4" fill="none"/>
 <g class="fknarm"><rect x="30" y="-30" width="26" height="110" rx="13" fill="#2f6f8a" transform="rotate(-140 43 -24)"/><g transform="translate(110 -60)">${hold=='card'?FKTOOL('card',.55):''}</g></g></g>`;
// scraping tools (drawn centred on the grip point)
window.FKTOOL=(k,sc)=>{sc=sc||1;if(k=='card')return `<g transform="scale(${sc})"><rect x="-80" y="-50" width="160" height="100" rx="12" fill="#1e5bd8"/><rect x="-80" y="-24" width="160" height="16" fill="#ffd43b"/><text x="-66" y="30" font-family="Inter Display" font-weight="900" font-size="26" fill="#fff">LOYALTY</text><text x="40" y="30" font-family="Inter" font-size="24" fill="#ffd43b">★3</text></g>`;
 if(k=='cd')return `<g transform="scale(${sc})"><circle r="70" fill="#d9dde8"/><circle r="70" fill="none" stroke="#9fe7ff" stroke-width="10" opacity=".6"/><circle r="52" fill="none" stroke="#ffb3f0" stroke-width="8" opacity=".5"/><circle r="36" fill="none" stroke="#fff6a0" stroke-width="8" opacity=".6"/><circle r="12" fill="#6a7088"/></g>`;
 if(k=='spat')return `<g transform="scale(${sc})"><rect x="-56" y="-46" width="112" height="70" rx="12" fill="#c9ced8"/><rect x="-44" y="-30" width="88" height="6" fill="#9aa1b0"/><rect x="-10" y="24" width="20" height="120" rx="8" fill="#a8672c"/></g>`;
 if(k=='scr')return `<g transform="scale(${sc})"><path d="M-70 -40H70L56 10H-56Z" fill="#ffcf2e"/><rect x="-14" y="10" width="28" height="120" rx="12" fill="#1f9a52"/></g>`;return ''};
window.FKGLOVE=()=>`<g><path d="M-58 40Q-70 -20 -40 -50L40 -54Q70 -30 60 40Z" fill="#c8323a"/><rect x="-60" y="30" width="122" height="38" rx="14" fill="#f3e9da"/><path d="M-62 66H64L74 260H-72Z" fill="#2d3b6e"/><path d="M-50 -40Q-70 -60 -54 -78Q-40 -88 -30 -60Z" fill="#c8323a"/>
 ${[0,1,2].map(i=>`<path d="M${-38+i*26} 60V40" stroke="#f3e9da" stroke-width="5"/>`).join('')}</g>`;
// YOUR CAR front-on; `col` paint; windscreen polygon WS = [[250,800],[830,800],[915,1130],[165,1130]]
window.FKCAR=(u,col,md)=>{col=col||'#2e8f8a';return `<defs><linearGradient id="${u}cb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${col}"/><stop offset="1" stop-color="#173c48"/></linearGradient>
 <linearGradient id="${u}gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#25324f"/><stop offset=".5" stop-color="#3d4f74"/><stop offset="1" stop-color="#1e2a44"/></linearGradient>
 <radialGradient id="${u}hl" r=".5"><stop offset="0" stop-color="#fff6d8"/><stop offset="1" stop-color="#ffe6a0" stop-opacity="0"/></radialGradient></defs>
 <ellipse cx="540" cy="1560" rx="520" ry="60" fill="#0c0f1c" opacity=".45"/>
 <path d="M300 790Q300 730 360 726H720Q780 730 780 790Z" fill="url(#${u}cb)"/><path d="M300 726H780" stroke="#eef3fb" stroke-width="14" stroke-linecap="round" opacity=".95"/>
 <path d="M200 1130L250 800H830L880 1130Z" fill="url(#${u}cb)"/>
 <path d="M150 1130L250 800H830L930 1130Z" fill="url(#${u}cb)"/>
 <path d="M60 900Q30 880 40 930L120 960L150 900Z" fill="url(#${u}cb)"/><path d="M1020 900Q1050 880 1040 930L960 960L930 900Z" fill="url(#${u}cb)"/>
 <rect x="46" y="890" width="70" height="44" rx="12" fill="#1d2840"/><rect x="964" y="890" width="70" height="44" rx="12" fill="#1d2840"/>
 <path d="M262 816H818L896 1118H184Z" fill="url(#${u}gl)"/>
 <path d="M300 830L380 830L250 1100H200Z" fill="#fff" opacity=".07"/>
 <g class="fkint" opacity=".5"><circle cx="380" cy="980" r="44" fill="#151d33"/><path d="M330 1118Q330 1040 380 1030Q430 1040 430 1118Z" fill="#151d33"/><circle cx="700" cy="1100" r="60" fill="none" stroke="#151d33" stroke-width="14"/></g>
 <path d="M90 1130H990Q1040 1140 1040 1200V1440Q1040 1500 980 1500H100Q40 1500 40 1440V1200Q40 1140 90 1130Z" fill="url(#${u}cb)"/>
 <path d="M150 1150Q540 1120 930 1150L960 1250Q540 1220 120 1250Z" fill="#fff" opacity=".08"/>
 <rect x="90" y="1300" width="220" height="90" rx="40" fill="#e9eef8"/><rect x="770" y="1300" width="220" height="90" rx="40" fill="#e9eef8"/>
 <circle class="fkhl" cx="200" cy="1345" r="150" fill="url(#${u}hl)" opacity="0"/><circle class="fkhl" cx="880" cy="1345" r="150" fill="url(#${u}hl)" opacity="0"/>
 <rect x="380" y="1320" width="320" height="110" rx="26" fill="#141a2c"/>${[0,1,2,3].map(i=>`<rect x="400" y="${1336+i*24}" width="280" height="10" rx="5" fill="#2a3350"/>`).join('')}
 <rect x="410" y="1440" width="260" height="56" rx="8" fill="#ffd43b"/><text x="540" y="1484" text-anchor="middle" font-family="JetBrains Mono" font-weight="700" font-size="40" fill="#1a1a1a">YOU 07 AM</text>
 <rect x="60" y="1500" width="960" height="70" rx="30" fill="#12182a"/>`};
// frost on the glass: masked; `fkscr` = the scraped strip rect (x 184..896), `fkcl` = fully cleared overlay; ice crystal ferns
window.FKFROST=u=>{let f='';for(let i=0;i<34;i++){const x=200+rnd(i+5)*680,y=830+rnd(i+33)*280,r=20+rnd(i+8)*46;f+=`<g transform="translate(${x} ${y}) rotate(${rnd(i)*360})" stroke="#fff" stroke-width="3" opacity=".8">${[0,60,120].map(a=>`<path d="M${-r} 0H${r}" transform="rotate(${a})"/><path d="M${r*.5} 0l10 -10M${r*.5} 0l10 10" transform="rotate(${a})"/>`).join('')}</g>`}
 return `<defs><mask id="${u}fm"><rect width="1080" height="1920" fill="#fff"/><rect class="fkscr" x="184" y="0" width="0" height="0" rx="20" fill="#000"/></mask>
 <linearGradient id="${u}fr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f8ff"/><stop offset=".5" stop-color="#d6e4f7"/><stop offset="1" stop-color="#eef4ff"/></linearGradient></defs>
 <g class="fkfr" mask="url(#${u}fm)"><path d="M262 816H818L896 1118H184Z" fill="url(#${u}fr)" opacity=".94"/><g>${f}</g><path d="M262 816H818L896 1118H184Z" fill="none" stroke="#fff" stroke-width="10" opacity=".7"/></g>
 <g class="fkwip"><path d="M300 1112L520 1060" stroke="#11141f" stroke-width="10" stroke-linecap="round"/><path d="M580 1112L800 1060" stroke="#11141f" stroke-width="10" stroke-linecap="round"/></g>`};
// windscreen cover: silver fabric that slides down from the roof; straps tucked into the doors
window.FKCOVER=()=>`<g class="fkcov"><path d="M240 790H840L930 1140H150Z" fill="#b9c2d3"/><path d="M240 790H840L930 1140H150Z" fill="none" stroke="#8e98ad" stroke-width="8" stroke-dasharray="18 12"/>
 ${[0,1,2,3,4].map(i=>`<path d="M${300+i*120} 800Q${290+i*120} 960 ${250+i*150} 1130" stroke="#d8deea" stroke-width="10" opacity=".6" fill="none"/>`).join('')}
 <rect x="460" y="930" width="160" height="60" rx="12" fill="#2e8f8a"/><text x="540" y="972" text-anchor="middle" font-family="Inter Display" font-weight="900" font-size="34" fill="#fff">FROST</text></g>`;
window.FKFLAKES=()=>{let d='';for(let i=0;i<46;i++)d+=`<circle class="fkf" data-i="${i}" r="${2+rnd(i+300)*5}" fill="#fff" opacity="${.4+rnd(i+90)*.5}"/>`;return d};
window.FKBREATH=()=>[0,1,2].map(i=>`<ellipse class="fkbr" data-i="${i}" rx="60" ry="40" fill="#fff" opacity="0"/>`).join('');
