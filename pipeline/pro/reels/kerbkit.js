// KERBKIT (2026-12-27 22:00 REMINDER FOR TOMORROW, Sunday 'Set up your week': 'Your whole week is hanging on the Christmas tree... and on Saturday, the tree goes out.')
// drawings for reel.html kind `kerbtree` (theme `gifttag` fits).
// KBST(u,{clear}) = YOUR TERRACED HOUSE FROM THE ROAD on a snowy winter DAWN (world 1080x1920): peach/lilac sky, far snowy roofs + chimney smoke (.kbsm),
//   red-brick front (y 300..1060) with two upstairs windows, a teal FRONT DOOR open at x 110..320 (y 560..1060, warm hall light), a BAY WINDOW x 470..900
//   (y 560..900) with the empty tree corner + a drooping string of fairy lights (.kbfl blink), snowy low garden wall (top y 960), grey pavement y 1070..1440,
//   kerb + slushy road below, green + blue wheelie bins (x 880..1060), a lamp post, falling snow (.kbsn circles, animated by the kind).
// KBTREE({tags,clear}) = the Christmas tree LYING ON THE PAVEMENT (tip left x 120, trunk right x 900, centre y 1230), tinsel, a few baubles, a squashed gold star.
//   tags = paper luggage tags on red string (.kbtg, data-i, they flutter), each with a day + a job in Caveat. clear = bare tree + a '♻ TREE COLLECTION' label.
// KBFOX() = a small side-on red fox (origin = feet, faces right, ~200 wide); .kbfh head (sniffs), .kbft tail (swish).
// KBPER(o) = TBPAL waist-up person (tubkit.js) passthrough with a dressing-gown collar option (o.gown colour).
(function(){
 const ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
 const R=i=>{const x=Math.sin(i*91.7+3.3)*43758.5453;return x-Math.floor(x)};
 window.KBST=(u,o={})=>{const cl=o.clear;
  let g=`<defs><linearGradient id="${u}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${cl?'#9fc4ea':'#b9a8d8'}"/><stop offset=".55" stop-color="${cl?'#f6dcc0':'#f4b8a8'}"/><stop offset="1" stop-color="${cl?'#fff1d8':'#ffd8b8'}"/></linearGradient>
  <linearGradient id="${u}b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a5503a"/><stop offset="1" stop-color="#8a3f2e"/></linearGradient>
  <radialGradient id="${u}w" cx=".5" cy=".6" r=".7"><stop offset="0" stop-color="#ffe2a0"/><stop offset="1" stop-color="#e8955a"/></radialGradient></defs>
  <rect x="-300" y="-300" width="1700" height="2600" fill="url(#${u}s)"/>
  <circle cx="${cl?820:860}" cy="${cl?200:330}" r="${cl?70:90}" fill="#fff4d6" opacity="${cl?.95:.8}"/>`;
  // far roofs + chimneys
  let fr='';for(let i=0;i<9;i++){const x=-180+i*170,h=60+R(i)*70;fr+=`<path d="M${x} 330L${x+85} ${300-h}L${x+170} 330Z" fill="#6c5a8a" opacity=".55"/><path d="M${x+40} ${318-h*.6}L${x+85} ${300-h}L${x+130} ${318-h*.6}Q${x+85} ${312-h*.75} ${x+40} ${318-h*.6}Z" fill="#fff" opacity=".85"/><rect x="${x+110}" y="${280-h}" width="22" height="40" fill="#5a4878" opacity=".6"/>`}
  g+=fr+`<g class="kbsm">${[0,1,2,3,4,5].map(i=>`<circle data-i="${i}" r="20" fill="#fff" opacity=".4"/>`).join('')}</g>`;
  // house front
  g+=`<rect x="-200" y="300" width="1480" height="770" fill="url(#${u}b)"/>`;
  for(let r=0;r<20;r++)for(let c=0;c<14;c++){if(R(r*31+c)>.55)g+=`<rect x="${-200+c*110+(r%2)*55}" y="${312+r*38}" width="100" height="30" rx="3" fill="#000" opacity="${(.04+R(r+c*7)*.06).toFixed(2)}"/>`}
  g+=`<path d="M-200 300H1280V286Q540 250 -200 286Z" fill="#fff"/><rect x="-200" y="292" width="1480" height="20" fill="#e8eef8"/>`;
  // upstairs windows
  [[150,360],[640,360]].forEach(([x,y])=>{g+=`<rect x="${x}" y="${y}" width="250" height="150" rx="6" fill="#fff"/><rect x="${x+12}" y="${y+12}" width="226" height="126" fill="${cl?'#cfe4f8':'#7a6aa0'}"/><path d="M${x+125} ${y+12}V${y+138}" stroke="#fff" stroke-width="10"/><rect x="${x-10}" y="${y+146}" width="270" height="16" rx="4" fill="#f2f2f2"/><path d="M${x-10} ${y+146}Q${x+125} ${y+128} ${x+260} ${y+146}Z" fill="#fff"/>`});
  // front door (open) + hall
  g+=`<rect x="96" y="546" width="238" height="520" rx="10" fill="#f2efe6"/><rect x="110" y="560" width="210" height="500" fill="url(#${u}w)"/>
  <rect x="140" y="600" width="60" height="80" rx="4" fill="#fff6e0" opacity=".7"/><path d="M200 620h80v8h-80z" fill="#8a5a3a" opacity=".5"/>
  <path d="M110 560L60 590V1080L110 1060Z" fill="#1f6f78"/><path d="M68 640L100 626V700L68 712Z" fill="#fff" opacity=".25"/><circle cx="96" cy="820" r="9" fill="#e8c35a"/>
  <text x="215" y="535" text-anchor="middle" font-family="Anton" font-size="34" fill="#fff" opacity=".9">27</text>${o.inDoor||''}`;
  // bay window
  g+=`<rect x="456" y="546" width="458" height="370" rx="10" fill="#f6f4ee"/><rect x="472" y="562" width="426" height="338" fill="url(#${u}w)"/>
  <path d="M472 562h120v338h-120z" fill="#d84a5a" opacity=".85"/><path d="M778 562h120v338h-120z" fill="#d84a5a" opacity=".85"/>
  <rect x="560" y="840" width="250" height="60" fill="#c97b4a" opacity=".5"/><rect x="640" y="860" width="70" height="40" rx="6" fill="#7a4a2a"/>
  ${ln('M500 600Q600 660 685 610Q770 660 870 600','#2a3a2a',3)}<g class="kbfl">${[...Array(9)].map((_,i)=>{const x=510+i*45,y=606+Math.sin(i/8*Math.PI*2)*28+Math.abs(Math.sin(i))*8;return `<circle data-i="${i}" cx="${x}" cy="${y+10}" r="9" fill="${['#ff5a6a','#ffd23f','#5ad1ff','#7ae07a'][i%4]}"/>`}).join('')}</g>
  <path d="M685 562V900M472 730H898" stroke="#f6f4ee" stroke-width="12"/>
  <rect x="446" y="910" width="478" height="22" rx="5" fill="#eee"/><path d="M446 910Q685 890 924 910Z" fill="#fff"/>`;
  // wall + hedge
  g+=`<rect x="-200" y="960" width="1480" height="110" fill="#9a4a36"/>${[...Array(16)].map((_,i)=>`<rect x="${-200+i*96}" y="${980+(i%2)*40}" width="90" height="34" fill="#000" opacity=".06"/>`).join('')}
  <path d="M-200 962Q-100 930 0 954Q120 926 240 952Q360 930 480 952Q600 928 720 952Q840 930 960 952Q1080 930 1280 954V972H-200Z" fill="#fff"/>`;
  // pavement + kerb + road
  g+=`<rect x="-200" y="1070" width="1480" height="370" fill="#c9ccd6"/>${[...Array(12)].map((_,i)=>ln(`M${-200+i*130} 1070L${-260+i*150} 1440`,'#aeb2c0',4)).join('')}${ln('M-200 1250H1280','#aeb2c0',4)}
  <path d="M-200 1072Q300 1056 700 1074T1280 1066V1100Q800 1090 400 1104T-200 1096Z" fill="#fff" opacity=".9"/>
  <rect x="-200" y="1440" width="1480" height="40" fill="#e8eaf0"/><rect x="-200" y="1480" width="1480" height="700" fill="#4a4a60"/>
  ${ln('M-200 1600Q540 1580 1280 1610','#7a7a92',22,'opacity=".6"')}${ln('M-200 1760Q540 1740 1280 1770','#7a7a92',22,'opacity=".6"')}
  <path d="M-200 1482Q200 1500 540 1488T1280 1492V1520Q900 1530 540 1518T-200 1520Z" fill="#fff" opacity=".8"/>`;
  // lamp post
  g+=`${ln('M1040 1430V520','#2a2a3a',18)}${ln('M1040 520Q1040 470 990 470','#2a2a3a',12)}<path d="M950 470H1030L1010 500H970Z" fill="#2a2a3a"/><ellipse cx="990" cy="504" rx="22" ry="8" fill="${cl?'#eee':'#ffe8a0'}"/>`;
  // bins
  const bin=(x,c,lab)=>`<g transform="translate(${x} 900)"><rect x="0" y="40" width="150" height="250" rx="10" fill="${c}"/><rect x="-8" y="20" width="166" height="34" rx="8" fill="${c}" stroke="#000" stroke-opacity=".15" stroke-width="4"/><path d="M-8 20Q75 4 158 20" stroke="#fff" stroke-width="12" fill="none"/><rect x="40" y="90" width="70" height="40" rx="4" fill="#fff" opacity=".85"/><text x="75" y="120" text-anchor="middle" font-family="Anton" font-size="24" fill="${c}">${lab}</text><circle cx="20" cy="290" r="20" fill="#222"/><circle cx="130" cy="290" r="20" fill="#222"/></g>`;
  g+=bin(830,'#2f7a4a','27')+bin(985,'#2f6ab0','♻');
  // falling snow (animated)
  g+=`<g class="kbsn" fill="#fff">${[...Array(46)].map((_,i)=>`<circle data-i="${i}" r="${(3+R(i+3)*6).toFixed(1)}" opacity="${(.6+R(i)*.4).toFixed(2)}"/>`).join('')}</g>`;
  return g};
 const TAGS=[['MON','return: the jumper',190,-6],['TUE','call Gran: thank you',340,5],['WED','Sam: book taxi!!',490,-4],['THU','dog in: fireworks!',640,6],['SUN','plan: next week',790,-4]];
 window.KBTREE=(o={})=>{const cl=o.clear,cy=1230;let g=`<ellipse cx="520" cy="${cy+150}" rx="470" ry="34" fill="#000" opacity=".18"/>`;
  // trunk
  g+=`<rect x="840" y="${cy-24}" width="130" height="48" rx="10" fill="#7a4a2a"/><ellipse cx="970" cy="${cy}" rx="14" ry="24" fill="#c9905a"/><ellipse cx="970" cy="${cy}" rx="7" ry="12" fill="#a8703a"/>`;
  // tiers, pointing left (apex at x)
  const tier=(ax,len,hh,c,d)=>{let p=`M${ax} ${cy}Q${ax+len*.6} ${cy-hh*.7} ${ax+len} ${cy-hh}`;const n=6;for(let i=0;i<n;i++){const y=cy-hh+(i+1)*2*hh/n;p+=`Q${ax+len+26} ${y-hh/n} ${ax+len-6+(i%2)*10} ${y}`}p+=`Q${ax+len*.6} ${cy+hh*.7} ${ax} ${cy}Z`;
   let n2='';for(let k=0;k<10;k++){const q=(k+.5)/10,yy=cy+(R(k+ax)-.5)*hh*1.3*q;n2+=ln(`M${ax+len*q} ${yy}l26 ${(R(k)*10-5).toFixed(0)}`,d,6,'opacity=".5"')}return `<path d="${p}" fill="${c}"/>${n2}`};
  g+=tier(560,300,165,'#1f6a3e','#2f8a52')+tier(400,280,140,'#237445','#3a9a5a')+tier(250,250,112,'#28804c','#45a865')+tier(120,220,84,'#2d8a52','#52b26e');
  // tinsel
  g+=ln(`M150 ${cy-40}Q300 ${cy+40} 450 ${cy-60}Q600 ${cy+70} 760 ${cy-80}Q820 ${cy+20} 860 ${cy+60}`,'#e8c35a',9,'stroke-dasharray="4 7" opacity=".95"');
  g+=ln(`M200 ${cy+40}Q340 ${cy-50} 500 ${cy+50}Q640 ${cy-40} 800 ${cy+90}`,'#d8dde8',8,'stroke-dasharray="3 6" opacity=".9"');
  [[300,cy+60,'#e8243c'],[520,cy-90,'#3a86ff'],[690,cy+100,'#ffd23f'],[420,cy+20,'#e86aa8'],[760,cy-20,'#e8243c']].forEach(([x,y,c])=>g+=`<circle cx="${x}" cy="${y}" r="22" fill="${c}"/><circle cx="${x-7}" cy="${y-7}" r="6" fill="#fff" opacity=".6"/><rect x="${x-6}" y="${y-30}" width="12" height="10" fill="#c9a84a"/>`);
  // squashed star at the tip
  g+=`<g transform="translate(112 ${cy+8}) rotate(-28) scale(1 .78)"><path d="M0 -44L12 -14L44 -14L18 6L28 38L0 18L-28 38L-18 6L-44 -14L-12 -14Z" fill="#ffd23f" stroke="#e0a820" stroke-width="5"/></g>`;
  // snow on top
  g+=`<path d="M200 ${cy-70}Q330 ${cy-120} 470 ${cy-110}Q620 ${cy-150} 760 ${cy-150}Q820 ${cy-160} 850 ${cy-140}" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" opacity=".9"/>`;
  if(!cl&&o.tags!==0){TAGS.forEach(([d,t,x,r],i)=>{const y0=cy-100-((i*37)%40);g+=`<g class="kbtg" data-i="${i}" data-x="${x}" data-y="${y0}" data-r="${r}" transform="translate(${x} ${y0}) rotate(${r}) scale(.86)">${ln('M0 0L0 60','#d8243c',4)}
   <g transform="translate(0 60)"><path d="M-14 0H14L70 26V196Q70 206 60 206H-60Q-70 206 -70 196V26Z" fill="#e8c890" stroke="#a8804a" stroke-width="4"/><circle cx="0" cy="22" r="9" fill="#fff" stroke="#a8804a" stroke-width="3"/>
   <text x="0" y="82" text-anchor="middle" font-family="Anton" font-size="38" fill="#c8243c">${d}</text>
   ${t.split(': ').length>1?`<text x="0" y="122" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="31" fill="#2a1a10">${t.split(': ')[0]}:</text><text x="0" y="156" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="28" fill="#2a1a10">${t.split(': ')[1]}</text>`:
    `<text x="0" y="126" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="30" fill="#2a1a10">${t.split(' ').slice(0,2).join(' ')}</text><text x="0" y="160" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="30" fill="#2a1a10">${t.split(' ').slice(2).join(' ')}</text>`}</g></g>`})}
  if(cl)g+=`<g transform="translate(700 ${cy+120}) rotate(-3)"><rect x="-140" y="-32" width="280" height="64" rx="10" fill="#2f7a4a"/><text y="12" text-anchor="middle" font-family="Anton" font-size="34" fill="#fff">♻ TREE COLLECTION</text></g>`;
  return g};
 window.KBFOX=()=>`<g class="kbft" style="transform-origin:-70px -60px"><path d="M-70 -60Q-170 -40 -190 -120Q-160 -100 -120 -110Q-90 -90 -70 -80Z" fill="#e8661f"/><path d="M-190 -120Q-176 -96 -150 -102Q-170 -118 -190 -120Z" fill="#fff3df"/></g>
  <path d="M-60 0V-40M-30 0V-40M40 0V-40M64 0V-40" stroke="#3a1a10" stroke-width="12" stroke-linecap="round"/>
  <ellipse cx="0" cy="-70" rx="90" ry="44" fill="#f07a2a"/><ellipse cx="20" cy="-56" rx="50" ry="22" fill="#fff3df" opacity=".8"/>
  <g class="kbfh" style="transform-origin:70px -90px"><path d="M60 -110L150 -78L168 -66Q150 -54 60 -50Z" fill="#f07a2a"/><path d="M110 -64L168 -66Q150 -54 80 -50Z" fill="#fff3df"/><circle cx="168" cy="-68" r="9" fill="#1d1a33"/>
   <path d="M66 -110L74 -158L102 -104Z" fill="#f07a2a"/><path d="M76 -116L80 -144L94 -112Z" fill="#3a1a10"/><circle cx="112" cy="-90" r="8" fill="#1d1a33"/><circle cx="115" cy="-93" r="3" fill="#fff"/></g>`;
 window.KBPER=(o={})=>TBPAL(o)+(o.gown?`<path d="M-70 -260L0 -120L70 -260L96 -250L0 -60L-96 -250Z" fill="${o.gown}" opacity=".95"/><path d="M-70 -260L0 -120L70 -260" stroke="#fff" stroke-width="6" fill="none" opacity=".5"/>`:'');
})();
