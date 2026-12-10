"""yt.py search "words"  |  yt.py check ID [ID...]  (search results, or embed/availability checks for Singapore)"""
import sys, re, json, urllib.request, urllib.parse
UA = {'User-Agent': 'Mozilla/5.0', 'Accept-Language': 'en'}
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=20).read().decode('utf-8', 'replace')
def search(q):
    s = get('https://www.youtube.com/results?hl=en&gl=SG&search_query=' + urllib.parse.quote(q))
    m = re.search(r'var ytInitialData = (\{.*?\});</script>', s); d = json.loads(m.group(1)); out = []
    def walk(o):
        if isinstance(o, dict):
            if 'videoRenderer' in o:
                v = o['videoRenderer']
                out.append((v['videoId'], ''.join(r.get('text', '') for r in v.get('title', {}).get('runs', [])),
                            ''.join(r.get('text', '') for r in v.get('ownerText', {}).get('runs', [])), v.get('lengthText', {}).get('simpleText', '')))
            for x in o.values(): walk(x)
        elif isinstance(o, list):
            for x in o: walk(x)
    walk(d)
    for v in out[:8]: print(' | '.join(v))
def check(i):
    try:
        o = json.loads(get('https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v=' + i)); oe = 200; title = o['title']; ch = o['author_name']
    except Exception as e:
        oe = getattr(e, 'code', 'ERR'); title = ch = '?'
    print('%s | oEmbed %s (200 means embedding is allowed) | %s | %s' % (i, oe, title, ch))
if __name__ == '__main__':
    if sys.argv[1] == 'search': search(' '.join(sys.argv[2:]))
    else: [check(i) for i in sys.argv[2:]]
