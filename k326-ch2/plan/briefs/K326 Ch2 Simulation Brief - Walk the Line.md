# Simulation brief: Walk the Line (K326 Chapter 2 Kinematics)

Written 11 December 2026 for Mr Cedric to build himself, as the lesson-gold-standard skill asks (section 10). Until the finished file comes back, each lab slide below shows "Coming soon" and its questions are left out of the Hub. File name to use: `K326-Ch2-Sim-WalkTheLine.html`.

## Where it opens

| Lesson and slide id | Opens with | Task ids |
|---|---|---|
| L1 `m1-lab-walk` | `?scene=distance` | m1-wl-1 to m1-wl-4 |
| L1 `m1-lab-velo` | `?scene=velocity` | m1-wl-5 to m1-wl-7 |

## 1. Why it is needed

Lesson 1 teaches distance and displacement (notes 2.1, paragraphs 6 to 10) and speed and velocity (paragraphs 11 to 13). On the slides these are still drawings. Students need to move something themselves and see the distance counter keep growing while the displacement arrow shrinks back to zero, and see two runners with the same speed carry velocities of opposite sign.

## 2. What students must learn from it

5086 syllabus, Topic 2 Kinematics, quoted:

- (a) state what is meant by speed and velocity
- (b) calculate average speed = distance travelled / time taken
- Chapter 1 (f) state what is meant by scalar and vector quantities and give common examples of each

Misconceptions it must break:

- K1. Distance and displacement are the same, or displacement is the total length of the path.
- K2. Speed and velocity are the same, so a constant speed means a constant velocity.
- K4. A negative displacement or velocity means "less" or "slower", not the opposite direction.

## 3. The idea in one line

A straight road with a runner you send east and west by taps: the distance counter only ever goes up, while the displacement arrow from the start always points from the start to the runner.

## 4. What is on screen

- A straight road seen from above, 0 m to 500 m, with a start flag at 0 m and marks every 50 m. East is to the right and is marked "+ (east)". West is "− (west)".
- One runner (scene distance) or two runners P and Q (scene velocity), drawn as clear sprites facing the direction of travel.
- Tray groups: "Move" (Run east, Run west, Stop), "Speed" (1, 2, 4, 8 m/s, shown in words on the button), "Time and reset" (Pause, Slower, Back to the starting set-up, Undo).
- A tap-to-place mode: tap the road to set where the runner turns round. The labelled marks on the road are the positions students use (rule 12).
- Readouts in fixed places: "Distance travelled: 360 m", "Displacement: +120 m (east)", "Time: 45.0 s", and in scene velocity "Velocity of P: +4 m/s", "Velocity of Q: −4 m/s". The displacement is also drawn as a thick arrow from the start flag to the runner, labelled with its value.
- Results tab: every leg is recorded (from, to, length, time) with a running total distance and the displacement.

## 5. The numbers (keep these, they are checked)

- Road 0 m to 500 m. Speeds 1, 2, 4 and 8 m/s, uniform (no acceleration in this simulation).
- Distance = sum of the lengths of every leg. Displacement = final position − 0 m, with east positive.
- Average speed = total distance ÷ total time. Average velocity = displacement ÷ total time.
- Worked check: 300 m east then 100 m west gives distance 400 m, displacement +200 m. At 4 m/s this takes 100 s, so the average speed is 4.0 m/s and the average velocity is +2.0 m/s.

## 6. The questions

One question at a time in the side panel. Each stem carries its own context. Exam voice: condition first, a command word, the unit in brackets. Feedback for a wrong answer is a hint question that points to the evidence on screen, never the answer.

- `m1-wl-1` (scene distance, number) Walk the runner 300 m east and then 100 m west. State the total distance travelled by the runner, in metres (m). Answer 400. Wrong 200: "Is 200 m the length of the path, or how far the runner is from the start?"
- `m1-wl-2` (scene distance, number) Taking east as positive, state the displacement of the runner, in metres (m). Answer 200. Wrong 400: "Displacement joins the start to the end. Where is the runner now?"
- `m1-wl-3` (scene distance, choice) The runner runs 250 m east and then 250 m west. Which statement is correct? A. The distance is 500 m and the displacement is 500 m. B. The distance is 500 m and the displacement is 0 m. C. The distance is 0 m and the displacement is 500 m. D. The distance is 250 m and the displacement is 250 m. Answer B.
- `m1-wl-4` (scene distance, written) Explain why the distance travelled by the runner can be large when the displacement is 0 m. [2] Model: Distance is the total length of the path the runner takes. Displacement is the length from the start to the end in a straight line, so it is 0 m when the runner ends at the start.
- `m1-wl-5` (scene velocity, choice) Runners P and Q both run at 4 m/s, P to the east and Q to the west. Taking east as positive, which statement gives their velocities? A. P +4 m/s and Q +4 m/s B. P +4 m/s and Q −4 m/s C. P −4 m/s and Q +4 m/s D. P 4 m/s and Q 0 m/s. Answer B.
- `m1-wl-6` (scene velocity, number) Runner P turns round and runs back towards the start at the same speed. State the new velocity of runner P, in metres per second (m/s). Answer −4. Wrong 4: "Which way does P run now? What sign does west have?"
- `m1-wl-7` (scene velocity, written) Explain why the velocity of runner P changed when P turned round, although the speed did not change. [1] Model: Velocity has a direction. P changed direction, so the velocity changed from +4 m/s to −4 m/s.

## 7. What makes it fun

- "Zero challenge": end exactly at the start after at least 400 m of running, with as few taps as possible. A badge for 0 m displacement and more than 1 km of distance.
- The displacement arrow stretches and snaps back with a small spring animation, and the distance counter ticks up like a running watch.
- Runner sprites face the way they run and turn round with a little skid.

## 8. Rules it must meet

These are the teacher's iPad rules (1 to 37) and scaffolding rules (S1 to S26), written out in full. Every one applies.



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

#### Scaffolding and comfort: students begin, then grow independent (set 6 December 2026)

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


### How it talks to the deck

- The file is a single offline HTML file (no network), opened inside the deck in a full-screen iframe (srcdoc).
- Read the scene from the page address: `?scene=...` (and `?teacher=1` in the teacher's presenter view, which shows the model answers in the panel).
- Send every answer to the deck as soon as the student checks it:
  `parent.postMessage({type:'answer', taskId:'<task id>', answer:'<what the student gave>', correct:true|false, feedback:'<the feedback shown>'}, '*')`.
  Use exactly the task ids listed in section 6, so the answers reach the Teacher Hub with the same wording as the deck's task list.
- Listen for `{type:'pause'}` (the student pressed Back to the slides) and `{type:'resume'}` (the lab was opened again). Pause all motion and timers on pause. Also pause on `visibilitychange` and `pagehide`. The deck unloads the frame when the student leaves the lab slide, so keep progress in `localStorage` (inside try/catch) if it must survive.
- Never call `alert`, `confirm` or `prompt`.

## 9. The build prompt

Paste this into your builder as it is.

```
Build "Walk the Line", a single offline HTML file named K326-Ch2-Sim-WalkTheLine.html, for Secondary 3 Combined Science (Physics) students in Singapore, chapter "Kinematics". It must run on iPads (Safari, touch) and on a laptop with a mouse. Target screens: 1180 x 820 and 1024 x 768 landscape, 820 x 1180 portrait, 1280 x 720 and 1277 x 633 on the teacher's laptop.

Scene distance has one runner; scene velocity has runners P and Q. The road is 0 to 500 m with labelled marks every 50 m, east positive. Controls: Run east, Run west, Stop, speeds 1, 2, 4, 8 m/s, tap a mark to set a turning point, Pause, Slower, Back to the starting set-up, Undo. Readouts: distance travelled, displacement with its sign and direction (also drawn as an arrow from the start), time, and the velocity of each runner with its sign. The Results tab records every leg.

Layout: the experiment takes at least 60% of the width in landscape. One collapsible side panel with three tabs (Steps, Results, Questions); in portrait the panel is a drawer under the experiment. A compact tray along the bottom of the experiment holds the controls, grouped with short captions. An instruction line beside the tray carries one instruction at a time and every message (never a toast over the apparatus). The amber colour #F2B84B is used only for the one control the student should press next. Night-sky dark background (#0B1030 to #1A2050), white text, Bricolage Grotesque for headings and Nunito Sans for text (fall back to system fonts offline). Interface text at least 15 px, words inside the drawing at least 13 px, live readouts at least 22 px. Every touch target at least 44 x 44 px. Every task can be done by taps alone; dragging is a second way. Pause, a slower speed and Undo are always available, and every reset says what it cleared and offers Undo. Results are recorded automatically in the Results tab and stay. Number answers use inputmode="decimal". The question panel minimises to a chip and returns as a floating window.

Questions (show one at a time, with its feedback; use these exact task ids and send each answer with parent.postMessage({type:'answer', taskId, answer, correct, feedback}, '*')):
- `m1-wl-1` (scene distance, number) Walk the runner 300 m east and then 100 m west. State the total distance travelled by the runner, in metres (m). Answer 400. Wrong 200: "Is 200 m the length of the path, or how far the runner is from the start?"
- `m1-wl-2` (scene distance, number) Taking east as positive, state the displacement of the runner, in metres (m). Answer 200. Wrong 400: "Displacement joins the start to the end. Where is the runner now?"
- `m1-wl-3` (scene distance, choice) The runner runs 250 m east and then 250 m west. Which statement is correct? A. The distance is 500 m and the displacement is 500 m. B. The distance is 500 m and the displacement is 0 m. C. The distance is 0 m and the displacement is 500 m. D. The distance is 250 m and the displacement is 250 m. Answer B.
- `m1-wl-4` (scene distance, written) Explain why the distance travelled by the runner can be large when the displacement is 0 m. [2] Model: Distance is the total length of the path the runner takes. Displacement is the length from the start to the end in a straight line, so it is 0 m when the runner ends at the start.
- `m1-wl-5` (scene velocity, choice) Runners P and Q both run at 4 m/s, P to the east and Q to the west. Taking east as positive, which statement gives their velocities? A. P +4 m/s and Q +4 m/s B. P +4 m/s and Q −4 m/s C. P −4 m/s and Q +4 m/s D. P 4 m/s and Q 0 m/s. Answer B.
- `m1-wl-6` (scene velocity, number) Runner P turns round and runs back towards the start at the same speed. State the new velocity of runner P, in metres per second (m/s). Answer −4. Wrong 4: "Which way does P run now? What sign does west have?"
- `m1-wl-7` (scene velocity, written) Explain why the velocity of runner P changed when P turned round, although the speed did not change. [1] Model: Velocity has a direction. P changed direction, so the velocity changed from +4 m/s to −4 m/s.

Read ?scene= from the address and open that scene. Read ?teacher=1 to show the model answers. Pause on a {type:'pause'} message, on visibilitychange and on pagehide; continue on {type:'resume'}. No alert, confirm or prompt. No network requests. Keep progress in localStorage inside try/catch.

Test it with touch at 1180 x 820, 1024 x 768 and 820 x 1180: finish every task by taps only and again by dragging, interrupt a drag, shrink the height by 40% for the keyboard, measure the smallest text and touch target, and screenshot every state with the panel open and collapsed.
```
