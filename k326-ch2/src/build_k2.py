"""Build one K326 Chapter 2 Kinematics lesson deck from the Lesson 5 engine (made from the G1 Chapter 2 build, 11 Dec 2026).
Usage: LESSON=L1 python3 build_k2.py ENGINE.html OUT.html"""
import sys, re, json, os, base64, importlib
H = os.path.dirname(os.path.abspath(__file__)); LESSON = os.environ.get('LESSON', 'L1'); D = os.path.join(H, LESSON)
KIT = os.environ.get('KIT', '/home/claude/kit')
sys.path.insert(0, D); sys.path.insert(0, os.path.join(KIT, 'template', 'notes-cards'))
C = importlib.import_module('lesson_' + LESSON)
from make_notes import section as nc_section, tasks as nc_tasks
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
PH = json.load(open(os.path.join(H, 'build', 'photos.json')))

# 1. new main stage: this deck's slides, the notes page before the exit ticket, the comics after the slides they follow
slides = open(os.path.join(D, 'slides.html'), encoding='utf-8').read()
if hasattr(C, 'text'):
    for ph_, txt in C.text(PH).items(): slides = slides.replace(ph_, txt)
for ph_, key in C.REPL.items(): slides = slides.replace(ph_, PH[key]['src'])
assert '__' not in re.sub(r'data:[^"]+', '', slides).replace('__L5', ''), 'unfilled placeholder'
if not C.NOTES.get('credit'): C.NOTES['credit'] = PH[C.NOTES['photo']]['credit'] + '. Drawing made for this lesson.'
i = slides.index('<section class="slide" id="%s"' % C.EXIT); slides = slides[:i] + nc_section(C.NOTES) + '\n' + slides[i:]
COM = json.load(open(os.path.join(D, 'comics.json')))
for cid, c in COM.items():
    i = slides.index('id="%s"' % c['after']); j = slides.index('</section>', i) + len('</section>')
    slides = slides[:j] + c['html'] + slides[j:]
a = s.index('<main'); a = s.index('>', a) + 1; b = s.index('</main>')
s = s[:a] + slides + s[b:]

# 2. the engine's exit-ticket and starter styling is keyed to Lesson 5's ids
s = s.replace('#l5-exit', '#' + C.EXIT).replace("getElementById('l5-exit')", "getElementById('%s')" % C.EXIT).replace('#l5-retrieve', '#' + C.START)
assert s.count('"topicId": "g3p-ch1-l5"') == 1
s = s.replace('"topicId": "g3p-ch1-l5"', '"topicId": "%s"' % C.TOPIC)

# 3. tasks
tm = re.search(r'(<script type="application/json" id="lesson-tasks">)(.*?)(</script>)', s, re.S)
tasks = json.loads(tm.group(2)); byid = {t['id']: t for t in tasks}
def T(id, slide, q, opts=None, correct='', model='', kind='choice', why=None, unit='', obj='LOa'):
    t = {'id': id, 'slide': slide, 'kind': kind, 'question': q, 'options': opts or [], 'correct': correct, 'model': model,
         'hint': '', 'unit': unit, 'tol': None, 'why': why or {}, 'objective': obj}
    if id in byid: byid[id].update(t)
    else: tasks.append(t); byid[id] = t
import subprocess
XT = json.loads(subprocess.run(['node', os.path.join(H, 'tools', 'xtasks.js'), os.path.join(D, 'content.js'), os.path.join(D, 'slides.html')], capture_output=True, text=True, check=True, timeout=60).stdout)
for t in XT:
    T(t['id'], t['slide'], t['question'], t['options'], t['correct'], t['model'], t['kind'], t['why'], t['unit'], t['objective'])
json.dump(XT, open(os.path.join(H, 'build', LESSON + '-tasks.json'), 'w'), ensure_ascii=False, indent=1)
ROUTES = {}
for t in XT: ROUTES.setdefault(t['slide'], []).append(t['id'])
for t in nc_tasks(C.NOTES): T(**t)
# 3b. the finished simulations: their questions go into the Hub list under the simulation's own task ids (sims/embed_k2.py)
sys.path.insert(0, os.path.join(H, 'sims')); import embed_k2 as SIMS
SIMQ = {}
for t in SIMS.tasks():
    if ('id="%s"' % t['slide']) in slides: SIMQ.setdefault(t['slide'], []).append(t['id']); T(**t)
s = s[:tm.start(2)] + json.dumps(tasks, ensure_ascii=False) + s[tm.end(2):]

# 4. manifest: only this deck's engine slides and their questions
mm = re.search(r'(<script type="application/json" id="science-topic-manifest">)(.*?)(</script>)', s, re.S)
man = json.loads(mm.group(2))
order = []
for i, t in C.ORDER:
    if i == 'NOTES': order.append((C.NOTES['id'], C.NOTES['heading'], [c['id'] for c in C.NOTES['cards']]))
    elif i.startswith('COMIC:'): order.append((i[6:], COM[i[6:]]['h1'], []))
    else: order.append((i, t, ROUTES.get(i, [])))
order = [(i, t, r + SIMQ.get(i, [])) for i, t, r in order]
for i, t, r in order:
    for u in r: assert u in byid, u
man.update({'id': C.TOPIC, 'title': C.TITLE, 'filename': C.FILE, 'summaryId': C.EXIT,
            'slides': [{'id': i, 'number': n + 1, 'title': t, 'routes': [r]} for n, (i, t, r) in enumerate(order)],
            'units': [{'id': u, 'slide': i, 'question': byid[u]['question'], 'kind': byid[u]['kind']} for i, t, r in order for u in r],
            'quizTasks': [t['id'] for t in XT if t['slide'] == C.EXIT],
            'lessons': [{'title': C.TITLE, 'from': 'welcome', 'to': C.EXIT}]})
man.pop('chapterCheck', None)
s = s[:mm.start(2)] + json.dumps(man, ensure_ascii=False) + s[mm.end(2):]

# 5. keep only the labs whose slide is still in the file
lm = re.search(r'(<script type="application/json" id="lesson-labs">)(.*?)(</script>)', s, re.S)
labs = [l for l in json.loads(lm.group(2)) if re.search(r'<div[^>]*data-lab="%s"' % re.escape(l['id']), s)]
s = s[:lm.start(2)] + json.dumps(labs, ensure_ascii=False) + s[lm.end(2):]

# 6. photos, styles and the staged steps
common = (open(os.path.join(H, 'common.js'), encoding='utf-8').read().replace('__LABPH__', json.dumps(C.LABPH)).replace('__NCPH__', json.dumps([C.NOTES['photo']]))
          + '\n' + open(os.path.join(H, 'graphs.js'), encoding='utf-8').read())
content = open(os.path.join(D, 'content.js'), encoding='utf-8').read()
allc = common + content
keep = {k: v for k, v in PH.items() if ("'%s'" % k) in allc or ('"%s"' % k) in allc or k in C.LABPH or k == C.NOTES['photo']}
miss = [k for k in C.LABPH + [C.NOTES['photo']] if k not in PH]
assert not miss, miss
photos = '<script type="application/json" id="deck-photos">' + json.dumps(keep) + '</script>'
ss = s.index('<script id="staged-slides">'); se = s.index('</script>', ss); body = s[ss:se]
for old in ["if(b.dataset.stgTab){ui.tab=b.dataset.stgTab;fig.innerHTML=steps[view].fig(ui,done(view));return}", "if(ui.tab)fig.innerHTML=steps[view].fig(ui,done(view));"]:
    assert body.count(old) == 1, old
    body = body.replace(old, old.replace('fig.innerHTML=steps[view].fig(ui,done(view))', 'swapFig(fig,steps[view].fig(ui,done(view)))'))
k = body.rstrip().rfind('})();')
lk = os.path.join(KIT, 'template', 'livekit.js')
body = body[:k] + open(lk, encoding='utf-8').read() + '\n' + common + '\n' + content + '\n' + body[k:]
s = s[:ss] + photos + body + s[se:]
s = s.replace('</head>', '<script type="application/json" id="nl-seg">' + json.dumps(C.SEG, ensure_ascii=False) + '</script></head>', 1)
css = (open(os.path.join(H, 'k1.css'), encoding='utf-8').read() + open(os.path.join(H, 'g1.css'), encoding='utf-8').read()
       + open(os.path.join(KIT, 'template', 'guided-calc', 'guided-calc.css'), encoding='utf-8').read() + open(os.path.join(KIT, 'template', 'notes-cards', 'notes-cards.css'), encoding='utf-8').read()
       + open(os.path.join(H, 'qc_heatfit.css'), encoding='utf-8').read() + open(os.path.join(H, 'qc_polish.css'), encoding='utf-8').read())
css = css.replace('__PATRICK_HAND__', 'data:font/woff2;base64,' + base64.b64encode(open(os.path.join(H, 'patrick-hand.woff2'), 'rb').read()).decode())
s = s.replace('</head>', '<style id="en-css">' + css + '</style></head>', 1)
s = re.sub(r'<title>.*?</title>', '<title>%s</title>' % C.TITLE, s, count=1, flags=re.S)
s = re.sub(r'<progress id="progress" max="\d+"', '<progress id="progress" max="%d"' % len(order), s, count=1)
open(out, 'w', encoding='utf-8').write(s); print('written', out, len(s) // 1024, 'KB', len(keep), 'photos')
