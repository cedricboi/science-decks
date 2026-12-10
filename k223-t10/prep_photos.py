"""All photos of K223 Topic 10, as WebP data URLs (max 1500 px), with their credits read from photos/meta.json
(licence and author as given on Wikimedia Commons, or NASA). Writes build/photos.json and build/cover-L*.webp."""
import json, base64, io, os, re
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, 'photos', 'raw')
M = json.load(open(os.path.join(H, 'photos', 'meta.json'), encoding='utf-8'))
OVERRIDE = {'galvani': 'Engraving of frog-leg experiments, Library of Congress, public domain, via Wikimedia Commons',
            'apollostorm': 'Photo from NASA, public domain. Taken before the launch of Apollo 15 in 1971',
            'apolloclouds': 'Photo from NASA, public domain', 'apollolaunch': 'Photo from NASA, public domain'}
CROP = {'aadcells': None}
def credit(k, m):
    if k in OVERRIDE: return OVERRIDE[k]
    if m.get('source', '').startswith('NASA'): return 'Photo from NASA, public domain'
    a = re.sub(r'\s+', ' ', m.get('artist', '')).replace(' -- ', ', ').strip() or 'an unknown author'
    lic = m['licence'].replace('Public domain', 'public domain')
    return 'Photo by %s, %s, via Wikimedia Commons' % (a, lic)
out = {}
for k, m in M.items():
    f = os.path.join(R, m['raw'])
    if not os.path.exists(f): print('MISSING', k); continue
    im = Image.open(f).convert('RGB')
    if CROP.get(k): im = im.crop(CROP[k])
    im.thumbnail((1500, 1500)); b = io.BytesIO(); im.save(b, 'WEBP', quality=80, method=6); d = b.getvalue()
    out[k] = {'src': 'data:image/webp;base64,' + base64.b64encode(d).decode(), 'w': im.width, 'h': im.height, 'credit': credit(k, m)}
os.makedirs(os.path.join(H, 'build'), exist_ok=True)
json.dump(out, open(os.path.join(H, 'build', 'photos.json'), 'w'))
for L, k in (('L1', 'apollolaunch'), ('L2', 'voltapile')):
    if k not in M: continue
    im = Image.open(os.path.join(R, M[k]['raw'])).convert('RGB'); im.thumbnail((1500, 1500)); im.save(os.path.join(H, 'build', 'cover-%s.webp' % L), 'WEBP', quality=82)
print(len(out), 'photos', sum(len(v['src']) for v in out.values()) // 1024, 'KB')
for k, v in sorted(out.items()): print(' ', k, '|', v['credit'])
