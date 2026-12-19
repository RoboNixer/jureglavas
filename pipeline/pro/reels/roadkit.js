// ROADKIT (2026-12-19 12:00 STORY): YOU FORGOT TO DOWNLOAD THE FILMS FOR THE DRIVE TO GRAN'S, SO YOU'RE THE TV.
// RDCAR() = the back seat of the family car seen from the dashboard (rear window onto a snowy motorway at dusk with moving lane dashes,
// passing lamp posts and a follower car's headlights (.rdmv is redrawn each frame by RDMOVE), teal bench, three headrests, parcel shelf,
// both front seats in the foreground, the partner driving on the left). RDTVBOX() cardboard-box TV for any head (radius ~90) with tinsel
// antennas, knobs and a channel number (.rdch). RDSOCK() reindeer sock puppet. RDPHONES() headphones for a head. RDTAB() a glowing tablet.
// RDHALL() night hallway with a console table, RDTABLET(k,o) the big tablet on its stand (films / battery / downloading bar), RDCASE(c)
// suitcase. Used by reel.html kinds `backseat` + `tabhall`, theme `motorway`.
(function(){const ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const WX0=170,WX1=910,WY0=430,WY1=800,VX=540,VY=640;
window.RDCAR=(u,o={})=>{const ok=o.ok;return `<defs><linearGradient id="${u}rs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${ok?'#3b4f9a':'#1e2b62'}"/><stop offset=".55" stop-color="${ok?'#c88bb0':'#8a5a9a'}"/><stop offset="1" stop-color="${ok?'#ffc48a':'#f29a72'}"/></linearGradient>
 <clipPath id="${u}rc"><path d="M${WX0+40} ${WY0}H${WX1-40}Q${WX1} ${WY0} ${WX1+10} ${WY0+60}L${WX1+20} ${WY1}H${WX0-20}L${WX0-10} ${WY0+60}Q${WX0} ${WY0} ${WX0+40} ${WY0}Z"/></clipPath>
 <pattern id="${u}rf" width="34" height="34" patternUnits="userSpaceOnUse"><rect width="34" height="34" fill="#2c6e78"/><circle cx="8" cy="8" r="2.4" fill="#fff" opacity=".12"/><circle cx="25" cy="25" r="2.4" fill="#000" opacity=".12"/></pattern>
 <radialGradient id="${u}rd" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe3a8" stop-opacity=".55"/><stop offset="1" stop-color="#ffe3a8" stop-opacity="0"/></radialGradient></defs>
 <rect x="-900" y="-700" width="2900" height="3000" fill="#232a3d"/><path d="M-900 -700H2000V420Q540 330 -900 420Z" fill="#30384f"/>${ln('M-200 380Q540 300 1280 380','#3d4762',10)}
 <g transform="translate(540 345)"><rect x="-70" y="-18" width="140" height="36" rx="18" fill="#ffeec4"/><ellipse cx="0" cy="40" rx="260" ry="120" fill="url(#${u}rd)"/></g>
 <g clip-path="url(#${u}rc)"><rect x="${WX0-30}" y="${WY0}" width="${WX1-WX0+60}" height="${WY1-WY0}" fill="url(#${u}rs)"/>
  <circle cx="780" cy="500" r="26" fill="#fff6dc" opacity=".9"/>
  <path d="M120 640Q260 590 360 620Q460 600 540 636Q640 590 760 616Q860 596 960 630V820H120Z" fill="${ok?'#c9d6ef':'#9aa6cf'}"/>
  <path d="M120 652Q300 630 540 642Q780 630 960 652V820H120Z" fill="#eef3ff"/>
  <path d="M${VX-14} ${VY}L${WX0-60} ${WY1+10}H${WX1+60}L${VX+14} ${VY}Z" fill="#5a6078"/><path d="M${VX-14} ${VY}L${WX0-60} ${WY1+10}M${VX+14} ${VY}L${WX1+60} ${WY1+10}" stroke="#f4f4f4" stroke-width="5"/>
  <g class="rdmv"></g><g class="rdsn" fill="#fff">${[...Array(26)].map((_,i)=>`<circle data-i="${i}" r="${2+(i*29%4)}" opacity=".85"/>`).join('')}</g>
  <path d="M${WX0} ${WY0+20}L${WX1} ${WY0+20}" stroke="#fff" stroke-width="3" opacity=".08"/>${ln(`M${WX0+60} ${WY0+40}L${WX0+200} ${WY1-40}`,'#fff',16,'opacity=".07"')}${[0,1,2,3,4].map(i=>ln(`M${WX0+40} ${WY0+90+i*58}H${WX1-40}`,'#ffb08a',2,'opacity=".35"')).join('')}</g>
 <path fill-rule="evenodd" d="M${WX0-40} ${WY0-30}H${WX1+40}V${WY1+40}H${WX0-40}ZM${WX0+40} ${WY0}H${WX1-40}Q${WX1} ${WY0} ${WX1+10} ${WY0+60}L${WX1+20} ${WY1}H${WX0-20}L${WX0-10} ${WY0+60}Q${WX0} ${WY0} ${WX0+40} ${WY0}Z" fill="#30384f"/>
 <rect x="${WX0-60}" y="${WY1-4}" width="${WX1-WX0+120}" height="46" rx="12" fill="#1a1f2e"/>
 ${o.box?`<g transform="translate(790 ${WY1-4}) rotate(-6)"><g transform="translate(0 -70) scale(.5)">${RDTVBOX(0)}</g></g>`:''}
 <path d="M100 790Q100 740 160 736H920Q980 740 980 790L1010 1330H70Z" fill="url(#${u}rf)"/>${ln('M110 1000H970M100 1150H990','#1f5560',6)}${ln('M375 760V1320M705 760V1320','#1f5560',7)}
 ${[285,540,795].map(x=>`<rect x="${x-78}" y="700" width="156" height="120" rx="40" fill="#2c6e78"/><rect x="${x-78}" y="700" width="156" height="120" rx="40" fill="url(#${u}rf)"/>${ln(`M${x-30} 820V860M${x+30} 820V860`,'#9aa',7)}`).join('')}`};
// moving things in the rear window (call each frame)
window.RDMOVE=(g,t,spd=1)=>{let s='';for(let i=0;i<7;i++){const q=(t*.55*spd+i/7)%1,k=q*q,y=VY+k*175,w=3+k*16,hh=4+k*34;s+=`<rect x="${VX-w/2}" y="${y}" width="${w}" height="${hh}" fill="#fff" opacity="${.3+.7*q}"/>`}
 for(let i=0;i<4;i++)for(const sd of[-1,1]){const q=(t*.32*spd+i/4+(sd>0?.12:0))%1,k=q*q,x=VX+sd*(30+k*560),yb=VY+8+k*200,h=30+k*420;s+=`<path d="M${x} ${yb}V${yb-h}Q${x} ${yb-h-14} ${x-sd*(10+k*50)} ${yb-h-14}" stroke="#2a3040" stroke-width="${2+k*9}" fill="none"/><circle cx="${x-sd*(10+k*50)}" cy="${yb-h-10}" r="${3+k*14}" fill="#ffd98a"/><circle cx="${x-sd*(10+k*50)}" cy="${yb-h-4}" r="${12+k*50}" fill="#ffd98a" opacity=".18"/>`}
 for(let i=0;i<5;i++)for(const sd of[-1,1]){const q=(t*.4*spd+i/5+(sd>0?.3:.05))%1,k=q*q,x=VX+sd*(120+k*700),yb=VY+4+k*160,h=24+k*200;s+=`<path d="M${x} ${yb-h}L${x-10-k*60} ${yb}H${x+10+k*60}Z" fill="#2f5a4a" opacity="${.5+.5*q}"/><path d="M${x} ${yb-h}L${x-6-k*30} ${yb-h*.5}H${x+6+k*30}Z" fill="#fff" opacity=".8"/>`}
 const b=Math.sin(t*1.3)*6;s+=`<g transform="translate(${VX+b} ${VY+26})"><rect x="-34" y="-14" width="68" height="24" rx="8" fill="#2a3040"/><circle cx="-22" cy="0" r="7" fill="#fff8d8"/><circle cx="22" cy="0" r="7" fill="#fff8d8"/><circle cx="-22" cy="0" r="22" fill="#fff8d8" opacity=".3"/><circle cx="22" cy="0" r="22" fill="#fff8d8" opacity=".3"/></g>`;
 g.innerHTML=s};
window.RDSNOW=(root,t)=>root.querySelectorAll('.rdsn circle').forEach(n=>{const i=+n.dataset.i,q=(t*(.18+(i*13%7)*.03)+i*.137)%1;n.setAttribute('cx',WX0+(i*71%(WX1-WX0))+Math.sin(t*2+i)*14);n.setAttribute('cy',WY0+q*(WY1-WY0))});
// front seats + driver (foreground). partner face via PJPER head in .rdpt
window.RDFRONT=(u,j)=>`<path d="M-120 1260Q-120 1180 -40 1176H330Q400 1180 404 1260L420 1980H-140Z" fill="#245c66"/><path d="M-120 1260Q-120 1180 -40 1176H330Q400 1180 404 1260L420 1980H-140Z" fill="url(#${u}rf)" opacity=".9"/>${ln('M-90 1420H390','#1b4a52',8)}
 <path d="M690 1260Q690 1180 770 1176H1140Q1210 1180 1214 1260L1230 1980H670Z" fill="url(#${u}rf)"/>${ln('M700 1420H1200','#1b4a52',8)}
 <rect x="830" y="1100" width="170" height="110" rx="40" fill="url(#${u}rf)"/>${ln('M870 1210V1180M960 1210V1180','#9aa',7)}
 <g transform="translate(905 1330) rotate(8)"><path d="M-70 -90H70L60 90H-60Z" fill="#ff5a3c"/><path d="M-70 -90L-50 -110H50L70 -90Z" fill="#c83a24"/><text y="10" text-anchor="middle" style="font:900 34px 'Inter Display'" fill="#fff">SNACKS</text><circle cx="-20" cy="46" r="16" fill="#ffd25c"/></g>
 <path d="M420 1290H670V1980H420Z" fill="#1a1f2e"/><rect x="510" y="1330" width="70" height="120" rx="30" fill="#2a3040"/><circle cx="545" cy="1320" r="30" fill="#14171f"/>
 <defs><clipPath id="${u}pc"><rect x="-500" y="-700" width="1000" height="940"/></clipPath></defs><g class="rdpt" transform="translate(160 1262) scale(.5)"><g clip-path="url(#${u}pc)">${PJPER('part',j)}</g></g>
 <g transform="translate(150 1540)"><circle r="190" fill="none" stroke="#14171f" stroke-width="34"/>${ln('M-180 0H180M0 0V180','#14171f',26)}<circle r="46" fill="#14171f"/></g>`;
// cardboard TV around a head (head radius ~90 at 0,0). ch = channel number
window.RDTVBOX=(ch=1)=>`<g class="rdant">${ln('M-40 -160L-120 -290','#3a3a3a',8)}${ln('M40 -160L120 -290','#3a3a3a',8)}<circle cx="-120" cy="-292" r="14" fill="#e8306e"/><circle cx="120" cy="-292" r="14" fill="#ffd25c"/>${[...Array(7)].map((_,i)=>`<circle cx="${-40-i*12}" cy="${-160-i*19}" r="8" fill="${['#2fd07a','#ffd25c','#e8306e'][i%3]}"/>`).join('')}</g>
 <path fill-rule="evenodd" d="M-170 -160H190V170H-170ZM-120 -116H110Q124 -116 124 -102V112Q124 126 110 126H-120Q-134 126 -134 112V-102Q-134 -116 -120 -116Z" fill="#c9915a"/>
 <path d="M-170 -160H190L176 -146H-156Z" fill="#e3ae74"/><path d="M190 -160V170L176 160V-146Z" fill="#a8723f"/>${ln('M-134 -116H124V126H-134Z','#7a4f26',6)}
 <g transform="translate(158 -40)"><circle r="16" fill="#5a3a1c"/><circle cy="54" r="16" fill="#5a3a1c"/>${ln('M0 0L8 -10','#e3ae74',4)}</g>
 <text x="-150" y="158" style="font:700 22px 'Caveat',cursive" fill="#7a4f26">THIS SIDE UP ↑</text>
 <g class="rdch"><rect x="-122" y="-108" width="92" height="46" rx="8" fill="#13222b" opacity=".85"/><text x="-76" y="-74" text-anchor="middle" style="font:800 30px 'JetBrains Mono',monospace" fill="#5dff8f">CH ${ch}</text></g>`;
window.RDSOCK=()=>`<path d="M-44 80V-60Q-44 -110 0 -112Q60 -110 64 -60L70 40Q72 80 40 84Z" fill="#a0612e"/>${[0,1,2].map(i=>ln(`M-44 ${40+i*14}H66`,'#e8306e',8)).join('')}
 <g class="rdear">${ln('M-20 -104Q-50 -170 -86 -176M-52 -150L-74 -128','#6a3a1c',10)}${ln('M30 -104Q50 -170 90 -178M56 -150L80 -132','#6a3a1c',10)}</g>
 <circle cx="-14" cy="-70" r="16" fill="#fff"/><circle cx="26" cy="-70" r="16" fill="#fff"/><circle class="rdpe" cx="-10" cy="-68" r="7" fill="#1b1a3a"/><circle class="rdpe" cx="30" cy="-68" r="7" fill="#1b1a3a"/>
 <g class="rdmo"><path d="M-30 -20Q10 6 60 -22" stroke="#4a2410" stroke-width="7" fill="none" stroke-linecap="round"/></g><circle cx="20" cy="-36" r="20" fill="#ff2d2d"/><circle cx="14" cy="-42" r="6" fill="#fff" opacity=".7"/>`;
window.RDPHONES=(c='#ff5a7a')=>`${ln('M-96 6Q-100 -118 0 -120Q100 -118 96 6',c,16)}<rect x="-118" y="-20" width="40" height="70" rx="18" fill="${c}"/><rect x="78" y="-20" width="40" height="70" rx="18" fill="${c}"/>`;
window.RDTAB=(u,i)=>`<g><rect x="-120" y="-80" width="240" height="160" rx="18" fill="#13222b"/><rect x="-106" y="-66" width="212" height="132" rx="8" fill="${['#4fb3ff','#ff8a5c'][i%2]}"/><g class="rdtsc" data-i="${i}"></g><ellipse cx="0" cy="-160" rx="160" ry="120" fill="${['#9fd8ff','#ffc9a0'][i%2]}" opacity=".22"/></g>`;
window.RDTSC=(g,t,i)=>{const x=Math.sin(t*2+i)*50,y=Math.cos(t*1.6+i)*20;g.innerHTML=`<circle cx="${x}" cy="${y+10}" r="30" fill="#ffd25c"/><circle cx="${x-10}" cy="${y}" r="5" fill="#13222b"/><circle cx="${x+10}" cy="${y}" r="5" fill="#13222b"/><path d="M${-100} 60Q0 ${30+Math.sin(t*3)*10} 100 60V66H-100Z" fill="#2fd07a"/>`};
// hallway at night
window.RDHALL=(u,o={})=>`<defs><pattern id="${u}hw" width="70" height="70" patternUnits="userSpaceOnUse"><rect width="70" height="70" fill="#2f5d5a"/><rect width="35" height="70" fill="#2a5552"/></pattern><radialGradient id="${u}hl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd9a0" stop-opacity=".55"/><stop offset="1" stop-color="#ffd9a0" stop-opacity="0"/></radialGradient></defs>
 <rect x="-900" y="-700" width="2900" height="1880" fill="url(#${u}hw)"/><rect x="-900" y="1060" width="2900" height="20" fill="#e9dcc4"/>
 <g transform="translate(820 300)"><rect x="-150" y="0" width="300" height="820" rx="8" fill="#8a2f2f"/><rect x="-120" y="40" width="240" height="300" rx="6" fill="#7a2626"/><rect x="-120" y="380" width="240" height="380" rx="6" fill="#7a2626"/><circle cx="110" cy="440" r="14" fill="#e0b04a"/>
  <g transform="translate(0 180)"><circle r="78" fill="none" stroke="#2f7a4a" stroke-width="34"/>${[...Array(10)].map((_,i)=>`<circle class="rdwl" cx="${Math.cos(i*.63)*78}" cy="${Math.sin(i*.63)*78}" r="9" fill="${['#ffd25c','#ff5a7a'][i%2]}"/>`).join('')}<path d="M-20 70L0 100L20 70Z" fill="#d8283a"/></g></g>
 <g transform="translate(330 380)"><ellipse rx="130" ry="170" fill="#c9a85a"/><ellipse rx="112" ry="152" fill="#9cc3d8"/><path d="M-60 -100Q0 -130 40 -60" stroke="#fff" stroke-width="10" opacity=".5" fill="none"/></g>
 ${[120,220].map(x=>`<g transform="translate(${x} 620)"><circle r="12" fill="#c9a85a"/></g>`).join('')}<path d="M100 632Q80 760 130 860L170 850Q150 760 140 640Z" fill="#c8102e"/><path d="M210 632Q190 740 220 820L260 812Q240 730 236 640Z" fill="#e9c75a"/>
 <ellipse cx="420" cy="720" rx="300" ry="200" fill="url(#${u}hl)"/><g transform="translate(560 650)"><path d="M-40 0H40L60 80H-60Z" fill="#f3e3c0"/>${ln('M0 80V240','#c9a85a',8)}<ellipse cy="244" rx="50" ry="10" fill="#c9a85a"/></g>
 <rect x="90" y="1100" width="660" height="34" rx="8" fill="#8a5a2e"/><path d="M120 1134V1500M720 1134V1500" stroke="#6a4420" stroke-width="20"/><rect x="120" y="1240" width="600" height="20" fill="#6a4420"/>
 <rect x="-900" y="1500" width="2900" height="900" fill="#5a3a24"/>${[...Array(12)].map((_,i)=>ln(`M${-200+i*120} 1500L${-500+i*170} 2000`,'#4a2e1c',4)).join('')}<ellipse cx="420" cy="1560" rx="420" ry="60" fill="#c84a3a" opacity=".9"/>`;
window.RDCASE=(c='#e8306e',w=300,h=200)=>`<rect x="${-w/2}" y="${-h}" width="${w}" height="${h}" rx="24" fill="${c}"/>${ln(`M${-w/2+30} ${-h+20}V-20M${w/2-30} ${-h+20}V-20`,'#000',8,'opacity=".18"')}<path d="M-40 ${-h}V${-h-30}H40V${-h}" stroke="#2a2a2a" stroke-width="12" fill="none"/><circle cx="${-w/2+30}" cy="0" r="12" fill="#2a2a2a"/><circle cx="${w/2-30}" cy="0" r="12" fill="#2a2a2a"/>`;
// the big tablet on its stand: o {dl 0..1 (-1 = not started), bat %, chg 0|1, done}
window.RDTABLET=(o={})=>{const dl=o.dl==null?-1:o.dl,bat=o.bat==null?9:o.bat,lowc=bat<20?'#ff4a4a':'#2fd07a';let body;
 if(o.done)body=`<text x="0" y="-20" text-anchor="middle" style="font:900 62px 'Inter Display'" fill="#2fd07a">Ready ✓</text><text x="0" y="40" text-anchor="middle" style="font:700 34px Inter" fill="#fff">3 films · 🔋 100%</text>`;
 else if(dl<0)body=`<text x="0" y="-40" text-anchor="middle" style="font:800 34px Inter" fill="#9aa6b8">Downloads</text><text x="0" y="30" text-anchor="middle" style="font:900 70px 'Inter Display'" fill="#fff">0 films</text><text x="0" y="80" text-anchor="middle" style="font:600 28px Inter" fill="#9aa6b8">Nothing downloaded yet</text>`;
 else body=`<text x="0" y="-40" text-anchor="middle" style="font:800 34px Inter" fill="#fff">Downloading 3 films</text><rect x="-200" y="0" width="400" height="30" rx="15" fill="#2a3346"/><rect x="-200" y="0" width="${Math.max(30,400*dl)}" height="30" rx="15" fill="#2fd07a"/><text x="0" y="80" text-anchor="middle" style="font:800 34px 'JetBrains Mono',monospace" fill="#2fd07a">${Math.round(dl*100)}%</text>`;
 return `<path d="M-60 170L-110 230H110L60 170Z" fill="#3a3f4a"/><rect x="-270" y="-180" width="540" height="360" rx="34" fill="#1b1f27"/><rect x="-246" y="-156" width="492" height="312" rx="14" fill="#101624"/>
 <g transform="translate(176 -126)"><rect x="-30" y="-14" width="56" height="28" rx="6" fill="none" stroke="#fff" stroke-width="3"/><rect x="-27" y="-11" width="${Math.max(2,50*bat/100)}" height="22" rx="3" fill="${lowc}"/><text x="-40" y="8" text-anchor="end" style="font:700 22px Inter" fill="${lowc}">${o.chg?'⚡':''}${bat}%</text></g>
 <g transform="translate(0 20)">${body}</g>`};
window.RDPLUG=()=>`<path d="M0 0Q-40 120 -160 160Q-300 200 -420 180" stroke="#f2f2f2" stroke-width="12" fill="none"/><rect x="-14" y="-10" width="28" height="44" rx="6" fill="#f2f2f2"/><rect x="-6" y="-26" width="12" height="18" fill="#c9c9c9"/>
 <g transform="translate(-60 120)"><path d="M-140 30Q-120 -20 -60 -30Q20 -40 50 -60Q80 -60 70 -30Q40 0 10 10Q60 20 40 50Q-40 60 -140 70Z" fill="#eeb88f"/><path d="M-170 20H-120V90H-170Z" fill="#c8102e"/></g>`;
})();
