# G1 Chapter 2 Lesson 4 comics
def rack(x, n):
    o = table(x, 120) + cellbox(x + 4) + meter(x + 100, G - 46, 'A')
    for i in range(n): o += R(x + 46, G - 70 + i * 12, 30, 8, '#fff', INK, 1.6, 1)
    return o
def flat(x):
    o = R(x, G - 110, 130, 110, '#fff', INK, 2.2, 3)
    o += R(x + 10, G - 60, 26, 50, '#fff', INK, 1.6, 2) + R(x + 48, G - 40, 30, 22, '#fff', INK, 1.6, 2) + C(x + 105, G - 30, 13, '#fff', INK, 1.6)
    return o + wire([(x + 4, G - 100), (x + 126, G - 100)])
COMICS = [
 {'key': 'slow', 'id': 'c4-comic-slow', 'after': 'c4-lab-eff', 'h1': 'Do more resistors in parallel slow the current?', 'src': 'Textbook p. 41 | outcome (i)',
  'alt': 'Two panels. A student adds more resistors in parallel to slow the current down. The ammeter reading goes up instead. He decides these are fast resistors.',
  'science': 'When the number of resistors connected in parallel increases, the effective resistance decreases. Each new resistor gives the current another path, so the current through the battery increases.',
  'panels': [
   (lambda: ground() + fig(50, acc='glasses', arms='point') + rack(90, 2),
    [(84, 22, ['More resistors in', 'parallel. That will slow', 'the current down.'], None)]),
   (lambda: ground() + fig(50, acc='glasses', arms='chin') + rack(90, 4) + fig(226, acc='cap', face=-1, arms='point'),
    [(178, 22, ['The ammeter', 'just went up.'], None), (52, 22, ['Fast', 'resistors.'], None)]),
  ],
  'art': [
   (['specs'], 'A school bench in the right half of the image with a battery, a small boxy meter and two small resistors side by side on short parallel wires. The person with round glasses stands on the left, pointing at the resistors confidently.'),
   (['specs', 'cap'], 'The same bench in the centre, now with four small resistors side by side. The person with round glasses, on the left, has one hand on the chin. The person with the cap, on the right, points at the meter.'),
  ]},
 {'key': 'flat', 'id': 'c4-comic-flat', 'after': 'c4-lab-flat', 'h1': 'What if a flat were wired in series?', 'src': 'Textbook p. 42 | outcome (j)',
  'alt': 'Two panels. A student shows his dream flat with every appliance wired in series. His friend asks why the washing machine, the refrigerator and the television are all on. He says he is charging his phone.',
  'science': 'Household appliances are connected in parallel. This allows each appliance to be switched on and off individually, and a faulty appliance does not affect the others. In a series circuit every appliance would have to be on for any one of them to work.',
  'panels': [
   (lambda: ground() + fig(50, acc='spiky', arms='point') + flat(90),
    [(90, 22, ['My dream flat.', 'Everything wired', 'in series.'], None)]),
   (lambda: ground() + fig(50, acc='spiky', arms='hold') + flat(90) + fig(228, acc='pony', face=-1, arms='point'),
    [(176, 22, ['Why is every', 'appliance on?'], None), (52, 22, ['Charging', 'my phone.'], None)]),
  ],
  'art': [
   (['spike'], 'A simple cut-away of a small flat in the right half of the image: a refrigerator, a television and a round washing machine door, all joined by one long wire. The person with short spiky hair stands on the left, pointing at the flat proudly.'),
   (['spike', 'pony'], 'The same flat in the centre, with short motion lines around the refrigerator, television and washing machine to show they are all running. The person with short spiky hair, on the left, holds up a small phone with a cable. The person with a ponytail, on the right, points at the running appliances.'),
  ]},
]
