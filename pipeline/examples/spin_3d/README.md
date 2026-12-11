# spin_3d: kit v44 (2026-12-11 20:00 IN THIS TOWN 2 #23, 'when you forget something, you SPIN like a top. Until you do it')
Build: copy every *.js from `pipeline/examples/hop_3d/` + `grey_3d/grey3d.js` + `tall_3d/tall3d.js` + `back_3d/back3d.js` + `tree_3d/tree3d.js` + `bubble_3d/bubble3d.js` + `spin3d.js` + `scenes3d.js` + build3d.sh here, plus `pipeline/assets/*.png` and three.min.js (`npm pack three@0.149.0`). Render `node render.js a b` + `node render.js c d` in parallel (nohup), ~7 min.

`spin3d.js` (new):
- `spinFX(c,k,t,{rate,a})` swirl rings (3 white additive arcs at knee/waist/head + a snow-dust ring) around ANY character; spin the character itself with `P(c,{ry:t*13,zL:-1.25,zR:1.25})` (arms out = spinning top). `hideSpins()` in base().
- `RINK52` outdoor ICE RINK in the town square (TOWN x 0, z -11; ice x ±2.8, z -13.2..-8.8; world gate at OX+1.6, z -8.75, front boards z -8.75): glowing scratched ice (red centre line, blue circle), white boards with a blue rail + coloured ad panels, 'ICE RINK' arch over the gate, 4 light posts with blinking bulb strings (`rinkLights(t)`), red SKATES hut behind, snow banks, warm PointLight. Hide LAUNDRETTE/TREESTAND, use cars:0 (it sits in the road).
- `SKATEB52` + `skatesAt(c)` white skates by the laces in c's right hand. Cast DAD52 (navy coat, ginger side part, glasses, moustache), MUM52 (red coat, brown bun), KID52 Mia (purple coat, pony).
scenes3d.js: `clockChip(p,time,col,sub)` big time pill (red = late, green = on time) with a yellow sub line above; spinners(t,k) townsfolk spinning along the road (k = stop one by one -> walk).
Framing: night snowy town; full bodies need pre(...) pull-back k ≈ 1.75-1.85 (k 1.2 crops heads); ry=0 faces +z.
Sound gag: own-synth `whirr()` every 1.1 s while people spin, `wobble()` when Dad stops, `shk()` skate blade on ice.
