# Game brief: Vault Circuits (K223 Topic 11, part 11.4)

Written 11 December 2026 to the lesson-gold-standard skill, section 10. This is the topic's winnable points game, where the science is the mechanic. Mr Cedric builds it himself from the build prompt in section 9, then gives the file back. Claude tests it to the rules in the appendices and puts it into Lesson 2 on the lab slide `c2-vault`. Until then the slide shows the lab card with "Coming soon".

## 1. Why it is needed

The formulas for effective resistance in series and in parallel, and R = V ÷ I for a whole circuit, are easy to recite and hard to use. In this game every lock of the bank vault opens only when exactly the right current flows through it. The student must work out the effective resistance the lock needs from the battery's p.d. and the target current, then build that resistance from a drawer of resistors, in series, in parallel or both. The lesson's story is a bank (Drexel, Morgan and Co. in 1882), so the game is set in its vault.

## 2. What students must learn from it

Syllabus outcomes (N(A) Science (Physics) 2023, Topic 11 D.C. Circuits), quoted:

- (f) "recall and apply the formulae for the effective resistance of a number of resistors in series and in parallel to new situations or to solve related problems"
- (g) "recall and apply the relevant relationships, including R = V / I and those for current, potential differences and resistors in series and in parallel circuits, in calculations involving a whole circuit"

Frames used in feedback: F7 (R = R₁ + R₂), F12 (1/R = 1/R₁ + 1/R₂, smaller than the smallest), F13 (adding a resistor in parallel decreases the effective resistance, so the current increases), and R = V ÷ I.

Misconceptions it must break: M6 (adding a resistor always increases the effective resistance) and M3 (a cell supplies the same current whatever is connected to it).

## 3. The idea in one line

You are the bank's electrician on the night of the grand opening: each lock on the vault door opens only at its exact current, and you have a drawer of resistors, a battery and three fuses.

## 4. What is on screen

Full screen, landscape first, the vault taking at least 60 % of the width, one collapsible side panel (Steps, Results, Questions) and a compact bottom tray (iPad rules 1 to 6).

- **The vault door.** A large round steel door with three locks for the level, each lock a small dial with a lamp. One lock is active at a time. Its card says, in words, the battery's p.d. and the current the lock needs ("Lock 2. Battery 6.0 V. This lock opens at 1.5 A.").
- **The board.** Two places in series in front of the active lock: place S (one or two resistors one after another) and place P (up to three resistors side by side, in parallel with each other). Either place may be left empty and joined by a plain wire. Tap a resistor in the drawer, then tap a place (or drag). The circuit diagram of the board is drawn live beside it in textbook symbols.
- **The drawer.** The resistors for the level, each drawn with its coloured bands and its value printed beside it, and a count of how many are left.
- **Try the lock.** "Try the lock" switches the battery on. Only then does the ammeter on the lock show the current, to 0.01 A. If the current equals the target (within 1 %), the lock turns with a clunk and goes green. If it is smaller, the lock stays shut and the line says "Not enough current. The lock stays shut." If it is more than the target, the lock's fuse blows with a pop, one fuse is lost and the line says "Too much current. The fuse has blown." The effective resistance is never shown on screen.
- **Score bar** (inside the visible screen, rule 21): points, fuses left (three), level, and locks opened.
- **Tray groups:** "Board" (Clear S, Clear P, each with Undo), "Try" (Try the lock), "Help" (Hint), "Time and reset" (Restart the level with Undo).
- **Results tab:** every try: the arrangement as a small diagram, the current, and open, shut or fuse blown.

## 5. The numbers

The lock and the wires have no resistance. The current is I = V ÷ R, where R is the effective resistance of place S and place P in series.

| Level | Battery | Lock | Current needed | Effective resistance needed (never shown) | Drawer for the level | One arrangement that works |
|---|---|---|---|---|---|---|
| 1 Series | 6.0 V | 1 | 0.50 A | 12 Ω | 2.0, 4.0, 6.0, 8.0, 12, 12 Ω | 4.0 and 8.0 in S, or 12 in S |
| 1 Series | 6.0 V | 2 | 0.25 A | 24 Ω | the same drawer, refilled | 12 and 12 in S |
| 1 Series | 6.0 V | 3 | 1.0 A | 6.0 Ω | the same drawer, refilled | 2.0 and 4.0 in S, or 6.0 in S |
| 2 Parallel | 6.0 V | 1 | 1.0 A | 6.0 Ω | 4.0, 4.0, 6.0, 8.0, 8.0, 12, 12 Ω, place S switched off | 12 and 12 in P |
| 2 Parallel | 6.0 V | 2 | 1.5 A | 4.0 Ω | the same drawer, refilled | 8.0 and 8.0 in P, or 6.0 and 12 in P |
| 2 Parallel | 6.0 V | 3 | 3.0 A | 2.0 Ω | the same drawer, refilled | 4.0 and 4.0 in P |
| 3 Both | 12 V | 1 | 2.0 A | 6.0 Ω | 2.0, 4.0, 4.0, 4.0, 6.0, 8.0, 12, 12 Ω, and the lock needs at least one resistor in P and one in S | 4.0 in S, 4.0 and 4.0 in P |
| 3 Both | 12 V | 2 | 1.0 A | 12 Ω | the same drawer, refilled | 6.0 in S, 12 and 12 in P |
| 3 Both | 12 V | 3 | 3.0 A | 4.0 Ω | the same drawer, refilled | 2.0 in S, 4.0 and 4.0 in P |

- The 1 % check is |I − target| ≤ 0.01 × target. A fuse blows only when I is more than the target by more than 1 %.
- No control starts at an answer: the board starts empty for every lock, and no resistor is placed for the student.
- Points: 100 for a lock opened on the first try, 60 on the second, 30 after that, and 20 more for using the fewest resistors that can open it. A level is passed when its three locks are open. Losing all three fuses restarts the level with fresh fuses and keeps the points already won.
- Win: when all nine locks are open, the vault door swings open with a short animation and the final score.
- Hint (costs 20 points, one per lock): asks a question about the step, never gives the value ("What effective resistance gives 1.5 A from 6.0 V?", "Is the effective resistance of resistors in parallel larger or smaller than the smallest resistance?").
- The change-the-answer test: if a lock's target current is changed in the code, nothing else on screen moves with it. Only the card's words change.

## 6. The questions

One at a time in the Questions tab, with the evidence still on screen (rules 18 and S21). Store them in one top-level array in the file, `const Q=[...]`, each item `{id, part, type:'mc'|'num'|'open'|'auto', stem, opts, ans, why, model}`. Report each answer with `postMessage({type:'lss-sim-answer', taskId, answer, correct})`. In `?teacher=1` show every model answer. The task ids must stay exactly as below.

| Task id | Type | Question | Answer, and feedback |
|---|---|---|---|
| vc-l1 | auto | Sent when level 1 is passed: "Level 1 passed in N tries, M fuses lost." | correct true. |
| vc-l2 | auto | Sent when level 2 is passed, in the same words. | correct true. |
| vc-l3 | auto | Sent when level 3 is passed, in the same words. | correct true. |
| vc-safe | mc | A lock needs a current of 1.5 A from a 6.0 V battery. Which arrangement opens it? A Two 8.0 Ω resistors in parallel. B Two 8.0 Ω resistors in series. C One 2.0 Ω resistor. D One 12 Ω resistor. | A (4.0 Ω). B: 16 Ω gives 0.375 A, so the lock stays shut. C: 2.0 Ω gives 3.0 A, so the fuse blows. D: 12 Ω gives 0.50 A. Correct: "Tell your partner how you knew." |
| vc-own | open | A student needs an effective resistance of 3.0 Ω but has only 6.0 Ω resistors. Describe how the student can connect the resistors. [2] | Model: Connect two 6.0 Ω resistors in parallel. 1/R = 1/6.0 + 1/6.0, so R = 3.0 Ω. |

vc-safe and vc-own are asked once the game is won (or from the Questions tab at any time). Wording follows the teacher's voice (VOICE.md).

## 7. What makes it fun

- The vault: a heavy round door, each lock turning with a clunk and a click, the door swinging open at the end with light spilling out. Gold coins drop into the score bar for each lock.
- The tension of the fuses: three small glass fuses in the score bar, each blowing with a pop and a puff of smoke when the current is too large.
- Stars for each level (three stars: no fuse lost and every lock on the first try).
- A "Night shift" mode after the game is won: random locks (targets that can be made from the drawer), against a 60-second clock, for a high score kept on the device.
- Sound on every action, with a mute button.

## 8. Rules it must meet

- Its own single HTML file, offline, no outside libraries or fonts loaded from the web. Name: `K223-T11-Game-VaultCircuits.html`.
- Full screen button. Fills the lab overlay when not full screen. Works on iPads at 1180 x 820 and 1024 x 768 landscape and 820 x 1180 portrait, and on the teacher's laptop at 1280 x 720 (full screen) and 1277 x 633 (Chrome window), by touch and by mouse.
- Every rule in Appendix A (iPad rules 1 to 37, rule 21 for games) and Appendix B (scaffolding rules S1 to S26 and the four review questions). The first screen shows the aim "Open every lock of the vault with exactly the right current." and one amber first action, "Start level 1". Level 1 starts with one worked lock in the Steps tab (the student watches 4.0 Ω and 8.0 Ω in series make 12 Ω and 0.50 A), then the support fades: level 2 has step names only, level 3 has none.
- The game is won only through the science. Nothing on screen is worked out from the answer, no control starts at an answer, and the resistor names give only their own values.
- Accurate drawing (figure-accuracy): the diagram always matches the board, and every current agrees with section 5.
- House look: night sky, Bricolage Grotesque headings, Nunito Sans text (embedded), amber (#F2B84B) only for the next press.
- Answers: `postMessage` as in section 6, stable task ids, answers kept on the device when opened alone, `?teacher=1` shows model answers and lets the teacher skip a level.
- The game must stop its animation loop when it is hidden or when its frame has zero size, because the deck unloads the game's frame when the student goes back to the slides.
- Animation at 60 frames a second on a school iPad. Loops stop after three cycles when idle. Nothing is revealed on a timer.

## 9. The build prompt

Copy everything below the line, including Appendix A and Appendix B, into your builder (for example a chat with the /simforge skill). When the file is finished, give it back and Claude tests it and puts it into the deck.

---

Build one offline single-file HTML game called `K223-T11-Game-VaultCircuits.html` for Sec 4 G2 Science (Physics), K223 Topic 11 D.C. Circuits. Follow sections 2 to 8 of this brief exactly, including every value in section 5 and every question, answer and feedback line in section 6, word for word.

The player opens the locks of a bank vault. Each lock needs an exact current from a battery (the card states the p.d. and the current in words). The player builds a resistance on a board with place S (up to two resistors in series) and place P (up to three resistors in parallel), in series with each other, from a drawer of resistors with printed values, by tap (or drag). The circuit diagram of the board is drawn live beside it. "Try the lock" switches on the battery and only then shows the current (I = V ÷ R from the board's effective resistance, which is never shown). Within 1 % of the target, the lock opens. Too small, it stays shut. Too large, a fuse blows (three fuses per level). Three levels of three locks: series only (6.0 V), parallel only (6.0 V), both (12 V, at least one resistor in each place), with the drawers and targets in section 5. Points, stars, a short worked example that fades, hints that ask questions and never give values, a winning vault-door animation, and a Night shift mode after the win.

Put the questions of section 6 in one array `const Q=[...]` with fields `{id, part, type, stem, opts, ans, why, model}`, shown in the Questions tab beside the evidence, never covering it. The panel minimises to a chip and returns as a draggable floating window. Report each answer, and each level passed, with `postMessage({type:'lss-sim-answer', taskId, answer, correct})`. Keep progress and answers on the device, through rotation and panel changes. With `?teacher=1`, show every model answer and a "Skip level" button. Sound with a mute button, a full screen button, tap alternatives to every drag, and the house look (night sky, embedded Bricolage Grotesque and Nunito Sans, amber #F2B84B only for the next press). Stop the animation loop when the page is hidden or the frame is 0 x 0.

Meet every rule in Appendix A and Appendix B below. They are part of this prompt. Then test with touch at 1180 x 820, 1024 x 768 and 820 x 1180, and with a mouse at 1280 x 720 and 1277 x 633, in a real browser and once in WebKit: every lock opened, a fuse blown on purpose, a level restarted after three fuses, the vault won, both questions right and wrong, the panel minimised and restored, full screen on and off, every Undo, rotation keeping progress, no script errors. Change one target current in the code and check that nothing else on screen moves with it. Report what was tested, what was not, and answer the four review questions for each stage.


## Appendix A. The iPad standard, rules 1 to 37 (copied in full from the lesson-gold-standard skill, 6 December 2026)


Students use these on iPads. On 6 December 2026 the teacher shared a review of the Rod Race simulation (LSS Chapter 10.4) and asked for it to become the standard for every simulation and game. The review's main point: "this looks designed for a wide desktop screen: on an iPad, the experiment, instructions and questions will compete for space. Simply scaling this screen down would leave most of these problems unresolved." Its priority: "a landscape layout with a large experiment area, one collapsible side panel, and a compact bottom material tray. Make tap-to-place work for every task, keep results accessible after events occur, and give portrait mode its own stacked layout."

Every simulation, game and interactive meets all of the rules below. The rules apply to every brief (section 8 of each brief, "Rules it must meet", points here), to every build, and to every review. A build that fails one of them is not delivered.

**Layout**

1. Landscape on an iPad comes first. The target screens are 1180 x 820 (iPad Air and 10th generation) and 1024 x 768 (older iPads), both landscape, and 820 x 1180 portrait. The teacher also shows them from his laptop to the class, so they must work at 1280 x 720 (his 1080p screen at 150 %, full screen) and 1277 x 633 (in a Chrome window), with a mouse as well as touch.
2. Never three columns. The experiment and one side panel share the screen. The experiment gets at least 60% of the width in landscape.
3. The side panel holds everything that is not the experiment, in tabs: Steps, Results and Questions. Only one tab shows at a time. The panel collapses to a narrow edge tab or a chip, and the experiment then fills the screen. The question window can still pop out as a floating window.
4. Portrait has its own stacked layout. The experiment is on top, and the one panel sits below it as a drawer with the same tabs. Portrait is never the landscape screen scaled down.
5. Resize the layout, never shrink the whole interface. Measured on screen in the browser: words inside the drawing are at least 13 px, interface text is at least 15 px, and live readouts (time, temperature, distance) are at least 22 px.
6. Materials and tools sit in a compact tray along the bottom of the experiment. The tray and the main action button are always inside the visible screen. Size the page to the visible viewport (`100dvh`, and `visualViewport` when the keyboard opens), so the browser bar or the keyboard never pushes them off. Only secondary content scrolls, and it scrolls inside its own panel.

**Touch**

7. Tap to place is the main way to do every task: tap an item, then tap where it goes. Every task can be finished with taps alone. Dragging is a second way, never the only way.
8. Every touch target is at least 44 x 44 px on screen. Small parts (a hole, a pin position, a probe tip, a "+" button) get a larger invisible hit area around them.
9. When an item is selected, it is highlighted and every place it can go is highlighted too. When a dragged item is near a valid place, it snaps there.
10. A dragged item is drawn above the finger, not under it, so the finger never hides the place it is going to. The place it will snap to is highlighted while dragging.
11. Gestures are handled inside the experiment: `touch-action: none` on the experiment only, pointer capture so a drag keeps going when the finger slides off the item, and `pointercancel` handled so an interrupted drag leaves the item in a sensible place. Text panels still scroll normally.
12. Positions that matter are marked on the object itself. When a rod (or any object with set positions) is selected, labelled attachment points appear directly on it, for example 5 cm, 10 cm and 15 cm. A ruler set apart from the object, at a different angle, is never the way students find a position. It may stay as context.
13. A measuring tool (probe, thermometer, ruler, timer) has a large readout in a fixed place in the panel or on the screen edge, and the readout names what it is measuring ("Copper rod, 10 cm: 61.0 °C, 334 K"). Students can also tap a point to measure it, as well as drag the tool.

**States in words**

14. Every state is written in words, not shown by dimming alone: "Placed", "Selected", "Ready", "Done".
15. A button that cannot be used yet says what is missing, on the button or right under it: "Add pins to continue", "Vote to continue", "Put in at least one rod".

**Results and time**

16. Every event is recorded automatically in a results table that stays (for example material, distance and fall time for each pin). The table lives in the Results tab and can be seen while answering a question.
17. Pause is always available. When the model clock runs faster than real time, offer a slower speed as well, and say the speed on screen. After a run, a replay or a time scrubber lets students see any event again.

**Questions**

18. The question, its answer box and the result it needs are visible together. A question that needs a reading shows the relevant results row inside the question card.
19. Number answers use `inputmode="decimal"` so the iPad shows the number keypad. When the keyboard opens, the question, the box and the Check button stay in view, and the question navigation is not hidden.
20. The question panel still minimises to a chip and returns as a floating window, and answers still reach the Teacher Hub with stable task ids.

**Games**

21. Games follow every rule above. The score, timer and lives sit inside the visible screen. Every control works by tap. Nothing depends on hover, a mouse or a keyboard.

**Testing, before delivery**

22. Test in Playwright with touch turned on (`has_touch=True`, real taps) at 1180 x 820, 1024 x 768 and 820 x 1180. At each size:
    - finish every task with taps only, then again by dragging
    - interrupt a drag halfway (`pointercancel`) and check where the item ends up
    - shrink the viewport height by 40% to stand in for the keyboard, and check that the question, the box, Check and the main action button are still visible
    - measure the smallest on-screen font in the drawing and in the interface, and the smallest touch target, from bounding boxes
    - screenshot every state, with the panel open and with it collapsed
23. The report lists each size, each check and its result. It also names what can only be confirmed on a real iPad: Safari scrolling and gestures, and full screen. iPad Safari may not allow full screen, so offer "Add to Home Screen" as the way to get it.

**More interface rules (set 6 December 2026, from the teacher's 50 design principles)**

Later on 6 December 2026 the teacher shared a list of 50 design principles for simulations on iPads. It ends with the review question: "Can a student tell what to do, perform the action comfortably, see what happened and use the result—without needing the teacher to explain the interface?" Rules 1 to 23 already cover most of the list. Rules 24 to 37 add the rest, together with what was learned when the list was applied to the Convection Tank (LSS Chapter 10.3) the same day.

24. Text keeps its size when the scene scales. Labels, readouts, keys and cards are drawn in screen pixels after the scene is drawn (or as HTML over it), never inside the scaled drawing. When space runs short, the less important labels hide. Essential text never drops below the sizes in rule 5.
25. Crop the scene to its content. Each scene has its own bounds, so empty background never takes space. Size the panel, the tray and the instruction line first, then fit the scene into what is left.
26. Messages never cover the experiment. Confirmations, Undo offers and explanations of a blocked button appear in the instruction line beside the tray, never as a toast over the apparatus. On the Convection Tank a toast once sat on top of the candle and blocked a tap.
27. Controls stay where they are. Challenge, game and stage controls appear in their own strip or in the panel, and never push the tray's buttons sideways. A tool that cannot be used in a mode stays in place, greyed, with its reason (rule 15). It does not disappear.
28. The tray is grouped by purpose, with a short caption over each group, for example "Add", "Heat", "Science views (models)", "Time and reset". Button labels are short and explicit ("Refill beaker", "Leave challenge", "Next question"), never an icon without words. A switch shows its state in words on the button: On, Off, Lit, Paused.
29. Every action that clears something says what it cleared, and can be undone. Refill, Clear and Reset each show what they cleared, say that answers are kept, and offer Undo for several seconds. Each one clears one named thing only: "Clear smoke" clears the smoke, not the candle. Answers, settings and results survive rotation, opening or closing the panel, and changing scene.
30. Explanation layers are labelled as models. A colour map, particle view, arrows or field lines show a card such as "Science view: a model. You cannot see this in real water." Students can switch the layer off without losing the experiment's state.
31. Never use colour alone. A colour scale has words at both ends (Warmer, Cooler). A probe shows words or values. States are in words.
32. Keep comparisons on screen. When students must compare runs (high against low, copper against glass), each finished run stays visible side by side, as a small snapshot or a results row, so no one has to remember the last run.
33. Every control has an accessible name and state (`aria-label`, `aria-pressed`, `aria-disabled`) and a visible focus outline. Nothing essential depends on sound alone.
34. One control language across every simulation: the same tray, panel, chip, instruction line, Pause, Undo and question patterns, so students learn them once.
35. Match the help to the learning goal. If the task is to read a scale or a graph, do not show the value automatically. If the task is to explain, an automatic readout is fine. The brief states which.
36. Fix in this order: blocked actions, unreadable content, lost work and misleading states first. Visual polish comes last. Settle the layout with plain graphics before asking the teacher for sprites or artwork.
37. Testing adds to rule 22: check that no message or card covers anything students tap, check sizes with the panel open in portrait, check that Undo restores the state, and check that changing scene and rotating keep answers and results. The report says what still needs a real iPad and real students: finger cover, Safari gestures, and where students hesitate.


## Appendix B. Scaffolding and comfort, rules S1 to S26 and the four review questions (copied in full, 6 December 2026)

The same day the teacher shared 58 guidelines with this aim: "Design the simulation so that students feel able to begin, understand what to do next, and gradually become confident enough to explore independently. Interface clarity, emotional comfort and scaffolding should work together." Scaffolding here means "providing useful support early, then reducing it as students gain confidence—not making them follow a rigid sequence of clicks." Every simulation, game and interactive meets these rules as well as the iPad rules above. Every brief lists them in its section 8, "Rules it must meet".

**The first minute**

S1. The first screen feels manageable. It shows the essential apparatus, a short aim and one clear first action. Secondary tools come in later, in fixed places (rule 27), or sit in a group labelled "Explore further".
S2. The aim is concrete and on the first screen, in the activity's own words: "Find out where the heat must go to warm all the water."
S3. There is one prominent first action with a specific label, and it is the amber next press: "Light the Bunsen burner", not "Start".
S4. The first action is safe and succeeds at once with visible feedback: a prepared set-up, or an easy placement that answers back with motion.
S5. Test the first minute. Can a student who has never seen the simulation say the aim, find the first action and see its result without help?

**Stages and instructions**

S6. The activity is organised in meaningful stages, and a short label shows the current one. For these simulations the stages are Set up, Explore and observe, Explain, and Explore further. Predict appears only for everyday phenomena, as this standard already says: never a reading or result before students have explored the model.
S7. One main instruction at a time, specific enough to act on ("Move the burner to the left side and watch where the purple goes"), in the instruction line beside the tray. The full list of steps stays in the Steps tab.
S8. Scaffold what to notice, not only what to press. Name the observation: "Watch the bottom of the beaker."
S9. Link each step to the one before: "You saw the purple rise above the flame. Now heat the top instead."
S10. Bring in a tool when it becomes useful: the probe when students need to compare density, the colour map when they need to see where the water is warm.
S11. Guidance directs attention and strategy. It never states the comparison or the explanation the activity is meant to produce.

**Support that fades**

S12. Support reduces as students succeed: full instructions first, then shorter prompts, then an open question. Help stays one tap away.
S13. Confident students can go ahead. A labelled "Explore on my own" switch hides the step prompts and the amber, and turns them back on. The layout does not move when support changes.

**Words and tone**

S14. Welcoming, direct words: "Choose a material", not "Configure material parameters". Keep a scientific term where the term is what students are learning.
S15. Do not assume confidence or prior knowledge. Begin with noticing or comparing. Where students predict, offer "Not sure yet", say that a prediction can change after seeing the evidence, and never mark a prediction as wrong.
S16. Feedback helps students think. A wrong answer gets a pointer to the evidence ("Look at the bottom of the beaker after one minute"), not only "Incorrect". A slip in using the interface gets a neutral message ("That spot is taken. Tap an empty spot.").

**Safe to explore**

S17. Exploring feels safe. Every change can be reversed, Undo follows every reset, and "Back to the starting set-up" is always available.
S18. Mistakes can be recovered. Items can be moved again, and a placement that is not allowed returns the item to a predictable place with a neutral message.

**Progress and a clear end**

S19. Progress shows milestones, not a workload: "Experiment done. Now explain what you noticed." No long counters and no locked stages.
S20. There is a clear stopping point: a short completion card once the essential work is done (the core stages and the questions). "Explore further" and the challenges are offered after it, marked as optional.

**Evidence and questions**

S21. A question never covers the evidence. The question panel sits beside or below the apparatus and the results, and the evidence a question needs stays visible (rule 18).
S22. Questions, results and instructions always have a labelled way back: the chip and the panel tabs.

**A calm screen**

S23. The current task and the main action stand out. Strong colour is used sparingly, with amber only for the next press. Optional features look clearly secondary.
S24. Things students can touch look touchable (a highlight, a label, drag arrows), and decoration does not look like a button.

**Trying it with students**

S25. When the teacher trials a simulation, he asks students "When did you feel unsure?", "Was anything overwhelming?" and "What helped you know what to do?". He watches for hesitation (looking around the screen, tentative taps, switching back and forth, asking for reassurance), not only errors, and tries it with a beginner and with a confident student. The build report lists these as checks for his trial, because they cannot be done in a browser test.
S26. Fix what makes students feel lost or stuck before any polish: unclear beginnings, blocked actions, unreadable content and lost evidence.

**The four review questions, asked of every stage**

- Orientation: does the student know where they are and what to do next?
- Confidence: does the next action feel manageable and safe to try?
- Understanding: can they see what happened and connect it to the investigation?
- Independence: is the support helping them become more capable, with room to make their own decisions?

The build report answers the four questions for each stage of the simulation.

