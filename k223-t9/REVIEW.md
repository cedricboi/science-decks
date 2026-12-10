# Independent review: K223 Topic 9, Lesson 1 and Lesson 2 (10 Dec 2026)

Decks: build/K223-T9-L1.html (27 slides) and build/K223-T9-L2.html (32 slides). Item 9 (simulations) skipped as agreed. Findings are ranked by seriousness within each deck. H = fix before teaching, M = should fix, L = polish.

How I checked: my own screenshots of every slide at 1024x768 and 1277x633 (12-up contact sheets, full-size where a sheet looked wrong), DOM measurements of the notes pages at 1024x768, 1180x820, 1277x633, 1280x720 and 820x1180, recomputation of every number in content.js, lesson_L*.py, notes and comics, voicecheck.js run by me, the lead's outputs in /tmp/ck, and two web checks for facts (Changi 2003, Perseverance).

Result lines read from /tmp/ck (lead's runs, not rerun by me):
- L1 checks.js 1024x768: `AT STANDARD`, script errors none.
- L1 play 1277x633: `BAR OK (56 states)` `PLAY-THROUGH OK`. 1280x720: `BAR OK (56 states)` `PLAY-THROUGH OK`.
- L1 play 1180x820: `BAR FAIL (4 of 56 states)` (finding L1-6).
- L1 play WebKit with touch: did not run. Playwright WebKit is not installed here (`/opt/pw-browsers/webkit-2359/pw_run.sh` missing). So the WebKit and touch check is UNDONE for both decks and must be run where WebKit exists.
- L1 storyfit, framefit (`FRAMES FIT (all sizes)`), comics (`LETTERING OK`), opens (`OPENS OK`), warp (`warp shown, on=true`), flicker (`FLICKER FREE`), present (`PRESENT OK`): all pass.
- voicecheck.js, run by me: L1 `VOICE OK`. L2 `VOICE OK, 3 to check by eye` (the three are in finding L2-12).
- No L2 checks or play-through output existed when I finished. Nothing is claimed for L2 beyond my own screenshots at 1024x768 and 1277x633, which show no card under the bar and no overlap.

---

## Lesson 1 (9.1 Properties)

### H (high)

**L1-1. e1-calc2, feedback after e1-c2d is false.** Line: "A radio wave from this station is about as long as a classroom is wide." The answer is 3.26 m (300 000 000 ÷ 92 000 000 = 3.2609). A classroom is about 7 to 9 m wide. A wrong fact in the teacher's voice, shown to every student who gets the answer right. Fix: "A radio wave from this station is about as long as a small car." (a small car is about 3.5 m).

**L1-2. Clashes: only one real commit, reveal, payoff chain.** The deck has one vote (sx-e1-vote2, remote and phone camera, then sx-e1-vid2, then sx-e1-pay2). Part 1's clash ("Why was the landing message late?") has a reveal-style video (sx-e1-vid1) and a payoff (sx-e1-pay1) but no commit. The only commit is the story's TALK prompt, which is not logged to the Hub. SKILL.md section 7 asks for two or more clashes with commit, reveal and payoff. Fix: add a This or that frame directly after the Part 1 slide (sx-e1-p1) and before e1-what. Question: "Light from the Sun and a radio message from Mars both cross empty space. Which arrives first?" Options "The light" and "They arrive together" with no sub-lines. Keep sx-e1-vid1 as the reveal. Alternatively turn the story's last TALK into a vote.

**L1-3. e1-notes, the real photo is a 62 x 93 px thumbnail at 1024x768 and 1180x820 (88 x 131 at 1277x633, 96 x 144 at 1280x720).** The drawing is 167 x 250. The section 6 rule is a real photo beside the numbered drawing. At this size the photo cannot be read, and the prism picture does not show anything on the drawing. Fix: give the photo at least 150 px width, or put it above the cards on a narrow screen. Choose a photo that shows a spectrum object (for example the phone camera and remote photo already used on sx-e1-pay2).

**L1-4. Question marks missing on every numeric and calculation question.** e1-st1, e1-c1d, e1-c1e, e1-c2d, e1-c2e, e1-c3d and e1-c3e show no marks. COMMON_MISTAKES 31. Fix: add [1] to the starter and [2] to each Calculate stem (formula and answer), or [3] where units are marked.

**L1-5. Correct-option position and length (SKILL.md section 8).** Correct answers sit at C in e1-w2, e1-w3, e1-c2a, e1-o2, e1-o3, e1-x1, e1-x3 and e1-x4 (8 of the 14 choice questions). In e1-x1 the correct option (62 characters) is the longest of the four. Fix: move the correct option to A or D in e1-w3, e1-o2, e1-x1 and e1-x4. Lengthen a distractor in e1-x1 (for example "Gamma rays arrive first, because they carry more energy than radio waves.").

**L1-6. 1180x820 (iPad landscape): BAR FAIL in 4 states.** From /tmp/ck/L1-play-1180x820.txt: `story beat 7 | sx-contents` and `sx-e1-vote2 after the vote`, `sx-e1-pay1 after Check`, `sx-e1-pay2 after Check`, each 6 px past the bar (sx-frame sx-f-live and sx-f-key sx-toc). Passes at 1024x768, 1277x633 and 1280x720. Fix: tighten the live-frame result area and the Contents list at heights between 800 and 840 px (the kit rule keyed to max-height:760px does not apply here). Rerun the play-through after the change.

### M (medium)

**L1-7. mode-investigate, the story answers its own question.** Beat 4 says "For 11 minutes 22 seconds, Perseverance was already sitting safely on Mars while the engineers were still receiving messages", and beat 2 already says the messages travel by radio waves across 205 million km. Beat 5 then asks "State why mission control heard Touchdown confirmed 11 minutes after the rover landed." The question is asked after the answer was given. Fix: move the "Today's question" beat to follow beat 3, and cut the 11 minutes 22 seconds line from beat 4 (keep the two clock times). The calculation e1-calc1 then reveals the 683 s.

**L1-8. mode-investigate, beat 1, "5.3 km/s".** NASA gave about 12,100 mph (about 19,500 km/h), which is 5.4 km/s. I could not open NASA's page (blocked), so this is from memory plus a search. Fix: check NASA's Perseverance landing press kit and use its number.

**L1-9. e1-w2 stem has no context and the picture does not match the cue.** Slide stem: "Which one does not give out electromagnetic waves?" with options "The navigation lights, The radar, The foghorn, The radio transmitter". The Hub version carries the ship, the slide version does not (SKILL.md section 8: every stem carries its own context). The cue says "A ship's foghorn." but the photo (Foghorns.jpg, alt text) is a foghorn on a lighthouse. Fix: use the Hub stem on the slide: "A ship uses navigation lights, radar, a radio transmitter and a foghorn. Which of these does not give out electromagnetic waves?" Change the cue to "A foghorn on a lighthouse." or pick a ship photo.

**L1-10. e1-w3 stem is not MOE phrasing.** "Which pair is transverse, then longitudinal?" Hub version is better. Fix: "Which row gives a transverse wave, then a longitudinal wave?" (the Hub text).

**L1-11. e1-exit, x2 repeats e1-o1.** Both give the spectrum in order with two regions covered and ask "Which row names P and Q?" (P and Q are infrared and ultraviolet here, ultraviolet and microwaves there). The exit ticket should be new contexts. Fix: replace x2 with a stem on wavelength order, for example "Which of these has a shorter wavelength than visible light? (microwaves, radio waves, ultraviolet radiation, infrared radiation)".

**L1-12. Exit ticket photos that do not match.** e1-x1 shows a radio telescope for "Gamma rays and radio waves leave a star at the same moment" (cue "A radio telescope."). It supports half of the question. e1-x2 shows a prism for a question about an ordered list. Fix: x1 use the solar flare image (flare.jpg, already in the deck) with cue "A solar flare seen in different wavelengths."

**L1-13. e1-x4 and the Calculate stems in MCQ.** "Calculate the time taken by a radio message from Mars to reach the Earth." is a command in a four-option question (SKILL.md: the stem of a choice question is a question). Fix: "What is the time taken by a radio message from Mars to reach the Earth?"

**L1-14. Video questions (pair rule, VOICE.md 8).** sx-e1-vid1 Q2 "If a radio wave and a gamma ray travel through space together, which one arrives first?" has no single answer (neither), so "which one" misleads. Fix: "If a radio wave and a gamma ray leave a star together, which one arrives first, or do they arrive together?" Six video IDs not verified by me (no internet allowed for this): 508ZsmsIlno, U6MnASsdWUg (L1), ohhE0aYGz28, RfOyBpCQ6Mc, o9BqrSAHbTc, sYav5Pfg0eI (L2). The lead must check each (oEmbed 200, playableInEmbed true, SG).

### L (low)

- **L1-15. sx-e1-pay1, mistaken sentence "Radio waves cross space in no time."** "in no time" is an idiom near the science (pattern 1). Fix: "Radio waves take no time to cross space."
- **L1-16. sx-contents shows one row (9.1).** A Contents with one entry looks empty. Either add a second part (the plan had 9.1 and 9.2) or accept. Part title "What are electromagnetic waves, and how are they arranged?" is also two questions in one (pattern 8, narrow). Fix: split into two parts, or ask "What do electromagnetic waves have in common?" for 9.1.
- **L1-17. e1-notes, IR card hint refers to a clip not in the lesson.** "Which region did the phone camera show at the front of the TV remote control?" The phone-camera clip is in sx-e1-vid2, so it is fine only if students watched it. Acceptable. Chips are 14.5 px at 1024x768 and 1180x820 (passes). At 820x1180 (iPad portrait) chips overflow the card by 12 to 93 px.
- **L1-18. e1-o3 energy.** "Which of the three carries the least energy?" is outside outcome (b) wording but is in the plan's syllabus table ("high-energy ionising radiation"). Keep, but the key idea (sx-e1-key2) should say it in the same words.
- **L1-19. e1-comic-louder punchline.** "Then send it louder." does not turn the plan on its owner, but it works as a joke. Keep.
- **L1-20. sx-e1-vote2 footer "Tell your partner why you chose it."** is a partner prompt on a vote. The skill says the footer is "Choose one." only. It is the kit frame, so leave unless the teacher objects.

---

## Lesson 2 (9.2 Applications and 9.3 Effects)

### H (high)

**L2-1. e2-notes, chips run out of their cards at 1024x768.** Measured: four "Gamma rays" chips end 38 px past the card edge (cards 1 and 2 overlap the photo, cards 3 and 4 run off the card). The photo is 62 x 93 px at 1024x768 and 1180x820, so it is a thumbnail (same as L1-3). At 820x1180 the chips overflow by 50 to 131 px. Passes at 1180x820, 1277x633 and 1280x720. Fix: shorten chips ("Microwaves" to "Micro-waves" is not good, so instead wrap the chips two per row below 1100 px, or make the chip row `flex-wrap:wrap`), and give the photo at least 150 px.

**L2-2. e2-sort, none of the 8 cards has a photo.** COMMON_MISTAKES 20 and SKILL.md section 8 (sorter cards that describe a situation carry a photo as their fourth item, 3:2, up to 170 px high). Fix: add a photo to each card. Suggested: mast.jpg (aerial), xray hand or xraymachine, a heater photo, cobalt, microwave, X-ray (dental), grill photo, lead shield.

**L2-3. Correct option is A in all five exit questions and in most slide questions, and often the longest.** e2-x1 to e2-x5: all A. e2-x1 (66 chars vs 42 to 52), e2-x2, e2-x4 and e2-x5 correct option is the longest. Slide questions: e2-st1 is B, and e2-u1, u2, u3, v1, v2, v3, v4, f1, f2 and f3 are all A. That is 15 of 16 choice questions with the correct option at A. Students will pick A. Fix: reorder so the correct option is at B, C and D about equally, and make one distractor the longest in each exit question.

**L2-4. L2 story photos are not Changi.** mode-investigate uses "Mattes" (the file is "VTBS luggage screening", Suvarnabhumi Airport, Bangkok). The cover, e2-uses1 cue photo and the ending use "Airport Thermographic Camera" by Etan Tal (an Israeli photographer, not known to be Changi). The story says "Changi Airport" and the ending says "Remember Changi Airport?". Fix: caption honestly ("An airport thermal camera, not at Changi") or find a Changi or DSTA photo. A teacher who knows Changi would notice the Bangkok layout.

**L2-5. Story's closing question is not narrow.** Beat "Today's question": "The camera used infrared radiation. How do we use the other regions of the spectrum, and when can they harm us?" That is the two-part whole-chapter question SKILL.md section 7 forbids. Fix: "State why a thermal camera can find a traveller with a fever in the dark." (one narrow question on the first big idea). Its TALK prompt "Name one machine that gives out electromagnetic waves." is recall outside the outcomes and can be cut.

### M (medium)

**L2-6. e2-uses1, NAME IT steps come before the lab (explore, then name).** e2-uses1 (radio, microwaves, infrared) is taught and questioned before e2-see-lab, and sx-e2-key1 (X-rays) comes before e2-uses2 (which first teaches X-rays). Order today: uses1, see-lab, key1 (X-rays), uses2 (visible, UV, X-rays, gamma), key2 (gamma). Fix: move e2-see-lab before e2-uses1, and move sx-e2-key1 after the X-ray step in e2-uses2. Add one key idea for radio, microwaves and infrared after uses1 (only gamma and X-rays have key ideas; the other five regions have none).

**L2-7. e2-st2, starter model answer gives away the 9.3 clash.** Model answer: "No. Microwaves heat the cells. X-rays carry more energy and can ionise and damage the cells." It uses "ionise" before it is named and states the Part 9.3 key idea. SKILL.md section 7: a clash is never given away in the starter. Fix: keep the question, change the model to "No. Microwaves and X-rays do not harm cells in the same way." and leave the mechanism to 9.3.

**L2-8. Pronouns with no antecedent in slide stems and options (VOICE pattern 3, MOE phrasing).** e2-u1 ("They pass through the bag." with the stem "Why can a gate read an RFID tag inside a closed bag?"), e2-u2 ("The food reflects them."), e2-u3 ("He gives out more infrared radiation."), e2-v3 ("Metal absorbs them." "Metal glows."), e2-v4 ("They melt the pack."), and the stems begin "Why ..." not the MOE "Which statement explains why ...". The Hub stems (lesson_L2.py) are better. Fix: use the Hub stems on the slides and name the wave in each option, for example e2-u1 "Radio waves pass through the bag." / "Radio waves are absorbed by the bag." / "Radio waves are reflected by the bag." / "Radio waves heat up the tag."; e2-v3 "Metal absorbs X-rays." / "Cloth absorbs X-rays." / "Cloth reflects X-rays." / "Metal gives out X-rays." ("Metal glows." is a joke option).

**L2-9. e2-x5 reuses the clash context.** Strawberries and gamma rays appear in vote1, vid1, pay1 and now the last exit question. The exit ticket should be new contexts (SKILL.md section 6, item 8). Fix: change to "Packs of sealed bandages are sterilised with gamma rays. Which statement explains why the bandages are safe to use?" with a new photo.

**L2-10. Exit photo mismatches.** e2-x3 shows a thermal image of a dog (thermdog) for "A rescue team ... find a person". e2-x1 shows the Co-60 pool for "bags of rice". e2-x2 shows an X-ray image of a hand for "A dentist leaves the room". Fix: x3 use the airportir or humanir photo (a person); x2 use xraymachine.

**L2-11. Video questions (VOICE 8, pair rule).** sx-e2-vid2 ("Name one use of microwaves from the video." then "Name one use of X-rays from the video.") and sx-e2-vid4 ("Which regions does the video say can cause cancer?" then "How does the video say microwaves can harm the body?") are two observations, and use "the video says". Fix for vid2 Q2: "Suggest why a doctor uses X-rays and not microwaves to look at a broken bone." Fix for vid4: remove "the video says" and ask "State the effect of microwaves on the cells of the body." then "Suggest why X-rays are more dangerous than microwaves."

**L2-12. Pronoun openers in key ideas (voicecheck V6, the three "check by eye" lines).** sx-e2-key1: "This is why X-rays are used in medical radiology to show broken bones." and "It is also why airport X-ray scanners show metal objects inside bags." sx-e2-key3: "They can damage or kill cells and may cause cancer." Fix: "X-rays are used in medical radiology to show broken bones because X-rays pass through soft materials and are absorbed by bone." "Airport X-ray scanners show metal objects inside bags because X-rays are absorbed by metal." "Ultraviolet radiation, X-rays and gamma rays can damage or kill cells and may cause cancer."

**L2-13. Changi facts to confirm.** Verified by me against the Mothership article: MOH approached DSTA on 3 April 2003, prototype trial 4 April, operational at Changi 11 April. "About one week later" fits. NOT verified: "70 000 people ... 58 sent to hospital by 6 May 2003" and "Changi was the first airport in the world to screen travellers this way". The article says "world's first infrared-based mass temperature screening system", which is not the same as the first airport. Fix: check the MOH and DSTA sources named in questions.md, or write "Singapore built the world's first infrared system to screen travellers for fever." (the safer claim).

**L2-14. e2-see-lab: the lab picture is the Bangkok baggage photo**, and the cue says nothing. Same photo issue as L2-4.

### L (low)

- **L2-15. sx-e2-pay2 photo.** Shows a back, but the clash (sx-e2-vote2) and the heading ("What did the camera see?") say "face". Fix: change the vote to "A man's back is filmed with an ultraviolet camera" or change the photo.
- **L2-16. e2-comic-rice.** The speaker says "The microwaves stay inside it" and the other says "The water absorbs them and heats up", which contradict each other for a beginner. "Enjoy your cold rice." does not turn the plan on its owner. Also, cold rice is itself a food-safety risk. Fix: end on "Fine. Then the rice is not radioactive. It is just hot." or similar. Check by the teacher.
- **L2-17. e2-f2 and e2-f3 distractors are weak** ("Stay in the sun until your skin turns red.", "Lead keeps the room warm."). They read as joke options (SKILL.md section 8). Fix: "Stay in the shade, but wear no sunscreen." and "Lead makes the X-rays brighter."
- **L2-18. Photo credits without an author.** rfid2: "Photo from Wikimedia Commons, CC BY-SA 4.0" (author is "Anonymous Agent"). alarm: "Photo from Wikimedia Commons, public domain". Fix: add names.
- **L2-19. e2-notes covers outcome (c) only.** No notes card on the harmful effects (outcome d). Fix: replace one card, or add a second notes page.
- **L2-20. Notes cards 1 and 2 give the answer in the "what" line** ("It also cooks food in an oven." for microwaves). Acceptable as a clue, but with chips this is a one-step recall.

---

## COMMON_MISTAKES.md walk-through (both decks)

1 pass at 1024x768, 1277x633 and 1280x720 (L1), fail at 1180x820 (L1-6). 2 pass. 3 pass (labels 17 px or more, table text 19 px; sorter bin subtitles 15 px). 4 pass. 5 pass. 6 pass (exit photos are readable, the credit changes). 7 pass. 8 mostly pass, see L2-7 and L1-7. 9 n/a (labs not built). 10 pass (every wrong option has feedback with right numbers: 686/683, 750 and the distractors all recomputed). 11 fail (L1-5, L2-3). 12 pass. 13 pass (written items exist per outcome). 14 pass ("ionising" is used before the sorter in the starter model, see L2-7). 15 pass; prior-knowledge labels present ("You learnt this in Topic 8", "You learnt this in Lesson 1."). 16 pass. 17 partial (L1-9, L2-10). 18 pass (no ChatGPT question photos). 19 pass (no brand logos in photos; the remote photo shows a small "NETFLIX" button, which is a logo, minor). 20 fail (L2-2). 21 to 23 pass: every number recomputed (205 000 000 ÷ 300 000 = 683.3 s; 150 000 000 ÷ 300 000 = 500 s; 300 000 000 ÷ 92 000 000 = 3.261 m; 300 000 000 ÷ 98 700 000 = 3.040 m; 300 000 000 ÷ 0.050 = 6.0 × 10⁹ Hz; 300 000 000 ÷ 0.125 = 2.4 × 10⁹ Hz; 225 000 000 ÷ 300 000 = 750 s; distractors 0.0013, 75 and 6.75 × 10¹³ all correct; remote 9.4 × 10⁻⁷ m is infrared; the spectrum strip order is correct). 24 to 26 not checked by me (video IDs, L1-14). 27 pass. 28 n/a. 29 pass. 30 pass. 31 fail (L1-4). 32 pass (warp on). 33 pass for the real photos beside diagrams. 34 coverage: syllabus outcomes (a) to (d) and sub-items (c)(i) to (vii) have slides. Optical fibres in telecommunications and "sunbeds" appear only as "tans skin"; add one line on telecommunications to the visible-light name line. No textbook or workbook available, so no check against them. 35 pass (every Part title is a question). 36 pass. 37 pass. 38 pass. 39 pass. 40 see L2-8, L2-12. 41 pass (all guided, keys typed in, no Worked example frame). 42 pass (labs are Coming soon cards, no sim inside). 43 pass. 44 pass (credits match: FuseSchool, AVH Astronomy, IAEA, LearnersCloud, Thomas Leveritt, Launchpad). 46 to 53 see wording findings; voicecheck results above. 54 pass at 1024x768. 69 n/a. 70 pass: the cover shows the photo, "Topic 9", the chapter name and Start only (the identity block is in the DOM but not visible). topicId matches (`k223-t9-l1`, `k223-t9-l2`). 77, 78 pass: notes page is from notes-cards, heading is a question, one instruction line; defects only in size and overflow (L1-3, L2-1). Homework pages are simple covers because no workbook was available, as allowed. Cover, starter, story, Contents, Parts, key ideas, payoffs, exit, How sure and ending are present in the right order in both decks.

---

## Scores (out of 10)

| | Science accuracy | Questioning | Wording | Layout | Pictures | Overall |
|---|---|---|---|---|---|---|
| L1 | 8 (one false line, one number to confirm) | 6.5 | 8 | 7.5 | 7.5 | 7 |
| L2 | 8.5 (Changi claims to confirm) | 6 | 7.5 | 7 | 6.5 | 7 |

## Verdict

- **L1: SHIP AFTER FIXES.** Fix L1-1 to L1-6 first (false classroom line, the missing second commit, notes photo size, marks, answer positions, the four 6 px bar failures at 1180x820), then L1-7 to L1-14.
- **L2: SHIP AFTER FIXES.** Fix L2-1 to L2-5 first (notes overflow, sorter photos, answer positions, non-Changi photos, the story's closing question), then L2-6 to L2-14.
- Both decks: run the play-through in WebKit with touch where WebKit is installed, and verify the six video IDs, before delivery.
