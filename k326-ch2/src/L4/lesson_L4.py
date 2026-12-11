"""K326 Chapter 2 Lesson 4: How far does it travel, and how do things fall? Settings and slide order for build_k2.py."""
TOPIC = 'g3c-ch2-l4'
TITLE = 'Chapter 2 · Kinematics · Lesson 4 · How far does it travel, and how do things fall?'
FILE = 'K326-Ch2-L4.html'
START, EXIT = 'm4-starter', 'm4-exit'
REPL = {'__PRATER__': 'prater', '__STOPWATCH__': 'stopwatch'}
def text(PH):
    cr = []
    for k in ('prater', 'stopwatch'):
        if PH[k]['credit'] not in cr: cr.append(PH[k]['credit'])
    return {'__COVERCREDIT__': PH['prater']['credit'], '__STORYCREDIT__': '. '.join(c.rstrip('.') for c in cr)}
LABPH = ['trafficlight', 'feather']
SEG = [['mode-investigate', 'Can a person run 42 km at one steady speed?', 'spiral'],
       ['sx-m4-p1', 'How do we find the distance travelled from a speed-time graph?', 'barred'],
       ['sx-m4-p2', 'Do heavier objects fall faster?', 'ring'],
       ['m4-notes', 'What have you learnt today?', 'elliptical']]

def _drawing():
    """Notes drawing: a speed-time graph with a shaded triangle (2) then a shaded rectangle (1), a brace over the whole area (3), and a falling ball with a downward arrow (4). No values."""
    S = '#15151B'
    def badge(x, y, n): return '<circle cx="%d" cy="%d" r="15" fill="#12163A"/><text x="%d" y="%d" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="800" font-size="19" fill="#fff">%d</text>' % (x, y, x, y + 7, n)
    b = '<rect x="0" y="0" width="300" height="330" rx="18" fill="#FBF6EA"/>'
    b += '<path d="M30 180 L 100 80 L 100 180 Z" fill="rgba(124,134,255,.35)"/><path d="M100 80 L 200 80 L 200 180 L 100 180 Z" fill="rgba(46,139,87,.3)"/>'
    b += '<path d="M30 40 L 30 180 L 215 180" stroke="%s" stroke-width="3" fill="none"/><path d="M30 180 L 100 80 L 200 80" stroke="#3A44C8" stroke-width="5" fill="none"/>' % S
    b += '<text x="34" y="34" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="800" font-size="15" fill="%s">speed</text><text x="168" y="200" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="800" font-size="15" fill="%s">time</text>' % (S, S)
    b += '<path d="M32 222 Q 32 232, 42 232 L 105 232 Q 115 232, 115 242 Q 115 232, 125 232 L 190 232 Q 200 232, 200 222" stroke="%s" stroke-width="3" fill="none"/>' % S
    b += '<circle cx="250" cy="70" r="20" fill="#12163A"/><path d="M250 100 L 250 160" stroke="#C2410C" stroke-width="6"/><path d="M250 176 L 238 156 L 262 156 Z" fill="#C2410C"/>'
    b += badge(150, 130, 1) + badge(78, 152, 2) + badge(115, 268, 3) + badge(278, 130, 4)
    return '<svg class="nc-cut" viewBox="0 0 300 330" role="img" aria-label="A speed-time graph with a shaded triangle (2) and a shaded rectangle (1), a brace under the whole area (3), and a falling ball with a downward arrow (4)">%s</svg>' % b

NOTES = {
 'id': 'm4-notes', 'module': 'Chapter 2 · Lesson 4', 'source': 'Notes 2.2 paragraph 36 and 2.3 paragraphs 40 to 42 | outcomes (h) and (i)', 'obj': 'LOh',
 'heading': 'Which idea goes with each part of the drawing?',
 'ask': 'Tap the word that completes each card.',
 'cue': 'Tap one word on each card',
 'chips': ['Rectangle', 'Triangle', 'Distance', '10 m/s²'],
 'photo': 'moon', 'photo_alt': 'The surface of the Moon at Hadley Rille, Apollo 15',
 'credit': '', 'drawing': _drawing(),
 'cards': [
  {'id': 'm4-n1', 'title': 'Part 1: uniform speed', 'what': 'The shape of the area under a horizontal line.', 'ans': ['Rectangle'],
   'question': 'State the shape of the area under a speed-time graph for a uniform speed.',
   'good': 'Correct. For a uniform speed, the area under the graph is a rectangle: base × height.',
   'hint': 'Not yet. What shape is under a horizontal line?',
   'model': 'For a uniform speed, the area under the graph is a rectangle.'},
  {'id': 'm4-n2', 'title': 'Part 2: uniform acceleration', 'what': 'The shape of the area under a sloping line from 0.', 'ans': ['Triangle'],
   'question': 'State the shape of the area under a speed-time graph for a uniform acceleration from rest.',
   'good': 'Correct. For a uniform acceleration from rest, the area is a triangle: ½ × base × height.',
   'hint': 'Not yet. What shape is under a straight line rising from 0?',
   'model': 'For a uniform acceleration from rest, the area under the graph is a triangle.'},
  {'id': 'm4-n3', 'title': 'Part 3: the whole area', 'what': 'What the area under the graph gives.', 'ans': ['Distance'],
   'question': 'State the quantity given by the area under a speed-time graph.',
   'good': 'Correct. The area under a speed-time graph gives the distance travelled.',
   'hint': 'Not yet. A speed multiplied by a time gives which quantity?',
   'model': 'The area under a speed-time graph gives the distance travelled.'},
  {'id': 'm4-n4', 'title': 'Part 4: the falling ball', 'what': 'The acceleration of free fall near the Earth.', 'ans': ['10 m/s²'],
   'question': 'State the acceleration of free fall for a body near to the Earth.',
   'good': 'Correct. The acceleration of free fall near the Earth is constant and is approximately 10 m/s².',
   'hint': 'Not yet. By how much does the speed of a falling object increase every second?',
   'model': 'The acceleration of free fall for a body near to the Earth is constant and is approximately 10 m/s².'}]}

ORDER = [('welcome', 'Kinematics'),
         ('m4-starter', "Let's see what you remember from Lesson 3 :D"),
         ('mode-investigate', 'Can a person run 42 km at one steady speed?'),
         ('m4-area', 'How do we find the distance travelled from a speed-time graph?'),
         ('m4-calc1', 'How far does the car travel?'),
         ('COMIC:m4-comic-area', ''),
         ('m4-lab-stop', 'Can you stop the car on the line?'),
         ('m4-ff', 'Do heavier objects fall faster?'),
         ('m4-lab-drop', 'Do a hammer and a feather fall together?'),
         ('m4-calc2', 'How high is the cliff?'),
         ('COMIC:m4-comic-drop', ''),
         ('NOTES', ''),
         ('m4-exit', "Can you answer today's question now?")]
