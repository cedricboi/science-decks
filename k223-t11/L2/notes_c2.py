# The notes page of K223 Topic 11 Lesson 2 (notes cards, kit template/notes-cards): series and parallel circuits side by side.
# The drawing is two simple circuit diagrams with no values. Badges: 1 the current in the series loop, 2 the lamps in series,
# 3 the currents in the parallel branches, 4 the lamps in parallel.
F = 'font-family="Nunito Sans, Segoe UI, sans-serif"'
K = '#15151B'
def _badge(x, y, n):
    return '<g><circle cx="%d" cy="%d" r="17" fill="#12163A"/><text x="%d" y="%d" text-anchor="middle" %s font-weight="800" font-size="22" fill="#fff">%d</text></g>' % (x, y, x, y + 8, F, n)
def _lamp(x, y):
    return ('<circle cx="%d" cy="%d" r="17" fill="#fff" stroke="%s" stroke-width="3.2"/><path d="M%d %dL%d %dM%d %dL%d %d" stroke="%s" stroke-width="2.8"/>'
            % (x, y, K, x - 12, y - 12, x + 12, y + 12, x + 12, y - 12, x - 12, y + 12, K))
def _cell(x, y):
    return '<rect x="%d" y="%d" width="16" height="10" fill="#FBF6EA"/><path d="M%d %dV%dM%d %dV%d" stroke="%s" stroke-width="3.2"/><path d="M%d %dV%d" stroke="%s" stroke-width="5.5"/>' % (
        x - 8, y - 5, x - 7, y - 20, y + 20, x - 7, y, y, K, x + 7, y - 10, y + 10, K)
DRAW = ('<svg class="nc-cut" viewBox="0 0 300 330" role="img" aria-label="Two circuit diagrams. At the top, a series circuit: a cell and two lamps in one loop. At the bottom, a parallel circuit: a cell and two lamps in separate branches. Badge 1 is on the wire of the series loop, badge 2 on the lamps in series, badge 3 on the branches of the parallel circuit and badge 4 on the lamps in parallel.">'
        '<rect x="0" y="0" width="300" height="330" rx="18" fill="#FBF6EA"/>'
        '<text x="150" y="22" text-anchor="middle" %s font-weight="800" font-size="17" fill="#3E4675">Series</text>' % F +
        '<path d="M50 44H250V130H50Z" fill="none" stroke="%s" stroke-width="3.2"/>' % K + _cell(150, 44) + _lamp(110, 130) + _lamp(190, 130) +
        '<text x="150" y="182" text-anchor="middle" %s font-weight="800" font-size="17" fill="#3E4675">Parallel</text>' % F +
        '<path d="M50 204H250V312H50ZM50 258H250" fill="none" stroke="%s" stroke-width="3.2"/>' % K + _cell(150, 204) + _lamp(150, 258) + _lamp(150, 312) +
        _badge(30, 88, 1) + _badge(150, 104, 2) + _badge(270, 258, 3) + _badge(200, 290, 4) + '</svg>')

NOTES = {
 'id': 'c2-notes', 'module': 'Topic 11 · Lesson 2', 'source': 'K223 Topic 11 | outcomes (b) to (e)', 'obj': 'LOd',
 'heading': 'How do series and parallel circuits compare?',
 'ask': 'Tap the answer that each card describes.',
 'cue': 'Tap the answer on each card',
 'chips': ['The same', 'Adds up to the total'],
 'photo': 'socket', 'photo_alt': 'A wall socket with three rectangular holes',
 'credit': '',
 'drawing': DRAW,
 'cards': [
  {'id': 'c2-n-sci', 'title': 'Current in the series circuit', 'what': 'How the current compares at different points in the series circuit.', 'ans': ['The same'],
   'question': 'State how the current compares at different points in a series circuit.',
   'good': 'Correct. In a series circuit, the current at every point is the same.',
   'hint': 'Not yet. Is the current used up as it goes round a series circuit?',
   'model': 'In a series circuit, the current at every point is the same.'},
  {'id': 'c2-n-spd', 'title': 'P.d.s across the lamps in series', 'what': 'How the p.d.s across the lamps compare with the p.d. across the whole circuit.', 'ans': ['Adds up to the total'],
   'question': 'State how the p.d.s across the components in a series circuit compare with the p.d. across the whole circuit.',
   'good': 'Correct. In a series circuit, the sum of the p.d.s across the components is equal to the p.d. across the whole circuit.',
   'hint': 'Not yet. If the cell gives 6.0 V and one lamp has 2.5 V across it, what is the p.d. across the other lamp?',
   'model': 'In a series circuit, the sum of the p.d.s across the components is equal to the p.d. across the whole circuit.'},
  {'id': 'c2-n-pci', 'title': 'Currents in the parallel branches', 'what': 'How the branch currents compare with the current from the cell.', 'ans': ['Adds up to the total'],
   'question': 'State how the currents in the separate branches of a parallel circuit compare with the current from the source.',
   'good': 'Correct. The sum of the currents in the separate branches is equal to the current from the source.',
   'hint': 'Not yet. If the cell gives 0.90 A and one branch has 0.60 A, what is the current in the other branch?',
   'model': 'In a parallel circuit, the sum of the currents in the separate branches is equal to the current from the source.'},
  {'id': 'c2-n-ppd', 'title': 'P.d. across the lamps in parallel', 'what': 'How the p.d.s across the separate branches compare.', 'ans': ['The same'],
   'question': 'State how the p.d.s across the separate branches of a parallel circuit compare.',
   'good': 'Correct. The p.d. across the separate branches of a parallel circuit is the same.',
   'hint': 'Not yet. Is the p.d. of the cell shared between the branches, or does each branch have the full p.d.?',
   'model': 'The p.d. across the separate branches of a parallel circuit is the same.'}]}
