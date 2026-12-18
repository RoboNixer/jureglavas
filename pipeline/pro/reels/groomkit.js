// GROOMKIT (2026-12-18 10:00 FUN FACT): a DOG-GROOMING SALON seen from the snowy street. GDOG(style,u) small fluffy dog ('xmas' = dyed red/green ears, bows, glitter collar, antlers | 'plain' = fresh cream fluff + red collar), groups .gtl tail, .gant antlers, .glid eyelids, .ghd head. GSALON(u,o) shop front with striped awning, name board, big window onto a mint grooming room (table, dryer arm, shampoo shelf, mirror), wreath door, brick base, snowy pavement; o.name, o.sub, o.note (sticky note on the glass), o.card (handwritten card), o.night (lit window at dusk). GBUB(n,u) bubble field, GLEAD() your gloved hand holding a red lead.
(function(){const ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const fluff=(cx,cy,rx,ry,n,fill,amp=14)=>{let d='';for(let i=0;i<n;i++){const a=i/n*Math.PI*2;d+=`<circle cx="${(cx+Math.cos(a)*rx).toFixed(1)}" cy="${(cy+Math.sin(a)*ry).toFixed(1)}" r="${amp+(i%3)*4}" fill="${fill}"/>`}return d+`<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="${fill}"/>`};
window.GDOG=(st='plain',u='gd')=>{const X=st=='xmas',body='#fbf4e6',sh='#e9dcc4';const earL=X?'#e5243b':'#f1e6cf',earR=X?'#18a058':'#f1e6cf';
 const bow=(x,y,c,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M0 0L-34 -22Q-42 0 -34 22Z" fill="${c}"/><path d="M0 0L34 -22Q42 0 34 22Z" fill="${c}"/><circle r="10" fill="#ffd43b"/></g>`;
 const ant=`<g class="gant"><g transform="translate(0 -70)">${ln('M-40 -140Q-70 -200 -60 -250M-60 -205Q-95 -215 -105 -240M-58 -235Q-30 -255 -30 -280','#9a5b2a',14)}${ln('M40 -140Q70 -200 60 -250M60 -205Q95 -215 105 -240M58 -235Q30 -255 30 -280','#9a5b2a',14)}<circle cx="-60" cy="-252" r="9" fill="#ffd43b"/><circle cx="60" cy="-252" r="9" fill="#e5243b"/></g></g>`;
 return `<g>
 <ellipse cx="0" cy="8" rx="170" ry="26" fill="#000" opacity=".18"/>
 <g class="gtl" style="transform-origin:120px -150px">${fluff(150,-190,34,30,8,X?'#e5243b':body,12)}</g>
 ${fluff(0,-120,140,80,12,body,20)}
 ${[-95,-45,45,95].map((x,i)=>`<rect x="${x-22}" y="-80" width="44" height="86" rx="20" fill="${i%2?sh:body}"/>${fluff(x,0,24,10,6,body,10)}`).join('')}
 ${X?`<path d="M-120 -60H120" stroke="#e5243b" stroke-width="0"/>`:''}
 <g class="ghd" style="transform-origin:0px -180px">
  ${fluff(0,-240,92,84,12,body,22)}
  <g transform="translate(-92 -232) rotate(18)">${fluff(0,30,34,56,7,earL,14)}</g>
  <g transform="translate(92 -232) rotate(-18)">${fluff(0,30,34,56,7,earR,14)}</g>
  ${fluff(0,-322,52,30,7,X?'#fff6fb':body,16)}
  <ellipse cx="0" cy="-196" rx="44" ry="34" fill="${sh}"/>
  <ellipse cx="0" cy="-212" rx="20" ry="14" fill="#2a1a12"/>
  ${ln('M-14 -186Q0 -174 14 -186','#2a1a12',5)}
  <g><circle cx="-36" cy="-252" r="15" fill="#2a1a12"/><circle cx="36" cy="-252" r="15" fill="#2a1a12"/><circle cx="-31" cy="-257" r="5" fill="#fff"/><circle cx="41" cy="-257" r="5" fill="#fff"/>
   <g class="glid"><rect x="-54" y="-270" width="36" height="0" fill="${body}"/><rect x="18" y="-270" width="36" height="0" fill="${body}"/></g></g>
  ${X?`${ln('M-56 -280L-18 -270M56 -280L18 -270','#2a1a12',6)}${ant}${bow(0,-338,'#e5243b',.9)}${bow(-104,-196,'#18a058',.7)}${bow(104,-196,'#e5243b',.7)}`:''}
 </g>
 <rect x="-78" y="-168" width="156" height="26" rx="12" fill="${X?'#18a058':'#e5243b'}"/>${X?[-60,-30,0,30,60].map((x,i)=>`<circle cx="${x}" cy="-155" r="7" fill="${['#ffd43b','#fff','#ffd43b','#fff','#ffd43b'][i]}"/>`).join(''):`<circle cx="0" cy="-140" r="14" fill="#ffd43b"/>`}
 ${X?`<g transform="translate(0 -110)"><rect x="-70" y="0" width="140" height="70" rx="18" fill="#e5243b"/>${[-45,-15,15,45].map(x=>`<path d="M${x} 12l8 14h-16z" fill="#fff"/>`).join('')}<path d="M-70 50H70" stroke="#fff" stroke-width="8" stroke-dasharray="14 10"/></g>`:''}
 </g>`};
window.GBUB=(n=14,u='gb')=>{let g='';for(let i=0;i<n;i++){const x=200+((i*137)%680),y=700+((i*271)%600),r=10+(i*7)%22;g+=`<g class="gbb" data-x="${x}" data-y="${y}"><circle cx="0" cy="0" r="${r}" fill="rgba(255,255,255,.35)" stroke="rgba(255,255,255,.9)" stroke-width="3"/><circle cx="${-r*.35}" cy="${-r*.35}" r="${r*.25}" fill="#fff" opacity=".8"/></g>`}return g};
window.GLEAD=()=>`<g><path d="M0 0Q-120 40 -260 10" stroke="#e5243b" stroke-width="12" fill="none" stroke-linecap="round"/><g transform="translate(20 -10)"><path d="M-20 -30Q-40 -30 -40 0Q-40 40 0 44L90 44V-44L20 -44Q-10 -60 -20 -30Z" fill="#3b4fd8"/><path d="M10 -40Q-6 -80 22 -76Q40 -72 40 -44" fill="#3b4fd8"/><rect x="86" y="-52" width="150" height="110" rx="20" fill="#2b3aa8"/><path d="M-30 10H60" stroke="#2b3aa8" stroke-width="5" opacity=".6"/></g></g>`;
window.GANTL=()=>`<g>${ln('M-60 0Q0 -40 60 0','#e5243b',12)}${ln('M-40 -16Q-70 -70 -60 -110M-58 -70Q-90 -80 -98 -100','#9a5b2a',12)}${ln('M40 -16Q70 -70 60 -110M58 -70Q90 -80 98 -100','#9a5b2a',12)}<circle cx="-60" cy="-112" r="8" fill="#ffd43b"/><circle cx="60" cy="-112" r="8" fill="#e5243b"/></g>`;
window.GSALON=(u='gs',o={})=>{const nt=!!o.night;const tiles=[];for(let y=600;y<1360;y+=60)for(let x=140;x<960;x+=60)tiles.push(`<rect x="${x+2}" y="${y+2}" width="56" height="56" rx="6" fill="${(x/60+y/60)%2?'#c5f0e2':'#b4e9d8'}"/>`);
 const bricks=[];for(let y=1400;y<1540;y+=34)for(let x=((y/34)%2)*40-40;x<1100;x+=80)bricks.push(`<rect x="${x+2}" y="${y+2}" width="76" height="30" rx="3" fill="${(x+y)%3?'#b8574a':'#a84a3f'}"/>`);
 const bottles=['#ff7aa8','#ffd43b','#7cc6ff','#a78bfa','#34d399','#fb923c'].map((c,i)=>`<g transform="translate(${190+i*64} 700)"><rect x="-18" y="-70" width="36" height="70" rx="10" fill="${c}"/><rect x="-8" y="-86" width="16" height="18" rx="4" fill="#fff"/><rect x="-12" y="-46" width="24" height="18" rx="3" fill="#fff" opacity=".75"/></g>`).join('');
 return `<defs><linearGradient id="${u}g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".0"/><stop offset=".45" stop-color="#fff" stop-opacity=".0"/><stop offset=".5" stop-color="#fff" stop-opacity=".35"/><stop offset=".56" stop-color="#fff" stop-opacity=".0"/><stop offset=".7" stop-color="#fff" stop-opacity=".18"/><stop offset=".74" stop-color="#fff" stop-opacity="0"/></linearGradient><radialGradient id="${u}l" cx=".5" cy=".35" r=".7"><stop offset="0" stop-color="#fff8d6" stop-opacity="${nt?.55:.25}"/><stop offset="1" stop-color="#fff8d6" stop-opacity="0"/></radialGradient></defs>
 <rect x="-200" y="-200" width="1480" height="2400" fill="${nt?'#d77d9e':'#f7a8c4'}"/>
 ${Array.from({length:14},(_,i)=>`<rect x="${-200+i*110}" y="-200" width="55" height="2400" fill="#fff" opacity=".07"/>`).join('')}
 <g>${Array.from({length:12},(_,i)=>`<path d="M${-100+i*110} 250h110v170h-110z" fill="${i%2?'#fff':'#2fb89a'}"/><path d="M${-100+i*110} 420a55 40 0 0 0 110 0z" fill="${i%2?'#fff':'#2fb89a'}"/>`).join('')}<rect x="-120" y="236" width="1320" height="22" fill="#1f8a73"/></g>
 <rect x="150" y="478" width="780" height="92" rx="20" fill="#fff8ee" stroke="#1f8a73" stroke-width="8"/>
 <text x="540" y="540" text-anchor="middle" font-family="Anton" font-size="56" letter-spacing="4" fill="#e0457a">${o.name||'PAWS &amp; BUBBLES'}</text>
 <rect x="110" y="590" width="860" height="800" rx="28" fill="#fff"/>
 <g clip-path="url(#${u}c)"><clipPath id="${u}c"><rect x="134" y="612" width="812" height="756" rx="16"/></clipPath>${tiles.join('')}
  <rect x="160" y="712" width="420" height="16" rx="6" fill="#e8c9a0"/>${bottles}
  <rect x="660" y="640" width="250" height="300" rx="120" fill="#e8fffa" stroke="#fff" stroke-width="12"/><path d="M700 700q40 -40 90 -30" stroke="#fff" stroke-width="10" fill="none" opacity=".8"/>
  <g class="gdry"><path d="M930 620V760Q930 800 880 810L800 820" stroke="#9aa6b2" stroke-width="14" fill="none"/><g transform="translate(790 830) rotate(20)"><rect x="-70" y="-34" width="110" height="68" rx="30" fill="#ff7aa8"/><rect x="34" y="-24" width="40" height="48" rx="8" fill="#2a2440"/></g></g>
  <rect x="134" y="612" width="812" height="756" fill="url(#${u}l)"/>
  <rect x="250" y="1188" width="580" height="40" rx="12" fill="#5b5f97"/><rect x="290" y="1228" width="24" height="160" fill="#3f4374"/><rect x="766" y="1228" width="24" height="160" fill="#3f4374"/>
  ${o.spare?`<g transform="translate(345 1182) rotate(-8) scale(.8)">${GANTL()}</g>`:''}<g class="gdog" transform="translate(540 1192)"></g>
  <g class="gbub">${GBUB(14,u)}</g>
 </g>
 <rect x="134" y="612" width="812" height="756" rx="16" fill="url(#${u}g)"/>
 <rect x="110" y="590" width="860" height="800" rx="28" fill="none" stroke="#1f8a73" stroke-width="14"/>
 ${o.note?`<g transform="translate(200 650) rotate(-6)"><rect width="210" height="150" fill="#ffe14d"/><rect x="70" y="-14" width="70" height="26" fill="#fff" opacity=".7"/><text x="105" y="86" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="${o.noteSize||64}" fill="#c2185b">${o.note}</text></g>`:''}
 ${o.card?`<g transform="translate(620 1020) rotate(5)"><rect width="300" height="150" rx="10" fill="#fff" stroke="#e0457a" stroke-width="5"/><text x="150" y="62" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="44" fill="#13222b">${o.card[0]}</text><text x="150" y="116" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="40" fill="#e0457a">${o.card[1]}</text></g>`:''}
 <g transform="translate(540 590)"><circle r="44" fill="none" stroke="#1f8a73" stroke-width="18"/>${[0,1,2,3,4,5].map(i=>`<circle cx="${Math.cos(i)*44}" cy="${Math.sin(i)*44}" r="8" fill="${i%2?'#e5243b':'#ffd43b'}"/>`).join('')}<path d="M-14 40l-14 34M14 40l14 34" stroke="#e5243b" stroke-width="10"/></g>
 <path d="M90 1390H990" stroke="#fff" stroke-width="40" stroke-linecap="round"/>
 ${bricks.join('')}
 <rect x="-200" y="1530" width="1480" height="700" fill="${nt?'#c9d6ec':'#eef4fb'}"/>${ln('M-200 1534Q300 1510 600 1536T1280 1530','#fff',30)}
 <g opacity=".5">${Array.from({length:9},(_,i)=>`<ellipse cx="${80+i*130}" cy="${1600+(i%3)*60}" rx="40" ry="10" fill="#b9c8dd"/>`).join('')}</g>`};
})();
