# grey_3d: kit v31 (2026-12-08 20:00 IN THIS TOWN #17, 'when you forget something, you turn GREY like an old photo until you do the thing')
Build: copy every *.js from `pipeline/examples/hop_3d/` + `grey3d.js` + `scenes3d.js` + build3d.sh here (build3d.sh concatenates grey3d.js after hop3d.js), plus three.min.js (`npm pack three@0.149.0`).

`grey3d.js` (new):
- `greyObj(g,k)` desaturates every mesh colour in any group (keeps brightness = black-and-white photo); works on REX, PIGS[i], props.
- `greyify(c,k)` = greyObj on a character + grey face texture when k>.5. Call BEFORE P(). `begin3d` resets everything greyed, so each shot starts in colour.
- `colourBurst([x,y],p)` 2D rainbow rings + flecks (use `scr3()` to place it on a character) = the colour comes back.
- `photoEdge(a)` old-photo vignette + grain + scratches over grey shots.
- Cast MUM20 (black curly hair, mustard coat), LUKA (teen, teal hoodie, red headphones), MIRA (kid, purple coat, pony).
Scene: Luka's gate at GX=OX-4.6, GZ=1 (FLOWERS shop behind); acceptPhone3 at (690,980,1.7) next to a face = the 'tap Accept once' beat.
GOTCHA: the town bench (BENCH2) area is hard to frame (camera ends up inside a shop); pigeons read best on the pavement at the gate, s 1.1.
