// BOOTKIT (2026-12-23 14:00 HALF-HALF 'You drove three hours to Gran's. The presents are at home. So Gran's getting... the spare tyre.'):
// GRPORCH(u,o) = GRAN'S FRONT PORCH ON CHRISTMAS EVE AT DUSK, one SVG string in 1080x1920 world coords, for the `split` kind's `art` (or any posts.html art):
//   plum dusk sky + stars, snowy terraced roofs, red-brick house front with a holly-green door (wreath, brass knocker, no. 7), lit sash window with a tiny tree,
//   brass porch lamp with a glow, icicle gutter lights, snowy step, a red family hatchback parked at the kerb with its BOOT OPEN (empty except a jack, or heaped presents).
//   o.x = group centre (door + Gran; default 760), o.gift 'tyre' (YOU hand Gran the spare tyre wearing a huge red bow) | 'presents' (a stack of 3 wrapped boxes),
//   o.full (boot heaped with presents), o.my / o.gm / o.km = PJFACE moods for YOU / Gran / the kid (cheese|nerv|wow|dead|sideL|sideR), o.car 'l'|'r' side of the car.
//   Cast: YOU (curly auburn hair, mustard coat, PJPER 'you'), Gran (lilac cardigan, GRANH curls), kid (PJPER 'kid', green bobble coat). Moods via a scoped <style>.
(function(){
const ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const rn=i=>{const x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const COAT=(id,a,b)=>`<pattern id="${id}" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="60" height="60" fill="${a}"/><path d="M0 30H60M30 0V60" stroke="${b}" stroke-width="5" opacity=".35"/></pattern>`;
window.BKTYRE=(s=1)=>`<g transform="scale(${s})"><circle r="128" fill="#1d1d24"/><circle r="128" fill="none" stroke="#33333d" stroke-width="10" stroke-dasharray="14 10"/><circle r="74" fill="#9aa3b2"/><circle r="58" fill="#c9d0db"/>${[0,1,2,3,4].map(i=>`<circle cx="${(Math.cos(i*1.2566)*34).toFixed(1)}" cy="${(Math.sin(i*1.2566)*34).toFixed(1)}" r="8" fill="#6b7383"/>`).join('')}<circle r="14" fill="#6b7383"/>
 <path d="M-130 -10H130V14H-130Z" fill="#e0213a" opacity=".95"/><path d="M-10 -130V130H14V-130Z" fill="#e0213a" opacity=".95"/>
 <g transform="translate(2 -132)"><path d="M0 0Q-120 -110 -110 -10Q-80 30 0 0Z" fill="#e0213a"/><path d="M0 0Q120 -110 110 -10Q80 30 0 0Z" fill="#c8102e"/><path d="M0 0L-60 90L-30 84L-20 110ZM0 0L60 90L30 84L20 110Z" fill="#c8102e"/><circle r="22" fill="#ff4058"/></g>
 <g transform="translate(70 40) rotate(-12)"><rect x="-6" y="0" width="120" height="70" rx="10" fill="#fff6dc"/><text x="54" y="46" text-anchor="middle" style="font:700 38px Caveat" fill="#c8102e">For Gran ♥</text></g></g>`;
const BOX=(x,y,w,h,a,b)=>`<g transform="translate(${x} ${y})"><rect x="${-w/2}" y="${-h}" width="${w}" height="${h}" rx="8" fill="${a}"/><rect x="-9" y="${-h}" width="18" height="${h}" fill="${b}"/><rect x="${-w/2}" y="${-h/2-9}" width="${w}" height="18" fill="${b}"/><path d="M0 ${-h}Q-46 ${-h-50} -40 ${-h-8}ZM0 ${-h}Q46 ${-h-50} 40 ${-h-8}Z" fill="${b}"/></g>`;
window.BKSTACK=(s=1)=>`<g transform="scale(${s})">${BOX(0,150,250,120,'#1f9a55','#ffd23f')}${BOX(-10,30,200,110,'#e0213a','#fff')}${BOX(6,-80,150,90,'#3a6fd8','#ffd23f')}</g>`;
const PILE=()=>[[-150,0,150,110,'#e0213a','#fff'],[10,0,160,120,'#1f9a55','#ffd23f'],[160,0,130,100,'#3a6fd8','#fff'],[-80,-110,140,90,'#ffd23f','#e0213a'],[80,-120,150,96,'#b05cd8','#fff'],[0,-210,120,80,'#ff8a1f','#1f9a55']].map(q=>BOX(...q)).join('');
// red hatchback seen from behind with the boot lid up; local origin = ground centre, ~620 wide
const CAR=(u,full)=>`<g><ellipse cx="0" cy="8" rx="330" ry="26" fill="#000" opacity=".28"/>
 <path d="M-300 0V-200Q-300 -250 -250 -262L-210 -420Q-200 -450 -160 -452H160Q200 -450 210 -420L250 -262Q300 -250 300 -200V0Z" fill="#c8243a"/>
 <path d="M-250 -262H250V-40H-250Z" fill="#2a1420"/><path d="M-240 -250H240V-60H-240Z" fill="#3b2230"/>
 ${full?`<g transform="translate(0 -70) scale(.92)">${PILE()}</g>`:`<rect x="-150" y="-104" width="120" height="40" rx="8" fill="#575f6e"/><rect x="-60" y="-98" width="14" height="30" fill="#8a93a3"/><text x="120" y="-76" text-anchor="middle" style="font:700 40px Caveat" fill="#a08a9a" opacity=".9">empty</text>`}
 <path d="M-210 -452L-240 -640Q-242 -660 -220 -662H220Q242 -660 240 -640L210 -452Z" fill="#b01e33"/><path d="M-196 -472L-218 -628H218L196 -472Z" fill="#9fc3e8" opacity=".55"/><path d="M-150 -600L-60 -480" stroke="#fff" stroke-width="14" opacity=".35"/>
 <rect x="-300" y="-200" width="70" height="44" rx="10" fill="#ff3b30"/><rect x="230" y="-200" width="70" height="44" rx="10" fill="#ff3b30"/>
 <rect x="-90" y="-26" width="180" height="40" rx="6" fill="#fff"/><text y="4" text-anchor="middle" style="font:800 28px 'JetBrains Mono',monospace" fill="#13222b">MP 24 XMS</text>
 <rect x="-320" y="-10" width="640" height="34" rx="14" fill="#2b2b33"/><path d="M-300 -10V40H-210V-10ZM210 -10V40H300V-10Z" fill="#14141a"/></g>`;
window.GRPORCH=(u,o={})=>{const X=o.x==null?760:o.x,full=!!o.full,gift=o.gift||'tyre',cx=o.car=='l'?X-560:X+560;
 const mood=(c,m)=>`.${u}${c} .md{display:none}.${u}${c} .md[data-m="${m}"]{display:inline}`;
 const stars=Array.from({length:40},(_,i)=>`<circle cx="${(rn(i)*1080).toFixed(0)}" cy="${(rn(i+50)*330).toFixed(0)}" r="${(1.5+rn(i+9)*2.5).toFixed(1)}" fill="#fff" opacity="${(.4+rn(i+3)*.6).toFixed(2)}"/>`).join('');
 const bricks=Array.from({length:30},(_,r)=>Array.from({length:13},(_,c)=>`<rect x="${-60+c*96+(r%2)*48}" y="${400+r*42}" width="90" height="36" rx="3" fill="${['#9c3b2e','#a8442f','#8f3428','#b04c36'][(r*7+c*3)%4]}"/>`).join('')).join('');
 const bulbs=Array.from({length:22},(_,i)=>{const x=-40+i*52;return `<path d="M${x} 404V418" stroke="#2b2b2b" stroke-width="3"/><ellipse cx="${x}" cy="428" rx="9" ry="13" fill="${['#ffd23f','#ff4058','#3ad07a','#4aa8ff'][i%4]}"/><circle cx="${x}" cy="428" r="22" fill="${['#ffd23f','#ff4058','#3ad07a','#4aa8ff'][i%4]}" opacity=".25"/>`}).join('');
 const flakes=Array.from({length:60},(_,i)=>`<circle cx="${(rn(i+200)*1080).toFixed(0)}" cy="${(rn(i+300)*1500).toFixed(0)}" r="${(3+rn(i+7)*6).toFixed(1)}" fill="#fff" opacity="${(.5+rn(i)*.5).toFixed(2)}"/>`).join('');
 const j=u+'yc',g=u+'gc',k=u+'kc';
 return `<defs><linearGradient id="${u}sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1d5c"/><stop offset=".6" stop-color="#7a3f86"/><stop offset="1" stop-color="#f08a7a"/></linearGradient>
 <radialGradient id="${u}lg"><stop offset="0" stop-color="#ffd98a" stop-opacity=".9"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>
 <linearGradient id="${u}wn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffcf6a"/><stop offset="1" stop-color="#ff9a3c"/></linearGradient>
 ${COAT(j,'#e0a21f','#fff2c4')}${COAT(g,'#b79ae8','#fff')}${COAT(k,'#1f9a55','#d8ffe8')}
 <style>${mood('Y',o.my||'nerv')}${mood('G',o.gm||'wow')}${mood('K',o.km||'dead')}</style></defs>
 <rect width="1080" height="1920" fill="url(#${u}sk)"/>${stars}
 <path d="M-20 400L120 250H420L560 400ZM520 400L700 230H1000L1120 400Z" fill="#3a2a4a"/><path d="M110 262L120 250H420L432 262Q270 290 110 262ZM690 242L700 230H1000L1012 242Q850 270 690 242Z" fill="#f4f1ff"/>
 <rect x="300" y="170" width="60" height="110" fill="#6e3a2e"/><rect x="292" y="160" width="76" height="22" fill="#f4f1ff"/><rect x="860" y="150" width="60" height="110" fill="#6e3a2e"/><rect x="852" y="140" width="76" height="22" fill="#f4f1ff"/>
 ${bricks}<rect x="-20" y="392" width="1120" height="22" fill="#f4f1ff"/>${bulbs}
 <g transform="translate(${X-480} 0)"><rect x="100" y="640" width="280" height="380" rx="6" fill="#f4efe6"/><rect x="118" y="658" width="244" height="344" fill="url(#${u}wn)"/><path d="M240 658V1002M118 830H362" stroke="#f4efe6" stroke-width="12"/>
  <path d="M240 700L190 820H290Z M240 760L176 900H304Z" fill="#1f7a45"/><rect x="230" y="900" width="20" height="40" fill="#6e3a2e"/><circle cx="240" cy="694" r="12" fill="#ffd23f"/><rect x="90" y="1010" width="300" height="26" rx="6" fill="#f4f1ff"/></g>
 <circle cx="${X+180}" cy="760" r="210" fill="url(#${u}lg)"/><g transform="translate(${X+180} 700)"><path d="M0 -30V10" stroke="#1d1d24" stroke-width="10"/><path d="M-30 10H30L22 90H-22Z" fill="#c99a3a"/><rect x="-18" y="22" width="36" height="56" fill="#ffe7a8"/></g>
 <g transform="translate(${X} 0)"><rect x="-150" y="610" width="300" height="720" rx="10" fill="#f4efe6"/><path d="M-130 630H130V1330H-130Z" fill="#ffd98a"/>
  <g transform="translate(-70 1004) scale(.8)"><g class="${u}G">${PJBODY(g,{sk:'#f4c9ac',nk:'#e0a585'})}<g transform="translate(0 -118)">${GRANH(false)}</g></g></g>
  <path d="M30 640H150V1330H30Z" fill="#1f5a3a"/><path d="M48 660H132V900H48ZM48 940H132V1300H48Z" fill="none" stroke="#174a2f" stroke-width="10"/><circle cx="56" cy="980" r="12" fill="#e0b24a"/>
  <rect x="50" y="700" width="80" height="50" rx="6" fill="#e0b24a"/><text x="90" y="738" text-anchor="middle" style="font:900 36px 'Inter Display'" fill="#174a2f">7</text>
  <circle cx="90" cy="830" r="62" fill="none" stroke="#1f7a45" stroke-width="26"/>${Array.from({length:8},(_,i)=>`<circle cx="${(90+Math.cos(i*.785)*62).toFixed(0)}" cy="${(830+Math.sin(i*.785)*62).toFixed(0)}" r="9" fill="#e0213a"/>`).join('')}<path d="M90 880L70 920H110Z" fill="#e0213a"/>
  <rect x="-200" y="1326" width="400" height="40" rx="8" fill="#d9d4e8"/><rect x="-210" y="1316" width="420" height="20" rx="10" fill="#fff"/></g>
 <rect x="-20" y="1340" width="1120" height="600" fill="#e9ecf8"/><path d="M-20 1340Q300 1310 540 1340T1100 1336V1400H-20Z" fill="#fff"/><rect x="-20" y="1560" width="1120" height="400" fill="#4a4f66"/><rect x="-20" y="1548" width="1120" height="24" fill="#cfd3e6"/>
 <g transform="translate(${cx} 1600) scale(.95)">${CAR(u,full)}</g>
 <g transform="translate(${X-330} 1200) scale(.5)"><g class="${u}K">${PJPER('kid',k,{ra:'M100 44Q160 60 190 10',rh:[192,8,-4]})}<g transform="translate(0 -196)"><path d="M-80 -20Q-80 -110 0 -112Q80 -110 80 -20Z" fill="#1f9a55"/><rect x="-90" y="-34" width="180" height="34" rx="17" fill="#fff"/><circle cx="0" cy="-120" r="26" fill="#fff"/></g></g></g>
 <g transform="translate(${X-230} 1010) scale(.86)"><g class="${u}Y">${PJPER('you',j,{la:'M-100 44Q-40 140 60 150',lh:[64,150,4],ra:'M100 44Q160 140 230 150',rh:[234,150,-4]})}
  <g transform="translate(150 120)">${gift=='tyre'?BKTYRE(.95):BKSTACK(.9)}</g></g></g>
 ${flakes}`};
})();
