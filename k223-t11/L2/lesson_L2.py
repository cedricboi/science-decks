"""K223 Topic 11 Lesson 2: Parallel circuits, and effective resistance. The deck's settings, Hub tasks and slide order for build_t11.py."""
import json as _json, os as _os, subprocess as _sp
from notes_c2 import NOTES
_D = _os.path.dirname(_os.path.abspath(__file__)); _H = _os.path.dirname(_D)
TOPIC = 'k223-t11-l2'
TITLE = 'Topic 11 · D.C. Circuits · Lesson 2'
FILE = 'K223-T11-L2.html'
START, EXIT = 'c2-starter', 'c2-exit'
REPL = {'__BULB__': 'bulb', '__PEARLSTREET__': 'pearlstreet', '__SOCKET__': 'socket'}
LABPH = ['socket', 'resistors']
QUIZ = ['c2-x1', 'c2-x2', 'c2-x3', 'c2-x4', 'c2-x5']
SEG = [['mode-investigate', 'How did one switch light up a bank?', 'spiral'],
       ['sx-c2-p1', 'What happens in a parallel circuit, and how do we work out a whole circuit?', 'barred'],
       ['c2-notes', 'What have you learnt today?', 'spiral']]
ROOT = {'st-start2': 'c2-starter', 'st-par': 'c2-par', 'st-paruse': 'c2-paruse', 'st-calc3': 'c2-calc1', 'st-calc4': 'c2-calc2'}
OBJ = {'c2-st': 'LOb', 'c2-p': 'LOd', 'c2-u1': 'LOd', 'c2-u2': 'LOe', 'c2-u3': 'LOd', 'c2-k1': 'LOf', 'c2-k2': 'LOg'}
STAGED = _json.loads(_sp.check_output(['node', _os.path.join(_H, 'tools', 'extract_tasks.js'), _os.path.join(_D, 'content.js')]))
def staged_ids(slide): return [t['id'] for t in STAGED if ROOT[t['root']] == slide]

def tasks(T):
    for t in STAGED:
        T(t['id'], ROOT[t['root']], t['question'], t['options'] or None, t['correct'], t['model'], t['kind'], why=t['why'], unit=t['unit'],
          obj=next(v for k, v in OBJ.items() if t['id'].startswith(k)))
    T('c2-x1', 'c2-exit', 'A toaster and a kettle are connected in parallel with the mains supply. The current in the toaster is 3.5 A and the current in the kettle is 8.0 A. What is the current from the supply?',
      ['3.5 A', '4.5 A', '11.5 A', '28 A'], '11.5 A', 'The sum of the currents in the separate branches is equal to the current from the source, so 3.5 + 8.0 = 11.5 A.', obj='LOd',
      why={'3.5 A': '3.5 A is the current in the toaster only. The currents in the two branches add up to the current from the supply.',
           '4.5 A': 'You subtracted. The currents in the two branches add up: 3.5 + 8.0.',
           '28 A': 'You multiplied. The currents in the two branches add up: 3.5 + 8.0.'})
    T('c2-x2', 'c2-exit', 'A heater and a lamp are connected in parallel with a 12 V supply. What is the p.d. across the lamp?',
      ['6.0 V', '24 V', '0 V', '12 V'], '12 V', 'The p.d. across the separate branches of a parallel circuit is the same, so the p.d. across the lamp is 12 V.', obj='LOe',
      why={'6.0 V': 'The p.d. is not shared between the branches. The p.d. across the separate branches of a parallel circuit is the same.',
           '24 V': 'The p.d.s across the branches do not add up. Each branch has the same p.d. as the supply.',
           '0 V': 'The lamp is in a complete branch across the supply, so there is a p.d. across it.'})
    T('c2-x3', 'c2-exit', 'Two 6.0 Ω resistors are connected in parallel. What is their effective resistance?',
      ['12 Ω', '6.0 Ω', '3.0 Ω', '36 Ω'], '3.0 Ω', '1/R = 1/6.0 + 1/6.0 = 2/6.0, so R = 3.0 Ω. The effective resistance of resistors in parallel is smaller than the smallest resistance.', obj='LOf',
      why={'12 Ω': 'You added the resistances. That is the formula for resistors in series.',
           '6.0 Ω': 'The effective resistance of resistors in parallel is smaller than the smallest resistance, so it is less than 6.0 Ω.',
           '36 Ω': 'You multiplied the resistances. Use 1/R = 1/6.0 + 1/6.0.'})
    T('c2-x4', 'c2-exit', 'A 6.0 V battery is connected to two 4.0 Ω resistors in parallel. What is the current from the battery?',
      ['0.75 A', '3.0 A', '1.5 A', '12 A'], '3.0 A', 'The effective resistance is 2.0 Ω, so I = V ÷ R = 6.0 ÷ 2.0 = 3.0 A. Each resistor carries 1.5 A, and 1.5 + 1.5 = 3.0 A.', obj='LOg',
      why={'0.75 A': 'You used 8.0 Ω, the effective resistance for series. In parallel, the effective resistance is 2.0 Ω.',
           '1.5 A': '1.5 A is the current in one resistor. The currents in the two branches add up to the current from the battery.',
           '12 A': 'You multiplied. I = V ÷ R = 6.0 ÷ 2.0.'})
    T('c2-x5', 'c2-exit', 'In Edison’s Pearl Street system, a clerk switched off one lamp and the other lamps stayed lit. Which statement explains this?',
      ['The lamps were in series, so the current was the same at every point.', 'The lamps were in parallel, so each lamp had its own path for the current.',
       'The other lamps stored enough charge to stay lit.', 'Switching off a lamp increased the p.d. of the dynamos.'],
      'The lamps were in parallel, so each lamp had its own path for the current.',
      'In a parallel circuit, each branch is a separate path for the current. Switching off one lamp breaks only its own branch, so the other lamps stay lit.', obj='LOe',
      why={'The lamps were in series, so the current was the same at every point.': 'If the lamps were in series, switching off one lamp would break the only path, and every lamp would go off.',
           'The other lamps stored enough charge to stay lit.': 'A lamp does not store charge. The other lamps stayed lit because their branches were still complete circuits.',
           'Switching off a lamp increased the p.d. of the dynamos.': 'The dynamos kept the same p.d. The other lamps stayed lit because each had its own path.'})

def order(COM):
    return [('welcome', 'D.C. Circuits', []),
            ('c2-starter', "Let's see what you remember :D", staged_ids('c2-starter')),
            ('mode-investigate', 'How did one switch light up a bank?', []),
            ('c2-par', 'What is a parallel circuit?', staged_ids('c2-par')),
            ('c2-par-lab', 'What do the meters show in a parallel circuit?', []),
            ('c2-paruse', 'Can you use the rules for a parallel circuit?', staged_ids('c2-paruse')),
            ('c2-comic-phone', COM['c2-comic-phone']['h1'], []),
            ('c2-whole-lab', 'What happens to the resistance when you add a resistor in parallel?', []),
            ('c2-calc1', 'What is the effective resistance of the two resistors?', staged_ids('c2-calc1')),
            ('c2-calc2', 'How large is the current in each part of the circuit?', staged_ids('c2-calc2')),
            ('c2-vault', 'Can you open the vault with the right current?', []),
            ('c2-comic-sun', COM['c2-comic-sun']['h1'], []),
            ('c2-notes', NOTES['heading'], [c['id'] for c in NOTES['cards']]),
            ('c2-exit', "Can you answer today's question now?", QUIZ)]
