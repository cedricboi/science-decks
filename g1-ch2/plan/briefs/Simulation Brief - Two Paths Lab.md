# Simulation brief: Two Paths Lab (G1 Science Chapter 2 Electricity, Lessons 3 and 4, parts 2.3a to 2.3c)

Written 10 December 2026 for Mr Cedric to build. One file, four scenes. Lesson 3's lab slides open it at Current and at Voltage. Lesson 4's lab slide opens it at Effective resistance (the Faulty component scene follows it). Until the finished file comes back, the lab slides show "Coming soon" and these questions are left out of the Hub.

Kind: **Simulator (PhET-style, explore first)**. File name: `G1-Ch2-Sim-TwoPathsLab.html`.

## 1. Why it is needed

Outcomes (d) to (i) are four statements about series and parallel circuits that students must state and apply. They are easy to memorise and easy to mix up. In the lab students build both kinds of circuit from the same parts, move the ammeters and voltmeters to any point, and see the rule in the numbers and in the brightness of the lamps, including the surprise that a lamp added in parallel is just as bright.

## 2. What students must learn from it

Syllabus K123, 1.2 Electricity, quoted:

- (d) state that the current is the same at every point in a series circuit
- (e) state that the current through the power source is the sum of the currents in the separate branches of a parallel circuit
- (f) state that the voltage across the power source is equal to the sum of voltages across the other components in a series circuit
- (g) state that the voltage is the same across the separate branches of a parallel circuit
- (h) state that the effective resistance increases when the number of resistors connected in series increases
- (i) state that the effective resistance decreases when the number of resistors connected in parallel increases

Textbook and workbook it copies: textbook pages 37 to 41 (three ammeters in a series circuit with two lamps, A1 = A2 = A3, 0.10 A each, A1 = A2 + A3 in parallel, V1 = V2 + V3 in series with 3.0 V, 1.5 V and 1.5 V, V1 = V2 = V3 in parallel with 3.0 V, effective resistance and the figure of identical resistors added in series and in parallel) and workbook 2.3A (two different lamps P and Q, the ammeter at three points in series and in parallel, brightness compared) and 2.3B Part 1 (voltage across lamp A, lamp B and the power source in series and in parallel). Show a real photo of lamps in holders on a lab bench with a multimeter on the first screen.

Misconceptions it must break:

- M1. A lamp uses up current, so the current after a lamp is smaller than before it.
- M4. A battery gives out the same current whatever is connected, so lamps added in parallel must share it and be dimmer.
- M8. Adding more resistors always increases the effective resistance, also in parallel.
- M10. The voltage across every component in a series circuit is the same as the voltage across the power source.

## 3. The idea in one line

A circuit board with clip-in lamps, resistors and meters: build one path or two, put a meter anywhere, and watch the numbers and the glow obey the rules.

## 4. What is on screen

A large circuit board seen from above, drawn as a real lab board with sockets. Four scenes, chosen in the side panel or by `?scene=current`, `?scene=voltage`, `?scene=resistance` or `?scene=faulty`. Each scene keeps its own state.

- **The board** has a battery of two 1.5 V cells (3.0 V), a switch, and a frame of sockets that can be set as "One path (series)" or "Two paths (parallel)" or "Three paths (parallel)" with a labelled switch in the tray. The sockets are drawn on the board, so the student sees the wires change from a single loop to branches.
- **Parts tray** along the bottom, grouped with captions: "Lamps" (identical lamp, lamp P, lamp Q), "Resistors" (10 Ω resistor, up to three), "Meters" (ammeter, voltmeter, up to three of each, numbered A1, A2, A3 and V1, V2, V3), "Time and reset" (Undo, Back to the starting set-up).
- **Placing parts** (rule 7): tap a part, then tap a socket. Sockets that can take it are highlighted. An ammeter can only be placed into a gap in a wire (in series), shown by gold gap markers. A voltmeter can only be placed across a component or across the battery (in parallel), shown by pairs of blue clip markers. This rule is stated in the instruction line the first time ("An ammeter goes into a gap in the wire. A voltmeter goes across a component.").
- **The circuit answers back.** "Close the switch" (amber) runs it. Lamps glow with a brightness drawn from their power (section 5), current arrows move along every path at a speed set by the current in that path, and every meter shows its reading in a large readout on the meter itself (at least 22 px). A "Science view: a model" card is attached to the arrows (rule 30).
- **Scene Current.** Starts with two identical lamps in one path and A1 placed. Prompts lead to moving A1 and adding A2 and A3, then changing to two paths, then swapping in lamps P and Q, as in workbook 2.3A.
- **Scene Voltage.** Starts with two identical lamps in one path and V1 across the battery. Prompts lead to voltmeters across each lamp, then two paths, then brightness compared with one lamp alone. A "Compare" strip keeps snapshots of the last three set-ups side by side with their brightness and readings (rule 32).
- **Scene Effective resistance.** The battery can be taken out. With the battery out, a multimeter on Ω is connected across the whole set of resistors and reads the effective resistance. Students add one, two and three 10 Ω resistors in series, then in parallel. Then they put the battery back and read A1 as each resistor is added in parallel.
- **Scene Faulty component.** Tap a lamp and choose "Make this lamp faulty". The lamp's filament breaks with a small pop. In one path every lamp goes out and every ammeter reads 0.00 A. In two paths the other lamp stays lit and A1 drops to the current of the working branch.
- **Results tab.** Every closed-switch set-up is logged with its arrangement, parts and every meter reading. Rows stay.
- **First screen.** Aim: "Find out how the current changes from one point to another in a circuit." One amber first action: "Close the switch". The circuit is already built with A1 in place, so the first tap lights the lamps and gives a reading at once (S4).

## 5. The numbers

Model values. Ideal cells (no internal resistance), ideal meters, wires with no resistance. Lamps are treated as fixed resistances, which a note in the Results tab says.

| Part | Value |
|---|---|
| Battery | two cells, 1.5 V each, 3.0 V |
| Identical lamp | 15 Ω |
| Lamp P | 10 Ω |
| Lamp Q | 20 Ω |
| Resistor | 10 Ω each |

| Set-up (3.0 V) | Currents | Voltages | Power of each lamp |
|---|---|---|---|
| One identical lamp | 0.20 A | 3.0 V | 0.60 W ("normal glow") |
| Two identical lamps in series | 0.10 A at every point | 1.5 V each, 3.0 V across the battery | 0.15 W each |
| Three identical lamps in series | 0.067 A at every point | 1.0 V each | 0.067 W each |
| Two identical lamps in parallel | 0.20 A in each branch, 0.40 A through the battery | 3.0 V across each branch | 0.60 W each |
| Three identical lamps in parallel | 0.20 A in each branch, 0.60 A through the battery | 3.0 V each | 0.60 W each |
| P and Q in series | 0.10 A at every point | P 1.0 V, Q 2.0 V | P 0.10 W, Q 0.20 W |
| P and Q in parallel | P 0.30 A, Q 0.15 A, battery 0.45 A | 3.0 V each | P 0.90 W, Q 0.45 W |

| Resistors (10 Ω each) | Effective resistance | Current through the battery at 3.0 V |
|---|---|---|
| 1 | 10.0 Ω | 0.30 A |
| 2 in series | 20.0 Ω | 0.15 A |
| 3 in series | 30.0 Ω | 0.10 A |
| 2 in parallel | 5.0 Ω | 0.60 A |
| 3 in parallel | 3.3 Ω (display 3.33 Ω) | 0.90 A |

Brightness: the glow is drawn from the lamp's power, with 0.60 W as normal glow and 0.90 W brighter. A faulty lamp reads 0.00 A in its path. Currents are shown to 2 decimal places (0.067 A to 3), voltages to 1 decimal place. The textbook's own figures (0.10 A, 3.0 V and 1.5 V) appear exactly. Recheck every value by calculation before building.

## 6. The questions

In the Questions tab, one at a time, filtered by scene. A question that needs the student to do something first says so and waits. The card holds the question only.

| Task id | Scene | Question | Answer |
|---|---|---|---|
| g1c2l3-tp-1 | Current | Lamps P and Q are connected in series. Ammeters measure the current at three points in the circuit. Which statement about the three readings is correct? A The reading before lamp P is the largest. B The three readings are the same. ✓ C The reading after lamp Q is the largest. D The reading between the lamps is zero. | B |
| g1c2l3-tp-2 | Current | Lamps P and Q are connected in parallel. The current through lamp P is 0.30 A and the current through lamp Q is 0.15 A. State the current through the power source, in amperes (A). [1] | 0.45 A |
| g1c2l3-tp-3 | Voltage | Two identical lamps are connected in series to a 3.0 V battery. State the voltage across each lamp, in volts (V). [1] | 1.5 V |
| g1c2l3-tp-4 | Voltage | Two identical lamps are connected in parallel to a 3.0 V battery. Which statement about the voltage across each lamp is correct? A Each lamp has 1.5 V across it. B The lamps share 3.0 V unequally. C Each lamp has 3.0 V across it. ✓ D Each lamp has 6.0 V across it. | C |
| g1c2l3-tp-5 | Voltage | Two identical lamps are connected to the same battery, first in series and then in parallel. Which statement about the brightness of the lamps is correct? A The lamps in series are brighter, because the current is the same at every point. B The lamps in parallel are brighter, because each lamp has the full voltage across it. ✓ C The lamps are equally bright, because the battery is the same. D The lamps in series are brighter, because they share the voltage. | B |
| g1c2l3-tp-6 | Voltage | Explain why each lamp in parallel is as bright as one lamp connected alone to the same battery. [2] | The voltage is the same across the separate branches of a parallel circuit. [1] Each lamp has 3.0 V across it, the same as one lamp alone, so each lamp is as bright. [1] |
| g1c2l4-tp-7 | Effective resistance | Identical 10 Ω resistors are connected in parallel, one at a time. State what happens to the effective resistance as each resistor is added. [1] | It decreases. |
| g1c2l4-tp-8 | Effective resistance | Which arrangement of three identical resistors has the highest effective resistance? A three in parallel B three in series ✓ C two in parallel D one resistor alone | B |
| g1c2l4-tp-9 | Faulty component | Two lamps are connected in parallel. One lamp becomes faulty. State what happens to the other lamp. [1] | It stays lit. |
| g1c2l4-tp-10 | Faulty component | Explain why the current through the battery increases when more lamps are connected in parallel. [2] | When more lamps are connected in parallel, the effective resistance decreases. [1] The lower the resistance in a circuit, the higher the current passing through it (or: the current through the power source is the sum of the currents in the separate branches). [1] |

Feedback for a wrong answer points to the evidence on screen ("Look at A1, A2 and A3 after you close the switch."), in the textbook's words. It never says only "Incorrect".

## 7. What makes it fun

- Lamps glow, pop when made faulty, and the board feels like a real kit.
- The parallel surprise: adding a lamp in parallel leaves the first lamp exactly as bright, and the Compare strip proves it side by side.
- A challenge after the questions: "Target readings". A card asks for a circuit that gives A1 = 0.45 A with only two lamps, or a voltmeter reading of 1.0 V across one lamp. Three targets, three stars. Each can be met only by choosing series or parallel and the right lamps.

## 8. Rules it must meet

- Its own single HTML file, offline, no outside libraries. Name: `G1-Ch2-Sim-TwoPathsLab.html`.
- A full screen button, and it also fills the lab overlay when not in full screen. iPad Safari may not allow full screen, so also offer "Add to Home Screen".
- Screens: iPads at 1180x820 and 1024x768 landscape and 820x1180 portrait (touch), and the teacher's laptop at 1280x720 and 1277x633 (mouse).
- Every rule of the iPad standard (rules 1 to 37) and the scaffolding rules (S1 to S26), copied in full in sections A and B at the end of this brief.
- Explore first. No question asks for a reading or a result before the student has built the circuit and closed the switch.
- The side panel has three tabs: Steps, Results and Questions. One question at a time. The panel minimises to a chip ("Question 2 of 6") and returns as a floating window.
- Rule 35 for this simulation: the task is to explain the rules, so meter readings appear automatically once a meter is placed.
- Accurate drawing: every reading and glow is computed from the values in section 5 and checked on the rendered page. Labels at least 13 px, interface text at least 15 px, meter readouts at least 22 px.
- Nothing on screen is worked out from an answer, and no control starts at an answer.
- Animation at 60 frames a second on a school iPad. Idle loops stop after three cycles. Nothing is revealed on a timer.
- House look: night sky background, Bricolage Grotesque 800 for headings, Nunito Sans for the rest, amber (#F2B84B) only for the next press.
- The words are in the teacher's voice: full plain sentences, the textbook's terms ("connected in series", "single path", "separate branches", "effective resistance", "power source"), no figures of speech, no semicolons, no dashes used as punctuation.
- **Answers to the deck.** For every answered question, call `window.parent.postMessage({type:'answer', taskId:'<task id>', answer:'<the text the student chose or typed>', correct:true|false, feedback:'<the feedback shown>'}, '*')`. Use the task ids in section 6 exactly. Keep the full question list in one array named `QUESTIONS` (each item `{id, scene, type, stem, options, answer, marks}`) so each deck adds only its own scenes' questions. When the page address has `?teacher=1`, show the model answers in the Questions tab. Opened alone, keep answers on the device (localStorage inside try/catch).
- Tested in a real browser at every size above, with touch on for the iPad sizes and once in WebKit: every task finished by taps only and again by dragging, every row of section 5 built once and its readings checked, every question answered right and wrong, the panel minimised and restored, Undo after every reset, no script errors. Report what was tested and what still needs a real iPad.

## 9. The build prompt

Copy everything between the two lines into your builder (for example a chat with /simforge and /labbench). Sections A and B after it are part of the prompt.

---

Build one offline single-file HTML simulation called `G1-Ch2-Sim-TwoPathsLab.html` for Sec 3 G1 Science (syllabus K123), Chapter 2 Electricity, Lessons 3 and 4, parts 2.3a to 2.3c. Follow sections 2 to 8 of this brief exactly: the four scenes chosen by `?scene=current|voltage|resistance|faulty`, every value in section 5, the questions and task ids in section 6, and the rules in section 8. Draw a crafted lab circuit board with the labbench kit: a 3.0 V battery of two cells, a switch, sockets that change from one path to two or three paths, clip-in lamps (identical 15 Ω, P 10 Ω, Q 20 Ω), 10 Ω resistors, and numbered ammeters and voltmeters whose readings sit on the meters in large type. Ammeters can only be placed into gaps in a wire and voltmeters only across a component or the battery. Every reading, every lamp's glow and the current arrows are computed from section 5. Keep a Compare strip of the last three set-ups. Lay it out for an iPad in landscape first: the board takes at least 60 % of the width, one collapsible side panel with Steps, Results and Questions tabs, a compact parts tray along the bottom with captions over each group, and an instruction line beside the tray for every message. Give portrait its own stacked layout. Every task works by tap-then-tap as well as by dragging, every touch target is at least 44 px, and every state is written in words. The first screen shows the board, the aim and one amber first action, "Close the switch". Support fades as students succeed, and an "Explore on my own" switch hides the prompts. Every reset says what it cleared and offers Undo. Every set-up stays in the Results table. Report every answer to the deck with postMessage as section 8 sets out, and keep the questions in a `QUESTIONS` array with a `scene` field. Test with touch at 1180x820, 1024x768 and 820x1180, with a mouse at 1280x720 and 1277x633, and once in WebKit. Report what was tested, the smallest font and touch target measured, the four review questions (orientation, confidence, understanding, independence) answered for each stage, and what still needs a real iPad and real students.

---

## A. The iPad standard, rules 1 to 37 (6 December 2026)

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

## B. Scaffolding and comfort: students begin, then grow independent (set 6 December 2026)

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
