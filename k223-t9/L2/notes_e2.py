# The notes page of K223 Topic 9 Lesson 2 (notes cards, kit template/notes-cards): which region does each job.
# The drawing is a simple numbered strip, top to bottom in order of increasing frequency. It carries no values, so it is drawn here.
def _box(y, label, n=None):
    s = '<rect x="70" y="%d" width="170" height="44" rx="9" fill="%s" stroke="#15151B" stroke-width="2.4"/>' % (y, '#fff')
    if n is None:
        s += '<text x="155" y="%d" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="700" font-size="21" fill="#15151B">%s</text>' % (y + 29, label)
    else:
        s += '<g><circle cx="155" cy="%d" r="17" fill="#12163A"/><text x="155" y="%d" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="800" font-size="24" fill="#fff">%d</text></g>' % (y + 22, y + 30, n)
    return s

ROWS = [('Radio waves', None), ('Microwaves', 2), ('Infrared', 4), ('Visible light', None), ('Ultraviolet', 3), ('X-rays', None), ('Gamma rays', 1)]
DRAW = ('<svg class="nc-cut" viewBox="0 0 260 390" role="img" aria-label="The seven regions of the electromagnetic spectrum from top to bottom in order of increasing frequency. Four regions are covered by numbers: microwaves by 2, infrared by 4, ultraviolet by 3 and gamma rays by 1. The others are radio waves, visible light and X-rays.">'
        '<rect x="0" y="0" width="260" height="390" rx="18" fill="#FBF6EA"/>'
        + ''.join(_box(16 + i * 52, lab, n) for i, (lab, n) in enumerate(ROWS)) +
        '<path d="M36 28V352" stroke="#15151B" stroke-width="3"/><path d="M36 366l-9-16h18z" fill="#15151B"/>'
        '<text transform="translate(22 195) rotate(-90)" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="800" font-size="17" fill="#3E4675">Frequency increases</text>'
        '</svg>')

NOTES = {
 'id': 'e2-notes', 'module': 'Topic 9 · Lesson 2', 'source': 'K223 Topic 9 | outcome (c)', 'obj': 'LOc',
 'heading': 'Which region does each job?',
 'ask': 'Tap the region that each card describes.',
 'cue': 'Tap one region on each card',
 'chips': ['Microwaves', 'Infrared', 'Ultraviolet', 'Gamma rays'],
 'photo': 'uvwater', 'photo_alt': 'A cut-away model of an ultraviolet disinfection unit used in NEWater plants',
 'credit': 'Photo by Z22, CC BY-SA 4.0, via Wikimedia Commons. Drawing made for this lesson.',
 'drawing': DRAW,
 'cards': [
  {'id': 'e2-n-gamma', 'title': 'Sterilising sealed syringes', 'what': 'It passes through the pack and kills bacteria.', 'ans': ['Gamma rays'],
   'question': 'Name the region of the electromagnetic spectrum used to sterilise syringes sealed in plastic packs.',
   'good': 'Correct. Gamma rays pass through the sealed pack and kill the bacteria.',
   'hint': 'Not yet. Which region carries the most energy and is used to sterilise food?',
   'model': 'Gamma rays are used to sterilise medical equipment.'},
  {'id': 'e2-n-micro', 'title': 'Satellite TV and mobile phones', 'what': 'It also cooks food in an oven.', 'ans': ['Microwaves'],
   'question': 'Name the region of the electromagnetic spectrum used for satellite TV and mobile phones.',
   'good': 'Correct. Microwaves carry satellite TV and mobile phone signals.',
   'hint': 'Not yet. Which region is absorbed by the water in food in an oven?',
   'model': 'Microwaves are used for satellite TV and mobile phones.'},
  {'id': 'e2-n-uv', 'title': 'Disinfecting NEWater', 'what': 'It is also used to check bank notes.', 'ans': ['Ultraviolet'],
   'question': 'Name the region of the electromagnetic spectrum used to disinfect water.',
   'good': 'Correct. Ultraviolet radiation kills the bacteria in the water.',
   'hint': 'Not yet. Which region lies just beyond violet light?',
   'model': 'Ultraviolet radiation is used to disinfect water.'},
  {'id': 'e2-n-ir', 'title': 'Thermal imaging at Changi', 'what': 'A warmer body gives out more of it.', 'ans': ['Infrared'],
   'question': 'Name the region of the electromagnetic spectrum detected by a thermal imaging camera.',
   'good': 'Correct. A thermal imaging camera detects infrared radiation.',
   'hint': 'Not yet. Which region did the cameras at Changi Airport detect in 2003?',
   'model': 'Thermal imaging cameras detect infrared radiation.'}]}
