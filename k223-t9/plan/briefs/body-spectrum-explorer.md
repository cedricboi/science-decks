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
