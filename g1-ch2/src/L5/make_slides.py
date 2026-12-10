import sys; sys.path.insert(0, '/home/claude/g1c2'); import mk
n = 5
P = [mk.cover(n, 'c5-starter', 'The damaged service module of Apollo 13, photographed from space'),
 mk.starter(n, "Let's see what you remember from Chapter 1 :D", 'From Chapter 1', 'Power is the energy converted in one second. A higher power rating does not always mean more energy used.'),
 mk.story(n, 'How did one switch nearly lose Apollo 13?', [('apollo13', '__APOLLO13__', 'The damaged service module of Apollo 13, with one side panel blown off')], [
  ('Kennedy Space Center, March 1970', 'Before Apollo 13 launches, workers need to empty oxygen tank 2. They switch on the heaters inside the tank for about 8 hours.', 'The heaters are powered from a supply on the ground of 65&#160;V.', 'What was wrong with the switches?', 'apollo13'),
  ('Switches rated for 28 V', 'The small switches that protect the heaters were designed for the spacecraft’s own 28&#160;V supply. At 65&#160;V they weld shut, so the heaters never switch off.', 'Inside the tank, the temperature rises to about 540&#160;°C and the insulation on the wires is damaged. Nobody knows.', 'What happened in space?', 'apollo13'),
  ('13 April 1970, on the way to the Moon', 'Astronaut Jack Swigert switches on the fans that stir the oxygen tanks. The damaged wires spark, and oxygen tank 2 explodes.', '“Houston, we’ve had a problem.” The crew return safely to Earth four days later.', 'Your turn', 'apollo13'),
  ('Today’s question', 'The switches were rated for 28&#160;V but used at 65&#160;V. What happened to the current passing through them?', 'Tell your partner. Why does every appliance have a voltage rating?', None, 'apollo13')]),
 mk.staged(n, 'c5-label', 'st-label', 'Where are the ratings on the label?', 'Textbook p. 43 | outcome (k)'),
 mk.staged(n, 'c5-volt', 'st-volt', 'What does the voltage rating tell us?', 'Textbook p. 43 | outcome (k)'),
 mk.staged(n, 'c5-rate', 'st-rate', 'What does the power rating tell us?', 'Textbook p. 44 | outcome (k)'),
 mk.lab(n, 'c5-lab-ratings', 'What happens when you plug in the wrong appliance?', 'Workbook 2.4A | outcome (k)', 'The lab', 'Plug Meter Lab',
        'Plug appliances into a meter and read the voltage and the current. Find out what happens to a 110 V hair dryer on 230 V.', 'plugmeter', 'A plug-in power meter in a wall socket'),
 mk.staged(n, 'c5-piv', 'st-piv', 'How do we calculate electrical power?', 'Textbook pp. 45 to 46 | outcome (l)'),
 mk.lab(n, 'c5-lab-bench', 'Can you predict the power from the meters?', 'Workbook 2.4A | outcome (l)', 'The lab', 'Plug Meter Lab',
        'Set a 12 V supply, read the ammeter and the voltmeter, and key in the power before the meter shows it.', 'lamp', 'A glowing light bulb'),
 mk.staged(n, 'c5-calc1', 'st-calc1', 'What is the power of the lamp?', 'Textbook p. 45 | outcome (l)', mode='solve', pill='SOLVE', kind='practice'),
 mk.staged(n, 'c5-calc2', 'st-calc2', 'What is the current through the appliance?', 'Textbook p. 45 | outcome (l)', mode='solve', pill='SOLVE', kind='practice'),
 mk.staged(n, 'c5-calc3', 'st-calc3', 'How much energy does the fan convert?', 'Textbook p. 46 | outcome (l)', mode='solve', pill='SOLVE', kind='practice'),
 mk.exitq(n, ['c5-x1', 'c5-x2', 'c5-x3', 'c5-x4'], 'Outcomes (k) and (l)')]
mk.write('/home/claude/g1c2/L5/slides.html', P)
