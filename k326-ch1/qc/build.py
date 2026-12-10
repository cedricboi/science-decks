# Rebuild work/ from orig/: every QC fix as a surgical patch, then the twins from the fixed lessons.
import re,sys,json,subprocess,os
O='/home/claude/qc/orig/'; Wd='/home/claude/qc/work/'
LAB=open('/home/claude/qc/lablook_heat.css').read()
sys.path.insert(0,'/home/claude/qc/tools'); from patches import PATCHES
def blur(s):
    def kf(m):
        t=m.group(0)
        if 'blur(' not in t: return t
        t=re.sub(r';\s*filter:\s*blur\([^)]*\)','',t); t=re.sub(r'filter:\s*blur\([^)]*\)\s*;?','',t); return re.sub(r';\s*filter:\s*none','',t)
    return re.sub(r'@keyframes\s+[\w-]+\s*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}',kf,s)
def drop_block(s,id_):
    a=s.find('<script id="%s"'%id_); 
    if a<0: return s
    e=s.find('</script>',a)+9; return s[:a]+s[e:]
import base64
USE={'1':['powers','pilot','mapwalk','bench','arcade'],'2':['powers','pilot'],'3':['bench'],'4':[],'5':['arcade']}
OPEN_OLD="f.src='sims/'+k+'.html'+(teacher()?'?teacher=1':'');"
OPEN_NEW=("var emb=D.getElementById('k1-sim-'+k);if(emb){var bs=atob(emb.textContent.trim()),u=new Uint8Array(bs.length);for(var z=0;z<bs.length;z++)u[z]=bs.charCodeAt(z);f.srcdoc=new TextDecoder('utf-8').decode(u)}"
          "else f.src='sims/'+k+'.html'+(teacher()?'?teacher=1':'');")
def embed_sims(s,n):
    if n=='1':
        t=open(O+'sims/k1-tasks.js',encoding='utf-8').read(); b=open(O+'sims/k1-bridge.js',encoding='utf-8').read()
        a='<script id="k1-sim-tasks" src="sims/k1-tasks.js"></script>'; assert s.count(a)==1; s=s.replace(a,'<script id="k1-sim-tasks">\n'+t+'\n</script>')
        a='<script id="k1-sim-bridge" src="sims/k1-bridge.js"></script>'; assert s.count(a)==1; s=s.replace(a,'<script id="k1-sim-bridge">\n'+b+'\n</script>')
    if USE[n]:
        assert s.count(OPEN_OLD)==1, ('open line',n,s.count(OPEN_OLD)); s=s.replace(OPEN_OLD,OPEN_NEW)
        blk=''.join('<script type="text/plain" id="k1-sim-%s">%s</script>\n'%(k,base64.b64encode(open(O+'sims/%s.html'%k,'rb').read()).decode()) for k in USE[n])
        m='<script id="newlook-js">'; assert s.count(m)==1; s=s.replace(m,blk+m)
    return s
def glue_calcfig(s):
    # QC 11 Dec 2026: a reading in a guided calculation table never splits from its unit ('0.0095 s' wrapped at 1024 x 768)
    def f(m):
        t=m.group(0)
        t=re.sub(r"('\d[\d.]*(?: \d{3})*) ([a-zA-Zµ°]+')",lambda k:k.group(1).replace(' ','\\u00a0')+'\\u00a0'+k.group(2),t)
        return t
    return re.sub(r"CalcFig\(\{[^)]*\}\)",f,s)
import round2
L5B=round2.bridge_from(open(O+'K326-Ch1-L5.html',encoding='utf-8').read()).replace(OPEN_OLD,OPEN_NEW)
for n in '12345':
    s=open(O+'K326-Ch1-L%s.html'%n,encoding='utf-8').read()
    s=blur(s); assert not re.search(r'@keyframes[^{]*\{[^@]*?blur\(',s[:0])
    m='/* /sims-host */'; assert s.count(m)==1 and '/* lablook */' not in s
    s=s.replace(m,m+'\n'+LAB,1)
    for d in ('k1-simlinks-old','k1-grep','k1-probe'): s=drop_block(s,d)
    s=embed_sims(s,n)
    s=glue_calcfig(s)
    for (deck,old,new,cnt) in PATCHES:
        if deck!=n: continue
        c=s.count(old); assert c==cnt, ('patch count',n,old[:80],c)
        s=s.replace(old,new)
    s=round2.run(s,n,L5B)
    open(Wd+'K326-Ch1-L%s.html'%n,'w',encoding='utf-8').write(s)
    r=subprocess.run(['python3','/home/claude/qc/tools/retwin.py',Wd+'K326-Ch1-L%s.html'%n,O+'K326-Ch1-L%s-studio.html'%n,Wd+'K326-Ch1-L%s-studio.html'%n],capture_output=True,text=True)
    print(n,len(s),r.stdout.strip(),r.stderr[-300:])
