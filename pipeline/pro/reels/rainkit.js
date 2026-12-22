// RAINKIT (2026-12-22 19:00 LIFE 'It rains all week. Your umbrella's at home. So Monday... a pizza box.')
// RNST(u,{ok}) A RAINY BUS STOP, morning: slate-blue sky with drifting clouds, a row of terraced shops with lit windows (bakery, launderette, '24/7'),
//   wet pavement with reflections, kerb + road, puddles with ripples `.rnrp`, a red BUS STOP flag on a pole with a timetable, a litter bin, a lamp post with
//   a halo; `ok` = slightly brighter sky with a gap of sun. Rain is a separate layer: RNRAIN(u,n) (streaks `.rnr`, animated by the kind).
// RNYOU(hat) YOU standing at the stop (deep-brown skin, short black curls, mustard jumper, navy coat open, jeans, white trainers), PJFACE moods in `.rnY`,
//   drips `.rndp`; `hat` 'pizza' (soggy pizza box) | 'lamp' (pleated lampshade with tassels) | 'colander' (steel colander, water jets `.rnjet` through the holes)
//   | 'dog' (round dog bed with a small grumpy terrier `.rndog`) | 'brolly' (big yellow umbrella, dry) | '' (nothing).
// RNLADY() a bystander under a navy polka-dot umbrella with a little dog-shaped wellies; `.rnL` PJFACE moods (she stares).
// RNCAR(col) a small hatchback driving past (`.rncar`) with a spray sheet `.rnspr`. Reuse: any rain / commute / waiting / bus / 'forgot it at home' story.
(function(){const K='#1d1a24';
const R=i=>{const x=Math.sin(i*91.7+3.1)*43758.5453;return x-Math.floor(x)};
window.RNST=(u,o={})=>{const ok=o.ok;
 let s=`<defs><linearGradient id="${u}sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${ok?'#6f8fb8':'#4d6385'}"/><stop offset="1" stop-color="${ok?'#c9d6e6':'#9fb0c8'}"/></linearGradient>
 <linearGradient id="${u}pv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f7c8f"/><stop offset="1" stop-color="#4a5566"/></linearGradient>
 <radialGradient id="${u}hl"><stop offset="0" stop-color="#ffe7a8" stop-opacity=".7"/><stop offset="1" stop-color="#ffe7a8" stop-opacity="0"/></radialGradient></defs>
 <rect width="1080" height="1920" fill="url(#${u}sk)"/>`;
 if(ok)s+=`<circle cx="860" cy="300" r="120" fill="#fff6d6" opacity=".55"/>`;
 // clouds
 for(let i=0;i<6;i++)s+=`<g class="rncl" data-i="${i}" opacity=".55"><ellipse cx="${R(i)*1080}" cy="${200+R(i+7)*200}" rx="${160+R(i+3)*120}" ry="${44+R(i+5)*24}" fill="#e4eaf2"/></g>`;
 // far roofs
 s+=`<path d="M0 520L80 470L160 520L260 450L360 520L440 480L560 520L640 455L760 520L860 470L960 520L1080 470V700H0Z" fill="#5d6e88"/>`;
 for(let i=0;i<9;i++)s+=`<rect x="${30+i*120}" y="${430+R(i)*40}" width="22" height="50" fill="#4b5b74"/>`;
 // shop terrace
 const shops=[['#b84a3a','BAKERY','#ffe3a0'],['#2f6f6a','LAUNDERETTE','#d9fff5'],['#d39a2c','24/7','#fff2c4'],['#6a4c8c','BOOKS','#ffe9d0']];
 shops.forEach((c,i)=>{const x=i*270;s+=`<rect x="${x}" y="560" width="270" height="560" fill="${['#c9b49a','#b9a48a','#d2c0a4','#c1ab90'][i]}"/>
  <rect x="${x+30}" y="600" width="90" height="120" fill="#33435c"/><rect x="${x+150}" y="600" width="90" height="120" fill="#ffd98a" opacity="${R(i)>.4?.9:.35}"/>
  <path d="M${x+30} 660H${x+120}M${x+75} 600V720M${x+150} 660H${x+240}M${x+195} 600V720" stroke="#efe6d6" stroke-width="6"/>
  <rect x="${x+10}" y="780" width="250" height="60" fill="${c[0]}"/><text x="${x+135}" y="822" text-anchor="middle" style="font:800 32px 'Inter Display'" fill="#fff" letter-spacing="2">${c[1]}</text>
  <path d="M${x+10} 840H${x+260}L${x+244} 880H${x+26}Z" fill="${c[0]}" opacity=".85"/>${[0,1,2,3,4,5].map(j=>`<path d="M${x+26+j*40} 880l20 0" stroke="#fff" stroke-width="8" opacity=".6"/>`).join('')}
  <rect x="${x+30}" y="900" width="210" height="200" fill="${c[2]}" opacity=".85"/><rect x="${x+30}" y="900" width="210" height="200" fill="none" stroke="#3a3a46" stroke-width="10"/>
  <g opacity=".55">${[0,1,2].map(j=>`<rect x="${x+50+j*64}" y="${1010-R(i*5+j)*60}" width="44" height="${40+R(i*5+j)*60}" rx="8" fill="${c[0]}"/>`).join('')}</g>`});
 // pavement + kerb + road
 s+=`<rect x="0" y="1110" width="1080" height="810" fill="url(#${u}pv)"/>`;
 for(let i=0;i<10;i++)s+=`<path d="M${i*120-40} 1110L${i*150-200} 1560" stroke="#5d6879" stroke-width="3" opacity=".7"/>`;
 // reflections of shop windows
 shops.forEach((c,i)=>s+=`<rect x="${i*270+40}" y="1130" width="190" height="${120+R(i)*60}" fill="${c[2]}" opacity=".16"/>`);
 s+=`<rect x="0" y="1560" width="1080" height="34" fill="#9aa4b2"/><rect x="0" y="1594" width="1080" height="326" fill="#353c48"/>
 <path d="M0 1760H1080" stroke="#e8e2c8" stroke-width="10" stroke-dasharray="90 70" opacity=".7"/>`;
 // puddles
 [[300,1440,150,26],[800,1500,120,20],[160,1690,180,28],[720,1700,210,30]].forEach((p,i)=>{s+=`<ellipse cx="${p[0]}" cy="${p[1]}" rx="${p[2]}" ry="${p[3]}" fill="#8ea0b8" opacity=".55"/>`;
  for(let j=0;j<3;j++)s+=`<ellipse class="rnrp" data-i="${i*3+j}" cx="${p[0]+(R(i*3+j)-.5)*p[2]}" cy="${p[1]+(R(i+j)-.5)*p[3]*.6}" rx="10" ry="3" fill="none" stroke="#dfe8f4" stroke-width="3"/>`});
 // lamp post left
 s+=`<rect x="92" y="520" width="18" height="1000" fill="#2b313c"/><path d="M101 520Q101 470 160 470" stroke="#2b313c" stroke-width="14" fill="none"/><path d="M140 470H200L190 500H150Z" fill="#2b313c"/>
  <ellipse cx="170" cy="540" rx="150" ry="120" fill="url(#${u}hl)"/><rect x="80" y="1500" width="42" height="24" rx="6" fill="#2b313c"/>`;
 // bus stop pole + flag + timetable (right)
 s+=`<g transform="translate(820 0)"><rect x="-10" y="760" width="20" height="780" fill="#c9ced6"/><rect x="-10" y="1520" width="20" height="30" fill="#8a909a"/>
  <rect x="-80" y="700" width="160" height="120" rx="12" fill="#d8312c"/><circle cy="740" r="30" fill="#fff"/><path d="M-16 728H16V752H-16Z" fill="#d8312c"/><circle cx="-8" cy="756" r="5" fill="#d8312c"/><circle cx="8" cy="756" r="5" fill="#d8312c"/>
  <text y="800" text-anchor="middle" style="font:900 26px 'Inter Display'" fill="#fff" letter-spacing="3">BUS STOP</text>
  <rect x="-60" y="860" width="120" height="160" rx="8" fill="#f4f1e8"/><rect x="-60" y="860" width="120" height="34" rx="8" fill="#1f3a6a"/><text y="886" text-anchor="middle" style="font:800 22px Inter" fill="#fff">14</text>
  ${[0,1,2,3,4].map(j=>`<rect x="-44" y="${910+j*20}" width="${60+R(j)*28}" height="8" rx="4" fill="#9aa3b1"/>`).join('')}</g>`;
 // bin
 s+=`<g transform="translate(980 1430)"><rect x="-38" y="-110" width="76" height="110" rx="10" fill="#2f5d3a"/><rect x="-44" y="-122" width="88" height="20" rx="8" fill="#244a2e"/></g>`;
 return s};
window.RNRAIN=(u,n=90)=>{let s='';for(let i=0;i<n;i++)s+=`<path class="rnr" data-i="${i}" d="M0 0L-10 ${48+R(i)*40}" stroke="#e9f1fb" stroke-width="${2+R(i+4)*2.4}" opacity="${.35+R(i+9)*.45}" stroke-linecap="round"/>`;return s};
const SK='#7a4a2e';
const HAT={
 pizza:()=>`<g transform="translate(0 -150) rotate(-4)"><path d="M-170 -10L-150 -70H150L170 -10Z" fill="#c8995a"/><rect x="-176" y="-14" width="352" height="34" rx="6" fill="#b5874b"/><path d="M-120 -40Q-60 -60 0 -44Q70 -64 120 -40" stroke="#8f6634" stroke-width="5" fill="none"/>
  <circle cx="-40" cy="-46" r="20" fill="#d8312c"/><text x="40" y="-36" text-anchor="middle" style="font:900 22px 'Inter Display'" fill="#d8312c">PIZZA</text><path d="M-176 20Q-160 60 -150 20M150 20Q160 70 176 20" stroke="#b5874b" stroke-width="12" fill="none" stroke-linecap="round"/>
  <path d="M-30 20Q-20 80 -10 20" fill="#b5874b"/></g>`,
 lamp:()=>`<g transform="translate(0 -170)"><path d="M-80 -80H80L150 70H-150Z" fill="#f2b8c6"/>${[-6,-4,-2,0,2,4,6].map(j=>`<path d="M${j*12} -80L${j*24} 70" stroke="#e399ad" stroke-width="5"/>`).join('')}
  <rect x="-152" y="64" width="304" height="14" rx="7" fill="#d97a96"/>${[-5,-3,-1,1,3,5].map(j=>`<g class="rntas" data-i="${j}"><path d="M${j*27} 78V108" stroke="#d97a96" stroke-width="4"/><circle cx="${j*27}" cy="112" r="8" fill="#c8607e"/></g>`).join('')}
  <rect x="-10" y="-98" width="20" height="22" rx="4" fill="#b0b5bd"/></g>`,
 colander:()=>`<g transform="translate(0 -120)"><path d="M-150 0Q-140 -150 0 -156Q140 -150 150 0Z" fill="#c8cfd8"/><path d="M-150 0Q-140 -150 0 -156" stroke="#eef2f6" stroke-width="10" fill="none" opacity=".8"/>
  <rect x="-170" y="-8" width="340" height="18" rx="9" fill="#aeb6c1"/><path d="M-196 0Q-206 -20 -170 -16M196 0Q206 -20 170 -16" stroke="#aeb6c1" stroke-width="12" fill="none"/>
  ${[[-90,-40],[-45,-60],[0,-66],[45,-60],[90,-40],[-70,-100],[-20,-112],[30,-112],[78,-98],[-110,-20],[110,-20]].map(p=>`<circle cx="${p[0]}" cy="${p[1]}" r="9" fill="#5f6a79"/>`).join('')}
  ${[-110,-60,-15,30,75,115].map((x,j)=>`<path class="rnjet" data-i="${j}" d="M${x} 10L${x*1.05} 150" stroke="#cfe6ff" stroke-width="7" stroke-linecap="round" stroke-dasharray="16 18" opacity=".9"/>`).join('')}</g>`,
 dog:()=>`<g transform="translate(0 -110)"><ellipse cx="0" cy="-10" rx="200" ry="56" fill="#8a3b4a"/><ellipse cx="0" cy="-22" rx="160" ry="36" fill="#e9d9c5"/>
  <g class="rndog" transform="translate(10 -40)"><ellipse cx="0" cy="0" rx="110" ry="40" fill="#c9a06c"/><g transform="translate(-70 -40)"><circle r="54" fill="#c9a06c"/><path d="M-50 -20L-70 -70L-24 -44Z" fill="#8f6a3e"/><path d="M40 -30L62 -74L20 -50Z" fill="#8f6a3e"/>
   <ellipse cx="-8" cy="18" rx="30" ry="22" fill="#e9d3b0"/><ellipse cx="-8" cy="8" rx="12" ry="8" fill="${K}"/><path d="M-34 -14H-12M8 -14H30" stroke="${K}" stroke-width="7" stroke-linecap="round"/><path d="M-40 -28L-10 -22M36 -30L8 -22" stroke="${K}" stroke-width="6" stroke-linecap="round"/><path d="M-22 34Q-8 26 6 34" stroke="${K}" stroke-width="4" fill="none"/></g>
   <path class="rntail" d="M100 -10Q140 -40 130 -70" stroke="#c9a06c" stroke-width="16" fill="none" stroke-linecap="round"/></g></g>`,
 brolly:()=>`<g class="rnbr" transform="translate(40 -260)"><path d="M-330 40Q-320 -190 0 -200Q320 -190 330 40Q275 10 220 40Q165 10 110 40Q55 10 0 40Q-55 10 -110 40Q-165 10 -220 40Q-275 10 -330 40Z" fill="#ffd23f"/>
  <path d="M0 -200Q-120 -100 -110 40M0 -200Q120 -100 110 40M0 -200V40" stroke="#f0b400" stroke-width="6" fill="none"/><path d="M-330 40Q-320 -190 0 -200" stroke="#fff3a8" stroke-width="10" fill="none" opacity=".7"/>
  <rect x="-6" y="-226" width="12" height="30" rx="6" fill="#333"/><path d="M0 40V330Q0 372 -36 372" stroke="#333" stroke-width="12" fill="none" stroke-linecap="round"/></g>`,
 '':()=>''};
window.RNYOU=(hat='pizza')=>{const up=hat&&hat!='brolly';
 return `<g><ellipse cx="0" cy="8" rx="170" ry="24" fill="#000" opacity=".22"/>
 <path d="M-60 -10L-70 -330H-6L-14 -10Z" fill="#26375a"/><path d="M60 -10L70 -330H6L14 -10Z" fill="#26375a"/><ellipse cx="-50" cy="-6" rx="56" ry="22" fill="#f4f4f4"/><ellipse cx="50" cy="-6" rx="56" ry="22" fill="#f4f4f4"/>
 <path d="M-110 -320Q-120 -560 -80 -620H80Q120 -560 110 -320Z" fill="#f2b73a"/><path d="M-120 -330Q-140 -560 -90 -630L-40 -620Q-80 -520 -60 -320Z" fill="#1f2c48"/><path d="M120 -330Q140 -560 90 -630L40 -620Q80 -520 60 -320Z" fill="#1f2c48"/>
 ${up?`<path d="M-96 -600Q-180 -720 -150 -872" stroke="#1f2c48" stroke-width="44" fill="none" stroke-linecap="round"/><path d="M96 -600Q180 -720 150 -872" stroke="#1f2c48" stroke-width="44" fill="none" stroke-linecap="round"/><circle cx="-150" cy="-880" r="26" fill="${SK}"/><circle cx="150" cy="-880" r="26" fill="${SK}"/>`
   :`<path d="M-96 -600Q-140 -480 -100 -400" stroke="#1f2c48" stroke-width="44" fill="none" stroke-linecap="round"/><path d="M96 -600Q130 -560 70 -520" stroke="#1f2c48" stroke-width="44" fill="none" stroke-linecap="round"/><circle cx="-100" cy="-392" r="24" fill="${SK}"/><circle cx="60" cy="-516" r="24" fill="${SK}"/>`}
 <rect x="-26" y="-660" width="52" height="50" fill="${SK}"/>
 <g transform="translate(0 -740)"><circle r="96" fill="${SK}"/>${[...Array(14)].map((_,j)=>`<circle cx="${-80+j*12.5}" cy="${-70-Math.sin(j/13*Math.PI)*30}" r="22" fill="#1a1210"/>`).join('')}
  <ellipse cx="-96" cy="6" rx="16" ry="22" fill="${SK}"/><ellipse cx="96" cy="6" rx="16" ry="22" fill="${SK}"/>
  <g class="rnY" transform="translate(0 14)">${window.PJFACE('#1a1210',SK)}</g>
  ${hat=='brolly'?'':[[-70,20],[60,-10],[20,60]].map((p,j)=>`<path class="rndp" data-i="${j}" d="M${p[0]} ${p[1]}q-8 14 0 20q8 -6 0 -20Z" fill="#cfe6ff"/>`).join('')}
  <g transform="translate(0 ${hat=='brolly'?40:-40})">${HAT[hat]?HAT[hat]():''}</g></g></g>`};
window.RNLADY=()=>`<g><ellipse cx="0" cy="6" rx="110" ry="18" fill="#000" opacity=".2"/><path d="M-40 -10L-46 -240H-4L-8 -10Z" fill="#3a2a44"/><path d="M40 -10L46 -240H4L8 -10Z" fill="#3a2a44"/>
 <path d="M-50 -10H-10V-60H-50Z" fill="#d8312c"/><path d="M10 -10H50V-60H10Z" fill="#d8312c"/>
 <path d="M-90 -230Q-100 -470 -60 -520H60Q100 -470 90 -230Z" fill="#3f8a7a"/><rect x="-22" y="-560" width="44" height="44" fill="#f0c7a2"/>
 <g transform="translate(0 -620)"><circle r="78" fill="#f0c7a2"/><path d="M-82 10Q-96 -96 0 -96Q96 -96 82 10Q70 -50 0 -54Q-70 -50 -82 10Z" fill="#c9c4bf"/><g class="rnL" transform="translate(0 10) scale(.82)">${window.PJFACE('#8a8580','#f0c7a2')}</g></g>
 <path d="M60 -470Q110 -520 100 -700" stroke="#3f8a7a" stroke-width="34" fill="none" stroke-linecap="round"/><path d="M100 -700V-860" stroke="#333" stroke-width="8"/>
 <g transform="translate(100 -860)"><path d="M-230 30Q-220 -140 0 -150Q220 -140 230 30Q180 6 115 30Q60 6 0 30Q-60 6 -115 30Q-180 6 -230 30Z" fill="#1f2c48"/>${[[-150,-30],[-70,-80],[20,-100],[110,-70],[170,-10],[-20,-30],[70,0],[-120,10]].map(p=>`<circle cx="${p[0]}" cy="${p[1]}" r="14" fill="#fff" opacity=".9"/>`).join('')}</g></g>`;
window.RNCAR=(col='#d8312c')=>`<g class="rncar"><g class="rnspr" opacity="0">${[...Array(12)].map((_,j)=>`<circle cx="${-120+j*22}" cy="${-40-Math.sin(j/11*Math.PI)*110}" r="${16+R(j)*14}" fill="#dfe9f6" opacity=".8"/>`).join('')}</g>
 <path d="M-230 -40Q-226 -120 -150 -130L-90 -200H110L180 -130Q240 -120 240 -40Z" fill="${col}"/><path d="M-80 -186H20V-134H-140Z" fill="#a9c6e2"/><path d="M36 -186H100L156 -134H36Z" fill="#a9c6e2"/>
 <circle cx="-140" cy="-34" r="44" fill="#222"/><circle cx="140" cy="-34" r="44" fill="#222"/><circle cx="-140" cy="-34" r="18" fill="#999"/><circle cx="140" cy="-34" r="18" fill="#999"/><rect x="220" y="-96" width="24" height="18" rx="6" fill="#fff6c4"/></g>`;
})();
