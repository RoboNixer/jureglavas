# key_3d: FUN FACT 2 (2026-12-10 18:00): 'Dad! We've dug up the whole garden... where did you hide the spare key?'
First LOW-POLY 3D FUN FACT 2. Fact: one California town (Corona) lost track of 17 time capsules and dug for them in vain (Oglethorpe University / International Time Capsule Society 'Most Wanted Time Capsules'; Mental Floss 'Digging Up Dirt: 7 Lost Time Capsules').
Kit v39. Build like salt_3d (copy every *.js from pipeline/examples/snow_3d + this scenes3d.js + build3d.sh, three.min.js from `npm pack three@0.149.0`, and pipeline/assets/*.png into the project, else frames.js times out waiting for the mascot).
NEW in scenes3d.js (block after the salt3d kit):
- `KG` = group inside HOUSE with x=-HX so you can place props in WORLD coordinates (HOUSE children are local to the house; adding props with HX offsets straight to HOUSE puts them 600 units away).
- `HOLES` 17 dug holes with dirt rims + mounds across the snowy lawn, `holesOn(n,{pop})` (fractional n pops them in one by one = a countable picture of 'they dug everywhere').
- `POTS` knocked-over terracotta pots; `FROG3` stone garden frog + `KEY3` gold key under it, `frogAt(lift,{dx,dz,key})` lifts the frog off the key.
- `SHOVELS` + `shovelAt(c,i,dig)` spade in a character's right hand with a dig swing; `dirtSpray(t,[[x,z,phase]])` looping dirt clods.
- cast ELLA (purple coat, yellow beanie, pony), MIA39, NOAH (friends), DAD39 (navy coat, beard).
- 2D: `chatKey()` dimmed WhatsApp card, `acceptKey()` 'Dad wants me to remind you' Accept card, `stamp(text,a)` big red rubber stamp (FOUND: 0).
Framing: frame 1 crane from y 4.8 down to eye level at z 7.4; fact = straight top-down drone (cam y 15.5 over HX, slow spin); props near the gate are hidden by a bin on the right, so shoot the frog from the LEFT (cam x HX-1.3..-2.0).
Render: two background commands `node render.js a b` / `node render.js c d`.
