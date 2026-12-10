# Simulation brief: Circuit Bench (K223 Topic 10, parts 10.3 and 10.4)

Written 11 December 2026 to the lesson-gold-standard skill, section 10. Mr Cedric builds this himself from the build prompt in section 9, then gives the file back. Claude tests it to the rules in the appendices and puts it into Lesson 2 on two lab slides, `c2-emf-lab` (opens `?part=emf`) and `c2-wire-lab` (opens `?part=wire`). Until then both slides show the lab card with "Coming soon".

## 1. Why it is needed

E.m.f., p.d. and resistance are defined with words that students cannot see: work done per unit charge, and a ratio of p.d. to current. The syllabus names two misconceptions for this topic, that a battery supplies the same current whatever the circuit, and that a battery stores or provides charge. In the E.m.f. part students put a voltmeter across cells of different sizes, then across a lamp, and watch each coulomb pick up energy at the cell and give it out in the lamp. In the Wire part they slide a clip along a resistance wire on a metre rule, swap in thicker wires, read the meters and work out the resistance. The deck's two clashes (a small AA cell and a big D cell giving the same reading, and a lamp dimming as a longer pencil lead goes into the circuit) are explained here, so nothing in the lab states them before the student has seen them.

## 2. What students must learn from it

Syllabus outcomes (N(A) Science (Physics) 2023, Topic 10), quoted:

- (f) "state that the electromotive force (e.m.f.) of an electrical source of energy is measured in volts"
- (g) "state that the potential difference (p.d.) across a component in a circuit is the work done per unit charge in driving charge through the component and that it is measured in volts"
- (h) "state that resistance = p.d. / current"
- (i) "apply the relationship R = V / I to new situations or to solve related problems"
- (j) "recall and apply the relationship of the proportionality between resistance and the length and cross-sectional area of a wire to new situations or to solve related problems"

Sentence frames used word for word in feedback and model answers:

- F9 The electromotive force (e.m.f.) of a source is the work done by the source in driving a unit charge around a complete circuit. E.m.f. is measured in volts (V).
- F10 The potential difference (p.d.) across a component is the work done per unit charge in driving charge through the component. P.d. is measured in volts (V).
- F11 Resistance = p.d. ÷ current, or R = V ÷ I. Resistance is measured in ohms (Ω).
- F12 The resistance of a wire is directly proportional to its length and inversely proportional to its cross-sectional area. The longer the wire, the larger its resistance. The thicker the wire, the smaller its resistance.
- F13 A cell does not store charge. The charges are already in the wires and the components. The cell does work to drive the charges around the circuit.

Misconceptions it must break:

- M5 A battery stores charge and gives it out, and the charge is used up when the battery goes flat.
- M6 A battery supplies the same current whatever the circuit.
- M7 A bigger cell has a bigger e.m.f.
- M8 A longer or thinner wire lets current through more easily, or length makes no difference.

Real apparatus shown with the model: photos of AA, C and D cells, a 9 V battery, a digital multimeter, resistance wire and a metre rule (Wikimedia Commons, credited on screen). Each circuit drawing stands beside its real photo in the Steps tab.

## 3. The idea in one line

Two benches in one file. E.m.f.: put the voltmeter across any cell or across the lamp, and watch every coulomb pick up joules at the cell and drop them in the lamp. Wire: slide the clip along a resistance wire, swap in thicker wires, read the meters and work out the resistance.

## 4. What is on screen

Full screen, landscape first, one scene per part, no page scrolling. The experiment takes at least 60 % of the width, with one collapsible side panel (tabs Steps, Results, Questions) and a compact tray along the bottom (iPad rules 1 to 6).

### Part E.m.f. (`?part=emf`)

- **The cells.** An AA cell, a C cell, a D cell (all 1.5 V) and a 9 V battery, drawn to their real sizes against a 1 cm grid (AA 14.5 mm × 50.5 mm, C 26.2 mm × 50 mm, D 34.2 mm × 61.5 mm, 9 V 26.5 mm × 17.5 mm × 48.5 mm), with their labels hidden until the voltmeter has been placed across them once.
- **The voltmeter.** A digital voltmeter with two leads. Tap the voltmeter, then tap the two ends of a cell, the two ends of the lamp, or the two ends of a wire, to connect it across them. Its reading is shown at 22 px or more, to 0.01 V: 1.50 V across any 1.5 V cell, 9.00 V across the 9 V battery.
- **The circuit.** Tap a cell to put it in the circuit holder. The circuit is the cell, a switch and a lamp, with an ammeter. In this lab the wires and the cell waste no energy, so the p.d. across the lamp equals the e.m.f. of the cell (a card says "In this lab, the wires and the cell waste no energy.").
- **Energy view** (a switch, labelled "Science view: a model. Each box is one coulomb of charge."). Coulomb boxes move round the circuit. At the cell each box is loaded with energy blocks (1.5 blocks, each block 1 J, for a 1.5 V cell, and 9 blocks for the 9 V battery), and in the lamp each box unloads them as light and heat. The boxes are never created at the cell and never vanish in the lamp: the same boxes go round and round.
- **Run until flat.** A "Run the cell until it is flat" button (Explore further) runs time quickly: the cell's energy store bar falls, then the boxes stop moving. The counter "Coulomb boxes in the circuit: 12" stays the same throughout.
- **Tray groups:** "Cells" (AA, C, D, 9 V), "Voltmeter" (Connect across, Remove), "Circuit" (Close the switch or Open the switch, in words), "Science view" (Energy view On or Off), "Time and reset" (Pause, Run the cell until it is flat, Back to the starting set-up with Undo).
- **Results tab:** every voltmeter reading kept: what it was across, the reading.

### Part Wire (`?part=wire`)

- **The bench.** A metre rule with three nichrome wires stretched along it: wire A (cross-sectional area 0.071 mm², 16 Ω per metre), wire B (twice the cross-sectional area of A, 8.0 Ω per metre) and wire C (four times the cross-sectional area of A, 4.0 Ω per metre). The wires are drawn with thicknesses in the same ratio, with the card "Thicknesses enlarged 20 times." A fixed clip at 0 cm and a sliding clip.
- **The circuit.** A power supply set to 2.0 V, an ammeter in series with the length of wire between the clips, and a voltmeter across that length. In this lab the supply and the leads waste no energy, so the voltmeter reads 2.0 V.
- **The sliding clip.** Tap a position on the rule (labelled points every 5 cm from 25 cm to 100 cm appear on the wire when it is selected, rule 12) or drag the clip. Lengths from 0.25 m to 1.00 m only, so the current stays at 2.0 A or less. The length between the clips is shown at 22 px or more.
- **Readouts:** the ammeter (A, to 0.001 A) and the voltmeter (V, to 0.01 V). The resistance is never shown automatically. The student works it out (rule 35).
- **Results tab:** each reading the student keeps ("Keep this reading"): wire, length, V, I, and a "Resistance (Ω)" box the student types, checked in words ("Correct: 2.0 ÷ 0.25 = 8.0 Ω" or "Not yet. Divide the p.d. by the current.").
- **A "Plot" switch** (Explore further) plots the kept resistance against length for each wire, one scale per axis, straight lines through the origin.
- **Tray groups:** "Wire" (A, B, C), "Clip" (− 5 cm, + 5 cm), "Circuit" (Switch on or Switch off), "Keep" (Keep this reading), "Time and reset" (Back to the starting set-up with Undo). The clip starts at 75 cm on wire A.

## 5. The numbers

| Quantity | Value |
|---|---|
| E.m.f. of an AA, C or D cell | 1.50 V |
| E.m.f. of the 9 V battery | 9.00 V |
| Current in the e.m.f. circuit (lamp of resistance 6.0 Ω) | 0.25 A with a 1.5 V cell, 1.50 A with the 9 V battery |
| Energy blocks per coulomb box | 1.5 (1.5 V cell), 9 (9 V battery), 1 block = 1 J |
| Coulomb boxes in the circuit | 12, always |
| Supply p.d. in the Wire part | 2.0 V |
| Wire A | 16 Ω per metre, area 0.071 mm² |
| Wire B | 8.0 Ω per metre, area 0.14 mm² |
| Wire C | 4.0 Ω per metre, area 0.28 mm² |
| Wire A at 0.50 m | 8.0 Ω, 0.250 A |
| Wire A at 1.00 m | 16 Ω, 0.125 A |
| Wire B at 0.50 m | 4.0 Ω, 0.500 A |
| Wire C at 0.25 m | 1.0 Ω, 2.000 A |

The current is always I = 2.0 ÷ (resistance per metre × length).

## 6. The questions

One at a time in the Questions tab, with the evidence still on screen (rules 18 and S21). Store them in one top-level array in the file, `const Q=[...]`, each item `{id, part, type:'mc'|'num'|'open', stem, opts, ans, why, model}`, so the deck can read the same wording. Report each answer with `postMessage({type:'lss-sim-answer', taskId, answer, correct})`. In `?teacher=1` show every model answer. The task ids must stay exactly as below.

Part E.m.f. (`c2-emf-lab`):

| Task id | Type | Question | Answer, and feedback for the likely wrong answers |
|---|---|---|---|
| cb-e1 | num | Connect the voltmeter across the D cell. State the reading on the voltmeter, in volts (V). [1] | 1.5. 9: that is the 9 V battery. Look again at the D cell. |
| cb-e2 | mc | The voltmeter is moved from the AA cell to the D cell. Which statement is correct? A Both cells have an e.m.f. of 1.5 V, because the e.m.f. does not depend on the size of the cell. B The D cell has a larger e.m.f., because the D cell is bigger. C The AA cell has a larger e.m.f., because the AA cell is newer. D Neither cell has an e.m.f. until it is in a circuit. | A. B: look at both readings in the Results tab. The bigger cell gives the same reading. C: the readings are the same. D: the voltmeter reads 1.5 V across a cell on its own. Correct: "Tell your partner how you knew." |
| cb-e3 | mc | The p.d. across the lamp is 1.5 V. Which statement is correct? A 1.5 C of charge flows through the lamp every second. B 1.5 J of work is done to drive each coulomb of charge through the lamp. C 1.5 A flows through the lamp. D The lamp stores 1.5 J of energy. | B. A and C: charge flowing every second is the current, in amperes. Look at the ammeter. D: the energy is given out by the lamp as light and heat, not stored. |
| cb-e4 | mc | The cell is run until it is flat. What has happened to the charges in the circuit? A The charges are still in the circuit, but the cell can no longer do work to drive them round. B The charges have all been used up by the lamp. C The charges have gone back into the cell. D The charges have leaked out of the wires. | A. B, C and D: look at the counter. There are still 12 coulomb boxes in the circuit. A cell does not store charge. |
| cb-own-emf | open | State what is meant by the e.m.f. of a cell. [1] | Model (F9): The e.m.f. of a cell is the work done by the cell in driving a unit charge around a complete circuit. |

Part Wire (`c2-wire-lab`):

| Task id | Type | Question | Answer, and feedback |
|---|---|---|---|
| cb-w1 | num | Set the clip at 0.50 m on wire A. State the current, in amperes (A). [1] | 0.25. 2.0: that is the p.d. in volts. Read the ammeter. |
| cb-w2 | num | Calculate the resistance of 0.50 m of wire A, in ohms (Ω). [2] | 8.0. 0.125: you divided the current by the p.d. R = V ÷ I. 0.5: you multiplied. |
| cb-w3 | mc | The length of wire A between the clips is doubled from 0.50 m to 1.00 m. What happens to the resistance of the wire? A The resistance doubles. B The resistance halves. C The resistance stays the same. D The resistance increases by 0.50 Ω. | A. B: the current halves, so the resistance doubles. C: look at your kept readings. D: the resistance is directly proportional to the length, so doubling the length doubles it. |
| cb-w4 | mc | Wire B has twice the cross-sectional area of wire A. Both lengths are 0.50 m. Which statement is correct? A Wire B has half the resistance of wire A. B Wire B has twice the resistance of wire A. C Both wires have the same resistance. D Wire B has four times the resistance of wire A. | A. B and D: a thicker wire has a smaller resistance. C: the current through wire B is larger, so its resistance is smaller. |
| cb-own-wire | open | Describe how the resistance of a wire depends on its length and on its cross-sectional area. [2] | Model (F12): The resistance of a wire is directly proportional to its length and inversely proportional to its cross-sectional area. The longer the wire, the larger its resistance. The thicker the wire, the smaller its resistance. |

Wording follows the teacher's voice (VOICE.md): the question only, the unit in brackets, the textbook frames in feedback. Explore first: nothing asks for a reading before the student has used the meter or moved the clip. There is no prediction question.

## 7. What makes it fun

- E.m.f.: the coulomb boxes pop with a little sparkle as they unload in the lamp. A "Cell detective" challenge after the questions: four unlabelled cells, find the odd one out with the voltmeter alone, a star for the fewest connections.
- Wire: a "Target current" challenge after the questions: three targets, 0.25 A, 0.50 A and 1.00 A, each checked in words, a star for each. Each target can be reached on at least one wire at a marked point (0.25 A: wire A at 0.50 m or wire B at 1.00 m; 0.50 A: wire A at 0.25 m, wire B at 0.50 m or wire C at 1.00 m; 1.00 A: wire B at 0.25 m or wire C at 0.50 m). In the challenge the ammeter shows the reading only after "Switch on" is pressed, and each switch-on counts as a try, so the target is reached by working it out from R = V ÷ I and the resistance per metre, not by sliding until the number matches. Three tries per target.
- Sound and motion on every action, with a mute button.

## 8. Rules it must meet

- Its own single HTML file, offline, no outside libraries or fonts loaded from the web. Name: `K223-T10-Sim-CircuitBench.html`. Opens in E.m.f. with `?part=emf` and in Wire with `?part=wire`. With no part given, a start screen offers both.
- Full screen button. Fills the lab overlay when not full screen. Works on iPads at 1180 x 820 and 1024 x 768 landscape and 820 x 1180 portrait, and on the teacher's laptop at 1280 x 720 (full screen) and 1277 x 633 (Chrome window), by touch and by mouse.
- Every rule in Appendix A (iPad rules 1 to 37) and Appendix B (scaffolding rules S1 to S26 and the four review questions). The stages are Set up, Explore and observe, Explain, and Explore further. There is no Predict stage. The first screen in E.m.f. shows the aim "Find out what a voltmeter tells us about a cell and a lamp." and one amber first action, "Connect the voltmeter across the AA cell". In Wire the aim is "Find out how the length and the thickness of a wire change its resistance." and the first action is "Switch on".
- Accurate drawing (figure-accuracy): the cells drawn to their real sizes against the grid, the clip position agrees with the rule, the plot has one scale per axis, every meter agrees with section 5. Measure before handing it back.
- House look: night sky, Bricolage Grotesque headings, Nunito Sans text (embedded), amber (#F2B84B) only for the next press.
- Answers: `postMessage` as in section 6, stable task ids, answers kept on the device when opened alone, `?teacher=1` shows model answers.
- The lab must stop its animation loop when it is hidden or when its frame has zero size, because the deck unloads the lab's frame when the student goes back to the slides.
- Animation at 60 frames a second on a school iPad. Loops stop after three cycles when idle. Nothing is revealed on a timer.

## 9. The build prompt

Copy everything below the line, including Appendix A and Appendix B, into your builder (for example a chat with the /simforge and /labbench skills). When the file is finished, give it back and Claude tests it and puts it into the deck.

---

Build one offline single-file HTML simulation called `K223-T10-Sim-CircuitBench.html` for Sec 4 G2 Science (Physics), K223 Topic 10 Electric Charge and Current of Electricity. It has two parts in one file, chosen by `?part=emf` and `?part=wire` (a start screen offers both when no part is given). Follow sections 2 to 8 of this brief exactly, including every value in section 5 and every question, answer and feedback line in section 6, word for word.

E.m.f.: AA, C and D cells (1.50 V) and a 9 V battery (9.00 V) drawn to their real sizes on a 1 cm grid, labels hidden until measured once. A digital voltmeter connected by tap, then tap on the two ends of a cell, the lamp or a wire, reading to 0.01 V at 22 px or more. A circuit of the chosen cell, a switch, a 6.0 Ω lamp and an ammeter (0.25 A with a 1.5 V cell, 1.50 A with the 9 V battery), with the card "In this lab, the wires and the cell waste no energy." An Energy view, labelled a model, where 12 coulomb boxes go round and round, each loaded with 1.5 one-joule blocks at a 1.5 V cell (9 at the 9 V battery) and unloading them in the lamp. "Run the cell until it is flat" drains the cell's energy bar until the boxes stop, while the counter "Coulomb boxes in the circuit: 12" never changes.

Wire: a metre rule with nichrome wires A (16 Ω per metre), B (twice the area, 8.0 Ω per metre) and C (four times the area, 4.0 Ω per metre), thicknesses in the same ratio with "Thicknesses enlarged 20 times.", a 2.0 V supply, an ammeter in series and a voltmeter across the length between a fixed clip at 0 cm and a sliding clip (tap a labelled point every 5 cm from 25 cm to 100 cm, or drag; starts at 75 cm on wire A). Meters to 0.001 A and 0.01 V. The resistance is never shown: the student keeps readings and types the resistance in the Results tab, checked in words. A Plot switch plots resistance against length for each wire.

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

