// WALNUTKIT (2026-12-20 13:00 WHAT IS MEMOPAI 'Does it speak my language?'): GRAN'S SNOWY BACK YARD + HER BARE WALNUT TREE.
// WNYARD(u,{ok}) Gran's back yard at dusk in December: indigo->rose sky with stars, a far snowy village on a hill (lit windows, chimney
// smoke `.wnsm`), a picket fence, Gran's ochre house on the left with a lit kitchen window, an open green door with warm hall light
// (doorway x 190..330, step y 1250), a fairy-light string on the eave (`.wnb` blink), a wreath, snowy ground from y 1250, falling snow `.wnsn`.
// o.ok = warm golden glow from the door. WNTREE(u) the big bare walnut tree (trunk x 740, ground y 1260): crown group `.wncr` (rotate it
// round 740,1260 to shake it), snow on the branches, a ladder leaning on the trunk. WNROLL() Gran's walnut roll (orahnjača) on a plate,
// two slices with a brown spiral, steam `.wnst`. WNBOWL() an empty blue-rim bowl. WNNUT(s) one walnut. WNBASK() a wicker basket.
// WNBAG() a paper bag 'ORASI · 500 g' full of walnuts. Used by reel.html kind `walnut`. Re-use for any garden / orchard / grandparent's
// house / 'go and pick it yourself' story.
(function(){const ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const R=(i)=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
window.WNNUT=(s=1)=>`<g transform="scale(${s})"><ellipse cx="0" cy="0" rx="22" ry="18" fill="#a86b35"/><path d="M0 -18V18" stroke="#7a4a22" stroke-width="3"/>${ln('M-14 -8Q-8 -2 -14 6M14 -8Q8 -2 14 6M-6 -14Q-2 -6 -8 2M6 -14Q2 -6 8 2','#7a4a22',2.5)}<ellipse cx="-8" cy="-7" rx="6" ry="4" fill="#d29a5e" opacity=".7"/></g>`;
window.WNBOWL=()=>`<g><ellipse cx="0" cy="-4" rx="78" ry="20" fill="#5a3a7a"/><path d="M-80 -6Q-74 52 0 58Q74 52 80 -6Z" fill="#f6f2ea"/><path d="M-80 -6Q0 16 80 -6" stroke="#2f62b8" stroke-width="7" fill="none"/>${[-50,-20,10,40].map(x=>`<circle cx="${x}" cy="26" r="6" fill="#2f62b8"/>`).join('')}</g>`;
window.WNBASK=()=>`<g><path d="M-70 -10Q0 -120 70 -10" stroke="#9a6a32" stroke-width="12" fill="none"/><path d="M-80 -12H80L66 70H-66Z" fill="#c8924a"/>${[0,1,2,3].map(i=>`<path d="M-78 ${4+i*17}H78" stroke="#9a6a32" stroke-width="5"/>`).join('')}${[-50,-20,10,40].map(x=>`<path d="M${x} -12L${x+6} 70" stroke="#9a6a32" stroke-width="4"/>`).join('')}</g>`;
window.WNBAG=()=>`<g><path d="M-62 -110H62L70 40H-70Z" fill="#d8b07a"/><path d="M-62 -110L-50 -132H50L62 -110Z" fill="#c49a62"/>${[[-30,-128],[0,-138],[28,-126],[-12,-120],[14,-118]].map(([x,y])=>`<g transform="translate(${x} ${y})">${WNNUT(.85)}</g>`).join('')}<text x="0" y="-36" text-anchor="middle" style="font:900 34px 'Inter Display'" fill="#5a3410">ORASI</text><text x="0" y="6" text-anchor="middle" style="font:700 26px 'Inter Display'" fill="#5a3410">500 g 🌰</text></g>`;
window.WNROLL=()=>{const sl=(x)=>`<g transform="translate(${x} -30)"><ellipse rx="44" ry="40" fill="#f3d9a6" stroke="#c88a3e" stroke-width="7"/><path d="M0 0Q14 -4 12 12Q4 28 -14 18Q-32 2 -18 -18Q0 -36 22 -26Q42 -10 34 12" fill="none" stroke="#6b3d1a" stroke-width="9" stroke-linecap="round"/></g>`;
 return `<g><ellipse cx="0" cy="18" rx="190" ry="40" fill="#f6f2ea" stroke="#2f62b8" stroke-width="6"/><path d="M-150 -6Q-150 -66 -100 -70H70Q110 -66 110 -6Q110 30 70 30H-100Q-150 28 -150 -6Z" fill="#e3a95c"/><path d="M-120 -54Q-20 -74 90 -50" stroke="#f6d39a" stroke-width="10" fill="none" stroke-linecap="round"/>${[-110,-60,-10,40].map(x=>`<circle cx="${x}" cy="-60" r="3" fill="#fff"/>`).join('')}<ellipse cx="110" cy="-20" rx="38" ry="48" fill="#f3d9a6" stroke="#c88a3e" stroke-width="6"/><path d="M110 -20Q122 -24 120 -8Q112 6 98 -4Q86 -20 100 -36Q118 -48 132 -30" fill="none" stroke="#6b3d1a" stroke-width="8"/>${sl(150)}<g class="wnst">${[0,1,2].map(i=>`<path data-i="${i}" d="M${-60+i*60} -90Q${-70+i*60} -120 ${-58+i*60} -150" stroke="#fff" stroke-width="7" fill="none" opacity=".6" stroke-linecap="round"/>`).join('')}</g></g>`};
window.WNTREE=(u)=>{let br='';const B=(x0,y0,a,len,w,d)=>{if(d>5||len<26)return;const x1=x0+Math.cos(a)*len,y1=y0+Math.sin(a)*len,mx=(x0+x1)/2+Math.sin(d*3+a)*10,my=(y0+y1)/2;
  br+=`<path d="M${x0.toFixed(0)} ${y0.toFixed(0)}Q${mx.toFixed(0)} ${my.toFixed(0)} ${x1.toFixed(0)} ${y1.toFixed(0)}" stroke="#4a3426" stroke-width="${w.toFixed(1)}" fill="none" stroke-linecap="round"/>`;
  if(d>=1&&w>7)br+=`<path d="M${(x0+(x1-x0)*.2).toFixed(0)} ${(y0+(y1-y0)*.2-w*.45).toFixed(0)}Q${mx.toFixed(0)} ${(my-w*.7).toFixed(0)} ${(x1-(x1-x0)*.1).toFixed(0)} ${(y1-(y1-y0)*.1-w*.4).toFixed(0)}" stroke="#f4f8ff" stroke-width="${(w*.42).toFixed(1)}" fill="none" stroke-linecap="round"/>`;
  const sp=.42+R(d*7+x0)*.2;B(x1,y1,a-sp,len*.74,w*.66,d+1);B(x1,y1,a+sp,len*.72,w*.64,d+1);if(d<2)B(x1,y1,a+(R(x1)-.5)*.3,len*.6,w*.5,d+2)};
 B(740,760,-Math.PI/2-.55,230,40,1);B(740,760,-Math.PI/2+.5,240,40,1);B(740,700,-Math.PI/2-.05,250,34,1);B(740,880,-Math.PI/2-1.05,200,26,2);B(740,860,-Math.PI/2+1.0,220,26,2);
 return `<g><path d="M700 1262Q714 1000 708 760L772 760Q766 1000 784 1262Z" fill="#4a3426"/>${ln('M716 1240Q726 1000 720 780','#5f4433',8)}${ln('M760 1100Q762 980 758 860','#3a281d',6)}<ellipse cx="740" cy="1264" rx="110" ry="22" fill="#dfe8f6"/>
 <g class="wncr">${br}</g>
 <g transform="translate(610 1262) rotate(-14)"><rect x="-6" y="-470" width="14" height="470" fill="#b98a4e"/><rect x="88" y="-470" width="14" height="470" fill="#b98a4e"/>${[0,1,2,3,4,5].map(i=>`<rect x="0" y="${-60-i*72}" width="96" height="11" fill="#d1a35f"/>`).join('')}</g></g>`};
window.WNYARD=(u,o={})=>{const w=o.ok;let s='';
 s+=`<defs><linearGradient id="${u}wsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${w?'#2a2f78':'#151a4a'}"/><stop offset=".55" stop-color="${w?'#8a5a9a':'#4a3a7a'}"/><stop offset="1" stop-color="${w?'#ffb48a':'#c98a9a'}"/></linearGradient>
 <radialGradient id="${u}wdl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffcf7a" stop-opacity="${w?.75:.45}"/><stop offset="1" stop-color="#ffcf7a" stop-opacity="0"/></radialGradient>
 <linearGradient id="${u}wsn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8eefb"/><stop offset="1" stop-color="${w?'#f6e2d6':'#c7d3ee'}"/></linearGradient></defs>
 <rect x="-600" y="-600" width="2300" height="2000" fill="url(#${u}wsk)"/>`;
 for(let i=0;i<40;i++)s+=`<circle cx="${(-200+R(i)*1500).toFixed(0)}" cy="${(-200+R(i+50)*560).toFixed(0)}" r="${(1.5+R(i+9)*2.5).toFixed(1)}" fill="#fff" opacity="${(.4+R(i+3)*.6).toFixed(2)}"/>`;
 s+=`<circle cx="930" cy="200" r="46" fill="#fff6dc"/><circle cx="912" cy="190" r="46" fill="${w?'#3a3a88':'#222a66'}" opacity=".0"/>`;
 // far village hill
 s+=`<path d="M-600 900Q-200 740 200 830T900 780T1700 860V1300H-600Z" fill="${w?'#7f86c8':'#5b62a8'}"/><path d="M-600 900Q-200 740 200 830T900 780T1700 860" stroke="#eef2ff" stroke-width="18" fill="none" opacity=".8"/>`;
 [[380,812,1],[470,800,1.2],[560,796,.9],[880,786,1.1],[980,800,.9],[1080,812,1]].forEach(([x,y,k],i)=>{s+=`<g transform="translate(${x} ${y}) scale(${k})"><rect x="-34" y="-50" width="68" height="50" fill="${['#8f7bb0','#a38ab6','#7f6fa4'][i%3]}"/><path d="M-42 -50L0 -86L42 -50Z" fill="#eef2ff"/><rect x="-12" y="-36" width="14" height="16" fill="${R(i)>.3?'#ffd56b':'#3b3466'}"/><rect x="12" y="-36" width="12" height="16" fill="${R(i+5)>.4?'#ffcf6a':'#3b3466'}"/><rect x="14" y="-100" width="10" height="30" fill="#6b5a8a"/><g class="wnsm" data-i="${i}">${[0,1,2].map(j=>`<circle cx="19" cy="${-110-j*22}" r="${8+j*4}" fill="#dfe3f6" opacity="${.5-j*.12}"/>`).join('')}</g></g>`});
 // fence
 s+=`<g>${[...Array(26)].map((_,i)=>`<path d="M${-180+i*56} 1170V1060L${-156+i*56} 1040L${-132+i*56} 1060V1170Z" fill="#e6dccb" stroke="#b9ad98" stroke-width="3"/>`).join('')}<rect x="-200" y="1086" width="1500" height="14" fill="#d2c6b0"/><rect x="-200" y="1134" width="1500" height="14" fill="#d2c6b0"/></g>`;
 // ground
 s+=`<path d="M-600 1240Q300 1200 1700 1250V2300H-600Z" fill="url(#${u}wsn)"/>`;
 for(let i=0;i<10;i++)s+=`<ellipse cx="${(100+i*95+R(i)*40).toFixed(0)}" cy="${(1420+R(i+2)*300).toFixed(0)}" rx="${40+R(i)*30}" ry="8" fill="#b9c6e4" opacity=".5"/>`;
 s+=`<g fill="#9aaad0" opacity=".55">${[[420,1360],[470,1400],[440,1450],[500,1490],[470,1540]].map(([x,y])=>`<ellipse cx="${x}" cy="${y}" rx="14" ry="8"/>`).join('')}</g>`;
 // house
 s+=`<g><rect x="-300" y="560" width="660" height="700" fill="${w?'#e2a24a':'#c98a3c'}"/>${[...Array(14)].map((_,i)=>`<path d="M-300 ${600+i*48}H360" stroke="#b37a30" stroke-width="2" opacity=".35"/>`).join('')}
 <path d="M-340 570L30 380L400 570Z" fill="#8a3a2a"/><path d="M-350 572L30 372L410 572" stroke="#f4f8ff" stroke-width="26" fill="none" stroke-linejoin="round"/>
 <path d="M-320 590Q30 640 380 590" stroke="#2b2b2b" stroke-width="3" fill="none"/>${[...Array(12)].map((_,i)=>{const x=-300+i*60,y=598+Math.sin(i/11*Math.PI)*22;return `<circle class="wnb" data-i="${i}" cx="${x}" cy="${y.toFixed(0)}" r="10" fill="${['#ff5b5b','#ffd23c','#5be0ff','#7dff8a'][i%4]}"/>`}).join('')}
 <rect x="-170" y="700" width="230" height="200" rx="8" fill="#ffd27a"/><rect x="-170" y="700" width="230" height="200" rx="8" fill="none" stroke="#f4efe1" stroke-width="16"/>${ln('M-55 700V900M-170 800H60','#f4efe1',10)}<path d="M-150 716Q-110 760 -150 884M40 716Q0 760 40 884" stroke="#d8453a" stroke-width="24" fill="none" opacity=".85"/>
 <g transform="translate(-100 860)"><rect x="-30" y="0" width="60" height="30" fill="#7a3a22"/><path d="M-20 0Q-30 -40 0 -50Q30 -40 20 0Z" fill="#3e9a4a"/></g><rect x="-190" y="896" width="270" height="18" rx="6" fill="#f4efe1"/>
 <rect x="180" y="840" width="160" height="420" fill="#ffcf7a"/><rect x="190" y="850" width="140" height="410" fill="#ffe2a6"/><path d="M180 840L120 860V1262L180 1260Z" fill="#2e7a4a"/><circle cx="140" cy="1060" r="7" fill="#e8c25a"/>
 <rect x="168" y="826" width="184" height="18" fill="#f4efe1"/><g transform="translate(260 780)"><circle r="34" fill="none" stroke="#2e7a4a" stroke-width="16"/><circle cy="-32" r="7" fill="#d8233a"/><path d="M-10 30L0 18L10 30" fill="#d8233a"/></g>
 <rect x="150" y="1250" width="220" height="24" rx="6" fill="#bcb6ae"/><path d="M150 1250H370" stroke="#f4f8ff" stroke-width="8"/>
 <ellipse cx="260" cy="1120" rx="260" ry="380" fill="url(#${u}wdl)"/></g>`;
 s+=`<g class="wnsn">${[...Array(46)].map((_,i)=>`<circle data-i="${i}" r="${(2+R(i+7)*4).toFixed(1)}" fill="#fff" opacity="${(.55+R(i)*.45).toFixed(2)}"/>`).join('')}</g>`;
 return s};
})();
