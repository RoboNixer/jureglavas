// PONYKIT (2026-12-27 10:00 FUN FACT 'Horses remember a lesson for ten years. You forgot to book one... so now you're the horse.'):
// PNROOM(u,{ok}) = A FOREST-GREEN LIVING ROOM ON A SNOWY EVENING AFTER CHRISTMAS (world 1080x1920): green striped wallpaper with a gold picture rail,
//   sash window x 610..900 y 380..880 onto a snowy street (navy sky, moon, lit houses, falling snow .pnsn), red curtains (.pncu sway), a Christmas tree on the left
//   (blinking bulbs .pnl, swaying star .pnst), a framed ROSETTE picture, a mustard sofa on the right with a CUSHION-SHAPED GAP (the cushion is your saddle),
//   floor lamp glow, oak floorboards from y 1250, a burgundy rug, the open RIDING BOOTS gift box with tissue paper; `ok`:1 = the cushion is back on the sofa.
// PNDAD(o) = YOU on all fours as the pony, side view facing left (navy reindeer jumper, ginger hair + stubble, glasses, CARDBOARD HORSE EARS on a headband,
//   a wool MANE taped on (.pnmn), a sofa cushion strapped on as a saddle, a red scarf as reins). Origin = floor under the middle; head .vhd (PJFACE moods) at -250,-400.
//   Limbs .pnfa/.pnba (front/back) for the trot.
// PNAVA(o) = Ava (7, brown skin, two black braids with yellow bobbles, black velvet RIDING HELMET with a peak, red jacket, cream jodhpurs, new black RIDING BOOTS);
//   origin = her seat (hips), head .vhd at 0,-330. o.reins = arms forward holding reins (to -200,-40), o.wave = right arm up waving.
// PNHORSE(o) = a chestnut horse, side view facing left (white blaze, dark mane .pnhm, swishing tail .pnht, nodding head .pnhh, green tartan winter rug,
//   breath puffs .pnbr); origin = ground under the middle, back at y -420. o.pony = smaller/rounder, o.rug:0 = no rug.
// PNFIELD(u,{ok}) = A FROSTY PADDOCK AT SUNRISE: peach-gold sky, low sun with rays (.pnry), three layers of hills, bare trees, a red STABLES barn with a
//   weathervane, white post-and-rail fence + gate across y 1080..1250, frosty grass with glints (.pnfg), drifting mist (.pnmi), crows (.pncr) flying across.
// Shared by reel.html kinds `ponyroom` + `paddock`.
(function(){const K='#1b1a3a',ln=(d,c,w,x='')=>`<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
 const R=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
 const star=(x,y,r,c)=>`<path d="M${x} ${y-r}L${x+r*.3} ${y-r*.3}L${x+r} ${y-r*.3}L${x+r*.45} ${y+r*.15}L${x+r*.65} ${y+r}L${x} ${y+r*.5}L${x-r*.65} ${y+r}L${x-r*.45} ${y+r*.15}L${x-r} ${y-r*.3}L${x-r*.3} ${y-r*.3}Z" fill="${c}"/>`;
 window.PNROOM=(u,o={})=>{const ok=o.ok;
  const stripes=[...Array(24)].map((_,i)=>`<rect x="${i*46}" y="0" width="23" height="1260" fill="#1d4a39"/>`).join('');
  const win=`<g><rect x="600" y="370" width="310" height="530" rx="8" fill="#f1e6cf"/><rect x="618" y="388" width="274" height="494" fill="url(#${u}sky)"/>
   <circle cx="820" cy="450" r="30" fill="#fff6d8" opacity=".95"/><circle cx="820" cy="450" r="60" fill="#fff6d8" opacity=".15"/>
   ${[[618,690,90,190],[700,650,100,230],[790,700,102,180]].map(([x,y,w,h],i)=>`<path d="M${x} ${y}L${x+w/2} ${y-50}L${x+w} ${y}V${y+h}H${x}Z" fill="${['#3a3f6a','#2d3360','#41477a'][i]}"/><path d="M${x-4} ${y+2}L${x+w/2} ${y-54}L${x+w+4} ${y+2}L${x+w/2} ${y-38}Z" fill="#eef4ff"/>${[0,1].map(k=>`<rect class="pnw" data-i="${i*2+k}" x="${x+14+k*(w/2)}" y="${y+40}" width="${w/2-28}" height="42" fill="#ffd27a"/>`).join('')}`).join('')}
   <rect x="618" y="830" width="274" height="52" fill="#eef4ff"/><g class="pnsn">${[...Array(26)].map((_,i)=>`<circle data-i="${i}" cx="0" cy="0" r="${2+R(i)*3}" fill="#fff"/>`).join('')}</g>
   <rect x="750" y="388" width="10" height="494" fill="#f1e6cf"/><rect x="618" y="630" width="274" height="10" fill="#f1e6cf"/><rect x="590" y="890" width="330" height="26" rx="6" fill="#e6d8bc"/>
   <g class="pncu" style="transform-origin:600px 360px"><path d="M560 350H640Q630 620 650 900H560Z" fill="#b8282e"/><path d="M584 350V900" stroke="#8e1a22" stroke-width="8"/></g>
   <g class="pncu" style="transform-origin:910px 360px"><path d="M870 350H950V900H860Q880 620 870 350Z" fill="#b8282e"/><path d="M926 350V900" stroke="#8e1a22" stroke-width="8"/></g><rect x="540" y="338" width="430" height="20" rx="10" fill="#c9a24a"/></g>`;
  const tree=`<g transform="translate(250 1250)"><rect x="-20" y="-80" width="40" height="80" fill="#6b4226"/><rect x="-70" y="-70" width="140" height="70" rx="10" fill="#b8282e"/>
   ${[[0,-700,90],[0,-560,150],[0,-410,210],[0,-250,250]].map(([x,y,w],i)=>`<path d="M${x} ${y-110}L${x+w} ${y+60}Q${x} ${y+90} ${x-w} ${y+60}Z" fill="${['#2f7a3a','#2a6e34','#25632f','#1f582a'][i]}"/>`).join('')}
   ${[...Array(18)].map((_,i)=>{const yy=-700+((i*37)%640),w=40+(yy+800)*.26;return `<circle class="pnl" data-i="${i}" cx="${((R(i+5)*2-1)*w*.8).toFixed(0)}" cy="${yy+40}" r="13" fill="${['#ffd23f','#ff5a5a','#6ec6ff','#ff9ad8'][i%4]}"/>`}).join('')}
   <g class="pnst" style="transform-origin:0 -820px">${star(0,-820,46,'#ffd23f')}</g></g>`;
  const frame=`<g transform="translate(430 520)"><rect x="-80" y="-100" width="160" height="200" rx="6" fill="#c9a24a"/><rect x="-64" y="-84" width="128" height="168" fill="#f4ecd6"/><circle cy="-14" r="38" fill="#2f6be0"/><circle cy="-14" r="24" fill="#ffd23f"/><path d="M-20 16L-30 70L-6 56L0 76L6 56L30 70L20 16Z" fill="#2f6be0"/><text y="-6" text-anchor="middle" font-family="Anton" font-size="22" fill="#2f6be0">1st</text></g>`;
  const sofa=`<g transform="translate(790 1250)"><rect x="-220" y="-330" width="440" height="200" rx="40" fill="#d49a2a"/><rect x="-250" y="-200" width="80" height="200" rx="34" fill="#c08a22"/><rect x="170" y="-200" width="80" height="200" rx="34" fill="#c08a22"/><rect x="-200" y="-150" width="400" height="120" rx="24" fill="#e0aa38"/>
   <rect x="-190" y="-290" width="120" height="150" rx="26" fill="#2f6be0"/><path d="M-190 -230H-70" stroke="#ffd23f" stroke-width="10"/>${ok?`<rect x="-50" y="-290" width="130" height="150" rx="26" fill="#b8282e"/><circle cx="15" cy="-215" r="16" fill="#ffd23f"/>`:`<path d="M-50 -170Q15 -150 80 -170" stroke="#a87418" stroke-width="8" fill="none"/>`}<rect x="96" y="-290" width="96" height="150" rx="26" fill="#2f9a6e"/><rect x="-210" y="-30" width="20" height="30" fill="#5a3a1a"/><rect x="190" y="-30" width="20" height="30" fill="#5a3a1a"/></g>`;
  const lamp=`<g transform="translate(990 1250)"><circle cx="0" cy="-560" r="200" fill="#ffd98a" opacity=".16"/><path d="M-60 -640H60L80 -540H-80Z" fill="#f4dcb0"/>${ln('M0 -540V0','#3a2a1a',10)}<ellipse cx="0" cy="-4" rx="50" ry="10" fill="#3a2a1a"/></g>`;
  const box=`<g transform="translate(470 1330) scale(.9)"><path d="M-110 0V-90H110V0Z" fill="#fff4e0"/><path d="M-110 -90L-150 -140H70L110 -90Z" fill="#ffe0ec"/><path d="M-60 -96Q-30 -150 0 -110Q30 -160 50 -100Z" fill="#fdfdfd"/>${ln('M-110 -46H110','#b8282e',12)}<text y="-18" text-anchor="middle" font-family="Inter" font-weight="900" font-size="22" fill="#b8282e">RIDING BOOTS</text></g>`;
  return `<defs><linearGradient id="${u}sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14183a"/><stop offset="1" stop-color="#3a3f7a"/></linearGradient><radialGradient id="${u}gl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffcf7a" stop-opacity=".35"/><stop offset="1" stop-color="#ffcf7a" stop-opacity="0"/></radialGradient></defs>
   <rect width="1080" height="1920" fill="#245a46"/>${stripes}<rect x="0" y="300" width="1080" height="14" fill="#c9a24a"/><rect x="0" y="1120" width="1080" height="130" fill="#1a3f31"/><rect x="0" y="1112" width="1080" height="12" fill="#c9a24a"/>
   ${win}${frame}<ellipse cx="540" cy="900" rx="560" ry="420" fill="url(#${u}gl)"/>${lamp}${sofa}${tree}
   <rect x="0" y="1250" width="1080" height="670" fill="#8a5a32"/>${[...Array(9)].map((_,i)=>`<path d="M0 ${1270+i**1.4*0+i*80}H1080" stroke="#6e4422" stroke-width="5"/>`).join('')}${[...Array(14)].map((_,i)=>`<path d="M${(i*173)%1080} ${1270+(i%8)*80}v80" stroke="#6e4422" stroke-width="4"/>`).join('')}
   <ellipse cx="560" cy="1480" rx="470" ry="120" fill="#7a1f2c"/><ellipse cx="560" cy="1480" rx="420" ry="96" fill="none" stroke="#c9a24a" stroke-width="8" stroke-dasharray="20 14"/>${box}`};
 window.PNDAD=(o={})=>{const sk='#f2c4a0',J='#1f2f6a',hd=`<g class="vhd" transform="translate(-250 -400)"><g transform="scale(.82)">
    <g class="pnear"><path d="M-70 -70L-96 -190L-20 -100Z" fill="#c8945a"/><path d="M-66 -92L-80 -160L-40 -104Z" fill="#f0c8a0"/><path d="M70 -70L96 -190L20 -100Z" fill="#c8945a"/><path d="M66 -92L80 -160L40 -104Z" fill="#f0c8a0"/></g>
    <circle cx="-84" cy="6" r="17" fill="#e0a888"/><circle cx="84" cy="6" r="17" fill="#e0a888"/><path d="M-82 -14Q-84 -96 0 -98Q84 -96 82 -14Q84 86 0 92Q-84 86 -82 -14Z" fill="${sk}"/>
    <path d="M-86 -6Q-96 -104 0 -110Q96 -104 86 -6Q70 -60 0 -66Q-70 -60 -86 -6Z" fill="#b8642a"/><path d="M-90 -64Q0 -96 90 -64" stroke="#8a5a2a" stroke-width="12" fill="none"/>
    ${window.PJFACE?PJFACE('#9a4a1a',sk,'#8a3a2a'):''}<g fill="none" stroke="#2a2a3a" stroke-width="6"><circle cx="-34" cy="-6" r="30"/><circle cx="34" cy="-6" r="30"/><path d="M-4 -6H4"/></g>
    <path d="M-70 40Q-60 96 0 100Q60 96 70 40Q50 74 0 76Q-50 74 -70 40Z" fill="#b8642a" opacity=".5"/></g></g>`;
  const limb=(c,x0,y0,x1,y1,x2,y2,col,w,foot)=>`<g class="${c}" style="transform-origin:${x0}px ${y0}px">${ln(`M${x0} ${y0}L${x1} ${y1}L${x2} ${y2}`,col,w)}${foot}</g>`;
  const hand=(x,y)=>`<ellipse cx="${x}" cy="${y-6}" rx="34" ry="20" fill="${sk}"/>`,shoe=(x,y)=>`<path d="M${x-10} ${y-36}Q${x+70} ${y-40} ${x+76} ${y}H${x-16}Z" fill="#2a2a2a"/>`;
  return `<g><ellipse cx="20" cy="4" rx="330" ry="24" fill="#000" opacity=".22"/>
   ${limb('pnba2',150,-250,170,-10,300,-10,'#2c3a5a',64,shoe(300,0))}${limb('pnfa2',-150,-290,-150,-140,-130,-20,J,56,hand(-130,0))}
   <path d="M-190 -340Q-200 -220 -120 -210L170 -200Q220 -230 210 -300Q190 -360 90 -360L-120 -370Q-180 -370 -190 -340Z" fill="${J}"/>
   ${[[-120,-300],[-30,-290],[60,-290],[140,-280]].map(([x,y])=>`<path d="M${x-22} ${y}l22 -26l22 26l-22 26Z" fill="#e8f0ff" opacity=".9"/>`).join('')}<path d="M-180 -250H200" stroke="#b8282e" stroke-width="18"/>
   ${limb('pnba',150,-250,190,-10,320,-10,'#34466e',64,shoe(320,0))}${limb('pnfa',-170,-290,-190,-140,-180,-20,J,56,hand(-180,0))}
   <g class="pnsad"><rect x="-90" y="-420" width="200" height="80" rx="30" fill="#b8282e"/><circle cx="10" cy="-380" r="16" fill="#ffd23f"/>${ln('M-40 -350L-30 -230M60 -350L70 -230','#5a3a1a',12)}</g>
   <g class="pnmn">${[...Array(7)].map((_,i)=>`<path d="M${-150+i*14} -370Q${-170+i*14} -330 ${-160+i*14} -300" stroke="#7a3a14" stroke-width="12" fill="none" stroke-linecap="round"/>`).join('')}</g>
   ${ln('M-170 -330L-235 -385','#1f2f6a',70)}${hd}<path d="M-210 -350Q-250 -330 -270 -300" stroke="#e02b3c" stroke-width="22" fill="none" stroke-linecap="round"/></g>`};
 window.PNAVA=(o={})=>{const sk='#8a5536',hd=`<g class="vhd" transform="translate(0 -330)"><g transform="scale(.72)">
    <g class="pnbd"><path d="M-80 0Q-120 80 -100 170" stroke="#16110e" stroke-width="30" fill="none" stroke-linecap="round"/><circle cx="-100" cy="176" r="20" fill="#ffd23f"/><path d="M80 0Q120 80 100 170" stroke="#16110e" stroke-width="30" fill="none" stroke-linecap="round"/><circle cx="100" cy="176" r="20" fill="#ffd23f"/></g>
    <circle cx="-82" cy="8" r="16" fill="#7a4a2e"/><circle cx="82" cy="8" r="16" fill="#7a4a2e"/><path d="M-80 -10Q-82 -90 0 -92Q82 -90 80 -10Q82 82 0 88Q-82 82 -80 -10Z" fill="${sk}"/>
    ${window.PJFACE?PJFACE('#16110e',sk,'#6f1f1a'):''}<path d="M-96 -20Q-100 -140 0 -142Q100 -140 96 -20Q60 -50 0 -52Q-60 -50 -96 -20Z" fill="#1a1a22"/><path d="M-60 -40Q0 -70 110 -30Q90 -10 40 -24Q0 -30 -60 -40Z" fill="#26262e"/><circle cy="-140" r="12" fill="#26262e"/>${ln('M-78 -20Q-70 60 -40 80M78 -20Q70 60 40 80','#26262e',6)}</g></g>`;
  const armR=o.wave?`<g class="pnwv" style="transform-origin:46px -230px">${ln('M46 -230Q110 -300 100 -390','#d8282e',34)}<circle cx="100" cy="-400" r="20" fill="${sk}"/></g>`:ln('M46 -230Q-40 -160 -170 -120','#d8282e',34)+`<circle cx="-176" cy="-118" r="19" fill="${sk}"/>`;
  return `<g>${ln('M-30 -10Q-70 60 -60 170','#f0e4c8',40)}<path d="M-86 150H-30L-20 230Q-60 240 -110 230Z" fill="#1a1a1a"/><path d="M-104 226H-10" stroke="#3a3a3a" stroke-width="8"/>
   <path d="M-60 -10Q-70 -200 -10 -250H40Q90 -200 70 -10Q0 20 -60 -10Z" fill="#d8282e"/><path d="M-6 -240V-20" stroke="#a81a20" stroke-width="5"/>${[-200,-150,-100].map(y=>`<circle cx="6" cy="${y}" r="6" fill="#ffd23f"/>`).join('')}
   ${ln('M-40 -230Q-110 -170 -170 -120','#c8222a',34)}<circle cx="-176" cy="-118" r="19" fill="${sk}"/>${armR}${hd}</g>`};
 window.PNHORSE=(o={})=>{const c='#9a5a2e',d='#6a3a1a',s=o.pony?.86:1;const leg=(x,cl)=>`<g class="${cl}" style="transform-origin:${x}px -300px">${ln(`M${x} -300L${x+4} -150L${x} -30`,c,34)}<path d="M${x-22} -30H${x+22}L${x+26} 0H${x-26}Z" fill="#2a1a10"/><path d="M${x-18} -50H${x+18}" stroke="#f4ead6" stroke-width="16"/></g>`;
  return `<g transform="scale(${s})"><ellipse cx="0" cy="4" rx="300" ry="22" fill="#000" opacity=".22"/>${leg(-150,'pnl2')}${leg(170,'pnl4')}
   <g class="pnht" style="transform-origin:230px -400px"><path d="M230 -400Q330 -360 300 -160Q280 -240 250 -260Q240 -320 220 -380Z" fill="${d}"/></g>
   <ellipse cx="20" cy="-360" rx="250" ry="110" fill="${c}"/>${o.rug===0?'':`<path d="M-120 -440Q30 -480 200 -440L210 -300Q40 -270 -110 -300Z" fill="#2a7a4a"/>${[...Array(5)].map((_,i)=>`<path d="M${-100+i*70} -455V-290" stroke="#d8282e" stroke-width="8"/>`).join('')}<path d="M-115 -380H205" stroke="#ffd23f" stroke-width="6"/>`}
   ${leg(-110,'pnl1')}${leg(200,'pnl3')}
   <g class="pnhh" style="transform-origin:-180px -420px"><path d="M-130 -440Q-210 -540 -230 -620L-160 -640Q-120 -560 -60 -420Z" fill="${c}"/>
    <path d="M-250 -610Q-320 -560 -340 -480Q-336 -440 -296 -440Q-250 -470 -190 -560Z" fill="${c}"/><path d="M-290 -590Q-300 -540 -320 -490L-300 -486Q-286 -540 -270 -590Z" fill="#f4ead6"/>
    <ellipse cx="-318" cy="-466" rx="24" ry="18" fill="#7a4a2a"/><circle cx="-326" cy="-468" r="5" fill="#2a1a10"/><g class="vey" style="transform-origin:-246px -560px"><circle cx="-246" cy="-560" r="12" fill="#1a1010"/><circle cx="-242" cy="-564" r="4" fill="#fff"/></g>
    <path d="M-206 -630L-196 -690L-176 -628Z" fill="${c}"/><path d="M-176 -626L-160 -684L-148 -622Z" fill="${d}"/>
    <g class="pnhm">${[...Array(8)].map((_,i)=>`<path d="M${-190+i*18} ${-640+i*26}Q${-160+i*18} ${-600+i*26} ${-150+i*18} ${-560+i*26}" stroke="${d}" stroke-width="18" fill="none" stroke-linecap="round"/>`).join('')}</g>
    <g class="pnbr">${[0,1,2].map(i=>`<circle data-i="${i}" cx="-360" cy="-460" r="16" fill="#fff" opacity=".5"/>`).join('')}</g></g></g>`};
 window.PNFIELD=(u,o={})=>{const ok=o.ok;
  const hills=[['#c9b8d8',900,60],['#a7b9c8',980,90],['#8fb08a',1060,120]].map(([c,y,a],i)=>`<path d="M0 ${y}${[...Array(7)].map((_,k)=>` Q${k*180+90} ${y-a*(.6+R(k+i*7)*.6)} ${(k+1)*180} ${y}`).join('')}V1300H0Z" fill="${c}"/>`).join('');
  const trees=[[160,960,.8],[880,1000,1],[960,980,.7]].map(([x,y,s])=>`<g transform="translate(${x} ${y}) scale(${s})">${ln('M0 0V-200M0 -120L-60 -200M0 -150L50 -230M-30 -170L-50 -240M20 -190L30 -260','#5a4a4a',10)}</g>`).join('');
  const barn=`<g transform="translate(250 1080)"><path d="M-150 0V-170L0 -270L150 -170V0Z" fill="#b8282e"/><path d="M-170 -160L0 -290L170 -160" stroke="#f4f0e8" stroke-width="16" fill="none"/><rect x="-60" y="-120" width="120" height="120" fill="#7a1a1e"/><path d="M-60 -120L60 0M60 -120L-60 0" stroke="#f4f0e8" stroke-width="8"/><rect x="-100" y="-210" width="200" height="40" rx="6" fill="#f4f0e8"/><text y="-181" text-anchor="middle" font-family="Anton" font-size="30" fill="#7a1a1e">STABLES</text><g class="pnvane" style="transform-origin:0 -330px">${ln('M0 -290V-350','#2a2a2a',5)}<path d="M-30 -340L30 -340L22 -330H-22Z" fill="#2a2a2a"/></g><path d="M-150 -170L0 -270L150 -170" stroke="#eef4ff" stroke-width="8" fill="none"/></g>`;
  const fence=`<g>${[...Array(9)].map((_,i)=>`<rect x="${60+i*125}" y="1080" width="26" height="190" rx="4" fill="#f4f0e8"/><path d="M${60+i*125} 1080h26" stroke="#e4ecf4" stroke-width="10"/>`).join('')}<rect x="0" y="1110" width="1080" height="22" fill="#ece6da"/><rect x="0" y="1180" width="1080" height="22" fill="#ece6da"/></g>`;
  return `<defs><linearGradient id="${u}sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${ok?'#8ec8f0':'#6a7ab8'}"/><stop offset=".55" stop-color="${ok?'#ffe2b0':'#f4b88a'}"/><stop offset="1" stop-color="#ffe8c8"/></linearGradient></defs>
   <rect width="1080" height="1920" fill="url(#${u}sk)"/><g class="pnry" style="transform-origin:720px 900px">${[...Array(12)].map((_,i)=>`<path d="M720 900L${720+Math.cos(i*.52)*1400} ${900+Math.sin(i*.52)*1400}L${720+Math.cos(i*.52+.12)*1400} ${900+Math.sin(i*.52+.12)*1400}Z" fill="#fff4d0" opacity=".12"/>`).join('')}</g>
   <circle cx="720" cy="900" r="90" fill="#fff1c4"/><circle cx="720" cy="900" r="160" fill="#fff1c4" opacity=".25"/>${hills}${trees}${barn}
   <g class="pncr">${[0,1,2].map(i=>`<path data-i="${i}" d="M-24 0Q-12 -12 0 0Q12 -12 24 0" stroke="#2a2a3a" stroke-width="6" fill="none"/>`).join('')}</g>
   <rect x="0" y="1100" width="1080" height="820" fill="${ok?'#cfe0c4':'#dfe8ee'}"/><path d="M0 1100H1080" stroke="#f4f8fa" stroke-width="16"/>
   ${[...Array(60)].map((_,i)=>`<path d="M${(R(i)*1080).toFixed(0)} ${(1140+R(i+9)*760).toFixed(0)}l6 -22l6 22" stroke="${ok?'#9cbf8a':'#bfd0da'}" stroke-width="4" fill="none"/>`).join('')}
   <g class="pnfg">${[...Array(16)].map((_,i)=>`<circle data-i="${i}" cx="${(R(i+30)*1000+40).toFixed(0)}" cy="${(1150+R(i+50)*700).toFixed(0)}" r="5" fill="#fff"/>`).join('')}</g>
   <g class="pnmi">${[0,1,2].map(i=>`<ellipse data-i="${i}" cx="0" cy="${1060+i*40}" rx="420" ry="40" fill="#fff" opacity=".28"/>`).join('')}</g>${fence}`};
})();
