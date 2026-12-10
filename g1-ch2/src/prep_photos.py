"""All photos of the Chapter 2 decks as WebP data URLs (max 1500 px), with their credits. Writes build/photos.json and build/cover-L*.webp.
A photo still missing gets a clear placeholder (grey card, "Photo to come" and what it must show), listed in build/missing.json."""
import json, base64, io, os, textwrap
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(H, 'photos'); R = os.path.join(P, 'raw')
NEED = json.load(open(os.path.join(P, 'needs.json')))
CRED = json.load(open(os.path.join(P, 'credits.json'))) if os.path.exists(os.path.join(P, 'credits.json')) else {}
EXTRA = json.load(open(os.path.join(P, 'extra.json'))) if os.path.exists(os.path.join(P, 'extra.json')) else {}
CROP = {}
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

def credit(k):
    c = dict(CRED.get(k, {})); c.update(EXTRA.get(k, {}))
    if c.get('credit'): return c['credit']
    lic = (c.get('license') or '').strip(); a = (c.get('author') or '').strip()
    if (c.get('source') or '').upper().startswith('NASA'): return 'Photo from NASA, public domain'
    if 'public domain' in lic.lower() or lic.upper() in ('PD', 'CC0'):
        return ('Photo by %s, %s, via Wikimedia Commons' % (a, 'CC0' if lic.upper() == 'CC0' else 'public domain')) if a else 'Photo in the public domain, via Wikimedia Commons'
    return 'Photo by %s, %s, via Wikimedia Commons' % (a or 'an unknown author', lic)

def placeholder(k):
    im = Image.new('RGB', (1200, 800), (214, 218, 230)); d = ImageDraw.Draw(im)
    d.rectangle((24, 24, 1176, 776), outline=(120, 128, 160), width=6)
    f1 = ImageFont.truetype(FONT, 64); f2 = ImageFont.truetype(FONT, 38)
    d.text((600, 250), 'Photo to come', font=f1, fill=(40, 44, 70), anchor='mm')
    desc = NEED.get(k, k).split(' Hint:')[0].split('. Lesson')[0]
    for i, line in enumerate(textwrap.wrap(desc, 44)[:5]):
        d.text((600, 380 + i * 56), line, font=f2, fill=(60, 66, 96), anchor='mm')
    return im

out, missing = {}, {}
keys = list(NEED) + [k for k in EXTRA if k not in NEED]
for k in keys:
    f = next((os.path.join(R, k + e) for e in ('.jpg', '.jpeg', '.png', '.webp') if os.path.exists(os.path.join(R, k + e))), None)
    if f:
        im = Image.open(f).convert('RGB')
        if k in CROP: im = im.crop(CROP[k])
        cr = credit(k)
    else:
        im = placeholder(k); cr = 'Placeholder: photo to come'; missing[k] = NEED.get(k, '')
    im.thumbnail((1500, 1500)); b = io.BytesIO(); im.save(b, 'WEBP', quality=80, method=6)
    out[k] = {'src': 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode(), 'w': im.width, 'h': im.height, 'credit': cr}
    if not f: out[k]['placeholder'] = True
os.makedirs(os.path.join(H, 'build'), exist_ok=True)
json.dump(out, open(os.path.join(H, 'build', 'photos.json'), 'w'))
json.dump(missing, open(os.path.join(H, 'build', 'missing.json'), 'w'), indent=1)
for L, k in (('L1', 'eel'), ('L2', 'apollo12'), ('L3', 'nollet'), ('L4', 'pearlstreet'), ('L5', 'apollo13'), ('L6', 'hdbnight')):
    f = next((os.path.join(R, k + e) for e in ('.jpg', '.jpeg', '.png', '.webp') if os.path.exists(os.path.join(R, k + e))), None)
    im = Image.open(f).convert('RGB') if f else placeholder(k)
    im.thumbnail((1500, 1500)); im.save(os.path.join(H, 'build', 'cover-%s.webp' % L), 'WEBP', quality=82)
print(len(out), 'photos,', len(missing), 'placeholders,', sum(len(v['src']) for v in out.values()) // 1024, 'KB')
