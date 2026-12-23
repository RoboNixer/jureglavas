// FUELKIT (2026-12-23 22:00 REMINDER FOR TOMORROW 'You forgot to book Christmas Eve dinner. So you told her... it's a pop-up restaurant.')
// FUELST(u,{ok}) two sets in one framing:
//   ok=0 A 24H PETROL STATION FORECOURT AT NIGHT: indigo sky + snow, red/white canopy with blinking 'FUEL · 24H' neon (`.fsneon`) and canopy lights,
//        two pumps with ticking price displays, the shop behind (glowing fridges, 'OPEN 24/7' sign, a bored cashier `.fscash` bobbing), an air pump,
//        wet asphalt with neon reflections (`.fsref` shimmer), a parked car, falling snow (`.fssn`).
//   ok=1 A CANDLELIT TRATTORIA: warm brick wall, arched window onto a snowy street, string lights (`.fsbl` twinkle), wine shelf, framed prints,
//        two silhouette diners at the back, a waiter crossing (`.fswait`).
// FSTABLE(ok) the table between the couple: ok=0 a white plastic fold-out table, a paper plate, a SAUSAGE ROLL with a candle stuck in it (`.fsfl` flame),
//        a can of fizzy drink with a straw; ok=1 white cloth, real candles, two plates of pasta, wine.
// FSPART(o) partner standing (deep brown skin, black curly updo, gold hoops, emerald party dress, camel coat over the shoulders), `.fsP` PJFACE moods,
//        o.arms 'cross' (arms crossed) | 'laugh' (hand at the chest).
// FSYOU(o) YOU standing as the 'waiter' (pale skin, ginger quiff, black waistcoat, white shirt, RED BOW TIE, tea towel over the left arm), `.fsY` moods,
//        `.fsArm` presenting arm (rotate it), sweat `.fssw`.
// Reuse: any date night / restaurant / late-night shop / petrol station / 'you passed off the wrong place' story.
(function(){const K='#1d1a24';const R=i=>{const x=Math.sin(i*91.7+3.1)*43758.5453;return x-Math.floor(x)};
window.FUELST=(u,o={})=>{const ok=o.ok;let s='';
 if(!ok){
  s+=`<defs><linearGradient id="${u}sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b0e2a"/><stop offset=".7" stop-color="#1f1d4a"/><stop offset="1" stop-color="#3a2650"/></linearGradient>
  <linearGradient id="${u}gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2a3e"/><stop offset="1" stop-color="#12121e"/></linearGradient>
  <radialGradient id="${u}gl"><stop offset="0" stop-color="#fff6d8" stop-opacity=".55"/><stop offset="1" stop-color="#fff6d8" stop-opacity="0"/></radialGradient></defs>
  <rect width="1080" height="1920" fill="url(#${u}sk)"/>`;
  for(let i=0;i<40;i++)s+=`<circle cx="${R(i)*1080}" cy="${R(i+50)*500}" r="${1.2+R(i+3)*2}" fill="#fff" opacity="${.3+R(i+7)*.6}"/>`;
  // far houses + trees
  s+=`<path d="M0 900L80 840L160 880L240 820L320 870V960H0Z" fill="#15143a"/><path d="M760 960V860L840 800L920 860L1000 820L1080 860V960Z" fill="#15143a"/>`;
  for(let i=0;i<8;i++)s+=`<rect x="${30+R(i+20)*280+(i>3?760:0)}" y="${870+R(i+30)*50}" width="14" height="16" fill="#ffcf73" opacity=".7"/>`;
  // shop building behind
  s+=`<rect x="250" y="640" width="600" height="380" fill="#2c2f52"/><rect x="250" y="620" width="600" height="30" fill="#e52d3a"/>
  <rect x="290" y="700" width="380" height="280" fill="#d9f2ff"/><rect x="290" y="700" width="380" height="280" fill="#8fd3ff" opacity=".35"/>`;
  for(let c=0;c<4;c++){s+=`<rect x="${300+c*92}" y="712" width="84" height="250" fill="#f4fbff" stroke="#9ab" stroke-width="3"/>`;for(let r=0;r<5;r++)s+=`<rect x="${308+c*92}" y="${724+r*48}" width="68" height="34" fill="${['#ff6a6a','#ffd34d','#6ad1ff','#7ae08a','#ff9ad8'][(c+r)%5]}" opacity=".75"/>`}
  s+=`<g class="fscash"><circle cx="560" cy="880" r="30" fill="#e9b48a"/><path d="M520 980Q520 920 560 914Q600 920 600 980Z" fill="#e52d3a"/><path d="M528 870Q530 840 560 838Q592 840 592 872Q575 852 560 856Q540 852 528 870Z" fill="#3a2418"/></g>
  <rect x="700" y="720" width="120" height="300" fill="#1a1c38"/><rect x="712" y="732" width="96" height="276" fill="#8fd3ff" opacity=".25"/>
  <g class="fsopen"><rect x="300" y="664" width="210" height="34" rx="8" fill="#0b0e2a"/><text x="405" y="690" text-anchor="middle" style="font:900 24px Inter" fill="#5cff9a">OPEN 24/7</text></g>`;
  // canopy
  s+=`<rect x="-40" y="360" width="1160" height="110" fill="#f4f4f8"/><rect x="-40" y="420" width="1160" height="26" fill="#e52d3a"/><rect x="-40" y="470" width="1160" height="16" fill="#9a9ab0"/>
  <g class="fsneon"><rect x="330" y="372" width="420" height="44" rx="10" fill="#0b0e2a"/><text x="540" y="406" text-anchor="middle" style="font:900 32px Inter;letter-spacing:4px" fill="#ffd23f">FUEL · 24H</text></g>`;
  for(let i=0;i<6;i++)s+=`<rect x="${70+i*180}" y="486" width="110" height="12" rx="6" fill="#fff6d8"/><ellipse cx="${125+i*180}" cy="640" rx="150" ry="200" fill="url(#${u}gl)"/>`;
  s+=`<rect x="80" y="486" width="34" height="620" fill="#d8d8e4"/><rect x="966" y="486" width="34" height="620" fill="#d8d8e4"/>`;
  // ground
  s+=`<path d="M0 1020H1080V1920H0Z" fill="url(#${u}gr)"/><path d="M0 1020H1080V1036H0Z" fill="#e9e6f2"/>`;
  for(let i=0;i<10;i++)s+=`<rect x="${i*120}" y="${1300+(i%2)*10}" width="60" height="10" fill="#f2f2f2" opacity=".25"/>`;
  s+=`<g class="fsref"><rect x="350" y="1060" width="380" height="18" fill="#ffd23f" opacity=".18"/><rect x="250" y="1120" width="600" height="10" fill="#e52d3a" opacity=".16"/><rect x="400" y="1180" width="300" height="8" fill="#5cff9a" opacity=".14"/></g>`;
  // pumps
  const pump=(x,n)=>`<g transform="translate(${x} 1060)"><rect x="-70" y="-360" width="140" height="360" rx="14" fill="#e52d3a"/><rect x="-70" y="-360" width="140" height="56" rx="14" fill="#f4f4f8"/><text x="0" y="-322" text-anchor="middle" style="font:900 28px Inter" fill="#e52d3a">${n}</text>
   <rect x="-50" y="-290" width="100" height="70" rx="6" fill="#0b0e2a"/><text class="fsdig" x="0" y="-245" text-anchor="middle" style="font:700 30px monospace" fill="#ffb03a">1.62</text>
   <rect x="-50" y="-200" width="100" height="120" rx="8" fill="#b81d2a"/><path d="M60 -180Q110 -170 104 -60Q100 0 60 10" stroke="#1d1a24" stroke-width="10" fill="none"/><rect x="40" y="-200" width="34" height="70" rx="8" fill="#1d1a24"/>
   <rect x="-86" y="0" width="172" height="20" rx="6" fill="#9a9ab0"/></g>`;
  s+=pump(150,'1')+pump(930,'2');
  // car + air pump + bin
  s+=`<g transform="translate(-60 1010)"><path d="M0 0V-80Q20 -150 110 -150H170Q230 -150 250 -80V0Z" fill="#2f6bd9"/><rect x="40" y="-130" width="80" height="50" rx="8" fill="#8fd3ff" opacity=".7"/><circle cx="60" cy="0" r="26" fill="#111"/><circle cx="200" cy="0" r="26" fill="#111"/><rect x="236" y="-60" width="20" height="14" fill="#ffd23f"/></g>
  <g transform="translate(870 1010)"><rect x="-26" y="-110" width="52" height="110" rx="8" fill="#2aa36a"/><text x="0" y="-80" text-anchor="middle" style="font:900 18px Inter" fill="#fff">AIR</text></g>`;
  for(let i=0;i<46;i++)s+=`<circle class="fssn" data-i="${i}" cx="${R(i+200)*1080}" cy="${R(i+300)*1500+200}" r="${3+R(i+9)*5}" fill="#fff"/>`;
 }else{
  s+=`<defs><radialGradient id="${u}gl"><stop offset="0" stop-color="#ffcf73" stop-opacity=".55"/><stop offset="1" stop-color="#ffcf73" stop-opacity="0"/></radialGradient>
  <pattern id="${u}br" width="120" height="60" patternUnits="userSpaceOnUse"><rect width="120" height="60" fill="#8a3a22"/><rect x="2" y="2" width="56" height="26" rx="3" fill="#a84a2c"/><rect x="62" y="2" width="56" height="26" rx="3" fill="#9c4428"/><rect x="-28" y="32" width="56" height="26" rx="3" fill="#a24828"/><rect x="32" y="32" width="56" height="26" rx="3" fill="#b0522e"/><rect x="92" y="32" width="56" height="26" rx="3" fill="#9a4226"/></pattern>
  <linearGradient id="${u}win" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14184a"/><stop offset="1" stop-color="#3a4a9a"/></linearGradient></defs>
  <rect width="1080" height="1920" fill="url(#${u}br)"/><rect width="1080" height="1920" fill="#2a0e08" opacity=".25"/>
  <g transform="translate(540 620)"><path d="M-200 300V-60Q-200 -240 0 -240Q200 -240 200 -60V300Z" fill="url(#${u}win)"/><path d="M-200 260Q0 220 200 260V300H-200Z" fill="#eef2ff"/>
   <path d="M-200 220L-140 150L-90 190L-30 120L40 180L110 130L200 200V260H-200Z" fill="#0e1240"/>${[[-120,170],[20,150],[130,175]].map(([x,y])=>`<rect x="${x}" y="${y}" width="18" height="18" fill="#ffcf73"/>`).join('')}
   <g class="fswsn">${Array.from({length:14},(_,i)=>`<circle data-i="${i}" cx="${-180+R(i+500)*360}" cy="${-200+R(i+520)*420}" r="${3+R(i)*3}" fill="#fff"/>`).join('')}</g>
   <path d="M-220 300V-60Q-220 -262 0 -262Q220 -262 220 -60V300" stroke="#f3e6c8" stroke-width="26" fill="none"/><path d="M0 -262V300M-220 40H220" stroke="#f3e6c8" stroke-width="12"/><rect x="-250" y="296" width="500" height="26" rx="8" fill="#f3e6c8"/></g>`;
  // shelves + prints
  s+=`<g transform="translate(110 520)"><rect x="-10" y="0" width="160" height="14" fill="#5a3018"/><rect x="-10" y="140" width="160" height="14" fill="#5a3018"/>${[0,1,2,3].map(i=>`<g transform="translate(${10+i*36} 0)"><rect x="-10" y="-90" width="22" height="90" rx="6" fill="${['#1f5a2a','#5a1420','#2a4a1a','#6a1a28'][i]}"/><rect x="-6" y="-60" width="14" height="22" fill="#f3e6c8"/></g><g transform="translate(${10+i*36} 140)"><rect x="-10" y="-80" width="22" height="80" rx="6" fill="${['#5a1420','#1f5a2a','#6a1a28','#2a4a1a'][i]}"/></g>`).join('')}</g>
  <g transform="translate(900 560)"><rect x="-80" y="-100" width="160" height="200" fill="#e9b949"/><rect x="-64" y="-84" width="128" height="168" fill="#f8e2c0"/><path d="M-64 60L-20 0L10 30L64 -30V84H-64Z" fill="#3a8a5a"/><circle cx="30" cy="-40" r="16" fill="#e5432d"/></g>`;
  // string lights
  s+=`<path d="M-20 300Q540 440 1100 300" stroke="#2a1408" stroke-width="4" fill="none"/>`;
  for(let i=0;i<20;i++){const x=-20+i*58,k=(x+20)/1120,y=300+Math.sin(k*Math.PI)*120;s+=`<circle class="fsbl" data-i="${i}" cx="${x}" cy="${(y+12).toFixed(1)}" r="11" fill="#ffd98a"/><circle class="fsbl" data-i="${i}" cx="${x}" cy="${(y+12).toFixed(1)}" r="30" fill="#ffcf73" opacity=".25"/>`}
  // back diners (silhouettes) + waiter
  s+=`<g opacity=".8"><rect x="60" y="960" width="230" height="16" rx="6" fill="#f3e6c8"/><circle cx="90" cy="880" r="34" fill="#3a1a10"/><path d="M50 970Q50 920 90 912Q130 920 130 970Z" fill="#3a1a10"/><circle cx="260" cy="884" r="32" fill="#3a1a10"/><path d="M222 970Q222 922 260 916Q298 922 298 970Z" fill="#3a1a10"/><circle cx="175" cy="940" r="16" fill="url(#${u}gl)"/></g>
  <g class="fswait"><circle cx="0" cy="840" r="30" fill="#2a120a"/><path d="M-40 1000V900Q-40 876 0 872Q40 876 40 900V1000Z" fill="#f3e6c8"/><path d="M-40 940H40V1000H-40Z" fill="#1d1a24"/><ellipse cx="50" cy="880" rx="44" ry="8" fill="#e9e6e0"/></g>`;
  s+=`<path d="M0 1020H1080V1920H0Z" fill="#5a2a16"/>${Array.from({length:9},(_,i)=>`<path d="M${i*130} 1020V1920" stroke="#4a2010" stroke-width="5"/>`).join('')}<rect y="1010" width="1080" height="20" fill="#3a1608"/>`;
  for(let i=0;i<6;i++)s+=`<circle class="fsht" data-i="${i}" cx="${220+R(i+600)*640}" cy="${480+R(i+610)*400}" r="5" fill="#fff3c4"/>`;
 }
 return s};
window.FSTABLE=(ok)=>{if(!ok)return `<g><ellipse cx="0" cy="250" rx="230" ry="20" fill="#000" opacity=".3"/><path d="M-160 20L-190 250M160 20L190 250M-120 20L-60 250M120 20L60 250" stroke="#c9c9d6" stroke-width="10"/>
 <rect x="-200" y="-10" width="400" height="34" rx="10" fill="#f4f4f8"/><rect x="-200" y="18" width="400" height="8" fill="#c9c9d6"/>
 <ellipse cx="-30" cy="-12" rx="110" ry="20" fill="#fff"/><ellipse cx="-30" cy="-14" rx="90" ry="14" fill="#e8e8ee"/>
 <path d="M-110 -18Q-112 -70 -30 -72Q50 -70 50 -18Q-30 -6 -110 -18Z" fill="#e0a24a"/>${[-80,-50,-20,10].map(x=>`<path d="M${x} -64Q${x+10} -40 ${x} -20" stroke="#b8741f" stroke-width="5" fill="none"/>`).join('')}<path d="M-100 -40Q-30 -56 40 -40" stroke="#f6d08a" stroke-width="6" fill="none"/>
 <rect x="-42" y="-160" width="20" height="96" rx="5" fill="#fff8ec"/><rect x="-42" y="-160" width="20" height="96" rx="5" fill="#ff5a6a" opacity=".25"/><path d="M-32 -160V-172" stroke="#222" stroke-width="3"/>
 <g class="fsfl" transform="translate(-32 -172)"><circle r="40" fill="#ffe49a" opacity=".35"/><path d="M0 -40Q20 -14 0 2Q-20 -14 0 -40Z" fill="#ffb020"/><path d="M0 -24Q9 -9 0 0Q-9 -9 0 -24Z" fill="#fff3c4"/></g>
 <g transform="translate(120 -10)"><rect x="-22" y="-80" width="44" height="80" rx="8" fill="#2a8adf"/><rect x="-22" y="-56" width="44" height="22" fill="#fff"/><path d="M6 -80L18 -140" stroke="#ff5a6a" stroke-width="6"/></g>
 <g transform="translate(-160 -10)"><rect x="-10" y="-60" width="20" height="60" rx="4" fill="#e52d3a"/><rect x="-6" y="-72" width="12" height="14" fill="#f4f4f8"/></g></g>`;
 return `<g><ellipse cx="0" cy="250" rx="260" ry="22" fill="#000" opacity=".3"/><path d="M-230 0H230L250 240H-250Z" fill="#fbf6ec"/><path d="M-250 240H250V252H-250Z" fill="#e9dfcc"/><rect x="-240" y="-14" width="480" height="24" rx="8" fill="#fff"/>
 ${[-110,110].map(x=>`<g transform="translate(${x} -12)"><ellipse rx="86" ry="18" fill="#fff"/><ellipse rx="66" ry="12" fill="#f0e8da"/><path d="M-50 -6Q-40 -40 0 -42Q40 -40 50 -6Z" fill="#f2c14e"/>${[-30,-10,10,30].map(xx=>`<path d="M${xx} -36Q${xx+12} -22 ${xx} -8" stroke="#d99a2a" stroke-width="5" fill="none"/>`).join('')}<circle cx="-12" cy="-30" r="8" fill="#d8341f"/><circle cx="16" cy="-26" r="7" fill="#d8341f"/><path d="M-6 -40Q4 -50 14 -40" stroke="#3a9a4a" stroke-width="6" fill="none"/></g>`).join('')}
 ${[-30,30].map((x,i)=>`<g transform="translate(${x} -16)"><rect x="-8" y="-90" width="16" height="90" rx="4" fill="#fff8ec"/><path d="M0 -90V-100" stroke="#222" stroke-width="3"/><g class="fsfl" transform="translate(0 -100)"><circle r="36" fill="#ffe49a" opacity=".35"/><path d="M0 -34Q17 -12 0 2Q-17 -12 0 -34Z" fill="#ffb020"/><path d="M0 -20Q8 -8 0 0Q-8 -8 0 -20Z" fill="#fff3c4"/></g></g>`).join('')}
 <g transform="translate(190 -12)"><path d="M-18 -110Q-26 -60 0 -50Q26 -60 18 -110Z" fill="#fff" opacity=".7"/><path d="M-16 -86Q-22 -60 0 -54Q22 -60 16 -86Z" fill="#8a1428"/><path d="M0 -50V0M-18 0H18" stroke="#fff" stroke-width="5" opacity=".8"/></g>
 <g transform="translate(-200 -12)"><rect x="-14" y="-130" width="28" height="130" rx="10" fill="#1f4a2a"/><rect x="-8" y="-160" width="16" height="34" fill="#1f4a2a"/><rect x="-14" y="-90" width="28" height="36" fill="#f3e6c8"/></g></g>`};
window.FSPART=(o={})=>{const sk='#7a4a30',m=o.arms||'cross';
 let s=`<path d="M-140 -40Q-170 200 -150 640H150Q170 200 140 -40Q120 -110 40 -110H-40Q-120 -110 -140 -40Z" fill="#c69a64"/><path d="M-70 -100L-40 640H40L70 -100Z" fill="#127a54"/><path d="M-40 -100Q0 -60 40 -100" stroke="#0c5a3c" stroke-width="8" fill="none"/>
 <rect x="-80" y="640" width="54" height="54" rx="12" fill="#1d1a24"/><rect x="26" y="640" width="54" height="54" rx="12" fill="#1d1a24"/><rect x="-24" y="-150" width="48" height="54" fill="${sk}"/>
 <circle cx="0" cy="-200" r="90" fill="${sk}"/><g class="fsP" transform="translate(0 -200) scale(.9)">${window.PJFACE('#1a0e08',sk,'#9a2a3a')}</g>
 ${Array.from({length:12},(_,i)=>{const a=-Math.PI*(.05+.9*i/11);return `<circle cx="${(Math.cos(a)*92).toFixed(1)}" cy="${(-226+Math.sin(a)*70).toFixed(1)}" r="34" fill="#1a0e08"/>`}).join('')}
 ${Array.from({length:7},(_,i)=>`<circle cx="${-48+i*16}" cy="${-330-Math.sin(i/6*Math.PI)*30}" r="30" fill="#1a0e08"/>`).join('')}
 <circle cx="-90" cy="-168" r="14" fill="none" stroke="#f2c14e" stroke-width="5"/><circle cx="90" cy="-168" r="14" fill="none" stroke="#f2c14e" stroke-width="5"/>`;
 if(m=='cross')s+=`<path d="M-130 0Q-150 120 -40 150Q60 160 120 110" stroke="#c69a64" stroke-width="54" fill="none" stroke-linecap="round"/><path d="M130 0Q150 120 40 140Q-60 150 -110 100" stroke="#b8894f" stroke-width="54" fill="none" stroke-linecap="round"/><circle cx="118" cy="104" r="24" fill="${sk}"/><circle cx="-108" cy="96" r="24" fill="${sk}"/>`;
 else s+=`<path d="M-130 0Q-160 140 -60 200" stroke="#c69a64" stroke-width="54" fill="none" stroke-linecap="round"/><circle cx="-56" cy="204" r="24" fill="${sk}"/><path d="M130 0Q140 80 40 40" stroke="#b8894f" stroke-width="54" fill="none" stroke-linecap="round"/><circle cx="34" cy="36" r="24" fill="${sk}"/>`;
 return s};
window.FSYOU=(o={})=>{const sk='#f2c7a8';
 let s=`<path d="M-120 -40Q-140 200 -120 640H120Q140 200 120 -40Q104 -110 40 -110H-40Q-104 -110 -120 -40Z" fill="#fbfbff"/><path d="M-110 -30Q-124 200 -100 420H100Q124 200 110 -30Q60 0 30 -90H-30Q-60 0 -110 -30Z" fill="#1d1a2e"/><path d="M-30 -90L0 60L30 -90" fill="#fbfbff"/>
 ${[120,200,280].map(y=>`<circle cx="0" cy="${y}" r="8" fill="#c9a24a"/>`).join('')}<path d="M-100 420H100V640H-100Z" fill="#1d1a2e"/><path d="M0 440V640" stroke="#0e0c18" stroke-width="6"/>
 <rect x="-86" y="640" width="60" height="50" rx="12" fill="#0e0c18"/><rect x="26" y="640" width="60" height="50" rx="12" fill="#0e0c18"/>
 <g transform="translate(0 -96)"><path d="M0 0L-44 -24V24Z" fill="#e5172e"/><path d="M0 0L44 -24V24Z" fill="#e5172e"/><circle r="12" fill="#b80f22"/></g>
 <path d="M-120 -10Q-160 120 -100 210" stroke="#fbfbff" stroke-width="54" fill="none" stroke-linecap="round"/><circle cx="-96" cy="220" r="26" fill="${sk}"/><path d="M-150 120L-80 120L-70 300L-140 290Z" fill="#f2f2f2" stroke="#e5172e" stroke-width="5" stroke-dasharray="10 8"/>
 <rect x="-24" y="-150" width="48" height="54" fill="${sk}"/><circle cx="0" cy="-200" r="88" fill="${sk}"/>
 <g class="fsY" transform="translate(0 -204) scale(.86)">${window.PJFACE('#b5541e',sk,'#a8443a')}</g>
 <path d="M-84 -230Q-90 -330 10 -334Q100 -330 92 -250Q60 -300 -10 -300Q-40 -260 -84 -230Z" fill="#c8601e"/><path d="M-30 -300Q20 -380 100 -330Q60 -350 30 -300Z" fill="#d8702a"/>
 <circle cx="-38" cy="-206" r="30" fill="rgba(255,255,255,.1)" stroke="#2a2040" stroke-width="5"/><circle cx="38" cy="-206" r="30" fill="rgba(255,255,255,.1)" stroke="#2a2040" stroke-width="5"/><path d="M-8 -206H8" stroke="#2a2040" stroke-width="5"/>
 <g class="fssw"><path d="M92 -270Q106 -244 92 -230Q78 -244 92 -270Z" fill="#9fdcff"/></g>
 <g class="fsArm" transform="translate(110 -20)"><path d="M0 0Q-80 60 -200 40" stroke="#fbfbff" stroke-width="54" fill="none" stroke-linecap="round"/><g transform="translate(-214 38)"><circle r="28" fill="${sk}"/><path d="M-10 -26L-36 -50M0 -28L-14 -60M10 -24L8 -56" stroke="${sk}" stroke-width="14" stroke-linecap="round"/></g></g>`;
 return s};
})();
