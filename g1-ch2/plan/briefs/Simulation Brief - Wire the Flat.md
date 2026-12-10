# Simulation brief: Wire the Flat (G1 Science Chapter 2 Electricity, Lesson 4, part 2.3d)

Written 10 December 2026 for Mr Cedric to build. The deck's lab slide in part 2.3d opens this file. Until the finished file comes back, the lab slide shows "Coming soon" and these questions are left out of the Hub.

Kind: **Game (points, levels, a win state, the science is the mechanic)**. File name: `G1-Ch2-Game-WireTheFlat.html`.

## 1. Why it is needed

Outcome (j) asks students to explain the advantages of connecting household appliances in parallel. Students accept "homes are wired in parallel" as a fact without seeing why. In this game they wire a flat both ways and live with the results: in series the kettle gets a fraction of the voltage, one faulty fridge stops everything and nothing can be switched on alone. The last level brings back outcome (e) and (i): every appliance switched on adds a branch, the effective resistance falls, the current through the supply rises, and the fuse breaks the circuit when the current becomes too large.

## 2. What students must learn from it

Syllabus K123, 1.2 Electricity, quoted:

- (j) explain the advantages of connecting household appliances in parallel
- (e) state that the current through the power source is the sum of the currents in the separate branches of a parallel circuit
- (i) state that the effective resistance decreases when the number of resistors connected in parallel increases
- (a) ... fuses ...

Textbook and workbook it copies: textbook page 42 (household appliances are usually connected in parallel, so each can be switched on and off individually and a faulty one does not affect the others, a torch's internal circuitry is in series), page 41 (effective resistance), page 33 (a fuse breaks the circuit when the current becomes too large), SLS 2.3D Circuits in a Home and workbook 2.3E. Singapore's mains supply is 230 V (Chapter 1). Show a real photo of a Singapore HDB kitchen and of a distribution board on the first screen.

Misconceptions it must break:

- M9. Household appliances are connected in series.
- M8. Adding more appliances (resistors) always increases the effective resistance.

Safety line on the first screen and in the completion card: "This is a model. Only a licensed electrician wires a home. Never open a socket or a distribution board."

## 3. The idea in one line

Wire the Tan family's HDB flat so every appliance works at 230 V and can be switched on alone, keep it running when the fridge breaks down, and get through the morning rush without breaking the fuse.

## 4. What is on screen

A cut-away of an HDB flat seen from the front: kitchen, living room and bedroom, with the 230 V supply and a fuse box on the left. A wiring panel sits over the wall of each room.

- **Wiring by tapping** (rule 7): tap an appliance card in the tray, then tap a slot. "In line" slots sit on the main wire (series). "Branch" slots hang between the two supply wires (parallel). Every slot is labelled with words ("In line with the other appliances", "On its own branch").
- **Each appliance** has its own switch (On or Off in words), a label with its voltage rating (230 V) and power rating, and a meter tag that shows the voltage across it and the current through it when the supply is on.
- **The supply** has a large readout at the fuse: "Current through the fuse: ... A" and "Effective resistance of the flat: ... Ω". The fuse is rated 20 A, written on it.
- **Appliances work only at their voltage rating.** An appliance with less than 230 V across it shows what happens in words: "Kettle: 16.9 V. Its voltage rating is 230 V. The kettle does not heat the water." Lamps glow dimly, the fan turns slowly or not at all, the kettle stays cold.
- **Level 1, Kitchen.** Kettle, rice cooker, refrigerator. Goal: every appliance works at 230 V and can be switched on and off alone. Students may try series first. In series the voltages split (section 5) and switching off the fridge switches off everything.
- **Level 2, Breakdown.** The whole flat: LED lamps, fan, television, refrigerator, rice cooker, microwave oven, kettle. After the student wires it, the amber button "Start the evening" runs a short evening. Halfway, the refrigerator becomes faulty (a red "Faulty" tag and a thud). Points for every appliance still working. In series everything stops.
- **Level 3, Morning rush.** A to-do list with times: boil water for coffee (kettle, 3 minutes), hot shower (water heater, 10 minutes), heat breakfast (microwave oven, 2 minutes), keep the fridge on, cook rice (rice cooker, 20 minutes). The student switches appliances on and off on a timeline. The fuse readout shows the current rise with each appliance switched on, and the effective resistance fall. If the current is more than 20 A the fuse breaks the circuit: everything goes off, the instruction line says "The current through the fuse was 23.04 A. The fuse breaks the circuit when the current becomes too large." Undo puts the fuse back and the timeline as it was. The level is won when every task on the list is done without the fuse breaking.
- **Results tab.** Every run: arrangement, appliances on, current through the fuse, effective resistance, appliances working. Rows stay.
- **Score strip**: points for appliances working at 230 V, for surviving the fault, for finishing the morning without a broken fuse. Stars per level. Win: all three levels finished.
- **First screen.** Aim: "Wire the Tan family's kitchen so every appliance works and can be switched on and off alone." One amber first action: "Place the kettle".

## 5. The numbers

Model: 230 V supply. Each appliance is treated as a fixed resistance R = 230 × 230 ÷ power rating, so that it draws its rated current at 230 V. Students never see R for one appliance or the working. They see the voltage and current on each appliance, the current through the fuse and the effective resistance of the flat.

| Appliance | Power rating | Current at 230 V |
|---|---|---|
| LED lamp | 10 W | 0.04 A |
| Fan | 60 W | 0.26 A |
| Television | 100 W | 0.43 A |
| Refrigerator | 200 W | 0.87 A |
| Rice cooker | 500 W | 2.17 A |
| Microwave oven | 800 W | 3.48 A |
| Kettle | 1800 W | 7.83 A |
| Water heater | 2200 W | 9.57 A |

| Case | Result |
|---|---|
| Kettle, rice cooker and refrigerator in series | 0.575 A through all three. Kettle 16.9 V, rice cooker 60.9 V, refrigerator 152.2 V. None works properly |
| The same three in parallel | 230 V each. Current through the fuse 10.87 A. Effective resistance 21.2 Ω |
| Morning, kettle + water heater + microwave oven + rice cooker | 23.04 A, more than 20 A, the fuse breaks the circuit |
| Kettle + water heater + refrigerator + fan + LED lamp | 18.57 A, the fuse holds |
| Water heater + microwave oven + rice cooker + refrigerator | 16.09 A, the fuse holds |

The kitchen, kettle and rice cooker ratings match the textbook's table (kettle 1800 W, rice cooker 500 W, refrigerator 200 W, microwave oven 800 W). The 20 A fuse is a model value for one circuit, and the note in the Results tab says that real homes use circuit breakers that do the same job. Recheck every value by calculation before building.

## 6. The questions

In the Questions tab, one at a time. A question that needs the student to do something first says so and waits. The card holds the question only.

| Task id | Question | Answer |
|---|---|---|
| g1c2l4-wf-1 | The kettle, rice cooker and refrigerator are connected in series to the 230 V supply. Which statement explains why the kettle does not heat the water? A The kettle has 230 V across it, so it is faulty. B The voltage across the kettle is much less than 230 V. ✓ C The current through the kettle is larger than in parallel. D The refrigerator uses up the current first. | B |
| g1c2l4-wf-2 | The refrigerator in a parallel household circuit becomes faulty. State what happens to the kettle and the rice cooker. [1] | They still work. |
| g1c2l4-wf-3 | State two advantages of connecting household appliances in parallel. [2] | Each appliance can be switched on and off individually. [1] When one appliance is faulty, the other appliances are not affected. [1] (Accept: each appliance has the full 230 V across it.) |
| g1c2l4-wf-4 | More appliances are switched on in the parallel household circuit. What happens to the effective resistance of the circuit? A It increases. B It stays the same. C It decreases. ✓ D It becomes zero. | C |
| g1c2l4-wf-5 | Explain why the fuse broke the circuit when the kettle, water heater, microwave oven and rice cooker were switched on together. [2] | The current through the power source is the sum of the currents in the separate branches, so the current through the fuse was larger than 20 A. [1] A fuse breaks the circuit when the current becomes too large. [1] |

Feedback for a wrong answer points to the evidence on screen ("Look at the voltage tag on the kettle."), in the textbook's words. It never says only "Incorrect".

## 7. What makes it fun

- The flat comes alive: the fan spins, the TV shows a cartoon, steam rises from the kettle, the rice cooker clicks to "Warm".
- The breakdown is a small drama with a thud and a melting ice-cream in a fridge wired in series.
- The morning rush is a real puzzle, with the family's clock ticking and Mum's coffee at stake.
- A final "Licensed to Think" card (not to wire) with the total score.

## 8. Rules it must meet

- Its own single HTML file, offline, no outside libraries. Name: `G1-Ch2-Game-WireTheFlat.html`.
- A full screen button, and it also fills the lab overlay when not in full screen. iPad Safari may not allow full screen, so also offer "Add to Home Screen".
- Screens: iPads at 1180x820 and 1024x768 landscape and 820x1180 portrait (touch), and the teacher's laptop at 1280x720 and 1277x633 (mouse).
- Every rule of the iPad standard (rules 1 to 37) and the scaffolding rules (S1 to S26), copied in full in sections A and B at the end of this brief.
- The side panel has three tabs: Steps, Results and Questions. One question at a time. The panel minimises to a chip ("Question 2 of 5") and returns as a floating window.
- Accurate numbers: every voltage, current and effective resistance is computed from section 5 and checked on the rendered page. Labels at least 13 px, interface text at least 15 px, the fuse readout at least 22 px.
- Nothing on screen is worked out from an answer. No appliance starts in a slot. The game is won only through the science: parallel wiring, and keeping the sum of the branch currents at or below 20 A.
- Animation at 60 frames a second on a school iPad. Idle loops stop after three cycles. Nothing is revealed on a timer, except the morning clock, which the student starts and can pause.
- House look: night sky background behind the flat, Bricolage Grotesque 800 for headings, Nunito Sans for the rest, amber (#F2B84B) only for the next press.
- The words are in the teacher's voice: full plain sentences, the textbook's terms ("connected in parallel", "switched on and off individually", "faulty", "breaks the circuit when the current becomes too large"), no figures of speech, no semicolons, no dashes used as punctuation.
- **Answers to the deck.** For every answered question, call `window.parent.postMessage({type:'answer', taskId:'<task id>', answer:'<the text the student chose or typed>', correct:true|false, feedback:'<the feedback shown>'}, '*')`. Use the task ids in section 6 exactly. Keep the full question list in one array named `QUESTIONS` (each item `{id, type, stem, options, answer, marks}`). When the page address has `?teacher=1`, show the model answers in the Questions tab. Opened alone, keep answers and scores on the device (localStorage inside try/catch).
- Tested in a real browser at every size above, with touch on for the iPad sizes and once in WebKit: every level won by taps only and again by dragging, the series wiring tried, the fuse broken and restored with Undo, every question answered right and wrong, the panel minimised and restored, no script errors. Report what was tested and what still needs a real iPad.
- Game rules: every control works by tap, the score and level sit inside the visible screen, and nothing depends on hover, a mouse or a keyboard.

## 9. The build prompt

Copy everything between the two lines into your builder (for example a chat with /simforge). Sections A and B after it are part of the prompt.

---

Build one offline single-file HTML game called `G1-Ch2-Game-WireTheFlat.html` for Sec 3 G1 Science (syllabus K123), Chapter 2 Electricity, Lesson 4, part 2.3d. Follow sections 2 to 8 of this brief exactly: the cut-away HDB flat with a 230 V supply and a 20 A fuse, "In line" and "On its own branch" slots, the three levels (Kitchen, Breakdown, Morning rush), every value in section 5, the questions and task ids in section 6, and the rules in section 8. Each appliance is a fixed resistance that draws its rated current at 230 V, and every voltage tag, current tag, the current through the fuse and the effective resistance of the flat are computed from it. An appliance with less than 230 V across it does not work properly, and the instruction line says so with its voltage. In the Morning rush the fuse breaks the circuit when the current through it is more than 20 A, and Undo restores it. Show the safety line from section 2 on the first screen and the completion card. Lay it out for an iPad in landscape first: the flat takes at least 60 % of the width, one collapsible side panel with Steps, Results and Questions tabs, a compact tray of appliance cards along the bottom with captions, and an instruction line beside the tray for every message. Give portrait its own stacked layout. Every task works by tap-then-tap as well as by dragging, every touch target is at least 44 px, and every state is written in words (On, Off, Faulty, Fuse broken). The first screen shows the kitchen, the aim and one amber first action, "Place the kettle". Support fades as students succeed, and an "Explore on my own" switch hides the prompts. Every reset says what it cleared and offers Undo. Every run stays in the Results table. Report every answer to the deck with postMessage as section 8 sets out, and keep the questions in a `QUESTIONS` array. Test with touch at 1180x820, 1024x768 and 820x1180, with a mouse at 1280x720 and 1277x633, and once in WebKit. Report what was tested, the smallest font and touch target measured, the four review questions (orientation, confidence, understanding, independence) answered for each level, and what still needs a real iPad and real students.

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
