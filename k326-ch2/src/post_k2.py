"""Last build step for K326 Ch2 decks (11 Dec 2026): the engine's answer-record title says Chapter 2, and the claude:search meta tag is added after the first <title>. Usage: python3 post_k2.py LESSON_NUMBER FILE..."""
import sys, re
n, files = sys.argv[1], sys.argv[2:]
T = {'1': 'distance, displacement, speed and velocity', '2': 'acceleration and deceleration', '3': 'distance-time and speed-time graphs', '4': 'distance from the area under a speed-time graph, and free fall'}
for f in files:
    s = open(f, encoding='utf-8').read()
    s = s.replace('Chapter 1 answer record', 'Chapter 2 answer record')
    studio = f.endswith('-studio.html')
    meta = ('A Secondary 3 physics lesson deck (5086, Chapter 2 Kinematics, Lesson %s) on %s. Students step through slides on an iPad, answer questions that reach the teacher, and watch videos and stories. Dark night-sky slides with real photos, guided calculations and graphs.' % (n, T[n]))
    if studio: meta += ' This copy has the Studio editing toolbar for the teacher.'
    if 'name="claude:search"' not in s:
        s = re.sub(r'(</title>)', lambda m: m.group(1) + '<meta name="claude:search" content="' + meta + '">', s, count=1)
    open(f, 'w', encoding='utf-8').write(s)
    print(f, 'post ok')
