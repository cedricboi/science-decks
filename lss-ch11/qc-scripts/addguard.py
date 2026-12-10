import sys
G=open('/home/claude/qc/r2fix/simguard.html',encoding='utf-8').read().strip()
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    if 'id="lss-sim-guard"' in s: print(f,'already');continue
    a='<!-- h10-sims --><style id="h10-sim-style">'
    i=s.rfind(a)
    if i<0: i=s.rfind('</body>')
    s=s[:i]+G+s[i:]
    open(f,'w',encoding='utf-8',newline='').write(s); print(f,'guard at',i,len(s))
