# shrink_3d: 'IN THIS TOWN' #3 (2026-12-01 20:00): every time you forget something, you shrink. Dad rides the cat to work.
First town reel that opens on a KID'S QUOTED LINE + the absurd picture before the 'In this town...' rule. Feature: VOICE NOTE (his own voice, M), one-off reminder.
Build: build3d.sh concatenates `lib3d.js stage3d.js home3d.js police3d.js town3d.js cloud3d.js shrink3d.js scenes3d.js` (copy three.min.js from npm three@0.149.0).
- shrink3d.js (kit v7): low-poly ginger CAT `catP(t,{x,z,ry,walk,s,sad,sit,look:[yaw,pitch]})` (walk cycle, swishing tail, sad lids, sitting pose, tiny red SADDLE), `ride(c,t,s,o)` sits any character on the saddle (legs bent), FLOWER STALL in the town (local x -5.9, z -2.2, '€8 💐'), `BQ` bouquet + `bqTo(c,on)` (right hand), cast DAD3 (red shirt, spiky, stubble, deep-brown skin) / MUM3 (mustard, long hair) / KID3 (blue hoodie, pony).
- scenes3d.js: `shr(a,b,p)` spring shrink/grow with overshoot (use as P(..,{s})), `fol()` walkers with their own scale, `voiceNote(a,play,txtA)` WhatsApp voice-note bubble (waveform fills while it plays + transcript).
- cues.py: `fwip()` shrink whistle, `meow()`, `boing()`.
- GOTCHA: the red parked car sits at town local x 1.2..3.2, z 0..4: a camera on the right pavement near z 2 ends up INSIDE it (black wall). Shoot that stretch from the left pavement.
- Rider framing: from the front the cat's head hides a s .3 rider; shoot side-on (camera ~2.6 units to the side, look target y ≈ .6-1.2).
39 s rendered in ~5 min (two background render processes).
