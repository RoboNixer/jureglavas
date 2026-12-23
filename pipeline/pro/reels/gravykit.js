// GRAVYKIT (2026-12-23 16:00 CHAT STORY 'You said you'd bring the gravy. So you told Gran... it's cranberry gravy.'):
// GVROOM(u,o) = CHRISTMAS DINNER AT GRAN'S, candlelit: oxblood striped wallpaper, cream wainscot, gilt mirror with a garland, night sash window onto snowy roofs (`.gvsn` snow),
//   brass candle sconces (`.gvfl` flames), the dinner table across the frame (white cloth + tartan runner, turkey on a platter, candles, crackers, paper hats, glasses, sprouts).
//   o.ok = the same table with real brown gravy (the turkey glazed, the boat full of gravy); otherwise the turkey is drowned in KETCHUP.
// GVGRAN(u,o) Gran (lilac curls GRANH, gold paper crown, cranberry cardigan) holding the gravy boat at local 0,200 (o.ok brown gravy / else ketchup red, `.gvdr` drip).
// GVYOU(u,o) YOU (auburn curls, green fair-isle jumper, paper crown) with the KETCHUP bottle half hidden behind your back (o.ok = a gravy carton in your hand instead).
// GVTURK(ok) turkey on a platter (ketchup lake + bottle squiggles | gravy glaze + rosemary). GVBOAT(ok) gravy boat. GVPIC(o) photo bubble for a thread (PICS.gravy).
// Reuse for any 'Christmas dinner / family meal / Sunday roast / dinner party / forgot an ingredient' story.
(function(){const K='#1b1a3a',ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const rn=i=>{const x=Math.sin(i*91.7+5.3)*43758.5453;return x-Math.floor(x)};
const KET='#d7191f',KETD='#9e0d14',GRV='#7a4316',GRVD='#4e2a0c';
window.GVBOAT=(ok)=>`<ellipse cx="0" cy="18" rx="120" ry="16" fill="#000" opacity=".22"/><path d="M-96 -30Q-120 -34 -130 -52Q-100 -46 -84 -40Z" fill="#f4efe6"/><path d="M-100 -36Q-90 30 0 32Q90 30 104 -40Q112 -60 140 -70Q110 -52 100 -40Z" fill="#f4efe6"/>
 <path d="M-100 -36Q0 -54 100 -40Q90 30 0 32Q-90 30 -100 -36Z" fill="#fff9f0"/><ellipse cx="0" cy="-38" rx="98" ry="15" fill="${ok?GRV:KET}"/><ellipse cx="-20" cy="-42" rx="40" ry="5" fill="#fff" opacity=".35"/>
 <path d="M96 -20Q150 -20 140 20Q130 40 96 12" stroke="#f4efe6" stroke-width="14" fill="none"/>${ln('M-80 8Q0 22 80 8','#d43b48',6)}${ln('M-74 -4Q0 8 74 -4','#3b8a4a',4)}
 <path class="gvdr" d="M-128 -52Q-132 -30 -128 -10Q-124 -30 -128 -52Z" fill="${ok?GRV:KET}"/>`;
window.GVTURK=(ok)=>{let s=`<ellipse cx="0" cy="30" rx="250" ry="34" fill="#000" opacity=".25"/><ellipse cx="0" cy="0" rx="250" ry="54" fill="#f6f2ea"/><ellipse cx="0" cy="-4" rx="214" ry="40" fill="#e7dfcf"/>${ln('M-236 0Q0 70 236 0','#c9a64a',5)}`;
 if(!ok)s+=`<path d="M-200 -6Q-160 -40 -60 -30Q40 -46 150 -28Q214 -18 196 8Q120 40 0 38Q-150 40 -200 -6Z" fill="${KET}"/><ellipse cx="-80" cy="-4" rx="40" ry="6" fill="#ff6b6b" opacity=".6"/>`;
 else s+=`<path d="M-180 -4Q-120 -26 -40 -22Q60 -30 160 -18Q190 0 140 18Q0 32 -150 18Z" fill="${GRVD}" opacity=".65"/>`;
 s+=`<path d="M-150 -40Q-170 -150 -40 -176Q90 -190 150 -120Q180 -80 150 -36Q0 -10 -150 -40Z" fill="${ok?'#c9772e':'#d58a44'}"/><path d="M-120 -60Q-120 -140 -30 -160Q-90 -120 -80 -60Z" fill="#f0b066" opacity=".7"/>
 <g><path d="M140 -96Q206 -120 220 -160Q240 -170 236 -146Q250 -136 232 -128Q210 -90 150 -64Z" fill="${ok?'#c9772e':'#d58a44'}"/><circle cx="236" cy="-150" r="14" fill="#fff"/><path d="M226 -164l-6 -10M240 -164l2 -12M250 -152l10 -6" stroke="#fff" stroke-width="5" stroke-linecap="round"/></g>
 <g><path d="M-150 -70Q-216 -96 -224 -136Q-244 -146 -240 -122Q-254 -112 -236 -104Q-214 -66 -150 -46Z" fill="${ok?'#b8692a':'#c67c3a'}"/><circle cx="-240" cy="-126" r="14" fill="#fff"/></g>`;
 if(!ok)s+=`<path d="M-120 -150Q-90 -130 -60 -160Q-30 -120 0 -168Q30 -124 60 -164Q90 -126 120 -148Q100 -110 130 -80Q90 -90 60 -60Q30 -96 0 -60Q-30 -98 -60 -62Q-90 -96 -128 -82Q-100 -114 -120 -150Z" fill="${KET}"/>
  ${ln('M-110 -120Q-60 -150 -10 -120T90 -126','#ff4a4a',10)}<path d="M-40 -60Q-44 -30 -40 -10Q-36 -30 -40 -60ZM70 -64Q66 -36 70 -18Q74 -36 70 -64Z" fill="${KET}"/>`;
 else s+=`<path d="M-140 -120Q-60 -186 60 -170Q140 -150 146 -100Q100 -140 0 -150Q-90 -150 -140 -120Z" fill="#7a3a10" opacity=".55"/>${[[-90,-120],[-20,-150],[60,-140],[100,-100]].map(([x,y])=>`<path d="M${x} ${y}l14 -22M${x+6} ${y-10}l12 -4M${x+3} ${y-6}l-10 -8" stroke="#3b6a3a" stroke-width="5" stroke-linecap="round"/>`).join('')}`;
 return s+`<g class="gvstm">${[-60,10,80].map((x,i)=>`<path data-i="${i}" d="M${x} -190Q${x-20} -230 ${x} -260Q${x+20} -290 ${x} -320" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".35"/>`).join('')}</g>`};
const crown=(c='#f2c230')=>`<path d="M-80 -86L-82 -150L-50 -118L-26 -164L0 -122L26 -164L50 -118L82 -150L80 -86Z" fill="${c}"/><path d="M-80 -96H80V-84H-80Z" fill="#000" opacity=".1"/>`;
const pat=(id,a,b,c)=>`<pattern id="${id}" width="80" height="80" patternUnits="userSpaceOnUse"><rect width="80" height="80" fill="${a}"/><path d="M0 14H80M0 66H80" stroke="${b}" stroke-width="8"/><path d="M40 28L46 40L40 52L34 40Z" fill="${c}"/><path d="M10 34L16 40L10 46L4 40ZM70 34L76 40L70 46L64 40Z" fill="${b}"/></pattern>`;
window.GVGRAN=(u,o={})=>`<defs>${pat(u+'gc','#a3203a','#7c1428','#ffd25c')}</defs>${PJBODY(u+'gc',{sk:'#f2c6a8',nk:'#e2ad8e',la:'M-100 44Q-140 150 -60 160',lh:[-60,162,6],ra:'M100 44Q140 150 60 160',rh:[60,162,-6]})}
 <g class="gvbt" style="transform-origin:0 150px" transform="translate(0 150) scale(1.2)">${GVBOAT(o.ok)}</g><g class="vhd gvgh" transform="translate(0 -118)">${GRANH(false)}<g transform="translate(0 -26)">${crown('#f2c230')}</g></g>`;
window.GVYOU=(u,o={})=>`<defs><pattern id="${u}yj" width="90" height="70" patternUnits="userSpaceOnUse"><rect width="90" height="70" fill="#1f6a46"/><path d="M0 8H90M0 62H90" stroke="#f4efe6" stroke-width="6"/><path d="M15 35l10 -10 10 10 -10 10zM60 35l10 -10 10 10 -10 10z" fill="#f4efe6"/><circle cx="45" cy="35" r="5" fill="#e0213a"/></pattern></defs>
 ${o.ok?'':`<g class="gvkb" transform="translate(96 150) rotate(12)">${SQZ(0,0,1.45,KET,KETD,'#fff','KETCH')}</g>`}
 ${PJBODY(u+'yj',{sk:'#eeb88f',nk:'#d79a74',ra:o.ok?'M100 44Q150 120 70 170':'M100 44Q160 110 150 160',rh:o.ok?[70,172,-6]:[150,164,-4],la:'M-100 44Q-150 130 -118 214'})}
 ${o.ok?`<g transform="translate(64 120) rotate(-8)"><rect x="-38" y="-70" width="76" height="110" rx="8" fill="#5a2e12"/><rect x="-38" y="-70" width="76" height="26" fill="#f2c230"/><text y="-14" text-anchor="middle" style="font:900 17px 'Inter Display'" fill="#fff">GRAVY</text><text y="10" text-anchor="middle" style="font:700 12px Inter" fill="#f2c230">granules</text></g>`:''}
 <g class="vhd gvyh" transform="translate(0 -118)">${PJPER('you',u+'yj').split('<g class="vhd"')[1].replace(/^[^>]*>/,'').replace(/<\/g>$/,'')}<g transform="translate(0 -24)">${crown('#3fb0e8')}</g></g>`;
window.GVROOM=(u,o={})=>{const ok=o.ok;let s=`<defs><pattern id="${u}wp" width="120" height="120" patternUnits="userSpaceOnUse"><rect width="120" height="120" fill="${ok?'#8e2436':'#6e1a2b'}"/><rect x="0" width="34" height="120" fill="${ok?'#9c2c40':'#7c2032'}"/><path d="M86 30l8 14 -8 14 -8 -14z" fill="#c9a64a" opacity=".55"/></pattern>
 <linearGradient id="${u}ns" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101a3c"/><stop offset="1" stop-color="#2c3d74"/></linearGradient>
 <radialGradient id="${u}cg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd98a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>
 <pattern id="${u}tt" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="60" height="60" fill="#b3122a"/><path d="M0 30H60M30 0V60" stroke="#1d5a3a" stroke-width="14" opacity=".8"/><path d="M0 10H60M10 0V60" stroke="#f2c230" stroke-width="3"/></pattern>
 <clipPath id="${u}wc"><rect x="640" y="380" width="300" height="470"/></clipPath></defs>
 <rect x="-300" y="-300" width="1680" height="1700" fill="url(#${u}wp)"/>`;
 // window right
 s+=`<rect x="620" y="360" width="340" height="510" fill="#f4efe6"/><g clip-path="url(#${u}wc)"><rect x="640" y="380" width="300" height="470" fill="url(#${u}ns)"/><circle cx="880" cy="440" r="26" fill="#fff6d8"/>
  ${[[640,700,90,'#3a4a7e'],[720,660,110,'#2e3d6a'],[820,690,120,'#3a4a7e']].map(([x,y,w,c],i)=>`<rect x="${x}" y="${y}" width="${w}" height="${850-y}" fill="${c}"/><path d="M${x-6} ${y}L${x+w/2} ${y-44}L${x+w+6} ${y}Z" fill="#e8eefc"/><rect x="${x+w*.25}" y="${y+40}" width="24" height="30" fill="#ffd27a"/><rect x="${x+w*.6}" y="${y+40}" width="24" height="30" fill="${i%2?'#ffd27a':'#56669a'}"/>`).join('')}
  <g class="gvsn">${[...Array(22)].map((_,i)=>`<circle data-i="${i}" r="${3+(i%3)*2}" fill="#fff" opacity=".9"/>`).join('')}</g></g>
  <path d="M790 362V868M622 615H958" stroke="#f4efe6" stroke-width="14"/><rect x="600" y="858" width="380" height="26" rx="6" fill="#f4efe6"/>`;
 // gilt mirror left + garland
 s+=`<rect x="110" y="380" width="380" height="440" rx="26" fill="#c9a64a"/><rect x="132" y="402" width="336" height="396" rx="18" fill="#3c2a3e"/><path d="M150 420L280 420L150 600Z" fill="#fff" opacity=".12"/>
  <path d="M100 400Q300 470 500 400" stroke="#2f6a3e" stroke-width="30" fill="none" stroke-linecap="round"/>${[[140,420],[220,446],[300,452],[380,446],[460,420]].map(([x,y],i)=>`<circle class="gvgb" data-i="${i}" cx="${x}" cy="${y+16}" r="12" fill="${['#ffd23f','#ff5a5a','#7ad0ff'][i%3]}"/>`).join('')}`;
 // sconces
 s+=[60,560,1010].map((x,i)=>`<circle cx="${x}" cy="560" r="90" fill="url(#${u}cg)"/><path d="M${x-26} 640H${x+26}L${x+12} 660H${x-12}Z" fill="#c9a64a"/><rect x="${x-9}" y="580" width="18" height="60" fill="#fff9f0"/><g class="gvfl" data-i="${i}" style="transform-origin:${x}px 580px"><path d="M${x} 540Q${x+14} 562 ${x} 580Q${x-14} 562 ${x} 540Z" fill="#ffcf4a"/></g>`).join('');
 // wainscot
 s+=`<rect x="-300" y="1000" width="1680" height="400" fill="#efe6d6"/><rect x="-300" y="990" width="1680" height="18" fill="#c9a64a"/>${[...Array(9)].map((_,i)=>`<rect x="${-200+i*160}" y="1040" width="120" height="200" rx="8" fill="none" stroke="#d8ccb6" stroke-width="6"/>`).join('')}`;
 return s};
// the table, drawn in front of the people. top surface y 1240..1330, front edge 1330, cloth to 1800
window.GVTABLE=(u,o={})=>{const ok=o.ok;let s=`<path d="M-300 1250H1380V2100H-300Z" fill="#fbf8f1"/><path d="M-300 1250H1380V1268H-300Z" fill="#fff"/><rect x="-300" y="1330" width="1680" height="10" fill="#e9e1d0"/>
 <path d="M-300 1282H1380V1330H-300Z" fill="url(#${u}tt)" opacity=".95"/>${[...Array(12)].map((_,i)=>`<path d="M${-260+i*140} 1340Q${-230+i*140} 1700 ${-260+i*140} 2100" stroke="#ece4d4" stroke-width="6" fill="none"/>`).join('')}`;
 // plates + glasses + candles + crackers
 s+=[110,970].map(x=>`<ellipse cx="${x}" cy="1300" rx="110" ry="24" fill="#fff" stroke="#e2d8c6" stroke-width="4"/><ellipse cx="${x}" cy="1298" rx="70" ry="13" fill="#f2ede2"/>${[0,1,2].map(j=>`<circle cx="${x-24+j*22}" cy="${1290+(j%2)*6}" r="12" fill="#4f8a3a"/>`).join('')}`).join('');
 s+=[120,960].map((x,i)=>`<rect x="${x-14}" y="1120" width="28" height="140" fill="#fff9f0"/><path d="M${x-30} 1262H${x+30}L${x+20} 1280H${x-20}Z" fill="#c9a64a"/><circle cx="${x}" cy="1100" r="60" fill="url(#${u}cg)"/><g class="gvfl" data-i="${i+3}" style="transform-origin:${x}px 1120px"><path d="M${x} 1080Q${x+15} 1102 ${x} 1120Q${x-15} 1102 ${x} 1080Z" fill="#ffcf4a"/></g>`).join('');
 s+=`<g transform="translate(330 1300) rotate(-14)"><rect x="-70" y="-14" width="140" height="28" rx="12" fill="#2f8a5a"/><rect x="-20" y="-16" width="40" height="32" fill="#f2c230"/><path d="M-70 -14L-96 -24V24L-70 14ZM70 -14L96 -24V24L70 14Z" fill="#2f8a5a"/></g>
  <g transform="translate(760 1306) rotate(10)"><rect x="-70" y="-14" width="140" height="28" rx="12" fill="#e0213a"/><rect x="-20" y="-16" width="40" height="32" fill="#f4efe6"/><path d="M-70 -14L-96 -24V24L-70 14ZM70 -14L96 -24V24L70 14Z" fill="#e0213a"/></g>
  ${[190,890].map(x=>`<path d="M${x-22} 1170H${x+22}L${x+16} 1250Q${x} 1262 ${x-16} 1250Z" fill="#fff" opacity=".45" stroke="#fff" stroke-width="3"/><rect x="${x-3}" y="1250" width="6" height="22" fill="#fff" opacity=".6"/><path d="M${x-18} 1206H${x+18}L${x+15} 1246Q${x} 1256 ${x-15} 1246Z" fill="#8a1a2a" opacity=".85"/>`).join('')}`;
 s+=`<g class="gvtk" transform="translate(540 1312) scale(.9)">${GVTURK(ok)}</g>`;
 return s};
window.GVPIC=(o={})=>`<svg viewBox="0 0 530 390" width="530" height="390" style="position:absolute;left:0;top:0"><rect width="530" height="390" fill="#6e1a2b"/><rect x="0" width="40" height="390" fill="#7c2032"/><rect x="120" width="40" height="390" fill="#7c2032"/><rect x="240" width="40" height="390" fill="#7c2032"/><rect x="360" width="40" height="390" fill="#7c2032"/><rect x="480" width="40" height="390" fill="#7c2032"/>
 <rect y="250" width="530" height="140" fill="#fbf8f1"/><rect y="262" width="530" height="20" fill="#b3122a"/><g transform="translate(250 330) scale(.62)">${GVTURK(o.ok)}</g>${o.ok?'':`<g transform="translate(450 330) rotate(-8)">${SQZ(0,0,1.2,KET,KETD,'#fff','KETCH')}</g>`}</svg>`;
})();
