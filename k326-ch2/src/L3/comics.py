# K326 Chapter 2 Lesson 3 comics (run inside k2comics.py)
def board(x, y, kind):
    """A small graph on a board: kind 'up' (line sloping up) or 'flat' (horizontal line)."""
    o = R(x, y, 70, 50, '#fff', INK, 2, 3) + L([(x + 8, y + 6), (x + 8, y + 44), (x + 64, y + 44)], 1.6)
    o += L([(x + 10, y + 42), (x + 60, y + 12)], 2.2) if kind == 'up' else L([(x + 10, y + 24), (x + 62, y + 24)], 2.2)
    return o
def car(x, y=G):
    return R(x, y - 26, 46, 16, '#fff', INK, 2, 4) + R(x + 9, y - 38, 26, 13, '#fff', INK, 2, 3) + C(x + 10, y - 8, 6) + C(x + 36, y - 8, 6)

COMICS = [
 {'key': 'hill', 'id': 'm3-comic-hill', 'after': 'm3-lab-dt', 'h1': 'Does a distance-time graph show a hill?', 'src': 'Notes 2.2, paragraph 29 | outcome (e)',
  'alt': 'Two panels. A student sees his friend’s distance-time graph for a bike ride sloping upwards and says she cycled up a mountain. She says it was East Coast Park, which is flat. He calls her a liar.',
  'science': 'A distance-time graph shows how the distance from the starting point changes with time. It is not a picture of the road. A line sloping upwards means the distance keeps increasing, even on a flat road.',
  'panels': [
   (lambda: ground() + board(150, 70, 'up') + fig(70, acc='glasses', arms='point'),
    [(120, 22, ['Your cycling graph', 'goes up. You climbed', 'a mountain!'], None)]),
   (lambda: ground() + board(150, 70, 'up') + fig(60, acc='glasses', arms='hips') + fig(200, acc='pony', face=-1),
    [(176, 22, ['East Coast Park.', 'Totally flat.'], None), (60, 68, ['Liar.'], None)]),
  ],
  'art': [
   (['specs'], 'A small whiteboard on a stand in the right half of the image, with a simple graph frame drawn on it and one straight line rising from bottom left to top right. The person with round glasses stands on the left, pointing at the line, amazed.'),
   (['specs', 'pony'], 'The same whiteboard and graph, slightly right of centre. The person with round glasses, on the left, stands with hands on the hips, suspicious. The person with a ponytail, on the right, shrugs calmly.'),
  ]},
 {'key': 'flat', 'id': 'm3-comic-flat', 'after': 'm3-sort', 'h1': 'Does a flat line mean the car is parked?', 'src': 'Notes 2.2, paragraph 32 | outcome (g)',
  'alt': 'Two panels. A student looks at a speed-time graph with a flat line and says the car is parked. The driver shouts from the car that she is doing 90 km/h. The student says she is parked very fast, then.',
  'science': 'On a speed-time graph, a horizontal line means the speed does not change, so the car moves at a uniform speed. A car at rest has a speed of 0 m/s, which is a line along the time axis.',
  'panels': [
   (lambda: ground() + board(140, 70, 'flat') + fig(70, acc='bun', arms='point'),
    [(120, 22, ['Flat line.', 'The car is parked.'], None)]),
   (lambda: ground() + car(140) + fig(70, acc='bun', arms='shrug'),
    [(170, 22, ['I am doing', '90 km/h!'], None), (64, 68, ['Parked', 'very fast,', 'then.'], None)]),
  ],
  'art': [
   (['bun'], 'A small whiteboard on a stand in the right half of the image, with a simple graph frame drawn on it and one horizontal line across the middle. The person with a hair bun stands on the left, pointing at the line, very sure.'),
   (['bun'], 'A small car drawn simply, side view, on a road in the right half of the image, with speed lines behind it to show it is moving fast. The person with a hair bun stands on the left and shrugs.'),
  ]},
]
