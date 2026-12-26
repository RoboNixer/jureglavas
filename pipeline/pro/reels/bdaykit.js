// BDAYKIT (2026-12-26 20:00 STORY 2 'Your sister's birthday is the 27th... so every year she gets a candle in a roast potato.'):
// a PLUM DINING ROOM on a snowy night between Christmas and New Year: gold-diamond wallpaper, sash window onto a snowy street with lit houses,
// blinking fairy lights, a sideboard with a lamp + framed photos, bunting. `miss` = 'MERRY CHRISTMAS' bunting with a paper 'BIRTHDAY' taped over
// CHRISTMAS + a table of cold leftovers with ONE candle in a roast potato; `ok` = 'HAPPY BIRTHDAY ELLA' bunting, bobbing balloons, a real cake + a present.
// Reuse: any 'birthday / party / dinner that went wrong vs right' story. BDPOT() = the candle-in-a-potato prop on its own.
(function(){const K='#1b1a3a',ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const R=i=>{const x=Math.sin(i*91.7+47.3)*43758.5453;return x-Math.floor(x)};
const FLAG=['#e8304a','#ffd23f','#2ec27e','#3a86ff','#ff8ab0','#ff8a1f'];
window.BDROOM=(u,o={})=>{const ok=!!o.ok;
 let g=`<defs><radialGradient id="${u}l" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd58a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd58a" stop-opacity="0"/></radialGradient>
 <linearGradient id="${u}n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1738"/><stop offset="1" stop-color="#34407a"/></linearGradient>
 <pattern id="${u}p" width="90" height="90" patternUnits="userSpaceOnUse"><rect width="90" height="90" fill="#4a1f4f"/><path d="M45 6L84 45L45 84L6 45Z" fill="none" stroke="#c99a3a" stroke-width="3" opacity=".55"/><circle cx="45" cy="45" r="6" fill="#c99a3a" opacity=".5"/></pattern></defs>`;
 g+=`<rect x="-200" y="-200" width="1480" height="1400" fill="url(#${u}p)"/>`;
 // picture rail + dado
 g+=`<rect x="-200" y="300" width="1480" height="16" fill="#2a0f2e"/><rect x="-200" y="1060" width="1480" height="1100" fill="#2a1430"/>${[...Array(12)].map((_,i)=>`<rect x="${-180+i*124}" y="1090" width="104" height="170" rx="8" fill="#351a3c" stroke="#1d0b20" stroke-width="4"/>`).join('')}<rect x="-200" y="1050" width="1480" height="26" fill="#1d0b20"/>`;
 // snowy night window (x 600..930)
 g+=`<rect x="600" y="380" width="330" height="480" rx="8" fill="url(#${u}n)"/><circle cx="860" cy="450" r="30" fill="#fff4cf"/><circle cx="860" cy="450" r="70" fill="#fff4cf" opacity=".12"/>`;
 g+=[0,1,2].map(i=>{const x=610+i*108,h=150+(i%2)*50;return `<path d="M${x} 860V${860-h}L${x+50} ${820-h}L${x+100} ${860-h}V860Z" fill="#232c52"/><path d="M${x-4} ${862-h}L${x+50} ${816-h}L${x+104} ${862-h}" stroke="#eef4ff" stroke-width="12" fill="none"/>${[0,1].map(j=>`<rect class="bdwn" data-i="${i*2+j}" x="${x+16+j*44}" y="${880-h+20}" width="24" height="30" fill="#ffd36b"/>`).join('')}`}).join('');
 g+=`<rect x="600" y="820" width="330" height="40" fill="#eef4ff"/><g class="bdsn">${[...Array(20)].map((_,i)=>`<circle data-i="${i}" r="${3+R(i)*3}" fill="#fff"/>`).join('')}</g>`;
 g+=`<rect x="588" y="368" width="354" height="504" rx="12" fill="none" stroke="#f3e6d6" stroke-width="22"/>${ln('M765 380V860M600 620H930','#f3e6d6',12)}<rect x="570" y="868" width="390" height="26" rx="6" fill="#f3e6d6"/>`;
 // curtains
 g+=`<g class="bdcu" style="transform-origin:575px 340px"><path d="M520 340Q560 620 520 900H600Q620 620 600 340Z" fill="#b8243a"/>${ln('M548 360Q570 620 548 880','#8a1a2c',6)}</g><g class="bdcu" style="transform-origin:955px 340px"><path d="M1010 340Q970 620 1010 900H930Q910 620 930 340Z" fill="#b8243a"/>${ln('M982 360Q960 620 982 880','#8a1a2c',6)}</g>${ln('M500 340H1030','#c99a3a',12)}`;
 // framed photos + sideboard lamp on the left wall
 const fr=(x,y,w,h,c1,c2)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#d9a437"/><rect x="${x+12}" y="${y+12}" width="${w-24}" height="${h-24}" fill="${c1}"/><circle cx="${x+w/2}" cy="${y+h*.45}" r="${w*.16}" fill="${c2}"/><path d="M${x+w*.22} ${y+h-12}Q${x+w/2} ${y+h*.55} ${x+w*.78} ${y+h-12}Z" fill="${c2}"/>`;
 g+=fr(150,470,170,210,'#f4c27a','#7a3a2a')+fr(345,500,130,160,'#9ad0ec','#2a4a6a')+fr(210,710,110,130,'#c9f0d0','#3a6a3a');
 g+=`<path d="M60 1000H500V1050H60Z" fill="#6a3a1e"/><rect x="60" y="990" width="440" height="20" rx="6" fill="#8a5028"/><g transform="translate(150 990)"><rect x="-10" y="-120" width="20" height="120" fill="#c99a3a"/><path d="M-60 -120L-36 -210H36L60 -120Z" fill="#ffe0a0"/><circle cy="-160" r="160" fill="url(#${u}l)"/></g>`;
 g+=`<g transform="translate(400 990)"><rect x="-40" y="-60" width="80" height="60" rx="8" fill="#2ec27e"/><path d="M-40 -34H40M0 -60V0" stroke="#ffd23f" stroke-width="10"/><path d="M0 -60Q-30 -90 -12 -96Q0 -80 0 -60Q0 -80 12 -96Q30 -90 0 -60Z" fill="#ffd23f"/></g>`;
 // fairy lights across the top
 g+=ln('M-60 250Q540 340 1140 250','#1d0b20',4)+[...Array(16)].map((_,i)=>{const x=-40+i*76,y=250+Math.sin((x+60)/1200*Math.PI)*90;return `<circle class="bdfl" data-i="${i}" cx="${x}" cy="${y+12}" r="10" fill="${FLAG[i%6]}"/>`}).join('');
 // bunting: MERRY CHRISTMAS with BIRTHDAY taped over CHRISTMAS | HAPPY BIRTHDAY ELLA
 const words=ok?['HAPPY','BIRTHDAY','ELLA!']:['MERRY','CHRISTMAS'];
 let bx=120,by=ok?380:350;const flags=[];words.forEach((w,wi)=>{[...w].forEach((ch,ci)=>{flags.push([bx,ch,wi,ci]);bx+=ok?32:34});bx+=ok?26:30});
 const W=bx-120,sx=ok?(840-W)/2+120:60;
 g+=`<g class="bdbn" transform="translate(${sx-120} ${ok?-40:0})">${ln(`M100 ${by-6}Q${100+W/2} ${by+40} ${120+W} ${by-6}`,'#f3e6d6',4)}`;
 flags.forEach(([x,ch,wi,ci],k)=>{const yy=by+Math.sin((x-100)/W*Math.PI)*22,w=ok?30:32;g+=`<g class="bdfg" data-i="${k}" style="transform-origin:${x}px ${yy}px"><path d="M${x-w/2} ${yy}H${x+w/2}L${x} ${yy+(ok?58:62)}Z" fill="${FLAG[k%6]}"/><text x="${x}" y="${yy+(ok?30:32)}" text-anchor="middle" font-family="Anton" font-size="${ok?24:26}" fill="#fff">${ch}</text></g>`});
 if(!ok){const c=flags.filter(f=>f[2]==1),x0=c[0][0]-30,x1=c[c.length-1][0]+30;g+=`<g transform="rotate(-4 ${(x0+x1)/2} ${by+40})"><rect x="${x0}" y="${by+6}" width="${x1-x0}" height="58" fill="#fffbe8"/><text x="${(x0+x1)/2}" y="${by+50}" text-anchor="middle" font-family="Caveat,'Comic Relief',cursive" font-size="48" fill="#e8304a" font-weight="700">BIRTHDAY</text><rect x="${x0-14}" y="${by}" width="40" height="18" fill="#f2e6b0" opacity=".85" transform="rotate(-20 ${x0} ${by})"/><rect x="${x1-26}" y="${by}" width="40" height="18" fill="#f2e6b0" opacity=".85" transform="rotate(20 ${x1} ${by})"/></g>`}
 g+=`</g>`;
 if(ok)g+=[[180,560,'#e8304a'],[930,520,'#ffd23f'],[1000,680,'#3a86ff'],[110,700,'#2ec27e']].map(([x,y,c],i)=>`<g class="bdbal" data-i="${i}"><path d="M${x} ${y+70}Q${x+14} ${y+160} ${x-6} ${y+260}" stroke="#f3e6d6" stroke-width="3" fill="none"/><ellipse cx="${x}" cy="${y}" rx="52" ry="64" fill="${c}"/><ellipse cx="${x-18}" cy="${y-22}" rx="12" ry="18" fill="#fff" opacity=".35"/><path d="M${x-8} ${y+64}H${x+8}L${x} ${y+76}Z" fill="${c}"/></g>`).join('');
 return g};
// the candle in a roast potato (reusable prop), drawn at 0,0 = plate centre
window.BDPOT=(s=1)=>`<g transform="scale(${s})"><ellipse cx="0" cy="8" rx="120" ry="30" fill="#e7e1d6"/><ellipse cx="0" cy="2" rx="96" ry="22" fill="#fbf7ef"/>
 <path d="M-54 -2Q-62 -46 -18 -58Q30 -66 52 -36Q66 -10 40 6Q0 16 -40 8Z" fill="#d79a3a"/><path d="M-40 -34Q-10 -54 30 -46" stroke="#f0c060" stroke-width="10" fill="none" stroke-linecap="round"/><circle cx="-20" cy="-20" r="5" fill="#a8641c"/><circle cx="24" cy="-14" r="4" fill="#a8641c"/>
 <path d="M60 0Q90 -8 100 4" stroke="#7a4a1a" stroke-width="10" fill="none" stroke-linecap="round" opacity=".6"/>
 <rect x="-6" y="-126" width="12" height="72" fill="#7ad0ff"/>${[0,1,2,3].map(i=>`<path d="M-6 ${-118+i*18}L6 ${-110+i*18}" stroke="#fff" stroke-width="4"/>`).join('')}
 <circle cy="-150" r="44" fill="#ffd36b" opacity=".2"/><path class="bdfx" style="transform-origin:0 -128px" d="M0 -164Q12 -144 0 -128Q-12 -144 0 -164Z" fill="#ff9a1f"/><path d="M0 -154Q5 -142 0 -132Q-5 -142 0 -154Z" fill="#fff3a0"/></g>`;
window.BDTABLE=(mode)=>{let g=`<path d="M60 1380H1020L1060 1620H20Z" fill="#fbf7ef"/><path d="M60 1380H1020" stroke="#e6dfd0" stroke-width="6"/>${[...Array(9)].map((_,i)=>ln(`M${100+i*110} 1390Q${110+i*110} 1500 ${80+i*116} 1620`,'#ece5d6',4)).join('')}<path d="M300 1380H780L800 1620H280Z" fill="#c8243a" opacity=".85"/>`;
 if(mode=='ok'){g+=`<g transform="translate(540 1392)"><ellipse rx="170" ry="28" fill="#e7e1d6"/><rect x="-140" y="-150" width="280" height="150" rx="18" fill="#7a3a1e"/><rect x="-140" y="-150" width="280" height="48" rx="18" fill="#fff4e8"/><path d="M-140 -110Q-110 -80 -80 -110Q-50 -80 -20 -110Q10 -80 40 -110Q70 -80 100 -110Q120 -86 140 -110" stroke="#fff4e8" stroke-width="16" fill="none"/><text y="-36" text-anchor="middle" font-family="Caveat,'Comic Relief',cursive" font-weight="700" font-size="60" fill="#ffd23f">Ella ♥</text>${[-100,-60,-20,20,60,100].map((x,i)=>`<rect x="${x-6}" y="-210" width="12" height="60" fill="${FLAG[i]}"/><circle cx="${x}" cy="-228" r="30" fill="#ffd36b" opacity=".2"/><path class="bdfx" style="transform-origin:${x}px -212px" d="M${x} -246Q${x+11} -228 ${x} -212Q${x-11} -228 ${x} -246Z" fill="#ff9a1f"/>`).join('')}</g>`;
  g+=`<g class="bdgf" transform="translate(830 1400)"><rect x="-70" y="-110" width="140" height="110" rx="8" fill="#3a86ff"/><rect x="-12" y="-110" width="24" height="110" fill="#ffd23f"/><path d="M0 -110Q-60 -160 -30 -170Q0 -150 0 -110Q0 -150 30 -170Q60 -160 0 -110Z" fill="#ffd23f"/></g>`;
  g+=`<g transform="translate(250 1404) rotate(-8)"><rect x="-60" y="-80" width="120" height="80" rx="4" fill="#fff"/><text y="-30" text-anchor="middle" font-family="Anton" font-size="30" fill="#e8304a">HAPPY</text><text y="-4" text-anchor="middle" font-family="Anton" font-size="18" fill="#3a86ff">BIRTHDAY!</text></g>`}
 else{// cold leftovers: turkey carcass, sprouts, gravy boat, a crumpled cracker, the potato with a candle
  g+=`<g transform="translate(250 1396)"><ellipse rx="150" ry="30" fill="#e7e1d6"/><path d="M-110 -10Q-120 -100 -20 -110Q90 -112 110 -20Z" fill="#c98a4a"/>${[-70,-30,10,50,86].map(x=>ln(`M${x} -14Q${x+6} -70 ${x+2} -96`,'#f3e6c8',12)).join('')}<path d="M100 -40L150 -90" stroke="#f3e6c8" stroke-width="14" stroke-linecap="round"/><circle cx="154" cy="-96" r="12" fill="#f3e6c8"/></g>`;
  g+=`<g transform="translate(830 1398)"><ellipse rx="96" ry="22" fill="#e7e1d6"/>${[[-40,-14],[-10,-20],[22,-12],[50,-18],[-24,-34],[10,-38],[38,-34]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="17" fill="#5f8a2e"/><path d="M${x-10} ${y}Q${x} ${y-12} ${x+10} ${y}" stroke="#8ab84a" stroke-width="4" fill="none"/>`).join('')}</g>`;
  g+=`<g transform="translate(700 1430) rotate(14)"><path d="M-80 -16H80V16H-80Z" fill="#e8304a"/><path d="M-80 -16L-110 -30V30L-80 16ZM80 -16L118 -34V36L80 16Z" fill="#c81e3a"/>${ln('M-40 -16V16M40 -16V16','#ffd23f',5)}</g>`;
  g+=`<g transform="translate(400 1440)"><path d="M-50 0Q-50 -40 0 -40H40Q70 -40 80 -60Q70 0 40 0Z" fill="#fbf7ef" stroke="#e0d6c4" stroke-width="4"/><ellipse cx="0" cy="-38" rx="44" ry="8" fill="#8a4a1a"/></g>`;
  g+=`<g class="bdpot" transform="translate(540 1418)">${BDPOT(1.05)}</g>`}
 return g};
})();
