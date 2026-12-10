import re,sys
KF=re.compile(r'@keyframes\s*[\w-]+\s*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}')
def fix_kf(m):
    t=m.group(0)
    if 'blur(' not in t: return t
    t=re.sub(r';?\s*filter:\s*blur\([^)]*\)',lambda x:'',t)
    t=re.sub(r';?\s*filter:\s*none',lambda x:'',t)
    t=t.replace('{;','{')
    return t
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    n0=len(KF.findall(s)); s2=KF.sub(fix_kf,s)
    inl=s2.count(' filter: blur(6px);')
    s2=s2.replace(' filter: blur(6px);','')
    kfb=sum('blur(' in k for k in KF.findall(s2))
    open(f,'w',encoding='utf-8',newline='').write(s2)
    print(f,'keyframes',n0,'blur kf left',kfb,'inline removed',inl)
