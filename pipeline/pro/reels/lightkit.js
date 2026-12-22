// LIGHTKIT (2026-12-22 12:00 STORY 'Every house on your street is lit up. Except yours. So the neighbours... are lighting it with torches.')
// First CHRISTMAS-LIGHTS STREET: five gabled terraced houses in the snow, every roofline strung with blinking coloured bulbs, YOUR house (centre, x 330..750) dark.
// LKSTREET(u,{day}) sky (night stars + moon | Saturday-morning pale blue), far skyline, houses, snowy gardens, pavement, lamps. Bulbs: `.lkb` (neighbours, data-i) and `.lky` (yours, data-i, data-k = order 0..1 along the string).
// LKNB(i) a neighbour from behind (coat, hat, raised arm `.lka` with a torch), LKBEAM() the torch beam, LKYOUW() your face in the downstairs window (PJFACE moods), LKLADDER() + LKYOUL() you on a ladder clipping bulbs,
// LKBAG() a 'LIGHTS' shop bag, LKDECK() 1480x2320 chat backdrop (a doormat-brown wooden porch with a coiled string of big retro bulbs + the empty box).
(function(){const K='#1b1a3a',R=i=>{const x=Math.sin(i*78.3+31.7)*43758.5453;return x-Math.floor(x)};
const BC=['#ff3b4e','#ffd23f','#3ee07a','#4fb7ff','#ff8a2a','#ff5fd2'];window.LKBC=BC;
const HX=[-300,120,540,960,1380],HW=420,GY=1250,EV=780,PK=560;window.LKHX=HX;
const WALL=['#c9604a','#3d6f8f','#e7d3b0','#6b8f4e','#b24b6b'],DOOR=['#1f4f8a','#c8243a','#1f6b45','#f2b92e','#2b3f8a'];
// bulb points along a house's gable + eave line
const pts=(cx)=>{const a=[],L=cx-HW/2-14,Rr=cx+HW/2+14;const seg=(x0,y0,x1,y1,n)=>{for(let i=0;i<n;i++){const k=i/n;a.push([x0+(x1-x0)*k,y0+(y1-y0)*k])}};seg(L,EV+18,cx,PK-10,9);seg(cx,PK-10,Rr,EV+18,9);a.push([Rr,EV+18]);return a};window.LKPTS=pts;
const bulb=(x,y,c,cls,i,k=0)=>`<g class="${cls}" data-i="${i}" data-k="${k.toFixed(3)}" data-c="${c}" transform="translate(${x.toFixed(1)} ${y.toFixed(1)})"><circle class="lkg" r="26" fill="${c}" opacity=".28"/><path d="M0 -4C9 2 10 16 0 22C-10 16 -9 2 0 -4Z" class="lkf" fill="${c}"/><rect x="-5" y="-11" width="10" height="9" rx="2" fill="#2a3324"/></g>`;
const house=(i,u,day)=>{const cx=HX[i],x0=cx-HW/2,me=i==2,wc=WALL[i];let s='';
 s+=`<rect x="${cx+70}" y="${PK+40}" width="56" height="140" fill="${me?'#6a3b32':'#7a4436'}"/><rect x="${cx+62}" y="${PK+30}" width="72" height="22" rx="6" fill="#fff"/>`;
 if(!me)s+=`<g class="lksm" data-i="${i}">${[0,1,2].map(j=>`<circle data-j="${j}" cx="${cx+98}" cy="${PK}" r="20" fill="#fff" opacity=".4"/>`).join('')}</g>`;
 s+=`<path d="M${x0-10} ${EV+20}L${cx} ${PK-16}L${x0+HW+10} ${EV+20}Z" fill="${me?'#3a2c36':'#4b3340'}"/><path d="M${x0-18} ${EV+26}L${cx} ${PK-26}L${x0+HW+18} ${EV+26}" stroke="#fff" stroke-width="20" fill="none" stroke-linejoin="round"/>`;
 s+=`<rect x="${x0}" y="${EV+20}" width="${HW}" height="${GY-EV-20}" fill="${wc}"/><rect x="${x0}" y="${EV+20}" width="${HW}" height="${GY-EV-20}" fill="url(#${u}wsh)"/>`;
 // bricks hint
 for(let r=0;r<9;r++)s+=`<path d="M${x0} ${EV+60+r*50}H${x0+HW}" stroke="#000" stroke-opacity=".06" stroke-width="3"/>`;
 const win=(x,y,w,h,cls)=>`<rect x="${x-10}" y="${y-10}" width="${w+20}" height="${h+20}" rx="6" fill="#f4efe6"/><rect class="${cls}" x="${x}" y="${y}" width="${w}" height="${h}" fill="${me?'#1c2244':'#ffcf73'}"/>${me?'':`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="url(#${u}wgl)"/>`}<path d="M${x+w/2} ${y}V${y+h}M${x} ${y+h/2}H${x+w}" stroke="#f4efe6" stroke-width="8"/><rect x="${x-18}" y="${y+h+6}" width="${w+36}" height="14" rx="4" fill="#fff"/>`;
 s+=win(x0+60,EV+70,110,120,'lkw'+(me?' lkwy':''))+win(x0+HW-170,EV+70,110,120,'lkw'+(me?' lkwy':''));
 // downstairs: big window left (yours holds your face) + door right
 s+=`<rect x="${x0+40}" y="${EV+260}" width="190" height="170" rx="6" fill="#f4efe6"/><rect class="lkw${me?' lkwy':''}" x="${x0+52}" y="${EV+272}" width="166" height="146" fill="${me?'#1c2244':'#ffcf73'}"/>${me?`<g class="lkyw" transform="translate(${x0+135} ${EV+372})"></g>`:`<rect x="${x0+52}" y="${EV+272}" width="166" height="146" fill="url(#${u}wgl)"/><g transform="translate(${x0+100} ${EV+410})"><path d="M0 0L-26 -70H26Z" fill="#1d6b3a"/><path d="M0 -20L-34 -96H34Z" transform="translate(0 -6) scale(.8)" fill="#238046"/><circle cy="-92" r="7" fill="#ffd23f"/></g>`}<path d="M${x0+135} ${EV+272}V${EV+418}" stroke="#f4efe6" stroke-width="8"/>`;
 s+=`<rect x="${x0+272}" y="${EV+250}" width="104" height="${GY-EV-250}" rx="50" fill="${DOOR[i]}"/><circle cx="${x0+356}" cy="${EV+350}" r="7" fill="#e9c46a"/><circle cx="${x0+324}" cy="${EV+300}" r="30" fill="none" stroke="#1f7a3e" stroke-width="16"/><circle cx="${x0+324}" cy="${EV+272}" r="6" fill="#e02b3c"/><circle cx="${x0+324}" cy="${EV+300}" r="${me?0:22}" fill="#ffcf73" opacity=".35"/>`;
 // snow on sills + step
 s+=`<rect x="${x0+260}" y="${GY-12}" width="128" height="18" rx="6" fill="#e9eef8"/>`;
 // bulbs
 const P=pts(cx);P.forEach(([x,y],j)=>{s+=bulb(x,y,BC[(j+i)%BC.length],me?'lky':'lkb',i*40+j,j/(P.length-1))});
 if(!me){// window lights + icicle string under the eave
  for(let j=0;j<10;j++)s+=bulb(x0+20+j*42,EV+34+Math.sin(j*1.3)*6,BC[(j*2+i)%6],'lkb',i*40+20+j)}
 else{for(let j=0;j<8;j++)s+=bulb(x0+272+(j<4?-14:118)+0,EV+262+(j%4)*58,BC[(j+3)%6],'lky',200+j,.6+j*.05);
  s+=`<g class="lkstar" transform="translate(${cx} ${PK-70})" opacity="0"><circle r="70" fill="#ffd23f" opacity=".3"/><path d="M0 -52L13 -16L52 -16L21 6L32 44L0 22L-32 44L-21 6L-52 -16L-13 -16Z" fill="#ffe066" stroke="#fff6c4" stroke-width="4"/></g>`}
 return s};
window.LKSTREET=(u,o={})=>{const d=o.day;let s=`<defs><linearGradient id="${u}sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${d?'#7fb8ea':'#0b1036'}"/><stop offset=".55" stop-color="${d?'#bfe0f5':'#2a2a74'}"/><stop offset="1" stop-color="${d?'#ffe2c6':'#6a3f8f'}"/></linearGradient>
 <linearGradient id="${u}wsh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="${d?.05:.35}"/><stop offset="1" stop-color="#000" stop-opacity="${d?.12:.5}"/></linearGradient>
 <radialGradient id="${u}wgl"><stop offset="0" stop-color="#fff6d8" stop-opacity=".7"/><stop offset="1" stop-color="#ff9a3c" stop-opacity=".1"/></radialGradient>
 <radialGradient id="${u}lmp"><stop offset="0" stop-color="#ffd98a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>
 <linearGradient id="${u}bm" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff8d6" stop-opacity=".75"/><stop offset="1" stop-color="#fff8d6" stop-opacity=".05"/></linearGradient>
 <radialGradient id="${u}sp"><stop offset="0" stop-color="#fffbe6" stop-opacity=".95"/><stop offset=".6" stop-color="#fff2b0" stop-opacity=".45"/><stop offset="1" stop-color="#fff2b0" stop-opacity="0"/></radialGradient></defs>
 <rect x="-1200" y="-1400" width="3500" height="3000" fill="url(#${u}sk)"/>`;
 if(d)s+=`<circle cx="200" cy="180" r="120" fill="#fff" opacity=".45"/><circle cx="200" cy="180" r="70" fill="#fffbe9"/>${[[-200,260],[640,140],[1180,300]].map(([x,y],i)=>`<g class="lkcl" data-i="${i}" transform="translate(${x} ${y})" opacity=".9"><ellipse rx="160" ry="42" fill="#fff"/><ellipse cx="-50" cy="-30" rx="80" ry="50" fill="#fff"/><ellipse cx="50" cy="-22" rx="70" ry="40" fill="#fff"/></g>`).join('')}`;
 else{s+=`<circle cx="860" cy="250" r="120" fill="#fff4c9" opacity=".12"/><path d="M820 200a70 70 0 1 0 90 96a56 56 0 1 1 -90 -96Z" fill="#fff4c9"/>`;for(let i=0;i<80;i++)s+=`<circle class="lkst" data-i="${i}" cx="${(-500+R(i)*2100)|0}" cy="${(-900+R(i+80)*1500)|0}" r="${(1.6+R(i+9)*2.6).toFixed(1)}" fill="#fff"/>`}
 // far skyline with a church spire and lit windows
 s+=`<path d="M-700 ${PK+40}h140v-120h90v80h120v-60h70v-140l40 -60l40 60v140h80v100h140v-90h110v120h150v-70h160v110h120v-150h90v150h180v-90h140v100h200V1300H-700Z" fill="${d?'#a7b9d6':'#1e1c52'}"/>`;
 for(let i=0;i<70;i++)s+=`<rect x="${(-680+R(i+200)*2300)|0}" y="${(PK+30+R(i+300)*160)|0}" width="10" height="14" fill="${d?'#8aa0c4':'#ffd98a'}" opacity="${d?.6:(.35+R(i)*.6).toFixed(2)}"/>`;
 // gardens + pavement + road
 s+=`<rect x="-1200" y="${GY-6}" width="3500" height="1400" fill="${d?'#f3f7ff':'#cfd7ee'}"/>`;
 for(let i=0;i<5;i++){const x0=HX[i]-HW/2;s+=house(i,u,d)+`<path d="M${x0} ${GY+150}h${HW}" stroke="${d?'#9d6a4a':'#5a3a3e'}" stroke-width="10"/>${[...Array(9)].map((_,j)=>`<rect x="${x0+8+j*47}" y="${GY+96}" width="14" height="64" rx="7" fill="${d?'#b07a55':'#6b4446'}"/>`).join('')}<ellipse cx="${x0+130}" cy="${GY+60}" rx="90" ry="26" fill="#fff" opacity=".8"/>`}
 s+=`<rect x="-1200" y="${GY+160}" width="3500" height="90" fill="${d?'#d9e0ee':'#9aa5c8'}"/><rect x="-1200" y="${GY+250}" width="3500" height="800" fill="${d?'#7d869c':'#2f3554'}"/>${[...Array(18)].map((_,j)=>`<rect x="${-900+j*170}" y="${GY+380}" width="90" height="14" fill="#fff" opacity=".7"/>`).join('')}`;
 // lamp posts
 [-90,1170].forEach(x=>{s+=`<circle cx="${x}" cy="${GY-200}" r="${d?0:190}" fill="url(#${u}lmp)"/><rect x="${x-8}" y="${GY-200}" width="16" height="420" fill="#20243e"/><path d="M${x-30} ${GY-200}h60l-12 -50h-36Z" fill="#20243e"/><rect x="${x-20}" y="${GY-244}" width="40" height="40" fill="${d?'#dfe6f2':'#ffe9a8'}"/><circle cx="${x}" cy="${GY-230}" r="26" fill="#1f7a3e"/>`});
 s+=`<g class="lksn">${[...Array(70)].map((_,i)=>`<circle data-i="${i}" r="${(3+R(i+500)*6).toFixed(1)}" fill="#fff" opacity="${(.5+R(i)*.5).toFixed(2)}"/>`).join('')}</g>`;
 return s};
// neighbour from behind; arm .lka pivots at the shoulder (0,-250); torch tip at local (0,-440) in the arm frame
const NB=[{c:'#2c6e9e',h:'#e83a4a',hair:'#3b2416',hat:1},{c:'#9e3d58',h:'#2a2a2a',hair:'#d9a441',hat:0},{c:'#3f7d4a',h:'#ffd23f',hair:'#5a3420',hat:1},{c:'#e08a2c',h:'#3a5bd9',hair:'#1b1a1a',hat:1,kid:1}];
window.LKNB=(i)=>{const n=NB[i%4],k=n.kid?.72:1;return `<g transform="scale(${k})"><ellipse cy="10" rx="120" ry="24" fill="#000" opacity=".22"/><rect x="-58" y="-60" width="40" height="80" rx="16" fill="#26283d"/><rect x="18" y="-60" width="40" height="80" rx="16" fill="#26283d"/><path d="M-96 -260Q-104 -150 -84 -50H84Q104 -150 96 -260Q0 -300 -96 -260Z" fill="${n.c}"/><path d="M-4 -270V-52" stroke="#000" stroke-opacity=".15" stroke-width="6"/>
 <g class="lkal" style="transform-origin:-80px -250px"><path d="M-80 -250Q-130 -170 -112 -100" stroke="${n.c}" stroke-width="40" fill="none" stroke-linecap="round"/><circle cx="-112" cy="-96" r="20" fill="#2a2a2a"/></g>
 <circle cx="0" cy="-330" r="74" fill="${n.hair}"/><path d="M-62 -262Q0 -240 62 -262" stroke="${n.h}" stroke-width="30" fill="none" stroke-linecap="round"/>${n.hat?`<path d="M-72 -340Q-70 -420 0 -424Q70 -420 72 -340Z" fill="${n.h}"/><rect x="-78" y="-356" width="156" height="30" rx="14" fill="#fff"/><circle cy="-436" r="26" fill="#fff"/>`:''}
 <g class="lka" style="transform-origin:80px -250px"><path d="M80 -250Q130 -330 112 -420" stroke="${n.c}" stroke-width="40" fill="none" stroke-linecap="round"/><circle cx="112" cy="-424" r="20" fill="#2a2a2a"/><g transform="translate(112 -440) rotate(-8)"><rect x="-14" y="-70" width="28" height="70" rx="6" fill="#3a3d55"/><rect x="-20" y="-86" width="40" height="22" rx="6" fill="#5c6080"/><ellipse class="lktl" cy="-88" rx="17" ry="6" fill="#fffbe0"/></g></g></g>`};
window.LKYOUW=()=>`<g transform="scale(.62)"><circle r="92" fill="#f2c7a5"/><path d="M-92 -10Q-96 -96 0 -100Q96 -96 92 -10Q60 -70 0 -66Q-60 -70 -92 -10Z" fill="#6a3a1e"/><g class="lkyf">${window.PJFACE('#4a2610','#f2c7a5')}</g><path d="M-110 60Q-80 150 0 160Q80 150 110 60Z" fill="#2e6b4f"/></g>`;
window.LKLADDER=()=>`<g><path d="M-60 0L-10 -560M60 0L80 -560" stroke="#b9c3d6" stroke-width="16" stroke-linecap="round"/>${[...Array(9)].map((_,j)=>`<path d="M${-56+j*5.6} ${-30-j*60}H${62+j*2}" stroke="#b9c3d6" stroke-width="12" stroke-linecap="round"/>`).join('')}</g>`;
window.LKYOUL=()=>`<g><path d="M-30 -10L-34 -150M30 -10L36 -150" stroke="#2a2f52" stroke-width="36" stroke-linecap="round"/><ellipse cx="-36" cy="0" rx="32" ry="16" fill="#3a2418"/><ellipse cx="36" cy="0" rx="32" ry="16" fill="#3a2418"/>
 <path d="M-74 -330Q-82 -230 -60 -140H64Q84 -230 74 -330Q0 -360 -74 -330Z" fill="#2e8b57"/><path d="M-70 -150H70" stroke="#1d5b39" stroke-width="10"/>
 <g class="lkyl" style="transform-origin:-66px -310px"><path d="M-66 -310Q-120 -260 -110 -190" stroke="#2e8b57" stroke-width="34" fill="none" stroke-linecap="round"/><circle cx="-110" cy="-186" r="18" fill="#f2c7a5"/></g>
 <g class="lkyr" style="transform-origin:66px -310px"><path d="M66 -310Q110 -380 96 -470" stroke="#2e8b57" stroke-width="34" fill="none" stroke-linecap="round"/><circle cx="96" cy="-474" r="18" fill="#f2c7a5"/><g transform="translate(96 -488)"><circle class="lkhb" r="18" fill="#ffd23f"/><circle r="34" fill="#ffd23f" opacity=".3"/></g></g>
 <g transform="translate(0 -420) scale(.56)"><circle r="92" fill="#f2c7a5"/><g class="lkyf">${window.PJFACE('#4a2610','#f2c7a5')}</g><path d="M-96 -24Q-92 -120 0 -124Q92 -120 96 -24Z" fill="#e02b3c"/><rect x="-104" y="-40" width="208" height="40" rx="18" fill="#fff"/><circle cy="-136" r="34" fill="#fff"/></g></g>`;
window.LKBAG=()=>`<g><path d="M-80 -170H80L92 0H-92Z" fill="#e02b3c"/><path d="M-40 -170Q-40 -230 0 -230Q40 -230 40 -170" stroke="#7a1420" stroke-width="10" fill="none"/><text y="-74" text-anchor="middle" style="font:900 38px 'Inter Display'" fill="#fff">LIGHTS</text><text y="-30" text-anchor="middle" style="font:700 46px Inter,var(--emoji)">💡</text></g>`;
window.LKDECK=()=>{let s=`<svg viewBox="0 0 1480 2320" width="1480" height="2320"><defs><linearGradient id="lkdk" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5a3a26"/><stop offset="1" stop-color="#2e1d14"/></linearGradient></defs><rect width="1480" height="2320" fill="url(#lkdk)"/>`;
 for(let i=0;i<14;i++)s+=`<rect x="0" y="${i*170}" width="1480" height="164" fill="#000" opacity="${(.04+R(i)*.1).toFixed(2)}"/><path d="M0 ${i*170+166}H1480" stroke="#1b110b" stroke-width="6"/>`;
 // coiled retro bulb string around the edges
 const P=[];for(let i=0;i<46;i++){const a=i/46*6.283;P.push([740+Math.cos(a)*(620+Math.sin(a*5)*40),1160+Math.sin(a)*(1030+Math.cos(a*4)*50)])}
 s+=`<path d="M${P.map(p=>p.map(v=>v.toFixed(0)).join(' ')).join('L')}Z" stroke="#163b22" stroke-width="8" fill="none"/>`;
 P.forEach(([x,y],i)=>{const c=BC[i%6];s+=`<g class="lkdb" data-i="${i}" transform="translate(${x.toFixed(0)} ${y.toFixed(0)}) rotate(${(i*37)%360})"><circle class="lkg" r="46" fill="${c}" opacity=".3"/><path d="M0 -8C16 4 18 30 0 40C-18 30 -16 4 0 -8Z" fill="${c}"/><rect x="-9" y="-22" width="18" height="16" rx="3" fill="#2a3324"/></g>`});
 s+=`<g transform="translate(1180 360) rotate(14)"><rect x="-150" y="-100" width="300" height="200" rx="10" fill="#e9dcc2"/><rect x="-150" y="-100" width="300" height="50" fill="#e02b3c"/><text x="0" y="-62" text-anchor="middle" style="font:900 34px 'Inter Display'" fill="#fff">OUTDOOR LIGHTS</text><text x="0" y="30" text-anchor="middle" style="font:800 30px Inter" fill="#3a2a20">200 bulbs · multicolour</text></g></svg>`;return s};
})();
