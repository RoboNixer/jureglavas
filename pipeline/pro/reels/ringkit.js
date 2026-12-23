// RINGKIT (2026-12-23 20:00 STORY 2 'Christmas Eve. You're proposing... but the ring's still at the jeweller's. So you kneel with an onion ring.')
// RMKT(u,{ok}) A CHRISTMAS MARKET AT NIGHT: deep navy sky + stars, a slowly turning lit FERRIS WHEEL (`.rmwh`), a tall lit tree centre-back,
//   wooden chalet stalls left/right with amber windows + garlands (left one = 'ONION RINGS · HOT' food stall with steam `.rmst`), zig-zag string
//   lights overhead (`.rmbl` twinkle), falling snow (`.rmsn`), snowy cobbles, a lamp post. ok = warmer + a few heart sparkles.
// RMPART(o) the partner standing (cream long coat, red beret, long auburn hair, scarf), `.rmP` PJFACE moods; o.hands 'mouth' (both hands at the mouth) | 'out'.
// RMYOU(o) YOU on ONE KNEE (dark skin, short beard, mustard bobble hat, navy peacoat), arm out (`.rmArm`, rotate it to extend), `.rmY` PJFACE moods,
//   sweat `.rmsw`; o.ring 'onion' = a golden ONION RING held out, 'box' = an open red ring box with a sparkling diamond (`.rmdia`).
// RMTRAY() paper food tray with onion rings + a little wooden fork.
// Reuse: any proposal / date night / Christmas market / outdoor-night / 'you held out the wrong thing' story.
(function(){const K='#1d1a24';const R=i=>{const x=Math.sin(i*77.3+1.7)*43758.5453;return x-Math.floor(x)};
window.RMONION=(sc=1)=>`<g transform="scale(${sc})"><circle r="46" fill="none" stroke="#b8701f" stroke-width="30"/><circle r="46" fill="none" stroke="#e8a23a" stroke-width="22"/>
 ${Array.from({length:16},(_,i)=>{const a=i/16*Math.PI*2;return `<circle cx="${(Math.cos(a)*46).toFixed(1)}" cy="${(Math.sin(a)*46).toFixed(1)}" r="${4+R(i)*4}" fill="#f6c76a"/>`}).join('')}
 <circle r="46" fill="none" stroke="#fff3c4" stroke-width="5" stroke-dasharray="10 22" opacity=".7"/></g>`;
window.RMBOX=()=>`<g><path d="M-46 0H46V40Q46 52 34 52H-34Q-46 52 -46 40Z" fill="#a8122a"/><path d="M-46 0L-40 -62H40L46 0Z" fill="#c81d38"/><path d="M-36 -8L-32 -54H32L36 -8Z" fill="#f3e6d6"/>
 <rect x="-40" y="-4" width="80" height="30" rx="6" fill="#2a0a12"/><circle cy="-4" r="16" fill="none" stroke="#f2c14e" stroke-width="7"/>
 <g class="rmdia" transform="translate(0 -24)"><path d="M-13 0L-7 -10H7L13 0L0 15Z" fill="#dff6ff" stroke="#9fd8ff" stroke-width="2"/><path d="M0 -26L3 -16L13 -14L3 -11L0 -2L-3 -11L-13 -14L-3 -16Z" fill="#fff"/></g></g>`;
window.RMTRAY=()=>`<g><path d="M-80 0H80L66 34H-66Z" fill="#f4ecdc" stroke="#c9b48a" stroke-width="3"/><path d="M-80 0H80" stroke="#c81d38" stroke-width="6"/>
 ${[-44,-6,32].map((x,i)=>`<g transform="translate(${x} ${-8+i%2*-6}) rotate(${i*30})">${RMONION(.42)}</g>`).join('')}<path d="M54 -30L70 10" stroke="#c9a070" stroke-width="7" stroke-linecap="round"/></g>`;
window.RMKT=(u,o={})=>{const ok=o.ok;
 let s=`<defs><linearGradient id="${u}sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${ok?'#1b2350':'#0e1430'}"/><stop offset=".6" stop-color="${ok?'#3a2a5a':'#24204a'}"/><stop offset="1" stop-color="#5a3050"/></linearGradient>
 <radialGradient id="${u}gl"><stop offset="0" stop-color="#ffc66a" stop-opacity=".7"/><stop offset="1" stop-color="#ffc66a" stop-opacity="0"/></radialGradient>
 <linearGradient id="${u}gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9e4f0"/><stop offset="1" stop-color="#b9b2cc"/></linearGradient></defs>
 <rect width="1080" height="1920" fill="url(#${u}sk)"/>`;
 for(let i=0;i<46;i++)s+=`<circle cx="${R(i)*1080}" cy="${R(i+90)*620}" r="${1.5+R(i+5)*2.5}" fill="#fff" opacity="${.3+R(i+3)*.6}"/>`;
 // far rooftops
 s+=`<path d="M0 980L60 900L120 960L200 860L280 940L360 880V1000H0Z" fill="#1a1838"/><path d="M700 1000V880L760 820L820 880L900 840L980 900L1080 860V1000Z" fill="#1a1838"/>`;
 for(let i=0;i<12;i++)s+=`<rect x="${20+R(i)*330+(i>5?680:0)}" y="${900+R(i+20)*70}" width="14" height="18" fill="#ffcf73" opacity=".75"/>`;
 // ferris wheel (right back)
 s+=`<g transform="translate(820 640)"><path d="M-120 380L0 0L120 380" stroke="#3a3a70" stroke-width="14" fill="none"/><g class="rmwh"><circle r="290" fill="none" stroke="#6a5aa8" stroke-width="10"/><circle r="270" fill="none" stroke="#ffcf73" stroke-width="4" stroke-dasharray="4 18"/>`;
 for(let i=0;i<12;i++){const a=i/12*Math.PI*2,x=Math.cos(a)*290,y=Math.sin(a)*290;s+=`<path d="M0 0L${x.toFixed(1)} ${y.toFixed(1)}" stroke="#4a4a88" stroke-width="5"/><g class="rmcab" data-i="${i}" transform="translate(${x.toFixed(1)} ${y.toFixed(1)})"><rect x="-26" y="0" width="52" height="40" rx="10" fill="${['#e5432d','#2aa6a0','#f2c14e','#d94f8a'][i%4]}"/><rect x="-18" y="8" width="36" height="16" rx="5" fill="#ffe9a8" opacity=".85"/></g>`}
 s+=`<circle r="26" fill="#ffcf73"/></g></g>`;
 // big tree centre-back
 s+=`<g transform="translate(540 1040)"><rect x="-18" y="-40" width="36" height="60" fill="#4a2a18"/>`;[[0,-620,80],[0,-500,130],[0,-360,180],[0,-200,230]].forEach(([x,y,w],i)=>{s+=`<path d="M${x} ${y-90}L${x+w} ${y+130}H${x-w}Z" fill="${i%2?'#16583a':'#1c6a44'}"/>`});
 for(let i=0;i<26;i++){const y=-660+R(i+5)*640,w=30+(y+660)/640*200;s+=`<circle class="rmbl" data-i="${i+40}" cx="${((R(i+11)-.5)*w*1.6).toFixed(1)}" cy="${y.toFixed(1)}" r="9" fill="${['#ffd34d','#ff5a6a','#7ad8ff','#fff'][i%4]}"/>`}
 s+=`<path d="M0 -760L14 -724L52 -722L22 -698L32 -662L0 -684L-32 -662L-22 -698L-52 -722L-14 -724Z" fill="#ffd34d"/></g>`;
 // stalls
 const stall=(x,w,sign,col,food)=>{let g=`<g transform="translate(${x} 1060)"><ellipse cx="0" cy="-120" rx="${w*.8}" ry="190" fill="url(#${u}gl)"/>
  <rect x="${-w/2}" y="-250" width="${w}" height="290" fill="#6a3d22"/>${Array.from({length:Math.floor(w/22)},(_,i)=>`<path d="M${-w/2+i*22} -250V40" stroke="#5a3018" stroke-width="3"/>`).join('')}
  <path d="M${-w/2-40} -240L0 -380L${w/2+40} -240Z" fill="#7a4628"/><path d="M${-w/2-40} -240L0 -380L${w/2+40} -240" stroke="#fff" stroke-width="16" fill="none" stroke-linejoin="round"/>
  <rect x="${-w/2+24}" y="-200" width="${w-48}" height="150" fill="#ffcf73"/><rect x="${-w/2+24}" y="-200" width="${w-48}" height="150" fill="#ff9a3a" opacity=".35"/>
  <rect x="${-w/2+10}" y="-56" width="${w-20}" height="30" fill="#4a2a16"/>
  <rect x="${-w/2+30}" y="-300" width="${w-60}" height="46" rx="8" fill="${col}"/><text x="0" y="-268" text-anchor="middle" style="font:900 26px Inter" fill="#fff">${sign}</text>
  <path d="M${-w/2-10} -246Q${-w/4} -220 0 -246Q${w/4} -220 ${w/2+10} -246" stroke="#1f6b43" stroke-width="16" fill="none"/>`;
  for(let i=0;i<7;i++)g+=`<circle class="rmbl" data-i="${i+x}" cx="${-w/2+i*(w/6)}" cy="${-234+Math.sin(i)*8}" r="7" fill="${['#ffd34d','#ff5a6a','#fff'][i%3]}"/>`;
  if(food)g+=`<g class="rmst">${[0,1,2].map(i=>`<path d="M${-40+i*40} -200Q${-30+i*40} -240 ${-40+i*40} -280Q${-50+i*40} -320 ${-40+i*40} -360" stroke="#fff" stroke-width="10" fill="none" opacity=".35" stroke-linecap="round"/>`).join('')}</g>`+[-60,0,60].map((xx,i)=>`<g transform="translate(${xx} -90) rotate(${i*25})">${RMONION(.5)}</g>`).join('');
  return g+`</g>`};
 s+=stall(150,300,'ONION RINGS · HOT','#c81d38',1)+stall(960,280,'MULLED WINE','#1f6b43',0);
 // string lights overhead
 s+=`<path d="M-20 300Q270 420 540 330Q810 420 1100 300" stroke="#2a2440" stroke-width="4" fill="none"/>`;
 for(let i=0;i<22;i++){const x=-20+i*53,k=(x+20)/1120,y=300+Math.sin(k*Math.PI*2)*-10+(k<.5?Math.sin(k*2*Math.PI)*90:Math.sin((k-.5)*2*Math.PI)*90);s+=`<circle class="rmbl" data-i="${i+80}" cx="${x}" cy="${(y+14).toFixed(1)}" r="11" fill="${['#ffd34d','#ff7a5a','#7ad8ff','#fff3c4'][i%4]}"/>`}
 // lamp post left-mid
 s+=`<g transform="translate(330 1080)"><rect x="-8" y="-440" width="16" height="440" fill="#1e1c30"/><path d="M-30 -440H30L20 -500H-20Z" fill="#1e1c30"/><circle cy="-466" r="20" fill="#ffe9a8"/><circle cy="-466" r="90" fill="url(#${u}gl)"/></g>`;
 // ground: snowy cobbles
 s+=`<path d="M0 1060H1080V1920H0Z" fill="url(#${u}gr)"/>`;
 for(let i=0;i<70;i++){const y=1080+R(i+1)*840,sc=.4+(y-1080)/840*1.1;s+=`<ellipse cx="${R(i+33)*1080}" cy="${y.toFixed(0)}" rx="${(34*sc).toFixed(1)}" ry="${(12*sc).toFixed(1)}" fill="#a49cbc" opacity=".35"/>`}
 s+=`<ellipse cx="540" cy="1080" rx="600" ry="40" fill="#ffcf73" opacity=".15"/>`;
 // snow
 for(let i=0;i<40;i++)s+=`<circle class="rmsn" data-i="${i}" cx="${R(i+200)*1080}" cy="${R(i+300)*1500+200}" r="${3+R(i+7)*5}" fill="#fff"/>`;
 if(ok)for(let i=0;i<8;i++)s+=`<path class="rmht" data-i="${i}" transform="translate(${200+R(i+400)*680} ${500+R(i+410)*600}) scale(${.6+R(i)*.6})" d="M0 10C-20 -6 -12 -24 0 -12C12 -24 20 -6 0 10Z" fill="#ff5a7a"/>`;
 return s};
window.RMPART=(o={})=>{const sk='#f6cfb3',m=o.hands||'mouth';
 let s=`<path d="M-120 -120Q-150 120 -130 300H-150Q-170 120 -140 -140Z" fill="#9a3a1a"/><path d="M120 -120Q150 120 130 300H150Q170 120 140 -140Z" fill="#9a3a1a"/>
 <path d="M-130 640L-110 60Q-100 -20 -30 -30H30Q100 -20 110 60L130 640Z" fill="#f1e6d2"/><path d="M0 -30V640" stroke="#d9cbb0" stroke-width="5"/>${[60,160,260].map(y=>`<circle cx="22" cy="${y}" r="9" fill="#b8a57a"/>`).join('')}
 <path d="M-60 -36Q0 30 60 -36L56 30Q0 70 -56 30Z" fill="#c81d38"/><path d="M30 20L56 150L20 150Z" fill="#c81d38"/>
 <rect x="-90" y="640" width="60" height="60" rx="12" fill="#3a2418"/><rect x="30" y="640" width="60" height="60" rx="12" fill="#3a2418"/>
 <rect x="-24" y="-80" width="48" height="56" fill="${sk}"/>
 <path d="M-108 -150Q-130 -300 0 -300Q130 -300 108 -150Q126 0 100 60L84 -150Q0 -230 -84 -150L-100 60Q-126 0 -108 -150Z" fill="#a8451e"/>
 <circle cx="0" cy="-150" r="90" fill="${sk}"/><ellipse cx="-52" cy="-118" rx="18" ry="10" fill="#ff8a8a" opacity=".5"/><ellipse cx="52" cy="-118" rx="18" ry="10" fill="#ff8a8a" opacity=".5"/>
 <g class="rmP" transform="translate(0 -150) scale(.9)">${window.PJFACE('#7a2e12',sk,'#c2334a')}</g>
 <path d="M-96 -196Q-60 -262 20 -250Q90 -236 100 -180Q50 -226 -10 -212Q-60 -220 -96 -196Z" fill="#a8451e"/>
 <path d="M-108 -214Q-90 -300 20 -296Q120 -290 118 -236Q60 -250 -10 -240Q-70 -236 -108 -214Z" fill="#c81d38"/><circle cx="4" cy="-298" r="9" fill="#a8122a"/>`;
 if(m=='mouth')s+=`<g class="rmPh"><path d="M-104 40Q-150 -40 -40 -86" stroke="#f1e6d2" stroke-width="48" fill="none" stroke-linecap="round"/><path d="M104 40Q150 -40 40 -86" stroke="#f1e6d2" stroke-width="48" fill="none" stroke-linecap="round"/>
  <circle cx="-30" cy="-96" r="27" fill="${sk}"/><circle cx="30" cy="-96" r="27" fill="${sk}"/></g>`;
 else s+=`<g class="rmPh"><path d="M-104 40Q-160 120 -40 190" stroke="#f1e6d2" stroke-width="48" fill="none" stroke-linecap="round"/><path d="M104 40Q190 60 210 -40" stroke="#f1e6d2" stroke-width="48" fill="none" stroke-linecap="round"/>
  <circle cx="-30" cy="196" r="27" fill="${sk}"/><circle cx="214" cy="-64" r="27" fill="${sk}"/></g>`;
 return s};
window.RMYOU=(o={})=>{const sk='#8a5638',ring=o.ring||'onion';
 let s=`<ellipse cx="0" cy="470" rx="230" ry="26" fill="#000" opacity=".2"/>
 <path d="M-40 250L-210 260Q-240 262 -238 300L-232 470H-160L-170 320L-20 320Z" fill="#1d2440"/><rect x="-262" y="440" width="110" height="44" rx="18" fill="#2a1a12"/>
 <path d="M20 250L60 440Q64 470 40 470H-20L-10 330Z" fill="#232c4e"/><path d="M-30 460H90Q110 460 110 480H-30Z" fill="#2a1a12"/>
 <path d="M-150 270L-130 -40Q-120 -120 -40 -130H40Q120 -120 130 -40L120 270Z" fill="#26325e"/><path d="M-40 -130L0 -20L40 -130" fill="#e5a822"/><path d="M0 -20V270" stroke="#1a2346" stroke-width="5"/>
 ${[20,110,200].map(y=>`<circle cx="-22" cy="${y}" r="9" fill="#c9a24a"/><circle cx="22" cy="${y}" r="9" fill="#c9a24a"/>`).join('')}
 <path d="M120 -20Q170 120 110 220" stroke="#26325e" stroke-width="56" fill="none" stroke-linecap="round"/><circle cx="104" cy="232" r="28" fill="${sk}"/>
 <rect x="-26" y="-180" width="52" height="56" fill="${sk}"/>
 <circle cx="0" cy="-230" r="88" fill="${sk}"/><path d="M-80 -200Q-84 -120 0 -112Q84 -120 80 -200Q60 -150 0 -150Q-60 -150 -80 -200Z" fill="#1a100c"/>
 <g class="rmY" transform="translate(0 -236) scale(.86)">${window.PJFACE('#1a100c',sk,'#6a2a20')}</g>
 <path d="M-90 -260Q-96 -360 0 -364Q96 -360 90 -260Z" fill="#e5a822"/><rect x="-96" y="-280" width="192" height="34" rx="14" fill="#c98a12"/>${[-60,-20,20,60].map(x=>`<path d="M${x} -276V-250" stroke="#e5a822" stroke-width="6"/>`).join('')}<circle cy="-376" r="34" fill="#f6e2a6"/>
 <g class="rmsw"><path d="M86 -300Q100 -274 86 -260Q72 -274 86 -300Z" fill="#9fdcff"/><path d="M-96 -280Q-84 -258 -96 -246Q-108 -258 -96 -280Z" fill="#9fdcff"/></g>
 <g class="rmArm" transform="translate(-110 -60)"><path d="M0 0Q-120 30 -230 -10" stroke="#26325e" stroke-width="56" fill="none" stroke-linecap="round"/>
  <g transform="translate(-250 -14)"><circle r="30" fill="${sk}"/><g transform="translate(-10 -${ring=='onion'?56:62})">${ring=='onion'?RMONION(.9):RMBOX()}</g></g></g>`;
 return s};
})();
