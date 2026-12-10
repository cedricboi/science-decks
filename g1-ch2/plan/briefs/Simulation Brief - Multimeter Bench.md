# Simulation brief: Multimeter Bench (G1 Science Chapter 2 Electricity, Lesson 1, parts 2.1a to 2.1c)

Written 10 December 2026 for Mr Cedric to build. The deck's three lab slides in Lesson 1 open this file, each at its own scene. Until the finished file comes back, the lab slides show "Coming soon" and these questions are left out of the Hub.

Kind: **Simulator (PhET-style, explore first)**. File name: `G1-Ch2-Sim-MultimeterBench.html`.

## 1. Why it is needed

Outcome (c) asks students to use a multimeter, and most G1 students have never held one. The workbook's 2.1A to 2.1C are full practicals, but a class set of multimeters gives each pair one try at each step, and nobody sees what a wrong connection does without risking the meter. On this bench students set up the probes and the knob themselves, connect the meter the right way and the wrong way, and see what each choice does, so the real practical goes faster and safer.

## 2. What students must learn from it

Syllabus K123, 1.2 Electricity, quoted:

- (c) use a multimeter to measure current, voltage and resistance
- (a) draw and interpret circuit diagrams, and set up circuits, with power sources (cell or battery), switches, lamps, resistors (fixed and variable), bells, fuses, ammeters and voltmeters

Textbook and workbook it copies: textbook pages 24 to 30 (closed circuit with a lamp and a bell, current from + to −, ampere and milliampere, ammeter and multimeter in series, voltage provides the energy needed for current, volt and millivolt, voltmeter and multimeter in parallel, resistance opposes current, ohm and kiloohm, fixed and variable resistors, multimeter measuring resistance with no power source) and workbook 2.1A, 2.1B and 2.1C (black probe in COM, red probe in A for current or VΩ for voltage and resistance, knob to A, V or Ω, COM nearer the negative terminal, a negative reading when reversed, resistors X, Y and Z, a variable resistor with slider positions A, B and C, then the current through it). Show a real photo of a digital multimeter, a lamp holder and a bell on the first screen beside the drawn bench, because the real object is always shown with the model.

Misconceptions it must break:

- M1. A lamp uses up current, so the current after a lamp is smaller than before it.
- M2. An ammeter can be connected across a component, the same way as a voltmeter.
- M3. Voltage passes through a circuit like current, so a voltmeter is connected in series.
- M5. A multimeter can measure resistance while the cells are connected.
- M6. Only resistors have resistance, or a higher resistance gives a higher current.

## 3. The idea in one line

A lab bench with a big digital multimeter: plug in the probes, turn the knob, clip the probes into a circuit, close the switch and read the display, then find out what happens when the meter is connected the wrong way.

## 4. What is on screen

One bench seen from slightly above, drawn large. Three scenes, chosen in the side panel or by the page address `?scene=current`, `?scene=voltage` or `?scene=resistance`. Each scene keeps its own state.

- **The multimeter** sits at the front right, drawn at least 260 px tall: a 4-digit display (live readout at least 28 px), a central knob with the positions OFF, V, A and Ω, and three ports labelled A, COM and VΩ. The black probe and the red probe hang from it on leads.
- **Setting up the meter** (iPad rule 7): tap a probe, then tap a port, and the plug slides in. Tap the knob position to turn it. The display shows what the setting is in words under the digits ("Setting: current (A)").
- **Scene Current.** Two 1.5 V cells in a holder (3.0 V), a switch, a lamp in a holder and a bell, joined in a single loop by wires, as in the textbook's figure. Four clip points are marked on the circuit with labels: "between the cells and the switch", "between the switch and the lamp", "between the lamp and the bell", "between the bell and the cells". To put the meter in series, tap a clip point and the wire opens there with two gold clips. Tap a probe, then a clip, for each probe. Points across a component ("across the lamp", "across the bell", "across the cells") are also offered, so students can make the mistake.
- **Scene Voltage.** The same circuit, closed. The clip points offered are the two ends of the lamp, the two ends of the bell and the two terminals of the cells, and also the four series points.
- **Scene Resistance.** The cells can be lifted out of the circuit into a tray. On the bench lie resistors X, Y and Z, the bell, a connecting wire and a variable resistor with a slider and the marks A, B and C on its track. Tap an item, then tap the "Measure here" clips on the bench. A second part, "Current through the variable resistor", puts the variable resistor into the circuit with the cells and the meter on A, as in workbook figure 6.
- **The circuit answers back.** Close the switch with the amber button "Close the switch": the lamp glows (brightness from its power, section 5), the bell rings (a short ring and a vibrating hammer, with a mute button), and current arrows move from + to − along the wires at a speed that grows with the current. A small "Model" card beside the arrows says "Science view: a model. You cannot see current in a real wire." and can be switched off (rule 30).
- **Wrong connections answer back too**, in the instruction line, never as a warning over the bench (rule 26):
  - Probes reversed (COM nearer the + terminal): the reading is negative. "The reading is negative. Connect the COM probe nearer the negative (−) terminal of the cells."
  - Knob on A, meter across the lamp: the lamp goes out, the bell rings louder, the meter reads 0.75 A. "The lamp went out. On the current setting the multimeter must be connected in series."
  - Knob on A, meter across the cells: the probes are not allowed to close. "On the current setting this would join the cells directly. Move one probe." Nothing is drawn burning or exploding.
  - Knob on V, meter in series: the lamp and the bell go off, the meter reads 3.0 V. "The lamp and the bell stopped. On the voltage setting the multimeter must be connected in parallel."
  - Knob on Ω with the cells in the circuit: the display shows "----". "Take the cells out before measuring resistance."
  - Red probe in VΩ with the knob on A, or in A with the knob on V or Ω: the display shows "0.00" and the line says "Check the port of the red probe."
- **Results tab.** Every reading is logged automatically: scene, setting, where the probes are, reading with unit. Readings stay for comparison (rule 32).
- **First screen.** Aim: "Measure the current passing through the lamp with the multimeter." One amber first action: "Plug the black probe into COM". The circuit is already built and closed in Current, and the lamp is lit, so the first tap succeeds at once (S4).

## 5. The numbers

Model values, ideal cells (no internal resistance), ideal meter (0 Ω on A, a very high resistance on V). The lamp is treated as a fixed resistance, and a small note under the Results tab says so.

| Part | Value |
|---|---|
| Two cells | 1.5 V each, 3.0 V together |
| Lamp | 6.0 Ω |
| Bell | 4.0 Ω |
| Connecting wire | 0.1 Ω (shown when measured, ignored in the circuit) |
| Current, closed circuit | 3.0 ÷ 10.0 = 0.30 A at every series point |
| Voltage across the lamp | 1.8 V |
| Voltage across the bell | 1.2 V |
| Voltage across the cells | 3.0 V |
| Reversed probes | −0.30 A, −1.8 V and so on |
| A setting across the lamp | lamp short-circuited, 3.0 ÷ 4.0 = 0.75 A through the meter and bell, lamp off |
| V setting in series | 3.0 V, lamp and bell off |
| Resistor X | 47.0 Ω |
| Resistor Y | 1.000 kΩ (display "1.000" with "kΩ") |
| Resistor Z | 10.0 Ω |
| Bell | 4.0 Ω |
| Variable resistor | 2.0 Ω for each cm of coil in the circuit. A at 5 cm = 10.0 Ω, B at 10 cm = 20.0 Ω, C at 15 cm = 30.0 Ω. The slider moves smoothly from 0 to 20 cm |
| Current through the variable resistor, 3.0 V | A 0.30 A, B 0.15 A, C 0.10 A |
| Explore further, lamp added in series | A 0.19 A, B 0.12 A, C 0.083 A, the lamp dimmer each time |

Lamp brightness is drawn from its power (current × voltage): 0.54 W in the lamp-and-bell circuit is "normal glow". Display: current to 2 decimal places (0.30), voltage to 1 decimal place (1.8), resistance to 1 decimal place under 200 Ω and in kΩ above 1000 Ω. Recheck every value by calculation before building.

These values are not the workbook's. The workbook's answers are not given away.

## 6. The questions

In the Questions tab, one at a time, filtered by scene. A question that needs the student to do something first says so and waits ("Connect the multimeter in series and close the switch."). The card holds the question only.

| Task id | Scene | Question | Answer |
|---|---|---|---|
| g1c2l1-mb-1 | Current | State the current passing through the lamp, in amperes (A). [1] | 0.30 A |
| g1c2l1-mb-2 | Current | The probes are swapped so that the COM probe is nearer the positive terminal of the cells. Which statement describes the reading on the multimeter? A It shows 0.30 A, because the current is the same. B It shows 0 A, because no current passes. C It shows −0.30 A, because the probes are the wrong way round. ✓ D It shows 0.60 A, because the current passes twice. | C |
| g1c2l1-mb-3 | Current | The multimeter is moved to the point between the lamp and the bell. State the current at this point, in amperes (A). [1] | 0.30 A |
| g1c2l1-mb-4 | Voltage | State the voltage across the lamp, in volts (V). [1] | 1.8 V |
| g1c2l1-mb-5 | Voltage | The multimeter, set to measure voltage, is connected in series with the lamp. Which statement describes what happens? A The lamp does not light up, because the multimeter is not connected in parallel. ✓ B The lamp gets brighter, because the multimeter adds voltage. C The lamp stays the same, because the multimeter has no effect. D The lamp flickers, because the voltage changes direction. | A |
| g1c2l1-mb-6 | Resistance | Resistors X, Y and Z are measured. Which resistor has the highest resistance? A resistor X B resistor Y ✓ C resistor Z D all three are the same | B |
| g1c2l1-mb-7 | Resistance | The slider of the variable resistor is moved from A to C. State what happens to the current passing through the variable resistor. Explain your answer. [2] | The current decreases. [1] The resistance of the variable resistor increases, and the higher the resistance in a circuit, the lower the current passing through it. [1] |

Feedback for a wrong answer points to the evidence on screen ("Look at the display after you swap the probes."), in the textbook's words. mb-6 feedback on X or Z: "Compare the units first. 1.000 kΩ is 1000 Ω." It never says only "Incorrect".

## 7. What makes it fun

- The probes plug in with a click, the knob turns with a detent, the bell actually rings and the lamp glows.
- Mistakes are safe and dramatic: the lamp goes dark, the bell gets louder, the display goes negative. Students are invited to break it.
- A challenge after the questions: "Mystery box". A sealed box with two terminals holds one of the resistors. Students measure it and name it. Three boxes, three stars. Then "Find the fault": one wire in the circuit is broken. Students use the voltage setting to find which part has the full 3.0 V across it.

## 8. Rules it must meet

- Its own single HTML file, offline, no outside libraries. Name: `G1-Ch2-Sim-MultimeterBench.html`.
- A full screen button, and it also fills the lab overlay when not in full screen. iPad Safari may not allow full screen, so also offer "Add to Home Screen".
- Screens: iPads at 1180x820 and 1024x768 landscape and 820x1180 portrait (touch), and the teacher's laptop at 1280x720 and 1277x633 (mouse).
- Every rule of the iPad standard (rules 1 to 37) and the scaffolding rules (S1 to S26), copied in full in sections A and B at the end of this brief.
- Explore first. No question asks for a reading or a result before the student has made the measurement on the bench.
- The side panel has three tabs: Steps, Results and Questions. One question at a time. The panel minimises to a chip ("Question 2 of 7") and returns as a floating window.
- Rule 35 for this simulation: the task is to read the meter, so the readings appear only on the multimeter's display, never in a separate readout that skips the meter.
- Accurate drawing: every reading and brightness is computed from the values in section 5 and checked on the rendered page. Labels at least 13 px, interface text at least 15 px, the meter's display at least 28 px.
- Nothing on screen is worked out from an answer, and no control starts at an answer (the knob starts at OFF, the probes start unplugged, the slider starts at 0 cm).
- Animation at 60 frames a second on a school iPad. Idle loops stop after three cycles. Nothing is revealed on a timer.
- House look: night sky background, Bricolage Grotesque 800 for headings, Nunito Sans for the rest, amber (#F2B84B) only for the next press.
- The words are in the teacher's voice: full plain sentences, the textbook's terms ("connected in series", "connected in parallel", "closed circuit", "the positive (+) terminal"), no figures of speech, no semicolons, no dashes used as punctuation.
- **Answers to the deck.** For every answered question, call `window.parent.postMessage({type:'answer', taskId:'<task id>', answer:'<the text the student chose or typed>', correct:true|false, feedback:'<the feedback shown>'}, '*')`. Use the task ids in section 6 exactly. Keep the full question list in one array named `QUESTIONS` (each item `{id, scene, type, stem, options, answer, marks}`) so the deck can read the wording and add only the scene's questions to each lab slide. When the page address has `?teacher=1`, show the model answers in the Questions tab. Opened alone, keep answers on the device (localStorage inside try/catch).
- Tested in a real browser at every size above, with touch on for the iPad sizes and once in WebKit: every task finished by taps only and again by dragging, every question answered right and wrong, every wrong connection in section 4 made once, the panel minimised and restored, Undo after every reset, no script errors. Report what was tested and what still needs a real iPad.

## 9. The build prompt

Copy everything between the two lines into your builder (for example a chat with /simforge and /labbench). Sections A and B after it are part of the prompt.

---

Build one offline single-file HTML simulation called `G1-Ch2-Sim-MultimeterBench.html` for Sec 3 G1 Science (syllabus K123), Chapter 2 Electricity, Lesson 1, parts 2.1a to 2.1c. Follow sections 2 to 8 of this brief exactly: the aim, the three scenes chosen by `?scene=current|voltage|resistance`, every value in section 5, the questions and task ids in section 6, and the rules in section 8. Draw the bench, the digital multimeter (ports A, COM and VΩ, knob OFF, V, A, Ω, a large display), the cells, switch, lamp, bell, resistors X, Y and Z and the variable resistor as a crafted isometric scene with the labbench kit, and show a real photo of a digital multimeter, a lamp holder and a bell on the first screen. Every reading, the lamp's glow and the current arrows are computed from section 5, including every wrong connection listed in section 4 (reversed probes, the current setting across the lamp, the voltage setting in series, the resistance setting with the cells in), and each wrong connection is explained in the instruction line in the textbook's words. Lay it out for an iPad in landscape first: the bench takes at least 60 % of the width, one collapsible side panel with Steps, Results and Questions tabs, a compact tool tray along the bottom with captions over each group, and an instruction line beside the tray for every message. Give portrait its own stacked layout. Every task works by tap-then-tap as well as by dragging, every touch target is at least 44 px, and every state is written in words. The first screen shows the bench, the aim and one amber first action, "Plug the black probe into COM". Support fades as students succeed, and an "Explore on my own" switch hides the prompts. Every reset says what it cleared and offers Undo. Every reading stays in the Results table. Report every answer to the deck with postMessage as section 8 sets out, and keep the questions in a `QUESTIONS` array with a `scene` field. Test with touch at 1180x820, 1024x768 and 820x1180, with a mouse at 1280x720 and 1277x633, and once in WebKit. Report what was tested, the smallest font and touch target measured, the four review questions (orientation, confidence, understanding, independence) answered for each stage, and what still needs a real iPad and real students.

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
