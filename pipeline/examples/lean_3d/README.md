# lean_3d: kit v20 (2026-12-04 20:00 IN THIS TOWN #9, 'when you forget something, your house leans over until you do it')
Build: copy every *.js here + build3d.sh into the project (this folder has the FULL 3D file set, already patched: `ROOK` -> `ROOK3`,
because `pipeline/common/toonlib.js` now also declares `const ROOK` and the old lib3d.js crashed with "Identifier 'ROOK' has already been declared").
three.min.js = `npm pack three@0.149.0` -> package/build/three.min.js.

`lean3d.js`:
- `HOUSES` = every street house group (pivot at the base). `lean(sd,z,a,b)`: sd -1 left / 1 right side, z = town z (8,1,-6,-13,-20,-27), a = lean toward the road, b = along the street (-b leans toward -z). `begin3d()` resets them upright.
- `leanSpring(r,[[t0,delta],...],base)`: stepwise lean with springy overshoot (a house creaking further each Friday); straighten with `v0-v0*spring(...)`.
- `PIZZA` + `pizzaOn(t)`: permanently leaning 'PIZZA 🍕' pizzeria that replaces the bakery (town -9.2,-13) = callback gag set.
- Cast `DAD7` (curly black hair + beard, green jumper), `MARA` (kid, yellow hooded raincoat, red tie), `MRSN` (Mrs Novak, grey bun, lilac).
- `callPill(p,name,secs)`: 2D green WhatsApp call pill with a running timer (y 520, under steps3).
- Removed for good: the street tree at (-6.4,-20.5) and the yellow parked car at (2.2,-20) that stood between a low camera and the left z=-20 house.
Camera that shows a lean best: look straight at the house front from across the road, `[PX+10,2.5,HZ+.8]` -> `[HX+.6,2.7,HZ-1.0]`, fov 56-60 (leaning ALONG the street reads sideways in frame; leaning toward the road is foreshortened).
Sound: `creak()` (our own pitch-bent saw + rasp), `thud()`, `shutter()` in cues.py.
