"""Rewrite "Photo to-do.md" from the photos on disk (11 Dec 2026). Keeps each placeholder's description and Commons hint."""
import json, os, re
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(H, 'Photo to-do.md')
need = json.load(open(os.path.join(H, 'photos', 'needs.json'), encoding='utf-8'))
cred = json.load(open(os.path.join(H, 'photos', 'credits.json'), encoding='utf-8'))
raw = {f.rsplit('.', 1)[0] for f in os.listdir(os.path.join(H, 'photos', 'raw')) if not f.endswith('.tmp')}
old = open(P, encoding='utf-8').read()
hint = {m.group(1): m.group(3) for m in re.finditer(r'^\| (\w+) \| ([^|]*) \| (.*) \|$', old, re.M)}
used = {m.group(1): m.group(2) for m in re.finditer(r'^\| (\w+) \| ([^|]*) \|', old, re.M)}
CONFIRM = {'eel': 'licence version to confirm on Commons', 'ammeter': 'author to confirm on Commons', 'lampholder': 'licence version to confirm on Commons'}
have = [k for k in need if k in raw]; miss = [k for k in need if k not in raw]
L = ['# G1 Chapter 2 Electricity: photo to-do', '',
     'Updated 11 Dec 2026 (round 2). Photos come from free-licence sources (Wikimedia Commons, NASA). Wikimedia lets the build sandbox download only about one file every 10 to 15 minutes, so the rest are still a grey placeholder card that reads "Photo to come" and says what the photo must show. A placeholder is swapped by putting the file in the build folder `photos/raw/<key>.jpg`, adding its credit to `photos/credits.json`, then running `python3 prep_photos.py` and `sh make.sh L1` to `L6`.',
     '', 'No question depends on a photo for its values: every reading, label, table and circuit is drawn on the slide. So no Canva images were made. The Multimeter Bench and Wire the Flat lab slides now show each simulation\'s opening screen instead of a photo.',
     '', '## In the decks (%d)' % len(have), '', '| Key | Used in | Credit |', '|---|---|---|']
for k in have:
    c = cred.get(k, {}); extra = (' (%s)' % CONFIRM[k]) if k in CONFIRM else ''
    L.append('| %s | %s | %s, %s, %s%s |' % (k, used.get(k, ''), c.get('file', ''), c.get('author', ''), c.get('license', ''), extra))
L += ['', '## Still a placeholder (%d)' % len(miss), '', '| Key | Used in | What the photo must show (and a Commons file to try) |', '|---|---|---|']
for k in miss:
    L.append('| %s | %s | %s |' % (k, used.get(k, ''), hint.get(k) or need[k]))
L += ['', '## Credits to confirm', '',
      'The licence versions were read from each file page by a script. Before the decks are shared outside school, open each file page on Wikimedia Commons and confirm the author and licence, especially eel (Stan Shebs uses his own licence template), ammeter (author not read) and lampholder (licence version not read).', '']
open(P, 'w', encoding='utf-8').write('\n'.join(L)); print(len(have), 'in,', len(miss), 'placeholders')
