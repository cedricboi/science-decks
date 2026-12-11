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

