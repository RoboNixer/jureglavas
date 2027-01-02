#!/usr/bin/env python3
"""Memopai PRO posts + Stories renderer (owner 2026-12-12: professional, ultra creative).
usage: python3 render_pro.py deck.json outdir [--sheet]
deck.json = {"slides":[{"type":"search","size":"tall"|"feed", ...template fields}], "cta": optional CTA text}
types: lugtag (2027-01-02: a giant manila luggage tag in a child's handwriting over a film still or cherry wallpaper; k, h1, ls, rows, st) ticket (2027-01-02: a big punched railway ticket over a film still or train moquette; k, no, h1, fl, rows, st) broadsheet (2027-01-02: the front page of a newspaper, a film still as the press photo, the 1-2-3 under it; mh, dt, h1, dk, img, cp, rows) rungs (2027-01-02: a yellow ladder over a film still, the steps are boards on its rungs; img, h1, sub, rows) flapboard (2027-01-01: airport split-flap departures board over a film still or a dog blanket; k, k2, fl, rows, sg) teatag (2027-01-01: a big paper tea-bag tag on its string over a film still or turquoise gingham; k, h1, steps, rows, sg) film3 (2026-12-31: 'What is Memopai?' as three film stills with numbered labels; im) strata (2026-12-31: a film still of the garden cut open, the 1-2-3 as layers of earth under it, headline on masking tape; h1, rows, sp, iy) loancard (2026-12-31: old library loan card with a rubber stamp over a film still or gingham; h1, lines, stamp, rows, sg) bintag (2026-12-31: yellow council hanger tag with tick boxes over a film still or green plastic; h1, s, ticks, rows, sg) papertag (2026-12-31: handwritten tag on twine over a film still; h1, sub, who = labels with arrows, rows) museumlabel (2026-12-30: printed museum label over a film still or a painted wall; h1, s, r red line, rows) calpage (2026-12-30) search warn review day cmp chat note peaks brand venn lock  (see posts.html; add new ones there)
tall = 1080x1920 (Stories, TikTok photo), feed = 1080x1350 (IG/FB grid). Writes NN_<type>_<size>.png (+ sheet.jpg)."""
import json, sys, os, pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent
deck = json.load(open(sys.argv[1])); out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
files = []
with sync_playwright() as p:
    b = p.chromium.launch()
    for i, s in enumerate(deck['slides'], 1):
        s = dict(s); s.setdefault('size', 'tall')
        if 'cta' in deck and 'cta' not in s: s['cta'] = deck['cta']
        h = 1350 if s['size'] == 'feed' else 1920
        pg = b.new_page(viewport={'width': 1080, 'height': h})
        pg.add_init_script('window.DATA=' + json.dumps(s))
        pg.goto((HERE / 'posts.html').as_uri()); pg.wait_for_function('window.READY===1', timeout=15000); pg.wait_for_timeout(250)
        f = out / f"{i:02d}_{s['type']}_{s['size']}.png"; pg.screenshot(path=str(f)); pg.close(); files.append(f)
    b.close()
if '--sheet' in sys.argv:
    from PIL import Image
    ims = [Image.open(f) for f in files]; W = 360
    rows = [ims[k:k + 6] for k in range(0, len(ims), 6)]
    S = Image.new('RGB', (W * 6, sum(int(max(im.height for im in r) * W / 1080) for r in rows)), 'white'); y = 0
    for r in rows:
        hh = 0
        for j, im in enumerate(r):
            t = im.convert('RGB').resize((W, int(im.height * W / 1080))); S.paste(t, (j * W, y)); hh = max(hh, t.height)
        y += hh
    S.save(out / 'sheet.jpg', quality=88)
print('\n'.join(map(str, files)))
