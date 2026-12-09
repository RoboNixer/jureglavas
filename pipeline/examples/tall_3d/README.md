# tall_3d: kit v32 (2026-12-09 12:00 IN THIS TOWN #18, 'when you forget something, you GROW. Huge. Until you do the thing')
Build: copy every *.js from `pipeline/examples/hop_3d/` + `pipeline/examples/grey_3d/grey3d.js` + `tall3d.js` + `scenes3d.js` + build3d.sh here (build3d.sh concatenates tall3d.js after grey3d.js), plus three.min.js (`npm pack three@0.149.0`).

`tall3d.js` (new):
- `GMAX` (3.6) giant size; `growK(k)` 1..GMAX with an elastic overshoot (it reaches full size by k≈.25, so tie the camera to `C(k*2.5)`).
- `giantP(c,{gs,walk,...})` P() for a giant: slow heavy stride + squash on each footfall, returns the footfall 0..1; `stompShake(t,a)` camera offset for it.
- `BOOKS` 3 library books + `books(c)` carry in front of the chest (scales with the character).
- `BOOKDROP` blue 'BOOK RETURN' box on the right pavement (town x=OX+4.4, z=2.2); `LIBSIGN` LIBRARY facade sign + green door + posters on the right house at z=1 (next to the BARBER).
- Cast GPA21 (white hair, glasses, white beard, brown cardigan), NORA (kid, red coat, black pony, green tie).
Framing: a 3.6x giant needs the camera ~12-13 units away and the look target at y≈4; popTxt over a giant's chest (y 1180), not y 620 (face).
First 'day' light town reel (townLight 'day', townFX/grade 'day').
