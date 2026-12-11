import sys; sys.path.insert(0, '/home/claude/k2'); import mk
n = 1
P = [mk.cover(n, 'm1-starter', 'A Curtiss Robin, the kind of small plane Douglas Corrigan flew in 1938'),
 mk.starter(n, "Let's see what you already know :D", 'From Chapter 1', 'A vector quantity has both magnitude and direction.'),
 mk.story(n, 'How did a pilot end up in the wrong country?', [('robin', '__ROBIN__', 'A Curtiss Robin, a small plane from 1929'), ('compass', '__COMPASS__', 'A magnetic compass in the cockpit of a small plane')], [
  ('Floyd Bennett Field, New York, 17 July 1938', 'Douglas Corrigan takes off, heading west for California.', 'It is 5.15 in the morning. His old Curtiss Robin plane has no radio. He had been refused permission to fly across the Atlantic Ocean.', 'Where did he fly?', 'robin'),
  ('In the clouds', 'He flies through cloud for 28 hours and 13 minutes.', 'He steers with his compass. He carries two chocolate bars, some fig bars and a map of the United States.', 'Where did he land?', 'compass'),
  ('Baldonnel Aerodrome, near Dublin, 18 July 1938', 'He lands in Ireland, east of New York.', 'Ireland is more than 5000&#160;km from New York. "I must have flown the wrong way," he tells the airport staff. He says he followed the wrong end of his compass needle.', 'How fast was he flying?', 'compass'),
  ('The same speed, the wrong direction', 'Pointed east, his speed took him to Ireland.', 'His plane flew at a little over 160&#160;km/h. Newspapers called him "Wrong Way" Corrigan.', 'Your turn', 'robin'),
  ('Today’s question', 'What is the difference between speed and velocity?', 'Tell your partner. What did Corrigan’s flight need besides a speed?', None, 'robin')]),
 mk.staged(n, 'm1-dist', 'st-dist', 'What is the difference between distance and displacement?', 'Notes 2.1, paragraphs 1 to 10 | Chapter 1 outcome (f)'),
 mk.lab(n, 'm1-lab-walk', 'Can you walk a long way and end up nowhere?', 'Notes 2.1, paragraphs 6 to 10', 'The lab', 'Walk the Line',
        'Walk a runner along a straight road with taps. Watch the distance counter and the displacement arrow, then try to make the displacement zero.', 'track400', 'A running track with its lanes'),
 mk.sorter(n, 'm1-sort', 'm1-sort-app', 'Distance or displacement?', 'Notes 2.1, paragraph 6'),
 mk.staged(n, 'm1-speed', 'st-speed', 'What is the difference between speed and velocity?', 'Notes 2.1, paragraphs 11 to 14 | outcomes (a) and (b)'),
 mk.staged(n, 'm1-calc', 'st-calc', 'How do we calculate average speed and average velocity?', 'Notes 2.1, Example 6 | outcome (b)', mode='solve', pill='SOLVE', kind='practice'),
 mk.lab(n, 'm1-lab-velo', 'Can two runners have the same speed but different velocities?', 'Notes 2.1, paragraphs 11 to 13 | outcome (a)', 'The lab', 'Walk the Line',
        'Send two runners along the road at the same speed in opposite directions. Read each velocity, with its sign, and watch what happens when one runner turns round.', 'speedometer', 'The speedometer of a car'),
 mk.exitq(n, ['m1-x1', 'm1-x2', 'm1-x3', 'm1-x4'], 'Outcomes (a) and (b)')]
mk.write('/home/claude/k2/L1/slides.html', P)
