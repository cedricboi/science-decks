import os, textwrap
R = open('/home/claude/k2/tools/rules.md').read().replace('### Scaffolding and comfort', '#### Scaffolding and comfort')
OUT = '/home/claude/k2/plan/briefs'
COMMON_BRIDGE = '''- The file is a single offline HTML file (no network), opened inside the deck in a full-screen iframe (srcdoc).
- Read the scene from the page address: `?scene=...` (and `?teacher=1` in the teacher's presenter view, which shows the model answers in the panel).
- Send every answer to the deck as soon as the student checks it:
  `parent.postMessage({type:'answer', taskId:'<task id>', answer:'<what the student gave>', correct:true|false, feedback:'<the feedback shown>'}, '*')`.
  Use exactly the task ids listed in section 6, so the answers reach the Teacher Hub with the same wording as the deck's task list.
- Listen for `{type:'pause'}` (the student pressed Back to the slides) and `{type:'resume'}` (the lab was opened again). Pause all motion and timers on pause. Also pause on `visibilitychange` and `pagehide`. The deck unloads the frame when the student leaves the lab slide, so keep progress in `localStorage` (inside try/catch) if it must survive.
- Never call `alert`, `confirm` or `prompt`.'''
def brief(name, kind, file, slides, why, outcomes, mis, idea, screen, numbers, questions, fun, extra_rules, prompt_extra):
    q = '\n'.join(questions)
    sl = '\n'.join('| %s | %s | %s |' % s for s in slides)
    txt = f'''# {kind} brief: {name} (K326 Chapter 2 Kinematics)

Written 11 December 2026 for Mr Cedric to build himself, as the lesson-gold-standard skill asks (section 10). Until the finished file comes back, each lab slide below shows "Coming soon" and its questions are left out of the Hub. File name to use: `{file}`.

## Where it opens

| Lesson and slide id | Opens with | Task ids |
|---|---|---|
{sl}

## 1. Why it is needed

{why}

## 2. What students must learn from it

5086 syllabus, Topic 2 Kinematics, quoted:

{outcomes}

Misconceptions it must break:

{mis}

## 3. The idea in one line

{idea}

## 4. What is on screen

{screen}

## 5. The numbers (keep these, they are checked)

{numbers}

## 6. The questions

One question at a time in the side panel. Each stem carries its own context. Exam voice: condition first, a command word, the unit in brackets. Feedback for a wrong answer is a hint question that points to the evidence on screen, never the answer.

{q}

## 7. What makes it fun

{fun}

## 8. Rules it must meet

These are the teacher's iPad rules (1 to 37) and scaffolding rules (S1 to S26), written out in full. Every one applies.

{extra_rules}

{R}

### How it talks to the deck

{COMMON_BRIDGE}

## 9. The build prompt

Paste this into your builder as it is.

```
Build "{name}", a single offline HTML file named {file}, for Secondary 3 Combined Science (Physics) students in Singapore, chapter "Kinematics". It must run on iPads (Safari, touch) and on a laptop with a mouse. Target screens: 1180 x 820 and 1024 x 768 landscape, 820 x 1180 portrait, 1280 x 720 and 1277 x 633 on the teacher's laptop.

{prompt_extra}

Layout: the experiment takes at least 60% of the width in landscape. One collapsible side panel with three tabs (Steps, Results, Questions); in portrait the panel is a drawer under the experiment. A compact tray along the bottom of the experiment holds the controls, grouped with short captions. An instruction line beside the tray carries one instruction at a time and every message (never a toast over the apparatus). The amber colour #F2B84B is used only for the one control the student should press next. Night-sky dark background (#0B1030 to #1A2050), white text, Bricolage Grotesque for headings and Nunito Sans for text (fall back to system fonts offline). Interface text at least 15 px, words inside the drawing at least 13 px, live readouts at least 22 px. Every touch target at least 44 x 44 px. Every task can be done by taps alone; dragging is a second way. Pause, a slower speed and Undo are always available, and every reset says what it cleared and offers Undo. Results are recorded automatically in the Results tab and stay. Number answers use inputmode="decimal". The question panel minimises to a chip and returns as a floating window.

Questions (show one at a time, with its feedback; use these exact task ids and send each answer with parent.postMessage({{type:'answer', taskId, answer, correct, feedback}}, '*')):
{q}

Read ?scene= from the address and open that scene. Read ?teacher=1 to show the model answers. Pause on a {{type:'pause'}} message, on visibilitychange and on pagehide; continue on {{type:'resume'}}. No alert, confirm or prompt. No network requests. Keep progress in localStorage inside try/catch.

Test it with touch at 1180 x 820, 1024 x 768 and 820 x 1180: finish every task by taps only and again by dragging, interrupt a drag, shrink the height by 40% for the keyboard, measure the smallest text and touch target, and screenshot every state with the panel open and collapsed.
```
'''
    open(os.path.join(OUT, f'K326 Ch2 {kind} Brief - {name}.md'), 'w').write(txt)
    return txt

OUTC = {'a': '(a) state what is meant by speed and velocity', 'b': '(b) calculate average speed = distance travelled / time taken',
 'c': '(c) state what is meant by uniform acceleration and calculate the value of acceleration using change in velocity / time taken',
 'd': '(d) interpret given examples of non-uniform acceleration',
 'e': '(e) plot and interpret a distance-time graph and a speed-time graph for motion in one direction',
 'f': '(f) deduce from the shape of a distance-time graph when a body travelling in one direction is: (i) at rest (ii) moving with uniform speed (iii) moving with non-uniform speed',
 'g': '(g) deduce from the shape of a speed-time graph when a body travelling in one direction is: (i) at rest (ii) moving with uniform speed (iii) moving with uniform acceleration (iv) moving with non-uniform acceleration',
 'h': '(h) calculate the area under a speed-time graph to determine the distance travelled for motion in one direction with uniform speed or uniform acceleration',
 'i': '(i) state that the acceleration of free fall for a body near to the Earth is constant and is approximately 10 m/s²', 'f1': 'Chapter 1 (f) state what is meant by scalar and vector quantities and give common examples of each'}
def oc(*k): return '\n'.join('- ' + OUTC[x] for x in k)

# ---------------------------------------------------------------- 1. Walk the Line
brief('Walk the Line', 'Simulation', 'K326-Ch2-Sim-WalkTheLine.html',
 [('L1 `m1-lab-walk`', '`?scene=distance`', 'm1-wl-1 to m1-wl-4'), ('L1 `m1-lab-velo`', '`?scene=velocity`', 'm1-wl-5 to m1-wl-7')],
 'Lesson 1 teaches distance and displacement (notes 2.1, paragraphs 6 to 10) and speed and velocity (paragraphs 11 to 13). On the slides these are still drawings. Students need to move something themselves and see the distance counter keep growing while the displacement arrow shrinks back to zero, and see two runners with the same speed carry velocities of opposite sign.',
 oc('a', 'b', 'f1'),
 '- K1. Distance and displacement are the same, or displacement is the total length of the path.\n- K2. Speed and velocity are the same, so a constant speed means a constant velocity.\n- K4. A negative displacement or velocity means "less" or "slower", not the opposite direction.',
 'A straight road with a runner you send east and west by taps: the distance counter only ever goes up, while the displacement arrow from the start always points from the start to the runner.',
 '''- A straight road seen from above, 0 m to 500 m, with a start flag at 0 m and marks every 50 m. East is to the right and is marked "+ (east)". West is "− (west)".
- One runner (scene distance) or two runners P and Q (scene velocity), drawn as clear sprites facing the direction of travel.
- Tray groups: "Move" (Run east, Run west, Stop), "Speed" (1, 2, 4, 8 m/s, shown in words on the button), "Time and reset" (Pause, Slower, Back to the starting set-up, Undo).
- A tap-to-place mode: tap the road to set where the runner turns round. The labelled marks on the road are the positions students use (rule 12).
- Readouts in fixed places: "Distance travelled: 360 m", "Displacement: +120 m (east)", "Time: 45.0 s", and in scene velocity "Velocity of P: +4 m/s", "Velocity of Q: −4 m/s". The displacement is also drawn as a thick arrow from the start flag to the runner, labelled with its value.
- Results tab: every leg is recorded (from, to, length, time) with a running total distance and the displacement.''',
 '''- Road 0 m to 500 m. Speeds 1, 2, 4 and 8 m/s, uniform (no acceleration in this simulation).
- Distance = sum of the lengths of every leg. Displacement = final position − 0 m, with east positive.
- Average speed = total distance ÷ total time. Average velocity = displacement ÷ total time.
- Worked check: 300 m east then 100 m west gives distance 400 m, displacement +200 m. At 4 m/s this takes 100 s, so the average speed is 4.0 m/s and the average velocity is +2.0 m/s.''',
 ['- `m1-wl-1` (scene distance, number) Walk the runner 300 m east and then 100 m west. State the total distance travelled by the runner, in metres (m). Answer 400. Wrong 200: "Is 200 m the length of the path, or how far the runner is from the start?"',
  '- `m1-wl-2` (scene distance, number) Taking east as positive, state the displacement of the runner, in metres (m). Answer 200. Wrong 400: "Displacement joins the start to the end. Where is the runner now?"',
  '- `m1-wl-3` (scene distance, choice) The runner runs 250 m east and then 250 m west. Which statement is correct? A. The distance is 500 m and the displacement is 500 m. B. The distance is 500 m and the displacement is 0 m. C. The distance is 0 m and the displacement is 500 m. D. The distance is 250 m and the displacement is 250 m. Answer B.',
  '- `m1-wl-4` (scene distance, written) Explain why the distance travelled by the runner can be large when the displacement is 0 m. [2] Model: Distance is the total length of the path the runner takes. Displacement is the length from the start to the end in a straight line, so it is 0 m when the runner ends at the start.',
  '- `m1-wl-5` (scene velocity, choice) Runners P and Q both run at 4 m/s, P to the east and Q to the west. Taking east as positive, which statement gives their velocities? A. P +4 m/s and Q +4 m/s B. P +4 m/s and Q −4 m/s C. P −4 m/s and Q +4 m/s D. P 4 m/s and Q 0 m/s. Answer B.',
  '- `m1-wl-6` (scene velocity, number) Runner P turns round and runs back towards the start at the same speed. State the new velocity of runner P, in metres per second (m/s). Answer −4. Wrong 4: "Which way does P run now? What sign does west have?"',
  '- `m1-wl-7` (scene velocity, written) Explain why the velocity of runner P changed when P turned round, although the speed did not change. [1] Model: Velocity has a direction. P changed direction, so the velocity changed from +4 m/s to −4 m/s.'],
 '- "Zero challenge": end exactly at the start after at least 400 m of running, with as few taps as possible. A badge for 0 m displacement and more than 1 km of distance.\n- The displacement arrow stretches and snaps back with a small spring animation, and the distance counter ticks up like a running watch.\n- Runner sprites face the way they run and turn round with a little skid.',
 '', 'Scene distance has one runner; scene velocity has runners P and Q. The road is 0 to 500 m with labelled marks every 50 m, east positive. Controls: Run east, Run west, Stop, speeds 1, 2, 4, 8 m/s, tap a mark to set a turning point, Pause, Slower, Back to the starting set-up, Undo. Readouts: distance travelled, displacement with its sign and direction (also drawn as an arrow from the start), time, and the velocity of each runner with its sign. The Results tab records every leg.')

# ---------------------------------------------------------------- 2. Motion Track
brief('Motion Track', 'Simulation', 'K326-Ch2-Sim-MotionTrack.html',
 [('L2 `m2-lab-accel`', '`?scene=accel`', 'm2-mt-1 to m2-mt-3'), ('L2 `m2-lab-brake`', '`?scene=brake`', 'm2-mt-4 to m2-mt-6'),
  ('L3 `m3-lab-dt`', '`?scene=dt`', 'm3-mt-1 to m3-mt-4'), ('L3 `m3-lab-st`', '`?scene=st`', 'm3-mt-5 to m3-mt-7')],
 'Lessons 2 and 3 teach acceleration and motion graphs (notes 2.1 paragraphs 15 to 28, 2.2 paragraphs 29 to 35). One simulation serves four lab slides: students drive a car on a straight road and see its velocity change second by second, and watch its distance-time and speed-time graphs draw themselves as it moves. The syllabus verb "plot" is met here: in scene dt students plot Bolt\'s real 20 m split times by tapping.',
 oc('c', 'd', 'e', 'f', 'g'),
 '- K5. A fast object has a large acceleration, or a constant velocity has an acceleration.\n- K6. A deceleration or negative acceleration means moving backwards.\n- K7. A distance-time graph is a picture of the route or the hill.\n- K8. A straight line sloping down on a distance-time graph means slowing down.\n- K9. A horizontal line on a speed-time graph means at rest.',
 'Drive a car on a straight road and watch its speedometer, its velocity ladder and its two graphs answer back as you press the accelerator and the brake.',
 '''- A straight road (side view) 0 m to 400 m with marks every 50 m, and a car sprite facing the direction of travel. In scene brake a traffic light stands at 200 m.
- A speedometer reading m/s, and a "velocity ladder": one bar per second showing the velocity at the end of each second, labelled with its value.
- Graphs (scenes dt and st): a distance-time graph and, in scene st, a speed-time graph beside it, both drawing live as the car moves, with one scale per axis and labelled axes ("distance / m", "speed / (m/s)", "time / s").
- Tray groups: "Drive" (Accelerator, Steady, Brake), "Set" (acceleration 1, 2, 4 m/s²; braking 2, 4, 5 m/s²; steady speed 5, 8, 10, 15 m/s), "Time and reset" (Pause, Slower, Replay, Back to the starting set-up, Undo).
- Scene dt also has a "Plot" mode: an empty distance-time grid (0 to 10 s, 0 to 100 m) and a table of Bolt's times; students tap the grid to place each point, and a point snaps to the nearest 0.01 s and 1 m. A Results row records each plotted point.
- Target cards in scene st: three small graph shapes (rest then uniform speed; uniform acceleration then uniform speed; uniform acceleration then uniform deceleration). The student drives to match one, and the simulation checks the match only from the car's own motion.''',
 '''- Uniform acceleration: v = u + at, distance = area under the speed-time graph. Values 1, 2 and 4 m/s².
- Braking: from 20 m/s at 4 m/s² the car stops in 5.0 s and travels 50 m. At 5 m/s² it stops in 4.0 s and travels 40 m.
- Bolt, Berlin, 16 August 2009 (IAAF splits): 20 m at 2.89 s, 40 m at 4.64 s, 60 m at 6.31 s, 80 m at 7.92 s, 100 m at 9.58 s. The 60 m to 80 m section (1.61 s, about 12.4 m/s) is the steepest.
- Never show an acceleration that the student has to calculate (rule 35): in scene brake the car shows speed and time, not the acceleration.''',
 ['- `m2-mt-1` (scene accel, number) The car starts from rest with an acceleration of 2 m/s². State its velocity after 4 s, in metres per second (m/s). Answer 8.',
  '- `m2-mt-2` (scene accel, choice) The acceleration is changed from 2 m/s² to 4 m/s². What happens to the increase in velocity every second? A. It stays at 2 m/s. B. It doubles to 4 m/s. C. It halves to 1 m/s. D. It becomes zero. Answer B.',
  '- `m2-mt-3` (scene accel, written) Use the velocity ladder to explain what an acceleration of 2 m/s² means. [1] Model: The velocity increases by 2 m/s every second.',
  '- `m2-mt-4` (scene brake, number) The car moves at 20 m/s and brakes uniformly to stop in 5.0 s. Calculate its acceleration, in metres per second squared (m/s²). Answer −4. Wrong 4: "The car slows down. What sign does v − u have?"',
  '- `m2-mt-5` (scene brake, choice) The car brakes from 20 m/s with a larger deceleration. Which statement is correct? A. It takes a longer time to stop. B. It takes a shorter time to stop. C. It takes the same time to stop. D. It moves backwards after it stops. Answer B.',
  '- `m2-mt-6` (scene brake, written) Explain why the acceleration of the car is negative while it brakes. [1] Model: The velocity decreases, so the acceleration is in the opposite direction to the velocity.',
  '- `m3-mt-1` (scene dt, choice) The car drives at a steady 10 m/s and then stops. Which describes its distance-time graph? A. A horizontal line, then a straight line sloping up. B. A straight line sloping up, then a horizontal line. C. A curve getting steeper, then a straight line sloping down. D. A straight line sloping down, then a horizontal line. Answer B.',
  '- `m3-mt-2` (scene dt, plot, choice) Plot Bolt\'s five points. Between which marks is the line the steepest? A. 0 m and 20 m B. 20 m and 40 m C. 40 m and 60 m D. 60 m and 80 m. Answer D.',
  '- `m3-mt-3` (scene dt, number) The car drives at a steady speed. Use the distance-time graph to calculate its speed from the gradient, in metres per second (m/s). Answer: the steady speed the student set (5, 8, 10 or 15). The simulation knows which.',
  '- `m3-mt-4` (scene dt, written) Describe how the distance-time graph shows that the car slows down. [1] Model: The line gets less steep, so the gradient and the speed decrease.',
  '- `m3-mt-5` (scene st, choice) Drive to match target card 2. Which motion does target card 2 show? A. At rest, then a uniform speed B. A uniform acceleration, then a uniform speed C. A uniform speed, then at rest D. A non-uniform acceleration. Answer B.',
  '- `m3-mt-6` (scene st, number) The car speeds up uniformly from rest to 15 m/s in 5.0 s. Calculate its acceleration from the gradient of the speed-time graph, in metres per second squared (m/s²). Answer 3.',
  '- `m3-mt-7` (scene st, written) Describe the motion shown by each part of your speed-time graph. [2] Model: For example, a straight line sloping up shows a uniform acceleration, and a horizontal line shows a uniform speed.'],
 '- Graph-matching challenges: drive so your live graph lands inside a target band; three stars for staying inside it.\n- The car leans back a little when it accelerates and dips forward when it brakes; skid marks for hard braking.\n- Plotting Bolt: when all five points are in, the line draws through them and a small runner sprite runs along it.',
 '', 'Scenes: accel, brake, dt (with a Plot mode for Bolt\'s splits), st (with three target graph cards). A straight road 0 to 400 m, a car sprite, a speedometer in m/s, a velocity ladder (one bar per second), and live distance-time and speed-time graphs with labelled axes and one scale per axis. Controls: Accelerator, Steady, Brake; acceleration 1, 2, 4 m/s²; braking 2, 4, 5 m/s²; steady speeds 5, 8, 10, 15 m/s; Pause, Slower, Replay, Back to the starting set-up, Undo. Bolt\'s times: 20 m 2.89 s, 40 m 4.64 s, 60 m 6.31 s, 80 m 7.92 s, 100 m 9.58 s; plotted points snap to 0.01 s and 1 m.')

# ---------------------------------------------------------------- 3. Drop Lab
brief('Drop Lab', 'Simulation', 'K326-Ch2-Sim-DropLab.html',
 [('L4 `m4-lab-drop`', 'no parameter (opens on the air scene)', 'm4-dl-1 to m4-dl-5')],
 'Lesson 4 part 2.8 teaches free fall (notes 2.3, paragraphs 40 to 44). The vacuum chamber video shows the result. Students now drop the objects themselves in air, in a vacuum and on the Moon, read the speed every second, and find the acceleration of free fall from the gradient.',
 oc('i', 'e', 'g'),
 '- K10. Heavier objects fall with a greater acceleration.\n- K12. At the top of a throw the acceleration is zero.\n- The Moon has no gravity.',
 'Drop a hammer and a feather side by side in air, in a vacuum chamber and on the Moon, and watch their speed-time graphs.',
 '''- A tall glass drop tube (or the Moon surface in the Moon scene) 1.6 m high with a ruler beside it, a hammer sprite and a feather sprite held at the same height.
- Tray groups: "Where" (In air, In a vacuum, On the Moon), "Do" (Drop both, Throw up the ball), "Time and reset" (Pause, Slower 1/4, Replay with a time scrubber, Back to the starting set-up, Undo).
- A speed-time graph (speed / (m/s) against time / s) that plots both objects in different colours with labels, and a readout "Hammer: 4.9 m/s at 0.49 s".
- The "Throw up the ball" scene: a ball thrown up at 10 m/s on Earth with no air, with its velocity arrow and its acceleration arrow drawn; the acceleration arrow stays pointing down and the same length all the time.
- A "Science view: a model" card when the speed-time graph is shown in slow motion.''',
 '''- Earth, no air: acceleration 10 m/s² (the syllabus value). From 1.6 m, the fall takes about 0.57 s and the final speed is about 5.7 m/s.
- Moon: acceleration 1.6 m/s² (notes). From 1.6 m, about 1.41 s and about 2.3 m/s.
- In air: the hammer is very close to free fall; the feather reaches a terminal speed of about 0.5 m/s quickly (use a simple drag model). Do not show any number for the feather's drag.
- Thrown up at 10 m/s: highest point after 1.0 s, 5.0 m up; acceleration 10 m/s² downwards throughout.
- Apollo 15 (2 August 1971): hammer 1.32 kg, drop height about 1.6 m (NASA).''',
 ['- `m4-dl-1` (choice) In the vacuum, the hammer and the feather are dropped together. Which statement is correct? A. The hammer lands first. B. The feather lands first. C. They land together. D. The feather floats. Answer C.',
  '- `m4-dl-2` (number) In the vacuum, use the graph or the replay to state the speed of the hammer 0.50 s after it is dropped, in metres per second (m/s). Answer 5.',
  '- `m4-dl-3` (number) Calculate the gradient of the speed-time graph of the falling hammer in the vacuum, in metres per second squared (m/s²). Answer 10.',
  '- `m4-dl-4` (choice) On the Moon, the hammer and the feather are dropped together. Which statement is correct? A. They land together, more slowly than in the vacuum on Earth. B. The hammer lands first. C. They float, because the Moon has no gravity. D. They land together, faster than on Earth. Answer A.',
  '- `m4-dl-5` (written) Explain why the feather falls slowly in air but lands with the hammer in a vacuum. [2] Model: In air, air resistance has a much greater effect on the feather. In a vacuum there is no air resistance, so both fall with the same acceleration.'],
 '- Slow-motion replay with a scrubber and a "photo finish" line at the bottom of the tube.\n- The vacuum pump hisses and a pressure needle drops before the drop is allowed; the feather stops fluttering as the air goes.\n- A Moon scene with the lunar module in the distance and a gentle low-gravity fall.',
 '', 'Scenes: In air, In a vacuum, On the Moon, and Throw up the ball. A 1.6 m drop tube with a ruler, a hammer and a feather side by side, a two-colour speed-time graph, slow motion and a replay scrubber. Earth g = 10 m/s², Moon g = 1.6 m/s², a simple drag model for the feather in air only. In the throw scene a ball goes up at 10 m/s with its velocity and acceleration arrows drawn; the acceleration arrow always points down.')

# ---------------------------------------------------------------- 4. Stop on the Line (game)
brief('Stop on the Line', 'Game', 'K326-Ch2-Game-StopOnTheLine.html',
 [('L4 `m4-lab-stop`', 'no parameter (the game starts at Level 1)', 'm4-st-1 to m4-st-4')],
 'Lesson 4 part 2.7 teaches the area under a speed-time graph (notes 2.2, paragraphs 36 to 39). This is the chapter\'s points game. The only way to win is to work out the braking distance from the area under the speed-time graph and place the brake marker that far before the stop line.',
 oc('h', 'c', 'g'),
 '- K11. The area under a speed-time graph gives the acceleration, or the gradient gives the distance.\n- Doubling the speed doubles the braking distance.',
 'Put the brake marker on the road so the car stops exactly on the line; the area under your speed-time graph decides where it stops.',
 '''- A straight road (side view) with a stop line at 0 m and distance marks every 5 m back to 100 m before it. A car sprite drives in from the left at a steady speed.
- A card shows the level's values only: the car's speed and its deceleration (and the reaction time at Level 2). Nothing on screen shows the braking distance or where to brake.
- The student taps a mark on the road to place the brake marker (dragging is a second way), then presses "Go". The car brakes uniformly when it reaches the marker.
- After the run, the speed-time graph appears with the area under it shaded and labelled with its value, and the distance from the line is scored.
- Score: 100 points for stopping within 0.5 m of the line, 50 within 2 m, 20 within 5 m. Overshooting the line costs a life (three lives). Results tab: every attempt with speed, marker position, stopping point and score.
- Levels: 1 braking only (10, 15, 20 m/s at 5 m/s²); 2 a reaction time of 0.5 s before braking starts (the graph gains a rectangle); 3 the student chooses the deceleration (2, 4 or 5 m/s²) to stop a 20 m/s car from a marker that is already fixed at 50 m.''',
 '''- Braking distance = area of the triangle = ½ × time to stop × speed, where time to stop = speed ÷ deceleration.
- At 5 m/s²: 10 m/s → 10 m, 15 m/s → 22.5 m, 20 m/s → 40 m.
- With a 0.5 s reaction time at 20 m/s: thinking distance 10 m (rectangle) + braking 40 m = 50 m.
- Level 3: from 20 m/s, to stop in 50 m the deceleration is 4 m/s² (time 5.0 s, area ½ × 5.0 × 20 = 50 m).
- No control starts at the answer, and changing the values must change nothing on screen except the car's motion (the "change the answer" test, section 10).''',
 ['- `m4-st-1` (number, Level 1) The car moves at 20 m/s and decelerates uniformly at 5.0 m/s². Calculate how far before the line the car must start braking, in metres (m). [2] Answer 40.',
  '- `m4-st-2` (number, Level 2) The car moves at 20 m/s. The driver takes 0.5 s to react before braking at 5.0 m/s². Calculate the total stopping distance, in metres (m). [2] Answer 50.',
  '- `m4-st-3` (choice) The speed of the car is doubled and the deceleration stays the same. What happens to the braking distance? A. It stays the same. B. It doubles. C. It becomes four times as large. D. It halves. Answer C.',
  '- `m4-st-4` (written) Use the speed-time graph to explain why the car travels further before it stops when the driver reacts more slowly. [2] Model: During the reaction time the car moves at a uniform speed, which adds a rectangle to the area under the speed-time graph. The area gives the distance, so the stopping distance increases.'],
 '- A pass or fail moment with a satisfying screech and a puff of smoke; perfect stops light the stop line green.\n- Streaks for three perfect stops in a row, and a leaderboard for the class kept on the device.\n- Rain at Level 3 shows the car sliding further if the deceleration is too small.',
 '', 'Three levels: braking only at 5 m/s² from 10, 15 and 20 m/s; a 0.5 s reaction time before braking; choosing the deceleration (2, 4 or 5 m/s²) for a fixed marker at 50 m. The student taps a road mark to place the brake marker, then presses Go. Only the speed, the deceleration and the reaction time are shown before the run; after the run the speed-time graph appears with the area shaded and its value. Scoring: 100 within 0.5 m, 50 within 2 m, 20 within 5 m; overshoot loses one of three lives.')
print('briefs written')
