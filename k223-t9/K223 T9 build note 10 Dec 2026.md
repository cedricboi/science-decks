# K223 Topic 9 Electromagnetic Spectrum: build of 10 to 11 December 2026

Build sources: branch `k223-t9-build` of the science-decks repo, folder `k223-t9/`.

Built to the lesson-gold-standard skill from the plan "K223 T9 EM Spectrum plan 10 Dec 2026" (planned from the Drive EM files and the N(A) Science (Physics) 2023 syllabus, Topic 9). No Topic 9 textbook or workbook pages were available, so coverage is against the syllabus outcomes (a) to (d).

## What was made

| Item | Link |
|---|---|
| Topic page (links everything below) | https://claude.ai/artifact/MYpgowCrUCWrerRAKr1FDc |
| Lesson 1, 9.1 Properties of electromagnetic waves (27 slides) | https://claude.ai/artifact/P3yRekN3LNAKjxBmNGGXny |
| Lesson 1 Studio twin | https://claude.ai/artifact/XEKP7gVxVXrz6Xzn6Qviwz |
| Lesson 2, 9.2 Applications and 9.3 Effects on cells and tissue (32 slides) | https://claude.ai/artifact/EhUAAQnRRGMWdH3hWVUBor |
| Lesson 2 Studio twin | https://claude.ai/artifact/2QUn6z3VVcLpjpUYmch71p |
| Revision guide | https://claude.ai/artifact/Xy2FqGTmnNFAyTW5qp9oXK |
| Revision sheet (47 blanks, 3 parts, quick checks and a six-question exit ticket) | https://claude.ai/artifact/HAxbG9Sex5Ni1nyNKwgPCh |

All are in the K223 row of Decks 2027, marked Ready (11 Dec 2026).

## Decisions taken in the build

- **Outline source.** There is no outline in the project's context folder, so the K223 (N(A)) syllabus was followed. Its three sub-topics became 9.1, 9.2 and 9.3. The plan's four parts were regrouped: plan 9.1 and 9.2 are now 9.1, plan 9.3 is 9.2, plan 9.4 is 9.3.
- **Split by content (one deck per lesson).** Lesson 1 = 9.1, Lesson 2 = 9.2 and 9.3. Lesson 1 keeps the Perseverance story. Lesson 2 has its own story: Changi Airport's infrared fever screening during SARS in 2003 (MOH asked DSTA on 3 April 2003, the system was in use within about a week, about 70 000 people screened by 6 May with 58 sent to hospital, and Changi was the first airport to screen travellers this way, per MOH, WHO and Mothership).
- **Clashes.** L1: the story commit (TALK: where is the rover when "Entry" is heard?) with its payoff, and the TV remote through a phone camera. L2: food irradiation (strawberries) and the ultraviolet camera ("How the Sun sees you").
- **Left out because they are outside the syllabus:** how each region is produced, radio waves and the atmosphere, aerial length as half a wavelength, and refractive index. **Quiz Q5 dropped** (no option was correct).
- **Entry speed.** NASA gives nearly 20 000 km/h for Perseverance at the top of the Martian atmosphere, so the story says that instead of 5.3 km/s.

## Simulations (embedded 11 Dec 2026, byte for byte)

| Slide id | Deck | Opens | Source artifact and version | sha256 (start) | Hub task ids |
|---|---|---|---|---|---|
| e1-race-lab | L1, 9.1 | Spectrum Explorer, ?part=race | 3ddce491-51bb-48af-8690-6ef86a612acd, 1796908890-9765 | bdb65859 | se-r1, se-r2, se-r3, se-r4, se-own-race |
| e1-order-lab | L1, 9.1 | Spectrum Explorer, ?part=order | same | bdb65859 | se-o1, se-o2, se-o3, se-o4, se-own-order |
| e2-see-lab | L2, 9.2 | Ray Bench, ?part=see | 8a97e90f-d9f7-4b64-83c5-ec3b9fd47bb4, 1796916977-6d54 | 44c61378 | rb-s1, rb-s2, rb-s3, rb-s4, rb-own-see |
| e2-dispatch | L2, 9.2 | Spectrum Dispatch | 1356ec42-7a7b-4aec-af76-40d2f44d6a84, 1796910379-7478 | bab17c29 | sd-l1, sd-l2, sd-l3, sd-safe, sd-own |
| e2-cells-lab | L2, 9.3 | Ray Bench, ?part=cells | same as e2-see-lab | 44c61378 | rb-c1, rb-c2, rb-c3, rb-c4, rb-own-cells |

- Every task id is the simulation's own id, read from its question list. Spectrum Explorer and Ray Bench each use one id, se-own and rb-own, in both of their parts. Both parts sit in the same deck, so the bridge adds the part the simulation sends (se-own-race, se-own-order, rb-own-see, rb-own-cells) to keep the two answers apart.
- Each simulation is stored once per file as base64 (`t9-sim-ex`, `t9-sim-rb`, `t9-sim-sd`), L1 holds Explorer only and L2 holds Ray Bench and Dispatch. They go in before the Studio twin is made, so both Studio saved copies keep them.
- The part reaches the simulation through `window.__SIMQ`, the same way as the T8 deck. Nothing inside the simulation is changed.
- To swap in a fixed simulation: save it over `sims/explorer.html`, `sims/raybench.html` or `sims/dispatch.html` on the k223-t9-build branch, update its sha256 in `sims/embed_t9.py`, run `node sims/extract.js` if its questions changed, then `sh make.sh L1` and `sh make.sh L2`.

## Comparison with the Heat deck (11 Dec 2026)

Every slide type was put beside its Heat slide at 1440x900, using the Heat copy on the qc-anchors branch (version 1796571662-864a, still the live version). Changed to match Heat: the cover button now reads "Start the lesson", each Part page's small label is the syllabus sub-topic name in place of "Part 1", the This or that line reads "Choose one. You will watch it happen next.", the exit headings follow Heat's form ("Can you answer today's question now?", "Can you answer the two questions now?"), and the lab slides have Heat's lab look (lab background, Lab time badge, glowing frame, cyan card and button). Kept on purpose: the video heading "Watch, and answer the two questions!" is your own rewording in VOICE.md, which is newer than the Heat copy's "Watch for the answers to two questions.". The homework pages have no workbook page picture, because no workbook pages were available.

## Videos (all embeddable by YouTube's oEmbed check; availability in Singapore not checked)

| Slide | Video |
|---|---|
| sx-e1-vid1 | FuseSchool, "Electromagnetic Waves" (508ZsmsIlno) |
| sx-e1-vid2 | AVH Astronomy, see infrared light with your phone (U6MnASsdWUg) |
| sx-e2-vid1 | IAEA, "Making fruit and vegetables last longer with food irradiation" (ohhE0aYGz28) |
| sx-e2-vid2 | LearnersCloud, "Uses of Electromagnetic Waves in 3 Minutes" (RfOyBpCQ6Mc) |
| sx-e2-vid3 | Thomas Leveritt, "How the sun sees you" (o9BqrSAHbTc) |
| sx-e2-vid4 | Launchpad, "Hazards from EM Waves" (sYav5Pfg0eI) |

## Checks

Final run (11 Dec 2026, after the simulations went in), both decks: main check AT STANDARD at 1024x768, 1366x768, 1440x900 and 1277x633. Play-throughs with the bar check BAR OK at 1024x768, 1277x633, 1280x720 and in WebKit with touch (L1 56 states, L2 53 states). Every lab slide opens its simulation on the right part with no start screen and no script errors, records an answer under the right task id, counts it on the slide and closes. Studio test OK for both twins: Save editable copy and Save student copy both keep the simulations byte for byte, and a lab opens in each saved copy. VOICE OK, OPENS OK, FRAMES FIT, LETTERING OK, warp shown, FLICKER FREE, PRESENT OK, story fit clean at six sizes. Published files checked by sha256 against the local builds.

- The WebKit crash fix from the T8 QC (blur taken out of the ten slide-entrance keyframes) is applied to both decks and both twins at build time (fix_blur.py).
- Known kit issue: at 1180x820 the Contents, This or that and Spot the mistake frames have an empty frame box 6 px past the bottom bar. Nothing visible is covered. It comes from the kit's frame sizing, so it will be in every deck that uses these frames.

## Independent review (10 Dec 2026) and what was fixed

A separate reviewer found 11 high, 17 medium and 12 low points across both decks. Fixed: a false size comparison in L1's wavelength feedback, the Perseverance entry speed, the ship context in e1-w2, a new exit question 2 in L1 (no longer repeats the P and Q strip), marks on the your-turn calculations, video question wording, the L2 notes chips (they now wrap on narrow screens), photos on all eight sorter cards, correct answers spread over A to D (L2 had 15 of 16 at A), named waves in place of pronouns in the options, the See Through lab now before the uses steps (explore, then name), the L2 starter model answer no longer gives away 9.3, key-idea lines no longer open with "This" or "It", real Changi Airport photos in the L2 story, and a narrower closing question for the L2 story.

Left for the teacher: the notes-card photo is small at 1024x768 (kit layout, same as the Heat deck), the stems on the slides start "Why ..." where the Hub copies say "Which statement explains why ..." (the longer stems ran past the bottom bar), and exit question 5 returns to the strawberries on purpose (it closes the clash).

## Still to do

- Comic art: prompts in the two "Comic Art Prompts" files.
- Photos that would be better: see "K223 T9 photo to-do".
- Check the six videos play in school before the lesson.
- A real iPad run before class is still worth doing (Safari scrolling, memory, full screen).
