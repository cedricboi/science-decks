import sys; sys.path.insert(0, '/home/claude/k2'); import mk
n = 4
P = [mk.cover(n, 'm4-starter', 'The Hauptallee, a long straight avenue lined with trees in the Prater park, Vienna'),
 mk.starter(n, "Let's see what you remember from Lesson 3 :D", 'From Lesson 3', 'A straight line sloping upwards on a speed-time graph means a uniform acceleration.'),
 mk.story(n, 'Can a person run 42 km at one steady speed?', [('prater', '__PRATER__', 'The Hauptallee in the Prater park, Vienna'), ('stopwatch', '__STOPWATCH__', 'A digital stopwatch')], [
  ('Prater park, Vienna, 12 October 2019', 'Eliud Kipchoge sets off to run 42.195&#160;km.', 'He is trying to run a marathon in under two hours. No one has ever done it.', 'How did he keep his pace?', 'prater'),
  ('The laser', 'A car in front of him drives at a steady speed.', 'It shines green laser lines onto the road, to show where the runners should be.', 'Who ran with him?', 'prater'),
  ('The pacemakers', '41 pacemakers take turns to run in front of him.', 'They run each kilometre in about 2 minutes 50 seconds, kilometre after kilometre.', 'How did he finish?', 'stopwatch'),
  ('The finish', 'He finishes in 1 hour 59 minutes 40 seconds.', 'His average speed is about 5.88&#160;m/s, which is about 21.2&#160;km/h. The time is not an official world record, because of the pacing car and the pacemakers.', 'Your turn', 'stopwatch'),
  ('Today’s question', 'How do we find the distance from a speed-time graph?', 'Tell your partner. His speed hardly changed. What would his speed-time graph look like?', None, 'prater')]),
 mk.staged(n, 'm4-area', 'st-area', 'How do we find the distance travelled from a speed-time graph?', 'Notes 2.2, paragraphs 36 to 37 | outcome (h)'),
 mk.staged(n, 'm4-calc1', 'st-calc1', 'How far does the car travel?', 'Notes 2.2, Examples 17 and 18 | outcome (h)', mode='solve', pill='SOLVE', kind='practice'),
 mk.lab(n, 'm4-lab-stop', 'Can you stop the car on the line?', 'Notes 2.2, paragraphs 36 to 38 | outcome (h)', 'The game', 'Stop on the Line',
        'Drive a car towards a stop line and choose when to brake. The area under your speed-time graph decides where the car stops. Stop closest to the line to score.', 'trafficlight', 'A red traffic light at a road junction'),
 mk.staged(n, 'm4-ff', 'st-ff', 'Do heavier objects fall faster?', 'Notes 2.3, paragraphs 40 to 42 | outcome (i)'),
 mk.lab(n, 'm4-lab-drop', 'Do a hammer and a feather fall together?', 'Notes 2.3, paragraphs 40 to 42 | outcome (i)', 'The lab', 'Drop Lab',
        'Drop a hammer and a feather in air, in a vacuum and on the Moon. Watch the speed-time graph of each one and read off its acceleration.', 'feather', 'A single feather'),
 mk.staged(n, 'm4-calc2', 'st-calc2', 'How high is the cliff?', 'Notes 2.3, Examples 20 and 21 | outcomes (h) and (i)', mode='solve', pill='SOLVE', kind='practice'),
 mk.exitq(n, ['m4-x1', 'm4-x2', 'm4-x3', 'm4-x4'], 'Outcomes (h) and (i)')]
mk.write('/home/claude/k2/L4/slides.html', P)
