# salt_3d: HOW TO START MEMOPAI #5 (2026-12-09 19:00): 'Dad! Grandma's skating down our path... you said you'd salt it last night!'
Kit v34. Build like snow_3d (copy every *.js from pipeline/examples/snow_3d + this scenes3d.js + build3d.sh, plus three.min.js from `npm pack three@0.149.0`).
NEW in scenes3d.js (copy the top block to reuse):
- `houseSnow(t,'day'|'night',{door,salted})`: the police3d night HOUSE set (x=600) as a SNOWY house front: day sky texture swap (HSKYM/HSKYD/HSKYN), snowy lawn, snow caps on every roof (cloned prisms), hedges, trees, porch, fence; snow banks along the pavement; a neighbour's snowman; falling snow points (`snowFall`).
- `ICE` shiny iced garden path + `glints(t)` 2D sparkle glints; `SALTP` salted (speckled) path.
- `SALTBAG` + `saltPour(c,t,on)` salt bag in the left hand with a grain stream; `CAKE3` + `cakeAt(c,'R',tilt)` cake on a plate in a hand; `handAt(c,side)`.
- `rexSlide(x,z,ry,t,{slide})` REX (snow3d) belly-sliding with splayed legs.
- cast GRAN34 (grey bun, glasses, purple coat, red scarf), DAD34 (blue dressing gown, ginger beard), KID34 (red beanie).
- 2D: `sitePhone3` (start_3d mock + voice-note bubble `vn`), `stepStrip3(n,label,progress)` with a progress ring, `chip()`, `popTxt()`.
Framing: the house front is narrow in 9:16; full bodies need the camera 7-9 units from the path (cam z 7-8.6, look y 1.2), payoff reuses frame 1's framing. Gotcha: the 🧂 emoji renders as tofu in our fonts.
Render: two background commands `node render.js a b` / `node render.js c d`, ~7.5 min for 35 s.
