# K326 Chapter 2 Lesson 2 comics (run inside k2comics.py)
def car(x, y=G):
    return R(x, y - 26, 46, 16, '#fff', INK, 2, 4) + R(x + 9, y - 38, 26, 13, '#fff', INK, 2, 3) + C(x + 10, y - 8, 6) + C(x + 36, y - 8, 6)
def road(): return L([(8, G - 2), (232, G - 2)], 1.2) + ''.join(L([(x, G + 6), (x + 14, G + 6)], 1.4) for x in range(14, 230, 32))
def sign(x): return L([(x, G), (x, G - 66)], 2) + R(x - 22, G - 92, 44, 26, '#fff', INK, 2, 3)

COMICS = [
 {'key': 'rev', 'id': 'm2-comic-rev', 'after': 'm2-calc1', 'h1': 'Is a fast car always accelerating?', 'src': 'Notes 2.1, paragraph 15 | outcome (c)',
  'alt': 'Two panels. A student driving at a steady 90 km/h on an expressway brags about his huge acceleration. His friend points out that his speed has not changed for an hour, so his acceleration is zero.',
  'science': 'Acceleration is the rate of change of velocity, not how fast an object moves. A car moving at a constant 90 km/h in a straight line has a velocity that does not change, so its acceleration is 0 m/s².',
  'panels': [
   (lambda: road() + car(110) + fig(60, acc='bun', arms='up'),
    [(120, 22, ['90 km/h!', 'Look at my', 'acceleration!'], None)]),
   (lambda: road() + car(100) + fig(56, acc='bun', arms='hips') + fig(200, acc='glasses', face=-1, arms='point'),
    [(176, 22, ['Same 90 km/h', 'for an hour.'], None), (60, 62, ['So my', 'acceleration', 'is…'], None), (190, 96, ['Zero.'], None)]),
  ],
  'art': [
   (['bun'], 'A small car drawn simply, side view, on a straight expressway with dashed lane lines. The person with a hair bun stands on the left beside the car, both arms raised, very excited.'),
   (['bun', 'specs'], 'The same small car on the same straight expressway, in the centre. The person with a hair bun, on the left, stands with hands on the hips. The person with round glasses, on the right, points at the car calmly.'),
  ]},
 {'key': 'brake', 'id': 'm2-comic-brake', 'after': 'm2-sort', 'h1': 'Does decelerating mean going backwards?', 'src': 'Notes 2.1, paragraph 26 | outcome (c)',
  'alt': 'Two panels. A student sees a sign telling drivers to decelerate and puts the car into reverse. His friend explains that it means slow down. They are back where they started.',
  'science': 'A deceleration is a negative acceleration, so the velocity decreases and the object slows down. A decelerating car still moves forwards. Its acceleration is in the opposite direction to its velocity, but its velocity does not change direction.',
  'panels': [
   (lambda: road() + sign(190) + car(70) + fig(40, acc='cap', arms='point'),
    [(150, 22, ['"Decelerate."', 'So… reverse gear?'], None)]),
   (lambda: road() + sign(190) + car(100) + fig(56, acc='cap', arms='shrug') + fig(160, acc='pony', face=-1),
    [(166, 22, ['It means', 'slow down.'], None), (60, 62, ['Too late.', 'We are back', 'at the start.'], None)]),
  ],
  'art': [
   (['cap'], 'A straight road with dashed lane lines and a blank road sign on a post on the right. A small car stands on the road. The person with the cap stands on the left, pointing at the blank sign with a puzzled look.'),
   (['cap', 'pony'], 'The same road, blank sign and small car, the car a little further left than before. The person with the cap, on the left, shrugs with both hands raised. The person with a ponytail, in the middle right, stands with arms folded.'),
  ]},
]
