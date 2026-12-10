"""G1 Chapter 2 Lesson 4: Why are our homes wired in parallel? Settings, Hub tasks and slide order."""
TOPIC = 'g1c2-l4'
TITLE = 'Chapter 2 · Electricity · Lesson 4 · Why are our homes wired in parallel?'
FILE = 'G1-Ch2-L4.html'
START, EXIT = 'c4-starter', 'c4-exit'
REPL = {'__PEARL__': 'pearlstreet', '__EDISON__': 'edison'}
def text(PH):
    cr = []
    for k in ('pearlstreet', 'edison'):
        if PH[k]['credit'] not in cr: cr.append(PH[k]['credit'])
    return {'__COVERCREDIT__': PH['pearlstreet']['credit'], '__STORYCREDIT__': '. '.join(c.rstrip('.') for c in cr)}
LABPH = ['resistor', 'kitchen']
QUIZ = ['c4-x1', 'c4-x2', 'c4-x3', 'c4-x4']
SEG = [['mode-investigate', 'How did Edison light up New York?', 'spiral'],
       ['sx-c4-p1', 'What happens to the effective resistance when we add more resistors?', 'barred'],
       ['sx-c4-p2', 'Why are household appliances connected in parallel?', 'ring'],
       ['c4-notes', 'What have you learnt today?', 'elliptical']]

def _drawing():
    """Notes drawing: a mains supply with three appliance branches (1 to 3), each with its own switch, and a fuse (4) on the supply. No values."""
    S = '#15151B'
    def w(p): return '<path d="M%s" stroke="%s" stroke-width="3" fill="none" stroke-linejoin="round"/>' % ('L'.join('%d %d' % q for q in p), S)
    def badge(x, y, n): return '<circle cx="%d" cy="%d" r="14" fill="#12163A"/><text x="%d" y="%d" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="800" font-size="18" fill="#fff">%d</text>' % (x, y, x, y + 6, n)
    def box(x, y, t): return '<rect x="%d" y="%d" width="86" height="34" rx="7" fill="#fff" stroke="%s" stroke-width="2.6"/><text x="%d" y="%d" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="700" font-size="14" fill="%s">%s</text>' % (x, y - 17, S, x + 43, y + 5, S, t)
    b = '<rect x="0" y="0" width="300" height="330" rx="18" fill="#FBF6EA"/>'
    b += '<rect x="20" y="40" width="64" height="34" rx="7" fill="#DDE2F4" stroke="%s" stroke-width="2.6"/><text x="52" y="62" text-anchor="middle" font-family="Nunito Sans" font-weight="800" font-size="14" fill="%s">Mains</text>' % (S, S)
    b += w([(84, 57), (110, 57)]) + '<rect x="110" y="50" width="30" height="14" fill="#fff" stroke="%s" stroke-width="2.6"/><path d="M110 57H140" stroke="%s" stroke-width="2"/>' % (S, S) + w([(140, 57), (180, 57), (180, 290)]) + w([(52, 74), (52, 300), (270, 300), (270, 120)])
    for i, (y, t) in enumerate([(120, 'Kettle'), (190, 'Rice cooker'), (260, 'Fridge')]):
        b += '<circle cx="180" cy="%d" r="4" fill="%s"/>' % (y, S) + w([(180, y), (200, y)]) + '<circle cx="204" cy="%d" r="3" fill="#fff" stroke="%s" stroke-width="2"/><path d="M206 %dL222 %d" stroke="%s" stroke-width="2.6"/>' % (y, S, y - 1, y - 10, S)
        b += box(170 - 140, y, t) if False else ''
        b += '<text x="240" y="%d" text-anchor="middle" font-family="Nunito Sans" font-weight="700" font-size="13" fill="%s">%s</text>' % (y - 14, S, t) + w([(226, y), (270, y)])
    b += badge(155, 120, 1) + badge(155, 190, 2) + badge(155, 260, 3) + badge(125, 30, 4)
    return '<svg class="nc-cut" viewBox="0 0 300 330" role="img" aria-label="The mains supply with a fuse (4) and three appliances, a kettle (1), a rice cooker (2) and a refrigerator (3), each on its own branch with its own switch.">%s</svg>' % b

NOTES = {
 'id': 'c4-notes', 'module': 'Chapter 2 · Lesson 4', 'source': 'Textbook pp. 41 to 42 | outcomes (h) to (j)', 'obj': 'LOj',
 'heading': 'What happens in a home wired in parallel?',
 'ask': 'Tap the word that completes each card.',
 'cue': 'Tap one word on each card',
 'chips': ['Increases', 'Decreases', 'Parallel', 'Series'],
 'photo': 'kitchen', 'photo_alt': 'A home kitchen with a kettle and a rice cooker on the counter',
 'credit': '', 'drawing': _drawing(),
 'cards': [
  {'id': 'c4-n-home', 'title': 'Branches 1, 2 and 3', 'what': 'Household appliances are connected in ___.', 'ans': ['Parallel'],
   'question': 'State how household appliances are usually connected.',
   'good': 'Correct. Household appliances are usually connected in parallel, so each one can be switched on and off individually.',
   'hint': 'Not yet. Can the kettle be switched off while the refrigerator keeps working?',
   'model': 'Household appliances are usually connected in parallel.'},
  {'id': 'c4-n-torch', 'title': 'A torch', 'what': 'Its cells, switch and lamp are connected in ___.', 'ans': ['Series'],
   'question': 'State how the cells, switch and lamp of a torch are connected.',
   'good': 'Correct. The cells, switch and lamp of a torch are in a single path, so they are connected in series.',
   'hint': 'Not yet. How many paths are there inside a torch?',
   'model': 'The cells, switch and lamp of a torch are connected in series.'},
  {'id': 'c4-n-par', 'title': 'A fourth branch', 'what': 'When one more appliance is added in parallel, the effective resistance ___.', 'ans': ['Decreases'],
   'question': 'State what happens to the effective resistance when the number of resistors connected in parallel increases.',
   'good': 'Correct. When the number of resistors connected in parallel increases, the effective resistance decreases.',
   'hint': 'Not yet. Did the multimeter read more or less than 100 Ω for two resistors in parallel?',
   'model': 'When the number of resistors connected in parallel increases, the effective resistance decreases.'},
  {'id': 'c4-n-ser', 'title': 'Resistors in a line', 'what': 'When one more resistor is added in series, the effective resistance ___.', 'ans': ['Increases'],
   'question': 'State what happens to the effective resistance when the number of resistors connected in series increases.',
   'good': 'Correct. When the number of resistors connected in series increases, the effective resistance increases.',
   'hint': 'Not yet. In series, how many resistors must the current pass through?',
   'model': 'When the number of resistors connected in series increases, the effective resistance increases.'}]}

def tasks(T):
    T('c4-st1', 'c4-starter', 'Two lamps are connected in parallel to a 3.0 V battery. Which statement about the voltage across the lamps is correct?',
      ['Each lamp has 1.5 V across it.', 'Each lamp has 3.0 V across it.', 'The first lamp has 3.0 V and the second has 0 V.', 'Each lamp has 6.0 V across it.'], 'Each lamp has 3.0 V across it.', obj='LOg')
    T('c4-st2', 'c4-starter', 'Suggest one problem if all the lamps in your classroom were connected in series. [1]', kind='written', obj='LOj',
      model='If one lamp breaks or is switched off, the circuit is opened and every other lamp goes out.')
    T('c4-ef1', 'c4-eff', 'One more identical resistor is connected in series. What happens to the effective resistance?', ['It decreases.', 'It stays the same.', 'It increases.', 'It becomes zero.'], 'It increases.', obj='LOh')
    T('c4-ef2', 'c4-eff', 'One more identical resistor is connected in parallel. What happens to the effective resistance?', ['It increases.', 'It decreases.', 'It stays the same.', 'It doubles.'], 'It decreases.', obj='LOi')
    T('c4-ef3', 'c4-eff', 'Which arrangement of identical resistors has the lowest effective resistance?', ['Three resistors in series', 'One resistor alone', 'Two resistors in series', 'Three resistors in parallel'], 'Three resistors in parallel', obj='LOi')
    T('c4-ef4', 'c4-eff', 'More identical resistors are connected in parallel to a battery. Explain why the current through the battery increases. [2]', kind='written', obj='LOi',
      model='When the number of resistors connected in parallel increases, the effective resistance decreases. The lower the resistance in a circuit, the higher the current, so the current through the battery increases.')
    T('c4-ho1', 'c4-home', 'The cells, switch and lamp of a torch are connected in a single path. One cell is taken out. What happens to the lamp?',
      ['It stays lit, because the other cell still works.', 'It goes out, because the circuit is opened.', 'It becomes brighter, because there is less resistance.', 'It stays lit, because the switch is closed.'],
      'It goes out, because the circuit is opened.', obj='LOb')
    T('c4-ho2', 'c4-home', 'In a kitchen, the kettle is switched off. What happens to the rice cooker and the refrigerator?',
      ['They switch off too, because the circuit is opened.', 'They keep working, because each is on its own path.', 'They work harder, because more current is left for them.', 'They keep working, because the kettle was in series with them.'],
      'They keep working, because each is on its own path.', obj='LOj')
    T('c4-ho3', 'c4-home', 'The refrigerator in a flat becomes faulty and stops working. Why do the other appliances keep working?',
      ['The refrigerator is in series with them.', 'The other appliances have their own cells.', 'Each appliance is on a separate branch.', 'The fuse makes the other appliances work.'],
      'Each appliance is on a separate branch.', obj='LOj')
    T('c4-ho4', 'c4-home', 'Explain two advantages of connecting household appliances in parallel. [2]', kind='written', obj='LOj',
      model='Each appliance can be switched on and off individually. When one appliance is faulty, the other appliances are not affected.')
    T('c4-x1', 'c4-exit', 'Two identical 100 Ω resistors are connected in parallel. Which statement about their effective resistance is correct?',
      ['It is 200 Ω.', 'It is 100 Ω.', 'It is more than 100 Ω.', 'It is less than 100 Ω.'], 'It is less than 100 Ω.',
      'When the number of resistors connected in parallel increases, the effective resistance decreases.', obj='LOi',
      why={'It is 200 Ω.': 'That is two resistors in series.', 'It is 100 Ω.': 'The second resistor gives the current another path.', 'It is more than 100 Ω.': 'Resistors in series increase the effective resistance, not resistors in parallel.'})
    T('c4-x2', 'c4-exit', 'Which statement explains why the rice cooker in a home can be switched off while the lights stay on?',
      ['The appliances are connected in series.', 'The appliances are connected in parallel.', 'The rice cooker has a fuse.', 'The lights have a higher resistance.'],
      'The appliances are connected in parallel.', 'Household appliances are connected in parallel, so each appliance can be switched on and off individually.', obj='LOj',
      why={'The appliances are connected in series.': 'In series, switching off the rice cooker would open the circuit for everything.', 'The rice cooker has a fuse.': 'A fuse breaks a circuit when the current is too large.', 'The lights have a higher resistance.': 'Resistance does not decide this. Count the paths.'})
    T('c4-x3', 'c4-exit', 'How are the cells, switch and lamp inside a torch connected?', ['In parallel', 'In series', 'Each on its own branch', 'With the lamp across the cells only'], 'In series',
      'The cells, switch and lamp of a torch are connected in series, in a single path.', obj='LOb',
      why={'In parallel': 'There is only one path in a torch.', 'Each on its own branch': 'Separate branches would be a parallel circuit.', 'With the lamp across the cells only': 'The switch is in the same single path as the lamp.'})
    T('c4-x4', 'c4-exit', 'At Pearl Street in 1882, each of Edison’s lamps could be switched on or off without affecting the others. Which type of circuit did Edison use?',
      ['A series circuit', 'An open circuit', 'A parallel circuit', 'A circuit with one switch for all the lamps'], 'A parallel circuit',
      'Each lamp was on its own branch, so Edison used parallel circuits.', obj='LOj',
      why={'A series circuit': 'In series, switching off one lamp would turn off every lamp.', 'An open circuit': 'No current passes in an open circuit.', 'A circuit with one switch for all the lamps': 'Each lamp had its own switch.'})

def order(COM):
    return [('welcome', 'Electricity', []),
            ('c4-starter', "Let's see what you remember from Lesson 3 :D", ['c4-st1', 'c4-st2']),
            ('mode-investigate', 'How did Edison light up New York?', []),
            ('c4-eff', 'What happens to the effective resistance?', ['c4-ef1', 'c4-ef2', 'c4-ef3', 'c4-ef4']),
            ('c4-lab-eff', 'What does each new resistor do?', []),
            ('c4-comic-slow', COM['c4-comic-slow']['h1'], []),
            ('c4-home', 'Why are appliances at home connected in parallel?', ['c4-ho1', 'c4-ho2', 'c4-ho3', 'c4-ho4']),
            ('c4-lab-flat', 'Can you wire a whole flat?', []),
            ('c4-comic-flat', COM['c4-comic-flat']['h1'], []),
            ('c4-notes', NOTES['heading'], [c['id'] for c in NOTES['cards']]),
            ('c4-exit', "Can you answer today's question now?", QUIZ)]
