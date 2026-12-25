// FOOTKIT (2026-12-25 16:00 CHAT STORY 'You had the team kit to wash. So the Boxing Day match... is in Christmas jumpers.'): drawings for kind `kitpitch`
// FTPITCH(u,o) = A FROSTY GRASSROOTS FOOTBALL GROUND, winter morning (world 1080x1920): pale peach sky with a low sun, bare trees + a far row of snowy houses,
//   two FLOODLIGHT pylons (.ftfl glow), a little brick CLUBHOUSE with a snowy roof and a 'SUNDAY FC' sign + tea hatch steam (.ftst), a goal with a net on the left,
//   frosted grass with mowing stripes and white lines (centre circle), a dugout, a corner flag (.ftcf waves), breath fog, falling flakes (.ftsn), a hopping robin (.ftrb).
//   Ground (feet) line y ~1360. o.ok = brighter, sunnier.
// FTP(o) = a TEAMMATE standing for the team photo. Origin = feet (0,0), head centre (0,-620). o {sk,hc,hair:'short'|'curl'|'bun'|'bald'|'pony',beard,
//   top:'jumper'|'kit', jc (jumper colour), mot:'deer'|'flake'|'pud'|'tree'|'elf' (Christmas-jumper motif), num (kit number), cls (class for HMOOD), cap (bobble hat colour)}.
//   Arms: '.ftar' crossed (default) | o.arms 'hips' | 'up' (cheer). Head .vhd with PJFACE moods (cheese/dead/nerv/sideL/sideR/wow).
// FTREF(o) = THE REFEREE (black shirt, whistle, grey moustache) holding up a card at the right hand (.ftcd): o.card 'xmas' = a CHRISTMAS card (robin + 'Merry Xmas')
//   or 'none'. Origin = feet.
// FTBALL = a ball. FTPIC(o) = photo bubble for a thread: YOUR CAR BOOT open, the team kit bag spilling MUDDY red shirts (PICS.boot).
// Reuse for any 'team / sport / match day / kit / training / club' story.
(function(){const K='#1b1a3a',ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
 const rnd=i=>{const x=Math.sin(i*91.7+5.3)*43758.5453;return x-Math.floor(x)};
 window.FTBALL=(r=34)=>`<circle r="${r}" fill="#fff" stroke="${K}" stroke-width="4"/><path d="M0 -${r*.4}l${r*.38} ${r*.28}l-${r*.15} ${r*.45}h-${r*.46}l-${r*.15} -${r*.45}z" fill="${K}"/>${ln(`M0 -${r*.4}V-${r}M${r*.38} ${-r*.12}L${r*.95} -${r*.3}M-${r*.38} ${-r*.12}L-${r*.95} -${r*.3}`,K,3)}`;
 window.FTPITCH=(u,o={})=>{const ok=o.ok;let s=`<defs><linearGradient id="${u}sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${ok?'#8fc3ef':'#b9c7e6'}"/><stop offset=".62" stop-color="${ok?'#ffe3b8':'#ffd2b4'}"/><stop offset="1" stop-color="#fff0dc"/></linearGradient>
  <radialGradient id="${u}sn" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6d6"/><stop offset=".4" stop-color="#ffe29a" stop-opacity=".7"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>
  <radialGradient id="${u}fl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fffbe8" stop-opacity=".95"/><stop offset="1" stop-color="#fffbe8" stop-opacity="0"/></radialGradient>
  <linearGradient id="${u}gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fb39a"/><stop offset="1" stop-color="${ok?'#4f8f4a':'#5e8a66'}"/></linearGradient>
  <pattern id="${u}br" width="60" height="30" patternUnits="userSpaceOnUse"><rect width="60" height="30" fill="#a8543c"/><path d="M0 15H60M30 0V15M0 15V30M60 15V30" stroke="#7e3a28" stroke-width="3"/></pattern>
  <pattern id="${u}nt" width="26" height="26" patternUnits="userSpaceOnUse"><path d="M0 0L26 26M26 0L0 26" stroke="#fff" stroke-width="2.4" opacity=".8"/></pattern></defs>
  <rect width="1080" height="1920" fill="url(#${u}sk)"/><circle cx="760" cy="560" r="230" fill="url(#${u}sn)"/><circle cx="760" cy="560" r="58" fill="#fff4cf"/>`;
  // far houses + trees
  for(let i=0;i<9;i++){const x=-40+i*140,h=120+rnd(i)*70,c=['#c9b3c8','#b7c0d8','#d7bfa8','#aeb8c9'][i%4];s+=`<rect x="${x}" y="${860-h}" width="128" height="${h}" fill="${c}"/><path d="M${x-8} ${860-h}L${x+64} ${800-h}L${x+136} ${860-h}Z" fill="#f4f6fb"/>`;for(let j=0;j<2;j++)s+=`<rect class="ftw" data-i="${i*2+j}" x="${x+22+j*52}" y="${880-h+20}" width="30" height="34" fill="#ffe7a8" opacity=".75"/>`}
  for(let i=0;i<12;i++){const x=rnd(i+20)*1080,b=880,h=150+rnd(i+30)*120;s+=ln(`M${x} ${b}V${b-h}`,'#6c5a62',9);for(let k=0;k<4;k++){const y=b-h*(.4+k*.15),d=(k%2?1:-1)*(40+rnd(i*4+k)*40);s+=ln(`M${x} ${y}L${x+d} ${y-50}`,'#6c5a62',5)}}
  s+=`<rect x="0" y="860" width="1080" height="1060" fill="url(#${u}gr)"/>`;
  // floodlights
  [[150,330],[930,330]].forEach(([x,y],i)=>{s+=ln(`M${x} ${y+40}V900`,'#7d8494',12)+`<rect x="${x-60}" y="${y-30}" width="120" height="70" rx="8" fill="#5c6372"/>${[0,1,2].map(k=>`<rect x="${x-50+k*36}" y="${y-20}" width="28" height="48" rx="4" fill="#fffbe0"/>`).join('')}<ellipse class="ftfl" data-i="${i}" cx="${x}" cy="${y+5}" rx="170" ry="120" fill="url(#${u}fl)" opacity=".55"/>`});
  // clubhouse
  s+=`<g transform="translate(560 700)"><rect x="0" y="0" width="420" height="200" fill="url(#${u}br)"/><path d="M-26 0L210 -86L446 0Z" fill="#3a3f52"/><path d="M-26 0L210 -86L446 0L430 8L210 -70L-10 8Z" fill="#f6f8fc"/>
   <rect x="110" y="-40" width="200" height="44" rx="8" fill="#c8102e"/><text x="210" y="-8" text-anchor="middle" font-family="Anton,'Inter Display'" font-size="32" fill="#fff" letter-spacing="2">SUNDAY FC</text>
   <rect x="40" y="60" width="140" height="80" fill="#ffe7a8"/><rect x="40" y="60" width="140" height="18" fill="#2b5fa8"/><text x="110" y="74" text-anchor="middle" font-family="Inter" font-weight="800" font-size="13" fill="#fff">TEA · €1</text>
   <rect x="250" y="70" width="70" height="130" fill="#2b2f40"/><circle cx="305" cy="140" r="5" fill="#f2c230"/>
   <g class="ftst">${[0,1,2].map(i=>`<path data-i="${i}" d="M${90+i*30} 50q-14 -22 0 -44q14 -22 0 -44" stroke="#fff" stroke-width="8" fill="none" opacity=".4"/>`).join('')}</g>
   ${[...Array(9)].map((_,i)=>`<path d="M${i*48} 4l18 26l18 -26" fill="${['#c8102e','#2f7ae0','#f2c230'][i%3]}"/>`).join('')}</g>`;
  // goal (left) with net
  s+=`<g transform="translate(40 760)"><rect x="0" y="0" width="300" height="150" fill="url(#${u}nt)" opacity=".7"/>${ln('M0 150V0H300V150','#fff',12)}${ln('M0 0L-30 40V170M300 0L330 40V170','#e8ecf4',5)}</g>`;
  // pitch lines + stripes
  for(let i=0;i<8;i++)s+=`<path d="M${-200+i*190} 1920L${300+i*70} 900L${360+i*70} 900L${-10+i*190} 1920Z" fill="#fff" opacity=".05"/>`;
  s+=`<path d="M0 940H1080" stroke="#fff" stroke-width="7" opacity=".85"/><ellipse cx="540" cy="1250" rx="520" ry="150" fill="none" stroke="#fff" stroke-width="8" opacity=".8"/><path d="M540 900V1920" stroke="#fff" stroke-width="9" opacity=".8"/><circle cx="540" cy="1250" r="10" fill="#fff"/>`;
  // frost speckles
  for(let i=0;i<140;i++)s+=`<circle cx="${(rnd(i+200)*1080)|0}" cy="${(900+rnd(i+300)*1020)|0}" r="${(1.5+rnd(i+400)*3).toFixed(1)}" fill="#fff" opacity="${(.3+rnd(i+500)*.5).toFixed(2)}"/>`;
  // dugout + corner flag
  s+=`<g transform="translate(860 930)"><path d="M0 0Q0 -90 90 -90H210V40H0Z" fill="#2b5fa8"/><path d="M14 40V-4Q14 -76 90 -76H196V40Z" fill="#dfe8f6" opacity=".35"/><rect x="20" y="10" width="170" height="16" fill="#1b2a4a"/></g>
   <g transform="translate(60 1010)">${ln('M0 0V-150','#f2c230',7)}<path class="ftcf" d="M0 -150L70 -126L0 -100Z" fill="#c8102e"/></g>
   <g class="ftrb" transform="translate(220 990)"><ellipse cx="0" cy="0" rx="26" ry="22" fill="#7a5a3a"/><circle cx="-8" cy="4" r="15" fill="#e2502a"/><circle cx="-18" cy="-16" r="13" fill="#7a5a3a"/><circle cx="-22" cy="-18" r="3" fill="${K}"/><path d="M-32 -16l-10 3l10 3z" fill="#f2c230"/>${ln('M-4 20V34M6 20V34','#3a2a1a',3)}</g>
   <g class="ftsn">${[...Array(34)].map((_,i)=>`<circle data-i="${i}" r="${(2+rnd(i+600)*4).toFixed(1)}" fill="#fff" opacity=".85"/>`).join('')}</g>`;
  return s};
 // ---- people ----
 const SKN={a:'#f2cdb0',b:'#c98a62',c:'#7a4a32',d:'#e8b898',e:'#a8694a'};
 const MOT={deer:(c)=>`<g transform="translate(0 -440)"><ellipse cx="0" cy="10" rx="34" ry="30" fill="#8a5a3a"/>${ln('M-20 -16L-40 -56M-40 -56L-56 -66M-40 -56L-34 -76M20 -16L40 -56M40 -56L56 -66M40 -56L34 -76','#5a3a24',6)}<circle cx="0" cy="30" r="11" fill="#e8243c"/><circle cx="-12" cy="2" r="5" fill="${K}"/><circle cx="12" cy="2" r="5" fill="${K}"/></g>`,
  flake:(c)=>`<g transform="translate(0 -440)" stroke="#fff" stroke-width="7" stroke-linecap="round">${[0,60,120].map(a=>`<path transform="rotate(${a})" d="M0 -46V46M-14 -32L0 -20L14 -32M-14 32L0 20L14 32"/>`).join('')}</g>`,
  pud:(c)=>`<g transform="translate(0 -440)"><circle r="40" fill="#5a2e1a"/><path d="M-38 -8Q-30 -40 0 -42Q30 -40 38 -8Q20 -20 10 -6Q0 -24 -12 -8Q-24 -22 -38 -8Z" fill="#fff8ec"/><path d="M0 -42l-18 -14l14 -2zM0 -42l18 -14l-14 -2z" fill="#2f8a4a"/><circle cx="0" cy="-46" r="7" fill="#e8243c"/></g>`,
  tree:(c)=>`<g transform="translate(0 -440)"><path d="M0 -56L-40 10H40Z" fill="#1f7a3e"/><path d="M0 -30L-48 40H48Z" fill="#1f7a3e"/><rect x="-8" y="40" width="16" height="16" fill="#7a4a2a"/><circle cx="-14" cy="0" r="6" fill="#f2c230"/><circle cx="16" cy="22" r="6" fill="#e8243c"/><path d="M0 -66l5 10l11 1l-8 7l3 11l-11 -6l-11 6l3 -11l-8 -7l11 -1z" fill="#f2c230"/></g>`,
  elf:(c)=>`<g transform="translate(0 -440)"><rect x="-56" y="-14" width="112" height="22" fill="${K}"/><rect x="-16" y="-20" width="32" height="34" rx="4" fill="none" stroke="#f2c230" stroke-width="7"/>${[...Array(6)].map((_,i)=>`<path d="M${-60+i*24} -60l12 -20l12 20z" fill="#fff"/>`).join('')}</g>`};
 const headF=(o)=>{const sk=SKN[o.sk]||o.sk||SKN.a,hc=o.hc||'#2a1a14',st=o.hair||'short';
  let hair='';if(st=='short')hair=`<path d="M-84 -10Q-94 -112 0 -114Q94 -112 84 -10Q80 -70 0 -74Q-80 -70 -84 -10Z" fill="${hc}"/>`;
  if(st=='curl')hair=[-66,-36,0,36,66].map((x,i)=>`<circle cx="${x}" cy="${-76+Math.abs(x)*.32}" r="${34-Math.abs(x)*.08}" fill="${hc}"/>`).join('');
  if(st=='bun')hair=`<path d="M-84 0Q-94 -112 0 -114Q94 -112 84 0Q76 -72 0 -76Q-76 -72 -84 0Z" fill="${hc}"/><circle cy="-124" r="38" fill="${hc}"/>`;
  if(st=='pony')hair=`<path d="M-86 10Q-96 -114 0 -116Q96 -114 86 10Q74 -60 10 -70Q-70 -62 -86 10Z" fill="${hc}"/><path class="ftpy" d="M70 -60Q150 -20 120 110Q100 40 64 20Z" fill="${hc}"/>`;
  if(st=='bald')hair=`<path d="M-86 10Q-90 -30 -76 -46M86 10Q90 -30 76 -46" stroke="${hc}" stroke-width="20" fill="none"/>`;
  const beard=o.beard?`<path d="M-74 30Q-70 104 0 108Q70 104 74 30Q56 70 0 72Q-56 70 -74 30Z" fill="${o.beard===1?hc:o.beard}" opacity=".95"/>`:'';
  const cap=o.cap?`<path d="M-90 -40Q-90 -150 0 -152Q90 -150 90 -40Z" fill="${o.cap}"/><rect x="-96" y="-58" width="192" height="32" rx="15" fill="#fff"/><circle class="ftbb" cy="-166" r="28" fill="#fff"/>`:'';
  return `<g class="vhd" transform="translate(0 -620)"><circle cx="-84" cy="0" r="16" fill="${sk}"/><circle cx="84" cy="0" r="16" fill="${sk}"/><path d="M-82 -14Q-84 -96 0 -98Q84 -96 82 -14Q84 86 0 92Q-84 86 -82 -14Z" fill="${sk}"/>${beard}${window.PJFACE?PJFACE(o.br||'#2a1a14',sk,'#7a2a20'):''}${st=='bald'&&!o.cap?'':''}${cap?cap:hair}</g>`};
 window.FTP=(o={})=>{const sk=SKN[o.sk]||o.sk||SKN.a,kit=o.top=='kit',jc=kit?'#c8102e':(o.jc||'#2f8a4a'),jd=kit?'#9e0c22':'rgba(0,0,0,.18)';
  const legs=`${ln('M-34 -250L-42 -40',kit?sk:'#23304e',40)}${ln('M34 -250L42 -40',kit?sk:'#23304e',40)}${kit?ln('M-40 -150L-43 -40','#c8102e',44)+ln('M40 -150L43 -40','#c8102e',44)+ln('M-40 -150H-40','#fff',44)+`<rect x="-62" y="-160" width="44" height="12" fill="#fff"/><rect x="18" y="-160" width="44" height="12" fill="#fff"/>`:''}<ellipse cx="-52" cy="-14" rx="44" ry="20" fill="${K}"/><ellipse cx="52" cy="-14" rx="44" ry="20" fill="${K}"/>`;
  const shorts=kit?`<path d="M-104 -320H104L96 -220H10L0 -250L-10 -220H-96Z" fill="#fff"/>`:`<path d="M-96 -320H96L90 -240H-90Z" fill="#23304e"/>`;
  let body=`<path d="M-120 -300Q-138 -520 -14 -540H14Q138 -520 120 -300Z" fill="${jc}"/><path d="M-120 -330H120V-300H-120Z" fill="${jd}"/><path d="M-50 -538Q0 -500 50 -538" stroke="${kit?'#fff':jd}" stroke-width="12" fill="none"/>`;
  if(kit)body+=`<text x="0" y="-400" text-anchor="middle" font-family="Anton,'Inter Display'" font-size="74" fill="#fff">${o.num||''}</text><path d="M-120 -470L-104 -300M120 -470L104 -300" stroke="#fff" stroke-width="10" opacity=".9"/>`;
  else {body+=(MOT[o.mot]||MOT.flake)(jc);for(let i=0;i<7;i++)body+=`<path d="M${-112+i*34} -350l17 -18l17 18z" fill="#fff" opacity=".85"/>`;for(let i=0;i<6;i++)body+=`<circle cx="${-90+i*36}" cy="-504" r="7" fill="#fff" opacity=".85"/>`}
  const A=o.arms||'cross',slv=jc;let arms='';
  if(A=='cross')arms=`<g class="ftar">${ln('M-112 -480Q-150 -360 -40 -400',slv,44)}${ln('M112 -480Q150 -360 40 -410',slv,44)}<circle cx="-34" cy="-402" r="22" fill="${sk}"/><circle cx="34" cy="-412" r="22" fill="${sk}"/>${ln('M-90 -404H80',slv,40)}</g>`;
  if(A=='hips')arms=`${ln('M-112 -480Q-190 -400 -120 -330',slv,44)}${ln('M112 -480Q190 -400 120 -330',slv,44)}<circle cx="-118" cy="-326" r="22" fill="${sk}"/><circle cx="118" cy="-326" r="22" fill="${sk}"/>`;
  if(A=='up')arms=`<g class="ftup">${ln('M-112 -480Q-190 -600 -150 -720',slv,44)}${ln('M112 -480Q190 -600 150 -720',slv,44)}<circle cx="-150" cy="-736" r="24" fill="${sk}"/><circle cx="150" cy="-736" r="24" fill="${sk}"/></g>`;
  if(A=='bag')arms=`${ln('M-112 -480Q-150 -380 -100 -330',slv,44)}<circle cx="-100" cy="-326" r="22" fill="${sk}"/>${ln('M112 -480Q170 -400 150 -320',slv,44)}<g class="ftbg" style="transform-origin:150px -320px"><circle cx="150" cy="-316" r="22" fill="${sk}"/>${ln('M150 -316L150 -270','#1b1a3a',8)}<rect x="70" y="-270" width="170" height="110" rx="26" fill="#1b2a4a"/><text x="155" y="-205" text-anchor="middle" font-family="Anton,'Inter Display'" font-size="30" fill="#fff">KIT</text><path d="M84 -168Q120 -150 150 -170Q190 -150 226 -168V-160H84Z" fill="#6b4a2a"/></g>`;
  return `<g class="${o.cls||''}"><ellipse cx="0" cy="4" rx="140" ry="20" fill="#000" opacity=".16"/>${legs}${shorts}${body}${arms}${headF(o)}</g>`};
 window.FTREF=(o={})=>{const sk=SKN.d;const card=o.card=='xmas'?`<g class="ftcd" style="transform-origin:150px -560px"><circle cx="150" cy="-640" r="24" fill="${sk}"/><g transform="translate(150 -760) rotate(6)"><rect x="-70" y="-100" width="140" height="190" rx="10" fill="#fff" stroke="#c8102e" stroke-width="8"/><circle cx="0" cy="-30" r="34" fill="#7a5a3a"/><circle cx="-8" cy="-22" r="20" fill="#e2502a"/><circle cx="-20" cy="-50" r="16" fill="#7a5a3a"/><circle cx="-24" cy="-52" r="4" fill="${K}"/><path d="M-36 -50l-12 3l12 3z" fill="#f2c230"/><text y="48" text-anchor="middle" font-family="'Inter Display',Inter" font-weight="900" font-size="26" fill="#c8102e">Merry</text><text y="76" text-anchor="middle" font-family="'Inter Display',Inter" font-weight="900" font-size="26" fill="#2f8a4a">Xmas!</text></g>${ln('M112 -480Q170 -560 150 -640','#1b1a1a',44)}</g>`:`${ln('M112 -480Q150 -380 110 -330','#1b1a1a',44)}<circle cx="110" cy="-326" r="22" fill="${sk}"/>`;
  return `<g class="ftR"><ellipse cx="0" cy="4" rx="140" ry="20" fill="#000" opacity=".16"/>${ln('M-34 -250L-42 -40',sk,40)}${ln('M34 -250L42 -40',sk,40)}<rect x="-62" y="-150" width="44" height="110" fill="#1b1a1a"/><rect x="18" y="-150" width="44" height="110" fill="#1b1a1a"/><ellipse cx="-52" cy="-14" rx="44" ry="20" fill="${K}"/><ellipse cx="52" cy="-14" rx="44" ry="20" fill="${K}"/>
   <path d="M-100 -320H100L94 -230H-94Z" fill="#1b1a1a"/><path d="M-120 -300Q-138 -520 -14 -540H14Q138 -520 120 -300Z" fill="#1b1a1a"/><path d="M-50 -538Q0 -500 50 -538" stroke="#fff" stroke-width="10" fill="none"/><rect x="-80" y="-470" width="40" height="30" rx="4" fill="#f2c230"/>
   ${ln('M-112 -480Q-150 -380 -60 -380','#1b1a1a',44)}<circle cx="-56" cy="-380" r="22" fill="${sk}"/>${ln('M-30 -520Q-40 -440 -56 -400','#e8ecf4',4)}<g transform="translate(-56 -400)"><rect x="-22" y="-12" width="44" height="24" rx="10" fill="#c9ccd4"/></g>
   ${card}${headF({sk:'d',hair:'bald',hc:'#8a8a92',beard:0,br:'#6a6a72'}).replace('<g class="vhd"','<g class="vhd ftrh"').replace('</g>',`<path d="M-50 40Q-26 26 0 34Q26 26 50 40Q30 52 0 46Q-30 52 -50 40Z" fill="#8a8a92"/></g>`)}</g>`};
 window.FTPIC=(o={})=>`<svg viewBox="0 0 530 390" width="530" height="390" style="position:absolute;left:0;top:0"><rect width="530" height="390" fill="#cfd6e2"/><rect y="250" width="530" height="140" fill="#8a929e"/>
  <path d="M40 60H490L520 330H10Z" fill="#2b5fa8"/><path d="M70 90H460L480 300H50Z" fill="#14182a"/><path d="M30 20Q265 -20 500 20L490 64H40Z" fill="#3a6fbc"/><rect x="200" y="30" width="130" height="16" rx="6" fill="#c9d8f0"/>
  <g transform="translate(120 160) rotate(-8)"><rect width="300" height="130" rx="34" fill="#1b2a4a"/><text x="150" y="80" text-anchor="middle" font-family="Anton,'Inter Display'" font-size="46" fill="#fff">KIT</text></g>
  ${[[90,230,-20,'7'],[210,250,8,'9'],[330,230,18,'4'],[400,260,-6,'11']].map(([x,y,r,n])=>`<g transform="translate(${x} ${y}) rotate(${r})"><path d="M-60 -50L-30 -64H30L60 -50L80 -10L56 0V60H-56V0L-80 -10Z" fill="#c8102e"/><text y="30" text-anchor="middle" font-family="Anton,'Inter Display'" font-size="40" fill="#fff">${n}</text><path d="M-50 -20Q-10 0 -30 40Q20 20 50 50L56 60H-56Z" fill="#5a3a1e" opacity=".85"/><circle cx="20" cy="-30" r="14" fill="#5a3a1e" opacity=".8"/></g>`).join('')}
  <text x="460" y="372" text-anchor="end" font-family="Inter" font-weight="700" font-size="20" fill="#fff" opacity=".9">since Sunday 🤢</text></svg>`;
})();
