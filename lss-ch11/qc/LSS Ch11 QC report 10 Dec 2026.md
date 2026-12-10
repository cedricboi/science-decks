# LSS Chapter 11 Chemical Changes: independent QC report

10 December 2026, with round 2 on 11 December 2026. Independent final QC of the seven lesson decks (L1 to L7) and their Studio twins, against the lesson-gold-standard skill and the LSS Ch10 Heat deck. The QC did not build the decks.

## What this run could not see

- Mode: debateclub solo, so the five reviews were sequenced passes in one context, not sealed reviewers. The browser checks (Chromium and WebKit) are the independent part.
- Screens were seen through the kit's headless checks and contact sheets at 1024x768 and 1277x633, not on a real iPad or the 1080p laptop.
- The Teacher Hub view was checked only as far as the deck goes: each deck carries its topicId (lss-ch11-l1 to lss-ch11-l7, course physics-6091, same as Heat) and the presenter view opens on every slide. The live Hub link was not tested with a signed-in class.
- Main PC was out, so the work used the artifacts and the science-decks repo only.

## Round 2 (11 December 2026)

### What was changed

1. **Slide-entrance blur removed (all 14 files).** The `filter: blur()` frame was taken out of the ten entrance keyframes (nl-rise, nl-bloom, sx-rise, sx-bloom, sxl-rise, sxl-bloom, fxSlam, fxArt, c1sCh, sxtoc-in), with its `filter: none` end frame. Timing, rise, scale and fade are unchanged. The twins also lost the same blur from the hidden state of five Studio frame items. Backdrop blur on panels and the blurred "compare" photo are not entrance animations and were left alone.
2. **Sim guard (all 14 files).** A small script (`lss-sim-guard`) watches the slides. When a lab slide is left with its sim open, it closes the sim overlay and unloads every sim iframe the new slide does not use, so a running sim cannot keep using memory. The sim reloads fresh when opened again. Closing with "Back to the slides" on the same slide keeps the sim's state. It sits outside the `<!-- h10-sims -->` markers, so a later sim embed does not remove it, and it does nothing in a deck with no sims yet. The lab slides and the sim embed code were not touched.
3. **Old Chapter 1 engine tasks removed (all 14 files).** The 17 questions of the five parked engine slides (quantity, convert-set-a, magnitude, example-4-a, pendulum-lab) were taken out of lesson-tasks. The parked slides stay, because the engine still looks them up. Their four question pagers and four illustration-plan entries went too, because the engine stops with an error when a pager names a missing question.
4. **Photos.** L2 steel wool is now real steel wool burning in a lab (AgrisR, CC BY-SA 4.0). L4 "Magnesium ribbon" is now an unburnt strip (Firetwister, CC BY-SA 3.0). L6 medal is now a real Tokyo 2020 gold medal, cut out onto a dark background (Mark Neyman, CC BY-SA 4.0). Every place each photo appears was swapped, credits included.
5. **Textbook items added.**
   - L4, slide c4-aa: new Fun Fact step c4-a1f on vinegar (Figure 11.12): "Why does food kept in vinegar not spoil easily?" Answer: "It is acidic", with feedback on microorganisms.
   - L4, slide c4-carb: new step c4-c1m on marble (Figure 11.19), with the textbook line on calcium carbonate in marble and in shells and bones: "A drop of hydrochloric acid is placed on a piece of marble. Which gas is given off?" Photo: white Carrara marble (James St. John, CC BY 2.0).
   - L7 c7-o2 now asks about oyster shells and corals, and its feedback names oyster shells and coral skeletons.
   - Both new questions are in lesson-tasks and the topic manifest, so the Teacher Hub sees them. The vinegar stem was shortened after the first build, because the card scrolled at 1024x768.
6. **Video candidates.** Embeddable videos for 12 parts and the L4 and L7 clash reveals are listed in "LSS Ch11 video candidates 11 Dec 2026" for preview. None were added.

### Checks run on the round 2 files (all pass)

| Check | Result |
|---|---|
| checks.js at 1024x768 and 1277x633 | AT STANDARD, all 7 |
| voicecheck.js | VOICE OK, all 7 (L2 keeps its 4 by-eye lines on atom counts) |
| present, opens, warp, flicker, comics | all OK, all 7 |
| framefit, storyfit, photofit | nothing off-screen or overlapping |
| New steps (vinegar, marble, oysters) opened and checked at 1024x768 and 1277x633 | fit with no scrolling |
| WebKit full walk with the deck's own deckGo, tapping a button on every slide | 7 of 7 decks, 7 of 7 twins clean |
| WebKit full walk with the arrow key | 7 of 7 decks clean |
| WebKit walk on L1 opening every sim and moving on without closing it | clean, 29 of 29 slides (deck and twin). The round 1 file crashed at c1-comic-choc in the same walk |
| Sim guard test (WebKit and Chromium) | open: loaded. Leave the slide: overlay closed, iframe unloaded. Come back and open: reloaded. Back button on the same slide: state kept |
| Studio twins: Save editable and Save student copy, reopen | full slide count, no errors, all 7 |
| Published files | all 14 republished to the same links, sha256 of each matches the local file |

### A correction to round 1

Round 1 said that moving between slides with the deck's goSlide crashes headless WebKit. That was wrong. These decks have no goSlide (the navigation function is deckGo), so my test script's error was recorded as a crash. With deckGo, the round 1 L2 file, blur included, also walked clean in this WebKit build (26.6). So I could not reproduce the blur crash here. The blur was still removed, as asked, to match the K223 deck. The real WebKit crash found in round 1 was the L1 sim left running, and the sim guard fixes it.

## Round 1 (10 December 2026)

### How the files were handled

- All 14 artifacts plus Heat were copied down in parts with the artifact tools and checked byte for byte against the sha256 that list_files reports. All matched.
- L1 and its twin were republished by the sim-embedding chat at 13:57 while the QC was running. The QC copied the new versions down again (sha checked), reapplied every fix on top of them, and reran every check.
- All 14 were republished to the same links and checked again by sha256.

### What was changed

**Photos (11 grey placeholders, all now real).** L1 salt water, evaporating dish, ball and ring, lid with drops, heating limestone. L2 tin can, sealed fizzing flask. L3 spotlight. L4 dropper into a beaker. L5 pH meter. L7 painting a rusty railing.

**Word equations.** The em-dash arrows were replaced with a proper arrow with the condition written above it (L1 key idea 3, L3 key idea 2, L6 key idea 2), or the options were rewritten (L1 c1-w3). L6 c6-l1 feedback now names chlorophyll.

**MCQs.** Three-option questions made four. Joke options replaced with real misconceptions. Correct options no longer stand out as the longest.

**Voice and questioning.** Stems given their own context, hints turned into questions, partner probes added, L1 starter kick changed to "Your view" as on the Heat starter.

**Textbook coverage.** Lemon juice on cut apple (L3), chlorophyll (L6), dead coral and lower pH (L7), fabrics, detergents and medicines (L7 key idea 1).

**Flow.** New L7 key idea slide on weathering steel before the clash payoff. L6 ending uses the hook's phones photo.

## Left for Mr Cedric

1. **L2 and L3 sims.** Atom Accountant (c2-lab-aa), Mass Balance Lab (c2-lab-mb) and Reaction Sorter Rush (c3-lab-rr) are to be embedded once you send their republished versions. Their lab slides were not touched.
2. **Videos.** Pick from "LSS Ch11 video candidates 11 Dec 2026". It also notes that L4's "Making sodium chloride crystals" video sits in the carbonate part.
3. **Comics.** Comic art is still stick-figure placeholders. Parts with no comic: L3 3.2. L4 4.2, 4.3. L5 5.1, 5.2, 5.4. L7 7.1, 7.3, 7.4.
4. **Photos.** See "LSS Ch11 photo to-do". The Tokyo medal photo is soft, the magnesium ribbon crop is small, and three Canva images are still thumbnail size.
5. **Studio saves drop the sims.** In the L1 twin, Save editable and Save student copy reopen fine, but neither copy has the embedded labs (or the sim guard), because the sim block is not in the twin's saved markup copy. Use the published deck, not a Studio save, for lessons with sims. Worth raising with the sim-embedding chat. I did not check whether the Heat twin does the same.
6. **Homework pages** are plain, with no Activity Book page numbers.
7. **Hub.** Open each deck from the student hub once to confirm it shows in the Teacher Hub, including the two new L4 questions.
8. **Guided calculations.** Chapter 11 has no calculations, so none were needed.
9. **Artifact viewer.** The viewer does not allow downloads, so Studio "Save" works only in the files on the computer, as with Heat.
10. **Kit.** The same leftover engine tasks are in the kit template and in Heat. The fix here (remove the tasks, their pagers and their illustration-plan entries) could go into trim_engine.py.
