"""K326 Chapter 2 Lesson 2: How do we measure how quickly velocity changes? Settings and slide order for build_k2.py."""
TOPIC = 'g3c-ch2-l2'
TITLE = 'Chapter 2 · Kinematics · Lesson 2 · How do we measure how quickly velocity changes?'
FILE = 'K326-Ch2-L2.html'
START, EXIT = 'm2-starter', 'm2-exit'
REPL = {'__SONICWIND__': 'sonicwind', '__SEATBELT__': 'seatbelt'}
def text(PH):
    cr = []
    for k in ('sonicwind', 'seatbelt'):
        if PH[k]['credit'] not in cr: cr.append(PH[k]['credit'])
    return {'__COVERCREDIT__': PH['sonicwind']['credit'], '__STORYCREDIT__': '. '.join(c.rstrip('.') for c in cr)}
LABPH = ['dragster', 'trafficlight']
SEG = [['mode-investigate', 'How fast can a person stop and survive?', 'spiral'],
       ['sx-m2-p1', 'What does an acceleration of 5 m/s² actually mean?', 'barred'],
       ['sx-m2-p2', 'What does a negative acceleration mean?', 'ring'],
       ['m2-notes', 'What have you learnt today?', 'elliptical']]

def _drawing():
    """Notes drawing: four velocity ladders, one per card. 1 an arrow of acceleration, 2 equal steps, 3 unequal steps, 4 steps going down. No values."""
    S = '#15151B'
    def badge(x, y, n): return '<circle cx="%d" cy="%d" r="15" fill="#12163A"/><text x="%d" y="%d" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="800" font-size="19" fill="#fff">%d</text>' % (x, y, x, y + 7, n)
    def bars(x0, y0, hs, c):
        return ''.join('<rect x="%d" y="%d" width="22" height="%d" rx="3" fill="%s"/>' % (x0 + i * 28, y0 - h, h, c) for i, h in enumerate(hs))
    b = '<rect x="0" y="0" width="300" height="330" rx="18" fill="#FBF6EA"/>'
    b += '<path d="M30 90 L 120 90" stroke="#3A44C8" stroke-width="7"/><path d="M136 90 L 114 77 L 114 103 Z" fill="#3A44C8"/>'
    b += '<rect x="30" y="40" width="50" height="26" rx="6" fill="#fff" stroke="%s" stroke-width="3"/>' % S
    b += bars(170, 130, [20, 45, 70, 95], '#3A44C8')
    b += bars(30, 290, [40, 70, 88, 96], '#2E8B57')
    b += bars(170, 290, [95, 70, 45, 20], '#C2410C')
    b += badge(150, 40, 1) + badge(285, 30, 2) + badge(145, 190, 3) + badge(285, 190, 4)
    return '<svg class="nc-cut" viewBox="0 0 300 330" role="img" aria-label="Four drawings: an arrow (1), bars that grow by equal steps (2), bars that grow by smaller and smaller steps (3) and bars that get shorter (4)">%s</svg>' % b

NOTES = {
 'id': 'm2-notes', 'module': 'Chapter 2 · Lesson 2', 'source': 'Notes 2.1, paragraphs 15 to 28 | outcomes (c) and (d)', 'obj': 'LOc',
 'heading': 'Which word goes with each drawing?',
 'ask': 'Tap the word that completes each card.',
 'cue': 'Tap one word on each card',
 'chips': ['Acceleration', 'Uniform', 'Non-uniform', 'Deceleration'],
 'photo': 'speedometer', 'photo_alt': 'The speedometer of a car',
 'credit': '', 'drawing': _drawing(),
 'cards': [
  {'id': 'm2-n-a', 'title': 'Drawing 1: the arrow', 'what': 'The rate of change of velocity.', 'ans': ['Acceleration'],
   'question': 'Name the quantity that is the rate of change of velocity.',
   'good': 'Correct. Acceleration is the rate of change of velocity. Its SI unit is m/s².',
   'hint': 'Not yet. Which quantity is measured in m/s²?',
   'model': 'Acceleration is the rate of change of velocity.'},
  {'id': 'm2-n-u', 'title': 'Drawing 2: equal steps', 'what': 'The velocity changes by the same amount every second.', 'ans': ['Uniform'],
   'question': 'State the word for an acceleration in which the velocity changes by the same amount every second.',
   'good': 'Correct. When the velocity changes by the same amount every second, the acceleration is uniform.',
   'hint': 'Not yet. Are the steps the same size every second?',
   'model': 'When the velocity changes by the same amount every second, the acceleration is uniform.'},
  {'id': 'm2-n-nu', 'title': 'Drawing 3: unequal steps', 'what': 'The velocity changes by different amounts every second.', 'ans': ['Non-uniform'],
   'question': 'State the word for an acceleration in which the velocity changes by different amounts every second.',
   'good': 'Correct. When the velocity changes by different amounts every second, the acceleration is non-uniform.',
   'hint': 'Not yet. Are the steps the same size every second?',
   'model': 'When the velocity changes by different amounts every second, the acceleration is non-uniform.'},
  {'id': 'm2-n-d', 'title': 'Drawing 4: steps going down', 'what': 'A negative acceleration. The object slows down.', 'ans': ['Deceleration'],
   'question': 'Name the negative acceleration of an object that is slowing down.',
   'good': 'Correct. A deceleration is a negative acceleration. The velocity and the acceleration are in opposite directions.',
   'hint': 'Not yet. What do we call slowing down?',
   'model': 'A deceleration is a negative acceleration, so the object slows down.'}]}

ORDER = [('welcome', 'Kinematics'),
         ('m2-starter', "Let's see what you remember from Lesson 1 :D"),
         ('mode-investigate', 'How fast can a person stop and survive?'),
         ('m2-acc', 'What does an acceleration of 5 m/s² actually mean?'),
         ('m2-lab-accel', 'How does the velocity change every second?'),
         ('m2-calc1', 'How do we calculate an acceleration?'),
         ('COMIC:m2-comic-rev', ''),
         ('m2-neg', 'What does a negative acceleration mean?'),
         ('m2-calc2', 'How do we find a velocity from an acceleration?'),
         ('m2-lab-brake', 'Can you stop the car at the traffic light?'),
         ('m2-sort', 'Speeding up, slowing down or constant velocity?'),
         ('COMIC:m2-comic-brake', ''),
         ('NOTES', ''),
         ('m2-exit', "Can you answer today's question now?")]
