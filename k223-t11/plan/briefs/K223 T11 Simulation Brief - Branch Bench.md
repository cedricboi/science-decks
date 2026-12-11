# Simulation brief: Branch Bench (K223 Topic 11, parts 11.3 and 11.4)

Written 11 December 2026 to the lesson-gold-standard skill, section 10. Mr Cedric builds this himself from the build prompt in section 9, then gives the file back. Claude tests it to the rules in the appendices and puts it into Lesson 2 on two lab slides, `c2-par-lab` (opens `?part=parallel`) and `c2-whole-lab` (opens `?part=whole`). Until then both slides show the lab card with "Coming soon".

## 1. Why it is needed

Students expect lamps in parallel to share the cell and become dimmer, and expect every extra resistor to add resistance. Both ideas fail in a real parallel circuit. In the Parallel part students put ammeters in each branch and next to the battery, and a voltmeter across each branch, then add a branch and watch the first lamp stay as bright while the current from the battery grows. In the Whole part they build resistor networks on a board, read a resistance meter as they add resistors in parallel, then switch on a battery and work out the current anywhere in the circuit. The deck's two clashes (a second lamp in parallel leaves the first lamp as bright, and a second 10 Ω resistor in parallel makes the resistance meter read less) are explained here, so nothing in the lab states them before the student has seen them.

## 2. What students must learn from it

Syllabus outcomes (N(A) Science (Physics) 2023, Topic 11 D.C. Circuits), quoted:

- (d) "state that the sum of the currents in the separate branches of a parallel circuit is equal to the current from the source and apply the principle to new situations or to solve related problems"
- (e) "state that the potential difference across the separate branches of a parallel circuit is the same and apply the principle to new situations or to solve related problems"
- (f) "recall and apply the formulae for the effective resistance of a number of resistors in series and in parallel to new situations or to solve related problems"
- (g) "recall and apply the relevant relationships, including R = V / I and those for current, potential differences and resistors in series and in parallel circuits, in calculations involving a whole circuit"

Sentence frames used word for word in feedback and model answers:

- F9 In a parallel circuit, the components are connected in separate branches, so there is more than one path for the current.
- F10 In a parallel circuit, the sum of the currents in the separate branches is equal to the current from the source. I = I₁ + I₂.
- F11 The p.d. across the separate branches of a parallel circuit is the same.
- F12 For two resistors in parallel, 1/R = 1/R₁ + 1/R₂. The effective resistance of resistors in parallel is smaller than the smallest resistance.
- F13 Adding a resistor in parallel decreases the effective resistance, so the current from the source increases.
- F7 The effective resistance of resistors in series is the sum of their resistances. R = R₁ + R₂.

Misconceptions it must break:

- M3 A cell supplies the same current whatever is connected to it.
- M5 Lamps in parallel share the p.d. of the cell, so each lamp in parallel is dimmer.
- M6 Adding a resistor always increases the effective resistance.
- M9 The current from the source is the same as the current in each branch.

Real apparatus shown with the model: photos of resistors with coloured bands, a digital multimeter on its resistance setting, a battery holder, lamps in holders and a wall socket (Wikimedia Commons, credited on screen). Each circuit drawing stands beside its real photo in the Steps tab.

## 3. The idea in one line

Two benches in one file. Parallel: put meters in every branch and across every branch, then add a branch. Whole: build resistor networks, read their effective resistance, switch on, and work out the current anywhere.

## 4. What is on screen

Full screen, landscape first, one scene per part, no page scrolling. The experiment takes at least 60 % of the width, with one collapsible side panel (tabs Steps, Results, Questions) and a compact tray along the bottom (iPad rules 1 to 6). The circuit diagram of the current set-up is always drawn beside the apparatus in standard symbols.

### Part Parallel (`?part=parallel`)

- **The circuit.** A 3.0 V battery and two identical lamps, each in its own branch, drawn on the bench with the diagram beside it. A switch in each branch.
- **The ammeters.** Tap the ammeter, then tap a place: next to the battery (in the main wire), in branch 1, in branch 2 or in branch 3 (when there is one). Up to three ammeters can be on the circuit at once, so students can compare readings side by side (rule 32). Readings to 0.01 A at 22 px or more.
- **The voltmeter.** Tap the voltmeter, then tap a lamp, a resistor or the battery to connect it across that component. Reading to 0.1 V.
- **Add a branch.** "Add branch 3" puts a third identical lamp in its own branch. "Remove branch 3" takes it out. Each lamp's glow comes from its power (section 5), with its state in words ("Bright").
- **Swap lamp 2** (Explore further): replace lamp 2 by a 12 Ω resistor, so the branch currents are no longer equal.
- **Branch switches.** Opening the switch of one branch puts out only that branch's lamp. The others stay lit (the story of the lesson).
- **Charge view** (a switch, labelled "Science view: a model. Each dot is a packet of charge."). Dots split at the junction and join again. The number of dots arriving at a junction each second equals the number leaving it.
- **Tray groups:** "Meters" (Ammeter, Voltmeter, Remove a meter), "Branches" (Add branch 3 or Remove branch 3, Swap lamp 2), "Switches" (each branch, Open or Closed in words), "Science view" (Charge view On or Off), "Time and reset" (Back to the starting set-up with Undo).
- **Results tab:** every reading kept: where the meter was, how many branches, the reading.

### Part Whole (`?part=whole`)

- **The board.** Two places in series between the terminals: place S (one resistor) and place P (up to three resistors side by side, in parallel with each other). The parts drawer holds resistors of 2.0 Ω, 4.0 Ω, 4.0 Ω, 6.0 Ω, 12 Ω and 12 Ω, each drawn with its coloured bands and its value printed beside it. Tap a resistor, then a place (or drag).
- **Resistance meter mode.** With the battery switched off, a digital multimeter on its resistance setting is joined across the two terminals and reads the effective resistance of everything on the board, to 0.1 Ω at 22 px or more. This is the only place the effective resistance is shown.
- **Battery mode.** "Switch on the battery" joins a 6.0 V battery across the terminals. An ammeter next to the battery reads the current from the battery (to 0.01 A). The student can move a second ammeter into any one resistor's path and a voltmeter across any resistor or across place P.
- **Tray groups:** "Resistors" (the six resistors), "Meter" (Resistance meter or Battery, a switch in words), "Meters" (Ammeter into a resistor's path, Voltmeter across), "Time and reset" (Clear the board with Undo, Back to the starting set-up with Undo).
- **Results tab:** every arrangement kept, as a small diagram with its effective resistance and the current from the battery.

## 5. The numbers

In this lab the battery and the wires waste no energy, and each lamp keeps a fixed resistance of 6.0 Ω (a card says so).

Part Parallel, battery 3.0 V:

| Circuit | Current in each lamp branch | Current from the battery | P.d. across each branch | Power in each lamp |
|---|---|---|---|---|
| One lamp | 0.50 A | 0.50 A | 3.0 V | 1.5 W |
| Two lamps in parallel | 0.50 A each | 1.00 A | 3.0 V each | 1.5 W each |
| Three lamps in parallel | 0.50 A each | 1.50 A | 3.0 V each | 1.5 W each |
| Lamp 1 and a 12 Ω resistor in parallel | lamp 0.50 A, resistor 0.25 A | 0.75 A | 3.0 V each | lamp 1.5 W |
| Two lamps, switch of branch 2 open | lamp 1 0.50 A, branch 2 0 A | 0.50 A | 3.0 V across lamp 1 | lamp 1 1.5 W |

The effective resistance is 6.0 Ω for one lamp, 3.0 Ω for two, 2.0 Ω for three, and 4.0 Ω for a lamp in parallel with the 12 Ω resistor. These are never shown in the Parallel part.

Part Whole (resistance meter, then battery 6.0 V):

| On the board | Effective resistance | Current from the 6.0 V battery |
|---|---|---|
| 12 Ω in P | 12 Ω | 0.50 A |
| 12 Ω and 12 Ω in P (parallel) | 6.0 Ω | 1.00 A (0.50 A in each) |
| 4.0 Ω and 12 Ω in P | 3.0 Ω | 2.00 A (1.50 A in the 4.0 Ω, 0.50 A in the 12 Ω) |
| 4.0 Ω and 4.0 Ω in P | 2.0 Ω | 3.00 A |
| 2.0 Ω in S, 4.0 Ω and 4.0 Ω in P | 4.0 Ω | 1.50 A. P.d. across S 3.0 V, across P 3.0 V, 0.75 A in each 4.0 Ω |
| 6.0 Ω in S, 12 Ω and 12 Ω in P | 12 Ω | 0.50 A. P.d. across S 3.0 V, across P 3.0 V, 0.25 A in each 12 Ω |
| 2.0 Ω in S, 12 Ω, 12 Ω and 6.0 Ω in P | 5.0 Ω | 1.20 A. P.d. across S 2.4 V, across P 3.6 V |

Every value is worked out from R = R₁ + R₂, 1/R = 1/R₁ + 1/R₂ + 1/R₃ and I = V ÷ R, rounded only for display. The total current never exceeds 3.00 A.

## 6. The questions

One at a time in the Questions tab, with the evidence still on screen (rules 18 and S21). Store them in one top-level array in the file, `const Q=[...]`, each item `{id, part, type:'mc'|'num'|'open', stem, opts, ans, why, model}`, so the deck can read the same wording. Report each answer with `postMessage({type:'lss-sim-answer', taskId, answer, correct})`. In `?teacher=1` show every model answer. The task ids must stay exactly as below.

Part Parallel (`c2-par-lab`):

| Task id | Type | Question | Answer, and feedback for the likely wrong answers |
|---|---|---|---|
| bb-p1 | num | Two lamps are in parallel. Put an ammeter next to the battery. State the reading, in amperes (A). [1] | 1.0 (accept 1.00). 0.50: that is the current in one branch. Put the ammeter next to the battery. |
| bb-p2 | mc | Put an ammeter in each branch as well. Which statement is correct? A The sum of the currents in the branches is equal to the current from the battery. B Each branch carries the full current from the battery. C The current in each branch is double the current from the battery. D The current from the battery is the same as the current in one branch. | A. B and D: look at your three ammeters. Each branch carries 0.50 A and the battery gives 1.00 A. C: the branch currents are smaller than the current from the battery. |
| bb-p3 | num | Connect the voltmeter across lamp 2. State the reading, in volts (V). [1] | 3.0. 1.5: the p.d. is not shared between branches. Read the voltmeter again. |
| bb-p4 | mc | A third lamp is added in parallel. What happens to the brightness of lamp 1 and to the current from the battery? A Lamp 1 stays as bright, and the current from the battery increases. B Lamp 1 becomes dimmer, and the current from the battery stays the same. C Lamp 1 becomes dimmer, and the current from the battery decreases. D Lamp 1 stays as bright, and the current from the battery stays the same. | A. B and C: the p.d. across lamp 1 is still 3.0 V, so lamp 1 stays as bright. D: look at the ammeter next to the battery. The new branch adds its own current. Correct: "Tell your partner how you knew." |
| bb-own-par | open | State the rule for the currents, and the rule for the p.d.s, in a parallel circuit. [2] | Model (F10, F11): In a parallel circuit, the sum of the currents in the separate branches is equal to the current from the source. The p.d. across the separate branches of a parallel circuit is the same. |

Part Whole (`c2-whole-lab`):

| Task id | Type | Question | Answer, and feedback |
|---|---|---|---|
| bb-w1 | num | Put one 12 Ω resistor in place P and read the resistance meter. Then add the second 12 Ω resistor in place P. State the new reading, in ohms (Ω). [1] | 6.0. 24: the resistors are side by side in parallel, not one after another. Read the meter again. 12: add the second resistor to place P. |
| bb-w2 | mc | Put a 4.0 Ω resistor and a 12 Ω resistor in place P. Which statement about the reading is correct? A It is smaller than 4.0 Ω. B It is between 4.0 Ω and 12 Ω. C It is 16 Ω. D It is larger than 12 Ω. | A (3.0 Ω). B, C and D: the effective resistance of resistors in parallel is smaller than the smallest resistance. Look at the meter. |
| bb-w3 | num | Put the 2.0 Ω resistor in place S and two 4.0 Ω resistors in place P. Switch on the battery. State the reading on the ammeter next to the battery, in amperes (A). [1] | 1.5 (accept 1.50). 0.6: that would be 10 Ω. The two 4.0 Ω resistors are in parallel. 3.0: you have left out the 2.0 Ω resistor. |
| bb-w4 | num | In the same circuit, calculate the current in one of the 4.0 Ω resistors, in amperes (A). [2] | 0.75. 1.5: that is the current from the battery. It divides between the two branches. 1.5 from 6.0 ÷ 4.0: the p.d. across place P is 3.0 V, not 6.0 V. |
| bb-own-whole | open | Explain why adding a resistor in parallel decreases the effective resistance of a circuit. [2] | Model (F13): Adding a resistor in parallel gives the current another path, so a larger current flows from the source for the same p.d. R = V ÷ I, so the effective resistance decreases. |

Wording follows the teacher's voice (VOICE.md): the question only, the unit in brackets, the textbook frames in feedback. Explore first: nothing asks for a reading before the student has used the meter. There is no prediction question.

## 7. What makes it fun

- Parallel: the "Light up the flat" challenge: a floor plan of a small HDB flat with four rooms. Each room's lamp must work with its own switch, and every lamp must be as bright as a single lamp on the battery. Students wire the lamps on the bench (series wiring makes the lamps dim and the switches wrong, and the flat says so in words). A star for each room, and a gold star when every switch works on its own.
- Whole: the "Exactly right" challenge: three target resistances, 3.0 Ω, 4.0 Ω and 5.0 Ω, to be built from the drawer and read on the meter (3.0 Ω: 4.0 Ω and 12 Ω in P; 4.0 Ω: 2.0 Ω in S with 4.0 Ω and 4.0 Ω in P; 5.0 Ω: 2.0 Ω in S with 12 Ω, 12 Ω and 6.0 Ω in P). In the challenge the meter reads only after "Measure" is pressed, and each press counts as a try, so the target is reached by working it out first. Three tries per target, a star for each.
- Sound and motion on every action, with a mute button.

## 8. Rules it must meet

- Its own single HTML file, offline, no outside libraries or fonts loaded from the web. Name: `K223-T11-Sim-BranchBench.html`. Opens in Parallel with `?part=parallel` and in Whole with `?part=whole`. With no part given, a start screen offers both.
- Full screen button. Fills the lab overlay when not full screen. Works on iPads at 1180 x 820 and 1024 x 768 landscape and 820 x 1180 portrait, and on the teacher's laptop at 1280 x 720 (full screen) and 1277 x 633 (Chrome window), by touch and by mouse.
- Every rule in Appendix A (iPad rules 1 to 37) and Appendix B (scaffolding rules S1 to S26 and the four review questions). The stages are Set up, Explore and observe, Explain, and Explore further. There is no Predict stage. The first screen in Parallel shows the aim "Find out what the meters show in a parallel circuit." and one amber first action, "Close both switches". In Whole the aim is "Find out how adding resistors changes the effective resistance." and the first action is "Put a 12 Ω resistor in place P".
- Accurate drawing (figure-accuracy): every symbol drawn as in the textbook, square corners, every meter agrees with section 5. Measure before handing it back.
- House look: night sky, Bricolage Grotesque headings, Nunito Sans text (embedded), amber (#F2B84B) only for the next press.
- Answers: `postMessage` as in section 6, stable task ids, answers kept on the device when opened alone, `?teacher=1` shows model answers.
- The lab must stop its animation loop when it is hidden or when its frame has zero size, because the deck unloads the lab's frame when the student goes back to the slides.
- Animation at 60 frames a second on a school iPad. Loops stop after three cycles when idle. Nothing is revealed on a timer.

## 9. The build prompt

Copy everything below the line, including Appendix A and Appendix B, into your builder (for example a chat with the /simforge and /labbench skills). When the file is finished, give it back and Claude tests it and puts it into the deck.

---

Build one offline single-file HTML simulation called `K223-T11-Sim-BranchBench.html` for Sec 4 G2 Science (Physics), K223 Topic 11 D.C. Circuits. It has two parts in one file, chosen by `?part=parallel` and `?part=whole` (a start screen offers both when no part is given). Follow sections 2 to 8 of this brief exactly, including every value in section 5 and every question, answer and feedback line in section 6, word for word.

Parallel: a 3.0 V battery and two identical 6.0 Ω lamps, each in its own branch with its own switch, drawn on a bench with the circuit diagram beside it. Up to three ammeters placed by tap (next to the battery or in any branch) and one voltmeter placed across any component, readings to 0.01 A and 0.1 V at 22 px or more. Add or remove a third branch, swap lamp 2 for a 12 Ω resistor. Lamp glow from the power in section 5 with its state in words. Opening one branch's switch puts out only that branch's lamp. A Charge view, labelled a model, where dots split at a junction and join again.

Whole: a board with place S (one resistor) in series with place P (up to three resistors in parallel), and a drawer of resistors 2.0, 4.0, 4.0, 6.0, 12 and 12 Ω placed by tap. With the battery off, a multimeter on its resistance setting reads the effective resistance of the board (to 0.1 Ω). With the 6.0 V battery on, an ammeter next to the battery reads the current from it, and the student can put a second ammeter into any resistor's path and a voltmeter across any resistor or across place P. The effective resistance is shown only on the resistance meter.

Put the questions of section 6 in one array `const Q=[...]` with fields `{id, part, type, stem, opts, ans, why, model}`, shown one at a time in the Questions tab beside the evidence, never covering it. The panel minimises to a chip ("Question 2 of 5") and returns as a draggable floating window. Report each answer with `postMessage({type:'lss-sim-answer', taskId, answer, correct})`. Keep answers and results on the device, through rotation, panel changes and part changes. With `?teacher=1`, show every model answer. Add the two challenges in section 7 after the questions, sound with a mute button, a full screen button, tap alternatives to every drag, and the house look (night sky, embedded Bricolage Grotesque and Nunito Sans, amber #F2B84B only for the next press). Stop the animation loop when the page is hidden or the frame is 0 x 0.

Meet every rule in Appendix A and Appendix B below. They are part of this prompt. Then test with touch at 1180 x 820, 1024 x 768 and 820 x 1180, and with a mouse at 1280 x 720 and 1277 x 633, in a real browser and once in WebKit: every question right and wrong, the panel minimised and restored, full screen on and off, every Undo, rotation keeping answers, both challenges finished, no script errors. Report what was tested, what was not, and answer the four review questions for each stage.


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

