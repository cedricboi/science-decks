# K326 Chapter 2 Kinematics (built 11 Dec 2026)

- `decks/`: the four lesson decks and their Studio twins, the landing page, the revision guide, the revision sheet and the photo to-do list.
- `src/`: everything that builds them. `sh make.sh L1` (to `L4`) builds a deck and its twin into `src/build/`. It needs the kit (the lesson-gold-standard skill's `kit/`, at `/home/claude/kit` in the build sandbox) and the Lesson 5 engine `Phy1-L5.html` from this repo. `guide/` and `sheet/` build the revision guide and sheet (`python3 small.py`, then `python3 make_guide.py` or `python3 make_sheet.py`).
- `plan/`: the as-built doc, coverage, questions as built, the four simulation and game briefs, the comic art prompts and the polish critic's report.
