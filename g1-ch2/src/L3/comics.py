# G1 Chapter 2 Lesson 3 comics
def two(x, lit=True):
    o = table(x, 130) + cellbox(x + 6) + lampp(x + 70, G - 52, lit) + lampp(x + 112, G - 52, lit)
    return o + wire([(x + 44, G - 11), (x + 126, G - 11), (x + 126, G - 38)]) + wire([(x + 6, G - 11), (x + 2, G - 11), (x + 2, G - 38), (x + 66, G - 38)])
def many(x, n=8, lit=True):
    o = table(x, 150) + cellbox(x + 4)
    for i in range(n): o += lampp(x + 52 + i * 13, G - 48, lit) if i % 2 == 0 else ''
    return o + wire([(x + 42, G - 11), (x + 150, G - 11)])
COMICS = [
 {'key': 'eat', 'id': 'c3-comic-eat', 'after': 'c3-calc1', 'h1': 'Does the first lamp eat some of the current?', 'src': 'Textbook p. 37 | outcome (d)',
  'alt': 'Two panels. A student says the first lamp in a series circuit eats some of the current and the second lamp gets the leftovers. Her friend shows that both ammeters read 0.10 A. She decides the first lamp is polite.',
  'science': 'There is only one path for current in a series circuit, so the current is the same at every point. Both ammeters read 0.10 A. A lamp converts electrical energy to light energy and thermal energy, but it does not use up current.',
  'panels': [
   (lambda: ground() + fig(50, acc='bun', arms='point') + two(90),
    [(80, 22, ['The first lamp eats', 'some current. The second', 'gets the leftovers.'], None)]),
   (lambda: ground() + fig(50, acc='bun', arms='chin') + two(90) + fig(226, acc='glasses', face=-1, arms='point'),
    [(178, 22, ['Both ammeters', 'read 0.10 A.'], None), (52, 22, ['Polite', 'lamp.'], None)]),
  ],
  'art': [
   (['bun'], 'A school bench in the right half of the image with two electric cells in a holder and two small glowing light bulbs in holders, joined in one loop of wire, with two small boxy meters in the loop. The person with a hair bun stands on the left, pointing at the first bulb.'),
   (['bun', 'specs'], 'The same bench in the centre. The person with a hair bun, on the left, has one hand on the chin, thinking. The person with round glasses, on the right, points at the two small meters.'),
  ]},
 {'key': 'ten', 'id': 'c3-comic-ten', 'after': 'c3-calc2', 'h1': 'Do ten lamps in series give ten times the light?', 'src': 'Textbook p. 39 | outcome (f)',
  'alt': 'Two panels. A student wires ten lamps in series to one battery for ten times the light. The lamps glow very dimly. He calls it mood lighting.',
  'science': 'In a series circuit, the voltage of the battery is shared between the lamps. Ten identical lamps on a 3.0 V battery have only 0.3 V across each lamp, so each lamp is much dimmer. In parallel, each lamp would have the full 3.0 V.',
  'panels': [
   (lambda: ground() + fig(50, acc='spiky', arms='up') + many(80),
    [(90, 22, ['Ten lamps in series.', 'Ten times the light.'], None)]),
   (lambda: ground() + fig(50, acc='spiky', arms='shrug') + many(80, lit=False) + fig(228, acc='pony', face=-1, arms='hips'),
    [(176, 22, ['It’s darker', 'than one', 'lamp.'], None), (54, 22, ['Mood', 'lighting.'], None)]),
  ],
  'art': [
   (['spike'], 'A long school bench in the right half of the image with one battery and a long row of ten tiny light bulbs in holders, all joined in one single loop of wire. The bulbs glow very faintly. The person with short spiky hair stands on the left with both arms raised, excited.'),
   (['spike', 'pony'], 'The same bench, the ten tiny bulbs barely glowing. The person with short spiky hair, on the left, shrugs. The person with a ponytail, on the right, has both hands on the hips.'),
  ]},
]
