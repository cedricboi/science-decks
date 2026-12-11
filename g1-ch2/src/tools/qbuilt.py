"""Write chk_questions_as_built.md from the built decks: every Hub task in slide order (11 Dec 2026)."""
import json, re, os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def cell(x): return str(x).replace('|', '/').replace('\n', ' ')
out, total, sims = [], 0, 0
for n in range(1, 7):
    s = open(os.path.join(H, 'build', 'G1-Ch2-L%d.html' % n), encoding='utf-8').read()
    T = {t['id']: t for t in json.loads(re.search(r'id="lesson-tasks"[^>]*>(.*?)</script>', s, re.S).group(1))}
    man = json.loads(re.search(r'id="science-topic-manifest"[^>]*>(.*?)</script>', s, re.S).group(1))
    out += ['', '## Lesson %d' % n, '', '| Task id | Slide | Outcome | Question | Answer |', '|---|---|---|---|---|']
    for u in man['units']:
        t = T[u['id']]; total += 1
        if t['kind'] == 'choice': a = t['correct']
        elif t['kind'] == 'number':
            c = t['correct']; a = t.get('model') or ('%g %s' % (c, t.get('unit', ''))).strip()
        else: a = t.get('model', '')
        if re.search(r'-(mb|wf|tp|lo|pm)-\d', t['id']): sims += 1
        out.append('| %s | %s | (%s) | %s | %s |' % (t['id'], u['slide'], t.get('objective', 'LOa')[2:], cell(t['question']), cell(a)))
head = ['# G1 Chapter 2 Electricity: questions as built', '',
        'Every Hub task in the six lesson decks as students see it, read from each built deck (11 Dec 2026). %d tasks in all. '
        'The %d simulation tasks (Multimeter Bench in Lesson 1, Lights On in Lesson 2, Two Paths Lab in Lessons 3 and 4, Wire the Flat in Lesson 4, Plug Meter Lab in Lesson 5) are answered inside the simulation and use its own task ids. '
        'The questions of Bill Buster, which still shows Coming soon, are listed in its simulation brief.' % (total, sims)]
open(os.path.join(H, 'chk_questions_as_built.md'), 'w', encoding='utf-8').write('\n'.join(head + out) + '\n')
print(total, 'tasks,', sims, 'simulation tasks')
