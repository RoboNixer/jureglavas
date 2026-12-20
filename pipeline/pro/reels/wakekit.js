// WAKEKIT (2026-12-20 19:00 LIFE 'your phone died, so your alarm clock was the cat'): YOUR BED FROM STRAIGHT ABOVE.
// Oak floorboards, wall + skirting with a socket at the top, a sage rug with fringe, slippers, a bedside table on the LEFT
// (lamp from above, glass of water, book, YOUR PHONE), a big bed with a walnut headboard, two pillows, a mustard dotted duvet
// with your body under it, YOU lying on your back (face up to the camera), a ginger tabby cat (top-down, walks, paws your face,
// curls up on the second pillow), the charger cable from the socket (lying on the floor or plugged into the phone).
// Used by reel.html kind `bedtop`. Re-use for any bedroom / morning / night-time / 'what's on your bedside table' story.
window.WUr=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
window.WUFLOOR=(u)=>{let d=`<defs><linearGradient id="${u}wl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c5a57"/><stop offset="1" stop-color="#3d6f6b"/></linearGradient></defs>
 <rect x="-300" y="-300" width="1680" height="2520" fill="#c8915a"/>`;
 for(let i=-3;i<16;i++){const x=i*92,c=['#c48a52','#cf9a63','#bd844e','#d3a06a'][(i+9)%4];d+=`<rect x="${x}" y="-300" width="92" height="2520" fill="${c}"/><path d="M${x} -300V2220" stroke="#9c6b3d" stroke-width="3" opacity=".6"/>`;
  for(let j=0;j<6;j++){const y=-300+WUr(i*7+j)*2500;d+=`<path d="M${x} ${y}H${x+92}" stroke="#9c6b3d" stroke-width="3" opacity=".55"/><path d="M${x+20+WUr(j+i)*40} ${y+60}q10 80 -4 160" stroke="#a8743f" stroke-width="2" fill="none" opacity=".4"/>`}}
 // wall at the top + skirting + socket
 d+=`<rect x="-300" y="-300" width="1680" height="606" fill="url(#${u}wl)"/>${[...Array(14)].map((_,i)=>`<path d="M${-260+i*110} -300V306" stroke="#2a524f" stroke-width="5" opacity=".5"/>`).join('')}
 <rect x="-300" y="300" width="1680" height="30" fill="#f2ead8"/><rect x="-300" y="326" width="1680" height="8" fill="#000" opacity=".12"/>
 <g transform="translate(250 286)"><rect x="-44" y="-30" width="88" height="44" rx="8" fill="#f7f3ea" stroke="#cfc6b2" stroke-width="3"/><circle cx="-14" cy="-8" r="6" fill="#6b6457"/><circle cx="14" cy="-8" r="6" fill="#6b6457"/></g>`;
 // rug + slippers
 d+=`<g transform="translate(150 1330)"><rect x="-40" y="0" width="1060" height="520" rx="26" fill="#7fa58a"/><rect x="-20" y="20" width="1020" height="480" rx="18" fill="none" stroke="#f2ead8" stroke-width="10" opacity=".7"/>
 <rect x="20" y="60" width="940" height="400" rx="12" fill="none" stroke="#5e8a6c" stroke-width="8" stroke-dasharray="22 14"/>
 ${[...Array(24)].map((_,i)=>`<path d="M${-30+i*44} 520v34M${-30+i*44} 0v-34" stroke="#f2ead8" stroke-width="6" stroke-linecap="round"/>`).join('')}</g>
 <g transform="translate(250 1560) rotate(-12)"><ellipse cx="0" cy="0" rx="44" ry="86" fill="#f4a9c0"/><ellipse cx="0" cy="-30" rx="32" ry="44" fill="#e57fa2"/></g>
 <g transform="translate(330 1575) rotate(8)"><ellipse cx="0" cy="0" rx="44" ry="86" fill="#f4a9c0"/><ellipse cx="0" cy="-30" rx="32" ry="44" fill="#e57fa2"/></g>`;
 return d};
// bedside table from above (left): lamp, water, book
window.WUTABLE=(u,lamp)=>`<defs><radialGradient id="${u}lg" r=".5"><stop offset="0" stop-color="#ffd98a" stop-opacity=".85"/><stop offset="1" stop-color="#ffb347" stop-opacity="0"/></radialGradient></defs>
 <rect x="104" y="372" width="276" height="300" rx="14" fill="#000" opacity=".22"/><rect x="96" y="356" width="272" height="296" rx="14" fill="#7a4a2a"/><rect x="108" y="368" width="248" height="272" rx="10" fill="#8f5a34"/>
 ${[0,1,2,3].map(i=>`<path d="M118 ${400+i*64}q110 -10 228 6" stroke="#7a4a2a" stroke-width="3" fill="none" opacity=".6"/>`).join('')}
 <rect x="232" y="380" width="104" height="140" rx="6" fill="#2f5da8" transform="rotate(8 284 450)"/><rect x="240" y="388" width="88" height="124" rx="4" fill="#f4efe1" transform="rotate(8 284 450)" opacity=".9"/><text x="284" y="456" text-anchor="middle" font-family="Caveat" font-size="30" fill="#2f5da8" transform="rotate(8 284 450)">sleep</text>
 <circle cx="150" cy="600" r="30" fill="#cfe8f2" opacity=".75"/><circle cx="150" cy="600" r="22" fill="#e9f6fb" opacity=".8"/><circle cx="142" cy="592" r="6" fill="#fff"/>
 ${lamp?`<circle class="wulg" cx="172" cy="440" r="230" fill="url(#${u}lg)"/>`:''}<circle cx="172" cy="440" r="62" fill="${lamp?'#fff1c9':'#efe2c2'}" stroke="#d8c39a" stroke-width="5"/><circle cx="172" cy="440" r="20" fill="${lamp?'#fff8df':'#bfae8a'}"/>`;
// your phone from above: screen kinds dead|low|chg|ring|full ; `p` = battery %
window.WUPHONE=()=>`<g class="wuph"><rect x="-50" y="-96" width="100" height="192" rx="18" fill="#1a1d24"/><rect x="-44" y="-90" width="88" height="180" rx="14" fill="#0b0d12" class="wuscr"/>
 <g class="wus" data-k="dead" opacity="0"><rect x="-18" y="-10" width="32" height="18" rx="3" fill="none" stroke="#5a2a2a" stroke-width="3"/><rect x="15" y="-4" width="4" height="6" fill="#5a2a2a"/><rect x="-15" y="-7" width="3" height="12" fill="#e0322b"/></g>
 <g class="wus" data-k="low" opacity="0"><rect x="-44" y="-90" width="88" height="180" rx="14" fill="#2a3f86"/><text x="0" y="-38" text-anchor="middle" font-family="Inter Display" font-weight="800" font-size="30" fill="#fff">23:47</text>
  <rect x="-30" y="2" width="52" height="28" rx="5" fill="none" stroke="#fff" stroke-width="3"/><rect x="22" y="10" width="5" height="12" fill="#fff"/><rect class="wubar" x="-27" y="5" width="4" height="22" fill="#ff3b30"/><text class="wupct" x="0" y="70" text-anchor="middle" font-family="Inter Display" font-weight="900" font-size="34" fill="#ff5a4f">2%</text></g>
 <g class="wus" data-k="chg" opacity="0"><rect x="-44" y="-90" width="88" height="180" rx="14" fill="#0e2a1c"/><path d="M6 -46L-18 6H0L-8 46L20 -8H2Z" fill="#34d27b"/><text x="0" y="74" text-anchor="middle" font-family="Inter Display" font-weight="800" font-size="24" fill="#34d27b">charging</text></g>
 <g class="wus" data-k="ring" opacity="0"><rect x="-44" y="-90" width="88" height="180" rx="14" fill="#ffb25a"/><text x="0" y="-30" text-anchor="middle" font-family="Inter Display" font-weight="900" font-size="38" fill="#13222b">07:00</text><text x="0" y="0" text-anchor="middle" font-family="Inter" font-weight="700" font-size="17" fill="#13222b">Alarm</text><rect x="-30" y="34" width="60" height="30" rx="15" fill="#13222b"/><text x="0" y="55" text-anchor="middle" font-family="Inter" font-weight="800" font-size="16" fill="#ffb25a">100%</text></g>
 <g class="wus" data-k="full" opacity="0"><rect x="-44" y="-90" width="88" height="180" rx="14" fill="#123b2a"/><rect x="-30" y="-12" width="52" height="28" rx="5" fill="#34d27b"/><rect x="22" y="-4" width="5" height="12" fill="#34d27b"/><text x="0" y="60" text-anchor="middle" font-family="Inter Display" font-weight="900" font-size="30" fill="#34d27b">100%</text></g>
 <rect x="-12" y="-86" width="24" height="7" rx="3.5" fill="#000"/></g>`;
// the bed with pillows + duvet; you under it
window.WUBED=(u)=>`<defs><pattern id="${u}dt" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="60" height="60" fill="#e4a62b"/><circle cx="15" cy="15" r="6" fill="#fff4d6" opacity=".8"/><circle cx="45" cy="45" r="6" fill="#fff4d6" opacity=".8"/><path d="M45 8l3 6 6 1-5 4 1 6-5-3-5 3 1-6-5-4 6-1z" fill="#c9861a" opacity=".6"/></pattern>
 <linearGradient id="${u}bm" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity=".18"/><stop offset=".45" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#000" stop-opacity=".2"/></linearGradient></defs>
 <rect x="402" y="340" width="600" height="1250" rx="30" fill="#000" opacity=".25"/><rect x="390" y="318" width="590" height="70" rx="18" fill="#5b3420"/><rect x="398" y="326" width="574" height="54" rx="14" fill="#6e4129"/>
 <rect x="396" y="380" width="580" height="1190" rx="26" fill="#f4efe6"/>
 <g transform="translate(560 470)"><rect x="-132" y="-80" width="264" height="160" rx="48" fill="#fbf8f2"/><path d="M-100 -40q100 20 200 0M-100 30q100 -20 200 0" stroke="#e6ddcc" stroke-width="5" fill="none"/></g>
 <g transform="translate(820 470)"><rect x="-132" y="-80" width="264" height="160" rx="48" fill="#fbf8f2"/><path d="M-100 -40q100 20 200 0M-100 30q100 -20 200 0" stroke="#e6ddcc" stroke-width="5" fill="none"/></g>
 <g class="wudv"><path d="M386 640Q680 610 990 640V1578Q680 1600 386 1578Z" fill="url(#${u}dt)"/><path d="M386 640Q680 610 990 640V720Q680 700 386 720Z" fill="#fff4d6"/><path d="M386 716Q680 696 990 716" stroke="#d99b24" stroke-width="5" fill="none"/>
 <ellipse class="wubody" cx="575" cy="1050" rx="150" ry="420" fill="url(#${u}bm)"/><path d="M500 1430q40 70 50 140M650 1430q-30 70 -40 140" stroke="#b8801a" stroke-width="6" fill="none" opacity=".5"/>
 ${[...Array(8)].map((_,i)=>`<path d="M${420+i*70} 1578q10 -20 20 0" stroke="#b8801a" stroke-width="4" fill="none" opacity=".5"/>`).join('')}</g>`;
// YOU lying on your back (face up). eyes: .wue[data-k=closed|open|wide|half]
window.WUYOU=()=>`<g class="wuyou"><path d="M-110 -30Q-120 -140 0 -150Q120 -140 110 -30Q100 -96 0 -100Q-100 -96 -110 -30Z" fill="#3a2418"/>
 ${[...Array(9)].map((_,i)=>`<circle cx="${-100+i*25}" cy="${-118-Math.abs(4-i)*-3+((i%2)*10)}" r="${26+(i%3)*4}" fill="#3a2418"/>`).join('')}
 <ellipse cx="0" cy="0" rx="86" ry="96" fill="#e9b48e"/><ellipse cx="-88" cy="6" rx="14" ry="22" fill="#d99f78"/><ellipse cx="88" cy="6" rx="14" ry="22" fill="#d99f78"/>
 <path d="M-86 -40Q-60 -96 0 -92Q50 -96 86 -46Q60 -70 30 -64Q0 -82 -30 -64Q-60 -70 -86 -40Z" fill="#3a2418"/>
 <g class="wubr"><path d="M-52 -34q18 -10 34 -2M18 -36q18 -8 34 2" stroke="#3a2418" stroke-width="7" fill="none" stroke-linecap="round"/></g>
 <g class="wue" data-k="closed"><path d="M-50 -6q15 12 30 0M20 -6q15 12 30 0" stroke="#3a2418" stroke-width="6" fill="none" stroke-linecap="round"/></g>
 <g class="wue" data-k="half" opacity="0"><path d="M-52 -4h34M18 -4h34" stroke="#3a2418" stroke-width="6" stroke-linecap="round"/><path d="M-50 -4a15 9 0 0 0 30 0M20 -4a15 9 0 0 0 30 0" fill="#3a2418"/></g>
 <g class="wue" data-k="open" opacity="0"><ellipse cx="-35" cy="-6" rx="15" ry="16" fill="#fff"/><ellipse cx="35" cy="-6" rx="15" ry="16" fill="#fff"/><circle cx="-35" cy="-4" r="8" fill="#2a1a10"/><circle cx="35" cy="-4" r="8" fill="#2a1a10"/></g>
 <g class="wue" data-k="wide" opacity="0"><ellipse cx="-35" cy="-8" rx="20" ry="23" fill="#fff"/><ellipse cx="35" cy="-8" rx="20" ry="23" fill="#fff"/><circle cx="-35" cy="-8" r="7" fill="#2a1a10"/><circle cx="35" cy="-8" r="7" fill="#2a1a10"/></g>
 <ellipse cx="-50" cy="30" rx="16" ry="9" fill="#f08f86" opacity=".45"/><ellipse cx="50" cy="30" rx="16" ry="9" fill="#f08f86" opacity=".45"/><path d="M-6 20q6 8 12 0" stroke="#c98468" stroke-width="5" fill="none"/>
 <g class="wum" data-k="calm"><path d="M-20 52q20 12 40 0" stroke="#8a3a2a" stroke-width="6" fill="none" stroke-linecap="round"/></g>
 <g class="wum" data-k="o" opacity="0"><ellipse cx="0" cy="56" rx="16" ry="20" fill="#6b2318"/></g>
 <g class="wum" data-k="smile" opacity="0"><path d="M-30 46q30 30 60 0Z" fill="#6b2318"/><path d="M-26 48h52" stroke="#fff" stroke-width="6"/></g>
 <g class="wuzz" opacity="0"><text x="96" y="-120" font-family="Inter Display" font-weight="900" font-size="48" fill="#fff">z</text><text x="130" y="-170" font-family="Inter Display" font-weight="900" font-size="64" fill="#fff">Z</text></g></g>`;
// your arm in red pyjama sleeve from below (hand at 0,0, pointing up)
window.WUARM=()=>`<g><rect x="-40" y="20" width="80" height="520" rx="36" fill="#c8323f"/><path d="M-40 120h80M-40 240h80M-40 360h80" stroke="#f7d6da" stroke-width="10" opacity=".7"/><rect x="-42" y="10" width="84" height="40" rx="14" fill="#f7d6da"/>
 <ellipse cx="0" cy="-8" rx="38" ry="44" fill="#e9b48e"/><ellipse cx="-30" cy="-22" rx="12" ry="26" fill="#e3a982" transform="rotate(-20 -30 -22)"/></g>`;
// the charger plug end (cable is drawn as a live path)
window.WUPLUG=()=>`<g><rect x="-13" y="-4" width="26" height="46" rx="8" fill="#f4f4f4" stroke="#cfcfcf" stroke-width="3"/><rect x="-6" y="-18" width="12" height="16" rx="2" fill="#c9c9c9"/></g>`;
// ginger tabby cat from above, head pointing up (-y). parts: .wutl tail, .wupw paw, .wuce eyes (open/half), .wucz sleeping curl
window.WUCAT=()=>`<g class="wucat"><g class="wuwk"><g class="wutl"><path d="M0 70Q10 150 -20 210Q-40 240 -10 250" stroke="#d9822b" stroke-width="26" fill="none" stroke-linecap="round"/><path d="M-10 220Q-30 236 -10 250" stroke="#b5641c" stroke-width="26" fill="none" stroke-linecap="round"/></g>
 <ellipse cx="0" cy="20" rx="66" ry="104" fill="#e08d34"/>${[0,1,2,3].map(i=>`<path d="M-58 ${-20+i*34}Q0 ${-6+i*34} 58 ${-20+i*34}" stroke="#b5641c" stroke-width="12" fill="none" stroke-linecap="round"/>`).join('')}
 <ellipse cx="-44" cy="102" rx="18" ry="24" fill="#e08d34"/><ellipse cx="44" cy="102" rx="18" ry="24" fill="#e08d34"/>
 <g class="wupw"><ellipse cx="-36" cy="-64" rx="18" ry="26" fill="#e08d34"/><ellipse cx="-36" cy="-82" rx="15" ry="12" fill="#fff1df"/></g><ellipse cx="36" cy="-64" rx="18" ry="26" fill="#e08d34"/><ellipse cx="36" cy="-82" rx="15" ry="12" fill="#fff1df"/>
 <g transform="translate(0 -92)"><path d="M-44 -18L-50 -74L-12 -40ZM44 -18L50 -74L12 -40Z" fill="#e08d34"/><path d="M-40 -28L-44 -60L-20 -40ZM40 -28L44 -60L20 -40Z" fill="#f6b6a8"/>
 <ellipse cx="0" cy="0" rx="54" ry="48" fill="#e89a40"/><path d="M-20 -44l6 22M0 -48v24M20 -44l-6 22" stroke="#b5641c" stroke-width="8" stroke-linecap="round"/>
 <g class="wuce" data-k="open"><ellipse cx="-20" cy="4" rx="11" ry="13" fill="#b8e04a"/><ellipse cx="20" cy="4" rx="11" ry="13" fill="#b8e04a"/><ellipse cx="-20" cy="4" rx="3.5" ry="11" fill="#13222b"/><ellipse cx="20" cy="4" rx="3.5" ry="11" fill="#13222b"/></g>
 <g class="wuce" data-k="half" opacity="0"><path d="M-32 2h24M8 2h24" stroke="#13222b" stroke-width="5" stroke-linecap="round"/><path d="M-30 2a10 6 0 0 0 20 0M10 2a10 6 0 0 0 20 0" fill="#b8e04a"/><path d="M-34 -10l20 6M34 -10l-20 6" stroke="#b5641c" stroke-width="6" stroke-linecap="round"/></g>
 <path d="M-6 22h12l-6 8z" fill="#f08f86"/><path d="M-20 34q20 10 40 0" stroke="#7a3b16" stroke-width="3" fill="none"/>
 <path d="M-30 26h-44M-30 32l-40 10M30 26h44M30 32l40 10" stroke="#fff" stroke-width="2.5" opacity=".8"/></g></g></g>`;
// sun / moon light falling across the room
window.WULIGHT=(u,md)=>md=='night'?`<rect x="-300" y="-300" width="1680" height="2520" fill="#0b1640" opacity=".62"/><path d="M1080 300L1080 900L560 1700L240 1700Z" fill="#9ab8ff" opacity=".12"/>`
 :`<defs><linearGradient id="${u}sb" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff2c4" stop-opacity=".55"/><stop offset="1" stop-color="#ffd08a" stop-opacity=".1"/></linearGradient></defs>
 <rect x="-300" y="-300" width="1680" height="2520" fill="${md=='dawn'?'#ff9a5a':'#6e86c0'}" opacity="${md=='dawn'?.1:.12}"/><path d="M1080 320L1080 820L520 1720L140 1720Z" fill="url(#${u}sb)"/>
 ${[...Array(18)].map((_,i)=>`<circle class="wumt" data-i="${i}" cx="0" cy="0" r="${3+WUr(i+3)*4}" fill="#fff8dc" opacity=".6"/>`).join('')}`;
