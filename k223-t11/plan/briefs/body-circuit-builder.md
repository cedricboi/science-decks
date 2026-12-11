# Simulation brief: Circuit Builder (K223 Topic 11, parts 11.1 and 11.2)

Written 11 December 2026 to the lesson-gold-standard skill, section 10. Mr Cedric builds this himself from the build prompt in section 9, then gives the file back. Claude tests it to the rules in the appendices and puts it into Lesson 1 on two lab slides, `c1-draw-lab` (opens `?part=draw`) and `c1-series-lab` (opens `?part=series`). Until then both slides show the lab card with "Coming soon".

## 1. Why it is needed

Outcome (a) asks students to draw circuit diagrams, and the deck's slides can only ask them to choose one. In the Draw part students build real circuits on a bench and watch the diagram draw itself, then draw a diagram themselves on a symbol grid and see the bench build it. In the Series part they move one ammeter round a loop of lamps and one voltmeter across each lamp, then add a third lamp. The deck's clash (a second lamp in series makes both lamps dimmer) is explained here, so nothing in the lab states it before the student has seen it.

## 2. What students must learn from it

Syllabus outcomes (N(A) Science (Physics) 2023, Topic 11 D.C. Circuits), quoted:

- (a) "draw circuit diagrams with" "power sources (cell or battery)", "switches", "lamps", "light-emitting diodes (LEDs)", "resistors (fixed and variable)", "fuses", "ammeters and voltmeters"
- (b) "state that the current at every point in a series circuit is the same and apply the principle to new situations or to solve related problems"
- (c) "state that the sum of the potential differences in a series circuit is equal to the potential difference across the whole circuit and apply the principle to new situations or to solve related problems"
- (f) "recall and apply the formulae for the effective resistance of a number of resistors in series and in parallel to new situations or to solve related problems" (series only here)

Sentence frames used word for word in feedback and model answers:

- F1 A circuit diagram uses symbols to show how the components in a circuit are connected.
- F2 Charge flows only when there is a complete circuit. When the switch is open, the circuit is broken and no current flows.
- F3 An ammeter is connected in series with the lamp to measure the current in the lamp. A voltmeter is connected in parallel with the lamp to measure the p.d. across the lamp.
- F4 In a series circuit, the components are connected one after another, so there is only one path for the current.
- F5 In a series circuit, the current at every point is the same.
- F6 In a series circuit, the sum of the p.d.s across the components is equal to the p.d. across the whole circuit. V = V₁ + V₂.
- F7 The effective resistance of resistors in series is the sum of their resistances. R = R₁ + R₂.
- F8 Adding a lamp in series increases the effective resistance, so the current decreases.

Misconceptions it must break:

- M1 A lamp needs only one wire from the cell: the current goes into the lamp and is used up there.
- M2 The current is used up as it passes each lamp, so the lamps nearer the positive terminal get more current.
- M4 Adding a lamp in series does not change the brightness of the first lamp.
- M7 An ammeter is connected across a component, or a voltmeter in series with it.
- M8 In a series circuit, a switch turns off only the lamps that come after it.

Real apparatus shown with the model: photos of a cell holder with cells, a lamp in a holder, a switch, a variable resistor, LEDs, a fuse, an ammeter and a digital multimeter (Wikimedia Commons, credited on screen). Each component in the tray shows its real photo when tapped, beside its symbol.

## 3. The idea in one line

Two benches in one file. Draw: build real circuits and watch the diagram draw itself, then draw a diagram and watch the bench build it. Series: move one ammeter round a loop of lamps and one voltmeter across each lamp, then add a third lamp.

## 4. What is on screen

Full screen, landscape first, one scene per part, no page scrolling. The experiment takes at least 60 % of the width, with one collapsible side panel (tabs Steps, Results, Questions) and a compact tray along the bottom (iPad rules 1 to 6).

### Part Draw (`?part=draw`)

- **The bench (top half of the experiment).** A pegboard with terminal posts on a grid. Components sit between two neighbouring posts. Tap a component in the tray, then tap the place between two posts where it goes (tap to place, rule 7), or drag it there. Tap one post, then another, to join them with a wire. Every component is drawn to look like the real one (a cell in a holder, a lamp in a holder, a toggle switch, a sliding variable resistor, an LED in a holder that fits only one way round, a glass fuse, an ammeter, a voltmeter).
- **The diagram (bottom half, live).** The matching circuit diagram is drawn beside the bench at all times, in standard symbols, with straight wires and square corners. A component tapped on the bench lights up in the diagram, and the other way round, with its name in words ("Variable resistor").
- **What happens.** A lamp or LED lights only when it is in a complete circuit with the cell. When a circuit is not complete, the instruction line says which part has no path back to the cell ("The lamp has only one wire. The charge has no way back to the cell."). Opening the switch puts out every lamp in its loop.
- **The meters.** The ammeter and voltmeter read only when connected correctly. An ammeter placed across a component shows "Connect the ammeter in series, so the current flows through it." in the instruction line and reads nothing. A voltmeter placed in series shows "Connect the voltmeter across the two ends of the component." and reads nothing. (No short circuits, no blown meters: this lab is about where the meters go.)
- **Draw mode** (the tray button "Draw a diagram"). A symbol grid replaces the bench. Tap a symbol in the palette (cell, battery, switch, lamp, LED, fixed resistor, variable resistor, fuse, ammeter, voltmeter), then tap a grid edge to place it. Tap two grid dots to draw a wire. "Build it" builds the drawn diagram on the bench, so students see whether their diagram makes the circuit they meant. The target for ck-d4 is checked by its connections, not by where things are on the grid.
- **Tray groups:** "Power" (cell, battery of two cells), "Parts" (switch, lamp, LED, resistor, variable resistor, fuse), "Meters" (ammeter, voltmeter), "Wire", "Draw" (Draw a diagram, Build it), "Time and reset" (Undo, Back to the starting set-up with Undo).
- **Results tab:** each circuit the student marks "Keep this circuit", as a small diagram with its meter readings.

### Part Series (`?part=series`)

- **The circuit.** A 3.0 V battery, a switch and two identical lamps joined one after another, drawn on the bench with its diagram beside it. Three marked points round the loop: X (between the battery and lamp 1), Y (between lamp 1 and lamp 2) and Z (between lamp 2 and the battery).
- **The ammeter.** Tap the ammeter, then tap X, Y or Z to put it into the loop at that point (the wire opens and the ammeter joins it in series). Reading to 0.01 A at 22 px or more.
- **The voltmeter.** Tap the voltmeter, then tap a component (lamp 1, lamp 2, lamp 3 or the battery) to connect it across that component. Reading to 0.1 V at 22 px or more.
- **Add a lamp.** "Add lamp 3" puts a third identical lamp into the loop between lamp 2 and point Z. "Remove lamp 3" takes it out. Lamp brightness is drawn from the power in each lamp (glow radius and brightness from the values in section 5), and each lamp also shows its state in words ("Bright", "Dimmer", "Dimmest").
- **Swap lamp 2** (Explore further): replace lamp 2 by a 12 Ω resistor, so the two p.d.s are no longer equal.
- **Charge view** (a switch, labelled "Science view: a model. Each dot is a packet of charge."). Dots move round the loop at the same rate at X, Y and Z. They are never used up in a lamp. With three lamps the dots move more slowly everywhere.
- **Tray groups:** "Meters" (Ammeter, Voltmeter), "Lamps" (Add lamp 3 or Remove lamp 3, Swap lamp 2), "Circuit" (Close the switch or Open the switch, in words), "Science view" (Charge view On or Off), "Time and reset" (Back to the starting set-up with Undo).
- **Results tab:** every meter reading the student keeps: where the meter was, how many lamps, the reading.

## 5. The numbers

In this lab the battery and the wires waste no energy, and each lamp keeps a fixed resistance (a card says "In this lab, each lamp has a fixed resistance of 6.0 Ω.").

| Circuit | Effective resistance | Current at X, Y and Z | P.d. across each component | Power in each lamp |
|---|---|---|---|---|
| Battery 3.0 V, one lamp (Draw part, and the start of Series with lamp 2 removed) | 6.0 Ω | 0.50 A | lamp 3.0 V | 1.5 W |
| Battery 3.0 V, two lamps in series | 12 Ω | 0.25 A | each lamp 1.5 V (sum 3.0 V) | 0.375 W each |
| Battery 3.0 V, three lamps in series | 18 Ω | 0.17 A (0.1667 A) | each lamp 1.0 V (sum 3.0 V) | 0.167 W each |
| Battery 3.0 V, lamp 1 and a 12 Ω resistor in series | 18 Ω | 0.17 A (0.1667 A) | lamp 1.0 V, resistor 2.0 V (sum 3.0 V) | lamp 0.167 W |
| Single cell 1.5 V, one lamp (Draw part, cell instead of battery) | 6.0 Ω | 0.25 A | lamp 1.5 V | 0.375 W |
| LED (Draw part) | lights when in a complete circuit with the cell, the right way round (the holder fits one way only) | | | |

Brightness: draw each lamp's glow from its power, so 1.5 W is "Bright", 0.375 W "Dimmer" and 0.167 W "Dimmest". The voltmeter across the battery always reads 3.0 V. Every number on screen comes from these values.

## 6. The questions

One at a time in the Questions tab, with the evidence still on screen (rules 18 and S21). Store them in one top-level array in the file, `const Q=[...]`, each item `{id, part, type:'mc'|'num'|'open'|'draw', stem, opts, ans, why, model}`, so the deck can read the same wording. Report each answer with `postMessage({type:'lss-sim-answer', taskId, answer, correct})`. In `?teacher=1` show every model answer. The task ids must stay exactly as below.

Part Draw (`c1-draw-lab`):

| Task id | Type | Question | Answer, and feedback for the likely wrong answers |
|---|---|---|---|
| ck-d1 | mc | Build a circuit of a cell, a switch and a lamp, and close the switch. Then open the switch. Which statement is correct? A The lamp goes off, because the circuit is broken. B The lamp stays lit, because the cell still has charge. C The lamp becomes dimmer, because less current flows. D The lamp stays lit until the charge in the wire is used up. | A. B: the cell does not store charge. With the switch open, the charge has no complete path. C: with the switch open, no current flows at all. D: the charge is not used up. With the switch open, the circuit is broken. Correct: "Tell your partner how you knew." |
| ck-d2 | mc | Tap the variable resistor on the bench. Which symbol lights up in the diagram? A A rectangle with an arrow through it. B A rectangle. C A rectangle with a line through it. D A circle with a cross. | A. B: that is a fixed resistor. C: that is a fuse. D: that is a lamp. |
| ck-d3 | mc | Put the ammeter into the circuit so that it reads the current in the lamp. Which statement is correct? A The ammeter is connected in series with the lamp. B The ammeter is connected in parallel with the lamp. C The ammeter is connected only to the positive terminal. D The ammeter can be connected anywhere outside the circuit. | A. B: an ammeter across the lamp does not read. The current must flow through the ammeter. C: a meter needs two connections. D: the ammeter must be in the circuit, so that the current flows through it. |
| ck-d4 | draw | Draw the circuit diagram of a battery of two cells, a switch, a lamp and an ammeter that measures the current in the lamp. Then tap Build it. [2] | Correct when the drawn diagram has a battery of two cells, a switch, a lamp and an ammeter all in one series loop. Feedback in words for each missing link ("The ammeter is across the lamp. Put it in series.", "The circuit is not complete. Join the last wire back to the battery."). The answer sent to the deck is "Diagram drawn: correct" or "Diagram drawn: not yet". |
| ck-own-draw | open | State how a voltmeter is connected to measure the p.d. across a lamp. [1] | Model (F3): A voltmeter is connected in parallel with the lamp to measure the p.d. across the lamp. |

Part Series (`c1-series-lab`):

| Task id | Type | Question | Answer, and feedback |
|---|---|---|---|
| ck-s1 | num | Two lamps are in series. Put the ammeter at point X, then at Y, then at Z. State the reading at point Z, in amperes (A). [1] | 0.25. 0.50: that is the current with one lamp. Look again with two lamps. 0: close the switch. |
| ck-s2 | mc | Which statement about the current in this series circuit is correct? A The current is the same at every point. B The current is smaller after each lamp. C The current is largest next to the positive terminal. D There is no current between the two lamps. | A. B and C: look at your kept readings at X, Y and Z. The lamps do not use up the current. D: the reading at Y is the same as at X and Z. |
| ck-s3 | num | Put the voltmeter across lamp 1, then across lamp 2. Calculate the sum of the two readings, in volts (V). [1] | 3.0. 1.5: that is one lamp. Add the two readings. 4.5: you added the battery as well. |
| ck-s4 | mc | A third lamp is added in series. What happens to the current and to the brightness of each lamp? A The current decreases, and each lamp becomes dimmer. B The current stays the same, and each lamp stays as bright. C The current increases, and each lamp becomes brighter. D The current stays the same, and only lamp 3 is dim. | A. B: look at the ammeter. Adding a lamp in series increases the effective resistance, so the current decreases. C: the current decreases. D: all three lamps carry the same current. Correct: "Tell your partner how you knew." |
| ck-own-series | open | State the rule for the current, and the rule for the p.d.s, in a series circuit. [2] | Model (F5, F6): In a series circuit, the current at every point is the same. The sum of the p.d.s across the components is equal to the p.d. across the whole circuit. |

Wording follows the teacher's voice (VOICE.md): the question only, the unit in brackets, the textbook frames in feedback. Explore first: nothing asks for a reading before the student has used the meter. There is no prediction question.

## 7. What makes it fun

- Draw: a "Blueprint" challenge after the questions: three diagrams appear one at a time (a lamp and a fuse in series with a battery; two lamps in series with a switch; an LED and a resistor in series with a cell, with a voltmeter across the LED), and the student builds each on the bench. A star for each, and a gold star for building it with no extra wires. The bench lights up when a build matches.
- Series: a "Fairy lights" challenge: a string of ten lamps in series, one of them broken and every lamp dark. Find the broken lamp with the voltmeter in as few readings as possible (across a working lamp the voltmeter reads 0 V with no current, across the broken lamp it reads the full 3.0 V). Stars for 4 readings or fewer.
- Sound and motion on every action (a click when a wire joins, a soft hum when a lamp lights), with a mute button.

## 8. Rules it must meet

- Its own single HTML file, offline, no outside libraries or fonts loaded from the web. Name: `K223-T11-Sim-CircuitBuilder.html`. Opens in Draw with `?part=draw` and in Series with `?part=series`. With no part given, a start screen offers both.
- Full screen button. Fills the lab overlay when not full screen. Works on iPads at 1180 x 820 and 1024 x 768 landscape and 820 x 1180 portrait, and on the teacher's laptop at 1280 x 720 (full screen) and 1277 x 633 (Chrome window), by touch and by mouse.
- Every rule in Appendix A (iPad rules 1 to 37) and Appendix B (scaffolding rules S1 to S26 and the four review questions). The stages are Set up, Explore and observe, Explain, and Explore further. There is no Predict stage. The first screen in Draw shows the aim "Build a circuit that lights the lamp, and watch its diagram." and one amber first action, "Put the cell on the bench". In Series the aim is "Find out what the meters show in a series circuit." and the first action is "Close the switch".
- Accurate drawing (figure-accuracy): every symbol drawn as in the textbook (the long line of a cell is its positive terminal), square corners, every meter agrees with section 5. Measure before handing it back.
- House look: night sky, Bricolage Grotesque headings, Nunito Sans text (embedded), amber (#F2B84B) only for the next press.
- Answers: `postMessage` as in section 6, stable task ids, answers kept on the device when opened alone, `?teacher=1` shows model answers.
- The lab must stop its animation loop when it is hidden or when its frame has zero size, because the deck unloads the lab's frame when the student goes back to the slides.
- Animation at 60 frames a second on a school iPad. Loops stop after three cycles when idle. Nothing is revealed on a timer.

## 9. The build prompt

Copy everything below the line, including Appendix A and Appendix B, into your builder (for example a chat with the /simforge and /labbench skills). When the file is finished, give it back and Claude tests it and puts it into the deck.

---

Build one offline single-file HTML simulation called `K223-T11-Sim-CircuitBuilder.html` for Sec 4 G2 Science (Physics), K223 Topic 11 D.C. Circuits. It has two parts in one file, chosen by `?part=draw` and `?part=series` (a start screen offers both when no part is given). Follow sections 2 to 8 of this brief exactly, including every value in section 5 and every question, answer and feedback line in section 6, word for word.

Draw: a pegboard bench with terminal posts on a grid. Real-looking components (cell in a holder, battery of two cells, lamp in a holder, toggle switch, sliding variable resistor, LED in a holder that fits one way only, glass fuse, ammeter, voltmeter) are placed between neighbouring posts by tap, then tap a place (or drag). Wires are drawn by tapping one post, then another. The matching circuit diagram in standard textbook symbols is drawn live beside the bench, square corners, and a component tapped in either view lights up in both, with its name in words. A lamp or LED lights only in a complete circuit with the cell. An ammeter across a component, or a voltmeter in series, reads nothing and the instruction line says how to connect it. "Draw a diagram" swaps the bench for a symbol grid where the student places symbols and draws wires, and "Build it" builds the drawing on the bench. Task ck-d4 is checked by connections, not grid positions.

Series: a 3.0 V battery, a switch and two identical 6.0 Ω lamps in one loop, with points X, Y and Z. Tap the ammeter, then a point, to put it into the loop there (to 0.01 A). Tap the voltmeter, then a component, to connect it across that component (to 0.1 V). Add or remove a third lamp, swap lamp 2 for a 12 Ω resistor. Lamp glow from the power in section 5, with "Bright", "Dimmer" or "Dimmest" in words. A Charge view, labelled a model, where dots move round the loop at the same rate everywhere and slow down when a lamp is added.

Put the questions of section 6 in one array `const Q=[...]` with fields `{id, part, type, stem, opts, ans, why, model}`, shown one at a time in the Questions tab beside the evidence, never covering it. The panel minimises to a chip ("Question 2 of 5") and returns as a draggable floating window. Report each answer with `postMessage({type:'lss-sim-answer', taskId, answer, correct})`. Keep answers and results on the device, through rotation, panel changes and part changes. With `?teacher=1`, show every model answer. Add the two challenges in section 7 after the questions, sound with a mute button, a full screen button, tap alternatives to every drag, and the house look (night sky, embedded Bricolage Grotesque and Nunito Sans, amber #F2B84B only for the next press). Stop the animation loop when the page is hidden or the frame is 0 x 0.

Meet every rule in Appendix A and Appendix B below. They are part of this prompt. Then test with touch at 1180 x 820, 1024 x 768 and 820 x 1180, and with a mouse at 1280 x 720 and 1277 x 633, in a real browser and once in WebKit: every question right and wrong, the panel minimised and restored, full screen on and off, every Undo, rotation keeping answers, both challenges finished, no script errors. Report what was tested, what was not, and answer the four review questions for each stage.

