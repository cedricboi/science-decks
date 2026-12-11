import sys; sys.path.insert(0, '/home/claude/k2'); import mk
n = 3
P = [mk.cover(n, 'm3-starter', 'The Olympiastadion in Berlin at night, during the 2009 World Championships'),
 mk.starter(n, "Let's see what you remember from Lesson 1 :D", 'From Lesson 1', 'Average speed = total distance ÷ total time.'),
 mk.story(n, 'Where was the fastest man on Earth fastest?', [('olympia', '__OLYMPIA__', 'The Olympiastadion in Berlin at night'), ('stopwatch', '__STOPWATCH__', 'A digital stopwatch')], [
  ('Olympiastadion, Berlin, 16 August 2009', 'Usain Bolt lines up for the 100&#160;m final.', 'It is the final of the World Championships. Tyson Gay of the United States is also in the race.', 'How did he start?', 'olympia'),
  ('The first 20 metres', 'After 20&#160;m, Bolt has run for 2.89&#160;s.', 'He reacts to the gun in 0.146&#160;s. Several runners are still close to him.', 'What happened next?', 'stopwatch'),
  ('Faster and faster', 'Each 20&#160;m takes him less time than the last.', 'From 20&#160;m to 40&#160;m takes 1.75&#160;s. From 40&#160;m to 60&#160;m takes 1.67&#160;s. From 60&#160;m to 80&#160;m takes only 1.61&#160;s.', 'How did he finish?', 'stopwatch'),
  ('The finish', 'He crosses the line in 9.58&#160;s, a world record.', 'Between 60&#160;m and 80&#160;m, his average speed is about 12.4&#160;m/s. The record still stands today.', 'Your turn', 'olympia'),
  ('Today’s question', 'What can a graph of distance against time tell us?', 'Tell your partner. Where on his graph would the line be the steepest?', None, 'olympia')]),
 mk.staged(n, 'm3-dt', 'st-dt', 'What does the gradient of a distance-time graph tell us?', 'Notes 2.2, paragraphs 29 to 30 | outcomes (e) and (f)'),
 mk.lab(n, 'm3-lab-dt', 'Can you make the graph you want?', 'Notes 2.2, paragraphs 29, 30 and 34 | outcomes (e) and (f)', 'The lab', 'Motion Track',
        'Drive the car and watch its distance-time graph draw itself. Then plot Bolt’s times on the graph by tapping, and find where his line is the steepest.', 'motionsensor', 'A motion sensor used in school science'),
 mk.staged(n, 'm3-st', 'st-st', 'What does the shape of a speed-time graph tell us?', 'Notes 2.2, paragraphs 31 to 35 | outcomes (e) and (g)'),
 mk.lab(n, 'm3-lab-st', 'Can you drive the speed-time graph?', 'Notes 2.2, paragraphs 31 to 33 | outcomes (e) and (g)', 'The lab', 'Motion Track',
        'Drive the car with the accelerator and the brake, and watch its speed-time graph and its distance-time graph side by side. Match the shapes on the target cards.', 'speedometer', 'The speedometer of a car'),
 mk.sorter(n, 'm3-sort', 'm3-sort-app', 'Which speed-time graph matches this motion?', 'Notes 2.2, paragraph 32 | outcome (g)'),
 mk.exitq(n, ['m3-x1', 'm3-x2', 'm3-x3', 'm3-x4'], 'Outcomes (e) to (g)')]
mk.write('/home/claude/k2/L3/slides.html', P)
