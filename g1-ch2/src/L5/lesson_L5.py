"""G1 Chapter 2 Lesson 5: What does the label on an appliance tell us? Settings, Hub tasks and slide order."""
TOPIC = 'g1c2-l5'
TITLE = 'Chapter 2 · Electricity · Lesson 5 · What does the label on an appliance tell us?'
FILE = 'G1-Ch2-L5.html'
START, EXIT = 'c5-starter', 'c5-exit'
REPL = {'__APOLLO13__': 'apollo13'}
def text(PH): return {'__COVERCREDIT__': PH['apollo13']['credit'], '__STORYCREDIT__': PH['apollo13']['credit']}
LABPH = ['plugmeter', 'lamp']
QUIZ = ['c5-x1', 'c5-x2', 'c5-x3', 'c5-x4']
SEG = [['mode-investigate', 'How did one switch nearly lose Apollo 13?', 'spiral'],
       ['sx-c5-p1', 'What do the voltage rating and the power rating of an appliance tell us?', 'barred'],
       ['sx-c5-p2', 'How do we calculate electrical power?', 'ring'],
       ['c5-notes', 'What have you learnt today?', 'elliptical']]

def _drawing():
    """Notes drawing: an appliance label with numbered parts: the voltage rating (1) and the power rating (2), and P = IV with its parts (3, 4). No live values."""
    S = '#15151B'
    def badge(x, y, n): return '<circle cx="%d" cy="%d" r="14" fill="#12163A"/><text x="%d" y="%d" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="800" font-size="18" fill="#fff">%d</text>' % (x, y, x, y + 6, n)
    def t(x, y, s, size=17, w=700): return '<text x="%d" y="%d" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="%d" font-size="%d" fill="%s">%s</text>' % (x, y, w, size, S, s)
    b = '<rect x="0" y="0" width="300" height="330" rx="18" fill="#FBF6EA"/><rect x="30" y="30" width="240" height="130" rx="8" fill="#fff" stroke="%s" stroke-width="2.6"/>' % S
    b += t(46, 62, 'MODEL  XXXX', 15) + t(46, 96, '230 – 240 V', 19, 800) + t(46, 132, 'OUTPUT 1200 W', 17, 800)
    b += badge(220, 90, 1) + badge(240, 126, 2)
    b += t(70, 230, 'P  =  I  ×  V', 34, 800) + badge(132, 268, 3) + badge(205, 268, 4)
    return '<svg class="nc-cut" viewBox="0 0 300 330" role="img" aria-label="An information label showing 230 to 240 V (1) and output 1200 W (2), and the formula P = I × V with I (3) and V (4) numbered.">%s</svg>' % b

NOTES = {
 'id': 'c5-notes', 'module': 'Chapter 2 · Lesson 5', 'source': 'Textbook pp. 43 to 46 | outcomes (k) and (l)', 'obj': 'LOk',
 'heading': 'What do the numbers on a label tell us?',
 'ask': 'Tap the word that each card describes.',
 'cue': 'Tap one word on each card',
 'chips': ['Voltage rating', 'Power rating', 'Current', 'Voltage'],
 'photo': 'ratingplate', 'photo_alt': 'The information label on an electrical appliance',
 'credit': '', 'drawing': _drawing(),
 'cards': [
  {'id': 'c5-n-vr', 'title': 'Number 1: 230 – 240 V', 'what': 'The voltage the appliance is designed to be used with.', 'ans': ['Voltage rating'],
   'question': 'Name the rating that tells us the voltage an appliance is designed to be used with.',
   'good': 'Correct. The voltage rating tells us the voltage the appliance is designed to be used with.',
   'hint': 'Not yet. Which rating is given in volts (V)?',
   'model': 'The voltage rating tells us the voltage the appliance is designed to be used with.'},
  {'id': 'c5-n-pr', 'title': 'Number 2: 1200 W', 'what': '1200 J of electrical energy converted in one second.', 'ans': ['Power rating'],
   'question': 'Name the rating that tells us the electrical energy an appliance converts in one second.',
   'good': 'Correct. With a power rating of 1200 W, the appliance converts 1200 J of electrical energy to other forms in one second.',
   'hint': 'Not yet. Which rating is given in watts (W)?',
   'model': 'The power rating tells us the electrical energy the appliance converts in one second.'},
  {'id': 'c5-n-i', 'title': 'Number 3: I', 'what': 'Measured in amperes (A).', 'ans': ['Current'],
   'question': 'In P = IV, name the quantity I and state its unit.',
   'good': 'Correct. I is the current, in amperes (A).',
   'hint': 'Not yet. Which quantity is measured in amperes?',
   'model': 'I is the current, in amperes (A).'},
  {'id': 'c5-n-v', 'title': 'Number 4: V', 'what': 'Measured in volts (V).', 'ans': ['Voltage'],
   'question': 'In P = IV, name the quantity V and state its unit.',
   'good': 'Correct. V is the voltage, in volts (V).',
   'hint': 'Not yet. Which quantity is measured in volts?',
   'model': 'V is the voltage, in volts (V).'}]}

def tasks(T):
    T('c5-st1', 'c5-starter', 'Which is the unit of power?', ['Joule (J)', 'Volt (V)', 'Watt (W)', 'Ampere (A)'], 'Watt (W)', obj='LOk')
    T('c5-st2', 'c5-starter', 'A kettle has a power rating of 1800 W and a rice cooker has a power rating of 500 W. A student says the kettle always uses more electrical energy. Explain whether you agree. [2]',
      kind='written', obj='LOk', model='I do not agree. The energy converted also depends on the time used. A rice cooker used for a long time can convert more energy than a kettle used for a short time.')
    T('c5-la1', 'c5-label', 'An information label shows 5.2 A, 230 – 240 V, 1200 W and 2450 MHz. Which value is the voltage rating?', ['5.2 A', '230 – 240 V', '1200 W', '2450 MHz'], '230 – 240 V', obj='LOk')
    T('c5-la2', 'c5-label', 'An information label shows 230 – 240 V, 50 Hz, 1200 W and 5.2 A. Which value is the power rating?', ['230 – 240 V', '50 Hz', '1200 W', '5.2 A'], '1200 W', obj='LOk')
    T('c5-vo1', 'c5-volt', 'A hair dryer rated 110 V is plugged into the 230 V mains in Singapore. What happens?',
      ['It dries hair twice as fast, safely.', 'The current through it is too large and may damage it.', 'The current through it becomes smaller.', 'Nothing changes, because the plug fits.'],
      'The current through it is too large and may damage it.', obj='LOk')
    T('c5-vo2', 'c5-volt', 'A traveller brings a rice cooker rated 110 V to Singapore, where the mains supply is 230 V. What must he use?',
      ['A transformer that decreases the voltage', 'A transformer that increases the voltage', 'A fuse with a higher rating', 'A variable resistor in parallel'], 'A transformer that decreases the voltage', obj='LOk')
    T('c5-ra1', 'c5-rate', 'An electric kettle has a power rating of 1800 W. State the electrical energy it converts in one second, in joules (J). [1]', correct=1800, kind='number', unit='J', obj='LOk')
    T('c5-ra2', 'c5-rate', 'A kettle is rated 1800 W, a rice cooker 500 W, a refrigerator 200 W and a microwave oven 800 W. Which appliance converts the least electrical energy in one second?',
      ['Electric kettle', 'Rice cooker', 'Microwave oven', 'Refrigerator'], 'Refrigerator', obj='LOk')
    T('c5-ra3', 'c5-rate', 'A microwave oven has a power rating of 800 W. Explain what this means. [1]', kind='written', obj='LOk',
      model='The microwave oven converts 800 J of electrical energy to other forms of energy in one second.')
    T('c5-pi1', 'c5-piv', 'The current through a lamp is 2 A and the voltage across it is 12 V. Which calculation gives the power of the lamp?', ['2 A + 12 V', '12 V ÷ 2 A', '2 A × 12 V', '2 A ÷ 12 V'], '2 A × 12 V', obj='LOl')
    T('c5-pi2', 'c5-piv', 'The current through a lamp is 2 A and the voltage across it is 12 V. Calculate the power of the lamp, in watts (W). [1]', correct=24, kind='number', unit='W', obj='LOl', model='P = IV = 2 × 12 = 24 W')
    T('c5-c1a', 'c5-calc1', 'Which formula is used to calculate the power of a lamp from its current and voltage?', ['P = I + V', 'P = V ÷ I', 'P = IV', 'P = I ÷ V'], 'P = IV', obj='LOl')
    T('c5-c1b', 'c5-calc1', 'State the current passing through the lamp, in amperes (A).', correct=0.5, kind='number', unit='A', obj='LOl')
    T('c5-c1c', 'c5-calc1', 'State the voltage across the lamp, in volts (V).', correct=6, kind='number', unit='V', obj='LOl')
    T('c5-c1d', 'c5-calc1', 'The current through a lamp is 0.50 A and the voltage across it is 6.0 V. Calculate the power of the lamp, in watts (W). [1]', correct=3, kind='number', unit='W', obj='LOl', model='0.50 × 6.0 = 3.0 W')
    T('c5-c1e', 'c5-calc1', 'A car headlamp has a current of 1.5 A and a voltage of 12 V across it. Calculate its power, in watts (W). [1]', correct=18, kind='number', unit='W', obj='LOl', model='1.5 × 12 = 18 W')
    T('c5-c2a', 'c5-calc2', 'P = IV. Which formula gives the current?', ['I = P × V', 'I = V ÷ P', 'I = P ÷ V', 'I = P − V'], 'I = P ÷ V', obj='LOl')
    T('c5-c2b', 'c5-calc2', 'A 920 W toaster is used with the 230 V mains. Calculate the current passing through it, in amperes (A). [1]', correct=4, kind='number', unit='A', obj='LOl', model='920 ÷ 230 = 4.0 A')
    T('c5-c2c', 'c5-calc2', 'A 2300 W kettle is used with the 230 V mains. Calculate the current passing through it, in amperes (A). [1]', correct=10, kind='number', unit='A', obj='LOl', model='2300 ÷ 230 = 10 A')
    T('c5-c3a', 'c5-calc3', 'State 4 minutes in seconds (s).', correct=240, kind='number', unit='s', obj='LOl')
    T('c5-c3b', 'c5-calc3', 'A 75 W fan is switched on for 4 minutes. Calculate the electrical energy it converts, in joules (J). [2]', correct=18000, kind='number', unit='J', obj='LOl', model='E = P × t = 75 × 240 = 18 000 J')
    T('c5-c3c', 'c5-calc3', 'A 1500 W hair dryer is switched on for 2 minutes. Calculate the electrical energy it converts, in joules (J). [2]', correct=180000, kind='number', unit='J', obj='LOl', model='1500 × 120 = 180 000 J')
    T('c5-x1', 'c5-exit', 'The label of a blender reads “220 – 240 V ~ 50 Hz 600 W”. Which value is the power rating?', ['220 – 240 V', '50 Hz', '600 W', '240 V'], '600 W',
      'The power rating is given in watts (W).', obj='LOk',
      why={'220 – 240 V': 'That is the voltage rating.', '50 Hz': 'Hz is a unit of frequency.', '240 V': 'That is part of the voltage rating.'})
    T('c5-x2', 'c5-exit', 'An appliance rated 110 V is plugged into a 230 V supply. Which statement is correct?',
      ['It works better, because the voltage is higher.', 'The current through it is too small, so it will not work.', 'Nothing happens, because the voltage rating is only a guide.', 'The current through it is too large and may damage it.'],
      'The current through it is too large and may damage it.', 'If an appliance is used with a higher voltage, the current passing through it would be too large and may damage it.', obj='LOk',
      why={'It works better, because the voltage is higher.': 'A voltage higher than the rating is not safe.', 'The current through it is too small, so it will not work.': 'A higher voltage gives a larger current, not a smaller one.',
           'Nothing happens, because the voltage rating is only a guide.': 'The voltage rating is the voltage the appliance is designed for.'})
    T('c5-x3', 'c5-exit', 'The current through an LED light bulb is 0.05 A when the voltage across it is 230 V. What is its power?', ['4600 W', '11.5 W', '0.0002 W', '230 W'], '11.5 W',
      'P = IV = 0.05 × 230 = 11.5 W.', obj='LOl',
      why={'4600 W': 'You divided 230 by 0.05. Multiply.', '0.0002 W': 'You divided 0.05 by 230. Multiply.', '230 W': 'That is the voltage. Multiply by the current.'})
    T('c5-x4', 'c5-exit', 'The heater switches of Apollo 13 were rated for 28 V but were used at 65 V. What happened to the current passing through the switches?',
      ['It became too large.', 'It became zero.', 'It stayed the same.', 'It became too small.'], 'It became too large.',
      'If a component is used with a higher voltage than its rating, the current passing through it is too large and may damage it.', obj='LOk',
      why={'It became zero.': 'The switches welded shut, so current kept passing.', 'It stayed the same.': 'A higher voltage gives a larger current.', 'It became too small.': 'A higher voltage gives a larger current, not a smaller one.'})

def order(COM):
    return [('welcome', 'Electricity', []),
            ('c5-starter', "Let's see what you remember from Chapter 1 :D", ['c5-st1', 'c5-st2']),
            ('mode-investigate', 'How did one switch nearly lose Apollo 13?', []),
            ('c5-label', 'Where are the ratings on the label?', ['c5-la1', 'c5-la2']),
            ('c5-volt', 'What does the voltage rating tell us?', ['c5-vo1', 'c5-vo2']),
            ('c5-rate', 'What does the power rating tell us?', ['c5-ra1', 'c5-ra2', 'c5-ra3']),
            ('c5-lab-ratings', 'What happens when you plug in the wrong appliance?', []),
            ('c5-comic-dryer', COM['c5-comic-dryer']['h1'], []),
            ('c5-piv', 'How do we calculate electrical power?', ['c5-pi1', 'c5-pi2']),
            ('c5-lab-bench', 'Can you predict the power from the meters?', []),
            ('c5-calc1', 'What is the power of the lamp?', ['c5-c1a', 'c5-c1b', 'c5-c1c', 'c5-c1d', 'c5-c1e']),
            ('c5-calc2', 'What is the current through the appliance?', ['c5-c2a', 'c5-c2b', 'c5-c2c']),
            ('c5-calc3', 'How much energy does the fan convert?', ['c5-c3a', 'c5-c3b', 'c5-c3c']),
            ('c5-comic-joule', COM['c5-comic-joule']['h1'], []),
            ('c5-notes', NOTES['heading'], [c['id'] for c in NOTES['cards']]),
            ('c5-exit', "Can you answer today's question now?", QUIZ)]
