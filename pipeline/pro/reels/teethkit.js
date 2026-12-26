// TEETHKIT (2026-12-26 08:00 REMINDER OF THE DAY 'Boxing Day. Gran goes home today... and her teeth stay for New Year.'):
// drawings for reel.html kind `teeth` (guest-leaves-something-behind stories).
// TTBATH(u,{packed}) = YOUR BATHROOM ON A SUNNY WINTER MORNING seen straight on (world 1080x1920): powder-blue wallpaper with lemon dots, white bead-board
//   below y 1120, a big sash window (x 220..860, y 330..860) onto a snowy terraced street (falling snow .ttsn, smoking chimneys .ttsk, a robin hopping on
//   the outside sill .ttrb) with GRAN'S RED CAR at the kerb (.ttcar, Gran at the wheel with a waving arm .ttarm; `packed` = she grins with her teeth in),
//   a glass shelf (y 930) and a white basin with a brass tap (y 1000..1180), a swinging hand towel (.tttw) on a ring at x 930.
// TTSHELF({packed}) = the shelf props (front layer): toothbrush mug, and in 'left' mode GRAN'S TEETH in a glass of water (.ttjaw chattering upper set,
//   rising bubbles .ttbb), her reading glasses and a blue weekly pill box 'GRAN'; 'packed' = only the mug + a wet ring where the glass stood + a sticky note 'packed ✓'.
// TTGRAN(packed) = Gran's head + shoulders for the car window (silver curls, red glasses, lilac coat, teal scarf), reusable for any car-window wave.
(function(){
 const ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
 window.TTGRAN=(packed)=>`<g>
  <path d="M-62 120Q-60 50 0 44Q60 50 62 120Z" fill="#a37ad0"/><path d="M-34 52Q0 74 34 52L30 72Q0 90 -30 72Z" fill="#1fa39a"/>
  <circle cx="0" cy="0" r="46" fill="#f4c9ad"/>
  ${[[-40,-18],[-30,-40],[-8,-50],[16,-48],[36,-34],[44,-12]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="17" fill="#e9e9f2"/>`).join('')}
  <g fill="none" stroke="#d8263a" stroke-width="4"><circle cx="-17" cy="-2" r="12"/><circle cx="17" cy="-2" r="12"/><path d="M-5 -2H5"/></g>
  <g class="vey" style="transform-box:fill-box;transform-origin:center"><circle cx="-17" cy="-1" r="4" fill="#222"/><circle cx="17" cy="-1" r="4" fill="#222"/></g>
  <ellipse cx="-30" cy="16" rx="8" ry="5" fill="#ff8a9a" opacity=".6"/><ellipse cx="30" cy="16" rx="8" ry="5" fill="#ff8a9a" opacity=".6"/>
  ${packed?`<path d="M-22 18Q0 44 22 18Z" fill="#7a2030"/><path d="M-19 19H19L16 26H-16Z" fill="#fff"/>`:ln('M-12 24Q0 20 12 24','#8a4a3a',4)}
 </g>`;
 const car=(packed)=>`<g class="ttcar"><g transform="translate(560 790)">
  <ellipse cx="0" cy="40" rx="190" ry="14" fill="#000" opacity=".22"/>
  <path d="M-180 20Q-184 -30 -150 -40L-100 -46Q-70 -110 -10 -112Q70 -112 110 -46L160 -38Q186 -30 184 16Q184 30 170 30H-168Q-180 30 -180 20Z" fill="#d8263a"/>
  <path d="M-86 -48Q-60 -98 -14 -100L-14 -48Z" fill="#bfe4ff"/><path d="M0 -100Q60 -100 92 -48H0Z" fill="#bfe4ff"/>
  <g transform="translate(-50 -40) scale(.62)">${TTGRAN(packed)}</g>
  <path d="M-86 -48Q-60 -98 -14 -100L-14 -48Z" fill="#fff" opacity=".12"/>
  <g class="ttarm" style="transform-box:view-box;transform-origin:-92px -60px"><path d="M-92 -60L-130 -118" stroke="#a37ad0" stroke-width="16" stroke-linecap="round"/><circle cx="-132" cy="-122" r="12" fill="#f4c9ad"/></g>
  <path d="M-180 -6H184" stroke="#a81a2c" stroke-width="5"/><rect x="164" y="-24" width="20" height="14" rx="4" fill="#ffe9a0"/><rect x="-182" y="-22" width="14" height="12" rx="3" fill="#ff5a5a"/>
  ${[-110,110].map(x=>`<g transform="translate(${x} 30)"><circle r="34" fill="#222"/><circle r="15" fill="#c8ccd6"/></g>`).join('')}
  <path d="M-30 -112Q-10 -128 30 -114" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".95"/>
  <g class="ttex">${[0,1,2].map(i=>`<circle data-i="${i}" cx="-200" cy="18" r="16" fill="#eef2f8"/>`).join('')}</g>
 </g></g>`;
 window.TTBATH=(u,o={})=>{const pk=o.packed;
  const dots=[...Array(13)].map((_,r)=>[...Array(10)].map((_,c)=>`<circle cx="${30+c*110+(r%2)*55}" cy="${30+r*92}" r="7" fill="#ffe46a" opacity=".8"/>`).join('')).join('');
  const houses=[[220,'#c96a4a'],[400,'#e8d9b8'],[570,'#9ab8d8'],[740,'#d88a9a']].map(([x,c],i)=>`<g transform="translate(${x} 0)"><rect y="520" width="170" height="250" fill="${c}"/><path d="M-6 524L85 450L176 524Z" fill="#fff"/><rect x="${i%2?110:20}" y="430" width="22" height="50" fill="#7a4a3a"/>
   ${[[24,560],[104,560],[24,650]].map(([a,b])=>`<rect x="${a}" y="${b}" width="42" height="52" fill="#fff7d8" stroke="#fff" stroke-width="5"/>`).join('')}<rect x="104" y="660" width="40" height="110" fill="${['#2b5aa8','#1f8a5a','#d8263a','#3a3a6a'][i]}"/><circle cx="124" cy="${676}" r="10" fill="#3a8a3a"/></g>`).join('');
  const smoke=`<g class="ttsk">${[0,1,2,3,4,5].map(i=>`<circle data-i="${i}" r="14" fill="#fff" opacity=".7"/>`).join('')}</g>`;
  const win=`<clipPath id="${u}w"><rect x="220" y="330" width="640" height="530"/></clipPath>
   <g clip-path="url(#${u}w)"><rect x="220" y="330" width="640" height="530" fill="#9fd4ff"/><circle cx="760" cy="410" r="44" fill="#fff6c0"/><circle cx="760" cy="410" r="80" fill="#fff6c0" opacity=".3"/>
    <ellipse cx="380" cy="400" rx="80" ry="22" fill="#fff" opacity=".9"/>${houses}${smoke}
    <rect x="220" y="770" width="640" height="40" fill="#e6edf5"/><rect x="220" y="806" width="640" height="60" fill="#8a94a8"/><path d="M220 836H860" stroke="#fff" stroke-width="5" stroke-dasharray="40 30"/>
    ${car(pk)}
    <g class="ttsn">${[...Array(26)].map((_,i)=>`<circle data-i="${i}" r="${3+(i%3)*1.6}" fill="#fff"/>`).join('')}</g></g>
   <rect x="212" y="322" width="656" height="546" fill="none" stroke="#fff" stroke-width="22" rx="8"/>${ln('M540 330V860','#fff',14)}${ln('M220 596H860','#fff',14)}
   <rect x="190" y="858" width="700" height="28" rx="8" fill="#fff"/>
   <g class="ttrb"><g transform="translate(700 846)"><ellipse cx="0" cy="0" rx="26" ry="20" fill="#7a5030"/><ellipse cx="8" cy="4" rx="14" ry="13" fill="#e8502a"/><circle cx="18" cy="-14" r="13" fill="#7a5030"/><circle cx="22" cy="-16" r="3" fill="#111"/><path d="M30 -14L40 -11L30 -9Z" fill="#e8a020"/><path d="M-24 -4L-44 -14L-40 2Z" fill="#5a3820"/></g></g>`;
  const cur=`<path d="M170 300Q200 600 160 900L236 900Q214 600 228 300Z" fill="#ffd23f"/><path d="M910 300Q880 600 920 900L844 900Q866 600 852 300Z" fill="#ffd23f"/><path d="M150 298H930" stroke="#2b4a8a" stroke-width="14" stroke-linecap="round"/>`;
  const bead=`<rect x="-200" y="1120" width="1480" height="900" fill="#fbfbf6"/>${[...Array(30)].map((_,i)=>`<path d="M${-180+i*52} 1140V1920" stroke="#e4e6de" stroke-width="6"/>`).join('')}<rect x="-200" y="1108" width="1480" height="22" fill="#fff" stroke="#e0e2da" stroke-width="3"/>`;
  const basin=`<rect x="300" y="1000" width="480" height="70" rx="30" fill="#fff" stroke="#e2e6ee" stroke-width="6"/><path d="M330 1066Q540 1240 750 1066Z" fill="#fff"/><path d="M380 1070Q540 1180 700 1070" stroke="#e8ecf2" stroke-width="10" fill="none"/>
   <rect x="510" y="1180" width="60" height="260" fill="#f2f4f8"/><g transform="translate(540 990)"><rect x="-16" y="-60" width="32" height="64" rx="10" fill="#d8a640"/><path d="M0 -56Q0 -96 50 -96V-80" stroke="#d8a640" stroke-width="20" fill="none" stroke-linecap="round"/><circle cx="-60" cy="-14" r="16" fill="#d8a640"/><circle cx="60" cy="-14" r="16" fill="#d8a640"/></g>`;
  const towel=`<g transform="translate(960 900)"><circle r="40" fill="none" stroke="#d8a640" stroke-width="10"/><g class="tttw" style="transform-box:view-box;transform-origin:960px 940px"><path d="M-50 36H50L46 300H-46Z" fill="#ff7a8a"/><path d="M-48 250H48M-48 268H48" stroke="#fff" stroke-width="8"/></g></g>`;
  const mirror=`<g transform="translate(100 1010)"><rect x="-60" y="-150" width="120" height="200" rx="60" fill="#d8e8f4" stroke="#d8a640" stroke-width="8"/><path d="M-30 -110L10 -60" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".7"/></g>`;
  return `<rect x="-300" y="-200" width="1680" height="2400" fill="#a9d2ee"/>${dots}${cur}${win}${bead}${mirror}${towel}${basin}
   <rect x="180" y="922" width="720" height="16" rx="6" fill="#dff4ff" opacity=".9"/><rect x="180" y="936" width="720" height="6" fill="#9ac4dc"/>
   ${[230,850].map(x=>`<path d="M${x} 942V972" stroke="#d8a640" stroke-width="10"/>`).join('')}`};
 window.TTSHELF=(o={})=>{const pk=o.packed;
  const mug=`<g transform="translate(250 922)"><path d="M-34 -84H34L28 0H-28Z" fill="#ffd23f"/><path d="M-12 -84L-22 -170M8 -84L20 -160" stroke="#2bb5a8" stroke-width="9" stroke-linecap="round"/><rect x="-30" y="-182" width="18" height="26" rx="5" fill="#fff" transform="rotate(-8 -22 -170)"/><rect x="14" y="-172" width="18" height="26" rx="5" fill="#ff7a8a" transform="rotate(10 20 -160)"/></g>`;
  if(pk)return `${mug}<ellipse cx="540" cy="922" rx="62" ry="10" fill="none" stroke="#8ac0dc" stroke-width="5" opacity=".8"/>
   <g transform="translate(640 870) rotate(4) scale(.9)"><rect x="-80" y="-60" width="160" height="120" fill="#ffe46a"/><text x="0" y="-4" text-anchor="middle" font-family="Caveat" font-size="44" fill="#2b2b6a">Gran's bag:</text><text x="0" y="40" text-anchor="middle" font-family="Caveat" font-size="48" fill="#12894a">packed ✓</text></g>`;
  const teeth=`<g transform="translate(540 922) scale(1.4)">
   <path d="M-74 -230H74L64 0H-64Z" fill="#dff3ff" opacity=".55" stroke="#fff" stroke-width="6"/><path d="M-70 -170H70L64 0H-64Z" fill="#8fd0f4" opacity=".55"/>
   <g class="ttbb">${[0,1,2,3,4].map(i=>`<circle data-i="${i}" r="6" fill="#fff" opacity=".8"/>`).join('')}</g>
   <g transform="translate(0 -60)">
    <g><path d="M-52 10Q0 60 52 10L46 -4Q0 34 -46 -4Z" fill="#ff7aa0"/>${[-36,-20,-6,8,22,36].map(x=>`<rect x="${x-7}" y="${4-(Math.abs(x)<10?0:4)}" width="14" height="${18}" rx="5" fill="#fff" stroke="#e8e8e0" stroke-width="2"/>`).join('')}</g>
    <g class="ttjaw" style="transform-box:fill-box;transform-origin:50% 100%"><path d="M-52 -16Q0 -66 52 -16L46 -2Q0 -40 -46 -2Z" fill="#ff7aa0"/>${[-36,-20,-6,8,22,36].map(x=>`<rect x="${x-7}" y="${-20+(Math.abs(x)<10?0:4)}" width="14" height="20" rx="5" fill="#fff" stroke="#e8e8e0" stroke-width="2"/>`).join('')}</g>
   </g>
   <path d="M-56 -220L-48 -20" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".6"/></g>`;
  const specs=`<g transform="translate(760 900)"><g fill="none" stroke="#d8263a" stroke-width="8"><circle cx="-34" cy="0" r="26"/><circle cx="34" cy="0" r="26"/><path d="M-8 -4Q0 -12 8 -4M-60 -6L-86 12M60 -6L86 12"/></g><circle cx="-34" cy="0" r="22" fill="#e6f6ff" opacity=".5"/><circle cx="34" cy="0" r="22" fill="#e6f6ff" opacity=".5"/></g>`;
  const pills=`<g transform="translate(385 900)"><rect x="-70" y="-34" width="140" height="56" rx="10" fill="#3b6fd8"/>${[...Array(7)].map((_,i)=>`<rect x="${-64+i*19}" y="-28" width="15" height="22" rx="3" fill="#8fb4ff"/>`).join('')}<text x="0" y="16" text-anchor="middle" font-family="Inter" font-weight="800" font-size="18" fill="#fff">GRAN · MON-SUN</text></g>`;
  return `${mug}${pills}${teeth}${specs}`};
})();
