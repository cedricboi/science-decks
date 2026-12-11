# LSS Chapter 11 Chemical Changes: independent QC report

10 December 2026, with rounds 2 to 7 on 11 December 2026. Independent final QC of the seven lesson decks (L1 to L7) and their Studio twins, against the lesson-gold-standard skill and the LSS Ch10 Heat deck. The QC did not build the decks.

## What this run could not see

- Mode: debateclub solo, so the five reviews were sequenced passes in one context, not sealed reviewers. The browser checks (Chromium and WebKit) are the independent part.
- Screens were seen through the kit's headless checks and contact sheets at 1024x768 and 1277x633, not on a real iPad or the 1080p laptop.
- The Teacher Hub view was checked only as far as the deck goes: each deck carries its topicId (lss-ch11-l1 to lss-ch11-l7, course physics-6091, same as Heat) and the presenter view opens on every slide. The live Hub link was not tested with a signed-in class.
- Main PC was out, so the work used the artifacts and the science-decks repo only.

## Round 7: Electroplating Bench and Cause Hunter in L6, Rust Race in L7 (11 December 2026)

- **Checked first:** I used the artifact tools to see which of the four sims were published. The Electroplating Bench (1796947984-95bd), Cause Hunter (1796955409-57ae, Build 3 with all fourteen pictures) and the Rust Race (1796953572-cb3f) are published. Rust Defender has not been published yet.
- **Quick simcheck audit (simaudit.py at all five sizes, plus a pause test of my own):**
  - **Rule fails:** none that apply. Rule 19 (number keypad) shows in all three, but none of them asks for a number. Rule 30 shows in Cause Hunter, but it is a false trigger on the words "gold particles": there is no model layer. Both match the build records.
  - **Pause test:** I counted animation frames in each state. All three pause on the deck's {type:'pause'}, on visibilitychange (hidden) and on pagehide, with 0 frames in 0.8 s. They resume on {type:'resume'}, on visible and on pageshow, with about 48 frames in 0.8 s. No script errors.
- **Embedded the same way as rounds 3 to 6:**
  - The Electroplating Bench is at c6-lab-ep and Cause Hunter at c6-lab-ch, so L6 has both of its labs. The Rust Race is at c7-lab-rr.
  - All three are byte for byte the artifacts in the deck, the twin and both Studio saves.
  - None needs `?part=`. Each opens on its default first screen: the empty bench, the morning round, and the empty rack.
  - Each slide has the Heat lab look, with the sim's real opening screen.
  - Task ids l6-ep1 to l6-ep3, l6-ch1 to l6-ch3 and l7-rr1 to l7-rr4 are in lesson-tasks, with the question text word for word from each sim. The letter answers for l6-ep2, l6-ch2 and l7-rr3 are recorded as the full option text.
  - The new sim bridge replaces the round 2 sim guard in L6 and L7. Every sim is registered in the twin's stored source.
  - Cause Hunter was republished (Build 3) while this round was running. I embedded the new version and ran every check again on it.
- **Checks (all pass):**
  - Lab play-through for all three labs in Chromium 1024x768 and 1277x633, WebKit with touch at 1180x820, and the twins at 1280x720. Each sim received pause, resume, pause, and was unloaded after the slide was left.
  - WebKit full walks with every lab opened and left: L6 deck and twin 31 of 31 slides, L7 deck and twin 30 of 30. The arrow-key walks were clean.
  - Studio save test: both saved copies of each twin reopen with the full slide count and no errors, carry every sim byte for byte, and each lab opens and records in each copy.
  - Kit suite: L6 and L7 both pass.
- **Still to embed:** Rust Defender (c7-lab-rd, l7-rd1 to l7-rd3). Its L7 slide still shows "Coming soon".
- **For Mr Cedric, from the build records:** all three builders' design reviewers scored below 8 out of 8, so each record says "not yet at the polish standard", although every rule passes. Electroplating Bench and Rust Race scored 4 to 6, and Cause Hunter 4 to 7. Each record lists its blockers. For the Rust Race, one decision is yours: two controls do the same job (the amber button and the Clock button).

## Round 6: Reactions of Acids Lab in L4 and pH Rescue in L5 (11 December 2026)

- **Embedded:**
  - The Reactions of Acids Lab (version 1796949822-2215, with its "Science view: a model" card) is at c4-lab-rl. L4 now has both of its labs.
  - pH Rescue (version 1796949876-4dd0, using the Figure 11.23 colours that match the Indicator Lab) is at c5-lab-pr. L5 now has both of its labs.
  - Each sim is byte for byte the artifact in the deck, the twin and both Studio saves. The labs already in those decks (Acid Test Gold Rush and the Indicator Lab) are unchanged byte for byte.
  - **No `?part=` for either.** The Reactions of Acids Lab's build record lists no parts. In pH Rescue, `?part=` opens one patient straight away and skips the start screen and the stomach-first order, so the deck opens it on its normal start.
  - Both have the Heat lab look, with each sim's real opening screen. The last two "Coming soon" cards in L4 and L5 are gone.
  - Task ids l4-rl1 to l4-rl4 and l5-pr1 to l5-pr3 are in lesson-tasks, with the question text word for word from each sim. The letter answers for l4-rl2 and l5-pr2 are recorded as the full option text.
- **Pause and unload:** this is the same bridge as rounds 3 to 5. Closing a lab posts {type:'pause'}, and reopening it posts {type:'resume'}. Leaving the slide pauses the sim and unloads it. Every sim's blocks are registered in the twin's stored source.
- **Checks (all pass):**
  - Lab play-through for all four labs in L4 and L5, in Chromium 1024x768 and 1277x633, WebKit with touch at 1180x820, and the twins at 1280x720. Each sim received pause, resume, pause, and was unloaded after the slide was left.
  - WebKit full walks with every lab opened and left: L4 deck and twin 32 of 32 slides, L5 deck and twin 28 of 28. The arrow-key walks were clean.
  - Studio save test: both saved copies of each twin reopen with the full slide count and no errors, carry both sims byte for byte, and each lab opens and records in each copy.
  - Kit suite: L4 and L5 both pass.
- **For Mr Cedric, from the Reactions of Acids Lab build record:** the builder's own polish critic still scored its screens 5 to 7 out of 8, so the record marks it "not yet at standard" even though every rule and test passes. Its list of remaining first changes is in the record. pH Rescue's patient cards still use drawn characters, because two Commons photos could not be downloaded (see its record).

## Round 5: Acid Test Gold Rush embedded in L4 (11 December 2026)

- **Embedded:**
  - Acid Test Gold Rush (version 1796947462-90d5) is at c4-lab-gr.
  - It is byte for byte the artifact in the deck, the twin and both Studio saves.
  - It opens on its default start, so no `?part=` was needed.
  - Heat lab look, with the game's real opening screen.
  - Task ids l4-gr1 to l4-gr3 are in lesson-tasks, with the question text word for word from the game. l4-gr2's letter answers are recorded as the option text.
- **Pause and unload:** the round 3 sim bridge replaces the round 2 sim guard in L4. Closing the lab posts {type:'pause'}, reopening posts {type:'resume'}, and leaving the slide pauses it and unloads its iframe. The game's blocks are registered in the twin's stored source.
- **Checks (all pass):**
  - Lab play-through in Chromium 1024x768 and 1277x633, WebKit with touch 1180x820, and the twin at 1280x720. The game received pause, resume, pause, and was unloaded after leaving.
  - WebKit full walks with the lab opened and left: deck and twin, 32 of 32 slides. Arrow-key walk clean.
  - Studio save test: both copies reopen with 32 slides and no errors, carry the game byte for byte, and the lab opens and records in each.
  - Kit suite: L4 passes.
- **Held:**
  - pH Rescue (c5-lab-pr) is held for a colour fix to match the Indicator Lab.
  - The Reactions of Acids Lab (c4-lab-rl) is held for a small fix. Its L4 slide still shows "Coming soon".
- **For Mr Cedric, from the game's build record:**
  - The asking prices and coin values were set by the builder, because the brief gave none.
  - The Assayer button (Day 3) was the builder's addition.
  - The photo licences could not be confirmed (Wikimedia rate limit), so check the file pages before sharing outside school.

## Round 4: Indicator Lab embedded in L5 (11 December 2026)

- **Embedded:** Indicator Lab (version 1796942954-9939) is at c5-lab-il, checked byte for byte against the artifact in the deck, the twin and both Studio saves.
  - It opens on its default part (the spotting tile), so no `?part=` was needed.
  - Heat lab look, with the sim's real opening screen.
  - Task ids l5-il1 to l5-il4 are in lesson-tasks, with the question text word for word from the sim.
- **Pause and unload:** the round 3 sim bridge replaces the round 2 sim guard in L5. Closing the lab posts {type:'pause'}, reopening it posts {type:'resume'}, and leaving the slide pauses it and unloads its iframe. The sim's blocks are registered in the twin's stored source, so both Studio saves keep the lab.
- **Checks (all pass):**
  - Lab play-through (open, answer, Hub record, dot and count, close, reopen, leave) in Chromium 1024x768 and 1277x633, WebKit with touch 1180x820, and the twin at 1280x720. The sim received pause, resume, pause, and its iframe was gone after leaving.
  - WebKit full walks with the lab opened and left: deck and twin, 28 of 28 slides. Arrow-key walk clean.
  - Studio save test: both saved copies reopen with 28 slides and no errors, carry the sim byte for byte, and the lab opens and records in each.
  - Kit suite: L5 passes.
- **Decisions for Mr Cedric:**
  1. **pH 2 colour.** The textbook's two Universal Indicator charts disagree. Figure 11.20 prints pH 2 as orange, while Figure 11.23 prints it as red. The sim uses Figure 11.23 (red), which matches the textbook text. Say if you want Figure 11.20's colours instead.
  2. **Workbook not checked.** The Activity Book pages (2A, pages 83 to 88) were not available, so the lab was checked against the textbook only (pages 72 to 74). Please check its indicator list against the workbook.
- pH Rescue (c5-lab-pr) is built but not yet sent for embedding. Its slide still shows "Coming soon".

## Round 3: sims embedded (11 December 2026)

### What was changed

- **Sims embedded, byte for byte:** each blob in each deck and twin was decoded and checked against the published sim by sha256.
  - Change Detective at c1-lab-cd (version 1796928057-7036, replacing the older copy, with a new opening-screen picture).
  - Atom Accountant at c2-lab-aa (1796926942-93e2).
  - Mass Balance Lab at c2-lab-mb (1796927593-b3c8).
  - Reaction Sorter Rush at c3-lab-rr (1796930375-c849).
  - Equation Forge in L1 is unchanged.
- **Lab look:** the L2 and L3 "Coming soon" cards were replaced with the Heat lab look: the sim's real opening screen with "Tap to open", the card with its Open button, "Answered: 0 of N" with dots, and an Answers list for the teacher.
- **Task ids kept:** l2-aa1 to l2-aa3, l2-mb1 to l2-mb4 and l3-rr1 to l3-rr3 are in lesson-tasks, with the question text word for word from each sim. Each sim's letter answers (l1-cd2, l2-aa2, l2-mb3, l3-rr1) are recorded as the full option text.
- **New sim bridge:**
  - Closing a lab posts the sim's pause message ({type:'hidden'} for Change Detective, {type:'pause'} for the others). Opening it again posts the resume message ({type:'visible'} or {type:'resume'}).
  - Leaving the lab slide closes the lab, posts the pause message and unloads (removes) the iframe. Each sim keeps its own saved progress for the next time it is opened.
  - In L1 to L3 this replaces the round 2 sim guard. L4 to L7 keep the guard until their sims are embedded.
- **Studio save bug fixed:** in each twin (L1, L2, L3), every style and script of the sim block now has a data-sk number and is registered in the stored source (studio-src). Save editable and Save student copy now keep every lab.

### Checks (all pass)

| Check | Result |
|---|---|
| Lab play-through: open, answer through the bridge, Hub record, dot and count, Back, reopen, leave the slide | all 5 labs OK in Chromium 1024x768 and 1277x633, WebKit with touch 1180x820, and the twins at 1280x720. Messages seen by each sim: pause, resume, pause (Change Detective: hidden, visible, hidden), and the iframe is gone after leaving |
| WebKit full walks with every sim opened and left without closing | L1, L2, L3 decks and twins all clean (29, 25, 26 slides) |
| WebKit arrow-key walks | L1, L2, L3 clean |
| Studio save test | Save editable and Save student copy reopen with the full slide count and no errors in all three twins. Every saved file carries every sim, byte for byte, and every lab opens, records an answer and closes in each saved file |
| Kit suite (checks at both sizes, voice, present, opens, warp, flicker, comics, framefit, storyfit, photofit) | L1, L2, L3 all pass |
| Published files | L1 to L3 and twins republished to the same links, sha256 matches |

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

1. **Sim still to build.** Only Rust Defender (c7-lab-rd, L7) remains. It was not published when this round checked. Its slide still shows "Coming soon". When it is embedded, register its blocks in the twin's stored source the same way as in round 3.
2. **Videos.** Pick from "LSS Ch11 video candidates 11 Dec 2026". It also notes that L4's "Making sodium chloride crystals" video sits in the carbonate part.
3. **Comics.** Comic art is still stick-figure placeholders. Parts with no comic: L3 3.2. L4 4.2, 4.3. L5 5.1, 5.2, 5.4. L7 7.1, 7.3, 7.4.
4. **Photos.** See "LSS Ch11 photo to-do". The Tokyo medal photo is soft, the magnesium ribbon crop is small, and three Canva images are still thumbnail size.
5. **Studio saves and sims (fixed in round 3).** Save editable and Save student copy now keep every embedded lab in L1 to L7 (twelve labs).
6. **Homework pages** are plain, with no Activity Book page numbers.
7. **Hub.** Open each deck from the student hub once to confirm it shows in the Teacher Hub, including the two new L4 questions.
8. **Guided calculations.** Chapter 11 has no calculations, so none were needed.
9. **Artifact viewer.** The viewer does not allow downloads, so Studio "Save" works only in the files on the computer, as with Heat.
10. **Kit.** The same leftover engine tasks are in the kit template and in Heat. The fix here (remove the tasks, their pagers and their illustration-plan entries) could go into trim_engine.py.
