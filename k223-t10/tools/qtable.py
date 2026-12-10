"""qtable.py - the question table for the plan (section 3.4): every Hub task of both decks from the built engine files, with its slide,
outcome, correct answer or model answer, and the photo beside it."""
import json, re, os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = []
for L in ('L1', 'L2'):
    s = open(os.path.join(H, 'build', L + '-engine.html'), encoding='utf-8').read()
    T = json.loads(re.search(r'<script type="application/json" id="lesson-tasks">(.*?)</script>', s, re.S).group(1))
    M = json.loads(re.search(r'<script type="application/json" id="science-topic-manifest">(.*?)</script>', s, re.S).group(1))
    ids = [u['id'] for u in M['units']]
    by = {t['id']: t for t in T}
    out.append('\n#### Lesson %s\n\n| Slide | Task id | Question (exam voice) | Outcome | Answer or model answer |\n|---|---|---|---|---|' % L[1])
    for u in M['units']:
        t = by[u['id']]; ans = t.get('model') or t.get('correct') or ''
        if t['kind'] == 'choice' and t.get('correct'): ans = str(t['correct']).rstrip('.') + ('. ' + t['model'] if t.get('model') and t['model'] != t['correct'] else '')
        out.append('| %s | %s | %s | %s | %s |' % (u['slide'], u['id'], t['question'].replace('|', '/'), (t.get('objective') or '').replace('LO', '('.lower()) + (')' if t.get('objective') else ''), str(ans).replace('|', '/').replace('\n', ' ')))
LABS = json.load(open(os.path.join(H, 'sims', 'labs.json'), encoding='utf-8'))
out.append('\n#### Lab slides (Coming soon until the teacher builds each simulation; the questions and their task ids are in the briefs)\n\n| Slide | Opens | Task ids |\n|---|---|---|')
for sid, L in LABS.items(): out.append('| %s | %s %s | %s |' % (sid, L['name'], L['q'], ', '.join(L['tasks'])))
out.append('\n#### Live frames (each logs its own answers to the Hub under its slide id)\n\nClash votes sx-c1-vote1, sx-c1-vote2, sx-c2-vote1, sx-c2-vote2 (This or that). Payoffs sx-c1-pay1, sx-c1-pay2, sx-c2-pay1, sx-c2-pay2 (Spot the mistake). How sure sx-c1-sure, sx-c2-sure. The video watch-for questions are in sx-c1-vid1, sx-c1-vid2, sx-c2-vid1, sx-c2-vid2.')
print('\n'.join(out))
