// TROLLEYKIT (2026-12-22 14:00 HALF-HALF 'You forgot to book the Christmas food delivery. So... you're pushing the trolley home. Uphill.')
// One snowy terraced HILL STREET seen side-on (the road climbs to the right: road top y = TRY(x) = 1560 - .36x), drawn the same in every mode so it can be split.
// TRHILL(u,{day}) the street (sky, far hill town, 12 stepped terraced houses with lit windows, wreaths, chimney smoke `.trsm`, lamp posts, road, snow bank, falling snow `.trsn`);
// YOUR house = house 1 (yellow door no. 12 at x ~360, step y ~1350). TRYOU() YOU side-on pushing (legs `.trlg`, near arm, beanie + afro puff, PJFACE moods in `.trY`),
// TRTROL({tk}) the heaped supermarket trolley with the kid in the seat (`.trK` moods, `.trka` arms) and the turkey `.trtk`; TRTURK() the turkey alone,
// TRVAN({open}) side-on FreshCo delivery van (hazards `.trhz`, open back door with crates), TRDRV() the driver carrying a crate (front-on), TRHOME(j) YOU at home in pyjamas + slippers with a mug,
// TRKID() the kid standing (green bobble hat), TRRCPT() the till-receipt strip used as the split divider, TRDECK() unused hook. Reuse for any 'uphill / carry it home / delivery' story.
(function(){const K='#1b1a3a',ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const rnd=i=>{const x=Math.sin(i*77.3+1.9)*43758.5453;return x-Math.floor(x)};window.TRR=rnd;
const Y=window.TRY=x=>1560-.36*x;
const SKY='#7a4a2c',HAIR='#1a0f0c';
// YOU's head (dark skin, afro puff under an orange beanie), r ~86
window.TRHEAD=()=>`<circle cx="0" cy="-70" r="96" fill="${HAIR}"/><circle cx="-84" cy="10" r="17" fill="#5f3820"/><circle cx="84" cy="10" r="17" fill="#5f3820"/><circle r="86" fill="${SKY}"/>${PJFACE('#1a0f0c',SKY,'#4a1a14')}<path d="M-92 -20Q-96 -112 0 -116Q96 -112 92 -20Z" fill="#ff7a1f"/><path d="M-96 -30H96V-4Q0 10 -96 -4Z" fill="#e85d0c"/>${[...Array(9)].map((_,i)=>`<path d="M${-80+i*20} -30V-2" stroke="#ffa25a" stroke-width="6"/>`).join('')}<circle class="trpm" cy="-122" r="30" fill="#fff4e0"/><circle cx="-52" cy="26" r="12" fill="#c0583a" opacity=".45"/><circle cx="52" cy="26" r="12" fill="#c0583a" opacity=".45"/>`;
const KIDH=()=>`<circle r="62" fill="#e7b48e"/><g transform="scale(.7)">${PJFACE('#6b3a1c','#e7b48e','#8a2a20')}</g><path d="M-66 -8Q-70 -84 0 -86Q70 -84 66 -8Z" fill="#1f8a55"/><path d="M-70 -16H70V6Q0 16 -70 6Z" fill="#ffd43b"/><circle class="trkp" cy="-92" r="22" fill="#ffd43b"/><path d="M-58 -2Q-52 -60 -14 -60" stroke="#26a565" stroke-width="10" fill="none"/>`;
window.TRKIDH=KIDH;
// ---- the street
window.TRHILL=(u,o={})=>{const d=o.day;
 const HC=d?['#f2a7a0','#9fd0e8','#f6d27a','#b8e0b0','#d9b8f0','#ffc48a']:['#3d4a7a','#5a3f6b','#2f5a66','#6b4a3a','#44407a','#5b3b52'];
 let hs='';for(let i=-4;i<8;i++){const x0=i*260,b=Math.round(Y(x0+130)-70),h=470,c=HC[(i+12)%6],me=i==1,lit=(j)=>d?'#d8efff':(rnd(i*5+j)>.25?'#ffcf73':'#2a2f55');
  hs+=`<g><rect x="${x0}" y="${b-h}" width="262" height="${h+120}" fill="${c}"/><path d="M${x0-12} ${b-h}L${x0+131} ${b-h-150}L${x0+274} ${b-h}Z" fill="${d?'#8a5a4a':'#2a2236'}"/><path d="M${x0-12} ${b-h}L${x0+131} ${b-h-150}L${x0+274} ${b-h}L${x0+250} ${b-h+6}L${x0+131} ${b-h-118}L${x0+12} ${b-h+6}Z" fill="#fff"/>
  <rect x="${x0+176}" y="${b-h-150}" width="40" height="90" fill="${d?'#a8665a':'#3b2f4a'}"/><rect x="${x0+170}" y="${b-h-160}" width="52" height="16" fill="#fff"/><g class="trsm" data-x="${x0+196}" data-y="${b-h-170}">${[0,1,2].map(j=>`<circle data-j="${j}" r="20" fill="#fff"/>`).join('')}</g>
  ${[[34,b-h+60],[150,b-h+60]].map((q,j)=>`<rect x="${x0+q[0]}" y="${q[1]}" width="80" height="110" rx="6" fill="${lit(j)}"/><path d="M${x0+q[0]+40} ${q[1]}V${q[1]+110}M${x0+q[0]} ${q[1]+55}H${x0+q[0]+80}" stroke="${c}" stroke-width="7"/><rect x="${x0+q[0]-8}" y="${q[1]+108}" width="96" height="14" rx="4" fill="#fff"/>`).join('')}
  <rect x="${x0+150}" y="${b-200}" width="80" height="110" rx="6" fill="${lit(3)}"/><path d="M${x0+190} ${b-200}V${b-90}M${x0+150} ${b-145}H${x0+230}" stroke="${c}" stroke-width="7"/>
  <path d="M${x0+40} ${b}V${b-196}Q${x0+80} ${b-236} ${x0+120} ${b-196}V${b}Z" fill="${me?'#ffd43b':['#c8102e','#1f3f8f','#1f8a55'][(i+12)%3]}"/><circle cx="${x0+108}" cy="${b-96}" r="6" fill="#c98612"/>${me?`<rect x="${x0+62}" y="${b-170}" width="36" height="24" rx="4" fill="#fff"/><text x="${x0+80}" y="${b-151}" text-anchor="middle" style="font:900 19px 'Inter Display'" fill="#13222b">12</text>`:''}
  <circle cx="${x0+80}" cy="${b-128}" r="22" fill="none" stroke="#1f7a3c" stroke-width="12"/><circle cx="${x0+80}" cy="${b-106}" r="6" fill="#e23a5f"/>
  <path d="M${x0-4} ${b-h+2}Q${x0+65} ${b-h+40} ${x0+131} ${b-h+12}T${x0+266} ${b-h+2}" stroke="#2f7a4c" stroke-width="6" fill="none"/>${[...Array(7)].map((_,j)=>`<circle class="trbl" data-i="${i*7+j+40}" cx="${x0+12+j*40}" cy="${b-h+16+Math.sin(j*.9)*10}" r="7" fill="${['#ff4d5e','#ffd43b','#7fe6e8','#3ddb84'][j%4]}"/>`).join('')}
  <path d="M${x0} ${b}H${x0+262}V${b+14}H${x0}Z" fill="${d?'#e6e2da':'#8f94b8'}"/></g>`}
 const lamps=[-100,420,940,1460].map(x=>{const b=Y(x)-30;return `<g><rect x="${x-7}" y="${b-430}" width="14" height="430" fill="#20243e"/><path d="M${x} ${b-430}Q${x} ${b-470} ${x+44} ${b-470}" stroke="#20243e" stroke-width="12" fill="none"/><path d="M${x+28} ${b-470}H${x+64}L${x+56} ${b-440}H${x+36}Z" fill="#20243e"/>${d?'':`<ellipse cx="${x+46}" cy="${b-300}" rx="130" ry="260" fill="url(#${u}lg)"/>`}<circle cx="${x+46}" cy="${b-438}" r="12" fill="${d?'#fff':'#ffe08a'}"/><circle cx="${x}" cy="${b-300}" r="26" fill="none" stroke="#1f7a3c" stroke-width="10"/></g>`}).join('');
 const P=(a,bb)=>`M-900 ${Y(-900)+a}L2000 ${Y(2000)+a}L2000 ${Y(2000)+bb}L-900 ${Y(-900)+bb}Z`;
 return `<defs><linearGradient id="${u}sk" x1="0" y1="0" x2="0" y2="1">${d?'<stop offset="0" stop-color="#7cc4f0"/><stop offset=".7" stop-color="#ffe2b8"/>':'<stop offset="0" stop-color="#0d1340"/><stop offset=".6" stop-color="#5a3f8a"/><stop offset="1" stop-color="#e98a7a"/>'}</linearGradient><radialGradient id="${u}lg"><stop offset="0" stop-color="#ffe08a" stop-opacity=".45"/><stop offset="1" stop-color="#ffe08a" stop-opacity="0"/></radialGradient></defs>
 <rect x="-900" y="-1000" width="2900" height="3200" fill="url(#${u}sk)"/>
 ${d?`<circle cx="860" cy="230" r="90" fill="#fff4c8"/><circle cx="860" cy="230" r="150" fill="#fff4c8" opacity=".25"/>`:`<circle cx="860" cy="200" r="56" fill="#fdf3d0"/><circle cx="884" cy="186" r="50" fill="#0d1340" opacity=".9"/>${[...Array(40)].map((_,i)=>`<circle class="trst" data-i="${i}" cx="${rnd(i)*2400-700}" cy="${rnd(i+9)*600-300}" r="${2+rnd(i+3)*3}" fill="#fff"/>`).join('')}`}
 ${[...Array(3)].map((_,k)=>`<g class="trcl" data-i="${k}"><ellipse rx="150" ry="40" fill="#fff" opacity="${d?.8:.12}"/><ellipse cx="80" cy="-22" rx="90" ry="40" fill="#fff" opacity="${d?.8:.12}"/></g>`).join('')}
 <path d="M-900 640Q-500 500 -100 600T700 520T1500 560T2000 520V1400H-900Z" fill="${d?'#cfe3f2':'#2a2a5e'}"/>${[...Array(40)].map((_,i)=>`<rect x="${-800+rnd(i+70)*2700}" y="${560+rnd(i+20)*120}" width="12" height="14" fill="${d?'#a9c4dd':'#ffcf73'}" opacity="${d?.8:.9}"/>`).join('')}
 <path d="M-900 760Q-300 660 300 740T1300 700T2000 720V1400H-900Z" fill="${d?'#eaf3fb':'#3a3470'}"/>
 ${hs}
 <path d="${P(-70,0)}" fill="${d?'#f4f6fb':'#c9cde6'}"/>${lamps}
 <path d="${P(0,200)}" fill="${d?'#7d8496':'#3a3d55'}"/><path d="${P(96,104)}" fill="#ffe08a" opacity=".55"/>${[...Array(14)].map((_,i)=>{const x=-860+i*210;return `<path d="M${x} ${Y(x)+100}L${x+110} ${Y(x+110)+100}" stroke="#fff" stroke-width="8" stroke-dasharray="70 40" opacity=".7"/>`}).join('')}
 <path d="${P(0,14)}" fill="#fff" opacity=".85"/><path d="${P(186,2000)}" fill="${d?'#fbfcff':'#d8dcf2'}"/>${[...Array(26)].map((_,i)=>`<ellipse cx="${-800+rnd(i+30)*2700}" cy="${Y(-800+rnd(i+30)*2700)+260+rnd(i+11)*500}" rx="${60+rnd(i)*90}" ry="14" fill="${d?'#e6ebf7':'#c3c8e6'}"/>`).join('')}
 <path d="M-900 ${Y(-900)+150}L2000 ${Y(2000)+150}" stroke="${d?'#6b7285':'#2c2f48'}" stroke-width="7" stroke-dasharray="26 22" opacity=".6"/>`};
window.TRSNOW=(n=70)=>`<g class="trsn">${[...Array(n)].map((_,i)=>`<circle data-i="${i}" r="${3+rnd(i+5)*6}" fill="#fff" opacity="${.5+rnd(i+8)*.5}"/>`).join('')}</g>`;
// ---- the turkey (roast, on a foil tray), centre 0,0, ~180 wide
window.TRTURK=()=>`<path d="M-96 34H96L84 56H-84Z" fill="#c9ced8"/><path d="M-90 30Q-96 -54 -10 -64Q80 -66 92 20Q60 44 0 44Q-60 44 -90 30Z" fill="#d9822b"/><path d="M-60 -36Q-20 -60 30 -50" stroke="#f3b46a" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M70 -20Q118 -40 126 -6Q120 16 84 8Z" fill="#c8701f"/><path d="M118 -24L140 -40M126 -10L150 -14" stroke="#fff" stroke-width="10" stroke-linecap="round"/><path d="M-70 -10Q-118 -30 -126 4Q-118 24 -82 14Z" fill="#c8701f"/><path d="M-118 -16L-142 -30M-126 0L-150 -2" stroke="#fff" stroke-width="10" stroke-linecap="round"/><path d="M-20 -40L-4 -62L10 -40" fill="#3ddb84"/><circle cx="-4" cy="-56" r="7" fill="#e23a5f"/>`;
// ---- the trolley (side-on, handle at 320,-420, wheels at y -26) with the kid in the seat + a heap of Christmas shopping
window.TRTROL=(o={})=>`<g>
 <g class="trit">
  <g transform="translate(655 -560)"><path d="M0 -110L64 30H-64Z" fill="#1f8a55"/><path d="M0 -60L44 40H-44Z" fill="#26a565"/><rect x="-10" y="36" width="20" height="30" fill="#7a4a1c"/><path d="M0 -134L7 -118L24 -116L11 -105L15 -88L0 -97L-15 -88L-11 -105L-24 -116L-7 -118Z" fill="#ffd43b"/>${[[-20,-30,'#ff4d5e'],[22,0,'#ffd43b'],[-30,20,'#7fe6e8']].map(q=>`<circle cx="${q[0]}" cy="${q[1]}" r="9" fill="${q[2]}"/>`).join('')}</g>
  <g transform="translate(520 -520) rotate(-38)"><rect x="-120" y="-20" width="240" height="40" rx="20" fill="#e3a65c"/>${[-70,-20,30,80].map(x=>`<path d="M${x} -14L${x+22} 14" stroke="#c9843a" stroke-width="7"/>`).join('')}</g>
  <g transform="translate(560 -500) rotate(-24)"><rect x="-110" y="-18" width="220" height="36" rx="18" fill="#efb46a"/></g>
  <g transform="translate(605 -540) rotate(10)"><rect x="-22" y="-60" width="44" height="120" rx="12" fill="#1f5a3a"/><rect x="-12" y="-104" width="24" height="50" rx="6" fill="#1f5a3a"/><rect x="-14" y="-110" width="28" height="44" rx="6" fill="#ffd43b"/><rect x="-22" y="-10" width="44" height="40" fill="#fff"/></g>
  <g transform="translate(470 -480) rotate(-6)"><rect x="-60" y="-34" width="120" height="68" rx="8" fill="#c8102e"/><path d="M-60 -34H-80V34H-60M60 -34H80V34H60" fill="#ffd43b"/><text y="10" text-anchor="middle" style="font:900 24px 'Inter Display'" fill="#fff">CRACKERS</text></g>
  ${[[640,-470],[672,-478],[600,-462]].map(q=>`<circle cx="${q[0]}" cy="${q[1]}" r="20" fill="#ff8a1f"/><path d="M${q[0]} ${q[1]-20}l4 -8" stroke="#1f8a55" stroke-width="5"/>`).join('')}
  <g class="trtk" transform="translate(560 -476)">${TRTURK()}</g>
 </g>
 <path d="M350 -440L700 -452L680 -196L392 -204Z" fill="rgba(220,235,255,.22)" stroke="#c9d3e0" stroke-width="10" stroke-linejoin="round"/>
 ${[...Array(8)].map((_,i)=>`<path d="M${390+i*40} -442L${410+i*36} -202" stroke="#c9d3e0" stroke-width="4"/>`).join('')}${[0,1,2,3,4].map(i=>`<path d="M${356+i*8} ${-390+i*48}L${697-i*4} ${-402+i*48}" stroke="#c9d3e0" stroke-width="4"/>`).join('')}
 <path d="M392 -204L372 -40M680 -196L664 -40M372 -70H668" stroke="#aab5c6" stroke-width="10" stroke-linecap="round"/>
 <path d="M350 -440L318 -436" stroke="#aab5c6" stroke-width="12" stroke-linecap="round"/><rect x="300" y="-450" width="34" height="30" rx="12" fill="#e23a5f"/>
 <g class="trwh">${[372,664].map(x=>`<g transform="translate(${x} -26)"><circle r="26" fill="#2a2d3e"/><circle r="10" fill="#aab5c6"/><path d="M0 -20V20" stroke="#aab5c6" stroke-width="5"/></g>`).join('')}</g>
 <g class="trK" transform="translate(420 -470)"><path d="M-50 20Q-56 -60 0 -66Q56 -60 50 20Z" fill="#e23a5f"/><g class="trka"><path d="M-40 -40Q-80 -90 -70 -140" stroke="#e23a5f" stroke-width="26" fill="none" stroke-linecap="round"/><circle cx="-70" cy="-148" r="16" fill="#1f8a55"/></g><g class="trkb"><path d="M40 -40Q80 -90 70 -140" stroke="#e23a5f" stroke-width="26" fill="none" stroke-linecap="round"/><circle cx="70" cy="-148" r="16" fill="#1f8a55"/></g><g transform="translate(0 -118)">${KIDH()}</g></g>
</g>`;
// ---- YOU side-on pushing (feet at 0,0, facing right; hip 0,-220, hands on the handle at 318,-436)
window.TRYOU=()=>`<g class="trY">
 <g class="trlg" data-i="0" style="transform-origin:0px -220px"><path d="M0 -220Q8 -110 0 -18" stroke="#1d2a4a" stroke-width="50" fill="none" stroke-linecap="round"/><path d="M-22 0Q-26 -34 6 -34Q44 -30 52 0Z" fill="#3b2414"/></g>
 <path d="M125 -436Q230 -430 318 -436" stroke="#0f6f6a" stroke-width="40" fill="none" stroke-linecap="round"/><circle cx="318" cy="-436" r="22" fill="#c8102e"/>
 <g class="trlg" data-i="1" style="transform-origin:0px -220px"><path d="M0 -220Q8 -110 0 -18" stroke="#2c3d66" stroke-width="50" fill="none" stroke-linecap="round"/><path d="M-22 0Q-26 -34 6 -34Q44 -30 52 0Z" fill="#5a3820"/></g>
 <g transform="translate(0 -220) rotate(30)"><path d="M-78 20Q-100 -140 -66 -262Q0 -300 66 -262Q100 -140 78 20Q0 40 -78 20Z" fill="#17a59b"/>${[-210,-150,-90,-30].map(y=>`<path d="M-84 ${y}Q0 ${y+16} 84 ${y}" stroke="#0f8a82" stroke-width="7" fill="none"/>`).join('')}<path d="M-50 -270Q0 -300 50 -270Q40 -236 0 -236Q-40 -236 -50 -270Z" fill="#ff7a1f"/></g>
 <g class="trsw">${[0,1,2].map(i=>`<path data-i="${i}" d="M0 -18Q14 0 0 7Q-14 0 0 -18Z" fill="#8fe0ff"/>`).join('')}</g>
 <g class="trhd" transform="translate(184 -514) rotate(8) scale(.92)">${TRHEAD()}</g>
 <path d="M140 -430Q236 -410 318 -436" stroke="#17a59b" stroke-width="44" fill="none" stroke-linecap="round"/><circle cx="322" cy="-436" r="24" fill="#c8102e"/>
 <g class="trbr">${[0,1,2,3].map(i=>`<circle data-i="${i}" r="14" fill="#fff"/>`).join('')}</g>
</g>`;
// ---- delivery van, side-on (ground 0, front to the right)
window.TRVAN=(o={})=>`<g>
 <path d="M-270 -40V-280Q-270 -310 -240 -310H130Q170 -310 196 -270L262 -150Q272 -130 272 -100V-40Z" fill="#fbfbfd"/><path d="M-270 -190H272V-140H-270Z" fill="#1f9a55"/><path d="M-270 -140H272V-124H-270Z" fill="#ffd43b"/>
 <path d="M150 -290Q176 -290 190 -268L240 -180H150Z" fill="#9fd3f0"/><path d="M162 -276L190 -232" stroke="#fff" stroke-width="10" opacity=".7"/>
 <text x="-120" y="-222" text-anchor="middle" style="font:900 52px 'Inter Display';letter-spacing:-.04em" fill="#1f9a55">FreshCo</text><text x="-120" y="-150" text-anchor="middle" style="font:800 26px 'JetBrains Mono'" fill="#fff">HOME DELIVERY</text>
 <g transform="translate(-120 -254)"><circle cx="128" r="0"/></g>
 ${o.open?`<path d="M-270 -300H-330V-40H-270Z" fill="#e8ebf2"/><path d="M-270 -296V-44" stroke="#c9ced8" stroke-width="8"/>${[[-252,-110],[-252,-190]].map(q=>`<rect x="${q[0]}" y="${q[1]}" width="80" height="70" rx="6" fill="#1f9a55"/>`).join('')}`:''}
 <rect x="250" y="-110" width="26" height="22" rx="6" fill="#ffe08a"/><rect class="trhz" x="-276" y="-120" width="16" height="30" rx="5" fill="#ff8a1f"/><rect class="trhz" x="258" y="-150" width="14" height="22" rx="4" fill="#ff8a1f"/>
 ${[-170,170].map(x=>`<g transform="translate(${x} -40)"><circle r="48" fill="#22253a"/><circle r="20" fill="#c9ced8"/></g>`).join('')}
 <path d="M-280 -36H286" stroke="#5a6070" stroke-width="10" stroke-linecap="round"/></g>`;
// crate of shopping
window.TRCRATE=()=>`<rect x="-70" y="-50" width="140" height="90" rx="10" fill="#1f9a55"/><path d="M-70 -20H70" stroke="#17804a" stroke-width="6"/>${[[-40,-60,'#ff8a1f',22],[-6,-70,'#e23a5f',24],[30,-62,'#ffd43b',20],[48,-90,'#1f8a55',14]].map(q=>`<circle cx="${q[0]}" cy="${q[1]}" r="${q[3]}" fill="${q[2]}"/>`).join('')}<rect x="-30" y="-110" width="20" height="60" rx="6" fill="#efb46a" transform="rotate(-18)"/>`;
// driver, front-on: shoulders 0,0, feet ~452
window.TRDRV=()=>`<g class="trD"><g class="trdl"><path d="M-40 240V440M40 240V440" stroke="#2a3346" stroke-width="50" stroke-linecap="round"/></g><path d="M-96 452Q-98 420 -50 420Q-8 424 -10 452ZM96 452Q98 420 50 420Q8 424 10 452Z" fill="#1a1a22"/>
 <path d="M-112 70Q-104 4 -46 -12H46Q104 4 112 70L106 262H-106Z" fill="#1f9a55"/><path d="M-106 120H106V140H-106Z" fill="#ffd43b"/><path d="M-30 -56H30V4Q0 26 -30 4Z" fill="#c98f62"/>
 <g transform="translate(0 -118)"><circle r="86" fill="#e3b08c"/>${PJFACE('#5a3a1c','#e3b08c')}<path d="M-90 -14Q-90 -100 0 -102Q90 -100 90 -14Z" fill="#1f9a55"/><path d="M40 -20Q120 -24 136 -6Q100 6 40 4Z" fill="#17804a"/><path d="M-60 40Q0 90 60 40Q40 70 0 72Q-40 70 -60 40Z" fill="#6b4a2c" opacity=".55"/></g>
 <path d="M-96 50Q-120 130 -70 170M96 50Q120 130 70 170" stroke="#1f9a55" stroke-width="48" fill="none" stroke-linecap="round"/><g transform="translate(0 168)">${TRCRATE()}</g><circle cx="-70" cy="176" r="22" fill="#e3b08c"/><circle cx="70" cy="176" r="22" fill="#e3b08c"/></g>`;
// YOU at home: pyjamas (pattern j) + slippers, mug in the right hand, left hand waving
window.TRHOME=(j)=>`${PJBODY(j,{sk:SKY,nk:'#5f3820',sl:'#ff7a1f',la:'M-100 44Q-170 -20 -150 -110',lh:[-150,-126,0]})}<g transform="translate(118 196)"><rect x="-28" y="-30" width="56" height="62" rx="10" fill="#fff"/><path d="M28 -16Q52 -14 50 6Q46 22 28 18" stroke="#fff" stroke-width="9" fill="none"/><path d="M-14 -40Q-22 -56 -10 -70M10 -40Q2 -56 14 -70" stroke="#fff" stroke-width="5" fill="none" opacity=".7" class="trst2"/><text y="10" text-anchor="middle" style="font:900 22px 'Inter Display'" fill="#e23a5f">♥</text></g><g class="vhd" transform="translate(0 -118)">${TRHEAD()}</g>`;
// the kid standing (red coat, green bobble hat), shoulders 0,0, feet ~300
window.TRKID=()=>`<path d="M-30 180V290M30 180V290" stroke="#2c3d66" stroke-width="36" stroke-linecap="round"/><path d="M-62 304Q-64 280 -30 280Q-6 282 -6 304ZM62 304Q64 280 30 280Q6 282 6 304Z" fill="#1f8a55"/><path d="M-70 40Q-66 -6 -30 -12H30Q66 -6 70 40L66 196H-66Z" fill="#e23a5f"/><g class="trka"><path d="M-60 20Q-110 -30 -100 -100" stroke="#e23a5f" stroke-width="30" fill="none" stroke-linecap="round"/><circle cx="-100" cy="-112" r="18" fill="#1f8a55"/></g><g class="trkb"><path d="M60 20Q110 -30 100 -100" stroke="#e23a5f" stroke-width="30" fill="none" stroke-linecap="round"/><circle cx="100" cy="-112" r="18" fill="#1f8a55"/></g><g transform="translate(0 -70)">${KIDH()}</g>`;
// the till receipt used as a divider (HTML string, 1180 wide x 90 tall, scroll the inner .trrt)
window.TRRCPT=()=>{const it='FRESHCO ★ TURKEY 5KG €38.90 ★ SPROUTS €1.20 ★ CRACKERS x12 €6.50 ★ BAGUETTE x2 €2.40 ★ FIZZ €9.99 ★ ORANGES €2.10 ★ TREE (SMALL) €14.00 ★ DELIVERY SLOT: — ★ ';return `<div style="position:absolute;left:-50px;top:0;width:1180px;height:86px;background:#fffdf6;box-shadow:0 10px 30px rgba(0,0,0,.45);clip-path:polygon(${[...Array(60)].map((_,i)=>`${i*20}px ${i%2?0:8}px`).join(',')},1180px 0,1180px 86px,${[...Array(60)].map((_,i)=>`${1180-i*20}px ${i%2?86:78}px`).join(',')});overflow:hidden"><div class="trrt" style="position:absolute;left:0;top:24px;white-space:nowrap;font:700 32px 'JetBrains Mono',monospace;color:#13222b;letter-spacing:.02em">${it+it+it}</div></div>`};
window.TRBELT=null;
})();
