# tree_3d: kit v40 (2026-12-10 20:00 IN THIS TOWN 2 #21, 'when you forget something, you turn into a CHRISTMAS TREE. Lights and all. Until you do it')
Build: copy every *.js from `pipeline/examples/hop_3d/` + `grey_3d/grey3d.js` + `tall_3d/tall3d.js` + `back_3d/back3d.js` + `tree3d.js` + `scenes3d.js` + build3d.sh here (build3d.sh concatenates tree3d.js after back3d.js), plus three.min.js (`npm pack three@0.149.0`). Render `node render.js a b` + `node render.js c d` in parallel (nohup), ~6 min.

`tree3d.js` (new):
- `treeify(c,k,t,{dim})` wraps ANY character in a 3-tier Christmas tree: feet shuffle out of the bottom, the head pokes out of the top under a spinning gold star with a glow, 22 blinking bulbs (6 colours, additive halos) + 2 gold garlands; k 0..1 pops it in (0 hides). Use wsp 12-13 for the tiny tree shuffle.
- `mkXTree(s,{net,snow})` standalone real tree (trunk, tiers, netting rings, snowy tips); `XTREE40` + `xtreeCarry(c,p)` = a netted tree carried upright at a character's side.
- `TREESTAND` Christmas-tree lot on the right pavement (TOWN x=4.4, z=3.4; world SX=OX+4.4): 8 trees, picket fence, string lights on posts (`standLights(t)` blinks them), wooden hut with lit window + 'CHRISTMAS TREES' sign.
- Cast DAD40 (red jumper, dark spiky hair, moustache), MUM40 (plum coat, auburn bun), KID40 (blue coat, blond, freckles), SELL40 (green coat, maroon cap, moustache).
- scenes3d.js: `voiceNote(a,play,t)` WhatsApp voice-note bubble (play button, animated waveform, 0:05) + typed transcript card = the voice-note feature as a picture; `acceptCard(a,tap)` with a yellow "👨 Dad's phone" chip.
- Name clash gotcha: walkhouse3d.js already defines `XTREE`; new globals need unique names (a duplicate const kills the page and frames.js just times out: debug with a playwright pageerror listener).
Framing: dusk town; full bodies at 5-6 units; callback wide shots need ~9 units (portrait horizontal FOV is only ~28°).
Sound gag: `twinkle()` own-synth sleigh-bell twinkle every 1.1 s while people are trees.
