# K326 Chapter 2 Kinematics: as built on 11 December 2026

Four lesson decks, each with a Studio twin, a landing page, a revision guide and a fill-in-the-blanks revision sheet, built with the lesson-gold-standard skill and held to the LSS Chapter 10 Heat deck. All decks run on the Lesson 5 engine from the `science-decks` repo in the new look, built the same way as Chapter 1 and carrying over everything the Chapter 1 QC learned. Mr Cedric was away and his main PC was out, so the build used only the `science-decks` repo and artifacts, and nothing waited for his outline approval. Every call made without him is listed under "Decisions to review", so he can undo any of them.

## Where everything is

| Item | Artifact | File |
|---|---|---|
| Landing page | https://claude.ai/artifact/VjcKPkxqoxHn9cenjUpNW2 | K326 Ch2 Landing Page.html |
| Lesson 1 | https://claude.ai/artifact/EgyA4qPLy1yqwUFJkGBx9h | K326-Ch2-L1.html |
| Lesson 1 Studio | https://claude.ai/artifact/TGRVz2eaMkysWhFuL9cYmH | K326-Ch2-L1-studio.html |
| Lesson 2 | https://claude.ai/artifact/DP8fKFCLKXbM9wsSg9BJ3w | K326-Ch2-L2.html |
| Lesson 2 Studio | https://claude.ai/artifact/6H733ThzhuDJWYn4CQViS2 | K326-Ch2-L2-studio.html |
| Lesson 3 | https://claude.ai/artifact/MbGnJkA29zYr6MHkqyfGWG | K326-Ch2-L3.html |
| Lesson 3 Studio | https://claude.ai/artifact/MCbpsBMyJjR9hp6SLvQ2t3 | K326-Ch2-L3-studio.html |
| Lesson 4 | https://claude.ai/artifact/VYeJBQ8FAvWVedBkwpYyE6 | K326-Ch2-L4.html |
| Lesson 4 Studio | https://claude.ai/artifact/Un5ppg7gCzFEigej8NGyE7 | K326-Ch2-L4-studio.html |
| Revision guide | https://claude.ai/artifact/CqBTKsAuwNUUjAiQPeb4pU | K326 Ch2 Revision Guide.html |
| Revision sheet | https://claude.ai/artifact/Au6JKrS1tZz45GSfD8DKUu | K326 Ch2 Revision Sheet.html |

The Decks 2027 launcher row for K326 Topic 2 now opens the landing page and lists every deck, twin, the guide and the sheet (the old Kinematics deck and its Studio copy are kept there as "Old deck" and "Old Studio"). Sources, final files and plan documents are on the `science-decks` repo, branch `k326-ch2-build`, folder `k326-ch2/` (`src/` builds everything with `sh make.sh L1` to `L4`, `decks/` holds the final files, `plan/` the documents). In this project: the four simulation and game briefs, the coverage file and the questions as built, under `K326 Chapter 2/`.

## What the chapter was built from

- No K326 scheme of work, textbook, workbook or slide outline for Chapter 2 is in the project's context folder. The chapter after Chapter 1 (Measurement) in the 5086 syllabus order is Topic 2, Kinematics, outcomes (a) to (i).
- The department's Sec 3 compiled lesson notes (Chapter 2 Kinematics, notes 2.1 to 2.3, paragraphs 1 to 44) stand in for the textbook, as they did for Chapter 1. `K326 Chapter 2 coverage.md` maps every paragraph to the slide that teaches it: 44 of 44 items covered, outcomes 9 of 9.
- Mr Cedric's outline approval was not waited for, as asked. The rough outline below is the one built.

## Rough outline (as built, one line per slide)

Every lesson opens the same way: cover (chapter number and name only, real photo, Start), starter (one check of what the lesson builds on and one open question on its main misconception), the story (one beat per tap), then the Contents slide made by the Studio runtime from the Part slides. Part numbers run 2.1 to 2.8 across the chapter so each Contents slide lists its own lesson's parts.

### Lesson 1: What is the difference between speed and velocity? (deck id g3c-ch2-l1), outcomes (a), (b), 24 slides

Story: Douglas "Wrong Way" Corrigan, 17 July 1938, who flew from New York to Ireland after following the wrong end of his compass needle.

- `welcome` cover. `m1-starter` vector check (2 m/s due east) and the one-lap question. `mode-investigate` the Corrigan story. `sx-contents`.
- `sx-m1-p1` 2.1 What is the difference between distance and displacement?
- `m1-dist` staged learning: kinematics, distance, displacement, signs, Examples 2 to 5 from the notes, with track drawings.
- `m1-lab-walk` lab: Walk the Line, scene distance (Coming soon).
- `sx-m1-key1` key idea: displacement. `sx-m1-vid1` video (EarthPen, Distance and displacement). `m1-comic-lap` comic. `m1-sort` sorter, distance or displacement (6 cards with photos). `sx-m1-hw1` homework cover.
- `sx-m1-p2` 2.2 What is the difference between speed and velocity?
- `m1-speed` staged learning: speed, velocity, average speed and average velocity, the sign of a velocity, a change in direction, the ball on a string.
- `m1-calc` guided calculation: Ben's walk (80 m, 40 m, 80 m in 5.0 minutes, 0.67 m/s and 0.13 m/s), then the jogger.
- `m1-lab-velo` lab: Walk the Line, scene velocity (Coming soon).
- `sx-m1-key2` key idea: velocity. `sx-m1-vid2` video (FuseSchool, Speed, distance and time). `m1-comic-way` comic. `sx-m1-hw2` homework cover.
- `m1-notes` notes cards. `m1-exit` exit ticket (4 items with photos). `sx-m1-sure` How sure. `sx-m1-end` ending back to Corrigan.

### Lesson 2: How do we measure how quickly velocity changes? (g3c-ch2-l2), outcomes (c), (d), 25 slides

Story: John Paul Stapp on Sonic Wind No. 1, 10 December 1954, 1017 km/h to rest in 1.4 s.

- `welcome`, `m2-starter`, `mode-investigate` (Stapp), `sx-contents`.
- `sx-m2-p1` 2.3 What does an acceleration of 5 m/s² actually mean?
- `m2-acc` staged learning: acceleration, a = (v − u) ÷ t, the meaning of 5 m/s², uniform and non-uniform.
- `m2-lab-accel` lab: Motion Track, scene accel (Coming soon).
- `sx-m2-key1` key idea. `sx-m2-vid1` video (FuseSchool, Acceleration). `m2-calc1` guided calculation: MRT train 0 to 20 m/s in 25 s (0.80 m/s²), then the cyclist (1.2 m/s²). `m2-comic-rev` comic. `sx-m2-hw1` homework cover.
- `sx-m2-p2` 2.4 What does a negative acceleration mean?
- `sx-m2-vid2` video: the 1954 Stapp sled film. `m2-neg` staged learning: deceleration, the bus stopping (−3.0 m/s²), directions of velocity and acceleration, the sprinter.
- `m2-calc2` guided calculation: final velocity from an acceleration (24 m/s), initial velocity (12 m/s).
- `m2-lab-brake` lab: Motion Track, scene brake (Coming soon).
- `sx-m2-key2` key idea. `m2-sort` sorter, speeding up, slowing down or constant velocity (6 cards with photos). `m2-comic-brake` comic. `sx-m2-hw2` homework cover.
- `m2-notes`, `m2-exit` (the last item returns to Stapp: 280 m/s to rest in 1.4 s, 200 m/s²), `sx-m2-sure`, `sx-m2-end`.

### Lesson 3: What can motion graphs tell us? (g3c-ch2-l3), outcomes (e), (f), (g), 26 slides

Story: Usain Bolt, Berlin, 16 August 2009, 9.58 s, and his 20 m split times.

- `welcome`, `m3-starter`, `mode-investigate` (Bolt), `sx-contents`.
- `sx-m3-p1` 2.5 What does the gradient of a distance-time graph tell us?
- `sx-m3-vote` clash commit: a distance-time line that slopes downwards (slowing down, or walking back at a steady speed?). `sx-m3-vid0` reveal video (Kendall Ponder, motion detector).
- `m3-dt` staged learning: what a distance-time graph shows, the gradient gives the speed, the shapes for rest, uniform speed, back towards the start, speeding up and slowing down, Bolt's splits plotted.
- `m3-lab-dt` lab: Motion Track, scene dt with Plot mode (Coming soon).
- `sx-m3-key1` key idea. `sx-m3-pay` clash payoff (spot the mistake). `sx-m3-vid1` video (Cognito, Distance-time graphs). `m3-comic-hill` comic. `sx-m3-hw1` homework cover.
- `sx-m3-p2` 2.6 What does the shape of a speed-time graph tell us?
- `m3-st` staged learning: the speed-time shapes, the gradient gives the acceleration, the drive to work (Example 16).
- `m3-lab-st` lab: Motion Track, scene st (Coming soon).
- `sx-m3-key2` key idea. `sx-m3-vid2` video (FuseSchool, Velocity-time graphs). `m3-sort` sorter, four graph shapes (7 cards). `m3-comic-flat` comic. `sx-m3-hw2` homework cover.
- `m3-notes`, `m3-exit`, `sx-m3-sure`, `sx-m3-end`.

### Lesson 4: How far does it travel, and how do things fall? (g3c-ch2-l4), outcomes (h), (i), 27 slides

Story: Eliud Kipchoge, Vienna, 12 October 2019, 42.195 km in 1:59:40 at an almost steady speed.

- `welcome`, `m4-starter`, `mode-investigate` (Kipchoge), `sx-contents`.
- `sx-m4-p1` 2.7 How do we find the distance travelled from a speed-time graph?
- `m4-area` staged learning: area for a uniform speed (rectangle), for a uniform acceleration (triangle), for different motions.
- `sx-m4-key1` key idea. `sx-m4-vid1` video (FuseSchool, Area under velocity-time graphs).
- `m4-calc1` guided calculation (Example 17): 0 to 20 m/s in 8.0 s then 20 m/s until 20 s: 2.5 m/s², 80 m, 240 m, 320 m, 16 m/s; then braking from 20 m/s at 5.0 m/s² (4.0 s, 40 m).
- `m4-comic-area` comic. `m4-lab-stop` game: Stop on the Line (Coming soon). `sx-m4-hw1` homework cover.
- `sx-m4-p2` 2.8 Do heavier objects fall faster?
- `sx-m4-vote` clash commit: bowling ball and feathers in a vacuum chamber. `sx-m4-vid0` reveal video (BBC Human Universe, Brian Cox at NASA's Space Power Facility).
- `m4-ff` staged learning: free fall in a vacuum, g about 10 m/s², the object thrown upwards.
- `m4-lab-drop` lab: Drop Lab (Coming soon).
- `sx-m4-key2` key idea. `sx-m4-pay` clash payoff. `sx-m4-vid2` video (NASA, Apollo 15 hammer and feather). `m4-calc2` guided calculation: stone falling for 4.0 s (40 m/s, 80 m), then 2.5 s. `m4-comic-drop` comic. `sx-m4-hw2` homework cover.
- `m4-notes`, `m4-exit`, `sx-m4-sure`, `sx-m4-end`.

## Topic plan in brief

- **Stories (one per lesson):** Corrigan (a speed without the right direction), Stapp (a huge deceleration), Bolt (where the distance-time graph is steepest), Kipchoge (a flat speed-time line and the area under it). Each returns in the exit ticket and the ending.
- **Clashes (2):** the downward-sloping distance-time line (Lesson 3), the bowling ball and feathers in a vacuum (Lesson 4). Each is committed before any explanation, revealed by video, and closed by a payoff after the key idea.
- **Videos (10):** listed in the outline above. All IDs returned oEmbed 200 (embeddable) from the sandbox. Claude cannot watch videos, and the sandbox could not read the watch pages, so length, SG availability and the exact content of each are still to be previewed by Mr Cedric.
- **Comics (8, two per lesson):** each aimed at a part's commonest misconception. Placeholder stick figures until the art is made. Prompts are in each lesson's `K326 Ch2 LN Comic Art Prompts.md` and inside each deck.
- **Misconceptions:** K1 distance and displacement are the same. K2 a constant speed means a constant velocity. K4 a negative displacement or velocity means less or slower. K5 a fast object has a large acceleration. K6 a deceleration means moving backwards. K7 a distance-time graph is a picture of the route. K8 a downward distance-time line means slowing down. K9 a horizontal speed-time line means at rest. K10 heavier objects fall faster. K11 the area under a speed-time graph gives the acceleration. K12 at the top of a throw the acceleration is zero.
- **Sentence frames:** "Displacement is the length between the initial and final positions of an object, in a specified direction." "Velocity is the rate of change of displacement." "Acceleration is the rate of change of velocity." "An acceleration of 5 m/s² means that the velocity increases by 5 m/s every second." "When an object slows down, its velocity and its acceleration are in opposite directions." "The gradient of a distance-time graph gives the speed of the object." "The gradient of a speed-time graph gives the acceleration of the object." "The area under a speed-time graph gives the distance travelled." "The acceleration of free fall for a body near to the Earth is constant and is approximately 10 m/s²."
- **Homework:** a simple cover after each concept, because the K326 workbook pages are not in the project.

## Simulations and games (briefs written, Coming soon cards on the slides)

| Name | Kind | Lab slides | Task ids |
|---|---|---|---|
| Walk the Line | simulation | L1 `m1-lab-walk` (?scene=distance), `m1-lab-velo` (?scene=velocity) | m1-wl-1 to m1-wl-7 |
| Motion Track | simulation | L2 `m2-lab-accel` (?scene=accel), `m2-lab-brake` (?scene=brake), L3 `m3-lab-dt` (?scene=dt), `m3-lab-st` (?scene=st) | m2-mt-1 to m2-mt-6, m3-mt-1 to m3-mt-7 |
| Drop Lab | simulation | L4 `m4-lab-drop` | m4-dl-1 to m4-dl-5 |
| Stop on the Line | points game | L4 `m4-lab-stop` | m4-st-1 to m4-st-4 |

Each brief (in this project and in `k326-ch2/plan/briefs/`) has the outcomes and misconceptions, what is on screen, the checked numbers, every question with its task id and feedback, what makes it fun, the iPad rules 1 to 37 and scaffolding rules S1 to S26 in full, the bridge messages, and a build prompt to paste. The embed machinery is ready in `src/sims/embed_k2.py` (empty `FILES` and `LABS` until the files come back), using the Chapter 1 approach: each lab is embedded with `srcdoc` and registered in the twin's stored source so both Studio saves keep it, Back sends `{type:'pause'}`, reopening sends `{type:'resume'}`, and leaving the lab slide unloads the frame. The lab slides carry the Heat lab look.

## Slide ids and task ids

Hub tasks per deck, read from each built deck: Lesson 1 37, Lesson 2 35, Lesson 3 30, Lesson 4 31 (133 in all). Every task with its slide, outcome, question and answer is in `K326 Ch2 questions as built.md`. Task ids by slide:

- L1: `m1-starter` m1-st1, m1-st2. `m1-dist` m1-d1 to m1-d8. `m1-sort` m1-sort-1 to m1-sort-6. `m1-speed` m1-s1 to m1-s6. `m1-calc` m1-c1 to m1-c7. `m1-notes` m1-n1 to m1-n4. `m1-exit` m1-x1 to m1-x4.
- L2: `m2-starter` m2-st1, m2-st2. `m2-acc` m2-a1 to m2-a6. `m2-calc1` m2-c1 to m2-c5. `m2-neg` m2-n1 to m2-n5. `m2-calc2` m2-d1 to m2-d3. `m2-sort` m2-sort-1 to m2-sort-6. `m2-notes` m2-n-a, m2-n-u, m2-n-nu, m2-n-d. `m2-exit` m2-x1 to m2-x4.
- L3: `m3-starter` m3-st1, m3-st2. `m3-dt` m3-t1 to m3-t7. `m3-st` m3-v1 to m3-v6. `m3-sort` m3-sort-1 to m3-sort-7. `m3-notes` m3-n1 to m3-n4. `m3-exit` m3-x1 to m3-x4.
- L4: `m4-starter` m4-st1, m4-st2. `m4-area` m4-r1 to m4-r5. `m4-calc1` m4-c1 to m4-c7. `m4-ff` m4-f1 to m4-f5. `m4-calc2` m4-g1 to m4-g4. `m4-notes` m4-n1 to m4-n4. `m4-exit` m4-x1 to m4-x4.
- Votes (logged to the Hub as choices): `sx-m3-vote`, `sx-m4-vote`.

## Carried over from the Chapter 1 QC

- WebKit-safe slide entrance: `fix_blur.py` removes `filter:blur` from every slide-entrance keyframe in both files of every deck.
- Labs registered in the twins' stored source, the Heat lab look, pause on Back and unload on leaving: built into `embed_k2.py` and `bridge_k2.js`, ready for the four labs.
- Four-option MCQs built on real misconceptions, with feedback as hint questions. Sorter cards, which go into the sorter's bins, are the only exception.
- Every point in the department notes covered (`coverage.md`).
- Story facts checked against real sources (below).
- Story headlines kept short so each beat sits in two lines, with the detail in the sub-line.
- Photos on sorter cards (fourth item of each card), with placeholders where a photo is still to find.
- The unit glue script (a number never splits from its unit) and the compact calculator on short laptop windows.
- The engine's answer-record title now says Chapter 2 (`post_k2.py`).

## Story and fact sources

- Corrigan: US National Park Service (Floyd Bennett Field), This Day in Aviation, IrishCentral. Took off at 5:15 a.m. on 17 July 1938, landed at Baldonnel near Dublin after 28 h 13 min, flew at a little over 100 mph, said he followed the wrong end of the compass needle.
- Stapp: US Air Force (af.mil) and Smithsonian. 10 December 1954, Holloman, 632 mph (1017 km/h) in about 5 s, stopped in 1.4 s, broken ribs and wrists, temporarily blinded, later campaigned for car seat belts. 280 m/s to rest in 1.4 s gives 200 m/s² in the exit ticket.
- Bolt: Guinness World Records (9.58 s, Berlin, 16 August 2009) and the IAAF biomechanics splits (2.89, 4.64, 6.31, 7.92, 9.58 s at 20 m intervals; 60 m to 80 m in 1.61 s, about 12.4 m/s; reaction time 0.146 s).
- Kipchoge: World Athletics (1:59:40.2 on 12 October 2019 in Vienna's Prater, 41 pacesetters, a laser car setting 2:50 per km) and CBS (not an official record).
- Vacuum chamber: NASA (Space Power Facility, Plum Brook Station) and BBC Human Universe.
- Apollo 15: NASA (2 August 1971, hammer 1.32 kg, feather, about 1.6 m drop).
- Clash, comic and calculation numbers checked by calculation.

## Photos

Photos come from free-licence sources the sandbox could reach (Wikimedia Commons with slow retries, NASA). No photo of a real public figure is used: the stories show the aeroplane (Curtiss Robin), the rocket sled, the Olympiastadion and the Prater road. 15 photos are in, each credited under it; 21 are still grey "Photo to come" cards that say what they must show. The list, with credits and where to look, is `Photo to-do.md`. No question depends on a photo for its values, so no Canva images were needed.

## Revision guide and sheet

- Revision guide: command words, answer chains, two worked examples, eight sections (2.1 to 2.8: can-do list, points, sentence frame, photos, common mistakes, practice with feedback), a guided calculation with the calculator (the Example 17 car), and a mixed test that ends with the notes' Example 19 as a challenge.
- Revision sheet: AES worksheet house style, one sub-topic per A4 page (8 pages and a test page, 9 pages in all), 61 blanks, a quick check per page, and an exit ticket. Footer K326/CH2/REV/27, header Science (Physics).

## Checks

All on the final files, one browser and one screen size at a time.

| Check | Result |
|---|---|
| Kit main check (checks.js) at 1024 x 768 and 1277 x 633, every slide | AT STANDARD, all four lessons. It first flagged the guided calculations (`m1-calc`, `m2-calc1`, `m2-calc2`, `m4-calc1`, up to 30 px under the bar in the Chrome window) and the notes cards (`m3-notes` 1 px, `m4-notes` 5 px); all fixed and rechecked at every size |
| Voice (voicecheck) | VOICE OK, all four lessons |
| Story fit at 900 x 640, 1024 x 768, 1180 x 820, 1277 x 633, 1280 x 720, 1366 x 768, 1440 x 900, 1920 x 1080 | Nothing off-screen or overlapping, all four lessons |
| Picture fit, frame fit, flicker | PICTURES FIT, FRAMES FIT, FLICKER FREE, all four lessons |
| Presenter view (present) | Every slide reached (24, 25, 26, 27), PRESENT OK |
| Opens, comic lettering, warp | OPENS OK, LETTERING OK, warp shown on every deck |
| Play-through in Chromium at 1277 x 633: every wrong answer, then the right one, the bar checked after every answer | PLAY OK, all four lessons (128, 120, 109, 112 states), no script errors |
| Play-through in WebKit (the iPad engine) with touch at 1024 x 768 | PLAY OK, all four lessons, no crash, no script errors |
| Studio test on every twin (open the Studio, change a key idea, hide a slide, Save editable copy and Save student copy, reopen both) | STUDIO TEST OK, all four twins, Contents kept, Coming soon lab cards kept |
| Revision guide at 1024 x 768, 820 x 1180, 1280 x 720 | 44 options all with feedback, 10 model answers, 5 of 5 calculation steps, no script errors. Smallest text 12.5 px |
| Revision sheet | 61 blanks, all 8 part checks correct when filled, 9 pages each inside A4 in print. Photo credits (9.5 px) and the footer (11 px) are under 12 px, as in the house template |
| Landing page | All 10 links, no script errors |

Two faults the play-throughs found and that are fixed in the final files:

- The unit glue script (a number never splits from its unit) also changed the text inside the decks' JSON blocks. It now skips script, style and textarea text.
- On a notes card whose answer chip carries a unit (`m4-n4`, "10 m/s²"), the glue's non-breaking space made the right chip count as wrong. The notes check now reads chip text with plain spaces. **The same glue script came from the Chapter 1 QC, so Chapter 1 (and any deck with the glue and a unit on a notes chip) may have the same fault. Worth a check.**

## Polish pass (separate critic, screenshots only)

A separate critic agent saw only screenshots of every slide at 1024 x 768 and a Chapter 1 reference deck (already compared with the Heat deck; the Heat deck itself could not be reached from the sandbox). Its report is in `k326-ch2/plan/polish/CRITIC.md`.

| Slide type | Critic score (lowest of three lenses, out of 10) |
|---|---|
| Cover | 5 |
| Story beat | 5 |
| Contents | 6 |
| Part title | 5 |
| Staged question | 5 |
| Lab slide (Coming soon) | 4 |
| Guided calculation | 4 |
| Key idea | 6 |
| Spot the mistake | 6 |
| This-or-that vote | 3 |
| Video | 6 |
| Sorter | 5 |
| Notes cards | 5 |
| Exit ticket | 5 |
| How sure | 6 |
| Ending | 6 |

Changes made from the report, then checked again (not rescored):

- The worst slide, the Lesson 4 vote, had its last question line under the option cards. The question is now three lines ("A bowling ball and some feathers are dropped together in a huge chamber with all the air pumped out. Which lands first?") and clears the cards.
- "distance-time", "speed-time", "velocity-time" and "displacement-time" never split at the hyphen.
- "Coming soon" on lab slides is a quiet label with a clock sign, not a dashed pill that looks like a button.
- Readings tables keep their first column on one line.
- The Chapter 1 QC's look fixes (the Heat question-card block and the polish CSS) are part of the build (`qc_heatfit.css`, `qc_polish.css`).
- Endings have a short headline with the detail in a sub-line.

Left for Mr Cedric's eye: the guided calculation's question card still stretches to the calculator's height (the Heat layout), the cover's one-word title leaves the left column empty, the staged-question definition line is bold where the reference is muted, the exit ticket's "Revise this lesson" control (engine), and the lab slides' stand-in photos until each lab's opening screen exists. No slide type reached 8, as in Chapter 1.

## Decisions to review

- **Chapter and parts.** Kinematics was taken as Chapter 2 from the syllabus order, split into four lessons by content: distance, displacement, speed and velocity; acceleration; motion graphs; area and free fall. Part numbers run 2.1 to 2.8 across the chapter.
- **Notes as the textbook.** The department notes stand in for the textbook and workbook. Homework pages are covers until the workbook pages arrive.
- **Example 19 left out of the slides.** The syllabus limits outcome (h) to motion in one direction, so the negative-velocity graph (notes ¶39) is only the revision guide's challenge question.
- **Some notes examples were given new values** so the numbers are realistic or fit the slide (an MRT train in place of the bus at 30 m/s, a bus stopping from 15 m/s in place of 50 m/s, a stone falling for 4.0 s in place of 12 s, a car braking from 20 m/s in place of 1.5 m/s). The method is the same in each case. They are listed in `coverage.md`.
- **Guided calculation tables trimmed to two rows,** and three captions shortened, so every card fits at 1024 x 768 and in the 1277 x 633 Chrome window.
- **Notes card titles.** In Lesson 3 the cards are titled just "Graph 1" to "Graph 4" (the drawing labels each axis), and Lesson 4 card 2 is "Part 2: uniform acceleration", so the cards fit above the bar in the Chrome window.
- **Compact calculator on short windows.** On screens 680 px tall or less the calculator uses the five-column layout with the tall = key, the same layout the kit already uses on narrow screens.
- **No public-figure photos.** Corrigan, Stapp, Bolt and Kipchoge are named in the stories but never shown.
- **Videos are unverified for Singapore** and were not watched. Their two questions were written from each video's title and channel. Please preview all ten.
- **Comics are placeholders,** and the comic art prompts are ready.
- **The parked engine slides** (`quantity`, `magnitude` and others) still sit hidden in every deck with their old tasks (`qty-1` to `mag-3`), as in Chapter 1. They are not in the Hub manifest and never shown. `trim_engine.py` keeps them because the engine code reaches into them at load.

## Still left

- Mr Cedric builds Walk the Line, Motion Track, Drop Lab and Stop on the Line from the briefs. Then each is tested to the iPad rules and embedded with `embed_k2.py`.
- 21 photos still to find (see `Photo to-do.md`).
- Comic art, video previews, and the workbook pages for the homework pages.
- A real iPad check.
