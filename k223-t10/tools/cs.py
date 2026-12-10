"""cs.py QUERIES.json OUTDIR  - Wikimedia Commons search, slow and polite (429 retries).
QUERIES.json: {"key": "search words", ...}. For each key: the top free-licence files (title, licence, artist, 330 px thumb)
saved as OUTDIR/<key>__<n>.jpg and listed in OUTDIR/<key>.json.
cs.py get KEY "File:Name.jpg" - the 1280 px copy into photos/raw with its licence (same as pf.py get, through the API)."""
import sys, json, os, re, time, urllib.request, urllib.parse, urllib.error, html
UA = {'User-Agent': 'SchoolDeckPhotoFetcher/1.0 (educational use; K223 Topic 10)'}
API = 'https://commons.wikimedia.org/w/api.php?'
def fetch(u, t=40):
    for k in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=t).read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or k == 5: raise
            time.sleep(8 * (k + 1))
        except Exception:
            if k == 5: raise
            time.sleep(5)
def txt(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html.unescape(s or ''))).strip()
FREE = re.compile(r'public domain|cc0|cc[ -]by|pd', re.I)
def info(q, n=6, w=330):
    p = {'action': 'query', 'format': 'json', 'generator': 'search', 'gsrsearch': q + ' filetype:bitmap', 'gsrnamespace': '6', 'gsrlimit': str(n + 4),
         'prop': 'imageinfo', 'iiprop': 'url|extmetadata|size', 'iiurlwidth': str(w)}
    d = json.loads(fetch(API + urllib.parse.urlencode(p)))
    out = []
    for pg in sorted(d.get('query', {}).get('pages', {}).values(), key=lambda x: x.get('index', 99)):
        ii = pg.get('imageinfo', [{}])[0]; em = ii.get('extmetadata', {})
        lic = txt(em.get('LicenseShortName', {}).get('value', '')); art = txt(em.get('Artist', {}).get('value', ''))[:80]
        if not FREE.search(lic): continue
        out.append({'file': pg['title'], 'licence': lic, 'artist': art, 'thumb': ii.get('thumburl'), 'w': ii.get('width'), 'h': ii.get('height')})
    return out[:n]
def search(qf, od):
    os.makedirs(od, exist_ok=True); Q = json.load(open(qf))
    for key, q in Q.items():
        if os.path.exists(os.path.join(od, key + '.json')): continue
        try: res = info(q)
        except Exception as e: print('FAIL', key, e); time.sleep(10); continue
        if os.environ.get('THUMBS'):
            for i, r in enumerate(res):
                try: open(os.path.join(od, '%s__%d.jpg' % (key, i)), 'wb').write(fetch(r['thumb'])); time.sleep(1.5)
                except Exception as e: print('thumb fail', key, i, e)
        json.dump(res, open(os.path.join(od, key + '.json'), 'w'), indent=1, ensure_ascii=False)
        print('OK', key, len(res), ' || '.join(r['file'][5:60] + ' [' + r['licence'] + ']' for r in res), flush=True); time.sleep(2)
def get(key, f, w=1280):
    p = {'action': 'query', 'format': 'json', 'titles': f, 'prop': 'imageinfo', 'iiprop': 'url|extmetadata', 'iiurlwidth': str(w)}
    d = json.loads(fetch(API + urllib.parse.urlencode(p)))
    pg = list(d['query']['pages'].values())[0]; ii = pg['imageinfo'][0]; em = ii.get('extmetadata', {})
    lic = txt(em.get('LicenseShortName', {}).get('value', '')); art = txt(em.get('Artist', {}).get('value', ''))[:80]
    if not FREE.search(lic): print('NOT FREE', key, lic); return
    data = fetch(ii.get('thumburl') or ii['url'], 90)
    D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'photos')
    ext = '.png' if data[:4] == b'\x89PNG' else '.jpg'
    open(os.path.join(D, 'raw', key + ext), 'wb').write(data)
    mp = os.path.join(D, 'meta.json'); M = json.load(open(mp)) if os.path.exists(mp) else {}
    M[key] = {'file': f, 'licence': lic, 'artist': art, 'source': 'Wikimedia Commons', 'raw': key + ext}
    json.dump(M, open(mp, 'w'), indent=1, ensure_ascii=False); print('OK', key, len(data) // 1024, 'KB |', lic, '|', art)
if __name__ == '__main__':
    if sys.argv[1] == 'get': get(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 1280)
    else: search(sys.argv[1], sys.argv[2])
