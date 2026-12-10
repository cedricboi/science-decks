# K223 Topic 9 Electromagnetic Spectrum: build sources (10 to 11 Dec 2026)

Everything needed to rebuild the two Topic 9 lesson decks, their Studio twins, the revision guide and the revision sheet, built to the lesson-gold-standard skill.

## Published

| What | Link |
|---|---|
| Topic page | https://claude.ai/artifact/MYpgowCrUCWrerRAKr1FDc |
| Lesson 1 (9.1) and Studio twin | https://claude.ai/artifact/P3yRekN3LNAKjxBmNGGXny, https://claude.ai/artifact/XEKP7gVxVXrz6Xzn6Qviwz |
| Lesson 2 (9.2, 9.3) and Studio twin | https://claude.ai/artifact/EhUAAQnRRGMWdH3hWVUBor, https://claude.ai/artifact/2QUn6z3VVcLpjpUYmch71p |
| Revision guide | https://claude.ai/artifact/Xy2FqGTmnNFAyTW5qp9oXK |
| Revision sheet | https://claude.ai/artifact/HAxbG9Sex5Ni1nyNKwgPCh |

## Folders

| Path | What it is |
|---|---|
| `L1/`, `L2/` | Each lesson's engine slides (`slides.html`), staged steps (`content.js`), settings, Hub tasks and slide order (`lesson_L*.py`), notes cards (`notes_e*.py`), comic data and the comic art prompts |
| `frames_t9.py` | The Studio frames of both lessons (parts, key ideas, clashes, videos, homework, How sure, ending) |
| `t9comics.py`, `comics.py` | Placeholder comics and the ChatGPT prompt files |
| `build_t9.py`, `common.js`, `k1.css`, `t9.css` | The build: engine plus slides, tasks, photos and styles. `t9.css` holds the Heat deck's lab-slide look |
| `prep_photos.py`, `photos/` | Free-licence photos (raw files, `meta.json` with licence and author, `credits_extra.json`) and the step that turns them into `build/photos.json` |
| `sims/` | The three simulations, byte for byte from their artifacts (Spectrum Explorer 3ddce491..., Ray Bench 8a97e90f..., Spectrum Dispatch 1356ec42...), `extract.js` (their questions into `tasks.json`), `bridge.js`/`bridge.css` (opens a lab full screen, passes `?part=`, records answers; the two `-own` answers of a simulation are kept apart by part as `se-own-race`, `se-own-order`, `rb-own-see`, `rb-own-cells`), `embed_t9.py` (writes the lab slides and embeds the simulations) and the lab screenshots |
| `fix_blur.py` | Takes the blur out of the ten slide-entrance keyframes (the WebKit crash found in the T8 QC) |
| `make.sh` | `sh make.sh L1` or `sh make.sh L2`: builds the deck and its Studio twin into `build/` |
| `tests/` | Play-throughs with the bar check (`play-L1.js`, `play-L2.js`, each lab opens, records an answer and closes) and the Studio test (`studio-t9.js`: both saved copies keep the simulations byte for byte and open a lab) |
| `tools/` | Photo fetcher (`pf.py`), YouTube oEmbed check (`yt.py`), screenshots and contact sheets |
| `guide/`, `sheet/` | Revision guide and revision sheet: content, templates, builders and the built HTML |
| `plan/` | Topic plan with coverage and question plan, and the three simulation briefs |
| `landing.html` | The topic page |
| `REPORT.md`, `REVIEW.md`, `K223 T9 build note 10 Dec 2026.md`, `K223 T9 photo to-do.md` | Build notes, the independent review, the build note and the photos still worth getting |

## Rebuilding

Needs the lesson-gold-standard kit at `/home/claude/kit` (in the skill, the teacher's computer and the kit artifact) and the engine `Phy1-L5.html` from the main branch of this repo (`ENGINE=` in `make.sh`). Run `python3 prep_photos.py` once, then `sh make.sh L1` and `sh make.sh L2`. `build/` and screenshots are not kept here because they are made by the build.
