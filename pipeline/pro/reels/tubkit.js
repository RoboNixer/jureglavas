// TUBKIT (2026-12-26 12:00 STORY 'New Year's Eve. You forgot to switch the hot tub on... so your friends are sitting on ice.'):
// a snowy BACK GARDEN AT NIGHT (or a frosty winter morning) with an INFLATABLE HOT TUB, three friends in swimwear + bobble hats, a rubber duck,
// a champagne bottle, fireworks, steam. SVG strings used by reel.html kind `hottub` (+ the countdown chip). Reuse: any garden / party / 'it wasn't ready in time' story.
(function(){const K='#1b1a3a',ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const R=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
// garden: o.day = frosty Wednesday morning, else night with stars, moon, fireworks
window.TBGARD=(u,o={})=>{const d=o.day;
 const sky=d?`<linearGradient id="${u}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fc4ea"/><stop offset=".7" stop-color="#e6eef8"/><stop offset="1" stop-color="#fbe9d8"/></linearGradient>`
  :`<linearGradient id="${u}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1030"/><stop offset=".6" stop-color="#26235e"/><stop offset="1" stop-color="#4a2f6e"/></linearGradient>`;
 let st='';if(!d)for(let i=0;i<70;i++)st+=`<circle class="tbsr" data-i="${i}" cx="${(R(i)*1300-110).toFixed(0)}" cy="${(R(i+99)*560+120).toFixed(0)}" r="${(1.5+R(i+7)*3).toFixed(1)}" fill="#fff"/>`;
 const fw=d?'':[[300,420,'#ff5fa8'],[760,360,'#ffd23f'],[560,520,'#6ee7ff'],[880,560,'#b18cff'],[200,600,'#7dff9a']].map(([x,y,c],i)=>`<g class="tbfw" data-i="${i}" transform="translate(${x} ${y})">${[...Array(14)].map((_,k)=>{const a=k/14*6.283;return ln(`M${(Math.cos(a)*30).toFixed(0)} ${(Math.sin(a)*30).toFixed(0)}L${(Math.cos(a)*110).toFixed(0)} ${(Math.sin(a)*110).toFixed(0)}`,c,7)}).join('')}<circle r="16" fill="#fff"/></g>`).join('');
 // houses behind the fence
 let hs='';[[-60,'#3b2f55','#5a4a7a'],[230,'#4a2e46','#6e3f5e'],[520,'#2f3a5a','#45567e'],[810,'#3f2c4c','#634070']].forEach(([x,c,r],i)=>{const D=d?['#c98c78','#b47a6a','#d4a088','#bf8a7c'][i]:c,RF=d?['#6a5a6a','#5a4c5e','#706070','#5e5060'][i]:r;
  hs+=`<rect x="${x}" y="560" width="300" height="320" fill="${D}"/><path d="M${x-20} 566L${x+150} 440L${x+320} 566Z" fill="${RF}"/><path d="M${x-14} 560L${x+150} 446L${x+314} 560" stroke="#fff" stroke-width="12" opacity=".85" fill="none"/><rect x="${x+210}" y="450" width="40" height="80" fill="${RF}"/><rect x="${x+204}" y="440" width="52" height="14" fill="#fff" opacity=".85"/>`;
  [[40,620],[170,620],[40,740],[170,740]].forEach(([a,b],k)=>hs+=`<rect class="tbwn" data-i="${i*4+k}" x="${x+a}" y="${b}" width="90" height="80" rx="6" fill="${d?'#dce8f2':(R(i*4+k)>.35?'#ffcf6a':'#2a2848')}"/>`)});
 const smk=[...Array(8)].map((_,i)=>`<circle class="tbsm" data-i="${i}" r="12" fill="#fff" opacity=".2"/>`).join('');
 // fence + string lights
 let fe='';for(let x=-80;x<1180;x+=64)fe+=`<rect x="${x}" y="780" width="58" height="250" rx="6" fill="${d?'#8a6a4e':'#4a3426'}"/><rect x="${x}" y="774" width="58" height="16" rx="6" fill="#fff" opacity=".9"/>`;
 let bl='';for(let i=0;i<20;i++){const x=-40+i*60,y=800+Math.sin(i*.9)*12+(i%2?10:0);bl+=`<circle class="tbbl" data-i="${i}" cx="${x}" cy="${y}" r="11" fill="${['#ff5f7a','#ffd23f','#6ee7ff','#7dff9a'][i%4]}"/>`}
 const lights=`${ln('M-60 790Q120 830 300 796T660 800T1140 796','#222',4)}${bl}`;
 // shed + tree + snowman
 const shed=`<g transform="translate(870 820)"><rect x="0" y="40" width="240" height="220" fill="${d?'#6e8a6a':'#2e3f36'}"/><path d="M-20 50L120 -30L260 50Z" fill="${d?'#4a5a52':'#1e2a26'}"/><path d="M-14 46L120 -24L254 46" stroke="#fff" stroke-width="14" fill="none"/><rect x="40" y="110" width="70" height="150" fill="#2a2018"/><rect x="140" y="100" width="70" height="60" fill="${d?'#cfe0ea':'#ffcf6a'}"/></g>`;
 const tree=`<g transform="translate(110 1000)">${ln('M0 0V-420','#3a2a22',34)}${ln('M0 -200L-90 -320M0 -280L80 -400M0 -340L-60 -460M0 -120L70 -220','#3a2a22',16)}${ln('M-90 -320l-30 -30M80 -400l40 -20','#fff',8)}</g>`;
 const lawn=`<path d="M-200 990Q540 950 1280 990V1920H-200Z" fill="${d?'#eef4fa':'#c9cfe8'}"/><path d="M-200 990Q540 950 1280 990V1060Q540 1020 -200 1060Z" fill="${d?'#dfe8f2':'#b4bbdc'}"/>`;
 // patio slabs in perspective
 let pt='';for(let r=0;r<6;r++)for(let c=-3;c<4;c++){const y0=1080+r*r*20+r*60,y1=1080+(r+1)*(r+1)*20+(r+1)*60,s0=1+r*.25,s1=1+(r+1)*.25;pt+=`<path d="M${540+c*150*s0} ${y0}L${540+(c+1)*150*s0} ${y0}L${540+(c+1)*150*s1} ${y1}L${540+c*150*s1} ${y1}Z" fill="${(r+c)%2?(d?'#c9c2ba':'#7a7290'):(d?'#d6cfc6':'#8a82a0')}" stroke="${d?'#eef4fa':'#c9cfe8'}" stroke-width="10"/>`}
 const snow=`<g class="tbsn" fill="#fff">${[...Array(40)].map((_,i)=>`<circle data-i="${i}" r="${(3+R(i+3)*5).toFixed(1)}"/>`).join('')}</g>`;
 const moon=d?`<circle cx="840" cy="320" r="80" fill="#fff6d8" opacity=".9"/>`:`<circle cx="860" cy="250" r="56" fill="#fff4cf"/><circle cx="884" cy="236" r="52" fill="#26235e" opacity=".35"/>`;
 const skates=`<g class="tbsk" transform="translate(690 830)">${ln('M0 0L-24 90M30 0L54 90','#f2f2f2',5)}<path d="M-50 90h60l6 40h-70z" fill="#e8243c"/><path d="M24 90h60l6 40h-70z" fill="#e8243c"/>${ln('M-56 140h76M18 140h76','#ccd',6)}</g>`;
 return `<defs>${sky}</defs><rect x="-300" y="-300" width="1700" height="2600" fill="url(#${u}s)"/>${st}${moon}<g class="tbfwG">${fw}</g>${hs}<g class="tbsmG">${smk}</g>${tree}${lawn}${fe}${lights}${o.skates?skates:''}${shed}${pt}${snow}`};

// a friend from the waist up, origin = where the body meets the water (y 0). o {sk, top, strap, hat, pom, hair:'bob'|'curl'|'none', beard, glasses, arms:'cross'|'cheers'|'chip'|'rest', pid}
window.TBPAL=(o={})=>{const sk=o.sk||'#e8b898';
 let hair='';if(o.hair=='bob')hair=`<path d="M-96 30Q-110 -100 0 -106Q110 -100 96 30Q90 70 70 74Q84 -40 0 -44Q-84 -40 -70 74Q-90 70 -96 30Z" fill="#1b1416"/>`;
 if(o.hair=='curl')hair=[-80,-50,-20,20,50,80].map(x=>`<circle cx="${x}" cy="${-40+Math.abs(x)*.25}" r="30" fill="#2a1a14"/>`).join('');
 const hat=o.hat?`<g class="tbhat"><path d="M-92 -40Q-90 -150 0 -156Q90 -150 92 -40Z" fill="${o.hat}"/><rect x="-98" y="-58" width="196" height="38" rx="18" fill="${o.band||'#fff'}"/>${[-56,-18,20,58].map(x=>`<path d="M${x} -104l14 -18l14 18" stroke="${o.band||'#fff'}" stroke-width="7" fill="none"/>`).join('')}<circle class="tbpom" cy="-170" r="32" fill="${o.pom||'#fff'}"/></g>`:'';
 const beard=o.beard?`<path d="M-74 30Q-66 112 0 118Q66 112 74 30Q54 70 0 72Q-54 70 -74 30Z" fill="${o.beard}"/>`:'';
 const gl=o.glasses?`<g transform="translate(0 -6)"><path d="M-74 -26H-6V14H-74ZM6 -26H74V14H6Z" fill="rgba(255,210,63,.25)" stroke="#ffd23f" stroke-width="8"/>${ln('M-6 -10H6','#ffd23f',8)}<text x="0" y="-36" text-anchor="middle" font-family="Anton" font-size="44" fill="#ffd23f">2027</text></g>`:'';
 const head=`<g class="vhd" transform="translate(0 -360)"><circle cx="-84" cy="4" r="17" fill="${sk}"/><circle cx="84" cy="4" r="17" fill="${sk}"/><path d="M-82 -14Q-84 -96 0 -98Q84 -96 82 -14Q84 86 0 92Q-84 86 -82 -14Z" fill="${sk}"/>${hair}${PJFACE('#2a1a14',sk,'#7a2a20')}${beard}${gl}${hat}</g>`;
 const top=o.top||'#1fb5a0';
 const torso=`<path d="M-120 0Q-130 -200 -60 -250H60Q130 -200 120 0Z" fill="${o.shirt||sk}"/>${o.shirt?(o.stripe?[...Array(5)].map((_,i)=>`<rect x="-124" y="${-220+i*44}" width="248" height="18" fill="${o.stripe}"/>`).join(''):''):`<path d="M-96 0Q-100 -150 -60 -170Q0 -140 60 -170Q100 -150 96 0Z" fill="${top}"/>${ln('M-62 -170L-50 -250M62 -170L50 -250',top,12)}`}<path d="M-30 -280H30V-240Q0 -226 -30 -240Z" fill="${sk}"/>${o.scarf?`<path d="M-64 -262Q0 -226 64 -262L58 -232Q0 -200 -58 -232Z" fill="${o.scarf}"/>`:''}`;
 const ac=o.shirt||sk,a=o.arms||'rest';let arms='';
 if(a=='cross')arms=`<g class="tbsh">${ln('M-110 -220Q-150 -120 -40 -110',ac,46)}${ln('M110 -220Q150 -120 40 -110',ac,46)}<circle cx="-30" cy="-112" r="22" fill="${sk}"/><circle cx="30" cy="-112" r="22" fill="${sk}"/></g>`;
 if(a=='rest')arms=`${ln('M-110 -220Q-160 -120 -170 -20',ac,46)}${ln('M110 -220Q160 -120 170 -20',ac,46)}`;
 if(a=='cheers')arms=`${ln('M-110 -220Q-170 -120 -170 -20',ac,46)}<g class="tbgl" style="transform-origin:110px -220px">${ln('M110 -220Q190 -300 170 -420',ac,46)}<circle cx="170" cy="-430" r="24" fill="${sk}"/><g transform="translate(176 -470)"><path d="M-22 -70H22L10 0H-10Z" fill="rgba(255,240,180,.8)" stroke="#fff" stroke-width="4"/><path d="M-18 -50H18L10 0H-10Z" fill="#ffd96a"/>${ln('M0 0V40M-20 40H20','#fff',5)}</g></g>`;
 if(a=='chip')arms=`${ln('M-110 -220Q-150 -120 -100 -40',ac,46)}<circle cx="-100" cy="-36" r="22" fill="${sk}"/><g class="tbch" style="transform-origin:100px -210px">${ln('M100 -210Q170 -150 150 -70',ac,46)}<circle cx="150" cy="-64" r="22" fill="${sk}"/><g transform="translate(150 -60) rotate(20)"><rect x="-12" y="-10" width="24" height="70" rx="8" fill="#2f7ae0"/><path d="M-40 56H40L30 80H-30Z" fill="#ffd23f"/></g></g>`;
 const br=`<g class="tbbr" transform="translate(0 -320)">${[0,1,2].map(i=>`<circle data-i="${i}" r="18" fill="#fff" opacity=".6"/>`).join('')}</g>`;
 return `${torso}${arms}${head}${o.breath?br:''}`};

window.TBDUCK=(o={})=>`<g><ellipse cx="0" cy="0" rx="62" ry="40" fill="#ffd23f"/><path d="M40 -10Q90 -40 70 10Z" fill="#ffd23f"/><circle cx="-30" cy="-46" r="34" fill="#ffd23f"/><path d="M-60 -50L-96 -40L-60 -32Z" fill="#ff8a1f"/><circle cx="-36" cy="-54" r="7" fill="${K}"/>${o.frost?`<path d="M-30 -56h12" stroke="${K}" stroke-width="5"/><path d="M-62 -10Q0 30 60 -10" stroke="#e4f6ff" stroke-width="10" fill="none"/>`:''}</g>`;
window.TBBOTTLE=()=>`<g><path d="M-26 0V-150Q-26 -190 -10 -200V-250H10V-200Q26 -190 26 -150V0Z" fill="#1f5a3a"/><rect x="-14" y="-260" width="28" height="30" fill="#e8c040"/><rect x="-22" y="-130" width="44" height="60" fill="#f4ecd6"/><text y="-92" text-anchor="middle" font-family="Anton" font-size="22" fill="#8a1a2a">BUBBLY</text></g>`;

// the inflatable tub, centre (540,1120). o {mode:'ice'|'warm'|'cold', temp text}
window.TBTUB=(u,o={})=>{const m=o.mode||'ice',cx=540,cy=1120,rx=400,ry=120;
 const wall=`<path d="M${cx-rx} ${cy}V${cy+230}Q${cx} ${cy+360} ${cx+rx} ${cy+230}V${cy}Q${cx} ${cy+ry+40} ${cx-rx} ${cy}Z" fill="#4c5a78"/>${[...Array(9)].map((_,i)=>{const x=cx-rx+50+i*88;return ln(`M${x} ${cy+60+Math.sin((x-cx)/rx*1.4+1.57)*40}V${cy+240+Math.sin((x-cx)/rx*1.4+1.57)*60}`,'#3a4662',6)}).join('')}<path d="M${cx-rx} ${cy+180}Q${cx} ${cy+300} ${cx+rx} ${cy+180}" stroke="#6e7c9c" stroke-width="10" fill="none"/>`;
 const rimBack=`<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="#5e6c8c"/>`;
 const surf=m=='ice'?`<ellipse cx="${cx}" cy="${cy+6}" rx="${rx-46}" ry="${ry-30}" fill="#d8f2ff"/>${ln(`M${cx-250} ${cy-20}L${cx-120} ${cy+20}L${cx-40} ${cy-10}M${cx+60} ${cy+30}L${cx+180} ${cy-20}L${cx+300} ${cy+10}M${cx-120} ${cy+20}L${cx-90} ${cy+60}`,'#9fd0ea',6)}<ellipse class="tbgln" cx="${cx-150}" cy="${cy-20}" rx="80" ry="14" fill="#fff" opacity=".7"/>`
  :`<ellipse cx="${cx}" cy="${cy+6}" rx="${rx-46}" ry="${ry-30}" fill="${m=='warm'?'#2fb4d8':'#5b8db0'}"/><g class="tbrp">${[0,1,2,3].map(i=>`<ellipse data-i="${i}" cx="${cx-200+i*140}" cy="${cy+10}" rx="60" ry="14" fill="none" stroke="#bff0ff" stroke-width="5"/>`).join('')}</g>`;
 const pump=`<g transform="translate(610 1280)"><rect x="-90" y="-60" width="180" height="120" rx="22" fill="#e8ecf4"/><rect x="-70" y="-44" width="100" height="50" rx="8" fill="#0d1a2a"/><text class="tbtemp" x="-20" y="-6" text-anchor="middle" font-family="JetBrains Mono" font-weight="800" font-size="34" fill="${m=='warm'?'#ff8a3a':'#6ee7ff'}">${o.temp||'2°C'}</text><circle class="tbbtn" cx="56" cy="-18" r="20" fill="#e8243c"/><text x="56" y="34" text-anchor="middle" font-family="Inter" font-weight="800" font-size="20" fill="#4c5a78">HEAT</text></g>`;
 const ic=m=='ice'?`<g fill="#e4f6ff">${[...Array(16)].map((_,i)=>{const x=cx-rx+30+i*50,y=cy+ry*Math.sqrt(Math.max(0,1-((x-cx)/rx)**2))-4,h=24+R(i+40)*50;return `<path d="M${x-10} ${y}L${x+10} ${y}L${x} ${y+h}Z"/>`}).join('')}</g>`:'';
 return {back:rimBack+surf, front:wall+`<path d="M${cx-rx} ${cy}Q${cx} ${cy+ry+40} ${cx+rx} ${cy}" stroke="#7a88a8" stroke-width="34" fill="none" stroke-linecap="round"/>`+ic+pump,
  water:m=='ice'?'':`<clipPath id="${u}wc"><rect x="0" y="${cy-30}" width="1080" height="400"/></clipPath><ellipse clip-path="url(#${u}wc)" cx="${cx}" cy="${cy+6}" rx="${rx-46}" ry="${ry-30}" fill="${m=='warm'?'#2fb4d8':'#5b8db0'}" opacity=".93"/>`};
};
// steam wisps over the warm tub
window.TBSTEAM=()=>`<g class="tbst">${[...Array(10)].map((_,i)=>`<path data-i="${i}" d="M0 0Q-30 -60 0 -120T0 -240" stroke="#fff" stroke-width="${18+R(i)*14}" fill="none" stroke-linecap="round" opacity=".45"/>`).join('')}</g>`;
// your gloved arm reaching in from the right to press the HEAT button
window.TBHAND=()=>`<g class="tbhand">${ln('M1300 1480Q960 1360 700 1280','#7a3bd0',70)}<rect x="676" y="1230" width="70" height="70" rx="24" fill="#ff5f7a"/><circle cx="672" cy="1262" r="22" fill="#ff5f7a"/></g>`;
})();
