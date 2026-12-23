// CATKIT (2026-12-23 12:00 STORY 'Dan was meant to buy a star for the tree. So... the cat's up there.'): drawings for reel.html kind `catstar`,
// chat flag `paws` (phone on violet velvet with gold tinsel, paw prints and a bauble) and theme `glasshouse` (frosted-glass caption strips).
// GLROOM(u,{ok}) A GLASS-ROOFED CONSERVATORY AT NIGHT in world coords (1080x1920): violet night sky through cream glazing bars (sloped roof at the top),
//   moon, stars, snow-capped firs + falling snow (.gsn) outside, snow drifts on the bars, brick knee wall (y 1240-1420), terracotta/cream chequer floor,
//   monstera pot (left), swinging hanging fern (.gfn), wicker peacock chair (right), floor lantern (.glt flicker), fairy-light string (.gfl blink).
// GTREE(u,{ok}) a 1050-tall fir (base y 1430, tip 540,420) with baubles, blinking lights (.xl), gold tinsel, red velvet skirt + presents.
//   The top section sways in .gtip (pivot 540,760). ok:0 = TUXCAT clings to the tip; ok:1 = a glowing gold star (.gst rays) on the tip.
// TUXCAT({mode}) black-and-white tuxedo cat hugging a tree tip, origin = the tip. Moods (.md in .gch): wide|flat. Tail .gtl, tinsel halo .ghl.
// CATBOX() the star's cardboard box ('STAR ⭐') with the tuxedo cat asleep inside (.gzz z's, .gbr breathing). Origin = box bottom centre.
// KIDN() Noah: ginger bowl cut, green round glasses, freckles, blue-striped pyjamas, red socks. Origin = floor, head 0,-430. Moods (.md in .gkh): point|cheer.
//   .gka = pointing arm (rotate around 46,-330).
// YOUM() YOU: brown skin, long dark side braid, gold hoops, forest-green velvet jumper with cream dots, black trousers, slippers. Origin = floor, head 0,-660.
//   Moods (.md in .gyh): shock|glad; arms: .md data-m shock (hands on cheeks) | glad (one arm waving .gyw).
(function(){const K='#1d1530';const ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
 const g=(m,c)=>`<g class="md" data-m="${m}">${c}</g>`;
 const ey=(x,y,w,p,c='#fff')=>`<g class="vey" style="transform-origin:${x}px ${y}px"><circle cx="${x}" cy="${y}" r="${w}" fill="${c}"/><circle cx="${x}" cy="${y}" r="${p}" fill="${K}"/><circle cx="${x+p*.4}" cy="${y-p*.4}" r="${p*.36}" fill="#fff"/></g>`;
 const star5=(x,y,R,r,c,o='')=>{let d='';for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,q=i%2?r:R;d+=(i?'L':'M')+(x+q*Math.cos(a)).toFixed(1)+' '+(y+q*Math.sin(a)).toFixed(1)}return `<path d="${d}Z" fill="${c}" ${o}/>`};
 // ---------- the cat clinging to the tip (front view) ----------
 window.TUXCAT=()=>{const wh='#fbf7f2';
  const face=g('wide',`<ellipse cx="-24" cy="-8" rx="21" ry="24" fill="#ffd23f"/><ellipse cx="24" cy="-8" rx="21" ry="24" fill="#ffd23f"/><ellipse cx="-24" cy="-6" rx="7" ry="17" fill="${K}"/><ellipse cx="24" cy="-6" rx="7" ry="17" fill="${K}"/><circle cx="-20" cy="-16" r="5" fill="#fff"/><circle cx="28" cy="-16" r="5" fill="#fff"/>`)
   +g('flat',`<ellipse cx="-24" cy="-6" rx="21" ry="20" fill="#ffd23f"/><ellipse cx="24" cy="-6" rx="21" ry="20" fill="#ffd23f"/><ellipse cx="-24" cy="-2" rx="6" ry="13" fill="${K}"/><ellipse cx="24" cy="-2" rx="6" ry="13" fill="${K}"/><path d="M-48 -10Q-24 -34 0 -12V-30H-48ZM48 -10Q24 -34 0 -12V-30H48Z" fill="#141018"/>${ln('M-46 -12Q-24 -22 -4 -12M4 -12Q24 -22 46 -12',K,4)}`);
  return `<g class="gtl" style="transform-origin:40px 40px"><path d="M40 40Q120 90 104 190Q96 240 130 260" stroke="#141018" stroke-width="30" fill="none" stroke-linecap="round"/><path d="M118 244Q128 256 132 262" stroke="${wh}" stroke-width="30" stroke-linecap="round"/></g>
   <ellipse cx="0" cy="70" rx="86" ry="92" fill="#141018"/><path d="M-34 10Q0 0 34 10L24 140Q0 160 -24 140Z" fill="${wh}"/>
   <g><path d="M-80 60Q-130 90 -110 140" stroke="#141018" stroke-width="34" fill="none" stroke-linecap="round"/><ellipse cx="-108" cy="146" rx="22" ry="16" fill="${wh}"/><path d="M80 60Q130 90 110 140" stroke="#141018" stroke-width="34" fill="none" stroke-linecap="round"/><ellipse cx="108" cy="146" rx="22" ry="16" fill="${wh}"/></g>
   <g class="gch" transform="translate(0 -40)"><path d="M-66 -40L-58 -110L-14 -66ZM66 -40L58 -110L14 -66Z" fill="#141018"/><path d="M-56 -50L-52 -94L-26 -64ZM56 -50L52 -94L26 -64Z" fill="#ff9fb4"/>
    <ellipse cx="0" cy="0" rx="74" ry="66" fill="#141018"/><path d="M-30 20Q-34 0 0 -4Q34 0 30 20Q30 52 0 56Q-30 52 -30 20Z" fill="${wh}"/><path d="M-8 -60Q0 -30 8 -60L4 -20H-4Z" fill="${wh}"/>
    ${face}<path d="M-8 16H8L0 26Z" fill="#ff7a96"/>${ln('M0 26Q-10 38 -18 32M0 26Q10 38 18 32',K,3.5)}${ln('M-34 22L-80 14M-34 30L-82 34M34 22L80 14M34 30L82 34','#e8e0d8',3)}
    <g class="ghl"><ellipse cx="0" cy="-96" rx="62" ry="16" fill="none" stroke="#ffc53a" stroke-width="9" stroke-dasharray="4 7"/><ellipse cx="0" cy="-96" rx="62" ry="16" fill="none" stroke="#fff3b0" stroke-width="3"/></g></g>`};
 // ---------- star with rays ----------
 const STAR=`<g class="gst">${[...Array(12)].map((_,i)=>`<rect x="-5" y="-190" width="10" height="70" rx="5" fill="#ffe680" opacity=".55" transform="rotate(${i*30})"/>`).join('')}</g><circle r="120" fill="url(#gsg)"/>${star5(0,0,96,42,'#ffc53a')}${star5(-6,-6,62,26,'#ffe680')}`;
 // ---------- tree ----------
 const tier=(y,w,h,c1,c2)=>`<path d="M540 ${y}L${540+w} ${y+h}Q${540+w*.5} ${y+h+26} 540 ${y+h+10}Q${540-w*.5} ${y+h+26} ${540-w} ${y+h}Z" fill="${c1}"/><path d="M540 ${y}L${540-w} ${y+h}Q${540-w*.5} ${y+h+26} 540 ${y+h+10}Z" fill="${c2}"/>`;
 window.GTREE=(u,o={})=>{const T=[[420,120,200],[540,180,230],[680,240,250],[840,300,270],[1010,360,290]];
  const bl=[[500,620,'#e8243c'],[600,700,'#ffc53a'],[470,800,'#2fd0c0'],[640,860,'#e8243c'],[420,960,'#ffc53a'],[560,1000,'#b88cff'],[700,1080,'#2fd0c0'],[380,1120,'#e8243c'],[520,1180,'#ffc53a'],[650,1240,'#e8243c'],[330,1270,'#b88cff'],[760,1260,'#ffc53a']];
  const lt=[...Array(26)].map((_,i)=>{const y=560+i*30,w=(y-420)*.36;return [540+Math.sin(i*1.9)*w*.8,y,['#fff3b0','#ffb0d0','#a8f0ff'][i%3]]});
  const top=`${tier(...T[0],'#2e8a56','#236e44')}${tier(...T[1],'#2a8050','#1f643e')}`;
  const low=`${T.slice(2).map(q=>tier(...q,'#277a4b','#1c5e3a')).join('')}`;
  const tins=[[640,240],[800,300],[970,350],[1150,400]].map(([y,w])=>`<path d="M${540-w*.7} ${y}Q540 ${y+70} ${540+w*.7} ${y-10}" stroke="#ffc53a" stroke-width="10" fill="none" stroke-dasharray="2 9" stroke-linecap="round" opacity=".95"/>`).join('');
  const balls=bl.map(([x,y,c])=>`<circle cx="${x}" cy="${y}" r="24" fill="${c}"/><circle cx="${x-8}" cy="${y-8}" r="7" fill="#fff" opacity=".6"/><rect x="${x-6}" y="${y-30}" width="12" height="8" fill="#d9c27a"/>`).join('');
  const lights=lt.map(([x,y,c])=>`<circle class="xl" cx="${x.toFixed(0)}" cy="${y}" r="9" fill="${c}"/>`).join('');
  const gifts=[[330,1440,150,110,'#e8243c','#ffc53a'],[470,1460,120,90,'#2fd0c0','#fff'],[640,1450,170,120,'#b88cff','#ffc53a'],[790,1468,110,80,'#ffc53a','#e8243c']].map(([x,y,w,h,c,r])=>`<rect x="${x-w/2}" y="${y-h}" width="${w}" height="${h}" rx="8" fill="${c}"/><rect x="${x-9}" y="${y-h}" width="18" height="${h}" fill="${r}"/><rect x="${x-w/2}" y="${y-h*.6}" width="${w}" height="14" fill="${r}"/><path d="M${x} ${y-h}Q${x-40} ${y-h-40} ${x-6} ${y-h-4}Q${x+40} ${y-h-40} ${x} ${y-h}Z" fill="${r}"/>`).join('');
  return `<defs><radialGradient id="gsg"><stop offset="0" stop-color="#fff3b0" stop-opacity=".9"/><stop offset="1" stop-color="#ffc53a" stop-opacity="0"/></radialGradient></defs>
   <ellipse cx="540" cy="1400" rx="420" ry="60" fill="#8f1630"/><ellipse cx="540" cy="1392" rx="380" ry="44" fill="#b81d3c"/><rect x="510" y="1300" width="60" height="90" fill="#5a3418"/>
   ${low}${tins}${balls.split('</circle>').length?balls:''}${lights}${gifts}
   <g class="gtip" style="transform-origin:540px 760px">${top}<circle cx="500" cy="620" r="22" fill="#e8243c"/><circle cx="604" cy="700" r="22" fill="#ffc53a"/>
    <g transform="translate(540 430)">${o.ok?STAR:TUXCAT()}</g></g>`};
 // ---------- cat asleep in the star box ----------
 window.CATBOX=()=>`<ellipse cx="0" cy="6" rx="150" ry="18" fill="#000" opacity=".25"/><path d="M-130 -150H130V0H-130Z" fill="#c98a4a"/><path d="M-130 -150H130V-118H-130Z" fill="#b07436"/>
  <g class="gbr" style="transform-origin:0 -150px"><ellipse cx="0" cy="-150" rx="112" ry="44" fill="#141018"/><path d="M-60 -170Q0 -150 50 -168" stroke="#fbf7f2" stroke-width="14" fill="none" stroke-linecap="round"/>
   <circle cx="-74" cy="-176" r="44" fill="#141018"/><path d="M-110 -200L-112 -240L-84 -214ZM-58 -212L-44 -244L-36 -208Z" fill="#141018"/><path d="M-96 -170Q-74 -146 -52 -170Q-58 -150 -74 -148Q-90 -150 -96 -170Z" fill="#fbf7f2"/>
   ${ln('M-96 -182Q-88 -176 -80 -182M-68 -182Q-60 -176 -52 -182','#fbf7f2',3.5)}<ellipse cx="-40" cy="-136" rx="24" ry="14" fill="#fbf7f2"/>
   <path d="M90 -150Q150 -130 120 -100" stroke="#141018" stroke-width="24" fill="none" stroke-linecap="round"/></g>
  <path d="M-130 -150L-180 -200L-140 -210L-90 -150ZM130 -150L190 -196L150 -212L90 -150Z" fill="#dba062"/>
  <rect x="-80" y="-100" width="160" height="62" rx="8" fill="#fff6e0"/><text x="0" y="-56" text-anchor="middle" style="font:800 38px Inter Display,Inter;fill:#7a3e10">STAR ${'⭐'}</text>
  <g class="gzz" style="font:800 40px Inter Display,Inter" fill="#fff"><text x="-120" y="-240">z</text><text x="-150" y="-290" font-size="30">z</text></g>`;
 // ---------- kid ----------
 window.KIDN=()=>{const sk='#f6d2b8',hr='#e0642a',pj='#dfe8ff',st='#3b6fd6';
  const face=g('point',`${ey(-26,-6,19,9)}${ey(26,-6,19,9)}<ellipse cx="0" cy="40" rx="13" ry="17" fill="#7a2034"/>`)+g('cheer',`${ln('M-42 -4Q-26 -22 -10 -4M10 -4Q26 -22 42 -4',K,7)}<path class="vmo" style="transform-origin:0 30px" d="M-30 26Q0 66 30 26Z" fill="#7a2034"/><path d="M-24 28H24L20 36H-20Z" fill="#fff"/>`);
  const head=`<g class="gkh" transform="translate(0 -430)"><ellipse cx="0" cy="8" rx="70" ry="74" fill="${sk}"/><circle cx="-70" cy="14" r="13" fill="#eab79a"/><circle cx="70" cy="14" r="13" fill="#eab79a"/>
   <path d="M-78 4Q-86 -86 0 -90Q86 -86 78 4Q70 -26 50 -30L40 -14L28 -32L14 -14L0 -34L-14 -14L-28 -32L-40 -14L-50 -30Q-70 -26 -78 4Z" fill="${hr}"/>
   ${[[-40,24],[-30,32],[-48,34],[40,24],[30,32],[48,34]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="3" fill="#c9774a"/>`).join('')}${face}
   <circle cx="-26" cy="-6" r="28" fill="none" stroke="#1f9a5a" stroke-width="6"/><circle cx="26" cy="-6" r="28" fill="none" stroke="#1f9a5a" stroke-width="6"/>${ln('M-2 -8H2M-54 -10L-70 -16M54 -10L70 -16','#1f9a5a',6)}</g>`;
  const body=`<path d="M-70 -350Q-80 -240 -64 -150H64Q80 -240 70 -350Q36 -372 0 -372Q-36 -372 -70 -350Z" fill="${pj}"/>${[-330,-290,-250,-210,-170].map(y=>`<rect x="-76" y="${y}" width="152" height="14" fill="${st}" opacity=".85"/>`).join('')}
   <path d="M-24 -372Q0 -350 24 -372" stroke="${st}" stroke-width="8" fill="none"/>`;
  const legs=`<path d="M-56 -156H-6V-26H-56ZM6 -156H56V-26H6Z" fill="${pj}"/>${[-130,-90,-50].map(y=>`<rect x="-56" y="${y}" width="112" height="12" fill="${st}" opacity=".85"/>`).join('')}<path d="M-64 -30H-4V0H-70Q-74 -20 -64 -30ZM4 -30H64Q74 -20 70 0H4Z" fill="#e8243c"/>`;
  const armL=g('point',`<path d="M-66 -330Q-104 -260 -86 -190" stroke="${pj}" stroke-width="34" fill="none" stroke-linecap="round"/><circle cx="-86" cy="-184" r="19" fill="${sk}"/>`)+g('cheer',`<g class="gkc"><path d="M-66 -330Q-120 -400 -110 -470" stroke="${pj}" stroke-width="34" fill="none" stroke-linecap="round"/><circle cx="-110" cy="-478" r="19" fill="${sk}"/></g>`);
  const armR=`<g class="gka"><path d="M66 -330Q110 -400 118 -480" stroke="${pj}" stroke-width="34" fill="none" stroke-linecap="round"/><circle cx="118" cy="-490" r="19" fill="${sk}"/><path d="M118 -506V-540" stroke="${sk}" stroke-width="12" stroke-linecap="round"/></g>`;
  return `<ellipse cx="0" cy="4" rx="96" ry="14" fill="#000" opacity=".25"/>${legs}${armL}${body}${armR}${head}`};
 // ---------- you ----------
 window.YOUM=()=>{const sk='#a8714a',sd='#8a5634',hr='#2b1810',jm='#1f6b46',dot='#f6ecd6';
  const face=g('shock',`${ey(-28,-4,22,9)}${ey(28,-4,22,9)}${ln('M-52 -44Q-30 -64 -10 -50M10 -50Q30 -64 52 -44',hr,9)}<ellipse cx="0" cy="44" rx="15" ry="20" fill="#5a1a14"/><path class="swt" d="M64 -36Q74 -16 64 -6Q54 -16 64 -36Z" fill="#8fd8ff"/>`)
   +g('glad',`${ln('M-46 -2Q-28 -24 -10 -2M10 -2Q28 -24 46 -2',K,8)}${ln('M-52 -40Q-30 -54 -10 -44M10 -44Q30 -54 52 -40',hr,9)}<path class="vmo" style="transform-origin:0 30px" d="M-32 24Q0 70 32 24Z" fill="#5a1a14"/><path d="M-26 27H26L22 37H-22Z" fill="#fff"/>`);
  const head=`<g class="gyh" transform="translate(0 -660)"><path d="M-80 -10Q-90 -94 0 -96Q90 -94 80 -10L88 60Q60 30 60 -20H-60Q-60 30 -88 60Z" fill="${hr}"/>
   <ellipse cx="0" cy="8" rx="68" ry="78" fill="${sk}"/><circle cx="-70" cy="16" r="13" fill="${sd}"/><circle cx="70" cy="16" r="13" fill="${sd}"/><circle cx="-72" cy="44" r="13" fill="none" stroke="#ffc53a" stroke-width="5"/><circle cx="72" cy="44" r="13" fill="none" stroke="#ffc53a" stroke-width="5"/>
   <path d="M-70 -10Q-56 -80 6 -82Q60 -78 70 -14Q30 -60 -20 -46Q-46 -36 -70 -10Z" fill="${hr}"/>${face}<path d="M-6 8Q0 22 8 12" stroke="${sd}" stroke-width="6" fill="none" stroke-linecap="round"/>
   <g>${[0,1,2,3,4,5].map(i=>`<ellipse cx="${74+Math.sin(i*.8)*6}" cy="${70+i*44}" rx="26" ry="28" fill="${hr}"/>`).join('')}<circle cx="78" cy="336" r="12" fill="#e8243c"/>${ln('M78 346Q70 380 86 400M78 346Q92 380 74 402',hr,7)}</g></g>`;
  const legs=`<path d="M-74 -270H-6V-30H-74ZM6 -270H74V-30H6Z" fill="#221c2e"/><path d="M-94 -36H-4V0H-100Q-106 -24 -94 -36ZM4 -36H94Q106 -24 100 0H4Z" fill="#c9a5ff"/><circle cx="-60" cy="-28" r="16" fill="#fff"/><circle cx="60" cy="-28" r="16" fill="#fff"/>`;
  const body=`<path d="M-104 -560Q-118 -400 -96 -260H96Q118 -400 104 -560Q58 -598 0 -598Q-58 -598 -104 -560Z" fill="${jm}"/>${[...Array(14)].map((_,i)=>`<circle cx="${-70+(i%5)*35+((i/5|0)%2)*17}" cy="${-520+(i/5|0)*80}" r="7" fill="${dot}" opacity=".85"/>`).join('')}
   <path d="M-100 -284H100V-258H-100Z" fill="#17533a"/><path d="M-32 -616H32V-580Q0 -560 -32 -580Z" fill="${sk}"/><path d="M-50 -588Q0 -556 50 -588L42 -604Q0 -578 -42 -604Z" fill="#17533a"/>`;
  const arms=g('shock',`<path d="M-100 -540Q-150 -560 -110 -660" stroke="${jm}" stroke-width="46" fill="none" stroke-linecap="round"/><circle cx="-80" cy="-650" r="24" fill="${sk}"/><path d="M100 -540Q150 -560 110 -660" stroke="${jm}" stroke-width="46" fill="none" stroke-linecap="round"/><circle cx="80" cy="-650" r="24" fill="${sk}"/>`)
   +g('glad',`<path d="M-100 -540Q-140 -420 -116 -320" stroke="${jm}" stroke-width="46" fill="none" stroke-linecap="round"/><circle cx="-114" cy="-310" r="24" fill="${sk}"/><g class="gyw"><path d="M100 -540Q170 -600 160 -700" stroke="${jm}" stroke-width="46" fill="none" stroke-linecap="round"/><circle cx="158" cy="-712" r="24" fill="${sk}"/></g>`);
  return `<ellipse cx="0" cy="4" rx="130" ry="18" fill="#000" opacity=".25"/>${legs}${body}${head}${arms}`};
 // ---------- the glasshouse ----------
 window.GLROOM=(u,o={})=>{const fl=1420,kw=1240;
  const stars=[...Array(40)].map((_,i)=>`<circle cx="${(-200+i*173)%1480-200}" cy="${-200+(i*97)%900}" r="${1.5+(i%3)}" fill="#fff" opacity="${.4+(i%4)*.15}"/>`).join('');
  const firs=[[-60,1240,1.1],[120,1250,.8],[300,1240,1.3],[760,1245,1.0],[930,1250,1.4],[1160,1240,.9]].map(([x,y,s])=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M0 -360L-120 0H120Z" fill="#14123a"/><path d="M0 -360L-60 -180H60Z" fill="#fff" opacity=".9"/><path d="M-100 -40Q0 -70 100 -40L110 0H-110Z" fill="#fff" opacity=".75"/></g>`).join('');
  const bars=[...Array(9)].map((_,i)=>`<rect x="${-260+i*200}" y="-300" width="16" height="${kw+300}" fill="#efe4cf"/>`).join('')+`<rect x="-300" y="640" width="1680" height="14" fill="#efe4cf"/><path d="M-300 640H1380" stroke="#fff" stroke-width="10" stroke-dasharray="60 30" opacity=".9" transform="translate(0 -8)"/>`
   +`<path d="M-300 120L540 -260L1380 120" stroke="#efe4cf" stroke-width="22" fill="none"/>${[...Array(7)].map((_,i)=>`<path d="M${-300+i*280} 120L540 -260" stroke="#efe4cf" stroke-width="10" opacity=".8"/>`).join('')}`;
  const flights=[...Array(22)].map((_,i)=>{const x=-260+i*80,y=130+Math.abs(Math.sin(i*.55))*40;return `<circle class="gfl" cx="${x}" cy="${y}" r="9" fill="${['#ffe680','#ffb0d0','#a8f0ff'][i%3]}"/>`}).join('');
  const bricks=[...Array(30)].map((_,i)=>`<rect x="${-300+(i%15)*120+((i/15|0)%2)*60}" y="${kw+((i/15|0))*84}" width="114" height="78" rx="4" fill="#a9452e"/>`).join('');
  const tiles=[...Array(48)].map((_,i)=>{const c=i%8,r=i/8|0;return `<rect x="${-300+c*210}" y="${fl+r*120}" width="210" height="120" fill="${(c+r)%2?'#c4643e':'#efd9b8'}"/>`}).join('');
  const fern=`<g class="gfn" style="transform-origin:200px 180px"><path d="M200 180V420" stroke="#4a3a2a" stroke-width="4"/><path d="M150 420H250L236 470H164Z" fill="#c4643e"/>${[...Array(9)].map((_,i)=>`<path d="M200 430Q${120+i*20} ${470+(i%3)*30} ${110+i*24} ${560+Math.abs(i-4)*-12}" stroke="#3fa860" stroke-width="12" fill="none" stroke-linecap="round"/>`).join('')}</g>`;
  const mon=`<g transform="translate(90 ${fl+40})"><path d="M-70 0H70L56 -130H-56Z" fill="#e3b04a"/><path d="M-62 -130H62V-110H-62Z" fill="#c7922e"/>${[[-90,-330,-40],[30,-380,20],[110,-260,50],[-130,-220,-60],[-20,-260,0]].map(([x,y,r])=>`<g transform="translate(${x} ${y}) rotate(${r})"><path d="M0 0Q-70 -40 -50 -120Q0 -150 50 -120Q70 -40 0 0Z" fill="#2f8f55"/>${ln('M0 0V-130M-30 -60L-48 -80M30 -60L48 -80M-26 -100L-40 -116M26 -100L40 -116','#1d6b3a',6)}</g><path d="M0 -130L${x*.8} ${y+60}" stroke="#2a7a48" stroke-width="10"/>`).join('')}</g>`;
  const chair=`<g transform="translate(1010 ${fl+40})"><path d="M-190 -520Q-260 -380 -150 -200H150Q260 -380 190 -520Q0 -620 -190 -520Z" fill="#d9b06a"/>${[...Array(8)].map((_,i)=>`<path d="M0 -210L${-180+i*52} ${-520-Math.sin(i/7*Math.PI)*60}" stroke="#b88a42" stroke-width="8"/>`).join('')}<rect x="-150" y="-220" width="300" height="70" rx="20" fill="#b81d3c"/><path d="M-110 -150L-130 0M110 -150L130 0" stroke="#b88a42" stroke-width="16"/></g>`;
  const lantern=`<g transform="translate(240 ${fl+150})"><rect x="-34" y="-110" width="68" height="110" rx="8" fill="#2a2440"/><rect x="-24" y="-98" width="48" height="86" rx="4" fill="#ffcf6a" class="glt"/><path d="M-20 -110Q0 -150 20 -110" stroke="#2a2440" stroke-width="8" fill="none"/></g>`;
  return `<defs><linearGradient id="gsk${u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c1648"/><stop offset=".6" stop-color="#3b2f7a"/><stop offset="1" stop-color="#6b4fa0"/></linearGradient>
   <radialGradient id="gwm${u}" cx="50%" cy="60%" r="55%"><stop offset="0" stop-color="#ffb84a" stop-opacity=".32"/><stop offset="1" stop-color="#ffb84a" stop-opacity="0"/></radialGradient></defs>
   <rect x="-300" y="-300" width="1680" height="${kw+300}" fill="url(#gsk${u})"/>${stars}<circle cx="860" cy="260" r="64" fill="#fff6d6"/><circle cx="884" cy="246" r="58" fill="url(#gsk${u})" opacity=".0"/><circle cx="860" cy="260" r="110" fill="#fff6d6" opacity=".12"/>
   <path d="M-300 1150Q200 1100 540 1140Q900 1100 1380 1150V${kw}H-300Z" fill="#e9eefa"/>${firs}
   <g class="gsn" fill="#fff">${[...Array(28)].map((_,i)=>`<circle data-i="${i}" cx="${-200+(i*67)%1480}" cy="${(i*131)%1200}" r="${2.5+(i%3)*1.6}" opacity=".85"/>`).join('')}</g>
   ${bars}${flights}<rect x="-300" y="${kw}" width="1680" height="${fl-kw}" fill="#8f3522"/>${bricks}<rect x="-300" y="${kw-16}" width="1680" height="24" fill="#efe4cf"/>
   ${tiles}<rect x="-300" y="${fl}" width="1680" height="10" fill="#6a2416" opacity=".5"/>${fern}${mon}${chair}${lantern}
   <rect x="-300" y="-300" width="1680" height="2400" fill="url(#gwm${u})"/>`};
 // ---------- chat backdrop: violet velvet, tinsel, paw prints, bauble ----------
 const PAW=(x,y,r,c)=>`<g transform="translate(${x} ${y}) rotate(${r})" fill="${c}"><ellipse cx="0" cy="0" rx="26" ry="22"/><circle cx="-24" cy="-30" r="10"/><circle cx="-8" cy="-40" r="10"/><circle cx="10" cy="-40" r="10"/><circle cx="26" cy="-30" r="10"/></g>`;
 window.PAWBOARD=()=>`<svg width="1480" height="2320" style="position:absolute;left:0;top:0"><defs><radialGradient id="pvb" cx="50%" cy="45%" r="70%"><stop offset="0" stop-color="#5a2f8f"/><stop offset="1" stop-color="#22124a"/></radialGradient></defs><rect width="1480" height="2320" fill="url(#pvb)"/>
  ${[...Array(18)].map((_,i)=>PAW(120+(i*331)%1300,200+(i*523)%1950,(i*47)%360-180,'rgba(255,214,90,.22)')).join('')}
  ${[[0,520],[0,1760]].map(([x,y],j)=>`<path d="M${x} ${y}Q740 ${y+(j?-180:200)} 1480 ${y+40}" stroke="#ffc53a" stroke-width="34" fill="none" stroke-dasharray="3 11" stroke-linecap="round" opacity=".9"/>`).join('')}
  <g transform="translate(1200 1250)"><circle r="110" fill="#e8243c"/><circle cx="-36" cy="-36" r="30" fill="#fff" opacity=".5"/><rect x="-24" y="-136" width="48" height="30" fill="#d9c27a"/></g>
  <g transform="translate(250 1420) rotate(-14)">${star5(0,0,120,52,'#ffc53a')}${star5(-6,-6,76,32,'#ffe680')}</g></svg>`;
})();
