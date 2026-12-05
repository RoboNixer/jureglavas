# snow_3d: kit v21 (2026-12-05 12:00 IN THIS TOWN #10, 'when you forget something, you turn into a SNOWMAN until you do it')
Build: copy every *.js here + build3d.sh into the project (full 3D file set incl. lean3d.js + the new snow3d.js), plus three.min.js (`npm pack three@0.149.0`).

`snow3d.js`:
- `SNOWMEN[0..11]` + `snowman(i,x,z,ry,t,{scarf,hat,hs:'beanie'|'cap',k,wob,sad,mus,s})`: faceted low-poly snowman (3 icosahedron balls, coal eyes/smile/buttons, carrot nose, stick arms that sway), wearing the person's scarf + hat colours; `k` 0..1 = springy pop-in.
- `snowify(c,po,i,k,o)`: person -> snowman at the same spot (k<.5 the person shrinks + spins, k>=.5 the snowman pops, `poof()` burst at the swap). Run k backwards (1 -> 0) to turn a snowman back into the person.
- `poof(j,x,y,z,p)`: white snow-chunk burst (6 pools).
- `REX` + `rex(x,z,ry,t,{walk,sit,sad,bark,wag,hop,s})`: low-poly dog (floppy ears, red collar, wagging tail, 4 walking legs, bark = head up + jaw).
- `lead3(a,b)` red dog lead between two world points; `handW(c)` = world position of a character's right hand.
- Cast `GPA9` (grandpa: white side hair, moustache, glasses, brown cardigan, green flat cap, red scarf), `LILI` (kid, black ponytail, sky-blue coat).
Scenes: `townLight(t,'day')` + `snowGround(1)` + `townLife(t,{snow:1})` = crisp snowy day. Sound: our own `poofs()` (filtered noise + thump) and `woof()` in cues.py.
