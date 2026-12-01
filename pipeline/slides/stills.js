// usage: node stills.js <projdir> <t> [t...]   -> <projdir>/still_<t>.png (1080x1920, NO captions)
// Render label-free 'photo' shots of a reel project for grid posts / Stories (2026-11-30 v5 visual posts).
// Tip: add extra shots at t>=2000 in scenes.js (sh(2000,(t,r)=>...)) that compose a clean picture with no label3/qBubble/notif.
const { chromium } = require('playwright'); const path=require('path');
(async () => { const D=path.resolve(process.argv[2]);
  const b = await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://'+D+'/story.html'); await p.evaluate(() => document.fonts.ready);
  await p.waitForFunction(() => window.MAS && window.MAS.complete && window.MAS.naturalWidth>0);
  await p.addStyleTag({content:'#cap{display:none!important}'});
  for (const t of process.argv.slice(3).map(Number)) { await p.evaluate(t => render(t), t); await p.screenshot({ path: `${D}/still_${t}.png` }); }
  await b.close(); })();
