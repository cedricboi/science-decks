# The notes page of K223 Topic 10 Lesson 2 (notes cards): e.m.f., p.d. and resistance. A simple numbered circuit with no values, drawn here.
F = 'font-family="Nunito Sans, Segoe UI, sans-serif"'
def _badge(x, y, n):
    return '<g><circle cx="%d" cy="%d" r="17" fill="#12163A"/><text x="%d" y="%d" text-anchor="middle" %s font-weight="800" font-size="22" fill="#fff">%d</text></g>' % (x, y, x, y + 8, F, n)
DRAW = ('<svg class="nc-cut" viewBox="0 0 300 330" role="img" aria-label="A circuit drawn simply: a cell at the top, a lamp on the right with a meter connected across it, and a long thin wire along the bottom. Badge 1 is on the cell, badge 2 on the meter across the lamp, badge 3 on the wire and badge 4 beside a longer piece of the same wire.">'
        '<rect x="0" y="0" width="300" height="330" rx="18" fill="#FBF6EA"/>'
        '<path d="M50 60H136M164 60H250V130M250 190V250H230M70 250H50V60" fill="none" stroke="#15151B" stroke-width="3.5"/>'
        '<path d="M144 38V82" stroke="#15151B" stroke-width="3.5"/><path d="M156 26V94" stroke="#15151B" stroke-width="3.5"/>'
        '<circle cx="250" cy="160" r="30" fill="#fff" stroke="#15151B" stroke-width="3.5"/><path d="M229 139L271 181M271 139L229 181" stroke="#15151B" stroke-width="3.5"/>'
        '<path d="M250 112H200V208H250" fill="none" stroke="#15151B" stroke-width="2.5"/><circle cx="200" cy="160" r="20" fill="#fff" stroke="#15151B" stroke-width="3"/>'
        '<path d="M70 250H230" stroke="#B5651D" stroke-width="2"/><path d="M70 300H280" stroke="#B5651D" stroke-width="2"/>'
        + _badge(110, 104, 1) + _badge(170, 205, 2) + _badge(150, 228, 3) + _badge(175, 282, 4) + '</svg>')

NOTES = {
 'id': 'c2-notes', 'module': 'Topic 10 · Lesson 2', 'source': 'K223 Topic 10 | outcomes (f) to (j)', 'obj': 'LOh',
 'heading': 'How do e.m.f., p.d. and resistance fit together?',
 'ask': 'Tap the answer that each card describes.',
 'cue': 'Tap one answer on each card',
 'chips': ['Volts', 'Ohms', 'Longer', 'Thicker'],
 'photo': 'multimeter', 'photo_alt': 'A digital multimeter measuring the voltage of a cell',
 'credit': '',
 'drawing': DRAW,
 'cards': [
  {'id': 'c2-n-emf', 'title': 'The cell', 'what': 'The unit of the e.m.f. of the cell.', 'ans': ['Volts'],
   'question': 'State the unit of the e.m.f. of a cell.',
   'good': 'Correct. The e.m.f. of a source is measured in volts (V).',
   'hint': 'Not yet. Which unit is printed on the label of every cell?',
   'model': 'The e.m.f. of a cell is measured in volts (V).'},
  {'id': 'c2-n-pd', 'title': 'The meter across the lamp', 'what': 'The unit of the p.d. across the lamp.', 'ans': ['Volts'],
   'question': 'State the unit of the p.d. across a lamp.',
   'good': 'Correct. The p.d. across a component is the work done per unit charge, measured in volts (V).',
   'hint': 'Not yet. Is the p.d. measured in the same unit as the e.m.f.?',
   'model': 'The p.d. across a component is measured in volts (V).'},
  {'id': 'c2-n-ohm', 'title': 'The wire', 'what': 'The unit of the resistance of the wire.', 'ans': ['Ohms'],
   'question': 'State the unit of resistance.',
   'good': 'Correct. Resistance = p.d. ÷ current, measured in ohms (Ω).',
   'hint': 'Not yet. Which unit has the symbol Ω?',
   'model': 'Resistance is measured in ohms (Ω).'},
  {'id': 'c2-n-len', 'title': 'The longer piece of wire', 'what': 'Which change to a wire makes its resistance larger: longer or thicker?', 'ans': ['Longer'],
   'question': 'State the change to a wire that makes its resistance larger: a longer wire or a thicker wire.',
   'good': 'Correct. The resistance of a wire is directly proportional to its length, so a longer wire has a larger resistance.',
   'hint': 'Not yet. When the clip was slid along the pencil lead, what happened to the brightness of the lamp?',
   'model': 'A longer wire has a larger resistance. A thicker wire has a smaller resistance.'}]}
