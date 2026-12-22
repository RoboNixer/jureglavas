// GOATKIT (2026-12-22 16:00 CHAT STORY 'You forgot to cancel the goat yoga trial. So... the goat lives here now.')
// GTROOM(u,{ok}) YOUR LOUNGE on a snowy morning: dusty-pink scallop wallpaper, arched window onto snowy roofs (`.gtsn` falling snow), sage curtains,
//   open doorway on the left with warm hall light (partner stands there), honey floorboards, teal rug, purple yoga mat, Christmas tree on the right
//   (tiers `.gtti` data-i 0 top..4 bottom can be EATEN: hide the bottom tiers and the chewed stubs + trunk show), star, baubles, tinsel `.gttn`.
// GOAT() side-on goat facing right, origin = between the hooves (jaw `.gtjw`, head `.gthd`, tail `.gttl`, bell + KEVIN tag). ~300 px tall at scale 1.
// GTDOG() YOU in TABLETOP pose on the mat (flat back top y ~1166 from x 380..710, hands 396,1450, knees 730,1440), head `.gtyh` with PJFACE moods, sweat `.gtsw`.
// GTWINGOAT() Kevin's head squashed against the window glass (payoff). GTPIC() = the photo 'goat in the tree' for a thread bubble. GTDECK() = chat backdrop
//   (phone on a purple yoga mat with hay, a goat bell and Kevin's name tag). Reuse for any 'an animal moved in / pet / farm / yoga / home-workout' story.
(function(){const K='#2a1a2e',ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const rnd=i=>{const x=Math.sin(i*91.7+3.1)*43758.5453;return x-Math.floor(x)};
// ---- the goat (origin between the hooves, facing right)
window.GOAT=(o={})=>{const W='#f6f1e7',P='#a8693a',S='#e2d8c6';
 const leg=(x,b)=>`<path d="M${x-13} -95V-8H${x+13}V-95Z" fill="${b?S:W}"/><path d="M${x-14} -10H${x+14}V4Q${x} 10 ${x-14} 4Z" fill="#3a2a22"/>`;
 return `<ellipse cx="10" cy="4" rx="150" ry="16" fill="#000" opacity=".16"/>${leg(-78,1)}${leg(70,1)}
 <g class="gttl" style="transform-origin:-128px -150px"><path d="M-128 -150Q-168 -196 -146 -214Q-120 -200 -116 -160Z" fill="${W}"/></g>
 <path d="M-140 -150Q-150 -214 -60 -222H70Q140 -218 142 -150Q140 -86 70 -84H-70Q-138 -86 -140 -150Z" fill="${W}"/>
 <path d="M-110 -196Q-70 -224 -20 -206Q-40 -170 -96 -164Q-120 -176 -110 -196Z" fill="${P}"/><path d="M40 -110Q80 -100 96 -124Q70 -142 40 -132Z" fill="${P}" opacity=".85"/>
 ${leg(-52,0)}${leg(96,0)}
 <path d="M88 -196Q120 -250 150 -262L186 -222Q150 -200 128 -150Z" fill="${W}"/>
 <g class="gthd" style="transform-origin:160px -240px">
  <path d="M150 -300Q132 -340 112 -344Q136 -314 140 -292Z" fill="#c9b79a"/><path d="M176 -302Q170 -346 150 -356Q168 -320 164 -296Z" fill="#d8c7a8"/>
  <path d="M120 -292Q86 -300 70 -276Q96 -262 128 -270Z" fill="${W}"/><path d="M112 -286Q92 -288 84 -278Q100 -272 116 -276Z" fill="#f2b8c6"/>
  <path d="M136 -300Q190 -320 236 -270Q262 -236 246 -214Q226 -200 196 -212Q150 -228 136 -262Z" fill="${W}"/>
  <path d="M150 -290Q180 -306 206 -280Q186 -270 156 -272Z" fill="${P}"/>
  <g class="vey" style="transform-origin:196px -262px"><ellipse cx="196" cy="-262" rx="15" ry="13" fill="#fff8dc"/><rect x="186" y="-266" width="20" height="8" rx="4" fill="${K}"/></g>
  ${ln('M178 -286Q196 -294 214 -284',K,6)}
  <circle cx="240" cy="-232" r="5" fill="${K}"/>
  <g class="gtjw" style="transform-origin:208px -214px"><path d="M206 -216Q236 -208 244 -214Q240 -196 214 -194Q198 -196 206 -216Z" fill="${S}"/><path d="M210 -198Q206 -162 222 -150Q230 -170 226 -196Z" fill="#e8dcc4"/></g>
  ${ln('M222 -222Q232 -218 240 -222',K,4)}
 </g>
 <path d="M112 -214Q130 -196 160 -198" stroke="#d6283c" stroke-width="14" fill="none" stroke-linecap="round"/><circle cx="136" cy="-188" r="15" fill="#f2c230"/><circle cx="136" cy="-182" r="4" fill="#7a5a10"/>
 <g transform="translate(150 -176) rotate(8)"><rect x="-6" y="0" width="70" height="32" rx="8" fill="#fff" stroke="#d6283c" stroke-width="4"/><text x="29" y="23" text-anchor="middle" style="font:900 19px 'Inter Display';letter-spacing:-.02em" fill="#d6283c">KEVIN</text></g>`};
// ---- the room
window.GTROOM=(u,o={})=>{const ok=o.ok;let s=`<defs><linearGradient id="${u}sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${ok?'#ffd9a8':'#b9d3ee'}"/><stop offset="1" stop-color="${ok?'#fff1d6':'#eaf2fb'}"/></linearGradient>
 <linearGradient id="${u}hl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe0a8"/><stop offset="1" stop-color="#f5b56c"/></linearGradient>
 <pattern id="${u}wp" width="90" height="70" patternUnits="userSpaceOnUse"><rect width="90" height="70" fill="#f3b9ae"/><path d="M0 35Q22 8 45 35Q68 8 90 35" stroke="#e79d93" stroke-width="6" fill="none"/><circle cx="45" cy="58" r="5" fill="#fbd6c9"/></pattern>
 <radialGradient id="${u}bm" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff3c4" stop-opacity=".55"/><stop offset="1" stop-color="#fff3c4" stop-opacity="0"/></radialGradient>
 <clipPath id="${u}wc"><path d="M370 940V500Q370 330 540 330Q710 330 710 500V940Z"/></clipPath></defs>
 <rect x="-300" y="-300" width="1680" height="1570" fill="url(#${u}wp)"/>`;
 // window
 s+=`<path d="M350 958V500Q350 310 540 310Q730 310 730 500V958Z" fill="#fff8ef"/><g clip-path="url(#${u}wc)"><rect x="360" y="320" width="360" height="640" fill="url(#${u}sk)"/>
  ${ok?`<circle cx="640" cy="470" r="54" fill="#fff6c8"/><circle cx="640" cy="470" r="90" fill="#fff6c8" opacity=".35"/>`:''}
  <path d="M360 760L420 700L480 740L540 690L610 730L680 680L720 710V960H360Z" fill="${ok?'#c98b7a':'#8a96b8'}"/>
  ${[[372,790,110,'#c06a52','#7a3a30'],[470,770,120,'#5f7fa8','#33456a'],[580,800,100,'#d0a44a','#7a5a20'],[650,780,80,'#a35c7a','#5a2a45']].map(([x,y,w,c,r],i)=>`<rect x="${x}" y="${y}" width="${w}" height="${960-y}" fill="${c}"/><path d="M${x-8} ${y}L${x+w/2} ${y-50}L${x+w+8} ${y}Z" fill="${r}"/><path d="M${x-10} ${y+2}L${x+w/2} ${y-50}L${x+w+10} ${y+2}L${x+w+4} ${y+12}L${x+w/2} ${y-36}L${x-4} ${y+12}Z" fill="#fff"/><rect x="${x+w*.2}" y="${y+40}" width="${w*.22}" height="32" fill="${ok?'#ffe9a8':'#ffd27a'}"/><rect x="${x+w*.58}" y="${y+40}" width="${w*.22}" height="32" fill="${ok?'#fff2cc':'#6a7aa8'}"/><rect x="${x+w*.62}" y="${y-60}" width="16" height="34" fill="${r}"/>`).join('')}
  <rect x="360" y="900" width="360" height="60" fill="#fff"/>
  <g class="gtwg">${o.win||''}</g>
  <g class="gtsn">${[...Array(26)].map((_,i)=>`<circle data-i="${i}" r="${3+(i%3)*2}" fill="#fff" opacity=".9"/>`).join('')}</g></g>
  <path d="M540 312V958M352 640H728" stroke="#fff8ef" stroke-width="14"/><rect x="330" y="944" width="420" height="30" rx="8" fill="#fff8ef"/>
  <g transform="translate(410 944)"><path d="M-24 0L-18 -40H18L24 0Z" fill="#d9784a"/><path d="M0 -40Q-30 -90 -10 -110M0 -40Q20 -96 36 -100M0 -40Q4 -80 -2 -124" stroke="#3f8a5a" stroke-width="10" fill="none" stroke-linecap="round"/></g>
  <g transform="translate(680 944)"><path d="M-20 0L-16 -34H16L20 0Z" fill="#f2c230"/><circle cy="-50" r="22" fill="#5aa86a"/><circle cx="-14" cy="-64" r="14" fill="#6cbd7a"/></g>`;
 // curtains
 s+=`<g class="gtcu"><path d="M300 280Q336 600 312 1000H370Q352 600 360 280Z" fill="#7aa58c"/><path d="M780 280Q744 600 768 1000H710Q728 600 720 280Z" fill="#7aa58c"/></g><rect x="280" y="268" width="520" height="16" rx="8" fill="#b07a4a"/>`;
 // picture + garland over the window
 s+=`<path d="M300 300Q420 360 540 300Q660 360 780 300" stroke="#2f7a4a" stroke-width="22" fill="none" stroke-linecap="round"/>${[[340,318],[420,340],[500,322],[580,322],[660,340],[740,318]].map(([x,y],i)=>`<circle class="gtgb" data-i="${i}" cx="${x}" cy="${y+12}" r="10" fill="${['#ffd23f','#ff5a5a','#5ad0ff'][i%3]}"/>`).join('')}`;
 // doorway left with warm hall
 s+=`<rect x="40" y="520" width="270" height="760" fill="#fff8ef"/><rect x="62" y="540" width="226" height="740" fill="url(#${u}hl)"/><path d="M62 1280L120 1180H288V1280Z" fill="#d79a5a" opacity=".5"/>
  <path d="M110 640V700" stroke="#8a5a3a" stroke-width="8"/><path d="M90 700Q110 690 130 700L140 900H80Z" fill="#3a5a8a"/><rect x="200" y="600" width="70" height="90" rx="6" fill="#fff" opacity=".8"/><circle cx="235" cy="645" r="22" fill="#e9a198"/>`;
 // skirting + floor
 s+=`<rect x="-300" y="1250" width="1680" height="24" fill="#fff8ef"/><rect x="-300" y="1274" width="1680" height="900" fill="#d9a066"/>
  ${[...Array(9)].map((_,i)=>`<path d="M-300 ${1330+i*90+i*i*4}H1380" stroke="#c48a52" stroke-width="4"/>`).join('')}${[...Array(14)].map((_,i)=>`<path d="M${-200+i*120+(i%2)*60} ${1274+((i*3)%5)*90}v90" stroke="#c48a52" stroke-width="4"/>`).join('')}
  <ellipse cx="590" cy="1440" rx="470" ry="120" fill="#2f6f6a"/><ellipse cx="590" cy="1440" rx="430" ry="96" fill="none" stroke="#f3e2c6" stroke-width="8" stroke-dasharray="20 14"/>
  <path d="M300 1398L880 1384L912 1474L268 1492Z" fill="#7a3fd0"/><path d="M300 1398L880 1384L884 1396L298 1410Z" fill="#9b66ec"/>`;
 // tree (right)
 const tiers=[[520,70,640],[600,110,720],[690,150,810],[790,190,910],[895,230,1020]];
 s+=`<g transform="translate(860 0)"><rect x="-22" y="520" width="44" height="790" fill="#7a4a2a"/>
  ${[[880,-1],[930,1],[990,-1],[1050,1],[1110,-1],[1170,1],[1230,-1]].map(([y,d])=>ln(`M0 ${y}L${d*70} ${y-30}M${d*44} ${y-18}l${d*18} 10`,'#6a3e22',10)).join('')}
  <path d="M-110 1250H110L90 1318H-90Z" fill="#c8102e"/><rect x="-120" y="1238" width="240" height="20" rx="8" fill="#a00c24"/>
  ${tiers.map(([y0,w0,y1],i)=>`<g class="gtti" data-i="${i}"><path d="M0 ${y0-30}L${w0+60} ${y1}Q0 ${y1+40} ${-w0-60} ${y1}Z" fill="${i%2?'#1f6a45':'#257a50'}"/>${ln(`M${-w0-40} ${y1-10}Q0 ${y1+26} ${w0+40} ${y1-10}`,'#ffd23f',7,`class="gttn" opacity=".9"`)}${[...Array(3)].map((_,j)=>`<circle class="gtbb" data-i="${i*3+j}" cx="${(j-1)*(w0+10)}" cy="${y1-4+(j%2)*-30}" r="${14+i*2}" fill="${['#ff5a5a','#ffd23f','#5ad0ff','#ff8ad0'][(i+j)%4]}"/>`).join('')}</g>`).join('')}
  <path class="gtst" d="M0 440L16 476L56 478L24 500L36 540L0 516L-36 540L-24 500L-56 478L-16 476Z" fill="#ffd23f"/>
  <g transform="translate(-170 1250)"><rect x="-60" y="-80" width="120" height="80" fill="#5ad0ff"/><rect x="-8" y="-80" width="16" height="80" fill="#ffd23f"/></g><g transform="translate(150 1262)"><rect x="-50" y="-60" width="100" height="60" fill="#ff8ad0"/><rect x="-50" y="-36" width="100" height="12" fill="#fff"/></g></g>`;
 // morning light beam (ok)
 if(ok)s+=`<path d="M380 360L720 360L1000 1600L120 1600Z" fill="url(#${u}bm)" opacity=".8"/>`;
 return s};
// ---- YOU in downward dog
window.GTDOG=()=>{const SK='#c98a5e',T='#ff6b5a',L='#2a2f6b';
 return `${ln('M720 1250L730 1440',L,84)}${ln('M720 1440L900 1452',L,70)}<path d="M890 1430Q940 1432 952 1456Q920 1470 890 1466Z" fill="${SK}"/>
 <g class="gtar2">${ln('M690 1250L700 1440',L,40)}</g>
 <path d="M372 1166Q540 1146 712 1166Q752 1200 740 1262Q700 1300 640 1296H420Q372 1296 360 1240Q356 1186 372 1166Z" fill="${T}"/><path d="M400 1176Q540 1160 690 1176" stroke="#fff" stroke-width="10" opacity=".35" fill="none"/>
 <path d="M700 1180Q760 1190 744 1260L716 1262Z" fill="${L}"/>
 <g class="gtar">${ln('M412 1250L404 1440',SK,46)}<ellipse cx="396" cy="1450" rx="40" ry="14" fill="${SK}"/>${ln('M412 1240L410 1300',T,58)}</g>
 <g class="gtyh" transform="translate(318 1214)"><circle cx="34" cy="-62" r="40" fill="#2a1a14"/><circle cx="46" cy="-98" r="20" fill="#ffd23f"/><circle r="70" fill="#2a1a14"/><g transform="scale(.74)"><circle r="86" fill="${SK}"/>${PJFACE('#2a1a14',SK,'#7a2a22')}<path d="M-88 -10Q-90 -96 0 -98Q88 -96 88 -10Q60 -60 0 -64Q-60 -60 -88 -10Z" fill="#2a1a14"/></g>
  <g class="gtsw"><path d="M64 -40Q78 -16 64 -8Q50 -16 64 -40Z" fill="#8fe0ff"/><path d="M-70 10Q-58 30 -70 38Q-82 30 -70 10Z" fill="#8fe0ff"/></g></g>`};
// Kevin's head squashed against the window glass (draw inside the window: `win` option)
window.GTWINGOAT=()=>`<g class="gtwk" transform="translate(580 860) scale(1)"><g transform="translate(-200 236)">${GOAT()}</g><ellipse cx="30" cy="20" rx="40" ry="26" fill="#f2b8c6" opacity=".5"/></g><path d="M370 860H710" stroke="#fff" stroke-width="3" opacity=".5"/>`;
// photo bubble: goat in the Christmas tree (530x390)
window.GTPIC=()=>`<svg viewBox="0 0 530 390" width="530" height="390" style="position:absolute;left:0;top:0"><rect width="530" height="390" fill="#f3b9ae"/><path d="M0 0H530V390H0Z" fill="#f3b9ae"/>
 ${[...Array(8)].map((_,i)=>`<path d="M${i*70} 60Q${i*70+35} 30 ${i*70+70} 60" stroke="#e79d93" stroke-width="6" fill="none"/>`).join('')}<rect y="320" width="530" height="70" fill="#d9a066"/>
 <g transform="translate(300 0)"><rect x="-12" y="60" width="24" height="270" fill="#7a4a2a"/>${[[80,50,150],[120,80,200],[170,110,250]].map(([y0,w,y1],i)=>`<path d="M0 ${y0}L${w+30} ${y1}Q0 ${y1+20} ${-w-30} ${y1}Z" fill="${i%2?'#1f6a45':'#257a50'}"/><circle cx="${w*.6}" cy="${y1-10}" r="10" fill="#ff5a5a"/><circle cx="${-w*.6}" cy="${y1-14}" r="10" fill="#ffd23f"/>`).join('')}${ln('M-40 290L40 270M-46 300l20 -30M30 300l-10 -30','#6a3e22',7)}<path d="M0 40L8 58L28 60L12 72L18 92L0 80L-18 92L-12 72L-28 60L-8 58Z" fill="#ffd23f"/></g>
 <g transform="translate(150 352) scale(.62)">${GOAT()}</g>${ln('M296 252Q262 230 252 260','#ffd23f',6)}<text x="22" y="378" style="font:700 22px Inter" fill="#fff" opacity=".9">📷 8:02</text></svg>`;
// chat backdrop: phone on a purple yoga mat with hay
window.GTDECK=()=>{let s=`<svg viewBox="0 0 1480 2320" width="1480" height="2320"><defs><pattern id="gtdm" width="40" height="40" patternUnits="userSpaceOnUse"><rect width="40" height="40" fill="#6a34b8"/><circle cx="20" cy="20" r="4" fill="#7c46cc"/></pattern></defs><rect width="1480" height="2320" fill="#d9a066"/>${[...Array(12)].map((_,i)=>`<path d="M0 ${i*200+40}H1480" stroke="#c48a52" stroke-width="6"/>`).join('')}
 <rect x="180" y="-40" width="1120" height="2400" rx="40" fill="url(#gtdm)"/><rect x="180" y="-40" width="40" height="2400" fill="#8a56dc" opacity=".6"/>`;
 for(let i=0;i<90;i++){const x=rnd(i)*1480,y=rnd(i+300)*2320,a=rnd(i+600)*180,l=40+rnd(i+900)*60;s+=`<path d="M${x.toFixed(0)} ${y.toFixed(0)}l${(Math.cos(a)*l).toFixed(0)} ${(Math.sin(a)*l).toFixed(0)}" stroke="${['#e8c45a','#d6a93a','#f2d77a'][i%3]}" stroke-width="5" stroke-linecap="round"/>`}
 s+=`<g transform="translate(1180 2000) rotate(-14)"><path d="M-70 0Q-70 -110 0 -116Q70 -110 70 0Z" fill="#f2c230"/><rect x="-80" y="-10" width="160" height="24" rx="12" fill="#d6a51a"/><circle cy="30" r="18" fill="#7a5a10"/><path d="M0 -116V-160" stroke="#d6283c" stroke-width="16" stroke-linecap="round"/></g>
 <g transform="translate(300 2050) rotate(10)"><rect x="-90" y="-40" width="180" height="80" rx="16" fill="#fff" stroke="#d6283c" stroke-width="8"/><text y="18" text-anchor="middle" style="font:900 50px 'Inter Display'" fill="#d6283c">KEVIN</text></g>
 <g transform="translate(1250 560) rotate(20)"><ellipse rx="70" ry="40" fill="#5aa86a"/><path d="M-60 0H60" stroke="#3f8a5a" stroke-width="6"/></g></svg>`;return s};
})();
