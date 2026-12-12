# penguin_3d: kit v45 (2026-12-12 12:00 IN THIS TOWN #24, 'when you forget something, you turn into a PENGUIN. Until you do it')
Build: copy every *.js from `pipeline/examples/hop_3d/` + `grey_3d/grey3d.js` + `tall_3d/tall3d.js` + `back_3d/back3d.js` + `tree_3d/tree3d.js` + `bubble_3d/bubble3d.js` + `spin_3d/spin3d.js` + `penguin3d.js` + `scenes3d.js` + build3d.sh here, plus `pipeline/assets/*.png` and three.min.js (`npm pack three@0.149.0`). Render `node render.js a b` + `node render.js c d` in parallel (nohup), ~8 min for 40 s.

`penguin3d.js` (new):
- `penguin(c,k,t,{waddle,slide,flap,col,glasses,cap,bow})` turns ANY character into a penguin (call after P(c,...); hides the character): waddle sway + flipper swing, `slide` 0..1 = belly-slide (lies flat, flippers back), `flap` = fast flapping, scarf in `col` (keeps who it is readable), glasses / flat cap / red bow tie ('tuxedo'). `hidePengs()` in base(). Pair with `poof()` at the moment someone turns.
- `SCHOOL53` SNOWHILL SCHOOL front in the town square (replaces RINK52 there: hide RINK52): red-brick front with snowflake windows, blue double door, gable clock, sign, bell (`schoolBell(t,ring)`), railings with the gate at world (OX+1.6, z -8.9), bike rack, snowy hedges.
- `LBOX53` + `lunchAt(c,n)` red + blue lunch boxes in c's right hand.
- Cast DAD53 Marin (green jumper, glasses, stubble, brown skin), MUM53 (orange, long blonde hair), KID53 (pink, pony) + KID53B (blue), GPA53 (bald, brown).
scenes3d.js: `acceptCard()` with 'Your wife wants me to remind you', `pengs(t,k)` townsfolk penguins (odd ones belly-slide), opener poofs one passer-by into a penguin under the rule line.
Framing: pink snowy MORNING town (townLight 'morning'). Penguins face +z at ry 0: turn them to the camera for the gag. Sound gag: own-synth `honk()` every 1.3 s while the town is penguins, `slide()` hiss on belly-slides.
