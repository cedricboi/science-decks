import sys; sys.path.insert(0, '/home/claude/k2'); import mk
n = 2
P = [mk.cover(n, 'm2-starter', 'The Sonic Wind No. 1 rocket sled on display'),
 mk.starter(n, "Let's see what you remember from Lesson 1 :D", 'From Lesson 1', 'A change in direction is a change in velocity.'),
 mk.story(n, 'How fast can a person stop and survive?', [('sonicwind', '__SONICWIND__', 'The Sonic Wind No. 1 rocket sled on display'), ('seatbelt', '__SEATBELT__', 'A car seat belt and its buckle')], [
  ('Holloman Air Force Base, New Mexico, 10 December 1954', 'Doctor John Paul Stapp straps into a rocket sled.', 'The sled is called Sonic Wind No. 1. Nine rockets sit behind his seat. Stapp, an Air Force doctor, is testing how much a pilot’s body can take.', 'What happens next?', 'sonicwind'),
  ('Five seconds', 'The rockets fire. The sled reaches 1017&#160;km/h.', 'It takes about 5 seconds to reach 1017&#160;km/h (632 miles per hour), faster than a bullet from a pistol.', 'How does it stop?', 'sonicwind'),
  ('The end of the track', 'The sled stops in 1.4 seconds.', 'Scoops under the sled dip into a trough of water at the end of the track and brake it.', 'Did he survive?', 'sonicwind'),
  ('After the run', 'Stapp survives, bruised and briefly blind.', 'He has broken ribs and two broken wrists, but no lasting injury. His tests led to safer harnesses for pilots, and he argued for seat belts in every car.', 'Your turn', 'seatbelt'),
  ('Today’s question', 'How do we measure how quickly velocity changes?', 'Tell your partner. Which took less time, speeding up or stopping?', None, 'sonicwind')]),
 mk.staged(n, 'm2-acc', 'st-acc', 'What does an acceleration of 5 m/s² actually mean?', 'Notes 2.1, paragraphs 15 to 19 and 27 to 28 | outcomes (c) and (d)'),
 mk.lab(n, 'm2-lab-accel', 'How does the velocity change every second?', 'Notes 2.1, paragraphs 15 to 19 | outcome (c)', 'The lab', 'Motion Track',
        'Press the accelerator and watch the speedometer and the velocity ladder, second by second. Change the acceleration and see how fast the velocity grows.', 'dragster', 'A drag racing car at the start line'),
 mk.staged(n, 'm2-calc1', 'st-calc1', 'How do we calculate an acceleration?', 'Notes 2.1, Examples 8 and 9 | outcome (c)', mode='solve', pill='SOLVE', kind='practice'),
 mk.staged(n, 'm2-neg', 'st-neg', 'What does a negative acceleration mean?', 'Notes 2.1, paragraphs 23 to 28 | outcomes (c) and (d)'),
 mk.staged(n, 'm2-calc2', 'st-calc2', 'How do we find a velocity from an acceleration?', 'Notes 2.1, Examples 10 and 12 | outcome (c)', mode='solve', pill='SOLVE', kind='practice'),
 mk.lab(n, 'm2-lab-brake', 'Can you stop the car at the traffic light?', 'Notes 2.1, paragraphs 23 to 26 | outcome (c)', 'The lab', 'Motion Track',
        'Drive the car towards a traffic light and brake. Read its deceleration, then change how hard you brake and compare the stopping times.', 'trafficlight', 'A red traffic light at a road junction'),
 mk.sorter(n, 'm2-sort', 'm2-sort-app', 'Speeding up, slowing down or constant velocity?', 'Notes 2.1, paragraphs 13 and 26 | outcome (d)'),
 mk.exitq(n, ['m2-x1', 'm2-x2', 'm2-x3', 'm2-x4'], 'Outcomes (c) and (d)')]
mk.write('/home/claude/k2/L2/slides.html', P)
