import re,json,sys
OLD={'pendulum-lab','convert-set-a','example-4-a','magnitude','quantity'}
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    m=re.search(r'(<script type="application/json" id="lesson-tasks"[^>]*>)(.*?)(</script>)',s,re.S)
    T=json.loads(m.group(2)); keep=[t for t in T if t.get('slide') not in OLD]
    s=s[:m.start(2)]+json.dumps(keep,ensure_ascii=False)+s[m.end(2):]
    print(f,'tasks',len(T),'->',len(keep))
    open(f,'w',encoding='utf-8',newline='').write(s)
# second pass: take out the question-pager divs in the parked slides whose questions were removed
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read(); n=0
    for ids in ['qty-1,qty-2,qty-3','ex2-a,ex2-b,ex2-c,ex2-d,ex2-e','mag-1,mag-2,mag-3','ex4-a,ex4-b,ex4-c']:
        for a in ['<div class="question-pager" data-pager="%s"></div>'%ids,
                  '<div class=\\"question-pager\\" data-pager=\\"%s\\"></div>'%ids,
                  '\\u003cdiv class=\\"question-pager\\" data-pager=\\"%s\\">\\u003c/div>'%ids]:
            c=s.count(a); n+=c; s=s.replace(a,'')
    open(f,'w',encoding='utf-8',newline='').write(s); print(f,'pagers removed',n)
# third pass: drop the illustration-plan entries of the parked slides (the engine skips a missing entry)
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    m=re.search(r'(<script type="application/json" id="illustration-plan"[^>]*>)(.*?)(</script>)',s,re.S)
    P=json.loads(m.group(2)); K=[x for x in P if x.get('slide') not in OLD]
    s=s[:m.start(2)]+json.dumps(K,ensure_ascii=False)+s[m.end(2):]
    open(f,'w',encoding='utf-8',newline='').write(s); print(f,'illustration-plan',len(P),'->',len(K))
