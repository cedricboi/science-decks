"""Make the Studio twin from a finished lesson file, with every block registered in the twin's stored source.
Usage: retwin.py LESSON.html OLD_TWIN.html OUT_TWIN.html
Every top-level <script> and <style> of the lesson (including blocks added after an earlier twin was made, such as
the K326 Lesson 1 lab bridge) gets a data-sk number and a place in <script id="studio-src">, so Save editable copy
and Save student copy keep them. The Studio's own CSS and JS are copied from the old twin unchanged."""
import sys,re,json
src,old,out=sys.argv[1:4]
def jsafe(o): return json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
def blocks(h):
    out_, i, low = [], 0, h.lower()
    while True:
        c = low.find('<!--', i); a = low.find('<script', i); b = low.find('<style', i)
        cands = [x for x in (c, a, b) if x >= 0]
        if not cands: return out_
        j = min(cands)
        if j == c:
            e = low.find('-->', j + 4); i = (e + 3) if e >= 0 else len(h); continue
        tag = 'script' if j == a else 'style'
        nxt = low[j + len(tag) + 1:j + len(tag) + 2]
        if nxt not in (' ', '>', '\t', '\n', '/'): i = j + 1; continue
        oe = h.find('>', j) + 1
        cs = low.find('</' + tag, oe); ce = h.find('>', cs) + 1
        out_.append((j, oe, cs, ce)); i = ce
s=open(src,encoding='utf-8').read(); o=open(old,encoding='utf-8').read()
assert 'id="studio-src"' not in s and 'id="studio-run"' in s
css=re.search(r'<style id="studio-css"[^>]*>\n(.*?)\n</style>',o,re.S).group(1)
js=re.search(r'<script id="studio-js"[^>]*>\n(.*?)\n</script>',o,re.S).group(1)
title=re.search(r'<title>([^<]*)</title>',o).group(1)
ok=re.search(r'id="studio-edits" data-twin="1"[^>]*>(\{.*?)</script>',o,re.S); okey=json.loads(ok.group(1))['k'] if ok else None
k=s.find('<script type="application/json" id="studio-edits">'); assert k>0
s=s[:k]+'<script type="application/json" id="studio-edits" data-twin="1">'+s[k+len('<script type="application/json" id="studio-edits">'):]
s=re.sub(r'<title>[^<]*</title>','<title>'+title.replace('\\','\\\\')+'</title>',s,count=1)
inj=('<script type="application/json" id="studio-src">@@SRC@@</script>\n<style id="studio-css">\n'+css+'\n</style>\n<script id="studio-js">\n'+js+'\n</script>\n')
i=s.rfind('</body>'); s=s[:i]+inj+s[i:]
if okey:
    a=s.find('id="studio-edits" data-twin="1">')+len('id="studio-edits" data-twin="1">'); e=s.find('</script>',a); E=json.loads(s[a:e]); E['k']=okey; s=s[:a]+jsafe(E)+s[e:]
bl=blocks(s); tagged=[]
for n,(os_,oe,cs,ce) in enumerate(bl):
    ot=s[os_:oe]; assert 'data-sk=' not in ot; tagged.append((os_,oe,ot[:-1]+' data-sk="%d">'%n))
for os_,oe,t2 in reversed(tagged): s=s[:os_]+t2+s[oe:]
bl=blocks(s); sk,prev=[],0
for n,(os_,oe,cs,ce) in enumerate(bl):
    sk.append(s[prev:oe]); sk.append('@@SK%d@@'%n); prev=cs
sk.append(s[prev:])
assert s.count('@@SRC@@')==1
s=s.replace('@@SRC@@',jsafe(''.join(sk)))
open(out,'w',encoding='utf-8').write(s); print('written',out,len(s),'blocks',len(bl))
