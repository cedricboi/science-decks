# The notes page of K223 Topic 11 Lesson 1 (notes cards, kit template/notes-cards): the cell symbol, the two meters and the current in a series circuit.
# The drawing is a simple numbered circuit diagram with no values, so it is drawn here. Badges: 1 the long line of the cell, 2 the ammeter, 3 the voltmeter, 4 the wire between the lamps.
F = 'font-family="Nunito Sans, Segoe UI, sans-serif"'
K = '#15151B'
def _badge(x, y, n):
    return '<g><circle cx="%d" cy="%d" r="17" fill="#12163A"/><text x="%d" y="%d" text-anchor="middle" %s font-weight="800" font-size="22" fill="#fff">%d</text></g>' % (x, y, x, y + 8, F, n)
def _lamp(x, y):
    return ('<circle cx="%d" cy="%d" r="20" fill="#fff" stroke="%s" stroke-width="3.5"/><path d="M%d %dL%d %dM%d %dL%d %d" stroke="%s" stroke-width="3"/>'
            % (x, y, K, x - 14, y - 14, x + 14, y + 14, x + 14, y - 14, x - 14, y + 14, K))
def _meter(x, y, t):
    return ('<circle cx="%d" cy="%d" r="20" fill="#fff" stroke="%s" stroke-width="3.5"/><text x="%d" y="%d" text-anchor="middle" %s font-weight="800" font-size="24" fill="%s">%s</text>'
            % (x, y, K, x, y + 8, F, K, t))
DRAW = ('<svg class="nc-cut" viewBox="0 0 300 330" role="img" aria-label="A circuit diagram: a cell at the top, an ammeter on the left side, and two lamps along the bottom joined one after another, with a voltmeter across the right-hand lamp. Badge 1 is on the long line of the cell, badge 2 on the ammeter, badge 3 on the voltmeter and badge 4 on the wire between the lamps.">'
        '<rect x="0" y="0" width="300" height="330" rx="18" fill="#FBF6EA"/>'
        '<path d="M40 70H290V270H40Z" fill="none" stroke="%s" stroke-width="3.5"/>' % K +
        '<rect x="134" y="64" width="32" height="12" fill="#FBF6EA"/><path d="M141 42V98" stroke="%s" stroke-width="3.5"/><path d="M159 56V84" stroke="%s" stroke-width="6"/>' % (K, K) +
        _meter(40, 170, 'A') + _lamp(110, 270) + _lamp(220, 270) +
        '<path d="M190 270V210H250V270" fill="none" stroke="%s" stroke-width="3.5"/>' % K + _meter(220, 210, 'V') +
        _badge(120, 34, 1) + _badge(78, 150, 2) + _badge(262, 186, 3) + _badge(165, 300, 4) + '</svg>')

NOTES = {
 'id': 'c1-notes', 'module': 'Topic 11 · Lesson 1', 'source': 'K223 Topic 11 | outcomes (a) and (b)', 'obj': 'LOa',
 'heading': 'What do the symbols and the meters tell us?',
 'ask': 'Tap the answer that each card describes.',
 'cue': 'Tap the answer on each card',
 'chips': ['Positive terminal', 'In series', 'In parallel', 'Same at every point'],
 'photo': 'multimeter', 'photo_alt': 'A digital multimeter connected to a cell',
 'credit': '',
 'drawing': DRAW,
 'cards': [
  {'id': 'c1-n-cell', 'title': 'The long line of the cell', 'what': 'The terminal that the long line stands for.', 'ans': ['Positive terminal'],
   'question': 'State which terminal of a cell the long line of its symbol stands for.',
   'good': 'Correct. The long line of a cell symbol is the positive terminal.',
   'hint': 'Not yet. In the symbol for a cell, is the positive terminal the long line or the short line?',
   'model': 'The long line of a cell symbol is the positive terminal.'},
  {'id': 'c1-n-amm', 'title': 'The ammeter', 'what': 'How the ammeter is connected to the lamps.', 'ans': ['In series'],
   'question': 'State how an ammeter is connected to measure the current in a lamp.',
   'good': 'Correct. An ammeter is connected in series with the lamp to measure the current in the lamp.',
   'hint': 'Not yet. Does the current in the lamp need to flow through the ammeter?',
   'model': 'An ammeter is connected in series with the lamp to measure the current in the lamp.'},
  {'id': 'c1-n-vol', 'title': 'The voltmeter', 'what': 'How the voltmeter is connected to the lamp.', 'ans': ['In parallel'],
   'question': 'State how a voltmeter is connected to measure the p.d. across a lamp.',
   'good': 'Correct. A voltmeter is connected in parallel with the lamp to measure the p.d. across the lamp.',
   'hint': 'Not yet. Is the voltmeter joined across the two ends of the lamp?',
   'model': 'A voltmeter is connected in parallel with the lamp to measure the p.d. across the lamp.'},
  {'id': 'c1-n-cur', 'title': 'The current in this circuit', 'what': 'How the current compares at different points in this series circuit.', 'ans': ['Same at every point'],
   'question': 'State how the current compares at different points in a series circuit.',
   'good': 'Correct. In a series circuit, the current at every point is the same.',
   'hint': 'Not yet. Is the current used up as it goes round a series circuit?',
   'model': 'In a series circuit, the current at every point is the same.'}]}
