# G1 Chapter 2 Lesson 6 comics
def billp(x, y):
    return R(x, y, 34, 44, '#fff', INK, 1.8, 2) + ''.join(L([(x + 6, y + 10 + i * 8), (x + 28, y + 10 + i * 8)], 1.2) for i in range(4))
def aircon(x, y, cold=True):
    o = R(x, y, 70, 22, '#fff', INK, 2, 5)
    if cold: o += ''.join(L([(x + 12 + i * 16, y + 26), (x + 8 + i * 16, y + 40)], 1.3) for i in range(4))
    return o
def window(x, y):
    return R(x, y, 40, 50, '#fff', INK, 2, 2) + L([(x, y), (x - 14, y + 8), (x - 14, y + 58), (x, y + 50)], 1.8)
COMICS = [
 {'key': 'plant', 'id': 'c6-comic-plant', 'after': 'c6-lab-bill', 'h1': 'Does 400 kW h mean you own a power station?', 'src': 'Textbook p. 48 | outcome (n)',
  'alt': 'Two panels. A student reads 400 kW h on his family’s electricity bill and decides the family must own a power station. His friend says it is the energy used in a whole month. He is disappointed.',
  'science': 'The kilowatt-hour is a unit of electrical energy, not power. 400 kW h is the electrical energy the household used over the whole month. A 1 kW appliance used for 400 hours uses 400 kW h.',
  'panels': [
   (lambda: ground() + fig(70, acc='spiky', arms='hold') + billp(84, G - 78),
    [(96, 22, ['400 kW h?', 'We must own a', 'power station.'], None)]),
   (lambda: ground() + fig(70, acc='spiky', arms='hold') + billp(84, G - 78) + fig(200, acc='pony', face=-1, arms='point'),
    [(178, 22, ['That’s the energy', 'used in a', 'whole month.'], None), (56, 22, ['So no', 'station?'], None)]),
  ],
  'art': [
   (['spike'], 'A plain room. The person with short spiky hair stands on the left, holding up a sheet of paper (a bill) close to the face with both hands, looking amazed.'),
   (['spike', 'pony'], 'The same room. The person with short spiky hair, on the left, lowers the sheet of paper, looking disappointed. The person with a ponytail, on the right, points at the paper.'),
  ]},
 {'key': 'ticks', 'id': 'c6-comic-ticks', 'after': 'c6-sorter', 'h1': 'Does a 5-tick air-conditioner save energy with the windows open?', 'src': 'Textbook p. 49 | outcome (o)',
  'alt': 'Two panels. A student buys a 5-tick air-conditioner and runs it all day with the windows open because it is efficient. Her friend points at the open window. She says the outside is now very efficiently cooled.',
  'science': 'An appliance with more ticks has higher energy efficiency, but it still converts electrical energy whenever it is switched on. With the windows open, cool air escapes and the air-conditioner runs harder. Reducing electrical energy wastage means using efficient appliances and reducing their use.',
  'panels': [
   (lambda: ground() + fig(60, acc='bun', arms='point') + aircon(120, G - 120) + window(170, G - 90),
    [(80, 22, ['Five ticks. So I can', 'leave it on all day', 'with the windows open.'], None)]),
   (lambda: ground() + fig(60, acc='bun', arms='hips') + aircon(110, G - 120) + window(170, G - 90) + fig(226, acc='cap', face=-1, arms='point'),
    [(184, 22, ['The cold air', 'is going', 'outside.'], None), (60, 22, ['Efficiently.'], None)]),
  ],
  'art': [
   (['bun'], 'A bedroom with an air-conditioner high on the wall in the centre, blowing cold air lines, and a wide-open window on the right. The person with a hair bun stands on the left, pointing proudly at the air-conditioner.'),
   (['bun', 'cap'], 'The same bedroom. Cold air lines from the air-conditioner drift out through the open window. The person with a hair bun, on the left, stands with hands on the hips. The person with the cap, on the right, points at the open window.'),
  ]},
]
