// FRAMEKIT (2026-12-23 18:00 FUN FACT 2 'You forgot Gran's family photo. So on Christmas morning, she unwraps... an empty frame.')
// GFROOM(u,{ok}) GRAN'S FRONT ROOM on Christmas morning: midnight-blue damask wallpaper with gold motifs, a snowy bay window (falling snow `.gfsn`),
//   a lit Christmas tree left (twinkling bulbs `.gfbl`), a mantel with cards + a carriage clock, torn wrapping paper on the rug, warm lamp glow. ok = sunnier.
// GFGRAN(o) Gran from the waist up (cloud of white curls, rosy cheeks, cherry cardigan, holly brooch), `.gfG` PJFACE moods; `o.photo` = the frame holds
//   the family photo, otherwise she holds the EMPTY gilt frame up around her own face (`.gfFr`).
// GFYOU() YOU (dark wavy hair, teal hoodie, gold stud) from the chest up holding a crumpled gift tag, `.gfY` PJFACE moods, sweat `.gfsw`.
// GFFRAME(w,h,inner) an ornate gilt picture frame (corner scrolls, inner bevel), `inner` = svg drawn inside (or empty).
// GFPHOTO(w,h) the family photo: four smiling people + a dog in front of a tree (simple, readable at small size).
// LVWALL(u) ARCHIVE / 1911: a sepia gallery wall (red damask, gilt frames of landscapes left/right), FOUR IRON HOOKS on a pale empty rectangle `.lvhk`,
//   velvet rope + brass stanchions, a queue of hat-wearing silhouettes that shuffles `.lvq`, an archive index card `.lvcard`, a running hours counter `.lvcnt`.
// Reuse: any 'empty frame / missing thing / gallery / museum / photo present / print it' story.
(function(){const K='#1d1a24',ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const R=i=>{const x=Math.sin(i*91.7+3.1)*43758.5453;return x-Math.floor(x)};
window.GFFRAME=(w,h,inner='')=>{const g='#d9a437',d='#9a6a17',l='#f7d77a';let s=`<rect x="${-w/2-17}" y="${-h/2-17}" width="${w+34}" height="${h+34}" fill="none" stroke="${d}" stroke-width="34"/>
 <rect x="${-w/2-17}" y="${-h/2-17}" width="${w+34}" height="${h+34}" fill="none" stroke="${g}" stroke-width="22"/><rect x="${-w/2-4}" y="${-h/2-4}" width="${w+8}" height="${h+8}" fill="none" stroke="${d}" stroke-width="8"/>
 <rect x="${-w/2-26}" y="${-h/2-30}" width="${w+52}" height="8" fill="${l}" opacity=".8"/>`;
 [[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>{s+=`<g transform="translate(${a*(w/2+20)} ${b*(h/2+20)})"><circle r="22" fill="${l}"/><circle r="12" fill="${d}"/><path d="M${-a*10} ${-b*30}Q${a*26} ${-b*20} ${a*30} ${b*8}" stroke="${l}" stroke-width="7" fill="none"/></g>`});
 s+=`<g>${inner}</g><rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" fill="none" stroke="#6a4610" stroke-width="5"/>`;return s};
window.GFPHOTO=(w,h)=>{const P=(x,y,sk,hc,top,sc=1)=>`<g transform="translate(${x} ${y}) scale(${sc})"><path d="M-40 70Q-40 30 0 28Q40 30 40 70Z" fill="${top}"/><circle r="30" fill="${sk}"/><path d="M-31 -4Q-30 -36 0 -36Q30 -36 31 -4Q18 -20 0 -18Q-18 -20 -31 -4Z" fill="${hc}"/><circle cx="-10" cy="0" r="4" fill="${K}"/><circle cx="10" cy="0" r="4" fill="${K}"/><path d="M-11 11Q0 21 11 11" stroke="${K}" stroke-width="4" fill="none" stroke-linecap="round"/></g>`;
 return `<rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" fill="#f4d9a8"/><rect x="${-w/2}" y="${h/2-h*.32}" width="${w}" height="${h*.32}" fill="#c9734a"/>
 <path d="M${w*.28} ${-h*.42}L${w*.44} ${h*.12}H${w*.12}Z" fill="#2f7d4f"/><circle cx="${w*.28}" cy="${-h*.42}" r="9" fill="#ffd34d"/>
 ${P(-w*.30,-h*.02,'#f3c9a4','#f4f4f8','#c2233a')}${P(-w*.08,-h*.08,'#8a5a3c','#2a1a10','#2a8a8a')}${P(w*.14,-h*.02,'#f1c7a8','#7a3a1a','#e8a23a')}${P(-w*.18,h*.16,'#f3c9a4','#c9642a','#4a6fd8',.78)}
 <g transform="translate(${w*.08} ${h*.24})"><ellipse rx="34" ry="20" fill="#c8a070"/><circle cx="28" cy="-14" r="15" fill="#c8a070"/><circle cx="32" cy="-16" r="3" fill="${K}"/></g>
 <rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" fill="url(#gfgl)" opacity=".25"/>`};
window.GFROOM=(u,o={})=>{const ok=o.ok,wall=ok?'#24407a':'#1b2c5c';
 let s=`<defs><linearGradient id="${u}sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${ok?'#9fd2f5':'#b9c9e6'}"/><stop offset="1" stop-color="#eef4fb"/></linearGradient>
 <radialGradient id="${u}lg"><stop offset="0" stop-color="#ffd890" stop-opacity="${ok?.4:.55}"/><stop offset="1" stop-color="#ffd890" stop-opacity="0"/></radialGradient>
 <pattern id="${u}dm" width="120" height="150" patternUnits="userSpaceOnUse"><rect width="120" height="150" fill="${wall}"/><path d="M60 20Q84 50 60 75Q36 50 60 20ZM60 75Q90 100 60 130Q30 100 60 75Z" fill="#c9a24a" opacity=".22"/><circle cx="0" cy="75" r="8" fill="#c9a24a" opacity=".2"/><circle cx="120" cy="75" r="8" fill="#c9a24a" opacity=".2"/></pattern>
 <linearGradient id="gfgl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>
 <rect width="1080" height="1920" fill="url(#${u}dm)"/><rect x="0" y="1080" width="1080" height="24" fill="#c9a24a" opacity=".7"/><rect x="0" y="1104" width="1080" height="400" fill="#132048"/>`;
 // bay window centre-right
 s+=`<rect x="560" y="300" width="420" height="560" rx="200" ry="40" fill="url(#${u}sk)"/>`;
 s+=`<path d="M560 760Q680 700 770 740Q860 700 980 750V860H560Z" fill="#fff"/><g fill="#7a8aa8"><path d="M620 760L660 700L700 760Z"/><path d="M860 750L900 680L940 750Z"/></g>`;
 for(let i=0;i<26;i++)s+=`<circle class="gfsn" data-i="${i}" cx="${575+R(i)*390}" cy="${320+R(i+40)*520}" r="${3+R(i+7)*4}" fill="#fff"/>`;
 s+=`<rect x="560" y="300" width="420" height="560" rx="200" ry="40" fill="none" stroke="#f1e8d6" stroke-width="22"/><path d="M770 300V860M560 560H980" stroke="#f1e8d6" stroke-width="14"/><rect x="545" y="860" width="450" height="30" rx="8" fill="#f1e8d6"/>
 <path d="M530 280Q570 560 538 900H590Q616 560 588 280Z" fill="#8c1d3a"/><path d="M1010 280Q970 560 1002 900H950Q924 560 952 280Z" fill="#8c1d3a"/><rect x="510" y="266" width="520" height="20" rx="10" fill="#c9a24a"/>`;
 // tree left
 s+=`<g transform="translate(170 1110)"><rect x="-22" y="-60" width="44" height="70" fill="#6a3a1a"/>`;
 [[0,-560,90],[0,-450,140],[0,-320,190],[0,-180,240]].forEach(([x,y,w],i)=>{s+=`<path d="M${x} ${y-80}L${x+w} ${y+120}H${x-w}Z" fill="${i%2?'#1f6b43':'#237a4c'}"/>`});
 for(let i=0;i<22;i++){const y=-600+R(i+5)*600,w=40+(y+600)/600*190;s+=`<circle class="gfbl" data-i="${i}" cx="${(R(i+11)-.5)*w*1.5}" cy="${y}" r="11" fill="${['#ffd34d','#ff5a6a','#5ad1ff','#fff'][i%4]}"/>`}
 s+=`<path d="M0 -690L14 -654L52 -652L22 -628L32 -592L0 -614L-32 -592L-22 -628L-52 -652L-14 -654Z" fill="#ffd34d"/></g>`;
 // presents + paper under tree
 s+=`<g transform="translate(250 1150)"><rect x="-90" y="-70" width="120" height="90" fill="#e5432d"/><rect x="-36" y="-70" width="14" height="90" fill="#ffd34d"/><rect x="40" y="-40" width="90" height="60" fill="#2aa6a0"/><rect x="78" y="-40" width="12" height="60" fill="#fff"/></g>`;
 // lamp glow + lamp
 s+=`<ellipse cx="460" cy="560" rx="330" ry="300" fill="url(#${u}lg)"/><g transform="translate(470 560)"><path d="M-70 -90H70L100 0H-100Z" fill="#e8b45a"/><rect x="-6" y="0" width="12" height="520" fill="#5a3a22"/></g>`;
 // rug + torn paper
 s+=`<ellipse cx="560" cy="1700" rx="620" ry="240" fill="#8c1d3a"/><ellipse cx="560" cy="1700" rx="560" ry="200" fill="none" stroke="#c9a24a" stroke-width="10" stroke-dasharray="26 18"/>
 <path d="M150 1560L260 1520L300 1600L210 1640Z" fill="#e5432d"/><path d="M820 1580L940 1550L960 1640L850 1660Z" fill="#2aa6a0"/>`;
 return s};
window.GFGRAN=(o={})=>{const sk='#f3c3a6',ph=o.photo;
 let s=`<path d="M-200 360V160Q-190 50 -70 30H70Q190 50 200 160V360Z" fill="#c2233a"/><path d="M-70 30L0 140L70 30" fill="#f4ece0"/>
 <g transform="translate(-80 110)"><circle r="18" fill="#2f8a4f"/><circle cx="14" cy="-6" r="9" fill="#e5432d"/><circle cx="20" cy="8" r="9" fill="#e5432d"/></g>
 <rect x="-30" y="-10" width="60" height="50" fill="${sk}"/>`;
 for(let i=0;i<14;i++){const a=Math.PI*(1.05+i/13*.9);s+=`<circle cx="${Math.cos(a)*100}" cy="${-100+Math.sin(a)*92}" r="${42+R(i)*12}" fill="#f6f4fb"/>`}
 s+=`<circle cx="0" cy="-90" r="88" fill="${sk}"/><circle cx="-92" cy="-80" r="40" fill="#f6f4fb"/><circle cx="92" cy="-80" r="40" fill="#f6f4fb"/>
 <ellipse cx="-50" cy="-60" rx="20" ry="12" fill="#ff8a8a" opacity=".55"/><ellipse cx="50" cy="-60" rx="20" ry="12" fill="#ff8a8a" opacity=".55"/>
 <g class="gfG" transform="translate(0 -90) scale(.86)">${window.PJFACE('#c9c4d6',sk,'#b0304a')}</g>`;
 if(ph)s+=`<g class="gfFr" transform="translate(170 120) rotate(6)">${GFFRAME(250,200,GFPHOTO(250,200))}</g>
  <circle cx="60" cy="190" r="30" fill="${sk}"/><circle cx="282" cy="190" r="30" fill="${sk}"/>`;
 else s+=`<g class="gfFr" transform="translate(0 -84) rotate(-3)">${GFFRAME(260,300,'')}</g><circle cx="-160" cy="20" r="30" fill="${sk}"/><circle cx="160" cy="20" r="30" fill="${sk}"/>
  <path d="M-180 150Q-200 80 -166 30" stroke="#c2233a" stroke-width="54" fill="none" stroke-linecap="round"/><path d="M180 150Q200 80 166 30" stroke="#c2233a" stroke-width="54" fill="none" stroke-linecap="round"/>`;
 return s};
window.GFYOU=()=>{const sk='#d9a07a';return `<path d="M-170 300V140Q-160 40 -60 24H60Q160 40 170 140V300Z" fill="#1f8a8c"/><path d="M-60 24Q0 90 60 24" fill="none" stroke="#156a6c" stroke-width="16"/><path d="M-20 70V180M20 70V180" stroke="#f1e8d6" stroke-width="6"/>
 <rect x="-28" y="-14" width="56" height="44" fill="${sk}"/>
 <path d="M-100 -80Q-120 -200 0 -196Q120 -200 100 -80Q118 20 92 60L80 -60Q0 -130 -80 -60L-92 60Q-118 20 -100 -80Z" fill="#2a1712"/>
 <circle cx="0" cy="-84" r="84" fill="${sk}"/><circle cx="-84" cy="-70" r="7" fill="#ffd34d"/>
 <path d="M-86 -110Q-60 -190 20 -176Q86 -160 90 -100Q40 -150 -10 -132Q-50 -140 -86 -110Z" fill="#2a1712"/>
 <g class="gfY" transform="translate(0 -84) scale(.84)">${window.PJFACE('#2a1712',sk,'#8a3a2a')}</g>
 <g class="gfsw"><path d="M70 -150Q82 -128 70 -116Q58 -128 70 -150Z" fill="#9fdcff"/></g>
 <g transform="translate(-150 210) rotate(-12)"><path d="M-40 -26H40L60 0L40 26H-40Z" fill="#fffaf0" stroke="#c9a24a" stroke-width="4"/><circle cx="44" cy="0" r="6" fill="#c9a24a"/><text x="-4" y="9" text-anchor="middle" style="font:700 22px 'Comic Relief',cursive" fill="#c2233a">Gran x</text></g>
 <circle cx="-150" cy="236" r="28" fill="${sk}"/>`};
window.LVWALL=u=>{let s=`<defs><pattern id="${u}dk" width="110" height="140" patternUnits="userSpaceOnUse"><rect width="110" height="140" fill="#6e2a24"/><path d="M55 16Q78 46 55 70Q32 46 55 16ZM55 70Q82 96 55 124Q28 96 55 70Z" fill="#a8463a" opacity=".5"/></pattern>
 <radialGradient id="${u}vg" cx=".5" cy=".42" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#1a0c06" stop-opacity=".75"/></radialGradient></defs>
 <rect width="1080" height="1920" fill="url(#${u}dk)"/><rect x="0" y="1260" width="1080" height="660" fill="#4a2c1a"/>`;
 for(let i=0;i<10;i++)s+=`<path d="M${i*120-60} 1260L${i*170-300} 1920" stroke="#3a2012" stroke-width="5"/>`;
 s+=`<rect x="0" y="1240" width="1080" height="26" fill="#c9a24a" opacity=".7"/>`;
 const pic=(x,y,w,h,c1,c2)=>`<g transform="translate(${x} ${y})">${GFFRAME(w,h,`<rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" fill="${c1}"/><path d="M${-w/2} ${h*.15}Q0 ${-h*.1} ${w/2} ${h*.2}V${h/2}H${-w/2}Z" fill="${c2}"/>`)}</g>`;
 s+=pic(70,700,200,280,'#b8c7a0','#6a7a4a')+pic(1010,720,200,260,'#d8c090','#8a6a3a');
 // the empty patch + hooks
 s+=`<rect x="370" y="460" width="340" height="470" fill="#a8574a" opacity=".55"/><rect x="370" y="460" width="340" height="470" fill="none" stroke="#c87a6a" stroke-width="4" stroke-dasharray="14 10"/>`;
 [[410,470],[670,470],[410,920],[670,920]].forEach(([x,y],i)=>{s+=`<g class="lvhk" data-i="${i}" transform="translate(${x} ${y})"><circle r="11" fill="#2a2420"/><path d="M0 0V26Q0 40 -12 36" stroke="#2a2420" stroke-width="8" fill="none" stroke-linecap="round"/></g>`});
 
 // stanchions + rope
 s+=`<path d="M200 1150Q370 1230 540 1150Q710 1230 880 1150" stroke="#9a1f2a" stroke-width="22" fill="none"/>`;
 [200,540,880].forEach(x=>s+=`<g transform="translate(${x} 1150)"><rect x="-9" y="0" width="18" height="160" fill="#d9a437"/><circle r="20" fill="#f7d77a"/><ellipse cy="165" rx="46" ry="14" fill="#d9a437"/></g>`);
 // queue of silhouettes
 s+=`<g class="lvq">`;for(let i=0;i<9;i++){const x=-60+i*150,sc=.9+R(i)*.25,hat=i%3;s+=`<g class="lvp" data-i="${i}" transform="translate(${x} 1560) scale(${sc})"><path d="M-70 300V120Q-66 40 0 34Q66 40 70 120V300Z" fill="#20140e"/><circle cy="-10" r="44" fill="#20140e"/>${hat==0?'<path d="M-70 -30H70V-40H40V-90H-40V-40H-70Z" fill="#140c08"/>':hat==1?'<ellipse cy="-46" rx="80" ry="14" fill="#140c08"/><path d="M-46 -46Q-40 -96 0 -98Q40 -96 46 -46Z" fill="#140c08"/>':'<path d="M-50 -30Q-40 -80 0 -80Q40 -80 50 -30Z" fill="#140c08"/>'}</g>`}s+=`</g>`;
 s+=`<rect width="1080" height="1920" fill="url(#${u}vg)"/><rect width="1080" height="1920" fill="#c88a40" opacity=".12" style="mix-blend-mode:multiply"/>`;
 return s};
})();
