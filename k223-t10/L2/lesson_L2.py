"""K223 Topic 10 Lesson 2: E.m.f., p.d. and resistance. The deck's settings, Hub tasks and slide order for build_t10.py."""
import json as _json, os as _os, subprocess as _sp
from notes_c2 import NOTES
_D = _os.path.dirname(_os.path.abspath(__file__)); _H = _os.path.dirname(_D)
TOPIC = 'k223-t10-l2'
TITLE = 'Topic 10 · Electric Charge and Current of Electricity · Lesson 2'
FILE = 'K223-T10-L2.html'
START, EXIT = 'c2-starter', 'c2-exit'
REPL = {'__GALVANI__': 'galvani', '__PILE__': 'voltapile', '__CELLS__': 'batteries'}
LABPH = ['multimeter', 'nichrome', 'resistors']
QUIZ = ['c2-x1', 'c2-x2', 'c2-x3', 'c2-x4', 'c2-x5']
SEG = [['mode-investigate', 'Did a frog leg make electricity?', 'spiral'],
       ['sx-c2-p1', 'What do e.m.f., p.d. and resistance tell us about a circuit?', 'barred'],
       ['c2-notes', 'What have you learnt today?', 'spiral']]
ROOT = {'st-start2': 'c2-starter', 'st-emf': 'c2-emf', 'st-res': 'c2-res', 'st-calc3': 'c2-calc1', 'st-calc4': 'c2-calc2', 'st-wire': 'c2-wire'}
OBJ = {'c2-st': 'LOe', 'c2-e': 'LOg', 'c2-r': 'LOh', 'c2-k': 'LOi', 'c2-w': 'LOj'}
STAGED = _json.loads(_sp.check_output(['node', _os.path.join(_H, 'tools', 'extract_tasks.js'), _os.path.join(_D, 'content.js')]))
def staged_ids(slide): return [t['id'] for t in STAGED if ROOT[t['root']] == slide]

# the simulations' own questions (sims/tasks.json, read from each simulation by sims/extract_t10.js), 11 Dec 2026
SIMT = _json.load(open(_os.path.join(_H, 'sims', 'tasks.json'), encoding='utf-8'))
SIMOBJ = {'c2-emf-lab': 'LOg', 'c2-wire-lab': 'LOj', 'c2-workshop': 'LOj'}
def sim_tasks(T):
    for t in SIMT:
        if t['slide'] in SIMOBJ:
            T(t['id'], t['slide'], t['question'], t['options'] or None, t['correct'], t['model'], t['kind'], unit=t.get('unit', ''), obj=SIMOBJ[t['slide']])

def tasks(T):
    for t in STAGED:
        T(t['id'], ROOT[t['root']], t['question'], t['options'] or None, t['correct'], t['model'], t['kind'], why=t['why'], unit=t['unit'],
          obj=next(v for k, v in OBJ.items() if t['id'].startswith(k)))
    sim_tasks(T)
    T('c2-x1', 'c2-exit', 'A cell has an e.m.f. of 1.5 V. Which statement about the cell is correct?',
      ['The cell does 1.5 J of work to drive each coulomb of charge around a complete circuit.', 'The cell stores 1.5 C of charge for the circuit to use.',
       'The cell gives a current of 1.5 A to any circuit it is in.', 'A larger cell of the same type has an e.m.f. larger than 1.5 V, because it holds more chemicals.'],
      'The cell does 1.5 J of work to drive each coulomb of charge around a complete circuit.', 'The e.m.f. of a source is the work done by the source in driving a unit charge around a complete circuit.', obj='LOf',
      why={'The cell stores 1.5 C of charge for the circuit to use.': 'A cell does not store charge. The charges are already in the circuit, and the cell does work on them.',
           'The cell gives a current of 1.5 A to any circuit it is in.': 'The current depends on the resistance of the circuit, and current is measured in amperes, not volts.',
           'A larger cell of the same type has an e.m.f. larger than 1.5 V, because it holds more chemicals.': 'A larger cell of the same type has the same e.m.f. of 1.5 V. It can keep doing work for longer.'})
    T('c2-x2', 'c2-exit', 'The p.d. across a motor is 6.0 V. What does this tell us?',
      ['6.0 C of charge flows through the motor every second.', 'The resistance of the motor is 6.0 Ω.', '6.0 J of work is done to drive each coulomb of charge through the motor.', 'The motor stores 6.0 J of energy for every coulomb of charge that flows through it.'],
      '6.0 J of work is done to drive each coulomb of charge through the motor.', 'The p.d. across a component is the work done per unit charge in driving charge through the component.', obj='LOg',
      why={'6.0 C of charge flows through the motor every second.': 'Charge flowing every second is the current, in amperes. The p.d. is the work done per unit charge.',
           'The resistance of the motor is 6.0 Ω.': 'Resistance is measured in ohms. To find the resistance you also need the current.',
           'The motor stores 6.0 J of energy for every coulomb of charge that flows through it.': 'The p.d. is the work done on each coulomb of charge, not energy stored in the motor.'})
    T('c2-x3', 'c2-exit', 'The p.d. across a heater is 12 V and the current in it is 4.0 A. What is the resistance of the heater?',
      ['48 Ω', '0.33 Ω', '16 Ω', '3.0 Ω'], '3.0 Ω', 'R = V ÷ I = 12 ÷ 4.0 = 3.0 Ω.', obj='LOi',
      why={'48 Ω': 'You multiplied. R = V ÷ I.', '0.33 Ω': 'You divided the current by the p.d. R = V ÷ I.', '16 Ω': 'You added. R = V ÷ I, so divide 12 by 4.0.'})
    T('c2-x4', 'c2-exit', 'A 2.0 m length of resistance wire has a resistance of 8.0 Ω. What is the resistance of a 0.50 m length of the same wire?',
      ['32 Ω', '2.0 Ω', '4.0 Ω', '8.0 Ω'], '2.0 Ω', 'The resistance is directly proportional to the length. 0.50 m is a quarter of 2.0 m, so the resistance is 8.0 ÷ 4 = 2.0 Ω.', obj='LOj',
      why={'32 Ω': 'A shorter wire has a smaller resistance. 0.50 m is a quarter of 2.0 m.', '4.0 Ω': 'Check the length. 0.50 m is a quarter of 2.0 m, not a half.',
           '8.0 Ω': 'The length has changed, so the resistance changes too. The resistance is directly proportional to the length.'})
    T('c2-x5', 'c2-exit', "Volta's pile made charge flow round a wire joining its top to its bottom. Which statement about the pile is correct?",
      ['The pile stored the charge and gave it out to the wire whenever the wire was joined.', 'The pile made new charges in the wire.', 'The pile did work to drive the charges around the complete circuit.', 'The pile used up the charges in the wire.'],
      'The pile did work to drive the charges around the complete circuit.', 'The e.m.f. of a source is the work done by the source in driving a unit charge around a complete circuit. The charges were already in the wire.', obj='LOf',
      why={'The pile stored the charge and gave it out to the wire whenever the wire was joined.': 'A source does not store charge. The charges were already in the wire, and the pile did work on them.',
           'The pile made new charges in the wire.': 'Charge is not made. The charges were already in the wire, and the pile drove them round.',
           'The pile used up the charges in the wire.': 'Charge is not used up. The charges flowed round and round the complete circuit.'})

def order(COM):
    return [('welcome', 'Electric Charge and Current of Electricity', []),
            ('c2-starter', "Let's see what you remember :D", staged_ids('c2-starter')),
            ('mode-investigate', 'Did a frog leg make electricity?', []),
            ('c2-emf', 'What does the e.m.f. of a cell tell us?', staged_ids('c2-emf')),
            ('c2-emf-lab', 'What does a voltmeter tell us about a cell and a lamp?', []),
            ('c2-comic-volts', COM['c2-comic-volts']['h1'], []),
            ('c2-res', 'What is resistance?', staged_ids('c2-res')),
            ('c2-calc1', 'What is the resistance of the lamp?', staged_ids('c2-calc1')),
            ('c2-calc2', 'How large is the current in the kettle?', staged_ids('c2-calc2')),
            ('c2-wire-lab', 'How do the length and thickness of a wire change its resistance?', []),
            ('c2-wire', 'How much does the resistance change?', staged_ids('c2-wire')),
            ('c2-workshop', 'Can you build the wire each job needs?', []),
            ('c2-comic-thin', COM['c2-comic-thin']['h1'], []),
            ('c2-notes', NOTES['heading'], [c['id'] for c in NOTES['cards']]),
            ('c2-exit', "Can you answer today's question now?", QUIZ)]
