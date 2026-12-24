// TEAKIT (2026-12-24 20:00 STORY 2 'Christmas lunch. Nobody put the dishwasher on... so it's served on the toy tea set.'): drawings for reel.html kind `teaparty`
// and theme `teatime` (blush-pink tea-label caption strips, mint edge, berry highlight).
// TPROOM(u,{ok}) = CHRISTMAS DAY KITCHEN-DINER in DAYLIGHT (world coords 1080x1920): blush-pink wall with mint polka hearts, a big white window on the left
//   (x 110..430, y 360..860) onto a sunny snowy garden (snowman, robin on the fence, fir, falling flakes .tpsn), a paper-chain garland (.tppc sways),
//   mint wall cupboards + a wall clock at 13:00, a fridge with kid drawings (right), and on the right edge the OPEN DISHWASHER (x 880..1080) whose rack is full of
//   dirty plates with gravy smears (ok=0) or shining clean plates + a green 'CLEAN ✓' light (ok=1). Gentle sun shafts (.tpsun) from the window.
// TPTABLE(o) = front layer: mint gingham cloth (top y 1170..1250, drape to 1440), crackers, a pine centrepiece with a red candle (.tpfl flickers). Draw OVER people.
// TPPLAT(o) = table-top food in front of the table, origin = centre (540,1262). o.real 0 = the kid's PINK TOY TEA SET: a huge roast turkey balanced on one
//   tiny pink toy saucer, thimble plates with ONE sprout / ONE roast potato each, a little pink teapot labelled 'GRAVY', a toy sugar bowl of peas.
//   o.real 1 = proper white plates with full Christmas dinners, the turkey on a big platter, a gravy boat with steam (.tpst).
// TPGRAN(o) = Grandad: bald with white side tufts, big white moustache, round specs, brown cardigan over a red check shirt, a yellow paper crown.
//   Origin = floor, head 0,-610 (.vhd, PJFACE). Moods on '.tpG': dead (holds a TINY pink teacup at his chin, little finger out, deadpan) | cheese (arms up).
// TPYOU(o) = YOU: deep-brown skin, short black curls, neat beard, green reindeer jumper, a red paper crown. Origin = floor, head 0,-640.
//   Moods on '.tpY': nerv (ta-da arms + sweat .tpsw) | cheese (thumbs up).
(function(){const K='#2a1a2a',ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
 const g=(m,c)=>`<g class="md" data-m="${m}">${c}</g>`;
 const heart=(x,y)=>`<path transform="translate(${x} ${y})" d="M0 8C-14 -2 -12 -14 -4 -14C0 -14 0 -10 0 -10C0 -10 0 -14 4 -14C12 -14 14 -2 0 8Z" fill="#9fdcc6" opacity=".7"/>`;
 const crown=(c,w=170)=>`<path d="M${-w/2} 0L${-w/2} -50L${-w/4} -20L0 -60L${w/4} -20L${w/2} -50L${w/2} 0Z" fill="${c}"/><path d="M${-w/2} 0H${w/2}" stroke="#000" stroke-opacity=".12" stroke-width="8"/>`;
 window.TPROOM=(u,o={})=>{const ok=o.ok;
  const hearts=[...Array(10)].map((_,r)=>[...Array(9)].map((_,c)=>heart(-220+c*170+(r%2)*85,-150+r*130)).join('')).join('');
  const plate=(x,y,dirty)=>`<g transform="translate(${x} ${y})"><ellipse rx="16" ry="54" fill="${dirty?'#efe6da':'#ffffff'}" stroke="#cfc6ba" stroke-width="3"/>${dirty?`<path d="M-8 -30Q4 -10 -6 10Q6 24 -2 40" stroke="#8a5a2a" stroke-width="7" fill="none" opacity=".8"/><circle cx="4" cy="-12" r="5" fill="#4a8a3a"/>`:`<path d="M-6 -36V30" stroke="#fff" stroke-width="5" opacity=".9"/>`}</g>`;
  const chain=[...Array(14)].map((_,i)=>`<ellipse cx="${-20+i*40}" cy="${332+Math.sin(i/13*Math.PI)*40}" rx="22" ry="13" fill="none" stroke="${['#e8456a','#2fae7a','#ffcf3f','#4aa8e8'][i%4]}" stroke-width="9"/>`).join('');
  return `<defs><linearGradient id="${u}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f9d9dc"/><stop offset="1" stop-color="#f4c6cc"/></linearGradient>
   <linearGradient id="${u}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd0f4"/><stop offset="1" stop-color="#e6f6ff"/></linearGradient>
   <linearGradient id="${u}r" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff8d8" stop-opacity=".55"/><stop offset="1" stop-color="#fff8d8" stop-opacity="0"/></linearGradient>
   <clipPath id="${u}c"><rect x="122" y="372" width="296" height="476"/></clipPath></defs>
  <rect x="-900" y="-700" width="2900" height="2700" fill="url(#${u}w)"/>${hearts}
  <rect x="-900" y="1010" width="2900" height="1200" fill="#bfe8da"/>${[...Array(30)].map((_,i)=>`<rect x="${-900+i*100}" y="1010" width="8" height="1200" fill="#a8dcc8"/>`).join('')}<rect x="-900" y="1000" width="2900" height="16" fill="#fff"/>
  <g clip-path="url(#${u}c)"><rect x="122" y="372" width="296" height="476" fill="url(#${u}s)"/><circle cx="360" cy="440" r="34" fill="#fff6c0"/><circle cx="360" cy="440" r="70" fill="#fff6c0" opacity=".3"/>
   <path d="M110 700Q200 640 300 690Q380 650 430 690V860H110Z" fill="#ffffff"/><path d="M150 640L190 540L230 640Z" fill="#2f7a52"/><path d="M140 700L190 590L240 700Z" fill="#2f7a52"/><path d="M140 700L190 590L240 700Z" fill="#fff" opacity=".25"/>
   <g transform="translate(330 760)"><circle cy="20" r="44" fill="#fff"/><circle cy="-44" r="30" fill="#fff"/><circle cx="-9" cy="-50" r="4" fill="${K}"/><circle cx="9" cy="-50" r="4" fill="${K}"/><path d="M0 -42L22 -38L0 -34Z" fill="#ff8a2a"/><rect x="-26" y="-82" width="52" height="10" fill="${K}"/><rect x="-18" y="-112" width="36" height="32" fill="${K}"/><path d="M-30 -20Q0 -6 30 -20" stroke="#e8456a" stroke-width="10" fill="none"/></g>
   <rect x="110" y="800" width="320" height="10" fill="#9a6a3a"/>${[130,180,230,280,330,380].map(x=>`<rect x="${x}" y="770" width="12" height="60" fill="#b07a42"/>`).join('')}
   <g class="tprb" transform="translate(250 770)"><ellipse cx="0" cy="-14" rx="16" ry="14" fill="#7a4a2a"/><circle cx="8" cy="-26" r="10" fill="#7a4a2a"/><path d="M-4 -20Q4 -6 14 -18Q8 -6 -4 -6Z" fill="#e8452a"/><circle cx="11" cy="-28" r="2.5" fill="${K}"/><path d="M17 -27L24 -25L17 -23Z" fill="#ffb02a"/></g>
   <g class="tpsn" fill="#fff">${[...Array(18)].map((_,i)=>`<circle data-i="${i}" r="${3+(i*7%4)}"/>`).join('')}</g></g>
  <path fill-rule="evenodd" d="M108 358H432V862H108ZM122 372V604H263V372ZM277 372V604H418V372ZM122 618V848H263V618ZM277 618V848H418V618Z" fill="#ffffff"/>
  <rect x="92" y="858" width="356" height="26" rx="6" fill="#fff"/><g transform="translate(150 830)"><path d="M0 0Q-10 -30 6 -50Q24 -30 10 0Z" fill="#3fae4a"/><rect x="-14" y="0" width="34" height="28" rx="6" fill="#e8456a"/></g>
  <path class="tpsun" d="M420 380L1000 1180H720L410 840Z" fill="url(#${u}r)"/>
  ${chain}
  <g transform="translate(470 60)">${[0,1,2].map(i=>`<rect x="${i*170}" y="0" width="160" height="230" rx="10" fill="#9fdcc6" stroke="#fff" stroke-width="6"/><circle cx="${i*170+130}" cy="200" r="9" fill="#fff"/>`).join('')}</g>
  <g transform="translate(640 470)"><circle r="76" fill="#fff" stroke="#e8456a" stroke-width="12"/>${[...Array(12)].map((_,i)=>`<rect x="-3" y="-64" width="6" height="14" fill="#e8b0b8" transform="rotate(${i*30})"/>`).join('')}${ln('M0 0V-52','#3a2a3a',8)}${ln('M0 0L0 -36','#3a2a3a',10,'transform="rotate(0)"')}<circle r="8" fill="#e8456a"/></g>
  <g transform="translate(900 300)"><rect x="-130" y="0" width="260" height="700" rx="26" fill="#ffffff" stroke="#e0d0d4" stroke-width="6"/><rect x="-130" y="250" width="260" height="8" fill="#e0d0d4"/><rect x="-110" y="40" width="10" height="140" rx="5" fill="#d0c0c4"/>
   <g transform="translate(-40 300) rotate(-6)"><rect x="-60" y="-50" width="120" height="100" fill="#fffbe0"/><circle cx="-20" cy="-10" r="20" fill="#ffcf3f"/><path d="M-50 40L-10 0L20 30L40 10L60 40Z" fill="#3fae4a"/></g>
   <g transform="translate(50 420) rotate(5)"><rect x="-56" y="-60" width="112" height="120" fill="#e6f4ff"/><path d="M-30 30L0 -40L30 30Z" fill="#2f7a52"/><path d="M0 -50L6 -40H-6Z" fill="#ffcf3f"/></g></g>
  <g transform="translate(880 900)"><rect x="0" y="0" width="320" height="270" fill="#ffffff" stroke="#e0d0d4" stroke-width="5"/><rect x="0" y="0" width="320" height="30" fill="#dfe4ea"/><circle cx="40" cy="15" r="7" fill="${ok?'#2fd07a':'#c8ccd4'}"/>${ok?`<text x="56" y="23" font-family="Inter" font-weight="900" font-size="20" fill="#1f9a5a">CLEAN ✓</text>`:''}
   <rect x="10" y="40" width="300" height="160" fill="#3a3f4a"/>${[0,1,2,3,4,5,6].map(i=>plate(40+i*38,120,!ok)).join('')}
   <path d="M-10 270L330 270L360 330H-40Z" fill="#c8ccd4"/><path d="M-30 300H350" stroke="#9aa0aa" stroke-width="6"/></g>`};
 window.TPTABLE=(o={})=>{const cand=(x,h)=>`<rect x="${x-12}" y="${1190-h}" width="24" height="${h}" rx="4" fill="#e8243c"/><path class="tpfl" style="transform-origin:${x}px ${1190-h}px" d="M${x} ${1190-h-38}Q${x+12} ${1190-h-14} ${x} ${1190-h}Q${x-12} ${1190-h-14} ${x} ${1190-h-38}Z" fill="#ffc24a"/>`;
  const ging=[...Array(26)].map((_,i)=>`<rect x="${-160+i*56}" y="1180" width="28" height="520" fill="#9fdcc6" opacity=".55"/>`).join('')+[...Array(11)].map((_,i)=>`<rect x="-160" y="${1200+i*48}" width="1460" height="22" fill="#9fdcc6" opacity=".45"/>`).join('');
  return `<path d="M-120 1180Q540 1150 1200 1180L1260 1700H-180Z" fill="#ffffff"/>${ging}<path d="M-120 1180Q540 1150 1200 1180L1206 1214Q540 1186 -126 1214Z" fill="#e6f4ee"/>
  <g transform="translate(150 1180)"><path d="M-70 10Q0 -30 70 10Z" fill="#2f7a52"/><circle cx="-20" cy="-4" r="10" fill="#e8243c"/><circle cx="14" cy="-8" r="9" fill="#e8243c"/></g>${cand(150,90)}
  <g transform="translate(150 1226) rotate(-8)"><rect x="-60" y="-12" width="120" height="24" rx="10" fill="#e8456a"/><rect x="-14" y="-14" width="28" height="28" fill="#ffcf3f"/></g>
  <g transform="translate(940 1226) rotate(6)"><rect x="-60" y="-12" width="120" height="24" rx="10" fill="#2fae7a"/><rect x="-14" y="-14" width="28" height="28" fill="#ffcf3f"/></g>`};
 const toyPlate=(x,y,food)=>`<g transform="translate(${x} ${y})"><ellipse cx="0" cy="6" rx="40" ry="11" fill="#000" opacity=".15"/><ellipse rx="38" ry="11" fill="#ff8fb8"/><ellipse rx="27" ry="7" fill="#ffc4da"/>${[0,1,2,3,4,5].map(i=>`<circle cx="${(32*Math.cos(i*1.05)).toFixed(0)}" cy="${(9*Math.sin(i*1.05)).toFixed(0)}" r="2.5" fill="#fff"/>`).join('')}${food}</g>`;
 const sprout=`<circle cy="-10" r="11" fill="#5aa83a"/><path d="M-8 -12Q0 -20 8 -12" stroke="#3a7a2a" stroke-width="3" fill="none"/>`;
 const potato=`<ellipse cy="-10" rx="15" ry="11" fill="#e8b04a"/><ellipse cx="-4" cy="-14" rx="6" ry="3" fill="#ffe08a"/>`;
 const turkey=(s)=>`<g transform="scale(${s})"><ellipse cx="0" cy="-60" rx="150" ry="86" fill="#c8823a"/><ellipse cx="-30" cy="-90" rx="80" ry="34" fill="#e0a45a" opacity=".8"/>${[-1,1].map(d=>`<g transform="translate(${d*120} -40) rotate(${d*-30})"><ellipse rx="40" ry="62" fill="#b8722e"/><rect x="-10" y="-96" width="20" height="44" rx="8" fill="#fff8e8"/><circle cx="-10" cy="-96" r="11" fill="#fff8e8"/><circle cx="10" cy="-96" r="11" fill="#fff8e8"/></g>`).join('')}</g>`;
 window.TPPLAT=(o={})=>{if(!o.real){
   return `<g transform="translate(0 -40) scale(1.3)">${toyPlate(-210,10,sprout)}${toyPlate(210,10,potato)}${toyPlate(-120,50,potato)}${toyPlate(120,50,sprout)}
    <g transform="translate(0 30)"><ellipse cx="0" cy="12" rx="60" ry="14" fill="#000" opacity=".2"/><ellipse rx="54" ry="14" fill="#ff8fb8"/><ellipse rx="38" ry="9" fill="#ffc4da"/><g class="tptk" transform="translate(0 -4)"><g transform="scale(.42)">${turkey(1)}</g></g></g>
    <g transform="translate(-300 -10)"><path d="M-36 0Q-40 -60 0 -62Q40 -60 36 0Z" fill="#ff8fb8"/><path d="M36 -40Q70 -46 64 -70" stroke="#ff8fb8" stroke-width="9" fill="none"/><path d="M-36 -30Q-60 -20 -54 0" stroke="#ff8fb8" stroke-width="9" fill="none"/><circle cy="-66" r="9" fill="#ff5f98"/><rect x="-28" y="-40" width="56" height="20" rx="6" fill="#fff"/><text x="0" y="-25" font-family="Inter" font-weight="900" font-size="15" fill="#c2185b" text-anchor="middle">GRAVY</text></g>
    <g transform="translate(300 0)"><path d="M-30 -30H30Q28 4 0 6Q-28 4 -30 -30Z" fill="#ff8fb8"/>${[[-12,-34],[0,-40],[12,-34],[-6,-44],[8,-46]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="7" fill="#6ac04a"/>`).join('')}</g>
    <g transform="translate(0 96) rotate(-2)"><rect x="-70" y="-20" width="140" height="40" rx="8" fill="#fff"/><text x="0" y="7" font-family="Inter" font-weight="900" font-size="18" fill="#c2185b" text-anchor="middle">ELLA'S TEA SET ☕</text></g></g>`}
  const big=(x,y)=>`<g transform="translate(${x} ${y})"><ellipse cx="0" cy="6" rx="96" ry="22" fill="#000" opacity=".15"/><ellipse rx="92" ry="22" fill="#fff" stroke="#e0d8d0" stroke-width="3"/><ellipse rx="70" ry="15" fill="#f6f2ee"/><ellipse cx="-24" cy="-8" rx="22" ry="12" fill="#e8b04a"/><circle cx="14" cy="-8" r="11" fill="#5aa83a"/><circle cx="30" cy="-4" r="10" fill="#5aa83a"/><ellipse cx="0" cy="2" rx="26" ry="8" fill="#e0d0b0"/></g>`;
  return `<g transform="translate(0 -30)">${big(-250,30)}${big(250,30)}
   <g transform="translate(0 24)"><ellipse cx="0" cy="14" rx="210" ry="40" fill="#000" opacity=".18"/><ellipse rx="200" ry="44" fill="#fff" stroke="#e0d8d0" stroke-width="4"/><g transform="translate(0 0)">${turkey(1)}</g>${[[-150,10],[150,14],[-90,30],[90,30]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="13" fill="#e8243c"/>`).join('')}</g>
   <g transform="translate(-380 20)"><path d="M-50 -20Q0 20 50 -20L70 -40Q20 -10 -60 -34Z" fill="#fff" stroke="#e0d8d0" stroke-width="4"/><ellipse cx="0" cy="-22" rx="52" ry="12" fill="#8a5a2a"/><g class="tpst" opacity=".6">${[-20,10].map(x=>ln(`M${x} -40Q${x-14} -70 ${x} -100Q${x+14} -130 ${x} -160`,'#fff',8)).join('')}</g></g></g>`};
 window.TPGRAN=(o={})=>{const sk='#f2c8a8',cd='#8a5a3a';
  const head=`<g class="vhd" transform="translate(0 -610)"><path d="M-76 -10Q-78 -88 0 -90Q78 -88 76 -10Q78 82 0 88Q-78 82 -76 -10Z" fill="${sk}"/><circle cx="-78" cy="6" r="15" fill="${sk}"/><circle cx="78" cy="6" r="15" fill="${sk}"/>
   <path d="M-82 -20Q-96 -50 -76 -66Q-70 -40 -70 -20Z" fill="#f4f4f6"/><path d="M82 -20Q96 -50 76 -66Q70 -40 70 -20Z" fill="#f4f4f6"/><ellipse cx="-30" cy="-70" rx="20" ry="6" fill="#fff" opacity=".5"/>
   ${window.PJFACE?PJFACE('#2a2a3a',sk,'#a24a3a'):''}
   <path d="M-56 34Q-30 14 0 26Q30 14 56 34Q40 52 0 40Q-40 52 -56 34Z" fill="#f4f4f6"/>
   <circle cx="-32" cy="-6" r="28" fill="none" stroke="#3a3a4a" stroke-width="5"/><circle cx="32" cy="-6" r="28" fill="none" stroke="#3a3a4a" stroke-width="5"/>${ln('M-4 -8H4','#3a3a4a',5)}
   <g transform="translate(0 -74)">${crown('#ffcf3f',160)}</g></g>`;
  const check=[...Array(5)].map((_,i)=>`<path d="M${-40+i*20} -530V-470" stroke="#a8202a" stroke-width="6"/>`).join('');
  const body=`<path d="M-140 -240Q-150 -500 -64 -528H64Q150 -500 140 -240Z" fill="${cd}"/><path d="M-50 -528L0 -440L50 -528Z" fill="#e8454a"/>${check}${[-470,-420,-370,-320].map(y=>`<circle cx="0" cy="${y}" r="7" fill="#5a3a24"/>`).join('')}<path d="M-50 -528L0 -300L50 -528" stroke="#6a4228" stroke-width="10" fill="none"/>`;
  const cup=`<g transform="translate(70 -430)"><path d="M-22 -18H22Q20 14 0 16Q-20 14 -22 -18Z" fill="#ff8fb8"/><path d="M22 -10Q36 -10 34 2Q32 10 20 6" stroke="#ff8fb8" stroke-width="5" fill="none"/><ellipse cy="-18" rx="22" ry="5" fill="#8a5a2a"/><ellipse cy="18" rx="30" ry="6" fill="#ffc4da"/></g>`;
  const arms=g('dead',`${ln('M-122 -480Q-190 -380 -120 -300','#7a4a2e',44)}<circle cx="-112" cy="-296" r="24" fill="${sk}"/>${ln('M122 -480Q150 -400 80 -420','#7a4a2e',44)}${cup}<circle cx="60" cy="-410" r="22" fill="${sk}"/>${ln('M78 -400L104 -392','#f2c8a8',9)}`)
   +g('cheese',`${ln('M-120 -480Q-200 -560 -190 -660','#7a4a2e',44)}<circle cx="-190" cy="-672" r="25" fill="${sk}"/>${ln('M120 -480Q200 -560 190 -660','#7a4a2e',44)}<circle cx="190" cy="-672" r="25" fill="${sk}"/>`);
  return `<ellipse cx="0" cy="6" rx="160" ry="24" fill="#000" opacity=".22"/><path d="M-100 -250L-110 0H110L100 -250Z" fill="#4a4a5a"/>${body}${arms}${head}`};
 window.TPYOU=(o={})=>{const sk='#7a4a30',hr='#141018',jm='#2a8a5a';
  const deer=`<g transform="translate(0 -400)"><ellipse rx="34" ry="30" fill="#8a5a3a"/><circle cx="0" cy="12" r="10" fill="#e8243c"/><circle cx="-12" cy="-6" r="4" fill="#fff"/><circle cx="12" cy="-6" r="4" fill="#fff"/>${ln('M-20 -24L-34 -54M-28 -40L-46 -44M20 -24L34 -54M28 -40L46 -44','#f4e6c8',6)}</g>`;
  const band=[-470,-300].map(y=>`<rect x="-140" y="${y}" width="280" height="24" fill="#f4f4f4"/>${[...Array(9)].map((_,i)=>`<path d="M${-128+i*32} ${y+12}l8 -8l8 8l-8 8Z" fill="#e8243c"/>`).join('')}`).join('');
  const head=`<g class="vhd" transform="translate(0 -640)"><path d="M-80 -14Q-82 -96 0 -98Q82 -96 80 -14Q82 86 0 92Q-82 86 -80 -14Z" fill="${sk}"/><circle cx="-82" cy="4" r="16" fill="${sk}"/><circle cx="82" cy="4" r="16" fill="${sk}"/>
   ${window.PJFACE?PJFACE('#141018',sk,'#3a1a14'):''}<path d="M-80 20Q-76 96 0 98Q76 96 80 20Q60 70 0 66Q-60 70 -80 20Z" fill="${hr}"/>
   ${[...Array(9)].map((_,i)=>`<circle cx="${-72+i*18}" cy="${-84-Math.sin(i/8*Math.PI)*18}" r="20" fill="${hr}"/>`).join('')}
   <g transform="translate(0 -104)">${crown('#e8243c',170)}</g>
   <path class="tpsw" d="M66 -64Q80 -38 68 -26Q55 -30 57 -46Z" fill="#9fd8ff"/></g>`;
  const arms=g('nerv',`${ln('M-124 -480Q-230 -470 -270 -400','#257a50',44)}<circle cx="-282" cy="-392" r="25" fill="${sk}"/>${ln('M124 -480Q220 -500 240 -600','#257a50',44)}<g transform="translate(244 -616)"><circle r="25" fill="${sk}"/>${ln('M-8 -20V-46M6 -22V-48M18 -14L30 -38','#5a3420',8)}</g>`)
   +g('cheese',`${ln('M-124 -480Q-180 -420 -130 -330','#257a50',44)}<circle cx="-126" cy="-322" r="25" fill="${sk}"/>${ln('M124 -480Q200 -520 210 -610','#257a50',44)}<g transform="translate(212 -626)"><rect x="-22" y="-18" width="44" height="40" rx="14" fill="${sk}"/><rect x="-10" y="-60" width="18" height="48" rx="9" fill="${sk}"/></g>`);
  return `<ellipse cx="0" cy="6" rx="160" ry="24" fill="#000" opacity=".22"/><path d="M-100 -250L-110 0H110L100 -250Z" fill="#2a2a3a"/><path d="M-140 -240Q-150 -500 -60 -530H60Q150 -500 140 -240Z" fill="${jm}"/>${band}${deer}<path d="M-56 -530Q0 -496 56 -530" stroke="#1f6a44" stroke-width="16" fill="none"/>${arms}${head}`};
})();
