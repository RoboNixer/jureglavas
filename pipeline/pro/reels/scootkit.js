// SCOOTKIT (2026-12-26 14:00 HALF-HALF 'First day back at work. The car's been sat since Christmas... so you're going in on your kid's scooter.')
// SCSTREET(u,{ok,frost,snow})  snowy terraced street side-on at 07:50 on a January Monday (TERRACE houses + snow roofs, pavement, road, lamp post, bins, a hopping robin)
// SCCAR(u,{dead,ok})           side-on blue hatchback (dead = frost on the glass + snow on the roof + bonnet up + red jump leads; ok = headlights + exhaust puffs)
// SCRIDER({ride})              YOU (navy suit, red tie, beard, brown skin) hunched on your daughter's tiny PINK kick scooter, her pink unicorn helmet on your head, tassels flying, sweat
// SCKID({crossed})             your daughter (9, school coat, red scarf, bobble hat, backpack) deadpan with crossed arms | riding her own scooter
// SCBUB(x,y,w,text)            white speech bubble with a tail down-right (Inter)
// ANIM(root,t)                 GENERIC per-frame animation for ANY static kit SVG (used by `split` art): put data-an="type,amp,freq,phase,cx,cy" on a <g> WITHOUT its own transform.
//                              types: bob (y sine), drift (x sine), sway (rotate deg around cx,cy), fall (y = (t*amp + phase) % freq, for snow), puff (exhaust: rises + grows + fades, freq = period s), blink (opacity)
(function(){
const rn=i=>{const x=Math.sin(i*91.7+3.1)*43758.5453;return x-Math.floor(x)};
window.ANIM=(root,t)=>{root.querySelectorAll('[data-an]').forEach(n=>{const [ty,a,f,p,cx,cy]=n.dataset.an.split(',');const A=+a,F=+f,P=+p||0;
 if(ty=='bob')n.setAttribute('transform',`translate(0 ${(A*Math.sin(t*F*6.283+P)).toFixed(2)})`);
 else if(ty=='drift')n.setAttribute('transform',`translate(${(A*Math.sin(t*F*6.283+P)).toFixed(2)} 0)`);
 else if(ty=='sway')n.setAttribute('transform',`rotate(${(A*Math.sin(t*F*6.283+P)).toFixed(2)} ${cx||0} ${cy||0})`);
 else if(ty=='fall'){const y=((t*A+P)%F+F)%F;n.setAttribute('transform',`translate(${(Math.sin(t*1.3+P)*14).toFixed(1)} ${y.toFixed(1)})`)}
 else if(ty=='puff'){const q=((t+P)%F)/F;n.setAttribute('transform',`translate(${(-q*A).toFixed(1)} ${(-q*A*.35).toFixed(1)}) translate(${cx} ${cy}) scale(${(.4+q*1.3).toFixed(2)}) translate(${-cx} ${-cy})`);n.setAttribute('opacity',(.85*(1-q)).toFixed(2))}
 else if(ty=='blink')n.setAttribute('opacity',(.5+.5*Math.sin(t*F*6.283+P)>.5?1:.25).toFixed(2));})};
window.SCSTREET=(u,o={})=>{const ok=o.ok;const P=ok?['#4aa3f0','#d8f0ff','#9fd0ea','#fbf0d6','#b4dcc6','#e9f2fa',.15]:['#7b8fb0','#d9c9d6','#a9b8cf','#e8dfd6','#aec4c0','#eef3f8',.55];
 let s=`<defs><linearGradient id="${u}sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${P[0]}"/><stop offset="1" stop-color="${P[1]}"/></linearGradient><radialGradient id="${u}su"><stop offset="0" stop-color="#fffbe6"/><stop offset=".35" stop-color="#ffe9a0" stop-opacity=".9"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient><linearGradient id="${u}rd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f7787"/><stop offset="1" stop-color="#2b2f3a"/></linearGradient></defs>
 <rect x="-700" y="-400" width="2480" height="1400" fill="url(#${u}sk)"/>${ok?`<circle cx="820" cy="300" r="230" fill="url(#${u}su)"/>`:`<g fill="#fff" opacity=".35">${[[160,250],[640,190],[980,300]].map(([x,y])=>`<ellipse cx="${x}" cy="${y}" rx="150" ry="40"/>`).join('')}</g>`}
 ${TERRACE({a:P[2],b:P[3],c:P[4],roof:'#6a7488',lit:P[6]})}
 ${[...Array(8)].map((_,i)=>`<path d="M${(i-2)*270-72} 566L${(i-2)*270+75} 434L${(i-2)*270+222} 566L${(i-2)*270+196} 560L${(i-2)*270+75} 462L${(i-2)*270-46} 560Z" fill="#fff" opacity=".96"/>`).join('')}
 ${[...Array(6)].map((_,i)=>`<g data-an="puff,60,${2.6+i*.3},${i*.7},${(i-2)*270+213},400"><circle cx="${(i-2)*270+213}" cy="400" r="22" fill="#fff" opacity=".7"/></g>`).join('')}
 <rect x="-700" y="1262" width="2480" height="70" fill="#eef4fa"/><rect x="-700" y="1328" width="2480" height="18" fill="#9aa0a8"/><rect x="-700" y="1344" width="2480" height="700" fill="url(#${u}rd)"/>
 ${[...Array(30)].map((_,i)=>`<ellipse cx="${-200+rn(i)*1500}" cy="${1360+rn(i+40)*160}" rx="${6+rn(i+9)*16}" ry="4" fill="#fff" opacity="${ok?.12:.35}"/>`).join('')}
 <path d="M-700 1352H1800" stroke="#fff" stroke-width="10" opacity=".5" stroke-dasharray="70 60"/>
 <g transform="translate(980 760)"><rect x="-9" y="0" width="18" height="510" fill="#2d3340"/><path d="M0 0Q0 -40 50 -40" stroke="#2d3340" stroke-width="14" fill="none"/><rect x="34" y="-46" width="46" height="26" rx="8" fill="#2d3340"/><ellipse cx="57" cy="-16" rx="20" ry="8" fill="${ok?'#fff4cc':'#ffd27a'}"/>${ok?'':`<path d="M57 -12L10 260H104Z" fill="#ffe7a8" opacity=".18"/>`}<path d="M-12 -2h24" stroke="#fff" stroke-width="8"/></g>
 <g transform="translate(110 1150)"><rect x="0" y="0" width="74" height="112" rx="8" fill="#2f6b4a"/><rect x="-4" y="-10" width="82" height="20" rx="6" fill="#255a3d"/><path d="M-4 -12h82" stroke="#fff" stroke-width="10" stroke-linecap="round"/></g>
 <g data-an="bob,5,1.4,0"><g transform="translate(300 1248)"><ellipse cx="0" cy="0" rx="18" ry="15" fill="#8a5a3a"/><circle cx="14" cy="-12" r="10" fill="#8a5a3a"/><path d="M4 -2Q12 6 20 -2" fill="#e8552f"/><circle cx="17" cy="-14" r="2.4" fill="#111"/><path d="M23 -12l7 2-7 2z" fill="#e2b13a"/><path d="M-16 0l-12 -6" stroke="#5c3a24" stroke-width="5"/></g></g>`;
 if(o.snow!==0)s+=[...Array(46)].map((_,i)=>`<g data-an="fall,${60+rn(i+3)*50},1700,${rn(i+7)*1700}"><circle cx="${-60+rn(i+11)*1200}" cy="${-150+rn(i+13)*40}" r="${3+rn(i+17)*6}" fill="#fff" opacity="${.5+rn(i+19)*.5}"/></g>`).join('');
 return s};
window.SCCAR=(u,o={})=>{const dead=o.dead;return `<g>
 <ellipse cx="320" cy="1442" rx="290" ry="22" fill="#000" opacity=".25"/>
 <path d="M70 1400Q60 1300 120 1290L200 1210Q230 1180 290 1178H430Q480 1180 520 1220L560 1270Q610 1282 600 1340V1400Z" fill="#2e6fd0"/><path d="M70 1340H600" stroke="#1f4f9a" stroke-width="6"/>
 <path d="M215 1222Q238 1196 286 1194H340V1268H170Z" fill="${dead?'#dce9f6':'#9ad0f5'}"/><path d="M356 1194H428Q470 1196 500 1230L524 1268H356Z" fill="${dead?'#dce9f6':'#9ad0f5'}"/>
 ${dead?[...Array(26)].map((_,i)=>`<path d="M${190+rn(i)*320} ${1200+rn(i+5)*60}l${-14+rn(i+9)*28} ${8+rn(i+2)*16}" stroke="#fff" stroke-width="3" opacity=".9"/>`).join('')+`<path d="M130 1294Q140 1270 200 1206Q232 1172 292 1170H428Q482 1172 524 1214L548 1240" stroke="#fff" stroke-width="22" fill="none" stroke-linecap="round"/>`:`<path d="M240 1206L272 1206L230 1262" stroke="#fff" stroke-width="7" opacity=".55"/>`}
 <rect x="330" y="1290" width="40" height="10" rx="5" fill="#173d78"/>
 ${[150,500].map(x=>`<circle cx="${x}" cy="1400" r="52" fill="#1b1d22"/><circle cx="${x}" cy="1400" r="26" fill="#aab3c0"/><circle cx="${x}" cy="1400" r="8" fill="#555"/>`).join('')}
 <rect x="580" y="1300" width="26" height="22" rx="6" fill="${dead?'#f3f0e6':'#fff7c2'}"/>${!dead?`<path d="M606 1310L780 1270V1360Z" fill="#fff7c2" opacity=".35"/>`:''}
 <rect x="62" y="1300" width="18" height="26" rx="5" fill="#e0352b"/>
 ${dead?`<g transform="translate(560 1268) rotate(-38)"><path d="M0 0H-150V-14H0Z" fill="#2a5db8"/></g><path d="M540 1300Q600 1420 680 1360Q720 1340 700 1440" stroke="#e0352b" stroke-width="9" fill="none"/><path d="M552 1296Q640 1460 760 1420" stroke="#111" stroke-width="9" fill="none"/><rect x="694" y="1432" width="18" height="30" rx="4" fill="#e0352b"/><rect x="752" y="1412" width="18" height="30" rx="4" fill="#222"/>`:''}
 ${o.driver?`<g transform="translate(300 1236)"><ellipse cx="0" cy="0" rx="26" ry="30" fill="#9a6440"/><path d="M-24 4Q-24 34 0 38Q24 34 24 4Q14 18 0 18Q-14 18 -24 4Z" fill="#1b120c"/><circle cx="-8" cy="-4" r="4" fill="#111"/><circle cx="12" cy="-4" r="4" fill="#111"/><path d="M-6 14q8 6 16 0" stroke="#fff" stroke-width="3" fill="none"/><path d="M-26 -10Q-24 -36 0 -36Q26 -36 26 -10" fill="#1b120c"/><path d="M-8 34v40h16v-40" fill="#1f2b4a"/></g>`:''}
 ${o.ok?[0,1,2].map(i=>`<g data-an="puff,130,1.6,${i*.53},50,1392"><circle cx="50" cy="1392" r="26" fill="#eef2f7"/></g>`).join(''):''}
 </g>`};
const BEARD=(c)=>`<path d="M-44 6Q-46 58 0 66Q46 58 44 6Q30 34 0 34Q-30 34 -44 6Z" fill="${c}"/>`;
window.SCRIDER=(o={})=>{const sk='#9a6440',ns='#7e4f31';return `<g>
 <!-- scooter -->
 <g><rect x="-110" y="168" width="210" height="20" rx="10" fill="#ff5fa8"/><rect x="-100" y="164" width="190" height="8" rx="4" fill="#ffd1e8"/>
 <circle cx="-96" cy="200" r="20" fill="#7b3ff2"/><circle cx="-96" cy="200" r="8" fill="#e9dcff"/><circle cx="96" cy="200" r="20" fill="#7b3ff2"/><circle cx="96" cy="200" r="8" fill="#e9dcff"/>
 <path d="M90 180L60 -40" stroke="#ff5fa8" stroke-width="16" stroke-linecap="round"/><path d="M20 -44H104" stroke="#c13a7f" stroke-width="16" stroke-linecap="round"/>
 <circle cx="70" cy="40" r="20" fill="#fff"/><path d="M60 34l10 -14 10 14" fill="#ffd43b"/><circle cx="66" cy="44" r="3" fill="#333"/>
 ${[0,1,2,3].map(i=>`<g data-an="sway,${16+i*4},2.4,${i},20,-44"><path d="M20 -44Q${-10-i*6} ${-30+i*12} ${-40-i*10} ${-10+i*16}" stroke="${['#ff5fa8','#ffd43b','#4fd1c5','#b388ff'][i]}" stroke-width="6" fill="none" stroke-linecap="round"/></g>`).join('')}
 <g data-an="sway,8,3.2,0,104,-44"><path d="M104 -44Q132 -24 140 6" stroke="#ffd43b" stroke-width="6" fill="none"/></g></g>
 <!-- legs: front foot on the deck, back leg kicking -->
 <path d="M-14 -36Q30 40 20 90L40 164" stroke="#1f2b4a" stroke-width="36" fill="none" stroke-linecap="round"/><path d="M24 170h44l4 -12h-48z" fill="#111"/>
 <g data-an="sway,22,1.6,0,-20,-36"><path d="M-20 -36Q-70 60 -130 120" stroke="#25335a" stroke-width="36" fill="none" stroke-linecap="round"/><path d="M-150 112l-10 26 44 6 6 -14z" fill="#111"/></g>
 <!-- body hunched forward -->
 <path d="M-50 -40Q-60 -150 20 -200Q70 -220 90 -170L60 -30Z" fill="#1f2b4a"/><path d="M48 -188L62 -120L34 -150Z" fill="#fff"/>
 <g data-an="sway,14,2.8,0,52,-182"><path d="M52 -182L30 -120L44 -110L60 -170Z" fill="#e0352b"/></g>
 <path d="M60 -170Q90 -120 70 -48" stroke="#1f2b4a" stroke-width="30" fill="none" stroke-linecap="round"/><circle cx="72" cy="-44" r="16" fill="${sk}"/>
 <rect x="-62" y="-120" width="60" height="44" rx="6" fill="#6b4226" transform="rotate(-8 -32 -98)"/><path d="M-44 -122q12 -16 24 0" stroke="#4a2d18" stroke-width="6" fill="none"/>
 <!-- head -->
 <g transform="translate(78 -250)"><rect x="-14" y="30" width="28" height="30" fill="${ns}"/><ellipse cx="0" cy="0" rx="50" ry="56" fill="${sk}"/>${BEARD('#1b120c')}<path d="M-14 38q14 6 28 0" stroke="#fff" stroke-width="4" fill="none"/>
 <ellipse cx="-16" cy="-4" rx="8" ry="${o.ok?8:10}" fill="#fff"/><ellipse cx="20" cy="-4" rx="8" ry="${o.ok?8:10}" fill="#fff"/><circle cx="-13" cy="-3" r="4.5" fill="#111"/><circle cx="23" cy="-3" r="4.5" fill="#111"/>
 <path d="M-28 -22l20 ${o.ok?-2:6}M8 ${o.ok?-24:-16}l22 -6" stroke="#1b120c" stroke-width="6" stroke-linecap="round"/>
 ${o.ok?'':`<path d="M44 -30q8 14 0 22q-8 -8 0 -22z" fill="#8fd3ff"/>`}
 <path d="M-52 -14Q-56 -76 0 -80Q58 -78 54 -14Z" fill="#ff7ab8"/><path d="M-30 -66q30 -16 60 0" stroke="#fff" stroke-width="6" fill="none" opacity=".7"/><path d="M-4 -78l10 -34 10 32z" fill="#ffd43b"/><circle cx="-26" cy="-40" r="7" fill="#fff"/><circle cx="28" cy="-44" r="6" fill="#b388ff"/><path d="M-48 -14q-6 26 4 46M50 -14q6 26 -4 46" stroke="#c13a7f" stroke-width="4" fill="none"/></g>
 </g>`};
window.SCKID=(o={})=>{const sk='#b07a50';return `<g>
 <ellipse cx="0" cy="12" rx="70" ry="12" fill="#000" opacity=".2"/>
 <path d="M-26 -60V0M26 -60V0" stroke="#2d2d3a" stroke-width="24" stroke-linecap="round"/><path d="M-40 0h30v-10h-30zM10 0h30v-10h-30z" fill="#111"/>
 <path d="M-58 -70Q-60 -210 0 -214Q60 -210 58 -70Z" fill="#244a8a"/><path d="M-48 -100h96" stroke="#9aa6b8" stroke-width="26"/>
 <rect x="-90" y="-196" width="40" height="96" rx="14" fill="#7b3ff2" opacity=".9"/>
 ${o.crossed?`<path d="M-52 -150Q0 -118 52 -150" stroke="#244a8a" stroke-width="30" fill="none" stroke-linecap="round"/><path d="M-50 -136Q0 -112 50 -136" stroke="#1d3c72" stroke-width="22" fill="none" stroke-linecap="round"/>`:`<path d="M-50 -180Q-80 -120 -60 -80M50 -180Q80 -130 66 -84" stroke="#244a8a" stroke-width="24" fill="none" stroke-linecap="round"/>`}
 <path d="M-46 -206Q0 -186 46 -206L40 -186Q0 -170 -40 -186Z" fill="#e0352b"/><g data-an="sway,6,1.8,0,30,-196"><path d="M30 -196l16 70 20 -4 -14 -66z" fill="#e0352b"/></g>
 <g ${o.crossed?'data-an="sway,4,.6,0,0,-222"':'data-an="sway,5,1.1,0,0,-222"'}><g transform="translate(0 -262)"><ellipse cx="0" cy="0" rx="46" ry="50" fill="${sk}"/><path d="M-46 -4Q-50 -56 0 -58Q50 -56 46 -4Q30 -30 0 -30Q-30 -30 -46 -4Z" fill="#3b2416"/>
 <path d="M-44 -26Q-46 -82 0 -86Q46 -82 44 -26Z" fill="#ffd43b"/><path d="M-46 -26h92" stroke="#e0352b" stroke-width="12"/><circle cx="0" cy="-92" r="16" fill="#e0352b"/>
 ${o.crossed?`<path d="M-24 0h16M10 0h16" stroke="#111" stroke-width="6" stroke-linecap="round"/><path d="M-26 -10h18M8 -12h18" stroke="#3b2416" stroke-width="5"/><path d="M-10 26h20" stroke="#6b2a1c" stroke-width="5" stroke-linecap="round"/>`:`<circle cx="-15" cy="0" r="6" fill="#111"/><circle cx="17" cy="0" r="6" fill="#111"/><path d="M-14 20q14 14 28 0" stroke="#6b2a1c" stroke-width="5" fill="none" stroke-linecap="round"/>`}
 <circle cx="-30" cy="18" r="8" fill="#e8806a" opacity=".5"/><circle cx="30" cy="18" r="8" fill="#e8806a" opacity=".5"/></g></g>
 </g>`};
window.SCBUB=(x,y,w,t,fs=40)=>`<g transform="translate(${x} ${y})"><rect x="0" y="0" width="${w}" height="${fs*2.1}" rx="${fs*.8}" fill="#fff"/><path d="M${w-80} ${fs*2.1-4}l30 44 4 -44z" fill="#fff"/><text x="${w/2}" y="${fs*1.38}" text-anchor="middle" style="font:700 ${fs}px Inter,'Noto Color Emoji'" fill="#16181d">${t}</text></g>`;
})();
