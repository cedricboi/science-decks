import sys; sys.path.insert(0, '/home/claude/g1c2'); import mk
n = 3
P = [mk.cover(n, 'c3-starter', 'An old engraving of an electrical experiment with a line of people'),
 mk.starter(n, "Let's see what you remember from Lesson 1 :D", 'From Lessons 1 and 2', 'An ammeter is connected in series. Current is not used up by a lamp.'),
 mk.story(n, 'Did the last monk feel a smaller shock?', [('nollet', '__NOLLET__', 'An old engraving of an early electrical experiment')], [
  ('Versailles, France, 1746', 'Abbé Jean-Antoine Nollet, a priest and scientist, wants to show King Louis XV how electricity travels.', 'He charges a Leyden jar, an early device that stores electric charge.', 'What did he do with the guards?', 'nollet'),
  ('180 royal guards', 'Nollet asks 180 royal guards to hold hands in one long line. He connects the two ends of the line to the jar.', 'All 180 guards jump at the same moment.', 'Could he make the line longer?', 'nollet'),
  ('A monastery in Paris', 'Next, about 200 monks stand in a line about 1.6&#160;km long. Each monk holds an iron wire joined to the next monk.', 'Nollet discharges the jar through the whole line.', 'What did the monks feel?', 'nollet'),
  ('The jump', 'Every monk jumps at the same moment. The first monk and the last monk feel the shock together.', 'Nollet decides that electricity travels very fast.', 'Your turn', 'nollet'),
  ('Today’s question', 'The monks formed a single path. Was the current through the last monk smaller than the current through the first monk?', 'Tell your partner. Is current used up along a single path?', None, 'nollet')]),
 mk.staged(n, 'c3-cur', 'st-cur', 'How does current pass through each circuit?', 'Textbook pp. 37 to 38 | outcomes (d) and (e)'),
 mk.lab(n, 'c3-lab-cur', 'Where does the current go in each circuit?', 'Workbook 2.3A | outcomes (d) and (e)', 'The lab', 'Two Paths Lab',
        'Build a series circuit and a parallel circuit with lamps P and Q. Move the ammeters to every point and compare the readings.', 'twolamps', 'Two small lamps lit in a circuit'),
 mk.staged(n, 'c3-calc1', 'st-calc1', 'What is the current through the power source?', 'Textbook p. 38 | outcome (e)', mode='solve', pill='SOLVE', kind='practice'),
 mk.staged(n, 'c3-volt', 'st-volt', 'How is voltage shared in each circuit?', 'Textbook pp. 39 to 40 | outcomes (f) and (g)'),
 mk.lab(n, 'c3-lab-volt', 'How bright is each lamp in each circuit?', 'Workbook 2.3B | outcomes (f) and (g)', 'The lab', 'Two Paths Lab',
        'Move the voltmeters across the lamps and the battery. Compare the brightness of the lamps in series and in parallel.', 'battery', 'A battery holder with two cells'),
 mk.staged(n, 'c3-calc2', 'st-calc2', 'What is the voltage across the second lamp?', 'Textbook p. 39 | outcome (f)', mode='solve', pill='SOLVE', kind='practice'),
 mk.exitq(n, ['c3-x1', 'c3-x2', 'c3-x3', 'c3-x4'], 'Outcomes (d) to (g)')]
mk.write('/home/claude/g1c2/L3/slides.html', P)
