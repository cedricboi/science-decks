# QC round 2 (11 Dec 2026): labs, textbook coverage, fourth options. Called by build.py after the round 1 patches.
import re, json, base64, os
Q = '/home/claude/qc/'
NB = '\u00a0'

def js(t):
    return "'" + t.replace('\\', '\\\\').replace("'", "\\'") + "'"

def jarr(a):
    return '[' + ','.join(js(x) for x in a) + ']'

def jobj(d):
    return '{' + ','.join(js(k) + ':' + js(v) for k, v in d.items()) + '}'

def get_json(s, sid):
    i = s.find('id="%s"' % sid); a = s.find('>', i) + 1; b = s.find('</script>', a)
    return json.loads(s[a:b]), a, b

def put_json(s, a, b, obj):
    t = json.dumps(obj, ensure_ascii=False).replace('</', '<\\/')
    return s[:a] + t + s[b:]

# ---------------------------------------------------------------- labs
SIMS_OLD = "{key:'arcade',host:'arcade',k:/instrument arcade|arcade|instrument store/i,name:'Instrument Arcade',q:['arc-l1','arc-l2','arc-l3','inst-own']}];"
SIMS_NEW = ("{key:'arcade',host:'arcade',k:/instrument arcade|arcade|instrument store/i,name:'Instrument Arcade',q:['arc-l1','arc-l2','arc-l3','inst-own']},\n"
            " {key:'pendulum',host:'pendulum',k:/pendulum lab/i,name:'Pendulum Lab',q:['k4-p1','k4-p2','k4-p3','k4-p4','k4-p5','k4-p6']},\n"
            " {key:'thermo',host:'thermo',k:/three thermometers/i,name:'Three Thermometers Lab',q:['k5-t1','k5-t2','k5-t3','k5-t4','k5-t5','k5-t6']}];")
# QC round 2: a lab gets {type:'pause'} when the student goes back to the slides and {type:'resume'} when it opens again.
# When the student leaves the lab slide, the lab's iframe is paused and removed (unloaded). Answers stay in StudentRecords
# and in the lab's own device storage.
FN_OLD = "function close(){if(ov)ov.hidden=true;"
FN_NEW = ("function msg(k,t){try{if(frames[k]&&frames[k].contentWindow)frames[k].contentWindow.postMessage({type:t},'*')}catch(e){}}\n"
          "function shown(k){var hs=D.querySelectorAll('.h10-simhost[data-k1-sim=\"'+k+'\"]');for(var i=0;i<hs.length;i++){var sec=hs[i].closest('section');if(sec&&!sec.hidden&&sec.getClientRects().length)return true}return false}\n"
          "function sweep(){for(var k in frames){if(k===cur)continue;if(!shown(k)){msg(k,'pause');try{frames[k].remove()}catch(e){}delete frames[k]}}}\n"
          "function close(){if(cur)msg(cur,'pause');if(ov)ov.hidden=true;")
OPEN_OLD = "for(var x in frames)frames[x].hidden=x!==k;"
OPEN_NEW = "for(var x in frames){frames[x].hidden=x!==k;if(x===k)msg(x,'resume')}"
SOON_OLD = "q=requestAnimationFrame(function(){q=0;try{run()}catch(e){}})"
SOON_NEW = "q=requestAnimationFrame(function(){q=0;try{run()}catch(e){}try{sweep()}catch(e){}})"

def bridge_from(s):
    a = s.find("try{(function(){var D=document;\nvar SIMS"); b = s.find("window.k1Sim={open:open,close:close};})();}catch(e){}", a)
    assert a > 0 and b > a
    return s[a:b + len("window.k1Sim={open:open,close:close};})();}catch(e){}")]

def labs(s, n, L5bridge):
    if n == '4':
        assert 'var SIMS=[' not in s
        m = '<script id="newlook-js">'; assert s.count(m) == 1
        s = s.replace(m, '<script id="k1-sim-bridge-lab">\n' + L5bridge + '\n</script>\n' + m)
    for old, new in ((SIMS_OLD, SIMS_NEW), (FN_OLD, FN_NEW), (OPEN_OLD, OPEN_NEW), (SOON_OLD, SOON_NEW)):
        assert s.count(old) == 1, ('bridge', n, old[:40], s.count(old)); s = s.replace(old, new)
    sims = {'4': [('pendulum', 'pend', 'k4-pend', 'Pendulum Lab', 'An analogue stopwatch')],
            '5': [('thermo', 'thermo', 'k5-thermo', 'Three Thermometers Lab', 'A clinical thermometer')]}.get(n, [])
    for key, f, slide, name, oldalt in sims:
        b64 = base64.b64encode(open(Q + 'newsims/%s.html' % f, 'rb').read()).decode()
        m = '<script id="newlook-js">'; s = s.replace(m, '<script type="text/plain" id="k1-sim-%s">%s</script>\n' % (key, b64) + m)
        i = s.find('<section class="slide" id="%s"' % slide); j = s.find('</section>', i); sec = s[i:j]
        shot = 'data:image/webp;base64,' + base64.b64encode(open(Q + 'newsims/%s.webp' % f, 'rb').read()).decode()
        sec2 = re.sub(r'<img src="data:image/webp;base64,[^"]+" alt="%s">' % re.escape(oldalt), '<img src="%s" alt="The opening screen of the %s">' % (shot, name), sec, count=1)
        assert sec2 != sec
        sec3 = re.sub(r'<p class="k1-labcredit">[^<]*</p>', '<p class="k1-labcredit">The opening screen of the lab</p>', sec2, count=1); assert sec3 != sec2
        s = s[:i] + sec3 + s[j:]
    return s

def lab_tasks(s, n):
    if n not in '45': return s
    slide = {'4': 'k4-pend', '5': 'k5-thermo'}[n]; f = {'4': 'pend', '5': 'thermo'}[n]
    import subprocess
    out = subprocess.run(['node', Q + 'tools/simq.js', Q + 'newsims/%s.html' % f], capture_output=True, text=True).stdout
    QS = json.loads(out)
    T, a, b = get_json(s, 'lesson-tasks'); ids = {t['id'] for t in T}
    new = []
    for q in QS:
        assert q['id'] not in ids
        if q['type'] == 'mc':
            new.append({'id': q['id'], 'slide': slide, 'kind': 'choice', 'question': q['stem'], 'options': q['opts'], 'correct': q['opts'][q['ans']], 'model': q['why'][q['ans']], 'hint': '', 'unit': '', 'tol': None, 'why': {}, 'objective': 'LOe'})
        elif q['type'] == 'num':
            new.append({'id': q['id'], 'slide': slide, 'kind': 'number', 'question': q['stem'], 'options': [], 'correct': q['ans'], 'model': q.get('ok') or '', 'hint': '', 'unit': '', 'tol': None, 'why': {}, 'objective': 'LOe'})
        else:
            new.append({'id': q['id'], 'slide': slide, 'kind': 'written', 'question': q['stem'], 'options': [], 'correct': '', 'model': q.get('model') or '', 'hint': '', 'unit': '', 'tol': None, 'why': {}, 'objective': 'LOe'})
    # after the tasks of the slide before the lab, so the Hub lists them in slide order
    k = max(i for i, t in enumerate(T) if t['slide'] == {'4': 'k4-osc', '5': 'k5-starter'}[n]) + 1
    T = T[:k] + new + T[k:]
    s = put_json(s, a, b, T)
    M, a, b = get_json(s, 'science-topic-manifest')
    for sl in M['slides']:
        if sl['id'] == slide: sl['routes'] = [[q['id'] for q in QS]]
    k = max(i for i, u in enumerate(M['units']) if u['slide'] == {'4': 'k4-osc', '5': 'k5-starter'}[n]) + 1
    M['units'] = M['units'][:k] + [{'id': t['id'], 'slide': t['slide'], 'question': t['question'], 'kind': t['kind']} for t in new] + M['units'][k:]
    return put_json(s, a, b, M)

# ---------------------------------------------------------------- fourth options
# (deck, task, full new option order, {new option: feedback as a hint question})
FOUR = [
 ('1','prec-a',['0.1 cm','7 cm','1 mm','1 cm'],{'1 mm':'Ruler A has no millimetre marks. What is the gap between two marks on ruler A?'}),
 ('1','prec-b',['7.4 cm','0.01 cm','0.1 cm','1 cm'],{'0.01 cm':'Count the marks between 7 cm and 8 cm on ruler B. How many gaps are there?'}),
 ('1','prec-mark5',['0.1 cm','1 cm','0.05 cm','0.5 cm'],{'0.05 cm':'How many gaps are there between 6 cm and 7 cm now? What is the size of each gap?'}),
 ('1','prec-2',['15.30 cm','15 cm','15.3 cm','15.32 cm'],{'15.30 cm':'The rule has no marks smaller than 1 mm. How many decimal places in centimetres can it give?'}),
 ('1','meet-rule',['The length of a classroom','The thickness of a coin','The width of a textbook','The distance around a ball'],{'The thickness of a coin':'A coin is only about 2 mm thick. What is the smallest division on a metre rule?'}),
 ('1','meet-rule-p',['1 mm','1 cm','0.1 mm','1 m'],{'0.1 mm':'The rule is marked in millimetres. Are there any marks between the millimetre marks?'}),
 ('1','meet-tape',['The width of a textbook','The length of a pencil','The thickness of a coin','The distance around your head'],{'The length of a pencil':'A metre rule measures a pencil just as well. Which length is curved?'}),
 ('1','meet-tape-p',['The measuring tape, because it is longer','Neither, because both are marked in millimetres','The measuring tape, because its marks are closer together','The metre rule, because it is stiff'],{'The measuring tape, because it is longer':'A longer instrument has a larger range, not a smaller precision. What is the gap between two marks on each?'}),
 ('1','meet-cal-p',['0.1 mm','0.001 mm','1 mm','0.01 mm'],{'0.001 mm':'Count the decimal places in 22.88 mm. Which place is the last digit in?'}),
 ('1','meet-mic',['The width of a book','The diameter of a wire','The depth of a beaker','The length of a pencil'],{'The depth of a beaker':'A beaker is too deep to fit between the anvil and the spindle. Which object is thin enough to fit?'}),
 ('1','meet-mic-p',['0.001 mm','1 mm','0.1 mm','0.01 mm'],{'1 mm':'The display shows three decimal places. What is the smallest unit on the display?'}),
 ('1','k1-p3',['5 g','0.5 g','0.05 g','500 000 g'],{'0.05 g':'1 mg is 0.001 g. What is 500 × 0.001?'}),
 ('1','k1-t2',['A wristwatch with a second hand','A digital stopwatch','A clock','An analogue stopwatch'],{'A wristwatch with a second hand':'A second hand moves once every second. Which instrument can measure 0.01 s?'}),
 ('1','k1-t3',['12.43 s','12 s','12.40 s','12.4 s'],{'12.40 s':'12.40 s is written to 0.01 s. Which reading has only one decimal place?'}),
 ('1','k1-c3a',['Number of sheets ÷ thickness of the stack','Thickness of the stack ÷ thickness of one sheet','Thickness of the stack × number of sheets','Thickness of the stack ÷ number of sheets'],{'Thickness of the stack ÷ thickness of one sheet':'This calculation gives the number of sheets. Which quantity is shared equally among the sheets?'}),
 ('2','k2-p1',['the second m','1','both letters m','the first m'],{'both letters m':'Only one letter is the unit. Which letter is in front of the unit?'}),
 ('2','k2-p2',['× 10³','× 10⁻³','× 10²','× 10⁶'],{'× 10²':'× 10² is 100. How many grams are there in 1 kg?'}),
 ('2','k2-l1',['giga (G)','milli (m)','mega (M)','kilo (k)'],{'milli (m)':'milli (m) means × 10⁻³. Is the power in 10⁶ positive or negative?'}),
 ('2','k2-l2',['mega, × 10⁹','micro, × 10⁻⁶','mega, × 10⁶','milli, × 10⁻³'],{'mega, × 10⁹':'× 10⁹ is giga (G). Which power of ten does mega stand for?'}),
 ('2','k2-l3',['nano, micro, milli','milli, micro, nano','micro, milli, nano','micro, nano, milli'],{'micro, milli, nano':'nano is 10⁻⁹, the smallest of the three. Which prefix should come first?'}),
 ('2','k2-c1a',['10⁶','10³','10²','10⁻³'],{'10²':'10² is 100. How many grams are there in 1 kg?'}),
 ('2','k2-c2a',['1000','0.001','10','100'],{'10':'There are 10 deciseconds in 1 s. Milli is 10⁻³. How many milliseconds make 1 second?'}),
 ('2','k2-m1',['10⁴','10⁻⁵','10⁻³','10⁻⁴'],{'10⁻⁵':'Count the places after the decimal point up to the 1 in 0.0001. How many places are there?'}),
 ('2','k2-m2',['100 times','10 times','5 times','2 times'],{'5 times':'The powers −5 and −4 are one step apart. What factor is one order of magnitude?'}),
 ('2','k2-m3',['about 100 times','about 1.1 times','about 10 times','about 8 times'],{'about 100 times':'100 times is two orders of magnitude. By how much do the powers 7 and 8 differ?'}),
 ('3','k3-st1',['100','10','1000','1'],{'1000':'There are 1000 mm in 1 m. How many millimetres are there in 1 cm?'}),
 ('3','k3-i1',['1 cm','0.1 mm','1 m','1 mm'],{'0.1 mm':'Are there any marks between the millimetre marks? What is the smallest division?'}),
 ('3','k3-i2',['0.01 mm','18.00 mm','1 mm','0.1 mm'],{'18.00 mm':'18.00 mm is the reading. What is the smallest unit on the display?'}),
 ('3','k3-i3',['0.01 mm','1.850 mm','0.001 mm','0.1 mm'],{'1.850 mm':'1.850 mm is the reading. What is the smallest unit on the display?'}),
 ('3','k3-i4',['It is not precise enough.','It cannot measure steel.','It can only measure wires.','The rod is longer than its range.'],{'It cannot measure steel.':'A micrometer screw gauge measures any object that fits between the anvil and the spindle. What is its range?'}),
 ('3','k3-c1a',['number of sheets ÷ thickness of the stack','thickness of the stack ÷ number of sheets','thickness of the stack × number of sheets','thickness of the stack ÷ thickness of one sheet'],{'thickness of the stack ÷ thickness of one sheet':'This calculation gives the number of sheets. Which quantity is shared among the sheets?'}),
 ('3','k3-d1',['6.37 cm','6.3 cm','6 cm','6.4 cm'],{'6.3 cm':'6.37 is rounded to one decimal place. Is the digit after the 3 five or more?'}),
 ('3','k3-d2',['172.8 g','173 g','172.7 g','172.76 g'],{'172.7 g':'172.76 is rounded to one decimal place. Is the digit after the 7 five or more?'}),
 ('3','k3-s1',['2.41 cm²','2.412 cm²','2.4 cm²','2 cm²'],{'2.412 cm²':'The calculator shows 2.412. Which length has the fewest significant figures?'}),
 ('3','k3-s2',['1.8 m/s','2 m/s','1.82481 m/s','1.82 m/s'],{'2 m/s':'2.5 m and 1.37 s have 2 and 3 significant figures. Which is the fewest?'}),
 ('3','k3-c2a',['Area = length + width','Area = length − width','Area = length × width','Area = length ÷ width'],{'Area = length − width':'Subtracting one side from the other gives a length, not an area. Which formula gives square millimetres?'}),
 ('4','k4-st1',['360','3600','6000','60'],{'6000':'There are 60 minutes in 1 hour and 60 s in 1 minute. What is 60 × 60?'}),
 ('4','k4-i1',['0.1 s','60 s','0.01 s','1 s'],{'60 s':'60 s is one full turn of the second hand. How often does the second hand move?'}),
 ('4','k4-i2',['12 s','12.4 s','12.48 s','12.483 s'],{'12 s':'12 s has no decimal place. How many decimal places does a precision of 0.1 s give?'}),
 ('4','k4-i3',['0.01 s','1 s','12.48 s','0.1 s'],{'12.48 s':'12.48 s is the reading. What is the smallest unit on the display?'}),
 ('4','k4-r1',['before the runner crosses the line','after the runner crosses the line','when the runner stops running','as the runner crosses the line'],{'when the runner stops running':'The timekeeper reacts to the runner crossing the line, not to the runner stopping. What happens between seeing and pressing?'}),
 ('4','k4-r2',['The stopwatch is not precise enough.','The runner moves too fast for the stopwatch.','The human reaction time is much longer than 0.01 s.','The race is too long to time with a stopwatch.'],{'The runner moves too fast for the stopwatch.':'The stopwatch keeps counting however fast the runner is. Who presses the button, and how quickly?','The race is too long to time with a stopwatch.':'A stopwatch can time a race of any length. How long does the student take to react?'}),
 ('4','k4-o1',['From A to C and back to A','From A to B','From A to C and back to B','From A to C'],{'From A to C and back to B':'The bob has not returned to A yet. Where must the bob return to?'}),
 ('4','k4-o2',['0.5 s','2.0 s','0.25 s','1.0 s'],{'2.0 s':'2.0 s is the time for two oscillations. What is the time for A to C and back to A?'}),
 ('4','k4-o3',['600 s','1.5 s','10 s','0.67 s'],{'10 s':'30 − 20 does not give the period. What is the time for one oscillation?'}),
 ('4','k4-f1',['The period stays the same.','The period first increases, then decreases.','The period increases.','The period decreases.'],{'The period first increases, then decreases.':'Read the periods from the shortest length to the longest. Do they ever become smaller?'}),
 ('4','k4-f2',['The period stays the same.','The period doubles.','The period decreases.','The period increases.'],{'The period doubles.':'Compare the two periods in the table. Does doubling the mass double the period?'}),
 ('4','k4-c2',['20 ÷ 28.4 s','28.4 s × 20','28.4 s − 20','28.4 s ÷ 20'],{'28.4 s − 20':'Subtracting 20 does not share the time among the oscillations. Should you divide or subtract?'}),
 ('5','k5-st1',['1 m','1 mm','0.1 mm','1 cm'],{'0.1 mm':'The rule is marked in millimetres. Are there any marks between the millimetre marks?'}),
 ('5','k5-r1',['boiling water at 100 °C','a freezer at −18 °C','melting ice at 0 °C','a student with a fever at 38.5 °C'],{'a freezer at −18 °C':'−18 °C is below 32 °C. Which temperature is inside the range?'}),
 ('5','k5-r2',['the laboratory thermometer','the digital probe','the clinical thermometer','any of the three thermometers'],{'any of the three thermometers':'Check the range of each thermometer. Which range includes 180 °C?'}),
 ('5','k5-r3',['It has the larger range.','It can measure 100 °C.','It is more precise.','It is the longer thermometer.'],{'It can measure 100 °C.':'A clinical thermometer measures only up to 43 °C. Which thermometer reads to the smaller unit?'}),
 ('5','k5-b1',['It measures in grams only.','The mass is beyond its range.','It is not precise enough.','It can only measure liquids.'],{'It can only measure liquids.':'A balance measures the mass of solids and liquids. What is the largest mass that it can measure?'}),
 ('5','k5-b2',['The kitchen balance, because salt is used in cooking','Either balance, because both ranges fit','The electronic balance, because it is more precise','The kitchen balance, because its range is larger'],{'The kitchen balance, because salt is used in cooking':'What the salt is used for does not decide the balance. Which balance can measure 0.01 g?'}),
 ('5','k5-b3',['either range','neither range','0 to 1 A','0 to 5 A'],{'neither range':'Both ranges start at 0 A. Which range reaches 3 A?'}),
 ('5','k5-v1',['at the bottom of the meniscus','at the top of the meniscus','at the bottom of the measuring cylinder','halfway up the meniscus'],{'at the bottom of the measuring cylinder':'The reading is taken at the water surface. Which part of the meniscus is level with the mark?'}),
 ('5','k5-v2',['37 cm³','40 cm³','36 cm³','35 cm³'],{'40 cm³':'40 cm³ is the next numbered mark. Which mark is level with the bottom of the meniscus?'}),
 ('5','k5-v3',['It has a larger range.','It is more precise.','It is easier to pour from.','It is made of thicker glass.'],{'It is easier to pour from.':'Pouring does not change the reading. Which has the smaller divisions?'}),
]

def match_end(s, i, o, c):
    d = 0; q = None; j = i
    while j < len(s):
        ch = s[j]
        if q:
            if ch == '\\': j += 2; continue
            if ch == q: q = None
        elif ch in "'\"": q = ch
        elif ch == o: d += 1
        elif ch == c:
            d -= 1
            if d == 0: return j
        j += 1
    raise ValueError

def step_span(s, task):
    k = s.find("task:" + js(task)); assert k > 0, task
    a = s.rfind('\n {stage:', 0, k); b1 = s.find('\n {stage:', k); b2 = s.find('\n]});', k)
    b = min(x for x in (b1, b2) if x > 0)
    return a, b

def four(s, n):
    T, ta, tb = get_json(s, 'lesson-tasks'); TB = {t['id']: t for t in T}
    for deck, task, new, why in FOUR:
        if deck != n: continue
        a, b = step_span(s, task); st = s[a:b]
        i = st.find('opts:['); j = match_end(st, i + 5, '[', ']')
        old = eval(st[i + 5:j + 1].replace("\\'", "\u0001")) ; old = [x.replace('\u0001', "'") for x in old]
        assert len(new) == 4 and set(old) <= set(new) and set(new) - set(old) == set(why), (task, old, new)
        st = st[:i] + 'opts:' + jarr(new) + st[j + 1:]
        w = st.find('why:{'); assert w > 0, task
        st = st[:w + 5] + ','.join(js(k) + ':' + js(v) for k, v in why.items()) + ',' + st[w + 5:]
        s = s[:a] + st + s[b:]
        t = TB.get(task)
        if t is not None:
            t['options'] = new
    T, ta, tb = get_json(s, 'lesson-tasks')
    for t in T:
        if t['id'] in TB: t['options'] = TB[t['id']]['options']
    return put_json(s, ta, tb, T)

# ---------------------------------------------------------------- coverage
def nb(t):
    # keep a number with its unit (and a minus sign with its number)
    return re.sub(r'(\d) (mm|cm|m|s|g|kg|°C|K|m/s|cm²|cm³)(?![a-zA-Z])', lambda m: m.group(1) + NB + m.group(2), t)

def step(stage, kick, cue, fig, task, q, opts, correct, good, why, intro=None, hint=None):
    p = ['stage:%d' % stage, 'kick:' + js(kick), 'cue:' + js(cue), 'fig:' + fig]
    if intro: p.append('intro:' + js('<p class="stg-p">' + nb(intro) + '</p>'))
    p += ['type:\'choice\'', 'task:' + js(task), 'q:' + js(nb(q)), 'opts:' + jarr(opts), 'correct:' + js(correct)]
    if hint: p.append('hint:' + js(hint))
    p += ['good:' + js(nb(good)), 'why:' + jobj(why)]
    return '\n {' + ','.join(p) + '}'

def task_entry(tid, slide, kind, q, opts, correct, model, obj):
    return {'id': tid, 'slide': slide, 'kind': kind, 'question': re.sub(r'<[^>]+>', '', nb(q)), 'options': opts, 'correct': correct, 'model': nb(model), 'hint': '', 'unit': '', 'tol': None, 'why': {}, 'objective': obj}

def add_tasks(s, after_task, entries, slide_routes=None, new_slide=None):
    T, a, b = get_json(s, 'lesson-tasks'); k = [i for i, t in enumerate(T) if t['id'] == after_task][0] + 1
    T = T[:k] + entries + T[k:]; s = put_json(s, a, b, T)
    M, a, b = get_json(s, 'science-topic-manifest')
    if new_slide:
        sid, title, after_slide = new_slide
        k = [i for i, x in enumerate(M['slides']) if x['id'] == after_slide][0] + 1
        M['slides'].insert(k, {'id': sid, 'number': 0, 'title': title, 'routes': [[e['id'] for e in entries]]})
        for i, x in enumerate(M['slides']): x['number'] = i + 1
    else:
        sl = entries[0]['slide']
        for x in M['slides']:
            if x['id'] == sl:
                r = x['routes'][0]; k = r.index(after_task) + 1 if after_task in r else len(r)
                x['routes'] = [r[:k] + [e['id'] for e in entries] + r[k:]]
    k = [i for i, u in enumerate(M['units']) if u['id'] == after_task]
    k = (k[0] + 1) if k else len(M['units'])
    M['units'] = M['units'][:k] + [{'id': e['id'], 'slide': e['slide'], 'question': e['question'], 'kind': e['kind']} for e in entries] + M['units'][k:]
    return put_json(s, a, b, M)

def insert_after_step(s, task, text):
    a, b = step_span(s, task)
    return s[:b] + ',' + text if s[b:b + 2] != '\n]' else s[:b] + ',' + text + s[b:]

def ins_step(s, task, text):
    a, b = step_span(s, task)
    # b is the start of the next step ('\n {stage:') or of '\n]});'. The step before b ends with '},' or '}'.
    head = s[:b].rstrip()
    if s[b:].startswith('\n]});'):
        if head.endswith(','): head = head[:-1]
        return head + ',' + text + s[b:]
    assert head.endswith(','), task
    return head + text[0:] + ',' + s[b:]

def clone_section(s, src_id, new_id, new_lab, title, after_id):
    i = s.find('<section class="slide" id="%s"' % src_id); j = s.find('</section>', i) + 10
    sec = s[i:j]
    sec = sec.replace('id="%s"' % src_id, 'id="%s"' % new_id, 1)
    sec = re.sub(r'<h1>[^<]*</h1>', '<h1>%s</h1>' % title, sec, count=1)
    sec = re.sub(r'<div class="rl-lab stg" id="[^"]+">', '<div class="rl-lab stg" id="%s">' % new_lab, sec, count=1)
    k = s.find('<section class="slide" id="%s"' % after_id); e = s.find('</section>', k) + 10
    return s[:e] + '\n' + sec + s[e:]

def add_photo(s, key, path, credit, w=1100):
    from PIL import Image
    import io
    im = Image.open(path).convert('RGB'); r = w / im.width; im = im.resize((w, round(im.height * r)))
    bio = io.BytesIO(); im.save(bio, 'WEBP', quality=80)
    P, a, b = get_json(s, 'deck-photos')
    P[key] = {'src': 'data:image/webp;base64,' + base64.b64encode(bio.getvalue()).decode(), 'w': str(im.width), 'h': str(im.height), 'credit': credit}
    return put_json(s, a, b, P)

DERIVED_FIG = r"""function derivedFig(){var R=[['Volume','base area × height','m³'],['Speed','distance ÷ time','m/s'],['Density','mass ÷ volume','kg/m³'],['Area','length × breadth','m²']];
 var b='<rect x="0" y="0" width="760" height="300" rx="22" fill="'+LIGHT+'"/><text x="40" y="52" class="k1-sv-h">Derived quantity</text><text x="300" y="52" class="k1-sv-h">How it is derived</text><text x="610" y="52" class="k1-sv-h">SI unit</text><path d="M30 68H730" stroke="'+INK+'" stroke-width="2"/>';
 R.forEach(function(r,i){var y=112+i*52;b+='<text x="40" y="'+y+'" class="k1-sv-t">'+r[0]+'</text><text x="300" y="'+y+'" class="k1-sv-t">'+r[1]+'</text><text x="610" y="'+y+'" class="k1-sv-t">'+r[2]+'</text>';if(i<3)b+='<path d="M30 '+(y+18)+'H730" stroke="'+INK+'" stroke-opacity=".18" stroke-width="1.5"/>'});
 return svg(300,'A table of four derived quantities. Volume is base area times height, in cubic metres. Speed is distance divided by time, in metres per second. Density is mass divided by volume, in kilograms per cubic metre. Area is length times breadth, in square metres.',b)}
"""

def coverage(s, n):
    if n == '1':
        s = add_photo(s, 'merlion', Q + 'newphotos/merlion1.jpg', 'Photo by Joshua Ang on Unsplash')
        # 1.1 What is Physics? A new staged slide before k1-qty.
        s = clone_section(s, 'k1-qty', 'k1-phys', 'st-phys', 'What does Physics study?', 'k1-qty')
        # move it before k1-qty: clone_section put it after; swap the two sections
        i = s.find('<section class="slide" id="k1-qty"'); j = s.find('</section>', i) + 10
        k = s.find('<section class="slide" id="k1-phys"'); e = s.find('</section>', k) + 10
        qty = s[i:j]; phys = s[k:e]; assert j < k
        s = s[:i] + phys + s[j:k] + qty + s[e:]
        cfg = ("Staged({id:'st-phys',next:'k1-qty',stages:['NAME IT','USE IT'],steps:[" +
               step(0, 'Name it', 'The Earth, seen from space.', "function(){return ph('earth',{alt:'The Earth seen from space'})}", 'k1-w1',
                    'Which two main ideas are most Physics concepts about?',
                    ['Cells and organs', 'Matter and energy', 'Elements and compounds', 'Plants and animals'], 'Matter and energy',
                    'Correct. Matter and energy make up the Universe, and Physics studies how they behave.',
                    {'Cells and organs': 'Cells and organs are studied in Biology. Which two ideas make up the Universe?',
                     'Elements and compounds': 'Elements and compounds are studied in Chemistry. Which two ideas make up the Universe?',
                     'Plants and animals': 'Plants and animals are studied in Biology. Which two ideas make up the Universe?'},
                    intro='We study <b>Physics</b> to understand the natural world. Most Physics concepts are about two main ideas, <b>matter</b> and <b>energy</b>.') + ',' +
               step(1, 'Use it', 'A skydiver falling through the air.', "function(){return ph('skydiver',{alt:'A skydiver falling through the air'})}", 'k1-w2',
                    'A skydiver falls through the air. Which section of O-Level Physics explains the motion of the skydiver?',
                    ['Thermal Physics', 'Waves', 'Newtonian Mechanics', 'Measurements'], 'Newtonian Mechanics',
                    'Correct. Newtonian Mechanics is about forces and motion, so it explains how the skydiver moves.',
                    {'Thermal Physics': 'Thermal Physics is about temperature and heating. Which section is about forces and motion?',
                     'Waves': 'Waves is about light, sound and water waves. Which section is about forces and motion?',
                     'Measurements': 'Measurements is about quantities, units and instruments. Which section is about forces and motion?'},
                    intro='O-Level Physics has six sections: <b>Measurements</b>, <b>Newtonian Mechanics</b>, <b>Thermal Physics</b>, <b>Waves</b>, <b>Electricity and Magnetism</b> and <b>Radioactivity</b>.') +
               "\n]});\n")
        m = "Staged({id:'st-qty'"; assert s.count(m) == 1; s = s.replace(m, cfg + m)
        ent = [task_entry('k1-w1', 'k1-phys', 'choice', 'Which two main ideas are most Physics concepts about?', ['Cells and organs', 'Matter and energy', 'Elements and compounds', 'Plants and animals'], 'Matter and energy', 'Matter and energy make up the Universe, and Physics studies how they behave.', 'LOa'),
               task_entry('k1-w2', 'k1-phys', 'choice', 'A skydiver falls through the air. Which section of O-Level Physics explains the motion of the skydiver?', ['Thermal Physics', 'Waves', 'Newtonian Mechanics', 'Measurements'], 'Newtonian Mechanics', 'Newtonian Mechanics is about forces and motion, so it explains how the skydiver moves.', 'LOa')]
        T, a, b = get_json(s, 'lesson-tasks'); first_qty = [t['id'] for t in T if t['slide'] == 'k1-qty'][0]
        prev = T[[i for i, t in enumerate(T) if t['id'] == first_qty][0] - 1]['id']
        s = add_tasks(s, prev, ent, new_slide=('k1-phys', 'What does Physics study?', 'mode-investigate'))
        # the Merlion example
        mer = step(1, 'Use it', 'The Merlion at Merlion Park.', "function(){return ph('merlion',{alt:'The Merlion statue at Merlion Park, lit up at night, with Marina Bay Sands behind it'})}", 'k1-q5',
                   'The Merlion at Merlion Park is 8.6 m tall. Which part of this measurement is the unit?',
                   ['8.6', 'The Merlion', 'm', '8.6 m'], 'm',
                   'Correct. The numerical magnitude is 8.6 and the unit is m, so the height of the Merlion is 8.6 m.',
                   {'8.6': '8.6 is the numerical magnitude. Which part tells us what 8.6 counts?',
                    'The Merlion': 'The Merlion is the object that is measured. Which part of 8.6 m comes after the number?',
                    '8.6 m': '8.6 m is the whole physical quantity. Which part comes after the number?'})
        s = ins_step(s, 'k1-q1', mer)
        s = add_tasks(s, 'k1-q1', [task_entry('k1-q5', 'k1-qty', 'choice', 'The Merlion at Merlion Park is 8.6 m tall. Which part of this measurement is the unit?', ['8.6', 'The Merlion', 'm', '8.6 m'], 'm', 'The numerical magnitude is 8.6 and the unit is m.', 'LOa')])
        # derived quantities
        m = "function baseFig("; assert s.count(m) == 1; s = s.replace(m, DERIVED_FIG + m)
        d1 = step(0, 'Meet them', 'Four derived quantities and how each one is derived.', 'derivedFig', 'k1-b4',
                  'Density is mass ÷ volume. Which statement explains why density is a derived quantity?',
                  ['Because it is measured with a balance', 'Because it is one of the six base quantities', 'Because it is made from the base quantities mass and length', 'Because it has no unit'],
                  'Because it is made from the base quantities mass and length',
                  'Correct. Volume is made from length, so density is made from the base quantities mass and length.',
                  {'Because it is measured with a balance': 'A balance measures mass only. What is density made from?',
                   'Because it is one of the six base quantities': 'Look at the table of the six base quantities. Is density in it?',
                   'Because it has no unit': 'Density has a unit, kg/m³. Which base units is kg/m³ made from?'},
                  intro='The other physical quantities are <b>derived quantities</b>. Derived quantities are products of two or more base quantities.')
        d2 = step(0, 'Meet them', 'Four derived quantities and how each one is derived.', 'derivedFig', 'k1-b5',
                  'Area is length × breadth. What is the SI unit of area?',
                  ['m', 'cm²', 'm³', 'm²'], 'm²',
                  'Correct. Area multiplies two lengths, so its SI unit is m × m = m².',
                  {'m': 'm is the unit of one length. Area multiplies two lengths. What happens to the unit?',
                   'cm²': 'cm² is a unit of area, but it is not the SI unit. Which unit of length is the SI unit?',
                   'm³': 'm³ multiplies three lengths. How many lengths does area multiply?'})
        s = ins_step(s, 'k1-b1', d1 + ',' + d2)
        s = add_tasks(s, 'k1-b1', [task_entry('k1-b4', 'k1-base', 'choice', 'Density is mass ÷ volume. Which statement explains why density is a derived quantity?', ['Because it is measured with a balance', 'Because it is one of the six base quantities', 'Because it is made from the base quantities mass and length', 'Because it has no unit'], 'Because it is made from the base quantities mass and length', 'Volume is made from length, so density is made from the base quantities mass and length.', 'LOb'),
                                   task_entry('k1-b5', 'k1-base', 'choice', 'Area is length × breadth. What is the SI unit of area?', ['m', 'cm²', 'm³', 'm²'], 'm²', 'Area multiplies two lengths, so its SI unit is m².', 'LOb')])
    if n == '3':
        # the definition of length, first step of st-inst
        L0 = step(0, 'Name it', 'A pencil against a metre rule.', "function(){return ph('metrestick',{alt:'A pencil placed against a metre rule'})}", 'k3-i0',
                  'Which statement defines length?',
                  ['Length is the amount of space that an object takes up.', 'Length is the amount of matter in an object.', 'Length is the distance between two points.', 'Length is the size of a surface.'],
                  'Length is the distance between two points.',
                  'Correct. Length is the distance between two points. The SI unit of length is the metre (m).',
                  {'Length is the amount of space that an object takes up.': 'That describes volume. Which quantity is measured from one point to another?',
                   'Length is the amount of matter in an object.': 'That describes mass. Which quantity is measured from one point to another?',
                   'Length is the size of a surface.': 'That describes area. Which quantity is measured from one point to another?'},
                  intro='<b>Length</b> is the distance between two points. The SI unit of length is the <b>metre</b> (m).')
        k = s.find("Staged({id:'st-inst'"); k = s.find('steps:[', k) + 7
        s = s[:k] + L0 + ',' + s[k:]
        T, a, b = get_json(s, 'lesson-tasks'); i1 = [i for i, t in enumerate(T) if t['id'] == 'k3-i1'][0]
        s = add_tasks(s, T[i1 - 1]['id'], [task_entry('k3-i0', 'k3-inst', 'choice', 'Which statement defines length?', ['Length is the amount of space that an object takes up.', 'Length is the amount of matter in an object.', 'Length is the distance between two points.', 'Length is the size of a surface.'], 'Length is the distance between two points.', 'Length is the distance between two points.', 'LOe')])
        M, a, b = get_json(s, 'science-topic-manifest')
        for x in M['slides']:
            if x['id'] == 'k3-inst':
                r = [t for t in x['routes'][0] if t != 'k3-i0']; x['routes'] = [['k3-i0'] + r]
        s = put_json(s, a, b, M)
        # using digital calipers and a digital micrometer screw gauge: a new staged slide after k3-inst
        s = clone_section(s, 'k3-inst', 'k3-use', 'st-use', 'How do we use calipers and a micrometer?', 'k3-inst')
        u1o = ['Add 0.03 mm to every reading', 'Turn the locking screw', 'Press the zero button', 'Measure the object straight away']
        U = ("Staged({id:'st-use',next:'k3-isort',stages:['NAME IT','USE IT','EXPLAIN IT'],steps:[" +
             step(0, 'Name it', 'Digital calipers.', "function(){return ph('cal',{alt:'A pair of digital calipers with a reading on the display'})}", 'k3-u1',
                  'The jaws of the digital calipers are closed and the display reads 0.03 mm. What should the student do first?',
                  u1o, 'Press the zero button',
                  'Correct. The zero button sets the display to 0.00 mm, so every reading starts from zero.',
                  {'Add 0.03 mm to every reading': 'The display is not at zero when nothing is between the jaws. Should the reading be made larger or set back to zero?',
                   'Turn the locking screw': 'The locking screw holds the jaws in place after they touch the object. Which button sets the display to zero?',
                   'Measure the object straight away': 'Every reading would then be 0.03 mm too large. Which button sets the display back to 0.00 mm?'},
                  intro='Before measuring, close the jaws and press the <b>zero button</b>, so that the display reads 0.00 mm.') + ',' +
             "\n {stage:1,kick:'Use it',cue:'Digital calipers.',fig:function(){return ph('cal',{alt:'A pair of digital calipers with a reading on the display'})},"
             "type:'order',task:'k3-u2',ends:['first step','last step'],items:['Turn the locking screw','Place the beaker between the jaws','Slide the jaw onto the beaker'],"
             "correct:['Place the beaker between the jaws','Slide the jaw onto the beaker','Turn the locking screw'],"
             "q:'The display reads 0.00\u00a0mm. Tap the next three steps for measuring the external diameter of a beaker, in order.',"
             "hint:'What must touch the beaker before the jaws are locked?',good:'Correct. Place the beaker, slide the jaw until it touches the beaker, then lock the jaws so that they do not move apart.',"
             "wrong:function(q){return q[0]!=='Place the beaker between the jaws'?'Where must the beaker be before the jaw can touch it? Try again.':'Can the jaws be locked before they touch the beaker? Try again.'}}," +
             step(1, 'Use it', 'A micrometer screw gauge.', "function(){return ph('micro',{alt:'A micrometer screw gauge'})}", 'k3-u3',
                  'A student keeps turning the ratchet after the spindle touches a thin wire. Why should the student not do this?',
                  ['Because it changes the unit on the display', 'Because it can damage the wire and the instrument', 'Because it makes the reading more precise', 'Because it stops the zero button from working'],
                  'Because it can damage the wire and the instrument',
                  'Correct. Tightening the ratchet too much can damage the wire and the micrometer screw gauge.',
                  {'Because it changes the unit on the display': 'The unit on the display does not change. What can happen to a thin wire that is squeezed too hard?',
                   'Because it makes the reading more precise': 'The precision stays at 0.001 mm. What can happen to a thin wire that is squeezed too hard?',
                   'Because it stops the zero button from working': 'The zero button still works. What can happen to the wire and the instrument when the ratchet is tightened too much?'},
                  intro='Turn the <b>ratchet</b> until the <b>spindle</b> just touches the object on the <b>anvil</b>.') + ',' +
             "\n {stage:2,kick:'Explain it',cue:'A micrometer screw gauge.',fig:function(){return ph('micro',{alt:'A micrometer screw gauge'})},"
             "type:'text',task:'k3-u4',q:'Describe how a student uses a digital micrometer screw gauge to measure the diameter of a wire. [3]',placeholder:'First, the student …',minWords:12,"
             "model:'Close the spindle on the anvil and press the zero button, so that the display reads 0.000\u00a0mm. [1] Place the wire between the anvil and the spindle. [1] Turn the ratchet until the spindle just touches the wire, then read the display. [1]'}" +
             "\n]});\n")
        k = s.find("Staged({id:'st-inst'"); e = s.find(']});', k) + 4
        s = s[:e] + '\n' + U + s[e:]
        ent = [task_entry('k3-u1', 'k3-use', 'choice', 'The jaws of the digital calipers are closed and the display reads 0.03 mm. What should the student do first?', u1o, 'Press the zero button', 'The zero button sets the display to 0.00 mm, so every reading starts from zero.', 'LOe'),
               task_entry('k3-u2', 'k3-use', 'written', 'The display reads 0.00 mm. Put the next three steps for measuring the external diameter of a beaker in order.', [], 'Place the beaker between the jaws, slide the jaw onto the beaker, turn the locking screw', 'Place the beaker between the jaws, slide the jaw onto the beaker, then turn the locking screw.', 'LOe'),
               task_entry('k3-u3', 'k3-use', 'choice', 'A student keeps turning the ratchet after the spindle touches a thin wire. Why should the student not do this?', ['Because it changes the unit on the display', 'Because it can damage the wire and the instrument', 'Because it makes the reading more precise', 'Because it stops the zero button from working'], 'Because it can damage the wire and the instrument', 'Tightening the ratchet too much can damage the wire and the micrometer screw gauge.', 'LOe'),
               task_entry('k3-u4', 'k3-use', 'written', 'Describe how a student uses a digital micrometer screw gauge to measure the diameter of a wire. [3]', [], '', 'Close the spindle on the anvil and press the zero button, so that the display reads 0.000 mm. [1] Place the wire between the anvil and the spindle. [1] Turn the ratchet until the spindle just touches the wire, then read the display. [1]', 'LOe')]
        T, a, b = get_json(s, 'lesson-tasks'); last_inst = [t['id'] for t in T if t['slide'] == 'k3-inst'][-1]
        s = add_tasks(s, last_inst, ent, new_slide=('k3-use', 'How do we use calipers and a micrometer?', 'k3-inst'))
        # the trailing zero
        D4 = step(1, 'Use it', 'Two rods joined end to end.', "workFig([['Length of rod C','8.95 cm','2'],['Length of rod D','5.55 cm','2'],['Calculator','14.5','']],'A table. Rod C is 8.95 cm long and rod D is 5.55 cm long, both with 2 decimal places. The calculator shows 14.5.')", 'k3-d4',
                  'Rod C is 8.95 cm long. Rod D is 5.55 cm long. What is their total length, to the correct number of decimal places?',
                  ['14.5 cm', '15 cm', '14.50 cm', '14.500 cm'], '14.50 cm',
                  'Correct. Both lengths have 2 decimal places, so the total length is 14.50 cm. The zero at the end shows the precision.',
                  {'14.5 cm': 'The calculator leaves out the zero at the end. How many decimal places do both lengths have?',
                   '15 cm': 'Both lengths have 2 decimal places. How many decimal places can the answer have?',
                   '14.500 cm': 'Neither length has 3 decimal places. How many decimal places can the answer have?'},
                  intro='A calculator leaves out a zero at the end of a decimal. Write the zero when the answer needs it.')
        s = ins_step(s, 'k3-d2', D4)
        s = add_tasks(s, 'k3-d2', [task_entry('k3-d4', 'k3-dp', 'choice', 'Rod C is 8.95 cm long. Rod D is 5.55 cm long. What is their total length, to the correct number of decimal places?', ['14.5 cm', '15 cm', '14.50 cm', '14.500 cm'], '14.50 cm', 'Both lengths have 2 decimal places, so the total length is 14.50 cm.', 'LOe')])
        # a counted number does not decide the significant figures
        S4 = step(1, 'Use it', 'A pendulum timed for 20 oscillations.', "workFig2([['Time for 20 oscillations','19.2 s','3'],['Number of oscillations','20','counted'],['Calculator','0.96','']],'A table. The time for 20 oscillations is 19.2 s, with 3 significant figures. The number of oscillations, 20, is counted. The calculator shows 0.96.')", 'k3-s4',
                  'A pendulum takes 19.2 s for 20 oscillations. What is its period, to the correct number of significant figures?',
                  ['1 s', '0.9600 s', '0.96 s', '0.960 s'], '0.960 s',
                  'Correct. 19.2 s has 3 significant figures and 20 is counted, so the period is 0.960 s.',
                  {'1 s': '20 is counted, so it is exact. How many significant figures does 19.2 s have?',
                   '0.96 s': 'The calculator leaves out the zero at the end. How many significant figures does 19.2 s have?',
                   '0.9600 s': '19.2 s has 3 significant figures. How many significant figures can the answer have?'},
                  intro='A number that is counted, such as 20 oscillations, is exact. It does not decide the number of significant figures.')
        s = ins_step(s, 'k3-s2', S4)
        s = add_tasks(s, 'k3-s2', [task_entry('k3-s4', 'k3-sf', 'choice', 'A pendulum takes 19.2 s for 20 oscillations. What is its period, to the correct number of significant figures?', ['1 s', '0.9600 s', '0.96 s', '0.960 s'], '0.960 s', '19.2 s has 3 significant figures and 20 is counted, so the period is 0.960 s.', 'LOe')])
    if n == '4':
        O5 = step(1, 'Use it', 'A pendulum that swings between A and C.', 'pendFig', 'k4-o5',
                  'The bob takes 0.5 s to swing from A to C. How long does the bob take to swing from B to C and back to B?',
                  ['0.25 s', '0.75 s', '1.0 s', '0.5 s'], '0.5 s',
                  'Correct. B to C is a quarter of an oscillation and C back to B is another quarter, so the time is half the period, 0.5 s.',
                  {'0.25 s': 'B to C is one quarter of an oscillation. How many quarters are there in B to C and back to B?',
                   '0.75 s': 'Count the quarter oscillations from B to C and back to B. How many are there?',
                   '1.0 s': '1.0 s is the time for one complete oscillation. Does the bob go back to A?'})
        s = ins_step(s, 'k4-o3', O5)
        s = add_tasks(s, 'k4-o3', [task_entry('k4-o5', 'k4-osc', 'choice', 'The bob takes 0.5 s to swing from A to C. How long does the bob take to swing from B to C and back to B?', ['0.25 s', '0.75 s', '1.0 s', '0.5 s'], '0.5 s', 'B to C and back to B is half an oscillation, so the time is 0.5 s.', 'LOe')])
    return s

GLUE = """<script id="qc-glue">
/* QC 11 Dec 2026: a value never splits from its unit at the end of a line in questions, feedback, captions and frames.
   Choice buttons and quiz labels are left alone, because their text is compared with the answer. */
(function(){var RE=/(\\d) (mm|cm|km|m|s|ms|g|kg|mg|°C|K|A|N|J|m\\/s|cm²|cm³|m²|m³|Mm|µm|nm|kV|MV)(?![A-Za-z0-9µ²³])/g;
var SEL='.rl-q,.stg-p,.rl-fb,.rl-model,.rl-cue span,.quiz-item h2,.sx-frame h1,.sx-frame p,.sx-points li,.en-sort-card b,.nc-card p,.l-big,.l-sub';
function fix(el){var w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT,null),n;while((n=w.nextNode())){var t=n.nodeValue;if(t.indexOf(' ')<0||!/\\d/.test(t))continue;var u=t.replace(RE,'$1\\u00a0$2');if(u!==t)n.nodeValue=u}}
function all(){try{[].forEach.call(document.querySelectorAll(SEL),fix)}catch(e){}}
var q=0;function soon(){if(q)return;q=setTimeout(function(){q=0;all()},60)}
try{new MutationObserver(soon).observe(document.documentElement,{subtree:true,childList:true})}catch(e){}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',all);else all();})();
</script>
"""

def polish(s, n):
    css = open(Q + 'heatfit.css', encoding='utf-8').read()
    extra = Q + 'polish.css'
    if os.path.exists(extra): css += open(extra, encoding='utf-8').read()
    m = '/* /lablook */'; assert s.count(m) == 1
    s = s.replace(m, m + '\n' + css, 1)
    m = '<script id="newlook-js">'; assert s.count(m) == 1
    return s.replace(m, GLUE + m, 1)

ORD_OLD = "(i===0?'smallest precision':i===st.items.length-1?'largest precision':'')"
ORD_NEW = "(i===0?(st.ends?st.ends[0]:'smallest precision'):i===st.items.length-1?(st.ends?st.ends[1]:'largest precision'):'')"

def run(s, n, L5bridge):
    if s.count(ORD_OLD) == 1: s = s.replace(ORD_OLD, ORD_NEW)
    s = polish(s, n)
    s = labs(s, n, L5bridge)
    s = lab_tasks(s, n)
    s = coverage(s, n)
    s = four(s, n)
    return s
