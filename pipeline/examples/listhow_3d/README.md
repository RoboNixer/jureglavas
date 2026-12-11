# listhow_3d: HOW TO START MEMOPAI #6 (2026-12-11 19:00) 'Your Christmas list just rolled across the whole living room.'
Kit v43 (xmaslist3d, top block of scenes3d.js). Build: copy every *.js from pipeline/examples/snow_3d except scenes3d.js, then this scenes3d.js + build3d.sh, plus three.min.js (`npm pack three@0.149.0`).
- `XTREE` low-poly Christmas tree in the HOME set (local -0.55,-2.75) with 34 blinking bulbs, tinsel rings, spinning star: `xtree(t,{on})` (hroom() calls it).
- `listRoll(c,u,{dir:[dx,dz]})` paper to-do list that UNROLLS from a character's two hands: hanging strip + floor strip (handwritten lined texture, LMAX 6 m, LW .55) + tumbling roll end; `LIST_END` = world position of the roll (make a dog chase it). Hide the hanging part with `LHANG.visible=false` once she lets go.
- `GIFTS` 4 presents under the tree, `giftsSet(0..1)` wrapped vs brown cardboard; `GIFT1W/GIFT1U` + `giftWrap(k)` a table present that squashes and turns wrapped at k .5; `SCROLL3` small rolled-up list for the table.
- cast YOU43 (woman, long dark-red hair `addLong`, green Christmas jumper with snow dots).
- 2D: salt_3d's `sitePhone3` with `o.msgs=[[y,text,me,alpha,w],...]` extra chat bubbles; running counter chip `📜 In your head: X m` at y 478 (under the top chip / the step strip; captions own y 1420-1610).
Framing: hook camera pulls back from cam(HO-1.0,2.0,3.9) to (HO+.9,2.8,6.6) while the list rolls toward the camera; step shots dim the room and orbit; payoff reuses the hook's end framing with her sitting (`sitPose` after `P`, y -.06, z -2.32).
Render: two background commands `node render.js a b` / `node render.js c d`, ~6 min for 33.5 s.
