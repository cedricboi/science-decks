"""pf.py get KEY "File:Name.jpg" [width]  - a free-licence photo from a Wikimedia Commons file page (licence and author read from the page)
   pf.py nasa KEY "search words" [n]     - list NASA Image Library results (public domain), or 'pf.py nasaget KEY NASA_ID'"""
import sys, json, re, os, time, urllib.request, urllib.error, urllib.parse, html
UA = {'User-Agent': 'SchoolDeckPhotoFetcher/1.0 (educational use)'}
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'photos')
def fetch(u, t=40):
    for k in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=t).read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or k == 3: raise
            time.sleep(6 * (k + 1))
def txt(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s)).strip()
def save(key, data, meta):
    ext = '.png' if data[:4] == b'\x89PNG' else '.jpg'
    open(os.path.join(D, 'raw', key + ext), 'wb').write(data)
    mp = os.path.join(D, 'meta.json'); M = json.load(open(mp)) if os.path.exists(mp) else {}
    M[key] = dict(meta, raw=key + ext); json.dump(M, open(mp, 'w'), indent=1, ensure_ascii=False)
def commons(key, f, w=1280):
    w = min([x for x in (330, 500, 960, 1280, 1920) if x >= w] or [1920])
    name = f.split(':', 1)[1].replace(' ', '_')
    s = html.unescape(fetch('https://commons.wikimedia.org/wiki/File:' + urllib.parse.quote(name)).decode('utf-8', 'replace'))
    m = re.search(r'class="licensetpl_short"[^>]*>(.*?)</span>', s, re.S); lic = txt(m.group(1)) if m else ''
    a = re.search(r'id="fileinfotpl_aut"[^>]*>.*?</td>\s*<td[^>]*>(.*?)</td>', s, re.S); aut = txt(a.group(1))[:80] if a else ''
    if not re.search(r'public domain|cc0|cc[ -]by|pd', lic, re.I): print('NOT FREE', key, repr(lic)); return
    data = fetch('https://commons.wikimedia.org/wiki/Special:FilePath/' + urllib.parse.quote(name) + '?width=%d' % w, 60)
    save(key, data, {'file': f, 'licence': lic, 'artist': aut, 'source': 'Wikimedia Commons'})
    print('OK', key, len(data) // 1024, 'KB |', lic, '|', aut)
def nasa(q, n=8):
    r = json.loads(fetch('https://images-api.nasa.gov/search?media_type=image&q=' + urllib.parse.quote(q)))
    for it in r['collection']['items'][:n]:
        d = it['data'][0]; print(d['nasa_id'], '|', d.get('title', '')[:70], '|', d.get('center', ''), '|', d.get('date_created', '')[:10])
def nasaget(key, nid):
    r = json.loads(fetch('https://images-api.nasa.gov/asset/' + urllib.parse.quote(nid)))
    hrefs = [i['href'] for i in r['collection']['items']]
    pick = next((h for h in hrefs if '~large' in h), None) or next((h for h in hrefs if '~medium' in h), None) or next(h for h in hrefs if h.endswith('.jpg'))
    data = fetch(pick.replace('http://', 'https://'), 90)
    save(key, data, {'file': nid, 'licence': 'public domain', 'artist': 'NASA', 'source': 'NASA Image and Video Library'})
    print('OK', key, len(data) // 1024, 'KB', pick.split('/')[-1])
if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'get': commons(a[2], a[3], int(a[4]) if len(a) > 4 else 1280)
    elif a[1] == 'nasa': nasa(a[2], int(a[3]) if len(a) > 3 else 8)
    elif a[1] == 'nasaget': nasaget(a[2], a[3])
def cat(c, n=40):
    s = html.unescape(fetch('https://commons.wikimedia.org/wiki/Category:' + urllib.parse.quote(c.replace(' ', '_'))).decode('utf-8', 'replace'))
    seen = []
    for m in re.finditer(r'href="/wiki/(File:[^"#?]+)"', s):
        f = urllib.parse.unquote(m.group(1)).replace('_', ' ')
        if f not in seen and re.search(r'\.(jpe?g|png|webp|tiff?)$', f, re.I): seen.append(f)
    for f in seen[:n]: print(f)
if __name__ == '__main__' and sys.argv[1] == 'cat': cat(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 40)
def art(a, n=25):
    s = html.unescape(fetch('https://en.wikipedia.org/wiki/' + urllib.parse.quote(a.replace(' ', '_'))).decode('utf-8', 'replace'))
    seen = []
    for m in re.finditer(r"/wiki/(File:[^\"#?]+)\"", s):
        f = urllib.parse.unquote(m.group(1)).replace('_', ' ')
        if f not in seen and re.search(r'\.(jpe?g|png|webp)$', f, re.I) and not re.search(r'icon|logo|symbol|flag|question', f, re.I): seen.append(f)
    for f in seen[:n]: print(f)
if __name__ == '__main__' and sys.argv[1] == 'art': art(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 25)
