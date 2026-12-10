"""G1 Chapter 2 Lesson 1: How are current, voltage and resistance measured? Settings, Hub tasks and slide order for build_g1c2.py."""
TOPIC = 'g1c2-l1'
TITLE = 'Chapter 2 · Electricity · Lesson 1 · How are current, voltage and resistance measured?'
FILE = 'G1-Ch2-L1.html'
START, EXIT = 'c1-starter', 'c1-exit'
REPL = {'__EELHORSES__': 'eelhorses', '__EEL__': 'eel', '__AMMETER__': 'ammeter'}
def text(PH):
    cr = []
    for k in ('eelhorses', 'eel', 'ammeter'):
        if PH[k]['credit'] not in cr: cr.append(PH[k]['credit'])
    return {'__COVERCREDIT__': PH['eel']['credit'], '__STORYCREDIT__': '. '.join(c.rstrip('.') for c in cr)}
LABPH = ['multimeter', 'voltmeter', 'rheostat']
QUIZ = ['c1-x1', 'c1-x2', 'c1-x3', 'c1-x4']
SEG = [['mode-investigate', 'Did electric eels really attack horses?', 'spiral'],
       ['sx-c1-p1', 'What is current, and how do we measure it?', 'barred'],
       ['sx-c1-p2', 'What is voltage, and how do we measure it?', 'ring'],
       ['sx-c1-p3', 'What is resistance, and how do we measure it?', 'nebula'],
       ['c1-notes', 'What have you learnt today?', 'elliptical']]

def _drawing():
    """The notes page drawing: a lamp circuit with an ammeter, a voltmeter across a resistor and two cells, numbered 1 to 4. No values, so drawn here."""
    S = '#15151B'
    def w(p): return '<path d="M%s" stroke="%s" stroke-width="3" fill="none" stroke-linejoin="round"/>' % ('L'.join('%d %d' % q for q in p), S)
    def badge(x, y, n): return '<circle cx="%d" cy="%d" r="15" fill="#12163A"/><text x="%d" y="%d" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="800" font-size="19" fill="#fff">%d</text>' % (x, y, x, y + 7, n)
    def circ(x, y, ch): return '<circle cx="%d" cy="%d" r="16" fill="#fff" stroke="%s" stroke-width="3"/><text x="%d" y="%d" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="800" font-size="19" fill="%s">%s</text>' % (x, y, S, x, y + 7, S, ch)
    b = '<rect x="0" y="0" width="300" height="330" rx="18" fill="#FBF6EA"/>'
    b += w([(40, 60), (120, 60)]) + w([(150, 60), (260, 60), (260, 150)]) + w([(260, 182), (260, 250), (180, 250)]) + w([(140, 250), (40, 250), (40, 60)])
    b += '<path d="M120 42V78" stroke="%s" stroke-width="3"/><path d="M128 51V69" stroke="%s" stroke-width="6"/><path d="M142 42V78" stroke="%s" stroke-width="3"/><path d="M150 51V69" stroke="%s" stroke-width="6"/>' % (S, S, S, S)
    b += circ(260, 166, '?') + '<rect x="140" y="242" width="40" height="16" fill="#fff" stroke="%s" stroke-width="3"/>' % S
    b += '<circle cx="120" cy="250" r="5" fill="%s"/><circle cx="200" cy="250" r="5" fill="%s"/>' % (S, S) + w([(120, 250), (120, 300), (144, 300)]) + w([(176, 300), (200, 300), (200, 250)]) + circ(160, 300, '?')
    b += badge(226, 166, 1) + badge(160, 222, 4) + badge(88, 300, 2) + badge(135, 25, 3)
    return ('<svg class="nc-cut" viewBox="0 0 300 330" role="img" aria-label="A circuit with two cells (3), a resistor (4), meter 1 in the loop and meter 2 across the resistor. The two meters are shown as circles with a question mark.">%s</svg>' % b)

NOTES = {
 'id': 'c1-notes', 'module': 'Chapter 2 · Lesson 1', 'source': 'Textbook pp. 24 to 30 | outcomes (a) and (c)', 'obj': 'LOc',
 'heading': 'What does each part of this circuit do?',
 'ask': 'Tap the word that completes each card.',
 'cue': 'Tap one word on each card',
 'chips': ['Ammeter', 'Voltmeter', 'Voltage', 'Resistance'],
 'photo': 'multimeter', 'photo_alt': 'A digital multimeter with its knob, display and ports',
 'credit': '', 'drawing': _drawing(),
 'cards': [
  {'id': 'c1-n-am', 'title': 'Meter 1', 'what': 'It is in series to the resistor.', 'ans': ['Ammeter'],
   'question': 'Name the instrument that is connected in series to a resistor to measure the current passing through it.',
   'good': 'Correct. An ammeter measures the current passing through a component and is connected in series to it.',
   'hint': 'Not yet. Which instrument measures current, and how is it connected?',
   'model': 'An ammeter is connected in series to the resistor to measure the current passing through it.'},
  {'id': 'c1-n-vm', 'title': 'Meter 2', 'what': 'It is in parallel to the resistor.', 'ans': ['Voltmeter'],
   'question': 'Name the instrument that is connected in parallel to a resistor to measure the voltage across it.',
   'good': 'Correct. A voltmeter measures the voltage across a component and is connected in parallel to it.',
   'hint': 'Not yet. Which instrument is connected across a component?',
   'model': 'A voltmeter is connected in parallel to the resistor to measure the voltage across it.'},
  {'id': 'c1-n-v', 'title': 'Part 3: the cells', 'what': 'They provide the energy for the current.', 'ans': ['Voltage'],
   'question': 'State the quantity that electric cells provide, which gives the energy needed for current to pass through a closed circuit.',
   'good': 'Correct. Voltage provides the energy needed for current to pass through a closed circuit.',
   'hint': 'Not yet. What do the cells provide, measured in volts?',
   'model': 'Electric cells provide the voltage, which provides the energy needed for current to pass through a closed circuit.'},
  {'id': 'c1-n-r', 'title': 'Part 4: the resistor', 'what': 'It opposes current. Its unit is the ohm (Ω).', 'ans': ['Resistance'],
   'question': 'Name the quantity that opposes current in a circuit and is measured in ohms (Ω).',
   'good': 'Correct. Resistance opposes current in a circuit. The higher the resistance, the lower the current.',
   'hint': 'Not yet. Which quantity is measured in ohms (Ω)?',
   'model': 'Resistance opposes current in a circuit. Its unit is the ohm (Ω).'}]}

def tasks(T):
    T('c1-st1', 'c1-starter', 'A torch is switched on and its lamp lights up. Which statement explains why the lamp lights up?',
      ['Current passes through the lamp in a closed circuit.', 'The lamp stores the current from the cells.', 'Current passes through the lamp in an open circuit.', 'The lamp makes its own current when it is switched on.'],
      'Current passes through the lamp in a closed circuit.', 'Current passes only in a closed circuit, so the lamp lights up when the circuit is closed.')
    T('c1-st2', 'c1-starter', 'A lamp is connected to a battery. Suggest whether the current after the lamp is smaller than, larger than or the same as the current before the lamp. Explain your answer. [2]',
      kind='written', model='The current is the same. The lamp converts electrical energy to light energy and thermal energy, but the current is not used up.')
    T('c1-cu1', 'c1-current', 'A circuit has cells, a switch, a lamp and a bell. The switch is opened. Which statement describes the circuit?',
      ['The circuit is closed and the bell rings.', 'The circuit is closed and no current passes.', 'The circuit is open and the lamp lights up.', 'The circuit is open and no current passes.'],
      'The circuit is open and no current passes.', 'Current passes only in a closed circuit.')
    T('c1-cu2', 'c1-current', 'The current passing through a small lamp is 0.25 A. State this current in milliamperes (mA). [1]', correct=250, kind='number', unit='mA', model='0.25 × 1000 = 250 mA')
    T('c1-cu3', 'c1-current', 'Which statement describes the direction of the current in the wires of a closed circuit?',
      ['It passes from the negative (−) terminal to the positive (+) terminal.', 'It passes from the positive (+) terminal to the negative (−) terminal.', 'It passes from both terminals towards the lamp.', 'It passes from the lamp towards both terminals.'],
      'It passes from the positive (+) terminal to the negative (−) terminal.', 'In a closed circuit, the current passes from the positive (+) terminal to the negative (−) terminal.')
    T('c1-am1', 'c1-ammeter', 'Four circuits A to D each have a cell, a switch, a lamp and an ammeter. Which circuit shows the ammeter connected correctly to measure the current passing through the lamp?',
      ['Circuit A', 'Circuit B', 'Circuit C', 'Circuit D'], 'Circuit C', 'In circuit C, the ammeter is connected in series to the lamp.', obj='LOc')
    T('c1-am2', 'c1-ammeter', 'A multimeter in series to a lamp reads −0.30 A. Which change gives a positive reading?',
      ['Turn the knob to the voltage setting.', 'Connect the multimeter across the lamp.', 'Add another cell to the circuit.', 'Swap the connections of the two probes.'],
      'Swap the connections of the two probes.', 'Connect the positive (+) terminal of the multimeter to the positive terminal of the cells.', obj='LOc')
    T('c1-am3', 'c1-ammeter', 'Explain why an ammeter must be connected in series to a lamp to measure the current passing through the lamp. [1]', kind='written', obj='LOc',
      model='In series, the current passing through the lamp also passes through the ammeter, so the ammeter measures the current passing through the lamp.')
    T('c1-vo1', 'c1-voltage', 'This closed circuit has a lamp and a bell but no electric cells. Why does the lamp not light up?',
      ['The lamp and the bell have too much resistance.', 'No voltage provides the energy for current to pass.', 'The circuit is open, so no current passes.', 'The bell uses up all the current.'],
      'No voltage provides the energy for current to pass.', 'Voltage provides the energy needed for current to pass through a closed circuit.')
    T('c1-vo2', 'c1-voltage', 'Which of these readings is a voltage?', ['0.8 A', '200 Ω', '0.8 V', '0.2 mA'], '0.8 V', 'The volt (V) is the unit of voltage.')
    T('c1-vm1', 'c1-voltmeter', 'Which statement describes how a voltmeter is connected to measure the voltage across a bell?',
      ['In series to the bell', 'In parallel to the bell', 'In series to the switch', 'In parallel to the switch'], 'In parallel to the bell',
      'The voltmeter must be connected in parallel to the bell.', obj='LOc')
    T('c1-vm2', 'c1-voltmeter', 'In a lamp circuit, meter X is in series to the lamp and meter Y is in parallel to the lamp. Which statement names the two meters?',
      ['X is a voltmeter and Y is an ammeter.', 'X and Y are both ammeters.', 'X is an ammeter and Y is a voltmeter.', 'X and Y are both voltmeters.'],
      'X is an ammeter and Y is a voltmeter.', 'An ammeter is connected in series to the lamp. A voltmeter is connected in parallel to the lamp.', obj='LOc')
    T('c1-vm3', 'c1-voltmeter', 'A student connects a voltmeter in series to a lamp to measure the voltage across the lamp. Explain whether the student is correct. [2]', kind='written', obj='LOc',
      model='The student is not correct. A voltmeter measures the voltage across a component, so the voltmeter must be connected in parallel to the lamp.')
    T('c1-re1', 'c1-resist', 'A multimeter reads 47.0 Ω for resistor X and 1.000 kΩ for resistor Y. Which resistor has the higher resistance?',
      ['Resistor X, because 47.0 is larger than 1.000.', 'Resistor Y, because 1.000 kΩ is 1000 Ω.', 'Resistor X, because Ω is larger than kΩ.', 'Resistor Y, because it has fewer digits.'],
      'Resistor Y, because 1.000 kΩ is 1000 Ω.', '1.000 kΩ is 1000 Ω, which is more than 47.0 Ω.', obj='LOc')
    T('c1-re2', 'c1-resist', 'A variable resistor is in series to a lamp. Its resistance is increased. What happens to the current and the lamp?',
      ['The current increases and the lamp is brighter.', 'The current stays the same and the lamp is dimmer.', 'The current decreases and the lamp is dimmer.', 'The current decreases and the lamp is brighter.'],
      'The current decreases and the lamp is dimmer.', 'The higher the resistance in a circuit, the lower the current passing through it.')
    T('c1-re3', 'c1-resist', 'A student wants to measure the resistance of a resistor in a circuit that has electric cells. What must the student do first?',
      ['Close the switch.', 'Disconnect the electric cells from the resistor.', 'Turn the knob to the current setting.', 'Connect the multimeter in series to the resistor.'],
      'Disconnect the electric cells from the resistor.', 'A multimeter measures the resistance of a component when no electric cell or other power source is connected to it.', obj='LOc')
    T('c1-re4', 'c1-resist', 'A student says that only resistors have resistance. Explain whether the student is correct. [2]', kind='written',
      model='The student is not correct. Electrical components such as lamps, bells and wires also have resistance, and some components have a higher resistance than others.')
    # exit ticket: one item per part, then the story
    T('c1-x1', 'c1-exit', 'A student wants to measure the current passing through the lamp of a desk lamp. Which instrument is used, and how is it connected?',
      ['An ammeter, connected in parallel to the lamp', 'A voltmeter, connected in series to the lamp', 'An ammeter, connected in series to the lamp', 'A voltmeter, connected in parallel to the lamp'],
      'An ammeter, connected in series to the lamp', 'An ammeter measures the current passing through a component. It must be connected in series to the component.', obj='LOc',
      why={'An ammeter, connected in parallel to the lamp': 'An ammeter is the right instrument, but it must be connected in series to the lamp.',
           'A voltmeter, connected in series to the lamp': 'A voltmeter measures voltage, not current, and it is connected in parallel.',
           'A voltmeter, connected in parallel to the lamp': 'A voltmeter measures the voltage across the lamp, not the current through it.'})
    T('c1-x2', 'c1-exit', 'The knob of a fan turns a variable resistor in the fan’s circuit. Which statement explains why the fan turns more slowly when the resistance is increased?',
      ['The current passing through the fan increases.', 'The voltage of the power supply increases.', 'The current passing through the fan decreases.', 'The fan uses up more current.'],
      'The current passing through the fan decreases.', 'The higher the resistance in a circuit, the lower the current passing through it, so the fan turns more slowly.',
      why={'The current passing through the fan increases.': 'Resistance opposes current. A higher resistance gives a lower current.',
           'The voltage of the power supply increases.': 'The knob changes the resistance, not the power supply. What happens to the current?',
           'The fan uses up more current.': 'Current is not used up. A higher resistance gives a lower current.'})
    T('c1-x3', 'c1-exit', 'Two ammeters are connected in series to a lamp, one before the lamp and one after it. The ammeter before the lamp reads 0.25 A. What does the ammeter after the lamp read?',
      ['0 A', 'Less than 0.25 A', '0.25 A', '0.50 A'], '0.25 A', 'The current is not used up by the lamp, so both ammeters read 0.25 A.',
      why={'0 A': 'The lamp is lit, so current passes through it and through the second ammeter.', 'Less than 0.25 A': 'The lamp does not use up current. The current after the lamp is the same.',
           '0.50 A': 'The lamp does not add current. The current after the lamp is the same.'})
    T('c1-x4', 'c1-exit', 'Kenneth Catania measured a current of 50 mA through his arm when an electric eel leapt at it. State this current in amperes (A).',
      ['50 A', '0.05 A', '0.5 A', '5 A'], '0.05 A', '1 A = 1000 mA, so 50 mA = 50 ÷ 1000 = 0.05 A.',
      why={'50 A': 'Milliamperes are smaller than amperes, so the number in amperes is smaller. Divide by 1000.', '0.5 A': 'Check the zeros. 50 ÷ 1000 = 0.05.', '5 A': 'Divide by 1000, not by 10.'})

def order(COM):
    return [('welcome', 'Electricity', []),
            ('c1-starter', "Let's see what you already know :D", ['c1-st1', 'c1-st2']),
            ('mode-investigate', 'Did electric eels really attack horses?', []),
            ('c1-current', 'What is current?', ['c1-cu1', 'c1-cu2', 'c1-cu3']),
            ('c1-ammeter', 'How is an ammeter connected?', ['c1-am1', 'c1-am2', 'c1-am3']),
            ('c1-lab-current', 'Can you measure the current through a lamp?', []),
            ('c1-comic-amps', COM['c1-comic-amps']['h1'], []),
            ('c1-voltage', 'What does voltage do in a circuit?', ['c1-vo1', 'c1-vo2']),
            ('c1-voltmeter', 'How is a voltmeter connected?', ['c1-vm1', 'c1-vm2', 'c1-vm3']),
            ('c1-lab-voltage', 'Can you measure the voltage across a bell?', []),
            ('c1-comic-volts', COM['c1-comic-volts']['h1'], []),
            ('c1-resist', 'What does resistance do to the current?', ['c1-re1', 'c1-re2', 'c1-re3', 'c1-re4']),
            ('c1-lab-resist', 'Can you measure the resistance of a resistor?', []),
            ('c1-comic-ohms', COM['c1-comic-ohms']['h1'], []),
            ('c1-notes', NOTES['heading'], [c['id'] for c in NOTES['cards']]),
            ('c1-exit', "Can you answer today's question now?", QUIZ)]
