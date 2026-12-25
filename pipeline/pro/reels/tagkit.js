// ---------- `tagwall` (2026-12-25 10:00 FUN FACT 'A sheep remembers 50 faces for two years.') ----------
// A frosty dawn pasture (sky, low sun, 3 hill layers, barn, fence, drifting frost) with a weathered fence board holding a
// grid of livestock EAR TAGS (no cartoon animals: the tags ARE the animals). Tags light up yellow one by one = a live count.
// Options: n (50), cols (10), markAt (0.3), gap (0.05 s), count [from,to,suffix] counter headline + k2 label,
//  seal {t, at, col, y} big stamp, hero {t, sub, at, col} one big tag dropping onto the middle of the board (the loop payoff),
//  lit:1 = all tags already lit, ang/focus/cy like every BKB kind, md 'dawn'|'day'.
const TGPAST=(u,md)=>{const day=md=='day';return `<defs><linearGradient id="${u}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${day?'#7fb6e8':'#2b3d78'}"/><stop offset=".45" stop-color="${day?'#bfe0f5':'#e98aa4'}"/><stop offset=".7" stop-color="${day?'#fdf1d6':'#ffd08a'}"/></linearGradient>
<radialGradient id="${u}g" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff3c4"/><stop offset=".35" stop-color="#ffd27a" stop-opacity=".8"/><stop offset="1" stop-color="#ff9e6b" stop-opacity="0"/></radialGradient>
<linearGradient id="${u}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a6b43"/><stop offset="1" stop-color="#6b4528"/></linearGradient></defs>
<rect x="-300" y="-300" width="1680" height="2520" fill="url(#${u}s)"/>
<circle class="tgsun" cx="760" cy="900" r="420" fill="url(#${u}g)"/><circle cx="760" cy="900" r="74" fill="#fff6d8"/>
${[...Array(14)].map((_,i)=>`<circle class="tgst" data-i="${i}" cx="${(i*173)%1080}" cy="${80+(i*97)%420}" r="${2+i%3}" fill="#fff" opacity=".6"/>`).join('')}
<path d="M-300 980 Q 120 860 420 930 T 1380 900 V 2300 H-300Z" fill="${day?'#9cc7b0':'#8fa7b8'}" opacity=".9"/>
<g transform="translate(180 905)"><path d="M0 0 L60 -50 L120 0 V60 H0Z" fill="#6d3a3a"/><path d="M-8 2 L60 -58 L128 2" fill="none" stroke="#f4f4f4" stroke-width="10"/><rect x="45" y="20" width="30" height="40" fill="#3a1f1f"/></g>
<path d="M-300 1060 Q 200 960 560 1040 T 1380 1010 V 2300 H-300Z" fill="${day?'#7fb08f':'#6f8f88'}"/>
<path d="M-300 1180 Q 300 1090 700 1170 T 1380 1140 V 2300 H-300Z" fill="${day?'#cfe3d2':'#dfe9ec'}"/>
${[...Array(16)].map((_,i)=>`<rect x="${-260+i*110}" y="${1150-(i%2)*6}" width="16" height="90" rx="4" fill="#5b3b25"/>`).join('')}
<path d="M-300 1175 H1380 M-300 1205 H1380" stroke="#5b3b25" stroke-width="8"/>
${[...Array(40)].map((_,i)=>`<circle class="tgfr" data-i="${i}" cx="${(i*131)%1080}" cy="${(i*263)%1920}" r="${2+(i%4)}" fill="#fff" opacity=".7"/>`).join('')}`};
const TGTAG=(lab,col,w)=>{w=w||64;const hh=w*1.35;return `<g class="tgtg"><path d="M${-w*.18} ${-hh*.5} H${w*.18} L${w*.5} ${-hh*.18} V${hh*.42} Q${w*.5} ${hh*.5} ${w*.4} ${hh*.5} H${-w*.4} Q${-w*.5} ${hh*.5} ${-w*.5} ${hh*.42} V${-hh*.18}Z" class="tgc" fill="${col}" stroke="rgba(0,0,0,.25)" stroke-width="2"/>
<circle cx="0" cy="${-hh*.33}" r="${w*.1}" fill="#5a3a22"/><text x="0" y="${hh*.18}" text-anchor="middle" font-family="JetBrains Mono,monospace" font-weight="800" font-size="${w*.3}" fill="#3a2a10">${lab}</text></g>`};
