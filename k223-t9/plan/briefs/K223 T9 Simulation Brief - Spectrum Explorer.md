# Simulation brief: Spectrum Explorer (K223 Topic 9, parts 9.1 and 9.2)

Written 10 December 2026 to the lesson-gold-standard skill, section 10. Mr Cedric builds this himself from the build prompt in section 9, then gives the file back. Claude tests it to the rules in the appendices and puts it into the deck on two lab slides, `w9-race-lab` (opens `?part=race`) and `w9-order-lab` (opens `?part=order`).

## 1. Why it is needed

Electromagnetic waves are invisible and their speed is too large to watch. Students meet two claims they cannot check with their own eyes: every region travels at the same speed in a vacuum, and the regions form one family ordered by frequency and wavelength. This simulation lets them fire waves across the real Earth to Mars distance and watch them arrive together, then tune one wave from radio waves to gamma rays and see which detector answers. The deck's opening story (Perseverance's "Touchdown confirmed" arriving 11 minutes 22 seconds late) and Clash 2 (the TV remote seen through a phone camera) are explained here. The simulation must not show the remote control or the phone camera in the Race part, so Clash 2 is not given away before part 9.2.

## 2. What students must learn from it

Syllabus outcomes (N(A) Science Physics 2023, Topic 9), quoted:

- (a) "state that all electromagnetic waves are transverse waves that travel with the same speed in vacuum"
- (b) "describe the main regions of the electromagnetic spectrum in order of wavelength and frequency"

Sentence frames used word for word in feedback and model answers:

- F2 All electromagnetic waves travel at the same speed of 3.0 × 10⁸ m/s in a vacuum.
- F3 Electromagnetic waves can travel through a vacuum. Sound waves need a medium, so sound waves cannot travel through a vacuum.
- F4 In order of increasing frequency, the regions are radio waves, microwaves, infrared, visible light, ultraviolet, X-rays and gamma rays.
- F5 As the frequency of an electromagnetic wave increases, its wavelength decreases.
- F6 The higher the frequency of an electromagnetic wave, the more energy the wave carries.
- F7 Our eyes can only detect visible light. Infrared radiation has a longer wavelength than visible light, so our eyes cannot detect infrared radiation.

Misconceptions it must break:

- M1 Higher-frequency (higher-energy) electromagnetic waves travel faster in a vacuum.
- M2 Radio signals need air to travel, like sound, or cross space in no time.
- M4 Our eyes can see every kind of light, so a remote control gives out no light at all.
- M5 A longer wavelength means a faster wave.

Real apparatus shown with the model: NASA photos of Perseverance on Mars and of the Deep Space Network dish at Madrid (public domain, credited "NASA/JPL-Caltech"), a photo of a TV remote and a phone camera (Wikimedia Commons, credited) in the Order part only.

## 3. The idea in one line

Two benches in one file. Race: fire any two waves, or a sound pulse, from Mars to Earth and watch the electromagnetic waves arrive together while the sound pulse never leaves. Order: tune one wave from radio waves to gamma rays and watch its wavelength shrink, its name change and the right detector light up.

## 4. What is on screen

Full screen, landscape first, one scene per part, no page scrolling. The experiment takes at least 60 % of the width, with one collapsible side panel (tabs Steps, Results, Questions) and a compact tray along the bottom (iPad rules 1 to 6).

### Part Race (`?part=race`)

- **Scene.** Mars on the left, Earth on the right, the Perseverance rover on Mars and the Madrid Deep Space Network dish on Earth, against black space. A card at the top edge of the scene: "Planets not drawn to scale. Distance shortened on screen." A scale bar under the track, computed from the screen width, for example "This bar stands for 5.0 × 10¹⁰ m". Every drawn position of a pulse is its distance travelled times the pixels per metre of that scale bar.
- **Tray (grouped, rule 28).** "Send": seven region buttons (Radio waves, Microwaves, Infrared, Visible light, Ultraviolet, X-rays, Gamma rays) and one Sound pulse button. The student picks up to two, then presses "Send from Mars" (the amber next press). "Distance": three buttons, "Close (6.0 × 10¹⁰ m)", "18 Feb 2021 (2.05 × 10¹¹ m)", "Far (4.0 × 10¹¹ m)". "Time and reset": Pause, speed ×1, ×10 and ×60 (the speed written on screen), Replay, Back to the starting set-up.
- **Pulses.** Each electromagnetic pulse is a short packet of a transverse wave in its region's colour key, travelling left to right. Its drawn wave shape is a symbol: a card says "Wave shapes are symbols. The real wavelength is in the readout." Longer real wavelengths get longer drawn wavelengths, but all packets move at exactly the same pixels per second.
- **Vibration view (a switch, "Science view: a model", rule 30).** Shows the electric field of one packet as arrows that point up and down while the packet moves sideways, with the label "Direction of vibration" and "Direction of travel" at 90°.
- **Sound pulse.** It sets the rover's loudspeaker vibrating, then stops at the rover's edge. The instruction line says "The sound pulse cannot leave Mars. There are no particles in space to carry it." It never travels.
- **Readouts (rule 13, at least 22 px).** Clock since sending (s and min:s), distance from Mars for each pulse, and on arrival the time taken. The clock runs on model time, scaled by the chosen speed.
- **Results table (rule 16, kept for every run).** Run, regions sent, distance (m), time taken (s), speed = distance ÷ time (m/s). Every electromagnetic row shows 3.0 × 10⁸ m/s. Finished runs stay on screen as rows (rule 32).

### Part Order (`?part=order`)

- **Scene.** A long horizontal spectrum strip across the top, with frequency on a log scale from 1.0 × 10⁵ Hz to 1.0 × 10²¹ Hz (labelled "Frequency (Hz), each step is ten times the last") and the matching wavelength under it (labelled "Wavelength (m)"). Region names on the strip are hidden at first and appear once the student has tuned into that region (so the order is found, not read).
- **The tuner.** A large slider (tap a point on the strip, or drag, or use − and + buttons of one tenth of a decade). The tuner starts at 1.0 × 10⁷ Hz, which is not an answer to any question.
- **The zoom window.** A wave drawn to scale for the current wavelength, with its own scale bar that changes with the decade (for example "This bar is 1 m", "This bar is 100 nm"). The drawn wavelength must measure correctly against the bar on screen.
- **Readouts.** Frequency (standard form, Hz), wavelength (standard form, m), speed (always 3.0 × 10⁸ m/s, with the frame F2 under it), region name.
- **Detector bench (a tray group "Detectors").** Seven detectors, each with a photo and a word state "Detecting" or "Nothing" (rule 14): the eye, a phone camera, a radio, a mobile phone (microwaves), a thermometer with a blackened bulb, a bank note under the beam (glows for ultraviolet), and X-ray film. Responses, from real ranges:

| Detector | Responds to |
|---|---|
| Eye | 400 nm to 700 nm only |
| Phone camera (front camera without an infrared filter) | 400 nm to 1000 nm (so it shows a TV remote's 940 nm) |
| Radio | radio waves (λ of 1 m and above) |
| Mobile phone | microwaves (1 mm to 1 m) |
| Blackened thermometer | a large rise for infrared, a small rise for visible light, none for the rest (a model, labelled) |
| Bank note security ink | glows for ultraviolet (10 nm to 400 nm) |
| X-ray film | darkens for X-rays and gamma rays |

- **Energy bar (a switch "Science view: a model").** A bar that grows with frequency, labelled "Energy carried by the wave (a model). Higher frequency, more energy." No numbers.
- **Order cards.** Seven region cards in a tray. Students tap a card, then a slot on a seven-slot line "lowest frequency to highest frequency" (tap to place, rule 7). Check marks each slot right or wrong in words.

## 5. The numbers

Speed in a vacuum: 3.0 × 10⁸ m/s for every region (the syllabus value).

Region boundaries used in the model (real boundaries are not sharp, and X-rays and gamma rays overlap in reality, so a card says "X-rays and gamma rays overlap. They are named by how they are produced."):

| Region | Wavelength | Frequency |
|---|---|---|
| Radio waves | 1 m and longer (up to 3000 m on the slider) | 3.0 × 10⁸ Hz and below (down to 1.0 × 10⁵ Hz) |
| Microwaves | 1 mm to 1 m | 3.0 × 10⁸ Hz to 3.0 × 10¹¹ Hz |
| Infrared | 700 nm to 1 mm | 3.0 × 10¹¹ Hz to 4.3 × 10¹⁴ Hz |
| Visible light | 400 nm to 700 nm | 4.3 × 10¹⁴ Hz to 7.5 × 10¹⁴ Hz |
| Ultraviolet | 10 nm to 400 nm | 7.5 × 10¹⁴ Hz to 3.0 × 10¹⁶ Hz |
| X-rays | 0.01 nm to 10 nm | 3.0 × 10¹⁶ Hz to 3.0 × 10¹⁹ Hz |
| Gamma rays | below 0.01 nm (down to 3.0 × 10⁻¹³ m) | 3.0 × 10¹⁹ Hz and above (up to 1.0 × 10²¹ Hz) |

Race distances and times (time = distance ÷ 3.0 × 10⁸ m/s):

| Setting | Distance (m) | Time (s) | Time (min:s) |
|---|---|---|---|
| Close | 6.0 × 10¹⁰ | 200 | 3:20 |
| 18 Feb 2021 | 2.05 × 10¹¹ | 683 | 11:23 (NASA quoted 11 min 22 s) |
| Far | 4.0 × 10¹¹ | 1333 | 22:13 |

Reference values used in questions: TV remote 9.4 × 10⁻⁷ m (940 nm), FM radio 92.0 MHz (λ = 3.26 m), microwave oven 2.45 × 10⁹ Hz (λ = 0.122 m).

## 6. The questions

One at a time in the Questions tab, with the evidence still on screen (rules 18 and S21). Store them in one top-level array in the file, `const Q=[...]`, each item `{id, part, type:'mc'|'num'|'open', stem, opts, ans, why, model}`, so the deck can read the same wording. Report each answer with `postMessage({type:'lss-sim-answer', taskId, answer, correct})`. In `?teacher=1` show every model answer.

Part Race (`w9-race-lab`):

| Task id | Type | Question | Answer, and feedback for the likely wrong answers |
|---|---|---|---|
| se-r1 | mc | Radio waves and X-rays are sent from Mars to Earth at the same moment. Which statement about their arrival at Earth is correct? A The X-rays arrive first, because X-rays have a much higher frequency than radio waves. B Both arrive at the same time, because all electromagnetic waves travel at the same speed in a vacuum. C The radio waves arrive first, because radio waves have a longer wavelength. D The X-rays arrive first, because X-rays carry more energy. | B. A and D: X-rays do have a higher frequency and carry more energy, but that does not change the speed. All electromagnetic waves travel at the same speed of 3.0 × 10⁸ m/s in a vacuum. C: a longer wavelength does not make a wave faster. Look at the Results tab: every row shows the same speed. Correct: "Tell your partner how you knew." |
| se-r2 | num | State the speed of electromagnetic waves in a vacuum in metres per second (m/s). [1] | 3.0 × 10⁸ (two boxes, number × 10 to the power, `inputmode="decimal"`). 3.0 × 10⁵: that is in kilometres per second. |
| se-r3 | mc | Mars moves from 2.05 × 10¹¹ m to 4.0 × 10¹¹ m from Earth. Which statement about the radio signal is correct? A The time taken increases and the speed stays the same. B The time taken stays the same and the speed increases. C The time taken increases and the speed decreases. D The time taken and the speed both stay the same. | A. B: the speed of electromagnetic waves in a vacuum does not change. C: the signal takes longer only because the distance is longer. D: a longer distance at the same speed takes a longer time. |
| se-r4 | open | Describe the direction of vibration of an electromagnetic wave compared with its direction of travel. [1] | Model: The direction of vibration is perpendicular to the direction of travel, so an electromagnetic wave is a transverse wave. |
| se-own | open | A student says gamma rays from a star reach Earth before visible light because gamma rays carry more energy. Explain whether the student is correct. [2] | Model: The student is not correct. All electromagnetic waves travel at the same speed of 3.0 × 10⁸ m/s in a vacuum, so the gamma rays and the visible light reach Earth at the same time. |

Part Order (`w9-order-lab`):

| Task id | Type | Question | Answer, and feedback |
|---|---|---|---|
| se-o1 | order | Arrange the seven regions in order of increasing frequency. | F4. Each slot says "Correct" or "Not yet" in words. Hint question: "Which region did the tuner reach first, at the lowest frequency?" |
| se-o2 | mc | As the frequency of an electromagnetic wave increases, what happens to its wavelength? A The wavelength decreases. B The wavelength increases. C The wavelength stays the same. D The wavelength increases, then decreases. | A. B: look at the zoom window as you tune upwards: the waves get closer together. C: the speed stays the same, so when the frequency increases, the wavelength decreases (v = fλ). |
| se-o3 | open | Name the region of the electromagnetic spectrum between microwaves and visible light. [1] | infrared. Hint: "Tune just below red light. Which name appears?" |
| se-o4 | mc | A TV remote control gives out waves of wavelength 9.4 × 10⁻⁷ m. Which detector shows the signal? A the eye B the phone camera C the radio D the X-ray film | B. A: 9.4 × 10⁻⁷ m is 940 nm, longer than the longest wavelength our eyes detect (700 nm). C: the radio detects radio waves, with wavelengths of 1 m and longer. D: X-ray film detects X-rays and gamma rays. |
| se-own | open | Explain why our eyes cannot see the signal from a TV remote control. [2] | Model: Our eyes can only detect visible light. Infrared radiation has a longer wavelength than visible light, so our eyes cannot detect infrared radiation. |

Wording follows the teacher's voice (VOICE.md): the question only, the unit in brackets, the textbook frames in feedback. Explore first: nothing asks for a reading before the student has used the tuner or sent a pulse. There is no prediction question.

## 7. What makes it fun

- Race: the slow-motion trip to Mars at ×60 with a ticking clock and a "signal received" chime on Earth. Students try to beat the speed of light by picking "fast-sounding" waves and watch them tie every time.
- Order: a "Light up every detector" challenge after the questions. Seven detectors, a star for each one lit, a bonus star for doing it in the fewest taps. Detectors give a small sound and motion when they respond (the film darkens, the bank note glows, the radio crackles, the thermometer rises).
- Sound and motion on every action, with a mute button.

## 8. Rules it must meet

- Its own single HTML file, offline, no outside libraries or fonts loaded from the web. Name: `K223-T9-Sim-SpectrumExplorer.html`. Opens in Race with `?part=race` and in Order with `?part=order`. With no part given, a start screen offers both.
- Full screen button. Fills the lab overlay when not full screen. Works on iPads at 1180 x 820 and 1024 x 768 landscape and 820 x 1180 portrait, and on the teacher's laptop at 1280 x 720 (full screen) and 1277 x 633 (Chrome window), by touch and by mouse.
- Every rule in Appendix A (iPad rules 1 to 37) and Appendix B (scaffolding rules S1 to S26 and the four review questions). The stages are Set up, Explore and observe, Explain, and Explore further. There is no Predict stage. The first screen in Race shows the aim "Find out whether some electromagnetic waves reach Earth faster than others." and one amber first action, "Send radio waves and X-rays from Mars". In Order the aim is "Find out how the regions of the electromagnetic spectrum are arranged." and the first action is "Tune to a higher frequency".
- Accurate drawing (figure-accuracy): one scale per axis, every drawn length agrees with its value against the scale bar on screen, nothing physically impossible. Measure the rendered drawing before handing it back.
- House look: night sky, Bricolage Grotesque headings, Nunito Sans text (embedded), amber (#F2B84B) only for the next press.
- Answers: `postMessage` as in section 6, stable task ids, answers kept on the device when opened alone, `?teacher=1` shows model answers.
- Animation at 60 frames a second on a school iPad. Loops stop after three cycles when idle. Nothing is revealed on a timer.

## 9. The build prompt

Copy everything below the line, including Appendix A and Appendix B, into your builder (for example a chat with the /simforge and /labbench skills). When the file is finished, give it back and Claude tests it and puts it into the deck.

---

Build one offline single-file HTML simulation called `K223-T9-Sim-SpectrumExplorer.html` for Sec 4 G2 Science (Physics), K223 Topic 9 Electromagnetic Spectrum. It has two parts in one file, chosen by `?part=race` and `?part=order` (a start screen offers both when no part is given). Follow sections 2 to 8 of this brief exactly, including every value in section 5 and every question, answer and feedback line in section 6, word for word.

Race: Mars on the left with the Perseverance rover, Earth on the right with the Madrid Deep Space Network dish, a card "Planets not drawn to scale. Distance shortened on screen." and a computed scale bar. A bottom tray in labelled groups: Send (seven region buttons and a Sound pulse button, pick up to two, then the amber "Send from Mars"), Distance (Close 6.0 × 10¹⁰ m, 18 Feb 2021 2.05 × 10¹¹ m, Far 4.0 × 10¹¹ m), Time and reset (Pause, ×1, ×10, ×60 with the speed written on screen, Replay, Back to the starting set-up with Undo). Each electromagnetic pulse is a transverse wave packet that moves at exactly 3.0 × 10⁸ m/s on the scale bar, all packets at the same speed, with a card "Wave shapes are symbols. The real wavelength is in the readout." A Vibration view switch, labelled "Science view: a model", shows field arrows at 90° to the direction of travel. The sound pulse makes the rover's loudspeaker vibrate and never leaves Mars, with the line "The sound pulse cannot leave Mars. There are no particles in space to carry it." in the instruction line. Readouts at least 22 px: clock since sending in s and min:s, distance of each pulse, time taken on arrival. A Results tab table keeps every run: regions, distance, time, speed = distance ÷ time (always 3.0 × 10⁸ m/s).

Order: a spectrum strip on a log scale from 1.0 × 10⁵ Hz to 1.0 × 10²¹ Hz with the matching wavelengths, region names hidden until the student has tuned into each region, boundaries as in section 5 and the card "X-rays and gamma rays overlap. They are named by how they are produced." A large tuner (tap, drag, or − and + of one tenth of a decade) starting at 1.0 × 10⁷ Hz. A zoom window that draws the wave to scale with a scale bar that changes with the decade. Readouts of frequency, wavelength, speed (always 3.0 × 10⁸ m/s) and region. A Detectors group with photos and word states for the eye (400 to 700 nm), a phone camera (400 to 1000 nm), a radio (1 m and longer), a mobile phone (1 mm to 1 m), a blackened thermometer (large rise for infrared, small for visible light, labelled a model), bank note security ink (glows for 10 to 400 nm) and X-ray film (X-rays and gamma rays). An Energy bar switch labelled "Energy carried by the wave (a model). Higher frequency, more energy." Seven order cards placed by tap then tap on a seven-slot line, checked in words.

Put the questions of section 6 in one array `const Q=[...]` with fields `{id, part, type, stem, opts, ans, why, model}`, shown one at a time in the Questions tab beside the evidence, never covering it. The panel minimises to a chip ("Question 2 of 5") and returns as a draggable floating window. Report each answer with `postMessage({type:'lss-sim-answer', taskId, answer, correct})`. Keep answers and results on the device, through rotation, panel changes and part changes. With `?teacher=1`, show every model answer. After the questions in Order, add the "Light up every detector" challenge with stars. Add sound with a mute button, a full screen button, tap alternatives to every drag, and the house look (night sky, embedded Bricolage Grotesque and Nunito Sans, amber #F2B84B only for the next press).

Meet every rule in Appendix A and Appendix B below. They are part of this prompt. Measure every drawn length against its scale bar. Then test with touch at 1180 x 820, 1024 x 768 and 820 x 1180, and with a mouse at 1280 x 720 and 1277 x 633, in a real browser and once in WebKit: every question right and wrong, the panel minimised and restored, full screen on and off, every Undo, rotation keeping answers, the challenge finished, no script errors. Report what was tested, what was not, and answer the four review questions for each stage.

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

