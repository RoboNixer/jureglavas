# FILM style (test, 2026-12-28) - WAITING FOR THE OWNER'S APPROVAL. Scheduled runs: do not use yet.
3D puppet film in Blender Cycles (`pip install bpy`, Python 3.13), 0 Higgsfield credits (owner: "just Claude, no Higgsfield").
Order: vo.py (voices) -> node ui.js (phone screens) -> film.py test t1,t2 | film.py render 0 999 1 (12 fps, ~10.5 s a frame, ~50 min for 23 s) -> mix.py -> comp.py.
pup.py = puppets (face, lids, brows, mouth, arms), room.py = living room + lights, film.py = shots and acting.
## What the owner's 9 reference videos teach
1. The first line makes the viewer ask a question; the ending answers it (hook = question, payoff = answer).
2. It starts mid-scene with someone talking. No narrator setup, no intro.
3. One place, two people, one feeling. Under 12 lines, 1-8 words each.
4. A misunderstanding flips halfway (dirty spot = dog's last paw print; ID check = a birthday gift).
5. Close-ups of faces and 1-2 s of silence after the emotional line.
6. The product is the thing the story turns on, shown once, on a phone.
7. Last line answers or rhymes with the first. One call to action, over the last shot.
8. 1-4 word captions, one short label at the top for the first seconds.

## Owner feedback 2026-12-28
Rose and Frank (puppets + dialogue, test_rose_and_frank.mp4): REJECTED, "very bad". No dolls, no TTS dialogue. He wants it like his reference videos, with that sound and music that builds up.
Test 2 = `phone/` ("This phone hasn't rung in 61 Sundays"), waiting for approval: realistic objects, almost wordless, one place changing through time.
Sound recipe (score.py, real instruments from GeneralUser-GS.sf2 with tinysoundfont): lonely piano -> theme -> 8-beat climb (strings, horn, choir, timpani, faster ticking) -> hard stop, 1 s of silence -> phone buzz -> ring -> full orchestra on the payoff.
Render: Cycles 600x1068, 5 samples, 24 fps, ~6.5 s a frame, ~65 min for 25 s.
