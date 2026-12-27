// ---------- lampkit.js (2026-12-27 20:00 STORY 2 'Your bike light's been dead since November. So your flatmate rides next to you... holding the living-room lamp.') ----------
// LMSTREET(u,{ok}) = A RAINY CITY HIGH STREET AT NIGHT, front-on, vanishing point (540,1030): violet night sky with a hazy moon, far skyline with lit windows,
//   5 shop fronts across the back with NEON signs (NOODLES magenta, LAUNDRETTE cyan, 24/7 green, BIKES yellow with a 'LIGHTS' poster, PIZZA orange) + lit flats above
//   (one window has a waving silhouette .lmwv), a traffic light (.lmtl red/amber/green cycle), wet road with neon reflection smears (.lmrf flicker), puddles with
//   ripples (.lmrp), road dashes (.lmdash, streamed by U), a far car with tail lights (.lmcar), rain streaks (.lmrn, ok = lighter). Use for any night street / commute story.
// LMRIDER(o) = an ADULT cyclist front-on (re-dressed BKRIDER, same animated classes .bkcrb/.bklegl/.bklegr/.bkfl/.bkfr2/.bkarl/.bkarr/.bkhl/.bkhr/.vhd + PJFACE moods):
//   o {coat, coatD, helm, helmD, helmL, sk, skD, legs, braid (hair colour: two braids under the helmet), light: 'on' (glowing front light + flare .lmfl) | 'dead' (grey, empty lens) | none,
//   vest:1 reflective band}. Ground at y 0, helmet top ~ y -880.
// LMLAMP() = a living-room FLOOR LAMP held upright in a rider's right hand (local coords of LMRIDER: pole x 205, base -300, pleated mustard shade with tassels
//   around y -1180..-1050, warm glow .lmgl, light cone); LMLAMPBASE = [205,-300] (cable starts there).
(function(){const ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const R=i=>{const x=Math.sin(i*73.3+19.1)*43758.5453;return x-Math.floor(x)};window.LMR=R;
const SHOPS=[['NOODLES','#ff3dc8','#3a1440'],['LAUNDRETTE','#2ee8ff','#10304a'],['24/7','#3dff8a','#123a2a'],['BIKES','#ffd23f','#3a3010'],['PIZZA','#ff7a2a','#40180e']];
window.LMSTREET=(u,o={})=>{const ok=!!o.ok;
 let s=`<defs><linearGradient id="${u}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070a24"/><stop offset=".55" stop-color="#241552"/><stop offset="1" stop-color="#6a2a6e"/></linearGradient>
 <radialGradient id="${u}m"><stop offset="0" stop-color="#fff6d8" stop-opacity=".9"/><stop offset=".25" stop-color="#e8d8ff" stop-opacity=".35"/><stop offset="1" stop-color="#e8d8ff" stop-opacity="0"/></radialGradient>
 <linearGradient id="${u}r" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2048"/><stop offset="1" stop-color="#0d0b1e"/></linearGradient>
 <linearGradient id="${u}p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3060"/><stop offset="1" stop-color="#1a1636"/></linearGradient></defs>
 <rect x="-300" y="-300" width="1680" height="2600" fill="url(#${u}s)"/><circle cx="790" cy="330" r="190" fill="url(#${u}m)"/><circle cx="790" cy="330" r="46" fill="#fbf1d6" opacity=".92"/>`;
 // stars
 for(let i=0;i<40;i++)s+=`<circle cx="${(R(i)*1500-200)|0}" cy="${(R(i+50)*420-100)|0}" r="${1+R(i+9)*2.4}" fill="#fff" opacity="${.3+R(i+3)*.6}"/>`;
 // far skyline
 let sk='M-300 760';for(let i=0;i<22;i++){const x=-300+i*80,h=520+R(i+70)*200;sk+=`L${x} ${h}L${x+70} ${h}`}s+=`<path d="${sk}L1380 760V1000H-300Z" fill="#1a1238"/>`;
 for(let i=0;i<90;i++){const x=-280+R(i+200)*1640,y=560+R(i+300)*200;s+=`<rect class="lmsw" data-i="${i}" x="${x|0}" y="${y|0}" width="9" height="12" fill="#ffd98a" opacity="${.25+R(i)*.6}"/>`}
 // shop fronts across the back (y 560..1010)
 SHOPS.forEach(([nm,nc,bg],i)=>{const x=-180+i*292,w=270;
  s+=`<rect x="${x}" y="560" width="${w}" height="460" fill="${['#3a2a5a','#2e2850','#3c2448','#2a2c52','#40264a'][i]}"/>`;
  // flats upstairs: 2 windows
  [0,1].forEach(k=>{const wx=x+30+k*125,lit=R(i*3+k)>.25;s+=`<rect x="${wx}" y="600" width="90" height="110" rx="4" fill="${lit?'#ffcf7a':'#141030'}"/>${ln(`M${wx+45} 600V710M${wx} 655H${wx+90}`,'#2a1e44',6)}<rect x="${wx-8}" y="706" width="106" height="12" fill="#1c1636"/>`;
   if(lit)s+=`<path d="M${wx} 600Q${wx+20} 650 ${wx+8} 710H${wx}Z" fill="#c2405a" opacity=".8"/>`});
  if(i==1)s+=`<g class="lmwv" transform="translate(${x+200} 700)"><path d="M-26 10Q-26 -30 0 -32Q26 -30 26 10Z" fill="#2a1e44"/><circle cy="-46" r="20" fill="#2a1e44"/><g class="lmwh">${ln('M20 -20L40 -60','#2a1e44',10)}</g></g>`;
  // shop sign + neon
  s+=`<rect x="${x+12}" y="745" width="${w-24}" height="62" rx="8" fill="${bg}"/><text x="${x+w/2}" y="792" text-anchor="middle" font-family="Anton,'Inter Display'" font-size="${nm.length>7?34:44}" fill="none" stroke="${nc}" stroke-width="7" opacity=".35" class="lmnn" data-i="${i}">${nm}</text><text x="${x+w/2}" y="792" text-anchor="middle" font-family="Anton,'Inter Display'" font-size="${nm.length>7?34:44}" fill="#fff" stroke="${nc}" stroke-width="2" class="lmnn" data-i="${i}">${nm}</text>`;
  // shop window glowing + display
  s+=`<rect x="${x+22}" y="830" width="${w-44}" height="150" rx="6" fill="${nc}" opacity=".22"/><rect x="${x+22}" y="830" width="${w-44}" height="150" rx="6" fill="none" stroke="#120c24" stroke-width="8"/>`;
  if(nm=='BIKES')s+=`<g transform="translate(${x+90} 950) scale(.55)"><circle cx="-60" r="44" fill="none" stroke="#120c24" stroke-width="9"/><circle cx="60" r="44" fill="none" stroke="#120c24" stroke-width="9"/>${ln('M-60 0L-10 -60H40L60 0M-10 -60L10 0L40 -60','#e8304a',9)}</g><g transform="translate(${x+200} 900) rotate(4)"><rect x="-44" y="-50" width="88" height="96" fill="#fff6c8"/><text y="-14" text-anchor="middle" font-family="Anton" font-size="22" fill="#e8304a">LIGHTS</text><text y="22" text-anchor="middle" font-family="Anton" font-size="26" fill="#120c24">IN STOCK</text></g>`;
  if(nm=='NOODLES')s+=`<g transform="translate(${x+135} 935)"><ellipse rx="56" ry="18" fill="#fff"/><path d="M-56 0Q0 60 56 0Z" fill="#e8304a"/>${ln('M-20 -4Q-10 -50 10 -80M0 -6Q10 -46 28 -76','#ffe08a',5)}<g class="lmst">${ln('M-20 -30Q-30 -60 -14 -90','#fff',4,'opacity=".5"')}</g></g>`;
  if(nm=='LAUNDRETTE')[0,1,2].forEach(k=>s+=`<g transform="translate(${x+70+k*65} 915)"><rect x="-28" y="-40" width="56" height="80" rx="6" fill="#e8eef8"/><circle cy="6" r="20" fill="#2a6aa8"/><circle class="lmdr" data-i="${k}" cx="0" cy="6" r="10" fill="#9fd8ff"/></g>`);
  if(nm=='24/7')s+=`<g transform="translate(${x+135} 920)">${[0,1,2].map(k=>`<rect x="-90" y="${-50+k*36}" width="180" height="10" fill="#1a4a30"/>${[0,1,2,3,4,5].map(j=>`<rect x="${-84+j*29}" y="${-70+k*36}" width="20" height="22" fill="${['#ff3d6e','#ffd23f','#2ee8ff','#fff','#3dff8a'][(j+k)%5]}"/>`).join('')}`).join('')}</g>`;
  if(nm=='PIZZA')s+=`<g transform="translate(${x+135} 915)"><circle r="46" fill="#ffb03a"/><circle r="38" fill="#ffd86a"/>${[0,1,2,3,4].map(k=>`<circle cx="${Math.cos(k*1.3)*22|0}" cy="${Math.sin(k*1.3)*22|0}" r="7" fill="#c8202a"/>`).join('')}</g>`;
  // awning lip
  s+=`<rect x="${x}" y="1008" width="${w}" height="14" fill="#120c24"/>`});
 // pavement + kerb
 s+=`<path d="M-300 1022H1380V2300H-300Z" fill="url(#${u}p)"/><path d="M-300 1022H1380V1036H-300Z" fill="#5a5088"/>`;
 // road toward the camera
 s+=`<path d="M470 1036L610 1036L1500 2300H-420Z" fill="url(#${u}r)"/><path d="M470 1036L-420 2300" stroke="#c9c2e8" stroke-width="10" opacity=".6"/><path d="M610 1036L1500 2300" stroke="#c9c2e8" stroke-width="10" opacity=".6"/>`;
 // neon reflections on the wet road + pavement
 SHOPS.forEach(([nm,nc],i)=>{const x=-180+i*292+135,rx=540+(x-540)*1.0;s+=`<path class="lmrf" data-i="${i}" d="M${x-30} 1040Q${x-20+(x-540)*.3} 1400 ${x-60+(x-540)*1.1} 1900H${x+60+(x-540)*1.1}Q${x+20+(x-540)*.3} 1400 ${x+30} 1040Z" fill="${nc}" opacity=".16"/>`});
 s+=`<g class="lmdash">${[...Array(8)].map((_,i)=>`<path data-i="${i}" fill="#fff6c8" opacity=".85"/>`).join('')}</g>`;
 // puddles with ripples
 [[200,1500,120],[900,1640,150],[330,1820,170],[760,1260,80]].forEach(([x,y,w],i)=>{s+=`<ellipse cx="${x}" cy="${y}" rx="${w}" ry="${w*.22}" fill="#6a5aa8" opacity=".35"/>${[0,1].map(k=>`<ellipse class="lmrp" data-i="${i*2+k}" cx="${x}" cy="${y}" rx="10" ry="3" fill="none" stroke="#d8d0ff" stroke-width="3"/>`).join('')}`});
 // traffic light (left) + a far car
 s+=`<g transform="translate(150 1030)"><rect x="-8" y="-330" width="16" height="330" fill="#14102a"/><rect x="-30" y="-460" width="60" height="150" rx="12" fill="#14102a"/>${['#ff3d3d','#ffb020','#3dff8a'].map((c,k)=>`<circle class="lmtl" data-i="${k}" cy="${-430+k*45}" r="17" fill="${c}" opacity=".2"/>`).join('')}</g>`;
 s+=`<g class="lmcar"><rect x="-46" y="-30" width="92" height="40" rx="10" fill="#1d1836"/><rect x="-36" y="-52" width="72" height="26" rx="8" fill="#1d1836"/><circle cx="-30" cy="-10" r="8" fill="#ff2a3a"/><circle cx="30" cy="-10" r="8" fill="#ff2a3a"/><ellipse cx="0" cy="22" rx="60" ry="8" fill="#ff2a3a" opacity=".25"/></g>`;
 // rain
 s+=`<g class="lmrnG" opacity="${ok?.35:.8}">${[...Array(110)].map((_,i)=>`<path class="lmrn" data-i="${i}" d="M0 0l-8 ${36+R(i+5)*30}" stroke="#cfd6ff" stroke-width="${2+R(i)*2}" stroke-linecap="round" opacity="${.35+R(i+1)*.5}"/>`).join('')}</g>`;
 return s};
// ---------- adult rider: re-dress BKRIDER ----------
window.LMRIDER=(o={})=>{let s=BKRIDER({});
 const rep=(a,b)=>{if(b)s=s.split(a).join(b)};
 rep('#ff7a1a',o.coat);rep('#d85a08',o.coatD);rep('#13a37a',o.helm);rep('#0c7a5a',o.helmD);rep('#7fe0b8',o.helmL);rep('#c98658',o.sk);rep('#a96b40',o.skD);rep('#3f7fe0',o.legs);
 s=s.replace(/<g transform="translate\(118 -392\) rotate\(14\)">[\s\S]*?<\/g>/,'');
 // reflective band / scarf on the coat
 if(o.vest)s=s.replace('<path class="bkarl"',`<path d="M-110 -470Q0 -446 110 -470V-440Q0 -416 -110 -440Z" fill="#eaff6a"/><path class="bkarl"`);
 // braids under the helmet (inserted inside the head group, before the head)
 if(o.braid)s=s.replace('<g class="vhd" transform="translate(0 -706)">',`<g class="vhd" transform="translate(0 -706)"><g class="lmbr">${ln('M-86 -30Q-110 60 -96 150','#1d1018',26)}${ln('M86 -30Q110 60 96 150','#1d1018',26)}<circle cx="-96" cy="158" r="12" fill="${o.bead||'#ffd23f'}"/><circle cx="96" cy="158" r="12" fill="${o.bead||'#ffd23f'}"/></g>`);
 // front light on the stem
 if(o.light){const on=o.light=='on';s+=`<g transform="translate(0 -352)"><rect x="-30" y="-20" width="60" height="40" rx="12" fill="#1b1a3a"/><circle r="15" fill="${on?'#fffbe0':'#4a4a5a'}"/>${on?`<g class="lmfl"><circle r="70" fill="#fff6c0" opacity=".35"/><circle r="140" fill="#fff6c0" opacity=".14"/>${[0,1,2,3,4,5].map(k=>ln(`M${Math.cos(k*1.05)*30|0} ${Math.sin(k*1.05)*30|0}L${Math.cos(k*1.05)*120|0} ${Math.sin(k*1.05)*120|0}`,'#fff8d0',6,'opacity=".5"')).join('')}</g>`:ln('M-8 -8L8 8M8 -8L-8 8','#2a2a3a',4)}</g>`}
 return s};
window.LMLAMPBASE=[205,-300];
window.LMLAMP=()=>`<g class="lmlp"><path d="M205 -1060L120 -260H290Z" fill="#ffe7a0" opacity=".10"/><circle class="lmgl" cx="205" cy="-1100" r="230" fill="#ffd98a" opacity=".22"/><circle cx="205" cy="-1100" r="120" fill="#ffe7a8" opacity=".3"/>
 <rect x="196" y="-1080" width="18" height="780" rx="8" fill="#c9a24a"/>${ln('M199 -1080V-300','#f0d48a',4)}<ellipse cx="205" cy="-300" rx="62" ry="16" fill="#8a6a2a"/><ellipse cx="205" cy="-306" rx="62" ry="16" fill="#c9a24a"/>
 <circle cx="205" cy="-1068" r="26" fill="#fffbe0"/>
 <g class="lmsh"><path d="M140 -1190H270L320 -1050H90Z" fill="#e0a020"/>${[...Array(9)].map((_,k)=>ln(`M${150+k*15} -1190L${100+k*27} -1050`,'#c47a10',3)).join('')}<path d="M140 -1190H270L320 -1050H90Z" fill="url(#lmshg)" opacity=".0"/>
 <rect x="86" y="-1056" width="238" height="12" rx="4" fill="#9e2f2a"/>${[...Array(10)].map((_,k)=>`<g class="lmts" data-i="${k}" transform="translate(${96+k*24} -1046)">${ln('M0 0V22','#9e2f2a',3)}<circle cy="26" r="5" fill="#9e2f2a"/></g>`).join('')}</g></g>`;
})();
