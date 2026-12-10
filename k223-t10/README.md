# K223 Topic 10 Electric Charge and Current of Electricity (build of 11 Dec 2026)

Sources for the two Topic 10 lesson decks, their Studio twins, the topic page, the revision guide and the revision sheet. Built to the lesson-gold-standard skill the same way as Topic 8 and Topic 9 (see `k223-t9/` on the k223-t9-build branch).

- Plan, outline, coverage and question plan: `plan/K223 T10 Electric Charge plan 11 Dec 2026.md`
- Build note (links, slide ids, task ids, checks, what is left): `plan/K223 T10 build note 11 Dec 2026.md`
- Simulation and game briefs: `plan/briefs/`
- Photos still to find: `plan/K223 T10 photo to-do.md`

## Building

The scripts expect this folder at `/home/claude/t10`, the kit at `/home/claude/kit` (the lesson-gold-standard skill's `kit/`, updated from the kit artifact) and the engine at `/home/claude/science-decks/Phy1-L5.html`. Change `H`, `KIT` and `ENGINE` in `make.sh` if they live elsewhere.

```
python3 prep_photos.py           # photos/raw + photos/meta.json -> build/photos.json and the covers
sh make.sh L1                    # build/K223-T10-L1.html and build/K223-T10-L1-studio.html
sh make.sh L2
cd guide && python3 make_guide.py    # K223-T10-Revision-Guide.html
cd sheet && python3 make_sheet.py    # K223-T10-Revision-Sheet.html
```

`landing_t10.html` is the topic page with placeholders (`__L1__`, `__L1S__`, `__L2__`, `__L2S__`, `__GUIDE__`, `__SHEET__`) for the artifact short ids.

## Tests

```
node tests/play-L1.js build/K223-T10-L1.html 1024x768      # also 1277x633; PLAYWRIGHT_BROWSER=webkit for touch
node tests/play-L2.js build/K223-T10-L2.html 1024x768
node tests/studio-t10.js build/K223-T10-L1-studio.html c1-charge-lab c1-flow-lab
node tests/studio-t10.js build/K223-T10-L2-studio.html c2-emf-lab c2-wire-lab c2-workshop
node /home/claude/kit/template/tests/voicecheck.js build/K223-T10-L1.html
```

## Labs

Charge Lab (`sims/cl.html`) and Circuit Bench (`sims/cb.html`) are embedded (11 Dec 2026). Wire Workshop (`sims/ww.html`) still shows Coming soon. To add or replace one, save the file in `sims/`, put its sha256 in `sims/embed_t10.py`, run `node sims/shot_t10.js` and `node sims/extract_t10.js`, rebuild both lessons, run `tests/play-L*.js`, `tests/walk-t10.js` and `tests/studio-t10.js`, and republish. `sims/embed_t10.py` puts the lab blocks into the engine before the Studio twin is made, so Studio saves keep them, and `sims/bridge.js` unloads a lab's frame when the student leaves it.
