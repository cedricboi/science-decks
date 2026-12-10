# Game brief: Wire Workshop (K223 Topic 10, part 10.4)

Written 11 December 2026 to the lesson-gold-standard skill, section 10. This is the topic's winnable points game, where the science is the mechanic. Mr Cedric builds it himself from the build prompt in section 9, then gives the file back. Claude tests it to the rules in the appendices and puts it into Lesson 2 on the lab slide `c2-workshop`. Until then the slide shows the game card with "Coming soon".

## 1. Why it is needed

R = V ÷ I and the proportionality of resistance to length and cross-sectional area are easy to recite and hard to use. In this game every order is a job that only works if the student works out the resistance the job needs, then cuts the right length from the right reel. Level 1 needs R = V ÷ I and the length rule. Level 2 fixes the length, so the student must choose the cross-sectional area. Level 3 gives the charge and the time instead of the current, so the student must use Q = It first. A wire that is too short lets too much current flow and blows one of the three spare fuses, which brings in the syllabus misconception that a battery supplies the same current whatever the circuit.

## 2. What students must learn from it

Syllabus outcomes (N(A) Science (Physics) 2023, Topic 10), quoted:

- (e) "recall and apply the relationship charge = current × time to new situations or to solve related problems" (level 3)
- (h) "state that resistance = p.d. / current"
- (i) "apply the relationship R = V / I to new situations or to solve related problems"
- (j) "recall and apply the relationship of the proportionality between resistance and the length and cross-sectional area of a wire to new situations or to solve related problems"

Frames used in feedback: F5 (Q = It), F11 (R = V ÷ I), F12 (length and cross-sectional area).

Misconceptions it must break: M6 (a battery supplies the same current whatever the circuit), M8 (a longer or thinner wire lets current through more easily).

## 3. The idea in one line

You run the Wire Workshop: orders come in for heaters, hotplates and chargers, and you cut and fit the one piece of wire that gives each job exactly the current it needs.

## 4. What is on screen

Full screen, landscape first, the workshop taking at least 60 % of the width, one collapsible side panel (Steps, Results, Questions) and a compact bottom tray (iPad rules 1 to 6).

- **The order board.** One order at a time as a large card with a real photo (Wikimedia Commons, credited) and the order in words: what it is, the supply p.d., and either the current it needs (levels 1 and 2) or the charge and time (level 3). In level 2 the order also fixes the length ("The element must be 1.0 m long."). The next two orders show as small face-down cards.
- **The reels.** Level 1: one reel of nichrome wire labelled "4.0 Ω per metre". Level 2: three reels of the same nichrome, labelled "8.0 Ω per metre (thin)", "4.0 Ω per metre (twice the cross-sectional area)", "2.0 Ω per metre (four times the cross-sectional area)", drawn with thicknesses in the ratio 1 : 1.41 : 2 and the card "Thicknesses enlarged 20 times." Level 3: one reel labelled "2.0 Ω per metre". The reels show resistance per metre only, never the answer.
- **The cutting bench.** A ruler from 0 m to 3.00 m. Tap a reel to choose it, then tap a point on the ruler (labelled points every 0.05 m appear when a reel is chosen, rule 12) or use − and + of 0.05 m. The cut length is shown at 22 px or more. The cut starts at a random length that is never the answer to any order in the level.
- **Fit and switch on.** "Fit the wire" puts the piece into the appliance. "Switch on" (the amber next press) runs the appliance. Only then do the meters show the current, to 0.01 A, and the result appears in words:
  - within 2 % of the needed current: "Job done." The appliance works (the heater glows, the charger's bar fills), and points are scored.
  - more than 25 % above the needed current: the fuse blows with a pop and a puff of smoke, one of the three spare fuses is used, and the line says "Too much current. A shorter or thicker wire has a smaller resistance, so the current is larger."
  - anything else: "Not yet. The current is 1.6 A. Work out the resistance the job needs, then the length." No fuse is lost.
- **Score:** 300 points for a job done on the first switch-on, 200 on the second, 100 on the third. Three spare fuses for the whole game. The level is passed with all three orders done. The game is won when all three levels are passed with at least one fuse left. A fourth blown fuse ends the game with "Out of fuses. Try again from this level."
- **Tray groups:** "Reel" (the reels of the level), "Cut" (− 0.05 m, + 0.05 m), "Job" (Fit the wire, Switch on), "Help" (Show the formula card: R = V ÷ I, Q = It, and "resistance is proportional to length and inversely proportional to cross-sectional area"), "Time and reset" (Pause, Back to the start of this level, with Undo).
- **Results tab:** each switch-on is kept: order, reel, length, current, result.

## 5. The numbers

Level 1 (12 V supply, reel 4.0 Ω per metre):

| Order | Needs | Resistance | Length to cut |
|---|---|---|---|
| Room heater | 2.0 A | 6.0 Ω | 1.50 m |
| Hotplate | 3.0 A | 4.0 Ω | 1.00 m |
| Toaster element | 1.5 A | 8.0 Ω | 2.00 m |

Level 2 (12 V supply, every element must be 1.0 m long, reels 8.0, 4.0 and 2.0 Ω per metre):

| Order | Needs | Resistance | Reel to choose |
|---|---|---|---|
| Kettle element | 3.0 A | 4.0 Ω | 4.0 Ω per metre (twice the area) |
| Grill element | 6.0 A | 2.0 Ω | 2.0 Ω per metre (four times the area) |
| Hand warmer | 1.5 A | 8.0 Ω | 8.0 Ω per metre (thin) |

Level 3 (6.0 V supply, reel 2.0 Ω per metre):

| Order | Needs | Current (Q ÷ t) | Resistance | Length to cut |
|---|---|---|---|---|
| Charge a battery pack | 600 C in 5.0 minutes | 2.0 A | 3.0 Ω | 1.50 m |
| Charge a torch | 90 C in 30 s | 3.0 A | 2.0 Ω | 1.00 m |
| Charge a radio | 240 C in 4.0 minutes | 1.0 A | 6.0 Ω | 3.00 m |

The fuse of each order blows at more than 1.25 times the current it needs. The current shown is always I = V ÷ (resistance per metre × length).

## 6. The questions

One at a time in the Questions tab, after each level and at the end, never covering the evidence. Store them in one top-level array `const Q=[...]`, each item `{id, part, type:'mc'|'num'|'open', stem, opts, ans, why, model}`. Report each answer with `postMessage({type:'lss-sim-answer', taskId, answer, correct})`. The level ids are sent automatically when a level is passed, with the answer "Level 1 passed, 800 points" and correct true. In `?teacher=1` show every model answer.

| Task id | Type | Question | Answer, and feedback |
|---|---|---|---|
| ww-l1 | auto | Pass level 1 | Sent when level 1 is passed. |
| ww-l2 | auto | Pass level 2 | Sent when level 2 is passed. |
| ww-l3 | auto | Pass level 3 | Sent when level 3 is passed. |
| ww-safe | mc | A piece of wire that is too short is fitted into a heater, and the fuse blows. Which statement explains this? A The shorter wire has a smaller resistance, so the current is larger. B The shorter wire has a larger resistance, so the current is larger. C The supply gives the same current to every wire, so the wire was not the cause. D The shorter wire stores more charge, so the current is larger. | A. B: a shorter wire has a smaller resistance, not a larger one. C: the current depends on the resistance of the circuit. D: a wire does not store charge. |
| ww-own | open | A heater must take a current of 3.0 A from a 12 V supply. It is made from wire of resistance 2.0 Ω per metre. Calculate the length of wire needed. [2] | Model: R = V ÷ I = 12 ÷ 3.0 = 4.0 Ω. Length = 4.0 ÷ 2.0 = 2.0 m. Check within 1 %. 0.5: you divided 2.0 by 4.0. 6.0: you multiplied the current by the resistance per metre. |

## 7. What makes it fun

- Real orders with photos, a satisfying glow or charge bar when a job is done, a pop and a puff of smoke when a fuse blows, a points counter that climbs, three fuses as lives, and a "Workshop of the month" medal for winning with all three fuses left.
- Sound and motion on every action, with a mute button.
- Nothing on screen is worked out from the answer. The reels show only resistance per metre, the cut starts at a random length that is never an answer, and the current is shown only after Switch on. Check: change an order's needed current and confirm that nothing on screen moves with it except the order card.

## 8. Rules it must meet

- Its own single HTML file, offline, no outside libraries or fonts loaded from the web. Name: `K223-T10-Game-WireWorkshop.html`. Starts at a title screen with "Start level 1"; levels unlock in order and are kept on the device.
- Full screen button. Fills the lab overlay when not full screen. Works on iPads at 1180 x 820 and 1024 x 768 landscape and 820 x 1180 portrait, and on the teacher's laptop at 1280 x 720 (full screen) and 1277 x 633 (Chrome window), by touch and by mouse.
- Every rule in Appendix A (iPad rules 1 to 37, rule 21 for games) and Appendix B (scaffolding rules S1 to S26 and the four review questions). The first screen shows the aim "Cut the wire that gives each job exactly the current it needs." and one amber first action, "Take the first order".
- Accurate drawing (figure-accuracy): the cut length agrees with the ruler, thicknesses in the stated ratio, every meter agrees with section 5. Measure before handing it back.
- House look: night sky, Bricolage Grotesque headings, Nunito Sans text (embedded), amber (#F2B84B) only for the next press.
- Answers: `postMessage` as in section 6, stable task ids, answers kept on the device when opened alone, `?teacher=1` shows model answers and the length for each order.
- The game must stop its animation loop when it is hidden or when its frame has zero size, because the deck unloads the game's frame when the student goes back to the slides.

## 9. The build prompt

Copy everything below the line, including Appendix A and Appendix B, into your builder (for example a chat with the /simforge skill). When the file is finished, give it back and Claude tests it and puts it into the deck.

---

Build one offline single-file HTML game called `K223-T10-Game-WireWorkshop.html` for Sec 4 G2 Science (Physics), K223 Topic 10 Electric Charge and Current of Electricity. Follow sections 2 to 8 of this brief exactly, including every number in section 5 and every question, answer and feedback line in section 6, word for word.

The player runs a wire workshop. Each order (a real photo, credited, and words) gives the supply p.d. and the current it needs (levels 1 and 2), or the charge and the time (level 3). In level 2 the length is fixed at 1.0 m. The player chooses a reel (resistance per metre only on its label), cuts a length on a 0 to 3.00 m ruler (tap a labelled point every 0.05 m, or − and +; the cut starts at a random length that is never an answer), fits the wire and presses the amber "Switch on". Only then is the current shown, to 0.01 A, with the result in words: within 2 % is "Job done." and scores 300, 200 or 100 points on the first, second or third switch-on; more than 1.25 times the needed current blows one of three spare fuses with a pop; anything else says "Not yet." with the current. Three levels of three orders as in section 5. The game is won with all three levels passed and at least one fuse left, with a medal for all three fuses left.

Put the questions of section 6 in one array `const Q=[...]` with fields `{id, part, type, stem, opts, ans, why, model}`, shown in the Questions tab after the levels, never covering the evidence. The panel minimises to a chip and returns as a draggable floating window. Send `postMessage({type:'lss-sim-answer', taskId:'ww-l1', answer:'Level 1 passed, 800 points', correct:true})` when each level is passed, and the same message for each question answered. Keep the score, the fuses, the unlocked levels and the answers on the device, through rotation and panel changes. With `?teacher=1`, show every model answer and the length for each order. Add sound with a mute button, a full screen button, tap alternatives to every drag, and the house look (night sky, embedded Bricolage Grotesque and Nunito Sans, amber #F2B84B only for the next press). Stop the animation loop when the page is hidden or the frame is 0 x 0.

Meet every rule in Appendix A and Appendix B below. They are part of this prompt. Then test with touch at 1180 x 820, 1024 x 768 and 820 x 1180, and with a mouse at 1280 x 720 and 1277 x 633, in a real browser and once in WebKit: every order done right first time, a fuse blown on purpose, a game lost and restarted, every question right and wrong, the panel minimised and restored, full screen on and off, rotation keeping the score, no script errors. Report what was tested, what was not, and answer the four review questions for each stage.
