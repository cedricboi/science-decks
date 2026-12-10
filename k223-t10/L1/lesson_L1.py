"""K223 Topic 10 Lesson 1: Electric charge, and current. The deck's settings, Hub tasks and slide order for build_t10.py."""
import json as _json, os as _os, subprocess as _sp
from notes_c1 import NOTES
_D = _os.path.dirname(_os.path.abspath(__file__)); _H = _os.path.dirname(_D)
TOPIC = 'k223-t10-l1'
TITLE = 'Topic 10 · Electric Charge and Current of Electricity · Lesson 1'
FILE = 'K223-T10-L1.html'
START, EXIT = 'c1-starter', 'c1-exit'
REPL = {'__LAUNCH__': 'apollolaunch', '__CLOUDS__': 'apolloclouds', '__STORM__': 'apollostorm'}
LABPH = ['balloonhair', 'ammeter']
QUIZ = ['c1-x1', 'c1-x2', 'c1-x3', 'c1-x4', 'c1-x5']
SEG = [['mode-investigate', 'How did a rocket survive two lightning strikes?', 'spiral'],
       ['sx-c1-p1', 'What are charges and currents, and how do they behave?', 'barred'],
       ['c1-notes', 'What have you learnt today?', 'spiral']]
ROOT = {'st-start1': 'c1-starter', 'st-charge': 'c1-charge', 'st-force': 'c1-force', 'st-current': 'c1-current', 'st-dir': 'c1-dir',
        'st-calc1': 'c1-calc1', 'st-calc2': 'c1-calc2'}
OBJ = {'c1-st': 'LOa', 'c1-q': 'LOa', 'c1-f': 'LOb', 'c1-c': 'LOc', 'c1-d': 'LOd', 'c1-k': 'LOe'}
STAGED = _json.loads(_sp.check_output(['node', _os.path.join(_H, 'tools', 'extract_tasks.js'), _os.path.join(_D, 'content.js')]))
def staged_ids(slide): return [t['id'] for t in STAGED if ROOT[t['root']] == slide]

# the simulations' own questions (sims/tasks.json, read from each simulation by sims/extract_t10.js), 11 Dec 2026
SIMT = _json.load(open(_os.path.join(_H, 'sims', 'tasks.json'), encoding='utf-8'))
SIMOBJ = {'c1-charge-lab': 'LOb', 'c1-flow-lab': 'LOc'}
def sim_tasks(T):
    for t in SIMT:
        if t['slide'] in SIMOBJ:
            T(t['id'], t['slide'], t['question'], t['options'] or None, t['correct'], t['model'], t['kind'], unit=t.get('unit', ''), obj=SIMOBJ[t['slide']])

def tasks(T):
    for t in STAGED:
        T(t['id'], ROOT[t['root']], t['question'], t['options'] or None, t['correct'], t['model'], t['kind'], why=t['why'], unit=t['unit'],
          obj=next(v for k, v in OBJ.items() if t['id'].startswith(k)))
    sim_tasks(T)
    # exit ticket: one question per idea, the starter's misconception and the story, all in new contexts
    T('c1-x1', 'c1-exit', 'Two balloons are each rubbed on a woollen jumper and hung side by side. Both balloons become negatively charged. Which statement is correct?',
      ['The balloons move apart, because like charges repel.', 'The balloons move together, because like charges attract.',
       'The balloons move together, because unlike charges attract.', 'The balloons do not move, because charge stays on the jumper.'],
      'The balloons move apart, because like charges repel.', 'Both balloons are negatively charged. Like charges repel, so the balloons move apart.', obj='LOb',
      why={'The balloons move together, because like charges attract.': 'Like charges repel, they do not attract. Both balloons are negatively charged.',
           'The balloons move together, because unlike charges attract.': 'Unlike charges do attract, but both balloons have the same type of charge, so the balloons repel.',
           'The balloons do not move, because charge stays on the jumper.': 'Electrons were transferred to the balloons, so both balloons are charged and the balloons repel.'})
    T('c1-x2', 'c1-exit', 'A current of 0.20 A flows through a torch lamp for 2.0 minutes. What is the charge that flows through the lamp?',
      ['0.40 C', '24 C', '0.10 C', '600 C'], '24 C', 'Q = It = 0.20 × 120 = 24 C.', obj='LOe',
      why={'0.40 C': 'You used the time in minutes. 2.0 minutes is 120 s, so Q = 0.20 × 120.', '0.10 C': 'You divided. Q = It, so multiply the current by the time in seconds.',
           '600 C': 'You divided the time by the current. Q = It, so multiply the current by the time.'})
    T('c1-x3', 'c1-exit', 'A cell is connected to a lamp with copper wires. Which statement about the charges in the copper wires is correct?',
      ['Protons flow from the positive terminal to the negative terminal.', 'Electrons flow from the negative terminal to the positive terminal.',
       'Electrons flow from the positive terminal to the negative terminal.', 'Ions flow from the negative terminal to the positive terminal.'],
      'Electrons flow from the negative terminal to the positive terminal.', 'In a metal wire, charge is carried by electrons. Electrons flow from the negative terminal to the positive terminal, opposite to the conventional current.', obj='LOd',
      why={'Protons flow from the positive terminal to the negative terminal.': 'Protons stay in the nucleus. In a metal wire, the electrons move.',
           'Electrons flow from the positive terminal to the negative terminal.': 'This is the direction of the conventional current. Electrons flow the opposite way.',
           'Ions flow from the negative terminal to the positive terminal.': 'Ions carry charge in electrolytes. In a metal wire, the charge is carried by electrons.'})
    T('c1-x4', 'c1-exit', 'Ammeter P reads 0.30 A in the wire before a motor. Ammeter Q is in the wire after the motor. What does ammeter Q read?',
      ['0.30 A', '0.15 A', '0 A', '0.60 A'], '0.30 A', 'The current is not used up by the motor. The current flowing into the motor is equal to the current flowing out of the motor.', obj='LOc',
      why={'0.15 A': 'The motor does not use up any of the current. The current flowing out of the motor is equal to the current flowing into it.',
           '0 A': 'Charge flows all the way round the complete circuit, so the current after the motor is not zero.',
           '0.60 A': 'The motor does not add to the current. The current flowing out of the motor is equal to the current flowing into it.'})
    T('c1-x5', 'c1-exit', 'Lightning struck the Apollo 12 rocket 36.5 seconds after launch. Which statement describes what happened during the strike?',
      ['The rocket made new charges.', 'The rocket used up all the charge that the lightning carried down.', 'Charge flowed through the rocket, so there was a current in it.', 'Only protons flowed from the cloud into the rocket.'],
      'Charge flowed through the rocket, so there was a current in it.', 'Electric current is the rate of flow of charge. During the strike, charge flowed through the metal body of the rocket, so there was a current in the rocket.', obj='LOc',
      why={'The rocket made new charges.': 'Charge is not made. Charge that was already in the cloud flowed through the rocket.',
           'The rocket used up all the charge that the lightning carried down.': 'Charge is not used up. The charge flowed through the rocket and on towards the ground.',
           'Only protons flowed from the cloud into the rocket.': 'Protons stay in the nucleus. In the metal body of the rocket, the charge was carried by electrons.'})

def order(COM):
    return [('welcome', 'Electric Charge and Current of Electricity', []),
            ('c1-starter', "Let's see what you already know :D", staged_ids('c1-starter')),
            ('mode-investigate', 'How did a rocket survive two lightning strikes?', []),
            ('c1-charge', 'What are the two types of electric charge?', staged_ids('c1-charge')),
            ('c1-charge-lab', 'How do charged objects act on each other?', []),
            ('c1-force', 'Do the charges attract or repel?', staged_ids('c1-force')),
            ('c1-comic-phone', COM['c1-comic-phone']['h1'], []),
            ('c1-current', 'What is an electric current?', staged_ids('c1-current')),
            ('c1-flow-lab', 'How does charge flow round a circuit?', []),
            ('c1-dir', 'Which way does the current flow?', staged_ids('c1-dir')),
            ('c1-calc1', 'How much charge flows into a phone?', staged_ids('c1-calc1')),
            ('c1-calc2', 'How large is the current?', staged_ids('c1-calc2')),
            ('c1-comic-arrow', COM['c1-comic-arrow']['h1'], []),
            ('c1-notes', NOTES['heading'], [c['id'] for c in NOTES['cards']]),
            ('c1-exit', "Can you answer today's question now?", QUIZ)]
