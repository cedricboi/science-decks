# K326 Chapter 2 Lesson 1 comics (run inside k2comics.py). Each joke is aimed at the part's commonest misconception.
def trackp(x0=10, x1=230):
    """A running track seen from the side: two lane lines."""
    return L([(x0, G - 6), (x1, G - 6)], 1.4) + L([(x0, G - 12), (x1, G - 12)], 1.2)
def car(x, y=G):
    return R(x, y - 26, 46, 16, '#fff', INK, 2, 4) + R(x + 9, y - 38, 26, 13, '#fff', INK, 2, 3) + C(x + 10, y - 8, 6) + C(x + 36, y - 8, 6)

COMICS = [
 {'key': 'lap', 'id': 'm1-comic-lap', 'after': 'm1-lab-walk', 'h1': 'How far did he actually go?', 'src': 'Notes 2.1, paragraph 6 | Chapter 1 outcome (f)',
  'alt': 'Two panels. A student runs six laps of the school track and boasts that he ran 2.4 km. His friend tells him his displacement is 0 m. He decides he went nowhere, fast.',
  'science': 'Distance is the total length of the path, so six laps of a 400 m track is a distance of 2400 m (2.4 km). Displacement is the straight-line length from the start to the end, in a specified direction. The runner ends at the starting line, so his displacement is 0 m.',
  'panels': [
   (lambda: ground() + trackp() + fig(80, acc='spiky', arms='up', lean=4),
    [(130, 22, ['Six laps of the track.', 'I ran 2.4 km!'], None)]),
   (lambda: ground() + trackp() + fig(60, acc='spiky', arms='hips') + fig(180, acc='glasses', face=-1, arms='point'),
    [(170, 22, ['Your displacement', 'is 0 m.'], None), (62, 66, ['So I went', 'nowhere.', 'Fast.'], None)]),
  ],
  'art': [
   (['spike'], 'A school running track seen from the side, drawn simply, with two lane lines along the bottom of the image. The person with short spiky hair runs across the middle, arms raised in triumph, a little out of breath.'),
   (['spike', 'specs'], 'The same running track. The person with short spiky hair, on the left, stands with both hands on the hips, proud. The person with round glasses, on the right, points at the starting line on the track.'),
  ]},
 {'key': 'way', 'id': 'm1-comic-way', 'after': 'm1-lab-velo', 'h1': 'Is a speed enough to get you home?', 'src': 'Notes 2.1, paragraph 11 | outcome (a)',
  'alt': 'Two panels. A student gets into a taxi and tells the driver to drive at 60 km/h for 20 minutes. Twenty minutes later the driver says they have gone 20 km. The student realises home was the other way.',
  'science': 'A speed tells you how fast, but not which way. Driving at 60 km/h for 20 minutes (one third of an hour) gives a distance of 20 km, in any direction. To end up at home, the taxi needs a velocity, which is a speed in a specified direction.',
  'panels': [
   (lambda: ground() + car(120) + fig(70, acc='cap', arms='point'),
    [(110, 22, ['Drive at 60 km/h', 'for 20 minutes,', 'please.'], None)]),
   (lambda: ground() + car(95) + fig(60, acc='cap', arms='shrug') + fig(190, acc='pony', face=-1),
    [(178, 22, ['Done.', '20 km.'], None), (66, 66, ['Home was', 'the other', 'way.'], None)]),
  ],
  'art': [
   (['cap'], 'A small taxi drawn simply, side view, parked in the right half of the image. The person with the cap stands on the left, beside the taxi, pointing ahead with confidence.'),
   (['cap', 'pony'], 'The same small taxi, now in the centre, parked beside an empty road with a single signpost. The person with the cap, on the left, shrugs with both hands raised. The person with a ponytail, on the right, stands beside the taxi with arms by the sides.'),
  ]},
]
