// ---------- guitarkit.js (2026-12-25 18:00 FUN FACT 2 'You got a guitar for Christmas. By February... it's a coat rack.') ----------
// GTROOM(u,{ok})  = YOUR SITTING-ROOM CORNER AT NIGHT: deep-teal pinstripe wallpaper, sash window onto a snowy street (lit windows, falling snow `.gtsn`),
//                   mustard curtains, bookshelf with books + trailing plant, small Christmas tree with blinking bulbs `.gtl`, floor lamp (`ok` = warm, on),
//                   oak floorboards + rug, wall hook at x 300 (`ok` = the coat hangs there).
// GTGUIT(u,{rack}) = an acoustic guitar on a stand (body centre 540,1180). rack:1 = it's a COAT RACK: coat over the neck, swinging striped scarf `.gtsw`,
//                   bobble hat on the headstock `.gthat`, tote bag on the pegs, cobweb, dust `.gtd`, faded sticky note 'start 1 Jan!'.
//                   rack:0 = shiny, a pick in the strings, vibrating strings `.gtst`, floating music notes `.gtn`, music stand with 'DAY 66 ✓'.
// GTCAL(u,o)      = a cream wall calendar card with N numbered day cells (`.gtc` rects + `.gtk` ticks), used by kind `habit66`.
const GTROOM=(u,o)=>{o=o||{};const ok=o.ok;return `<defs><linearGradient id="${u}win" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1d3f"/><stop offset="1" stop-color="#2a3f72"/></linearGradient>
<radialGradient id="${u}lmp" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd98a" stop-opacity="${ok?.75:.35}"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>
<linearGradient id="${u}fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5a33"/><stop offset="1" stop-color="#5e3a1e"/></linearGradient></defs>
<rect x="-400" y="-400" width="1880" height="1700" fill="${ok?'#1f5a5a':'#173f45'}"/>
${[...Array(48)].map((_,i)=>`<rect x="${-400+i*40}" y="-400" width="6" height="1700" fill="#ffffff" opacity=".05"/>`).join('')}
<rect x="-400" y="1240" width="1880" height="40" fill="#e9dcc2"/>
<rect x="-400" y="1280" width="1880" height="900" fill="url(#${u}fl)"/>${[...Array(22)].map((_,i)=>`<path d="M${-400+i*90} 1280L${-900+i*140} 2180" stroke="#4e2f17" stroke-width="5" opacity=".6"/>`).join('')}
<ellipse cx="540" cy="1520" rx="560" ry="150" fill="#a8342e"/><ellipse cx="540" cy="1520" rx="500" ry="125" fill="none" stroke="#e7b44a" stroke-width="10" stroke-dasharray="26 18"/>
<g transform="translate(120 470)"><rect x="-30" y="-30" width="380" height="520" rx="10" fill="#efe4cc"/><rect x="0" y="0" width="320" height="460" fill="url(#${u}win)"/>
 <circle cx="250" cy="80" r="34" fill="#fff4cf"/><path d="M0 330L60 280L120 320L190 260L260 300L320 270V460H0Z" fill="#1a2a52"/>
 ${[[30,340],[90,350],[200,300],[250,330],[150,360]].map(([x,y],i)=>`<rect class="gtw" x="${x}" y="${y}" width="22" height="28" fill="#ffd27a" opacity=".8"/>`).join('')}
 <path d="M0 400Q160 370 320 400V460H0Z" fill="#eef4ff"/>
 <g class="gtsn" fill="#fff">${[...Array(26)].map((_,i)=>`<circle data-i="${i}" r="${3+(i*7)%5}"/>`).join('')}</g>
 <path d="M160 0V460M0 230H320" stroke="#efe4cc" stroke-width="16"/><rect x="-46" y="460" width="412" height="30" rx="6" fill="#efe4cc"/></g>
<path d="M60 430Q90 760 70 1010L150 1000Q120 720 140 430Z" fill="#d79a2b"/><path d="M500 430Q470 760 490 1010L410 1000Q440 720 420 430Z" fill="#d79a2b"/><rect x="40" y="410" width="480" height="24" rx="10" fill="#8a5a2b"/>
<g transform="translate(780 400)"><rect x="0" y="0" width="300" height="760" fill="#6b4224"/>${[0,1,2,3].map(r=>`<rect x="10" y="${180*r+170}" width="280" height="14" fill="#8a5a33"/>`+[...Array(7)].map((_,i)=>`<rect x="${18+i*38}" y="${180*r+70+((i*13)%30)}" width="${30}" height="${100-((i*13)%30)}" fill="${['#e94e3c','#f2c14e','#3a8fd8','#e8e1cf','#2f9e6f','#c2588f','#f08a3c'][(i+r)%7]}"/>`).join('')).join('')}
 <path d="M40 -10Q20 60 -10 120Q30 90 50 40Q60 110 30 170Q70 110 70 40Z" fill="#2f8a4e"/><rect x="20" y="-40" width="60" height="44" rx="8" fill="#c9673b"/></g>
<g transform="translate(300 900)"><circle r="12" fill="#c9a35a"/><path d="M0 0V-18" stroke="#c9a35a" stroke-width="8"/>${ok?`<path d="M-90 10Q-110 160 -100 330H100Q110 160 90 10Q40 -10 0 0Q-40 -10 -90 10Z" fill="#3c4f8a"/><path d="M-20 10L0 60L20 10" fill="#2b3a6a"/>`:''}</g>
<g transform="translate(960 1250)"><path d="M0 -380L-120 0H120Z" fill="#1f6b3e"/><path d="M0 -380L-90 -120H90Z" fill="#2a8a50"/><rect x="-20" y="0" width="40" height="40" fill="#7a4a24"/><path d="M0 -410l10 22 24 2-18 16 6 24-22-12-22 12 6-24-18-16 24-2Z" fill="#ffd21a"/>
 ${[...Array(14)].map((_,i)=>`<circle class="gtl" cx="${Math.sin(i*1.7)*((i*26)%100+10)}" cy="${-340+i*24}" r="9" fill="${['#ff5a5a','#ffd21a','#5ad1ff','#7dff8a'][i%4]}"/>`).join('')}</g>
<g transform="translate(70 640)"><circle cy="-20" r="380" fill="url(#${u}lmp)"/><path d="M0 60V620" stroke="#2b2b2b" stroke-width="12"/><path d="M-90 70L-56 -80H56L90 70Z" fill="${ok?'#ffd27a':'#c9a35a'}"/><ellipse cy="620" rx="70" ry="16" fill="#2b2b2b"/></g>`};
const GTGUIT=(u,o)=>{o=o||{};const R=o.rack;const body=`<path d="M0 -170C-70 -170 -110 -130 -110 -80C-110 -40 -80 -20 -84 10C-150 30 -190 90 -190 160C-190 260 -110 320 0 320C110 320 190 260 190 160C190 90 150 30 84 10C80 -20 110 -40 110 -80C110 -130 70 -170 0 -170Z" fill="url(#${u}gb)" stroke="#5a2e12" stroke-width="10"/>`;
 return `<defs><radialGradient id="${u}gb" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="${R?'#c79659':'#f2b766'}"/><stop offset="1" stop-color="${R?'#8a5a2b':'#b8652a'}"/></radialGradient></defs>
<g transform="translate(540 1100) scale(.82)">
 <path d="M-120 330L-160 470M120 330L160 470M0 300V470" stroke="#222" stroke-width="12" stroke-linecap="round"/><ellipse cy="472" rx="190" ry="20" fill="#000" opacity=".35"/>
 <rect x="-26" y="-640" width="52" height="520" rx="8" fill="#3a2414"/>${[...Array(12)].map((_,i)=>`<rect x="-26" y="${-610+i*42}" width="52" height="4" fill="#c9c2b6"/>`).join('')}
 <path d="M-40 -740H40L34 -630H-34Z" fill="#2a180c"/>${[0,1,2].map(i=>`<circle cx="-48" cy="${-720+i*34}" r="10" fill="#d8d2c4"/><circle cx="48" cy="${-720+i*34}" r="10" fill="#d8d2c4"/>`).join('')}
 ${body}<circle cy="20" r="60" fill="#1c0f06"/><circle cy="20" r="72" fill="none" stroke="#e8c27a" stroke-width="6"/><rect x="-70" y="200" width="140" height="22" rx="6" fill="#2a180c"/>
 <g class="gtst">${[-15,-9,-3,3,9,15].map(x=>`<path d="M${x} -735V210" stroke="${R?'#9a9488':'#f3ead8'}" stroke-width="2.4"/>`).join('')}</g>
 ${R?`<g opacity=".55"><path d="M-40 -745L-120 -800M-40 -745L-140 -730M-40 -745L-110 -690M-120 -800Q-125 -760 -140 -730Q-120 -705 -110 -690" stroke="#fff" stroke-width="2" fill="none"/></g>
 <g class="gtsw"><path d="M-20 -520Q-140 -500 -190 -380Q-230 -240 -200 -60L-110 -70Q-140 -240 -110 -360Q-80 -440 -20 -440Z" fill="#c8462f"/>${[0,1,2,3,4].map(i=>`<path d="M${-205+i*3} ${-330+i*60}L${-115+i*2} ${-340+i*60}" stroke="#f2c14e" stroke-width="18"/>`).join('')}<path d="M-200 -60l-6 40M-180 -62l-2 42M-160 -64l2 40M-140 -66l4 40M-120 -68l6 38" stroke="#c8462f" stroke-width="7"/></g>
 <path d="M-30 -600Q-200 -620 -230 -420Q-250 -160 -220 140L-40 120Q-70 -100 -20 -300Z" fill="#3c4f8a"/><path d="M30 -600Q200 -620 240 -420Q260 -160 230 140L60 120Q90 -100 30 -300Z" fill="#344680"/><path d="M-30 -600Q0 -560 30 -600L20 -470H-20Z" fill="#2b3a6a"/>
 ${[0,1,2,3].map(i=>`<circle cx="${(i%2?-1:1)*10}" cy="${-500+i*110}" r="9" fill="#1d2647"/>`).join('')}
 <g class="gthat"><path d="M-70 -760Q-70 -860 0 -860Q70 -860 70 -760Z" fill="#2f9e6f"/><rect x="-80" y="-775" width="160" height="34" rx="12" fill="#e8e1cf"/><circle cy="-880" r="30" fill="#e8e1cf"/></g>
 <g transform="translate(110 -690) rotate(12)"><path d="M0 0Q30 -60 60 0" stroke="#d9c9a8" stroke-width="8" fill="none"/><rect x="-30" y="0" width="120" height="150" rx="10" fill="#e7d3ac"/><text x="30" y="90" text-anchor="middle" font-family="Anton" font-size="40" fill="#8a5a2b">SHOP</text></g>
 <g transform="translate(70 200) rotate(-8)" opacity=".85"><rect x="-70" y="-60" width="140" height="120" fill="#f7e97a"/><text x="0" y="-12" text-anchor="middle" font-family="Comic Relief,'Inter Display'" font-size="28" fill="#6b5a1e">start</text><text x="0" y="28" text-anchor="middle" font-family="Comic Relief,'Inter Display'" font-size="28" fill="#6b5a1e">1 Jan!</text></g>
 <g class="gtd" fill="#fff">${[...Array(16)].map((_,i)=>`<circle data-i="${i}" r="${2+i%3}" opacity=".5"/>`).join('')}</g>`
 :`<path d="M-6 -30l26 -10 8 26 -26 10Z" fill="#e94e3c"/><g class="gtn" fill="#ffe7a8" font-family="'Inter Display'" font-size="70">${['♪','♫','♪','♬'].map((c,i)=>`<text data-i="${i}" x="0" y="0">${c}</text>`).join('')}</g>
 <g class="gtsh" opacity=".5"><path d="M-130 60Q-150 140 -120 220" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/></g>`}
</g>
${R?'':`<g transform="translate(780 1020)"><path d="M0 0V400M0 400L-60 460M0 400L60 460" stroke="#222" stroke-width="10"/><rect x="-120" y="-150" width="240" height="160" rx="8" fill="#f7f1e3" transform="rotate(-6)"/>
 <g transform="rotate(-6)">${[0,1,2,3].map(i=>`<path d="M-100 ${-120+i*22}H100" stroke="#8a8478" stroke-width="2"/>`).join('')}<text x="0" y="-12" text-anchor="middle" font-family="Anton" font-size="44" fill="#1f8f5b">DAY 66 ✓</text></g></g>`}`};
const GTCAL=(u,o)=>{const n=o.n||66,cols=o.cols||11,cw=o.cw||60,rh=o.rh||72,rows=Math.ceil(n/cols),W=cols*cw+60,H=rows*rh+190,x0=540-W/2,y0=(o.y||1000)-H/2;
 let g=`<g filter="drop-shadow(0 30px 40px rgba(0,0,0,.45))"><rect x="${x0}" y="${y0}" width="${W}" height="${H}" rx="22" fill="#f7f1e3"/><rect x="${x0}" y="${y0}" width="${W}" height="110" rx="22" fill="${o.head||'#e94e3c'}"/><rect x="${x0}" y="${y0+80}" width="${W}" height="30" fill="${o.head||'#e94e3c'}"/>
 ${[...Array(cols)].map((_,i)=>`<circle cx="${x0+50+i*((W-100)/(cols-1))}" cy="${y0+8}" r="10" fill="#c9c2b6"/><rect x="${x0+46+i*((W-100)/(cols-1))}" y="${y0-26}" width="8" height="36" rx="4" fill="#8a8478"/>`).join('')}
 <text x="540" y="${y0+76}" text-anchor="middle" font-family="Anton,'Inter Display'" font-size="54" letter-spacing="3" fill="#fff">${o.title||'1 JAN → 7 MAR'}</text></g>`;
 for(let i=0;i<n;i++){const c=i%cols,r=(i/cols)|0,x=x0+30+c*cw,y=y0+140+r*rh;g+=`<g class="gtcell" data-i="${i}" transform="translate(${x+cw/2} ${y+rh/2-8})"><rect class="gtc" x="${-cw/2+4}" y="${-rh/2+6}" width="${cw-8}" height="${rh-12}" rx="10" fill="#e8e1cf"/>
 <text x="0" y="12" text-anchor="middle" font-family="JetBrains Mono,monospace" font-weight="800" font-size="26" fill="#8a8478" class="gtnum">${i+1}</text><path class="gtk" d="M-14 0L-4 12L16 -12" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity="0"/></g>`}
 return g};
