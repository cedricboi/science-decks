"""All photos of K223 Topic 9, as WebP data URLs (max 1500 px), with their credits. Writes build/photos.json and build/cover-L*.webp."""
import json, base64, io, os
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, 'photos', 'raw')
WC = 'via Wikimedia Commons'
CR = {'rover': 'Photo from NASA/JPL-Caltech/MSSS, public domain', 'dsn': 'Photo from NASA/JPL-Caltech, public domain',
 'jezero': 'Photo from NASA/JPL-Caltech/ASU/MSSS, public domain', 'sun': 'Image from NASA/SDO, public domain', 'flare': 'Image from NASA/SDO, public domain',
 'mars': 'Photo from NASA, ESA and STScI (Hubble), public domain', 'firstlook': 'Photo from NASA/JPL-Caltech, public domain',
 'roentgen': 'Photo by Wilhelm Röntgen, 1895, public domain, ' + WC, 'humanir': 'Image from NASA/IPAC, public domain',
 'remote': 'Photo by Stegodonte, CC BY-SA 4.0, ' + WC, 'microwave': 'Photo by MichalPL, CC BY-SA 4.0, ' + WC,
 'xrayhand': 'Image from UC San Diego Health, public domain, ' + WC, 'airportir': 'Photo by Etan Tal, CC BY 3.0, ' + WC,
 'foghorn': 'Photo by Drw25, CC BY-SA 3.0, ' + WC, 'slinky': 'Photo by Tramonto5, CC BY 4.0, ' + WC, 'uvlamp': 'Photo by Atlant, CC BY 2.5, ' + WC,
 'radiomast': 'Photo by G-Man, public domain, ' + WC, 'prism': 'Photo by Hankwang, CC BY-SA 3.0, ' + WC, 'radiotel': 'Photo from CSIRO, CC BY 3.0, ' + WC,
 'ripples': 'Photo by kallerna, CC BY-SA 4.0, ' + WC, 'pir': 'Photo by CHG, public domain, ' + WC, 'endoscope': 'Photo by melvil, CC BY-SA 4.0, ' + WC,
 'sunbed': 'Photo by TimOve, CC BY 2.0, ' + WC, 'cobalt': 'Photo by Swimmaaj, CC BY-SA 4.0, ' + WC, 'radiotherapy': 'Photo by Michael Goodyear, CC BY-SA 4.0, ' + WC,
 'uvwater': 'Photo by Z22, CC BY-SA 4.0, ' + WC, 'phonemast': 'Photo by Wikideas1, CC0, ' + WC}
EXTRA = os.path.join(H, 'photos', 'credits_extra.json')
if os.path.exists(EXTRA): CR.update(json.load(open(EXTRA)))
CROP = {'jezero': (60, 40, 2100, 820), 'humanir': (0, 0, 268, 214), 'thermdog': (0, 0, 312, 212), 'fault': (0, 0, 330, 246)}
out = {}
for k, cr in CR.items():
    f = next((os.path.join(R, k + e) for e in ('.jpg', '.png') if os.path.exists(os.path.join(R, k + e))), None)
    if not f: print('MISSING', k); continue
    im = Image.open(f).convert('RGB')
    if k in CROP: im = im.crop(CROP[k])
    im.thumbnail((1500, 1500)); b = io.BytesIO(); im.save(b, 'WEBP', quality=80, method=6); d = b.getvalue()
    out[k] = {'src': 'data:image/webp;base64,' + base64.b64encode(d).decode(), 'w': im.width, 'h': im.height, 'credit': cr}
json.dump(out, open(os.path.join(H, 'build', 'photos.json'), 'w'))
for L, k in (('L1', 'rover'), ('L2', 'airportir')):
    f = next((os.path.join(R, k + e) for e in ('.jpg', '.png') if os.path.exists(os.path.join(R, k + e))), None)
    im = Image.open(f).convert('RGB'); im.thumbnail((1500, 1500)); im.save(os.path.join(H, 'build', 'cover-%s.webp' % L), 'WEBP', quality=82)
print(len(out), 'photos', sum(len(v['src']) for v in out.values()) // 1024, 'KB')
