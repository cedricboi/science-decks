# Critic report: K326 Chapter 1 lesson decks, polish pass

Judged only from screenshots at 1024 x 768 (polish/sheets, polish/after, polish/steps) against the Heat deck (sheets/H).
Every score started at 4. None of these slide types reaches 8.

## 1. Scores

| Slide type | Slides judged | A | B | C | Overall |
|---|---|---|---|---|---|
| Cover | L1 00, L2 00, L4 00, L5 00 | 5 | 6 | 7 | 5 |
| Story beats | L1 02, L4 02, L5 02 | 5 | 5 | 6 | 5 |
| Contents | L1 03, L2 03, L3 03 | 6 | 7 | 7 | 6 |
| Part title | L1 04, L3 04, L3 14, L4 09 | 6 | 7 | 7 | 6 |
| Staged question | L1 05, L1 10, L1 39, L4 06, L5 06, L5 07, L3 15, steps/* | 5 | 6 | 5 | 5 |
| Lab slide | L1 18, L4 14, L5 05, L3 05 | 6 | 6 | 6 | 6 |
| Guided calculation | L1 23, L1 46, L4 17 | 6 | 7 | 6 | 6 |
| Key idea | L1 12, L1 44, L5 08 | 6 | 7 | 7 | 6 |
| Spot the mistake | L1 20, L1 33, L5 16, L4 18 | 6 | 7 | 6 | 6 |
| This-or-that vote | L1 16, L1 29, L5 12, L4 12 | 5 | 5 | 6 | 5 |
| Video | L1 13, L5 13, L4 13 | 6 | 7 | 6 | 6 |
| Sorter | L1 09, L1 11, L1 35, L3 10, L5 18 | 5 | 6 | 6 | 5 |
| Notes cards | L1 49, L4 22, L5 20 | 6 | 7 | 6 | 6 |
| Exit ticket | L1 50, L2 24, L4 23, L5 21 | 5 | 6 | 5 | 5 |
| How sure | L1 51, L5 22 | 6 | 7 | 7 | 6 |
| Ending | L1 52, L4 25, L5 23 | 6 | 7 | 7 | 6 |

## 2. First three changes for every type under 8

**Cover**
1. The 4-line title (y 125 to 430) sits on busy photo detail. In L4 00 the lane ropes run through "Measurement" and the Start button, and in L1 00 the plane's tail sits under the button. Crop or position the photo so its subject sits in the right 45% and below y 450, as the Concorde does in Heat 00. Deepen the left scrim to about 85% black over x 0 to 620.
2. Raise the title max-width from about 520 px to 880 px, so the chapter name sets in 3 lines instead of 4 and the empty right half shrinks (L1, L2, L4, L5 00).
3. Keep 32 px between the title's last baseline and the Start button. It is about 24 px now, while Heat has 32 px.
**Story beats**
1. L4 02: the kicker "BEIJING, 16 AUGUST 2008" at y 273 sits on the bright window glass and almost cannot be read. Start the scrim at y 220, not y 300, or move the text block down so the kicker sits below y 330, as in Heat 02 (kicker at y 382).
2. L1 02 and L4 02: the 4-line headline (56 px) covers the photo's subject, the plane and the pool. Put the subject in the top 40% of the frame and limit the headline block to y 330 to 560, so the photo carries the story the way Concorde does in Heat 02.
3. Add a soft 0 to 60% dark gradient behind the 18 px subline in L1 02. It runs across a light runway at y 515 to 550, and its contrast drops below about 4.5:1.
**Contents**
1. With only 2 rows (L2 03, L3 03, L4 03, L5 03), the list fills y 270 to 440 and leaves 280 px empty below. Give each row 112 px and scale the number to 56 px, so the block fills about 50% of the slide height.
2. Line the "Contents" baseline up with the first row's question baseline. They are 60 px apart now (L2 03: 365 against 306).
3. Add a closing rule under the last row, so a 2-row list reads as a finished table and not a cut-off one.
**Part title**
1. The heading max-width is about 560 px, so L3 04 sets in 4 lines with "precision of" on its own line. Widen it to 760 px to get 2 or 3 lines with a balanced wrap (text-wrap: balance).
2. The kicker reads "CHAPTER 1" on every part title. Heat 05 uses the sub-topic's textbook question as the kicker. Match that hierarchy, or drop the kicker, so the slide has one focal point.
3. Centre the number-plus-heading group vertically. In L3 04 it runs from y 130 to 590, so it sits 40 px low compared with Heat 05.
**Staged question with a photo or drawing**
1. The photos run off the left edge at x 0 to 2 (L4 06, L5 06, steps L1-phys-right, L5-range-wrong), while the heading starts at x 34. Inset every photo to the 34 px content edge with the same 16 px radius as the figure cards, as in Heat 19 and 20.
2. A number gets split from its unit at a line end: "2 / kg" (L5 07), "32 / °C" (L5-range-wrong), "384 / Mm" (L2 24). Put a non-breaking space between every value and its unit across the decks.
3. The card re-centres vertically between steps. In L4 react its top moves from y 202 (step 1) to y 283 (step 2), and in L3-dp-wrong it grows to y 690, leaving 24 px above the nav. Pin the card top at y 202 and let it grow downward only. Line up the figure card's top with it, as in L3 15 (figure 328 against card 200).
Also: the table figure cards in L5 07, L3 15 and L3 16 use 9 px caps headers and 13 px cells and leave the lower 45% of the card empty. Use the 17 px table style of L1 10 and Heat 17, and size the card to its content.
**Lab slide**
1. Headings wrap to two lines with an orphan word or an early break: "Earth?" in L1 18, and in L5 05 the wrap at 735 px leaves 230 px empty. Use one heading max-width (940 px) with balanced wrapping, so labs line up with the other slide types.
2. "The opening screen of the lab" caption (L1 18, L4 14, L5 05) is not in Heat 14. It adds a fifth text item under the screenshot, and its full stop is inconsistent (L1 has one, L5 does not). Remove it, or set it at the 11 px credit size inside the screenshot frame.
3. The "Tap to open" pill (x 60 to 185) covers the sim's own bottom-left controls in every lab shot. Anchor it to the screenshot's centre-bottom over a 40% dark band, so it does not read as part of the sim's interface.
**Guided calculation**
1. In L4 17 the right card is stretched to the figure's height, so about 170 px is empty below Check. Let the card size to its content and line up its top only, as Heat 17 does.
2. In L1 46 the amber "Hint" link sits beside the amber Check, which makes two amber things in one step. Show Hint in the 70% white link style used for "Back a step".
3. Operators break across lines differently: "÷" ends line 1 of option 2 but starts line 2 of option 4 (L1 46). Keep each operator with its following term, so all four options wrap in the same pattern.
**Key idea**
1. The two note cards are equal height, while their content is not: L1 44 card 1 has 2 lines and card 2 has 6, which leaves about 120 px empty in card 1. Size cards to their content and line them up at the top, or stack them full width when one is three or more times longer.
2. The group spans x 42 to 880 and leaves a 140 px empty strip on the right. Widen it to the 34 to 990 content box used on the question slides.
3. Put 32 px between the statement and the cards. It is 24 px in L1 44 and 40 px in Heat 15.
**Spot the mistake**
1. The answer box is 78 px tall for a one-sentence answer, so on iPad the keyboard covers the Check button. Make it 112 px tall and put Check flush right under it.
2. The disabled Check (opacity about 30%) is a ghost that looks like a missing element. Keep it at 50% with its outline, so students see where the next press will be.
3. L5 16: the drawing's cream panel and the cream "student wrote" card are the same value and size. Darken the drawing's floor band or add a 1 px border, so the two read as separate objects.
**This-or-that vote (clash)**
1. Three-line questions push into the choice cards. In L1 29 and L5 12 the descenders end at y 276 and the card glow starts at y 280. Widen the heading max-width from 620 px to 940 px, so the question sets in 2 lines, and keep at least 32 px above the cards.
2. L1 16 option B wraps to 3 lines, and its first line (y 357) touches the "B" badge (bottom y 352). Bottom-align the labels with the same 24 px inset and move the badge to the top-left with 16 px clearance. Let the card grow taller and do not shrink the label.
3. Heat 12's prompt line says what happens next ("You will watch it happen next."). In the K326 versions, "Choose one." floats 40 px under the cards. Line it up with the cards' left inner edge (x 70), not the slide edge (x 42).
**Video**
1. The question column starts 50 px below the video card's top (L1 13: 290 against 242), so the two halves do not share an edge. Line up "WHILE YOU WATCH" with the card's top edge.
2. The card is 570 px wide and the questions column is 320 px, with lines of 26 to 30 characters that wrap to 3 lines. Change the split to 52 / 48 so each question sets in 2 lines.
3. The play button and title sit centred with 80 px empty above and below. Add the video's real thumbnail at 40% opacity behind it, so the card says "video" in less than one second.
**Sorter**
1. Four bins fall into a 3 + 1 grid with one bin on its own (L3 10, L5 18). Use a 2 x 2 grid of 390 px bins, or one row of 4 at 196 px.
2. The card and the bin row do not share edges. The card spans x 192 to 832 (640 px) while the bins span x 110 to 914 (L3 10, L5 18) or x 246 to 778 (L1 09, L1 11). Give the card and the bin row the same width, as Heat 29 does (card 102 to 922, bins 110 to 914).
3. In L1 09 the "Not a physical quantity" label wraps to 2 lines and the other does not, so the two bins look different. Set a min-height of 96 px on all bins and centre their content vertically.
**Notes cards**
1. L4 22: the photo is a stopwatch, which is not the object the drawing shows (a pendulum), and the drawing's "3" marker sits beside a floating moon disc. Pair the drawing with a real pendulum photo and number the parts on the drawing, as Heat 49 does with the flask.
2. L4 22 card 3's title wraps ("Moon" on its own line), so the right column ends 32 px lower than the left. Let the left and right columns share row heights (CSS grid rows).
3. The "Tap what happens" chip overlaps the top border of card 3 by 5 px (L4 22, L1 49). Move it 8 px clear above the card, or put it inside the card header.
**Exit ticket**
1. The photo caption pill wraps to 2 lines in a 170 px column: "A / stopwatch." (L4 23), "The full / Moon." (L2 24), "An / ammeter." (L5 21). Widen the photo column to 200 px or let the pill run under the photo full width, so it always sets in 1 line, as Heat 52 does.
2. In L2 to L5 the nav buttons sit together on the right, while in Heat 52 Previous is left and Next is right. In L1 50 a third green-underlined "Revise this lesson / Revise" control sits between them. Use one layout across all five decks and move Revise out of the question nav row.
3. The two-column options in L2 24 and L4 23 hold 3 to 6 characters in a 345 px pill. Keep 2 columns but lower the pill height to the Heat 52 rhythm (64 px) and centre the group, so the eye goes to the question and not to empty space.
**How sure**
1. This slide matches Heat. To win an award, fill the 220 px empty below the two rows by lining up "Tap one for each sentence." directly under the last card (16 px gap) and centring the block vertically.
2. Make the three choice pills 120 px wide (they are 108 px), so their tap targets line up with the 24 px grid.
3. Show the chosen state with a filled tint per choice (Not yet, Almost, Got it), so the teacher can read the class view from across the room.
**Ending**
1. L5 23: the wreckage photo is evenly busy and has no focal point above the line. Crop it to one recognisable part (the reactor hall) in the top 40% of the frame.
2. Keep the 64 px headline in the same 4-line block, but use one max-width (620 px) across L1 52, L4 25 and L5 23 so the endings match.
3. Fade the credit line to 60% and line it up with the content's left edge, as on the story-beat slide, so it does not pull the eye to the bottom-right corner.

## 3. Single worst slide

L4 02-mode-investigate. The kicker cannot be read against the bright windows, and the 4-line headline sits over lane ropes and starting blocks, so no part of the frame is calm. The photo also shows an empty indoor pool, which does not match "Beijing, 16 August 2008". It is the first story beat of the lesson and fails both the readability lens and the three-second test.

## 4. Where K326 differs from Heat

- Sorter cards have no photo in L1 09, L1 11, L2 08, L3 10, L4 20 and L5 18. Heat 29 pairs every card with a photo, and only L1 35 does that here.
- Staged-question photos bleed off the left edge (L4 06, L5 06, steps). Heat photos sit inside the content edge.
- The figure-card tables in L3 15, L3 16 and L5 07 use a small caps style (9 px headers, 13 px cells). Heat 17 and L1 10 use 17 px cells.
- Lab slides add "The opening screen of the lab" under the screenshot. Heat 14 has no caption there.
- The exit-ticket nav is right-aligned in L2 to L5, and L1 adds a green "Revise this lesson" row. Heat 52 has Previous left and Next right, and no Revise row.
- The video slide has no "Talk about both with your partner after the video." line, and its heading differs from Heat 13. Both are wording, so they are flagged here only.
- The part-title kicker is "CHAPTER 1". In Heat 05 it is the sub-topic's textbook question.
- The vote prompt is "Choose one." In Heat 12 the prompt also says what comes next.
- L1 46 has an amber Hint link next to Check. Heat calculation steps have no second amber element.
