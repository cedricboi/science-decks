"""G1 Chapter 2 Lesson 3: How do current and voltage differ in series and parallel circuits? Settings, Hub tasks and slide order."""
TOPIC = 'g1c2-l3'
TITLE = 'Chapter 2 · Electricity · Lesson 3 · How do current and voltage differ in series and parallel circuits?'
FILE = 'G1-Ch2-L3.html'
START, EXIT = 'c3-starter', 'c3-exit'
REPL = {'__NOLLET__': 'nollet'}
def text(PH): return {'__COVERCREDIT__': PH['nollet']['credit'], '__STORYCREDIT__': PH['nollet']['credit']}
LABPH = ['twolamps', 'battery']
QUIZ = ['c3-x1', 'c3-x2', 'c3-x3', 'c3-x4']
SEG = [['mode-investigate', 'Did the last monk feel a smaller shock?', 'spiral'],
       ['sx-c3-p1', 'How does current pass through series and parallel circuits?', 'barred'],
       ['sx-c3-p2', 'How is voltage shared in series and parallel circuits?', 'ring'],
       ['c3-notes', 'What have you learnt today?', 'elliptical']]

def _drawing():
    """Notes drawing: a series loop (left) and a parallel pair (right), numbered 1 to 4 at the places the cards ask about. No values."""
    S = '#15151B'
    def w(p): return '<path d="M%s" stroke="%s" stroke-width="3" fill="none" stroke-linejoin="round"/>' % ('L'.join('%d %d' % q for q in p), S)
    def badge(x, y, n): return '<circle cx="%d" cy="%d" r="14" fill="#12163A"/><text x="%d" y="%d" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="800" font-size="18" fill="#fff">%d</text>' % (x, y, x, y + 6, n)
    def lamp(x, y): return '<circle cx="%d" cy="%d" r="12" fill="#fff" stroke="%s" stroke-width="3"/><path d="M%d %dL%d %dM%d %dL%d %d" stroke="%s" stroke-width="2.4"/>' % (x, y, S, x - 8, y - 8, x + 8, y + 8, x - 8, y + 8, x + 8, y - 8, S)
    def cells(x, y): return '<rect x="%d" y="%d" width="30" height="30" fill="#FBF6EA"/><path d="M%d %dV%dM%d %dV%d" stroke="%s" stroke-width="3"/><path d="M%d %dV%d" stroke="%s" stroke-width="6"/>' % (x - 15, y - 15, x - 4, y - 14, y + 14, x - 4, y - 14, y + 14, S, x + 5, y - 7, y + 7, S)
    b = '<rect x="0" y="0" width="300" height="330" rx="18" fill="#FBF6EA"/>'
    b += '<text x="75" y="28" text-anchor="middle" font-family="Nunito Sans" font-weight="800" font-size="15" fill="#3E4675">Series</text><text x="225" y="28" text-anchor="middle" font-family="Nunito Sans" font-weight="800" font-size="15" fill="#3E4675">Parallel</text>'
    b += w([(25, 60), (125, 60), (125, 290), (25, 290), (25, 60)]) + cells(75, 60) + '<rect x="119" y="128" width="12" height="40" fill="#FBF6EA"/>' + lamp(125, 148) + '<rect x="119" y="208" width="12" height="40" fill="#FBF6EA"/>' + lamp(125, 228)
    b += w([(175, 60), (285, 60), (285, 290), (175, 290), (175, 60)]) + w([(230, 60), (230, 290)]) + cells(205, 60) + '<rect x="224" y="155" width="12" height="40" fill="#FBF6EA"/>' + lamp(230, 175) + '<rect x="279" y="155" width="12" height="40" fill="#FBF6EA"/>' + lamp(285, 175)
    b += '<circle cx="230" cy="60" r="4" fill="%s"/><circle cx="230" cy="290" r="4" fill="%s"/>' % (S, S)
    b += badge(25, 180, 1) + badge(75, 312, 2) + badge(205, 100, 3) + badge(258, 230, 4)
    return '<svg class="nc-cut" viewBox="0 0 300 330" role="img" aria-label="A series circuit of two lamps on the left and a parallel circuit of two lamps on the right, with numbered places 1 to 4.">%s</svg>' % b

NOTES = {
 'id': 'c3-notes', 'module': 'Chapter 2 · Lesson 3', 'source': 'Textbook pp. 37 to 40 | outcomes (d) to (g)', 'obj': 'LOd',
 'heading': 'How do current and voltage behave in each circuit?',
 'ask': 'Tap the word that completes each card.',
 'cue': 'Tap one word on each card',
 'chips': ['Same', 'Sum', 'Shared'],
 'photo': 'twolamps', 'photo_alt': 'Two small lamps lit in a circuit',
 'credit': '', 'drawing': _drawing(),
 'cards': [
  {'id': 'c3-n-is', 'title': '1. Current in series', 'what': 'The current at every point of the series circuit is the ___.', 'ans': ['Same'],
   'question': 'State how the current at different points of a series circuit compares.',
   'good': 'Correct. There is only one path, so the current is the same at every point of a series circuit.',
   'hint': 'Not yet. How many paths are there in a series circuit?',
   'model': 'The current is the same at every point of a series circuit.'},
  {'id': 'c3-n-vs', 'title': '2. Voltage in series', 'what': 'The battery voltage is ___ between the lamps.', 'ans': ['Shared'],
   'question': 'State how the voltage across the power source is related to the voltages across the components in a series circuit.',
   'good': 'Correct. The voltage across the power source is equal to the sum of the voltages across all the other components.',
   'hint': 'Not yet. In the series circuit with V₁, V₂ and V₃, what did V₂ and V₃ add up to?',
   'model': 'The voltage across the power source is equal to the sum of the voltages across all the other components in a series circuit.'},
  {'id': 'c3-n-ip', 'title': '3. Current in parallel', 'what': 'The current through the battery is the ___ of the branch currents.', 'ans': ['Sum'],
   'question': 'State how the current through the power source is related to the branch currents of a parallel circuit.',
   'good': 'Correct. The current through the power source is the sum of the currents in the separate branches.',
   'hint': 'Not yet. In the guided calculation, what did you do with 0.35 A and 0.15 A?',
   'model': 'The current through the power source is the sum of the currents in the separate branches of a parallel circuit.'},
  {'id': 'c3-n-vp', 'title': '4. Voltage in parallel', 'what': 'The voltage across each branch is the ___.', 'ans': ['Same'],
   'question': 'State how the voltages across the separate branches of a parallel circuit compare.',
   'good': 'Correct. The voltage is the same across the separate branches of a parallel circuit.',
   'hint': 'Not yet. Why was each lamp in parallel as bright as one lamp alone?',
   'model': 'The voltage is the same across the separate branches of a parallel circuit.'}]}

def tasks(T):
    T('c3-st1', 'c3-starter', 'Which statement describes how an ammeter is connected to measure the current passing through a lamp?',
      ['In parallel to the lamp', 'In series to the lamp', 'Across the cells', 'Across the switch'], 'In series to the lamp', 'The ammeter must be connected in series to the lamp.', obj='LOc')
    T('c3-st2', 'c3-starter', 'Two identical lamps are connected in series to a battery. A student says the lamp nearer the positive terminal is brighter, because it gets the current first. Explain whether you agree. [2]',
      kind='written', obj='LOd', model='I do not agree. There is only one path, so the current is the same at every point of a series circuit and both lamps are equally bright.')
    T('c3-cu1', 'c3-cur', 'Two lamps are in series with three ammeters. A₁ and A₂ both read 0.10 A. State the reading on A₃, in amperes (A). [1]', correct=0.1, kind='number', unit='A', obj='LOd',
      model='0.10 A. The current is the same at every point of a series circuit.')
    T('c3-cu2', 'c3-cur', 'Two lamps are in parallel. A₁ is next to the battery, and A₂ and A₃ are in the branches. Which statement about the readings is correct?',
      ['A₁ = A₂ = A₃', 'A₁ = A₂ − A₃', 'A₁ = A₂ + A₃', 'A₂ = A₁ + A₃'], 'A₁ = A₂ + A₃', 'The current through the power source is the sum of the currents in the separate branches.', obj='LOe')
    T('c3-cu3', 'c3-cur', 'Explain why the three ammeters in a series circuit show the same reading. [1]', kind='written', obj='LOd',
      model='There is only one path for current to pass through in a series circuit. Hence, current is the same at every point of a series circuit.')
    T('c3-c1a', 'c3-calc1', 'Which rule gives the current through the power source, A₁, of a parallel circuit with branch ammeters A₂ and A₃?', ['A₁ = A₂ − A₃', 'A₁ = A₂ × A₃', 'A₁ = A₂ + A₃', 'A₁ = A₂ = A₃'], 'A₁ = A₂ + A₃', obj='LOe')
    T('c3-c1b', 'c3-calc1', 'State the current in the branch with lamp 1, in amperes (A).', correct=0.35, kind='number', unit='A', obj='LOe')
    T('c3-c1c', 'c3-calc1', 'State the current in the branch with lamp 2, in amperes (A).', correct=0.15, kind='number', unit='A', obj='LOe')
    T('c3-c1d', 'c3-calc1', 'The branch currents are 0.35 A and 0.15 A. Calculate the current through the power source, in amperes (A). [1]', correct=0.5, kind='number', unit='A', obj='LOe', model='0.35 + 0.15 = 0.50 A')
    T('c3-c1e', 'c3-calc1', 'The branch currents are 0.30 A and 0.18 A. Calculate the current through the power source, in amperes (A). [1]', correct=0.48, kind='number', unit='A', obj='LOe', model='0.30 + 0.18 = 0.48 A')
    T('c3-vo1', 'c3-volt', 'Two lamps are in series. V₁ across both lamps reads 3.0 V and V₂ across the first lamp reads 1.5 V. State the reading on V₃ across the second lamp, in volts (V). [1]',
      correct=1.5, kind='number', unit='V', obj='LOf', model='3.0 − 1.5 = 1.5 V')
    T('c3-vo2', 'c3-volt', 'Two lamps are in parallel with a 3.0 V battery. Which statement about the voltage across each branch is correct?',
      ['Each branch has 1.5 V.', 'The first branch has 3.0 V and the second has 0 V.', 'Each branch has 6.0 V.', 'Each branch has 3.0 V.'], 'Each branch has 3.0 V.',
      'The voltage is the same across the separate branches of a parallel circuit.', obj='LOg')
    T('c3-vo3', 'c3-volt', 'Two identical lamps are connected in parallel to a battery. Explain why each lamp is as bright as one lamp alone. [2]', kind='written', obj='LOg',
      model='The voltage is the same across the separate branches of a parallel circuit. Each lamp has the full battery voltage across it, so each lamp is as bright as one lamp alone.')
    T('c3-c2a', 'c3-calc2', 'Two different lamps are in series with a battery. Which rule gives the voltage across lamp 2?', ['V₂ = V₁ + V(battery)', 'V₂ = V(battery) − V₁', 'V₂ = V(battery)', 'V₂ = V₁'], 'V₂ = V(battery) − V₁', obj='LOf')
    T('c3-c2b', 'c3-calc2', 'A 4.5 V battery is connected to two lamps in series. The voltage across lamp 1 is 2.0 V. Calculate the voltage across lamp 2, in volts (V). [1]', correct=2.5, kind='number', unit='V', obj='LOf', model='4.5 − 2.0 = 2.5 V')
    T('c3-c2c', 'c3-calc2', 'A 6.0 V battery is connected to two lamps in series. The voltage across lamp 1 is 2.4 V. Calculate the voltage across lamp 2, in volts (V). [1]', correct=3.6, kind='number', unit='V', obj='LOf', model='6.0 − 2.4 = 3.6 V')
    T('c3-x1', 'c3-exit', 'The small lamps of a string of lights are connected in a single path. An ammeter next to the first lamp reads 0.12 A. What is the current through the last lamp?',
      ['0 A', 'Less than 0.12 A', '0.12 A', 'More than 0.12 A'], '0.12 A', 'There is only one path, so the current is the same at every point of a series circuit.', obj='LOd',
      why={'0 A': 'The last lamp is lit, so current passes through it.', 'Less than 0.12 A': 'The lamps do not use up current. The current is the same at every point.', 'More than 0.12 A': 'The current does not build up along a single path.'})
    T('c3-x2', 'c3-exit', 'Two lamps are connected in parallel to a 6.0 V battery. What is the voltage across each lamp?', ['3.0 V', '6.0 V', '12 V', '0 V'], '6.0 V',
      'The voltage is the same across the separate branches of a parallel circuit.', obj='LOg',
      why={'3.0 V': 'The voltage is shared between lamps in series, not in parallel.', '12 V': 'The branch voltages are not added up.', '0 V': 'Each branch is connected across the battery.'})
    T('c3-x3', 'c3-exit', 'The currents in the two branches of a parallel circuit are 0.40 A and 0.25 A. What is the current through the power source?', ['0.15 A', '0.25 A', '0.40 A', '0.65 A'], '0.65 A',
      '0.40 A + 0.25 A = 0.65 A. The current through the power source is the sum of the branch currents.', obj='LOe',
      why={'0.15 A': 'You subtracted. Add the branch currents.', '0.25 A': 'That is one branch only.', '0.40 A': 'That is one branch only.'})
    T('c3-x4', 'c3-exit', 'Nollet’s monks were connected one after another in a single path. Which statement about the current through the first monk and the last monk is correct?',
      ['The current through the first monk was larger.', 'The current through the last monk was larger.', 'The current through the last monk was zero.', 'The current through both monks was the same.'],
      'The current through both monks was the same.', 'The monks formed a series circuit, so the current was the same at every point.', obj='LOd',
      why={'The current through the first monk was larger.': 'Current is not used up along a single path.', 'The current through the last monk was larger.': 'The current does not build up along a single path.',
           'The current through the last monk was zero.': 'Every monk jumped, so current passed through all of them.'})

def order(COM):
    return [('welcome', 'Electricity', []),
            ('c3-starter', "Let's see what you remember from Lesson 1 :D", ['c3-st1', 'c3-st2']),
            ('mode-investigate', 'Did the last monk feel a smaller shock?', []),
            ('c3-cur', 'How does current pass through each circuit?', ['c3-cu1', 'c3-cu2', 'c3-cu3']),
            ('c3-lab-cur', 'Where does the current go in each circuit?', []),
            ('c3-calc1', 'What is the current through the power source?', ['c3-c1a', 'c3-c1b', 'c3-c1c', 'c3-c1d', 'c3-c1e']),
            ('c3-comic-eat', COM['c3-comic-eat']['h1'], []),
            ('c3-volt', 'How is voltage shared in each circuit?', ['c3-vo1', 'c3-vo2', 'c3-vo3']),
            ('c3-lab-volt', 'How bright is each lamp in each circuit?', []),
            ('c3-calc2', 'What is the voltage across the second lamp?', ['c3-c2a', 'c3-c2b', 'c3-c2c']),
            ('c3-comic-ten', COM['c3-comic-ten']['h1'], []),
            ('c3-notes', NOTES['heading'], [c['id'] for c in NOTES['cards']]),
            ('c3-exit', "Can you answer today's question now?", QUIZ)]
