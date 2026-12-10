# Kit fixes found in the K326 Chapter 1 QC (11 December 2026)

These are the kit files of the lesson-gold-standard skill with the fixes the QC applied to the five K326 Chapter 1 decks.
They are NOT yet in the skill. Copy them into `kit/` (skill, computer copy and kit artifact) only after Mr Cedric agrees.

| File | Change | Why |
|---|---|---|
| `newlook.css`, `frames.css`, `studio-run.js` | `filter:blur(...)` removed from every slide-entrance `@keyframes` (nl-rise, nl-bloom, fxSlam, fxArt, c1sCh, sx-rise, sx-bloom, sxl-rise, sxl-bloom, sxtoc-in). The movement and fade stay. | The blur crashes headless WebKit (the stand-in for iPad Safari) under load. Same fix as the K223 waves deck on 10 Dec 2026. |
| `newlook.css` | Order step (`.stg-order`) styled for the night sky: dark glass slots, light text. | In the new look the slots were white with white text, so "?", "smallest precision" and "largest precision" could not be read. |
| `newlook.js` | `fitPhoto()` removes the photo credit the last photo left when the new figure has no photo (a table or a drawing). | A table step showed "Photo by Strahlehans ..." from the step before. |

Build-order note for `apply_newlook.py` / `add_studio.py`: any block added to a deck after its twin was made (for example a lab bridge) is not in the twin's
`studio-src`, so Save editable copy and Save student copy drop it. Remake the twin from the finished lesson (see `../qc/retwin.py`).
