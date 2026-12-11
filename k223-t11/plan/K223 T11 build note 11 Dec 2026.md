# K223 Topic 11 D.C. Circuits: build of 11 December 2026

Build sources: branch `k223-t11-build` of the science-decks repo, folder `k223-t11/` (not merged into main). The branch was made from `k223-t10-build`, so it also carries the T9 and T10 folders as they were on that branch this morning.

Built to the lesson-gold-standard skill, the same way as Topics 8, 9 and 10, from the plan "K223 T11 D.C. Circuits plan 11 Dec 2026" in this project. Mr Cedric was away and asked for no wait, so the rough slide outline was not sent for approval. It is recorded in section 5 of the plan and summarised below.

## What was made

| Item | Link |
|---|---|
| Topic page (links everything below) | https://claude.ai/artifact/QJVeE21wjw4fTFjxhfRp39 |
| Lesson 1, 11.1 Circuit diagrams and 11.2 Series circuits (28 slides) | https://claude.ai/artifact/VdJLpwy9rPgTxzbyLhMFsp |
| Lesson 1 Studio twin | https://claude.ai/artifact/GrrCtqvYQCcfeueAJqbYCD |
| Lesson 2, 11.3 Parallel circuits and 11.4 Effective resistance (29 slides) | https://claude.ai/artifact/A4zXKE7LqujK2BXTcoPjUd |
| Lesson 2 Studio twin | https://claude.ai/artifact/BCknZ28Pj8y9RSb7LMjyA2 |
| Revision guide (how to answer, four parts with the symbols table, two guided calculations, mixed test) | https://claude.ai/artifact/BqEMzMgYz28oeaVmhTeY4C |
| Revision sheet (44 blanks, a box to draw a circuit diagram with the pen, four parts with quick checks, six-question test) | https://claude.ai/artifact/BMggLyFphKaVGVJdHhxkQi |

All are in the K223 row of Decks 2027, marked Partly built because the three labs are still to be built.

Also in this project's claude/ folder: the plan, the two simulation briefs (Circuit Builder, Branch Bench), the game brief (Vault Circuits), the two comic art prompt files and the photo to-do.

## Decisions taken in the build

- **Which topic.** There is no K223 scheme of work or Topic 11 outline in the project's context or in the repo. The MOE 2023 N(A) Science (Physics) syllabus puts "D.C. Circuits" after "Electric Charge and Current of Electricity", and schools' published 5105 schemes order it the same way, so that is Topic 11. Outcomes (a) to (g) are quoted in the plan.
- **Four parts from two headings.** The syllabus has two content headings (Circuit diagrams; Series and parallel circuits). They were split by content into 11.1 Circuit diagrams, 11.2 Series circuits, 11.3 Parallel circuits and 11.4 Effective resistance and whole-circuit calculations. Recheck the numbering against the textbook chapter.
- **Split by content.** Lesson 1 = 11.1 and 11.2. Lesson 2 = 11.3 and 11.4.
- **Stories.** L1: Edward H. Johnson's electric Christmas tree (22 December 1882, 80 hand-wired lamps, William Croffut's report in the Detroit Post and Tribune), General Electric's ready-made strings from 1903, and series strings that went dark when one lamp burnt out. L2: Edison at Drexel, Morgan and Co. at 3 pm on 4 September 1882, 106 lamps in the bank and about 400 in the district, the Pearl Street station's 27-tonne dynamos, and the parallel circuit his team designed. Sources are in the plan.
- **Clashes.** Three: a second lamp in series makes both lamps dimmer (11.2), a second lamp in parallel leaves the first lamp as bright (11.3), and a second 10 Ω resistor in parallel makes the resistance meter read less (11.4). Each has a vote, a video and a Spot the mistake payoff after its key idea. 11.1 opens with a video hook instead of a clash.
- **Outcome (a) says "draw".** The slides ask students to choose between diagrams. Drawing happens in the Circuit Builder lab (its Draw part and task ck-d4) and in the drawing box on the revision sheet, because the engine's whiteboard cannot sit on a staged card. Mr Cedric may want a drawn diagram on a slide too.
- **Left out because they are outside the N(A) syllabus:** thermistors, light-dependent resistors, potential dividers, internal resistance, Kirchhoff's laws by name, and power, the kilowatt-hour and electrical safety (Topic 12). The fuse appears only as a circuit symbol.
- **No textbook or workbook pages** for Topic 11 were available, so coverage is against the syllabus outcomes and description, and the homework pages are plain covers. Recheck coverage when the chapter PDF is added to the project.
- **The kit.** The skill's own copy of the kit was older than the kit artifact (it had no `template/notes-cards/` and older `newlook.css`, `newlook.js`, `studio-run.js` and `framefit.js`), so the build used the kit artifact's files. The skill package should be refreshed from the kit artifact.

## Rough slide outline (recorded, not sent)

Lesson 1: cover (trees in coloured lamps), starter, story (Johnson's Christmas tree), contents, 11.1 part page, video (Cognito, symbols and meters), staged symbols (battery, open switch, variable resistor, fuse, LED, then open switch explained), Circuit Builder (Draw), key idea 1, staged meters (P, Q, R, S), comic "Any minute now.", homework 11.1, 11.2 part page, vote 1, video 2 (bulbs in series), staged series (which circuit, open switch, Christmas lights), Circuit Builder (Series), key idea 2, payoff 1, staged series rules, guided calculation series R and I, guided calculation V = IR and p.d.s adding, comic "Checking lamp 1 of 100.", homework 11.2, notes cards, exit ticket, how sure, ending.

Lesson 2: cover (1882 engraving of Edison's lines), starter, story (Pearl Street), contents, 11.3 part page, vote 2, video 3 (bulbs in parallel), staged parallel (which circuit, lamp unscrewed, sockets), Branch Bench (Parallel), key idea 3, payoff 2, staged parallel rules, comic "Enjoy the dark.", homework 11.3, 11.4 part page, vote 3, video 4 (resistors in parallel on a multimeter), Branch Bench (Whole), key idea 4, payoff 3, guided calculation parallel R and I, guided calculation whole circuit, Vault Circuits game, comic "I'll get sunglasses.", homework 11.4, notes cards, exit ticket, how sure, ending.

## Slide ids, in order

Lesson 1: welcome, c1-starter, mode-investigate (story), sx-contents, sx-c1-p1, sx-c1-vid1, c1-symbols, c1-draw-lab, sx-c1-key1, c1-meters, c1-comic-wire, sx-c1-hw1, sx-c1-p2, sx-c1-vote1, sx-c1-vid2, c1-series, c1-series-lab, sx-c1-key2, sx-c1-pay1, c1-seriesuse, c1-calc1, c1-calc2, c1-comic-lights, sx-c1-hw2, c1-notes, c1-exit, sx-c1-sure, sx-c1-end.

Lesson 2: welcome, c2-starter, mode-investigate (story), sx-contents, sx-c2-p1, sx-c2-vote1, sx-c2-vid1, c2-par, c2-par-lab, sx-c2-key1, sx-c2-pay1, c2-paruse, c2-comic-phone, sx-c2-hw1, sx-c2-p2, sx-c2-vote2, sx-c2-vid2, c2-whole-lab, sx-c2-key2, sx-c2-pay2, c2-calc1, c2-calc2, c2-vault, c2-comic-sun, sx-c2-hw2, c2-notes, c2-exit, sx-c2-sure, sx-c2-end.

## Hub task ids

| Slide | Task ids |
|---|---|
| c1-starter | c1-st1, c1-st2 |
| c1-symbols | c1-y1, c1-y2, c1-y6, c1-y3, c1-y4, c1-y5 (in that order: battery, open switch, variable resistor, fuse, LED, explain) |
| c1-meters | c1-m1, c1-m2, c1-m3 |
| c1-series | c1-s1, c1-s2, c1-s3 |
| c1-seriesuse | c1-u1, c1-u2, c1-u3 |
| c1-calc1 | c1-k1a, c1-k1b, c1-k1c, c1-k1d, c1-k1e |
| c1-calc2 | c1-k2a, c1-k2b, c1-k2c, c1-k2d, c1-k2e |
| c1-notes | c1-n-cell, c1-n-amm, c1-n-vol, c1-n-cur |
| c1-exit | c1-x1, c1-x2, c1-x3, c1-x4, c1-x5 |
| c2-starter | c2-st1, c2-st2 |
| c2-par | c2-p1, c2-p2, c2-p3 |
| c2-paruse | c2-u1, c2-u2, c2-u3 |
| c2-calc1 | c2-k1a, c2-k1b, c2-k1c, c2-k1d, c2-k1e |
| c2-calc2 | c2-k2a, c2-k2b, c2-k2c, c2-k2d, c2-k2e |
| c2-notes | c2-n-sci, c2-n-spd, c2-n-pci, c2-n-ppd |
| c2-exit | c2-x1, c2-x2, c2-x3, c2-x4, c2-x5 |

Live frames log under their own slide ids: votes sx-c1-vote1, sx-c2-vote1, sx-c2-vote2, payoffs sx-c1-pay1, sx-c2-pay1, sx-c2-pay2, how sure sx-c1-sure, sx-c2-sure, and the video questions in sx-c1-vid1, sx-c1-vid2, sx-c2-vid1, sx-c2-vid2.

The engine still carries the parked Chapter 1 slides inside the hidden #l-held block, because the engine's own code looks them up. The Teacher Hub skips them, as in every deck on this engine.

## Labs (Coming soon until Mr Cedric builds them)

| Slide id | Deck | Opens | Task ids the simulation must send |
|---|---|---|---|
| c1-draw-lab | L1, 11.1 | Circuit Builder, ?part=draw | ck-d1, ck-d2, ck-d3, ck-d4, ck-own-draw |
| c1-series-lab | L1, 11.2 | Circuit Builder, ?part=series | ck-s1, ck-s2, ck-s3, ck-s4, ck-own-series |
| c2-par-lab | L2, 11.3 | Branch Bench, ?part=parallel | bb-p1, bb-p2, bb-p3, bb-p4, bb-own-par |
| c2-whole-lab | L2, 11.4 | Branch Bench, ?part=whole | bb-w1, bb-w2, bb-w3, bb-w4, bb-own-whole |
| c2-vault | L2, 11.4 | Vault Circuits (game) | vc-l1, vc-l2, vc-l3, vc-safe, vc-own |

- Each lab slide shows the Heat lab look (`/* lablook */`), a real photo, the card with "Coming soon" in place of the Open button, and the question dots. Its questions stay out of the Hub until the simulation is in.
- The lab blocks (`t11-sim-style`, `t11-sim-run`, and a `t11-sim-XX` blob for each finished simulation) go into the engine before the Studio twin is made, so both Studio saves keep them. The Studio test confirms this for both twins.
- When a student leaves a lab (Back, or a slide change), its iframe is set to about:blank and removed, and only one lab frame can be open at a time. The play-throughs test this with a stand-in simulation (c1-series-lab and c2-whole-lab).
- Simulations open with `?part=` (draw, series, parallel, whole) through the bridge's `window.__SIMQ`.
- WebKit-safe slide entrance: the blur is taken out of the ten entrance keyframes at build time (fix_blur.py), as in T8 to T10.
- To put a finished simulation in: save it as `sims/ck.html`, `sims/bb.html` or `sims/vc.html` on the k223-t11-build branch, add its sha256 in `sims/embed_t11.py`, switch the card to its Open button as was done on the T10 branch, then `sh make.sh L1` and `sh make.sh L2`, and republish.

## Videos (all pass YouTube's oEmbed embed check from the sandbox; availability in Singapore not checked; the watch-for questions were written from the titles, so check them while previewing)

| Slide | Video |
|---|---|
| sx-c1-vid1 | Cognito, "Components, Symbols, Measurements in Circuits" (wfsvM1Obfu8, 3:43) |
| sx-c1-vid2 | Next Generation Science, "Bulbs Arranged in Series, Brightness of Bulbs" (CT_sUpbGdVs, 1:31) |
| sx-c2-vid1 | Next Generation Science, "Bulbs Arranged in Parallel, Brightness of Bulbs" (SqtEbjDHlLs, 1:03) |
| sx-c2-vid2 | electronzap, "How To Multimeter Measure Resistance Parallel Resistors" (f0qVc1NKMVY, 1:02) |

Alternatives for each are in the plan, section 1.

## Checks (11 Dec 2026, final builds)

- Main check AT STANDARD at 1024x768, 1180x820, 1277x633 and 1280x720 on every slide of both decks (re-run on the changed slides after the last fixes).
- Play-throughs with the bar check after every answer, both decks, every staged step (right and wrong answers), every guided calculation with the calculator, the notes cards, the votes, the payoffs and the exit ticket: no script errors at 1024x768, 1180x820, 1277x633 and 1280x720 in Chromium, and at 1024x768 in WebKit with touch (L1 59 states, L2 49 states). 5 of 5 exit questions correct, every task recorded (L1 38, L2 31). BAR OK at every size except the known 1180x820 case below.
- Lab slides: Coming soon card, photo, credit and bridge present on all five, and the lab frame unloads on Back and on leaving the slide.
- Studio test OK for both twins: Save editable copy and Save student copy both keep the lab blocks and cards, and both reopen with no script errors.
- VOICE OK on both decks. FRAMES FIT and story fit clean at all four sizes. OPENS OK, LETTERING OK, FLICKER FREE, PRESENT OK, warp shown.
- Revision guide and sheet open with no script errors and no sideways scroll at 1024x768, 1180x820 and 820x1180, no text under 12 px.

Known, not fixed:
- At 1180x820 the Contents frame and the This or that and Spot the mistake frames have an empty frame box 6 px past the bottom bar. Nothing visible is covered. This is the kit's frame sizing, the same as in T9 and T10.
- On the laptop, an answer button can shimmer by 1 px when the mouse rests exactly on its edge (the kit's hover lift). It made the 1280x720 play-through stall once, and the test now moves the mouse away first.
- Photos checked by eye in the contact sheets only; photofit and steps.js were not run separately (the play-through bar check covers every step).

## Photos

18 free-licence photos from Wikimedia Commons, each credited on its slide (list in plan section 6). Commons and Openverse returned HTTP 429 to the sandbox for most of the build, so the searches ran very slowly and full-size files were taken from the thumbnail host (`tools/getthumb.py`). A few slides use the nearest photo in hand, and the to-do file lists the ones worth replacing (a string of old Christmas lamps, a school circuit kit, Edison's dynamos, an early Edison lamp, and real series and parallel bench set-ups for the payoffs).

## Still to do

- Build Circuit Builder, Branch Bench and Vault Circuits from the three briefs, then embed them (see Labs).
- Comic art: prompts in the two "K223 T11 Lesson N Comic Art Prompts" files. Placeholder stick figures show until then.
- Preview the four videos in school, and check that the watch-for questions match what each video shows.
- Replace the stand-in photos listed in the photo to-do.
- Recheck coverage and the sub-topic numbering against the textbook, and add the workbook pages to the homework slides, when the Topic 11 chapter is in the project.
- An independent reviewer was not run on this build (no subagent was asked for). It is worth running one before the lessons, as was done for T8 and T9.
- A real iPad run before class (Safari scrolling, memory, full screen), and seeing a signed-in student appear in the Teacher Hub (untested).
