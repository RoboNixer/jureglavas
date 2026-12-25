// VRKIT (2026-12-25 14:00 HALF-HALF 'You invited the neighbours for four. It's four... and you're still in the VR headset.'):
// VRROOM(u,o) = YOUR FRONT ROOM ON CHRISTMAS DAY AT 16:00 (dusk), one SVG string in 1080x1920 world coords for the `split` kind's `art` (use with `nophone`:1, `anim`:'VRANIM').
//   apricot diamond wallpaper, a big bay window onto a snowy dusk street (lamp post, hedge, terraced houses with lit windows, falling snow), fairy lights along the curtain pole,
//   a floor lamp (left), a Christmas tree with blinking bulbs (right), a sofa, a rug, framed pictures.
//   o.ok 0 = WITHOUT: YOU (pyjamas with stars, paper crown askew, a VR HEADSET over the eyes) swinging both arms at nothing in a sea of wrapping paper + empty boxes,
//            the floor lamp knocked sideways, and THREE NEIGHBOURS pressing their faces to the window from outside (squashed noses, flat palms, breath fog), one holds a wine bottle with a bow,
//            o.say = a speech bubble from the neighbours (HTML-free text), o.clock = mantel/wall clock text.
//   o.ok 1 = WITH: same room tidied, the headset back in its box on the shelf, YOU in a green jumper and the three neighbours INSIDE clinking glasses (arms lift on a loop), window = empty snowy street.
//   Good framing (L/R half 540 wide): artF [540,980], artS .62-.75. YOU at x 540 (head y ~930), neighbours at x 330/540/750 (window, faces y ~760) or inside at x 300/780.
//   VRANIM animates arm swings, body bob, headset LED, neighbour taps + breath fog, snow, bulbs, glass clinks. Reuse for any 'guests arrive and you are not ready' / window-audience story.
(function(){
const rn=i=>{const x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const K='#1b1a3a';
const BULB=['#ffd23f','#ff4058','#3ad07a','#4aa8ff'];
const head=(sk,br,lip,hairB,hairF,cls,mood)=>`<g class="${cls}">${hairB||''}<path d="M-76 -10Q-78 -84 0 -86Q78 -84 76 -10Q78 82 0 88Q-78 82 -76 -10Z" fill="${sk}"/><circle cx="-78" cy="6" r="14" fill="${sk}"/><circle cx="78" cy="6" r="14" fill="${sk}"/>${PJFACE(br,sk,lip)}<circle cx="-52" cy="34" r="14" fill="#ff7a7a" opacity=".35"/><circle cx="52" cy="34" r="14" fill="#ff7a7a" opacity=".35"/>${hairF||''}</g>`;
// neighbours' hair
const NB=[
 {sk:'#f2c7a8',br:'#c9c9d2',lip:'#9a3a3a',hb:`<path d="M-92 20Q-100 -96 0 -100Q100 -96 92 20L84 60Q70 -40 0 -46Q-70 -40 -84 60Z" fill="#dcdce6"/>`,hf:`<path d="M-80 -30Q-40 -96 40 -84Q70 -70 82 -30Q30 -64 -80 -30Z" fill="#eeeef4"/><circle cx="-34" cy="-6" r="30" fill="none" stroke="#c03a6a" stroke-width="6"/><circle cx="34" cy="-6" r="30" fill="none" stroke="#c03a6a" stroke-width="6"/><path d="M-4 -6H4" stroke="#c03a6a" stroke-width="6"/>`,coat:'#e07aa8'},
 {sk:'#c98a5e',br:'#3a2414',lip:'#7a2a20',hb:'',hf:`<path d="M-80 -24Q-80 -100 0 -102Q80 -100 80 -24Q40 -60 -80 -24Z" fill="#2a1a10"/><path d="M-56 40Q-60 100 0 112Q60 100 56 40Q30 66 0 64Q-30 66 -56 40Z" fill="#2a1a10"/><path d="M-90 -40Q0 -150 90 -40Z" fill="#2f7a5a"/><circle cx="0" cy="-122" r="22" fill="#fff"/><rect x="-92" y="-52" width="184" height="26" rx="12" fill="#e9f3ee"/>`,coat:'#2f5d8a'},
 {sk:'#8a5532',br:'#120a06',lip:'#5a1a14',hb:`<g>${Array.from({length:14},(_,i)=>`<circle cx="${(Math.cos(i/14*Math.PI*2)*84).toFixed(0)}" cy="${(Math.sin(i/14*Math.PI*2)*80-12).toFixed(0)}" r="34" fill="#140a06"/>`).join('')}</g>`,hf:`<path d="M-70 -40Q-30 -90 30 -86Q70 -70 76 -36Q20 -66 -70 -40Z" fill="#1c0e08"/>`,coat:'#f0b82a'}];
window.VRROOM=(u,o={})=>{const ok=!!o.ok;
 const mood=(c,m)=>`.${u}${c} .md{display:none}.${u}${c} .md[data-m="${m}"]{display:inline}`;
 const md=o.mood||{};
 const css=`<style>${mood('y',md.y||(ok?'cheese':'cheese'))}${mood('n0',md.n0||(ok?'cheese':'sideR'))}${mood('n1',md.n1||(ok?'cheese':'dead'))}${mood('n2',md.n2||(ok?'wow':'sideL'))}</style>`;
 const defs=`<defs><pattern id="${u}wp" width="90" height="90" patternUnits="userSpaceOnUse"><rect width="90" height="90" fill="#f0a878"/><path d="M45 6L84 45L45 84L6 45Z" fill="none" stroke="#f7c49c" stroke-width="4"/><circle cx="45" cy="45" r="6" fill="#e58a5c"/></pattern>
  <pattern id="${u}pj" width="70" height="70" patternUnits="userSpaceOnUse"><rect width="70" height="70" fill="#d8323e"/><path d="M18 8L22 18L32 19L24 26L27 36L18 30L9 36L12 26L4 19L14 18Z" fill="#fff"/><circle cx="52" cy="50" r="5" fill="#ffd25c"/></pattern>
  <pattern id="${u}jm" width="64" height="64" patternUnits="userSpaceOnUse"><rect width="64" height="64" fill="#1f8a5a"/><path d="M0 12H64M0 52H64" stroke="#fff" stroke-width="5" stroke-dasharray="8 8"/><path d="M32 22L42 32L32 42L22 32Z" fill="#ffd23f"/></pattern>
  <linearGradient id="${u}sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2f6e"/><stop offset=".6" stop-color="#6a5aa8"/><stop offset="1" stop-color="#f0a0a8"/></linearGradient>
  <radialGradient id="${u}lamp"><stop offset="0" stop-color="#ffe7a8" stop-opacity=".9"/><stop offset="1" stop-color="#ffe7a8" stop-opacity="0"/></radialGradient>
  <radialGradient id="${u}vr"><stop offset="0" stop-color="#6ae0ff" stop-opacity=".8"/><stop offset="1" stop-color="#6ae0ff" stop-opacity="0"/></radialGradient></defs>`;
 // wall + skirting + floor
 let s=`${css}${defs}<rect x="-200" y="-200" width="1480" height="2320" fill="url(#${u}wp)"/><rect x="-200" y="1330" width="1480" height="40" fill="#fff4e8"/><rect x="-200" y="1370" width="1480" height="800" fill="#b07a4a"/>${Array.from({length:12},(_,i)=>`<path d="M${-200+i*130} 1370L${-560+i*190} 2120" stroke="#8a5a32" stroke-width="4" opacity=".6"/>`).join('')}
  <ellipse cx="540" cy="1600" rx="470" ry="120" fill="#2f6b8a"/><ellipse cx="540" cy="1600" rx="400" ry="96" fill="none" stroke="#f3e3c4" stroke-width="10" stroke-dasharray="20 14"/>`;
 // frames
 s+=`<g transform="translate(110 700)"><rect x="-70" y="-90" width="140" height="180" fill="#5a3a22"/><rect x="-56" y="-76" width="112" height="152" fill="#bfe3d6"/><circle cx="0" cy="-10" r="26" fill="#f2c94c"/><path d="M-56 76L-10 20L20 50L56 10V76Z" fill="#3a8a6a"/></g>
  <g transform="translate(980 640)"><rect x="-60" y="-60" width="120" height="120" rx="60" fill="#5a3a22"/><circle r="48" fill="#fffaf0"/><path d="M0 0V-34M0 0L22 10" stroke="${K}" stroke-width="7" stroke-linecap="round"/><text y="40" text-anchor="middle" style="font:800 20px Inter" fill="${K}">${o.clock||'16:00'}</text></g>`;
 // window: outside
 const out=`<rect x="250" y="470" width="580" height="560" fill="url(#${u}sky)"/>${Array.from({length:20},(_,i)=>`<circle cx="${(270+rn(i)*540).toFixed(0)}" cy="${(490+rn(i+7)*160).toFixed(0)}" r="${(1.5+rn(i+3)*2).toFixed(1)}" fill="#fff" opacity=".8"/>`).join('')}
  <circle cx="720" cy="560" r="34" fill="#fff6d8" opacity=".9"/>
  ${[0,1,2,3].map(i=>`<g transform="translate(${290+i*150} 760)"><rect x="0" y="0" width="140" height="200" fill="${['#6a3a3a','#4a3a5a','#7a4a3a','#3a4a5a'][i]}"/><path d="M-6 0L70 -60L146 0Z" fill="#f4f6ff"/><rect x="24" y="40" width="34" height="44" fill="#ffd27a"/><rect x="82" y="40" width="34" height="44" fill="${i%2?'#ffd27a':'#3a2a2a'}"/><rect x="50" y="120" width="40" height="80" fill="#2a1a1a"/></g>`).join('')}
  <rect x="250" y="930" width="580" height="100" fill="#eef2ff"/><path d="M250 940Q400 910 540 936Q700 960 830 930V1030H250Z" fill="#fff"/>
  <rect x="770" y="700" width="10" height="260" fill="#2a2a3a"/><circle cx="775" cy="696" r="16" fill="#ffe7a8"/><circle cx="775" cy="696" r="70" fill="url(#${u}lamp)"/>
  <rect x="250" y="900" width="580" height="60" rx="24" fill="#2f5a3a"/><path d="M250 900Q300 880 360 900Q420 876 480 900Q560 880 620 900Q700 878 830 900" fill="#fff" opacity=".9"/>
  ${Array.from({length:30},(_,i)=>`<circle class="vrsn" data-x="${(260+rn(i+30)*560).toFixed(0)}" data-y="${(480+rn(i+60)*540).toFixed(0)}" data-s="${(40+rn(i+90)*50).toFixed(0)}" r="${(3+rn(i+11)*4).toFixed(1)}" fill="#fff"/>`).join('')}`;
 // neighbours at the window (outside, behind glass)
 const nbr=(i,x,y,rot,extra='')=>{const N=NB[i];return `<g transform="translate(${x} ${y}) rotate(${rot})"><g class="vrnb" data-i="${i}"><path d="M-120 110Q-110 60 0 60Q110 60 120 110V300H-120Z" fill="${N.coat}"/>${head(N.sk,N.br,N.lip,N.hb,N.hf,u+'n'+i)}<ellipse cx="0" cy="22" rx="26" ry="18" fill="#ff9a9a" opacity=".85"/><ellipse cx="0" cy="18" rx="16" ry="11" fill="#ffd0c8"/>${extra}
   <g class="vrhd" data-i="${i}"><ellipse cx="-110" cy="40" rx="36" ry="44" fill="${N.sk}"/><ellipse cx="110" cy="40" rx="36" ry="44" fill="${N.sk}"/><path d="M-130 24H-92M-132 42H-90M110 24H130M92 42H132" stroke="#000" stroke-width="3" opacity=".25"/></g></g></g>`};
 const bottle=`<g transform="translate(96 150) rotate(-14)"><rect x="-22" y="-40" width="44" height="130" rx="18" fill="#3a1a3a"/><rect x="-10" y="-90" width="20" height="56" rx="6" fill="#3a1a3a"/><rect x="-22" y="0" width="44" height="40" fill="#f3e3c4"/><path d="M-26 -36L0 -22L26 -36L20 -10L0 -22L-20 -10Z" fill="#e02b3c"/></g>`;
 const tin=`<g transform="translate(-90 170) rotate(10)"><rect x="-56" y="-30" width="112" height="60" rx="14" fill="#c0263a"/><rect x="-56" y="-30" width="112" height="16" rx="8" fill="#ffd23f"/><text y="18" text-anchor="middle" style="font:800 20px Inter" fill="#fff">BISCUITS</text></g>`;
 const crowd=ok?'':`${nbr(0,360,800,-8,tin)}${nbr(1,560,770,3)}${nbr(2,740,810,9,bottle)}
   ${[[360,840],[560,800],[740,850]].map(([x,y],i)=>`<ellipse class="vrfog" data-i="${i}" cx="${x}" cy="${y}" rx="70" ry="46" fill="#fff" opacity=".35"/>`).join('')}`;
 // glass + frame + curtains + fairy lights
 const frame=`<rect x="250" y="470" width="580" height="560" fill="#cfe6ff" opacity=".12"/><path d="M290 500L420 640M600 500L760 700" stroke="#fff" stroke-width="10" opacity=".18"/>
  <rect x="236" y="456" width="608" height="588" fill="none" stroke="#fff8ee" stroke-width="28"/><rect x="532" y="470" width="16" height="560" fill="#fff8ee"/><rect x="220" y="1030" width="640" height="34" rx="8" fill="#fff8ee"/>
  <rect x="180" y="420" width="720" height="18" rx="9" fill="#7a4a2a"/>
  <path class="vrcur" d="M190 430Q150 800 170 1080Q210 1100 250 1080Q230 800 270 430Z" fill="#2f6b6b"/><path class="vrcur" d="M890 430Q930 800 910 1080Q870 1100 830 1080Q850 800 810 430Z" fill="#2f6b6b"/>
  <path d="M190 446Q365 500 540 446Q715 500 890 446" stroke="#3a5a2a" stroke-width="4" fill="none"/>${Array.from({length:22},(_,i)=>{const x=200+i*32,y=446+Math.sin(i/21*Math.PI*2)*-0+ (Math.abs(((i%11)-5.5))<6? (30-Math.abs((i%11)-5.5)*5):0);return `<circle class="vrb" cx="${x}" cy="${y.toFixed(0)}" r="9" fill="${BULB[i%4]}"/>`}).join('')}`;
 s+=`<g>${out}${crowd}</g>${frame}`;
 // lamp left
 s+=ok?`<g transform="translate(120 1380)"><rect x="-6" y="-560" width="12" height="560" fill="#3a2a1a"/><path d="M-70 -560L-40 -660H40L70 -560Z" fill="#ffd27a"/><circle cx="0" cy="-560" r="220" fill="url(#${u}lamp)" opacity=".6"/><ellipse cx="0" cy="0" rx="60" ry="14" fill="#3a2a1a"/></g>`
  :`<g transform="translate(150 1390) rotate(-24)"><rect x="-6" y="-560" width="12" height="560" fill="#3a2a1a"/><path d="M-70 -560L-40 -660H40L70 -560Z" fill="#ffd27a"/><circle cx="0" cy="-560" r="160" fill="url(#${u}lamp)" opacity=".5"/><ellipse cx="0" cy="0" rx="60" ry="14" fill="#3a2a1a"/></g>`;
 // tree right
 s+=`<g transform="translate(960 1380)"><rect x="-14" y="-40" width="28" height="44" fill="#6a3a1a"/><path d="M0 -560L120 -300H70L150 -40H-150L-70 -300H-120Z" fill="#1f6a3a"/><path d="M0 -600L12 -576L38 -574L18 -558L26 -532L0 -546L-26 -532L-18 -558L-38 -574L-12 -576Z" fill="#ffd23f"/>${Array.from({length:12},(_,i)=>`<circle class="vrb" cx="${((rn(i+40)-.5)*(60+i*20)).toFixed(0)}" cy="${(-500+i*38).toFixed(0)}" r="10" fill="${BULB[(i+2)%4]}"/>`).join('')}</g>`;
 // sofa (back left)
 s+=`<g transform="translate(250 1360)"><rect x="-200" y="-150" width="330" height="120" rx="40" fill="#7a3a6a"/><rect x="-220" y="-60" width="370" height="90" rx="30" fill="#8a4a7a"/><rect x="-60" y="-140" width="90" height="70" rx="20" fill="#ffd25c" transform="rotate(-10)"/></g>`;
 if(!ok){
  // wrapping paper sea + boxes
  const cols=['#e02b3c','#2f9a5a','#ffd23f','#4aa8ff','#c05ad8','#fff'];
  s+=Array.from({length:34},(_,i)=>{const x=60+rn(i+100)*960,y=1420+rn(i+140)*460,r=34+rn(i+170)*40;return `<g transform="translate(${x.toFixed(0)} ${y.toFixed(0)}) rotate(${(rn(i)*360).toFixed(0)})"><path d="M${-r} 0Q${-r*.6} ${-r} 0 ${-r*.8}Q${r} ${-r*.7} ${r*.9} 0Q${r*.6} ${r} 0 ${r*.85}Q${-r} ${r*.6} ${-r} 0Z" fill="${cols[i%6]}"/><path d="M${-r*.6} ${-r*.2}L${r*.5} ${r*.3}M${-r*.2} ${r*.5}L${r*.3} ${-r*.5}" stroke="#fff" stroke-width="4" opacity=".55"/></g>`}).join('');
  s+=`<g transform="translate(830 1520) rotate(8)"><rect x="-90" y="-70" width="180" height="140" fill="#1b1b2a"/><rect x="-90" y="-90" width="180" height="24" fill="#2a2a3e" transform="rotate(-18 -90 -90)"/><text y="14" text-anchor="middle" style="font:900 52px Inter" fill="#6ae0ff">VR</text></g>
   <g transform="translate(250 1560) rotate(-12)"><rect x="-70" y="-50" width="140" height="100" fill="#d8b07a"/><path d="M-70 -50L-100 -90M70 -50L100 -90" stroke="#b08a5a" stroke-width="12"/></g>`;
  // YOU in the headset, arms swinging
  const sk='#eeb88f';
  s+=`<g transform="translate(600 1330) scale(.86)"><g class="vryou">
   <path class="vrlegL" d="M-40 230L-70 420" stroke="url(#${u}pj)" stroke-width="56" stroke-linecap="round"/><path class="vrlegR" d="M40 230L74 420" stroke="url(#${u}pj)" stroke-width="56" stroke-linecap="round"/>
   <ellipse cx="-76" cy="436" rx="44" ry="22" fill="#6a4a8a"/><ellipse cx="80" cy="436" rx="44" ry="22" fill="#6a4a8a"/>
   <g class="vrarmL" style="transform-origin:-80px -60px"><path d="M-80 -60Q-170 -40 -230 -150" stroke="url(#${u}pj)" stroke-width="48" stroke-linecap="round" fill="none"/><circle cx="-236" cy="-160" r="30" fill="${sk}"/></g>
   <g class="vrarmR" style="transform-origin:80px -60px"><path d="M80 -60Q170 -50 236 -170" stroke="url(#${u}pj)" stroke-width="48" stroke-linecap="round" fill="none"/><circle cx="240" cy="-180" r="30" fill="${sk}"/></g>
   <path d="M-100 -80Q-110 -100 0 -104Q110 -100 100 -80L110 250H-110Z" fill="url(#${u}pj)"/><path d="M-30 -100L0 -60L30 -100" fill="#fff" opacity=".9"/>
   <g transform="translate(0 -200)">${head(sk,'#5a3420','#8a2a20',`<path d="M-84 0Q-96 -100 0 -104Q96 -100 84 0Q60 -60 0 -64Q-60 -60 -84 0Z" fill="#5a3420"/>`,`<path d="M-70 -50Q-20 -110 50 -90Q80 -70 78 -40Q30 -76 -70 -50Z" fill="#6a3e24"/>`,u+'y')}
    <g transform="rotate(-12) translate(0 -96)"><path d="M-70 0L-58 -56L-28 -20L0 -70L28 -20L58 -56L70 0Z" fill="#ffd23f"/></g>
    <rect x="-96" y="-22" width="192" height="24" rx="10" fill="#22223a"/>
    <rect x="-82" y="-54" width="164" height="82" rx="30" fill="#1b1b2a"/><rect x="-70" y="-44" width="140" height="24" rx="12" fill="#3a3a5a"/>
    <circle class="vrled" cx="0" cy="-6" r="70" fill="url(#${u}vr)"/><circle class="vrled" cx="56" cy="4" r="7" fill="#6ae0ff"/></g>
  </g></g>`;
  if(o.say)s+=`<g transform="translate(540 380)"><rect x="-250" y="-46" width="500" height="92" rx="46" fill="#fff"/><path d="M-20 44L0 84L24 44Z" fill="#fff"/><text y="16" text-anchor="middle" style="font:800 40px Inter" fill="${K}">${o.say}</text></g>`;
 }else{
  // tidy: headset box on a shelf, YOU + neighbours inside with glasses
  s+=`<g transform="translate(110 980)"><rect x="-60" y="0" width="140" height="14" fill="#7a4a2a"/><rect x="-40" y="-60" width="100" height="60" fill="#1b1b2a"/><text x="10" y="-20" text-anchor="middle" style="font:900 28px Inter" fill="#6ae0ff">VR</text></g>`;
  const glass=(c)=>`<g><path d="M-20 -60H20L12 -14Q0 -4 -12 -14Z" fill="${c}" opacity=".85"/><path d="M-20 -60H20" stroke="#fff" stroke-width="4"/><rect x="-3" y="-12" width="6" height="40" fill="#e8f0ff"/><rect x="-18" y="26" width="36" height="6" rx="3" fill="#e8f0ff"/></g>`;
  const person=(x,y,sc,sk,br,lip,hb,hf,cls,body,pat,side)=>`<g transform="translate(${x} ${y}) scale(${sc})"><g class="vrin" data-s="${side}">
   <path d="M-40 230L-56 420M40 230L56 420" stroke="#2a2a3a" stroke-width="50" stroke-linecap="round"/><ellipse cx="-60" cy="434" rx="40" ry="20" fill="#3a2a1a"/><ellipse cx="60" cy="434" rx="40" ry="20" fill="#3a2a1a"/>
   <path d="M-100 -80Q-110 -100 0 -104Q110 -100 100 -80L110 250H-110Z" fill="${pat||body}"/>
   <path d="${side>0?'M-80 -40Q-120 100 -60 180':'M80 -40Q120 100 60 180'}" stroke="${pat||body}" stroke-width="44" stroke-linecap="round" fill="none"/>
   <g class="vrtoast" data-s="${side}" style="transform-box:view-box;transform-origin:${x+side*80*sc}px ${y-60*sc}px"><path d="M${side*80} -60Q${side*150} -40 ${side*150} -150" stroke="${pat||body}" stroke-width="44" stroke-linecap="round" fill="none"/><circle cx="${side*152}" cy="-160" r="28" fill="${sk}"/><g transform="translate(${side*152} -176)">${glass(cls.endsWith('y')?'#f3c84a':'#c0263a')}</g></g>
   <g transform="translate(0 -200)">${head(sk,br,lip,hb,hf,cls)}</g></g></g>`;
  const N=NB;
  s+=person(310,1150,.92,N[0].sk,N[0].br,N[0].lip,N[0].hb,N[0].hf,u+'n0',N[0].coat,'',1);
  s+=person(780,1160,.92,N[2].sk,N[2].br,N[2].lip,N[2].hb,N[2].hf,u+'n2',N[2].coat,'',-1);
  s+=person(545,1180,.98,N[1].sk,N[1].br,N[1].lip,N[1].hb,N[1].hf,u+'n1',N[1].coat,'',1);
  s+=person(560,1250,1.05,'#eeb88f','#5a3420','#8a2a20',`<path d="M-84 0Q-96 -100 0 -104Q96 -100 84 0Q60 -60 0 -64Q-60 -60 -84 0Z" fill="#5a3420"/>`,`<path d="M-70 -50Q-20 -110 50 -90Q80 -70 78 -40Q30 -76 -70 -50Z" fill="#6a3e24"/><g transform="rotate(4) translate(0 -96)"><path d="M-70 0L-58 -56L-28 -20L0 -70L28 -20L58 -56L70 0Z" fill="#ffd23f"/></g>`,u+'y','',`url(#${u}jm)`,-1);
  s+=`<g transform="translate(560 1700)"><rect x="-140" y="-30" width="280" height="30" rx="10" fill="#7a4a2a"/><rect x="-120" y="0" width="16" height="90" fill="#7a4a2a"/><rect x="104" y="0" width="16" height="90" fill="#7a4a2a"/><circle cx="-60" cy="-44" r="20" fill="#e8c08a"/><circle cx="-20" cy="-44" r="20" fill="#d8a06a"/><rect x="30" y="-90" width="34" height="60" rx="10" fill="#3a1a3a"/><path d="M26 -86L47 -74L68 -86" stroke="#e02b3c" stroke-width="8" fill="none"/></g>`;
 }
 return s};
window.VRANIM=(svg,r,t,d)=>{const Q=c=>svg.querySelectorAll(c);
 const sw=Math.sin(t*6.2),sw2=Math.sin(t*5.1+1.3);
 Q('.vrarmL').forEach(e=>e.style.transform=`rotate(${(-28+sw*42).toFixed(1)}deg)`);
 Q('.vrarmR').forEach(e=>e.style.transform=`rotate(${(26+sw2*44).toFixed(1)}deg)`);
 Q('.vryou').forEach(e=>e.setAttribute('transform',`translate(${(Math.sin(t*3.1)*26).toFixed(1)} ${(Math.abs(Math.sin(t*6.2))*-18).toFixed(1)}) rotate(${(Math.sin(t*3.1)*5).toFixed(2)})`));
 Q('.vrled').forEach(e=>e.style.opacity=(.5+.5*Math.abs(Math.sin(t*4))).toFixed(2));
 Q('.vrnb').forEach(e=>{const i=+e.dataset.i;e.setAttribute('transform',`translate(${(Math.sin(t*1.3+i*2)*6).toFixed(1)} ${(Math.sin(t*2.2+i)*5).toFixed(1)})`)});
 Q('.vrhd').forEach(e=>{const i=+e.dataset.i,k=((t*1.7+i*.6)%1.6);e.setAttribute('transform',`translate(0 ${(k<.25?-Math.sin(k/.25*Math.PI)*16:0).toFixed(1)})`)});
 Q('.vrfog').forEach(e=>{const i=+e.dataset.i;e.style.opacity=(.18+.25*Math.abs(Math.sin(t*1.1+i*1.7))).toFixed(2)});
 Q('.vrsn').forEach(e=>{const x=+e.dataset.x,y0=+e.dataset.y,sp=+e.dataset.s;const y=475+((y0-475+t*sp)%550);e.setAttribute('cx',(x+Math.sin(t+y0)*8).toFixed(1));e.setAttribute('cy',y.toFixed(1))});
 Q('.vrb').forEach((e,i)=>e.style.opacity=(Math.sin(t*3+i*1.7)>-.2?1:.3));
 Q('.vrcur').forEach((e,i)=>e.setAttribute('transform',`skewX(${(Math.sin(t*.9+i)*1.2).toFixed(2)})`));
 Q('.vrtoast').forEach(e=>{const s=+e.dataset.s,k=(t*.8)%2.2,up=k<.5?Math.sin(k/.5*Math.PI/2):k<1.6?1:1-(k-1.6)/.6;e.style.transform=`rotate(${(s*(18-up*30)).toFixed(1)}deg)`});
 Q('.vrin').forEach((e,i)=>e.setAttribute('transform',`translate(0 ${(Math.sin(t*2.4+i*1.3)*6).toFixed(1)})`));
};
})();
