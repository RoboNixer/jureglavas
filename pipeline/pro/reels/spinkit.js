// SPINKIT (2026-12-23 19:00 LIFE 'Monday is spin class. Your gym bag? At home. So you're spinning... in your suit.')
// First GYM / SPIN-CLASS set. Reuses PDBIKE + PDIK from pedalkit.js (exercise bike, 2-bone legs).
// SPST(u,{ok}) A NEON SPIN STUDIO at 8 AM: violet walls, a magenta neon ring + cyan 'SPIN 45' tube sign, mirror panels, speaker stacks,
//   a live LEADERBOARD screen (`.splb` rows, YOU last in red, or 1st/green with ok), a wall clock, glossy floor with neon reflections,
//   haze + moving light beams `.spbm`, a row of back riders is added by the kind.
// SPYOU(fit,o) YOU side-on on the bike (olive skin, black top-knot, thick brows), `fit` 'suit' (navy suit + flapping red tie `.sptie`, briefcase on the bars)
//   | 'xmas' (jeans + a red reindeer jumper with a blinking nose `.spnose`) | 'dino' (green dinosaur onesie with a spiky hood + tail `.sptail`)
//   | 'kit' (teal cycling top, black shorts, sweatband, bottle). o.skin/o.hair/o.top/o.leg override colours (used for the back-row riders).
//   Face moods in `.spY` (PJFACE). Legs + crank are posed every frame with SPUPD(g,angle).
// SPCOACH() the instructor on a podium (pink crop top, black leggings, high ponytail, headset mic), `.spI` face moods, `.sparm` pointing/pumping arm.
// Reuse it for any gym / fitness / sports-class / 'wrong outfit' story.
(function(){
const ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const R=i=>{const x=Math.sin(i*77.1+11.3)*43758.5453;return x-Math.floor(x)};
const FIT={suit:{top:'#1f2a48',top2:'#2c3a60',leg:'#1f2a48',leg2:'#18213a',shoe:'#1a1210'},xmas:{top:'#c8202f',top2:'#e8414c',leg:'#3d63a8',leg2:'#2f4f8a',shoe:'#f4f4f4'},
 dino:{top:'#45b649',top2:'#6fd36a',leg:'#45b649',leg2:'#379a3c',shoe:'#45b649'},kit:{top:'#14b8b0',top2:'#4fe0d6',leg:'#15151c',leg2:'#0d0d12',shoe:'#ffffff',skinLeg:1}};
window.SPST=(u,o={})=>{const ok=o.ok;
 let s=`<defs><linearGradient id="${u}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a0d33"/><stop offset=".62" stop-color="#2d1257"/><stop offset="1" stop-color="#13081f"/></linearGradient>
 <linearGradient id="${u}f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22123d"/><stop offset="1" stop-color="#07040d"/></linearGradient>
 <radialGradient id="${u}g"><stop offset="0" stop-color="#ff3dbb" stop-opacity=".55"/><stop offset="1" stop-color="#ff3dbb" stop-opacity="0"/></radialGradient>
 <radialGradient id="${u}c"><stop offset="0" stop-color="#3df2ff" stop-opacity=".45"/><stop offset="1" stop-color="#3df2ff" stop-opacity="0"/></radialGradient>
 <filter id="${u}bl"><feGaussianBlur stdDeviation="9"/></filter></defs>
 <rect width="1080" height="1920" fill="url(#${u}w)"/>`;
 // mirror panels + acoustic slats
 for(let i=0;i<6;i++)s+=`<rect x="${i*180+8}" y="300" width="164" height="760" fill="#3a1f6e" opacity=".55"/><path d="M${i*180+30} 320L${i*180+90} 1040" stroke="#fff" stroke-width="10" opacity=".05"/>`;
 for(let i=0;i<30;i++)s+=`<rect x="${i*36}" y="120" width="20" height="150" fill="#24113f"/>`;
 // neon ring + sign
 s+=`<circle cx="300" cy="560" r="300" fill="url(#${u}g)"/><g class="spneon"><circle cx="300" cy="560" r="190" fill="none" stroke="#ff3dbb" stroke-width="30" filter="url(#${u}bl)"/><circle cx="300" cy="560" r="190" fill="none" stroke="#ffc6f0" stroke-width="10"/></g>
 <g class="spsign"><text x="300" y="545" text-anchor="middle" style="font:900 120px 'Anton','Inter Display'" fill="none" stroke="#3df2ff" stroke-width="14" filter="url(#${u}bl)" letter-spacing="6">SPIN</text><text x="300" y="545" text-anchor="middle" style="font:900 120px 'Anton','Inter Display'" fill="#d9fdff" letter-spacing="6">SPIN</text>
 <text x="300" y="640" text-anchor="middle" style="font:800 58px 'Inter Display'" fill="#ffe14d" letter-spacing="10">45 MIN</text></g>`;
 // leaderboard screen
 const rows=ok?[['1','YOU','98','#20d47a'],['2','KAT','96','#fff'],['3','MO','91','#fff'],['4','ZED','88','#fff']]:[['1','KAT','96','#fff'],['2','MO','91','#fff'],['3','ZED','88','#fff'],['9','YOU 😩','12','#ff4d6d']];
 s+=`<g transform="translate(640 330)"><rect x="-14" y="-14" width="408" height="478" rx="26" fill="#0b0716"/><rect width="380" height="450" rx="18" fill="#140a2a" stroke="#3df2ff" stroke-width="4"/>
  <text x="190" y="62" text-anchor="middle" style="font:800 40px 'Inter Display'" fill="#3df2ff" letter-spacing="6">LEADERBOARD</text><path d="M30 86H350" stroke="#3df2ff" stroke-width="3" opacity=".5"/>
  ${rows.map((r,i)=>`<g class="splb" data-i="${i}" transform="translate(0 ${130+i*82})"><rect x="22" y="-46" width="336" height="66" rx="14" fill="${r[3]=='#fff'?'#22164a':r[3]}" opacity="${r[3]=='#fff'?1:.28}"/><text x="50" y="0" style="font:900 38px 'Inter Display'" fill="${r[3]}">${r[0]}</text><text x="104" y="0" style="font:800 38px 'Inter Display',var(--emoji)" fill="${r[3]}">${r[1]}</text><text x="336" y="0" text-anchor="end" style="font:800 34px 'Inter'" fill="${r[3]}">${r[2]} <tspan style="font-size:22px">RPM</tspan></text></g>`).join('')}</g>`;
 // wall clock
 s+=`<g transform="translate(880 210)"><circle r="62" fill="#0b0716" stroke="#ff3dbb" stroke-width="7"/><path class="spmin" d="M0 0V-44" stroke="#fff" stroke-width="7" stroke-linecap="round"/><path d="M0 0L28 -8" stroke="#fff" stroke-width="9" stroke-linecap="round"/><circle r="7" fill="#ff3dbb"/></g>`;
 // speakers
 [[40,880],[960,880]].forEach(p=>s+=`<g transform="translate(${p[0]} ${p[1]})"><rect width="84" height="190" rx="12" fill="#0b0716"/><circle class="spspk" cx="42" cy="58" r="28" fill="#1e1238" stroke="#3df2ff" stroke-width="4"/><circle class="spspk" cx="42" cy="136" r="34" fill="#1e1238" stroke="#3df2ff" stroke-width="4"/></g>`);
 // floor
 s+=`<rect x="0" y="1060" width="1080" height="860" fill="url(#${u}f)"/><path d="M0 1060H1080" stroke="#ff3dbb" stroke-width="8" opacity=".8"/>
 <ellipse cx="300" cy="1180" rx="260" ry="40" fill="#ff3dbb" opacity=".16"/><ellipse cx="820" cy="1170" rx="200" ry="30" fill="#3df2ff" opacity=".12"/>`;
 for(let i=0;i<12;i++)s+=`<path d="M${540+(i-6)*40} 1060L${540+(i-6)*260} 1920" stroke="#ff3dbb" stroke-width="2" opacity=".14"/>`;
 // haze + beams
 s+=`<g opacity=".5">${[0,1,2,3].map(i=>`<path class="spbm" data-i="${i}" d="M0 0L-90 1100H90Z" fill="${i%2?'#3df2ff':'#ff3dbb'}" opacity=".16" transform="translate(${180+i*240} 60)"/>`).join('')}</g>
 ${[...Array(14)].map((_,i)=>`<circle class="sphz" data-i="${i}" r="${60+R(i)*90}" fill="#c9a8ff" opacity=".05"/>`).join('')}`;
 return s};
// YOU on the bike. Hip -84,-224 (pedalkit geometry), shoulder ~ 2,-420, hands on the bars ~ 150,-286.
window.SPYOU=(fit='suit',o={})=>{const F=Object.assign({},FIT[fit],o),sk=o.skin||'#c98f63',hr=o.hair||'#141018',bg=o.bg||0;
 const torso=`<path d="M-86 -236Q-60 -340 10 -424" stroke="${F.top}" stroke-width="134" stroke-linecap="round" fill="none"/>`;
 let det='';
 if(fit=='suit')det=`<path d="M-8 -470L22 -380L52 -470Z" fill="#f4f1ea"/><g class="sptie"><path d="M22 -462L8 -420L22 -330L38 -420Z" fill="#d8233a"/></g><path d="M-60 -300Q-40 -360 -10 -400" stroke="${F.top2}" stroke-width="10" fill="none" stroke-linecap="round"/><circle cx="-20" cy="-330" r="6" fill="#c9b27a"/>`;
 if(fit=='xmas')det=`<path d="M-100 -300Q-40 -320 30 -380" stroke="#fff" stroke-width="14" stroke-dasharray="14 14" fill="none"/><g transform="translate(-36 -352)"><circle r="34" fill="#8a5a2f"/>${ln('M-20 -30L-34 -66M-34 -66L-50 -70M20 -30L34 -66M34 -66L50 -70','#8a5a2f',8)}<circle cx="-10" cy="-6" r="5" fill="#111"/><circle cx="10" cy="-6" r="5" fill="#111"/><circle class="spnose" cy="16" r="12" fill="#ff2a2a"/></g>`;
 if(fit=='dino')det=`${[0,1,2,3,4].map(i=>`<path d="M${-118+i*30} ${-250-i*44}l-34 -6l18 -30Z" fill="#ffd23f"/>`).join('')}<path d="M-50 -320Q-10 -360 20 -400" stroke="#d9f7b0" stroke-width="40" stroke-linecap="round" fill="none" opacity=".8"/><g class="sptail"><path d="M-120 -230Q-230 -230 -300 -150Q-220 -190 -112 -196Z" fill="${F.top}"/>${[0,1,2].map(i=>`<path d="M${-160-i*40} ${-226+i*20}l-12 -30l-20 24Z" fill="#ffd23f"/>`).join('')}</g>`;
 if(fit=='kit')det=`<path d="M-70 -280Q-30 -350 20 -410" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/><text x="-60" y="-320" transform="rotate(-52 -60 -320)" style="font:900 30px 'Inter Display'" fill="#0d3b3a">MEMO</text>`;
 const arm=`${ln('M20 -404Q70 -320 142 -286',F.top2,48)}${ln('M20 -404Q70 -320 142 -286',F.top,40)}<circle cx="150" cy="-286" r="25" fill="${fit=='dino'?F.top:sk}"/>${fit=='suit'?'<rect x="104" y="-312" width="28" height="22" rx="4" fill="#f4f1ea"/>':''}`;
 const brief=fit=='suit'&&!bg?`<g class="spbrf" transform="translate(170 -250)"><path d="M-10 -20Q0 -40 20 -20" stroke="#3b2414" stroke-width="7" fill="none"/><rect x="-40" y="-22" width="100" height="74" rx="10" fill="#6b3f1f"/><rect x="-40" y="-2" width="100" height="6" fill="#4a2a12"/><rect x="4" y="-10" width="14" height="14" rx="3" fill="#c9b27a"/></g>`:'';
 const bottle=fit=='kit'&&!bg?`<g transform="translate(60 -40) rotate(-30)"><rect x="-16" y="-60" width="32" height="90" rx="12" fill="#3df2ff"/><rect x="-10" y="-74" width="20" height="16" rx="4" fill="#fff"/></g>`:'';
 // head (top-knot), front-ish face
 let head=`${fit=='dino'?'':`<circle cx="-4" cy="-104" r="40" fill="${hr}"/><rect x="-24" y="-74" width="40" height="14" rx="6" fill="${o.band||'#ff3dbb'}"/>`}
  <circle r="80" fill="${sk}"/><path d="M-80 -6Q-84 -84 0 -86Q80 -84 80 -10Q60 -60 0 -62Q-56 -60 -80 -6Z" fill="${hr}"/>
  ${fit=='kit'?`<rect x="-82" y="-50" width="164" height="24" rx="10" fill="#ffe14d"/>`:''}
  <circle cx="-50" cy="34" r="14" fill="#e06a5a" opacity=".45"/><circle cx="50" cy="34" r="14" fill="#e06a5a" opacity=".45"/>
  <g class="${o.cls||'spY'}">${window.PJFACE('#120c10',sk)}</g>`;
 if(fit=='dino')head=`<path d="M-118 20Q-130 -128 0 -132Q130 -128 118 20Q120 70 90 86L-90 86Q-120 70 -118 20Z" fill="${F.top}"/>${[0,1,2,3].map(i=>`<path d="M${-60+i*40} ${-122-Math.sin((i+.5)/4*3.14)*14}l20 -44l20 44Z" fill="#ffd23f"/>`).join('')}
  <circle cx="-80" cy="-90" r="22" fill="#fff"/><circle cx="-80" cy="-90" r="10" fill="#111"/><circle cx="80" cy="-90" r="22" fill="#fff"/><circle cx="80" cy="-90" r="10" fill="#111"/>${[0,1,2,3,4,5].map(i=>`<path d="M${-75+i*30} -58l15 22l15 -22Z" fill="#fff"/>`).join('')}
  <circle r="74" fill="${sk}"/><circle cx="-46" cy="34" r="13" fill="#e06a5a" opacity=".45"/><circle cx="46" cy="34" r="13" fill="#e06a5a" opacity=".45"/><g class="${o.cls||'spY'}">${window.PJFACE('#120c10',sk)}</g>`;
 const sweat=fit!='kit'&&!bg?[0,1,2].map(i=>`<path class="spsw" data-i="${i}" d="M0 -14Q12 4 0 12Q-12 4 0 -14Z" fill="#9be8ff"/>`).join(''):'';
 return `<g class="spf" data-leg="${F.leg2}" data-shoe="${F.shoe}"></g>${PDBIKE()}<g class="spc">${ln('M0 0L0 -54','#fff',14)}${ln('M0 0L0 54','#cfc6ee',14)}</g><circle r="20" fill="#ff3d9a"/>
  ${torso}${det}<g class="spl" data-leg="${F.skinLeg?sk:F.leg}" data-short="${F.skinLeg?F.leg:''}" data-shoe="${F.shoe}"></g>${brief}${bottle}${arm}
  <g class="sph"><g class="sphi">${head}</g></g><g class="spsws">${sweat}</g>`};
const shoe=(x,y,c,r)=>`<g transform="translate(${x} ${y}) rotate(${r})"><path d="M-30 -16Q-36 18 -16 18H56Q72 16 64 -2Q46 -16 20 -16Z" fill="${c}"/><path d="M-32 12H64" stroke="#000" stroke-opacity=".35" stroke-width="7" stroke-linecap="round"/></g>`;
window.SPUPD=(g,a)=>{const s=Math.sin(a),c=Math.cos(a),q=x=>g.querySelector(x);const w=q('.pdw');if(w)w.setAttribute('transform',`rotate(${a*57.3*1.6})`);const cr=q('.spc');if(cr)cr.setAttribute('transform',`rotate(${a*57.3+90})`);
 const f1=[c*54,s*54],f2=[-c*54,-s*54],L=q('.spl'),F=q('.spf');
 if(L){const d=PDIK(-84,-224,f1[0]-6,f1[1]-26,158,158,-1),sh=L.dataset.short;L.innerHTML=ln(d,L.dataset.leg,52)+(sh?`<path d="${d}" stroke="${sh}" stroke-width="58" stroke-dasharray="120 999" fill="none" stroke-linecap="round"/>`:'')+shoe(f1[0],f1[1]-10,L.dataset.shoe,8+s*8)}
 if(F){const d=PDIK(-74,-224,f2[0]-6,f2[1]-26,158,158,-1);F.innerHTML=ln(d,F.dataset.leg,46)+shoe(f2[0],f2[1]-10,F.dataset.shoe,8-s*8)}
 const H=q('.sphi');if(H)H.setAttribute('transform',`translate(${64+c*5} ${-556+Math.abs(s)*13}) rotate(${6+s*5}) scale(.96)`)};
window.SPCOACH=()=>{const sk='#8a5a3b';return `<rect x="-170" y="0" width="340" height="120" rx="14" fill="#0b0716" stroke="#ff3dbb" stroke-width="6"/><text x="0" y="78" text-anchor="middle" style="font:900 46px 'Inter Display'" fill="#ff3dbb" letter-spacing="8">COACH</text>
 ${ln('M-30 -10L-44 -230M30 -10L44 -230','#15151c',46)}${shoe(-60,-10,'#fff',0)}${shoe(30,-10,'#fff',0)}
 <path d="M-62 -230Q-70 -400 -40 -430H40Q70 -400 62 -230Z" fill="#15151c"/><path d="M-66 -330Q-70 -420 -40 -440H40Q70 -420 66 -330Z" fill="#ff3dbb"/>
 ${ln('M-50 -420Q-110 -340 -96 -270','#ff3dbb',34)}<circle cx="-96" cy="-262" r="20" fill="${sk}"/>
 <g class="sparm">${ln('M50 -420Q120 -440 190 -470',sk,30)}<circle cx="196" cy="-472" r="20" fill="${sk}"/>${ln('M196 -472L240 -486',sk,12)}</g>
 <rect x="-18" y="-470" width="36" height="40" fill="${sk}"/>
 <g transform="translate(0 -540)"><g class="sppony"><path d="M30 -70Q120 -60 110 40Q90 -20 40 -40Z" fill="#2a1712"/></g><circle r="72" fill="${sk}"/><path d="M-72 -10Q-76 -78 0 -80Q76 -78 72 -10Q54 -54 0 -56Q-50 -54 -72 -10Z" fill="#2a1712"/>
 <circle cx="40" cy="-70" r="22" fill="#2a1712"/><g class="spI" transform="scale(.9)">${window.PJFACE('#2a1712',sk,'#a3373f')}</g>
 ${ln('M70 0Q80 50 30 56','#111',6)}<circle cx="26" cy="56" r="8" fill="#ff3dbb"/><path d="M-74 -4Q-80 -40 -60 -40" stroke="#111" stroke-width="8" fill="none"/></g>`};
})();
