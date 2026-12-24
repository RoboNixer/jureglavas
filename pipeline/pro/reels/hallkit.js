// HALLKIT (2026-12-24 19:00 LIFE 'Your hall light died in October. So every night, you come home... by phone torch.'):
// HLHALL(u,o) = YOUR TERRACED HALLWAY from the front door, one-point perspective: dusty-green striped wallpaper, coat hooks with coats + a bobble hat,
//   oval mirror, two frames, side table with key bowl + post pile, light switch (world 96,1040), staircase on the right with banister + spindles,
//   floorboards + red runner, a dead pendant (bulb at world 540,402), the kitchen at the end with a mint fridge (o.fridge = door open, lit inside).
// HLYOU(o) YOU (deep-brown skin, long braids + bun, mustard coat, teal scarf); o.pose 'phone'|'cake'|'tiptoe'|'wave'; moods = PJFACE (.hlyh).
// HLDEV(o) partner Dev (black curls, round glasses, grey jumper) WRAPPED IN TREE LIGHTS (bulbs `.hlb` drawn by HLGLOW so they shine over the dark).
// HLCAT() black cat on the stairs (its eyes are in HLGLOW). HLDARK(u) = the darkness: a rect masked by up to 6 moving light pools (`.hlm` ellipses)
//   + tint pools (`.hlt`). Reuse for any 'power cut / dark room / it's night and something lights the room' story.
(function(){const K='#1b1a3a',ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
window.HLHALL=(u,o={})=>{const fr=o.fridge;let st='',fb='',sp='',tr='';
 for(let i=0;i<16;i++){const x=20+i*26;st+=`<path d="M${x} ${x*470/400*0+ (x/400)*470} " />`}
 // wallpaper stripes left (x 0..400) + right (x 680..1080): vertical stripes clipped to wall polys
 let sl='',sr='';for(let i=0;i<15;i++){const x=i*28;sl+=`<rect x="${x}" y="0" width="12" height="1920" fill="#3f7465"/>`;sr+=`<rect x="${680+i*28}" y="0" width="12" height="1920" fill="#3f7465"/>`}
 for(let i=-9;i<=9;i++){fb+=ln(`M${540+i*16} 1080L${540+i*120} 1920`,'#5a3a22',4)}
 // stairs (right): stringer from (1080,1500) to (690,1010); 9 treads
 for(let i=0;i<9;i++){const k=i/9,k2=(i+1)/9,x0=1080-390*k,y0=1500-490*k,x1=1080-390*k2,y1=1500-490*k2;tr+=`<path d="M${x0} ${y0}L${x1} ${y0}L${x1} ${y1}L1080 ${y1}L1080 ${y0}Z" fill="${i%2?'#7a4e30':'#86573a'}"/><path d="M${x1} ${y0}H1080" stroke="#f1e6cf" stroke-width="7"/>`}
 for(let i=0;i<11;i++){const k=i/10,x=1040-340*k,yb=1450-480*k,yt=1160-470*k;sp+=`<rect x="${x-6}" y="${yt}" width="12" height="${yb-yt}" fill="#f4ecdc"/>`}
 const coat=(x,c,h=230)=>`<path d="M${x} 760Q${x-46} 780 ${x-52} 880L${x-58} ${760+h}H${x+58}L${x+52} 880Q${x+46} 780 ${x} 760Z" fill="${c}"/><circle cx="${x}" cy="756" r="9" fill="#c9a44a"/>`;
 return `<defs><clipPath id="${u}cl"><path d="M0 0L400 470V1080L0 1700Z"/></clipPath><clipPath id="${u}cr"><path d="M1080 0L680 470V1080L1080 1700Z"/></clipPath>
 <linearGradient id="${u}fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6b4528"/><stop offset="1" stop-color="#8a5a34"/></linearGradient>
 <radialGradient id="${u}fg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#e9fffb"/><stop offset="1" stop-color="#9fe8de"/></radialGradient></defs>
 <path d="M0 0H1080L680 470H400Z" fill="#e8e0cc"/><path d="M400 470H680" stroke="#fff" stroke-width="8"/>
 <rect x="400" y="470" width="280" height="610" fill="#2f5a4f"/>
 <rect x="440" y="620" width="200" height="460" fill="${fr?'#cdeee8':'#1d2b2a'}"/><rect x="434" y="614" width="212" height="12" fill="#f1e6cf"/><rect x="434" y="614" width="10" height="466" fill="#f1e6cf"/><rect x="636" y="614" width="10" height="466" fill="#f1e6cf"/>
 <rect x="470" y="700" width="140" height="380" rx="14" fill="${fr?'url(#'+u+'fg)':'#7fcabb'}"/>${fr?`<path d="M484 780H596M484 860H596M484 940H596" stroke="#fff" stroke-width="6"/><rect x="496" y="740" width="26" height="40" rx="6" fill="#ff7a5c"/><rect x="540" y="820" width="40" height="40" rx="8" fill="#ffd23f"/><rect x="498" y="890" width="60" height="50" rx="8" fill="#9fd36a"/><path d="M470 700L420 690L420 1090L470 1080Z" fill="#7fcabb"/>`:`<rect x="590" y="820" width="8" height="70" rx="4" fill="#5fae9f"/><path d="M490 720H590" stroke="#a5ddd2" stroke-width="5"/>`}
 <g clip-path="url(#${u}cl)"><rect width="400" height="1920" fill="#4b8574"/>${sl}<rect y="1180" width="400" height="740" fill="#e9dcc3"/><path d="M0 1180H400" stroke="#fff" stroke-width="10"/></g>
 <g clip-path="url(#${u}cr)"><rect x="680" width="400" height="1920" fill="#4b8574"/>${sr}</g>
 <path d="M0 1700L400 1080H680L1080 1700V1920H0Z" fill="url(#${u}fl)"/>${fb}<path d="M0 1700L400 1080" stroke="#f1e6cf" stroke-width="14"/><path d="M1080 1700L680 1080" stroke="#f1e6cf" stroke-width="14"/>
 <path d="M478 1080H602L790 1920H290Z" fill="#a8263a"/><path d="M490 1080H590L760 1920H320Z" fill="none" stroke="#e8c15a" stroke-width="6"/><path d="M500 1180H580M470 1400H610M430 1650H650" stroke="#7d1828" stroke-width="10"/>
 ${tr}${ln('M690 1010L1080 1500','#5e3b22',18)}${sp}${ln('M700 690L1060 1170','#6a3f22',22)}<circle cx="700" cy="690" r="16" fill="#6a3f22"/>
 <g><rect x="120" y="740" width="230" height="16" rx="6" fill="#6a3f22"/>${coat(160,'#c0392b')}${coat(240,'#2b4a8a',260)}${coat(320,'#3a3a3a',200)}<circle cx="240" cy="745" r="30" fill="#ffd23f"/><circle cx="240" cy="712" r="14" fill="#fff"/></g>
 <ellipse cx="300" cy="600" rx="44" ry="70" fill="#c9a44a"/><ellipse cx="300" cy="600" rx="34" ry="60" fill="#9fc7d8"/><path d="M286 570Q296 600 288 630" stroke="#fff" stroke-width="5" opacity=".7"/>
 <rect x="60" y="500" width="120" height="150" fill="#c9a44a"/><rect x="72" y="512" width="96" height="126" fill="#f6e3c2"/><circle cx="120" cy="560" r="26" fill="#e0533f"/><path d="M80 630L110 590L140 620L160 600V630Z" fill="#3f7465"/>
 <rect x="770" y="420" width="140" height="110" fill="#c9a44a" transform="skewY(14)"/><rect x="782" y="432" width="116" height="86" fill="#e8f2f6" transform="skewY(14)"/>
 <rect x="80" y="1340" width="260" height="22" rx="6" fill="#6a3f22"/><path d="M100 1362V1520M320 1362V1520" stroke="#6a3f22" stroke-width="14"/><ellipse cx="160" cy="1328" rx="54" ry="16" fill="#e0533f"/><path d="M150 1320l16 -18 10 8" stroke="#c9a44a" stroke-width="6" fill="none"/>
 <g transform="rotate(-6 270 1320)"><rect x="220" y="1300" width="110" height="30" fill="#fff"/><rect x="226" y="1286" width="100" height="22" fill="#f3e4b0"/><rect x="232" y="1272" width="96" height="20" fill="#fff"/></g>
 <rect x="66" y="1000" width="64" height="86" rx="8" fill="#f4ecdc" stroke="#c9b48c" stroke-width="3"/><rect x="88" y="1022" width="20" height="40" rx="4" fill="#d9cdb4"/><rect class="hlsw" x="88" y="1022" width="20" height="20" rx="4" fill="#fff"/>
 <path d="M540 0V330" stroke="#2a2a2a" stroke-width="5"/><path d="M500 330H580L612 392H468Z" fill="#c9a44a"/><circle class="hlbulb" cx="540" cy="404" r="20" fill="#d9d4c4"/>
 <rect x="0" y="0" width="1080" height="1920" fill="none"/>`};
const BR=(x,dir)=>`<path d="M${x} -60Q${x+dir*30} 60 ${x+dir*26} 260" stroke="#1f1410" stroke-width="16" fill="none" stroke-linecap="round"/><circle cx="${x+dir*26}" cy="266" r="8" fill="#ffd23f"/>`;
window.HLYOU=(o={})=>{const p=o.pose||'phone',sk='#8a5a3c',c='#e2a12a';
 const arms={phone:['M-100 40Q-150 140 -110 230','M100 40Q170 80 150 -10'],cake:['M-100 40Q-130 120 -70 170','M100 40Q130 120 70 170'],tiptoe:['M-100 40Q-190 60 -230 10','M100 40Q190 60 230 10'],wave:['M-100 40Q-150 140 -110 230','M100 40Q170 -20 150 -120']}[p];
 const hand=(d)=>{const m=d.match(/(-?\d+) (-?\d+)$/);return `<circle cx="${m[1]}" cy="${m[2]}" r="24" fill="${sk}"/>`};
 return `<path d="M-60 300V440M60 300V440" stroke="#2a2f45" stroke-width="44" stroke-linecap="round"/><ellipse cx="-66" cy="450" rx="40" ry="18" fill="#1b1a2a"/><ellipse cx="66" cy="450" rx="40" ry="18" fill="#1b1a2a"/>
 <path d="M-110 50Q-104 -6 -40 -16H40Q104 -6 110 50L130 320H-130Z" fill="${c}"/><path d="M0 -10V320" stroke="#b97c14" stroke-width="5"/><circle cx="14" cy="80" r="8" fill="#7a4a0a"/><circle cx="14" cy="160" r="8" fill="#7a4a0a"/><circle cx="14" cy="240" r="8" fill="#7a4a0a"/>
 <path d="M-56 -24Q0 30 56 -24L62 14Q0 58 -62 14Z" fill="#1f9a8a"/><path d="M30 10L48 140L70 136L54 8Z" fill="#1f9a8a"/>
 <g class="hlal">${ln(arms[0],c,44)}${hand(arms[0])}</g><g class="hlar">${ln(arms[1],c,44)}${hand(arms[1])}${p=='phone'?'<rect x="128" y="-60" width="40" height="72" rx="8" fill="#1b1a2a"/><circle cx="148" cy="-48" r="7" fill="#fff"/>':''}</g>
 ${p=='cake'?`<g transform="translate(0 120)"><ellipse cx="0" cy="66" rx="130" ry="20" fill="#e8e0cc"/><rect x="-110" y="0" width="220" height="64" rx="10" fill="#f6c1d6"/><path d="M-110 10Q-80 34 -55 10Q-27 34 0 10Q27 34 55 10Q80 34 110 10" stroke="#fff" stroke-width="12" fill="none"/>${[-70,-35,0,35,70].map(x=>`<rect x="${x-5}" y="-46" width="10" height="46" fill="${['#4dd2ff','#ffd23f','#ff6b8a'][Math.abs(x/35)%3|0]}"/>`).join('')}</g>`:''}
 <g class="vhd hlyh" transform="translate(0 -118)"><path d="M-70 -40Q-110 120 -96 230" stroke="#1f1410" stroke-width="20" fill="none"/>${BR(-74,-1)}${BR(74,1)}${BR(-50,-1)}${BR(50,1)}<path d="M-84 -10Q-86 -90 0 -92Q86 -90 84 -10Q86 86 0 92Q-86 86 -84 -10Z" fill="${sk}"/>${PJFACE('#1f1410',sk,'#5a1a14')}<path d="M-88 -6Q-96 -104 0 -108Q96 -104 88 -6Q70 -64 0 -70Q-70 -64 -88 -6Z" fill="#1f1410"/><ellipse cx="0" cy="-120" rx="44" ry="34" fill="#1f1410"/><circle cx="-86" cy="20" r="9" fill="#ffd23f"/><circle cx="86" cy="20" r="9" fill="#ffd23f"/></g>`};
// tree-light string spiral around Dev: positions shared with HLGLOW
window.HLDEVB=[...Array(18)].map((_,i)=>{const k=i/17,y=-40+k*380,x=Math.sin(k*Math.PI*5.2)*118;return [x,y]});
window.HLDEV=(o={})=>{const sk='#f0c3a0';let w='M'+HLDEVB.map(p=>p.join(' ')).join('L');
 return `<path d="M-56 300V440M56 300V440" stroke="#3a3f55" stroke-width="44" stroke-linecap="round"/><ellipse cx="-62" cy="450" rx="40" ry="18" fill="#222"/><ellipse cx="62" cy="450" rx="40" ry="18" fill="#222"/>
 <path d="M-112 50Q-106 -6 -42 -16H42Q106 -6 112 50L118 320H-118Z" fill="#8d96a8"/><path d="M-118 300H118" stroke="#7a8396" stroke-width="20"/><path d="M-40 -16Q0 20 40 -16" stroke="#7a8396" stroke-width="12" fill="none"/>
 ${ln('M-104 44Q-150 140 -96 236','#8d96a8',44)}<circle cx="-96" cy="238" r="24" fill="${sk}"/>${ln('M104 44Q150 140 96 236','#8d96a8',44)}<circle cx="96" cy="238" r="24" fill="${sk}"/>
 ${ln(w,'#1f5a2a',6)}${ln('M-118 230L118 140M-118 70L118 300','#1f5a2a',5,'opacity=".8"')}
 <g class="vhd hldh" transform="translate(0 -118)"><circle cx="-86" cy="10" r="17" fill="#e2a988"/><circle cx="86" cy="10" r="17" fill="#e2a988"/><path d="M-84 -10Q-86 -90 0 -92Q86 -90 84 -10Q86 86 0 92Q-86 86 -84 -10Z" fill="${sk}"/>${PJFACE('#1b1410',sk)}
 ${[...Array(11)].map((_,i)=>`<circle cx="${-84+i*17}" cy="${-84-Math.sin(i/10*Math.PI)*26}" r="30" fill="#1b1410"/>`).join('')}<circle cx="-34" cy="-6" r="30" fill="none" stroke="#1b1410" stroke-width="6"/><circle cx="34" cy="-6" r="30" fill="none" stroke="#1b1410" stroke-width="6"/><path d="M-4 -6H4" stroke="#1b1410" stroke-width="6"/>
 ${ln('M-60 -90Q0 -150 70 -96','#1f5a2a',5)}</g>`};
window.HLCAT=()=>`<path d="M-40 60Q-56 -10 -20 -30Q0 -40 20 -30Q56 -10 40 60Z" fill="#141018"/><circle cx="0" cy="-48" r="30" fill="#141018"/><path d="M-26 -66L-22 -96L-6 -74ZM26 -66L22 -96L6 -74Z" fill="#141018"/><path class="hlct" d="M36 50Q90 40 86 -10" stroke="#141018" stroke-width="12" fill="none" stroke-linecap="round"/>`;
// darkness: rect masked by light pools; tint pools above
window.HLDARK=(u)=>{const g=(id,c,a)=>`<radialGradient id="${u}${id}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="${c}" stop-opacity="${a}"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient>`;
 return `<defs><radialGradient id="${u}mg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#000"/><stop offset=".45" stop-color="#000" stop-opacity=".9"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
 ${g('tw','#eef6ff',.35)}${g('tc','#5ff0ff',.42)}${g('ta','#ffb347',.45)}${g('tr','#ff3b6b',.4)}${g('tg','#3bff7a',.36)}${g('tb','#4d8bff',.4)}${g('ty','#ffe14d',.4)}
 <mask id="${u}mk" maskUnits="userSpaceOnUse" x="-500" y="-500" width="2080" height="2920"><rect x="-500" y="-500" width="2080" height="2920" fill="#fff"/>${[0,1,2,3,4,5].map(i=>`<ellipse class="hlm" data-i="${i}" cx="-999" cy="-999" rx="1" ry="1" fill="url(#${u}mg)"/>`).join('')}</mask></defs>
 <rect class="hldk" x="-500" y="-500" width="2080" height="2920" fill="#04050d" opacity=".93" mask="url(#${u}mk)"/>
 ${[0,1,2,3,4,5].map(i=>`<ellipse class="hlt" data-i="${i}" cx="-999" cy="-999" rx="1" ry="1"/>`).join('')}`};
})();
