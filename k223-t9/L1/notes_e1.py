# The notes page of K223 Topic 9 Lesson 1 (notes cards, kit template/notes-cards): where four regions sit in the spectrum.
# The drawing is a simple numbered strip, top to bottom in order of increasing frequency. It carries no values, so it is drawn here.
def _box(y, label, n=None):
    s = '<rect x="70" y="%d" width="170" height="44" rx="9" fill="%s" stroke="#15151B" stroke-width="2.4"/>' % (y, '#fff')
    if n is None:
        s += '<text x="155" y="%d" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="700" font-size="21" fill="#15151B">%s</text>' % (y + 29, label)
    else:
        s += '<g><circle cx="155" cy="%d" r="17" fill="#12163A"/><text x="155" y="%d" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="800" font-size="24" fill="#fff">%d</text></g>' % (y + 22, y + 30, n)
    return s

ROWS = [('Radio waves', 3), ('Microwaves', None), ('Infrared', 1), ('Visible light', None), ('Ultraviolet', 2), ('X-rays', None), ('Gamma rays', 4)]
DRAW = ('<svg class="nc-cut" viewBox="0 0 260 390" role="img" aria-label="The seven regions of the electromagnetic spectrum from top to bottom in order of increasing frequency. Four regions are covered by the numbers 3, 1, 2 and 4, from the top. The others are microwaves, visible light and X-rays.">'
        '<rect x="0" y="0" width="260" height="390" rx="18" fill="#FBF6EA"/>'
        + ''.join(_box(16 + i * 52, lab, n) for i, (lab, n) in enumerate(ROWS)) +
        '<path d="M36 28V352" stroke="#15151B" stroke-width="3"/><path d="M36 366l-9-16h18z" fill="#15151B"/>'
        '<text transform="translate(22 195) rotate(-90)" text-anchor="middle" font-family="Nunito Sans, Segoe UI, sans-serif" font-weight="800" font-size="17" fill="#3E4675">Frequency increases</text>'
        '</svg>')

NOTES = {
 'id': 'e1-notes', 'module': 'Topic 9 · Lesson 1', 'source': 'K223 Topic 9 | outcome (b)', 'obj': 'LOb',
 'heading': 'How are the regions of the spectrum arranged?',
 'ask': 'Tap the region that each card describes.',
 'cue': 'Tap one region on each card',
 'chips': ['Radio waves', 'Infrared', 'Ultraviolet', 'Gamma rays'],
 'photo': 'prism', 'photo_alt': 'White light passing through a glass prism and splitting into colours',
 'credit': 'Photo by Hankwang, CC BY-SA 3.0, via Wikimedia Commons. Drawing made for this lesson.',
 'drawing': DRAW,
 'cards': [
  {'id': 'e1-n-ir', 'title': 'Just after microwaves', 'what': 'A TV remote control gives this out.', 'ans': ['Infrared'],
   'question': 'Name the region of the electromagnetic spectrum between microwaves and visible light.',
   'good': 'Correct. Infrared radiation has a higher frequency than microwaves and a lower frequency than visible light.',
   'hint': 'Not yet. Which region did the phone camera show at the front of the TV remote control?',
   'model': 'Infrared radiation lies between microwaves and visible light.'},
  {'id': 'e1-n-uv', 'title': 'Just after visible light', 'what': 'Its name means beyond violet.', 'ans': ['Ultraviolet'],
   'question': 'Name the region of the electromagnetic spectrum between visible light and X-rays.',
   'good': 'Correct. Ultraviolet radiation has a higher frequency than visible light and a lower frequency than X-rays.',
   'hint': 'Not yet. Which colour of visible light has the highest frequency?',
   'model': 'Ultraviolet radiation lies between visible light and X-rays.'},
  {'id': 'e1-n-radio', 'title': 'Lowest frequency', 'what': 'It carried the messages from Perseverance.', 'ans': ['Radio waves'],
   'question': 'Name the region of the electromagnetic spectrum with the lowest frequency and the longest wavelength.',
   'good': 'Correct. Radio waves have the lowest frequency, so radio waves have the longest wavelength.',
   'hint': 'Not yet. Which region sits at the end of the spectrum with the lowest frequency?',
   'model': 'Radio waves have the lowest frequency and the longest wavelength.'},
  {'id': 'e1-n-gamma', 'title': 'Highest frequency', 'what': 'It carries the most energy.', 'ans': ['Gamma rays'],
   'question': 'Name the region of the electromagnetic spectrum with the highest frequency and the shortest wavelength.',
   'good': 'Correct. Gamma rays have the highest frequency, so gamma rays have the shortest wavelength and carry the most energy.',
   'hint': 'Not yet. Which region sits at the end of the spectrum with the highest frequency?',
   'model': 'Gamma rays have the highest frequency and the shortest wavelength.'}]}
