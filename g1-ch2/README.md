# G1 Science Chapter 2 Electricity: lesson decks

Sources for the six G1 (K123) Chapter 2 Electricity lesson decks, built to the lesson-gold-standard skill in December 2026. The LSS Chapter 10 Heat deck is the standard they were matched to.

## What is here

- `plan/` holds the approved plan: OUTLINE.md, Topic plan.md, coverage.md, questions.md and the six simulation briefs.
- `src/` holds the build.
  - `L1` to `L6` hold each lesson's slides, content.js, lesson script, frames and comics.
  - `make.sh` builds one lesson: `sh make.sh L1` writes `build/G1-Ch2-L1.html` and its Studio twin `build/G1-Ch2-L1-studio.html`.
  - `circ.js` draws the circuit symbols. `common.js` holds the shared slide code.
  - `prep_photos.py` turns the photos in `photos/raw/` into the deck's pictures. A missing photo becomes a grey "Photo to come" card.
  - `guide/` builds the revision guide. `sheet/` builds the fill-in-the-blanks revision sheet.
  - `tests/` holds the play-through, the Studio test and the script that runs every check.

## What the build needs

- The engine `Phy1-L5.html` (at the top of this repo) and the lesson-gold-standard kit, at the paths set in `make.sh`.
- The workbook page scans for the homework previews (not committed, they are copyrighted). `hwprev.py` cleans them.

## Lab slides

Multimeter Bench (L1), Lights On (L2), Two Paths Lab (L3, L4), Wire the Flat (L4) and Plug Meter Lab (L5) are in the decks: `sims/embed_g1c2.py` puts them in, byte for byte, before the look and the Studio are applied, so both Studio saves keep them. Every other lab slide shows a "Coming soon" card until the teacher's simulation is put in.

| Lesson | Slide ids | Simulation |
|---|---|---|
| L1 | c1-lab-current, c1-lab-voltage, c1-lab-resist | Multimeter Bench (in) |
| L2 | c2-lab-lights, c2-lab-lights2 | Lights On (in) |
| L3 | c3-lab-cur, c3-lab-volt | Two Paths Lab (in) |
| L4 | c4-lab-eff | Two Paths Lab (in) |
| L4 | c4-lab-flat | Wire the Flat (in) |
| L5 | c5-lab-ratings, c5-lab-bench | Plug Meter Lab (in) |
| L6 | c6-lab-bill, c6-lab-bill2 | Bill Buster |
