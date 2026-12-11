# K223 Topic 11 D.C. Circuits (build of 11 Dec 2026)

Sources for the two Topic 11 lesson decks, their Studio twins, the topic page, the revision guide and the revision sheet. Built to the lesson-gold-standard skill the same way as Topics 8, 9 and 10 (this branch was made from k223-t10-build, so `k223-t10/` and `k223-t9/` are here too).

- Plan, outline, coverage and question plan: `plan/K223 T11 D.C. Circuits plan 11 Dec 2026.md`
- Build note (links, slide ids, task ids, checks, what is left): `plan/K223 T11 build note 11 Dec 2026.md`
- Simulation and game briefs: `plan/briefs/`
- Photos still to find: `plan/K223 T11 photo to-do.md`

## Building

The scripts expect this folder at `/home/claude/t11`, the kit at `/home/claude/kit` (the lesson-gold-standard skill's `kit/`, updated from the kit artifact, which has `template/notes-cards/` and the newer newlook files) and the engine at `/home/claude/science-decks/Phy1-L5.html`. Change `H`, `KIT` and `ENGINE` in `make.sh` if they live elsewhere.

```
python3 prep_photos.py           # photos/raw + photos/meta.json -> build/photos.json and the covers
sh make.sh L1                    # build/K223-T11-L1.html and build/K223-T11-L1-studio.html
sh make.sh L2
python3 tools/small.py           # smaller photos for the guide and the sheet
cd guide && python3 calcgen.py && python3 make_guide.py    # K223-T11-Revision-Guide.html
cd sheet && python3 make_sheet.py                          # K223-T11-Revision-Sheet.html
```

`landing_t11.html` is the topic page with placeholders (`__L1__`, `__L1S__`, `__L2__`, `__L2S__`, `__GUIDE__`, `__SHEET__`) for the artifact short ids. `tools/getthumb.py` downloads a chosen Commons candidate from the thumbnail host when the Commons API is throttled.

## Tests

`sh tests/run_all.sh L1` (and `L2`) runs every check: checks.js at four sizes, framefit, storyfit, voicecheck, flicker, opens, warp, comics, present, the play-through at 1024x768, 1180x820, 1277x633 and 1280x720 and once in WebKit with touch, and the Studio test. Logs go to `/tmp/t11log`.

## Labs

The five lab slides show Coming soon until the simulations exist. To add one, save the finished file as named in `sims/labs.json` inside `sims/` (`ck.html` Circuit Builder, `bb.html` Branch Bench, `vc.html` Vault Circuits), add its sha256 to `SHA` in `sims/embed_t11.py`, make the lab card show its Open button (as in the T10 branch after its labs went in), rebuild both lessons and republish. `sims/embed_t11.py` puts the lab blocks into the engine before the Studio twin is made, so Studio saves keep them, and `sims/bridge.js` unloads a lab's frame when the student leaves it.
