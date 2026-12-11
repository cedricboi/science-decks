# Critic report: K326 Chapter 2 Kinematics, Lessons 1 to 4 (screenshots only, 1024 x 768)

## 1. Scores

| Slide type | Judged on | A | B | C | Overall |
|---|---|---|---|---|---|
| Cover | L1-L4 00 | 5 | 7 | 7 | 5 |
| Story beat | L1-L4 02 | 6 | 5 | 7 | 5 |
| Contents | L1-L4 03 | 6 | 7 | 6 | 6 |
| Part title | L1 04,12; L2 04,12; L3 04,14; L4 04,12 | 6 | 5 | 7 | 5 |
| Staged question (photo, graph, drawing) | L1 05,13; L2 05,14; L3 07,15; L4 05,15 | 5 | 5 | 6 | 5 |
| Lab slide (Coming soon) | L1 06,15; L2 06,16; L3 08,16; L4 10,16 | 4 | 6 | 4 | 4 |
| Guided calculation | L1 14; L2 09,15; L4 08,20 | 4 | 6 | 6 | 4 |
| Key idea | L1 07,16; L2 07,17; L3 09,17; L4 06,17 | 6 | 6 | 7 | 6 |
| Spot the mistake (-pay) | L3 10; L4 18 | 6 | 6 | 6 | 6 |
| This-or-that vote (-vote) | L3 05; L4 13 | 5 | 3 | 5 | 3 |
| Video | L1 08,17; L2 08,13; L3 06,11,18; L4 07,14,19 | 6 | 6 | 6 | 6 |
| Sorter | L1 10; L2 18; L3 19 | 5 | 6 | 6 | 5 |
| Notes cards | L1 20; L2 21; L3 22; L4 23 | 5 | 6 | 6 | 5 |
| Exit ticket | L1 21; L2 22; L3 23; L4 24 | 5 | 6 | 5 | 5 |
| How sure | L1 22; L2 23; L3 24; L4 25 | 6 | 6 | 6 | 6 |
| Ending | L1 23; L2 24; L3 25; L4 26 | 6 | 6 | 6 | 6 |

No slide type reaches 8. Video, How sure and Ending match the reference closely and carry no real faults (6).

## 2. First three changes per slide type under 8

**Cover (5)**
1. The one-word title "Kinematics" leaves the left column empty from y 280 to y 710 (L1-L4 00). Set the title block to sit at the vertical optical centre (title top near y 300, as in REF 00 where the title fills y 130-430), or raise the title size within the existing size scale so it spans about 40% of the height.
2. L1 00 and L4 00 photos are murky (grey-on-navy plane scan, near-black forest). Lighten the photo scrim to the REF 00 level on the right 60% so the subject reads; keep the dark gradient only behind the text column (left 45%).
3. Start button sits 30 px under the title on L1-L4 00 but 40 px in REF 00. Use the same 40 px gap.

**Story beat (5)**
1. Headline contrast fails over bright photo areas: L3 02 heading sits on the lit green field and track, L2 02 kicker runs across the rocket sled and the pale sky. Extend the bottom scrim up to y 280 at 80% opacity (REF 02 has dark rubble behind the text).
2. L2 02 kicker overlaps the sled's machinery. Pin the kicker, heading and body to one block bottom-aligned at y 560, so the block clears the busiest band of each photo.
3. Credit line on L3 02 carries two credits in one 12 px line to the right edge. Wrap it at 480 px, right-aligned, so it does not run under the "..." menu column.

**Part title (5)**
1. Compound words split across lines: "distance- / time" (L3 04), "speed- / time" (L3 14), "distance- / time" and "speed- / time" in key ideas (L3 09, L3 17, L4 06). Wrap each hyphenated compound in a `white-space: nowrap` span.
2. L4 04 runs to four heading lines (y 440-555). Widen the heading measure from about 560 px to 760 px on part titles so it sets in three lines, as in REF 04 and REF 11.
3. Big outline numeral and heading have a 50 px gap on L3 14 but 30 px on REF 04. Use one gap (32 px) on every part title.

**Staged question (5)**
1. The definition line is set bold white at the same weight as the question (L1 05 "Kinematics is...", L3 07, L4 05, L4 15, L2 14). In REF 06 and REF 14 the definition is regular weight, muted grey, with only the term bold. Apply that style so the question is the single focal point; L1 05 then reads as grey context, grey context, bold question.
2. Heading measure wraps at about 580 px (L1 05, L3 07, L4 05, L1 14), leaving the top right empty; REF headings run up to 930 px in one line. Set heading max-width to 930 px on these slides.
3. Graph cards are 380 px wide with 9-10 px tick and axis labels (L3 07, L3 15, L4 05, L4 15). Match REF 14's split (figure card about 470 px, question card about 510 px) and raise graph tick labels to at least 14 px and axis titles to 15 px. Also top-align the figure card with the question card (now 70-80 px lower, e.g. L1 05 photo top y 290 vs card y 253).

**Lab slide (4)**
1. The lab card is vertically centred against the photo (card top y 244, photo top y 203 on L1 06), and both end by y 540, leaving a 170 px dead band. Top-align card and photo, and give the photo frame 16:10 at 540 px wide so the pair fills to y 600.
2. "Coming soon" is a dashed lavender pill with button padding (all lab slides). It reads as tappable. Render it as plain muted text with a small clock icon, no border, so nothing on the slide looks pressable except Next.
3. The same speedometer photo appears on L1 13, L1 15, L3 16 and in L2 21's notes. On lab slides, use a dimmed frame of the lab's own layout (or a neutral lab placeholder card) so a lab slide never looks like a repeat of the question slide before it.

**Guided calculation (4)**
1. Right card stretches to the calculator height but its content ends early: L4 08 empty from y 410 to 645, L2 09 and L2 15 empty from y 850 down (thumb), L4 20 similar. Set the question card to `align-self: start` (height by content) or vertically centre its content, so the right column is not an empty box beside a full left one.
2. Readings tables wrap values badly: "8.0 s to / 20 s" (L4 08), "North, east, / south" (L1 14). Give the first column `white-space: nowrap` and let the value column take the remaining width.
3. The formula hint above the question (L4 08 "a = (v - u) ÷ t", L2 15) is 14 px grey and sits flush on the step dots. Add 8 px above it and set it in the definition style used in fix 1 of Staged question, so the step dots, hint and question are three clear rows.
Also: L2 14 asks a [2] calculation on a photo slide with no calculator; show the calculator panel there as on L2 09.

**Vote (3)**
1. L4 13: the fourth heading line "been pumped out. Which lands first?" is hidden behind the option cards (heading ends y 315, cards start y 305). Make the option row start below the heading's real bottom with a fixed 32 px gap (flow layout, not a fixed top).
2. On L3 05 and REF 12 the gap is only 20 px. Use 32 px on all votes.
3. Option text sits at the bottom of a 220 px card with an empty top half (L3 05, L4 13). Centre the option text vertically under the letter badge, or reduce card height to content plus 32 px padding, and move "Choose one." up into the gap so it sits 16 px under the cards.

**Sorter (5)**
1. L1 10 and L2 18 card is 820 px wide (x 102-922) while the bins span x 247-777 or x 110-914. Make card and bin grid share left and right edges (x 116-908, as REF 18 and L3 19).
2. L2 18 three-bin row: sub-labels wrap to two lines in "Speeding up" only, so bins differ in text block height. Give all bins equal height (`align-items: stretch`) and centre their content.
3. Placeholder photo plus 12 px credit line under the card pushes bins down 60 px vs REF 18. Keep the bins at the same y on every sorter (y 430), with the credit inside the card's bottom edge.

**Notes cards (5)**
1. Card 4 title wraps ("Part 4: the arrow with a / speed", L1 20; "Drawing 4: steps going / down", L2 21), so right column ends 10-20 px off the left column. Give paired cards equal heights per row.
2. The thumbnail photo collides with the drawing (L1 20 placeholder clipped at x 425; L2 21 speedometer touches the drawing edge). Keep a 16 px gap as in REF 20 (photo x 404-466, drawing from x 480).
3. L2 21 drawing 1 shows an empty rounded rectangle with no label; it reads as a missing answer box. Give it a fill or label so it is visibly part of the drawing.

**Exit ticket (5)**
1. A third control, "Revise this lesson" with a nested "Revise" button and a green underline, sits between Previous and Next question on question 1 before any answer (L1 21, L2 22, L3 23, L4 24). REF 21 has only Previous and Next. Show it only after marking, on its own row.
2. The green underline adds a fifth colour to the palette. Use the existing lavender border instead.
3. Photo column is centred vertically (L1 21 photo top y 280 vs card top y 202). Top-align it with the question card.

**Contents (6)**
1. L4 03: "Do heavier / objects fall faster?" breaks after two words. Let 2.8 set on the full measure.
2. The row highlight covers only the text (x 500-770, L4 03); in REF 03 it spans the full row (x 360-972). Match the REF highlight width.
3. Keep row heights equal (L4 03 row 1 is three lines, row 2 two); centre the numerals on each row.

**Key idea (6)**
1. Supporting cards differ in height (L3 09: 147 px vs 117 px). Stretch both to the taller.
2. Hyphen split "distance- / time" (L3 09), "speed- / time" (L3 17, L4 06): nowrap the compound.
3. L2 17 headline runs five lines (y 200-430). Widen the headline measure to 760 px so it sets in four.

**Spot the mistake, Video, How sure, Ending (6):** match the reference. Small items: L4 18 photo card bottom (y 1500 thumb) sits 40 px above the text input bottom; align bottoms. L1 23 ending photo is too dark to read as a plane; lighten the upper scrim.

## 3. Single worst slide

**L4 13-sx-m4-vote.** The question itself is unreadable: its last line ("been pumped out. Which lands first?") is half covered by the two option cards, so a student cannot see what is being asked, and it is the one slide where the asking is the whole job. It is a layout overflow (fixed card position under a four-line heading), fixed by letting the cards flow below the heading with a 32 px gap.

## 4. Where Chapter 2 differs from the reference

- Staged question: definition line bold white (Ch2) vs regular muted grey with bold term (REF 06, 14). Heading wraps at about 580 px (Ch2) vs full width (REF). Figure card narrower (380 px vs about 470 px).
- Lab slide: card vertically centred against a photo, with "Coming soon" pill; REF 05 and REF 17 top-align the card and show a lab screenshot with a solid amber-free open button.
- Exit ticket: extra "Revise this lesson" bar with green underline (not in REF 21).
- Sorter: card and bins do not share edges on L1 10 and L2 18 (REF 18 shares edges).
- Contents: highlight behind text only (L4 03) vs full row (REF 03).
- Vote: L4 13 heading overflow; REF 12 never overflows.
- Part title and key idea: hyphenated compounds split at line ends; REF has none.
- Cover: one-word title leaves most of the frame empty; REF 00 title fills the left column.
