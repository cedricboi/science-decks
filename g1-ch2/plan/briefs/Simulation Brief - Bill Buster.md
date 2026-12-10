# Simulation brief: Bill Buster (G1 Science Chapter 2 Electricity, Lesson 6, parts 2.5a and 2.5b)

Written 10 December 2026 for Mr Cedric to build. The deck's two lab slides in Lesson 6 open this file, at level 1 and at level 2. Until the finished file comes back, the lab slides show "Coming soon" and these questions are left out of the Hub.

Kind: **Game (points, levels, a win state, the science is the mechanic)**. File name: `G1-Ch2-Game-BillBuster.html`.

## 1. Why it is needed

Outcomes (m), (n) and (o) ask students to calculate the cost of using appliances in kW h, read the usage on a bill and state ways to reduce electrical energy wastage. Students' instincts about saving electricity are often wrong: they unplug phone chargers and leave the air-conditioner on. In this game the only way to win is to work out power × time for each appliance and cut where the kW h are, so the science decides every move.

## 2. What students must learn from it

Syllabus K123, 1.2 Electricity, quoted:

- (m) calculate the cost of using electrical appliances where the energy unit is the kWh
- (n) identify electricity usage found on an electricity bill
- (o) state some ways to reduce electrical energy wastage in daily lives (e.g. use energy-efficient appliances)

Textbook and workbook it copies: textbook pages 47 to 50 (the kilowatt-hour, energy in kW h = power in kW × time in h, cost = cost of 1 kW h × energy in kW h, the utility bill, a large proportion of electricity from burning fossil fuels, the energy label and its ticks, reducing the use of appliances and using appliances that use less electrical energy) and workbook 2.5B and Mastering Your Learning question 11. The textbook writes the unit as "kW h", and so does the game. Show a real photo of an NEA energy label on an appliance and of an HDB block at night on the first screen.

Misconceptions it must break:

- M13. The kilowatt-hour is a unit of power, or a measure of how fast electricity is used.
- M14. The appliance with the lowest power rating always costs the least to run, whatever the time it is used.
- M15. Small savings (unplugging a charger) save more electrical energy than cutting the hours of a high-power appliance.

## 3. The idea in one line

The Tan family's electricity bill is too high: find where the kW h go, then cut the month below 300 kW h with only three changes.

## 4. What is on screen

A cut-away of the Tan family's HDB flat, with each appliance drawn in its room and a big electricity meter by the door that turns while the month runs.

- **Appliance cards.** Tap an appliance to open its card: power rating in W and kW, hours used each day, energy label ticks where the appliance has a label, and the line "Energy used in one month: ? kW h" until the student works it out.
- **Level 1, Read the bill.** The month's sample bill is drawn for the game (no company name or logo, marked "Sample bill drawn for this lesson"): usage in kW h, rate in dollars for each kW h, amount. Tasks: find the usage on the bill, then work out the energy and cost of two appliances (the air-conditioner and the water heater), keying in each number. Each correct entry fills that appliance's card.
- **Level 2, Where do the kW h go?** The student works out the monthly kW h of three more appliances, then sorts all the cards into a bar chart from most to least kW h. The bars are drawn to one scale from the values in section 5, and each bar appears only after its value is worked out or revealed.
- **Level 3, Bill Buster.** A deck of eight change cards (section 5). The student may play three. Each change shows its effect on the meter only after it is played, and Undo takes it back. A comfort meter makes sure the family still lives well: the refrigerator stays on, and the bedroom stays cool (air-conditioner or fan). Win: the month at or below 300 kW h with three changes and the comfort meter green. Points: kW h saved. Stars: three for the best possible saving (section 5), two for reaching the target, one for any saving.
- **The meter** by the door spins at a speed set by the month's total and shows the kW h for the month and the bill in dollars, in large digits (at least 22 px).
- **Results tab.** Every attempt in level 3: changes played, kW h for the month, bill, comfort. Rows stay.
- **First screen.** Aim: "Find out where the Tan family's electrical energy goes, then cut their bill." One amber first action: "Read the bill".

## 5. The numbers

Rate: SP Group's household tariff for 1 October to 31 December 2026, 28.59 cents for 1 kW h before GST. Keep it in one constant, `RATE = 0.2859`, shown on the bill, so it can be updated each quarter. One month is 30 days. Power ratings and hours are model values for a 4-room flat, chosen to be realistic and to give clear numbers. They are not the workbook's values.

| Appliance | Power | Hours each day | Energy in one month | Cost at $0.2859 |
|---|---|---|---|---|
| Bedroom air-conditioner, 2 ticks | 1.0 kW | 6 | 180.0 kW h | $51.46 |
| Refrigerator, 2 ticks (time the compressor runs) | 0.25 kW | 8 | 60.0 kW h | $17.15 |
| Water heater | 2.0 kW | 1 | 60.0 kW h | $17.15 |
| Six old lamps, 60 W each | 0.36 kW | 5 | 54.0 kW h | $15.44 |
| Clothes dryer | 2.5 kW | 0.4 | 30.0 kW h | $8.58 |
| Television | 0.10 kW | 5 | 15.0 kW h | $4.29 |
| Rice cooker | 0.50 kW | 1 | 15.0 kW h | $4.29 |
| Fan | 0.05 kW | 8 | 12.0 kW h | $3.43 |
| Washing machine | 0.50 kW | 0.5 | 7.5 kW h | $2.14 |
| Three phone chargers | 0.03 kW | 3 | 2.7 kW h | $0.77 |
| **Month** | | | **436.2 kW h** | **$124.71** |

Change cards for level 3 (kW h saved in a month, each played alone):

| Change | Saves |
|---|---|
| Use the fan for 2 of the 6 hours instead of the air-conditioner | 57.0 kW h |
| Replace the air-conditioner with a 5-tick one (0.70 kW) | 54.0 kW h |
| Replace the six 60 W lamps with 10 W LED lamps | 45.0 kW h |
| Switch off the water heater 30 minutes earlier each day | 30.0 kW h |
| Hang the clothes to dry instead of using the dryer | 30.0 kW h |
| Replace the refrigerator with a 5-tick one (0.15 kW) | 24.0 kW h |
| Watch television 1 hour less each day | 3.0 kW h |
| Unplug the phone chargers when they are not charging | 0 kW h (they are only plugged in while charging) |

Played together, changes do not simply add up. The game recalculates the month from the appliances each time. The best three changes are the fan for 2 hours, the 5-tick air-conditioner and the LED lamps: the air-conditioner then uses 0.70 kW × 4 h × 30 = 84 kW h, the fan uses 0.05 kW × 10 h × 30 = 15 kW h, and the month is 298.2 kW h ($85.26), just under the target. Checked by calculation on 10 Dec 2026: of the 56 sets of three changes, only this one reaches 300 kW h. The next best sets reach 304.2 kW h. Recheck every value before building.

## 6. The questions

In the Questions tab, one at a time. A question that needs the student to do something first says so and waits. The card holds the question only.

| Task id | Question | Answer |
|---|---|---|
| g1c2l6-bb-1 | The bedroom air-conditioner has a power of 1.0 kW and is used for 6 h every day. Calculate the electrical energy it uses in one day, in kilowatt-hours (kW h). [2] | 6.0 kW h |
| g1c2l6-bb-2 | Electricity costs $0.2859 for 1 kW h. Calculate the cost of using the air-conditioner for one day. [2] | $1.72 |
| g1c2l6-bb-3 | State the electricity usage shown on the Tan family's bill, in kW h. [1] | 436.2 kW h (as on the bill) |
| g1c2l6-bb-4 | Which change reduces the family's electrical energy use the most in one month? A Unplug the phone chargers when they are not charging. B Replace the six 60 W lamps with 10 W LED lamps. ✓ C Watch television 1 hour less each day. D Replace the refrigerator with a 5-tick one. | B |
| g1c2l6-bb-5 | The family replaces its 2-tick refrigerator with a 5-tick refrigerator. Explain how this reduces electrical energy wastage. [2] | An appliance with more ticks on its energy label has higher energy efficiency. [1] The 5-tick refrigerator uses less electrical energy to do the same job. [1] |
| g1c2l6-bb-6 | State two ways that the family can reduce electrical energy wastage at home. [2] | Reduce the use of electrical appliances (switch them off when not in use). [1] Use appliances that use less electrical energy, such as energy-efficient appliances with more ticks. [1] |

bb-4 compares only the four options shown (LED 45, refrigerator 24, television 3, chargers 0). Feedback for a likely wrong entry names it: 6000 for bb-1 means the power was used in W instead of kW, 0.17 means the power was divided by the time, and $0.29 for bb-2 means the power was multiplied by the rate without the hours. Feedback always points to the evidence on screen ("Open the lamp card. How many kW h does it use in a month?"), in the textbook's words. It never says only "Incorrect".

## 7. What makes it fun

- The meter by the door spins faster and slower as changes are played, and the bill counter rolls like a fruit machine.
- The phone charger card is a trap that students love to play, and it saves nothing.
- The family reacts: Mum cheers when the bill drops, the kids complain if the comfort meter goes amber.
- A final "Bill Buster" card with the dollars saved in a year (12 × the monthly saving).

## 8. Rules it must meet

- Its own single HTML file, offline, no outside libraries. Name: `G1-Ch2-Game-BillBuster.html`.
- The page address `?level=1` to `?level=3` opens at that level. Levels can always be replayed, and none is locked.
- A full screen button, and it also fills the lab overlay when not in full screen. iPad Safari may not allow full screen, so also offer "Add to Home Screen".
- Screens: iPads at 1180x820 and 1024x768 landscape and 820x1180 portrait (touch), and the teacher's laptop at 1280x720 and 1277x633 (mouse).
- Every rule of the iPad standard (rules 1 to 37) and the scaffolding rules (S1 to S26), copied in full in sections A and B at the end of this brief.
- The side panel has three tabs: Steps, Results and Questions. One question at a time. The panel minimises to a chip ("Question 2 of 6") and returns as a floating window.
- Number answers use `inputmode="decimal"` (rule 19).
- Rule 35 for this game: the task is to calculate, so no appliance's monthly kW h is shown until the student has worked it out or played the change.
- Accurate numbers and drawing: every kW h, dollar amount and bar is computed from section 5, one scale for the bar chart, checked on the rendered page. Labels at least 13 px, interface text at least 15 px, the meter at least 22 px.
- Nothing on screen is worked out from an answer, and the order of the change cards is shuffled.
- Animation at 60 frames a second on a school iPad. Idle loops stop after three cycles. Nothing is revealed on a timer.
- House look: night sky background, Bricolage Grotesque 800 for headings, Nunito Sans for the rest, amber (#F2B84B) only for the next press.
- The words are in the teacher's voice: full plain sentences, the textbook's terms ("electrical energy", "kW h", "energy label", "energy efficiency", "reduce electrical energy wastage"), no figures of speech, no semicolons, no dashes used as punctuation.
- **Answers to the deck.** For every answered question, call `window.parent.postMessage({type:'answer', taskId:'<task id>', answer:'<the text the student chose or typed>', correct:true|false, feedback:'<the feedback shown>'}, '*')`. Use the task ids in section 6 exactly. Keep the full question list in one array named `QUESTIONS` (each item `{id, level, type, stem, options, answer, marks}`). When the page address has `?teacher=1`, show the model answers in the Questions tab. Opened alone, keep answers and scores on the device (localStorage inside try/catch).
- Tested in a real browser at every size above, with touch on for the iPad sizes and once in WebKit: every level won by taps only and again by dragging, every three-change combination checked against the target, every question answered right and wrong, the keyboard test of rule 22, the panel minimised and restored, no script errors. Report what was tested and what still needs a real iPad.
- Game rules: every control works by tap, the score and level sit inside the visible screen, and the game is won only through power × time.

## 9. The build prompt

Copy everything between the two lines into your builder (for example a chat with /simforge). Sections A and B after it are part of the prompt.

---

Build one offline single-file HTML game called `G1-Ch2-Game-BillBuster.html` for Sec 3 G1 Science (syllabus K123), Chapter 2 Electricity, Lesson 6, parts 2.5a and 2.5b. Follow sections 2 to 8 of this brief exactly: the Tan family's cut-away HDB flat with a meter by the door, the three levels (Read the bill, Where do the kW h go?, Bill Buster), every value in section 5 with the rate in one constant `RATE = 0.2859`, the questions and task ids in section 6, and the rules in section 8. Write the unit as "kW h" everywhere. The sample bill is drawn for the game and carries no company name or logo. No appliance's monthly kW h appears until the student has worked it out or played a change, and the month is recalculated from the appliances after every change, so changes do not simply add up. Check that only the best set of three changes in section 5 reaches 300 kW h. Lay it out for an iPad in landscape first: the flat takes at least 60 % of the width, one collapsible side panel with Steps, Results and Questions tabs, a compact tray of cards along the bottom with captions, and an instruction line beside the tray for every message. Give portrait its own stacked layout. Every task works by tap-then-tap as well as by dragging, every touch target is at least 44 px, number boxes use inputmode decimal, and every state is written in words. The first screen shows the flat, the aim and one amber first action, "Read the bill". Support fades as students succeed, and an "Explore on my own" switch hides the prompts. Every reset says what it cleared and offers Undo. Every attempt stays in the Results table. Report every answer to the deck with postMessage as section 8 sets out, and keep the questions in a `QUESTIONS` array. Test with touch at 1180x820, 1024x768 and 820x1180, with a mouse at 1280x720 and 1277x633, and once in WebKit. Report what was tested, the smallest font and touch target measured, the four review questions (orientation, confidence, understanding, independence) answered for each level, and what still needs a real iPad and real students.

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
