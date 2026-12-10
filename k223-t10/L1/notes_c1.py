# The notes page of K223 Topic 10 Lesson 1 (notes cards, kit template/notes-cards): what carries the charge, its unit and its direction.
# The drawing is a simple numbered circuit with no values, so it is drawn here. Badges: 1 copper wire, 2 salt solution, 3 the meter, 4 the arrow.
F = 'font-family="Nunito Sans, Segoe UI, sans-serif"'
def _badge(x, y, n):
    return '<g><circle cx="%d" cy="%d" r="17" fill="#12163A"/><text x="%d" y="%d" text-anchor="middle" %s font-weight="800" font-size="22" fill="#fff">%d</text></g>' % (x, y, x, y + 8, F, n)
DRAW = ('<svg class="nc-cut" viewBox="0 0 300 330" role="img" aria-label="A circuit drawn simply: a cell at the top, a lamp on the right, a beaker of salt solution on the left, and a meter and a glowing gas tube along the bottom, joined by copper wires. Badge 1 is on a wire, badge 2 on the salt solution, badge 3 on the gas tube and badge 4 on the meter.">'
        '<rect x="0" y="0" width="300" height="330" rx="18" fill="#FBF6EA"/>'
        '<path d="M60 60H136M164 60H250V140M250 200V280H232M168 280H135M85 280H60V230M60 170V60" fill="none" stroke="#15151B" stroke-width="3.5"/>'
        '<path d="M144 38V82" stroke="#15151B" stroke-width="3.5"/><path d="M156 26V94" stroke="#15151B" stroke-width="3.5"/>'
        '<text x="132" y="24" text-anchor="middle" %s font-weight="800" font-size="20" fill="#15151B">−</text><text x="170" y="22" text-anchor="middle" %s font-weight="800" font-size="20" fill="#15151B">+</text>'
        '<circle cx="250" cy="170" r="30" fill="#fff" stroke="#15151B" stroke-width="3.5"/><path d="M229 149L271 191M271 149L229 191" stroke="#15151B" stroke-width="3.5"/>'
        '<circle cx="110" cy="280" r="25" fill="#fff" stroke="#15151B" stroke-width="3.5"/>'
        '<rect x="168" y="266" width="64" height="28" rx="14" fill="#FFD9C7" stroke="#15151B" stroke-width="3"/>'
        '<rect x="30" y="170" width="60" height="60" rx="6" fill="#DCEBFF" stroke="#15151B" stroke-width="3"/><path d="M48 160V215M72 160V215" stroke="#15151B" stroke-width="3"/>'
        % (F, F) + _badge(105, 104, 1) + _badge(60, 250, 2) + _badge(200, 240, 3) + _badge(110, 314, 4) + '</svg>')

NOTES = {
 'id': 'c1-notes', 'module': 'Topic 10 · Lesson 1', 'source': 'K223 Topic 10 | outcomes (a), (c) and (e)', 'obj': 'LOc',
 'heading': 'What carries the charge round a circuit?',
 'ask': 'Tap the answer that each card describes. One card has two answers.',
 'cue': 'Tap the answers on each card',
 'chips': ['Electrons', 'Ions', 'Amperes'],
 'photo': 'ammeter', 'photo_alt': 'A school laboratory ammeter with a scale in amperes',
 'credit': '',
 'drawing': DRAW,
 'cards': [
  {'id': 'c1-n-wire', 'title': 'In the copper wires', 'what': 'These carry the charge through a metal.', 'ans': ['Electrons'],
   'question': 'Name the particles that carry the charge in a copper wire.',
   'good': 'Correct. In metals, charge is carried by electrons.',
   'hint': 'Not yet. Which particles in a metal are free to move?',
   'model': 'In metals, charge is carried by electrons.'},
  {'id': 'c1-n-salt', 'title': 'In the salt solution', 'what': 'These carry the charge through an electrolyte.', 'ans': ['Ions'],
   'question': 'Name the particles that carry the charge in a salt solution.',
   'good': 'Correct. In electrolytes, such as salt solution, charge is carried by ions.',
   'hint': 'Not yet. What carries the charge in an electrolyte?',
   'model': 'In electrolytes, charge is carried by ions.'},
  {'id': 'c1-n-gas', 'title': 'In the glowing gas tube', 'what': 'These carry the charge through an ionised gas.', 'ans': ['Electrons', 'Ions'],
   'question': 'Name the particles that carry the charge in an ionised gas.',
   'good': 'Correct. In an ionised gas, charge is carried by both electrons and ions.',
   'hint': 'Not yet. When atoms of a gas lose electrons, which particles are then free to move?',
   'model': 'In an ionised gas, charge is carried by both electrons and ions.'},
  {'id': 'c1-n-unit', 'title': 'On the meter', 'what': 'The unit of the current that the meter measures.', 'ans': ['Amperes'],
   'question': 'State the unit of electric current.',
   'good': 'Correct. Current is the rate of flow of charge, measured in amperes (A).',
   'hint': 'Not yet. In which unit is the rate of flow of charge measured?',
   'model': 'Electric current is measured in amperes (A).'}]}
