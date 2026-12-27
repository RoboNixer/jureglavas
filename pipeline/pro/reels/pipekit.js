// PIPEKIT (2026-12-27 14:00 HALF-HALF 'You left the heating off for New Year away... and the kitchen's an ice rink.'):
// PPKITCH(u,o) = YOUR KITCHEN ON SAT 2 JAN AT 18:00, home from a New Year ski trip. One SVG string in 1080x1920 world coords for the `split` kind's `art` (use with `nophone`:1, `anim`:'PPANIM').
//   mint metro tiles, a sash window onto a snowy night street (lit terraces, lamp post, falling snow), wall THERMOSTAT (x 190, y 640) with a live readout, shelf with jars,
//   oak worktop (y 1000) with a sink + swan-neck tap at x 600, navy cabinets, a cast-iron RADIATOR on the left wall (x 130..330, y 1080..1250), chequer floor.
//   o.ok 0 = WITHOUT: everything FROZEN: frost on the glass + cabinets, icicles off the worktop and the tap, the pipe under the sink burst into a frozen ICE FOUNTAIN
//            (cabinet door hanging open), the floor is a glinting sheet of ICE, the ginger CAT skates across it (legs splayed), YOU (red ski jacket, bobble hat,
//            goggles up, suitcase) slipping with flailing arms; thermostat 'OFF · 2°C' in blue; breath clouds.
//   o.ok 1 = WITH: warm lamp glow, dry floor, thermostat '15°C' in orange, radiator glowing with heat shimmer and the CAT asleep on top (Zs), steaming kettle,
//            YOU waving next to the suitcase.
//   o.thermo overrides the readout text. Framing (L/R half): artF [540,1000], artS .7-.8; full screen artF [560,1040] artS 1.0.
//   Reuse for any 'came home to it' / winter / burst pipe / heating / cat story.
(function(){
const rn=i=>{const x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const K='#1b1a3a';
window.PPKITCH=(u,o={})=>{const ok=!!o.ok;
 const md=(c,m)=>`.${u}${c} .md{display:none}.${u}${c} .md[data-m="${m}"]{display:inline}`;
 let s=`<style>${md('y',ok?'cheese':'wow')}</style><defs>
  <pattern id="${u}tl" width="80" height="40" patternUnits="userSpaceOnUse"><rect width="80" height="40" fill="${ok?'#cfeadf':'#c4dbe6'}"/><rect x="2" y="2" width="76" height="36" rx="6" fill="${ok?'#e2f5ec':'#d9ebf2'}"/><rect x="42" y="-18" width="76" height="36" rx="6" fill="none"/></pattern>
  <pattern id="${u}fl" width="120" height="120" patternUnits="userSpaceOnUse"><rect width="120" height="120" fill="#f1ead8"/><rect width="60" height="60" fill="#2b3550"/><rect x="60" y="60" width="60" height="60" fill="#2b3550"/></pattern>
  <linearGradient id="${u}sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141a44"/><stop offset="1" stop-color="#4a4f8f"/></linearGradient>
  <linearGradient id="${u}ice" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8fbff" stop-opacity=".95"/><stop offset="1" stop-color="#7fd3f2" stop-opacity=".75"/></linearGradient>
  <radialGradient id="${u}warm"><stop offset="0" stop-color="#ffb35c" stop-opacity=".55"/><stop offset="1" stop-color="#ffb35c" stop-opacity="0"/></radialGradient>
  <radialGradient id="${u}glo"><stop offset="0" stop-color="#ff7a2a" stop-opacity=".6"/><stop offset="1" stop-color="#ff7a2a" stop-opacity="0"/></radialGradient></defs>`;
 // wall, floor
 s+=`<rect x="-300" y="-300" width="1680" height="1600" fill="url(#${u}tl)"/><rect x="-300" y="1250" width="1680" height="900" fill="url(#${u}fl)"/><rect x="-300" y="1236" width="1680" height="22" fill="#fff8ea"/>`;
 // window
 s+=`<g><rect x="330" y="400" width="440" height="420" rx="8" fill="#f8f4ea"/><rect x="350" y="420" width="400" height="380" fill="url(#${u}sky)"/>
  <circle cx="680" cy="480" r="26" fill="#fff6d8"/>
  ${[0,1,2].map(i=>`<g transform="translate(${360+i*130} 640)"><rect width="124" height="160" fill="${['#5a3a4a','#3a4a6a','#6a4a3a'][i]}"/><path d="M-6 0L62 -46L130 0Z" fill="#eef3ff"/><rect x="18" y="40" width="30" height="36" fill="#ffd27a" class="ppw" data-i="${i}"/><rect x="74" y="40" width="30" height="36" fill="#ffd27a" class="ppw" data-i="${i+3}"/></g>`).join('')}
  <rect x="350" y="770" width="400" height="30" fill="#eef3ff"/><rect x="700" y="560" width="8" height="220" fill="#2a2a3a"/><circle cx="704" cy="560" r="14" fill="#ffe7a0"/>
  <g clip-path="inset(0)">${Array.from({length:26},(_,i)=>`<circle class="ppsn" data-x="${(360+rn(i)*380).toFixed(0)}" data-y="${(420+rn(i+9)*370).toFixed(0)}" data-s="${(40+rn(i+4)*50).toFixed(0)}" r="${(2+rn(i+2)*3).toFixed(1)}" fill="#fff"/>`).join('')}</g>
  <path d="M550 420V800M350 610H750" stroke="#f8f4ea" stroke-width="16"/>
  ${ok?'':`<path d="M350 800Q380 720 420 790Q460 700 520 795Q600 690 660 792Q710 720 750 800Z" fill="#eaf8ff" opacity=".85"/><path d="M350 420Q420 470 360 540M750 420Q690 480 744 560M420 420Q470 450 440 500" stroke="#fff" stroke-width="5" fill="none" opacity=".7"/>`}
  <rect x="320" y="808" width="460" height="22" rx="6" fill="#efe6d2"/></g>`;
 // thermostat
 const th=o.thermo||(ok?'15°C':'OFF · 2°C');
 s+=`<g transform="translate(190 640)"><rect x="-82" y="-82" width="164" height="164" rx="34" fill="#fbfbf6" stroke="#cfd6dc" stroke-width="5"/><circle r="56" fill="none" stroke="${ok?'#ff8a3a':'#4aa8ff'}" stroke-width="10" ${ok?'class="ppth"':''}/><text y="-6" text-anchor="middle" style="font:900 ${th.length>5?26:40}px Inter" fill="${ok?'#e0631a':'#1f6fd0'}">${th}</text><text y="30" text-anchor="middle" style="font:700 16px Inter;letter-spacing:2px" fill="#7a8794">HEATING</text></g>`;
 // shelf + jars
 s+=`<rect x="800" y="560" width="220" height="14" fill="#a8743f"/>${[0,1,2].map(i=>`<g transform="translate(${830+i*64} 560)"><rect x="0" y="-74" width="48" height="74" rx="10" fill="${['#f2c94c','#e0614a','#6abf8a'][i]}" opacity=".9"/><rect x="-2" y="-84" width="52" height="14" rx="4" fill="#5a3a22"/></g>`).join('')}
  ${ok?'':`<path d="M800 574l10 30 10 -30 12 44 12 -44 10 26 14 -26 12 38 14 -38 10 24 12 -24 16 40 16 -40 10 22 12 -22 14 32 14 -32 10 20 12 -20Z" fill="#dff6ff"/>`}`;
 // radiator (left wall)
 s+=`<g transform="translate(120 1080)"><rect x="0" y="0" width="220" height="150" rx="12" fill="${ok?'#fff2e2':'#e3eef4'}" stroke="#b9c3c9" stroke-width="4"/>${Array.from({length:8},(_,i)=>`<rect x="${12+i*26}" y="10" width="18" height="130" rx="8" fill="${ok?'#ffe4c4':'#d3e2ea'}"/>`).join('')}<rect x="-10" y="150" width="24" height="90" fill="#b9c3c9"/><rect x="206" y="150" width="24" height="90" fill="#b9c3c9"/>
  ${ok?`<ellipse cx="110" cy="70" rx="200" ry="150" fill="url(#${u}glo)"/>${[0,1,2,3].map(i=>`<path class="ppheat" data-i="${i}" d="M${40+i*46} -10q14 -24 0 -48q-14 -24 0 -48" stroke="#ff9a4a" stroke-width="5" fill="none" stroke-linecap="round" opacity=".6"/>`).join('')}`:`<path d="M0 0h220" stroke="#fff" stroke-width="8"/>${Array.from({length:8},(_,i)=>`<path d="M${10+i*28} 150l7 ${20+rn(i)*30} 7 -${20+rn(i)*30}Z" fill="#dff6ff"/>`).join('')}`}</g>`;
 // worktop + cabinets + sink
 s+=`<rect x="380" y="1000" width="660" height="40" rx="6" fill="#c08a52"/><rect x="380" y="1036" width="660" height="210" fill="#26365a"/>
  ${[0,1,2].map(i=>`<rect x="${396+i*214}" y="1052" width="198" height="180" rx="8" fill="#2f4470"/><circle cx="${396+i*214+(i==1?20:178)}" cy="1142" r="7" fill="#d9b25a"/>`).join('')}
  <rect x="500" y="992" width="200" height="16" rx="6" fill="#d9dee3"/>
  <path d="M640 992V900Q640 860 600 860Q560 860 560 900V920" stroke="#cfd6dc" stroke-width="16" fill="none" stroke-linecap="round"/>`;
 if(!ok){
  // frost on cabinets, open door + ice fountain from the burst pipe
  s+=`<rect x="380" y="1036" width="660" height="210" fill="#dff6ff" opacity=".22"/>
   <path d="M610 1052H808V1232H610Z" fill="#141f38"/><path d="M610 1052L560 1072V1252L610 1232Z" fill="#3a5486"/>
   <path d="M650 1220V1150H700" stroke="#9aa6b0" stroke-width="14" fill="none"/>
   <g class="ppfount"><path d="M700 1150Q760 1000 690 860Q740 960 800 900Q760 1010 720 1150Z" fill="url(#${u}ice)"/><path d="M700 1150Q620 1040 650 920Q670 1030 720 1140Z" fill="url(#${u}ice)"/><path d="M705 1150Q860 1110 900 1000Q880 1100 730 1170Z" fill="url(#${u}ice)"/>
   ${Array.from({length:9},(_,i)=>`<circle class="ppgl" data-i="${i}" cx="${(650+rn(i+20)*220).toFixed(0)}" cy="${(880+rn(i+30)*260).toFixed(0)}" r="5" fill="#fff"/>`).join('')}</g>
   ${Array.from({length:14},(_,i)=>`<path d="M${400+i*46} 1040l9 ${26+rn(i+40)*46} 9 -${26+rn(i+40)*46}Z" fill="#e8fbff"/>`).join('')}
   <path d="M560 920l-8 40 8 -6 8 6Z" fill="#e8fbff"/><path d="M560 920v60" stroke="#e8fbff" stroke-width="10" stroke-linecap="round"/>
   <path d="M-300 1258H1380V2200H-300Z" fill="#bfeeff" opacity=".55"/>
   ${Array.from({length:7},(_,i)=>`<path class="ppgl" data-i="${i+9}" d="M${(rn(i+50)*1000).toFixed(0)} ${(1300+rn(i+60)*500).toFixed(0)}l60 -18" stroke="#fff" stroke-width="7" stroke-linecap="round"/>`).join('')}
   <ellipse cx="560" cy="1460" rx="420" ry="40" fill="#fff" opacity=".25"/>`;
 } else {
  s+=`<ellipse cx="540" cy="700" rx="700" ry="620" fill="url(#${u}warm)"/>
   <g transform="translate(900 1000)"><path d="M-50 0Q-56 -80 0 -84Q56 -80 50 0Z" fill="#e0402e"/><path d="M48 -54Q90 -60 80 -20" stroke="#e0402e" stroke-width="10" fill="none"/><rect x="-14" y="-98" width="28" height="16" rx="5" fill="${K}"/>
   ${[0,1,2].map(i=>`<circle class="ppst" data-i="${i}" cx="-50" cy="-110" r="${14+i*4}" fill="#fff" opacity=".5"/>`).join('')}</g>
   <g transform="translate(800 1000)"><rect x="-26" y="-56" width="52" height="56" rx="10" fill="#f2c94c"/><path d="M26 -44q18 0 18 16t-18 16" stroke="#f2c94c" stroke-width="8" fill="none"/></g>`;
 }
 // CAT
 const cat=(sleep)=>`<g class="${sleep?'ppcatS':'ppcat'}"><ellipse cx="0" cy="${sleep?-30:-40}" rx="${sleep?92:80}" ry="${sleep?44:46}" fill="#e8892f"/>${[0,1,2].map(i=>`<path d="M${-40+i*30} ${sleep?-70:-82}q10 20 0 40" stroke="#b85e1a" stroke-width="8" fill="none"/>`).join('')}
  ${sleep?`<g transform="translate(76 -34)"><circle r="40" fill="#e8892f"/><path d="M-30 -24L-26 -64L-4 -36ZM30 -24L26 -64L4 -36Z" fill="#e8892f"/><path d="M-22 -2q8 6 16 0M6 -2q8 6 16 0" stroke="${K}" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M-4 12l4 4 4 -4" stroke="${K}" stroke-width="4" fill="none"/></g><path d="M-90 -20Q-140 -10 -110 30" stroke="#e8892f" stroke-width="18" fill="none" stroke-linecap="round" class="pptail"/>`
  :`<g transform="translate(78 -70)"><circle r="42" fill="#e8892f"/><path d="M-32 -24L-28 -68L-4 -38ZM32 -24L28 -68L4 -38Z" fill="#e8892f"/><circle cx="-15" cy="-4" r="14" fill="#fff"/><circle cx="15" cy="-4" r="14" fill="#fff"/><circle cx="-13" cy="-2" r="7" fill="${K}"/><circle cx="17" cy="-2" r="7" fill="${K}"/><ellipse cx="0" cy="20" rx="9" ry="11" fill="${K}"/></g>
   <path d="M-50 -10L-110 30M-30 -6L-60 40M40 -6L90 36M60 -10L130 20" stroke="#e8892f" stroke-width="18" stroke-linecap="round"/><path d="M-76 -50Q-150 -100 -120 -150" stroke="#e8892f" stroke-width="18" fill="none" stroke-linecap="round" class="pptail"/>`}</g>`;
 if(ok) s+=`<g transform="translate(240 1082) scale(.95)">${cat(1)}<text class="ppz" x="150" y="-100" style="font:900 44px Inter" fill="#4a5a8a">z</text><text class="ppz" x="190" y="-150" style="font:900 34px Inter" fill="#4a5a8a">z</text></g>`;
 else s+=`<g class="ppcatmv"><g transform="translate(300 1500) scale(.95)">${cat(0)}</g></g>`;
 // YOU
 const sk='#eab590',coat='#d8323e';
 const you=`<g class="${u}y"><g class="ppyou" data-ok="${ok?1:0}">
   <g class="pplegs">${ok?`<path d="M-40 160V380M40 160V380" stroke="#2b3550" stroke-width="54" stroke-linecap="round"/><ellipse cx="-46" cy="392" rx="44" ry="20" fill="${K}"/><ellipse cx="46" cy="392" rx="44" ry="20" fill="${K}"/>`
     :`<path d="M-30 160L-170 370M30 160L160 360" stroke="#2b3550" stroke-width="54" stroke-linecap="round"/><ellipse cx="-180" cy="382" rx="44" ry="20" fill="${K}" transform="rotate(-20 -180 382)"/><ellipse cx="170" cy="372" rx="44" ry="20" fill="${K}" transform="rotate(25 170 372)"/>`}</g>
   <path d="M-110 -60Q-120 -120 0 -124Q120 -120 110 -60L120 180H-120Z" fill="${coat}"/><path d="M0 -120V180" stroke="#a8202a" stroke-width="6"/><path d="M-110 40H110" stroke="#fff" stroke-width="16" opacity=".85"/>
   <g class="pparmL" style="transform-box:view-box;transform-origin:-100px -80px"><path d="M-100 -80Q${ok?'-150 20 -120 120':'-220 -120 -250 -230'}" stroke="${coat}" stroke-width="46" fill="none" stroke-linecap="round"/><circle cx="${ok?-120:-252}" cy="${ok?126:-238}" r="26" fill="${K}"/></g>
   <g class="pparmR" style="transform-box:view-box;transform-origin:100px -80px"><path d="M100 -80Q${ok?'180 -150 200 -260':'220 -60 260 -150'}" stroke="${coat}" stroke-width="46" fill="none" stroke-linecap="round"/><circle cx="${ok?202:262}" cy="${ok?-268:-158}" r="26" fill="${K}"/></g>
   <g transform="translate(0 -230)"><path d="M-76 -10Q-78 -84 0 -86Q78 -84 76 -10Q78 82 0 88Q-78 82 -76 -10Z" fill="${sk}"/><circle cx="-78" cy="6" r="14" fill="${sk}"/><circle cx="78" cy="6" r="14" fill="${sk}"/>${PJFACE('#4a2a18',sk)}<circle cx="-52" cy="34" r="14" fill="#ff7a7a" opacity=".4"/><circle cx="52" cy="34" r="14" fill="#ff7a7a" opacity=".4"/>
    <path d="M-84 -30Q-84 -120 0 -122Q84 -120 84 -30Z" fill="#1f8a7a"/><rect x="-90" y="-44" width="180" height="26" rx="12" fill="#f2c94c"/><circle cx="0" cy="-130" r="24" fill="#f2c94c"/>
    <g transform="translate(0 -60)"><rect x="-74" y="-26" width="148" height="46" rx="22" fill="#2a2f4a"/><rect x="-64" y="-18" width="128" height="30" rx="15" fill="#ff9a3a" opacity=".9"/><path d="M-50 -10h40" stroke="#fff" stroke-width="5" opacity=".7"/></g>
    ${ok?'':`<g class="ppbr"><circle cx="0" cy="110" r="16" fill="#fff" opacity=".6"/><circle cx="20" cy="136" r="22" fill="#fff" opacity=".45"/></g>`}</g>
  </g></g>`;
 s+=`<g transform="translate(${ok?640:620} ${ok?1150:1140}) scale(.82)">${you}</g>`;
 // suitcase
 s+=`<g transform="translate(${ok?900:880} ${ok?1500:1520})" class="${ok?'':'ppcase'}"><rect x="-80" y="-180" width="160" height="200" rx="18" fill="#4aa8ff"/><path d="M-40 -180v-60h80v60" stroke="#2a2f4a" stroke-width="12" fill="none"/><path d="M-80 -110h160M-80 -40h160" stroke="#2f7fd0" stroke-width="8"/><rect x="-60" y="-160" width="56" height="34" rx="6" fill="#fff"/><text x="-32" y="-136" text-anchor="middle" style="font:900 18px Inter" fill="#e0402e">SKI</text><circle cx="-50" cy="28" r="12" fill="${K}"/><circle cx="50" cy="28" r="12" fill="${K}"/></g>`;
 return s};
window.PPANIM=(svg,r,t,d)=>{const Q=c=>svg.querySelectorAll(c);
 Q('.ppsn').forEach(e=>{const x=+e.dataset.x,y0=+e.dataset.y,sp=+e.dataset.s;e.setAttribute('cx',(x+Math.sin(t*1.3+y0)*10).toFixed(1));e.setAttribute('cy',(420+((y0-420+t*sp)%380)).toFixed(1))});
 Q('.ppw').forEach(e=>{const i=+e.dataset.i;e.style.opacity=Math.sin(t*.7+i*2.1)>-.6?1:.35});
 Q('.ppgl').forEach(e=>{const i=+e.dataset.i;e.style.opacity=Math.max(0,Math.sin(t*3+i*1.9)).toFixed(2)});
 // cat skates back and forth across the ice
 Q('.ppcatmv').forEach(e=>{const k=Math.sin(t*1.1);e.setAttribute('transform',`translate(${(k*190+180).toFixed(1)} 0) rotate(${(Math.cos(t*1.1)*6).toFixed(1)} 480 1480)`)});
 Q('.pptail').forEach(e=>e.setAttribute('transform',`rotate(${(Math.sin(t*2.4)*10).toFixed(1)})`));
 Q('.ppyou').forEach(e=>{const ok=e.dataset.ok=='1';
   e.setAttribute('transform',ok?`translate(0 ${(Math.sin(t*2)*4).toFixed(1)})`:`translate(${(Math.sin(t*2.6)*26).toFixed(1)} ${(Math.abs(Math.sin(t*5.2))*-10).toFixed(1)}) rotate(${(Math.sin(t*2.6)*9).toFixed(2)})`)});
 Q('.pparmL').forEach(e=>{const ok=e.querySelector('path').getAttribute('d').includes('-150 20');e.style.transform=`rotate(${(ok?0:Math.sin(t*6)*24).toFixed(1)}deg)`});
 Q('.pparmR').forEach(e=>{const ok=e.querySelector('path').getAttribute('d').includes('180 -150');e.style.transform=`rotate(${(ok?Math.sin(t*5)*14:Math.sin(t*5.4+1)*28).toFixed(1)}deg)`});
 Q('.ppbr').forEach(e=>{const k=(t*.8)%1.4;e.style.opacity=(k<.7?k/.7:Math.max(0,1-(k-.7)/.7)).toFixed(2);e.setAttribute('transform',`translate(${(k*20).toFixed(1)} ${(-k*16).toFixed(1)})`)});
 Q('.ppcase').forEach(e=>{const b=e.getAttribute('transform').split(' rotate')[0];e.setAttribute('transform',`${b} rotate(${(Math.sin(t*1.7)*5).toFixed(1)})`)});
 Q('.ppheat').forEach(e=>{const i=+e.dataset.i,k=(t*.9+i*.25)%1;e.setAttribute('transform',`translate(0 ${(-k*40).toFixed(1)})`);e.style.opacity=(Math.sin(k*Math.PI)*.7).toFixed(2)});
 Q('.ppst').forEach(e=>{const i=+e.dataset.i,k=(t*.6+i*.33)%1;e.setAttribute('transform',`translate(${(-k*20).toFixed(1)} ${(-k*90).toFixed(1)})`);e.style.opacity=(Math.sin(k*Math.PI)*.6).toFixed(2)});
 Q('.ppz').forEach((e,i)=>{e.setAttribute('transform',`translate(0 ${(Math.sin(t*1.6+i)*8).toFixed(1)})`);e.style.opacity=(.5+.5*Math.sin(t*1.6+i)).toFixed(2)});
 Q('.ppcatS').forEach(e=>e.setAttribute('transform',`scale(1 ${(1+Math.sin(t*2)*.03).toFixed(3)})`));
 Q('.ppth').forEach(e=>e.style.opacity=(.6+.4*Math.sin(t*2)).toFixed(2));
};
})();
