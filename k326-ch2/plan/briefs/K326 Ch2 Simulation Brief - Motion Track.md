# Simulation brief: Motion Track (K326 Chapter 2 Kinematics)

Written 11 December 2026 for Mr Cedric to build himself, as the lesson-gold-standard skill asks (section 10). Until the finished file comes back, each lab slide below shows "Coming soon" and its questions are left out of the Hub. File name to use: `K326-Ch2-Sim-MotionTrack.html`.

## Where it opens

| Lesson and slide id | Opens with | Task ids |
|---|---|---|
| L2 `m2-lab-accel` | `?scene=accel` | m2-mt-1 to m2-mt-3 |
| L2 `m2-lab-brake` | `?scene=brake` | m2-mt-4 to m2-mt-6 |
| L3 `m3-lab-dt` | `?scene=dt` | m3-mt-1 to m3-mt-4 |
| L3 `m3-lab-st` | `?scene=st` | m3-mt-5 to m3-mt-7 |

## 1. Why it is needed

Lessons 2 and 3 teach acceleration and motion graphs (notes 2.1 paragraphs 15 to 28, 2.2 paragraphs 29 to 35). One simulation serves four lab slides: students drive a car on a straight road and see its velocity change second by second, and watch its distance-time and speed-time graphs draw themselves as it moves. The syllabus verb "plot" is met here: in scene dt students plot Bolt's real 20 m split times by tapping.

## 2. What students must learn from it

5086 syllabus, Topic 2 Kinematics, quoted:

- (c) state what is meant by uniform acceleration and calculate the value of acceleration using change in velocity / time taken
- (d) interpret given examples of non-uniform acceleration
- (e) plot and interpret a distance-time graph and a speed-time graph for motion in one direction
- (f) deduce from the shape of a distance-time graph when a body travelling in one direction is: (i) at rest (ii) moving with uniform speed (iii) moving with non-uniform speed
- (g) deduce from the shape of a speed-time graph when a body travelling in one direction is: (i) at rest (ii) moving with uniform speed (iii) moving with uniform acceleration (iv) moving with non-uniform acceleration

Misconceptions it must break:

- K5. A fast object has a large acceleration, or a constant velocity has an acceleration.
- K6. A deceleration or negative acceleration means moving backwards.
- K7. A distance-time graph is a picture of the route or the hill.
- K8. A straight line sloping down on a distance-time graph means slowing down.
- K9. A horizontal line on a speed-time graph means at rest.

## 3. The idea in one line

Drive a car on a straight road and watch its speedometer, its velocity ladder and its two graphs answer back as you press the accelerator and the brake.

## 4. What is on screen

- A straight road (side view) 0 m to 400 m with marks every 50 m, and a car sprite facing the direction of travel. In scene brake a traffic light stands at 200 m.
- A speedometer reading m/s, and a "velocity ladder": one bar per second showing the velocity at the end of each second, labelled with its value.
- Graphs (scenes dt and st): a distance-time graph and, in scene st, a speed-time graph beside it, both drawing live as the car moves, with one scale per axis and labelled axes ("distance / m", "speed / (m/s)", "time / s").
- Tray groups: "Drive" (Accelerator, Steady, Brake), "Set" (acceleration 1, 2, 4 m/s²; braking 2, 4, 5 m/s²; steady speed 5, 8, 10, 15 m/s), "Time and reset" (Pause, Slower, Replay, Back to the starting set-up, Undo).
- Scene dt also has a "Plot" mode: an empty distance-time grid (0 to 10 s, 0 to 100 m) and a table of Bolt's times; students tap the grid to place each point, and a point snaps to the nearest 0.01 s and 1 m. A Results row records each plotted point.
- Target cards in scene st: three small graph shapes (rest then uniform speed; uniform acceleration then uniform speed; uniform acceleration then uniform deceleration). The student drives to match one, and the simulation checks the match only from the car's own motion.

## 5. The numbers (keep these, they are checked)

- Uniform acceleration: v = u + at, distance = area under the speed-time graph. Values 1, 2 and 4 m/s².
- Braking: from 20 m/s at 4 m/s² the car stops in 5.0 s and travels 50 m. At 5 m/s² it stops in 4.0 s and travels 40 m.
- Bolt, Berlin, 16 August 2009 (IAAF splits): 20 m at 2.89 s, 40 m at 4.64 s, 60 m at 6.31 s, 80 m at 7.92 s, 100 m at 9.58 s. The 60 m to 80 m section (1.61 s, about 12.4 m/s) is the steepest.
- Never show an acceleration that the student has to calculate (rule 35): in scene brake the car shows speed and time, not the acceleration.

## 6. The questions

One question at a time in the side panel. Each stem carries its own context. Exam voice: condition first, a command word, the unit in brackets. Feedback for a wrong answer is a hint question that points to the evidence on screen, never the answer.

- `m2-mt-1` (scene accel, number) The car starts from rest with an acceleration of 2 m/s². State its velocity after 4 s, in metres per second (m/s). Answer 8.
- `m2-mt-2` (scene accel, choice) The acceleration is changed from 2 m/s² to 4 m/s². What happens to the increase in velocity every second? A. It stays at 2 m/s. B. It doubles to 4 m/s. C. It halves to 1 m/s. D. It becomes zero. Answer B.
- `m2-mt-3` (scene accel, written) Use the velocity ladder to explain what an acceleration of 2 m/s² means. [1] Model: The velocity increases by 2 m/s every second.
- `m2-mt-4` (scene brake, number) The car moves at 20 m/s and brakes uniformly to stop in 5.0 s. Calculate its acceleration, in metres per second squared (m/s²). Answer −4. Wrong 4: "The car slows down. What sign does v − u have?"
- `m2-mt-5` (scene brake, choice) The car brakes from 20 m/s with a larger deceleration. Which statement is correct? A. It takes a longer time to stop. B. It takes a shorter time to stop. C. It takes the same time to stop. D. It moves backwards after it stops. Answer B.
- `m2-mt-6` (scene brake, written) Explain why the acceleration of the car is negative while it brakes. [1] Model: The velocity decreases, so the acceleration is in the opposite direction to the velocity.
- `m3-mt-1` (scene dt, choice) The car drives at a steady 10 m/s and then stops. Which describes its distance-time graph? A. A horizontal line, then a straight line sloping up. B. A straight line sloping up, then a horizontal line. C. A curve getting steeper, then a straight line sloping down. D. A straight line sloping down, then a horizontal line. Answer B.
- `m3-mt-2` (scene dt, plot, choice) Plot Bolt's five points. Between which marks is the line the steepest? A. 0 m and 20 m B. 20 m and 40 m C. 40 m and 60 m D. 60 m and 80 m. Answer D.
- `m3-mt-3` (scene dt, number) The car drives at a steady speed. Use the distance-time graph to calculate its speed from the gradient, in metres per second (m/s). Answer: the steady speed the student set (5, 8, 10 or 15). The simulation knows which.
- `m3-mt-4` (scene dt, written) Describe how the distance-time graph shows that the car slows down. [1] Model: The line gets less steep, so the gradient and the speed decrease.
- `m3-mt-5` (scene st, choice) Drive to match target card 2. Which motion does target card 2 show? A. At rest, then a uniform speed B. A uniform acceleration, then a uniform speed C. A uniform speed, then at rest D. A non-uniform acceleration. Answer B.
- `m3-mt-6` (scene st, number) The car speeds up uniformly from rest to 15 m/s in 5.0 s. Calculate its acceleration from the gradient of the speed-time graph, in metres per second squared (m/s²). Answer 3.
- `m3-mt-7` (scene st, written) Describe the motion shown by each part of your speed-time graph. [2] Model: For example, a straight line sloping up shows a uniform acceleration, and a horizontal line shows a uniform speed.

## 7. What makes it fun

- Graph-matching challenges: drive so your live graph lands inside a target band; three stars for staying inside it.
- The car leans back a little when it accelerates and dips forward when it brakes; skid marks for hard braking.
- Plotting Bolt: when all five points are in, the line draws through them and a small runner sprite runs along it.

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
Build "Motion Track", a single offline HTML file named K326-Ch2-Sim-MotionTrack.html, for Secondary 3 Combined Science (Physics) students in Singapore, chapter "Kinematics". It must run on iPads (Safari, touch) and on a laptop with a mouse. Target screens: 1180 x 820 and 1024 x 768 landscape, 820 x 1180 portrait, 1280 x 720 and 1277 x 633 on the teacher's laptop.

Scenes: accel, brake, dt (with a Plot mode for Bolt's splits), st (with three target graph cards). A straight road 0 to 400 m, a car sprite, a speedometer in m/s, a velocity ladder (one bar per second), and live distance-time and speed-time graphs with labelled axes and one scale per axis. Controls: Accelerator, Steady, Brake; acceleration 1, 2, 4 m/s²; braking 2, 4, 5 m/s²; steady speeds 5, 8, 10, 15 m/s; Pause, Slower, Replay, Back to the starting set-up, Undo. Bolt's times: 20 m 2.89 s, 40 m 4.64 s, 60 m 6.31 s, 80 m 7.92 s, 100 m 9.58 s; plotted points snap to 0.01 s and 1 m.

Layout: the experiment takes at least 60% of the width in landscape. One collapsible side panel with three tabs (Steps, Results, Questions); in portrait the panel is a drawer under the experiment. A compact tray along the bottom of the experiment holds the controls, grouped with short captions. An instruction line beside the tray carries one instruction at a time and every message (never a toast over the apparatus). The amber colour #F2B84B is used only for the one control the student should press next. Night-sky dark background (#0B1030 to #1A2050), white text, Bricolage Grotesque for headings and Nunito Sans for text (fall back to system fonts offline). Interface text at least 15 px, words inside the drawing at least 13 px, live readouts at least 22 px. Every touch target at least 44 x 44 px. Every task can be done by taps alone; dragging is a second way. Pause, a slower speed and Undo are always available, and every reset says what it cleared and offers Undo. Results are recorded automatically in the Results tab and stay. Number answers use inputmode="decimal". The question panel minimises to a chip and returns as a floating window.

Questions (show one at a time, with its feedback; use these exact task ids and send each answer with parent.postMessage({type:'answer', taskId, answer, correct, feedback}, '*')):
- `m2-mt-1` (scene accel, number) The car starts from rest with an acceleration of 2 m/s². State its velocity after 4 s, in metres per second (m/s). Answer 8.
- `m2-mt-2` (scene accel, choice) The acceleration is changed from 2 m/s² to 4 m/s². What happens to the increase in velocity every second? A. It stays at 2 m/s. B. It doubles to 4 m/s. C. It halves to 1 m/s. D. It becomes zero. Answer B.
- `m2-mt-3` (scene accel, written) Use the velocity ladder to explain what an acceleration of 2 m/s² means. [1] Model: The velocity increases by 2 m/s every second.
- `m2-mt-4` (scene brake, number) The car moves at 20 m/s and brakes uniformly to stop in 5.0 s. Calculate its acceleration, in metres per second squared (m/s²). Answer −4. Wrong 4: "The car slows down. What sign does v − u have?"
- `m2-mt-5` (scene brake, choice) The car brakes from 20 m/s with a larger deceleration. Which statement is correct? A. It takes a longer time to stop. B. It takes a shorter time to stop. C. It takes the same time to stop. D. It moves backwards after it stops. Answer B.
- `m2-mt-6` (scene brake, written) Explain why the acceleration of the car is negative while it brakes. [1] Model: The velocity decreases, so the acceleration is in the opposite direction to the velocity.
- `m3-mt-1` (scene dt, choice) The car drives at a steady 10 m/s and then stops. Which describes its distance-time graph? A. A horizontal line, then a straight line sloping up. B. A straight line sloping up, then a horizontal line. C. A curve getting steeper, then a straight line sloping down. D. A straight line sloping down, then a horizontal line. Answer B.
- `m3-mt-2` (scene dt, plot, choice) Plot Bolt's five points. Between which marks is the line the steepest? A. 0 m and 20 m B. 20 m and 40 m C. 40 m and 60 m D. 60 m and 80 m. Answer D.
- `m3-mt-3` (scene dt, number) The car drives at a steady speed. Use the distance-time graph to calculate its speed from the gradient, in metres per second (m/s). Answer: the steady speed the student set (5, 8, 10 or 15). The simulation knows which.
- `m3-mt-4` (scene dt, written) Describe how the distance-time graph shows that the car slows down. [1] Model: The line gets less steep, so the gradient and the speed decrease.
- `m3-mt-5` (scene st, choice) Drive to match target card 2. Which motion does target card 2 show? A. At rest, then a uniform speed B. A uniform acceleration, then a uniform speed C. A uniform speed, then at rest D. A non-uniform acceleration. Answer B.
- `m3-mt-6` (scene st, number) The car speeds up uniformly from rest to 15 m/s in 5.0 s. Calculate its acceleration from the gradient of the speed-time graph, in metres per second squared (m/s²). Answer 3.
- `m3-mt-7` (scene st, written) Describe the motion shown by each part of your speed-time graph. [2] Model: For example, a straight line sloping up shows a uniform acceleration, and a horizontal line shows a uniform speed.

Read ?scene= from the address and open that scene. Read ?teacher=1 to show the model answers. Pause on a {type:'pause'} message, on visibilitychange and on pagehide; continue on {type:'resume'}. No alert, confirm or prompt. No network requests. Keep progress in localStorage inside try/catch.

Test it with touch at 1180 x 820, 1024 x 768 and 820 x 1180: finish every task by taps only and again by dragging, interrupt a drag, shrink the height by 40% for the keyboard, measure the smallest text and touch target, and screenshot every state with the panel open and collapsed.
```
