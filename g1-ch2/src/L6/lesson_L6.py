"""G1 Chapter 2 Lesson 6: How can we reduce our electricity usage? Settings, Hub tasks and slide order."""
TOPIC = 'g1c2-l6'
TITLE = 'Chapter 2 · Electricity · Lesson 6 · How can we reduce our electricity usage?'
FILE = 'G1-Ch2-L6.html'
START, EXIT = 'c6-starter', 'c6-exit'
REPL = {'__HDB__': 'hdbnight', '__AIRCON__': 'aircon'}
def text(PH):
    cr = []
    for k in ('hdbnight', 'aircon'):
        if PH[k]['credit'] not in cr: cr.append(PH[k]['credit'])
    return {'__COVERCREDIT__': PH['hdbnight']['credit'], '__STORYCREDIT__': '. '.join(c.rstrip('.') for c in cr)}
LABPH = ['meter', 'aircon']
QUIZ = ['c6-x1', 'c6-x2', 'c6-x3', 'c6-x4']
SEG = [['mode-investigate', 'Why did electricity bills jump in 2020?', 'spiral'],
       ['sx-c6-p1', 'How do we calculate the cost of using electricity?', 'barred'],
       ['sx-c6-p2', 'How can we reduce electrical energy wastage?', 'ring'],
       ['c6-notes', 'What have you learnt today?', 'elliptical']]
SORT = [('Switching off the fan when you leave the room', 'Reduces'), ('Buying a 5-tick refrigerator in place of a 2-tick one', 'Reduces'),
        ('Leaving the air-conditioner on with the windows open', 'Does not'), ('Hanging clothes to dry in place of using a dryer', 'Reduces'),
        ('Changing old light bulbs to LED light bulbs', 'Reduces'), ('Leaving the lights on in an empty classroom', 'Does not')]

def _drawing():
    """Notes drawing: energy = power × time with numbered parts, and an energy label with ticks (4). No live values."""
    S = '#15151B'
    def badge(x, y, n): return '<circle cx="%d" cy="%d" r="14" fill="#12163A"/><text x="%d" y="%d" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="800" font-size="18" fill="#fff">%d</text>' % (x, y, x, y + 6, n)
    def t(x, y, s, size=17, w=700): return '<text x="%d" y="%d" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="%d" font-size="%d" fill="%s">%s</text>' % (x, y, w, size, S, s)
    b = '<rect x="0" y="0" width="300" height="330" rx="18" fill="#FBF6EA"/>'
    b += t(150, 60, 'Energy  =  Power  ×  Time', 22, 800) + badge(60, 92, 1) + badge(150, 92, 2) + badge(240, 92, 3)
    b += '<path d="M90 160 A60 60 0 0 1 210 160 V250 H90 Z" fill="#FFE27A" stroke="%s" stroke-width="2.6"/>' % S
    for i in range(5): b += '<path d="M%d 200 l7 8 l12 -16" fill="none" stroke="#2E8B57" stroke-width="5" stroke-linecap="round"/>' % (100 + i * 21)
    b += t(150, 238, 'ENERGY LABEL', 13, 800) + badge(230, 150, 4)
    return '<svg class="nc-cut" viewBox="0 0 300 330" role="img" aria-label="The formula energy = power × time with energy (1), power (2) and time (3) numbered, and an energy label with five ticks (4).">%s</svg>' % b

NOTES = {
 'id': 'c6-notes', 'module': 'Chapter 2 · Lesson 6', 'source': 'Textbook pp. 47 to 49 | outcomes (m) to (o)', 'obj': 'LOm',
 'heading': 'How do we work out and cut the cost of electricity?',
 'ask': 'Tap the unit or word that each card describes.',
 'cue': 'Tap one chip on each card',
 'chips': ['kW h', 'kW', 'h', 'More ticks'],
 'photo': 'meter', 'photo_alt': 'A household electricity meter',
 'credit': '', 'drawing': _drawing(),
 'cards': [
  {'id': 'c6-n-e', 'title': 'Number 1: energy', 'what': 'The unit of electrical energy on a bill.', 'ans': ['kW h'],
   'question': 'State the unit of electrical energy used on an electricity bill.',
   'good': 'Correct. Electrical energy on a bill is given in kilowatt-hours (kW h).',
   'hint': 'Not yet. Which unit did the bill use for 411?',
   'model': 'The kilowatt-hour (kW h).'},
  {'id': 'c6-n-p', 'title': 'Number 2: power', 'what': 'The unit of power in this formula.', 'ans': ['kW'],
   'question': 'In energy (kW h) = power × time, state the unit of power.',
   'good': 'Correct. The power is in kilowatts (kW). 1 kW = 1000 W.',
   'hint': 'Not yet. What did you change 2000 W into for the hair dryer?',
   'model': 'The power is in kilowatts (kW).'},
  {'id': 'c6-n-t', 'title': 'Number 3: time', 'what': 'The unit of time in this formula.', 'ans': ['h'],
   'question': 'In energy (kW h) = power × time, state the unit of time.',
   'good': 'Correct. The time is in hours (h).',
   'hint': 'Not yet. What did you change 15 minutes into for the hair dryer?',
   'model': 'The time is in hours (h).'},
  {'id': 'c6-n-l', 'title': 'Number 4: the energy label', 'what': 'This shows higher energy efficiency.', 'ans': ['More ticks'],
   'question': 'State what on an energy label shows that an appliance has a higher energy efficiency.',
   'good': 'Correct. An appliance with more ticks on its energy label has higher energy efficiency.',
   'hint': 'Not yet. Which air-conditioner wasted less, A with 2 ticks or B with 5 ticks?',
   'model': 'More ticks on the energy label.'}]}

def tasks(T):
    T('c6-st1', 'c6-starter', 'State the power of a 500 W rice cooker in kilowatts (kW). [1]', correct=0.5, kind='number', unit='kW', obj='LOm', model='500 ÷ 1000 = 0.5 kW')
    T('c6-st2', 'c6-starter', 'An electricity bill shows a usage of 411 kW h for the month. A student says the kW h measures how fast the family uses electricity. Explain whether you agree. [2]',
      kind='written', obj='LOn', model='I do not agree. The kilowatt-hour is a unit of electrical energy. It measures how much electrical energy was used, not how fast it was used.')
    T('c6-kw1', 'c6-kwh', 'A 2 kW water heater is switched on for 5 hours. Calculate the electrical energy it uses, in kilowatt-hours (kW h). [1]', correct=10, kind='number', unit='kW h', obj='LOm', model='2 × 5 = 10 kW h')
    T('c6-kw2', 'c6-kwh', 'The water heater uses 10 kW h and 1 kW h costs $0.20. Calculate the cost, in dollars ($). [1]', correct=2, kind='number', unit='$', obj='LOm', model='0.20 × 10 = $2.00')
    T('c6-kw3', 'c6-kwh', 'Which quantity is measured in kilowatt-hours (kW h)?', ['Power', 'Electrical energy', 'Current', 'Voltage'], 'Electrical energy', obj='LOm')
    T('c6-c1a', 'c6-calc1', 'A 1.2 kW air-conditioner is used for 8 hours. Calculate the electrical energy used, in kilowatt-hours (kW h).', correct=9.6, kind='number', unit='kW h', obj='LOm', model='1.2 × 8 = 9.6 kW h')
    T('c6-c1b', 'c6-calc1', 'The air-conditioner uses 9.6 kW h and 1 kW h costs $0.2859. Calculate the cost to the nearest cent, in dollars ($). [1]', correct=2.74, kind='number', unit='$', obj='LOm', model='0.2859 × 9.6 = 2.74464, so $2.74')
    T('c6-c1c', 'c6-calc1', 'A 0.05 kW fan is switched on for 10 hours. Calculate the electrical energy it uses, in kilowatt-hours (kW h). [1]', correct=0.5, kind='number', unit='kW h', obj='LOm', model='0.05 × 10 = 0.5 kW h')
    T('c6-c2a', 'c6-calc2', 'State the power of a 2000 W hair dryer in kilowatts (kW).', correct=2, kind='number', unit='kW', obj='LOm')
    T('c6-c2b', 'c6-calc2', 'State 15 minutes in hours (h).', correct=0.25, kind='number', unit='h', obj='LOm')
    T('c6-c2c', 'c6-calc2', 'A 2000 W hair dryer is used for 15 minutes. Calculate the electrical energy used, in kilowatt-hours (kW h). [2]', correct=0.5, kind='number', unit='kW h', obj='LOm', model='2 kW × 0.25 h = 0.5 kW h')
    T('c6-bi1', 'c6-bill', 'A bill shows usage 411 kW h, rate 0.1922 and amount $79.00. What is the electricity usage?', ['$79.00', '411 kW h', '0.1922', '411 kW'], '411 kW h', obj='LOn')
    T('c6-bi2', 'c6-bill', 'A bill shows usage 411 kW h at a rate of $0.1922 per kW h. Which calculation gives the amount?', ['411 ÷ 0.1922', '411 × 0.1922', '411 + 0.1922', '0.1922 ÷ 411'], '411 × 0.1922', obj='LOn')
    T('c6-c3a', 'c6-calc3', 'A bill shows a usage of 300 kW h at $0.2859 per kW h. Calculate the amount, in dollars ($). [1]', correct=85.77, kind='number', unit='$', obj='LOn', model='0.2859 × 300 = $85.77')
    T('c6-c3b', 'c6-calc3', 'A bill shows a usage of 400 kW h at $0.2859 per kW h. Calculate the amount, in dollars ($). [1]', correct=114.36, kind='number', unit='$', obj='LOn', model='0.2859 × 400 = $114.36')
    T('c6-wa1', 'c6-waste', 'Which statement explains why we should reduce electrical energy wastage?',
      ['To make the current in our homes larger', 'To reduce the cost of electricity and conserve fossil fuels', 'To increase the voltage of the mains supply', 'To make appliances heat up faster'],
      'To reduce the cost of electricity and conserve fossil fuels', obj='LOo')
    T('c6-wa2', 'c6-waste', 'Two air-conditioners cool a room equally well. A has 2 ticks and B has 5 ticks on its energy label. Which statement is correct?',
      ['A has higher energy efficiency, so it wastes less.', 'Both waste the same, because they cool equally well.', 'B has higher energy efficiency, so it wastes less.', 'B uses more electrical energy, because it has more ticks.'],
      'B has higher energy efficiency, so it wastes less.', obj='LOo')
    T('c6-wa3', 'c6-waste', 'State two ways a family can reduce electrical energy wastage at home. [2]', kind='written', obj='LOo',
      model='Reduce the use of electrical appliances, such as switching off fans and lights when leaving a room. Use electrical appliances that use less electrical energy, such as appliances with more ticks on their energy labels.')
    for i, (c, b) in enumerate(SORT):
        T('c6-sort-%d' % (i + 1), 'c6-sorter', 'Does this reduce electrical energy wastage? ' + c, ['Reduces', 'Does not'], b, obj='LOo')
    T('c6-x1', 'c6-exit', 'Which quantity does an electricity meter at home record in kilowatt-hours (kW h)?', ['The power of the appliances', 'The current in the wires', 'The electrical energy used', 'The voltage of the supply'],
      'The electrical energy used', 'The kilowatt-hour is a unit of electrical energy.', obj='LOn',
      why={'The power of the appliances': 'Power is in watts or kilowatts. The kW h is a unit of energy.', 'The current in the wires': 'Current is in amperes.', 'The voltage of the supply': 'Voltage is in volts.'})
    T('c6-x2', 'c6-exit', 'A 0.5 kW rice cooker is used for 2 hours. 1 kW h costs $0.2859. What is the cost, to the nearest cent?', ['$0.29', '$0.57', '$0.14', '$2.86'], '$0.29',
      'Energy = 0.5 × 2 = 1 kW h. Cost = 0.2859 × 1 = $0.29.', obj='LOm',
      why={'$0.57': 'You used 2 kW h. 0.5 kW × 2 h = 1 kW h.', '$0.14': 'You used 0.5 kW h. Multiply the power by the time first.', '$2.86': 'Check the decimal point. 0.2859 × 1 = 0.2859.'})
    T('c6-x3', 'c6-exit', 'Which refrigerator should a family buy to reduce electrical energy wastage?', ['One with 1 tick', 'One with 2 ticks', 'One with 3 ticks', 'One with 5 ticks'], 'One with 5 ticks',
      'An appliance with more ticks on its energy label has higher energy efficiency.', obj='LOo',
      why={'One with 1 tick': 'Fewer ticks means lower energy efficiency.', 'One with 2 ticks': 'A refrigerator with more ticks wastes less.', 'One with 3 ticks': 'There is a refrigerator with more ticks.'})
    T('c6-x4', 'c6-exit', 'During the circuit breaker in 2020, many families’ electricity bills increased. Which statement explains this?',
      ['The cost of 1 kW h was doubled.', 'More electrical energy was used at home.', 'The mains voltage was raised.', 'Appliances had higher power ratings.'],
      'More electrical energy was used at home.', 'Families used appliances at home for longer, so they used more kW h of electrical energy.', obj='LOn',
      why={'The cost of 1 kW h was doubled.': 'The usage in kW h went up, not the price.', 'The mains voltage was raised.': 'The mains voltage stayed at 230 V.', 'Appliances had higher power ratings.': 'The same appliances were used for more hours.'})

def order(COM):
    return [('welcome', 'Electricity', []),
            ('c6-starter', "Let's see what you remember from Lesson 5 :D", ['c6-st1', 'c6-st2']),
            ('mode-investigate', 'Why did electricity bills jump in 2020?', []),
            ('c6-kwh', 'What is a kilowatt-hour?', ['c6-kw1', 'c6-kw2', 'c6-kw3']),
            ('c6-calc1', 'How much does a night of air-conditioning cost?', ['c6-c1a', 'c6-c1b', 'c6-c1c']),
            ('c6-calc2', 'How much energy does a hair dryer use?', ['c6-c2a', 'c6-c2b', 'c6-c2c']),
            ('c6-bill', 'What does an electricity bill tell us?', ['c6-bi1', 'c6-bi2']),
            ('c6-calc3', 'What is the cost of a month of electricity?', ['c6-c3a', 'c6-c3b']),
            ('c6-lab-bill', 'Can you work out the Tan family’s bill?', []),
            ('c6-comic-plant', COM['c6-comic-plant']['h1'], []),
            ('c6-waste', 'Why should we reduce electrical energy wastage?', ['c6-wa1', 'c6-wa2', 'c6-wa3']),
            ('c6-lab-bill2', 'Can you cut the bill with only three changes?', []),
            ('c6-sorter', 'Does each action reduce electrical energy wastage?', ['c6-sort-%d' % i for i in range(1, 7)]),
            ('c6-comic-ticks', COM['c6-comic-ticks']['h1'], []),
            ('c6-notes', NOTES['heading'], [c['id'] for c in NOTES['cards']]),
            ('c6-exit', "Can you answer today's question now?", QUIZ)]
