// BIKEKIT (2026-12-22 08:00 REMINDER OF THE DAY 'Christmas morning. You built the bike at 3 AM. So the pedals... are on the handlebars.')
// SVG strings for reel.html kinds `bikeroad` + `bikeroom`, chat `bike`, theme `bolt` (README).
// BKSTREET(u,{fair}) = a candy-pink Christmas-morning terrace (4 pastel houses with cobalt doors + wreaths, chimney smoke, a waving neighbour, pavement + road to the camera, frost).
// BKRIDER(o) = a kid on a new bike, FRONT-ON (riding at the lens). o.wrong = the pedals are bolted to the handlebars: he pedals with his HANDS, legs out sideways; else feet on the pedals.
//   Animated parts: .bkcr (crank, rotate it), .bkhl/.bkhr (hand groups), .bklegl/.bklegr. Ground at y 0, head top ~ y -760.
// BKMUM(o) = YOU, a mum in a lilac dressing gown + slippers, messy bun with a pencil; o.sheet = holds a huge instruction sheet, o.mug = holds a mug, o.spanner, o.sit (floor sit pose). Shoulders 0,0.
// BKROOM(u,{night,lamp}) = the living room (window, tree with lights, sofa, rug, wall clock). BKBOX(open) = the tall bike box 'SOME ASSEMBLY REQUIRED'. BKPARTS() = wheels/frame/bolts on the rug.
// BKBIKE(o) = the built bike side-on with a red bow. BKDECK() = chat background (kraft floor with bolts, spanner, allen keys, manual).
(function(){
const ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const R=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};window.BKR=R;
const K='#1b1a3a';
// ---------- street ----------
const HOUSE=(x,w,wall,trim,door,i)=>{const y=990,h=330;let s=`<rect x="${x}" y="${y-h}" width="${w}" height="${h+20}" fill="${wall}"/><path d="M${x-14} ${y-h}L${x+w*.5} ${y-h-110}L${x+w+14} ${y-h}Z" fill="#5a3f7a"/><path d="M${x-14} ${y-h}L${x+w*.5} ${y-h-110}L${x+w+14} ${y-h}" stroke="#fff" stroke-width="10" fill="none" opacity=".85"/>`;
 s+=`<rect x="${x+w*.66}" y="${y-h-150}" width="34" height="80" fill="#8a5a8f"/><g class="bksmk" data-i="${i}">${[0,1,2].map(k=>`<circle data-k="${k}" cx="${x+w*.66+17}" cy="${y-h-160}" r="${12+k*6}" fill="#fff" opacity=".55"/>`).join('')}</g>`;
 // windows upstairs + down
 [[x+w*.14,y-h+40],[x+w*.56,y-h+40],[x+w*.14,y-h+176]].forEach(([wx,wy],k)=>{s+=`<rect x="${wx}" y="${wy}" width="${w*.3}" height="96" rx="6" fill="#ffe7a8"/><rect x="${wx}" y="${wy}" width="${w*.3}" height="96" rx="6" fill="none" stroke="${trim}" stroke-width="9"/>${ln(`M${wx+w*.15} ${wy}V${wy+96}M${wx} ${wy+48}H${wx+w*.3}`,trim,6)}`;
  // garland of bulbs on the lower window
  if(k==2)for(let b=0;b<6;b++)s+=`<circle class="bkbl" data-i="${i*6+b}" cx="${wx+8+b*(w*.3-16)/5}" cy="${wy-6+Math.sin(b/5*Math.PI)*16}" r="7" fill="${['#ff3d6e','#3fd0ff','#ffd43b','#7dff6a'][b%4]}"/>`});
 s+=`<rect x="${x+w*.58}" y="${y-150}" width="${w*.3}" height="170" rx="8" fill="${door}"/><circle cx="${x+w*.73}" cy="${y-100}" r="28" fill="none" stroke="#2e8b57" stroke-width="15"/><circle cx="${x+w*.73}" cy="${y-72}" r="7" fill="#e8304a"/><circle cx="${x+w*.84}" cy="${y-60}" r="5" fill="#ffd43b"/><rect x="${x+w*.54}" y="${y+16}" width="${w*.38}" height="14" fill="#e9d9ee"/>`;
 return s};
window.BKSTREET=(u,o={})=>{let s=`<defs><linearGradient id="${u}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff7eb3"/><stop offset=".45" stop-color="#ffb3a8"/><stop offset="1" stop-color="#ffe3c2"/></linearGradient>
 <radialGradient id="${u}u"><stop offset="0" stop-color="#fffbe0"/><stop offset=".3" stop-color="#ffe9a0" stop-opacity=".85"/><stop offset="1" stop-color="#ffe9a0" stop-opacity="0"/></radialGradient>
 <linearGradient id="${u}r" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8f86b8"/><stop offset="1" stop-color="#5b4f8c"/></linearGradient></defs>
 <rect x="-300" y="-300" width="1680" height="2500" fill="url(#${u}s)"/><circle cx="830" cy="430" r="300" fill="url(#${u}u)"/><circle cx="830" cy="430" r="66" fill="#fffbe0"/>`;
 s+=`<g class="bkcl" fill="#fff" opacity=".9"><path d="M120 360Q130 314 182 322Q214 276 270 306Q326 298 330 360Z"/><path d="M560 250Q572 216 612 222Q640 190 684 214Q726 208 728 250Z" opacity=".75"/></g>`;
 s+=`<g class="bkbird">${[0,1,2].map(i=>ln(`M${-22+i*40} ${i*16}q11 -12 22 0q11 -12 22 0`,'#6a3a6a',5,`data-i="${i}"`)).join('')}</g>`;
 // far roofs
 s+=`<path d="M-300 700L-180 620L-60 700L60 610L200 700L320 630L460 700L600 616L760 700L880 626L1020 700L1160 620L1380 700V1000H-300Z" fill="#d98fb4" opacity=".7"/>`;
 [[-130,250,'#fff3dc','#fff','#1e47c9'],[130,260,'#c9f0dc','#fff','#e8304a'],[400,270,'#e6d6ff','#fff','#1e47c9'],[680,260,'#fff0a8','#fff','#13a37a'],[950,250,'#ffd2cf','#fff','#1e47c9']].forEach((q,i)=>s+=HOUSE(...q,i));
 // waving neighbour in the lilac house upstairs window
 s+=`<g class="bknb" transform="translate(${400+270*.14+40} 712)"><path d="M-30 60Q-30 10 0 8Q30 10 30 60Z" fill="#2e8b57"/><circle cy="-10" r="26" fill="#c98658"/><path d="M-26 -14Q-26 -42 0 -42Q26 -42 26 -14Q16 -28 0 -28Q-16 -28 -26 -14Z" fill="#e8e6f0"/><circle cx="-9" cy="-10" r="3.5" fill="${K}"/><circle cx="9" cy="-10" r="3.5" fill="${K}"/>${ln('M-8 2Q0 8 8 2',K,3)}<g class="bknh" style="transform-origin:26px 30px">${ln('M26 30L50 -10','#2e8b57',12)}<circle cx="52" cy="-14" r="9" fill="#c98658"/></g></g>`;
 // pavement, kerb, road with perspective toward the camera (vanishing point 540,980)
 s+=`<path d="M-300 1010H1380V2300H-300Z" fill="#f4e6f0"/><path d="M-300 1010H1380V1030H-300Z" fill="#fff"/>`;
 s+=`<path d="M470 1030L610 1030L1500 2300H-420Z" fill="url(#${u}r)"/><path d="M470 1030L-420 2300" stroke="#fff" stroke-width="16"/><path d="M610 1030L1500 2300" stroke="#fff" stroke-width="16"/>`;
 s+=`<g class="bkdash">${[...Array(8)].map((_,i)=>`<path data-i="${i}" fill="#fff6c8"/>`).join('')}</g>`;
 // frost sparkle on the pavement
 for(let i=0;i<40;i++){const x=R(i+9)*1300-110,y=1040+R(i+40)*900;if(Math.abs(x-540)<(y-1000)*.7+70)continue;s+=`<circle class="bkfr" data-i="${i}" cx="${x|0}" cy="${y|0}" r="${2+R(i)*4}" fill="#fff"/>`}
 // garden hedges + a red letterbox bottom corners
 s+=`<g class="bkpost" transform="translate(132 1190)"><rect x="-38" y="-170" width="76" height="190" rx="10" fill="#e02b3c"/><path d="M-38 -150Q0 -210 38 -150Z" fill="#e02b3c"/><rect x="-24" y="-130" width="48" height="12" rx="6" fill="#4a0f18"/><rect x="-44" y="10" width="88" height="22" rx="6" fill="#4a0f18"/></g>`;
 return s};
// lamp post (local, base at 0)
window.BKLAMP=()=>`<rect x="-9" y="-420" width="18" height="420" fill="#2b2f58"/><path d="M0 -420Q0 -470 50 -470" stroke="#2b2f58" stroke-width="14" fill="none"/><path d="M30 -470H90L80 -440H40Z" fill="#2b2f58"/><circle cx="60" cy="-432" r="12" fill="#fff4c0"/><g transform="translate(0 -300)"><path d="M-40 -10Q0 40 40 -10" stroke="#2e8b57" stroke-width="16" fill="none"/><circle cx="0" cy="18" r="10" fill="#e8304a"/></g>`;
// ---------- kid on a bike, front-on ----------
const SK='#c98658',SKD='#a96b40',JK='#ff7a1a',JKD='#d85a08';
const kidHead=()=>`<circle cx="-82" cy="12" r="16" fill="${SKD}"/><circle cx="82" cy="12" r="16" fill="${SKD}"/><circle r="84" fill="${SK}"/>${PJFACE('#2b1418',SK,'#6f1f1a')}<g fill="#7a3a1a" opacity=".55"><circle cx="-46" cy="22" r="4"/><circle cx="-34" cy="30" r="4"/><circle cx="46" cy="22" r="4"/><circle cx="34" cy="30" r="4"/></g>
 <g transform="translate(0 -40)"><path d="M-96 -6Q-104 -128 0 -132Q104 -128 96 -6Q60 -22 0 -24Q-60 -22 -96 -6Z" fill="#13a37a"/><path d="M-60 -112Q0 -130 60 -112M-84 -64Q0 -86 84 -64" stroke="#7fe0b8" stroke-width="10" fill="none"/><rect x="-104" y="-24" width="208" height="26" rx="13" fill="#0c7a5a"/></g>${ln('M-80 -36Q-84 40 -46 82M80 -36Q84 40 46 82','#0c7a5a',6)}`;
window.BKRIDER=(o={})=>{const w=o.wrong;let s='';
 // shadow
 s+=`<ellipse cx="0" cy="6" rx="190" ry="26" fill="#3a2a5a" opacity=".28"/>`;
 // back wheel peeking (wider behind)
 s+=`<ellipse cx="0" cy="-150" rx="30" ry="150" fill="none" stroke="#2a2540" stroke-width="30" opacity=".5"/>`;
 // legs
 if(w){ // legs out sideways, feet up
  s+=`<g class="bklegl" style="transform-origin:-40px -300px">${ln('M-40 -300Q-150 -300 -230 -350','#3f7fe0',46)}<g transform="translate(-246 -360) rotate(-20)"><path d="M-30 -24Q-46 -24 -46 0Q-46 24 -30 24H34Q50 20 40 -6Q30 -28 -30 -24Z" fill="#fff"/><path d="M-46 4H46" stroke="#e8304a" stroke-width="8"/></g></g>`;
  s+=`<g class="bklegr" style="transform-origin:40px -300px">${ln('M40 -300Q150 -300 230 -350','#3f7fe0',46)}<g transform="translate(246 -360) rotate(20) scale(-1 1)"><path d="M-30 -24Q-46 -24 -46 0Q-46 24 -30 24H34Q50 20 40 -6Q30 -28 -30 -24Z" fill="#fff"/><path d="M-46 4H46" stroke="#e8304a" stroke-width="8"/></g></g>`;
 }else{
  s+=`<g class="bkcrb"></g>`;
  s+=`<path class="bklegl" stroke="#3f7fe0" stroke-width="46" fill="none" stroke-linecap="round"/><path class="bklegr" stroke="#3f7fe0" stroke-width="46" fill="none" stroke-linecap="round"/><g class="bkfl"><rect x="-34" y="-18" width="68" height="36" rx="16" fill="#fff"/></g><g class="bkfr2"><rect x="-34" y="-18" width="68" height="36" rx="16" fill="#fff"/></g>`;
 }
 // front wheel + mudguard + fork
 s+=`<ellipse cx="0" cy="-150" rx="26" ry="150" fill="none" stroke="#1d1930" stroke-width="30"/><ellipse cx="0" cy="-150" rx="10" ry="132" fill="none" stroke="#c9d3e8" stroke-width="3" opacity=".7"/><g class="bkspk">${[0,1,2,3].map(i=>`<path data-i="${i}" d="M0 -150V-282" stroke="#c9d3e8" stroke-width="3" opacity=".8"/>`).join('')}</g><circle cx="0" cy="-150" r="12" fill="#c9d3e8"/>`;
 s+=`<path d="M-34 -330Q-40 -200 -14 -150M34 -330Q40 -200 14 -150" stroke="#13a8e0" stroke-width="16" fill="none"/><path d="M-40 -300Q0 -320 40 -300V-286Q0 -306 -40 -286Z" fill="#e8304a"/>`;
 // body: puffer jacket
 s+=`<path d="M-112 -470Q-120 -600 -50 -620H50Q120 -600 112 -470Q110 -380 90 -330H-90Q-110 -380 -112 -470Z" fill="${JK}"/>${ln('M-108 -560Q0 -540 108 -560M-112 -480Q0 -460 112 -480M-104 -400Q0 -380 104 -400',JKD,6)}${ln('M0 -615V-336','#fff3',5)}`;
 // handlebar + stem + bow
 s+=`<path d="M0 -330V-380" stroke="#13a8e0" stroke-width="20"/><path d="M-180 -400Q-90 -380 0 -384Q90 -380 180 -400" stroke="#2a2540" stroke-width="18" fill="none" stroke-linecap="round"/><rect x="-206" y="-414" width="44" height="30" rx="12" fill="#e8304a"/><rect x="162" y="-414" width="44" height="30" rx="12" fill="#e8304a"/>`;
 s+=`<g transform="translate(118 -392) rotate(14)"><path d="M0 0L-38 -26Q-46 6 -6 6ZM0 0L38 -26Q46 6 6 6Z" fill="#ff2f5f"/><path d="M-4 4L-22 40M4 4L18 42" stroke="#ff2f5f" stroke-width="9"/><circle r="9" fill="#c0103a"/></g>`;
 // the crank: on the handlebars (wrong) or drawn low (right, via .bkcrb filled by update)
 if(w)s+=`<g class="bkcr" transform="translate(0 -436)"><circle r="40" fill="#c9d3e8" stroke="#6b7390" stroke-width="7"/><circle r="12" fill="#6b7390"/>${[...Array(8)].map((_,i)=>`<circle cx="${Math.cos(i/8*6.283)*44|0}" cy="${Math.sin(i/8*6.283)*44|0}" r="5" fill="#6b7390"/>`).join('')}</g><g class="bkpd">${[0,1].map(i=>`<g data-i="${i}"><path class="bkar" stroke="#3a3f58" stroke-width="13" stroke-linecap="round"/><rect class="bkpe" width="54" height="22" rx="5" fill="#ffd43b" stroke="#1b1a3a" stroke-width="4"/></g>`).join('')}</g>`;
 // arms + hands
 const hand=`<circle r="25" fill="${SK}"/><path d="M-22 -6Q-30 -24 -12 -26" stroke="${SKD}" stroke-width="5" fill="none"/>`;
 s+=`<path class="bkarl" stroke="${JK}" stroke-width="46" fill="none" stroke-linecap="round"/><path class="bkarr" stroke="${JK}" stroke-width="46" fill="none" stroke-linecap="round"/><g class="bkhl">${hand}</g><g class="bkhr">${hand}</g>`;
 s+=`<g class="vhd" transform="translate(0 -706)">${kidHead()}</g>`;
 return s};
// ---------- YOU: mum in a dressing gown ----------
const MSK='#f2c3a0',MSD='#dea07e';
const mumHead=()=>`<circle cx="-84" cy="10" r="17" fill="${MSD}"/><circle cx="84" cy="10" r="17" fill="${MSD}"/><path d="M-82 -10Q-84 -88 0 -90Q84 -88 82 -10Q84 86 0 92Q-84 86 -82 -10Z" fill="${MSK}"/>${PJFACE('#6a3c18',MSK,'#a8323a')}
 <path d="M-90 10Q-102 -104 0 -108Q102 -104 90 10Q84 -40 50 -62Q0 -40 -60 -66Q-84 -40 -90 10Z" fill="#e0a84a"/><g class="bkbun" style="transform-origin:0 -110px"><circle cx="6" cy="-136" r="46" fill="#e0a84a"/>${ln('M-26 -150Q6 -170 36 -140M-20 -122Q10 -110 38 -128','#c98a2a',6)}<path d="M-40 -196L50 -96" stroke="#ffd43b" stroke-width="12" stroke-linecap="round"/><path d="M50 -96L58 -86" stroke="#f2a1a8" stroke-width="12" stroke-linecap="round"/></g>${ln('M-70 -40Q-90 -10 -84 30M70 -48Q92 -14 86 26','#e0a84a',12)}`;
window.BKMUM=(o={})=>{const G='#8a5ae0',GD='#6a3cc0';let s='';
 if(o.sit){s+=`<path d="M-120 250Q-130 340 -40 346H160Q210 340 206 300Q200 260 120 262Z" fill="${G}"/><path d="M140 300Q230 290 250 330Q240 360 170 356Z" fill="#ffb3c8"/>`}
 else s+=`<path class="bkml" d="M-30 240V430" stroke="${MSK}" stroke-width="34" stroke-linecap="round"/><path class="bkmr" d="M30 240V430" stroke="${MSK}" stroke-width="34" stroke-linecap="round"/><g class="bksl"><path d="M-74 452Q-76 420 -30 420Q14 422 12 452Z" fill="#ffb3c8"/></g><g class="bksr"><path d="M74 452Q76 420 30 420Q-14 422 -12 452Z" fill="#ffb3c8"/></g>`;
 s+=`<path d="M-118 60Q-112 -2 -50 -14H50Q112 -2 118 60L${o.sit?130:124} ${o.sit?270:340}Q0 ${o.sit?290:362} -${o.sit?130:124} ${o.sit?270:340}Z" fill="${G}"/><path d="M-50 -14L20 200M50 -14L-10 120" stroke="#fff" stroke-width="16"/><path d="M-118 190Q0 210 118 190" stroke="${GD}" stroke-width="20" fill="none"/><circle cx="-20" cy="200" r="16" fill="${GD}"/>`;
 s+=`<path d="M-26 -50H26V4Q0 22 -26 4Z" fill="${MSD}"/>`;
 const hand=`<circle r="24" fill="${MSK}"/>`;
 s+=`<g class="al" style="transform-origin:-104px 36px"><path d="${o.la||'M-104 44Q-150 130 -120 214'}" stroke="${G}" stroke-width="54" fill="none" stroke-linecap="round"/><g transform="translate(${(o.lh||[-120,216]).join(' ')})">${hand}</g></g>`;
 s+=`<g class="ar" style="transform-origin:104px 36px"><path d="${o.ra||'M104 44Q150 130 120 214'}" stroke="${G}" stroke-width="54" fill="none" stroke-linecap="round"/><g transform="translate(${(o.rh||[120,216]).join(' ')})">${hand}${o.mug?BKMUG():''}${o.spanner?`<g transform="rotate(-30)"><path d="M0 -10V-150" stroke="#9aa4bd" stroke-width="22" stroke-linecap="round"/><path d="M-30 -170Q-30 -200 0 -200Q30 -200 30 -170L14 -150H-14Z" fill="#9aa4bd"/><rect x="-10" y="-210" width="20" height="30" fill="#ffd9a0"/></g>`:''}</g></g>`;
 if(o.sheet)s+=`<g transform="translate(0 120) rotate(-6)">${BKSHEET(1)}</g>`;
 s+=`<g class="vhd" transform="translate(0 -118)">${mumHead()}</g>`;
 return s};
window.BKMUG=()=>`<g transform="translate(16 -36)"><rect x="-28" y="-40" width="56" height="64" rx="10" fill="#fff"/><path d="M28 -24Q52 -24 50 -6Q48 10 28 8" stroke="#fff" stroke-width="10" fill="none"/><rect x="-28" y="-20" width="56" height="16" fill="#e8304a"/><g class="bkst">${[0,1].map(i=>ln(`M${-10+i*20} -50q-12 -20 0 -40q12 -20 0 -40`,'#ffffff',6,`opacity=".7" data-i="${i}"`)).join('')}</g></g>`;
// the instruction sheet: a big folded manual page (centre 0,0) with a bike diagram + arrows; k = scale
window.BKSHEET=(k=1)=>`<g transform="scale(${k})"><path d="M-210 -150H210V150H-210Z" fill="#fff" stroke="#c9cfe0" stroke-width="4"/><path d="M0 -150V150" stroke="#e3e6f0" stroke-width="4"/><rect x="-210" y="-150" width="420" height="40" fill="#1e47c9"/><text x="-196" y="-120" style="font:800 24px 'JetBrains Mono',monospace" fill="#fff">STEP 1 OF 47</text>
 <g transform="translate(-105 30)">${ln('M-70 30L-20 -30H40L70 30M-20 -30L0 30H40M40 -30L50 -50','#1b1a3a',6)}<circle cx="-70" cy="30" r="34" fill="none" stroke="#1b1a3a" stroke-width="6"/><circle cx="70" cy="30" r="34" fill="none" stroke="#1b1a3a" stroke-width="6"/></g>
 <g transform="translate(105 30)"><circle r="40" fill="none" stroke="#1b1a3a" stroke-width="6"/><circle cx="-56" cy="-60" r="10" fill="#e8304a"/>${ln('M-50 -54L-18 -24','#e8304a',6)}<path d="M-14 -20L-30 -24L-22 -36Z" fill="#e8304a"/><text x="-10" y="84" text-anchor="middle" style="font:800 26px Inter" fill="#1b1a3a">A + B?</text></g></g>`;
// ---------- the living room ----------
window.BKROOM=(u,o={})=>{const n=o.night;let s=`<defs><linearGradient id="${u}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${n?'#2a2160':'#ffd9c8'}"/><stop offset="1" stop-color="${n?'#3d2f7c':'#ffc2b0'}"/></linearGradient><linearGradient id="${u}n" x1="0" y1="0" x2="0" y2="1">${n?'<stop offset="0" stop-color="#0b1236"/><stop offset="1" stop-color="#2a2f7a"/>':'<stop offset="0" stop-color="#2a2f7a"/><stop offset="1" stop-color="#ff8f7a"/>'}</linearGradient></defs>`;
 s+=`<rect x="-300" y="-300" width="1680" height="1660" fill="url(#${u}w)"/>`;
 // wallpaper stripes
 for(let i=0;i<20;i++)s+=`<rect x="${-300+i*90}" y="-300" width="34" height="1660" fill="${n?'#33286f':'#ffcbb8'}" opacity=".6"/>`;
 // window with sky + snowy roofs + stars
 s+=`<rect x="140" y="420" width="380" height="440" rx="14" fill="url(#${u}n)"/>`;
 if(n)for(let i=0;i<26;i++)s+=`<circle class="bkst2" data-i="${i}" cx="${150+R(i)*360|0}" cy="${430+R(i+30)*240|0}" r="${2+R(i+60)*2.5}" fill="#fff"/>`;
 else s+=`<circle cx="430" cy="560" r="40" fill="#ffd98a" opacity=".9"/>`;
 s+=`<path d="M140 760L220 700L300 760L380 690L460 760L520 720V860H140Z" fill="${n?'#1a1a4a':'#5a3f7a'}"/><path d="M140 760L220 700L300 760L380 690L460 760L520 720" stroke="#fff" stroke-width="8" fill="none"/>`;
 s+=`<rect x="140" y="420" width="380" height="440" rx="14" fill="none" stroke="#fff" stroke-width="22"/>${ln('M330 420V860M140 640H520','#fff',12)}<rect x="116" y="856" width="428" height="26" rx="8" fill="#fff"/>`;
 // curtains
 s+=`<path class="bkcu" d="M100 390H180Q160 640 196 900H100Z" fill="${n?'#c04a7a':'#e8508a'}"/><path d="M560 390H480Q500 640 464 900H560Z" fill="${n?'#c04a7a':'#e8508a'}"/><rect x="80" y="376" width="500" height="18" rx="9" fill="#ffd43b"/>`;
 // wall clock
 s+=`<g transform="translate(760 520)"><circle r="74" fill="#fff" stroke="#ffd43b" stroke-width="12"/>${[...Array(12)].map((_,i)=>`<circle cx="${Math.cos(i/12*6.283)*56|0}" cy="${Math.sin(i/12*6.283)*56|0}" r="4" fill="${K}"/>`).join('')}<path class="bkhh" d="M0 0V-34" stroke="${K}" stroke-width="9" stroke-linecap="round"/><path class="bkmh" d="M0 0V-52" stroke="#e8304a" stroke-width="6" stroke-linecap="round"/><circle r="7" fill="${K}"/></g>`;
 // floor + rug
 s+=`<rect x="-300" y="1360" width="1680" height="900" fill="${n?'#4a2f5a':'#c98a62'}"/>${[...Array(9)].map((_,i)=>ln(`M${-300+i*200} 1360L${-500+i*260} 2200`,n?'#3a2048':'#b47450',5)).join('')}`;
 s+=`<ellipse cx="540" cy="1560" rx="520" ry="120" fill="${n?'#7a4fd0':'#ff8fb0'}"/><ellipse cx="540" cy="1560" rx="440" ry="92" fill="none" stroke="${n?'#a07ae6':'#ffc2d4'}" stroke-width="12" stroke-dasharray="30 18"/>`;
 // tree on the right with lights
 s+=`<g transform="translate(880 1360)"><rect x="-18" y="-40" width="36" height="50" fill="#6a4020"/><rect x="-54" y="-20" width="108" height="40" rx="6" fill="#e8304a"/><path d="M0 -620L120 -440H70L170 -250H100L210 -40H-210L-100 -250H-170L-70 -440H-120Z" fill="${n?'#1f6a4a':'#2e8b57'}"/><path d="M-6 -660L8 -630L40 -626L16 -606L22 -574L-6 -590L-34 -574L-28 -606L-52 -626L-20 -630Z" fill="#ffd43b"/>${[...Array(18)].map((_,i)=>{const y=-560+i*28,x=(R(i+3)-.5)*(y+620)*.6;return `<circle class="bkbl" data-i="${i+40}" cx="${x|0}" cy="${y}" r="10" fill="${['#ff3d6e','#3fd0ff','#ffd43b','#7dff6a','#c77dff'][i%5]}"/>`}).join('')}</g>`;
 if(!o.nosofa)s+=BKSOFA(n);
 if(o.lamp)s+=`<g transform="translate(70 1360)"><rect x="-8" y="-360" width="16" height="360" fill="#2b2f58"/><ellipse cy="0" rx="60" ry="14" fill="#2b2f58"/><path d="M-70 -360L-40 -460H40L70 -360Z" fill="#ffd98a"/></g>`;
 return s};
window.BKSOFA=(n)=>{let s='';
 s+=`<g class="bksofa"><rect x="140" y="1110" width="560" height="200" rx="40" fill="${n?'#2f8a8a':'#1e8aa0'}"/><rect x="110" y="1200" width="620" height="170" rx="40" fill="${n?'#257474':'#18788c'}"/><rect x="90" y="1150" width="90" height="220" rx="36" fill="${n?'#2f8a8a':'#1e8aa0'}"/><rect x="660" y="1150" width="90" height="220" rx="36" fill="${n?'#2f8a8a':'#1e8aa0'}"/><rect x="200" y="1140" width="130" height="90" rx="26" fill="#ffd43b" transform="rotate(-8 265 1185)"/><rect x="130" y="1360" width="22" height="40" fill="#3a2030"/><rect x="688" y="1360" width="22" height="40" fill="#3a2030"/></g>`;
 return s};
window.BKBOX=(open)=>`<g><path d="M-170 0V-560L-130 -600H170V-40L130 0Z" fill="#c99158"/><path d="M130 0V-560L170 -600V-40Z" fill="#a8723e"/><path d="M-170 -560H130L170 -600H-130Z" fill="#dcaa72"/>${open?'<path d="M-170 -560L-230 -650L70 -650L130 -560Z" fill="#dcaa72"/>':''}
 <rect x="-150" y="-520" width="260" height="70" fill="#1e47c9"/><text x="-20" y="-472" text-anchor="middle" style="font:900 52px 'Inter Display'" fill="#fff">BIKE</text>
 <g transform="translate(-20 -300)">${ln('M-80 50L-20 -40H60L90 50M-20 -40L10 50H60M60 -40L72 -70','#1b1a3a',8)}<circle cx="-80" cy="50" r="46" fill="none" stroke="#1b1a3a" stroke-width="8"/><circle cx="90" cy="50" r="46" fill="none" stroke="#1b1a3a" stroke-width="8"/></g>
 <rect x="-150" y="-170" width="260" height="96" fill="#ffd43b"/><text x="-20" y="-130" text-anchor="middle" style="font:900 30px 'Inter Display'" fill="#1b1a3a">SOME ASSEMBLY</text><text x="-20" y="-92" text-anchor="middle" style="font:900 30px 'Inter Display'" fill="#1b1a3a">REQUIRED</text>
 <path d="M-170 -330H130" stroke="#8a5a2a" stroke-width="6" opacity=".4"/></g>`;
window.BKPARTS=()=>{let s='';const wh=(x,y,r,rot)=>`<g transform="translate(${x} ${y}) scale(1 .42) rotate(${rot})"><circle r="${r}" fill="none" stroke="#1d1930" stroke-width="24"/>${[0,1,2,3,4,5].map(i=>`<path d="M0 0L${Math.cos(i)*r|0} ${Math.sin(i)*r|0}" stroke="#c9d3e8" stroke-width="4"/>`).join('')}<circle r="14" fill="#c9d3e8"/></g>`;
 s+=wh(330,1620,120,0)+wh(820,1690,120,30);
 s+=`<g transform="translate(560 1560) rotate(-8)">${ln('M-160 40L-60 -70H100L150 40M-60 -70L-10 40H100M100 -70L120 -120','#13a8e0',22)}</g>`;
 s+=`<g transform="translate(250 1500) rotate(18)">${ln('M-110 0Q0 20 110 0','#2a2540',18)}<rect x="-130" y="-16" width="40" height="30" rx="10" fill="#e8304a"/><rect x="90" y="-16" width="40" height="30" rx="10" fill="#e8304a"/></g>`;
 for(let i=0;i<30;i++){const x=200+R(i+500)*700,y=1520+R(i+540)*240;s+=`<g class="bkbolt" transform="translate(${x|0} ${y|0}) rotate(${R(i)*180|0})"><rect x="-4" y="-22" width="8" height="30" fill="#9aa4bd"/><path d="M-11 -30H11L8 -22H-8Z" fill="#c9d3e8"/></g>`}
 s+=`<g transform="translate(460 1700) rotate(-10)">${BKSHEET(.62)}</g>`;
 return s};
// the built bike, side-on, wheels at y 0 (local), length ~520
window.BKBIKE=()=>{const wh=x=>`<g class="bkwh" data-x="${x}"><circle cx="${x}" cy="-120" r="120" fill="none" stroke="#1d1930" stroke-width="22"/>${[0,1,2,3,4,5].map(i=>`<path d="M${x} -120L${x+Math.cos(i)*110|0} ${-120+Math.sin(i)*110|0}" stroke="#c9d3e8" stroke-width="4"/>`).join('')}<circle cx="${x}" cy="-120" r="14" fill="#c9d3e8"/></g>`;
 return `${wh(-220)}${wh(220)}${ln('M-220 -120L-60 -300H160L220 -120M-60 -300L-20 -120H160M160 -300L150 -360M-20 -120L-220 -120','#13a8e0',22)}<path d="M120 -370H200" stroke="#2a2540" stroke-width="18" stroke-linecap="round"/><path d="M-110 -330H-10" stroke="#1d1930" stroke-width="24" stroke-linecap="round"/><path d="M-60 -300V-330" stroke="#2a2540" stroke-width="14"/><circle cx="-20" cy="-120" r="30" fill="#c9d3e8" stroke="#6b7390" stroke-width="6"/>${ln('M-20 -120L10 -70','#3a3f58',12)}<rect x="0" y="-74" width="44" height="16" rx="5" fill="#2a2540"/><g transform="translate(150 -362)"><path d="M0 0L-44 -30Q-52 8 -6 8ZM0 0L44 -30Q52 8 6 8Z" fill="#ff2f5f"/><circle r="10" fill="#c0103a"/></g>`};
// chat background
window.BKDECK=()=>{let s=`<svg width="1480" height="2320" style="position:absolute;left:0;top:0"><rect width="1480" height="2320" fill="#d9a86e"/>`;
 for(let i=0;i<26;i++)s+=ln(`M0 ${i*92}H1480`,'#c4925a',4,'opacity=".6"');
 for(let i=0;i<60;i++){const x=R(i+700)*1480,y=R(i+760)*2320;s+=`<g transform="translate(${x|0} ${y|0}) rotate(${R(i)*180|0}) scale(1.8)"><rect x="-4" y="-22" width="8" height="30" fill="#7d879f"/><path d="M-11 -30H11L8 -22H-8Z" fill="#b9c2d6"/></g>`}
 s+=`<g transform="translate(250 1500) rotate(-30)"><path d="M0 0V-420" stroke="#9aa4bd" stroke-width="54" stroke-linecap="round"/><path d="M-70 -460Q-70 -530 0 -530Q70 -530 70 -460L34 -420H-34Z" fill="#9aa4bd"/><rect x="-24" y="-560" width="48" height="70" fill="#d9a86e"/></g>`;
 s+=`<g transform="translate(1240 1700) rotate(24)">${ln('M0 0V-300H90','#e8304a',30)}</g><g transform="translate(1180 520) rotate(14)">${BKSHEET(1.6)}</g>`;
 return s+'</svg>'};
})();
