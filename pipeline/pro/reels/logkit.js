// LOGKIT (2026-12-24 14:00 HALF-HALF 'Christmas Eve. You forgot the logs. So the fire is on the telly... and it's buffering.'):
// LOGROOM(u,o) = A COSY LIVING ROOM ON CHRISTMAS EVE, one SVG string in 1080x1920 world coords for the `split` kind's `art` (use with `nophone`:1 and `anim`:'LOGANIM'):
//   bottle-green damask wallpaper, snowy night sash window (moon, roofs, falling snow), cream stone fireplace with a mantel (garland, three named stockings, carriage clock),
//   a small tree with blinking bulbs, plum velvet sofa with YOU + partner, a rug and a dachshund.
//   o.fire 0 = NO LOGS: empty cold hearth with a cobweb, a TV on a stand in front of it playing a 'Cosy Fire 4K · 10 hours' video frozen on a BUFFERING spinner,
//     both of you under one tartan blanket (YOU in a red bobble hat), breath clouds, partner points the remote, the dog stares at the telly with its head tilted.
//   o.fire 1 = a real crackling log fire + glow + a full log basket, you both in Christmas jumpers with steaming mugs, the dog asleep on the rug in front of the fire.
//   o.my / o.pm = PJFACE moods for YOU / partner (cheese|nerv|wow|dead|sideL|sideR), o.pct = buffering percent text.
//   Good framing: artF [540,1080], artS .95 (heads ~y 930, TV y 900-1090, dog y 1260-1380). Animate with `anim`:'LOGANIM' (flames, spinner, breath, tail, shiver, snow, bulbs, steam).
// LOGBASKET(s) = a wicker basket of split logs (standalone prop). LOGDOG(sleep) = the dachshund.
(function(){
const rn=i=>{const x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const HEAD=(sk,br,lip,hair,cls)=>`<g class="${cls}">${hair[0]||''}<path d="M-76 -10Q-78 -84 0 -86Q78 -84 76 -10Q78 82 0 88Q-78 82 -76 -10Z" fill="${sk}"/><circle cx="-78" cy="6" r="14" fill="${sk}"/><circle cx="78" cy="6" r="14" fill="${sk}"/>${PJFACE(br,sk,lip)}<circle cx="-52" cy="34" r="14" fill="#ff7a7a" opacity=".35"/><circle cx="52" cy="34" r="14" fill="#ff7a7a" opacity=".35"/>${hair[1]||''}</g>`;
const LOG=(x,y,w,r,c='#7a4a26')=>`<g transform="translate(${x} ${y}) rotate(${r})"><rect x="${-w/2}" y="-22" width="${w}" height="44" rx="22" fill="${c}"/><path d="M${-w/2+20} -10H${w/2-30}M${-w/2+40} 8H${w/2-20}" stroke="#4a2a12" stroke-width="5" stroke-linecap="round" opacity=".6"/><ellipse cx="${w/2-4}" cy="0" rx="16" ry="22" fill="#e8c08a"/><ellipse cx="${w/2-4}" cy="0" rx="8" ry="12" fill="none" stroke="#b8864a" stroke-width="3"/></g>`;
window.LOGBASKET=(s=1)=>`<g transform="scale(${s})"><path d="M-110 -60H110L90 60H-90Z" fill="#b8863f"/>${[-40,-20,0,20,40].map(y=>`<path d="M-104 ${y}H104" stroke="#8a5a22" stroke-width="6" opacity=".7"/>`).join('')}${LOG(-40,-80,150,-8)}${LOG(30,-92,140,10,'#8a5530')}${LOG(-10,-120,130,-3,'#6e4020')}<path d="M-90 -60Q0 -190 90 -60" stroke="#8a5a22" stroke-width="12" fill="none"/></g>`;
window.LOGDOG=(sleep)=>sleep?`<g><ellipse cx="0" cy="40" rx="150" ry="18" fill="#000" opacity=".22"/><path d="M-130 20Q-130 -40 -40 -44Q80 -50 120 0Q130 36 60 40H-100Q-130 40 -130 20Z" fill="#8a4a1e"/><ellipse cx="110" cy="-6" rx="56" ry="42" fill="#9a5424"/><path d="M84 -30Q60 30 92 40Q110 6 100 -30Z" fill="#5e2e10"/><path d="M128 -10Q140 -4 150 -10" stroke="#1a0a04" stroke-width="5" fill="none"/><circle cx="160" cy="2" r="9" fill="#1a0a04"/><g class="lgtl" style="transform-box:fill-box;transform-origin:100% 50%"><path d="M-128 10Q-180 0 -200 -26" stroke="#8a4a1e" stroke-width="16" fill="none" stroke-linecap="round"/></g><text class="lgz" x="150" y="-70" style="font:800 46px 'Inter Display'" fill="#fff" opacity=".85">z</text><text class="lgz" x="186" y="-110" style="font:800 34px 'Inter Display'" fill="#fff" opacity=".6">z</text></g>`
 :`<g><ellipse cx="0" cy="96" rx="150" ry="18" fill="#000" opacity=".25"/><g class="lgtl" style="transform-box:fill-box;transform-origin:100% 90%"><path d="M-120 10Q-170 -20 -176 -70" stroke="#8a4a1e" stroke-width="16" fill="none" stroke-linecap="round"/></g>
 <path d="M-130 30Q-130 -30 -40 -30H70Q130 -30 130 30Q130 60 90 60H-100Q-130 60 -130 30Z" fill="#8a4a1e"/><path d="M-110 50V100M-80 50V100M70 50V100M100 50V100" stroke="#7a3e14" stroke-width="20" stroke-linecap="round"/>
 <g class="lghd" style="transform-box:fill-box;transform-origin:20% 90%"><g transform="translate(120 -40)"><ellipse cx="0" cy="0" rx="56" ry="50" fill="#9a5424"/><path d="M30 4Q90 6 96 26Q90 44 34 36Z" fill="#9a5424"/><circle cx="98" cy="26" r="11" fill="#1a0a04"/><circle cx="16" cy="-8" r="10" fill="#1a0a04"/><circle cx="19" cy="-11" r="3.5" fill="#fff"/><path d="M-40 -30Q-70 40 -30 60Q-10 20 -14 -34Z" fill="#5e2e10"/><text x="-20" y="-80" style="font:900 64px 'Inter Display'" fill="#ffd23f">?</text></g></g></g>`;
const BULBC=['#ffd23f','#ff4058','#3ad07a','#4aa8ff'];
window.LOGROOM=(u,o={})=>{const fire=!!o.fire;
 const mood=(c,m)=>`.${u}${c} .md{display:none}.${u}${c} .md[data-m="${m}"]{display:inline}`;
 const damask=`<pattern id="${u}dm" width="120" height="160" patternUnits="userSpaceOnUse"><rect width="120" height="160" fill="${fire?'#1f5a45':'#24433f'}"/><path d="M60 20Q90 50 60 80Q30 50 60 20ZM60 80Q76 104 60 140Q44 104 60 80ZM0 100Q20 120 0 150M120 100Q100 120 120 150" fill="${fire?'#2a6b53':'#2c4f4a'}"/></pattern>`;
 const tartan=`<pattern id="${u}tt" width="80" height="80" patternUnits="userSpaceOnUse"><rect width="80" height="80" fill="#b3202f"/><path d="M0 20H80M0 56H80M20 0V80M56 0V80" stroke="#1c3a2a" stroke-width="12" opacity=".8"/><path d="M0 38H80M38 0V80" stroke="#ffd23f" stroke-width="3" opacity=".8"/></pattern>`;
 const jumper=(id,a,b)=>`<pattern id="${id}" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="60" height="60" fill="${a}"/><path d="M30 10L36 22L30 34L24 22Z M8 48H52" stroke="${b}" stroke-width="5" fill="none"/></pattern>`;
 const snow=Array.from({length:26},(_,i)=>`<circle class="lgsn" data-x="${(160+rn(i)*250).toFixed(0)}" data-y="${(560+rn(i+40)*300).toFixed(0)}" data-s="${(30+rn(i+80)*50).toFixed(0)}" cx="0" cy="0" r="${(3+rn(i+9)*4).toFixed(1)}" fill="#fff" opacity=".9"/>`).join('');
 const bulbs=Array.from({length:14},(_,i)=>`<circle class="lgb" cx="${(560+i*28+rn(i)*6).toFixed(0)}" cy="${(800+Math.sin(i*.9)*12).toFixed(0)}" r="8" fill="${BULBC[i%4]}"/>`).join('');
 const tbulbs=Array.from({length:12},(_,i)=>`<circle class="lgb" cx="${(990+(rn(i+60)-.5)*(40+i*12)).toFixed(0)}" cy="${(700+i*38).toFixed(0)}" r="9" fill="${BULBC[(i+1)%4]}"/>`).join('');
 // stockings
 const sock=(x,c,nm)=>`<g transform="translate(${x} 800)"><path d="M-26 0H26V90Q26 120 50 130Q60 150 30 156H-10Q-30 156 -30 120V0Z" fill="${c}"/><rect x="-32" y="-6" width="64" height="30" rx="8" fill="#fff"/><text y="16" text-anchor="middle" style="font:700 20px Caveat" fill="#7a1420">${nm}</text></g>`;
 const flames=`<g class="lgfire"><circle class="lgglow" cx="740" cy="1100" r="260" fill="url(#${u}gl)"/>${LOG(740,1150,200,-6)}${LOG(720,1130,170,10,'#8a5530')}
  ${[[690,1120,70,1],[745,1110,95,1.2],[800,1124,64,.9],[720,1130,50,.7],[770,1128,56,.8]].map(([x,y,h,k],i)=>`<g transform="translate(${x} ${y})"><g class="lgfl" data-k="${i}" style="transform-box:fill-box;transform-origin:50% 100%"><path d="M0 0Q${-34*k} ${-h*.4} 0 ${-h}Q${34*k} ${-h*.4} 0 0Z" fill="#ff8a1f"/><path d="M0 0Q${-18*k} ${-h*.3} 0 ${-h*.62}Q${18*k} ${-h*.3} 0 0Z" fill="#ffd23f"/></g></g>`).join('')}</g>`;
 const tv=`<g><rect x="690" y="1090" width="14" height="110" fill="#1b1b22"/><rect x="776" y="1090" width="14" height="110" fill="#1b1b22"/><rect x="640" y="1190" width="200" height="16" rx="6" fill="#1b1b22"/>
  <rect x="566" y="884" width="348" height="214" rx="12" fill="#0d0d12"/><rect x="578" y="896" width="324" height="182" fill="#1a0c06"/>
  ${Array.from({length:30},(_,i)=>{const cx=600+(i%10)*28,cy=1030-Math.floor(i/10)*26-rn(i)*18;return `<rect x="${cx}" y="${cy.toFixed(0)}" width="26" height="${(24+rn(i+5)*30).toFixed(0)}" fill="${['#7a2a08','#b8460e','#d06a14'][i%3]}" opacity=".7"/>`}).join('')}
  <rect x="578" y="896" width="324" height="182" fill="#000" opacity=".45"/>
  <g transform="translate(740 975)"><circle r="44" fill="none" stroke="#fff" stroke-opacity=".3" stroke-width="12"/><g class="lgsp" style="transform-box:view-box;transform-origin:740px 975px"><path d="M0 -44A44 44 0 0 1 44 0" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/></g></g>
  <rect x="590" y="904" width="210" height="30" rx="6" fill="#000" opacity=".55"/><text x="600" y="926" style="font:700 19px Inter" fill="#fff">🔥 Cosy Fire 4K · 10 hours</text>
  <text x="740" y="1044" text-anchor="middle" style="font:800 22px Inter" fill="#fff">Buffering… ${o.pct||'12%'}</text><rect x="590" y="1062" width="300" height="6" rx="3" fill="#fff" opacity=".25"/><rect x="590" y="1062" width="36" height="6" rx="3" fill="#ff2d2d"/><circle cx="626" cy="1065" r="7" fill="#ff2d2d"/></g>`;
 const cobweb=`<path d="M630 960L700 1000M630 960L660 1030M630 960L620 1040M648 972Q640 990 634 994M670 986Q650 1010 640 1012" stroke="#cfd6e0" stroke-width="2" fill="none" opacity=".7"/><ellipse cx="760" cy="1170" rx="80" ry="12" fill="#6b6b70" opacity=".8"/>`;
 // people
 const sky='#8d5a3b',skp='#f4c9ac';
 const youHair=fire?[`<path d="M-80 -20Q-90 -110 0 -112Q90 -110 80 -20Q60 -70 0 -76Q-60 -70 -80 -20Z" fill="#141010"/><circle cx="0" cy="-118" r="40" fill="#141010"/>`,'']:[`<path d="M-80 -20Q-90 -110 0 -112Q90 -110 80 -20Z" fill="#141010"/>`,`<path d="M-90 -36Q-92 -132 0 -134Q92 -132 90 -36Z" fill="#c8243a"/><rect x="-96" y="-50" width="192" height="34" rx="16" fill="#fff"/><circle class="lgpom" cx="0" cy="-140" r="30" fill="#fff"/>`];
 const pHair=[`<path d="M-80 -16Q-84 -104 0 -108Q84 -104 80 -16Q70 -66 0 -72Q-70 -66 -80 -16Z" fill="#c2611e"/>`,`<path d="M-74 20Q-70 104 0 110Q70 104 74 20Q50 70 0 66Q-50 70 -74 20Z" fill="#c2611e"/><g fill="none" stroke="#2a2a2a" stroke-width="6"><circle cx="-34" cy="-6" r="30"/><circle cx="34" cy="-6" r="30"/><path d="M-4 -6H4"/></g>`];
 const bodyCold=`<path d="M70 1080Q60 1004 250 1004Q300 1016 340 1006Q470 1000 520 1060L540 1250H60Z" fill="url(#${u}tt)"/><path d="M80 1240Q300 1270 540 1240" stroke="#8a1424" stroke-width="10" fill="none"/>${Array.from({length:12},(_,i)=>`<path d="M${70+i*40} 1240V1272" stroke="#b3202f" stroke-width="7"/>`).join('')}
  <g transform="translate(480 1100)"><rect x="-10" y="-16" width="70" height="32" rx="10" fill="#1b1b22" transform="rotate(-14)"/><circle cx="-6" cy="6" r="22" fill="${skp}"/><circle cx="56" cy="-14" r="5" fill="#ff2d2d"/></g>`;
 const bodyWarm=`<path d="M110 1240V1080Q110 1000 240 990Q330 1000 340 1080V1240Z" fill="url(#${u}jy)"/><path d="M330 1240V1080Q330 1000 430 994Q530 1000 530 1080V1240Z" fill="url(#${u}jp)"/>
  ${[[300,1120],[380,1124]].map(([x,y],i)=>`<g transform="translate(${x} ${y})"><circle cx="${i?14:-14}" cy="12" r="22" fill="${i?skp:sky}"/><rect x="-26" y="-38" width="52" height="58" rx="10" fill="${i?'#fff':'#ffd23f'}"/><path d="M26 -24Q48 -20 44 0Q40 12 26 10" stroke="${i?'#fff':'#ffd23f'}" stroke-width="9" fill="none"/><g class="lgst"><path d="M-8 -50Q-20 -70 -6 -90Q6 -108 -4 -126M12 -50Q2 -74 14 -92" stroke="#fff" stroke-width="5" fill="none" opacity=".55" stroke-linecap="round"/></g></g>`).join('')}
  <path d="M60 1150Q110 1120 130 1180L120 1250H60Z" fill="url(#${u}tt)" opacity=".9"/>`;
 const breath=fire?'':[[300,960],[440,962]].map(([x,y],i)=>`<g class="lgbr" data-i="${i}" data-x="${x}" data-y="${y}"><circle cx="0" cy="0" r="18" fill="#fff" opacity=".55"/><circle cx="20" cy="-10" r="14" fill="#fff" opacity=".45"/><circle cx="8" cy="-26" r="11" fill="#fff" opacity=".35"/></g>`).join('');
 return `<defs>${damask}${tartan}${jumper(u+'jy','#c8243a','#fff')}${jumper(u+'jp','#1f7a45','#fff')}
 <linearGradient id="${u}sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e1838"/><stop offset="1" stop-color="#3a4a7a"/></linearGradient>
 <radialGradient id="${u}gl"><stop offset="0" stop-color="#ffb347" stop-opacity=".9"/><stop offset=".5" stop-color="#ff8a1f" stop-opacity=".35"/><stop offset="1" stop-color="#ff8a1f" stop-opacity="0"/></radialGradient>
 <radialGradient id="${u}tvg"><stop offset="0" stop-color="#9ab8ff" stop-opacity=".35"/><stop offset="1" stop-color="#9ab8ff" stop-opacity="0"/></radialGradient>
 <style>${mood('Y',o.my||(fire?'cheese':'nerv'))}${mood('P',o.pm||(fire?'cheese':'sideL'))}</style></defs>
 <rect width="1080" height="1920" fill="url(#${u}dm)"/>
 <rect x="0" y="0" width="1080" height="60" fill="#e9e0cf"/><rect x="0" y="1196" width="1080" height="30" fill="#e9e0cf"/>
 <g><rect x="140" y="540" width="300" height="340" fill="#f1ebe0"/><rect x="158" y="558" width="264" height="304" fill="url(#${u}sk)"/><circle cx="360" cy="610" r="26" fill="#fff8d8"/>
  <path d="M158 800L210 760L260 790L320 750L380 780L422 760V862H158Z" fill="#1a2440"/><path d="M158 800L210 760L260 790L320 750L380 780L422 760" stroke="#fff" stroke-width="8" fill="none"/>${[[190,820],[240,830],[300,812],[350,826],[400,818]].map(([x,y])=>`<rect x="${x}" y="${y}" width="14" height="18" fill="#ffd27a"/>`).join('')}
  ${snow}<path d="M290 558V862M158 710H422" stroke="#f1ebe0" stroke-width="12"/><rect x="128" y="872" width="324" height="22" rx="6" fill="#f1ebe0"/>
  <path d="M120 530Q170 700 150 900H110V530Z M460 530Q410 700 430 900H470V530Z" fill="#8a1d3a"/></g>
 <g><path d="M990 620L900 840H1080ZM990 700L880 960H1100ZM990 800L860 1090H1120Z" fill="#1f6a3f"/><rect x="975" y="1090" width="30" height="60" fill="#6e3a1e"/><path d="M990 600L998 620L1018 620L1002 632L1008 652L990 640L972 652L978 632L962 620L982 620Z" fill="#ffd23f"/>${tbulbs}</g>
 <g><rect x="540" y="790" width="400" height="410" fill="#e8dcc4"/><rect x="520" y="770" width="440" height="34" rx="6" fill="#f4ecdc"/><rect x="610" y="930" width="260" height="270" rx="120" fill="${fire?'#2a1208':'#1a1716'}"/><rect x="590" y="1180" width="300" height="24" fill="#cdbfa4"/>
  <path d="M540 800Q740 860 940 800" stroke="#2a7a3a" stroke-width="18" fill="none"/>${bulbs}
  <g transform="translate(740 740)"><rect x="-40" y="-30" width="80" height="60" rx="10" fill="#c99a3a"/><circle r="22" fill="#fff8e8"/><path d="M0 -14V0L10 6" stroke="#222" stroke-width="4"/></g>
  ${sock(600,'#c8243a','Me')}${sock(740,'#1f7a45','Sam')}${sock(880,'#3a6fd8','Pip')}
  ${fire?flames:cobweb}</g>
 <rect x="0" y="1210" width="1080" height="710" fill="#6e4528"/>${Array.from({length:9},(_,i)=>`<path d="M0 ${1250+i*80}H1080" stroke="#5a3820" stroke-width="5"/>`).join('')}
 <ellipse cx="560" cy="1360" rx="470" ry="110" fill="#c9a24a"/><ellipse cx="560" cy="1360" rx="420" ry="88" fill="none" stroke="#8a1d3a" stroke-width="14"/>
 ${fire?`<g transform="translate(960 1260)">${LOGBASKET(.8)}</g>`:`<circle cx="740" cy="990" r="300" fill="url(#${u}tvg)"/>${tv}`}
 <g><path d="M60 1000Q60 960 110 960H530Q580 960 580 1000V1180H60Z" fill="#5a2a5e"/><rect x="40" y="1080" width="80" height="200" rx="34" fill="#6e3474"/><rect x="520" y="1080" width="80" height="200" rx="34" fill="#6e3474"/>
  <g class="lgp" data-i="0"><g transform="translate(250 920) scale(.9)" class="${u}Y">${HEAD(sky,'#141010','#7a2a20',youHair,'')}</g></g>
  <g class="lgp" data-i="1"><g transform="translate(430 925) scale(.9)" class="${u}P">${HEAD(skp,'#8a3a10','#9a2a3a',pHair,'')}</g></g>
  ${fire?bodyWarm:bodyCold}
  <rect x="80" y="1170" width="480" height="110" rx="20" fill="#6e3474"/><rect x="80" y="1270" width="480" height="20" fill="#3a1a3e"/></g>
 ${breath}
 <g transform="translate(${fire?760:700} ${fire?1330:1300}) scale(.85)">${LOGDOG(fire)}</g>`};
window.LOGANIM=(svg,r,t,d)=>{const Q=c=>svg.querySelectorAll(c);
 Q('.lgfl').forEach(e=>{const k=+e.dataset.k;e.style.transform=`scale(${(.92+.16*Math.sin(t*11+k*2.1)+.06*Math.sin(t*23+k)).toFixed(3)},${(.85+.25*Math.abs(Math.sin(t*7+k*1.7))).toFixed(3)}) skewX(${(Math.sin(t*5+k)*6).toFixed(2)}deg)`});
 Q('.lgglow').forEach(e=>e.style.opacity=(.75+.25*Math.sin(t*9)*Math.sin(t*3.3)).toFixed(3));
 Q('.lgsp').forEach(e=>e.style.transform=`rotate(${(t*300)%360}deg)`);
 Q('.lgbr').forEach(e=>{const i=+e.dataset.i,ph=((t+i*.9)%1.8)/1.8;e.setAttribute('transform',`translate(${(+e.dataset.x+(i?-1:1)*ph*40).toFixed(1)} ${(+e.dataset.y-ph*70).toFixed(1)}) scale(${(.6+ph*.8).toFixed(2)})`);e.style.opacity=(Math.sin(ph*Math.PI)).toFixed(2)});
 Q('.lgtl').forEach(e=>e.style.transform=`rotate(${(Math.sin(t*(d.fire?2:9))*(d.fire?6:16)).toFixed(2)}deg)`);
 Q('.lghd').forEach(e=>e.style.transform=`rotate(${(-8+Math.sin(t*1.6)*8).toFixed(2)}deg)`);
 const cold=!svg.querySelector('.lgfire');
 Q('.lgp').forEach(e=>{const i=+e.dataset.i;e.setAttribute('transform',cold?`translate(${(Math.sin(t*38+i)*2.5).toFixed(2)} ${(Math.sin(t*1.3+i)*3).toFixed(2)})`:`translate(0 ${(Math.sin(t*1.8+i*1.4)*6).toFixed(2)}) rotate(${(Math.sin(t*1.8+i*1.4)*1.5).toFixed(2)} ${i?430:250} 1000)`)});
 Q('.lgsn').forEach(e=>{const x=+e.dataset.x,y0=+e.dataset.y,sp=+e.dataset.s;const y=558+((y0-558+t*sp)%304);e.setAttribute('cx',(x+Math.sin(t+y0)*8).toFixed(1));e.setAttribute('cy',y.toFixed(1))});
 Q('.lgb').forEach((e,i)=>e.style.opacity=(Math.sin(t*3+i*1.7)>-.2?1:.3));
 Q('.lgst').forEach((e,i)=>e.setAttribute('transform',`translate(0 ${(-((t*30+i*20)%30)).toFixed(1)})`));
 Q('.lgz').forEach((e,i)=>e.style.opacity=(.4+.5*Math.abs(Math.sin(t*1.2+i))).toFixed(2));
 Q('.lgpom').forEach(e=>e.setAttribute('cy',(-140+Math.sin(t*14)*3).toFixed(1)))};
})();
