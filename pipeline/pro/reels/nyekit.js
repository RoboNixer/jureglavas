// ---------- nyekit.js (2026-12-27 18:00 FUN FACT 2 'You waited all year for midnight... and missed it. Holding the sausage rolls.') ----------
// NYROOM(u,{ok}) = YOUR LIVING ROOM AT MIDNIGHT ON NEW YEAR'S EVE: midnight-navy wallpaper with gold stars, a sash window full of FIREWORKS (`.nyfw` bursts),
//   a TV on the right wall showing '00:00 · HAPPY 2027' (`.nytv` flash), gold '2027' balloons, fairy lights, a mustard sofa back across x 470..1060 (y 1250),
//   oak floor + rug, and on the left (x 150..450) the KITCHEN DOORWAY: warm tiles, a glowing oven with SMOKE (`.nysm`, miss only) behind YOU.
// NYFAM(ok) = the family behind the sofa (PLPER cast: Dad, Gran with a gold '2027' sash, Mum) hugging/cheering. NYYOU({tray,cheer}) = full-body YOU
//   (TBPAL upper body + legs): tray of sausage rolls held at the waist (miss) | arms up with a glass (ok). NYCONF = falling confetti (`.nycf`).
// TDLAB(u) = A DARK UNIVERSITY DISPLAY CABINET AT NIGHT for the PITCH DROP (wood panels, wall clock `.tdcl`, glass bell jar on a wooden stand, black tar funnel,
//   a hanging drop `.tddr` that falls into the beaker, a webcam on a tripod with a REC light `.tdrec`).
(function(){const ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const R=i=>{const x=Math.sin(i*91.7+47.3)*43758.5453;return x-Math.floor(x)};
const FC=['#ffd23f','#ff5a7a','#5ad1ff','#7dff8a','#ffffff','#ff9a1f'];
window.NYROOM=(u,o={})=>{const ok=!!o.ok;
 let g=`<defs><pattern id="${u}p" width="110" height="110" patternUnits="userSpaceOnUse"><rect width="110" height="110" fill="#1c2352"/><path d="M55 40l5 10 11 1-8 7 3 11-11-6-11 6 3-11-8-7 11-1Z" fill="#c9a24a" opacity=".45"/><circle cx="10" cy="95" r="3" fill="#c9a24a" opacity=".4"/></pattern>
 <linearGradient id="${u}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#060b24"/><stop offset="1" stop-color="#25306a"/></linearGradient>
 <radialGradient id="${u}k" cx=".5" cy=".6" r=".7"><stop offset="0" stop-color="#ffb24a"/><stop offset="1" stop-color="#8a3a14"/></radialGradient>
 <radialGradient id="${u}tv" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="#3a2a8a"/><stop offset="1" stop-color="#0d0a2a"/></radialGradient>
 <linearGradient id="${u}f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5a33"/><stop offset="1" stop-color="#4e3018"/></linearGradient></defs>
 <rect x="-300" y="-300" width="1680" height="1560" fill="url(#${u}p)"/><rect x="-300" y="300" width="1680" height="14" fill="#0f1433"/>`;
 // window with fireworks (x 470..730, y 370..820)
 g+=`<rect x="470" y="370" width="260" height="450" fill="url(#${u}s)"/>`;
 g+=[[540,470,'#ffd23f'],[660,430,'#ff5a7a'],[600,600,'#5ad1ff'],[690,560,'#7dff8a']].map(([x,y,c],i)=>`<g class="nyfw" data-i="${i}" transform="translate(${x} ${y})">${[...Array(12)].map((_,j)=>{const a=j/12*Math.PI*2;return `<path d="M${(Math.cos(a)*14).toFixed(0)} ${(Math.sin(a)*14).toFixed(0)}L${(Math.cos(a)*60).toFixed(0)} ${(Math.sin(a)*60).toFixed(0)}" stroke="${c}" stroke-width="6" stroke-linecap="round"/><circle cx="${(Math.cos(a)*66).toFixed(0)}" cy="${(Math.sin(a)*66).toFixed(0)}" r="5" fill="#fff"/>`}).join('')}</g>`).join('');
 g+=`<path d="M470 820V720L520 690L560 715L610 670L660 700L700 660L730 680V820Z" fill="#0c1230"/>${[[490,740],[585,720],[640,735],[700,705]].map(([x,y],i)=>`<rect class="nywn" data-i="${i}" x="${x}" y="${y}" width="16" height="20" fill="#ffd27a"/>`).join('')}
 <rect x="458" y="358" width="284" height="474" rx="8" fill="none" stroke="#efe4cc" stroke-width="20"/>${ln('M600 370V820M470 595H730','#efe4cc',12)}<rect x="440" y="826" width="320" height="26" rx="6" fill="#efe4cc"/>
 <path d="M430 340Q460 600 430 860H480Q495 600 480 340Z" fill="#b8243a"/><path d="M770 340Q740 600 770 860H720Q705 600 720 340Z" fill="#b8243a"/>${ln('M420 340H780','#c99a3a',10)}`;
 // TV on the right (x 790..1010, y 470..640)
 g+=`<g><rect x="780" y="460" width="240" height="190" rx="14" fill="#0b0b14"/><rect class="nytvs" x="792" y="472" width="216" height="166" rx="6" fill="url(#${u}tv)"/>
 <text class="nytv" x="900" y="560" text-anchor="middle" font-family="Anton,'Inter Display'" font-size="76" fill="#ffd23f">00:00</text><text x="900" y="612" text-anchor="middle" font-family="Anton,'Inter Display'" font-size="30" letter-spacing="2" fill="#fff">HAPPY 2027</text>
 <rect x="880" y="650" width="40" height="40" fill="#0b0b14"/><rect x="800" y="688" width="200" height="16" rx="6" fill="#0b0b14"/></g>`;
 // gold 2027 balloons + fairy lights
 g+=`<g class="nybl">${['2','0','2','7'].map((c,i)=>`<g class="nyb" data-i="${i}" transform="translate(${800+i*40} ${790})"><text text-anchor="middle" font-family="Anton,'Inter Display'" font-size="70" fill="#e9b93a" stroke="#a77a1a" stroke-width="3">${c}</text>${ln(`M0 8V90`,'#d8d2c4',2)}</g>`).join('')}</g>`;
 g+=ln('M-60 250Q540 330 1140 250','#0a0d24',4)+[...Array(16)].map((_,i)=>{const x=-40+i*76,y=250+Math.sin((x+60)/1200*Math.PI)*80;return `<circle class="nyfl" data-i="${i}" cx="${x}" cy="${y+12}" r="10" fill="${FC[i%6]}"/>`}).join('');
 // kitchen doorway (x 140..450, y 470..1260)
 g+=`<rect x="140" y="470" width="310" height="800" fill="url(#${u}k)"/>${[...Array(6)].map((_,r)=>[...Array(5)].map((_,c)=>`<rect x="${146+c*62}" y="${480+r*50}" width="56" height="44" fill="#fff4d8" opacity=".18"/>`).join('')).join('')}
 <rect x="170" y="830" width="250" height="430" fill="#3a3a44"/><rect x="190" y="880" width="210" height="180" rx="10" fill="${ok?'#2a2a30':'#ff7a1a'}"/><rect x="200" y="890" width="190" height="160" rx="8" fill="${ok?'#141418':'#ffb24a'}" opacity=".85"/>
 ${[0,1,2,3].map(i=>`<circle cx="${210+i*60}" cy="855" r="12" fill="#c9c2b6"/>`).join('')}<rect x="170" y="1080" width="250" height="16" fill="#26262c"/>
 ${ok?'':`<g class="nysm">${[...Array(9)].map((_,i)=>`<circle data-i="${i}" r="${34+R(i)*30}" fill="#d9d6e6" opacity=".6"/>`).join('')}</g>`}
 <path d="M126 1270V456H464V1270" stroke="#efe4cc" stroke-width="26" fill="none"/>`;
 // floor + rug + sofa back
 g+=`<rect x="-300" y="1260" width="1680" height="900" fill="url(#${u}f)"/>${[...Array(20)].map((_,i)=>ln(`M${-300+i*100} 1260L${-800+i*160} 2160`,'#3a2412',4,'opacity=".6"')).join('')}
 <ellipse cx="560" cy="1560" rx="560" ry="140" fill="#2a3a8a"/><ellipse cx="560" cy="1560" rx="500" ry="115" fill="none" stroke="#e9b93a" stroke-width="10" stroke-dasharray="26 18"/>`;
 return g};
window.NYSOFA=()=>`<path d="M470 1250Q470 1200 520 1200H1020Q1070 1200 1070 1250V1440H470Z" fill="#d9a22b"/><path d="M470 1300H1070" stroke="#b9861d" stroke-width="8"/>${[600,760,920].map(x=>ln(`M${x} 1210V1290`,'#b9861d',6)).join('')}<rect x="450" y="1230" width="60" height="230" rx="26" fill="#c18e1e"/>`;
window.NYFAM=ok=>[[560,.72,{beard:'#3a2216',sk:'#e0b08a',shirt:'#2e6b4f',arms:'cheers'}],[715,.76,{gran:1,sk:'#f0cdb0',shirt:'#c2185b',arms:'rest'}],[862,.7,{sk:'#a8704a',hair:'curl',shirt:'#e0a020',arms:'cheers',scarf:'#ffd23f'}]];
window.NYPER=o=>PLPER(o).replace(/>80<\/text>/,'>2027</text>');
window.NYYOU=(o={})=>{const sk='#f2cfb0',leg=`<path d="M-80 0H80L74 400H14L0 120L-14 400H-74Z" fill="#2b2f4a"/><path d="M-84 392H-6V424H-90ZM6 392H84L90 424H6Z" fill="#111"/>`;
 let up=TBPAL({sk,hair:'bob',shirt:'#e8304a',arms:o.cheer?'cheers':'rest'});
 const hat=`<g transform="translate(0 -470) rotate(-10)"><path d="M-46 0L0 -130L46 0Z" fill="#5ad1ff"/><path d="M-30 -40L30 -40M-18 -80L18 -80" stroke="#fff" stroke-width="10"/><circle cy="-134" r="16" fill="#ffd23f"/></g>`;
 const tray=o.tray?`<g class="nytr"><ellipse cx="0" cy="-20" rx="230" ry="34" fill="#c9c2b6"/><ellipse cx="0" cy="-28" rx="214" ry="26" fill="#e8e1d6"/>${[...Array(9)].map((_,i)=>`<g transform="translate(${-160+(i%5)*80+((i/5)|0)*40} ${-46-((i/5)|0)*26})"><rect x="-32" y="-16" width="64" height="32" rx="14" fill="#d98a3a"/><path d="M-22 -4H22" stroke="#8a4a1a" stroke-width="5"/></g>`).join('')}<circle cx="-170" cy="-20" r="24" fill="${sk}"/><circle cx="170" cy="-20" r="24" fill="${sk}"/><g fill="#e8304a"><rect x="-196" y="-40" width="52" height="40" rx="12"/></g></g>`:'';
 return leg+up+hat+tray};
window.NYCONF=(n=60)=>`<g class="nycf">${[...Array(n)].map((_,i)=>`<rect data-i="${i}" width="${12+R(i)*10}" height="${20+R(i+3)*10}" rx="3" fill="${FC[i%6]}"/>`).join('')}</g>`;
window.TDLAB=(u,o={})=>{let g=`<defs><linearGradient id="${u}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2416"/><stop offset="1" stop-color="#1e120a"/></linearGradient>
 <radialGradient id="${u}sp" cx=".5" cy=".3" r=".6"><stop offset="0" stop-color="#ffe7b0" stop-opacity=".55"/><stop offset="1" stop-color="#ffe7b0" stop-opacity="0"/></radialGradient>
 <linearGradient id="${u}g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#bfe6ff" stop-opacity=".25"/><stop offset=".3" stop-color="#ffffff" stop-opacity=".05"/><stop offset=".8" stop-color="#bfe6ff" stop-opacity=".18"/></linearGradient></defs>
 <rect x="-300" y="-300" width="1680" height="2520" fill="url(#${u}w)"/>${[...Array(14)].map((_,i)=>`<rect x="${-300+i*130}" y="-300" width="120" height="1560" fill="#2c1b10" stroke="#170d06" stroke-width="6"/>`).join('')}
 <rect x="-300" y="1240" width="1680" height="900" fill="#140b06"/><circle cx="540" cy="760" r="620" fill="url(#${u}sp)"/>
 <g transform="translate(210 520)"><circle r="78" fill="#efe4cc" stroke="#8a5a2b" stroke-width="12"/>${[...Array(12)].map((_,i)=>{const a=i/12*Math.PI*2;return `<path d="M${(Math.sin(a)*60).toFixed(0)} ${(-Math.cos(a)*60).toFixed(0)}L${(Math.sin(a)*68).toFixed(0)} ${(-Math.cos(a)*68).toFixed(0)}" stroke="#333" stroke-width="5"/>`}).join('')}<g class="tdcl">${ln('M0 0V-52','#222',7)}${ln('M0 0V-36','#b3202e',4)}</g><circle r="7" fill="#222"/></g>
 <g transform="translate(870 540)"><rect x="-70" y="-90" width="140" height="180" rx="8" fill="#e8e1cf" opacity=".9"/>${[0,1,2,3,4].map(i=>`<path d="M-50 ${-60+i*28}H50" stroke="#8a8478" stroke-width="4"/>`).join('')}<text y="-66" text-anchor="middle" font-family="JetBrains Mono,monospace" font-weight="800" font-size="20" fill="#5a2e12">DROPS</text></g>`;
 // stand + bell jar + funnel + tar
 g+=`<g transform="translate(540 0)"><rect x="-230" y="1180" width="460" height="60" rx="8" fill="#6b4224"/><rect x="-200" y="1240" width="400" height="200" fill="#4a2c16"/>
 <path d="M-130 1180V720M130 1180V720" stroke="#8a8478" stroke-width="12"/><rect x="-150" y="700" width="300" height="24" rx="6" fill="#8a8478"/>
 <path d="M-110 560H110L18 770V820H-18V770Z" fill="#0c0806"/><path d="M-100 566H100" stroke="#3a2a20" stroke-width="8"/><path d="M-80 580Q-40 600 -20 660" stroke="#5a4a40" stroke-width="5" fill="none" opacity=".7"/>
 <path class="tdst" d="M-18 820Q-26 890 0 920Q26 890 18 820Z" fill="#0c0806"/><g class="tddr"><ellipse cx="0" cy="950" rx="30" ry="40" fill="#0c0806"/><ellipse cx="-10" cy="935" rx="8" ry="12" fill="#5a4a40" opacity=".7"/></g>
 <path d="M-70 1060H70L60 1180H-60Z" fill="rgba(200,230,255,.25)" stroke="#e0f0ff" stroke-width="5"/>${[0,1,2,3,4,5,6,7].map(i=>`<ellipse cx="${-40+(i%4)*26}" cy="${1160-((i/4)|0)*20}" rx="16" ry="11" fill="#0c0806"/>`).join('')}
 <path d="M-250 1180V560Q-250 380 0 380Q250 380 250 560V1180" fill="url(#${u}g)" stroke="#d8eeff" stroke-width="6" opacity=".9"/><path d="M-200 560Q-200 450 -120 420" stroke="#fff" stroke-width="10" opacity=".35" fill="none"/>
 <rect x="-120" y="1264" width="240" height="60" rx="6" fill="#c9a24a"/><text y="1305" text-anchor="middle" font-family="Anton,'Inter Display'" font-size="34" fill="#3a2414">PITCH · 1927</text></g>`;
 // webcam on a tripod (right)
 g+=`<g transform="translate(830 960)"><path d="M0 40L-50 300M0 40L50 300M0 40V300" stroke="#2b2b2b" stroke-width="8"/><rect x="-60" y="-40" width="120" height="80" rx="16" fill="#2b2b33"/><circle cx="-6" cy="0" r="26" fill="#11121a" stroke="#555" stroke-width="5"/><circle cx="-14" cy="-8" r="7" fill="#7aa6ff" opacity=".6"/><circle class="tdrec" cx="40" cy="-24" r="9" fill="#ff3040"/></g>`;
 return g};
})();
