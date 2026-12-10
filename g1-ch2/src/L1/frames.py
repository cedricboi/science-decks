# G1 Chapter 2 Lesson 1 frames (run by frames_g1c2.py with its helpers)
# ---- Part 2.1a: current
part('sx-c1-p1', 'mode-investigate', 'Using a multimeter to measure current', '2.1a', 'What is current, and how do we measure it?')
realthing('sx-c1-hands1', 'c1-lab-current', 'Hands-on: workbook 2.1A', 'Measure the current passing through a real lamp with a multimeter.', 'lampbell',
          'A real circuit with electric cells, a lamp and meters connected by wires',
          'Connect the multimeter in series to the lamp. If the reading is negative, swap the probes.', pill='HANDS-ON')
keyidea('sx-c1-key1', 'sx-c1-hands1', '<b class="sx-new">Current</b> is the rate of flow of electrical charges in a closed circuit.',
        ['The unit of current is the ampere (A).',
         'An ammeter measures the current passing through an electrical component. The ammeter must be connected in series to the component.'])
video('sx-c1-vid1', 'sx-c1-key1', 'ix2Sgp2OAmA', 'Measuring current with a multimeter', 'UNSW eLearning, about 1 minute',
      'How was the multimeter connected to measure the current?',
      'If the multimeter were connected across the component instead, would it still measure the current passing through the component?')
preview('sx-c1-hw1', 'c1-comic-amps', 'hw-2.1A', 'Homework: 2.1A Measuring Current Using a Multimeter, pages 35 to 40.', 'Do every page from 35 to 40.',
        'Workbook activity 2.1A Measuring Current Using a Multimeter, pages 35 to 37')
# ---- Part 2.1b: voltage
part('sx-c1-p2', 'sx-c1-hw1', 'Using a multimeter to measure voltage', '2.1b', 'What is voltage, and how do we measure it?')
realthing('sx-c1-hands2', 'c1-lab-voltage', 'Hands-on: workbook 2.1B', 'Measure the voltage across a real bell with a multimeter.', 'voltmeter',
          'A voltmeter with a dial marked in volts',
          'Connect the multimeter in parallel to the bell, across its two ends.', pill='HANDS-ON')
keyidea('sx-c1-key2', 'sx-c1-hands2', '<b class="sx-new">Voltage</b> provides the energy needed for current to pass through a closed circuit.',
        ['The unit of voltage is the volt (V). Electric cells can provide the voltage.',
         'A voltmeter measures the voltage across an electrical component. The voltmeter must be connected in parallel to the component.'])
video('sx-c1-vid2', 'sx-c1-key2', 'R616c0zYJYQ', 'Voltmeters in circuits', 'CK Physics, about 4 minutes',
      'How was the voltmeter connected to the component it measured?',
      'If the voltmeter is connected across the cells instead, what will it measure?')
preview('sx-c1-hw2', 'c1-comic-volts', 'hw-2.1B', 'Homework: 2.1B Measuring Voltage Using a Multimeter, pages 41 to 46.', 'Do every page from 41 to 46.',
        'Workbook activity 2.1B Measuring Voltage Using a Multimeter, pages 41 to 43')
# ---- Part 2.1c: resistance (the pencil-line clash)
part('sx-c1-p3', 'sx-c1-hw2', 'Using a multimeter to measure resistance', '2.1c', 'What is resistance, and how do we measure it?')
clash_vote('sx-c1-vote', 'sx-c1-p3', 'A thick pencil line is drawn on paper. Electric cells and a lamp are connected to the two ends of the line. What happens to the lamp?',
           'It lights up', 'It stays off')
video('sx-c1-vid3', 'sx-c1-vote', 'nwfqwTo3K0g', 'Pencil dimmer switch', 'Science Buddies, about 4 minutes',
      'When the clip touched the pencil line, what happened to the lamp?',
      'If the clip is moved further along the pencil line, will the lamp be brighter or dimmer?')
realthing('sx-c1-hands3', 'c1-lab-resist', 'Hands-on: workbook 2.1C', 'Measure the resistance of real resistors with a multimeter.', 'resistor',
          'A fixed resistor with coloured bands',
          'Take the electric cells out first. Then touch the two probes to the two ends of the resistor.', pill='HANDS-ON')
keyidea('sx-c1-key3', 'sx-c1-hands3', '<b class="sx-new">Resistance</b> opposes current in a circuit. The higher the resistance in a circuit, the lower the current passing through it.',
        ['The unit of resistance is the ohm (Ω). A fixed resistor has a fixed resistance. A variable resistor has a resistance that can be adjusted.',
         'A multimeter measures the resistance of a component when no electric cell or other power source is connected to it.'])
clash_payoff('sx-c1-pay', 'sx-c1-key3', 'Why did the lamp get dimmer?', 'The higher the resistance, the higher the current.',
             'The higher the resistance, the lower the current passing through the lamp.', 'pencil', 'A pencil line drawn on paper')
preview('sx-c1-hw3', 'c1-comic-ohms', 'hw-2.1CD', 'Homework: 2.1C Measuring Resistance Using a Multimeter and 2.1D Developing Your Understanding, pages 47 to 54.',
        'Do every page from 47 to 54.', 'Workbook pages 47, 53 and 54')
sure('sx-c1-sure', 'c1-exit', 'I can measure current and voltage with a multimeter.', 'I can explain what resistance does to the current.')
ending('sx-c1-end', 'sx-c1-sure', 'eel', 'An electric eel swimming in an aquarium', 'Remember the electric eels?',
       'You measured current the way Catania did.')
