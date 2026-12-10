# G1 Chapter 2 Lesson 2 comics (run inside g1comics.py)
def paper(x, y, w=44, h=34):
    return R(x, y, w, h, '#fff', INK, 1.8, 2)
def board(x):
    o = R(x, G - 120, 110, 70, '#fff', INK, 2.2, 3) + L([(x + 55, G - 50), (x + 55, G)], 2)
    o += R(x + 20, G - 105, 70, 40, 'none', INK, 1.4, 1) + C(x + 40, G - 65, 6, '#fff', INK, 1.4) + C(x + 70, G - 65, 6, '#fff', INK, 1.4)
    return o
COMICS = [
 {'key': 'draw', 'id': 'c2-comic-draw', 'after': 'c2-func', 'h1': 'Why do we use circuit symbols?', 'src': 'Textbook p. 34 | outcome (a)',
  'alt': 'Two panels. A student has spent three hours drawing every screw of a lamp holder for her circuit. Her friend shows the same circuit as a circuit diagram. It took him ten seconds.',
  'science': 'Circuit diagrams present electrical circuits in a simplified manner with the use of circuit symbols. A lamp is drawn as a circle with a cross, and a cell as a long line and a short line. The diagram shows how the components are connected, which is all an engineer needs.',
  'panels': [
   (lambda: ground() + table(40, 120) + paper(80, G - 64) + fig(190, acc='glasses', face=-1, arms='hold'),
    [(120, 22, ['Three hours.', 'Every screw on', 'the lamp holder.'], None)]),
   (lambda: ground() + fig(60, acc='cap', arms='hold') + paper(78, G - 64) + fig(190, acc='glasses', face=-1),
    [(178, 22, ['How long', 'did yours', 'take?'], None), (60, 22, ['Ten', 'seconds.'], None)]),
  ],
  'art': [
   (['specs'], 'A classroom desk, drawn simply, on the left. On the desk lies one large sheet of paper covered in a very detailed drawing of a lamp holder with many tiny screws. The person with round glasses stands on the right, holding a pencil and looking tired and proud.'),
   (['cap', 'specs'], 'The person with the cap, on the left, holds up a small sheet of paper with a simple neat drawing of a rectangle loop on it. The person with round glasses, on the right, stares at it with arms hanging down.'),
  ]},
 {'key': 'series', 'id': 'c2-comic-series', 'after': 'c2-sorter', 'h1': 'Are two lamps side by side in parallel?', 'src': 'Textbook pp. 35 to 36 | outcome (b)',
  'alt': 'Two panels. A student says two lamps drawn side by side are obviously in parallel. Her friend takes one lamp out of the real circuit and both lamps go dark. She now says they are obviously in series.',
  'science': 'Series and parallel circuits are not told apart by how the lamps are drawn. Count the paths for current. Two lamps on one single loop are in series, however they are placed on the page. When one lamp is removed, the circuit is opened and the other lamp goes out.',
  'panels': [
   (lambda: ground() + fig(50, acc='pony', arms='point') + board(90),
    [(80, 22, ['The lamps are side', 'by side, so they’re', 'in parallel.'], None)]),
   (lambda: ground() + fig(50, acc='pony', arms='shrug') + board(90) + fig(214, acc='spiky', face=-1, arms='hold'),
    [(176, 22, ['I took one', 'lamp out.', 'Both went off.'], None), (52, 22, ['Obviously', 'series.'], None)]),
  ],
  'art': [
   (['pony'], 'A classroom whiteboard on a stand in the right half of the image. On it, a simple drawing of one rectangular loop of wire with two small circles side by side on the bottom edge. The person with a ponytail stands on the left, pointing at the whiteboard confidently.'),
   (['pony', 'spike'], 'The same whiteboard in the centre. The person with a ponytail, on the left, shrugs with both hands raised. The person with short spiky hair, on the right, holds up a small light bulb in one hand.'),
  ]},
]
