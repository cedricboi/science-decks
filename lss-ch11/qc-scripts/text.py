# Round 2 textbook additions, applied the same way to each deck and its twin (content.js, lesson-tasks, manifest)
import re,json,sys
def jload(s,i):
    m=re.search(r'(<script type="application/json" id="%s"[^>]*>)(.*?)(</script>)'%i,s,re.S); return m,json.loads(m.group(2))
def jput(s,m,obj): return s[:m.start(2)]+json.dumps(obj,ensure_ascii=False)+s[m.end(2):]
def add_step(s,after_task,step_js,task_obj,slide):
    a='task:"%s"'%after_task; i=s.find(a); assert i>0 and s.count(a)==1,(after_task,s.count(a))
    # end of that step object: the "}}," that closes fig:function(){...}} before the next " {stage"
    j=s.find('\n {stage',i); assert j>0; s=s[:j]+'\n '+step_js+','+s[j:]
    m,T=jload(s,'lesson-tasks'); k=[t['id'] for t in T].index(after_task); T.insert(k+1,task_obj); s=jput(s,m,T)
    m,M=jload(s,'science-topic-manifest'); n=0
    for sl in M['slides']:
        if isinstance(sl,dict) and sl.get('id')==slide:
            for r in sl['routes']:
                if after_task in r: r.insert(r.index(after_task)+1,task_obj['id']); n+=1
    assert n==1,('manifest',slide,n)
    U=M['units']; k=[u.get('id') for u in U].index(after_task)
    U.insert(k+1,{"id":task_obj['id'],"slide":slide,"question":task_obj['question'],"kind":task_obj['kind']})
    return jput(s,m,M)
def rep(s,a,b,exp=None):
    c=s.count(a); assert c and (exp is None or c==exp),(a[:60],c); return s.replace(a,b)

VIN_JS='{stage:0,kick:"Fun Fact",cue:"Apple cider vinegar (Figure 11.12).",intro:"<p class=\\"stg-p\\">The word “vinegar” means “sour wine” in Latin. People have kept food such as pickles in vinegar for a very long time.</p>",type:"choice",task:"c4-a1f",q:"Food kept in vinegar does not spoil easily. Which property of vinegar makes this happen?",opts:["It is acidic", "It is a liquid", "It has a strong smell", "It is brown in colour"],correct:"It is acidic",good:"Correct. Vinegar is acidic. The microorganisms that make food spoil cannot grow well in it, so vinegar is used to preserve food.",why:{"It is a liquid": "Water is a liquid too, but food kept in water spoils.", "It has a strong smell": "A strong smell does not stop microorganisms from growing.", "It is brown in colour": "Some vinegars are clear. Colour does not stop food from spoiling."},fig:function(){return ph("vinegar",{"alt": "A bottle of apple cider vinegar", "maxH": 330})}}'
VIN_T={"id":"c4-a1f","slide":"c4-aa","kind":"choice","question":"Food kept in vinegar does not spoil easily. Which property of vinegar makes this happen?","options":["It is acidic","It is a liquid","It has a strong smell","It is brown in colour"],"correct":"It is acidic","model":"Correct. Vinegar is acidic. The microorganisms that make food spoil cannot grow well in it, so vinegar is used to preserve food.","hint":"","unit":"","tol":None,"why":{"It is a liquid":"Water is a liquid too, but food kept in water spoils.","It has a strong smell":"A strong smell does not stop microorganisms from growing.","It is brown in colour":"Some vinegars are clear. Colour does not stop food from spoiling."},"objective":"O1"}
MAR_JS='{stage:0,kick:"Figure 11.19",cue:"Marble stones.",intro:"<p class=\\"stg-p\\">Calcium carbonate is a compound found in marble, and in the shells and bones of some sea animals.</p>",type:"choice",task:"c4-c1m",q:"A drop of hydrochloric acid is placed on a piece of marble. Which gas is given off?",opts:["Carbon dioxide", "Hydrogen", "Oxygen", "Nitrogen"],correct:"Carbon dioxide",good:"Correct. Marble contains calcium carbonate. acid + carbonate → salt + carbon dioxide + water",why:{"Hydrogen": "Hydrogen is given off when an acid reacts with a metal. Marble is a carbonate.", "Oxygen": "The acid does not release oxygen from the carbonate.", "Nitrogen": "Marble does not contain nitrogen."},fig:function(){return ph("marble",{"alt": "Pieces of white marble", "maxH": 330})}}'
MAR_T={"id":"c4-c1m","slide":"c4-carb","kind":"choice","question":"A drop of hydrochloric acid is placed on a piece of marble. Which gas is given off?","options":["Carbon dioxide","Hydrogen","Oxygen","Nitrogen"],"correct":"Carbon dioxide","model":"Correct. Marble contains calcium carbonate. acid + carbonate → salt + carbon dioxide + water","hint":"","unit":"","tol":None,"why":{"Hydrogen":"Hydrogen is given off when an acid reacts with a metal. Marble is a carbonate.","Oxygen":"The acid does not release oxygen from the carbonate.","Nitrogen":"Marble does not contain nitrogen."},"objective":"O1"}

for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read(); d=f.split('/')[-1][:2]
    if d=='L4':
        s=add_step(s,'c4-a1',VIN_JS,VIN_T,'c4-aa')
        s=add_step(s,'c4-c1',MAR_JS,MAR_T,'c4-carb')
    if d=='L7':
        s=rep(s,'Why do shells and corals break down in acidic seawater?','The shells of oysters and the skeletons of corals contain calcium carbonate. Why do they break down in acidic seawater?')
        s=rep(s,'The calcium carbonate in shells and corals reacts with the acidic seawater.','The calcium carbonate in oyster shells and coral skeletons reacts with the acidic seawater.')
    open(f,'w',encoding='utf-8',newline='').write(s); print(f,'ok')
