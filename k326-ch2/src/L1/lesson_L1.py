"""K326 Chapter 2 Lesson 1: What is the difference between speed and velocity? Settings and slide order for build_k2.py.
The Hub tasks are read from content.js by tools/xtasks.js, so each question is written once."""
TOPIC = 'g3c-ch2-l1'
TITLE = 'Chapter 2 · Kinematics · Lesson 1 · What is the difference between speed and velocity?'
FILE = 'K326-Ch2-L1.html'
START, EXIT = 'm1-starter', 'm1-exit'
REPL = {'__ROBIN__': 'robin', '__COMPASS__': 'compass'}
def text(PH):
    cr = []
    for k in ('robin', 'compass'):
        if PH[k]['credit'] not in cr: cr.append(PH[k]['credit'])
    return {'__COVERCREDIT__': PH['robin']['credit'], '__STORYCREDIT__': '. '.join(c.rstrip('.') for c in cr)}
LABPH = ['track400', 'speedometer']
SEG = [['mode-investigate', 'How did a pilot end up in the wrong country?', 'spiral'],
       ['sx-m1-p1', 'What is the difference between distance and displacement?', 'barred'],
       ['sx-m1-p2', 'What is the difference between speed and velocity?', 'ring'],
       ['m1-notes', 'What have you learnt today?', 'elliptical']]

def _drawing():
    """Notes drawing: a winding path from A to B (1), the straight arrow from A to B (2), a speedometer (3) and an arrow with a speed (4). No values."""
    S = '#15151B'
    def badge(x, y, n): return '<circle cx="%d" cy="%d" r="15" fill="#12163A"/><text x="%d" y="%d" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="800" font-size="19" fill="#fff">%d</text>' % (x, y, x, y + 7, n)
    def lab(x, y, t): return '<text x="%d" y="%d" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="800" font-size="20" fill="%s">%s</text>' % (x, y, S, t)
    b = '<rect x="0" y="0" width="300" height="330" rx="18" fill="#FBF6EA"/>'
    b += '<path d="M40 150 C 60 40, 130 40, 150 110 S 230 190, 260 100" stroke="%s" stroke-width="4" fill="none" stroke-dasharray="9 7"/>' % S
    b += '<path d="M40 150 L 248 103" stroke="#3A44C8" stroke-width="5"/><path d="M262 100 L 244 94 L 248 112 Z" fill="#3A44C8"/>'
    b += '<circle cx="40" cy="150" r="8" fill="%s"/>' % S + lab(30, 180, 'A') + '<circle cx="262" cy="100" r="8" fill="%s"/>' % S + lab(275, 80, 'B')
    b += '<circle cx="90" cy="265" r="42" fill="#fff" stroke="%s" stroke-width="4"/><path d="M90 265 L 116 240" stroke="#C2410C" stroke-width="5" stroke-linecap="round"/>' % S
    b += '<path d="M170 265 L 260 265" stroke="#3A44C8" stroke-width="6"/><path d="M276 265 L 256 254 L 256 276 Z" fill="#3A44C8"/>' + lab(222, 300, 'north')
    b += badge(118, 52, 1) + badge(160, 150, 2) + badge(90, 205, 3) + badge(222, 236, 4)
    return '<svg class="nc-cut" viewBox="0 0 300 330" role="img" aria-label="A winding path from A to B (1), a straight arrow from A to B (2), a speedometer (3) and an arrow pointing north (4)">%s</svg>' % b

NOTES = {
 'id': 'm1-notes', 'module': 'Chapter 2 · Lesson 1', 'source': 'Notes 2.1, paragraphs 3 to 13 | outcomes (a) and (b)', 'obj': 'LOa',
 'heading': 'Which quantity does each part of the drawing show?',
 'ask': 'Tap the word that completes each card.',
 'cue': 'Tap one word on each card',
 'chips': ['Distance', 'Displacement', 'Speed', 'Velocity'],
 'photo': 'map', 'photo_alt': 'A street map with roads and junctions',
 'credit': '', 'drawing': _drawing(),
 'cards': [
  {'id': 'm1-n1', 'title': 'Part 1: the winding path', 'what': 'The total length travelled on the path.', 'ans': ['Distance'],
   'question': 'Name the quantity that is the total length travelled by an object on the path it takes.',
   'good': 'Correct. Distance is the total length travelled by an object on the path it takes. It is a scalar.',
   'hint': 'Not yet. Which quantity adds up the whole path?',
   'model': 'Distance is the total length travelled by an object on the path it takes.'},
  {'id': 'm1-n2', 'title': 'Part 2: the straight arrow', 'what': 'From the start to the end, with a direction.', 'ans': ['Displacement'],
   'question': 'Name the quantity that is the length between the initial and final positions of an object, in a specified direction.',
   'good': 'Correct. Displacement is the length between the initial and final positions of an object, in a specified direction. It is a vector.',
   'hint': 'Not yet. Which quantity joins the start to the end in a straight line?',
   'model': 'Displacement is the length between the initial and final positions of an object, in a specified direction.'},
  {'id': 'm1-n3', 'title': 'Part 3: the speedometer', 'what': 'The distance travelled per unit time.', 'ans': ['Speed'],
   'question': 'Name the quantity that is the distance travelled per unit time.',
   'good': 'Correct. Speed is the distance travelled per unit time. It is a scalar.',
   'hint': 'Not yet. Which quantity does a speedometer show, with no direction?',
   'model': 'Speed is the distance travelled per unit time.'},
  {'id': 'm1-n4', 'title': 'Part 4: the arrow with a speed', 'what': 'The rate of change of displacement.', 'ans': ['Velocity'],
   'question': 'Name the quantity that is the rate of change of displacement.',
   'good': 'Correct. Velocity is the rate of change of displacement. It has a speed and a direction, so it is a vector.',
   'hint': 'Not yet. Which quantity has a speed and a direction?',
   'model': 'Velocity is the rate of change of displacement.'}]}

ORDER = [('welcome', 'Kinematics'),
         ('m1-starter', "Let's see what you already know :D"),
         ('mode-investigate', 'How did a pilot end up in the wrong country?'),
         ('m1-dist', 'What is the difference between distance and displacement?'),
         ('m1-lab-walk', 'Can you walk a long way and end up nowhere?'),
         ('COMIC:m1-comic-lap', ''),
         ('m1-sort', 'Distance or displacement?'),
         ('m1-speed', 'What is the difference between speed and velocity?'),
         ('m1-calc', 'How do we calculate average speed and average velocity?'),
         ('m1-lab-velo', 'Can two runners have the same speed but different velocities?'),
         ('COMIC:m1-comic-way', ''),
         ('NOTES', ''),
         ('m1-exit', "Can you answer today's question now?")]
