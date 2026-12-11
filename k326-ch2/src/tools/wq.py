"""Slow Wikimedia Commons queue. Usage: python3 wq.py LIST.json  (list of [key, 'file'|'search', value]).
Fetches the file page for licence and author, then the 1280 px thumbnail, waiting out 429s. Writes photos/raw/KEY.jpg and photos/credits.json."""
import sys, json, re, os, time, subprocess, urllib.parse, html
P='/home/claude/k2/photos'; UA='AESScienceDeckBuilder/1.0 (https://github.com/cedricboi/science-decks; classroom slides)'
def get(u, out=None):
    a=['curl','-s','-m','40','-A',UA,'-w','\n%{http_code}']
    if out: a+=['-o',out]
    r=subprocess.run(a+[u],capture_output=True,text=True).stdout
    if out: return r.strip()
    i=r.rfind('\n'); return r[:i], r[i+1:]
def wait_get(u,out=None,tries=30):
    for t in range(tries):
        r=get(u,out); code=r if out else r[1]
        if code=='429' or code.startswith('5'): print('  wait',code,flush=True); time.sleep(150); continue
        return r
    return r
def lic(h):
    t=re.sub(r'<[^>]+>',' ',h)
    m=re.search(r'licensetpl_short[^>]*>([^<]+)<',h)
    if m:
        v=m.group(1).strip()
        if re.match(r'CC (BY|BY-SA) \d',v) or v=='CC0': return v
        if 'public domain' in v.lower() or v.upper()=='PD': return 'public domain'
    for pat,name in [(r'Creative Commons Attribution-Share Alike (\d\.\d)','CC BY-SA %s'),(r'Creative Commons Attribution (\d\.\d)','CC BY %s'),(r'CC BY-SA (\d\.\d)','CC BY-SA %s'),(r'CC BY (\d\.\d)','CC BY %s'),(r'Creative Commons CC0','CC0'),(r'released into the public domain|is in the public domain','public domain')]:
        m=re.search(pat,t,re.I)
        if m: return name%m.group(1) if '%s' in name else name
    return None
L=json.load(open(sys.argv[1])); cf=os.path.join(P,'credits.json')
for key,mode,val in L:
    if any(os.path.exists(os.path.join(P,'raw',key+e)) for e in ('.jpg','.png')): continue
    print(key,flush=True)
    names=[val] if mode=='file' else []
    if mode=='search':
        h,c=wait_get('https://commons.wikimedia.org/w/index.php?search=%s&title=Special:MediaSearch&type=image&fulltext=1&ns6=1'%urllib.parse.quote(val))
        names=[html.unescape(n) for n in re.findall(r'title="File:([^"]+\.(?:jpg|jpeg|JPG|png))"',h)][:4]
    for nm in names:
        f=nm.replace(' ','_'); h,c=wait_get('https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(f))
        if c!='200': print('  page',c,f); continue
        L_=lic(h)
        if not L_: print('  no free licence',f); continue
        am=re.search(r'id="fileinfotpl_aut"[^>]*>.*?</td>\s*<td[^>]*>(.*?)</td>',h,re.S)
        au=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',am.group(1)))).strip() if am else ''
        au=re.sub(r'\(talk.*?\)','',au).strip()[:60]
        um=re.search(r'https://upload\.wikimedia\.org/wikipedia/commons/([0-9a-f])/([0-9a-f]{2})/'+re.escape(urllib.parse.quote(f)),h)
        if not um: um=re.search(r'upload\.wikimedia\.org/wikipedia/commons/([0-9a-f])/([0-9a-f]{2})/',h)
        if not um: print('  no url',f); continue
        q=urllib.parse.quote(f); out=os.path.join(P,'raw',key+'.tmp')
        u='https://upload.wikimedia.org/wikipedia/commons/thumb/%s/%s/%s/1280px-%s'%(um.group(1),um.group(2),q,q)
        code=wait_get(u,out)
        if code!='200':
            code=wait_get('https://upload.wikimedia.org/wikipedia/commons/%s/%s/%s'%(um.group(1),um.group(2),q),out)
        ft=subprocess.run(['file','-b',out],capture_output=True,text=True).stdout
        if code=='200' and ('JPEG' in ft or 'PNG' in ft):
            ext='png' if 'PNG' in ft else 'jpg'; os.rename(out,os.path.join(P,'raw',key+'.'+ext))
            C=json.load(open(cf)) if os.path.exists(cf) else {}
            lc=L_ if L_!='public domain' else 'public domain'
            C[key]={'file':nm,'author':au,'license':lc,'source':'Wikimedia Commons','credit':('Photo by %s, %s, via Wikimedia Commons'%(au,lc)) if au else ('Photo, %s, via Wikimedia Commons'%lc)}
            json.dump(C,open(cf,'w'),indent=1,ensure_ascii=False); print('  OK',nm,lc,au,flush=True); break
        print('  fail',code,ft[:30],flush=True)
    time.sleep(20)
print('DONE',flush=True)
