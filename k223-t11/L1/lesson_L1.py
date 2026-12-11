"""K223 Topic 11 Lesson 1: Circuit diagrams, and series circuits. The deck's settings, Hub tasks and slide order for build_t11.py."""
import json as _json, os as _os, subprocess as _sp
from notes_c1 import NOTES
_D = _os.path.dirname(_os.path.abspath(__file__)); _H = _os.path.dirname(_D)
TOPIC = 'k223-t11-l1'
TITLE = 'Topic 11 · D.C. Circuits · Lesson 1'
FILE = 'K223-T11-L1.html'
START, EXIT = 'c1-starter', 'c1-exit'
REPL = {'__XMASTREE__': 'xmastree', '__FAIRYLIGHTS__': 'fairylights'}
LABPH = ['multimeter', 'fairylights']
QUIZ = ['c1-x1', 'c1-x2', 'c1-x3', 'c1-x4', 'c1-x5']
SEG = [['mode-investigate', 'Why did the whole string of lamps go dark?', 'spiral'],
       ['sx-c1-p1', 'How do we draw and build circuits, and what happens in a series circuit?', 'barred'],
       ['c1-notes', 'What have you learnt today?', 'spiral']]
ROOT = {'st-start1': 'c1-starter', 'st-symbols': 'c1-symbols', 'st-meters': 'c1-meters', 'st-series': 'c1-series', 'st-seriesuse': 'c1-seriesuse',
        'st-calc1': 'c1-calc1', 'st-calc2': 'c1-calc2'}
OBJ = {'c1-st': 'LOa', 'c1-y': 'LOa', 'c1-m': 'LOa', 'c1-s': 'LOb', 'c1-u1': 'LOb', 'c1-u2': 'LOc', 'c1-u3': 'LOf', 'c1-k1': 'LOf', 'c1-k2': 'LOc'}
STAGED = _json.loads(_sp.check_output(['node', _os.path.join(_H, 'tools', 'extract_tasks.js'), _os.path.join(_D, 'content.js')]))
def staged_ids(slide): return [t['id'] for t in STAGED if ROOT[t['root']] == slide]

def tasks(T):
    for t in STAGED:
        T(t['id'], ROOT[t['root']], t['question'], t['options'] or None, t['correct'], t['model'], t['kind'], why=t['why'], unit=t['unit'],
          obj=next(v for k, v in OBJ.items() if t['id'].startswith(k)))
    # exit ticket: one question per idea, the starter's misconception and the story, all in new contexts
    T('c1-x1', 'c1-exit', 'A student wants to measure the current in a motor and the p.d. across the motor. Which statement is correct?',
      ['The ammeter is in series and the voltmeter is in parallel with the motor.', 'The ammeter is in parallel and the voltmeter is in series with the motor.',
       'Both meters are in series with the motor.', 'Both meters are in parallel with the motor.'],
      'The ammeter is in series and the voltmeter is in parallel with the motor.',
      'An ammeter is connected in series with the motor to measure the current in the motor. A voltmeter is connected in parallel with the motor to measure the p.d. across the motor.', obj='LOa',
      why={'The ammeter is in parallel and the voltmeter is in series with the motor.': 'This is the wrong way round. The current in the motor must flow through the ammeter, so the ammeter is in series.',
           'Both meters are in series with the motor.': 'The voltmeter measures the p.d. across the motor, so the voltmeter is connected in parallel with the motor.',
           'Both meters are in parallel with the motor.': 'The current in the motor must flow through the ammeter, so the ammeter is connected in series with the motor.'})
    T('c1-x2', 'c1-exit', 'Three identical lamps are connected in series with a battery. The current in the first lamp is 0.25 A. What is the current in the third lamp?',
      ['0.083 A', '0.75 A', '0 A', '0.25 A'], '0.25 A', 'In a series circuit, the current at every point is the same, so the current in the third lamp is 0.25 A.', obj='LOb',
      why={'0.083 A': 'The current is not shared between the lamps. In a series circuit, the current at every point is the same.',
           '0.75 A': 'The current does not add up along the circuit. In a series circuit, the current at every point is the same.',
           '0 A': 'Charge flows all the way round the complete circuit, so the current in the third lamp is not zero.'})
    T('c1-x3', 'c1-exit', 'A 4.5 V battery is connected in series with a lamp and a resistor. The p.d. across the lamp is 3.0 V. What is the p.d. across the resistor?',
      ['1.5 V', '3.0 V', '4.5 V', '7.5 V'], '1.5 V', 'The sum of the p.d.s across the lamp and the resistor is equal to the p.d. across the whole circuit, so 4.5 − 3.0 = 1.5 V.', obj='LOc',
      why={'3.0 V': 'The lamp and the resistor need not have the same p.d. The p.d.s across the two components add up to 4.5 V.',
           '4.5 V': '4.5 V is the p.d. across the whole circuit. The p.d.s across the lamp and the resistor add up to 4.5 V.',
           '7.5 V': 'You added. The p.d.s across the components add up to the p.d. across the whole circuit, so subtract.'})
    T('c1-x4', 'c1-exit', 'A 3.0 V cell is connected in series with a 2.0 Ω resistor and a 4.0 Ω resistor. What is the current in the circuit?',
      ['1.5 A', '2.25 A', '0.50 A', '18 A'], '0.50 A', 'The effective resistance is 2.0 + 4.0 = 6.0 Ω, so I = V ÷ R = 3.0 ÷ 6.0 = 0.50 A.', obj='LOg',
      why={'1.5 A': 'You used only the 2.0 Ω resistor. The effective resistance of resistors in series is 2.0 + 4.0 = 6.0 Ω.',
           '2.25 A': 'You used the formula for resistors in parallel. For resistors in series, R = 2.0 + 4.0 = 6.0 Ω.',
           '18 A': 'You multiplied. I = V ÷ R = 3.0 ÷ 6.0.'})
    T('c1-x5', 'c1-exit', 'One lamp is removed from a string of Christmas lights, and every lamp on the string goes out. Which statement explains this?',
      ['The other lamps used up the current.', 'The lamps are in series, so the only path is broken.',
       'The lamps are in parallel, so each lamp has its own path.', 'Removing a lamp makes the p.d. of the supply zero.'],
      'The lamps are in series, so the only path is broken.',
      'In a series circuit, there is only one path for the current. Removing one lamp breaks the circuit, so no current flows through any of the lamps.', obj='LOb',
      why={'The other lamps used up the current.': 'The current is not used up by the lamps. Removing a lamp breaks the only path, so no current flows.',
           'The lamps are in parallel, so each lamp has its own path.': 'If each lamp had its own path, the other lamps would stay lit. These lamps are in series.',
           'Removing a lamp makes the p.d. of the supply zero.': 'The supply still has its p.d. There is no complete circuit, so no current flows.'})

def order(COM):
    return [('welcome', 'D.C. Circuits', []),
            ('c1-starter', "Let's see what you remember :D", staged_ids('c1-starter')),
            ('mode-investigate', 'Why did the whole string of lamps go dark?', []),
            ('c1-symbols', 'Which symbol stands for which component?', staged_ids('c1-symbols')),
            ('c1-draw-lab', 'Can you build a circuit from its diagram?', []),
            ('c1-meters', 'Where do the ammeter and the voltmeter go?', staged_ids('c1-meters')),
            ('c1-comic-wire', COM['c1-comic-wire']['h1'], []),
            ('c1-series', 'What is a series circuit?', staged_ids('c1-series')),
            ('c1-series-lab', 'What do the meters show in a series circuit?', []),
            ('c1-seriesuse', 'Can you use the rules for a series circuit?', staged_ids('c1-seriesuse')),
            ('c1-calc1', 'How large is the current in the series circuit?', staged_ids('c1-calc1')),
            ('c1-calc2', 'What is the p.d. across each component?', staged_ids('c1-calc2')),
            ('c1-comic-lights', COM['c1-comic-lights']['h1'], []),
            ('c1-notes', NOTES['heading'], [c['id'] for c in NOTES['cards']]),
            ('c1-exit', "Can you answer today's question now?", QUIZ)]
