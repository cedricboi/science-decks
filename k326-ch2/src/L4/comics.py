# K326 Chapter 2 Lesson 4 comics (run inside k2comics.py)
def board(x, y):
    """A small speed-time graph on a board with the area under it shaded."""
    return (R(x, y, 76, 52, '#fff', INK, 2, 3) + '<path d="M%d %d L %d %d L %d %d L %d %d Z" fill="#C9CDF5"/>' % (x + 10, y + 44, x + 30, y + 16, x + 66, y + 16, x + 66, y + 44)
            + L([(x + 8, y + 6), (x + 8, y + 46), (x + 70, y + 46)], 1.6) + L([(x + 10, y + 44), (x + 30, y + 16), (x + 66, y + 16)], 2.2))

COMICS = [
 {'key': 'area', 'id': 'm4-comic-area', 'after': 'm4-calc1', 'h1': 'What does the area under the graph give?', 'src': 'Notes 2.2, paragraph 36 | outcome (h)',
  'alt': 'Two panels. A student works out the area under a speed-time graph, gets 96 and says the acceleration is 96. Her friend asks why the unit is metres. She says it is a very long acceleration.',
  'science': 'The area under a speed-time graph is a speed multiplied by a time, so it gives the distance travelled, in metres. The acceleration is the gradient of a speed-time graph, in m/s².',
  'panels': [
   (lambda: ground() + board(140, 66) + fig(70, acc='glasses', arms='point'),
    [(110, 22, ['The area is 96.', 'So the acceleration', 'is 96!'], None)]),
   (lambda: ground() + board(140, 66) + fig(60, acc='glasses', arms='hips') + fig(212, acc='bun', face=-1),
    [(180, 22, ['Then why is the', 'unit metres?'], None), (64, 70, ['A very long', 'acceleration.'], None)]),
  ],
  'art': [
   (['specs'], 'A small whiteboard on a stand in the right half of the image, with a simple graph on it: a line that rises and then goes flat, with the area under the line shaded. The person with round glasses stands on the left, pointing at the shaded area, proud.'),
   (['specs', 'bun'], 'The same whiteboard and shaded graph, slightly right of centre. The person with round glasses, on the left, stands with hands on the hips. The person with a hair bun, on the far right, tilts the head, unconvinced.'),
  ]},
 {'key': 'drop', 'id': 'm4-comic-drop', 'after': 'm4-calc2', 'h1': 'Do heavier things fall faster?', 'src': 'Notes 2.3, paragraphs 40 and 41 | outcome (i)',
  'alt': 'Two panels. A student holds a big heavy ball and a small light ball and says heavy things fall faster. He drops them and they land together. He says the small one cheated.',
  'science': 'Without air resistance, all objects fall with the same acceleration, about 10 m/s², whatever their mass. Two balls of different mass dropped together from the same height land together, because air resistance is very small for both of them.',
  'panels': [
   (lambda: ground() + fig(110, acc='cap', arms='up') + C(97, G - 79, 9, '#fff') + C(124, G - 76, 4, '#fff'),
    [(120, 22, ['Heavy things', 'fall faster.', 'Watch.'], None)]),
   (lambda: ground() + fig(80, acc='cap', arms='shrug') + C(140, G - 9, 9, '#fff') + C(160, G - 4, 4, '#fff') + fig(205, acc='pony', face=-1),
    [(186, 22, ['They landed', 'together.'], None), (70, 66, ['The small', 'one cheated.'], None)]),
  ],
  'art': [
   (['cap'], 'The person with the cap stands in the centre, arms raised, holding a large heavy ball in one hand and a small light ball in the other, at the same height, about to drop them.'),
   (['cap', 'pony'], 'The large ball and the small ball lie side by side on the floor in the middle of the image. The person with the cap, on the left, shrugs. The person with a ponytail, on the right, points at the two balls.'),
  ]},
]
