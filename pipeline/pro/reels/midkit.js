// MIDKIT (2026-12-24 22:00 REMINDER FOR TOMORROW 'Forget to put the turkey in tomorrow, and Christmas lunch... is at midnight.'): drawings for reel.html kind `midlunch`
// and theme `crown` (plum caption strips + gold paper-crown stamp/cover).
// MLROOM(u) = MUSTARD CHRISTMAS DINING ROOM (world 1080x1920): mustard wallpaper with plum diamonds, a big window on the left (x 110..430, y 330..860) whose sky
//   cross-fades DAY (.mlday: blue sky, sun, snowy roofs) -> NIGHT (.mlnig opacity: navy sky, moon, stars, lit windows across the road), falling snow (.mlsn),
//   a plum sideboard with a lamp (.mllamp glow follows the night), a gold-framed fir painting, a WALL CLOCK at (830,470) whose hands are .mlhh/.mlmh
//   (rotate around 830,470), a holly garland across the top with blinking bulbs (.mlbl). Floor y >= 1010.
// MLP(o) = a person SEATED behind the table: origin = table-top line (0,0), shoulders y -240, head centre y -330 (r 74). o {sk,hr,style:'pixie'|'bun'|'kid',top,crown,cls}.
//   Poses (.md data-m, HMOOD on the person's class): wake (upright, eyes open) | groggy (upright, half-closed eyes, lifts head) | sleep (slumped, head on folded
//   arms on the table, eyes shut, floating Z's .mlz) | cheer (arms up, big grin).
// MLYOU(o) = YOU standing at the end of the table in a teal snowflake jumper, black high ponytail + fringe, oven gloves, holding a platter with a golden turkey (o.turkey)
//   Origin = floor (0,0), head 0,-640. Moods on '.mlY': proud (grin, steam .mlst) | cheese (thumbs up, no turkey).
// MLTABLE(o) = front layer: cream cloth with a plum runner (top y 1170, drape to 1700), plates (o.food 0 empty / 1 served), crackers, 3 candles (.mlcd: scaleY = burn), .mlfl flames.
// MLBIRD = roast turkey on a platter (origin = platter centre), reused by MLYOU + MLTABLE.
(function(){const K='#2a1626',ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
 const g=(m,c)=>`<g class="md" data-m="${m}">${c}</g>`;
 const crown=(c,w=160)=>`<path d="M${-w/2} 0L${-w/2} -46L${-w/4} -18L0 -56L${w/4} -18L${w/2} -46L${w/2} 0Z" fill="${c}"/><path d="M${-w/2} -2H${w/2}" stroke="#000" stroke-opacity=".14" stroke-width="8"/>`;
 window.MLBIRD=(s=1)=>`<g transform="scale(${s})"><ellipse cx="0" cy="10" rx="200" ry="44" fill="#000" opacity=".18"/><ellipse rx="190" ry="42" fill="#fff" stroke="#d8cfc4" stroke-width="5"/><ellipse rx="150" ry="28" fill="#f4eee6"/>
  <ellipse cx="0" cy="-58" rx="140" ry="80" fill="#c97b2e"/><ellipse cx="-30" cy="-88" rx="74" ry="30" fill="#e8a858" opacity=".85"/><ellipse cx="40" cy="-100" rx="22" ry="9" fill="#fff3c8" opacity=".7"/>
  ${[-1,1].map(d=>`<g transform="translate(${d*116} -38) rotate(${d*-28})"><ellipse rx="38" ry="58" fill="#b56a24"/><rect x="-9" y="-92" width="18" height="42" rx="8" fill="#fff8e8"/><circle cx="-9" cy="-92" r="10" fill="#fff8e8"/><circle cx="9" cy="-92" r="10" fill="#fff8e8"/></g>`).join('')}
  ${[[-150,8],[150,10],[-96,26],[96,26],[0,30]].map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="13" fill="${i%2?'#2e8a4a':'#d8243a'}"/>`).join('')}<path d="M-20 -140Q-10 -160 6 -146Q18 -164 30 -144" stroke="#2e8a4a" stroke-width="8" fill="none"/></g>`;
 window.MLROOM=(u)=>{const dia=[...Array(9)].map((_,r)=>[...Array(10)].map((_,c)=>`<path transform="translate(${-260+c*160+(r%2)*80} ${-120+r*130})" d="M0 -22L14 0L0 22L-14 0Z" fill="#7a2a5a" opacity=".22"/>`).join('')).join('');
  const roofs=`<path d="M110 700L170 640L240 690L300 630L360 680L430 650V860H110Z" fill="#5a4a6a"/><path d="M110 700L170 640L240 690L300 630L360 680L430 650" stroke="#fff" stroke-width="12" fill="none"/>`;
  const wins=[[150,730],[200,760],[280,720],[330,770],[390,735]].map(([x,y],i)=>`<rect class="mlwn" data-i="${i}" x="${x}" y="${y}" width="26" height="30" fill="#ffd25a"/>`).join('');
  const bulbs=[...Array(16)].map((_,i)=>`<circle class="mlbl" data-i="${i}" cx="${-30+i*75}" cy="${300+Math.sin(i/15*Math.PI)*46+14}" r="12" fill="${['#ffd25a','#ff4d5e','#7fe0ff','#9cff7a'][i%4]}"/>`).join('');
  return `<defs><linearGradient id="${u}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f0bd3e"/><stop offset="1" stop-color="#dc9f26"/></linearGradient>
   <linearGradient id="${u}d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7cc4f2"/><stop offset="1" stop-color="#dff2ff"/></linearGradient>
   <linearGradient id="${u}n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1440"/><stop offset="1" stop-color="#2a2a6a"/></linearGradient>
   <radialGradient id="${u}l" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff0b0" stop-opacity=".75"/><stop offset="1" stop-color="#fff0b0" stop-opacity="0"/></radialGradient>
   <clipPath id="${u}c"><rect x="122" y="342" width="296" height="506"/></clipPath></defs>
  <rect x="-900" y="-700" width="2900" height="2700" fill="url(#${u}w)"/>${dia}
  <rect class="mldim" x="-900" y="-700" width="2900" height="1710" fill="#1a0c40" opacity="0"/>
  <rect x="-900" y="1010" width="2900" height="1200" fill="#5a2340"/>${[...Array(30)].map((_,i)=>`<rect x="${-900+i*100}" y="1010" width="6" height="1200" fill="#4a1a34"/>`).join('')}<rect x="-900" y="996" width="2900" height="18" fill="#fff4dc"/>
  <g clip-path="url(#${u}c)"><rect x="122" y="342" width="296" height="506" fill="url(#${u}d)"/><circle cx="350" cy="430" r="36" fill="#fff6c0"/>
   <g class="mlnig" opacity="0"><rect x="122" y="342" width="296" height="506" fill="url(#${u}n)"/>${[...Array(14)].map((_,i)=>`<circle cx="${135+((i*67)%270)}" cy="${360+((i*41)%240)}" r="${2+(i%3)}" fill="#fff"/>`).join('')}<circle cx="340" cy="430" r="30" fill="#fffbe0"/><circle cx="352" cy="422" r="26" fill="#2a2a6a" opacity=".0"/></g>
   ${roofs}<g class="mlwg" opacity="0">${wins}</g>
   <g class="mlsn" fill="#fff">${[...Array(18)].map((_,i)=>`<circle data-i="${i}" r="${3+(i*7%4)}"/>`).join('')}</g></g>
  <path fill-rule="evenodd" d="M108 328H432V862H108ZM122 342V588H263V342ZM277 342V588H418V342ZM122 602V848H263V602ZM277 602V848H418V602Z" fill="#fff4dc"/>
  <rect x="92" y="858" width="356" height="26" rx="6" fill="#fff4dc"/><path d="M96 330Q60 600 120 900L60 900Q20 600 70 330Z" fill="#7a2a5a"/><path d="M444 330Q480 600 420 900L480 900Q520 600 470 330Z" fill="#7a2a5a"/>
  <g transform="translate(600 560)"><rect x="-110" y="-130" width="220" height="200" fill="#c8962a"/><rect x="-92" y="-112" width="184" height="164" fill="#1f4a3a"/><path d="M-60 40L0 -80L60 40Z" fill="#2f7a52"/><path d="M-40 40L0 -40L40 40Z" fill="#3f9a62"/><circle cx="50" cy="-70" r="14" fill="#fff6c0"/></g>
  <g transform="translate(830 470)"><circle r="92" fill="#fff4dc" stroke="#7a2a5a" stroke-width="14"/>${[...Array(12)].map((_,i)=>`<rect x="-4" y="-78" width="8" height="${i%3?12:22}" fill="#7a2a5a" transform="rotate(${i*30})"/>`).join('')}
   <g class="mlhh">${ln('M0 8V-46',K,12)}</g><g class="mlmh">${ln('M0 10V-66',K,7)}</g><circle r="10" fill="#d8243a"/></g>
  <g transform="translate(560 920)"><rect x="-260" y="0" width="520" height="90" rx="10" fill="#7a2a5a"/><rect x="-240" y="20" width="230" height="56" rx="6" fill="#8e3a6c"/><rect x="10" y="20" width="230" height="56" rx="6" fill="#8e3a6c"/>
   <g transform="translate(-170 0)"><rect x="-10" y="-90" width="20" height="90" fill="#c8962a"/><path d="M-60 -90L60 -90L40 -160H-40Z" fill="#fff0c8"/><ellipse class="mllamp" cx="0" cy="-120" rx="190" ry="170" fill="url(#${u}l)" opacity="0"/></g>
   <g transform="translate(150 0)"><path d="M-40 0Q-50 -60 0 -70Q50 -60 40 0Z" fill="#d8243a"/><path d="M0 -70Q-6 -100 10 -110" stroke="#2f7a52" stroke-width="8" fill="none"/></g></g>
  <path d="M-200 300Q540 400 1280 300" stroke="#2f7a52" stroke-width="38" fill="none" stroke-linecap="round"/><path d="M-200 300Q540 400 1280 300" stroke="#3f9a62" stroke-width="14" stroke-dasharray="6 26" fill="none"/>${bulbs}`};
 const hair=(o)=>{const h=o.hr;if(o.style=='pixie')return {back:'',front:`<path d="M-78 -10Q-86 -96 0 -98Q80 -100 82 -20Q60 -60 20 -66Q-20 -50 -60 -60Q-74 -40 -78 -10Z" fill="${h}"/>`};
  if(o.style=='bun')return {back:`<circle cx="0" cy="-104" r="40" fill="${h}"/>`,front:`<path d="M-80 0Q-84 -90 0 -94Q84 -90 80 0Q70 -60 0 -66Q-70 -60 -80 0Z" fill="${h}"/>${[...Array(5)].map((_,i)=>`<path d="M${-60+i*30} -70q10 10 20 0" stroke="#fff" stroke-opacity=".35" stroke-width="5" fill="none"/>`).join('')}`};
  return {back:'',front:`<path d="M-78 -6Q-84 -92 0 -94Q84 -92 78 -6Q64 -44 30 -56L40 -30Q0 -60 -30 -50Q-60 -40 -78 -6Z" fill="${h}"/>`}};
 const eyes=(st,sk)=>st=='open'?[-30,30].map(x=>`<g class="vey" style="transform-origin:${x}px -4px"><ellipse cx="${x}" cy="-4" rx="17" ry="19" fill="#fff"/><circle cx="${x}" cy="-2" r="9" fill="${K}"/><circle cx="${x+3}" cy="-6" r="3" fill="#fff"/></g>`).join('')
  :st=='half'?[-30,30].map(x=>`<ellipse cx="${x}" cy="-2" rx="17" ry="11" fill="#fff"/><circle cx="${x}" cy="0" r="8" fill="${K}"/><path d="M${x-20} -6Q${x} -16 ${x+20} -6V-14H${x-20}Z" fill="${sk}"/>${ln(`M${x-20} -6Q${x} -12 ${x+20} -6`,K,5)}`).join('')
  :st=='happy'?ln('M-46 0Q-30 -20 -14 0M14 0Q30 -20 46 0',K,8):ln('M-46 -2Q-30 10 -14 -2M14 -2Q30 10 46 -2',K,7);
 const Z=`<g class="mlz">${[0,1,2].map(i=>`<text data-i="${i}" x="${60+i*26}" y="${-100-i*40}" font-family="Inter" font-weight="900" font-size="${34+i*10}" fill="#fff" stroke="#2a1626" stroke-width="3" paint-order="stroke">Z</text>`).join('')}</g>`;
 const head=(o,st,mouth)=>{const H=hair(o),sk=o.sk;return `${H.back}<path d="M-76 -10Q-78 -88 0 -90Q78 -88 76 -10Q78 80 0 86Q-78 80 -76 -10Z" fill="${sk}"/><circle cx="-76" cy="8" r="14" fill="${sk}"/><circle cx="76" cy="8" r="14" fill="${sk}"/>
   ${o.glasses?`<circle cx="-30" cy="-4" r="26" fill="none" stroke="#7a2a5a" stroke-width="5"/><circle cx="30" cy="-4" r="26" fill="none" stroke="#7a2a5a" stroke-width="5"/>`:''}
   ${eyes(st,sk)}${o.fr?`<g fill="#c86a3a" opacity=".6">${[[-40,24],[-28,30],[28,30],[40,24]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="3.5"/>`).join('')}</g>`:''}<circle cx="-46" cy="30" r="11" fill="#ff7a8a" opacity=".35"/><circle cx="46" cy="30" r="11" fill="#ff7a8a" opacity=".35"/>
   ${mouth=='o'?`<ellipse cx="0" cy="42" rx="10" ry="12" fill="#7a1420"/>`:mouth=='grin'?`<path d="M-34 30Q0 76 34 30Z" fill="#7a1420"/><path d="M-30 32H30L26 42H-26Z" fill="#fff"/>`:mouth=='yawn'?`<ellipse cx="0" cy="44" rx="18" ry="24" fill="#7a1420"/>`:ln('M-18 40Q0 50 18 40','#8a2a20',7)}
   ${ln('M-8 10Q0 20 8 10','#000',6,'opacity=".22"')}${H.front}<g transform="translate(0 -${o.style=='bun'?118:86}) rotate(${o.ctilt||0})">${crown(o.crown||'#ffd23f',150)}</g>`};
 window.MLP=(o={})=>{const sk=o.sk,tp=o.top,kd=o.style=='kid',S=kd?.82:1;
  const torso=`<path d="M-128 0Q-140 -220 -60 -244H60Q140 -220 128 0Z" fill="${tp}"/><path d="M-44 -244Q0 -214 44 -244" stroke="#000" stroke-opacity=".15" stroke-width="12" fill="none"/>${o.pat||''}`;
  const wake=g('wake',`${torso}${ln('M-118 -200Q-160 -90 -96 -20',tp,40)}${ln('M118 -200Q160 -90 96 -20',tp,40)}<circle cx="-92" cy="-16" r="22" fill="${sk}"/><circle cx="92" cy="-16" r="22" fill="${sk}"/><g class="mlh" transform="translate(0 -330)">${head(o,'open','flat')}</g>`)
   +g('groggy',`${torso}${ln('M-118 -200Q-170 -110 -110 -24',tp,40)}${ln('M118 -200Q150 -250 70 -300',tp,40)}<circle cx="-104" cy="-20" r="22" fill="${sk}"/><g class="mlh" transform="translate(0 -320) rotate(-8)">${head(o,'half','yawn')}</g><circle cx="58" cy="-306" r="22" fill="${sk}"/>`)
   +g('sleep',`<path d="M-128 0Q-140 -150 -60 -170H60Q140 -150 128 0Z" fill="${tp}"/><rect x="-150" y="-60" width="300" height="70" rx="34" fill="${tp}"/><circle cx="-130" cy="-24" r="22" fill="${sk}"/><circle cx="130" cy="-24" r="22" fill="${sk}"/>
     <g class="mlh" transform="translate(-10 -120) rotate(${o.stilt||14})">${head(Object.assign({},o,{ctilt:-22}),'shut','o')}</g>${Z}`)
   +g('cheer',`${torso}${ln('M-118 -200Q-200 -280 -190 -400',tp,40)}${ln('M118 -200Q200 -280 190 -400',tp,40)}<circle cx="-190" cy="-412" r="23" fill="${sk}"/><circle cx="190" cy="-412" r="23" fill="${sk}"/><g class="mlh" transform="translate(0 -330)">${head(o,'happy','grin')}</g>`);
  return `<g class="mlS" transform="scale(${S})">${wake}</g>`};
 window.MLYOU=(o={})=>{const sk='#e9b48c',hr='#16121c',jm='#127a7a';
  const flakes=[...Array(6)].map((_,i)=>`<g transform="translate(${-90+i*36} -380)">${ln('M0 -10V10M-9 -5L9 5M-9 5L9 -5','#fff',3)}</g>`).join('');
  const H=`<g class="vhd" transform="translate(0 -640)"><path d="M10 -90Q120 -130 130 -40Q140 60 100 140Q120 40 80 -20Z" class="mlpt" fill="${hr}"/><path d="M-76 -10Q-78 -88 0 -90Q78 -88 76 -10Q78 80 0 86Q-78 80 -76 -10Z" fill="${sk}"/><circle cx="-76" cy="8" r="14" fill="${sk}"/><circle cx="76" cy="8" r="14" fill="${sk}"/>
   ${g('proud',`${eyes('happy',sk)}<path d="M-34 30Q0 76 34 30Z" fill="#7a1420"/><path d="M-30 32H30L26 42H-26Z" fill="#fff"/>`)}${g('cheese',`${eyes('open',sk)}<path d="M-34 30Q0 70 34 30Z" fill="#7a1420"/>`)}
   <circle cx="-46" cy="30" r="11" fill="#ff7a8a" opacity=".4"/><circle cx="46" cy="30" r="11" fill="#ff7a8a" opacity=".4"/><path d="M-80 -6Q-86 -94 0 -96Q80 -96 80 -10Q40 -70 -10 -50Q-40 -30 -80 -6Z" fill="${hr}"/><path d="M-60 -40Q-20 -10 10 -40" stroke="${hr}" stroke-width="18" fill="none"/>
   <g transform="translate(0 -84)">${crown('#ff5a7a',150)}</g></g>`;
  const body=`<path d="M-140 -240Q-150 -500 -60 -530H60Q150 -500 140 -240Z" fill="${jm}"/>${flakes}<rect x="-140" y="-300" width="280" height="22" fill="#fff" opacity=".85"/><path d="M-44 -530Q0 -500 44 -530" stroke="#0b5a5a" stroke-width="14" fill="none"/><path d="M-100 -250L-110 0H110L100 -250Z" fill="#2a2a3a"/>`;
  const mitt=(x,y)=>`<path d="M${x-26} ${y-20}Q${x-30} ${y+24} ${x} ${y+26}Q${x+30} ${y+24} ${x+26} ${y-20}Z" fill="#d8243a"/><rect x="${x-28}" y="${y-30}" width="56" height="16" rx="6" fill="#fff"/>`;
  const arms=g('proud',`${ln('M-124 -480Q-200 -420 -150 -380',jm,44)}${ln('M124 -480Q190 -420 150 -380',jm,44)}<g class="mlT" transform="translate(0 -420)">${MLBIRD(.72)}<g class="mlst" opacity=".7">${[-40,10,50].map(x=>ln(`M${x} -90Q${x-14} -130 ${x} -170Q${x+14} -210 ${x} -250`,'#fff',9)).join('')}</g></g>${mitt(-150,-380)}${mitt(150,-380)}`)
   +g('cheese',`${ln('M-124 -480Q-180 -420 -130 -330',jm,44)}<circle cx="-126" cy="-322" r="25" fill="${sk}"/>${ln('M124 -480Q200 -520 210 -610',jm,44)}<g transform="translate(212 -626)"><rect x="-22" y="-18" width="44" height="40" rx="14" fill="${sk}"/><rect x="-10" y="-60" width="18" height="48" rx="9" fill="${sk}"/></g>`);
  return `<ellipse cx="0" cy="6" rx="160" ry="24" fill="#000" opacity=".22"/>${body}${H}${arms}`};
 window.MLTABLE=(o={})=>{const cand=(x,h,i)=>`<g class="mlcd" data-i="${i}" style="transform-origin:${x}px 1186px"><rect x="${x-13}" y="${1186-h}" width="26" height="${h}" rx="4" fill="#fff4dc"/><path d="M${x-13} ${1186-h+6}q6 14 0 26" stroke="#e8d8b8" stroke-width="5" fill="none"/></g><path class="mlfl" data-i="${i}" data-x="${x}" data-h="${h}" d="M0 -40Q14 -14 0 0Q-14 -14 0 -40Z" fill="#ffc24a" transform="translate(${x} ${1186-h})"/>`;
  const plate=(x,y,f)=>`<g transform="translate(${x} ${y})"><ellipse rx="66" ry="17" fill="#fff" stroke="#d8cfc4" stroke-width="3"/><ellipse rx="46" ry="11" fill="#f4eee6"/>${f?`<ellipse cx="-16" cy="-6" rx="18" ry="9" fill="#e8b04a"/><circle cx="12" cy="-6" r="9" fill="#5aa83a"/><circle cx="26" cy="-3" r="8" fill="#5aa83a"/><ellipse cx="0" cy="2" rx="18" ry="6" fill="#d8c09a"/>`:''}</g>`;
  return `<path d="M-120 1180Q540 1160 1200 1180L1260 1720H-180Z" fill="#fff4dc"/><path d="M380 1176H700L760 1720H320Z" fill="#7a2a5a"/><path d="M380 1176H700L704 1200H376Z" fill="#9a3a72"/>
   <path d="M-120 1180Q540 1160 1200 1180L1204 1206Q540 1188 -124 1206Z" fill="#efe2c8"/>${[...Array(12)].map((_,i)=>`<path d="M${-100+i*110} 1230V1720" stroke="#e8d8b8" stroke-width="4"/>`).join('')}
   ${plate(190,1236,o.food)}${plate(420,1250,o.food)}${plate(660,1250,o.food)}${plate(890,1236,o.food)}
   ${o.bird?`<g transform="translate(540 1232)">${MLBIRD(.82)}</g>`:''}
   ${cand(300,o.ch||120,0)}${o.bird?'':cand(540,(o.ch||120)+30,1)}${cand(780,o.ch||120,2)}
   <g transform="translate(120 1290) rotate(-10)"><rect x="-64" y="-13" width="128" height="26" rx="10" fill="#d8243a"/><rect x="-14" y="-15" width="28" height="30" fill="#ffd23f"/></g>
   <g transform="translate(960 1290) rotate(8)"><rect x="-64" y="-13" width="128" height="26" rx="10" fill="#2f8a6a"/><rect x="-14" y="-15" width="28" height="30" fill="#ffd23f"/></g>`};
})();
