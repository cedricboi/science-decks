"""G1 Chapter 2 Lesson 2: How do we draw and read circuit diagrams? Settings, Hub tasks and slide order for build_g1c2.py."""
TOPIC = 'g1c2-l2'
TITLE = 'Chapter 2 · Electricity · Lesson 2 · How do we draw and read circuit diagrams?'
FILE = 'G1-Ch2-L2.html'
START, EXIT = 'c2-starter', 'c2-exit'
REPL = {'__APOLLO12__': 'apollo12', '__CREW__': 'apollo12crew'}
def text(PH):
    cr = []
    for k in ('apollo12', 'apollo12crew'):
        if PH[k]['credit'] not in cr: cr.append(PH[k]['credit'])
    return {'__COVERCREDIT__': PH['apollo12']['credit'], '__STORYCREDIT__': '. '.join(c.rstrip('.') for c in cr)}
LABPH = ['switches', 'fairylights']
QUIZ = ['c2-x1', 'c2-x2', 'c2-x3', 'c2-x4']
SEG = [['mode-investigate', 'How did one switch save Apollo 12?', 'spiral'],
       ['sx-c2-p1', 'What do circuit symbols stand for?', 'barred'],
       ['sx-c2-p2', 'How do we draw and read a circuit diagram?', 'ring'],
       ['sx-c2-p3', 'How do we tell a series circuit from a parallel circuit?', 'nebula'],
       ['c2-notes', 'What have you learnt today?', 'elliptical']]

def _drawing():
    """Notes drawing: a circuit with a battery (1), a switch (2), a fuse (3) and a lamp (4) in series. No values."""
    S = '#15151B'
    def w(p): return '<path d="M%s" stroke="%s" stroke-width="3" fill="none" stroke-linejoin="round"/>' % ('L'.join('%d %d' % q for q in p), S)
    def badge(x, y, n): return '<circle cx="%d" cy="%d" r="15" fill="#12163A"/><text x="%d" y="%d" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="800" font-size="19" fill="#fff">%d</text>' % (x, y, x, y + 7, n)
    b = '<rect x="0" y="0" width="300" height="330" rx="18" fill="#FBF6EA"/>'
    b += w([(50, 80), (120, 80)]) + w([(170, 80), (250, 80), (250, 140)]) + w([(250, 200), (250, 260), (180, 260)]) + w([(120, 260), (50, 260), (50, 80)])
    b += '<path d="M120 62V98M127 71V89M163 62V98M170 71V89" stroke="%s" stroke-width="3"/><path d="M127 71V89M170 71V89" stroke="%s" stroke-width="6"/><path d="M127 80H163" stroke="%s" stroke-width="2" stroke-dasharray="3 3"/>' % (S, S, S)
    b += '<circle cx="250" cy="152" r="3.5" fill="#fff" stroke="%s" stroke-width="2.4"/><circle cx="250" cy="188" r="3.5" fill="#fff" stroke="%s" stroke-width="2.4"/><path d="M250 155L266 180" stroke="%s" stroke-width="3"/>' % (S, S, S)
    b += '<rect x="120" y="253" width="60" height="14" fill="#fff" stroke="%s" stroke-width="3"/><path d="M120 260H180" stroke="%s" stroke-width="2"/>' % (S, S)
    b += '<circle cx="50" cy="170" r="16" fill="#fff" stroke="%s" stroke-width="3"/><path d="M39 159L61 181M39 181L61 159" stroke="%s" stroke-width="2.6"/>' % (S, S)
    b += '<rect x="46" y="140" width="8" height="14" fill="#FBF6EA"/><rect x="46" y="186" width="8" height="14" fill="#FBF6EA"/>' + w([(50, 140), (50, 154)]) + w([(50, 186), (50, 200)])
    b += badge(145, 38, 1) + badge(282, 170, 2) + badge(150, 296, 3) + badge(18, 170, 4)
    return '<svg class="nc-cut" viewBox="0 0 300 330" role="img" aria-label="A circuit diagram with a battery (1), a switch (2), a fuse (3) and a lamp (4) in a single loop.">%s</svg>' % b

NOTES = {
 'id': 'c2-notes', 'module': 'Chapter 2 · Lesson 2', 'source': 'Textbook pp. 31 to 36 | outcomes (a) and (b)', 'obj': 'LOa',
 'heading': 'What does each component in this circuit do?',
 'ask': 'Tap the component that each card describes.',
 'cue': 'Tap one component on each card',
 'chips': ['Battery', 'Switch', 'Fuse', 'Lamp', 'Bell'],
 'photo': 'fuse', 'photo_alt': 'A glass cartridge fuse',
 'credit': '', 'drawing': _drawing(),
 'cards': [
  {'id': 'c2-n-bat', 'title': 'Symbol 1', 'what': 'It is made from more than one electric cell.', 'ans': ['Battery'],
   'question': 'Name the component that is made from more than one electric cell.',
   'good': 'Correct. A battery is made from more than one electric cell. It is a power source.',
   'hint': 'Not yet. How many cells does symbol 1 have?',
   'model': 'A battery is made from more than one electric cell.'},
  {'id': 'c2-n-sw', 'title': 'Symbol 2', 'what': 'It closes and opens the circuit it is connected to.', 'ans': ['Switch'],
   'question': 'Name the component that closes and opens the circuit it is connected to.',
   'good': 'Correct. A switch closes and opens the circuit it is connected to.',
   'hint': 'Not yet. Which component did Alan Bean flip on Apollo 12?',
   'model': 'A switch closes and opens the circuit it is connected to.'},
  {'id': 'c2-n-fuse', 'title': 'Symbol 3', 'what': 'It breaks the circuit when the current becomes too large.', 'ans': ['Fuse'],
   'question': 'Name the component that breaks the circuit when the current becomes too large.',
   'good': 'Correct. A fuse breaks the circuit when the current becomes too large.',
   'hint': 'Not yet. Which symbol is a box with a line through the middle?',
   'model': 'A fuse breaks the circuit when the current becomes too large.'},
  {'id': 'c2-n-lamp', 'title': 'Symbol 4', 'what': 'It produces light when a current passes through it.', 'ans': ['Lamp'],
   'question': 'Name the component that produces light when a current passes through it.',
   'good': 'Correct. A lamp produces light when a current passes through it.',
   'hint': 'Not yet. Which symbol is a circle with a cross in it?',
   'model': 'A lamp produces light when a current passes through it.'}]}

SY = [('c2-sy1', 'Which symbol represents one electric cell?', 'Symbol C'), ('c2-sy2', 'Which symbol represents a battery?', 'Symbol B'),
      ('c2-sy3', 'Which symbol represents a switch?', 'Symbol A'), ('c2-sy4', 'Which symbol represents a bell?', 'Symbol D'),
      ('c2-sy5', 'Which symbol represents a variable resistor?', 'Symbol C'), ('c2-sy6', 'Which symbol represents a fuse?', 'Symbol B')]
SORT = ['Series', 'Parallel', 'Series', 'Parallel', 'Series', 'Parallel']
SORTQ = ['a battery and two lamps', 'a battery and two lamps', 'a battery and two lamps facing each other', 'a battery and two lamps one above the other',
         'a battery, a resistor and an ammeter', 'a cell, a resistor and a bell']

def tasks(T):
    T('c2-st1', 'c2-starter', 'Which instrument measures the voltage across a lamp?', ['Ammeter', 'Multimeter set to Ω', 'Voltmeter', 'Thermometer'], 'Voltmeter',
      'A voltmeter measures the voltage across a component.', obj='LOc')
    T('c2-st2', 'c2-starter', 'Suggest why engineers draw circuit diagrams instead of drawing pictures of the real components. [1]', kind='written',
      model='Circuit diagrams use circuit symbols to show how the components are connected in a simplified manner.')
    for tid, q, c in SY:
        T(tid, 'c2-symbols', 'The photo shows a real component. ' + q, ['Symbol A', 'Symbol B', 'Symbol C', 'Symbol D'], c)
    T('c2-fu1', 'c2-func', 'In a circuit diagram, a multimeter is drawn as a circle with the letter V across a lamp. What is the multimeter measuring?',
      ['The current passing through the lamp', 'The resistance of the lamp', 'The voltage across the lamp', 'The power of the lamp'], 'The voltage across the lamp')
    T('c2-fu2', 'c2-func', 'Which component breaks the circuit when the current becomes too large?', ['Switch', 'Fuse', 'Variable resistor', 'Bell'], 'Fuse')
    T('c2-fu3', 'c2-func', 'Which component provides a resistance that can be adjusted?', ['Fixed resistor', 'Lamp', 'Ammeter', 'Variable resistor'], 'Variable resistor')
    T('c2-fu4', 'c2-func', 'Alan Bean flipped one switch to bring back the readings on Apollo 12. State the function of a switch in a circuit. [1]', kind='written',
      model='A switch closes and opens the circuit it is connected to.')
    T('c2-dr1', 'c2-draw', 'A battery of two cells is connected to two lamps, one after the other, in a single loop. Which circuit diagram represents this circuit?',
      ['Diagram A', 'Diagram B', 'Diagram C', 'Diagram D'], 'Diagram C')
    T('c2-dr2', 'c2-draw', 'A battery, a fixed resistor and an ammeter are connected in a single loop. Which circuit diagram represents this circuit?',
      ['Diagram A', 'Diagram B', 'Diagram C', 'Diagram D'], 'Diagram B')
    T('c2-dr3', 'c2-draw', 'A battery is connected to two lamps. Each lamp is on its own separate path. Which circuit diagram represents this circuit?',
      ['Diagram A', 'Diagram B', 'Diagram C', 'Diagram D'], 'Diagram A', obj='LOb')
    T('c2-se1', 'c2-series', 'A fixed resistor and a lamp are connected in series to two cells. The fixed resistor is removed. Which statement describes what happens?',
      ['The lamp stays lit, because current has another path.', 'The lamp goes out, because the circuit is opened.', 'The lamp becomes brighter, because there is less resistance.', 'The lamp stays lit, because the cells still provide voltage.'],
      'The lamp goes out, because the circuit is opened.', obj='LOb')
    T('c2-se2', 'c2-series', 'A fixed resistor and a lamp are connected in parallel to two cells. How many paths can current pass through?', ['One', 'Two', 'Three', 'Four'], 'Two', obj='LOb')
    T('c2-se3', 'c2-series', 'The fixed resistor is removed from a parallel circuit of a resistor and a lamp. Explain why the lamp stays lit. [2]', kind='written', obj='LOb',
      model='The lamp is on a separate path. The circuit still forms a closed loop with the lamp, so current can pass through the lamp.')
    for i, (b, d) in enumerate(zip(SORT, SORTQ)):
        T('c2-sort-%d' % (i + 1), 'c2-sorter', 'Is circuit %d (%s) a series circuit or a parallel circuit?' % (i + 1, d), ['Series', 'Parallel'], b, obj='LOb')
    T('c2-x1', 'c2-exit', 'Four circuit symbols are labelled A to D. Which symbol represents a battery?', ['Symbol A', 'Symbol B', 'Symbol C', 'Symbol D'], 'Symbol B',
      'A battery is made from more than one electric cell, so its symbol shows two cells.',
      why={'Symbol A': 'Symbol A is one electric cell.', 'Symbol C': 'Symbol C is a fixed resistor.', 'Symbol D': 'Symbol D is a fuse. It has a line through the box.'})
    T('c2-x2', 'c2-exit', 'A torch has two cells, a switch and a lamp connected in a single path. How are the components connected?',
      ['In series, because they form a single path', 'In parallel, because they form a single path', 'In series, because there are two cells', 'In parallel, because there is a switch'],
      'In series, because they form a single path', 'In a series circuit, the components are connected in a single path.', obj='LOb',
      why={'In parallel, because they form a single path': 'A parallel circuit has two or more paths.', 'In series, because there are two cells': 'It is a series circuit, but because of the single path, not the number of cells.',
           'In parallel, because there is a switch': 'A switch can be in either kind of circuit. Count the paths.'})
    T('c2-x3', 'c2-exit', 'One lamp in a string of lights breaks, and every other lamp stays lit. How are the lamps connected?',
      ['In series, because they are in a line', 'In parallel, because each lamp is on its own path', 'In series, because each lamp is on its own path', 'In parallel, because they are in a line'],
      'In parallel, because each lamp is on its own path', 'In a parallel circuit, the components form two or more paths, so the other lamps still form closed loops.', obj='LOb',
      why={'In series, because they are in a line': 'In a series circuit, a broken lamp opens the circuit and every lamp goes out.', 'In series, because each lamp is on its own path': 'Each lamp on its own path is a parallel circuit.',
           'In parallel, because they are in a line': 'It is parallel, but not because of how the lamps are drawn. Count the paths.'})
    T('c2-x4', 'c2-exit', 'On Apollo 12, Alan Bean moved one switch to its other setting. What does a switch do in a circuit?',
      ['It measures the current.', 'It stores electrical energy.', 'It closes and opens the circuit.', 'It breaks the circuit when the current is too large.'],
      'It closes and opens the circuit.', 'A switch closes and opens the circuit it is connected to.', obj='LOa',
      why={'It measures the current.': 'An ammeter measures the current.', 'It stores electrical energy.': 'A switch does not store energy.', 'It breaks the circuit when the current is too large.': 'That is a fuse. A switch is moved by hand.'})

def order(COM):
    return [('welcome', 'Electricity', []),
            ('c2-starter', "Let's see what you remember from Lesson 1 :D", ['c2-st1', 'c2-st2']),
            ('mode-investigate', 'How did one switch save Apollo 12?', []),
            ('c2-symbols', 'Which symbol stands for each component?', [t[0] for t in SY]),
            ('c2-func', 'What does each component do?', ['c2-fu1', 'c2-fu2', 'c2-fu3', 'c2-fu4']),
            ('c2-comic-draw', COM['c2-comic-draw']['h1'], []),
            ('c2-draw', 'Which circuit diagram matches the circuit?', ['c2-dr1', 'c2-dr2', 'c2-dr3']),
            ('c2-lab-lights', 'Can you read a circuit diagram fast?', []),
            ('c2-series', 'What happens when one component is removed?', ['c2-se1', 'c2-se2', 'c2-se3']),
            ('c2-lab-lights2', 'Which component can you remove?', []),
            ('c2-sorter', 'Is each circuit a series or a parallel circuit?', ['c2-sort-%d' % i for i in range(1, 7)]),
            ('c2-comic-series', COM['c2-comic-series']['h1'], []),
            ('c2-notes', NOTES['heading'], [c['id'] for c in NOTES['cards']]),
            ('c2-exit', "Can you answer today's question now?", QUIZ)]
