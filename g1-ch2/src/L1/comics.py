# G1 Chapter 2 Lesson 1 comics (run inside g1comics.py). Each joke is aimed at the part's commonest misconception.
def bench(x, lit=True, am=None, vm=None):
    """A school bench with cells, a lamp and a meter on it, joined by wires."""
    o = table(x, 120) + cellbox(x + 8) + lampp(x + 92, G - 52, lit)
    o += wire([(x + 46, G - 11), (x + 60, G - 11), (x + 60, G - 34), (x + 88, G - 34)]) + wire([(x + 8, G - 11), (x + 4, G - 11), (x + 4, G - 46), (x + 30, G - 62)])
    if am: o += meter(x + 30, G - 70, 'A') + wire([(x + 44, G - 70), (x + 96, G - 70), (x + 96, G - 52)])
    if vm: o += meter(x + 30, G - 70, 'V') + wire([(x + 44, G - 70), (x + 96, G - 70), (x + 96, G - 52)])
    return o

COMICS = [
 {'key': 'amps', 'id': 'c1-comic-amps', 'after': 'c1-lab-current', 'h1': 'How much current is stored in a lamp?', 'src': 'Textbook p. 25 | outcome (c)',
  'alt': 'Two panels. A student connects an ammeter across a lamp to see how much current is stored inside it. The lamp goes out. He decides the lamp is empty.',
  'science': 'A lamp does not store current. Current passes through the lamp in a closed circuit. An ammeter must be connected in series to the lamp. Connected across the lamp, the ammeter gives the current an easy path around the lamp, so almost no current passes through the lamp and it goes out.',
  'panels': [
   (lambda: ground() + fig(56, acc='spiky', arms='point') + bench(100, True, am=True),
    [(70, 22, ['Let’s see how much', 'current is stored', 'inside this lamp.'], None)]),
   (lambda: ground() + fig(56, acc='spiky', arms='hips') + bench(100, False, am=True) + fig(220, acc='bun', face=-1, arms='point'),
    [(178, 22, ['It went out', 'when you put', 'the ammeter', 'across it.'], None), (52, 22, ['Empty.', 'Told you.'], None)]),
  ],
  'art': [
   (['spike'], 'A school science bench, drawn simply, in the right half of the image: two electric cells in a holder, a small glowing light bulb in a holder, and a small boxy meter, joined by wires. The person with short spiky hair stands on the left, pointing proudly at the glowing bulb.'),
   (['spike', 'bun'], 'The same bench in the centre, but the light bulb is now dark. The person with short spiky hair, on the left, stands with both hands on the hips, confident. The person with a hair bun, on the right, points at the dark bulb.'),
  ]},
 {'key': 'volts', 'id': 'c1-comic-volts', 'after': 'c1-lab-voltage', 'h1': 'Does voltage flow through a voltmeter?', 'src': 'Textbook p. 28 | outcome (c)',
  'alt': 'Two panels. A student puts a voltmeter in the loop of a lamp circuit because voltage flows round the circuit. The lamp goes dark. She says the voltmeter is busy measuring.',
  'science': 'Voltage is measured across a component, so a voltmeter must be connected in parallel to the component. A voltmeter has a very high resistance. Connected in series, it lets almost no current pass, so the lamp goes out.',
  'panels': [
   (lambda: ground() + fig(56, acc='cap', arms='point') + bench(100, True, vm=True),
    [(80, 22, ['Voltage flows round', 'the circuit, so the', 'voltmeter goes in the loop.'], None)]),
   (lambda: ground() + fig(56, acc='cap', arms='shrug') + bench(100, False, vm=True) + fig(220, acc='glasses', face=-1),
    [(178, 22, ['The lamp', 'went off.'], None), (56, 22, ['Shh.', 'It’s', 'measuring.'], None)]),
  ],
  'art': [
   (['cap'], 'A school science bench, drawn simply, in the right half of the image: two electric cells in a holder, a small glowing light bulb in a holder, and a small boxy meter, joined in one loop of wire. The person with the cap stands on the left, pointing at the meter.'),
   (['cap', 'specs'], 'The same bench in the centre, but the light bulb is now dark. The person with the cap, on the left, shrugs with both hands raised. The person with round glasses, on the right, looks at the dark bulb with arms by the sides.'),
  ]},
 {'key': 'ohms', 'id': 'c1-comic-ohms', 'after': 'c1-lab-resist', 'h1': 'Can you measure resistance with the cells still in?', 'src': 'Textbook p. 30 | outcome (c)',
  'alt': 'Two panels. A student measures the resistance of a resistor while the cells are still connected, to save time. The reading makes no sense, and she blames the resistor.',
  'science': 'A multimeter measures the resistance of a component only when no electric cell or other power source is connected to it. With the cells still connected, the reading is wrong. Take the cells out first, then touch the probes to the two ends of the resistor.',
  'panels': [
   (lambda: ground() + fig(56, acc='bun', arms='hold') + bench(100, True, am=True),
    [(80, 22, ['Measuring resistance.', 'Leaving the cells in', 'saves time.'], None)]),
   (lambda: ground() + fig(56, acc='bun', arms='hold') + bench(100, True, am=True) + fig(220, acc='pony', face=-1, arms='point'),
    [(182, 22, ['The reading', 'makes no', 'sense.'], None), (52, 22, ['Faulty', 'resistor.'], None)]),
  ],
  'art': [
   (['bun'], 'A school science bench, drawn simply, in the right half of the image: two electric cells in a holder, a small resistor and a glowing light bulb joined by wires, and a small handheld meter with two probe wires. The person with a hair bun stands on the left, holding the two probes against the resistor.'),
   (['bun', 'pony'], 'The same bench in the centre. The person with a hair bun, on the left, still holds the two probes against the resistor and looks confident. The person with a ponytail, on the right, points at the handheld meter.'),
  ]},
]
