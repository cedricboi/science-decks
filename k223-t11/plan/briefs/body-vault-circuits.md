# Game brief: Vault Circuits (K223 Topic 11, part 11.4)

Written 11 December 2026 to the lesson-gold-standard skill, section 10. This is the topic's winnable points game, where the science is the mechanic. Mr Cedric builds it himself from the build prompt in section 9, then gives the file back. Claude tests it to the rules in the appendices and puts it into Lesson 2 on the lab slide `c2-vault`. Until then the slide shows the lab card with "Coming soon".

## 1. Why it is needed

The formulas for effective resistance in series and in parallel, and R = V ÷ I for a whole circuit, are easy to recite and hard to use. In this game every lock of the bank vault opens only when exactly the right current flows through it. The student must work out the effective resistance the lock needs from the battery's p.d. and the target current, then build that resistance from a drawer of resistors, in series, in parallel or both. The lesson's story is a bank (Drexel, Morgan and Co. in 1882), so the game is set in its vault.

## 2. What students must learn from it

Syllabus outcomes (N(A) Science (Physics) 2023, Topic 11 D.C. Circuits), quoted:

- (f) "recall and apply the formulae for the effective resistance of a number of resistors in series and in parallel to new situations or to solve related problems"
- (g) "recall and apply the relevant relationships, including R = V / I and those for current, potential differences and resistors in series and in parallel circuits, in calculations involving a whole circuit"

Frames used in feedback: F7 (R = R₁ + R₂), F12 (1/R = 1/R₁ + 1/R₂, smaller than the smallest), F13 (adding a resistor in parallel decreases the effective resistance, so the current increases), and R = V ÷ I.

Misconceptions it must break: M6 (adding a resistor always increases the effective resistance) and M3 (a cell supplies the same current whatever is connected to it).

## 3. The idea in one line

You are the bank's electrician on the night of the grand opening: each lock on the vault door opens only at its exact current, and you have a drawer of resistors, a battery and three fuses.

## 4. What is on screen

Full screen, landscape first, the vault taking at least 60 % of the width, one collapsible side panel (Steps, Results, Questions) and a compact bottom tray (iPad rules 1 to 6).

- **The vault door.** A large round steel door with three locks for the level, each lock a small dial with a lamp. One lock is active at a time. Its card says, in words, the battery's p.d. and the current the lock needs ("Lock 2. Battery 6.0 V. This lock opens at 1.5 A.").
- **The board.** Two places in series in front of the active lock: place S (one or two resistors one after another) and place P (up to three resistors side by side, in parallel with each other). Either place may be left empty and joined by a plain wire. Tap a resistor in the drawer, then tap a place (or drag). The circuit diagram of the board is drawn live beside it in textbook symbols.
- **The drawer.** The resistors for the level, each drawn with its coloured bands and its value printed beside it, and a count of how many are left.
- **Try the lock.** "Try the lock" switches the battery on. Only then does the ammeter on the lock show the current, to 0.01 A. If the current equals the target (within 1 %), the lock turns with a clunk and goes green. If it is smaller, the lock stays shut and the line says "Not enough current. The lock stays shut." If it is more than the target, the lock's fuse blows with a pop, one fuse is lost and the line says "Too much current. The fuse has blown." The effective resistance is never shown on screen.
- **Score bar** (inside the visible screen, rule 21): points, fuses left (three), level, and locks opened.
- **Tray groups:** "Board" (Clear S, Clear P, each with Undo), "Try" (Try the lock), "Help" (Hint), "Time and reset" (Restart the level with Undo).
- **Results tab:** every try: the arrangement as a small diagram, the current, and open, shut or fuse blown.

## 5. The numbers

The lock and the wires have no resistance. The current is I = V ÷ R, where R is the effective resistance of place S and place P in series.

| Level | Battery | Lock | Current needed | Effective resistance needed (never shown) | Drawer for the level | One arrangement that works |
|---|---|---|---|---|---|---|
| 1 Series | 6.0 V | 1 | 0.50 A | 12 Ω | 2.0, 4.0, 6.0, 8.0, 12, 12 Ω | 4.0 and 8.0 in S, or 12 in S |
| 1 Series | 6.0 V | 2 | 0.25 A | 24 Ω | the same drawer, refilled | 12 and 12 in S |
| 1 Series | 6.0 V | 3 | 1.0 A | 6.0 Ω | the same drawer, refilled | 2.0 and 4.0 in S, or 6.0 in S |
| 2 Parallel | 6.0 V | 1 | 1.0 A | 6.0 Ω | 4.0, 4.0, 6.0, 8.0, 8.0, 12, 12 Ω, place S switched off | 12 and 12 in P |
| 2 Parallel | 6.0 V | 2 | 1.5 A | 4.0 Ω | the same drawer, refilled | 8.0 and 8.0 in P, or 6.0 and 12 in P |
| 2 Parallel | 6.0 V | 3 | 3.0 A | 2.0 Ω | the same drawer, refilled | 4.0 and 4.0 in P |
| 3 Both | 12 V | 1 | 2.0 A | 6.0 Ω | 2.0, 4.0, 4.0, 4.0, 6.0, 8.0, 12, 12 Ω, and the lock needs at least one resistor in P and one in S | 4.0 in S, 4.0 and 4.0 in P |
| 3 Both | 12 V | 2 | 1.0 A | 12 Ω | the same drawer, refilled | 6.0 in S, 12 and 12 in P |
| 3 Both | 12 V | 3 | 3.0 A | 4.0 Ω | the same drawer, refilled | 2.0 in S, 4.0 and 4.0 in P |

- The 1 % check is |I − target| ≤ 0.01 × target. A fuse blows only when I is more than the target by more than 1 %.
- No control starts at an answer: the board starts empty for every lock, and no resistor is placed for the student.
- Points: 100 for a lock opened on the first try, 60 on the second, 30 after that, and 20 more for using the fewest resistors that can open it. A level is passed when its three locks are open. Losing all three fuses restarts the level with fresh fuses and keeps the points already won.
- Win: when all nine locks are open, the vault door swings open with a short animation and the final score.
- Hint (costs 20 points, one per lock): asks a question about the step, never gives the value ("What effective resistance gives 1.5 A from 6.0 V?", "Is the effective resistance of resistors in parallel larger or smaller than the smallest resistance?").
- The change-the-answer test: if a lock's target current is changed in the code, nothing else on screen moves with it. Only the card's words change.

## 6. The questions

One at a time in the Questions tab, with the evidence still on screen (rules 18 and S21). Store them in one top-level array in the file, `const Q=[...]`, each item `{id, part, type:'mc'|'num'|'open'|'auto', stem, opts, ans, why, model}`. Report each answer with `postMessage({type:'lss-sim-answer', taskId, answer, correct})`. In `?teacher=1` show every model answer. The task ids must stay exactly as below.

| Task id | Type | Question | Answer, and feedback |
|---|---|---|---|
| vc-l1 | auto | Sent when level 1 is passed: "Level 1 passed in N tries, M fuses lost." | correct true. |
| vc-l2 | auto | Sent when level 2 is passed, in the same words. | correct true. |
| vc-l3 | auto | Sent when level 3 is passed, in the same words. | correct true. |
| vc-safe | mc | A lock needs a current of 1.5 A from a 6.0 V battery. Which arrangement opens it? A Two 8.0 Ω resistors in parallel. B Two 8.0 Ω resistors in series. C One 2.0 Ω resistor. D One 12 Ω resistor. | A (4.0 Ω). B: 16 Ω gives 0.375 A, so the lock stays shut. C: 2.0 Ω gives 3.0 A, so the fuse blows. D: 12 Ω gives 0.50 A. Correct: "Tell your partner how you knew." |
| vc-own | open | A student needs an effective resistance of 3.0 Ω but has only 6.0 Ω resistors. Describe how the student can connect the resistors. [2] | Model: Connect two 6.0 Ω resistors in parallel. 1/R = 1/6.0 + 1/6.0, so R = 3.0 Ω. |

vc-safe and vc-own are asked once the game is won (or from the Questions tab at any time). Wording follows the teacher's voice (VOICE.md).

## 7. What makes it fun

- The vault: a heavy round door, each lock turning with a clunk and a click, the door swinging open at the end with light spilling out. Gold coins drop into the score bar for each lock.
- The tension of the fuses: three small glass fuses in the score bar, each blowing with a pop and a puff of smoke when the current is too large.
- Stars for each level (three stars: no fuse lost and every lock on the first try).
- A "Night shift" mode after the game is won: random locks (targets that can be made from the drawer), against a 60-second clock, for a high score kept on the device.
- Sound on every action, with a mute button.

## 8. Rules it must meet

- Its own single HTML file, offline, no outside libraries or fonts loaded from the web. Name: `K223-T11-Game-VaultCircuits.html`.
- Full screen button. Fills the lab overlay when not full screen. Works on iPads at 1180 x 820 and 1024 x 768 landscape and 820 x 1180 portrait, and on the teacher's laptop at 1280 x 720 (full screen) and 1277 x 633 (Chrome window), by touch and by mouse.
- Every rule in Appendix A (iPad rules 1 to 37, rule 21 for games) and Appendix B (scaffolding rules S1 to S26 and the four review questions). The first screen shows the aim "Open every lock of the vault with exactly the right current." and one amber first action, "Start level 1". Level 1 starts with one worked lock in the Steps tab (the student watches 4.0 Ω and 8.0 Ω in series make 12 Ω and 0.50 A), then the support fades: level 2 has step names only, level 3 has none.
- The game is won only through the science. Nothing on screen is worked out from the answer, no control starts at an answer, and the resistor names give only their own values.
- Accurate drawing (figure-accuracy): the diagram always matches the board, and every current agrees with section 5.
- House look: night sky, Bricolage Grotesque headings, Nunito Sans text (embedded), amber (#F2B84B) only for the next press.
- Answers: `postMessage` as in section 6, stable task ids, answers kept on the device when opened alone, `?teacher=1` shows model answers and lets the teacher skip a level.
- The game must stop its animation loop when it is hidden or when its frame has zero size, because the deck unloads the game's frame when the student goes back to the slides.
- Animation at 60 frames a second on a school iPad. Loops stop after three cycles when idle. Nothing is revealed on a timer.

## 9. The build prompt

Copy everything below the line, including Appendix A and Appendix B, into your builder (for example a chat with the /simforge skill). When the file is finished, give it back and Claude tests it and puts it into the deck.

---

Build one offline single-file HTML game called `K223-T11-Game-VaultCircuits.html` for Sec 4 G2 Science (Physics), K223 Topic 11 D.C. Circuits. Follow sections 2 to 8 of this brief exactly, including every value in section 5 and every question, answer and feedback line in section 6, word for word.

The player opens the locks of a bank vault. Each lock needs an exact current from a battery (the card states the p.d. and the current in words). The player builds a resistance on a board with place S (up to two resistors in series) and place P (up to three resistors in parallel), in series with each other, from a drawer of resistors with printed values, by tap (or drag). The circuit diagram of the board is drawn live beside it. "Try the lock" switches on the battery and only then shows the current (I = V ÷ R from the board's effective resistance, which is never shown). Within 1 % of the target, the lock opens. Too small, it stays shut. Too large, a fuse blows (three fuses per level). Three levels of three locks: series only (6.0 V), parallel only (6.0 V), both (12 V, at least one resistor in each place), with the drawers and targets in section 5. Points, stars, a short worked example that fades, hints that ask questions and never give values, a winning vault-door animation, and a Night shift mode after the win.

Put the questions of section 6 in one array `const Q=[...]` with fields `{id, part, type, stem, opts, ans, why, model}`, shown in the Questions tab beside the evidence, never covering it. The panel minimises to a chip and returns as a draggable floating window. Report each answer, and each level passed, with `postMessage({type:'lss-sim-answer', taskId, answer, correct})`. Keep progress and answers on the device, through rotation and panel changes. With `?teacher=1`, show every model answer and a "Skip level" button. Sound with a mute button, a full screen button, tap alternatives to every drag, and the house look (night sky, embedded Bricolage Grotesque and Nunito Sans, amber #F2B84B only for the next press). Stop the animation loop when the page is hidden or the frame is 0 x 0.

Meet every rule in Appendix A and Appendix B below. They are part of this prompt. Then test with touch at 1180 x 820, 1024 x 768 and 820 x 1180, and with a mouse at 1280 x 720 and 1277 x 633, in a real browser and once in WebKit: every lock opened, a fuse blown on purpose, a level restarted after three fuses, the vault won, both questions right and wrong, the panel minimised and restored, full screen on and off, every Undo, rotation keeping progress, no script errors. Change one target current in the code and check that nothing else on screen moves with it. Report what was tested, what was not, and answer the four review questions for each stage.

