# Simulation brief: Lights On (G1 Science Chapter 2 Electricity, Lesson 2, parts 2.2b and 2.2c)

Written 10 December 2026 for Mr Cedric to build. The deck's two lab slides in Lesson 2 open this file, the first at levels 1 to 3 and the second at level 4. Until the finished file comes back, the lab slides show "Coming soon" and these questions are left out of the Hub.

Kind: **Game (points, levels, a win state, the science is the mechanic)**. File name: `G1-Ch2-Game-LightsOn.html`.

## 1. Why it is needed

Outcome (a) asks students to draw and interpret circuit diagrams, and (b) to identify series and parallel arrangements. Reading a diagram is a skill that improves only with many quick tries and instant feedback. In this game every level can be won only by reading the diagram correctly: which symbol is which component, which switch closes which path, and which lamps share a single path.

## 2. What students must learn from it

Syllabus K123, 1.2 Electricity, quoted:

- (a) draw and interpret circuit diagrams, and set up circuits, with power sources (cell or battery), switches, lamps, resistors (fixed and variable), bells, fuses, ammeters and voltmeters
- (b) identify series and parallel arrangements of circuit components

Textbook and workbook it copies: textbook pages 31 to 36 (the symbol table for wire, joined wires, electric cell, battery, switch, lamp, fixed resistor, variable resistor, ammeter, voltmeter, fuse and bell, the multimeter symbol for current and voltage, the table of functions, the three circuits with their diagrams, series as a single path, parallel as two or more paths, removing a resistor in each) and workbook 2.2B (names and symbols, drawing diagrams from set-ups and saying series or parallel). Use the textbook's symbols exactly: the lamp is a circle with a cross, the bell is the textbook's bell symbol, the fuse is a rectangle with a line through it, the battery is two cells joined.

Misconceptions it must break:

- M7. Series and parallel are told apart by how the diagram looks (in a line or side by side), not by the number of paths.
- Mixing up symbols that look alike: cell and battery, fixed and variable resistor, ammeter and voltmeter, lamp and bell.

## 3. The idea in one line

A night-time street of houses that are all dark: read each circuit diagram correctly, and a house lights up.

## 4. What is on screen

A row of six small houses along the bottom of the scene, all dark at the start. Each level's puzzle sits above them on a light card (dark lines on a light card, never inverted). Each puzzle solved lights a window. The level is won when every window in that house is lit.

- **Level 1, Symbol Match (six rounds).** A real photo of one component appears (web photos, credited). Four circuit symbols are offered as large cards. Tap the symbol for the component. Wrong taps give a neutral pointer ("That is the symbol for a fixed resistor. Look for the arrow through the box.") and the round can be tried again. Rounds cover all twelve components across two plays.
- **Level 2, Draw the Diagram (three rounds).** A real photo of a set-up (the textbook's three circuits: two lamps in a line with cells and a switch, a fixed resistor with an ammeter, two lamps side by side). Beside it, an empty diagram: a rectangle of wire with marked slots. A tray of symbols lies along the bottom. Tap a symbol, then tap a slot. Slots that can take it are highlighted. "Check my diagram" marks each slot, green for right, with a reason for each wrong one. The round is won when the diagram matches the set-up.
- **Level 3, Lights On (five rounds).** A circuit diagram with cells, switches S1 to S3, lamps P, Q and R, a bell and, in two rounds, a fuse. A goal card in words: "Light lamps P and R and ring the bell. Lamp Q must stay off." Tap a switch to open or close it (its state is written beside it, "Open" or "Closed"). The amber button "Test the circuit" runs it: current arrows move along every closed path, and lamps and the bell in the diagram light up. Fewer tests earn more points. One round has a broken fuse (drawn broken, labelled "Fuse broken") and asks: "Light every lamp that can still light."
- **Level 4, One Path or Two (six rounds).** A circuit diagram with lamps and a fixed resistor, some drawn to trick the eye (two lamps side by side on one single loop, two lamps one above the other on separate branches). Two tasks alternate. "Tap Series or Parallel for lamps P and Q." Then "Remove one component so that only lamp Q stays lit": tap a component to lift it out, and the diagram runs at once. The path count is shown after each answer ("One path: series", "Two paths: parallel").
- **Score strip** inside the visible screen: points, the level, and stars for the level. Points: 100 for a first-try answer, 50 for a second try. Level 3 adds a bonus for solving in one test. Stars: three at 90 % of the maximum, two at 70 %, one for finishing.
- **First screen.** Aim: "Light up the street by reading each circuit diagram correctly." One amber first action: "Start level 1".

## 5. The numbers

No electrical values are shown in this game. The diagrams are value-free. The fuse round says only "Fuse broken". Points and stars are as in section 4. Every diagram is drawn with one line width, symbols at least 44 px across so each is a touch target, and labels (P, Q, R, S1, S2, S3) at least 15 px.

Level 3 diagrams (build all five and check by hand that each goal is possible and has one simplest switch setting):

1. Cells, S1, lamp P and lamp Q in series. Goal: light both lamps.
2. Cells, then two branches: S1 with lamp P, S2 with lamp Q. Goal: light P only.
3. Cells, S1 in the main line, then two branches: lamp P, and S2 with the bell. Goal: light P and ring the bell.
4. Cells, S1 in the main line, three branches: lamp P, S2 with lamp Q, S3 with lamp R. Goal: light P and R, Q off.
5. As 4, with a broken fuse in the branch of lamp R. Goal: light every lamp that can still light (P and Q).

## 6. The questions

In the Questions tab, one at a time. A question that needs the student to do something first says so and waits ("Finish level 3 first."). The card holds the question only.

| Task id | Question | Answer |
|---|---|---|
| g1c2l2-lo-1 | Which circuit symbol represents a variable resistor? (four symbol cards: fixed resistor, variable resistor ✓, fuse, lamp) | the variable resistor symbol |
| g1c2l2-lo-2 | State the function of a fuse in a circuit. [1] | A fuse breaks the circuit when the current becomes too large. |
| g1c2l2-lo-3 | In the diagram for level 3, round 4, switch S1 is opened. Which statement describes what happens? A Only lamp P goes out. B All the lamps go out. ✓ C Only lamps Q and R go out. D No lamp goes out. | B |
| g1c2l2-lo-4 | Lamps P and Q are connected so that current can pass through two separate paths. State whether lamps P and Q are connected in series or in parallel. [1] | parallel |
| g1c2l2-lo-5 | A fixed resistor and a lamp are connected in series. Explain why the lamp does not light up when the resistor is removed. [2] | There is only one path for current in a series circuit. [1] Removing the resistor opens the circuit, so no current passes through the lamp. [1] |
| g1c2l2-lo-6 | A multimeter is shown in a circuit diagram as a circle with the letter V. State what the multimeter is measuring. [1] | voltage |

Feedback for a wrong answer points to the evidence on screen ("Trace the path from the cells to lamp P with your finger. Does it pass through S1?"), in the textbook's words. It never says only "Incorrect".

## 7. What makes it fun

- The street lights up window by window. When a house is fully lit, its family switches on a television and a fan inside it.
- Level 3 is a puzzle with a par. The current arrows race along the closed paths when the circuit is tested.
- Level 4 has the trick diagrams, and a "Gotcha" badge for spotting each one.
- A final "Street Electrician" card with the total score.

## 8. Rules it must meet

- Its own single HTML file, offline, no outside libraries. Name: `G1-Ch2-Game-LightsOn.html`. Real component photos are embedded as WebP data URLs, at most 1500 px on the long side, with credits.
- The page address `?level=1` to `?level=4` opens at that level. Levels can always be replayed, and none is locked.
- A full screen button, and it also fills the lab overlay when not in full screen. iPad Safari may not allow full screen, so also offer "Add to Home Screen".
- Screens: iPads at 1180x820 and 1024x768 landscape and 820x1180 portrait (touch), and the teacher's laptop at 1280x720 and 1277x633 (mouse).
- Every rule of the iPad standard (rules 1 to 37) and the scaffolding rules (S1 to S26), copied in full in sections A and B at the end of this brief.
- The side panel has three tabs: Steps, Results (every round with its points) and Questions. One question at a time. The panel minimises to a chip ("Question 2 of 6") and returns as a floating window.
- Accurate drawing: the textbook's symbols, one line width, every diagram checked so that the goal can be met. Labels at least 13 px, interface text at least 15 px, the score at least 22 px.
- Nothing on screen is worked out from an answer. Switches do not start in the winning setting. Symbol cards are shuffled each round. Names never hint the answer.
- Animation at 60 frames a second on a school iPad. Idle loops stop after three cycles. Nothing is revealed on a timer.
- House look: night sky background, Bricolage Grotesque 800 for headings, Nunito Sans for the rest, amber (#F2B84B) only for the next press.
- The words are in the teacher's voice: full plain sentences, the textbook's terms ("closed circuit", "single path", "two or more paths", "breaks the circuit"), no figures of speech, no semicolons, no dashes used as punctuation.
- **Answers to the deck.** For every answered question, call `window.parent.postMessage({type:'answer', taskId:'<task id>', answer:'<the text the student chose or typed>', correct:true|false, feedback:'<the feedback shown>'}, '*')`. Use the task ids in section 6 exactly. Keep the full question list in one array named `QUESTIONS` (each item `{id, level, type, stem, options, answer, marks}`). When the page address has `?teacher=1`, show the model answers in the Questions tab. Opened alone, keep answers and scores on the device (localStorage inside try/catch).
- Tested in a real browser at every size above, with touch on for the iPad sizes and once in WebKit: every level won by taps only, the level 2 diagrams also built by dragging, every question answered right and wrong, the panel minimised and restored, no script errors. Report what was tested and what still needs a real iPad.
- Game rules: every control works by tap, the score and level sit inside the visible screen, and the game is won only through reading the diagrams correctly.

## 9. The build prompt

Copy everything between the two lines into your builder (for example a chat with /simforge). Sections A and B after it are part of the prompt.

---

Build one offline single-file HTML game called `G1-Ch2-Game-LightsOn.html` for Sec 3 G1 Science (syllabus K123), Chapter 2 Electricity, Lesson 2, parts 2.2b and 2.2c. Follow sections 2 to 8 of this brief exactly: the street of six dark houses, the four levels (Symbol Match with real component photos, Draw the Diagram from the textbook's three set-ups, Lights On with the five diagrams in section 5, One Path or Two with trick diagrams), the points and stars, the questions and task ids in section 6, and the rules in section 8. Use the textbook's circuit symbols exactly, drawn as dark lines on a light card. In level 3 the circuit runs only when the student presses "Test the circuit", and current arrows move along every closed path. Lay it out for an iPad in landscape first: the puzzle and street take at least 60 % of the width, one collapsible side panel with Steps, Results and Questions tabs, a compact tray of symbols along the bottom with captions, and an instruction line beside the tray for every message. Give portrait its own stacked layout. Every task works by tap-then-tap as well as by dragging, every touch target is at least 44 px, and every state is written in words (switches say Open or Closed). The first screen shows the dark street, the aim and one amber first action, "Start level 1". Support fades as students succeed, and an "Explore on my own" switch hides the prompts. Every reset says what it cleared and offers Undo. Report every answer to the deck with postMessage as section 8 sets out, and keep the questions in a `QUESTIONS` array. Test with touch at 1180x820, 1024x768 and 820x1180, with a mouse at 1280x720 and 1277x633, and once in WebKit. Report what was tested, the smallest font and touch target measured, the four review questions (orientation, confidence, understanding, independence) answered for each level, and what still needs a real iPad and real students.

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
