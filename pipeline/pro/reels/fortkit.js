// FORTKIT (2026-12-26 22:00 REMINDER FOR TOMORROW 'Skip the recycling after Christmas... and by New Year, your hall is a cardboard castle.')
// drawings for reel.html kind `boxfort` and theme `kraft` (kraft-paper caption strips + parcel-tape edge + yellow highlight, stamp = a shipping label).
// FTHALL(u,{clear}) = YOUR FRONT HALL seen straight on (world 1080x1920): sage wallpaper with stripes + white wainscot, black/white checker floor (y 1380+),
//   coat hooks with coats + a swinging scarf (.ftsc) at x 120..300, two framed pictures, a pendant lamp (.ftlp swings), the NAVY FRONT DOOR at x 600..880,
//   y 400..1390 with a frosted window (y 450..690) where the POSTMAN's silhouette bobs (.ftpm, only when !clear) and a brass letterbox that flaps (.ftlb).
// FTFORT() = the CARDBOARD CASTLE (front layer): ~40 unflattened delivery boxes (kraft shades, parcel tape, 'THIS WAY UP' arrows, '📦' labels) stacked into a
//   left tower (x 160..390, top y 640), a keep (x 390..690, top y 830) with crenellations + arrow slits, a right tower that BLOCKS THE DOOR (x 690..910, top y 590)
//   with a waving red flag (.ftfl), a hinged cardboard DRAWBRIDGE (.ftdb, closed) on two strings, the KID peeking out of the left tower in a box knight helmet
//   (.ftkid, bobs) and the CAT sitting on the keep (.ftcat, tail swish .fttl), tissue paper + bubble wrap on the floor.
// FTCLEAR() = same hall, tidy: flattened cardboard tied with string by the door, the delivered parcel on the mat, ONE box in the middle with the CAT peeking out
//   (.ftcat2) and the kid behind it in the helmet waving (.ftkid2).
(function(){
 const ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
 const R=i=>{const x=Math.sin(i*91.7+3.3)*43758.5453;return x-Math.floor(x)};
 const KR=['#c9925a','#b98048','#d6a46c','#c08a50','#a87440'];
 const box=(x,y,w,h,i,o={})=>{const c=KR[i%KR.length],tp=R(i)>.4;
  return `<g><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="4" fill="${c}" stroke="#7a5228" stroke-width="3"/>
  <rect x="${x}" y="${y}" width="${w}" height="${Math.min(14,h*.12)}" fill="#000" opacity=".08"/>
  ${tp?`<rect x="${x+w/2-12}" y="${y}" width="24" height="${h}" fill="#e8c48a" opacity=".75"/>`:''}
  ${R(i+7)>.6&&w>90?`<g transform="translate(${x+18} ${y+h-40})">${ln('M10 30V4M0 14L10 2L20 14','#3a2410',4)}${ln('M34 30V4M24 14L34 2L44 14','#3a2410',4)}</g>`:''}
  ${R(i+3)>.55&&w>110&&h>70?`<rect x="${x+w-78}" y="${y+16}" width="60" height="40" rx="3" fill="#fffaf0"/>${ln(`M${x+w-70} ${y+30}H${x+w-28}M${x+w-70} ${y+42}H${x+w-40}`,'#8a8a8a',3)}`:''}
  ${o.slit?`<rect x="${x+w/2-9}" y="${y+h*.25}" width="18" height="${h*.5}" rx="9" fill="#2a1a0c"/>`:''}</g>`};
 window.FTHALL=(u,o={})=>{const cl=o.clear;
  let g=`<defs><linearGradient id="${u}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fa89a"/><stop offset="1" stop-color="#9cbfb0"/></linearGradient>
  <radialGradient id="${u}l" cx=".5" cy=".2" r=".6"><stop offset="0" stop-color="#fff3c8" stop-opacity=".55"/><stop offset="1" stop-color="#fff3c8" stop-opacity="0"/></radialGradient></defs>
  <rect x="-200" y="-200" width="1480" height="1600" fill="url(#${u}w)"/>
  ${[...Array(16)].map((_,i)=>`<rect x="${-180+i*90}" y="-200" width="22" height="1180" fill="#fff" opacity=".12"/>`).join('')}
  <rect x="-200" y="980" width="1480" height="400" fill="#f3efe4"/>${[...Array(12)].map((_,i)=>`<rect x="${-150+i*130}" y="1020" width="100" height="320" rx="6" fill="none" stroke="#d8d0bc" stroke-width="6"/>`).join('')}
  <rect x="-200" y="970" width="1480" height="22" fill="#fffaf0"/><rect x="-200" y="1360" width="1480" height="30" fill="#e2d8c2"/>`;
  // checker floor in soft perspective
  for(let r=0;r<8;r++)for(let c=-4;c<14;c++){const y0=1390+r*r*9+r*50,y1=1390+(r+1)*(r+1)*9+(r+1)*50,sp=1+r*.16,x0=540+(c*110-540)*sp,x1=540+((c+1)*110-540)*sp,sp2=1+(r+1)*.16,x2=540+(c*110-540)*sp2,x3=540+((c+1)*110-540)*sp2;
   g+=`<path d="M${x0} ${y0}L${x1} ${y0}L${x3} ${y1}L${x2} ${y1}Z" fill="${(r+c)%2?'#2a2a32':'#efeae0'}"/>`}
  // pictures
  g+=`<g transform="translate(330 560)"><rect x="-70" y="-90" width="140" height="170" fill="#fffaf0" stroke="#3a2a20" stroke-width="12"/><circle cx="0" cy="-20" r="34" fill="#f2b84a"/><path d="M-56 70L-10 10L20 40L40 20L60 70Z" fill="#5a9a6a"/></g>
  <g transform="translate(500 470)"><rect x="-50" y="-60" width="100" height="120" fill="#ffe0e6" stroke="#c9a24a" stroke-width="10"/><text x="0" y="20" text-anchor="middle" font-size="60">🎄</text></g>`;
  // coat hooks + coats + scarf
  g+=`<rect x="100" y="640" width="220" height="24" rx="8" fill="#5a3a22"/>${[140,210,280].map(x=>`<circle cx="${x}" cy="652" r="9" fill="#d8b04a"/>`).join('')}
  <path d="M110 660Q100 820 120 960L190 960Q200 800 170 660Z" fill="#c8402a"/><path d="M180 660Q170 830 196 990L260 990Q262 820 240 660Z" fill="#2a4a7a"/>
  <g class="ftsc" style="transform-origin:280px 660px"><path d="M270 660Q260 800 268 900L292 900Q300 790 292 660Z" fill="#ffd23f"/>${[0,1,2].map(i=>`<rect x="266" y="${700+i*60}" width="30" height="16" fill="#e8245e"/>`).join('')}</g>`;
  // pendant lamp
  g+=`<g class="ftlp" style="transform-origin:470px -200px">${ln('M470 -200V250','#2a2a2a',4)}<path d="M420 250H520L500 300H440Z" fill="#e2a83a"/><circle cx="470" cy="304" r="12" fill="#fff6c8"/><ellipse cx="470" cy="520" rx="260" ry="320" fill="url(#${u}l)"/></g>`;
  // the door
  g+=`<rect x="584" y="384" width="312" height="1010" fill="#fffaf0"/><rect x="600" y="400" width="280" height="990" fill="#1f3358"/>
  <rect x="640" y="450" width="200" height="240" rx="10" fill="#c8d8e8"/>
  ${cl?'':`<g class="ftpm" opacity=".55"><circle cx="740" cy="540" r="40" fill="#3a4a5a"/><path d="M690 520H790L770 490H710Z" fill="#3a4a5a"/><path d="M670 690Q680 590 740 590Q800 590 810 690Z" fill="#3a4a5a"/></g>`}
  <rect x="640" y="450" width="200" height="240" rx="10" fill="#fff" opacity=".25"/>${ln('M740 450V690M640 570H840','#fffaf0',8)}
  <rect x="640" y="760" width="200" height="200" rx="8" fill="none" stroke="#2c4570" stroke-width="10"/><rect x="640" y="1080" width="200" height="240" rx="8" fill="none" stroke="#2c4570" stroke-width="10"/>
  <rect x="680" y="1000" width="120" height="34" rx="6" fill="#c99a30"/><rect class="ftlb" x="686" y="1004" width="108" height="14" rx="4" fill="#e8c050" style="transform-box:fill-box;transform-origin:top"/>
  <circle cx="626" cy="900" r="14" fill="#d8b04a"/>`;
  if(cl)g+=`<rect x="620" y="1392" width="250" height="40" rx="10" fill="#8a5a3a"/><text x="745" y="1421" text-anchor="middle" font-family="Anton" font-size="26" fill="#f3d8b0">HELLO</text>`;
  return g};
 window.FTKID=(cls,wave)=>`<g class="${cls}">${PLPER({sk:'#8a5a3c'})}
  <g transform="translate(0 -500)"><path d="M-104 -40L-104 40L104 40L104 -40Z" fill="#c9925a" stroke="#7a5228" stroke-width="5"/><path d="M-104 -40L-150 -96L-60 -84L-40 -40Z" fill="#d6a46c" stroke="#7a5228" stroke-width="4"/><path d="M104 -40L150 -96L60 -84L40 -40Z" fill="#d6a46c" stroke="#7a5228" stroke-width="4"/>
  <rect x="-16" y="-40" width="32" height="80" fill="#e8c48a"/><path d="M0 -40V-110" stroke="#7a5228" stroke-width="5"/><path class="ftpl" d="M0 -110L54 -96L0 -80Z" fill="#e8245e"/></g>
  ${wave?`<g class="ftwv" style="transform-origin:120px -260px"><path d="M120 -260Q170 -330 190 -420" stroke="#8a5a3c" stroke-width="34" fill="none" stroke-linecap="round"/><circle cx="192" cy="-430" r="26" fill="#8a5a3c"/></g>`:''}</g>`;
 const cat=(cls,s)=>`<g class="${cls}"><g transform="scale(${s})"><path class="fttl" d="M60 40Q140 30 130 -60" stroke="#e8893a" stroke-width="22" fill="none" stroke-linecap="round" style="transform-origin:60px 40px"/>
  <path d="M-70 60Q-80 -20 -40 -50L40 -50Q80 -20 70 60Z" fill="#f09a48"/><path d="M-60 -60L-70 -140L-20 -96Z M60 -60L70 -140L20 -96Z" fill="#f09a48"/><path d="M-56 -82L-62 -124L-34 -98Z M56 -82L62 -124L34 -98Z" fill="#ffb8c0"/>
  <ellipse cx="0" cy="-60" rx="70" ry="56" fill="#f09a48"/>${[-24,24].map(x=>`<g class="vey" style="transform-box:fill-box;transform-origin:center"><ellipse cx="${x}" cy="-66" rx="14" ry="16" fill="#e8f070"/><ellipse cx="${x}" cy="-66" rx="5" ry="13" fill="#1a1a1a"/></g>`).join('')}
  <path d="M-8 -42H8L0 -32Z" fill="#e8245e"/>${ln('M0 -32Q-10 -22 -18 -28M0 -32Q10 -22 18 -28','#7a3a10',4)}${ln('M-30 -40L-80 -48M-30 -34L-80 -30M30 -40L80 -48M30 -34L80 -30','#fff',3)}
  ${[-40,-10,20].map(x=>`<path d="M${x} -110q10 -6 20 0" stroke="#c8702a" stroke-width="6" fill="none"/>`).join('')}</g></g>`;
 window.FTFORT=()=>{let g='',i=0;
  // floor mess
  g+=`<ellipse cx="540" cy="1520" rx="460" ry="40" fill="#000" opacity=".18"/>${[[200,1560,'#ff5a8a'],[860,1590,'#5ac8ff'],[420,1610,'#ffd23f']].map(([x,y,c])=>`<path d="M${x-60} ${y}Q${x-20} ${y-40} ${x+10} ${y-6}Q${x+40} ${y-36} ${x+70} ${y+6}Q${x+20} ${y+30} ${x-60} ${y}Z" fill="${c}" opacity=".85"/>`).join('')}
  <g transform="translate(640 1620)"><rect x="-80" y="-24" width="160" height="48" rx="8" fill="#e8f4ff" opacity=".8"/>${[...Array(12)].map((_,k)=>`<circle cx="${-66+(k%6)*26}" cy="${-10+((k/6)|0)*20}" r="8" fill="#fff" stroke="#b8d0e8" stroke-width="2"/>`).join('')}</g>`;
  // kid behind the left tower
  g+=`<g class="ftkidW" transform="translate(540 905) scale(.42)">${FTKID('ftkid')}</g>`;
  // left tower
  const lt=[[160,1290,230,190],[170,1110,210,180],[160,950,230,160],[175,790,200,160],[165,640,220,150]];lt.forEach(b=>g+=box(...b,i++,{slit:i==3}));
  [0,1,2].forEach(k=>g+=box(165+k*76,600,64,44,i++));
  // keep
  [[390,1300,300,180],[400,1140,280,160],[390,990,300,150],[405,860,270,130]].forEach(b=>g+=box(...b,i++,{slit:i%2==0}));
  [0,1,2,3].forEach(k=>g+=box(405+k*70,815,56,48,i++));
  // cat on the keep
  g+=`<g class="ftcatW" transform="translate(320 596)">${cat('ftcat',.8)}</g>`;
  // right tower in front of the door
  const rt=[[690,1280,220,200],[700,1100,200,180],[690,930,220,170],[705,760,190,170],[695,600,210,160]];rt.forEach(b=>g+=box(...b,i++,{slit:i==22}));
  [0,1,2].forEach(k=>g+=box(698+k*72,560,58,44,i++));
  g+=`${ln('M800 560V380','#5a3a22',8)}<path class="ftfl" d="M800 384Q850 370 900 390Q870 420 900 450Q850 430 800 446Z" fill="#e8245e" style="transform-origin:800px 410px"/><text x="840" y="428" text-anchor="middle" font-size="30">👑</text>`;
  // drawbridge (closed) + strings + front boxes
  g+=`${box(120,1400,180,120,i++)}${box(780,1410,170,110,i++)}
  <g class="ftdb" style="transform-origin:540px 1490px"><rect x="455" y="1270" width="170" height="220" rx="6" fill="#a87440" stroke="#5a3a1a" stroke-width="5"/>${[0,1,2,3,4].map(k=>ln(`M460 ${1300+k*40}H620`,'#7a5228',4)).join('')}<text x="540" y="1400" text-anchor="middle" font-family="Anton" font-size="34" fill="#3a2410" transform="rotate(-4 540 1400)">KEEP OUT</text></g>
  ${ln('M470 1280L420 1000M610 1280L660 1000','#e8e0c8',5)}`;
  return g};
 window.FTCLEAR=()=>{let g='';
  // flattened stack tied with string by the door
  g+=`<g transform="translate(310 1420)">${[...Array(7)].map((_,k)=>`<rect x="-130" y="${-k*16-16}" width="260" height="14" rx="3" fill="${KR[k%5]}" stroke="#7a5228" stroke-width="2" transform="rotate(${(R(k)*4-2).toFixed(1)})"/>`).join('')}${ln('M-60 -130V0M60 -130V0','#e8e0c8',5)}<text x="0" y="-150" text-anchor="middle" font-family="Anton" font-size="34" fill="#2f6a3a">♻ RECYCLING</text></g>
  <g transform="translate(740 1390)"><rect x="-70" y="-60" width="140" height="70" rx="6" fill="#c9925a" stroke="#7a5228" stroke-width="3"/><rect x="-12" y="-60" width="24" height="70" fill="#e8c48a"/><g class="ftgl"><text x="80" y="-60" font-size="34">✨</text></g></g>
  <ellipse cx="540" cy="1500" rx="250" ry="30" fill="#000" opacity=".2"/>
  <g class="ftkid2W" transform="translate(430 1300) scale(.62)">${FTKID('ftkid2',1)}</g>
  <g class="ftcat2W" transform="translate(600 1260)">${cat('ftcat2',.9)}</g>
  ${box(380,1240,330,260,3)}<rect x="380" y="1226" width="330" height="22" rx="4" fill="#b98048"/>
  <path d="M380 1240L330 1180L420 1190Z M710 1240L760 1180L670 1190Z" fill="#d6a46c" stroke="#7a5228" stroke-width="3"/>`;
  return g};
})();
