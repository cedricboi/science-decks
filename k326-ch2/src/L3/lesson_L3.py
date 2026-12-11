"""K326 Chapter 2 Lesson 3: What can motion graphs tell us? Settings and slide order for build_k2.py."""
TOPIC = 'g3c-ch2-l3'
TITLE = 'Chapter 2 · Kinematics · Lesson 3 · What can motion graphs tell us?'
FILE = 'K326-Ch2-L3.html'
START, EXIT = 'm3-starter', 'm3-exit'
REPL = {'__OLYMPIA__': 'olympia', '__STOPWATCH__': 'stopwatch'}
def text(PH):
    cr = []
    for k in ('olympia', 'stopwatch'):
        if PH[k]['credit'] not in cr: cr.append(PH[k]['credit'])
    return {'__COVERCREDIT__': PH['olympia']['credit'], '__STORYCREDIT__': '. '.join(c.rstrip('.') for c in cr)}
LABPH = ['motionsensor', 'speedometer']
SEG = [['mode-investigate', 'Where was the fastest man on Earth fastest?', 'spiral'],
       ['sx-m3-p1', 'What does the gradient of a distance-time graph tell us?', 'barred'],
       ['sx-m3-p2', 'What does the shape of a speed-time graph tell us?', 'ring'],
       ['m3-notes', 'What have you learnt today?', 'elliptical']]

def _drawing():
    """Notes drawing: four small graphs. 1 distance-time horizontal, 2 distance-time straight up, 3 distance-time curve getting steeper, 4 speed-time straight up. No values."""
    S = '#15151B'
    def badge(x, y, n): return '<circle cx="%d" cy="%d" r="15" fill="#12163A"/><text x="%d" y="%d" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="800" font-size="19" fill="#fff">%d</text>' % (x, y, x, y + 7, n)
    def ax(x, y, lab): return '<path d="M%d %d L %d %d L %d %d" stroke="%s" stroke-width="3" fill="none"/><text x="%d" y="%d" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="800" font-size="15" fill="%s">%s</text>' % (x, y - 100, x, y, x + 110, y, S, x + 4, y - 104, S, lab)
    b = '<rect x="0" y="0" width="300" height="330" rx="18" fill="#FBF6EA"/>'
    b += ax(25, 140, 'distance') + '<path d="M25 90 L 130 90" stroke="#3A44C8" stroke-width="5"/>'
    b += ax(165, 140, 'distance') + '<path d="M165 135 L 270 50" stroke="#3A44C8" stroke-width="5"/>'
    b += ax(25, 300, 'distance') + '<path d="M25 298 Q 100 290, 130 210" stroke="#3A44C8" stroke-width="5" fill="none"/>'
    b += ax(165, 300, 'speed') + '<path d="M165 298 L 270 215" stroke="#C2410C" stroke-width="5"/>'
    b += badge(118, 60, 1) + badge(268, 100, 2) + badge(118, 230, 3) + badge(268, 260, 4)
    return '<svg class="nc-cut" viewBox="0 0 300 330" role="img" aria-label="Four small graphs: distance-time horizontal (1), distance-time straight line up (2), distance-time curve getting steeper (3), speed-time straight line up (4)">%s</svg>' % b

NOTES = {
 'id': 'm3-notes', 'module': 'Chapter 2 · Lesson 3', 'source': 'Notes 2.2, paragraphs 29 to 33 | outcomes (e) to (g)', 'obj': 'LOf',
 'heading': 'What motion does each graph show?',
 'ask': 'Tap the word that completes each card.',
 'cue': 'Tap one word on each card',
 'chips': ['At rest', 'Uniform speed', 'Speeding up', 'Uniform acceleration'],
 'photo': 'stopwatch', 'photo_alt': 'A digital stopwatch',
 'credit': '', 'drawing': _drawing(),
 'cards': [
  {'id': 'm3-n1', 'title': 'Graph 1', 'what': 'The distance does not change.', 'ans': ['At rest'],
   'question': 'State the motion shown by a horizontal line on a distance-time graph.',
   'good': 'Correct. A horizontal line on a distance-time graph means the object is at rest.',
   'hint': 'Not yet. If the distance does not change, is the object moving?',
   'model': 'A horizontal line on a distance-time graph means the object is at rest.'},
  {'id': 'm3-n2', 'title': 'Graph 2', 'what': 'The gradient is constant.', 'ans': ['Uniform speed'],
   'question': 'State the motion shown by a straight line sloping upwards on a distance-time graph.',
   'good': 'Correct. The gradient gives the speed, and a constant gradient means a uniform speed.',
   'hint': 'Not yet. The gradient gives the speed. Is the gradient changing?',
   'model': 'A straight line sloping upwards on a distance-time graph means a uniform speed.'},
  {'id': 'm3-n3', 'title': 'Graph 3', 'what': 'The gradient increases.', 'ans': ['Speeding up'],
   'question': 'State the motion shown by a curve that gets steeper on a distance-time graph.',
   'good': 'Correct. The gradient increases, so the speed increases. The object speeds up.',
   'hint': 'Not yet. A steeper line means a greater speed. What happens to the speed?',
   'model': 'A curve that gets steeper on a distance-time graph means the object speeds up.'},
  {'id': 'm3-n4', 'title': 'Graph 4', 'what': 'The speed increases by the same amount every second.', 'ans': ['Uniform acceleration'],
   'question': 'State the motion shown by a straight line sloping upwards on a speed-time graph.',
   'good': 'Correct. The gradient of a speed-time graph gives the acceleration, and a constant gradient means a uniform acceleration.',
   'hint': 'Not yet. On a speed-time graph, the gradient gives the acceleration. Is it changing?',
   'model': 'A straight line sloping upwards on a speed-time graph means a uniform acceleration.'}]}

ORDER = [('welcome', 'Kinematics'),
         ('m3-starter', "Let's see what you remember from Lesson 1 :D"),
         ('mode-investigate', 'Where was the fastest man on Earth fastest?'),
         ('m3-dt', 'What does the gradient of a distance-time graph tell us?'),
         ('m3-lab-dt', 'Can you make the graph you want?'),
         ('COMIC:m3-comic-hill', ''),
         ('m3-st', 'What does the shape of a speed-time graph tell us?'),
         ('m3-lab-st', 'Can you drive the speed-time graph?'),
         ('m3-sort', 'Which speed-time graph matches this motion?'),
         ('COMIC:m3-comic-flat', ''),
         ('NOTES', ''),
         ('m3-exit', "Can you answer today's question now?")]
