"""Re-read the licence and author of every Wikimedia photo in photos/credits.json from its file page, and rewrite its credit."""
import json, re, subprocess, urllib.parse, html, time, sys
P='/home/claude/k2/photos/credits.json'; UA='AESScienceDeckBuilder/1.0 (https://github.com/cedricboi/science-decks; classroom slides)'
def info(h):
    t=html.unescape(re.sub(r'<[^>]+>',' ',h)); t=re.sub(r'\s+',' ',t)
    m=re.search(r'licensetpl_short[^>]*>([^<]+)<',html.unescape(h)); lic=None
    if m and (re.match(r'CC (BY|BY-SA) \d',m.group(1).strip()) or m.group(1).strip()=='CC0'): lic=m.group(1).strip()
    if not lic:
        for pat,name in [(r'Attribution-Share ?Alike (\d\.\d)','CC BY-SA %s'),(r'Creative Commons Attribution (\d\.\d)','CC BY %s'),(r'CC0 1\.0 Universal','CC0'),(r'(?:is|are) in the public domain|released into the public domain|public domain in the United States','public domain')]:
            mm=re.search(pat,t,re.I)
            if mm: lic=name%mm.group(1) if '%s' in name else name; break
    a=re.search(r' Author (.{1,80}?) (?:Permission|Licensing|Camera location|Other versions|Date|Source) ',t)
    au=re.sub(r'\(talk\)|\btalk\b|·|contribs','',a.group(1)).strip() if a else ''
    au=re.sub(r'^(Own work|Unknown author)$','',au).strip()
    return lic,au[:60]
C=json.load(open(P)); keys=sys.argv[1:] or [k for k,v in C.items() if v.get('source')=='Wikimedia Commons']
for k in keys:
    v=C[k]; f=v['file'].replace(' ','_')
    for t in range(12):
        r=subprocess.run(['curl','-s','-m','40','-A',UA,'-w','\n%{http_code}','https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(f)],capture_output=True,text=True).stdout
        h,code=r.rsplit('\n',1)
        if code=='200': break
        time.sleep(60)
    lic,au=info(h)
    if lic: v['license']=lic
    if au: v['author']=au
    L=v.get('license','')
    v['credit']=('Photo by %s, %s, via Wikimedia Commons'%(v['author'],L)) if v.get('author') else ('Photo, %s, via Wikimedia Commons'%L)
    print(k,'|',v['credit']); time.sleep(5)
json.dump(C,open(P,'w'),indent=1,ensure_ascii=False)
