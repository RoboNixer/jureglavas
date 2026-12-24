// TICKETKIT (2026-12-24 18:00 FUN FACT 2 '£106 million in Premium Bond prizes, unclaimed' -> Gran's £50 cheque dies on your fridge):
// TKBOND(u) blue PRIZE NOTICE; TKCHEQUE(u,o) Gran's £50 cheque (+ card tag unless o.tag===0); TKMAGNET(col,emoji); TKTABLE md 'fridge' = mint fridge door.
// TKTABLE(u,md) background world 1080x1920: md 'night' = a dark navy newsagent counter at night (bokeh shop lights, a pen, coins, a rubber band, receipt roll);
//   'wrap' = Christmas morning torn RED wrapping paper with gold stars, curled ribbon, tree-light bokeh; 'drawer' = THE KITCHEN JUNK DRAWER from above
//   (oak drawer box, batteries, takeaway menus, string ball, keys, tape, rubber bands, birthday candles, a takeaway chopstick pack);
//   'spa' = a calm spa shelf in sage + cream (rolled towels, candle, eucalyptus, stones).
// TKTICKET(u) a LOTTERY slip (pink + white, numbers in circles `.tkn` data-i 0..6, header, barcode), centred at 0,0, ~760x440.
// TKVOUCHER(u,o) a cream GIFT VOUCHER with gold foil border, satin ribbon + bow, 'SPA DAY FOR TWO', tag on a string ('Merry Christmas! x Gran').
// Reuse for any 'a ticket / voucher / coupon / gift card / parking ticket / receipt nobody checked' fact or story.
(function(){const rn=i=>{const x=Math.sin(i*73.1+17.3)*43758.5453;return x-Math.floor(x)};
const ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const bok=(n,o,cols,y0,y1,r0,r1,op)=>[...Array(n)].map((_,i)=>`<circle class="tkbk" data-i="${i+o}" cx="${(rn(i+o)*1300-110).toFixed(0)}" cy="${(y0+rn(i+o+.3)*(y1-y0)).toFixed(0)}" r="${(r0+rn(i+o+.6)*(r1-r0)).toFixed(0)}" fill="${cols[i%cols.length]}" opacity="${op}"/>`).join('');
window.TKTABLE=(u,md)=>{
 if(md=='wrap'){const st=[...Array(46)].map((_,i)=>{const x=rn(i+3)*1200-60,y=rn(i+9)*2000-40,s=10+rn(i+5)*16;return `<path transform="translate(${x.toFixed(0)} ${y.toFixed(0)}) rotate(${(rn(i)*90).toFixed(0)})" d="M0 -${s}L${s*.3} -${s*.3}L${s} 0L${s*.3} ${s*.3}L0 ${s}L-${s*.3} ${s*.3}L-${s} 0L-${s*.3} -${s*.3}Z" fill="#f6c453" opacity=".9"/>`}).join('');
  return `<defs><radialGradient id="${u}w" cx=".5" cy=".45" r=".8"><stop offset="0" stop-color="#d8283a"/><stop offset="1" stop-color="#6e0d1a"/></radialGradient></defs><rect x="-300" y="-300" width="1680" height="2520" fill="url(#${u}w)"/>${st}
  <g class="tkbks">${bok(18,40,['#ffd36b','#ff8f6b','#9fe8b0','#fff1c2'],-80,520,30,80,.32)}</g>
  <path d="M-60 1500 L220 1380 L360 1460 L520 1340 L700 1450 L860 1350 L1140 1470 L1140 2100 L-60 2100Z" fill="#f4ead6"/><path d="M-60 1500 L220 1380 L360 1460 L520 1340 L700 1450 L860 1350 L1140 1470" stroke="#d9c9a8" stroke-width="6" fill="none"/>
  ${ln('M90 1210 C 180 1120, 120 1040, 230 990 S 330 900, 300 840','#f6c453',16)}${ln('M960 520 C 880 600, 1000 660, 900 740 S 820 840, 880 900','#2f8f5a',14)}${ln('M150 300 C 260 360, 200 420, 300 460','#2f8f5a',12)}`}
 if(md=='drawer'){const bat=(x,y,r)=>`<g transform="translate(${x} ${y}) rotate(${r})"><rect x="-70" y="-22" width="140" height="44" rx="10" fill="#1f2a36"/><rect x="-70" y="-22" width="50" height="44" rx="10" fill="#e8a91c"/><rect x="70" y="-10" width="10" height="20" rx="3" fill="#b9c2cc"/></g>`;
  const menu=(x,y,r,c,t)=>`<g transform="translate(${x} ${y}) rotate(${r})"><rect x="-170" y="-230" width="340" height="460" rx="8" fill="${c}"/><rect x="-140" y="-200" width="280" height="90" rx="6" fill="#fff" opacity=".9"/><text x="0" y="-140" text-anchor="middle" style="font:900 46px 'Inter Display'" fill="${c}">${t}</text>${[0,1,2,3,4,5].map(i=>`<rect x="-130" y="${-80+i*46}" width="${180+rn(i+x)*80}" height="16" rx="8" fill="#fff" opacity=".55"/>`).join('')}</g>`;
  return `<defs><linearGradient id="${u}o" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b7834e"/><stop offset="1" stop-color="#7a4f2a"/></linearGradient><linearGradient id="${u}i" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a3a1f"/><stop offset=".12" stop-color="#8a5f37"/><stop offset="1" stop-color="#9c6d40"/></linearGradient></defs>
  <rect x="-300" y="-300" width="1680" height="2520" fill="url(#${u}o)"/>${[...Array(26)].map((_,i)=>ln(`M-300 ${-200+i*95} C 300 ${-160+i*95}, 700 ${-240+i*95}, 1400 ${-190+i*95}`,'#6b4322',3,'opacity=".35"')).join('')}
  <rect x="40" y="240" width="1000" height="1460" rx="26" fill="url(#${u}i)" stroke="#4a2e16" stroke-width="16"/>
  ${menu(300,560,-8,'#d23a2c','PIZZA')}${menu(800,1380,7,'#2b6c4f','NOODLES')}${menu(250,1360,-4,'#f0a23a','KEBAB')}
  ${bat(780,420,-24)}${bat(860,520,12)}${bat(190,1000,70)}
  <g transform="translate(860 1000)"><circle r="78" fill="#d6c29a"/>${[0,1,2,3,4,5].map(i=>ln(`M${-70+i*24} -50 Q 0 ${-20+i*14} ${70-i*20} 60`,'#a88f62',5)).join('')}</g>
  <g transform="translate(560 1580) rotate(-12)"><circle r="54" fill="#9aa4ae"/><circle r="30" fill="#8a5f37"/></g>
  <g transform="translate(700 300) rotate(20)">${ln('M0 0 L150 0','#c0c6cc',14)}<circle cx="-24" r="30" fill="none" stroke="#c0c6cc" stroke-width="12"/>${ln('M110 0 L110 22 M135 0 L135 18','#c0c6cc',10)}</g>
  ${[0,1,2].map(i=>`<ellipse cx="${560+i*60}" cy="${1520-i*40}" rx="60" ry="34" fill="none" stroke="#c2452f" stroke-width="7" transform="rotate(${i*30} ${560+i*60} ${1520-i*40})"/>`).join('')}
  ${[0,1,2,3].map(i=>`<g transform="translate(${130+i*34} ${700+i*8}) rotate(${-10+i*6})"><rect x="-8" y="-70" width="16" height="140" rx="6" fill="${['#ff7aa8','#6cc7ff','#ffd34d','#8be38f'][i]}"/></g>`).join('')}
  <rect x="40" y="240" width="1000" height="1460" rx="26" fill="none" stroke="#000" stroke-opacity=".25" stroke-width="40"/>`}
 if(md=='fridge'){const mag=(x,y,c,t)=>`<g transform="translate(${x} ${y})"><circle r="30" fill="${c}"/><circle r="30" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="4"/><text y="10" text-anchor="middle" style="font:30px 'Noto Color Emoji'">${t}</text></g>`;
  return `<defs><linearGradient id="${u}f" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#bfe3d6"/><stop offset=".5" stop-color="#dff3ea"/><stop offset="1" stop-color="#a9d4c4"/></linearGradient></defs>
  <rect x="-300" y="-300" width="1680" height="2520" fill="#f2c9a9"/>${[...Array(30)].map((_,i)=>`<rect x="${-300+i*60}" y="-300" width="30" height="2520" fill="#ecbd98" opacity=".6"/>`).join('')}
  <rect x="20" y="80" width="1040" height="1900" rx="60" fill="url(#${u}f)"/><rect x="20" y="80" width="1040" height="1900" rx="60" fill="none" stroke="#8fbfae" stroke-width="10"/>
  <rect x="980" y="260" width="34" height="520" rx="17" fill="#d9ece5" stroke="#8fbfae" stroke-width="4"/><path d="M40 1640 H1040" stroke="#8fbfae" stroke-width="8"/>
  <g transform="translate(250 380) rotate(-6)"><rect x="-150" y="-130" width="300" height="260" fill="#fff"/>${[0,1,2,3].map(i=>`<rect x="-120" y="${-90+i*50}" width="${150+((i*37)%90)}" height="12" rx="6" fill="#9ab"/>`).join('')}<text x="0" y="-100" text-anchor="middle" style="font:700 30px 'Comic Relief','Inter'" fill="#c42f45">SHOPPING</text></g>${mag(250,250,'#ffd34d','🍋')}
  <g transform="translate(800 420) rotate(5)"><rect x="-140" y="-170" width="280" height="340" fill="#fff8e6"/><circle cx="-30" cy="-40" r="60" fill="#ffd34d"/><path d="M-120 120 Q -40 20 40 120 T 130 110" stroke="#3fae6a" stroke-width="16" fill="none"/><path d="M60 -110 l40 90 l-80 0z" fill="#e5432d"/><text y="150" text-anchor="middle" style="font:700 24px 'Comic Relief','Inter'" fill="#555">by Mia, 6</text></g>${mag(800,260,'#e5432d','🎄')}
  <g transform="translate(230 1500) rotate(4)"><rect x="-140" y="-110" width="280" height="220" fill="#d23a2c"/><text x="0" y="-40" text-anchor="middle" style="font:900 44px 'Inter Display'" fill="#fff">PIZZA</text>${[0,1,2].map(i=>`<rect x="-110" y="${0+i*30}" width="200" height="12" rx="6" fill="#fff" opacity=".6"/>`).join('')}</g>${mag(230,1400,'#3fae6a','🍕')}
  <g transform="translate(830 1520) rotate(-3)"><rect x="-130" y="-150" width="260" height="300" fill="#fff"/><rect x="-130" y="-150" width="260" height="60" fill="#5b8def"/>${[...Array(20)].map((_,i)=>`<rect x="${-115+(i%5)*48}" y="${-75+Math.floor(i/5)*52}" width="36" height="40" fill="#eef2fb"/>`).join('')}</g>${mag(830,1380,'#5b8def','📅')}`}
 if(md=='spa'){return `<defs><linearGradient id="${u}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dfe9dc"/><stop offset="1" stop-color="#a9c2ac"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="2520" fill="url(#${u}s)"/>
  <g class="tkbks">${bok(14,70,['#fff7e0','#ffe2a8'],-80,700,40,110,.35)}</g>
  <rect x="-300" y="1420" width="1680" height="40" fill="#c9b38f"/><rect x="-300" y="1460" width="1680" height="800" fill="#ece3d2"/>
  ${[0,1,2].map(i=>`<g transform="translate(${170+i*110} ${1330-i*10})"><ellipse rx="70" ry="80" fill="${['#fffaf0','#e9d8c2','#fffaf0'][i]}"/><circle r="30" fill="none" stroke="#d8c7ae" stroke-width="6"/></g>`).join('')}
  <g transform="translate(900 1300)"><rect x="-60" y="-60" width="120" height="140" rx="14" fill="#f4efe4"/><path class="tkfl" d="M0 -64 C -16 -90, -6 -118, 0 -134 C 8 -116, 18 -90, 0 -64Z" fill="#ffb94a"/><circle cy="-96" r="60" fill="#ffd27a" opacity=".25"/></g>
  ${ln('M760 1420 C 740 1300, 790 1220, 770 1120','#6f8f6a',8)}${[0,1,2,3,4,5].map(i=>`<ellipse cx="${770+(i%2?24:-24)}" cy="${1380-i*44}" rx="24" ry="14" fill="#8fb08a"/>`).join('')}
  <ellipse cx="600" cy="1430" rx="70" ry="22" fill="#6b6f6a"/><ellipse cx="610" cy="1400" rx="52" ry="18" fill="#8a8e88"/><ellipse cx="604" cy="1374" rx="34" ry="12" fill="#a5a8a2"/>`}
 // night newsagent counter
 return `<defs><radialGradient id="${u}n" cx=".5" cy=".55" r=".75"><stop offset="0" stop-color="#1d2a5c"/><stop offset="1" stop-color="#070a1c"/></radialGradient><linearGradient id="${u}c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1d3d"/><stop offset="1" stop-color="#120c1f"/></linearGradient></defs>
 <rect x="-300" y="-300" width="1680" height="2520" fill="url(#${u}n)"/>
 <g class="tkbks">${bok(22,1,['#ff5fa2','#ffd36b','#5fd3ff','#ff9a5c'],-120,620,24,90,.38)}</g>
 <rect x="-300" y="640" width="1680" height="1600" fill="url(#${u}c)"/><rect x="-300" y="640" width="1680" height="10" fill="#ffd36b" opacity=".35"/>
 ${[...Array(9)].map((_,i)=>ln(`M${-300+i*220} 650 L${-500+i*260} 2200`,'#3a2a52',3,'opacity=".6"')).join('')}
 <g transform="translate(180 1560) rotate(-30)"><rect x="-150" y="-12" width="300" height="24" rx="12" fill="#e6e6ef"/><rect x="110" y="-12" width="40" height="24" rx="6" fill="#ff5fa2"/><path d="M-150 -12 L-190 0 L-150 12Z" fill="#c9c9d6"/></g>
 ${[0,1,2].map(i=>`<g transform="translate(${830+i*46} ${1540+i*22})"><ellipse rx="44" ry="16" fill="#8a6a1c"/><ellipse cy="-6" rx="44" ry="16" fill="#e0b443"/><ellipse cy="-6" rx="30" ry="10" fill="none" stroke="#b78a22" stroke-width="3"/></g>`).join('')}
 <g transform="translate(860 760) rotate(14)"><rect x="-60" y="-40" width="120" height="420" fill="#f2efe6"/>${[0,1,2,3,4,5,6].map(i=>`<rect x="-44" y="${-20+i*52}" width="${50+rn(i+20)*40}" height="10" rx="5" fill="#b9b5aa"/>`).join('')}</g>`};
window.TKTICKET=u=>{const nums=[7,19,23,31,44],st=[2,9];
 const c=(x,v,i,star)=>`<g class="tkn" data-i="${i}" transform="translate(${x} 40)"><circle class="tkc" r="46" fill="#fff" stroke="${star?'#f2a900':'#d63384'}" stroke-width="6"/>${star?`<path d="M0 -40L11 -13L40 -13L17 5L26 34L0 16L-26 34L-17 5L-40 -13L-11 -13Z" class="tks" fill="none" stroke="#f2a900" stroke-width="3" opacity=".5"/>`:''}<text y="17" text-anchor="middle" style="font:900 48px 'Inter Display'" fill="#2a0f22">${v}</text></g>`;
 return `<g class="tkt"><rect x="-384" y="-214" width="768" height="440" rx="22" fill="#000" opacity=".35" transform="translate(14 22)"/>
 <rect x="-380" y="-220" width="760" height="440" rx="22" fill="#fff6fa"/><rect x="-380" y="-220" width="760" height="110" rx="22" fill="#e83e8c"/><rect x="-380" y="-140" width="760" height="30" fill="#e83e8c"/>
 <text x="-340" y="-148" style="font:900 52px 'Inter Display';letter-spacing:.04em" fill="#fff">LOTTERY</text><text x="340" y="-148" text-anchor="end" style="font:800 28px 'JetBrains Mono',monospace;letter-spacing:.06em" fill="#ffe3f0">FRI 08 JUN 2012</text>
 <text x="-340" y="-62" style="font:800 24px 'JetBrains Mono',monospace;letter-spacing:.1em" fill="#a0577e">LINE A · 5 NUMBERS + 2 STARS</text>
 ${nums.map((v,i)=>c(-312+i*104,v,i,0)).join('')}${st.map((v,i)=>c(208+i*104,v,5+i,1)).join('')}
 <text x="-340" y="140" style="font:700 22px 'JetBrains Mono',monospace;letter-spacing:.08em" fill="#a0577e">CLAIM WITHIN 180 DAYS OF THE DRAW</text>
 <g transform="translate(-340 160)">${[...Array(46)].map((_,i)=>`<rect x="${i*14}" y="0" width="${rn(i+7)>.5?8:4}" height="40" fill="#2a0f22"/>`).join('')}</g>
 <text x="340" y="196" text-anchor="end" style="font:700 22px 'JetBrains Mono',monospace" fill="#a0577e">No. 0612-4471-08</text>
 <rect class="tkyel" x="-380" y="-220" width="760" height="440" rx="22" fill="#c98a2a" opacity="0" style="mix-blend-mode:multiply"/></g>`};
window.TKVOUCHER=(u,o)=>{o=o||{};return `<g class="tkv"><rect x="-364" y="-204" width="728" height="420" rx="18" fill="#000" opacity=".35" transform="translate(14 22)"/>
 <defs><linearGradient id="${u}g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f7d77a"/><stop offset=".5" stop-color="#b8862b"/><stop offset="1" stop-color="#f3d27a"/></linearGradient></defs>
 <rect x="-360" y="-210" width="720" height="420" rx="18" fill="#fbf4e6"/><rect x="-336" y="-186" width="672" height="372" rx="12" fill="none" stroke="url(#${u}g)" stroke-width="6"/><rect x="-322" y="-172" width="644" height="344" rx="8" fill="none" stroke="url(#${u}g)" stroke-width="2"/>
 <text x="-290" y="-110" style="font:800 26px 'JetBrains Mono',monospace;letter-spacing:.24em" fill="#9a7a3a">GIFT VOUCHER</text>
 <text x="-290" y="-30" style="font:900 70px/1 'Inter Display';letter-spacing:-.02em" fill="#1f3b2f">SPA DAY</text><text x="-290" y="40" style="font:900 70px/1 'Inter Display';letter-spacing:-.02em" fill="#1f3b2f">FOR TWO</text>
 <text x="-290" y="110" style="font:700 26px Inter" fill="#6b5a3a">Valid 12 months from 25 Dec 2026</text><text x="-290" y="150" style="font:700 22px 'JetBrains Mono',monospace" fill="#9a7a3a">No. 004217</text>
 <rect x="180" y="-210" width="54" height="420" fill="#b3263a"/><rect x="190" y="-210" width="8" height="420" fill="#d6455a"/>
 <g transform="translate(207 -120)"><path d="M0 0 C -70 -60, -120 -20, -90 20 C -60 50, -20 20, 0 0Z" fill="#c42f45"/><path d="M0 0 C 70 -60, 120 -20, 90 20 C 60 50, 20 20, 0 0Z" fill="#c42f45"/><path d="M0 0 L-40 110 L-20 104 L-10 124Z M0 0 L40 110 L20 104 L10 124Z" fill="#a51f33"/><circle r="20" fill="#d6455a"/></g>
 ${o.tag===0?'':`<g class="tktg" transform="translate(300 150)">${ln('M-80 -250 C -40 -150, -20 -80, 0 -30','#c9a46a',4)}<g transform="rotate(-8)"><path d="M-70 -30 L50 -30 L80 0 L50 30 L-70 30Z" fill="#fff" stroke="#c9a46a" stroke-width="3"/><circle cx="48" r="7" fill="none" stroke="#c9a46a" stroke-width="3"/><text x="-12" y="-4" text-anchor="middle" style="font:700 19px 'Comic Relief','Inter'" fill="#b3263a">Merry Christmas!</text><text x="-12" y="20" text-anchor="middle" style="font:700 19px 'Comic Relief','Inter'" fill="#1f3b2f">x Gran</text></g></g>`}
 <rect class="tkyel" x="-360" y="-210" width="720" height="420" rx="18" fill="#a8863f" opacity="0" style="mix-blend-mode:multiply"/>
 <g class="tkdust" opacity="0">${[...Array(40)].map((_,i)=>`<circle cx="${(rn(i+90)*700-350).toFixed(0)}" cy="${(rn(i+91)*400-200).toFixed(0)}" r="${(2+rn(i+92)*5).toFixed(1)}" fill="#efe6d6"/>`).join('')}</g></g>`};

window.TKBOND=u=>`<g class="tkt"><rect x="-374" y="-224" width="748" height="448" rx="16" fill="#000" opacity=".35" transform="translate(14 22)"/>
 <defs><pattern id="${u}gu" width="26" height="26" patternUnits="userSpaceOnUse"><path d="M0 13 Q6.5 0 13 13 T26 13" stroke="#cfe3dc" stroke-width="2" fill="none"/></pattern></defs>
 <rect x="-370" y="-230" width="740" height="460" rx="16" fill="#f3f8f5"/><rect x="-370" y="-230" width="740" height="460" rx="16" fill="url(#${u}gu)" opacity=".9"/>
 <rect x="-370" y="-230" width="740" height="104" rx="16" fill="#1d4e89"/><rect x="-370" y="-150" width="740" height="24" fill="#1d4e89"/>
 <text x="-330" y="-163" style="font:900 46px 'Inter Display';letter-spacing:.05em" fill="#fff">PRIZE NOTICE</text><text x="330" y="-163" text-anchor="end" style="font:800 24px 'JetBrains Mono',monospace;letter-spacing:.06em" fill="#bcd6ff">PREMIUM BOND</text>
 <text x="-330" y="-74" style="font:800 24px 'JetBrains Mono',monospace;letter-spacing:.1em" fill="#4a6b8a">BOND No. 12AB 345678</text>
 <text x="-330" y="20" style="font:900 74px 'Inter Display';letter-spacing:-.02em" fill="#13294b">YOU'VE WON</text>
 <g class="tkn" data-i="0" transform="translate(230 0)"><circle class="tkc" r="88" fill="#fff" stroke="#e0a91c" stroke-width="8"/><text y="24" text-anchor="middle" style="font:400 76px Anton,'Inter Display'" fill="#13294b">£25</text></g>
 <text x="-330" y="110" style="font:700 26px Inter" fill="#4a6b8a">Claim your prize · it's waiting for you</text>
 <g transform="translate(-330 140)">${[...Array(40)].map((_,i)=>`<rect x="${i*15}" y="0" width="${Math.sin(i*7.3)>0?8:4}" height="40" fill="#13294b"/>`).join('')}</g>
 <rect class="tkyel" x="-370" y="-230" width="740" height="460" rx="16" fill="#c98a2a" opacity="0" style="mix-blend-mode:multiply"/></g>`;
window.TKCHEQUE=(u,o)=>{o=o||{};return `<g class="tkv"><rect x="-374" y="-184" width="748" height="368" rx="12" fill="#000" opacity=".35" transform="translate(14 22)"/>
 <defs><linearGradient id="${u}cq" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e8f1fb"/><stop offset="1" stop-color="#d4e4f5"/></linearGradient></defs>
 <rect x="-370" y="-190" width="740" height="380" rx="12" fill="url(#${u}cq)"/>${[...Array(12)].map((_,i)=>`<path d="M-370 ${-170+i*32} q 92 -14 185 0 t 185 0 t 185 0 t 185 0" stroke="#c4d6ec" stroke-width="2" fill="none"/>`).join('')}
 <text x="-336" y="-136" style="font:900 30px 'Inter Display';letter-spacing:.06em" fill="#1d4e89">HIGH STREET BANK</text><text x="336" y="-136" text-anchor="end" style="font:700 28px 'JetBrains Mono',monospace" fill="#1d4e89">25 DEC 2026</text>
 <text x="-336" y="-66" style="font:700 24px Inter" fill="#4a6b8a">Pay</text>${ln('M-280 -62 H 200','#8aa6c8',3)}<text x="-270" y="-72" style="font:700 40px 'Comic Relief','Inter'" fill="#20335c">my favourite grandchild</text>
 <text x="-336" y="4" style="font:700 24px Inter" fill="#4a6b8a">the sum of</text>${ln('M-200 8 H 120','#8aa6c8',3)}<text x="-190" y="-2" style="font:700 40px 'Comic Relief','Inter'" fill="#20335c">Fifty pounds only</text>
 <rect x="150" y="-40" width="190" height="70" rx="8" fill="#fff" stroke="#1d4e89" stroke-width="4"/><text x="245" y="12" text-anchor="middle" style="font:900 44px 'Inter Display'" fill="#20335c">£50.00</text>
 <text x="330" y="100" text-anchor="end" style="font:700 48px 'Comic Relief','Inter'" fill="#20335c">Gran x</text>${ln('M110 112 H 340','#8aa6c8',3)}
 <text x="-336" y="160" style="font:700 26px 'JetBrains Mono',monospace;letter-spacing:.12em" fill="#4a6b8a">⑆004217⑆ 20-00-00 ⑈ 01234567</text>
 ${o.tag===0?'':`<g class="tktg" transform="translate(-250 -230) rotate(-10)"><rect x="-120" y="-44" width="240" height="88" rx="10" fill="#c42f45"/><rect x="-110" y="-34" width="220" height="68" rx="6" fill="none" stroke="#f6c453" stroke-width="3"/><text y="-2" text-anchor="middle" style="font:700 26px 'Comic Relief','Inter'" fill="#fff">Merry Christmas!</text><text y="28" text-anchor="middle" style="font:700 24px 'Comic Relief','Inter'" fill="#ffe7a8">love, Gran x</text></g>`}
 <rect class="tkyel" x="-370" y="-190" width="740" height="380" rx="12" fill="#a8863f" opacity="0" style="mix-blend-mode:multiply"/>
 <g class="tkdust" opacity="0">${[...Array(40)].map((_,i)=>`<circle cx="${(rn(i+90)*700-350).toFixed(0)}" cy="${(rn(i+91)*360-180).toFixed(0)}" r="${(2+rn(i+92)*5).toFixed(1)}" fill="#efe6d6"/>`).join('')}</g></g>`};
window.TKMAGNET=(c,e)=>`<g><circle r="46" fill="#000" opacity=".25" transform="translate(6 10)"/><circle r="46" fill="${c}"/><circle r="46" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="5"/><text y="18" text-anchor="middle" style="font:50px var(--emoji),'Noto Color Emoji'">${e}</text></g>`;
})();
