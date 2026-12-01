# cloud_3d: 'IN THIS TOWN' #2 (2026-12-01, owner review): every time you forget something, a rain cloud follows you. My dad had eleven.
Feature shown: REMIND OTHER PEOPLE (Lila texts Memopai 'Remind Dad every Monday at 7: bins out', Dad taps Accept once) + recurring weekly.
Build: build3d.sh concatenates `lib3d.js stage3d.js home3d.js police3d.js town3d.js cloud3d.js scenes3d.js` (copy three.min.js from npm three@0.149.0).
- cloud3d.js: pool of 24 low-poly clouds with rain `putCloud(i,x,y,z,{s,dark,rain,t,pop})`, `cloudStack(char,n,t,{i0,dark,pops:[...]})` (tower of clouds over a head, pops 0..1 burst them), wheelie bin `WBIN`, umbrella kiosk (town local x 4.3, z -17, 'SALE -90%'), cast PAPA (cardigan, glasses, belly), LILA (green hoodie, pony), USELL.
- town3d.js (v5.1): sky plane widened (no edge on wide shots) + NEW `split3LR(t,leftFn,rightFn,{ll,lr,grey})` LEFT/RIGHT 3D split screen (two cameras, view offset so each shot is centred in its half, grey left half, white divider, top pills). Demo: split3LR_demo_scenes3d.js / split3LR_demo.jpg. Put captions low (capLow) in L/R splits.
- scenes3d.js helpers: lightning `flash()` + `bolt()`, `popTxt()`, `cloudWalkers()`, `acceptCard(p,tap)` (2D: Memopai -> 'Lila set a reminder for you' -> Accept -> ✓ Accepted).
40 s rendered in ~6 min (two background render processes).
