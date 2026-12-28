// ---------- djkit.js (2026-12-28 08:00 REMINDER OF THE DAY 'You were in charge of the music for New Year's Eve. You forgot. So now... your five-year-old's the DJ.') ----------
// DJROOM(u,{ok}) = YOUR LIVING ROOM AS A NEW YEAR'S EVE DISCO (world 1080x1920): coral->magenta stripes | ok violet->magenta with sweeping beams; two arched night windows onto a
//   twinkling city skyline with falling snow (.djsn), HAPPY 2027 foil bunting (.djbn), DISCO BALL at 800,330 (.djball turning tiles + .djdots light dots sweeping the walls),
//   2 speaker stacks with pulsing cones (.djcone), parquet floor + rug.
// DJBOOTH({ok}) = homemade CARDBOARD DJ BOOTH (x 270..810, top y 930): painted 'DJ POPPY' + duck, LED strip with a live play counter (.djled), left turntable with a RUBBER DUCK
//   riding the record (.djplat), right one a toy record player | ok a speaker + phone with '2027 PLAYLIST'.
// DJKID({ok}) = POPPY (5, reusable kid): yellow DUCK ONESIE with a beaked hood + giant pink headphones; one hand scratching, one in the air (.djhand) | ok ASLEEP on the booth, Zzz (.djz).
//   origin = the booth top line (y 0), scale ~.95.
// DJPAL(o) = a full-height grown-up in party clothes on TBPAL: o {..TBPAL, wing:1 (duck-dance elbows .djwl/.djwr), afro|crop hair colour, legs colour, tie, sequin}
(function(){const K='#1b1a3a',ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const R=i=>{const x=Math.sin(i*91.7+47.3)*43758.5453;return x-Math.floor(x)};
const FC=['#ffd23f','#3ee6d0','#ffffff','#ff7ab8','#7dff8a'];
window.DJROOM=(u,o={})=>{const ok=!!o.ok,a=ok?'#3a1a8a':'#ff7a5a',b=ok?'#d0208a':'#f02d86';
 let g=`<defs><linearGradient id="${u}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient>
 <linearGradient id="${u}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c1440"/><stop offset="1" stop-color="#3a3a9a"/></linearGradient>
 <radialGradient id="${u}b" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#b9c4e4"/><stop offset="1" stop-color="#5a6296"/></radialGradient>
 <linearGradient id="${u}f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${ok?'#6a3a7a':'#c9854a'}"/><stop offset="1" stop-color="${ok?'#2a1248':'#8a4e24'}"/></linearGradient></defs>
 <rect x="-300" y="-300" width="1680" height="1700" fill="url(#${u}w)"/>${[...Array(14)].map((_,i)=>`<rect x="${-300+i*120}" y="-300" width="60" height="1700" fill="#fff" opacity=".07"/>`).join('')}`;
 // arched windows
 [[60,300],[780,300]].forEach(([x,w],k)=>{const cx=x+w/2;g+=`<clipPath id="${u}c${k}"><path d="M${x} 900V560Q${x} 430 ${cx} 430Q${x+w} 430 ${x+w} 560V900Z"/></clipPath><g clip-path="url(#${u}c${k})"><rect x="${x}" y="420" width="${w}" height="490" fill="url(#${u}s)"/>
  ${k?'':`<circle cx="${x+80}" cy="520" r="30" fill="#fff4cf"/>`}${[0,1,2,3,4].map(i=>{const h=120+R(i+k*7)*200,bx=x+i*64-6;return `<rect x="${bx}" y="${900-h}" width="58" height="${h}" fill="#141a4a"/>${[...Array(10)].map((_,j)=>`<rect class="djwn" data-i="${i*10+j+k*50}" x="${bx+8+(j%2)*24}" y="${900-h+14+((j/2)|0)*34}" width="16" height="18" fill="#ffd27a"/>`).join('')}`}).join('')}
  <g class="djsn">${[...Array(14)].map((_,i)=>`<circle data-i="${i+k*14}" data-x="${x+R(i+k*20)*w}" r="${3+R(i)*4}" fill="#fff"/>`).join('')}</g></g>
  <path d="M${x} 906V560Q${x} 430 ${cx} 430Q${x+w} 430 ${x+w} 560V906Z" fill="none" stroke="#fff3e2" stroke-width="20"/>${ln(`M${cx} 436V900M${x} 640H${x+w}`,'#fff3e2',9)}<rect x="${x-24}" y="898" width="${w+48}" height="26" rx="8" fill="#fff3e2"/>`});
 // foil bunting HAPPY 2027
 g+=`<g class="djbn">${ln('M-40 250Q540 420 1120 250','#fff3e2',4)}${'HAPPY 2027'.split('').map((c,i)=>{if(c==' ')return '';const x=132+i*66,y=262+Math.sin((x+40)/1160*Math.PI)*82;return `<g class="djbl" data-i="${i}" style="transform-origin:${x}px ${y}px"><path d="M${x-28} ${y-4}H${x+28}V${y+62}L${x} ${y+82}L${x-28} ${y+62}Z" fill="${FC[i%5]}"/><text x="${x}" y="${y+56}" text-anchor="middle" font-family="Anton,'Inter Display'" font-size="46" fill="#3a0f4a">${c}</text></g>`}).join('')}</g>`;
 // speakers
 g+=[[70,170],[840,170]].map(([x,w],k)=>`<g><rect x="${x}" y="800" width="${w}" height="500" rx="16" fill="#1c1430"/><rect x="${x+8}" y="808" width="${w-16}" height="484" rx="12" fill="none" stroke="#4a3a6a" stroke-width="5"/>${[[890,48],[1040,66],[1200,66]].map(([y,r],i)=>`<g class="djcone" data-i="${i+k}" style="transform-origin:${x+w/2}px ${y}px"><circle cx="${x+w/2}" cy="${y}" r="${r}" fill="#3a2c58"/><circle cx="${x+w/2}" cy="${y}" r="${r*.62}" fill="#5a4a80"/><circle cx="${x+w/2}" cy="${y}" r="${r*.26}" fill="#1c1430"/></g>`).join('')}</g>`).join('');
 // floor + rug
 g+=`<rect x="-300" y="1290" width="1680" height="1000" fill="url(#${u}f)"/><rect x="-300" y="1276" width="1680" height="22" fill="#fff3e2"/>${[...Array(18)].map((_,i)=>ln(`M${-100+i*76} 1298L${-1100+i*195} 2200`,ok?'#4a2262':'#a0622e',4,'opacity=".7"')).join('')}<ellipse cx="540" cy="1640" rx="620" ry="190" fill="${ok?'#ffd23f':'#2ec9b8'}" opacity=".9"/><ellipse cx="540" cy="1640" rx="540" ry="150" fill="none" stroke="#fff" stroke-width="12" stroke-dasharray="4 40" stroke-linecap="round"/>`;
 return g};
window.DJLIGHT=(u,o={})=>{const ok=!!o.ok;return `${ok?`<g class="djbeams" style="mix-blend-mode:screen">${[['#ff4fd0',200],['#3ee6ff',470],['#ffe14d',740],['#7dff8a',960]].map(([c,x],i)=>`<path class="djbm" data-i="${i}" style="transform-origin:${x}px -40px" d="M${x-14} -40L${x-190} 1500H${x+190}L${x+14} -40Z" fill="${c}" opacity=".22"/>`).join('')}</g>`:''}
 <g class="djdots">${[...Array(34)].map((_,i)=>`<ellipse data-i="${i}" rx="${15+R(i)*12}" ry="${11+R(i)*8}" fill="${ok?FC[i%5]:'#fff7d8'}" opacity=".32"/>`).join('')}</g>
 <g transform="translate(850 ${o.by||300})">${ln('M0 -600V-70','#fff3e2',6)}<circle r="72" fill="#c9d2ee"/><clipPath id="${u}dc"><circle r="72"/></clipPath><g clip-path="url(#${u}dc)" class="djball">${[...Array(9)].map((_,r)=>[...Array(14)].map((_,c)=>`<rect data-c="${c}" data-r="${r}" y="${-72+r*16}" width="14" height="14" fill="#fff"/>`).join('')).join('')}</g><circle r="72" fill="none" stroke="#fff" stroke-width="4"/></g>`};
window.DJBOOTH=(o={})=>{const ok=!!o.ok;
 const plat=(x,duck)=>`<g transform="translate(${x} 910)"><rect x="-104" y="-14" width="208" height="42" rx="10" fill="#241a3c"/><ellipse cx="0" cy="-16" rx="90" ry="24" fill="#0f0b1c"/><ellipse cx="0" cy="-16" rx="60" ry="15" fill="none" stroke="#4a3e6a" stroke-width="3"/><ellipse cx="0" cy="-16" rx="26" ry="8" fill="#ff4fa3"/>${duck?`<g class="djplat"><g transform="translate(0 -44) scale(.82)">${TBDUCK()}</g></g>`:ok?'':ln('M80 -50L60 -30L30 -18','#d8dcec',7)}</g>`;
 return `<g><path d="M262 930H818L834 1330H246Z" fill="#d9a066"/><path d="M262 930H818L820 962H260Z" fill="#b97f48"/><path d="M262 962L246 1330M818 962L834 1330" stroke="#b97f48" stroke-width="8"/>
 <rect x="236" y="916" width="608" height="28" rx="8" fill="#f3d3a0"/>
 <rect x="372" y="966" width="336" height="60" rx="12" fill="#120c22"/><text class="djled" x="540" y="1009" text-anchor="middle" font-family="JetBrains Mono,monospace" font-weight="800" font-size="37" fill="${ok?'#7dff8a':'#ffd23f'}">DUCK SONG x41</text>
 <text x="540" y="1150" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="140" fill="#e0206e" transform="rotate(-3 540 1140)">DJ</text><text x="540" y="1262" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="124" fill="#2a4fd0" transform="rotate(2 540 1250)">Poppy</text>
 ${[[420,1100,'#ffd23f'],[664,1110,'#2ec9b8'],[640,1160,'#ff7a5a']].map(([x,y,c])=>`<path d="M${x} ${y-24}l7 15 16 2-12 11 3 16-14-8-14 8 3-16-12-11 16-2Z" fill="${c}"/>`).join('')}
 ${plat(350,!ok)}${ok?`<g transform="translate(742 910)"><rect x="-78" y="-120" width="156" height="126" rx="22" fill="#241a3c"/><circle class="djcone" data-i="0" style="transform-origin:0 -56px" cy="-56" r="44" fill="#ff4fa3"/><circle cy="-56" r="18" fill="#241a3c"/></g>`:plat(730,0)}</g>`};
const face=(cls)=>PJFACE('#1b1416','#f6d2b2','#b0483a');
window.DJKID=(o={})=>{const ok=!!o.ok,Y='#ffd23f',Yd='#eab51c',sk='#f6d2b2';
 const hood=(inner)=>`<g class="djhd"><path d="M-128 40Q-140 -120 0 -128Q140 -120 128 40Q120 120 0 126Q-120 120 -128 40Z" fill="${Y}"/><path d="M-26 -124Q-40 -170 -8 -160Q-6 -196 22 -164Q46 -170 26 -124Z" fill="${Y}"/>
  <path d="M-92 18Q-96 -74 0 -78Q96 -74 92 18Q90 98 0 102Q-90 98 -92 18Z" fill="${sk}"/><path d="M-90 -2Q-92 -78 0 -80Q92 -78 90 -2Q62 -34 22 -38Q-40 -36 -90 -2Z" fill="#1b1416"/>
  <path d="M-58 -82Q0 -118 58 -82Q40 -56 0 -54Q-40 -56 -58 -82Z" fill="#ff8a1f"/><circle cx="-54" cy="-104" r="13" fill="${K}"/><circle cx="54" cy="-104" r="13" fill="${K}"/><circle cx="-50" cy="-108" r="4" fill="#fff"/><circle cx="58" cy="-108" r="4" fill="#fff"/>
  <g transform="translate(0 14) scale(.92)">${inner}</g><circle cx="-62" cy="46" r="13" fill="#ff8a7a" opacity=".5"/><circle cx="62" cy="46" r="13" fill="#ff8a7a" opacity=".5"/>
  <path d="M-130 10Q-140 -152 0 -156Q140 -152 130 10" stroke="#ff4fa3" stroke-width="24" fill="none"/><rect x="-168" y="-34" width="58" height="104" rx="26" fill="#e0206e"/><rect x="110" y="-34" width="58" height="104" rx="26" fill="#e0206e"/><rect x="-158" y="-14" width="18" height="62" rx="9" fill="#ff9ac8"/><rect x="140" y="-14" width="18" height="62" rx="9" fill="#ff9ac8"/></g>`;
 if(ok){const sl=`${ln('M-52 -4Q-34 12 -16 -4M16 -4Q34 12 52 -4',K,8)}${ln('M-56 -36Q-34 -46 -14 -38M14 -38Q34 -46 56 -36','#1b1416',8)}<ellipse class="djmo" cx="4" cy="42" rx="13" ry="10" fill="#7a1420"/>`;
  return `<path d="M-150 0Q-160 -110 -40 -120H70Q170 -110 160 0Z" fill="${Y}"/><path d="M110 -90Q200 -110 176 -40" fill="${Yd}"/><g class="djslp"><g transform="translate(-16 -92) rotate(-74) scale(.88)">${hood(sl)}</g></g>
  ${ln('M-190 -14Q-60 -40 90 -14',Y,46)}<circle cx="104" cy="-14" r="24" fill="${sk}"/><g class="djdk">${TBDUCK()}</g>
  <g class="djz">${[0,1,2].map(i=>`<text data-i="${i}" font-family="Anton" font-size="${54+i*16}" fill="#fff">Z</text>`).join('')}</g>`}
 return `<path d="M-96 10Q-120 -150 -70 -206H70Q120 -150 96 10Z" fill="${Y}"/><path d="M-50 10Q-60 -120 0 -160Q60 -120 50 10Z" fill="#fff3c0"/>${[-110,-60].map(y=>`<circle cy="${y}" r="8" fill="#ff8a1f"/>`).join('')}
  <g class="djscr">${ln('M-80 -170Q-170 -120 -188 -50',Y,48)}<circle cx="-192" cy="-40" r="24" fill="${sk}"/></g>
  <g class="djhand" style="transform-origin:80px -170px">${ln('M80 -170Q170 -200 190 -310',Y,48)}<circle cx="192" cy="-330" r="26" fill="${sk}"/>${ln('M184 -346L178 -388M200 -346L212 -384',sk,14)}</g>
  <g class="djkhW" transform="translate(0 -300)">${hood(face())}</g>`};
window.DJPAL=(o={})=>{const c=o.shirt||'#0f8f6a',lg=o.legs||c;
 let up=PLPER(Object.assign({},o,{arms:o.wing?'none':o.arms})).replace('>80</text>','>2027</text>');if(o.sleeve)up=up.replace(/(<g class="tbsh">)(.*?)(<circle)/,(m,a,b,d)=>a+b.split(c).join(o.sleeve)+d);
 if(o.crop)up=up.replace('</g></g>','</g></g>')+`<g transform="translate(0 -360)"><path d="M-90 -6Q-104 -104 -20 -112Q100 -122 90 -6Q78 -56 40 -62Q-40 -52 -70 -56Q-84 -40 -90 -6Z" fill="${o.crop}"/></g>`;
 if(o.afro)up=`<circle cx="0" cy="-400" r="128" fill="${o.afro}"/><circle cx="-92" cy="-350" r="62" fill="${o.afro}"/><circle cx="92" cy="-350" r="62" fill="${o.afro}"/>`+up+`<g transform="translate(0 -360)"><path d="M-86 -4Q-96 -96 0 -100Q96 -96 86 -4Q60 -58 0 -60Q-60 -58 -86 -4Z" fill="${o.afro}"/><circle cx="-86" cy="42" r="13" fill="#ffd23f"/><circle cx="86" cy="42" r="13" fill="#ffd23f"/></g>`;
 if(o.sequin)up+=`<g class="djsq">${[...Array(26)].map((_,i)=>`<circle data-i="${i}" cx="${-92+(i%6)*37+((i/6)|0)%2*14}" cy="${-190+((i/6)|0)*42}" r="7" fill="#d8fff0"/>`).join('')}</g>`;
 if(o.tie)up+=`<path d="M-44 -262L0 -240L44 -262V-214L0 -236L-44 -214Z" fill="${o.tie}"/>`;
 if(o.party)up+=`<g transform="translate(${o.partyX||0} ${o.partyY||-452}) rotate(${o.partyR||0})"><path d="M-46 0L0 -130L46 0Z" fill="${o.party}"/><path d="M-30 -42H30M-17 -82H17" stroke="#fff" stroke-width="10"/><circle cy="-134" r="17" fill="#fff"/></g>`;
 const low=o.skirt?`<path d="M-118 -10H118L190 330H-190Z" fill="${c}"/>${ln('M-60 40L-90 320M0 40V320M60 40L90 320','#0a5a44',6,'opacity=".5"')}`:`<path d="M-112 -10H112L108 560H20L0 120L-20 560H-108Z" fill="${lg}"/>`;
 if(o.wing){const W=(k)=>`<g class="djw${k<0?'l':'r'}" style="transform-origin:${k*104}px -214px">${ln(`M${k*104} -214L${k*212} -176L${k*112} -120`,c,46)}<circle cx="${k*104}" cy="-124" r="24" fill="${o.sk}"/></g>`;up+=W(-1)+W(1)}
 return low+up};
})();
