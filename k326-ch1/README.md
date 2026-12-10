# K326 Chapter 1: Physical Quantities, Units and Measurement

Build sources and the final QC of 11 December 2026 for the five K326 Chapter 1 lesson decks, their Studio twins, the revision guide and the revision sheet.

## Folders

| Folder | What is in it |
|---|---|
| `decks/` | The published files after the QC: five lessons, five Studio twins, the landing page, the revision guide, the revision sheet, and the `sims` folder (the five labs and the Lesson 1 bridge scripts) |
| `qc/` | The QC build and test scripts. `build.py` remakes every deck from the 10 December originals: blur removed from the entrance animations, Heat lab look added, labs embedded, `patches.py` applied, then `retwin.py` remakes each Studio twin from the fixed lesson |
| `kit-fixes/` | Kit files with the fixes found in this QC, not yet copied into the lesson-gold-standard skill (see its README) |

## Published links

| Item | Link |
|---|---|
| Landing page | https://claude.ai/artifact/4JNMFyAuXjZ2qgV3YWEhnb |
| Lesson 1 and Studio | https://claude.ai/artifact/UPdwLTbwUXry1PQ6kNEm34, https://claude.ai/artifact/SBtiMQqiYbxQknEjFcYxa9 |
| Lesson 2 and Studio | https://claude.ai/artifact/9DrKCRDC7NSDBTQwnQNidr, https://claude.ai/artifact/EJhVcRYwV9SZA2ep97EFsh |
| Lesson 3 and Studio | https://claude.ai/artifact/PpeiWMsSpFVpLRCN7ZerCt, https://claude.ai/artifact/PrjfzrtLZZ3HaJJbFrEBh8 |
| Lesson 4 and Studio | https://claude.ai/artifact/WaSzDPAKC4MKqhBqiWLwBh, https://claude.ai/artifact/UriF9uUtoUnWcmh56UcigN |
| Lesson 5 and Studio | https://claude.ai/artifact/3EgSTzbagcMczVEFJLyVVW, https://claude.ai/artifact/RGeNgaTGpGKbomtsZCMsE1 |
| Revision guide | https://claude.ai/artifact/WcrPmGdbUSA4nLLDw42HUc |
| Revision sheet | https://claude.ai/artifact/MWdS1Rd2aCF27As7bQnhQb |

## What the QC changed

1. **WebKit crash.** `filter:blur(...)` removed from every slide-entrance `@keyframes` in all ten files. 19 headless WebKit touch runs at 1024 x 768 afterwards, no crash.
2. **Studio saves.** The labs are now inside each deck (base64 blocks opened with `srcdoc`, the `sims/` file kept as a fallback), and each twin was remade from the fixed lesson so every block is registered in `studio-src`. Save editable copy and Save student copy keep every lab. The lab slides carry the Heat deck's `/* lablook */` CSS.
3. **Revision sheet.** Text under 12 px raised to 12 px. The page-2 prefix table was split into two side-by-side tables so page 2 fits A4 again.
4. **Story facts.** Hubble (polished 1979 to 1981), Chernobyl (about 20 000 roentgen per hour, more than 5000 times the 3.6 dosimeter reading) and Columbus (Japan about 4400 km west of the Canary Islands, the number 56⅔) corrected against sources.
5. **Slides.** Wording and question fixes from the Heat comparison, the voice check and the wrong-answer bar check, all listed in `qc/patches.py`.

## QC round 2 (11 December 2026)

`qc/round2.py` is called by `qc/build.py` after the round 1 patches. It:

- embeds the Pendulum Lab (`k4-pend`) and the Three Thermometers Lab (`k5-thermo`), from `sims-round2/`, and adds their tasks to each deck's task list and manifest;
- makes every lab pause when the student goes back to the slides, resume when it opens again, and unload when the student leaves the lab slide;
- adds the missing textbook content (What is Physics, the Merlion, derived quantities, the definition of length, using calipers and a micrometer, the trailing zero, a counted number in significant figures, the pendulum example);
- gives every three-option question a fourth option with hint-question feedback (`FOUR`);
- adds `heatfit.css` (the Heat deck's question-card block), `polish.css` (the polish pass) and a small script that keeps a value with its unit.

`qc/polish/` has the critic brief and both critic reports. `qc/checks-round2/` has every check result.
Decisions to review are listed in the project doc "K326 Chapter 1 as built (10 Dec 2026)".
