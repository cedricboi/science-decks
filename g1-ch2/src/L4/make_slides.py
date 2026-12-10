import sys; sys.path.insert(0, '/home/claude/g1c2'); import mk
n = 4
P = [mk.cover(n, 'c4-starter', 'An old illustration of Edison’s power station on Pearl Street, New York'),
 mk.starter(n, "Let's see what you remember from Lesson 3 :D", 'From Lesson 3', 'The voltage is the same across the branches of a parallel circuit.'),
 mk.story(n, 'How did Edison light up New York?', [('pearlstreet', '__PEARL__', 'An old illustration of the dynamos inside the Pearl Street power station'), ('edison', '__EDISON__', 'Thomas Edison')], [
  ('New York, 4 September 1882, 3 pm', 'Thomas Edison waits in the office of the banker J. P. Morgan. His new power station on Pearl Street is about to start.', 'Before this, homes and offices were lit with gas lamps.', 'What happened at 3 pm?', 'pearlstreet'),
  ('The switch-on', 'The Pearl Street station is switched on. About 400 electric lamps light up in the offices and homes of 82 customers.', 'J. P. Morgan’s office is one of the first places lit.', 'How were the lamps connected?', 'edison'),
  ('One lamp, one switch', 'Edison connected every lamp on its own branch, with its own switch. Each customer could switch a lamp on or off without affecting anyone else.', 'He also added fuses to protect the wires.', 'Your turn', 'edison'),
  ('Today’s question', 'Each lamp worked on its own. Which type of circuit did Edison use?', 'Tell your partner. What would happen to every lamp if one lamp broke in a series circuit?', None, 'edison')]),
 mk.staged(n, 'c4-eff', 'st-eff', 'What happens to the effective resistance?', 'Textbook p. 41 | outcomes (h) and (i)'),
 mk.lab(n, 'c4-lab-eff', 'What does each new resistor do?', 'SLS 2.3C | outcomes (h) and (i)', 'The lab', 'Two Paths Lab',
        'Measure one, two and three identical resistors in series and in parallel. Then add the battery and watch the current.', 'resistor', 'A fixed resistor with coloured bands'),
 mk.staged(n, 'c4-home', 'st-home', 'Why are appliances at home connected in parallel?', 'Textbook p. 42 | outcome (j)'),
 mk.lab(n, 'c4-lab-flat', 'Can you wire a whole flat?', 'SLS 2.3D | outcome (j)', 'The game', 'Wire the Flat',
        'Wire every appliance in the flat. Survive a faulty refrigerator, then plan the morning rush without blowing the fuse.', 'kitchen', 'A home kitchen with a kettle and a rice cooker'),
 mk.exitq(n, ['c4-x1', 'c4-x2', 'c4-x3', 'c4-x4'], 'Outcomes (h) to (j)')]
mk.write('/home/claude/g1c2/L4/slides.html', P)
