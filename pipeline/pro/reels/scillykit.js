// ---------- scillykit.js (2026-12-26 18:00 FUN FACT 2 'In 1651, a war started. Then everybody forgot to end it.') ----------
// SCSEA(u,{peace}) = THE SEA OFF A SMALL ISLAND CHAIN (Isles of Scilly look): dusk sky (navy -> peach, stars `.scst`, low sun) or `peace` = bright gold morning;
//   far islands in 3 layers, granite rocks, white cottages with lit windows `.scwn`, LIGHTHOUSE at 830,800 with a sweeping beam `.scbm`, animated wave strokes `.scw`,
//   seagulls `.scg`, foam ring at the rocks. Reusable for any coast / harbour / ferry / 'waiting at sea' story.
// SCSHIP(u,{peace,web}) = a 17th-century three-mast sailing ship (origin = waterline centre, ~640 wide): tricolour flags `.scfl` that ripple, furled sails, gun ports shut,
//   `web` cobwebs + barnacles + a tiny 'STILL WAITING' pennant (the forgotten-war gag); `peace` = sails full + a white flag.
// SCCARD(o) = a parchment archive card {k,t,d,col,seal,y,rot} (aged paper, deckled edge, red wax seal with initials), used by kind `treaty`.
const SCSEA=(u,o)=>{o=o||{};const P=o.peace;return `<defs><linearGradient id="${u}sk" x1="0" y1="0" x2="0" y2="1">${P?'<stop offset="0" stop-color="#5fb4e8"/><stop offset=".55" stop-color="#bfe3f2"/><stop offset="1" stop-color="#ffe3a6"/>':'<stop offset="0" stop-color="#0e1a3e"/><stop offset=".5" stop-color="#4a3a78"/><stop offset="1" stop-color="#f29a6b"/>'}</linearGradient>
<linearGradient id="${u}se" x1="0" y1="0" x2="0" y2="1">${P?'<stop offset="0" stop-color="#2f8fc4"/><stop offset="1" stop-color="#0d4f7c"/>':'<stop offset="0" stop-color="#3b3f78"/><stop offset="1" stop-color="#0c1430"/>'}</linearGradient>
<radialGradient id="${u}sn" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="${P?'#fff7d6':'#ffd08a'}"/><stop offset=".35" stop-color="${P?'#fff2b0':'#ff9a5a'}" stop-opacity=".8"/><stop offset="1" stop-color="#ff9a5a" stop-opacity="0"/></radialGradient>
<linearGradient id="${u}bm" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff6c8" stop-opacity=".75"/><stop offset="1" stop-color="#fff6c8" stop-opacity="0"/></linearGradient></defs>
<rect x="-500" y="-500" width="2080" height="1460" fill="url(#${u}sk)"/>
${P?'':`<g class="scst" fill="#fff">${[...Array(40)].map((_,i)=>`<circle data-i="${i}" cx="${(i*197)%1400-160}" cy="${-380+(i*131)%700}" r="${1.5+(i%3)}"/>`).join('')}</g>`}
<circle cx="${P?760:300}" cy="${P?260:820}" r="260" fill="url(#${u}sn)"/><circle cx="${P?760:300}" cy="${P?260:820}" r="${P?70:80}" fill="${P?'#fffbe8':'#ffc27a'}"/>
<g class="scg" fill="none" stroke="${P?'#33506a':'#1b1b30'}" stroke-width="5" stroke-linecap="round">${[...Array(5)].map((_,i)=>`<path data-i="${i}" d="M-22 0Q-11 -12 0 0Q11 -12 22 0"/>`).join('')}</g>
<path d="M-500 900Q-300 840 -120 880Q60 830 200 885L200 960H-500Z" fill="${P?'#7aa88a':'#2b2f55'}" opacity=".8"/>
<path d="M520 905Q640 850 760 880Q900 820 1040 870Q1300 830 1580 900V960H520Z" fill="${P?'#6f9f7f':'#262a4e'}" opacity=".85"/>
<g transform="translate(600 960)"><path d="M0 0Q60 -110 180 -120Q260 -170 360 -120Q470 -110 520 0Z" fill="${P?'#4f8a4a':'#1f2a3c'}"/>
 ${[[110,-96],[160,-112],[300,-128],[350,-118],[420,-90]].map(([x,y],i)=>`<g transform="translate(${x} ${y})"><rect x="-18" y="-26" width="36" height="26" fill="${P?'#f4efe2':'#c9c3d8'}"/><path d="M-22 -26L0 -42L22 -26Z" fill="${P?'#596476':'#3a3550'}"/><rect class="scwn" x="-7" y="-18" width="12" height="11" fill="#ffd27a" opacity="${P?0:.9}"/></g>`).join('')}
 <g transform="translate(230 -150)"><path d="M-22 0L-14 -170H14L22 0Z" fill="#f4f1ea"/>${[0,1,2].map(i=>`<rect x="${-20+i*2}" y="${-40-i*50}" width="${40-i*4}" height="18" fill="#d8352f"/>`).join('')}<rect x="-22" y="-205" width="44" height="36" rx="6" fill="${P?'#9fd6ea':'#ffe9a0'}"/><path d="M-26 -205H26L0 -236Z" fill="#2a2a3a"/>
  <g class="scbm" transform="rotate(0 0 -187)"><path d="M0 -187L900 -267L900 -107Z" fill="url(#${u}bm)" opacity="${P?.15:.6}"/></g><circle cy="-187" r="${P?8:16}" fill="#fff6c8"/></g></g>
<g transform="translate(-60 990)"><path d="M0 0Q50 -90 140 -80Q210 -130 260 -70Q320 -60 330 0Z" fill="${P?'#5d9150':'#1a2134'}"/><path d="M60 -40l30 -30 26 20 -20 18Z" fill="#8e8a96" opacity=".6"/></g>
<rect x="-500" y="960" width="2080" height="1300" fill="url(#${u}se)"/>
<path d="M-500 962H1580" stroke="${P?'#fff':'#ffc8a0'}" stroke-width="4" opacity=".5"/>
<g class="scw" fill="none" stroke="${P?'#d6f1ff':'#ffd6b8'}" stroke-linecap="round">${[...Array(34)].map((_,i)=>{const y=980+Math.pow(i/33,1.7)*1150,w=40+i*5;return `<path data-i="${i}" data-y="${y.toFixed(0)}" d="M0 0q${w/2} -${4+i/4} ${w} 0" stroke-width="${2+i/6}" opacity="${(.25+i/80).toFixed(2)}"/>`}).join('')}</g>
<ellipse cx="${P?300:300}" cy="1060" rx="200" ry="22" fill="${P?'#fff':'#ffb27a'}" opacity=".25"/>`};
const SCSHIP=(u,o)=>{o=o||{};const P=o.peace,W=o.web;return `<defs><linearGradient id="${u}hl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5530"/><stop offset="1" stop-color="#4a2a14"/></linearGradient></defs>
<ellipse cx="0" cy="18" rx="360" ry="34" fill="#000" opacity=".3"/>
<path d="M-320 -60L320 -60Q300 40 230 60H-230Q-300 40 -320 -60Z" fill="url(#${u}hl)" stroke="#2a160a" stroke-width="6"/>
<path d="M-330 -60H330" stroke="#d9a441" stroke-width="10"/><path d="M220 -60L330 -160L345 -150L270 -60Z" fill="url(#${u}hl)"/>
<path d="M-320 -60L-360 -170H-250V-60Z" fill="url(#${u}hl)" stroke="#2a160a" stroke-width="5"/>${[...Array(6)].map((_,i)=>`<rect x="${-200+i*70}" y="-36" width="34" height="24" rx="4" fill="#2a160a"/>`).join('')}
<path d="M-230 40H230" stroke="#d9a441" stroke-width="5" opacity=".7"/>
${[[-180,520],[20,640],[200,480]].map(([x,h],i)=>`<path d="M${x} -60V${-60-h}" stroke="#3a2210" stroke-width="12"/>
 ${P?`<path d="M${x-120} ${-60-h*.85}Q${x} ${-60-h*.8} ${x+120} ${-60-h*.85}Q${x+150} ${-60-h*.55} ${x+120} ${-60-h*.3}Q${x} ${-60-h*.25} ${x-120} ${-60-h*.3}Q${x-90} ${-60-h*.55} ${x-120} ${-60-h*.85}Z" fill="#f6ecd6" stroke="#cbb994" stroke-width="4"/>`:`<rect x="${x-110}" y="${-60-h*.88}" width="220" height="26" rx="13" fill="#e3d6b8"/><rect x="${x-90}" y="${-60-h*.5}" width="180" height="24" rx="12" fill="#e3d6b8"/>`}
 <g class="scfl" data-x="${x}" data-y="${-60-h}"><path d="M${x} ${-60-h}h70v14h-70z" fill="#f08a1a"/><path d="M${x} ${-46-h}h70v14h-70z" fill="#fff"/><path d="M${x} ${-32-h}h70v14h-70z" fill="#1f4ea0"/></g>`).join('')}
<path d="M-180 -560L20 -700L200 -540M-360 -170L-180 -560M330 -160L200 -540" stroke="#2a1a10" stroke-width="3" fill="none"/>
${P?`<g class="scfl"><path d="M-360 -170V-280" stroke="#3a2210" stroke-width="8"/><path d="M-360 -280h-90v60h90z" fill="#fff" stroke="#ccc" stroke-width="3"/></g>`:''}
${W?`<g opacity=".8" stroke="#f1f1f1" stroke-width="2.4" fill="none"><path d="M20 -700L-60 -640M20 -700L-10 -610M20 -700L60 -630M-60 -640Q-30 -630 -10 -610Q30 -615 60 -630M-45 -650Q-20 -640 -5 -625Q22 -630 45 -642"/>
 <path d="M200 -540L140 -500M200 -540L170 -480M200 -540L230 -490M140 -500Q160 -490 170 -480Q200 -480 230 -490"/></g>
 ${[...Array(14)].map((_,i)=>`<circle cx="${-280+i*42}" cy="${20+(i%3)*8}" r="${5+i%3}" fill="#d8d2c4" opacity=".7"/>`).join('')}
 <g class="scpn"><path d="M-180 -580L-60 -566L-180 -552Z" fill="#ffd21a"/><text x="-160" y="-560" font-family="Anton,'Inter Display'" font-size="11" fill="#5a3a00">STILL WAITING</text></g>`:''}`};
const SCCARD=o=>{const W=640,H=o.h||420,x=-W/2,y=-H/2;return `<g filter="drop-shadow(0 30px 40px rgba(0,0,0,.5))"><path d="M${x} ${y+8}Q${x+W*.3} ${y-4} ${x+W*.6} ${y+6}T${x+W} ${y+4}V${y+H-6}Q${x+W*.6} ${y+H+6} ${x+W*.3} ${y+H-4}T${x} ${y+H-2}Z" fill="#efe0bd"/>
<rect x="${x+20}" y="${y+20}" width="${W-40}" height="${H-40}" fill="none" stroke="#b08a52" stroke-width="3" stroke-dasharray="2 6"/>
<ellipse cx="${x+120}" cy="${y+H-90}" rx="120" ry="60" fill="#c89a5a" opacity=".18"/></g>
<text x="0" y="${y+80}" text-anchor="middle" font-family="JetBrains Mono,monospace" font-weight="800" font-size="28" letter-spacing="4" fill="#8a5a2b">${o.k||''}</text>
<text x="0" y="${y+170}" text-anchor="middle" font-family="Anton,'Inter Display'" font-size="70" fill="${o.col||'#7a1f1a'}">${o.t||''}</text>
<text x="0" y="${y+240}" text-anchor="middle" font-family="Caveat,'Comic Relief',cursive" font-size="54" fill="#3a2a1a">${o.d||''}</text>
${o.sign?`<path class="scsg" d="M-170 ${y+330}c30 -40 50 30 80 -10s40 -30 60 10 40 -40 70 -10 30 20 60 -6" stroke="#1a2a5a" stroke-width="6" fill="none" stroke-linecap="round" stroke-dasharray="420" stroke-dashoffset="420"/><path d="M-200 ${y+346}H200" stroke="#8a7a5a" stroke-width="3"/>`:''}
${o.seal?`<g transform="translate(${W/2-110} ${H/2-100})"><circle r="62" fill="${o.sealCol||'#b3261e'}"/><circle r="46" fill="none" stroke="#7a120c" stroke-width="5"/><text y="16" text-anchor="middle" font-family="Anton" font-size="44" fill="#ffd9c8">${o.seal}</text></g>`:''}`};
