import sys, re, json, urllib.parse, subprocess
def get(u):
    return subprocess.run(['curl','-s','-m','20','-A','Mozilla/5.0',u],capture_output=True,text=True).stdout
for q in sys.argv[1:]:
    h = get('https://www.youtube.com/results?search_query='+urllib.parse.quote(q))
    ids=[]
    for m in re.finditer(r'"videoId":"([A-Za-z0-9_-]{11})"',h):
        if m.group(1) not in ids: ids.append(m.group(1))
    # lengths
    print('##',q)
    for i in ids[:6]:
        o = get('https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=%s&format=json'%i)
        try: j=json.loads(o); print(' ',i,'|',j['title'],'|',j['author_name'])
        except Exception: print(' ',i,'| oembed fail')
