// PIEKIT (2026-12-20 12:00 STORY): THE SCHOOL CAROL-CONCERT TABLE + THE BAKERY BOX.
// PKHALL(u,o) a school hall at dusk before a carol concert: sage panelled wall, three tall arched windows onto a snowy blue street
// (falling snow `.pksn`), red paper chains, a fairy-light string with blinking bulbs (`.pkb`), a 'CAROL CONCERT · 6:30' bunting
// banner, an upright piano with a Santa hat, stacked chairs, parquet floor. o.warm = golden lamp light.
// PKTABLE(u,o) a long trestle table with a red cloth and a white runner, 11 plates of home-made mince pies with toothpick name flags
// (`names`), YOUR plate = front row index 3 (world x ~720, y ~1215): o.you 'empty' (crumbs, drooping 'YOU' flag, spotlight) |
// 'full' (heaped, steam, gold 'YOU ⭐' flag, sticky note o.note). PKPIE(x,y,s) one mince pie (crimped tin, pastry star, sugar).
// PKBOX(o) a white bakery box with red-and-white string and a kraft tag (o.l1/o.l2/o.l3), centre 0,0, ~360x200.
// PKHAND() your hand + red sleeve from the bottom edge (holds things at 0,0).
// Used by reel.html kinds `pietable` and shopdoor option `box`. Re-use for any bake sale / potluck / school fair / office party /
// 'everyone brought something but you' story.
(function(){
const ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const R=(i)=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
window.PKPIE=(x,y,s)=>{let crimp='';for(let i=0;i<16;i++){const a=i/16*Math.PI*2;crimp+=`<circle cx="${(Math.cos(a)*30).toFixed(1)}" cy="${(Math.sin(a)*12).toFixed(1)}" r="5" fill="#b8742c"/>`}
 return `<g transform="translate(${x} ${y}) scale(${s})"><ellipse cx="0" cy="10" rx="34" ry="14" fill="#7a4a1c" opacity=".35"/><path d="M-32 0L-26 14H26L32 0Z" fill="#c9832f"/>${crimp}<ellipse cx="0" cy="0" rx="28" ry="10.5" fill="#e0a24e"/>
 <path d="M0 -14L4 -6L13 -6L6 -1L9 7L0 2L-9 7L-6 -1L-13 -6L-4 -6Z" fill="#f2c477" stroke="#c98a3a" stroke-width="1.5"/>
 <circle cx="-14" cy="-2" r="1.6" fill="#fff"/><circle cx="12" cy="3" r="1.4" fill="#fff"/><circle cx="4" cy="-9" r="1.3" fill="#fff"/><circle cx="-6" cy="5" r="1.2" fill="#fff"/></g>`};
const plate=(x,y,s,o)=>{o=o||{};let p='';const n=o.n==null?7:o.n;const pos=[[0,-4],[-36,0],[36,0],[-18,10],[18,10],[-18,-12],[18,-12],[0,-24],[-36,-16],[36,-16],[0,14],[-52,10],[52,10]];
 for(let i=0;i<n;i++){const [px,py]=pos[i%pos.length];p+=PKPIE(px*s,(py-(i>=7?16:0))*s,.95*s)}
 let crumbs='';if(o.empty)for(let i=0;i<14;i++)crumbs+=`<circle cx="${((R(i+x)-.5)*110*s).toFixed(1)}" cy="${((R(i*3+y)-.5)*28*s).toFixed(1)}" r="${(2+R(i*7)*3)*s}" fill="#c98a3a" opacity=".8"/>`;
 const fx=o.fx==null?44:o.fx,fc=o.fcol||'#fffdf4',tc=o.tcol||'#2b2b2b';
 return `<g transform="translate(${x} ${y})"><ellipse cx="0" cy="8" rx="${92*s}" ry="${30*s}" fill="rgba(60,10,10,.28)"/><ellipse cx="0" cy="0" rx="${88*s}" ry="${29*s}" fill="#fbfbf7" stroke="#d9d5c8" stroke-width="3"/><ellipse cx="0" cy="0" rx="${62*s}" ry="${19*s}" fill="none" stroke="${o.rim||'#7fb3d6'}" stroke-width="${3*s}"/>${crumbs}${p}
 <g class="pkfl" data-i="${(x*7+y)%13}" transform="translate(${fx*s} ${-6*s})"><g class="pkfr">${ln(`M0 0V${-110*s}`,'#d9b77a',4*s)}<g transform="translate(0 ${-110*s})"><path d="M0 0H${(o.fw||110)*s}L${((o.fw||110)-10)*s} ${22*s}L${(o.fw||110)*s} ${44*s}H0Z" fill="${fc}" stroke="rgba(0,0,0,.18)" stroke-width="2"/><text x="${10*s}" y="${31*s}" style="font:800 ${26*s}px 'Inter Display',var(--emoji)" fill="${tc}">${o.name||''}</text></g></g></g></g>`};
window.PKHALL=(u,o)=>{o=o||{};let w='';
 w+=`<defs><linearGradient id="${u}wl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${o.warm?'#c9d9b4':'#9fb59a'}"/><stop offset="1" stop-color="${o.warm?'#a9c08f':'#7e957c'}"/></linearGradient>
 <linearGradient id="${u}win" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d2e66"/><stop offset=".7" stop-color="#3d5da8"/><stop offset="1" stop-color="#8fa9de"/></linearGradient>
 <radialGradient id="${u}lamp" cx=".5" cy=".3" r=".7"><stop offset="0" stop-color="#ffe3a3" stop-opacity="${o.warm?.55:.32}"/><stop offset="1" stop-color="#ffe3a3" stop-opacity="0"/></radialGradient>
 <pattern id="${u}pq" width="120" height="60" patternUnits="userSpaceOnUse"><rect width="120" height="60" fill="#b27a45"/><path d="M0 0L60 30L0 60M60 0L120 30L60 60" stroke="#8c5a2e" stroke-width="3" fill="none"/></pattern></defs>`;
 w+=`<rect x="-300" y="-200" width="1680" height="1260" fill="url(#${u}wl)"/>`;
 for(let i=0;i<9;i++)w+=`<rect x="${-260+i*180}" y="760" width="160" height="290" rx="6" fill="none" stroke="rgba(40,60,40,.25)" stroke-width="6"/>`;
 w+=`<rect x="-300" y="740" width="1680" height="16" fill="#e9e3cf"/>`;
 [[80,'a'],[400,'b'],[720,'c']].forEach(([x],i)=>{w+=`<g><path d="M${x} 720V330Q${x+140} 170 ${x+280} 330V720Z" fill="#f4efe1"/><path d="M${x+18} 704V336Q${x+140} 196 ${x+262} 336V704Z" fill="url(#${u}win)"/>
  <path d="M${x+18} 640Q${x+80} 600 ${x+140} 630T${x+262} 620V704H${x+18}Z" fill="#e6eefc"/>
  ${[0,1,2,3].map(j=>`<rect x="${x+40+j*55}" y="${560-((i+j)%3)*30}" width="34" height="${80+((i+j)%3)*30}" fill="#14204a"/><rect x="${x+48+j*55}" y="${580-((i+j)%3)*30}" width="9" height="12" fill="${(i+j)%2?'#ffd56b':'#ffb84d'}"/>`).join('')}
  ${ln(`M${x+140} 210V704M${x+18} 500H${x+262}`,'#f4efe1',10)}<g class="pksn" data-x="${x+18}" data-w="244">${[...Array(14)].map((_,k)=>`<circle r="${2+R(k+i*20)*3}" fill="#fff" data-k="${k+i*20}"/>`).join('')}</g></g>`});
 // paper chains
 for(let c=0;c<2;c++){let d='';for(let i=0;i<26;i++){const x=-120+i*50,y=c?300+Math.sin(i/25*Math.PI)*70:250+Math.sin(i/25*Math.PI)*90;d+=`<ellipse cx="${x}" cy="${y}" rx="22" ry="12" fill="none" stroke="${['#d62839','#2a9d5c','#f2c14e'][(i+c)%3]}" stroke-width="7" transform="rotate(${i%2?60:-20} ${x} ${y})"/>`}w+=`<g class="pkch" data-c="${c}">${d}</g>`}
 // banner
 const letters='CAROL CONCERT 6:30';let bn='';const bx0=160,bw=760/letters.length;for(let i=0;i<letters.length;i++){const ch=letters[i];if(ch==' ')continue;const x=bx0+i*bw,y=402+Math.sin((i+.5)/letters.length*Math.PI)*26;bn+=`<g transform="translate(${x} ${y})"><path d="M0 0H${bw-4}L${(bw-4)/2} 62Z" fill="${['#d62839','#fffdf4','#2a9d5c'][i%3]}"/><text x="${(bw-4)/2}" y="30" text-anchor="middle" style="font:900 24px 'Inter Display'" fill="${i%3==1?'#d62839':'#fff'}">${ch}</text></g>`}
 w+=`${ln(`M${bx0-20} 400Q540 450 ${bx0+780} 400`,'#5a3a1a',3)}<g class="pkbn">${bn}</g>`;
 // fairy lights
 let fl='';for(let i=0;i<24;i++){const x=-60+i*52,y=520+Math.sin(i/23*Math.PI)*-40+(i%2)*8;fl+=`<circle class="pkb" data-i="${i}" cx="${x}" cy="${y}" r="9" fill="${['#ffd23f','#ff5d73','#5ee0a0','#6cb6ff'][i%4]}"/>`}
 w+=`${ln('M-80 520Q540 450 1160 520','#2a3a2a',3)}${fl}`;
 // floor + piano + chairs
 w+=`<rect x="-300" y="1050" width="1680" height="1100" fill="url(#${u}pq)"/><rect x="-300" y="1040" width="1680" height="18" fill="#6e4a2a"/>`;
 w+=`<g transform="translate(-60 760)"><rect x="0" y="0" width="230" height="300" rx="10" fill="#2b1a12"/><rect x="10" y="150" width="210" height="34" fill="#f8f4ea"/>${[...Array(14)].map((_,i)=>`<rect x="${14+i*15}" y="150" width="8" height="20" fill="#111"/>`).join('')}<path d="M70 -6L130 -70L170 -6Z" fill="#d62839"/><circle cx="130" cy="-72" r="14" fill="#fff"/><rect x="62" y="-14" width="116" height="18" rx="9" fill="#fff"/></g>`;
 w+=`<g transform="translate(940 820)">${[0,1,2,3].map(i=>`<g transform="translate(${i*6} ${-i*26})"><rect x="0" y="0" width="150" height="20" rx="6" fill="#d9822b"/>${ln('M10 20L0 220M140 20L150 220','#555',8)}</g>`).join('')}</g>`;
 w+=`<rect x="-300" y="-200" width="1680" height="2300" fill="url(#${u}lamp)"/>`;
 return w};
window.PKTABLE=(u,o)=>{o=o||{};const names=o.names||['Ana','Marko','Petra','Luka','Ivy','Sam','Noor','Ben','Mia','Tom'];let w='';
 w+=`<defs><linearGradient id="${u}cl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9232f"/><stop offset="1" stop-color="#8f1420"/></linearGradient>
 <radialGradient id="${u}sp" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6c8" stop-opacity=".75"/><stop offset="1" stop-color="#fff6c8" stop-opacity="0"/></radialGradient></defs>`;
 w+=`<path d="M60 1010H1020L1110 1330H-30Z" fill="url(#${u}cl)"/><path d="M380 1010H700L740 1330H340Z" fill="#fffdf4" opacity=".92"/>${[...Array(12)].map((_,i)=>`<circle cx="${400+i*27}" cy="${1330+Math.sin(i)*2}" r="6" fill="#fffdf4"/>`).join('')}
 <path d="M-30 1330H1110V1600H-30Z" fill="#a51b27"/><path d="M-30 1330H1110V1350H-30Z" fill="#6f0f18" opacity=".5"/>${[...Array(9)].map((_,i)=>ln(`M${40+i*125} 1352Q${60+i*125} 1480 ${40+i*125} 1600`,'rgba(0,0,0,.14)',8)).join('')}`;
 // back row (smaller), front row
 const back=[[150,1060],[310,1060],[470,1060],[630,1060],[790,1060],[945,1060]],front=[[140,1215],[350,1215],[520,1215],[730,1215],[930,1215]];
 const fcols=['#fffdf4','#ffe9a8','#d9f2ff','#ffd6e0','#e2ffd6'];
 back.forEach(([x,y],i)=>w+=plate(x,y,.78,{name:names[i],n:6+(i%3),fcol:fcols[i%5],fw:96}));
 front.forEach(([x,y],i)=>{if(i==3)return;w+=plate(x,y,1,{name:names[6+(i>3?i-1:i)],n:7+(i%2)*2,fcol:fcols[(i+2)%5],fw:96})});
 const me=front[3];
 if(o.you=='full'){w+=`<g class="pkst">${[0,1,2].map(i=>`<path data-i="${i}" d="M${me[0]-30+i*30} ${me[1]-40}q-14 -30 0 -60q14 -30 0 -60" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".5"/>`).join('')}</g>`;
  w+=`<g class="pkme">${plate(me[0],me[1],1.12,{name:'YOU ⭐',n:13,fcol:'#ffd23f',tcol:'#13222b',fw:150,rim:'#d62839'})}</g>`;
  if(o.note)w+=`<g class="pknt" transform="translate(${me[0]-250} ${me[1]+60}) rotate(-7)"><rect x="0" y="0" width="230" height="150" fill="#fff27a"/><rect x="0" y="0" width="230" height="22" fill="#ffe14a"/><text x="115" y="88" text-anchor="middle" style="font:700 40px Caveat,'Comic Relief',cursive" fill="#1d2b8a">${o.note}</text><text x="115" y="128" text-anchor="middle" style="font:700 30px Caveat,'Comic Relief',cursive" fill="#1d2b8a">${o.note2||''}</text></g>`}
 else{w+=`<ellipse class="pksp" cx="${me[0]}" cy="${me[1]-30}" rx="230" ry="170" fill="url(#${u}sp)"/><g class="pkme">${plate(me[0],me[1],1.12,{name:'YOU',n:0,empty:1,fcol:'#fffdf4',tcol:'#d62839',fw:110,rim:'#7fb3d6'})}</g>`}
 return w};
window.PKBOX=(o)=>{o=o||{};return `<g><ellipse cx="0" cy="112" rx="200" ry="22" fill="rgba(0,0,0,.35)"/><path d="M-180 -60H180V100H-180Z" fill="#fbf8f1"/><path d="M-180 -60L-150 -100H150L180 -60Z" fill="#ffffff"/><path d="M-180 -60H180V-46H-180Z" fill="#e8e1d2"/>
 <path d="M-180 -60H180V100H-180Z" fill="none" stroke="#d8cfbd" stroke-width="3"/>${ln('M0 -100V100M-180 20H180','#d62839',7,'stroke-dasharray="14 8"')}${ln('M-165 -80H165','#d62839',6,'stroke-dasharray="14 8"')}
 <path d="M0 -100q-50 -50 -70 -10q30 20 70 10q50 -50 70 -10q-30 20 -70 10" fill="none" stroke="#d62839" stroke-width="7"/>
 <text x="0" y="72" text-anchor="middle" style="font:800 26px 'Inter Display'" fill="#b08a5a" letter-spacing="4">CRUMB &amp; CO.</text>
 <g class="pktg" transform="translate(70 -40) rotate(10)">${ln('M0 0L20 60','#d62839',3)}<g transform="translate(20 60) rotate(-8)"><path d="M-10 0H190V120H-10L-40 60Z" fill="#d9b27a" stroke="#a88352" stroke-width="3"/><circle cx="-12" cy="60" r="8" fill="#fbf8f1"/>
 <text x="85" y="42" text-anchor="middle" style="font:700 40px Caveat,'Comic Relief',cursive" fill="#13222b">${o.l1||'YOU'}</text><text x="85" y="76" text-anchor="middle" style="font:700 28px Caveat,'Comic Relief',cursive" fill="#13222b">${o.l2||'24 mince pies'}</text><text x="85" y="106" text-anchor="middle" style="font:700 26px Caveat,'Comic Relief',cursive" fill="#b3122a">${o.l3||'ready Sat ✓'}</text></g></g></g>`};
window.PKHAND=()=>`<g><path d="M-70 40Q-80 260 -90 520H90Q70 260 60 40Z" fill="#c8232f"/><path d="M-74 40H64V80H-74Z" fill="#a51b27"/><path d="M-60 -60Q-70 -10 -60 40H60Q70 -20 50 -60Q40 -90 0 -95Q-50 -92 -60 -60Z" fill="#f2c4a0"/>${['M-50 -60Q-60 -110 -40 -118Q-22 -114 -26 -64','M-22 -78Q-28 -130 -6 -134Q14 -128 6 -78','M10 -74Q12 -124 32 -122Q48 -114 36 -66'].map(d=>`<path d="${d}" fill="#f2c4a0" stroke="#d9a482" stroke-width="2"/>`).join('')}</g>`;
})();
