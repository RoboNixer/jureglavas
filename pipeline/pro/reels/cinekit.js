// CINEKIT (2026-12-22 20:00 STORY 2 'You forgot to book the Christmas film. So your family's watching it from the front row.')
// CNFRONT(u,{ok}) A CINEMA AUDITORIUM SEEN FROM THE SCREEN (screen-POV reverse angle): aubergine walls with warm sconces + green EXIT sign, a
//   projector window at the back with a dusty light beam toward the lens (motes `.cnmo`), five tiers of red velvet seats rising away (relaxed
//   audience lit by the screen, 3D glasses, popcorn tubs, aisle step lights, ROW plates), and ROW A right under the screen at the bottom.
//   `ok` 0 = YOUR FAMILY in row A, heads craned straight up | 1 = the family relaxed in ROW F (Grandad asleep with zzz), two strangers craning in row A.
// CNPER(o) any seated cinema-goer front-on (origin = hips on the cushion): o {skin,hair 'pony'|'curls'|'bald'|'beanie'|'beard',hc,top,crane,
//   cls (mood class), pop (popcorn bucket on the lap), soda, g3 (3D glasses), bow (bow tie), specs, sleep}. Moods = PJFACE in `.<cls>`.
// CNSCREEN(u) THE SCREEN FROM BEHIND ROW A: a giant original cartoon reindeer face so close it doesn't fit (glowing red nose `.cnnose` with
//   flaring nostrils `.cnnos`, fur, the bottoms of two huge eyes `.cneye`), screen texture, and the backs of three heads tilted back
//   (`CNBACK(kind)` kid curls + 3D-glasses strap / YOU copper ponytail / Grandad's bald head shining red in the nose light).
// CNDECK() chat backdrop: the phone lies on a red velvet cinema seat with a striped popcorn bucket, spilled popcorn, 3D glasses and a ROW A ticket.
(function(){const K='#1d1a24';
const R=i=>{const x=Math.sin(i*91.7+3.1)*43758.5453;return x-Math.floor(x)};
const SKINS=['#f3d2bb','#c68a5e','#8d5a3b','#e8b896','#f0c7a2','#5e3a26','#d9a37c'];
const TOPS=['#3b4a7a','#7a2f3d','#2f6b4f','#c98b2b','#5a4a7a','#2b5f73','#8a3b2e','#4a4f57'];
const HAIRS=['#1a1210','#4a2a18','#8a5a2b','#c9c4bf','#b5532a','#2a1c14'];
// small audience member (for the tiers); origin = hips, scale applied outside
const MINI=(i)=>{const sk=SKINS[i%7],tp=TOPS[(i*3)%8],hr=HAIRS[(i*5)%6],g3=R(i+11)>.62,pop=R(i+21)>.7,lean=(R(i+31)-.5)*8;
 return `<g transform="rotate(${lean.toFixed(1)})"><path d="M-70 0Q-78 -150 -50 -190H50Q78 -150 70 0Z" fill="${tp}"/><rect x="-16" y="-226" width="32" height="40" fill="${sk}"/>
 <g transform="translate(0 -275)"><circle r="62" fill="${sk}"/>${R(i+41)>.25?`<path d="M-66 6Q-74 -74 0 -74Q74 -74 66 6Q58 -36 0 -42Q-58 -36 -66 6Z" fill="${hr}"/>`:`<path d="M-64 -4Q-70 -30 -56 -40M64 -4Q70 -30 56 -40" stroke="#d8d4cf" stroke-width="16" fill="none"/>`}
 <circle cx="-22" cy="4" r="7" fill="${K}"/><circle cx="22" cy="4" r="7" fill="${K}"/><path d="M-16 32Q0 ${R(i+51)>.5?44:38} 16 32" stroke="${K}" stroke-width="5" fill="none" stroke-linecap="round"/>
 ${g3?`<rect x="-52" y="-12" width="44" height="30" rx="6" fill="#3fd0ff" opacity=".85"/><rect x="8" y="-12" width="44" height="30" rx="6" fill="#ff4d6d" opacity=".85"/><path d="M-8 0H8" stroke="#222" stroke-width="5"/><rect x="-54" y="-14" width="108" height="34" rx="8" fill="none" stroke="#222" stroke-width="5"/>`:''}</g>
 ${pop?`<g transform="translate(40 -60)"><path d="M-26 -50H26L20 20H-20Z" fill="#fff"/><path d="M-14 -50L-10 20M2 -50V20M16 -50L12 20" stroke="#d8312c" stroke-width="9"/>${[[-18,-60],[0,-68],[16,-58],[-6,-56]].map(p=>`<circle cx="${p[0]}" cy="${p[1]}" r="11" fill="#fff3c4"/>`).join('')}</g>`:''}</g>`};
const SEAT=(w,h,c='#9e1b2e')=>`<g><rect x="${-w/2}" y="${-h}" width="${w}" height="${h}" rx="${w*.22}" fill="${c}"/><rect x="${-w/2+w*.1}" y="${-h+h*.06}" width="${w*.8}" height="${h*.5}" rx="${w*.18}" fill="#c02a40" opacity=".55"/>
 ${[-.2,0,.2].map(k=>`<path d="M${w*k} ${-h+h*.12}V${-h*.2}" stroke="#7a1222" stroke-width="${Math.max(2,w*.03)}" opacity=".6"/>`).join('')}</g>`;
window.CNSEAT=SEAT;
window.CNPER=(o={})=>{const sk=o.skin||'#f3d2bb',hc=o.hc||'#1a1210',tp=o.top||'#2f6b4f',nk=o.crane?120:42,hy=-230-nk-85;
 let hair='';
 if(o.hair=='pony')hair=`<path d="M-92 14Q-104 -104 0 -104Q104 -104 92 14Q82 -52 0 -60Q-82 -52 -92 14Z" fill="${hc}"/><path d="M-86 0Q-104 70 -78 118M86 0Q104 70 78 118" stroke="${hc}" stroke-width="26" fill="none" stroke-linecap="round"/><rect x="44" y="-92" width="34" height="14" rx="6" fill="#ffd23f" transform="rotate(24 60 -84)"/>`;
 if(o.hair=='curls')hair=[...Array(13)].map((_,j)=>`<circle cx="${-76+j*12.6}" cy="${-62-Math.sin(j/12*Math.PI)*36}" r="${24+R(j)*6}" fill="${hc}"/>`).join('')+`<circle cx="-82" cy="-20" r="20" fill="${hc}"/><circle cx="82" cy="-20" r="20" fill="${hc}"/>`;
 if(o.hair=='bald')hair=`<ellipse cx="-84" cy="-4" rx="20" ry="34" fill="#efeae4"/><ellipse cx="84" cy="-4" rx="20" ry="34" fill="#efeae4"/><ellipse cx="-30" cy="-62" rx="26" ry="12" fill="#fff" opacity=".45"/>`;
 if(o.hair=='beanie')hair=`<path d="M-90 -6Q-96 -112 0 -114Q96 -112 90 -6Z" fill="${hc}"/><rect x="-94" y="-24" width="188" height="30" rx="12" fill="${hc}" opacity=".8"/><path d="M-94 -10H94" stroke="#fff" stroke-width="5" opacity=".35"/><circle cy="-120" r="22" fill="${hc}"/>`;
 if(o.hair=='beard')hair=`<path d="M-90 4Q-98 -100 0 -100Q98 -100 90 4Q80 -48 0 -56Q-80 -48 -90 4Z" fill="${hc}"/><path d="M-80 20Q-84 110 0 118Q84 110 80 20Q60 60 0 64Q-60 60 -80 20Z" fill="${hc}"/>`;
 const face=`<g class="${o.cls||'cnX'}" transform="translate(0 14) scale(.9)">${window.PJFACE(o.brow||'#1a1210',sk)}</g>`;
 const g3=o.g3?`<g transform="translate(0 6)"><rect x="-70" y="-26" width="58" height="40" rx="8" fill="#3fd0ff" opacity=".82"/><rect x="12" y="-26" width="58" height="40" rx="8" fill="#ff4d6d" opacity=".82"/><rect x="-74" y="-30" width="148" height="48" rx="10" fill="none" stroke="#181818" stroke-width="7"/><path d="M-12 -10H12" stroke="#181818" stroke-width="7"/></g>`:'';
 const specs=o.specs?`<g fill="none" stroke="#2a2a2a" stroke-width="6"><circle cx="-34" cy="8" r="27"/><circle cx="34" cy="8" r="27"/><path d="M-7 8H7"/></g>`:'';
 const zzz=o.sleep?`<g class="cnz">${[0,1,2].map(j=>`<text class="cnzz" data-i="${j}" x="${70+j*30}" y="${-90-j*44}" style="font:900 ${44+j*12}px 'Inter Display'" fill="#fff6d6">z</text>`).join('')}</g>`:'';
 const head=`<g class="cnhd" transform="translate(0 ${hy})"><g transform="${o.crane?'rotate(-4) scale(1 .9)':''}"><circle r="85" fill="${sk}"/>${o.hair=='beard'?'':''}${face}${hair}${specs}${g3}${o.freck?[[-46,40],[-36,50],[-54,52],[46,40],[36,50],[54,52]].map(p=>`<circle cx="${p[0]}" cy="${p[1]}" r="4" fill="#c9845a" opacity=".8"/>`).join(''):''}</g>${zzz}</g>`;
 const pop=o.pop?`<g class="cnpb" transform="translate(${o.pop===2?-10:20} -70)"><path d="M-64 -110H64L50 40H-50Z" fill="#fff"/>${[-40,-14,12,38].map(x=>`<path d="M${x} -110L${x*.8} 40" stroke="#d8312c" stroke-width="14"/>`).join('')}
  <rect x="-64" y="-124" width="128" height="20" rx="8" fill="#ffd23f"/>${[[-50,-136],[-20,-150],[12,-146],[40,-134],[-34,-160],[2,-170],[28,-160]].map(p=>`<circle cx="${p[0]}" cy="${p[1]}" r="${17+R(p[0])*5}" fill="#fff3c4"/>`).join('')}
  <path d="M-60 -20H60" stroke="#d8312c" stroke-width="0"/><text y="-36" text-anchor="middle" style="font:900 26px 'Inter Display'" fill="#d8312c" opacity="0">POP</text></g>`:'';
 const soda=o.soda?`<g transform="translate(-118 -110)"><path d="M-28 -90H28L22 30H-22Z" fill="#2b62d6"/><rect x="-30" y="-100" width="60" height="16" rx="6" fill="#fff"/><path d="M6 -100L18 -170" stroke="#ff4d6d" stroke-width="9" stroke-linecap="round"/><circle cy="-30" r="16" fill="#fff" opacity=".85"/></g>`:'';
 return `<g><path d="M-118 10Q-126 60 -90 110H90Q126 60 118 10Z" fill="${o.legs||'#2d3550'}"/>
 <path d="M-96 0Q-110 -170 -70 -232H70Q110 -170 96 0Z" fill="${tp}"/>${o.hair=='bald'?`<path d="M-36 -232L0 -150L36 -232Z" fill="#f5f2ea"/><path d="M-96 0Q-110 -170 -70 -232H-30L-10 -40ZM96 0Q110 -170 70 -232H30L10 -40Z" fill="${tp}"/>`:''}
 ${o.top2?`<path d="M-50 -232Q0 -200 50 -232V-250H-50Z" fill="${o.top2}"/>`:''}
 <rect x="-26" y="${-230-nk}" width="52" height="${nk+10}" fill="${sk}"/>${o.crane?`<path d="M-14 ${-210-nk*.6}Q0 ${-200-nk*.55} 14 ${-210-nk*.6}" stroke="#000" stroke-width="4" opacity=".18" fill="none"/>`:''}
 ${o.bow?`<g transform="translate(0 -232)"><path d="M0 0L-34 -16V16ZM0 0L34 -16V16Z" fill="#d8312c"/><circle r="9" fill="#a8202a"/></g>`:''}
 <path d="M-92 -200Q-140 -110 -122 -30" stroke="${tp}" stroke-width="42" fill="none" stroke-linecap="round"/><path d="M92 -200Q140 -110 122 -30" stroke="${tp}" stroke-width="42" fill="none" stroke-linecap="round"/>
 <circle cx="-122" cy="-26" r="24" fill="${sk}"/><circle cx="122" cy="-26" r="24" fill="${sk}"/>${soda}${pop}${head}</g>`};
// ROW A cast
const FAM={you:{skin:'#f3d2bb',hair:'pony',hc:'#b5532a',top:'#2f6b4f',top2:'#265a42',cls:'cnY',pop:1,freck:1,brow:'#8a3a1a'},
 kid:{skin:'#c68a5e',hair:'curls',hc:'#1a1210',top:'#f2c230',cls:'cnK',g3:1,soda:1,legs:'#2b62d6'},
 gdad:{skin:'#f0c7a2',hair:'bald',top:'#7a5236',cls:'cnG',bow:1,specs:1,brow:'#f4f4f4',legs:'#4a4f57'}};
window.CNFAM=FAM;
window.CNFRONT=(u,o={})=>{const ok=o.ok;
 let s=`<defs><linearGradient id="${u}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c0b22"/><stop offset=".55" stop-color="#3a1438"/><stop offset="1" stop-color="#22091c"/></linearGradient>
 <linearGradient id="${u}bm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eaf6ff" stop-opacity=".55"/><stop offset="1" stop-color="#9fd6ff" stop-opacity="0"/></linearGradient>
 <radialGradient id="${u}sc"><stop offset="0" stop-color="#ffd59a" stop-opacity=".85"/><stop offset="1" stop-color="#ffd59a" stop-opacity="0"/></radialGradient>
 <pattern id="${u}cp" width="40" height="40" patternUnits="userSpaceOnUse"><rect width="40" height="40" fill="#2a0f24"/><circle cx="10" cy="10" r="4" fill="#4a1a3a"/><circle cx="30" cy="30" r="4" fill="#4a1a3a"/></pattern></defs>
 <rect width="1080" height="1920" fill="url(#${u}w)"/>`;
 // ceiling starlights + acoustic panels
 for(let i=0;i<46;i++)s+=`<circle class="cnst" data-i="${i}" cx="${R(i)*1080}" cy="${40+R(i+3)*260}" r="${1.6+R(i+5)*2.6}" fill="#fff4d8"/>`;
 for(let i=0;i<7;i++)s+=`<rect x="${i*160-20}" y="300" width="140" height="190" rx="10" fill="#4a1840" opacity=".55"/>`;
 // projector booth + beam
 s+=`<rect x="470" y="330" width="140" height="70" rx="10" fill="#120610"/><rect x="500" y="346" width="80" height="38" rx="6" fill="#fffbe8"/>
 <path class="cnbm" d="M500 365L580 365L1240 1920L-160 1920Z" fill="url(#${u}bm)" opacity=".22"/>`;
 for(let i=0;i<40;i++)s+=`<circle class="cnmo" data-i="${i}" r="${1.5+R(i+8)*3}" fill="#fffbe8" opacity=".6"/>`;
 // side walls + sconces + exit
 s+=`<path d="M0 260L150 420V1500L0 1700Z" fill="#2a0c26"/><path d="M1080 260L930 420V1500L1080 1700Z" fill="#2a0c26"/>`;
 [[70,640],[70,980],[1010,640],[1010,980]].forEach(p=>s+=`<ellipse cx="${p[0]}" cy="${p[1]}" rx="120" ry="150" fill="url(#${u}sc)" opacity=".55"/><path d="M${p[0]-18} ${p[1]+10}H${p[0]+18}L${p[0]+10} ${p[1]-30}H${p[0]-10}Z" fill="#f2b45c"/>`);
 s+=`<g transform="translate(200 450)"><rect x="-62" y="-26" width="124" height="52" rx="8" fill="#0f6b3a"/><text y="12" text-anchor="middle" style="font:900 30px 'Inter Display'" fill="#d8ffe6" letter-spacing="4">EXIT</text></g>`;
 // tiers: back (small) -> front
 const TI=[[560,.4,'H'],[660,.48,'G'],[775,.57,'F'],[900,.67,'E'],[1040,.78,'D']];
 TI.forEach((q,ti)=>{const [hy,sc,L]=q,n=Math.round(980/(190*sc)),w=190*sc,x0=540-(n-1)*w/2;
  s+=`<rect x="0" y="${hy+10*sc}" width="1080" height="${180*sc}" fill="#1a0716" opacity=".9"/>`;
  for(let j=0;j<n;j++){const x=x0+j*w,id=ti*20+j,fam=ok&&L=='F'&&Math.abs(x-540)<w*1.6;
   s+=`<g transform="translate(${x.toFixed(1)} ${hy}) scale(${sc})">${SEAT(170,300)}${fam||R(id+71)<.16?'':MINI(id)}</g>`}
  // step lights + plate
  s+=`<rect x="${932}" y="${hy+40*sc}" width="${34*sc}" height="${12*sc}" rx="4" fill="#ffd98a" class="cnsl"/><rect x="${114}" y="${hy+40*sc}" width="${34*sc}" height="${12*sc}" rx="4" fill="#ffd98a" class="cnsl"/>
   <text x="${958}" y="${hy-6}" text-anchor="middle" style="font:800 ${30*sc+10}px 'Inter Display'" fill="#f2c9d8" opacity=".75">${L}</text>`;
  if(ok&&L=='F'){const fx=[[-1,'kid'],[0,'you'],[1,'gdad']];
   fx.forEach(f=>{const o2=Object.assign({},FAM[f[1]]);if(f[1]=='gdad'){o2.sleep=1;o2.cls='cnG'}s+=`<g class="cnfam" data-k="${f[1]}" transform="translate(${540+f[0]*w} ${hy}) scale(${sc})">${CNPER(o2)}</g>`});
   s+=`<g transform="translate(${540+1.75*w} ${hy-120*sc})"><rect x="-58" y="-24" width="116" height="40" rx="8" fill="#ffd23f"/><text y="6" text-anchor="middle" style="font:900 24px 'Inter Display'" fill="#2a0c26">ROW F ✓</text></g>`}
 });
 // front stage edge (row A sits at the bottom)
 s+=`<rect x="0" y="1150" width="1080" height="770" fill="url(#${u}cp)"/><rect x="0" y="1150" width="1080" height="40" fill="#14050f" opacity=".7"/>`;
 return s};
// row A layer (drawn as its own layer so it parallaxes in front)
window.CNROWA=(o={})=>{const ok=o.ok;let s='';
 const pos=[[300,'kid'],[540,'you'],[790,'gdad']];
 pos.forEach((p,i)=>{s+=`<g transform="translate(${p[0]} 1500)">${SEAT(230,520)}</g>`});
 if(!ok)pos.forEach(p=>{s+=`<g class="cnfa" data-k="${p[1]}" transform="translate(${p[0]} 1480)">${CNPER(Object.assign({crane:1},FAM[p[1]]))}</g>`});
 else{s+=`<g class="cnfa" data-k="s1" transform="translate(300 1480)">${CNPER({skin:'#8d5a3b',hair:'beanie',hc:'#2b8a8a',top:'#c98b2b',cls:'cnS1',crane:1})}</g>
  <g class="cnfa" data-k="s2" transform="translate(790 1480)">${CNPER({skin:'#e8b896',hair:'beard',hc:'#4a2a18',top:'#4a4f57',cls:'cnS2',crane:1,pop:2})}</g>
  <g transform="translate(540 1330)"><rect x="-70" y="-30" width="140" height="50" rx="10" fill="#f4efe6"/><text y="6" text-anchor="middle" style="font:800 22px Inter" fill="#9e1b2e">A2 · free</text></g>`}
 // armrests + cupholders between seats
 [180,420,665,915].forEach(x=>s+=`<rect x="${x-22}" y="1360" width="44" height="170" rx="18" fill="#3a0c1c"/><circle cx="${x}" cy="1366" r="20" fill="#14050f"/>`);
 s+=`<g transform="translate(540 1600)"><rect x="-90" y="-26" width="180" height="52" rx="10" fill="#c9a24a"/><text y="10" text-anchor="middle" style="font:900 30px 'Inter Display'" fill="#2a0c26" letter-spacing="3">ROW A</text></g>`;
 for(let i=0;i<14;i++)s+=`<circle class="cnpc" data-i="${i}" r="${12+R(i+90)*6}" fill="#fff3c4"/>`;
 return s};
// the screen from behind row A
window.CNSCREEN=(u)=>{let s=`<defs><radialGradient id="${u}fur" cx="50%" cy="40%" r="75%"><stop offset="0" stop-color="#b07a4c"/><stop offset="1" stop-color="#5a3420"/></radialGradient>
 <radialGradient id="${u}no" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#ff7a6a"/><stop offset=".55" stop-color="#e3242b"/><stop offset="1" stop-color="#8a0d14"/></radialGradient>
 <radialGradient id="${u}gl"><stop offset="0" stop-color="#ff4040" stop-opacity=".65"/><stop offset="1" stop-color="#ff4040" stop-opacity="0"/></radialGradient>
 <pattern id="${u}px" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="none"/><rect width="6" height="1.4" fill="#000" opacity=".12"/></pattern></defs>
 <rect x="-300" y="-300" width="1680" height="2520" fill="#120610"/><rect x="-300" y="-300" width="1680" height="1630" fill="url(#${u}fur)"/>`;
 for(let i=0;i<220;i++){const x=R(i)*1500-210,y=R(i+300)*1330-20;s+=`<path d="M${x} ${y}q${(R(i+7)-.5)*30} 26 ${(R(i+9)-.5)*20} 54" stroke="${R(i+5)>.5?'#6a3e24':'#c48a58'}" stroke-width="${4+R(i+2)*5}" fill="none" stroke-linecap="round" opacity=".55"/>`}
 // giant eyes (bottoms only)
 [[170,-40],[910,-40]].forEach((p,j)=>s+=`<g class="cneye" data-i="${j}"><ellipse cx="${p[0]}" cy="${p[1]}" rx="230" ry="230" fill="#fff"/><circle class="cnpu" cx="${p[0]+(j?-40:40)}" cy="${p[1]+70}" r="120" fill="#2a1a14"/><circle cx="${p[0]+(j?-10:70)}" cy="${p[1]+40}" r="34" fill="#fff"/></g>`);
 s+=`<ellipse cx="-60" cy="260" rx="120" ry="60" fill="#6a3e24" transform="rotate(-30 -60 260)"/><ellipse cx="1140" cy="260" rx="120" ry="60" fill="#6a3e24" transform="rotate(30 1140 260)"/>`;
 // muzzle + nose
 s+=`<ellipse cx="540" cy="900" rx="520" ry="420" fill="#d9b48a"/><ellipse cx="540" cy="760" rx="520" ry="420" fill="url(#${u}gl)"/>
 <g class="cnnose" style="transform-origin:540px 700px"><ellipse cx="540" cy="700" rx="330" ry="270" fill="url(#${u}no)"/><ellipse cx="450" cy="590" rx="110" ry="60" fill="#fff" opacity=".55" transform="rotate(-18 450 590)"/>
 <g class="cnnos" data-i="0" style="transform-origin:430px 800px"><ellipse cx="430" cy="800" rx="62" ry="40" fill="#3a0508"/></g><g class="cnnos" data-i="1" style="transform-origin:650px 800px"><ellipse cx="650" cy="800" rx="62" ry="40" fill="#3a0508"/></g></g>
 <path d="M380 1120Q540 1210 700 1120" stroke="#5a3420" stroke-width="16" fill="none" stroke-linecap="round"/>
 <rect x="-300" y="-300" width="1680" height="1630" fill="url(#${u}px)"/><rect x="-300" y="1320" width="1680" height="12" fill="#000" opacity=".5"/>`;
 // sparkle dust floating in the projected light
 for(let i=0;i<24;i++)s+=`<circle class="cnmo" data-i="${i}" r="${2+R(i+60)*3}" fill="#fff6e0" opacity=".7"/>`;
 return s};
window.CNBACK=(k)=>{const sk={kid:'#c68a5e',you:'#f3d2bb',gdad:'#f0c7a2'}[k];
 let hd='';
 if(k=='kid')hd=`<circle r="92" fill="#1a1210"/>${[...Array(16)].map((_,j)=>`<circle cx="${Math.cos(j/16*6.28)*80}" cy="${Math.sin(j/16*6.28)*80}" r="26" fill="#1a1210"/>`).join('')}<path d="M-96 20Q0 40 96 20" stroke="#181818" stroke-width="10" fill="none"/>`;
 if(k=='you')hd=`<circle r="90" fill="#b5532a"/><path d="M-60 -40Q0 -70 60 -40" stroke="#d36a3a" stroke-width="10" fill="none" opacity=".7"/><rect x="-14" y="56" width="28" height="22" rx="8" fill="#ffd23f"/><path class="cnpony" d="M0 70Q-14 160 10 250" stroke="#b5532a" stroke-width="46" fill="none" stroke-linecap="round"/>`;
 if(k=='gdad')hd=`<circle r="88" fill="${sk}"/><ellipse cx="-20" cy="-40" rx="40" ry="22" fill="#ff8a8a" opacity=".55"/><path d="M-86 20Q0 70 86 20" stroke="#efeae4" stroke-width="30" fill="none" stroke-linecap="round"/>`;
 const top={kid:'#f2c230',you:'#2f6b4f',gdad:'#7a5236'}[k];
 return `<g><path d="M-110 120Q-120 0 -70 -40H70Q120 0 110 120Z" fill="${top}"/><rect x="-28" y="-120" width="56" height="90" fill="${sk}"/>
 <ellipse cx="-90" cy="-150" rx="16" ry="24" fill="${sk}"/><ellipse cx="90" cy="-150" rx="16" ry="24" fill="${sk}"/><g transform="translate(0 -170) scale(1 .9)">${hd}</g></g>`};
window.CNDECK=()=>{let s=`<svg viewBox="0 0 1480 2320" width="1480" height="2320" xmlns="http://www.w3.org/2000/svg"><defs><radialGradient id="cndv" cx="50%" cy="45%" r="70%"><stop offset="0" stop-color="#c0263c"/><stop offset="1" stop-color="#5a0a1c"/></radialGradient></defs>
 <rect width="1480" height="2320" fill="url(#cndv)"/>`;
 for(let i=0;i<9;i++)s+=`<path d="M${i*180} 0V2320" stroke="#7a1222" stroke-width="6" opacity=".5"/>`;
 for(let i=0;i<14;i++)s+=`<path d="M0 ${i*180}H1480" stroke="#7a1222" stroke-width="4" opacity=".35"/>`;
 s+=`<g transform="translate(1160 560) rotate(18)"><path d="M-150 -240H150L118 220H-118Z" fill="#fff"/>${[-100,-40,20,80].map(x=>`<path d="M${x} -240L${x*.8} 220" stroke="#d8312c" stroke-width="34"/>`).join('')}<rect x="-156" y="-268" width="312" height="44" rx="14" fill="#ffd23f"/></g>`;
 for(let i=0;i<34;i++)s+=`<circle cx="${980+R(i)*420}" cy="${300+R(i+4)*700}" r="${20+R(i+2)*12}" fill="#fff3c4"/>`;
 s+=`<g transform="translate(260 1900) rotate(-14)"><rect x="-200" y="-70" width="400" height="140" rx="20" fill="#181818"/><rect x="-176" y="-50" width="160" height="100" rx="14" fill="#3fd0ff" opacity=".85"/><rect x="16" y="-50" width="160" height="100" rx="14" fill="#ff4d6d" opacity=".85"/></g>
 <g transform="translate(1180 1980) rotate(10)"><rect x="-200" y="-90" width="400" height="180" rx="14" fill="#f4efe6"/><path d="M90 -90V90" stroke="#c9b9a0" stroke-width="6" stroke-dasharray="14 12"/><text x="-170" y="-30" style="font:900 40px 'Inter Display'" fill="#9e1b2e">PLAZA</text><text x="-170" y="30" style="font:800 30px Inter" fill="#333">CHRISTMAS EVE</text><text x="-170" y="72" style="font:800 30px Inter" fill="#333">ROW A · 1-3</text></g></svg>`;
 return s};
})();
