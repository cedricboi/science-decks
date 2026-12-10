# G1 Chapter 2 Lesson 5 comics
def dryer(x, y, smoke=False):
    o = R(x, y, 26, 14, '#fff', INK, 1.8, 4) + L([(x + 6, y + 14), (x + 2, y + 32)], 3)
    if smoke: o += ''.join('<path d="M%d %d q 6 -8 0 -16 q -6 -8 0 -16" fill="none" stroke="%s" stroke-width="1.4"/>' % (x + 8 + i * 8, y - 2, INK) for i in range(3))
    return o
def kettle(x, y):
    return R(x, y, 24, 28, '#fff', INK, 1.8, 6) + L([(x + 24, y + 8), (x + 32, y + 14), (x + 24, y + 22)], 1.8)
COMICS = [
 {'key': 'dryer', 'id': 'c5-comic-dryer', 'after': 'c5-lab-ratings', 'h1': 'Does a higher voltage make a hair dryer faster?', 'src': 'Textbook p. 43 | outcome (k)',
  'alt': 'Two panels. A student plugs a 110 V hair dryer bought overseas into a 230 V socket, saying it will dry her hair twice as fast. It starts to smoke. She says it did finish in record time.',
  'science': 'The voltage rating tells us the voltage the appliance is designed to be used with. A 110 V hair dryer on Singapore’s 230 V mains has a current that is too large, which can damage it or start a fire. A transformer that decreases the voltage is needed.',
  'panels': [
   (lambda: ground() + fig(70, acc='cap', arms='hold') + dryer(84, G - 60),
    [(96, 22, ['A 110 V dryer on 230 V.', 'It’ll dry my hair', 'twice as fast.'], None)]),
   (lambda: ground() + fig(70, acc='cap', arms='hold') + dryer(84, G - 60, True) + fig(200, acc='glasses', face=-1, arms='point'),
    [(178, 22, ['It’s smoking.'], None), (60, 22, ['Record', 'time.'], None)]),
  ],
  'art': [
   (['cap'], 'A plain room with a wall socket on the right. The person with the cap stands on the left, holding a hair dryer up to the head, with its cable going to the wall socket, looking pleased.'),
   (['cap', 'specs'], 'The same room. The hair dryer held by the person with the cap, on the left, gives off three curly lines of smoke. The person with round glasses, on the right, points at the smoke.'),
  ]},
 {'key': 'joule', 'id': 'c5-comic-joule', 'after': 'c5-calc3', 'h1': 'Does a 2000 W kettle use only 2000 J?', 'src': 'Textbook p. 46 | outcome (l)',
  'alt': 'Two panels. A student says a 2000 W kettle uses 2000 J and is done. His friend points out that the kettle has been on for three minutes. He looks at the kettle.',
  'science': 'A power rating of 2000 W means 2000 J of electrical energy is converted every second. In three minutes, 180 s, the kettle converts 2000 × 180 = 360 000 J. The energy used depends on the power and on the time.',
  'panels': [
   (lambda: ground() + table(110, 100) + kettle(150, G - 58) + fig(60, acc='spiky', arms='point'),
    [(90, 22, ['A 2000 W kettle', 'uses 2000 J.', 'Done.'], None)]),
   (lambda: ground() + table(110, 100) + kettle(150, G - 58) + fig(60, acc='spiky', arms='chin') + fig(232, acc='bun', face=-1, arms='point'),
    [(180, 22, ['It’s been on', 'for three', 'minutes.'], None), (56, 22, ['Done', '180 times.'], None)]),
  ],
  'art': [
   (['spike'], 'A kitchen counter in the centre with an electric kettle on it, steaming. The person with short spiky hair stands on the left, pointing at the kettle and looking sure of himself.'),
   (['spike', 'bun'], 'The same counter and steaming kettle. The person with short spiky hair, on the left, has one hand on the chin. The person with a hair bun, on the right, points at the kettle.'),
  ]},
]
