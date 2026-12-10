# Simulation brief: Plug Meter Lab (G1 Science Chapter 2 Electricity, Lesson 5, parts 2.4a and 2.4b)

Written 10 December 2026 for Mr Cedric to build. The deck's two lab slides in Lesson 5 open this file, at Ratings and at Bench. Until the finished file comes back, the lab slides show "Coming soon" and these questions are left out of the Hub.

Kind: **Simulator (PhET-style, explore first)**. File name: `G1-Ch2-Sim-PlugMeterLab.html`.

## 1. Why it is needed

Outcomes (k) and (l) ask students to read voltage and power ratings on a label and to use P = IV. On paper the label is a row of small numbers, and P = IV is a formula with three letters. In the lab students plug real-looking appliances into a plug-in power meter (the kind sold in hardware shops), see the voltage and current for each one, work out the power themselves and only then see the meter's power reading. They also see what the voltage rating means: a hair dryer made for 110 V draws twice its rated current on Singapore's 230 V and the fuse in the plug breaks the circuit, until a step-down transformer is used.

## 2. What students must learn from it

Syllabus K123, 1.2 Electricity, quoted:

- (k) identify voltage rating and power rating found on a label of an electrical appliance
- (l) recall and apply the relationship power = current × voltage to solve problems

Textbook and workbook it copies: textbook pages 43 to 46 (the information label with 230 to 240 V and 1200 W, the voltage rating and what happens at a higher voltage, a transformer for appliances with a different voltage rating, the power rating in joules each second, the table of kettle 1800 W, rice cooker 500 W, refrigerator 200 W and microwave oven 800 W, P = IV, the lamp with 2 A and 12 V giving 24 W, and E = P × t giving 240 J in 10 s) and workbook 2.4A (labels from Singapore and countries X, Y and Z, the current through an appliance from P = IV, the device needed for a hair dryer from country Z). Show a real photo of a plug-in power meter, a three-pin plug with its fuse and an information label on the first screen.

Misconceptions it must break:

- M12. An appliance works better or faster at a voltage higher than its voltage rating.
- M11. An appliance with a higher power rating always uses more electrical energy, whatever the time taken.
- The power rating and the voltage rating are mixed up on a label.

## 3. The idea in one line

Plug appliances into a meter, read the voltage and current, work out the power before the meter shows it, and find out why a 110 V hair dryer must not go straight into a Singapore socket.

## 4. What is on screen

Two scenes, chosen in the side panel or by `?scene=ratings` or `?scene=bench`. Each keeps its own state.

- **Scene Ratings.** A kitchen counter with a wall socket (Singapore three-pin, 230 V written on a small plate beside it), a plug-in power meter plugged into it, and a shelf of appliances: kettle, rice cooker, refrigerator, microwave oven, hair dryer (made for use in Singapore) and hair dryer (made for use in country Z). A step-down transformer (230 V to 110 V) waits in the tray.
  - Tap an appliance and its information label opens large, the way it looks on the real appliance: model, serial number, voltage rating, frequency and power rating. The student taps the voltage rating and the power rating on the label to mark them (iPad rule 7), and each is named in words when found.
  - Tap "Plug into the meter", then the switch on the socket (amber "Switch on the socket"). The meter shows "Voltage: 230 V" and "Current: ... A" in large digits (at least 28 px). The power line reads "Power: work it out" with a number box. The student keys in the power and taps "Check". Only then does the meter show the power. This is rule 35: the task is to apply P = IV, so the power is not shown first.
  - A timer on the meter counts the energy converted while the appliance runs, in joules and in kW h, with a speed switch (×1, ×60) whose speed is written on screen.
  - The hair dryer from country Z on 230 V: the current reading jumps to 20.9 A, the dryer's motor races and smokes a little, and the fuse in the plug breaks the circuit with a click. The instruction line says "The current was 20.9 A, about twice the 10.0 A at its voltage rating of 110 V. The fuse in the plug broke the circuit. Undo, then use the step-down transformer." Nothing burns or catches fire.
  - With the step-down transformer between the socket and the meter, the meter reads 110 V and 10.0 A and the dryer works normally.
- **Scene Bench.** A lab bench with a variable power supply (0 to 12 V, set with + and − buttons in 1 V steps), a lamp in a holder, an ammeter in series and a voltmeter in parallel across the lamp, wired as in the textbook's figure on page 45. The circuit diagram is drawn beside the bench. The student sets the voltage, closes the switch, reads both meters and keys in the power. A "Switch on for 10 s" button converts the energy and logs it.
- **Results tab.** Every reading is logged: appliance or set-up, voltage, current, the student's power, the meter's power, time and energy. Rows stay.
- **First screen.** Aim: "Find the voltage rating and the power rating on each label, then check them with the meter." One amber first action: "Open the kettle's label".

## 5. The numbers

Model: the Singapore supply is 230 V. Each appliance is treated as a fixed resistance that draws its rated current at its rated voltage. Ideal meters and transformer.

| Appliance (label) | Voltage rating | Power rating | Current at its rated voltage |
|---|---|---|---|
| Kettle | 230 V | 2070 W | 9.00 A |
| Rice cooker | 230 V | 460 W | 2.00 A |
| Refrigerator | 230 V | 230 W | 1.00 A |
| Microwave oven | 230 V | 920 W | 4.00 A |
| Hair dryer, made for use in Singapore | 230 V | 1150 W | 5.00 A |
| Hair dryer, made for use in country Z | 110 V | 1100 W | 10.0 A |

| Case | Result |
|---|---|
| Hair dryer from country Z on 230 V | resistance 11.0 Ω, current 20.9 A, more than the plug's 13 A fuse, so the fuse breaks the circuit |
| Same hair dryer through the 230 V to 110 V step-down transformer | meter (on the transformer's output) reads 110 V, 10.0 A, 1100 W |

The appliance ratings are chosen so the currents are whole numbers at 230 V. They are not the textbook's table, which the deck shows on its own slide, and not the workbook's appliances.

| Bench (lamp treated as a fixed 6.0 Ω) | Current | Power | Energy in 10 s |
|---|---|---|---|
| 3 V | 0.50 A | 1.5 W | 15 J |
| 6 V | 1.0 A | 6.0 W | 60 J |
| 9 V | 1.5 A | 13.5 W | 135 J |
| 12 V | 2.0 A | 24 W | 240 J (the textbook's example) |

Settings of 1, 2, 4, 5, 7, 8, 10 and 11 V follow the same model (current = voltage ÷ 6.0). The lamp's glow is drawn from its power. Accept a keyed power within 1 % of the true value. Recheck every value by calculation before building.

## 6. The questions

In the Questions tab, one at a time, filtered by scene. A question that needs the student to do something first says so and waits. The card holds the question only.

| Task id | Scene | Question | Answer |
|---|---|---|---|
| g1c2l5-pm-1 | Ratings | The kettle is plugged into the meter. The meter reads 230 V and 9.00 A. Calculate the power of the kettle, in watts (W). [2] | 2070 W |
| g1c2l5-pm-2 | Ratings | State the electrical energy converted by the kettle to other forms of energy in one second, in joules (J). [1] | 2070 J |
| g1c2l5-pm-3 | Ratings | The hair dryer made for use in country Z has a voltage rating of 110 V. It is plugged into the 230 V supply. Which statement explains why the fuse in the plug broke the circuit? A The power rating of the hair dryer is too low. B The supply voltage is lower than its voltage rating. C The current is too large, because the supply voltage is higher than its voltage rating. ✓ D The fuse in the plug is faulty. | C |
| g1c2l5-pm-4 | Ratings | State the device that is needed so that the hair dryer from country Z can be used safely in Singapore. [1] | a (step-down) transformer |
| g1c2l5-pm-5 | Bench | The lamp has a current of 1.5 A passing through it and a voltage of 9.0 V across it. Calculate the power of the lamp, in watts (W). [2] | 13.5 W |
| g1c2l5-pm-6 | Bench | The lamp is switched on for 20 s at a power of 13.5 W. Calculate the electrical energy converted by the lamp, in joules (J). [2] | 270 J |

Feedback for a likely wrong entry names it: 25.6 for pm-1 means voltage ÷ current, 0.039 means current ÷ voltage, 239 means adding. Feedback for pm-6 on 0.675 says "Energy = power × time taken, not power ÷ time." Feedback always points to the meters on screen, in the textbook's words. It never says only "Incorrect".

## 7. What makes it fun

- Each appliance does its job when it runs: the kettle boils and clicks off, the rice cooker steams, the microwave hums with a turning plate, the hair dryer blows a small curtain.
- The country Z hair dryer is the dramatic moment, and it is safe to try.
- A challenge after the questions: "Label detective". Three appliances have a torn label with one value missing (voltage rating, power rating or current). Students measure with the meter and work out the missing value. Three stars.

## 8. Rules it must meet

- Its own single HTML file, offline, no outside libraries. Name: `G1-Ch2-Sim-PlugMeterLab.html`.
- A full screen button, and it also fills the lab overlay when not in full screen. iPad Safari may not allow full screen, so also offer "Add to Home Screen".
- Screens: iPads at 1180x820 and 1024x768 landscape and 820x1180 portrait (touch), and the teacher's laptop at 1280x720 and 1277x633 (mouse).
- Every rule of the iPad standard (rules 1 to 37) and the scaffolding rules (S1 to S26), copied in full in sections A and B at the end of this brief.
- Explore first. No question asks for a reading before the student has plugged the appliance in and switched it on.
- The side panel has three tabs: Steps, Results and Questions. One question at a time. The panel minimises to a chip ("Question 2 of 6") and returns as a floating window.
- Number answers use `inputmode="decimal"` (rule 19). The meter's power box and the Questions box both stay in view when the keyboard opens.
- Accurate numbers: every reading is computed from section 5 and checked on the rendered page. Labels at least 13 px, interface text at least 15 px, meter digits at least 28 px.
- Nothing on screen is worked out from an answer. The meter does not show the power until the student has keyed it in, and the supply on the bench starts at 0 V.
- Animation at 60 frames a second on a school iPad. Idle loops stop after three cycles. Nothing is revealed on a timer.
- House look: night sky background, Bricolage Grotesque 800 for headings, Nunito Sans for the rest, amber (#F2B84B) only for the next press.
- The words are in the teacher's voice: full plain sentences, the textbook's terms ("voltage rating", "power rating", "information label", "converts electrical energy to other forms of energy in one second", "step-down transformer"), no figures of speech, no semicolons, no dashes used as punctuation.
- **Answers to the deck.** For every answered question, call `window.parent.postMessage({type:'answer', taskId:'<task id>', answer:'<the text the student chose or typed>', correct:true|false, feedback:'<the feedback shown>'}, '*')`. Use the task ids in section 6 exactly. Keep the full question list in one array named `QUESTIONS` (each item `{id, scene, type, stem, options, answer, marks}`). When the page address has `?teacher=1`, show the model answers in the Questions tab. Opened alone, keep answers on the device (localStorage inside try/catch).
- Tested in a real browser at every size above, with touch on for the iPad sizes and once in WebKit: every task finished by taps only and again by dragging, every appliance measured, the fuse broken and restored with Undo, every question answered right and wrong, the keyboard test of rule 22, the panel minimised and restored, no script errors. Report what was tested and what still needs a real iPad.

## 9. The build prompt

Copy everything between the two lines into your builder (for example a chat with /simforge and /labbench). Sections A and B after it are part of the prompt.

---

Build one offline single-file HTML simulation called `G1-Ch2-Sim-PlugMeterLab.html` for Sec 3 G1 Science (syllabus K123), Chapter 2 Electricity, Lesson 5, parts 2.4a and 2.4b. Follow sections 2 to 8 of this brief exactly: the two scenes chosen by `?scene=ratings|bench`, every value in section 5, the questions and task ids in section 6, and the rules in section 8. In Ratings, draw a Singapore kitchen counter with a 230 V three-pin socket, a plug-in power meter, the six appliances and a 230 V to 110 V step-down transformer, and show a real photo of a plug-in power meter and a three-pin plug. Each appliance's information label opens large, and the student marks the voltage rating and the power rating on it. The meter shows voltage and current, asks the student to key in the power, and shows its own power only after the student checks. The hair dryer made for 110 V draws 20.9 A on 230 V and the 13 A fuse in its plug breaks the circuit, safely and with Undo, and it works normally through the transformer. In Bench, draw the textbook's lamp with an ammeter in series and a voltmeter in parallel on a 0 to 12 V supply. Lay it out for an iPad in landscape first: the scene takes at least 60 % of the width, one collapsible side panel with Steps, Results and Questions tabs, a compact tray along the bottom with captions over each group, and an instruction line beside the tray for every message. Give portrait its own stacked layout. Every task works by tap-then-tap as well as by dragging, every touch target is at least 44 px, number boxes use inputmode decimal, and every state is written in words. The first screen shows the counter, the aim and one amber first action, "Open the kettle's label". Support fades as students succeed, and an "Explore on my own" switch hides the prompts. Every reset says what it cleared and offers Undo. Every reading stays in the Results table. Report every answer to the deck with postMessage as section 8 sets out, and keep the questions in a `QUESTIONS` array with a `scene` field. Test with touch at 1180x820, 1024x768 and 820x1180, with a mouse at 1280x720 and 1277x633, and once in WebKit. Report what was tested, the smallest font and touch target measured, the four review questions (orientation, confidence, understanding, independence) answered for each stage, and what still needs a real iPad and real students.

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
