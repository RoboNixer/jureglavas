# bubble_3d: kit v41 (2026-12-11 12:00 IN THIS TOWN #22, 'when you forget something, you get stuck in a giant SOAP BUBBLE and roll. Until you do it')
Build: copy every *.js from `pipeline/examples/hop_3d/` + `grey_3d/grey3d.js` + `tall_3d/tall3d.js` + `back_3d/back3d.js` + `tree_3d/tree3d.js` + `bubble3d.js` + `scenes3d.js` + build3d.sh here, plus `pipeline/assets/*.png` and three.min.js (`npm pack three@0.149.0`). Render `node render.js a b` + `node render.js c d` in parallel (nohup), ~7 min.

`bubble3d.js` (new):
- `bubble(c,k,t,{roll,bonk,bx,a})` iridescent soap bubble around ANY character (ShaderMaterial: fresnel rim + swirling rainbow bands in object space that rotate with `roll` = distance rolled, two camera-facing white highlights, contact shadow); `bonk` 0..1 squashes it against a wall/post along `bx` ('x'|'z'). Character walks inside (wsp 15 = hamster-ball run). `hideBubbles()` in base().
- `FBUB(j,x,y,z,p,t)` small floating bubble that rises and pops at p→1 (the 'not even a little one' gag).
- `LAUNDRETTE` shopfront on the right pavement (TOWN x=4.6, z=3.4, front faces the street; world facade x = OX+4.55, window centre z 3.1): mint facade, LAUNDRETTE sign, striped awning, 3 machines with spinning drums (`laundSpin(t)`), door, bench (world x OX+3.65, z 3.0), basket. Hide TREESTAND and the lamp at TOWN (5.2,5).
- `BASKET49` + `basketAt(c)` laundry basket carried in front. Cast BRO49 (teal hoodie, slick hair, stubble), MUM49 (mustard coat, bun), KID49 (pink coat, pony).
scenes3d.js: `timeJump(p,'12:00','12:40')` clock-jump chip = a relative 'in 40 minutes' reminder as a picture; `pre(t,pos,look,fov,wob,k)` stores the camera (k = pull back factor) and `finish3()` calls cam3 first.
GOTCHA: `cam3()` RENDERS the 3D frame. Place every character/prop BEFORE cam3 (that's why pre() exists); placing after it = empty set in the frame.
Framing: portrait 3D needs ~8-11 units for full bodies + bubble; day town without snow (`snowGround(0)`, `townLight(t,'day')`).
Sound gag: own-synth `bloop()` every 1.2 s while people roll, `bonk()` on the lamp post, `pop()` when bubbles pop.
